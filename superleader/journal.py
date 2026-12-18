"""Append-only row state with monotonic lease generations and stale-write fencing.

A JSONL :class:`Journal` records claim, compaction, handoff, and result entries
with branch, head sha, holder, process identity, evidence, obligations, effect,
and generation. ``claim`` mints the next per-row generation; ``append`` refuses
an older one so a superseded holder cannot publish. ``reconcile`` compares live
generations, process identities, and the recorded head with current state,
returning stop, re-read, or proceed.

This copies ``docs/research/sl-q1.md`` ``Take first``: Sources 2 and 4's durable,
exact transfer state and Source 5's fenced lease and bounded reconcile
(arXiv:2611.23346v1, arXiv:2611.40368v2, arXiv:2611.39728v3). Source 5 measured
duplicates falling from 8/32 to 0/32 with fencing. JSONL follows ``ledger.py``;
a stable sidecar lock makes read-modify-append atomic, as in ``scope_lease.py``.

Measure: :attr:`Journal.refused` counts stale appends refused by this handle,
the duplicate writes prevented by the fence. Pure stdlib; no network.
"""

from collections.abc import Mapping
from contextlib import contextmanager
import json
import os
from pathlib import Path
import threading
import time

try:
    import fcntl
except ImportError:  # Windows retains the process-local thread fence.
    fcntl = None


__all__ = ["Journal", "StaleGeneration", "VALID_EFFECTS", "VALID_KINDS",
           "append", "claim", "entries", "reconcile"]

VALID_KINDS = ("claim", "compaction", "handoff", "result")
VALID_EFFECTS = ("unattempted", "in_flight", "committed", "safely_retryable")
_THREAD_LOCK = threading.Lock()


class StaleGeneration(ValueError):
    """Reject an obsolete lease token so its holder cannot write row state."""


def _path(value):
    """Return a usable Path, rejecting bad input before it can name a store."""
    if isinstance(value, bytes) or not isinstance(value, (str, os.PathLike)):
        raise TypeError("path must be a string or path-like object")
    text = os.fspath(value)
    if isinstance(text, bytes):
        raise TypeError("path must be a string or path-like object")
    if not text:
        raise ValueError("path must be non-empty")
    return Path(text.replace("\\", "/")).expanduser()


def _text(value, field, optional=False):
    """Validate identity fields so malformed records cannot fence real work."""
    if optional and value is None:
        return None
    if not isinstance(value, str) or not value.strip():
        suffix = " or None" if optional else ""
        raise ValueError("%s must be a non-empty string%s" % (field, suffix))
    return value


def _is_generation(value):
    """Return whether value is a positive integer token; bool is not a lease."""
    return isinstance(value, int) and not isinstance(value, bool) and value >= 1


def _generation(value):
    """Validate a caller-supplied token before comparing or recording it."""
    if not _is_generation(value):
        raise ValueError("generation must be an integer of at least 1")
    return value


def _effect(value):
    """Validate effect state so reconcile never guesses from an unknown value."""
    value = "in_flight" if value is None else value
    if value not in VALID_EFFECTS:
        raise ValueError("effect must be one of %s" % ", ".join(VALID_EFFECTS))
    return value


def _decode(lines, row=None):
    """Decode complete JSON objects in file order, skipping damaged lines.

    A damaged line must not hide later valid state or make resume impossible.
    """
    result = []
    for line in lines:
        line = line.strip().lstrip("\ufeff")
        if not line:
            continue
        try:
            item = json.loads(line)
        except (TypeError, ValueError, RecursionError):
            continue
        if isinstance(item, dict) and (row is None or item.get("row") == row):
            result.append(item)
    return result


def _entry_generation(entry):
    """Return a safe numeric token, treating malformed persisted tokens as zero."""
    value = entry.get("generation")
    return value if _is_generation(value) else 0


def _newest(entries):
    """Return the highest recorded generation, the fence's comparison point."""
    return max((_entry_generation(entry) for entry in entries), default=0)


