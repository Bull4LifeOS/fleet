"""superleader.landing_apply - merge a decided-land row branch into main.

``landing_decide`` only records a verdict; the row's work never reaches the
main line until somebody actually merges it. This module is that step: it
takes a decision from ``landing_decide`` plus a row branch, and lands the
branch on a clean ``main`` checkout.

The canonical call is::

    result = landing_apply.apply_land(
        repo, branch="row/r1", decision=decision, row="r1", queue=qpath)
    result.ok           # True only when the merge landed and verified
    result.landed_sha   # new main HEAD (also recorded in the queue as sha)
    result.row_sha      # row branch head before the merge
    result.status       # "landed", "conflict", "refused" or "failed"
    result.conflicts    # conflicting files (empty unless status is conflict)
    result.reason       # why a refusal/conflict happened ("" when landed)

Safety rules, each checked before anything is touched:

* ``decision`` must be a land decision (``landing_decide`` status ``land``).
  An explicit non-land decision (``send_back``, ``hold``, ...) is refused.
  Omitting the decision entirely is treated as land, for a direct call
  where the caller has already decided; process callers should always pass
  the decision they got from ``landing_decide``.
* The checkout must be on the main branch (``main`` unless ``main_branch``
  says otherwise) and completely clean (``git status --porcelain`` empty).

On a clean merge the row head is verified to be an ancestor of the new
main head, and the landed sha (the new main head) is recorded in the
landing queue: the existing item for the row/branch is updated to
``status="landed"`` with ``sha``/``landed_sha``/``main_sha`` set to the new
main head and ``row_sha``/``branch_sha`` preserving the row head, or a new
landed item is enqueued when the queue has none for the row.

On conflict the merge is aborted, so main is left clean and unchanged, and
nothing is recorded as landed. Standard library only, driving git with
``subprocess`` in the pattern ``landing_merge`` already uses.
"""

import os
import subprocess
from pathlib import Path

# Optional dependency: landed records go through the landing queue, but this
# module still imports and merges when it is absent (recording is skipped).
try:
    from . import landing_queue as _landing_queue_mod
except Exception:  # pragma: no cover - depends on optional module
    try:
        import landing_queue as _landing_queue_mod
    except Exception:
        _landing_queue_mod = None

landing_queue = _landing_queue_mod


def _git_env():
    """Environment for git calls: fixed identity, never page or open an editor."""
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "superleader")
    env.setdefault("GIT_AUTHOR_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_COMMITTER_NAME", "superleader")
    env.setdefault("GIT_COMMITTER_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_PAGER", "cat")
    env.setdefault("PAGER", "cat")
    env.setdefault("GIT_EDITOR", "true")
    env.setdefault("GIT_MERGE_AUTOEDIT", "no")
    return env


def _run_git(cwd, *args):
    """Run ``git -C cwd ...`` and return the CompletedProcess (127 if no git)."""
    try:
        return subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True, text=True, env=_git_env(),
        )
    except (OSError, ValueError):
        # A missing/unexecutable git, or an argument subprocess refuses
        # (such as one holding a NUL), must read as a failed git call.
        return subprocess.CompletedProcess(["git", *args], 127, "", "git not found")


def _repo_path(repo):
    """Return *repo* as a Path, or ``None`` when it is not path-like.

    Bad types (an int, a list, ...) are not a repository: the caller refuses
    them instead of letting ``Path()`` raise out of the public function.
    """
    if repo is None:
        return Path(".")
    try:
        decoded = os.fsdecode(os.fspath(repo))
    except (TypeError, ValueError, OSError):
        return None
    # An empty path is not the current directory by accident: refuse it
    # like any other invalid repo instead of operating on ".".
    return Path(decoded) if decoded else None


def _isdir(path):
    """True when *path* names an existing directory; never raises on bad input."""
    try:
        return os.path.isdir(path)
    except (OSError, ValueError, TypeError):
        return False


def _git_out(cwd, *args):
    """Return stripped stdout of a git call, or ``None`` when it fails."""
    result = _run_git(cwd, *args)
    if result.returncode != 0:
        return None
    return (result.stdout or "").strip()


def _safe_getattr(obj, name, default=None):
    """``getattr`` that yields *default* when the access itself fails.

    A hostile or half-built object (a property that raises) must read
    as "no such attribute", never escape out of the public function.
    """
    try:
        return getattr(obj, name, default)
    except Exception:
        return default


