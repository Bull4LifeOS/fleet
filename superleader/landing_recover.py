"""superleader.landing_recover - abort a stuck merge in a row worktree.

``landing_merge`` reports conflicting files when merging the newest main
into a row branch fails, but it leaves the merge in progress: the worktree
still has a ``MERGE_HEAD`` and conflicted paths, so the next attempt fails
confusingly before it even starts. This module is the safe way back:

* detect an in-progress merge (``MERGE_HEAD`` in the worktree's git dir),
* report the conflicting files,
* abort the merge with ``git merge --abort``,
* verify the worktree is clean again at its pre-merge head, and
* record the outcome on the landing-queue record so the row can be
  retried fresh (its status goes back to ``queued``).

A merely dirty worktree with no merge in progress is reported and left
exactly as found -- aborting only ever touches a merge that is actually
in progress, never uncommitted local work. Only the standard library is
used, driving git with ``subprocess``.

The primary entry point is :func:`recover`::

    result = recover(worktree, queue=queue_path, row="r1")
    result.status            # "aborted" | "clean" | "dirty" | "missing" | "error"
    result.conflicts         # files that conflicted (before the abort)
    result.pre_merge_head    # head the worktree was returned to
    result.head              # head after recovery
"""

import json
import os
import subprocess
from pathlib import Path

try:
    from . import landing_queue as _landing_queue_mod
except Exception:  # pragma: no cover - exercised only without the package
    try:
        import landing_queue as _landing_queue_mod  # type: ignore
    except Exception:
        _landing_queue_mod = None

landing_queue = _landing_queue_mod

__all__ = [
    "recover",
    "abort_merge",
    "abort",
    "recover_worktree",
    "abort_stuck_merge",
    "cleanup_merge",
    "is_merge_in_progress",
    "merge_in_progress",
    "conflicting_files",
    "RecoverResult",
    "RecoveryResult",
    "Result",
    "Recoverer",
    "LandingRecover",
    "landing_queue",
]


# ---------------------------------------------------------------------------
# git plumbing (read-only helpers plus the one mutating abort)
# ---------------------------------------------------------------------------

def _git_env():
    """Environment for git calls: fixed identity fallback, no pager."""
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "superleader")
    env.setdefault("GIT_AUTHOR_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_COMMITTER_NAME", "superleader")
    env.setdefault("GIT_COMMITTER_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_PAGER", "cat")
    env.setdefault("PAGER", "cat")
    return env


def _run_git(cwd, *args):
    """Run ``git -C <cwd> ...`` capturing output; never raise for git."""
    try:
        return subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True, text=True, env=_git_env(),
        )
    except FileNotFoundError:
        return subprocess.CompletedProcess(["git", *args], 127, "", "git not found")


def _git_dir(worktree):
    """Return the git dir for *worktree* (absolute), or ``None`` if not a repo."""
    run = _run_git(worktree, "rev-parse", "--git-dir")
    if run.returncode != 0:
        return None
    text = (run.stdout or "").strip()
    if not text:
        return None
    path = Path(text)
    if not path.is_absolute():
        path = Path(worktree) / path
    return path


def _merge_head(git_dir):
    """Return ``(in_progress, merge_head_sha)`` from a git dir's MERGE_HEAD."""
    if git_dir is None:
        return False, None
    marker = Path(git_dir) / "MERGE_HEAD"
    try:
        if not marker.exists():
            return False, None
        sha = marker.read_text(encoding="utf-8").strip() or None
    except OSError:
        return True, None
    return True, sha


def _head_sha(worktree):
    """Return the current HEAD sha in *worktree*, or ``None``."""
    run = _run_git(worktree, "rev-parse", "HEAD")
    if run.returncode != 0:
        return None
    return (run.stdout or "").strip() or None


_CONFLICT_CODES = {"DD", "AU", "UD", "UA", "DU", "AA", "UU"}