@contextmanager
def _locked(path):
    """Hold one stable lock across read, fencing decision, and append.

    The sidecar survives unlinking of the journal, avoiding a moving lock inode.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.with_name(path.name + ".lock")
    with _THREAD_LOCK:
        with open(lock_path, "a+b") as lock_handle:
            if fcntl is not None:
                fcntl.flock(lock_handle.fileno(), fcntl.LOCK_EX)
            try:
                with open(path, "a+", encoding="utf-8", errors="replace") as handle:
                    yield handle
            finally:
                if fcntl is not None:
                    fcntl.flock(lock_handle.fileno(), fcntl.LOCK_UN)


def _record(handle, kind, row, holder, generation, branch, head_sha, evidence,
            obligations, effect, process):
    """Serialize then append one entry, preventing bad state from tearing JSONL."""
    entry = {
        "t": time.time(), "kind": kind, "row": row, "holder": holder,
        "generation": generation, "branch": branch, "head_sha": head_sha,
        "evidence": evidence,
        "obligations": list(obligations) if isinstance(obligations, tuple) else obligations,
        "effect": effect, "process": process,
    }
    line = json.dumps(entry, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n"
    handle.seek(0, os.SEEK_END)
    handle.write(line)
    handle.flush()
    os.fsync(handle.fileno())
    return entry


def _live_generations(live_holders, entries):
    """Map live holders to claimed tokens, deriving tokens for bare identities.

    Supporting mappings and iterables lets reconcile serve both a lease registry
    and a process listing without making either invent a token.
    """
    if live_holders is None:
        return {}
    if isinstance(live_holders, Mapping):
        claimed = dict(live_holders)
    else:
        names = [live_holders] if isinstance(live_holders, str) else live_holders
        claimed = {holder: None for holder in names}
    for holder, generation in list(claimed.items()):
        if generation is None:
            generations = [
                _entry_generation(entry) for entry in entries
                if entry.get("holder") == holder and _entry_generation(entry)
            ]
            claimed[holder] = max(generations, default=None)
    return claimed


class Journal:
    """A file-backed, append-only journal whose fence is local to each row."""

    def __init__(self, path):
        """Bind a store path and its per-handle stale-refusal measure."""
        self.path = path
        self.refused = 0

    def entries(self, row=None):
        """Return readable entries in append order, optionally for one row.

        Resume is best-effort on reads: absent or unreadable files yield no
        entries rather than hiding the row behind an I/O exception.
        """
        try:
            path = _path(self.path)
            with open(path, "r", encoding="utf-8-sig", errors="replace") as handle:
                return _decode(handle, row)
        except (OSError, TypeError, ValueError, RuntimeError):
            return []

    def claim(self, row, holder, branch=None, head_sha=None, evidence=None,
              obligations=None, effect=None, process=None):
        """Append a claim and return its atomic next per-row lease generation."""
        row = _text(row, "row")
        holder = _text(holder, "holder")
        branch = _text(branch, "branch", optional=True)
        head_sha = _text(head_sha, "head_sha", optional=True)
        effect = _effect(effect)
        with _locked(_path(self.path)) as handle:
            handle.seek(0)
            generation = _newest(_decode(handle, row)) + 1
            _record(handle, "claim", row, holder, generation, branch, head_sha,
                    evidence, obligations, effect, process)
            return generation

    def append(self, row, holder, generation, kind, branch=None, head_sha=None,
               evidence=None, obligations=None, effect=None, process=None):
        """Append non-claim state, refusing and counting an obsolete generation."""
        if kind == "claim":
            raise ValueError("claim entries must use claim() to mint a generation")
        if kind not in VALID_KINDS:
            raise ValueError("kind must be one of %s" % ", ".join(VALID_KINDS))
        row = _text(row, "row")
        holder = _text(holder, "holder")
        generation = _generation(generation)
        branch = _text(branch, "branch", optional=True)
        head_sha = _text(head_sha, "head_sha", optional=True)
        effect = _effect(effect)
        with _locked(_path(self.path)) as handle:
            handle.seek(0)
            newest = _newest(_decode(handle, row))
            if generation < newest:
                self.refused += 1
                raise StaleGeneration(
                    "row %s is at lease generation %d; generation %d from holder %s is stale"
                    % (row, newest, generation, holder)
                )
            return _record(handle, kind, row, holder, generation, branch, head_sha,
                           evidence, obligations, effect, process)

    def reconcile(self, row, head_sha, live_holders, live_processes=None):
        """Return the resumed holders' required action and its deciding evidence.

        Stale tokens and absent claims stop work; lost claims, moved heads, or
        tokens ahead of the record require re-reading; current state proceeds.
        A recorded process must still have the same pid, start time and cmdline.
        """
        row = _text(row, "row")
        head_sha = _text(head_sha, "head_sha", optional=True)
        recorded_entries = self.entries(row)
        newest = _newest(recorded_entries)
        claimed = _live_generations(live_holders, recorded_entries)
        stale = sorted(
            (holder for holder, generation in claimed.items()
             if isinstance(generation, int) and not isinstance(generation, bool)
             and generation < newest),
            key=str,
        )
        ahead = sorted(
            (holder for holder, generation in claimed.items()
             if _is_generation(generation) and generation > newest),
            key=str,
        )
        current = [entry for entry in recorded_entries if _entry_generation(entry) == newest]
        latest = current[-1] if current else {}
        recorded_head = next(
            (entry.get("head_sha") for entry in reversed(recorded_entries)
             if entry.get("head_sha") is not None),
            None,
        )
        process_mismatches = []
        if live_processes is not None:
            recorded_processes = {}
            for entry in current:
                if entry.get("process") is not None:
                    recorded_processes[entry.get("holder")] = entry["process"]
            for holder, recorded in recorded_processes.items():
                live = (live_processes.get(holder)
                        if isinstance(live_processes, Mapping) else None)
                if (not isinstance(recorded, Mapping) or not isinstance(live, Mapping)
                        or any(recorded.get(field) != live.get(field)
                               for field in ("pid", "started_at", "cmdline"))):
                    process_mismatches.append(holder)
            process_mismatches.sort(key=str)
        if newest == 0 or not any(entry.get("kind") == "claim" for entry in recorded_entries):
            action, why = "stop", "no claim is recorded for this row"
        elif stale:
            action, why = "stop", "stale lease generation for %s; newest is %d" % (
                ", ".join(map(str, stale)), newest)
        elif latest.get("effect") == "committed":
            action, why = "stop", "the row's newest effect is already committed"
        elif ahead:
            action, why = "re-read", "%s claims a generation past %d; claim entry may be lost" % (
                ", ".join(map(str, ahead)), newest)
        elif recorded_head is not None and head_sha != recorded_head:
            action, why = "re-read", "the head moved from %s to %s" % (recorded_head, head_sha)
        elif process_mismatches:
            action, why = "re-read", "live process identity is missing or changed for %s" % (
                ", ".join(map(str, process_mismatches)))
        else:
            action, why = "proceed", "the lease is current and the head matches"
        return {"action": action, "why": why, "row": row,
                "generation": newest, "stale": stale}


def claim(path, row, holder, **kwargs):
    """Mint a generation through a one-shot Journal for functional callers."""
    return Journal(path).claim(row, holder, **kwargs)


def append(path, row, holder, generation, kind, **kwargs):
    """Append fenced state through a one-shot Journal for functional callers."""
    return Journal(path).append(row, holder, generation, kind, **kwargs)


def reconcile(path, row, head_sha, live_holders, live_processes=None):
    """Reconcile a one-shot Journal without changing the functional API state."""
    return Journal(path).reconcile(row, head_sha, live_holders, live_processes)


def entries(path, row=None):
    """Read a one-shot Journal so functional and object APIs share its format."""
    return Journal(path).entries(row)
