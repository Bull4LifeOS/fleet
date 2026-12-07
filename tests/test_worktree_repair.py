"""Tests for superleader.worktree_repair: forget ghosts, delete nothing.

Every test builds a throw-away git repository in ``tmp_path`` -- no network.
Vanished worktrees are simulated by deleting the directory by hand while
git still holds the registration, which is exactly the crash aftermath
``repair`` exists to clean up.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from superleader import worktree_repair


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


def _add_worktree(repo, wt, branch):
    """Add a worktree at ``wt`` on a new branch ``branch``."""
    _git(repo, "worktree", "add", str(wt), "-b", branch)
    return wt


def _canon(path):
    """Canonical string for one path, for comparing git output with ours.

    Git lists worktree paths in its own spelling (a symlinked temp
    ancestor resolved). Resolving both sides compares directory identity
    instead of spelling.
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


def test_dry_run_reports_missing_and_keeps_registration(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-gone", "gone-branch")
    shutil.rmtree(wt)
    assert not wt.exists()
    assert _contains(_listed_worktrees(repo), wt), (
        "git must still list the ghost before repair is asked"
    )

    # No dry_run argument: the default must be a safe dry run.
    res = worktree_repair.repair(repo)

    assert res.dry_run is True
    assert _contains(res.missing, wt)
    assert _contains(res.would_prune, wt)
    assert res.pruned == []
    assert _contains(_listed_worktrees(repo), wt), (
        "a dry run must leave the registration listed"
    )
    assert _contains(res.kept, repo), "the main worktree is kept"


def test_apply_forgets_missing_but_keeps_main_and_survivor(tmp_path):
    repo = _make_repo(tmp_path)
    gone = _add_worktree(repo, tmp_path / "wt-gone", "gone-branch")
    survivor = _add_worktree(repo, tmp_path / "wt-survivor", "survivor-branch")
    shutil.rmtree(gone)

    res = worktree_repair.repair(repo, dry_run=False)

    assert res.dry_run is False
    assert _contains(res.missing, gone)
    assert _contains(res.pruned, gone)
    assert res.would_prune == [], "would_prune is the dry-run projection"
    listed = _listed_worktrees(repo)
    assert not _contains(listed, gone), "the ghost registration is forgotten"
    assert _contains(listed, repo), "the main worktree stays listed"
    assert _contains(listed, survivor), "the surviving worktree stays listed"
    assert survivor.exists(), "repair never deletes a directory"
    assert _contains(res.kept, repo)
    assert _contains(res.kept, survivor)


def test_locked_and_symlink_paths_survive_repair(tmp_path):
    repo = _make_repo(tmp_path)
    locked = _add_worktree(repo, tmp_path / "wt-locked", "locked-branch")
    _git(repo, "worktree", "lock", "--reason", "keep me", str(locked))
    shutil.rmtree(locked)  # vanished, but locked: git must not prune it

    sym_wt = _add_worktree(repo, tmp_path / "wt-symlink", "symlink-branch")
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "marker.txt").write_text("do not delete\n")
    shutil.rmtree(sym_wt)
    try:
        sym_wt.symlink_to(outside, target_is_directory=True)
    except OSError:
        pytest.skip("creating a symbolic link is not permitted here")
    assert _contains(_listed_worktrees(repo), sym_wt), (
        "git must still list the symlinked worktree before repair"
    )

    res = worktree_repair.repair(repo, dry_run=False)

    assert _contains(res.skipped, locked) or _contains(res.kept, locked)
    assert _contains(res.skipped, sym_wt) or _contains(res.kept, sym_wt)
    assert not _contains(res.missing, locked)
    assert not _contains(res.missing, sym_wt)
    assert not _contains(res.pruned, locked)
    assert not _contains(res.pruned, sym_wt)
    assert res.pruned == [], "no safe candidate means no prune at all"
    listed = _listed_worktrees(repo)
    assert _contains(listed, locked), "the locked registration survives"
    assert _contains(listed, sym_wt), "the symlink registration survives"
    assert not locked.exists(), "repair must not recreate or delete anything"
    assert sym_wt.is_symlink(), "the link itself is left alone"
    assert (outside / "marker.txt").read_text() == "do not delete\n"


def test_existing_locked_worktree_is_kept(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-locked", "locked-branch")
    _git(repo, "worktree", "lock", "--reason", "keep me", str(wt))

    res = worktree_repair.repair(repo, dry_run=False)

    assert _contains(res.kept, wt)
    assert res.missing == [] and res.pruned == []
    assert wt.exists() and (wt / "a.txt").exists()
    assert _contains(_listed_worktrees(repo), wt)


def test_bare_entry_is_skipped(tmp_path):
    repo = _make_repo(tmp_path)
    bare = tmp_path / "bare.git"
    _git(repo, "clone", "-q", "--bare", str(repo), str(bare))

    res = worktree_repair.repair(bare, dry_run=False)

    assert _contains(res.skipped, bare) or _contains(res.kept, bare)
    assert res.missing == [] and res.pruned == []
    assert _contains(_listed_worktrees(bare), bare)
    assert bare.exists()


def test_healthy_repo_has_nothing_to_prune(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-ok", "ok-branch")

    res = worktree_repair.repair(repo, dry_run=False)

    assert res.missing == [] and res.would_prune == [] and res.pruned == []
    assert _contains(res.kept, repo)
    assert _contains(res.kept, wt)
    assert _contains(_listed_worktrees(repo), wt)


def test_path_replaced_by_regular_file_is_missing_and_file_untouched(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-gone", "gone-branch")
    shutil.rmtree(wt)
    wt.write_text("not a directory\n")

    res = worktree_repair.repair(repo, dry_run=False)

    assert _contains(res.missing, wt)
    assert _contains(res.pruned, wt)
    assert not _contains(_listed_worktrees(repo), wt)
    assert wt.exists() and not wt.is_dir(), "repair never deletes the path"
    assert wt.read_text() == "not a directory\n"


def test_non_repository_raises(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()

    with pytest.raises(ValueError):
        worktree_repair.repair(empty)


def test_result_mapping_and_dict_view(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-gone", "gone-branch")
    shutil.rmtree(wt)

    res = worktree_repair.repair(repo, dry_run=True)

    data = res.to_dict()
    assert data["dry_run"] is True
    assert _contains(data["missing"], wt)
    assert _contains(data["would_prune"], wt)
    assert res["missing"] == data["missing"]
    assert res.get("pruned") == []
    assert res.get("no-such-key") is None
