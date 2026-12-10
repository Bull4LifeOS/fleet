"""Tests for superleader.landing_verify using temp git repos in tmp_path.

Each test builds a real git repo, lands a row branch through
``landing_apply`` (so the verify step receives a genuine apply result),
then checks what ``verify_landed`` did to main's HEAD, the checkout, the
landing queue and the result it returned.
"""

import subprocess
import sys

import pytest

pytest.importorskip("superleader.landing_apply")
pytest.importorskip("superleader.landing_queue")
pytest.importorskip("superleader.landing_runner")

from superleader import landing_apply, landing_queue, landing_verify

FAILING_NODEID = "test_landed_fail.py::test_bad"
PASSING_BODY = "def test_ok():\n    assert True\n"
FAILING_BODY = "def test_bad():\n    assert False\n"
SLOW_BODY = "import time\n\n\ndef test_slow():\n    time.sleep(30)\n"


def _git(repo, *args, check=True):
    result = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True
    )
    if check:
        assert result.returncode == 0, (args, result.stdout, result.stderr)
    return result


def _head(repo):
    return _git(repo, "rev-parse", "HEAD").stdout.strip()


def _status(repo):
    return _git(repo, "status", "--porcelain").stdout


def _tracked_status(repo):
    """Porcelain status of tracked files only.

    Running the suite on main leaves ``__pycache__`` behind, so a check for
    an untouched checkout looks at tracked changes, not untracked artifacts.
    """
    return _git(repo, "status", "--porcelain", "--untracked-files=no").stdout


