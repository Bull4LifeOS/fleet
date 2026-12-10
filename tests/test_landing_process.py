"""Tests for superleader.landing_process.

Each test builds a temp git repo with a main checkout and per-row worktrees
(on row branches), queues rows in a temp landing-queue file, and runs one
landing_process pass with a fake board. No network is used. landing_apply
may not have landed on this branch yet; landing_process falls back to the
same clean-main merge when it is absent, so these tests run either way.
"""

import subprocess
from pathlib import Path

import pytest

pytest.importorskip("superleader.landing_queue")
pytest.importorskip("superleader.landing_merge")
pytest.importorskip("superleader.landing_runner")
pytest.importorskip("superleader.landing_decide")

from superleader import landing_process, landing_queue


class _Board:
    """Fake board recording every note posted to it."""

    def __init__(self):
        self.calls = []

    def note(self, row_id, text):
        self.calls.append((row_id, text))
        return {"ok": True}


def _git(cwd, *args):
    return subprocess.run(
        ["git", "-C", str(cwd), *args], capture_output=True, text=True, check=True
    )


def _head(cwd, ref="HEAD"):
    return _git(cwd, "rev-parse", ref).stdout.strip()


def _commit_all(cwd, message):
    _git(cwd, "add", ".")
    _git(cwd, "commit", "-q", "-m", message)