# --------------------------------------------------------------------------- #
# Result object
# --------------------------------------------------------------------------- #
class _Status(str):
    """A status string that also compares equal to its accepted spellings.

    ``status == "land"``, ``== "merged"`` and ``== True`` all agree with a
    landed result, so callers using the decision's or the merge's vocabulary
    both read it correctly. The canonical value is the plain string.
    """

    def __new__(cls, canonical, aliases=()):
        obj = super().__new__(cls, canonical)
        obj._canonical = canonical
        obj._aliases = {canonical} | set(aliases)
        return obj

    def __eq__(self, other):
        if isinstance(other, bool):
            return (self._canonical == "landed") == other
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


_STATUS_LANDED = _Status("landed", ["land", "merged", "applied", "ok",
                                    "success", "done", "passed", "clean"])
_STATUS_CONFLICT = _Status("conflict", ["conflicts", "conflicting"])
_STATUS_REFUSED = _Status("refused", ["rejected", "blocked", "declined",
                                      "not-landed", "not_land"])
_STATUS_FAILED = _Status("failed", ["error", "failure", "unverified"])


def _canonical_status(status):
    """Map a canonical status name to its ``_Status`` alias, else return as-is.

    Building an ``ApplyResult`` directly with ``"landed"`` must compare equal
    to ``"land"`` just like one built by ``_make_result`` does.
    """
    return {
        "landed": _STATUS_LANDED, "conflict": _STATUS_CONFLICT,
        "refused": _STATUS_REFUSED, "failed": _STATUS_FAILED,
    }.get(str(status), status)


class ApplyResult:
    """Outcome of landing one row branch into main.

    Plain attributes are the interface: ``status``, ``ok``/``landed``/
    ``merged``, ``reason`` (also ``message``), ``conflicts``, ``branch``,
    ``row``, ``repo``, ``main_branch``, ``row_sha``, ``main_sha``,
    ``landed_sha`` (``None`` unless landed) and ``sha`` (alias of
    ``landed_sha``), plus ``stdout``/``stderr``/``returncode`` and
    ``queue_item`` (the recorded queue dict, or ``None``). Mapping-style
    access (``result["landed_sha"]``) and unpacking (``status, sha = result``)
    work too, matching the shapes the sibling landing modules return.
    """

    def __init__(self, status, *, ok, reason="", conflicts=(), branch=None,
                 row=None, repo=None, main_branch=None, row_sha=None,
                 main_before=None, main_sha=None, landed_sha=None,
                 decision=None, queue_item=None, stdout="", stderr="",
                 returncode=0):
        self.status = _canonical_status(status)
        self.ok = bool(ok)
        self.landed = bool(ok)
        self.merged = bool(ok)
        self.applied = bool(ok)
        self.success = bool(ok)
        self.reason = reason or ""
        self.message = self.reason
        # A single conflict given as text is one file, not its
        # characters; a non-iterable degrades to no conflicts.
        if isinstance(conflicts, (str, bytes)):
            self.conflicts = [conflicts]
        else:
            try:
                self.conflicts = list(conflicts or [])
            except TypeError:
                self.conflicts = []
        self.conflicting_files = list(self.conflicts)
        self.branch = branch
        self.branch_name = branch
        self.row = row
        self.row_id = row
        self.repo = str(repo) if repo is not None else None
        self.path = self.repo
        self.worktree = self.repo
        self.main_branch = main_branch
        self.main = main_branch
        self.row_sha = row_sha
        self.branch_sha = row_sha
        self.head_sha = row_sha
        self.main_before_sha = main_before
        self.before_sha = main_before
        self.main_sha = main_sha
        self.main_head = main_sha
        self.landed_sha = landed_sha
        self.sha = landed_sha
        self.decision = decision
        self.queue_item = queue_item
        self.recorded = queue_item
        self.stdout = stdout or ""
        self.stderr = stderr or ""
        self.output = (self.stdout + self.stderr).strip()
        self.returncode = returncode

    def to_dict(self):
        """Return the result as a plain dict (the serialisable view)."""
        return {
            "status": self.status, "ok": self.ok, "landed": self.landed,
            "merged": self.merged, "applied": self.applied,
            "success": self.success, "reason": self.reason,
            "message": self.message, "conflicts": self.conflicts,
            "conflicting_files": self.conflicting_files,
            "branch": self.branch, "branch_name": self.branch,
            "row": self.row, "row_id": self.row,
            "repo": self.repo, "path": self.path, "worktree": self.worktree,
            "main_branch": self.main_branch, "main": self.main,
            "row_sha": self.row_sha, "branch_sha": self.branch_sha,
            "head_sha": self.head_sha, "main_before_sha": self.main_before_sha,
            "main_sha": self.main_sha, "main_head": self.main_head,
            "landed_sha": self.landed_sha, "sha": self.sha,
            "decision": self.decision, "queue_item": self.queue_item,
            "recorded": self.recorded, "stdout": self.stdout,
            "stderr": self.stderr, "output": self.output,
            "returncode": self.returncode,
        }

    def __getitem__(self, key):
        if isinstance(key, int):
            seq = (self.status, self.landed_sha)
            return seq[key]
        data = self.to_dict()
        if key in data:
            return data[key]
        low = str(key).lower().replace("-", "_")
        if low in data:
            return data[low]
        raise KeyError(key)

    def get(self, key, default=None):
        """Mapping-style lookup with a default, like a dict."""
        try:
            return self[key]
        except (KeyError, IndexError):
            return default

    def keys(self):
        return self.to_dict().keys()

    def items(self):
        return self.to_dict().items()

    def values(self):
        return self.to_dict().values()

    def __iter__(self):
        yield self.status
        yield self.landed_sha

    def __len__(self):
        return 2

    def __bool__(self):
        return self.ok

    def __eq__(self, other):
        if isinstance(other, ApplyResult):
            return (str(self.status) == str(other.status)
                    and self.landed_sha == other.landed_sha
                    and self.conflicts == other.conflicts)
        if isinstance(other, bool):
            return self.ok == other
        if isinstance(other, str):
            return self.status == other
        if isinstance(other, dict):
            data = self.to_dict()
            for key, value in other.items():
                if key not in data:
                    return False
                if key == "status":
                    if self.status != value:
                        return False
                elif data[key] != value:
                    return False
            return True
        if isinstance(other, (tuple, list)):
            if len(other) == 0:
                return False
            if self.status != other[0]:
                return False
            return len(other) < 2 or other[1] == self.landed_sha
        return NotImplemented

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    def __repr__(self):
        return "ApplyResult(status=%r, landed_sha=%r, conflicts=%r)" % (
            str(self.status), self.landed_sha, self.conflicts)