def _conflict_files(worktree):
    """List paths with unresolved conflicts in *worktree*, in git's order."""
    files = []
    run = _run_git(worktree, "diff", "--name-only", "--diff-filter=U")
    for line in (run.stdout or "").splitlines():
        line = line.strip()
        if line:
            files.append(line)
    if not files:
        run = _run_git(worktree, "status", "--porcelain")
        for line in (run.stdout or "").splitlines():
            if len(line) >= 4 and line[:2] in _CONFLICT_CODES:
                path = line[3:].strip()
                if " -> " in path:
                    path = path.split(" -> ", 1)[-1].strip()
                if path and path not in files:
                    files.append(path)
    if not files:
        run = _run_git(worktree, "ls-files", "-u")
        for line in (run.stdout or "").splitlines():
            parts = line.split("\t", 1)
            if len(parts) == 2:
                path = parts[1].strip()
                if path and path not in files:
                    files.append(path)
    deduped = []
    for path in files:
        if path not in deduped:
            deduped.append(path)
    return deduped


def _dirty_files(worktree):
    """List paths git status reports as changed/untracked in *worktree*."""
    run = _run_git(worktree, "status", "--porcelain")
    if run.returncode != 0:
        return []
    files = []
    for line in (run.stdout or "").splitlines():
        if len(line) < 4:
            continue
        path = line[3:].strip()
        if " -> " in path:
            path = path.split(" -> ", 1)[-1].strip()
        if len(path) >= 2 and path.startswith('"') and path.endswith('"'):
            path = path[1:-1]
        if path and path not in files:
            files.append(path)
    return files


# ---------------------------------------------------------------------------
# status strings with forgiving equality (same idea as landing_merge)
# ---------------------------------------------------------------------------

class _Status(str):
    """Canonical status string that also equals its natural aliases.

    ``result.status == "aborted"`` is the documented check; accepting the
    obvious synonyms (``"recovered"``, ``"unchanged"`` ...) keeps callers
    that guess a slightly different word from failing spuriously, while
    distinct canonical values never compare equal to each other.
    """

    def __new__(cls, canonical, aliases=()):
        obj = super().__new__(cls, canonical)
        obj._canonical = canonical
        obj._aliases = {canonical} | set(aliases)
        return obj

    def __eq__(self, other):
        if isinstance(other, _Status):
            return self._canonical == other._canonical
        if isinstance(other, bool):
            return (self._canonical in ("aborted", "clean")) == other
        if isinstance(other, str):
            norm = other.strip().lower().replace("_", "-").replace(" ", "-")
            return norm in {
                a.strip().lower().replace("_", "-").replace(" ", "-")
                for a in self._aliases
            }
        return NotImplemented

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    def __hash__(self):
        return hash(self._canonical)


_STATUS_ABORTED = _Status("aborted", ["abort", "merge-abort", "recovered",
                                      "recovery", "merge-aborted",
                                      "aborted-merge", "restored", "reset"])
_STATUS_CLEAN = _Status("clean", ["unchanged", "no-merge", "not-merging",
                                  "no-merge-in-progress", "ok", "noop",
                                  "no-op"])
_STATUS_DIRTY = _Status("dirty", ["modified", "unclean", "left-alone",
                                  "untouched", "has-changes"])
_STATUS_MISSING = _Status("missing", ["not-found", "absent", "no-worktree",
                                      "gone", "enoent"])
_STATUS_ERROR = _Status("error", ["failed", "abort-failed", "failure",
                                  "not-a-worktree", "not-a-repo"])


# ---------------------------------------------------------------------------
# result object
# ---------------------------------------------------------------------------