def _init_repo(tmp_path):
    """A repo on main with one base commit; returns the repo path."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t\u0040example.invalid")
    _git(repo, "config", "user.name", "t")
    (repo / "README.md").write_text("base\n")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-q", "-m", "base")
    return repo


def _land_row(repo, tmp_path, filename, body, row="r1", branch="row/r1"):
    """Add one test file on a new row branch, land it on main, return the result.

    The row branch is created from main, so landing fast-forwards main to
    the row head: the landed tree is exactly the row's test file, and the
    suite re-run afterwards on main exercises that file.
    """
    qpath = tmp_path / "landing_queue.json"
    _git(repo, "checkout", "-q", "-b", branch)
    (repo / filename).write_text(body)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "row work")
    _git(repo, "checkout", "-q", "main")
    landing_queue.enqueue(
        qpath, row=row, branch=branch, worktree=str(tmp_path / "wt-r1"),
        status="queued",
    )
    applied = landing_apply.apply_land(
        repo, branch=branch, decision="land", row=row, queue=qpath)
    assert applied.status == "landed"
    return applied, qpath


def test_failing_landed_branch_is_rolled_back(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    landed_sha = applied.landed_sha
    main_before = applied.main_before_sha
    assert main_before
    assert _head(repo) == landed_sha

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          timeout=120)

    assert result.status == "rolled_back"
    assert result.rolled_back is True
    assert result.ok is True
    assert result.failing_test == FAILING_NODEID
    assert result.landed_sha == landed_sha
    assert result.main_before_sha == main_before
    assert result.head == main_before
    # Main's head is the pre-land sha again with no tracked change left.
    assert _head(repo) == main_before
    assert _head(repo) != landed_sha
    assert _tracked_status(repo) == ""
    assert not (repo / "test_landed_fail.py").exists()
    # The queue item reads rolled_back with the failing test named.
    items = landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["status"] == "rolled_back"
    assert items[0]["failing_test"] == FAILING_NODEID
    assert FAILING_NODEID in items[0]["reason"]


def test_passing_landed_branch_stays_verified(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_ok.py",
                               PASSING_BODY)
    landed_sha = applied.landed_sha

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          timeout=120)

    assert result.status == "verified"
    assert result.verified is True
    assert result.rolled_back is False
    assert result.failing_test is None
    assert result.head == landed_sha
    # Head is unchanged at the landed sha and the landed tree is on main.
    assert _head(repo) == landed_sha
    assert _tracked_status(repo) == ""
    assert (repo / "test_landed_ok.py").exists()
    # The queue is untouched: the row stays landed.
    items = landing_queue.list(qpath)
    assert items[0]["status"] == "landed"
    assert "failing_test" not in items[0]


def test_dirty_main_checkout_refuses_rollback(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    landed_sha = applied.landed_sha
    (repo / "README.md").write_text("uncommitted local edit\n")
    dirty_before = _status(repo)
    assert dirty_before != ""

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          timeout=120)

    assert result.status == "refused"
    assert result.rolled_back is False
    assert result.verified is False
    # The failure is still reported, so the refusal is actionable.
    assert result.failing_test == FAILING_NODEID
    assert "dirty" in result.reason.lower()
    # Head, tracked checkout and queue are untouched (the suite run may have
# added its own untracked artifacts, which the refusal does not remove).
    assert _head(repo) == landed_sha
    assert "README.md" in _status(repo)
    assert _tracked_status(repo) == dirty_before
    items = landing_queue.list(qpath)
    assert items[0]["status"] == "landed"
    assert "failing_test" not in items[0]


def test_head_moved_past_landed_sha_refuses_rollback(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    landed_sha = applied.landed_sha
    (repo / "later.txt").write_text("later work\n")
    _git(repo, "add", "later.txt")
    _git(repo, "commit", "-q", "-m", "later work")
    moved_head = _head(repo)
    assert moved_head != landed_sha

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          timeout=120)

    assert result.status == "refused"
    assert result.rolled_back is False
    assert "head" in result.reason.lower()
    # Head is still the moved sha, not reset back and not the landed sha.
    assert _head(repo) == moved_head
    items = landing_queue.list(qpath)
    assert items[0]["status"] == "landed"


def test_missing_main_before_sha_refuses_rollback(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    landed_sha = _head(repo)
    # A record with no main_before_sha: without it a rollback would have
    # nothing exact to reset to, so the guard must refuse.
    record = {"status": "landed", "applied": True, "landed_sha": landed_sha,
              "row": "r1", "branch": "row/r1"}

    result = landing_verify.verify_landed(repo, record, queue=qpath,
                                          timeout=120)

    assert result.status == "refused"
    assert result.rolled_back is False
    assert "main_before_sha" in result.reason
    assert _head(repo) == landed_sha
    items = landing_queue.list(qpath)
    assert items[0]["status"] == "landed"


def test_not_landed_result_refused_before_running(tmp_path):
    repo = _init_repo(tmp_path)
    # A real non-landed result: a conflicting merge never lands.
    _git(repo, "checkout", "-q", "-b", "row/r1")
    (repo / "shared.txt").write_text("row version\n")
    _git(repo, "add", "shared.txt")
    _git(repo, "commit", "-q", "-m", "row version")
    _git(repo, "checkout", "-q", "main")
    (repo / "shared.txt").write_text("main version\n")
    _git(repo, "add", "shared.txt")
    _git(repo, "commit", "-q", "-m", "main version")
    main_before = _head(repo)
    qpath = tmp_path / "landing_queue.json"
    applied = landing_apply.apply_land(
        repo, branch="row/r1", decision="land", row="r1", queue=qpath)
    assert applied.status == "conflict"
    # A command that leaves a trace: the refusal must stop it from running.
    marker = tmp_path / "ran.txt"
    command = [sys.executable, "-c",
               "open(%r, 'w').write('ran')" % str(marker)]

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          command=command, timeout=120)

    assert result.status == "refused"
    assert result.rolled_back is False
    assert result.verified is False
    assert "landed" in result.reason.lower()
    assert not marker.exists()
    assert _head(repo) == main_before
    # No rollback was written for a row that never landed.
    assert all(item.get("status") != "rolled_back"
               for item in landing_queue.list(qpath))


def test_timed_out_suite_is_rolled_back(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_slow.py",
                               SLOW_BODY)
    main_before = applied.main_before_sha

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          timeout=1)

    assert result.status == "rolled_back"
    assert result.rolled_back is True
    assert result.timed_out is True
    assert _head(repo) == main_before
    items = landing_queue.list(qpath)
    assert items[0]["status"] == "rolled_back"
    assert "timed out" in items[0]["reason"].lower()


def test_non_git_directory_refused(tmp_path):
    plain = tmp_path / "plain"
    plain.mkdir()
    record = {"status": "landed", "applied": True,
              "landed_sha": "0" * 40, "main_before_sha": "0" * 40,
              "row": "r1", "branch": "row/r1"}

    result = landing_verify.verify_landed(plain, record, timeout=60)

    assert result.status == "refused"
    assert result.rolled_back is False
    assert "git" in result.reason.lower()
    assert list(plain.iterdir()) == []


def test_rollback_appends_queue_item_when_none_matches(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    landing_queue.clear(qpath)

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          timeout=120)

    assert result.status == "rolled_back"
    items = landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["status"] == "rolled_back"
    assert items[0]["row"] == "r1"
    assert items[0]["branch"] == "row/r1"
    assert items[0]["failing_test"] == FAILING_NODEID
    assert _head(repo) == applied.main_before_sha


def test_rollback_without_a_queue_still_restores_head(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    main_before = applied.main_before_sha

    result = landing_verify.verify_landed(repo, applied, timeout=120)

    assert result.status == "rolled_back"
    assert result.recorded is False
    assert result.queue_item is None
    assert _head(repo) == main_before


def test_result_mapping_and_status_aliases(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          timeout=120)

    assert result["status"] == "rolled_back"
    assert result["rolled_back"] is True
    assert result.get("failing_test") == FAILING_NODEID
    assert result.get("nosuchfield") is None
    assert result.to_dict()["status"] == "rolled_back"
    assert result == "rolled_back"
    assert "rolled_back" in repr(result)
    assert bool(result) is True
    assert landing_verify.verify is landing_verify.verify_landed
    assert landing_verify.verify_landing is landing_verify.verify_landed


def test_invalid_repo_path_refused(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    head_before = _head(repo)

    result = landing_verify.verify_landed(123, applied, queue=qpath,
                                          timeout=120)

    assert result.status == "refused"
    assert "path" in result.reason.lower()
    assert _head(repo) == head_before
    assert landing_queue.list(qpath)[0]["status"] == "landed"


def test_missing_apply_result_refused_before_running(tmp_path):
    repo = _init_repo(tmp_path)
    _land_row(repo, tmp_path, "test_landed_fail.py", FAILING_BODY)
    head_before = _head(repo)
    marker = tmp_path / "ran.txt"
    command = [sys.executable, "-c",
               "open(%r, 'w').write('ran')" % str(marker)]

    result = landing_verify.verify_landed(repo, None, command=command,
                                          timeout=120)

    assert result.status == "refused"
    assert "landed" in result.reason.lower()
    assert not marker.exists()
    assert _head(repo) == head_before
    # An object with no verdict fields at all is likewise not landed.
    opaque = landing_verify.verify_landed(repo, object(), command=command,
                                          timeout=120)
    assert opaque.status == "refused"
    assert not marker.exists()
    assert _head(repo) == head_before


def test_rollback_that_does_not_verify_is_failed(tmp_path, monkeypatch):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    landed_sha = applied.landed_sha
    real_run_git = landing_verify._run_git

    def failing_reset(cwd, *args):
        """git that cannot reset: every other call is the real one."""
        if args and args[0] == "reset":
            return subprocess.CompletedProcess(["git", *args], 1, "",
                                               "reset failed")
        return real_run_git(cwd, *args)

    monkeypatch.setattr(landing_verify, "_run_git", failing_reset)

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          timeout=120)

    assert result.status == "failed"
    assert result.failed is True
    assert result.ok is False
    assert "did not verify" in result.reason
    # Head is still the landed sha and nothing was recorded.
    assert _head(repo) == landed_sha
    assert landing_queue.list(qpath)[0]["status"] == "landed"


def test_failing_command_without_named_test_is_rolled_back(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    main_before = applied.main_before_sha
    # A command that fails without naming any test (no FAILED line).
    command = [sys.executable, "-c", "import sys; sys.exit(3)"]

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          command=command, timeout=120)

    assert result.status == "rolled_back"
    assert result.failing_test is None
    assert _head(repo) == main_before
    items = landing_queue.list(qpath)
    assert items[0]["status"] == "rolled_back"
    assert items[0]["failing_test"] is None
    assert "exit code 3" in items[0]["reason"]


def test_rollback_records_on_a_queue_object(tmp_path):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    queue = landing_queue.LandingQueue(qpath)

    result = landing_verify.verify_landed(repo, applied, queue=queue,
                                          timeout=120)

    assert result.status == "rolled_back"
    assert result.recorded is True
    items = landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["status"] == "rolled_back"
    assert items[0]["failing_test"] == FAILING_NODEID


def test_missing_runner_module_refused(tmp_path, monkeypatch):
    repo = _init_repo(tmp_path)
    applied, qpath = _land_row(repo, tmp_path, "test_landed_fail.py",
                               FAILING_BODY)
    head_before = _head(repo)
    monkeypatch.setattr(landing_verify, "landing_runner", None)

    result = landing_verify.verify_landed(repo, applied, queue=qpath,
                                          timeout=120)

    assert result.status == "refused"
    assert "runner" in result.reason.lower()
    assert _head(repo) == head_before
    assert landing_queue.list(qpath)[0]["status"] == "landed"