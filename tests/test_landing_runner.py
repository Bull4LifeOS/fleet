"""Tests for superleader.landing_runner.

Runs real (tiny) pytest suites inside temp git repos to cover the three
lander outcomes -- pass, fail naming the first failing test, and timeout
-- plus the platform case where ``os.killpg`` is unavailable.
"""

import os
import subprocess
from pathlib import Path

import pytest

pytest.importorskip("superleader.landing_queue")

from superleader import landing_runner


def _git_init(repo: Path):
    subprocess.run(
        ["git", "init", "-q", "-b", "main"], cwd=repo, check=True, capture_output=True
    )
    subprocess.run(
        ["git", "config", "user.email", "t\u0040example.com"],
        cwd=repo, check=True, capture_output=True,
    )
    subprocess.run(
        ["git", "config", "user.name", "t"],
        cwd=repo, check=True, capture_output=True,
    )


def _commit_all(repo: Path, message: str = "init"):
    subprocess.run(["git", "add", "."], cwd=repo, check=True, capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", message],
        cwd=repo, check=True, capture_output=True,
    )


def test_pass(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git_init(repo)
    (repo / "test_ok.py").write_text("def test_ok():\n    assert True\n")
    _commit_all(repo)

    result = landing_runner.run(repo)
    assert result.passed is True
    assert result["passed"] is True
    assert result.ok is True
    assert result.timed_out is False
    assert result.failing_test is None
    assert result.returncode == 0


def test_fail_names_test(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git_init(repo)
    (repo / "test_fail.py").write_text(
        "def test_bad():\n    assert 1 == 2\n"
    )
    _commit_all(repo)

    result = landing_runner.run(str(repo))
    assert result.passed is False
    assert result.timed_out is False
    assert result.failing_test == "test_fail.py::test_bad"
    assert result.test_name == "test_bad"


def test_timeout_handling(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git_init(repo)
    (repo / "test_slow.py").write_text(
        "import time\n\ndef test_slow():\n    time.sleep(30)\n"
    )
    _commit_all(repo)

    result = landing_runner.run(repo, timeout=1)
    assert result.timed_out is True
    assert result.passed is False
    assert result.timeout is True


def test_timeout_without_killpg(tmp_path, monkeypatch):
    # ``os.killpg`` does not exist on every platform (e.g. Windows); the
    # timeout path must fall back to killing the child directly instead of
    # raising AttributeError.
    monkeypatch.delattr(os, "killpg", raising=False)
    repo = tmp_path / "repo"
    repo.mkdir()
    _git_init(repo)
    (repo / "test_slow.py").write_text(
        "import time\n\ndef test_slow():\n    time.sleep(30)\n"
    )
    _commit_all(repo)

    result = landing_runner.run(repo, timeout=1)
    assert result.timed_out is True
    assert result.passed is False


def test_run_queue_record(tmp_path):
    # A landing_queue branch record (a dict naming its worktree) is accepted
    # directly, so a queued row needs no unpacking by the caller.
    repo = tmp_path / "repo"
    repo.mkdir()
    _git_init(repo)
    (repo / "test_ok.py").write_text("def test_ok():\n    assert True\n")
    _commit_all(repo)

    record = {"row": "r1", "branch": "row/r1", "worktree": str(repo)}
    result = landing_runner.run_tests(record)
    assert result.passed is True
    assert result.failing_test is None


def test_missing_worktree_is_a_failed_result(tmp_path):
    # A vanished worktree must come back as a failed result the lander can
    # report, not as an exception escaping the runner.
    result = landing_runner.run(tmp_path / "no-such-worktree")
    assert result.passed is False
    assert result.timed_out is False
    assert result.returncode != 0


def test_extract_helper():
    output = "FAILED test_x.py::test_y - assert 1 == 2\n"
    assert landing_runner.extract_failing_test(output) == "test_x.py::test_y"
    assert landing_runner.first_failing_test(output) == "test_x.py::test_y"
    assert landing_runner.parse_failing_test(output) is not None
