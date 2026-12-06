import os
import subprocess
import time

import pytest

from superleader import worktree_status


def _git_init(root):
    root.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "config", "user.email", "a@b.invalid"], cwd=str(root), check=True)
    subprocess.run(["git", "config", "user.name", "demo"], cwd=str(root), check=True)
    (root / "README.md").write_text("demo\n", encoding="utf-8")
    subprocess.run(["git", "add", "README.md"], cwd=str(root), check=True)
    subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=str(root), check=True)
    return root


def _make_worktree(root, name):
    wt = root / ".worktrees" / name
    wt.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["git", "worktree", "add", "-b", "burst/" + name, str(wt), "HEAD"],
        cwd=str(root),
        check=True,
    )
    return wt


def test_clean_worktree_reports_ok_true(tmp_path):
    root = _git_init(tmp_path / "root")
    wt = _make_worktree(root, "row-1")
    res = worktree_status.status(str(root), str(wt))
    assert res["ok"] is True
    assert res["untracked"] == []


def test_dirty_worktree_lists_untracked(tmp_path):
    root = _git_init(tmp_path / "root")
    wt = _make_worktree(root, "row-1")
    (wt / "scratch.txt").write_text("x\n", encoding="utf-8")
    res = worktree_status.status(str(root), str(wt))
    assert res["ok"] is False
    assert "scratch.txt" in res["untracked"]


def test_path_outside_root_rejected(tmp_path):
    root = _git_init(tmp_path / "root")
    outside = tmp_path / "outside"
    outside.mkdir()
    with pytest.raises(ValueError):
        worktree_status.status(str(root), str(outside))


def test_scan_all_worktrees(tmp_path):
    root = _git_init(tmp_path / "root")
    wt = _make_worktree(root, "row-1")
    (wt / "scratch.txt").write_text("x\n", encoding="utf-8")
    res = worktree_status.statuses(str(root))
    # main + worktree
    assert len(res) >= 2
    dirties = [r for r in res if not r["ok"] and "scratch.txt" in r.get("untracked", [])]
    assert len(dirties) == 1


def test_inside_root(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    inside = root / "a" / "b"
    inside.mkdir(parents=True)
    assert worktree_status.inside_root(str(root), str(inside)) is True
    assert worktree_status.inside_root(str(root), str(tmp_path / "other")) is False


def test_single_path_status(tmp_path):
    root = _git_init(tmp_path / "root")
    res = worktree_status.status(str(root))
    # hybrid supports dict access
    assert res["ok"] is True
