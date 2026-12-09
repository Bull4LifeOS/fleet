"""Tests for superleader.worktree_sweep: one cleanup report for the lead.

Every repository is built in ``tmp_path`` with real git and no network. The
sweep is asked with a fixed ``now``, and commit dates are set in the past
through the ``GIT_AUTHOR_DATE`` / ``GIT_COMMITTER_DATE`` environment
variables, so the stale group does not depend on when the suite runs.

One repository holds all four groups at once: a ghost registration (its
directory deleted by hand), a merged clean worktree, a dirty tracked-edit
worktree and an old clean unmerged worktree.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from superleader import worktree_repair, worktree_sweep

DAY = 24 * 60 * 60
NOW = 1735689600  # 2025-01-01T00:00:00Z
FRESH_EPOCH = NOW - 1 * DAY
OLD_EPOCH = NOW - 30 * DAY


def _git(cwd, *args, epoch=None):
    """Run one git command in ``cwd``, asserting it succeeded.

    With ``epoch`` both the author and committer dates of any commit are
    set to it through the environment, so ``git log -1 --format=%ct``
    reports exactly that time.
    """
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "t")
    env.setdefault("GIT_AUTHOR_EMAIL", "t@t.invalid")
    env.setdefault("GIT_COMMITTER_NAME", "t")
    env.setdefault("GIT_COMMITTER_EMAIL", "t@t.invalid")
    env.setdefault("GIT_PAGER", "cat")
    if epoch is not None:
        stamp = "@%d +0000" % (epoch,)
        env["GIT_AUTHOR_DATE"] = stamp
        env["GIT_COMMITTER_DATE"] = stamp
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
    _git(repo, "commit", "-q", "-m", "init", epoch=FRESH_EPOCH)
    return repo


def _add_worktree(repo, wt, branch, epoch=FRESH_EPOCH, merged=False):
    """Add a worktree on ``branch`` with one commit, merged into main if asked."""
    _git(repo, "branch", branch)
    _git(repo, "worktree", "add", "-q", str(wt), branch)
    (wt / "b.txt").write_text(branch + "\n")
    _git(wt, "add", "b.txt")
    _git(wt, "commit", "-q", "-m", "feat " + branch, epoch=epoch)
    if merged:
        _git(repo, "merge", "-q", "--no-ff", "-m", "merge " + branch, branch)
    return wt


def _canon(path):
    """Canonical string for one path, for comparing git output with ours.

    Git lists worktree paths in its own spelling, and a temporary
    directory may be reached through a link, so a raw string comparison
    fails although both strings name the same directory. Resolving both
    sides compares directory identity instead.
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


def _fixture(tmp_path):
    """The shared repo with one ghost, merged, dirty, stale and fresh tree.

    The fresh tree is the control: an unmerged, clean worktree whose last
    commit is recent, so no group may claim it.
    """
    repo = _make_repo(tmp_path)
    ghost = _add_worktree(repo, repo / "wt-ghost", "ghost-branch")
    merged = _add_worktree(
        repo, repo / "wt-merged", "merged-branch", merged=True)
    dirty = _add_worktree(repo, repo / "wt-dirty", "dirty-branch")
    (dirty / "a.txt").write_text("edited but not committed\n")
    stale = _add_worktree(
        repo, repo / "wt-stale", "stale-branch", epoch=OLD_EPOCH)
    fresh = _add_worktree(repo, repo / "wt-fresh", "fresh-branch")
    shutil.rmtree(ghost)
    return repo, ghost, merged, dirty, stale, fresh


def test_dry_run_reports_each_group_and_removes_nothing(tmp_path):
    repo, ghost, merged, dirty, stale, fresh = _fixture(tmp_path)

    res = worktree_sweep.sweep(repo, now=NOW)

    assert res.dry_run is True
    assert _canon(res.root) == _canon(repo)
    assert _contains(res.ghosts, ghost)
    assert _contains(res.merged, merged)
    assert _contains(res.stale, stale)
    assert _contains(res.dirty, dirty)
    assert res.errors == []
    assert _contains(res.kept, dirty)
    assert _contains(res.kept, stale)
    assert _contains(res.kept, fresh)
    assert _contains(res.kept, repo), "the main tree is kept, not swept away"
    assert not _contains(res.kept, merged), (
        "a merged tree a prune would remove is not kept"
    )
    assert not _contains(res.stale, fresh), "the fresh tree is not idle"
    assert not _contains(res.dirty, fresh), "the fresh tree is clean"
    assert _contains(_listed_worktrees(repo), ghost), (
        "a dry run must leave the ghost registration listed"
    )
    assert merged.exists(), "a dry run must not remove the merged worktree"
    assert dirty.exists()
    assert (dirty / "a.txt").read_text() == "edited but not committed\n"
    assert stale.exists(), "a dry run must not remove the stale worktree"
    assert fresh.exists(), "a dry run must not touch the fresh worktree"


