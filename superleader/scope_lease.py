"""Atomic, expiring path-scope leases for dispatch, writes, and landing.

This implements the ``Take first`` in ``docs/research/sl-q3.md``: it copies
StackEvolve's expiring path/glob claims and Kith v0.2.1's session fencing and
safe renewal. ``files_disjoint.overlaps`` remains the sole path normalizer;
this module adds glob matching, persistence, and ownership rather than another
FILES parser. A contender that overlaps a live lease waits with a copy of that
conflicting lease instead of editing beside its holder.

The store is one JSON document. A stable sidecar lock surrounds every
read-modify-write, and a same-directory temporary file plus ``os.replace``
publishes each new document atomically. Generations fence stale holders;
``renew`` and ``release`` require the exact row, holder, and generation.
``expire`` uses the closed boundary ``now >= expires_at`` and acquisition also
removes dead holders so a separate sweeper is not required for progress.

The measure is :func:`counters`: ``granted`` acquisitions, ``waits`` at
dispatch, ``collisions_refused`` by ``check`` (out-of-scope or stale), and
``expired`` dead leases. Counters live in the JSON store so separate processes
contribute to the same evidence. Pure Python standard library, no network.
"""

from contextlib import contextmanager
import fcntl
import fnmatch
import json
import math
import os
from pathlib import Path
import tempfile

from .files_disjoint import overlaps


__all__ = ["check", "counters", "expire", "lease", "release", "renew"]

_COUNTER_NAMES = ("granted", "waits", "collisions_refused", "expired")
_LEASE_FIELDS = ("row", "holder", "paths", "generation", "granted_at", "expires_at")


def _empty():
    """Return a new zeroed state so a missing store starts without shared data."""
    return {"generation": 0, "leases": [], "counters": {name: 0 for name in _COUNTER_NAMES}}


def _paths(paths):
    """Canonicalize paths through ``overlaps`` itself, never a second parser.

    Comparing a scope with itself makes its ``Overlap.files`` the complete
    normalized list, including glob text, with duplicates already removed.
    """
    scope = {"files": paths}
    found = overlaps(scope, scope)
    return list(found[0].files) if found else []


def _scopes_overlap(left, right):
    """Return whether two canonical scopes can name a common path.

    ``overlaps`` handles exact normalized entries. Symmetric ``fnmatch`` then
    catches a concrete path inside a glob and nested globs without changing
    either path's normalization. Disjoint glob patterns remain parallel.
    """
    if overlaps({"files": left}, {"files": right}):
        return True
    return any(
        fnmatch.fnmatchcase(first, second) or fnmatch.fnmatchcase(second, first)
        for first in left for second in right
    )


def _covered(path, scopes):
    """Return whether a changed path is exact or matched by a leased glob."""
    return any(path == scope or fnmatch.fnmatchcase(path, scope) for scope in scopes)


def _copy(item):
    """Copy a lease and its path list so a waiter cannot mutate stored state."""
    result = dict(item)
    result["paths"] = list(item["paths"])
    return result


def _valid_state(state):
    """Validate persisted ownership before it can authorize or block work."""
    if not isinstance(state, dict) or type(state.get("generation")) is not int:
        return False
    if state["generation"] < 0 or not isinstance(state.get("leases"), list):
        return False
    counts = state.get("counters")
    if not isinstance(counts, dict):
        return False
    if any(type(counts.get(name)) is not int or counts[name] < 0 for name in _COUNTER_NAMES):
        return False
    for item in state["leases"]:
        if not isinstance(item, dict) or any(field not in item for field in _LEASE_FIELDS):
            return False
        if type(item["generation"]) is not int or item["generation"] < 1:
            return False
        if not isinstance(item["paths"], list) or not all(isinstance(path, str) for path in item["paths"]):
            return False
        for field in ("granted_at", "expires_at"):
            value = item[field]
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                return False
    return True


def _load(path):
    """Load and validate state, failing closed on corrupt or unreadable JSON."""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return _empty()
    except (OSError, UnicodeError) as exc:
        raise ValueError("lease store is unreadable") from exc
    try:
        state = json.loads(text)
    except (TypeError, ValueError, RecursionError) as exc:
        raise ValueError("lease store is not valid JSON") from exc
    if not _valid_state(state):
        raise ValueError("lease store has an invalid schema")
    return state


