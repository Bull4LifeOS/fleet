"""Tests for superleader.worktree_prune: merged worktrees go, the rest stay.

Every git call in the setup asserts its own success, so a failure names the
command that failed instead of surfacing later as a confusing error at the
symlink or assertion line. Symlink creation is guarded: on a platform that
forbids it the link test skips rather than failing.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from superleader import worktree_prune


def _git(cwd, *args):
    """Run one git command in ``cwd``, asserting it succeeded."""
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "t")
    env.setdefault("GIT_AUTHOR_EMAIL", "t@t.invalid")
    env.setdefault("GIT_COMMITTER_NAME", "t")
    env.setdefault("GIT_COMMITTER_EMAIL", "t@t.invalid")
    env.setdefault("GIT_PAGER", "cat")
    result = subprocess.run(
        ["git", "-C", str(cwd), *args],
        capture_output=True, text=True, env=env,
    )
    assert result.returncode == 0, "git %s failed: %s" % (
        " ".join(args), result.stderr.strip(),
    )
    return result


def _make_repo(tmp_path, name="repo"):
    """Create a fresh repo on branch ``main`` with one committed file."""
    repo = tmp_path / name
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t@t.invalid")
    _git(repo, "config", "user.name", "t")
    (repo / "a.txt").write_text("hi\n")
    _git(repo, "add", "a.txt")
    _git(repo, "commit", "-q", "-m", "init")
    return repo


def _add_worktree(repo, wt, branch, merged=False):
    """Add a worktree on ``branch`` with one commit, merged into main if asked."""
    _git(repo, "branch", branch)
    _git(repo, "worktree", "add", str(wt), branch)
    (wt / "b.txt").write_text(branch + "\n")
    _git(wt, "add", "b.txt")
    _git(wt, "commit", "-q", "-m", "feat " + branch)
    if merged:
        _git(repo, "merge", "-q", "--no-ff", "-m", "merge " + branch, branch)
    return wt


def _canon(path):
    """Canonical string for one path, for comparing git output with ours.

    Git lists worktree paths in its own form: forward slashes even on
    Windows, and with a symlinked temp ancestor resolved. ``str(Path)``
    keeps the platform separator and any link in the prefix, so a raw
    string comparison fails although both strings name the same
    directory (this is what made ``test_dry_run_does_not_remove`` red
    on a platform whose ``str(Path)`` differs from git's listing).
    Resolving both sides compares directory identity instead.
    """
    return str(Path(path).resolve())


def _contains(paths, path):
    """True when ``path`` names one of ``paths``, modulo git's spelling."""
    return _canon(path) in [_canon(p) for p in paths]


def _listed_worktrees(repo):
    """Canonical paths git currently lists as worktrees of ``repo``."""
    out = _git(repo, "worktree", "list", "--porcelain").stdout
    return [
        _canon(line[len("worktree "):])
        for line in out.splitlines()
        if line.startswith("worktree ")
    ]


def test_merged_removed_unmerged_kept(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "repo" / "wt-merged", "merged-branch", merged=True)
    wt2 = _add_worktree(repo, tmp_path / "repo" / "wt-unmerged", "unmerged-branch")

    res = worktree_prune.prune(repo)

    assert not wt.exists(), "merged worktree should be removed"
    assert _contains(res.removed, wt)
    assert wt2.exists(), "unmerged worktree should be kept"
    assert _contains(res.kept, wt2)
    assert repo.exists(), "the main repository must survive pruning"


def test_unmerged_kept(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, repo / "wt-unmerged", "unmerged-branch")

    res = worktree_prune.prune(repo)

    assert wt.exists()
    assert _contains(res.kept, wt)
    assert res.removed == []


def test_main_worktree_kept(tmp_path):
    repo = _make_repo(tmp_path)

    res = worktree_prune.prune(repo)

    assert repo.exists() and (repo / ".git").exists()
    assert res.removed == []
    assert any(Path(p).resolve() == repo.resolve() for p in res.kept)


def test_dirty_merged_worktree_kept(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, repo / "wt-merged", "merged-branch", merged=True)
    (wt / "untracked.txt").write_text("do not lose me\n")

    res = worktree_prune.prune(repo)

    assert wt.exists(), "a dirty worktree must be kept by the clean guard"
    assert _contains(res.kept, wt)
    assert not _contains(res.removed, wt)


def test_links_outside_root_not_followed(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, repo / "wt-merged", "merged-branch", merged=True)
    kept_wt = _add_worktree(repo, repo / "wt-unmerged", "unmerged-branch")
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "marker.txt").write_text("do not delete\n")

    # Replace the merged worktree's directory with a link to the outside
    # directory while git still lists that worktree, so prune really does
    # encounter the link (a link git no longer lists would be vacuous).
    shutil.rmtree(wt)
    assert not wt.exists()
    try:
        wt.symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip("creating a symbolic link is not permitted here")
    assert _contains(_listed_worktrees(repo), wt)

    res = worktree_prune.prune(repo)

    assert (outside / "marker.txt").read_text() == "do not delete\n"
    assert wt.is_symlink(), "the link itself must be left alone, not followed"
    assert _contains(res.skipped, wt)
    assert not _contains(res.removed, wt)
    assert kept_wt.exists(), "the unmerged worktree must also be kept"


def test_worktree_outside_root_skipped(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(
        repo, tmp_path / "outside-wt", "merged-branch", merged=True
    )

    res = worktree_prune.prune(repo)

    assert wt.exists(), "a worktree resolving outside the root must be kept"
    assert (wt / "b.txt").exists()
    assert _contains(res.skipped, wt)
    assert not _contains(res.removed, wt)


def test_dry_run_does_not_remove(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, repo / "wt-merged", "merged-branch", merged=True)

    res = worktree_prune.prune(repo, dry_run=True)

    assert wt.exists()
    assert _contains(res.removed, wt)
    assert _contains(_listed_worktrees(repo), wt)


def test_non_repository_raises(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()

    with pytest.raises(ValueError):
        worktree_prune.prune(empty)


def test_prune_with_row_modules_when_present(tmp_path):
    # Core behaviour above works without rows 1-2; this one only runs
    # when both have landed, exercising the row-1 listing path.
    pytest.importorskip("superleader.worktree")
    pytest.importorskip("superleader.worktree_clean")
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, repo / "wt-merged", "merged-branch", merged=True)

    res = worktree_prune.prune(repo)

    assert not wt.exists()
    assert _contains(res.removed, wt)