def test_apply_forgets_ghost_removes_merged_keeps_dirty(tmp_path):
    repo, ghost, merged, dirty, stale, fresh = _fixture(tmp_path)

    res = worktree_sweep.sweep(repo, now=NOW, dry_run=False)

    assert res.dry_run is False
    assert _contains(res.ghosts, ghost)
    assert _contains(res.merged, merged)
    assert _contains(res.dirty, dirty)
    assert _contains(res.stale, stale)
    assert _contains(res.kept, dirty)
    assert _contains(res.kept, fresh)
    assert not _contains(res.stale, fresh)
    assert res.errors == []
    assert not _contains(_listed_worktrees(repo), ghost), (
        "an applying run forgets the ghost registration"
    )
    assert not merged.exists(), "an applying run removes the merged worktree"
    assert dirty.exists(), "the dirty tracked edit must stay on disk"
    assert (dirty / "a.txt").read_text() == "edited but not committed\n"
    assert stale.exists(), "the sweep reports stale trees but never deletes one"
    assert fresh.exists(), "an applying run leaves an unmerged clean tree alone"


def test_apply_reports_only_verified_ghost_prunes(tmp_path, monkeypatch):
    repo, ghost, merged, _dirty, _stale, _fresh = _fixture(tmp_path)

    def fake_repair(root, dry_run=True):
        """A delegate whose prune kept the registration it found."""
        return worktree_repair.RepairResult(
            missing=[str(ghost)],
            pruned=[],
            dry_run=False,
            root=str(repo),
            repo=str(repo),
        )

    monkeypatch.setattr(worktree_repair, "repair", fake_repair)

    res = worktree_sweep.sweep(repo, now=NOW, dry_run=False)

    assert res.dry_run is False
    assert res.ghosts == [], "an applying run reports verified prunes only"
    assert _contains(res.merged, merged), "the prune still applied for real"
    assert not merged.exists()


def test_falsy_dry_run_is_still_a_dry_run(tmp_path):
    repo, _ghost, merged, _dirty, _stale, _fresh = _fixture(tmp_path)

    res = worktree_sweep.sweep(repo, now=NOW, dry_run=None)

    assert res.dry_run is True
    assert merged.exists(), "only an explicit dry_run=False may remove"


def test_to_dict_has_every_group(tmp_path):
    repo, ghost, _merged, _dirty, _stale, _fresh = _fixture(tmp_path)

    data = worktree_sweep.sweep(repo, now=NOW).to_dict()

    assert data["dry_run"] is True
    assert isinstance(data["root"], str)
    assert data["root"] != ""
    for key in ("ghosts", "merged", "stale", "dirty", "kept", "errors"):
        assert isinstance(data[key], list), key
    assert _contains(data["ghosts"], ghost)


def test_root_without_a_repository_raises(tmp_path):
    missing = tmp_path / "not-a-repo"

    with pytest.raises(ValueError):
        worktree_sweep.sweep(missing, now=NOW)


def test_bad_now_raises_before_anything_changes(tmp_path):
    repo, ghost, merged, _dirty, _stale, _fresh = _fixture(tmp_path)

    with pytest.raises(ValueError):
        worktree_sweep.sweep(repo, now=True, dry_run=False)

    assert _contains(_listed_worktrees(repo), ghost), (
        "a refused sweep must not have pruned anything"
    )
    assert merged.exists(), "a refused sweep must not have removed anything"


def test_delegated_errors_are_reported(tmp_path, monkeypatch):
    repo, ghost, merged, _dirty, _stale, _fresh = _fixture(tmp_path)

    def fake_repair(root, dry_run=True):
        """Repair as a delegate that found a ghost but could not prune it."""
        return worktree_repair.RepairResult(
            missing=[str(ghost)],
            dry_run=True,
            root=str(repo),
            repo=str(repo),
            errors=["git worktree prune: delegate refused"],
        )

    monkeypatch.setattr(worktree_repair, "repair", fake_repair)

    res = worktree_sweep.sweep(repo, now=NOW)

    assert "git worktree prune: delegate refused" in res.errors
    assert _contains(res.ghosts, ghost)
    assert merged.exists(), "a reported failure must not remove anything"