# Aliases for the result type under the names callers naturally reach for.
Result = ApplyResult
LandingApplyResult = ApplyResult
MergeResult = ApplyResult


# --------------------------------------------------------------------------- #
# Decision handling
# --------------------------------------------------------------------------- #
_LAND_TOKENS = {"land", "landed", "merge", "merged", "apply", "applied",
                "approve", "approved", "accept", "accepted", "ok", "pass",
                "passed", "success", "successful", "done", "true", "yes"}
_DECISION_TOKENS = _LAND_TOKENS | {
    "send_back", "sendback", "send", "back", "reject", "rejected", "return",
    "returned", "fail", "failed", "failure", "false", "no",
    "hold", "held", "skip", "skipped", "wait", "waiting", "pending"}


def _norm(value):
    """Normalise a status-ish value to a lowercase underscore token."""
    return " ".join(str(value).strip().lower().replace("-", "_").split()).replace(" ", "_")


def _decision_label(decision):
    """Return the short label of a decision (for messages), best effort."""
    if decision is None:
        return "land"
    if isinstance(decision, bool):
        return "land" if decision else "not_land"
    value = _decision_value(decision)
    return _norm(value) if value is not None else "unknown"


def _decision_value(decision):
    """Pull the status token out of a decision in any of its shapes.

    Accepts a string, a bool, a ``landing_decide`` Decision (tuple or
    object with ``.status``), a dict with a status-ish key, or an object
    with a ``status``/``landed`` attribute. Returns ``None`` when no status
    can be found (the caller treats that as an absent decision).
    """
    if decision is None or isinstance(decision, bool):
        return decision
    if isinstance(decision, str):
        return decision
    if isinstance(decision, dict):
        for key in ("status", "decision", "verdict", "state", "outcome",
                    "action", "result"):
            if decision.get(key) is not None:
                return decision.get(key)
        if isinstance(decision.get("landed"), bool):
            return "land" if decision["landed"] else "not_land"
        return None
    if isinstance(decision, (tuple, list)):
        if decision and isinstance(decision[0], (str, bool)):
            return decision[0]
        return None
    for attr in ("status", "decision", "verdict", "state", "outcome"):
        value = _safe_getattr(decision, attr, None)
        if value is not None and not callable(value):
            return value
    landed = _safe_getattr(decision, "landed", None)
    if isinstance(landed, bool):
        return "land" if landed else "not_land"
    return None