def _init_repo(tmp_path):
    """Create a repo on main with one base commit."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t\u0040example.com")
    _git(repo, "config", "user.name", "t")
    (repo / "README.md").write_text("base\n")
    _commit_all(repo, "base")
    return repo


def _make_row(repo, tmp_path, row_id, files):
    """Create a worktree on a fresh row branch holding *files*; return (wt, sha)."""
    branch = "row/%s" % row_id
    wt = tmp_path / ("wt-%s" % row_id)
    _git(repo, "worktree", "add", "-q", "-b", branch, str(wt), "main")
    _git(wt, "config", "user.email", "t\u0040example.com")
    _git(wt, "config", "user.name", "t")
    for name, text in files.items():
        path = wt / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    _commit_all(wt, "row %s" % row_id)
    return wt, _head(wt)


def _queue(qpath, row_id, wt, sha, notes=None):
    """Enqueue one row; by default with SEEN-before-READY notes naming *sha*."""
    if notes is None:
        notes = [
            {"note": "SEEN: checked"},
            {"note": "READY row/%s %s" % (row_id, sha)},
        ]
    return landing_queue.enqueue(
        qpath,
        row=row_id,
        branch="row/%s" % row_id,
        worktree=str(wt),
        status="queued",
        sha=sha,
        notes=notes,
    )


def _is_ancestor(repo, ancestor, descendant="main"):
    result = subprocess.run(
        ["git", "-C", str(repo), "merge-base", "--is-ancestor", ancestor, descendant],
        capture_output=True, text=True,
    )
    return result.returncode == 0


def _clean(cwd):
    return _git(cwd, "status", "--porcelain").stdout.strip() == ""


PASSING_TEST = "def test_ok():\n    assert True\n"
FAILING_TEST = "def test_bad():\n    assert 1 == 2\n"


def test_passing_row_lands_into_main(tmp_path):
    repo = _init_repo(tmp_path)
    wt, sha = _make_row(repo, tmp_path, "r1", {"test_ok.py": PASSING_TEST})
    # Advance main with a non-conflicting change landing must merge in first.
    (repo / "main.txt").write_text("main work\n")
    _commit_all(repo, "main work")
    qpath = tmp_path / "queue.json"
    _queue(qpath, "r1", wt, sha)
    board = _Board()

    result = landing_process.process_queue(qpath, repo, board=board)

    assert result.counts["landed"] == 1
    assert result.counts["total"] == 1
    row = result.results[0]
    assert row["status"] == "landed"
    assert row["row"] == "r1"
    assert board.calls == []
    # The row work reached main, which also kept its own newer commit.
    assert _is_ancestor(repo, sha)
    assert (repo / "test_ok.py").exists()
    assert (repo / "main.txt").exists()
    # A landed row leaves the landing queue.
    assert landing_queue.list(qpath) == []


def test_failing_test_sends_back_and_main_unchanged(tmp_path):
    repo = _init_repo(tmp_path)
    wt, sha = _make_row(repo, tmp_path, "r1", {"test_bad.py": FAILING_TEST})
    qpath = tmp_path / "queue.json"
    _queue(qpath, "r1", wt, sha)
    board = _Board()
    main_before = _head(repo)

    result = landing_process.process_queue(qpath, repo, board=board)

    assert result.counts["send_back"] == 1
    row = result.results[0]
    assert row["status"] == "send_back"
    # The failing test is named in the result and in the FIX note to the board.
    assert row["failing_test"] == "test_bad.py::test_bad"
    assert "test_bad.py::test_bad" in row["reason"]
    assert len(board.calls) == 1
    rid, text = board.calls[0]
    assert rid == "r1"
    assert text.startswith("FIX")
    assert "test_bad.py::test_bad" in text
    # Main is untouched and holds none of the row's work.
    assert _head(repo) == main_before
    assert not (repo / "test_bad.py").exists()
    assert _clean(repo)
    # A sent-back row leaves the landing queue (it goes back via the board).
    assert landing_queue.list(qpath) == []


def test_merge_conflict_stops_only_that_row_and_main_unchanged(tmp_path):
    repo = _init_repo(tmp_path)
    (repo / "shared.txt").write_text("base\n")
    _commit_all(repo, "shared base")
    wt1, sha1 = _make_row(
        repo, tmp_path, "r1",
        {"shared.txt": "row version\n", "test_ok.py": PASSING_TEST},
    )
    wt2, sha2 = _make_row(
        repo, tmp_path, "r2",
        {"good.txt": "good row\n", "test_ok.py": PASSING_TEST},
    )
    # Main moves shared.txt the other way, so r1 conflicts but r2 does not.
    (repo / "shared.txt").write_text("main version\n")
    _commit_all(repo, "main shared")
    main_before = _head(repo)
    qpath = tmp_path / "queue.json"
    _queue(qpath, "r1", wt1, sha1)
    _queue(qpath, "r2", wt2, sha2)
    board = _Board()

    result = landing_process.process_queue(qpath, repo, board=board)

    assert result.counts["conflict"] == 1
    assert result.counts["landed"] == 1
    first, second = result.results
    assert first["row"] == "r1"
    assert first["status"] == "conflict"
    assert "shared.txt" in first["conflicts"]
    assert "shared.txt" in first["reason"]
    assert second["row"] == "r2"
    assert second["status"] == "landed"
    # Main kept its own shared.txt and gained only the good row's file.
    assert _is_ancestor(repo, sha2)
    assert (repo / "shared.txt").read_text() == "main version\n"
    assert (repo / "good.txt").exists()
    assert _head(repo) != main_before  # moved only because r2 landed
    assert _clean(repo)
    # The conflicted worktree was left clean, with no merge in progress.
    assert _clean(wt1)
    merge_head = subprocess.run(
        ["git", "-C", str(wt1), "rev-parse", "-q", "--verify", "MERGE_HEAD"],
        capture_output=True, text=True,
    )
    assert merge_head.returncode != 0
    # The conflicted row stays queued for a retry; the landed row is gone.
    remaining = landing_queue.list(qpath)
    assert [item["row"] for item in remaining] == ["r1"]
    assert remaining[0]["status"] == "conflict"


def test_empty_queue_touches_nothing(tmp_path):
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "queue.json"
    qpath.write_text("[]\n")
    before = qpath.read_bytes()
    main_before = _head(repo)

    result = landing_process.process_queue(qpath, repo, board=_Board())

    assert list(result) == []
    assert result.results == []
    assert result.counts["landed"] == 0
    assert result.counts["send_back"] == 0
    assert result.counts["conflict"] == 0
    assert result.counts["hold"] == 0
    assert result.counts["total"] == 0
    assert qpath.read_bytes() == before
    assert _head(repo) == main_before
    assert _clean(repo)

    # A missing queue file is an empty queue and is not created.
    missing = tmp_path / "missing.json"
    result = landing_process.process_queue(missing, repo)
    assert result.counts["total"] == 0
    assert not missing.exists()

    # The class form runs the same one pass.
    processor = landing_process.LandingProcessor(repo=repo)
    assert processor.process(qpath).counts["total"] == 0
    assert processor.process(qpath, repo=repo).counts["total"] == 0
    assert qpath.read_bytes() == before


def test_gate_hold_keeps_row_and_main_unchanged(tmp_path):
    repo = _init_repo(tmp_path)
    wt, sha = _make_row(repo, tmp_path, "r1", {"test_ok.py": PASSING_TEST})
    qpath = tmp_path / "queue.json"
    # No SEEN before READY: the landing gate must hold even though tests pass.
    _queue(qpath, "r1", wt, sha, notes=[])
    main_before = _head(repo)
    notes_by_row = {"r1": [{"note": "READY row/r1 %s" % sha}]}

    result = landing_process.process_queue(
        qpath, repo, board=_Board(), notes_by_row=notes_by_row
    )

    assert result.counts["hold"] == 1
    assert result.results[0]["status"] == "hold"
    # The hold reason comes from the caller-supplied notes (no SEEN in them).
    assert "SEEN" in result.results[0]["reason"]
    assert _head(repo) == main_before
    assert not (repo / "test_ok.py").exists()
    # A held row stays queued, waiting for its notes to satisfy the gate.
    assert [item["row"] for item in landing_queue.list(qpath)] == ["r1"]