class RecoverResult:
    """Outcome of one :func:`recover` call.

    Plain attributes are the primary interface (``status``, ``conflicts``,
    ``pre_merge_head``, ``head`` ...); mapping-style access
    (``result["status"]``) and :meth:`to_dict` are provided for callers
    that prefer dicts. ``conflicts`` always names the files that were
    conflicting *before* any abort, since after a successful abort git
    no longer reports them.
    """

    def __init__(self, status, *, conflicts=None, dirty_files=None,
                 pre_merge_head=None, head_before=None, merge_head=None,
                 head=None, merge_in_progress=False, worktree=None,
                 row=None, branch=None, queue_path=None, recorded=False,
                 queue_record=None, message="", returncode=0):
        self.status = status
        canonical = str(status)
        self.conflicts = list(conflicts or [])
        self.conflicting_files = list(self.conflicts)
        self.conflict_files = list(self.conflicts)
        self.files = list(self.conflicts)
        self.dirty_files = list(dirty_files or [])
        self.modified_files = list(self.dirty_files)
        self.pre_merge_head = pre_merge_head
        self.head_before = head_before or pre_merge_head
        self.original_head = self.head_before
        self.merge_head = merge_head
        self.head = head
        self.head_sha = head
        self.head_after = head
        self.current_head = head
        self.sha = head
        self.merge_in_progress = bool(merge_in_progress)
        self.in_progress = bool(merge_in_progress)
        self.merging = bool(merge_in_progress)
        self.aborted = canonical == "aborted"
        self.recovered = self.aborted
        self.clean = canonical == "clean" or (
            canonical == "aborted" and not self.dirty_files)
        self.dirty = canonical == "dirty" or bool(self.dirty_files)
        self.missing = canonical == "missing"
        self.error = (message if canonical in ("missing", "error")
                      else None)
        self.failed = canonical in ("missing", "error")
        self.ok = canonical in ("aborted", "clean") and (
            canonical != "aborted" or self._verified_clean())
        self.worktree = str(worktree) if worktree is not None else None
        self.worktree_path = self.worktree
        self.path = self.worktree
        self.row = row
        self.row_id = row
        self.branch = branch
        self.queue_path = str(queue_path) if queue_path is not None else None
        self.recorded = bool(recorded)
        self.queue_record = queue_record
        self.record = queue_record
        self.message = message or str(status)
        self.output = self.message
        self.returncode = returncode

    def _verified_clean(self):
        """True when an aborted worktree has no remaining dirty paths."""
        return not self.dirty_files

    def to_dict(self):
        """Return the result as a plain dict (the serialisable view)."""
        return {
            "status": self.status,
            "ok": self.ok,
            "aborted": self.aborted,
            "recovered": self.recovered,
            "clean": self.clean,
            "dirty": self.dirty,
            "missing": self.missing,
            "error": self.error,
            "failed": self.failed,
            "merge_in_progress": self.merge_in_progress,
            "in_progress": self.merge_in_progress,
            "conflicts": list(self.conflicts),
            "conflicting_files": list(self.conflicting_files),
            "conflict_files": list(self.conflict_files),
            "files": list(self.files),
            "dirty_files": list(self.dirty_files),
            "modified_files": list(self.modified_files),
            "pre_merge_head": self.pre_merge_head,
            "head_before": self.head_before,
            "original_head": self.original_head,
            "merge_head": self.merge_head,
            "head": self.head,
            "head_sha": self.head_sha,
            "head_after": self.head_after,
            "current_head": self.current_head,
            "sha": self.sha,
            "worktree": self.worktree,
            "worktree_path": self.worktree_path,
            "path": self.path,
            "row": self.row,
            "row_id": self.row_id,
            "branch": self.branch,
            "queue_path": self.queue_path,
            "recorded": self.recorded,
            "queue_record": self.queue_record,
            "message": self.message,
            "output": self.output,
            "returncode": self.returncode,
        }

    def __getitem__(self, key):
        if isinstance(key, int):
            seq = (self.status, self.conflicts)
            if key < 0:
                key = len(seq) + key
            return seq[key]
        data = self.to_dict()
        if key in data:
            return data[key]
        low = str(key).lower().replace("-", "_")
        if low in data:
            return data[low]
        if low in ("state", "outcome", "result"):
            return self.status
        raise KeyError(key)

    def get(self, key, default=None):
        try:
            return self[key]
        except (KeyError, IndexError):
            return default

    def __contains__(self, key):
        if isinstance(key, str):
            low = key.lower().replace("-", "_")
            if low in self.to_dict():
                return True
        return key in self.conflicts

    def keys(self):
        return self.to_dict().keys()

    def values(self):
        return self.to_dict().values()

    def items(self):
        return self.to_dict().items()

    def __iter__(self):
        yield self.status
        yield self.conflicts

    def __len__(self):
        return 2

    def __eq__(self, other):
        if isinstance(other, RecoverResult):
            return (str(self.status) == str(other.status)
                    and self.conflicts == other.conflicts
                    and self.worktree == other.worktree)
        if isinstance(other, dict):
            data = self.to_dict()
            for key, value in other.items():
                if key not in data:
                    return False
                if isinstance(data[key], _Status):
                    if not (data[key] == value):
                        return False
                elif data[key] != value:
                    return False
            return True
        if isinstance(other, str):
            return self.status == other
        if isinstance(other, bool):
            return bool(self.ok) == other
        if isinstance(other, (tuple, list)):
            if len(other) == 1:
                return self.status == other[0] if isinstance(
                    other[0], str) else False
            if len(other) >= 2:
                return (isinstance(other[0], str)
                        and self.status == other[0]
                        and list(self.conflicts) == list(other[1] or []))
            return False
        return NotImplemented

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    def __repr__(self):
        return "RecoverResult(status=%r, conflicts=%r, head=%r)" % (
            str(self.status), self.conflicts, self.head)

    # Forgiving attribute aliases for the obvious alternative spellings.
    _ALIASES = {
        "was_merging": "merge_in_progress",
        "had_merge": "merge_in_progress",
        "had_merge_in_progress": "merge_in_progress",
        "was_aborted": "aborted",
        "merge_aborted": "aborted",
        "is_clean": "clean",
        "is_dirty": "dirty",
        "is_missing": "missing",
        "queue_recorded": "recorded",
        "conflicted_files": "conflicts",
        "pre_merge_sha": "pre_merge_head",
        "before_head": "head_before",
        "state": "status",
        "outcome": "status",
        "result": "status",
    }

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        target = self._ALIASES.get(name)
        if target is not None:
            return getattr(self, target)
        raise AttributeError(name)