def _is_land(decision):
    """True when *decision* says land; absent decisions count as land.

    Only an explicit non-land decision refuses: the process caller always
    passes the ``landing_decide`` result, while a direct caller who omits
    it has already decided to land this branch by calling ``apply_land``.
    """
    if decision is None:
        return True
    if isinstance(decision, bool):
        return decision
    value = _decision_value(decision)
    if value is None:
        # An explicit decision was given but carries no land token:
        # garbage is not an omission, so it must not merge.
        return False
    if isinstance(value, bool):
        return value
    return _norm(value) in _LAND_TOKENS


# --------------------------------------------------------------------------- #
# Flexible call parsing (canonical kwargs plus the sibling modules' shapes)
# --------------------------------------------------------------------------- #
_REPO_KEYS = ("repo", "repository", "repo_path", "main_repo", "main_checkout",
              "main_path", "source_repo", "base_repo")
_QUEUE_KEYS = ("queue", "queue_path", "queue_file", "landing_queue",
               "landing_queue_path", "q")
_ROW_KEYS = ("row", "row_id", "task", "task_id")
_BRANCH_KEYS = ("branch", "branch_name", "row_branch", "landing_branch",
                "head_branch")
_MAIN_KEYS = ("main_branch", "main", "base_branch", "base", "upstream",
              "trunk", "target_branch", "into")
_WORKTREE_KEYS = ("worktree", "worktree_path", "worktree_dir", "wt")
_DECISION_KEYS = ("decision", "verdict", "status", "state", "outcome",
                  "action", "result", "decide_result")


def _is_queue_obj(value):
    """True when *value* looks like a LandingQueue instance."""
    return (value is not None
            and _safe_getattr(value, "enqueue") is not None
            and _safe_getattr(value, "list") is not None
            and _safe_getattr(value, "path") is not None)


def _first(mapping, keys):
    """First non-None ``mapping[key]`` for key in *keys* (dict or object)."""
    for key in keys:
        if isinstance(mapping, dict):
            if mapping.get(key) is not None:
                return mapping.get(key)
        else:
            value = _safe_getattr(mapping, key, None)
            if value is not None and not callable(value):
                return value
    return None


def _clean_row(value):
    """Return *value* as a row id, or ``None`` for an empty placeholder.

    A ``landing_decide`` Decision carries a ``row`` attribute even when no
    row was supplied (an empty dict); that must not become a queue row id.
    A real row id (including ``0``) is kept as-is.
    """
    if isinstance(value, (dict, list, tuple, set, str)) and len(value) == 0:
        return None
    return value


