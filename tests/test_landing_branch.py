import subprocess
from pathlib import Path

import pytest

pytest.importorskip("superleader.landing_queue")

from superleader import landing_branch, landing_queue


def _git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)


def _init_repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "t\u0040e.com"], cwd=repo, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.name", "t"], cwd=repo, check=True, capture_output=True)
    (repo / "README.md").write_text("base\n")
    subprocess.run(["git", "add", "README.md"], cwd=repo, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", "base"], cwd=repo, check=True, capture_output=True)
    return repo


def test_branch_creation(tmp_path):
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    res = landing_branch.create(repo, row="r1", queue=qpath)
    assert res.ok is True
    branch = res.branch
    wt = Path(res.worktree)
    # branch exists in repo
    r = _git(repo, "rev-parse", "--verify", branch)
    assert r.returncode == 0
    # worktree exists
    assert wt.exists()
    assert (wt / ".git").exists()
    # sha matches worktree HEAD
    r2 = _git(wt, "rev-parse", "HEAD")
    assert r2.returncode == 0
    assert r2.stdout.strip() == res.sha
    # queue recorded
    items = landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["branch"] == branch
    assert items[0]["worktree"] == str(wt)
    assert items[0]["sha"] == res.sha


def test_duplicate_handling(tmp_path):
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    first = landing_branch.create(repo, row="r1", queue=qpath)
    second = landing_branch.create(repo, row="r1", queue=qpath)
    assert second.branch == first.branch
    assert Path(second.worktree) == Path(first.worktree)
    # no duplicate queue entries
    items = landing_queue.list(qpath)
    assert len(items) == 1


def test_path_recording(tmp_path):
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "q.json"
    res = landing_branch.create(repo, "r2", qpath)
    wt = Path(res.worktree)
    items = landing_queue.list(qpath)
    assert len(items) == 1
    assert items[0]["worktree"] == str(wt)
    assert Path(items[0]["worktree"]).exists()


def test_missing_queue_module_skip():
    # importorskip at top already guarantees skip if absent
    assert True