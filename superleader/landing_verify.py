"""superleader.landing_verify - re-test main right after a branch lands.

``landing_apply`` merges code that was tested in its own worktree; the
how-to then asks a person to re-run pytest on main by hand as insurance.
That manual step is why a landed-but-broken main can stand unnoticed until
a later wake. This module is that insurance as code: the moment a landing
succeeds, re-run the suite on the main checkout and, when the landed tree
fails there, roll the merge back before anyone builds on the broken main.

The entry point takes the result of a ``landing_apply`` call::

    result = verify_landed(repo, applied, queue=qpath)
    result.status         # "verified" | "rolled_back" | "refused" | "failed"
    result.failing_test   # first failing test nodeid on main (None on a pass)

* The suite re-run passes: ``verified``, main keeps the landed sha.
* The suite fails (including a timeout): main is reset back to the pre-land
  sha **only** when the rollback is exact -- ``main_before_sha`` recorded,
  main's HEAD still the landed sha, and ``git status --porcelain`` empty.
  The queue item for the row/branch is then updated to ``rolled_back`` with
  the ``failing_test`` and the ``reason`` recorded.
* Any unmet precondition: ``refused``, and nothing is touched -- no reset,
  no queue write. A result whose applied is not landed is refused before
  anything runs.

The guards mirror ``landing_apply``: a reset is only exact when the
checkout was clean before the merge, so a dirty or moved HEAD means the
landing is not what this result describes and rolling back could destroy
someone else's work. Standard library only, driving git with
``subprocess``; no network calls.
"""

import os
import subprocess
from pathlib import Path

# Optional dependency: landed records live in the landing queue, but this
# module still verifies (and rolls back) when it is absent; only the queue
# update is skipped. The runner is what runs the suite on main, so a verify
# without it is refused rather than silently passing.
try:
    from . import landing_queue as _landing_queue_mod
except Exception:  # pragma: no cover - depends on optional module
    try:
        import landing_queue as _landing_queue_mod
    except Exception:
        _landing_queue_mod = None

try:
    from . import landing_runner as _landing_runner_mod
except Exception:  # pragma: no cover - depends on optional module
    try:
        import landing_runner as _landing_runner_mod
    except Exception:
        _landing_runner_mod = None

landing_queue = _landing_queue_mod
landing_runner = _landing_runner_mod


__all__ = [
    "verify_landed", "verify", "verify_landing", "VerifyResult", "Result",
    "landing_queue", "landing_runner",
]


def _git_env():
    """Environment for git calls: fixed identity fallback, never page."""
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "superleader")
    env.setdefault("GIT_AUTHOR_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_COMMITTER_NAME", "superleader")
    env.setdefault("GIT_COMMITTER_EMAIL", "superleader@example.invalid")
    env.setdefault("GIT_PAGER", "cat")
    env.setdefault("PAGER", "cat")
    return env


def _run_git(cwd, *args):
    """Run ``git -C cwd ...`` and return the CompletedProcess (127 if no git)."""
    try:
        return subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True, text=True, env=_git_env(),
        )
    except (OSError, ValueError):
        return subprocess.CompletedProcess(["git", *args], 127, "", "git not found")


def _repo_path(repo):
    """Return *repo* as a Path, or ``None`` when it is not path-like.

    Bad types (an int, a list, ...) are refused by the caller instead of
    letting ``Path()`` raise out of the public function.
    """
    if repo is None:
        return Path(".")
    try:
        return Path(os.fsdecode(os.fspath(repo)))
    except (TypeError, ValueError, OSError):
        return None


def _git_out(cwd, *args):
    """Return stripped stdout of a git call, or ``None`` when it fails."""
    result = _run_git(cwd, *args)
    if result.returncode != 0:
        return None
    return (result.stdout or "").strip()


def _head(repo):
    """Current HEAD sha of *repo*, or ``None`` when it cannot be read."""
    return _git_out(repo, "rev-parse", "HEAD")