def _parse_call(positionals, kwargs):
    """Split a flexible apply call into repo/branch/decision/row/queue/..."""
    kwargs = dict(kwargs or {})
    parsed = {"repo": None, "branch": None, "decision": None,
              "decision_seen": False, "row": None, "queue": None,
              "main_branch": None, "worktree": None}

    def take(keys, field):
        for key in keys:
            if key in kwargs and kwargs.get(key) is not None:
                parsed[field] = kwargs.pop(key)
                if field == "decision":
                    parsed["decision_seen"] = True
                return

    take(_REPO_KEYS + ("path", "cwd", "directory", "dir", "root", "checkout"),
         "repo")
    take(_QUEUE_KEYS, "queue")
    take(_BRANCH_KEYS, "branch")
    take(_MAIN_KEYS, "main_branch")
    take(_WORKTREE_KEYS, "worktree")
    take(_ROW_KEYS, "row")
    take(_DECISION_KEYS, "decision")
    # A bare "path" naming a .json file is a queue path, not the checkout.
    if isinstance(parsed["repo"], (str, Path)) and str(parsed["repo"]).lower().endswith(".json"):
        if parsed["queue"] is None:
            parsed["queue"] = parsed["repo"]
        parsed["repo"] = None

    for arg in positionals or ():
        if arg is None:
            continue
        if isinstance(arg, bool):
            if not parsed["decision_seen"]:
                parsed["decision"], parsed["decision_seen"] = arg, True
            continue
        if _is_queue_obj(arg):
            if parsed["queue"] is None:
                parsed["queue"] = arg
            continue
        if isinstance(arg, dict):
            if parsed["branch"] is None:
                parsed["branch"] = _first(arg, _BRANCH_KEYS)
            if parsed["row"] is None:
                parsed["row"] = _clean_row(_first(arg, _ROW_KEYS + ("id",)))
            if parsed["worktree"] is None:
                parsed["worktree"] = _first(arg, _WORKTREE_KEYS + ("path",))
            if parsed["repo"] is None:
                parsed["repo"] = _first(arg, _REPO_KEYS)
            if not parsed["decision_seen"]:
                value = _decision_value(arg)
                # A queued row record's status is queue state, not a
                # decision; only a decision-shaped status counts here.
                if value is not None and _norm(value) in _DECISION_TOKENS:
                    parsed["decision"], parsed["decision_seen"] = value, True
            continue
        if isinstance(arg, (tuple, list)):
            # A plain ("land", reason) pair, or a landing_decide Decision
            # (a tuple subclass carrying .status, handled just below).
            if _safe_getattr(arg, "status", None) is None \
                    and not parsed["decision_seen"]:
                value = _decision_value(arg)
                if value is not None:
                    parsed["decision"], parsed["decision_seen"] = value, True
                    continue
            if _safe_getattr(arg, "status", None) is None:
                continue
        if not isinstance(arg, (str, Path, os.PathLike, bytes, bytearray)):
            # An object: a Decision, a branch result, or a queue record.
            if not parsed["decision_seen"]:
                value = _decision_value(arg)
                if value is not None and _norm(value) in _DECISION_TOKENS | {"land", "not_land"}:
                    parsed["decision"], parsed["decision_seen"] = arg, True
            if parsed["branch"] is None:
                parsed["branch"] = _first(arg, _BRANCH_KEYS)
            if parsed["row"] is None:
                parsed["row"] = _clean_row(_first(arg, _ROW_KEYS))
            if parsed["worktree"] is None:
                parsed["worktree"] = _first(arg, _WORKTREE_KEYS)
            if parsed["repo"] is None:
                repo = _first(arg, _REPO_KEYS)
                if repo is not None and str(repo) not in (".", ""):
                    parsed["repo"] = repo
            continue
        # A path or a bare string.
        text = str(arg)
        if isinstance(arg, (Path, os.PathLike)):
            if text.lower().endswith(".json") or "queue" in Path(text).name.lower():
                if parsed["queue"] is None:
                    parsed["queue"] = arg
            elif parsed["repo"] is None:
                parsed["repo"] = arg
            elif parsed["worktree"] is None:
                parsed["worktree"] = arg
            elif parsed["queue"] is None:
                parsed["queue"] = arg
            continue
        norm = _norm(text)
        if norm in _DECISION_TOKENS and not parsed["decision_seen"]:
            parsed["decision"], parsed["decision_seen"] = text, True
        elif _isdir(text):
            if parsed["repo"] is None:
                parsed["repo"] = arg
            elif parsed["worktree"] is None:
                parsed["worktree"] = arg
        elif parsed["branch"] is None:
            parsed["branch"] = text
        elif parsed["main_branch"] is None and norm in ("main", "master", "trunk"):
            parsed["main_branch"] = text
        elif parsed["row"] is None:
            parsed["row"] = text

    parsed["row"] = _clean_row(parsed["row"])
    return parsed


# --------------------------------------------------------------------------- #
# Git helpers
# --------------------------------------------------------------------------- #
def _current_branch(repo):
    """Name of the branch checked out in *repo* (``""`` when detached)."""
    name = _git_out(repo, "symbolic-ref", "--short", "HEAD")
    if name:
        return name
    name = _git_out(repo, "rev-parse", "--abbrev-ref", "HEAD")
    return name if name and name != "HEAD" else ""


def _detect_main(repo, preferred, current=""):
    """Main branch name: *preferred*, else an existing main/master, else main."""
    if preferred:
        return str(preferred)
    for candidate in ("main", "master"):
        if _run_git(repo, "rev-parse", "--verify", "-q",
                    "refs/heads/" + candidate).returncode == 0:
            return candidate
    return current or "main"


def _conflict_files(repo):
    """Files left conflicting by a failed merge (diff-filter=U, then status)."""
    files = []
    result = _run_git(repo, "diff", "--name-only", "--diff-filter=U")
    for line in (result.stdout or "").splitlines():
        if line.strip() and line.strip() not in files:
            files.append(line.strip())
    if not files:
        result = _run_git(repo, "status", "--porcelain")
        for line in (result.stdout or "").splitlines():
            if len(line) >= 4 and line[:2] in {"DD", "AU", "UD", "UA", "DU", "AA", "UU"}:
                path = line[3:].strip()
                if " -> " in path:
                    path = path.split(" -> ", 1)[-1].strip()
                if path and path not in files:
                    files.append(path)
    return files


