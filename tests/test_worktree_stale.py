"""Tests for superleader.worktree_stale: old clean linked worktrees are stale.

Every repository is built in ``tmp_path`` with real git and no network.
Commit dates for old work are set in the past through the
``GIT_AUTHOR_DATE`` and ``GIT_COMMITTER_DATE`` environment variables, and
``report``/``candidates`` are always called with a fixed injected ``now``
so ages do not depend on when the suite runs.
"""

import os
import shutil
import subprocess
from pathlib import Path

from superleader import worktree_stale

DAY = 24 * 60 * 60
NOW = 1735689600  # 2025-01-01T00:00:00Z
OLD_EPOCH = NOW - 30 * DAY
OLDER_EPOCH = NOW - 60 * DAY
FRESH_EPOCH = NOW - 1 * DAY


def _git(cwd, *args, epoch=None):
    """Run one git command in ``cwd``, asserting it succeeded.

    When ``epoch`` is given, both the author and committer dates of any
    commit are set to it through the environment, so ``git log -1
    --format=%ct`` in a worktree reports exactly that time.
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


def _add_worktree(repo, wt, branch, epoch):
    """Add a linked worktree on ``branch`` whose last commit is at ``epoch``."""
    _git(repo, "branch", branch)
    _git(repo, "worktree", "add", "-q", str(wt), branch)
    (wt / "b.txt").write_text(branch + "\n")
    _git(wt, "add", "b.txt")
    _git(wt, "commit", "-q", "-m", "feat " + branch, epoch=epoch)
    return wt


def _canon(path):
    """Canonical string for one path, for comparing git output with ours."""
    return str(Path(path).resolve())


def _by_path(entries, path):
    """The single report entry naming ``path`` (compared by identity)."""
    wanted = _canon(path)
    matches = [e for e in entries if _canon(e["path"]) == wanted]
    assert len(matches) == 1, "expected one entry for %s, got %r" % (path, entries)
    return matches[0]


def _paths(entries):
    """Canonical paths of report entries, in report order."""
    return [_canon(e["path"]) for e in entries]


def test_old_clean_worktree_is_stale_and_candidate(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-old", "old-branch", OLD_EPOCH)

    entries = worktree_stale.report(repo, now=NOW)
    entry = _by_path(entries, wt)

    assert entry["branch"] == "old-branch"
    assert entry["last_commit_epoch"] == OLD_EPOCH
    assert entry["age_days"] == 30.0
    assert entry["dirty"] is False
    assert entry["locked"] is False
    assert entry["stale"] is True
    assert _canon(wt) in _paths(worktree_stale.candidates(repo, now=NOW))


def test_fresh_clean_worktree_is_not_stale(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-fresh", "fresh-branch", FRESH_EPOCH)

    entries = worktree_stale.report(repo, now=NOW)
    entry = _by_path(entries, wt)

    assert entry["last_commit_epoch"] == FRESH_EPOCH
    assert entry["age_days"] == 1.0
    assert entry["dirty"] is False
    assert entry["locked"] is False
    assert entry["stale"] is False
    assert _canon(wt) not in _paths(worktree_stale.candidates(repo, now=NOW))


def test_old_dirty_worktree_is_not_stale(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-dirty", "dirty-branch", OLD_EPOCH)
    (wt / "untracked.txt").write_text("do not lose me\n")

    entry = _by_path(worktree_stale.report(repo, now=NOW), wt)

    assert entry["age_days"] == 30.0
    assert entry["dirty"] is True
    assert entry["locked"] is False
    assert entry["stale"] is False
    assert _canon(wt) not in _paths(worktree_stale.candidates(repo, now=NOW))


def test_old_locked_clean_worktree_is_not_stale(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-locked", "locked-branch", OLD_EPOCH)
    _git(repo, "worktree", "lock", str(wt))

    entry = _by_path(worktree_stale.report(repo, now=NOW), wt)

    assert entry["age_days"] == 30.0
    assert entry["dirty"] is False
    assert entry["locked"] is True
    assert entry["stale"] is False
    assert _canon(wt) not in _paths(worktree_stale.candidates(repo, now=NOW))


def test_main_excluded_and_stale_oldest_first(tmp_path):
    repo = _make_repo(tmp_path)
    newer_old = _add_worktree(repo, tmp_path / "wt-30", "branch-30", OLD_EPOCH)
    oldest = _add_worktree(repo, tmp_path / "wt-60", "branch-60", OLD_EPOCH - DAY * 30)
    assert _git(oldest, "log", "-1", "--format=%ct").stdout.strip() == str(OLDER_EPOCH)

    entries = worktree_stale.report(repo, now=NOW)

    assert _canon(repo) not in _paths(entries), "main worktree must never appear"
    assert _paths(entries) == [_canon(oldest), _canon(newer_old)]
    assert [e["age_days"] for e in entries] == [60.0, 30.0]
    candidates = worktree_stale.candidates(repo, now=NOW)
    assert _paths(candidates) == [_canon(oldest), _canon(newer_old)]


def test_detached_worktree_branch_is_none(tmp_path):
    repo = _make_repo(tmp_path)
    wt = tmp_path / "wt-detached"
    _git(repo, "worktree", "add", "-q", "--detach", str(wt), "main")
    (wt / "b.txt").write_text("detached\n")
    _git(wt, "add", "b.txt")
    _git(wt, "commit", "-q", "-m", "detached work", epoch=OLD_EPOCH)

    entry = _by_path(worktree_stale.report(repo, now=NOW), wt)

    assert entry["branch"] is None
    assert entry["last_commit_epoch"] == OLD_EPOCH
    assert entry["dirty"] is False
    assert entry["stale"] is True


def test_missing_worktree_head_is_unreadable_not_stale(tmp_path):
    repo = _make_repo(tmp_path)
    wt = _add_worktree(repo, tmp_path / "wt-gone", "gone-branch", OLD_EPOCH)
    shutil.rmtree(wt)

    entry = _by_path(worktree_stale.report(repo, now=NOW), wt)

    assert entry["last_commit_epoch"] is None
    assert entry["age_days"] is None
    assert entry["dirty"] is True
    assert entry["stale"] is False
    assert _canon(wt) not in _paths(worktree_stale.candidates(repo, now=NOW))


def test_bare_entry_excluded_but_linked_listed(tmp_path):
    repo = _make_repo(tmp_path)
    bare = tmp_path / "bare.git"
    _git(tmp_path, "clone", "-q", "--bare", str(repo), str(bare))
    wt = tmp_path / "wt-from-bare"
    _git(bare, "worktree", "add", "-q", str(wt), "-b", "bare-branch")

    entries = worktree_stale.report(bare, now=NOW)

    assert _canon(bare) not in _paths(entries), "bare entry must be excluded"
    entry = _by_path(entries, wt)
    assert entry["branch"] == "bare-branch"
    assert entry["last_commit_epoch"] == FRESH_EPOCH
    assert entry["stale"] is False