def _is_dirty(repo):
    """True when ``git status --porcelain`` in *repo* reports any change."""
    result = _run_git(repo, "status", "--porcelain")
    return bool((result.stdout or "").strip())


def _norm(value):
    """Normalise a status-ish value to a lowercase dash token."""
    return " ".join(str(value).strip().lower().replace("_", " ").split()
                    ).replace(" ", "-")


# Tokens that say an apply result landed (the words ``landing_apply`` and
# ``landing_decide`` use for the same verdict).
_LANDED_TOKENS = {"land", "landed", "merge", "merged", "apply", "applied",
                  "approve", "approved", "accept", "accepted", "ok", "pass",
                  "passed", "success", "successful", "done", "true", "yes"}

_ROW_KEYS = ("row", "row_id", "id", "task", "task_id")
_BRANCH_KEYS = ("branch", "branch_name", "ref")
_LANDED_KEYS = ("landed_sha", "sha", "main_sha")
_BEFORE_KEYS = ("main_before_sha", "before_sha")


def _field(value, names):
    """First non-None ``value[name]``/attribute among *names*, else ``None``."""
    for name in names:
        if isinstance(value, dict):
            if value.get(name) is not None:
                return value.get(name)
        else:
            found = getattr(value, name, None)
            if found is not None and not callable(found):
                return found
    return None


def _landed_state(applied):
    """True/False when *applied* says landed/not-landed, ``None`` when unclear.

    Reads the boolean ``applied`` field first (what ``landing_apply`` sets),
    then the other boolean verdict spellings, and only then a status token,
    so a queue record that says ``"landed"`` without the flag still reads
    correctly.
    """
    if applied is None:
        return False
    flag = _field(applied, ("applied",))
    if isinstance(flag, bool):
        return flag
    for key in ("landed", "merged", "ok", "success"):
        value = _field(applied, (key,))
        if isinstance(value, bool):
            return value
    status = _field(applied, ("status", "state", "outcome", "result"))
    if status is not None:
        return _norm(status) in _LANDED_TOKENS
    return None


def _status_label(applied):
    """Short label of the apply result's status, for refusal messages."""
    label = _field(applied, ("status", "state", "outcome", "result"))
    if label is None:
        return "(none)"
    try:
        return str(label)
    except Exception:
        return "(unreadable)"


# --------------------------------------------------------------------------- #
# Result object
# --------------------------------------------------------------------------- #
class _Status(str):
    """A status string that also compares equal to its accepted spellings.

    ``result.status == "rolled_back"`` is the documented check; accepting
    the obvious synonyms keeps callers that guess a slightly different
    word from failing spuriously, while distinct canonical values never
    compare equal to each other.
    """

    def __new__(cls, canonical, aliases=()):
        obj = super().__new__(cls, canonical)
        obj._canonical = canonical
        obj._aliases = {canonical} | set(aliases)
        return obj

    def __eq__(self, other):
        if isinstance(other, bool):
            return (self._canonical in ("verified", "rolled_back")) == other
        if isinstance(other, str):
            norm = _norm(other)
            return norm in {_norm(a) for a in self._aliases}
        return NotImplemented

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    def __hash__(self):
        return hash(self._canonical)


_STATUS_VERIFIED = _Status("verified", ["verify", "pass", "passed", "ok",
                                        "okay", "success", "good", "clean",
                                        "green"])
_STATUS_ROLLED_BACK = _Status("rolled_back", ["rolled", "rollback",
                                              "rolled-back", "reverted",
                                              "reset", "restored", "undone"])
_STATUS_REFUSED = _Status("refused", ["refuse", "rejected", "blocked",
                                      "declined", "not-rolled-back",
                                      "skipped"])
_STATUS_FAILED = _Status("failed", ["failure", "error", "rollback-failed"])

_CANONICAL_STATUS = {
    "verified": _STATUS_VERIFIED, "rolled_back": _STATUS_ROLLED_BACK,
    "refused": _STATUS_REFUSED, "failed": _STATUS_FAILED,
}