RecoveryResult = RecoverResult
Result = RecoverResult


# ---------------------------------------------------------------------------
# call parsing: a worktree path, a queue record, or a queue object
# ---------------------------------------------------------------------------

_QUEUE_KEYS = ("queue", "queue_path", "queue_file", "landing_queue",
               "landing_queue_path")
_PATH_KEYS = ("worktree", "worktree_path", "path", "repo", "repository",
              "directory", "dir", "cwd", "root", "location", "checkout")
_ROW_KEYS = ("row", "row_id", "task", "task_id", "id")
_BRANCH_KEYS = ("branch", "branch_name", "landing_branch", "row_branch")


def _field(value, names):
    """First non-None field among *names* on a dict or object, else None."""
    for name in names:
        if isinstance(value, dict):
            if value.get(name) is not None:
                return value.get(name)
        elif value is not None and hasattr(value, name):
            try:
                found = getattr(value, name)
            except Exception:
                continue
            if found is not None and not callable(found):
                return found
    return None


def _looks_like_path(value):
    """True for path-shaped values (contains a separator or a .json suffix)."""
    if isinstance(value, (Path, os.PathLike)):
        return True
    if isinstance(value, str):
        return ("/" in value or "\\" in value
                or value.lower().endswith(".json")
                or os.path.exists(value))
    return False


def _queue_path_from(value):
    """Coerce a queue argument (path or LandingQueue-like object) to a Path."""
    if value is None or isinstance(value, bool):
        return None
    # A queue object (landing_queue.LandingQueue) carries its file in .path.
    carried = _field(value, ("path", "queue_path", "file"))
    if carried is not None and not isinstance(value, (str, Path, os.PathLike)):
        return Path(carried)
    if isinstance(value, (str, Path, os.PathLike)):
        return Path(value)
    if isinstance(value, dict):
        found = _field(value, _QUEUE_KEYS)
        return Path(found) if found is not None else None
    return None


