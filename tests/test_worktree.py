"""Tests for superleader.worktree: create, list and remove worktrees safely.

The safety promises under test are the brief's: creation refuses any path
that resolves outside the repository root, removal refuses a symlinked
worktree path (and never follows a link out of the tree), and listing is a
faithful parse of ``git worktree list --porcelain``. Git runs are real but
confined to ``tmp_path`` repositories; no network is touched.
"""

import shutil
import subprocess
from pathlib import Path

import pytest

from superleader import worktree


def _git(cwd, *args):
    """Run one git command in ``cwd``, asserting it succeeded."""
    result = subprocess.run(
        ["git", "-C", str(cwd), *args],
        capture_output=True, text=True,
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


def _link(target, link):
    """Create a directory symlink, skipping the test where links are barred."""
    try:
        link.symlink_to(target, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("creating a symbolic link is not permitted here")


SAMPLE_PORCELAIN = """\
worktree /some/repo
HEAD 1111111111111111111111111111111111111111
branch refs/heads/main

worktree /some/repo/.worktrees/row-1
HEAD 2222222222222222222222222222222222222222
branch refs/heads/burst/row-1
locked for landing

worktree /some/repo/.worktrees/detached-one
HEAD 3333333333333333333333333333333333333333
detached

worktree /some/bare.git
bare

worktree /some/repo/.worktrees/ghost
HEAD 4444444444444444444444444444444444444444
branch refs/heads/burst/ghost
prunable gitdir file points to non-existent location
"""


def test_parse_porcelain_records():
    records = worktree.parse_porcelain(SAMPLE_PORCELAIN)
    assert len(records) == 5

    main = records[0]
    assert main["worktree"] == "/some/repo"
    assert main["path"] == "/some/repo"
    assert main["HEAD"] == "1" * 40
    # The short name and the full ref both compare equal to branch.
    assert main["branch"] == "main"
    assert main["branch"] == "refs/heads/main"
    assert main["branch_name"] == "main"
    assert main["ref"] == "refs/heads/main"
    assert main["bare"] is False
    assert main["detached"] is False
    assert main["locked"] is False

    locked = records[1]
    assert locked["branch_name"] == "burst/row-1"
    assert locked["branch"] == "refs/heads/burst/row-1"
    assert locked["locked"] is True
    assert locked["lock_reason"] == "for landing"

    detached = records[2]
    assert detached["detached"] is True
    assert detached["branch"] is None
    assert detached["HEAD"] == "3" * 40

    bare = records[3]
    assert bare["bare"] is True

    ghost = records[4]
    assert ghost["prunable"] is True
    assert "non-existent" in ghost["prunable_reason"]


def test_parse_porcelain_empty_text():
    assert worktree.parse_porcelain("") == []
    assert worktree.parse_porcelain(None) == []


def test_inside_root(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    inside = root / "a" / "b"
    inside.mkdir(parents=True)
    assert worktree.inside_root(str(root), str(inside)) is True
    assert worktree.inside_root(str(root), str(root)) is True
    assert worktree.inside_root(str(root), str(tmp_path / "other")) is False
    assert worktree.inside_root(str(root), str(root / ".." / "other")) is False
    assert worktree.inside_root(None, str(inside)) is False
    assert worktree.inside_root(str(root), None) is False


def test_inside_root_follows_links_out(tmp_path):
    root = tmp_path / "root"
    outside = tmp_path / "outside"
    root.mkdir()
    outside.mkdir()
    _link(outside, root / "link")
    # A path through the link resolves outside, so it is outside the root.
    assert worktree.inside_root(str(root), str(root / "link" / "wt")) is False


def test_repo_root_from_subdirectory(tmp_path):
    repo = _make_repo(tmp_path)
    sub = repo / "sub" / "deep"
    sub.mkdir(parents=True)
    assert worktree.repo_root(sub) == repo.resolve()
    assert worktree.repo_root(str(repo)) == repo.resolve()


def test_repo_root_rejects_non_repository(tmp_path):
    plain = tmp_path / "plain"
    plain.mkdir()
    with pytest.raises(ValueError):
        worktree.repo_root(plain)


def test_create_and_list(tmp_path):
    repo = _make_repo(tmp_path)
    wt = repo / ".worktrees" / "row-1"

    result = worktree.create(repo, wt, branch="burst/row-1")

    assert wt.is_dir() and (wt / ".git").exists()
    assert (wt / "a.txt").read_text() == "hi\n"
    # The result unpacks as (path, branch) and also reads as the path itself.
    path, branch = result
    assert Path(path) == wt
    assert branch == "burst/row-1"
    assert str(result) == str(wt)
    assert Path(result) == wt
    assert result.path == wt
    assert result.branch == "burst/row-1"
    assert result["worktree"] == str(wt)
    assert result["branch_name"] == "burst/row-1"

    records = worktree.list_worktrees(repo)
    by_path = {Path(r["worktree"]).resolve(): r for r in records}
    assert repo.resolve() in by_path
    assert wt.resolve() in by_path
    assert by_path[wt.resolve()]["branch_name"] == "burst/row-1"
    assert by_path[wt.resolve()]["branch"] == "refs/heads/burst/row-1"
    assert by_path[wt.resolve()]["HEAD"]


def test_create_worktree_by_row_id(tmp_path):
    repo = _make_repo(tmp_path)

    path, branch = worktree.create_worktree(repo, "row-2")

    assert Path(path) == repo / ".worktrees" / "row-2"
    assert branch == "burst/row-2"
    assert (repo / ".worktrees" / "row-2" / ".git").exists()


def test_create_worktree_third_positional_is_base_or_new_branch(tmp_path):
    repo = _make_repo(tmp_path)

    # Docs shape: an existing ref in the third slot is the base ref, and
    # the branch still defaults to burst/<row_id> created from it.
    path, branch = worktree.create_worktree(repo, "row-3", "main")
    assert Path(path) == repo / ".worktrees" / "row-3"
    assert branch == "burst/row-3"

    # Git shape: a new name in the third slot is the branch to create.
    path, branch = worktree.create_worktree(repo, "row-4", "burst/custom")
    assert Path(path) == repo / ".worktrees" / "row-4"
    assert branch == "burst/custom"


def test_create_refuses_path_outside_root(tmp_path):
    repo = _make_repo(tmp_path)
    outside = tmp_path / "outside-wt"

    with pytest.raises(ValueError):
        worktree.create(repo, outside, branch="burst/escape")

    assert not outside.exists()


def test_create_refuses_dotdot_escape(tmp_path):
    repo = _make_repo(tmp_path)

    with pytest.raises(ValueError):
        worktree.create(repo, repo / ".." / "escape", branch="burst/escape")

    assert not (tmp_path / "escape").exists()


def test_create_worktree_row_id_cannot_escape(tmp_path):
    repo = _make_repo(tmp_path)

    with pytest.raises(ValueError):
        worktree.create_worktree(repo, "../escape")

    assert not (tmp_path / "escape").exists()


def test_create_refuses_repo_root_itself(tmp_path):
    repo = _make_repo(tmp_path)

    with pytest.raises(ValueError):
        worktree.create(repo, repo, branch="burst/self")


def test_create_refuses_symlink_escape(tmp_path):
    repo = _make_repo(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    _link(outside, repo / "link")

    with pytest.raises(ValueError):
        worktree.create(repo, repo / "link" / "wt", branch="burst/escape")

    assert not (outside / "wt").exists()


def test_create_rejects_branch_that_looks_like_an_option(tmp_path):
    repo = _make_repo(tmp_path)

    with pytest.raises(ValueError):
        worktree.create(repo, repo / ".worktrees" / "row-1", branch="-x")


def test_create_duplicate_branch_fails_loudly(tmp_path):
    repo = _make_repo(tmp_path)
    worktree.create(repo, repo / ".worktrees" / "row-1", branch="burst/row-1")

    with pytest.raises(RuntimeError):
        worktree.create(repo, repo / ".worktrees" / "row-2", branch="burst/row-1")


def test_list_shows_main_worktree(tmp_path):
    repo = _make_repo(tmp_path)

    records = worktree.list_worktrees(str(repo))

    assert len(records) == 1
    assert Path(records[0]["worktree"]).resolve() == repo.resolve()
    assert records[0]["branch_name"] == "main"
    assert records[0]["bare"] is False
    assert records[0]["detached"] is False
    assert worktree.list(repo) == records


def test_remove_worktree(tmp_path):
    repo = _make_repo(tmp_path)
    wt = repo / ".worktrees" / "row-1"
    worktree.create(repo, wt, branch="burst/row-1")

    assert worktree.remove_worktree(repo, wt) is True

    assert not wt.exists()
    listed = [r["worktree"] for r in worktree.list_worktrees(repo)]
    assert str(wt) not in listed


def test_remove_from_a_linked_worktree_root(tmp_path):
    repo = _make_repo(tmp_path)
    wt = repo / ".worktrees" / "row-1"
    other = repo / ".worktrees" / "row-2"
    worktree.create(repo, wt, branch="burst/row-1")
    worktree.create(repo, other, branch="burst/row-2")

    # The caller root may itself be a linked worktree; the main tree (and
    # its boundary) is still found through the common git directory.
    assert worktree.remove_worktree(other, wt) is True

    assert not wt.exists()
    assert other.is_dir()


def test_remove_accepts_worktree_dir_keyword(tmp_path):
    repo = _make_repo(tmp_path)
    wt = repo / ".worktrees" / "row-1"
    worktree.create(repo, wt, branch="burst/row-1")

    assert worktree.remove_worktree(repo, worktree_dir=wt) is True
    assert not wt.exists()


def test_remove_accepts_swapped_and_single_arguments(tmp_path):
    repo = _make_repo(tmp_path)

    wt = repo / ".worktrees" / "row-1"
    worktree.create(repo, wt, branch="burst/row-1")
    assert worktree.remove(wt, repo) is True
    assert not wt.exists()

    wt2 = repo / ".worktrees" / "row-2"
    worktree.create(repo, wt2, branch="burst/row-2")
    assert worktree.remove(wt2) is True
    assert not wt2.exists()


def test_remove_refuses_symlinked_worktree_path(tmp_path):
    repo = _make_repo(tmp_path)
    wt = repo / ".worktrees" / "row-1"
    worktree.create(repo, wt, branch="burst/row-1")

    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "marker.txt").write_text("do not delete\n")
    shutil.rmtree(wt)
    _link(outside, wt)

    with pytest.raises(ValueError):
        worktree.remove(repo, wt)

    assert wt.is_symlink(), "the link itself must be left alone, not followed"
    assert (outside / "marker.txt").read_text() == "do not delete\n"


def test_remove_refuses_path_through_symlink(tmp_path):
    repo = _make_repo(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "wt").mkdir()
    (outside / "marker.txt").write_text("do not delete\n")
    _link(outside, repo / "link")

    with pytest.raises(ValueError):
        worktree.remove(repo, repo / "link" / "wt")

    assert (outside / "marker.txt").read_text() == "do not delete\n"
    assert (outside / "wt").is_dir()


def test_remove_refuses_path_outside_root(tmp_path):
    repo = _make_repo(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "marker.txt").write_text("do not delete\n")

    with pytest.raises(ValueError):
        worktree.remove(repo, outside)

    assert (outside / "marker.txt").read_text() == "do not delete\n"


def test_remove_refuses_repo_root(tmp_path):
    repo = _make_repo(tmp_path)

    with pytest.raises(ValueError):
        worktree.remove(repo, repo)

    assert (repo / ".git").exists()


def test_remove_dirty_worktree_needs_force(tmp_path):
    repo = _make_repo(tmp_path)
    wt = repo / ".worktrees" / "row-1"
    worktree.create(repo, wt, branch="burst/row-1")
    (wt / "scratch.txt").write_text("unsaved\n")

    with pytest.raises(RuntimeError):
        worktree.remove(repo, wt)
    assert wt.exists(), "a dirty worktree must survive a plain remove"

    assert worktree.remove(repo, wt, force=True) is True
    assert not wt.exists()


def test_prune_worktrees_forgets_ghost(tmp_path):
    repo = _make_repo(tmp_path)
    wt = repo / ".worktrees" / "row-1"
    worktree.create(repo, wt, branch="burst/row-1")
    shutil.rmtree(wt)

    assert worktree.prune_worktrees(repo) is True

    listed = [r["worktree"] for r in worktree.list_worktrees(repo)]
    assert str(wt) not in listed