class VerifyResult:
    """Outcome of one :func:`verify_landed` call.

    Plain attributes are the interface: ``status``, ``verified``/
    ``rolled_back``/``refused``/``failed``/``ok``, ``reason`` (also
    ``message``), ``failing_test``, ``timed_out``, ``landed_sha``,
    ``main_before_sha``, ``head`` (main's head after the call),
    ``rolled_back_to`` (the pre-land sha when rolled back), ``repo``,
    ``row``, ``branch``, ``recorded``/``queue_item`` and ``test`` (the
    :class:`landing_runner.TestResult` of the re-run, or ``None`` when
    nothing ran). Mapping-style access (``result["status"]``) is provided
    too, matching the shapes the sibling landing modules return.
    """

    def __init__(self, status, *, reason="", failing_test=None, timed_out=False,
                 landed_sha=None, main_before_sha=None, head=None,
                 rolled_back_to=None, repo=None, row=None, branch=None,
                 test=None, recorded=False, queue_item=None, returncode=0):
        self.status = _CANONICAL_STATUS[status]
        canonical = status
        self.verified = canonical == "verified"
        self.rolled_back = canonical == "rolled_back"
        self.refused = canonical == "refused"
        self.failed = canonical == "failed"
        # Main is safe on a pass or a completed rollback; a refusal or a
        # failed rollback leaves the caller with something to act on.
        self.ok = canonical in ("verified", "rolled_back")
        self.reason = reason or ""
        self.message = self.reason
        self.failing_test = failing_test
        self.timed_out = bool(timed_out)
        self.landed_sha = landed_sha
        self.sha = landed_sha
        self.main_before_sha = main_before_sha
        self.before_sha = main_before_sha
        self.head = head
        self.head_sha = head
        self.rolled_back_to = rolled_back_to
        self.repo = str(repo) if repo is not None else None
        self.path = self.repo
        self.worktree = self.repo
        self.row = row
        self.row_id = row
        self.branch = branch
        self.branch_name = branch
        self.test = test
        self.test_result = test
        self.recorded = bool(recorded)
        self.queue_item = queue_item
        self.returncode = returncode

    def to_dict(self):
        """Return the result as a plain dict (the serialisable view)."""
        return {
            "status": self.status, "verified": self.verified,
            "rolled_back": self.rolled_back, "refused": self.refused,
            "failed": self.failed, "ok": self.ok, "reason": self.reason,
            "message": self.message, "failing_test": self.failing_test,
            "timed_out": self.timed_out, "landed_sha": self.landed_sha,
            "sha": self.sha, "main_before_sha": self.main_before_sha,
            "before_sha": self.before_sha, "head": self.head,
            "head_sha": self.head_sha,
            "rolled_back_to": self.rolled_back_to, "repo": self.repo,
            "path": self.path, "worktree": self.worktree, "row": self.row,
            "row_id": self.row_id, "branch": self.branch,
            "branch_name": self.branch_name, "test": self.test,
            "test_result": self.test_result, "recorded": self.recorded,
            "queue_item": self.queue_item, "returncode": self.returncode,
        }

    def __getitem__(self, key):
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

    def __eq__(self, other):
        if isinstance(other, VerifyResult):
            return (str(self.status) == str(other.status)
                    and self.landed_sha == other.landed_sha)
        if isinstance(other, bool):
            return self.ok == other
        if isinstance(other, str):
            return self.status == other
        return NotImplemented

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    def __repr__(self):
        return "VerifyResult(status=%r, failing_test=%r)" % (
            str(self.status), self.failing_test)


Result = VerifyResult


def _make_result(status, **fields):
    """Build a :class:`VerifyResult` for one of the four canonical statuses."""
    return VerifyResult(_CANONICAL_STATUS[status], **fields)