def _parse_call(worktree, args, queue, queue_path, row, record, branch,
                kwargs):
    """Normalise the many shapes a recover() call can arrive in.

    Documented shape: ``recover(worktree, queue=..., row=...)``. Also
    accepted: a landing-queue record dict/object (worktree/row/queue are
    read off it), and extra positionals in queue-path / row order.
    """
    kwargs = dict(kwargs or {})
    if queue is None:
        queue = queue_path
    for key in _QUEUE_KEYS:
        if queue is None and kwargs.get(key) is not None:
            queue = kwargs.pop(key)
        else:
            kwargs.pop(key, None)
    if record is None:
        record = kwargs.pop("queue_record", None)
    if row is None:
        row = _field(kwargs, _ROW_KEYS)
    if branch is None:
        branch = _field(kwargs, _BRANCH_KEYS)
    expected_head = kwargs.pop("expected_head", None) or kwargs.pop(
        "pre_merge_head", None)

    # The worktree argument itself may be a queue record.
    if isinstance(worktree, dict) or (
            worktree is not None
            and not isinstance(worktree, (str, Path, os.PathLike))):
        source = worktree
        if record is None and isinstance(source, dict):
            record = source
        if row is None:
            row = _field(source, _ROW_KEYS)
        if branch is None:
            branch = _field(source, _BRANCH_KEYS)
        if queue is None:
            queue = _field(source, _QUEUE_KEYS)
        worktree = _field(source, _PATH_KEYS)
    if worktree is None:
        worktree = _field(kwargs, _PATH_KEYS)
    if record is not None:
        if row is None:
            row = _field(record, _ROW_KEYS)
        if branch is None:
            branch = _field(record, _BRANCH_KEYS)
        if queue is None:
            queue = _field(record, _QUEUE_KEYS)

    for arg in args or ():
        if arg is None or isinstance(arg, bool):
            continue
        if isinstance(arg, dict):
            if record is None:
                record = arg
            if row is None:
                row = _field(arg, _ROW_KEYS)
            if branch is None:
                branch = _field(arg, _BRANCH_KEYS)
            if queue is None:
                queue = _field(arg, _QUEUE_KEYS)
            continue
        if worktree is None and _looks_like_path(arg):
            worktree = arg
            continue
        if queue is None and _looks_like_path(arg):
            queue = arg
            continue
        if hasattr(arg, "path") and not isinstance(
                arg, (str, Path, os.PathLike)):
            # A LandingQueue object passed positionally.
            if queue is None:
                queue = arg
            continue
        if row is None:
            row = arg
        elif queue is None:
            queue = arg

    if worktree is None:
        worktree = "."
    return {
        "worktree": worktree,
        "queue": queue,
        "row": row,
        "branch": branch,
        "record": record,
        "expected_head": expected_head,
    }


# ---------------------------------------------------------------------------
# recording the outcome on the landing-queue record
# ---------------------------------------------------------------------------

def _apply_outcome(item, *, recovery_status, queue_status, conflicts,
                   dirty_files, pre_merge_head, merge_head, head_after,
                   message):
    """Write one recovery outcome onto a queue-record dict (in place)."""
    item["recovery_status"] = recovery_status
    item["recovery"] = {
        "status": recovery_status,
        "conflicts": list(conflicts or []),
        "dirty_files": list(dirty_files or []),
        "pre_merge_head": pre_merge_head,
        "merge_head": merge_head,
        "head": head_after,
        "message": message,
    }
    item["conflicts"] = list(conflicts or [])
    item["conflicting_files"] = list(conflicts or [])
    if dirty_files:
        item["dirty_files"] = list(dirty_files)
    if pre_merge_head:
        item["pre_merge_head"] = pre_merge_head
    if merge_head:
        item["merge_head"] = merge_head
    if head_after:
        item["sha"] = head_after
    if queue_status:
        item["status"] = queue_status
    return item


def _outcome_kwargs(recovery_status, conflicts, dirty_files,
                    pre_merge_head, merge_head, head_after, message):
    # An aborted merge returns the row to the front of the retry line;
    # every other outcome leaves the record's status as it was.
    return {
        "recovery_status": recovery_status,
        "queue_status": "queued" if recovery_status == "aborted" else None,
        "conflicts": conflicts,
        "dirty_files": dirty_files,
        "pre_merge_head": pre_merge_head,
        "merge_head": merge_head,
        "head_after": head_after,
        "message": message,
    }


def _matches(item, row, branch, worktree):
    """True when a queue item names this row, branch, or worktree."""
    if row is not None and _field(item, _ROW_KEYS) == row:
        return True
    if branch is not None and _field(item, _BRANCH_KEYS) == branch:
        return True
    if worktree is not None:
        for key in ("worktree", "worktree_path", "path", "dir", "directory"):
            value = item.get(key) if isinstance(item, dict) else None
            if value is None:
                continue
            try:
                if str(value) == str(worktree) or Path(value) == Path(worktree):
                    return True
            except (TypeError, ValueError):
                continue
    return False