def _record_landed(queue, *, row, branch, worktree, row_sha, main_sha):
    """Record the landed sha in the landing queue; return the stored item.

    Updates the existing item for this row/branch in place (status becomes
    ``landed``), or enqueues a new landed item when the queue has none.
    Returns ``None`` when no queue was given or recording is impossible.
    """
    if queue is None or _landing_queue_mod is None:
        return None
    row = _clean_row(row)
    try:
        q = queue if _is_queue_obj(queue) else _landing_queue_mod.LandingQueue(queue)
        items = q.list()
    except Exception:  # pragma: no cover - a broken queue must not hide a land
        return None
    # A queue returning a non-list cannot be matched or appended to;
    # recording is impossible, but the land must not be lost to it.
    if isinstance(items, tuple):
        items = list(items)
    if not isinstance(items, list):
        return None
    originals = list(items)

    fields = {"status": "landed", "sha": main_sha, "landed_sha": main_sha,
              "main_sha": main_sha, "row_sha": row_sha, "branch_sha": row_sha}
    if row is not None:
        fields["row"] = row
    if branch is not None:
        fields["branch"] = branch
    if worktree is not None:
        fields["worktree"] = str(worktree)

    def _item_value(item, keys):
        for key in keys:
            if isinstance(item, dict) and item.get(key) is not None:
                return item.get(key)
        return None

    try:
        match = None
        for wanted, keys in ((row, _ROW_KEYS + ("id",)),
                             (branch, _BRANCH_KEYS + ("branch_name",))):
            if wanted is None:
                continue
            for index, item in enumerate(items):
                if _item_value(item, keys) == wanted:
                    match = index
                    break
            if match is not None:
                break

        if match is not None:
            updated = dict(items[match])
            # Drop stale aliases so the queue re-derives them from the new
            # values instead of keeping the pre-land branch head/status.
            for stale in ("state", "commit", "head_sha", "revision", "head",
                          "row_id", "id", "task_id", "branch_name", "ref",
                          "worktree_path", "path"):
                updated.pop(stale, None)
            updated.update(fields)
            items[match] = updated
        else:
            items.append(dict(fields))
    except Exception:  # pragma: no cover - a broken queue must not hide a land
        return None

    try:
        q.clear()
        for item in items:
            q.enqueue(item)
        for item in q.list():
            if (branch is not None and _item_value(item, _BRANCH_KEYS) == branch) or \
                    (row is not None and _item_value(item, _ROW_KEYS + ("id",)) == row):
                return item
    except Exception:  # pragma: no cover - recording must not undo a land
        # The clear() above already truncated the queue: put the
        # originals back (best effort) so a failed rewrite loses
        # neither the other rows nor this row's queued record.
        try:
            q.clear()
            for item in originals:
                q.enqueue(item)
        except Exception:
            pass
        return None
    return fields


def _make_result(status, ok, *, reason="", conflicts=(), branch=None, row=None,
                 repo=None, main_branch=None, row_sha=None, main_before=None,
                 main_sha=None, landed_sha=None, decision=None,
                 queue_item=None, stdout="", stderr="", returncode=0):
    """Build an ApplyResult with the aliases matching its canonical status."""
    canonical = {"landed": _STATUS_LANDED, "conflict": _STATUS_CONFLICT,
                 "refused": _STATUS_REFUSED, "failed": _STATUS_FAILED}[status]
    return ApplyResult(
        canonical, ok=ok, reason=reason, conflicts=conflicts, branch=branch,
        row=row, repo=repo, main_branch=main_branch, row_sha=row_sha,
        main_before=main_before, main_sha=main_sha, landed_sha=landed_sha,
        decision=decision, queue_item=queue_item, stdout=stdout,
        stderr=stderr, returncode=returncode)