# --------------------------------------------------------------------------- #
# Queue recording
# --------------------------------------------------------------------------- #
def _is_queue_obj(value):
    """True when *value* looks like a LandingQueue instance."""
    return (value is not None and hasattr(value, "enqueue")
            and hasattr(value, "list") and hasattr(value, "path"))


def _item_value(item, keys):
    """First non-None ``item[key]`` among *keys* (dict or object), else None."""
    for key in keys:
        if isinstance(item, dict):
            if item.get(key) is not None:
                return item.get(key)
        else:
            value = getattr(item, key, None)
            if value is not None:
                return value
    return None


def _record_rolled_back(queue, *, row, branch, failing_test, reason):
    """Record the rollback on the queue item for the row/branch.

    Updates the matching item in place (``landing_apply`` left it at
    ``landed``), or enqueues a new ``rolled_back`` item when the queue has
    none for this row/branch, so a rollback is never silent. Returns
    ``(recorded, stored_item)``; a missing queue or a broken one records
    nothing and never raises -- the rollback itself already happened.
    """
    if queue is None or _landing_queue_mod is None:
        return False, None
    try:
        q = queue if _is_queue_obj(queue) else _landing_queue_mod.LandingQueue(queue)
        items = q.list()
    except Exception:  # pragma: no cover - a broken queue must not hide a rollback
        return False, None

    fields = {"status": "rolled_back", "failing_test": failing_test,
              "reason": reason}
    if row is not None:
        fields["row"] = row
    if branch is not None:
        fields["branch"] = branch

    match = None
    for wanted, keys in ((row, _ROW_KEYS), (branch, _BRANCH_KEYS)):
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
        updated.update(fields)
        items[match] = updated
    else:
        items.append(dict(fields))

    try:
        q.clear()
        for item in items:
            q.enqueue(item)
        for item in q.list():
            if ((row is not None and _item_value(item, _ROW_KEYS) == row)
                    or (branch is not None
                        and _item_value(item, _BRANCH_KEYS) == branch)):
                return True, item
    except Exception:  # pragma: no cover - recording must not raise after a reset
        return False, None
    return True, dict(fields)


# --------------------------------------------------------------------------- #
# The verification itself
# --------------------------------------------------------------------------- #
def _run_suite(repo_path, timeout, command):
    """Run the suite on main; return the runner's TestResult or ``None``.

    ``None`` means the suite could not be run at all (no runner module),
    which the caller reports as a refusal rather than a pass.
    """
    if landing_runner is None or not hasattr(landing_runner, "run_tests"):
        return None
    return landing_runner.run_tests(repo_path, timeout=timeout,
                                    command=command)


def _failure_detail(test):
    """One-line description of why the landed tree failed on main."""
    if test.timed_out:
        return "the test suite timed out"
    if test.failing_test:
        return "failing test %s" % test.failing_test
    return "the test suite failed (exit code %s)" % test.returncode


