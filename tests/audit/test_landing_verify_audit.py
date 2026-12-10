"""Audit tests for superleader.landing_verify (SL-GOAL round 2, git18).

STUDY (written before the first module edit, per FIRST-GO):
ASKS: Audit ONE module end to end -- read it fully, hunt edge cases and bad
  input, prove each defect with a test that fails on the unmodified module,
  then fix the module minimally so new tests and the whole suite pass.
BEST: The module's own contract (superleader/landing_verify.py docstring):
  verified only when main keeps the landed sha; rollback (reset --hard)
  only when main_before is recorded, HEAD is still the landed sha and the
  checkout is clean; any unmet precondition refuses and touches nothing.
  Defects are judged against that contract, not against new features.
DATA: Module at superleader/landing_verify.py (578 lines, confirmed).
  Baseline before edits: ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed. Existing coverage:
  tests/test_landing_verify.py (17 tests, real pytest runs on main).
  No production caller of verify_landed exists in this clone.
PLAN: 1) These tests first (red on the unmodified module). 2) Minimal
  fixes in landing_verify.py only, each tied to a named red test below.
  3) Full suite green. No leak-string lines touched (git16 sweep
  territory): overlaps named on the row -- none expected.
DONE-10/10: Every DONE WHEN line in the brief met with its check's
  output (baseline count, red names + failures, green counts, probed
  classes incl. honest negatives) -- recorded in this docstring's
  closing section and on the row.

Defect classes probed (each *-defect test* was RED before its fix):
  TOCTOU head/branch/tracked-edit during the suite run; wrong current
  branch and detached HEAD; short/uppercase/whitespace/dash-leading
  shas; pass path with moved head or no landed sha; GIT_DIR env
  redirecting git at the wrong repo; hostile applied (raising dict
  get, raising status property, huge-int status); non-dict Mapping
  records; blank/hostile-__fspath__ repo paths; _is_dirty ignoring
  the git returncode (fail-open); phantom queue recording (invalid /
  blank queue, broken queue items raising after the reset);
  branch-reuse flipping another row's queue item; runner raising or
  returning a dict-shaped result; VerifyResult unknown/uppercase
  status, bool() inconsistent with ok/==, get() with an unhashable
  key, hostile repo __str__.

Honest negatives (pin tests: correct before and after, no defect):
  repo=None defaults to cwd (documented); bytes repo paths decode;
  status=True counts as landed (documented token); dirty-before-suite
  still refuses rollback; clean pass still verifies; rollback with
  no queue still resets with recorded=False; _Status alias equality
  (its hash is the canonical spelling's -- alias-keyed dict lookups
  are a known limitation of alias equality, pinned as-is).

RED first (unmodified module): 28 failed, 6 passed in 4.00s -- every
defect test above failed for its stated reason (a later blank-sha
fall-through test was likewise red before its fix; the hostile-status
test was re-checked red against the stashed original module).
GREEN after the landing_verify.py fixes: this file plus
tests/test_landing_verify.py = 53 passed.

Fixes (each tied to its red test): post-suite HEAD/branch re-read +
tracked-dirty re-check before any reset; main-branch check before
the suite (recorded main_branch, else detected main/master);
sha resolution via rev-parse (short/uppercase/padded spellings,
dash-leading values never reach reset); verified only when HEAD
still equals the resolved landed sha; GIT_DIR-family env stripped
for git calls; _field/_item_value read any Mapping, skip blank
strings, and never raise on hostile records; _norm never raises;
repo blank -> invalid, hostile __fspath__ -> refused; _is_dirty
fails closed on git error; queue arguments that cannot persist are
not reported recorded, a no-match rewrite is not recorded, broken
queue items cannot raise after the reset, and a known row matches
only by row (no branch-reuse flip); a raising runner refuses and a
dict-shaped runner result is read; VerifyResult accepts any case/
alias status (unknown -> failed), bool() mirrors ok, get() with an
unhashable key returns the default, hostile repo __str__ -> None.

Probed, deliberately not changed (not defects against the contract,
or outside this row's two files): the queue clear-then-rewrite
interruption window (landing_queue's layer, not this module's);
adding a timeout cap to git calls; dict-shaped repo arguments (the
documented contract is a path); VerifyResult equality comparing
status+landed_sha only (documented interface); exact row/branch
equality for queue matching beyond the row-precedence fix.

Sweep overlap: none. No leak-string-only line was touched; bug-fix
lines only, as the brief's sequencing requires.
"""