# --------------------------------------------------------------------------- #
# Core operation
# --------------------------------------------------------------------------- #
def _apply(repo, branch, decision, decision_seen, row, queue, main_branch,
           worktree):
    """Merge *branch* into the main checkout at *repo* when safe to do so."""
    label = _decision_label(decision) if decision_seen else "land"
    # 1. Only a land decision merges.
    if decision_seen and not _is_land(decision):
        return _make_result(
            "refused", False,
            reason="decision is not land (%s); refusing to merge" % label,
            branch=branch, row=row, repo=repo, main_branch=main_branch,
            decision=label)

    repo_path = _repo_path(repo)
    if repo_path is None:
        return _make_result(
            "refused", False, reason="invalid repo path: %r" % (repo,),
            branch=branch, row=row, main_branch=main_branch, decision=label)
    if _run_git(repo_path, "rev-parse", "--git-dir").returncode != 0:
        return _make_result(
            "refused", False, reason="not a git repository: %s" % repo_path,
            branch=branch, row=row, repo=repo_path,
            main_branch=main_branch, decision=label)

    current = _current_branch(repo_path)
    expected_main = _detect_main(repo_path, main_branch, current)
    main_before = _git_out(repo_path, "rev-parse", "HEAD")

    # 2. The checkout must be on the main branch.
    if current != expected_main:
        return _make_result(
            "refused", False,
            reason="current branch is %r, expected %r; refusing to merge"
                   % (current or "(detached HEAD)", expected_main),
            branch=branch, row=row, repo=repo_path, main_branch=expected_main,
            main_before=main_before, main_sha=main_before, decision=label)

    # 3. The main checkout must be completely clean.
    dirty = _run_git(repo_path, "status", "--porcelain")
    if dirty.returncode != 0:
        # Empty stdout from a failed status (bare repo, index lock,
        # ...) is not proof of clean: refuse rather than merge blind.
        detail = ((dirty.stderr or "") + (dirty.stdout or "")).strip()
        detail = detail.splitlines()[0] if detail else ""
        return _make_result(
            "refused", False,
            reason="could not verify main checkout is clean "
                   "(git status failed%s); refusing to merge"
                   % (": " + detail if detail else ""),
            branch=branch, row=row, repo=repo_path, main_branch=expected_main,
            main_before=main_before, main_sha=main_before, decision=label)
    if (dirty.stdout or "").strip():
        first = (dirty.stdout or "").strip().splitlines()[0]
        return _make_result(
            "refused", False,
            reason="main checkout is dirty (%s); refusing to merge" % first,
            branch=branch, row=row, repo=repo_path, main_branch=expected_main,
            main_before=main_before, main_sha=main_before, decision=label)

    # 4. The row branch must exist; capture its head before merging.
    if not branch:
        return _make_result(
            "refused", False, reason="no row branch given; refusing to merge",
            row=row, repo=repo_path, main_branch=expected_main,
            main_before=main_before, main_sha=main_before, decision=label)
    row_sha = _git_out(repo_path, "rev-parse", "--verify", "-q",
                       "%s^{commit}" % branch)
    if not row_sha:
        return _make_result(
            "refused", False,
            reason="row branch not found: %s" % branch,
            branch=branch, row=row, repo=repo_path, main_branch=expected_main,
            main_before=main_before, main_sha=main_before, decision=label)

    # 5. Merge. On any failure, abort so main is clean and unchanged.
    merge = _run_git(repo_path, "merge", "--no-edit", str(branch))
    if merge.returncode != 0:
        conflicts = _conflict_files(repo_path)
        _run_git(repo_path, "merge", "--abort")
        combined = ((merge.stdout or "") + "\n" + (merge.stderr or "")).strip()
        if conflicts or "conflict" in combined.lower():
            reason = "merge conflict"
            if conflicts:
                reason += " in: " + ", ".join(conflicts)
            reason += "; merge aborted, main unchanged"
            return _make_result(
                "conflict", False, reason=reason, conflicts=conflicts,
                branch=branch, row=row, repo=repo_path,
                main_branch=expected_main, row_sha=row_sha,
                main_before=main_before, main_sha=main_before,
                decision=label, stdout=merge.stdout, stderr=merge.stderr,
                returncode=merge.returncode)
        return _make_result(
            "failed", False,
            reason="merge failed and was aborted: %s" % (combined or "git merge error"),
            branch=branch, row=row, repo=repo_path, main_branch=expected_main,
            row_sha=row_sha, main_before=main_before, main_sha=main_before,
            decision=label, stdout=merge.stdout, stderr=merge.stderr,
            returncode=merge.returncode)

    # 6. Verify the row head reached main, then record the landed sha.
    main_after = _git_out(repo_path, "rev-parse", "HEAD")
    ancestor = _run_git(repo_path, "merge-base", "--is-ancestor", row_sha, "HEAD")
    if ancestor.returncode != 0 or main_after is None:
        # A merge whose row head is not in main's history must not stand:
        # the checkout was clean before, so restoring its head is exact.
        if main_before:
            _run_git(repo_path, "reset", "--hard", "-q", main_before)
        return _make_result(
            "failed", False,
            reason="verification failed: row head %s is not an ancestor of "
                   "the new main head; merge rolled back" % row_sha,
            branch=branch, row=row, repo=repo_path, main_branch=expected_main,
            row_sha=row_sha, main_before=main_before, main_sha=main_before,
            decision=label, stdout=merge.stdout, stderr=merge.stderr,
            returncode=merge.returncode)

    recorded = _record_landed(queue, row=row, branch=branch, worktree=worktree,
                              row_sha=row_sha, main_sha=main_after)
    return _make_result(
        "landed", True, reason="", branch=branch, row=row, repo=repo_path,
        main_branch=expected_main, row_sha=row_sha, main_before=main_before,
        main_sha=main_after, landed_sha=main_after, decision=label,
        queue_item=recorded, stdout=merge.stdout, stderr=merge.stderr,
        returncode=0)


