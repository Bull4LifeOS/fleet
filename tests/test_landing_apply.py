import subprocess

import pytest

pytest.importorskip("superleader.landing_queue")
pytest.importorskip("superleader.landing_decide")

from superleader import landing_apply, landing_decide, landing_queue


def _git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)


def _init_repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "t\u0040e.com"], cwd=repo, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.name", "t"], cwd=repo, check=True, capture_output=True)
    (repo / "README.md").write_text("base\n")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-q", "-m", "base")
    return repo


def _head(repo):
    return _git(repo, "rev-parse", "HEAD").stdout.strip()


def _status(repo):
    return _git(repo, "status", "--porcelain").stdout


def _make_diverged_row(repo, branch="row/r1"):
    """Row branch with one commit, plus a divergent main commit (a merge commit)."""
    _git(repo, "checkout", "-q", "-b", branch)
    (repo / "row.txt").write_text("row work\n")
    _git(repo, "add", "row.txt")
    _git(repo, "commit", "-q", "-m", "row work")
    row_sha = _head(repo)
    _git(repo, "checkout", "-q", "main")
    (repo / "main.txt").write_text("main work\n")
    _git(repo, "add", "main.txt")
    _git(repo, "commit", "-q", "-m", "main work")
    return row_sha


def test_clean_merge_into_main(tmp_path):
    repo = _init_repo(tmp_path)
    row_sha = _make_diverged_row(repo)
    main_before = _head(repo)
    qpath = tmp_path / "q.json"
    landing_queue.enqueue(qpath, row="r1", branch="row/r1",
                          worktree=str(tmp_path / "wt-r1"), sha=row_sha, status="queued")

    res = landing_apply.apply_land(repo, branch="row/r1", decision="land",
                                   row="r1", queue=qpath)

    assert res.ok is True
    assert res.landed is True
    assert res.status == "landed"
    assert res.status == "land"
    assert res.row_sha == row_sha
    # Both sides are on main now, and the row head is in main's history.
    assert (repo / "row.txt").read_text() == "row work\n"
    assert (repo / "main.txt").read_text() == "main work\n"
    new_main = _head(repo)
    assert new_main != main_before
    assert res.landed_sha == new_main
    assert res.main_sha == new_main
    assert _git(repo, "merge-base", "--is-ancestor", row_sha, "main").returncode == 0
    assert _status(repo) == ""
    # The landed sha is recorded on the existing queue item, not a new one.
    items = landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["row"] == "r1"
    assert items[0]["branch"] == "row/r1"
    assert items[0]["status"] == "landed"
    assert items[0]["sha"] == new_main
    assert items[0]["landed_sha"] == new_main
    assert items[0]["row_sha"] == row_sha
    assert items[0]["worktree"] == str(tmp_path / "wt-r1")


def test_conflict_aborts_leaving_main_unchanged(tmp_path):
    repo = _init_repo(tmp_path)
    _git(repo, "checkout", "-q", "-b", "row/r1")
    (repo / "shared.txt").write_text("row version\n")
    _git(repo, "add", "shared.txt")
    _git(repo, "commit", "-q", "-m", "row version")
    row_sha = _head(repo)
    _git(repo, "checkout", "-q", "main")
    (repo / "shared.txt").write_text("main version\n")
    _git(repo, "add", "shared.txt")
    _git(repo, "commit", "-q", "-m", "main version")
    main_before = _head(repo)
    qpath = tmp_path / "q.json"
    landing_queue.enqueue(qpath, row="r1", branch="row/r1",
                          worktree=str(tmp_path / "wt-r1"), sha=row_sha, status="queued")

    res = landing_apply.apply_land(repo, branch="row/r1", decision="land",
                                   row="r1", queue=qpath)

    assert res.ok is False
    assert res.landed is False
    assert res.status == "conflict"
    assert "shared.txt" in list(res.conflicts)
    # Main is exactly as it was: same sha, clean tree, main's content intact.
    assert _head(repo) == main_before
    assert _status(repo) == ""
    assert (repo / "shared.txt").read_text() == "main version\n"
    assert _git(repo, "rev-parse", "-q", "--verify", "MERGE_HEAD").returncode != 0
    # Nothing was recorded as landed.
    items = landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["status"] == "queued"
    assert items[0].get("landed_sha") is None


def test_refusal_of_dirty_main_checkout(tmp_path):
    repo = _init_repo(tmp_path)
    _make_diverged_row(repo)
    main_before = _head(repo)
    (repo / "README.md").write_text("uncommitted change\n")

    res = landing_apply.apply_land(repo, branch="row/r1", decision="land", row="r1")

    assert res.ok is False
    assert res.landed is False
    assert res.status == "refused"
    assert "dirty" in res.reason.lower()
    # Refusal changed nothing: same head, dirty file still dirty, row not merged.
    assert _head(repo) == main_before
    assert "README.md" in _status(repo)
    assert not (repo / "row.txt").exists()


def test_refusal_when_decision_is_not_land(tmp_path):
    repo = _init_repo(tmp_path)
    _make_diverged_row(repo)
    main_before = _head(repo)
    qpath = tmp_path / "q.json"

    res = landing_apply.apply_land(repo, branch="row/r1", decision="send_back",
                                   row="r1", queue=qpath)

    assert res.ok is False
    assert res.landed is False
    assert res.status == "refused"
    assert "decision" in res.reason.lower()
    assert _head(repo) == main_before
    assert _status(repo) == ""
    assert not (repo / "row.txt").exists()
    # No landed record was written for a refused row.
    assert landing_queue.list(qpath) == []


def test_refusal_of_decision_object_not_land(tmp_path):
    repo = _init_repo(tmp_path)
    _make_diverged_row(repo)
    main_before = _head(repo)
    decision = landing_decide.Decision("hold", "gate is holding this row")

    res = landing_apply.apply_land(repo, "row/r1", decision)

    assert res.ok is False
    assert res.status == "refused"
    assert _head(repo) == main_before
    assert not (repo / "row.txt").exists()


def test_refusal_when_not_on_main_branch(tmp_path):
    repo = _init_repo(tmp_path)
    _make_diverged_row(repo)
    # Stand on the row branch itself: applying must refuse a wrong current branch.
    _git(repo, "checkout", "-q", "row/r1")
    row_head = _head(repo)

    res = landing_apply.apply_land(repo, branch="row/r1", decision="land", row="r1")

    assert res.ok is False
    assert res.status == "refused"
    assert "branch" in res.reason.lower()
    assert _head(repo) == row_head
    assert _status(repo) == ""


def test_clean_merge_records_new_queue_item(tmp_path):
    # No pre-existing queue item: landing creates the landed record.
    repo = _init_repo(tmp_path)
    row_sha = _make_diverged_row(repo)
    qpath = tmp_path / "q.json"
    decision = landing_decide.Decision("land", "tests passed")

    res = landing_apply.apply_land(repo, "row/r1", decision, queue=qpath)

    assert res.ok is True
    assert res.landed_sha == _head(repo)
    items = landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["branch"] == "row/r1"
    assert items[0]["status"] == "landed"
    assert items[0]["sha"] == res.landed_sha
    assert items[0]["row_sha"] == row_sha