import json
import subprocess
from types import MappingProxyType, SimpleNamespace

import pytest

pytest.importorskip("superleader.landing_queue")
pytest.importorskip("superleader.landing_runner")

from superleader import landing_queue, landing_verify

# --------------------------------------------------------------------------- #
# Fixtures / helpers (real git repos, fake runner: no slow pytest re-runs)
# --------------------------------------------------------------------------- #


def _git(repo, *args):
    result = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True)
    assert result.returncode == 0, (args, result.stdout, result.stderr)
    return result


def _head(repo):
    return _git(repo, "rev-parse", "HEAD").stdout.strip()


def _init_repo(tmp_path):
    """Repo on main: base commit (before) + landed commit. Returns all."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t@example.invalid")
    _git(repo, "config", "user.name", "t")
    (repo / "README.md").write_text("base\n")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-q", "-m", "base")
    before = _head(repo)
    (repo / "landed.txt").write_text("landed\n")
    _git(repo, "add", "landed.txt")
    _git(repo, "commit", "-q", "-m", "landed work")
    landed = _head(repo)
    return repo, before, landed


def _record(landed, before, **over):
    record = {"status": "landed", "applied": True, "landed_sha": landed,
              "main_before_sha": before, "row": "r1", "branch": "row/r1",
              "main_branch": "main"}
    record.update(over)
    return record


def _queue_file(tmp_path, items=None):
    qpath = tmp_path / "queue.json"
    qpath.write_text(json.dumps(
        items if items is not None else
        [{"row": "r1", "branch": "row/r1", "status": "landed"}]))
    return qpath


def _pass_result(**over):
    base = {"passed": True, "returncode": 0, "timed_out": False,
            "failing_test": None}
    base.update(over)
    return SimpleNamespace(**base)


def _fail_result(**over):
    base = {"passed": False, "returncode": 1, "timed_out": False,
            "failing_test": "test_x.py::test_bad"}
    base.update(over)
    return SimpleNamespace(**base)


class _FakeRunner:
    """Stand-in for landing_runner: records calls, optional effect/exc."""

    def __init__(self, result=None, exc=None, effect=None):
        self.result = _pass_result() if result is None else result
        self.exc = exc
        self.effect = effect
        self.calls = 0

    def run_tests(self, worktree, timeout=None, command=None):
        self.calls += 1
        if self.effect is not None:
            self.effect(worktree)
        if self.exc is not None:
            raise self.exc
        return self.result


def _install(monkeypatch, runner):
    monkeypatch.setattr(landing_verify, "landing_runner", runner)
    return runner


# --------------------------------------------------------------------------- #
# TOCTOU: state changes during the suite run
# --------------------------------------------------------------------------- #


def test_suite_commit_during_run_is_not_reset(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    qpath = _queue_file(tmp_path)
    seen = {}

    def effect(wt):
        (wt / "later.txt").write_text("later\n")
        _git(wt, "add", "later.txt")
        _git(wt, "commit", "-q", "-m", "intervening")
        seen["head"] = _head(wt)

    _install(monkeypatch, _FakeRunner(result=_fail_result(), effect=effect))
    result = landing_verify.verify_landed(
        repo, _record(landed, before), queue=qpath)
    assert result.status == "refused"
    assert _head(repo) == seen["head"]  # intervening commit preserved
    assert landing_queue.list(qpath)[0]["status"] == "landed"


def test_branch_switched_during_suite_is_not_verified(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _git(repo, "branch", "feature/work")

    def effect(wt):
        _git(wt, "checkout", "-q", "feature/work")

    _install(monkeypatch, _FakeRunner(effect=effect))
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "refused"
    assert "branch" in result.reason.lower()


def test_tracked_edit_during_suite_blocks_reset(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)

    def effect(wt):
        (wt / "README.md").write_text("suite edit\n")

    _install(monkeypatch, _FakeRunner(result=_fail_result(), effect=effect))
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "refused"
    assert _head(repo) == landed
    assert (repo / "README.md").read_text() == "suite edit\n"  # not destroyed


# --------------------------------------------------------------------------- #
# Wrong branch / detached HEAD (reset must only ever hit main)
# --------------------------------------------------------------------------- #


def test_wrong_branch_refused_before_suite_runs(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _git(repo, "checkout", "-q", "-b", "feature/work")
    runner = _install(monkeypatch, _FakeRunner())
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "refused"
    assert "branch" in result.reason.lower()
    assert runner.calls == 0
    assert _head(repo) == landed


def test_detached_head_refused_before_suite_runs(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _git(repo, "checkout", "-q", "--detach", "HEAD")
    runner = _install(monkeypatch, _FakeRunner())
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "refused"
    assert runner.calls == 0


# --------------------------------------------------------------------------- #
# Sha spellings: short / uppercase / whitespace / dash-leading
# --------------------------------------------------------------------------- #


def test_short_and_uppercase_shas_roll_back(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    qpath = _queue_file(tmp_path)
    _install(monkeypatch, _FakeRunner(result=_fail_result()))
    record = _record(landed.upper(), before[:7])
    result = landing_verify.verify_landed(repo, record, queue=qpath)
    assert result.status == "rolled_back"
    assert result.rolled_back_to == before
    assert _head(repo) == before
    assert landing_queue.list(qpath)[0]["status"] == "rolled_back"


def test_whitespace_padded_shas_roll_back(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _install(monkeypatch, _FakeRunner(result=_fail_result()))
    record = _record("  %s\n" % landed, "\t%s " % before)
    result = landing_verify.verify_landed(repo, record)
    assert result.status == "rolled_back"
    assert _head(repo) == before


def test_dash_leading_before_sha_refused_not_reset(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _install(monkeypatch, _FakeRunner(result=_fail_result()))
    record = _record(landed, "--help")
    result = landing_verify.verify_landed(repo, record)
    assert result.status == "refused"
    assert "main_before_sha" in result.reason
    assert _head(repo) == landed


# --------------------------------------------------------------------------- #
# Pass path must still mean "main keeps the landed sha"
# --------------------------------------------------------------------------- #


def test_pass_with_head_moved_past_landed_is_not_verified(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    (repo / "later.txt").write_text("later\n")
    _git(repo, "add", "later.txt")
    _git(repo, "commit", "-q", "-m", "later work")
    _install(monkeypatch, _FakeRunner())
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "refused"
    assert result.verified is False


def test_pass_without_landed_sha_is_not_verified(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _install(monkeypatch, _FakeRunner())
    record = _record(None, before)
    result = landing_verify.verify_landed(repo, record)
    assert result.status == "refused"
    assert result.verified is False


# --------------------------------------------------------------------------- #
# Environment / repo-path redirection and bad repo inputs
# --------------------------------------------------------------------------- #


def test_git_dir_env_does_not_redirect_to_other_repo(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    plain = tmp_path / "plain"
    plain.mkdir()
    monkeypatch.setenv("GIT_DIR", str(repo / ".git"))
    runner = _install(monkeypatch, _FakeRunner())
    result = landing_verify.verify_landed(
        plain, _record(landed, before))
    assert result.status == "refused"
    assert "git" in result.reason.lower()
    assert runner.calls == 0
    assert list(plain.iterdir()) == []


def test_blank_repo_path_refused_not_cwd(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    monkeypatch.chdir(repo)
    runner = _install(monkeypatch, _FakeRunner())
    result = landing_verify.verify_landed("", _record(landed, before))
    assert result.status == "refused"
    assert runner.calls == 0


class _BadFspath:
    def __fspath__(self):
        raise RuntimeError("boom")


def test_repo_with_raising_fspath_refused_not_raised(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    result = landing_verify.verify_landed(
        _BadFspath(), _record(landed, before))
    assert result.status == "refused"


# --------------------------------------------------------------------------- #
# Hostile / odd applied records: refuse (or read) instead of raising
# --------------------------------------------------------------------------- #


class _GetRaisesDict(dict):
    def get(self, key, default=None):
        raise RuntimeError("boom")


def test_hostile_dict_applied_refused_not_raised(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    runner = _install(monkeypatch, _FakeRunner())
    result = landing_verify.verify_landed(repo, _GetRaisesDict())
    assert result.status == "refused"
    assert runner.calls == 0


class _BadStatus:
    # No boolean verdict flag: the status property is on the read path
    # (with a flag present, documented precedence legitimately skips it).
    @property
    def status(self):
        raise RuntimeError("boom")


def test_hostile_status_property_refused_not_raised(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    runner = _install(monkeypatch, _FakeRunner())
    result = landing_verify.verify_landed(repo, _BadStatus())
    assert result.status == "refused"
    assert runner.calls == 0


def test_huge_int_status_refused_not_raised(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    runner = _install(monkeypatch, _FakeRunner())
    result = landing_verify.verify_landed(repo, {"status": 10 ** 5000})
    assert result.status == "refused"
    assert runner.calls == 0


def test_blank_landed_sha_falls_through_to_valid_sha(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _install(monkeypatch, _FakeRunner())
    record = _record("", before, sha=landed)
    result = landing_verify.verify_landed(repo, record)
    assert result.status == "verified"
    assert result.landed_sha == landed


def test_mapping_applied_record_is_accepted(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    qpath = _queue_file(tmp_path)
    _install(monkeypatch, _FakeRunner(result=_fail_result()))
    record = MappingProxyType(_record(landed, before))
    result = landing_verify.verify_landed(repo, record, queue=qpath)
    assert result.status == "rolled_back"
    assert _head(repo) == before


# --------------------------------------------------------------------------- #
# Runner misbehaviour: raising runner, dict-shaped result
# --------------------------------------------------------------------------- #


def test_raising_runner_refused_not_raised(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _install(monkeypatch, _FakeRunner(exc=RuntimeError("boom")))
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "refused"
    assert "runner" in result.reason.lower()
    assert _head(repo) == landed


def test_dict_shaped_runner_result_supported(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    runner = _FakeRunner(result={
        "passed": False, "returncode": 3, "timed_out": False,
        "failing_test": "test_x.py::test_bad"})
    _install(monkeypatch, runner)
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "rolled_back"
    assert result.failing_test == "test_x.py::test_bad"
    assert _head(repo) == before


# --------------------------------------------------------------------------- #
# _is_dirty must fail closed when git itself fails
# --------------------------------------------------------------------------- #


def test_is_dirty_fails_closed_on_git_error(tmp_path, monkeypatch):
    def failing(cwd, *args):
        return subprocess.CompletedProcess(["git", *args], 127, "", "no git")

    monkeypatch.setattr(landing_verify, "_run_git", failing)
    assert landing_verify._is_dirty(tmp_path) is True


# --------------------------------------------------------------------------- #
# Queue recording honesty
# --------------------------------------------------------------------------- #


def test_invalid_queue_type_is_not_recorded(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _install(monkeypatch, _FakeRunner(result=_fail_result()))
    result = landing_verify.verify_landed(
        repo, _record(landed, before), queue=123)
    assert result.status == "rolled_back"
    assert result.recorded is False
    assert result.queue_item is None
    assert _head(repo) == before


def test_blank_queue_path_is_not_recorded(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _install(monkeypatch, _FakeRunner(result=_fail_result()))
    result = landing_verify.verify_landed(
        repo, _record(landed, before), queue="")
    assert result.status == "rolled_back"
    assert result.recorded is False


class _BrokenQueue:
    """Queue object whose list() returns None (breaks the match loop)."""

    path = "broken"

    def list(self):
        return None

    def clear(self):
        pass

    def enqueue(self, item):
        pass


def test_broken_queue_items_do_not_raise_after_rollback():
    recorded, item = landing_verify._record_rolled_back(
        _BrokenQueue(), row="r1", branch="row/r1",
        failing_test="t.py::t", reason="r")
    assert (recorded, item) == (False, None)


def test_branch_reuse_does_not_flip_other_rows_item(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    qpath = _queue_file(tmp_path, items=[
        {"row": "r2", "branch": "row/r1", "status": "landed"}])
    _install(monkeypatch, _FakeRunner(result=_fail_result()))
    result = landing_verify.verify_landed(
        repo, _record(landed, before), queue=qpath)
    assert result.status == "rolled_back"
    items = landing_queue.list(qpath)
    assert len(items) == 2
    assert items[0]["row"] == "r2"
    assert items[0]["status"] == "landed"  # other row untouched
    assert items[1]["row"] == "r1"
    assert items[1]["status"] == "rolled_back"


# --------------------------------------------------------------------------- #
# VerifyResult construction / protocol edges
# --------------------------------------------------------------------------- #


def test_verifyresult_unknown_and_uppercase_status_do_not_raise():
    unknown = landing_verify.VerifyResult("bogus")
    assert str(unknown.status) == "failed"
    assert unknown.ok is False
    upper = landing_verify.VerifyResult("VERIFIED")
    assert upper.verified is True


def test_verifyresult_bool_matches_ok():
    assert bool(landing_verify.VerifyResult("verified")) is True
    assert bool(landing_verify.VerifyResult("refused")) is False
    assert bool(landing_verify.VerifyResult("failed")) is False


def test_verifyresult_get_unhashable_key_returns_default():
    result = landing_verify.VerifyResult("verified")
    sentinel = object()
    assert result.get([]) is None
    assert result.get([], sentinel) is sentinel


class _BadStr:
    def __str__(self):
        raise RuntimeError("boom")


def test_verifyresult_hostile_repo_str_does_not_raise():
    result = landing_verify.VerifyResult("verified", repo=_BadStr())
    assert result.repo is None


# --------------------------------------------------------------------------- #
# Honest negatives: pin tests (correct before and after)
# --------------------------------------------------------------------------- #


def test_status_alias_equality_pinned():
    # Alias equality is the documented _Status behaviour; its hash is the
    # canonical spelling's (alias hashes cannot all match -- a dict keyed
    # by an alias spelling is a known, accepted limitation, probed here).
    result = landing_verify.VerifyResult("verified")
    assert result.status == "pass"
    assert hash(result.status) == hash("verified")


def test_none_repo_still_defaults_to_cwd():
    from pathlib import Path
    assert landing_verify._repo_path(None) == Path(".")


def test_bytes_repo_path_still_decodes(tmp_path):
    from pathlib import Path
    assert landing_verify._repo_path(str(tmp_path).encode()) == Path(tmp_path)


def test_status_true_token_still_counts_as_landed(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _install(monkeypatch, _FakeRunner())
    record = {"status": True, "landed_sha": landed,
              "main_before_sha": before, "row": "r1", "branch": "row/r1",
              "main_branch": "main"}
    result = landing_verify.verify_landed(repo, record)
    assert result.status == "verified"


def test_dirty_before_suite_still_refuses_rollback(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    (repo / "README.md").write_text("local edit\n")
    _install(monkeypatch, _FakeRunner(result=_fail_result()))
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "refused"
    assert "dirty" in result.reason.lower()
    assert (repo / "README.md").read_text() == "local edit\n"


def test_clean_pass_still_verifies(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    runner = _install(monkeypatch, _FakeRunner())
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "verified"
    assert runner.calls == 1
    assert _head(repo) == landed


def test_rollback_without_queue_still_recorded_false(tmp_path, monkeypatch):
    repo, before, landed = _init_repo(tmp_path)
    _install(monkeypatch, _FakeRunner(result=_fail_result()))
    result = landing_verify.verify_landed(repo, _record(landed, before))
    assert result.status == "rolled_back"
    assert result.recorded is False
    assert _head(repo) == before
