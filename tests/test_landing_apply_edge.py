"""Edge cases and bad input for :mod:`superleader.landing_apply`.

A lead agent runs the SuperLeader kit on whatever repository a user hands it,
so this module must never raise on messy input: empty boards, missing files,
wrong types, unicode or very long strings, Windows-style paths and a failing
git or landing queue. Each test below pins one of those behaviours.
"""

import os
import subprocess

import pytest

from superleader import landing_apply


def _git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True)


def _init_repo(tmp_path):
    """Create a clean git repo on main with one commit (no real identity)."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "superleader")
    _git(repo, "config", "user.name", "superleader")
    (repo / "README.md").write_text("base\n")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-q", "-m", "base")
    return repo


def _add_row_commit(repo, branch):
    """Commit one file on *branch*, then return to main with it clean."""
    _git(repo, "checkout", "-q", "-b", branch)
    (repo / "row.txt").write_text("row work\n")
    _git(repo, "add", "row.txt")
    _git(repo, "commit", "-q", "-m", "row work")
    _git(repo, "checkout", "-q", "main")


def _head(repo):
    return _git(repo, "rev-parse", "HEAD").stdout.strip()


def test_missing_repo_path_is_refused():
    """Bug: a missing string repo path was read as a branch and fell back to
    the current directory, so a bad path could touch an unrelated checkout."""
    missing = "/no/such/repo/for/landing-apply"
    res = landing_apply.apply_land(repo=missing, branch="row/x")

    assert res.ok is False
    assert res.status == "refused"
    assert "/no/such/repo/for/landing-apply" in str(res.repo)
    assert "not a git repository" in res.reason


def test_non_path_repo_type_is_refused_not_raised():
    """Bug: a non-path repo type reached ``Path()`` and raised TypeError."""
    res = landing_apply.apply_land(repo=123, branch="row/x")

    assert res.ok is False
    assert res.status == "refused"
    assert "repo" in res.reason.lower()


def test_windows_style_repo_path_is_kept_and_refused():
    """A Windows-style path on POSIX is a path, not a branch: no crash."""
    win = r"C:\Users\builder\src\repo"
    res = landing_apply.apply_land(repo=win, branch="row/x")

    assert res.ok is False
    assert res.status == "refused"
    assert win in str(res.repo)


def test_unicode_branch_and_row_land(tmp_path):
    """Unicode branch and row ids survive the merge and the queue record."""
    repo = _init_repo(tmp_path)
    branch = "row/ünïcode-é"
    _add_row_commit(repo, branch)
    qpath = tmp_path / "q.json"

    res = landing_apply.apply_land(
        repo, branch=branch, decision="land", row="rünïcode", queue=qpath)

    assert res.ok is True
    assert res.status == "landed"
    assert res.row == "rünïcode"
    items = landing_apply.landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["row"] == "rünïcode"
    assert items[0]["branch"] == branch


def test_very_long_branch_name_is_refused(tmp_path):
    """A branch name far longer than any real ref is refused, not raised."""
    repo = _init_repo(tmp_path)
    branch = "row/" + "a" * 5000

    res = landing_apply.apply_land(repo, branch=branch, decision="land")

    assert res.ok is False
    assert res.status == "refused"
    assert "not found" in res.reason
    assert res.branch == branch


def test_embedded_nul_in_branch_is_refused(tmp_path):
    """Bug: a NUL in a git argument raised ValueError out of subprocess."""
    repo = _init_repo(tmp_path)

    res = landing_apply.apply_land(repo, branch="row/\x00bad", decision="land")

    assert res.ok is False
    assert res.status in {"refused", "failed"}


def test_embedded_nul_in_positional_does_not_raise(tmp_path):
    """Bug: ``os.path.isdir`` raised ValueError on a NUL in positional input."""
    res = landing_apply.apply_land(str(tmp_path), "row/\x00bad")

    assert res.ok is False
    assert res.status in {"refused", "failed"}


def test_git_oserror_is_a_refusal(tmp_path, monkeypatch):
    """Bug: only FileNotFoundError was caught, so other OSErrors escaped."""
    repo = _init_repo(tmp_path)

    def boom(*args, **kwargs):
        raise PermissionError("git is not executable")

    monkeypatch.setattr(landing_apply.subprocess, "run", boom)
    res = landing_apply.apply_land(repo, branch="row/x", decision="land")

    assert res.ok is False
    assert res.status == "refused"
    assert "not a git repository" in res.reason


def test_queue_read_failure_does_not_undo_a_land(tmp_path):
    """An injected queue I/O failure must not hide or roll back the land."""
    repo = _init_repo(tmp_path)
    _add_row_commit(repo, "row/q")

    class BrokenQueue:
        path = tmp_path / "q.json"

        def list(self):
            raise OSError("queue read failed")

        def enqueue(self, item):
            raise OSError("queue write failed")

        def clear(self):
            raise OSError("queue clear failed")

    res = landing_apply.apply_land(
        repo, branch="row/q", decision="land", queue=BrokenQueue())

    assert res.ok is True
    assert res.status == "landed"
    assert res.queue_item is None
    assert _head(repo) == res.landed_sha


def test_broken_queue_file_does_not_block_a_land(tmp_path):
    """A queue file holding invalid JSON is bad input, not a lost merge."""
    repo = _init_repo(tmp_path)
    _add_row_commit(repo, "row/j")
    qpath = tmp_path / "q.json"
    qpath.write_text("{not json at all")

    res = landing_apply.apply_land(
        repo, branch="row/j", decision="land", row="j", queue=qpath)

    assert res.ok is True
    assert _head(repo) == res.landed_sha


def test_empty_branch_and_false_decision_are_refused(tmp_path):
    """Boundary values: no branch and an explicit false decision refuse."""
    repo = _init_repo(tmp_path)

    no_branch = landing_apply.apply_land(repo, branch="", decision="land")
    assert no_branch.ok is False
    assert no_branch.status == "refused"
    assert "no row branch" in no_branch.reason

    false_decision = landing_apply.apply_land(
        repo, branch="row/x", decision=False)
    assert false_decision.ok is False
    assert false_decision.status == "refused"
    assert "decision" in false_decision.reason


def test_row_zero_is_preserved(tmp_path):
    """A row id of ``0`` is a real id, not an empty placeholder."""
    repo = _init_repo(tmp_path)
    _add_row_commit(repo, "row/zero")
    qpath = tmp_path / "q.json"

    res = landing_apply.apply_land(
        repo, branch="row/zero", decision="land", row=0, queue=qpath)

    assert res.ok is True
    assert res.row == 0
    items = landing_apply.landing_queue.list(qpath)
    assert items[0]["row"] == 0


def test_apply_result_survives_unicode_and_missing_keys():
    """The result object maps, unpacks and defaults on unknown keys."""
    reason = "ünïcode reason " * 100
    res = landing_apply.ApplyResult(
        "landed", ok=True, reason=reason, conflicts=None,
        branch="row/ü", row="r1", landed_sha="abc")

    assert res["landed_sha"] == "abc"
    assert res.get("not-a-real-key", "fallback") == "fallback"
    assert res.reason == reason
    assert res.conflicts == []
    status, sha = res
    assert status == "landed"
    assert sha == "abc"
    assert len(res) == 2
    assert res.to_dict()["branch"] == "row/ü"
    assert "landed" in repr(res)


def test_apply_result_equality_edges():
    """Status aliases, bools, dicts and tuples compare without raising."""
    res = landing_apply.ApplyResult("landed", ok=True, landed_sha="abc")

    assert res == "land"
    assert res == True  # noqa: E712 - the boolean view is part of the API
    assert res == {"status": "landed"}
    assert res != {"status": "landed", "row": "different"}
    assert res == ("landed", "abc")
    assert res != ()
    assert res != object()
