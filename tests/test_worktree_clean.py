import os
import time

import pytest

pytest.importorskip("superleader.worktree")

from superleader import worktree_clean


def _make_tree(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    return root


def test_aborts_when_not_ok(tmp_path):
    root = _make_tree(tmp_path)
    wt = root / "wt_dirty"
    wt.mkdir()
    (wt / "untracked.txt").write_text("x")
    import subprocess
    subprocess.run(["git", "init", "-q"], cwd=wt, check=True)
    now = time.time()
    res = worktree_clean.cleanup(root, [wt], now=now)
    assert wt.exists()
    assert res.removed == []


def test_clean_tree_removed(tmp_path):
    root = _make_tree(tmp_path)
    wt = root / "wt_clean"
    wt.mkdir()
    now = time.time()
    res = worktree_clean.cleanup(root, [wt], now=now)
    assert not wt.exists()
    assert wt in res.removed


def test_stale_reported(tmp_path):
    root = _make_tree(tmp_path)
    wt = root / "wt_stale"
    wt.mkdir()
    old = time.time() - 5 * 86400
    os.utime(wt, (old, old))
    now = time.time()
    res = worktree_clean.cleanup(root, [wt], now=now, max_age_days=3)
    assert wt.exists()
    assert wt in res.stale
    assert wt in res.aborted


def test_outside_root_not_removed(tmp_path):
    root = _make_tree(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "f.txt").write_text("x")
    now = time.time()
    res = worktree_clean.cleanup(root, [outside], now=now)
    assert outside.exists()
    assert outside not in res.removed
    assert outside in res.skipped or outside in res.aborted


def test_symlink_not_removed(tmp_path):
    root = _make_tree(tmp_path)
    target = tmp_path / "target"
    target.mkdir()
    link = root / "linkwt"
    try:
        link.symlink_to(target, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("symlink unsupported")
    now = time.time()
    res = worktree_clean.cleanup(root, [link], now=now)
    assert link.is_symlink() or link.exists()
    assert link not in res.removed


def test_aliases_exist():
    assert callable(worktree_clean.clean)
    assert callable(worktree_clean.remove)
    assert callable(worktree_clean.sweep)