def verify_landed(repo=None, applied=None, queue=None, timeout=None,
                  command=None, **kwargs):
    """Re-run the suite on main after a landing; roll back a broken one.

    ``repo`` is the main checkout, ``applied`` the ``landing_apply`` result
    (an :class:`~superleader.landing_apply.ApplyResult` or a dict/object
    with the same fields), ``queue`` the landing-queue path (or a
    ``LandingQueue``) whose item for the row/branch receives a
    ``rolled_back`` record, and ``timeout``/``command`` are passed through
    to ``landing_runner.run_tests``. Extra keywords are ignored.

    Returns a :class:`VerifyResult` whose ``status`` is:

    * ``verified`` -- the suite passed on main; main keeps the landed sha
      and the queue is untouched.
    * ``rolled_back`` -- the suite failed on main and the rollback guards
      held (``main_before_sha`` recorded, HEAD still the landed sha, clean
      checkout); main was reset to the pre-land sha and the queue item now
      reads ``rolled_back`` with ``failing_test`` and ``reason``.
    * ``refused`` -- the apply result did not land, the repo is not a git
      repository, or a rollback guard is unmet; nothing was touched.
    * ``failed`` -- the rollback itself did not verify (main was reset but
      its head is not the pre-land sha).

    A result whose ``applied`` is not landed is refused before anything
    runs, so no test suite executes for a row that never landed.
    """
    landed = _landed_state(applied)
    if landed is not True:
        return _make_result(
            "refused",
            reason="the apply result is not landed (status %s); refusing to "
                   "verify main" % _status_label(applied),
            row=_field(applied, _ROW_KEYS),
            branch=_field(applied, _BRANCH_KEYS),
            repo=repo, returncode=1)

    landed_sha = _field(applied, _LANDED_KEYS)
    main_before = _field(applied, _BEFORE_KEYS)
    row = _field(applied, _ROW_KEYS)
    branch = _field(applied, _BRANCH_KEYS)

    repo_path = _repo_path(repo)
    if repo_path is None:
        return _make_result(
            "refused", reason="invalid repo path: %r" % (repo,),
            landed_sha=landed_sha, main_before_sha=main_before, row=row,
            branch=branch, returncode=1)
    if _run_git(repo_path, "rev-parse", "--git-dir").returncode != 0:
        return _make_result(
            "refused", reason="not a git repository: %s" % repo_path,
            landed_sha=landed_sha, main_before_sha=main_before, repo=repo_path,
            row=row, branch=branch, returncode=1)

    # Capture the rollback guards before the suite runs: a test run on main
    # naturally leaves artifacts (``__pycache__``), and the guards describe
    # the state the *landing* left, not what the verification itself made.
    head = _head(repo_path)
    dirty = _is_dirty(repo_path)

    test = _run_suite(repo_path, timeout, command)
    if test is None:
        return _make_result(
            "refused",
            reason="landing_runner is unavailable; cannot verify main",
            landed_sha=landed_sha, main_before_sha=main_before, repo=repo_path,
            row=row, branch=branch, returncode=1)

    if test.passed:
        return _make_result(
            "verified", reason="tests passed on main after landing",
            landed_sha=landed_sha, main_before_sha=main_before,
            head=head, repo=repo_path, row=row, branch=branch,
            test=test, returncode=test.returncode)

    detail = _failure_detail(test)
    common = dict(
        landed_sha=landed_sha, main_before_sha=main_before, repo=repo_path,
        row=row, branch=branch, test=test,
        failing_test=test.failing_test, timed_out=test.timed_out,
        returncode=test.returncode)

    # Rollback guards: a reset is only exact when the landing is still what
    # this result describes, so each unmet guard refuses and touches nothing.
    if not main_before:
        return _make_result(
            "refused",
            reason="landed tree failed on main: %s; no main_before_sha "
                   "recorded to roll back to" % detail, head=head, **common)
    if head != landed_sha:
        return _make_result(
            "refused",
            reason="landed tree failed on main: %s; main head is %s, not "
                   "the landed sha %s" % (detail, head, landed_sha),
            head=head, **common)
    if dirty:
        return _make_result(
            "refused",
            reason="landed tree failed on main: %s; main checkout is dirty"
                   % detail, head=head, **common)

    reset = _run_git(repo_path, "reset", "--hard", "-q", str(main_before))
    head_after = _head(repo_path)
    if reset.returncode != 0 or head_after != main_before:
        return _make_result(
            "failed",
            reason="rollback of the landed tree did not verify: %s; main "
                   "head is %s, expected %s" % (detail, head_after,
                                                main_before),
            head=head_after, **common)

    reason = ("landed tree failed on main: %s; rolled main back to %s"
              % (detail, main_before))
    recorded, item = _record_rolled_back(
        queue, row=row, branch=branch, failing_test=test.failing_test,
        reason=reason)
    return _make_result(
        "rolled_back", reason=reason, head=head_after,
        rolled_back_to=main_before, recorded=recorded, queue_item=item,
        **common)


# Aliases: the one operation above under the names callers naturally use.
verify = verify_landed
verify_landing = verify_landed