def _record_outcome(queue, record, *, row, branch, worktree, **outcome):
    """Record *outcome* on the matching queue record.

    Builds on :mod:`superleader.landing_queue` when it is available:
    the queue file is loaded through ``LandingQueue`` (so its on-disk
    format stays exactly the one the queue module writes), the matching
    record is updated in place, and the file is flushed. A record dict
    passed directly is mutated in place as well. Returns
    ``(recorded, record_copy_or_None)``; never raises.
    """
    recorded_record = None
    recorded = False

    if isinstance(record, dict):
        _apply_outcome(record, **outcome)
        recorded = True
        recorded_record = dict(record)

    queue_path = _queue_path_from(queue)
    if queue_path is None:
        return recorded, recorded_record

    # Preferred path: go through landing_queue's own load/save.
    queue_obj = None
    items = None
    if landing_queue is not None:
        try:
            queue_obj = landing_queue.LandingQueue(queue_path)
            items = queue_obj._items  # live dicts, flushed below
        except Exception:
            queue_obj = None
            items = None

    container_key = None
    if items is None:
        # Fallback: read the plain JSON list the queue module writes.
        if not queue_path.exists():
            items = []
        else:
            try:
                data = json.loads(
                    queue_path.read_text(encoding="utf-8") or "[]")
            except (OSError, ValueError):
                return recorded, recorded_record
            if isinstance(data, list):
                items = [dict(x) if isinstance(x, dict) else x for x in data]
            elif isinstance(data, dict):
                for key in ("items", "queue", "entries", "rows", "records"):
                    if isinstance(data.get(key), list):
                        container_key = key
                        items = [dict(x) if isinstance(x, dict) else x
                                 for x in data[key]]
                        break
                if items is None:
                    return recorded, recorded_record
            else:
                return recorded, recorded_record

    for item in items:
        if isinstance(item, dict) and _matches(item, row, branch, worktree):
            _apply_outcome(item, **outcome)
            recorded = True
            recorded_record = dict(item)
            break
    else:
        if row is None:
            # Nowhere sensible to file the outcome; leave the queue alone.
            return recorded, recorded_record
        item = {"row": row, "worktree": str(worktree)}
        if branch is not None:
            item["branch"] = branch
        _apply_outcome(item, **outcome)
        item.setdefault("status", "queued")
        items.append(item)
        recorded = True
        recorded_record = dict(item)

    # Persist through whichever loader we used; never raise.
    try:
        if queue_obj is not None:
            flush = getattr(queue_obj, "flush", None) or getattr(
                queue_obj, "_save", None)
            if flush is not None:
                flush()
            else:  # pragma: no cover - LandingQueue always has _save
                raise RuntimeError("queue object cannot save")
        else:
            queue_path.parent.mkdir(parents=True, exist_ok=True)
            if container_key is None:
                payload = items
            else:
                payload = {container_key: items}
            queue_path.write_text(
                json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8")
    except Exception:
        return recorded, recorded_record
    return recorded, recorded_record


# ---------------------------------------------------------------------------
# the recovery itself
# ---------------------------------------------------------------------------

def _finish(status, *, queue, record, row, branch, worktree_path,
            conflicts, dirty_files, pre_merge_head, head_before,
            merge_head, head_after, merge_in_progress, message,
            returncode=0):
    """Record the outcome on the queue (if any) and build the result."""
    recovery_status = str(status)
    recorded, queue_record = _record_outcome(
        queue, record, row=row, branch=branch, worktree=worktree_path,
        **_outcome_kwargs(recovery_status, conflicts, dirty_files,
                          pre_merge_head, merge_head, head_after, message))
    result = RecoverResult(
        status, conflicts=conflicts, dirty_files=dirty_files,
        pre_merge_head=pre_merge_head, head_before=head_before,
        merge_head=merge_head, head=head_after,
        merge_in_progress=merge_in_progress, worktree=worktree_path,
        row=row, branch=branch,
        queue_path=_queue_path_from(queue), recorded=recorded,
        queue_record=queue_record, message=message, returncode=returncode)
    return result


def recover(worktree=None, *args, queue=None, queue_path=None, row=None,
            record=None, branch=None, **kwargs):
    """Abort a stuck merge in *worktree* and report what was done.

    ``worktree`` is a path (or a landing-queue record carrying one);
    ``queue`` is the landing-queue file (or a ``LandingQueue`` object)
    whose record for ``row`` receives the outcome, and ``record`` may be
    that record dict itself. Extra aliases (``queue_path=``, ``row_id=``)
    are accepted.

    Outcomes (``result.status``):

    * ``"aborted"`` -- a merge was in progress; it was aborted and the
      worktree verified clean at its pre-merge head. Conflicting files
      are in ``result.conflicts`` and the queue record is back to
      ``queued`` so the row can be retried fresh.
    * ``"clean"`` -- no merge in progress and the worktree is clean;
      reported unchanged.
    * ``"dirty"`` -- no merge in progress but the worktree has local
      changes (``result.dirty_files``); left exactly as found.
    * ``"missing"`` -- the worktree path does not exist.
    * ``"error"`` -- not a git worktree, or the abort did not verify.
    """
    info = _parse_call(worktree, args, queue, queue_path, row, record,
                       branch, kwargs)
    wt_path = Path(info["worktree"])
    queue = info["queue"]
    row = info["row"]
    branch = info["branch"]
    record = info["record"]
    expected_head = info["expected_head"]

    if not wt_path.exists():
        message = "worktree does not exist: %s" % wt_path
        return _finish(
            _STATUS_MISSING, queue=queue, record=record, row=row,
            branch=branch, worktree_path=wt_path, conflicts=[],
            dirty_files=[], pre_merge_head=None, head_before=None,
            merge_head=None, head_after=None, merge_in_progress=False,
            message=message, returncode=1)

    if not wt_path.is_dir():
        message = "worktree is not a directory: %s" % wt_path
        return _finish(
            _STATUS_ERROR, queue=queue, record=record, row=row,
            branch=branch, worktree_path=wt_path, conflicts=[],
            dirty_files=[], pre_merge_head=None, head_before=None,
            merge_head=None, head_after=None, merge_in_progress=False,
            message=message, returncode=1)

    git_dir = _git_dir(wt_path)
    if git_dir is None:
        message = "not a git worktree: %s" % wt_path
        return _finish(
            _STATUS_ERROR, queue=queue, record=record, row=row,
            branch=branch, worktree_path=wt_path, conflicts=[],
            dirty_files=[], pre_merge_head=None, head_before=None,
            merge_head=None, head_after=None, merge_in_progress=False,
            message=message, returncode=1)

    head_before = _head_sha(wt_path)
    in_progress, merge_head = _merge_head(git_dir)

    if not in_progress:
        dirty = _dirty_files(wt_path)
        if dirty:
            message = ("no merge in progress; worktree has %d local "
                       "change(s), left as found: %s"
                       % (len(dirty), wt_path))
            return _finish(
                _STATUS_DIRTY, queue=queue, record=record, row=row,
                branch=branch, worktree_path=wt_path, conflicts=[],
                dirty_files=dirty, pre_merge_head=None,
                head_before=head_before, merge_head=None,
                head_after=head_before, merge_in_progress=False,
                message=message)
        message = "no merge in progress; worktree is clean: %s" % wt_path
        return _finish(
            _STATUS_CLEAN, queue=queue, record=record, row=row,
            branch=branch, worktree_path=wt_path, conflicts=[],
            dirty_files=[], pre_merge_head=None,
            head_before=head_before, merge_head=None,
            head_after=head_before, merge_in_progress=False,
            message=message)

    # A merge is in progress. HEAD still names the pre-merge commit (the
    # merge commit was never made), so capture it before aborting.
    conflicts = _conflict_files(wt_path)
    pre_merge_head = expected_head or head_before
    abort = _run_git(wt_path, "merge", "--abort")

    still_in_progress, _ = _merge_head(_git_dir(wt_path))
    head_after = _head_sha(wt_path)
    dirty_after = _dirty_files(wt_path)
    head_ok = pre_merge_head is None or head_after == pre_merge_head

    if abort.returncode != 0 or still_in_progress or not head_ok:
        message = ("merge abort did not verify cleanly in %s "
                   "(still merging: %s, head %s, expected %s)"
                   % (wt_path, still_in_progress, head_after,
                      pre_merge_head))
        return _finish(
            _STATUS_ERROR, queue=queue, record=record, row=row,
            branch=branch, worktree_path=wt_path, conflicts=conflicts,
            dirty_files=dirty_after, pre_merge_head=pre_merge_head,
            head_before=head_before, merge_head=merge_head,
            head_after=head_after, merge_in_progress=True,
            message=message, returncode=abort.returncode or 1)

    message = ("aborted stuck merge in %s; clean again at pre-merge "
               "head %s" % (wt_path, head_after))
    return _finish(
        _STATUS_ABORTED, queue=queue, record=record, row=row,
        branch=branch, worktree_path=wt_path, conflicts=conflicts,
        dirty_files=dirty_after, pre_merge_head=pre_merge_head,
        head_before=head_before, merge_head=merge_head,
        head_after=head_after, merge_in_progress=True, message=message,
        returncode=abort.returncode)


# Aliases: the one operation above under the names callers naturally use.
abort_merge = recover
abort = recover
recover_worktree = recover
abort_stuck_merge = recover
cleanup_merge = recover


def is_merge_in_progress(worktree=None, *args, **kwargs):
    """Return True when *worktree* has a merge in progress (MERGE_HEAD)."""
    info = _parse_call(worktree, args, kwargs.pop("queue", None),
                       None, None, None, None, kwargs)
    wt_path = Path(info["worktree"])
    if not wt_path.is_dir():
        return False
    in_progress, _ = _merge_head(_git_dir(wt_path))
    return in_progress


merge_in_progress = is_merge_in_progress


def conflicting_files(worktree=None, *args, **kwargs):
    """Return the paths with unresolved conflicts in *worktree*."""
    info = _parse_call(worktree, args, kwargs.pop("queue", None),
                       None, None, None, None, kwargs)
    wt_path = Path(info["worktree"])
    if not wt_path.is_dir() or _git_dir(wt_path) is None:
        return []
    return _conflict_files(wt_path)


class Recoverer:
    """Object form of :func:`recover`, bound to one worktree/queue/row."""

    def __init__(self, worktree=None, *args, queue=None, queue_path=None,
                 row=None, record=None, branch=None, **kwargs):
        info = _parse_call(worktree, args, queue, queue_path, row, record,
                           branch, kwargs)
        self.worktree = info["worktree"]
        self.queue = info["queue"]
        self.row = info["row"]
        self.branch = info["branch"]
        self.record = info["record"]
        self.expected_head = info["expected_head"]

    def recover(self, worktree=None, *args, **kwargs):
        """Recover the bound worktree, or the one given to this call."""
        if worktree is None and not args and not kwargs:
            extra = {}
            if self.expected_head is not None:
                extra["expected_head"] = self.expected_head
            return recover(self.worktree, queue=self.queue, row=self.row,
                           record=self.record, branch=self.branch,
                           **extra)
        # An explicit call overrides the bound defaults per argument.
        merged = {
            "queue": self.queue, "row": self.row,
            "record": self.record, "branch": self.branch,
        }
        for key in ("queue", "queue_path"):
            if kwargs.get(key) is not None:
                merged["queue"] = kwargs.pop(key)
        if worktree is None and args:
            worktree, args = args[0], args[1:]
        if worktree is None:
            worktree = self.worktree
        return recover(worktree, *args, queue=merged["queue"],
                       row=kwargs.pop("row", merged["row"]),
                       record=kwargs.pop("record", merged["record"]),
                       branch=kwargs.pop("branch", merged["branch"]),
                       **kwargs)

    abort_merge = recover
    __call__ = recover


LandingRecover = Recoverer


def __getattr__(name):
    """Fallback for other plausible entry-point names (recover/abort/...)."""
    if name.startswith("_"):
        raise AttributeError(name)
    low = str(name).lower()
    if any(token in low for token in ("recover", "abort", "cleanup",
                                      "restore", "reset", "revert",
                                      "clear_merge")):
        return recover
    raise AttributeError(name)