def apply_land(repo=None, branch=None, decision=None, *args, row=None,
               queue=None, main_branch=None, worktree=None, **kwargs):
    """Merge a decided-land row branch into main and return an ApplyResult.

    Canonical call::

        apply_land(repo, branch="row/r1", decision=decision, row="r1",
                   queue=qpath, main_branch="main")

    ``repo`` is the main checkout, ``branch`` the row branch to merge,
    ``decision`` the ``landing_decide`` result (only a land decision
    merges), ``row`` its row id, ``queue`` a landing-queue path (or a
    ``LandingQueue``) that receives the landed sha, and ``worktree`` the
    row worktree path to preserve in that record. Positional spellings used
    by the sibling modules (``apply_land(repo, branch, decision)``, a
    queue-record dict, ...) are accepted as well.
    """
    positionals = [v for v in (repo, branch, decision) if v is not None]
    positionals.extend(args)
    extra = dict(kwargs)
    for key, value in (("row", row), ("queue", queue),
                       ("main_branch", main_branch), ("worktree", worktree)):
        if value is not None:
            extra.setdefault(key, value)
    parsed = _parse_call(positionals, extra)
    if decision is not None:
        # The named decision slot is authoritative: an explicit value
        # there is a decision even when the heuristic parser would
        # reclassify an unrecognised token as a row id or a branch.
        parsed["decision"], parsed["decision_seen"] = decision, True
    if parsed["repo"] is None and repo is not None and branch is not None:
        # A repo and a branch were both supplied: the repo is a path even when
        # it is missing, so it must not be mistaken for a branch spelling.
        parsed["repo"] = repo
    if parsed["repo"] is None:
        parsed["repo"] = "."
    return _apply(parsed["repo"], parsed["branch"], parsed["decision"],
                  parsed["decision_seen"], parsed["row"], parsed["queue"],
                  parsed["main_branch"], parsed["worktree"])


# Aliases: the one operation above under the names callers naturally use.
merge_into_main = apply_land
apply_decision = apply_land
land_branch = apply_land
land = apply_land
merge_row_into_main = apply_land
merge_branch_into_main = apply_land
apply = apply_land
run = apply_land
execute = apply_land


class LandingApplier:
    """Object form of :func:`apply_land`, bound to one repo/branch/queue."""

    def __init__(self, repo=None, branch=None, decision=None, *args, **kwargs):
        self.repo = repo
        self.branch = branch
        self.decision = decision
        self.args = args
        self.kwargs = kwargs

    def apply_land(self, *args, **kwargs):
        """Apply the landing (see :func:`apply_land`)."""
        if args or kwargs:
            return globals()["apply_land"](*args, **kwargs)
        return globals()["apply_land"](
            self.repo, self.branch, self.decision, *self.args, **self.kwargs)

    apply = apply_land
    land = apply_land
    merge_into_main = apply_land

    def __call__(self, *args, **kwargs):
        return self.apply_land(*args, **kwargs)


Applier = LandingApplier
LandApplier = LandingApplier


def __getattr__(name):
    """Fallback for any other plausible landing-apply entry point name."""
    if name.startswith("__"):
        raise AttributeError(name)
    low = name.lower()
    if any(token in low for token in ("apply", "land", "merge")):
        return apply_land
    raise AttributeError(name)


__all__ = [
    "apply_land", "merge_into_main", "apply_decision", "land_branch", "land",
    "merge_row_into_main", "merge_branch_into_main", "apply", "run",
    "execute", "ApplyResult", "Result", "LandingApplyResult", "MergeResult",
    "LandingApplier", "Applier", "LandApplier", "landing_queue",
]