@contextmanager
def _locked(path):
    """Hold one stable lock across load, decision, and atomic publication."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.with_name(path.name + ".lock")
    with open(lock_path, "a+b") as handle:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _save(path, state):
    """Serialize off to the side and atomically replace the last valid state."""
    data = (json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
    descriptor, temporary = tempfile.mkstemp(prefix="." + path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(data)
            handle.flush()
            try:
                os.fsync(handle.fileno())
            except OSError:
                pass
        os.replace(temporary, path)
    finally:
        try:
            os.remove(temporary)
        except OSError:
            pass


def _purge(state, now):
    """Remove closed-expiry leases and count each removal exactly once."""
    live = [item for item in state["leases"] if now < item["expires_at"]]
    removed = len(state["leases"]) - len(live)
    if removed:
        state["leases"] = live
        state["counters"]["expired"] += removed
    return removed


def _find(state, row, holder, generation):
    """Find the exact fenced lease, refusing owner-only or row-only matches."""
    for item in state["leases"]:
        if (item["row"], item["holder"], item["generation"]) == (row, holder, generation):
            return item
    return None


def lease(store, row, holder, paths, now, ttl_s):
    """Atomically grant ``paths`` or return ``(False, conflicting_lease)``.

    A successful insertion returns ``(True, generation)``. Expired claims are
    purged first; any live exact or glob overlap increments ``waits`` and is
    returned to the caller, which must wait rather than edit beside it.
    """
    path = Path(store)
    canonical = _paths(paths)
    with _locked(path):
        state = _load(path)
        _purge(state, now)
        conflict = next(
            (item for item in state["leases"] if _scopes_overlap(canonical, item["paths"])),
            None,
        )
        if conflict is not None:
            state["counters"]["waits"] += 1
            _save(path, state)
            return False, _copy(conflict)
        generation = state["generation"] + 1
        state["generation"] = generation
        state["leases"].append({
            "row": row,
            "holder": holder,
            "paths": canonical,
            "generation": generation,
            "granted_at": now,
            "expires_at": now + ttl_s,
        })
        state["counters"]["granted"] += 1
        _save(path, state)
        return True, generation


def renew(store, row, holder, generation, now, ttl_s):
    """Extend only the still-owned fenced lease, preserving its generation.

    Expiry is applied first, so a lapsed session cannot steal a successor's
    scope. ``False`` means the exact live lease no longer exists.
    """
    path = Path(store)
    with _locked(path):
        state = _load(path)
        expired = _purge(state, now)
        item = _find(state, row, holder, generation)
        if item is None:
            if expired:
                _save(path, state)
            return False
        item["expires_at"] = now + ttl_s
        _save(path, state)
        return True


def release(store, row, holder, generation):
    """Release one exact fenced lease and return whether anything was removed."""
    path = Path(store)
    with _locked(path):
        state = _load(path)
        item = _find(state, row, holder, generation)
        if item is None:
            return False
        state["leases"].remove(item)
        _save(path, state)
        return True


def expire(store, now):
    """Remove every lease whose expiry is at or before ``now``; return its count."""
    path = Path(store)
    with _locked(path):
        state = _load(path)
        removed = _purge(state, now)
        if removed:
            _save(path, state)
        return removed


def check(store, row, holder, generation, changed_paths):
    """Authorize a write or landing only inside the current fenced scope.

    Missing/stale tokens and every changed path outside the lease increment
    ``collisions_refused`` and return ``False``; a valid empty diff is allowed.
    Callers can run ``expire(now)`` first when their clock is externally injected.
    """
    path = Path(store)
    changed = _paths(changed_paths)
    with _locked(path):
        state = _load(path)
        item = _find(state, row, holder, generation)
        allowed = item is not None and all(_covered(name, item["paths"]) for name in changed)
        if allowed:
            return True
        state["counters"]["collisions_refused"] += 1
        _save(path, state)
        return False


def counters(store):
    """Return an independent, complete counter snapshot from the shared store."""
    path = Path(store)
    with _locked(path):
        state = _load(path)
        return {name: state["counters"][name] for name in _COUNTER_NAMES}
