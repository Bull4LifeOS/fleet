import subprocess

import pytest

from superleader import clean, worktree_changes


def _run(root, *args):
    subprocess.run(["git", *args], cwd=str(root), check=True)


def _git_init(root):
    root.mkdir(parents=True, exist_ok=True)
    _run(root, "init", "-q", "-b", "main", str(root))
    _run(root, "config", "user.email", "a@b.invalid")
    _run(root, "config", "user.name", "demo")
    (root / "README.md").write_text("demo\n", encoding="utf-8")
    _run(root, "add", "README.md")
    _run(root, "commit", "-q", "-m", "init")
    return root


def _porcelain(root):
    result = subprocess.run(
        ["git", "status", "--porcelain=v1"],
        cwd=str(root),
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def test_clean_committed_tree(tmp_path):
    root = _git_init(tmp_path / "repo")
    res = worktree_changes.changes(str(root), str(root))
    assert res["path"] == str(root)
    assert res["clean"] is True
    assert res["dirty"] is False
    assert res["staged"] == []
    assert res["unstaged"] == []
    assert res["untracked"] == []
    assert res["deleted"] == []
    assert res["renamed"] == []
    assert res["conflicted"] == []


def test_unstaged_tracked_edit(tmp_path):
    root = _git_init(tmp_path / "repo")
    (root / "README.md").write_text("changed\n", encoding="utf-8")
    res = worktree_changes.changes(str(root), str(root))
    assert "README.md" in res["unstaged"]
    assert "README.md" not in res["staged"]
    assert res["clean"] is False
    assert res["dirty"] is True


def test_staged_new_file(tmp_path):
    root = _git_init(tmp_path / "repo")
    (root / "new.txt").write_text("new\n", encoding="utf-8")
    _run(root, "add", "new.txt")
    res = worktree_changes.changes(str(root), str(root))
    assert "new.txt" in res["staged"]
    assert "new.txt" not in res["unstaged"]
    assert res["clean"] is False
    assert res["dirty"] is True


def test_staged_tracked_edit(tmp_path):
    root = _git_init(tmp_path / "repo")
    (root / "README.md").write_text("changed\n", encoding="utf-8")
    _run(root, "add", "README.md")
    res = worktree_changes.changes(str(root), str(root))
    assert "README.md" in res["staged"]
    assert "README.md" not in res["unstaged"]
    assert res["clean"] is False


def test_both_staged_and_unstaged(tmp_path):
    root = _git_init(tmp_path / "repo")
    (root / "README.md").write_text("staged\n", encoding="utf-8")
    _run(root, "add", "README.md")
    (root / "README.md").write_text("staged then edited\n", encoding="utf-8")
    res = worktree_changes.changes(str(root), str(root))
    assert "README.md" in res["staged"]
    assert "README.md" in res["unstaged"]
    assert res["clean"] is False


def test_untracked_matches_clean(tmp_path):
    root = _git_init(tmp_path / "repo")
    (root / "scratch.txt").write_text("x\n", encoding="utf-8")
    expected = clean.untracked(_porcelain(root))
    res = worktree_changes.changes(str(root), str(root))
    assert res["untracked"] == expected
    assert "scratch.txt" in res["untracked"]
    assert res["clean"] is False
    assert res["dirty"] is True


def test_deleted_and_staged_rename(tmp_path):
    root = _git_init(tmp_path / "repo")
    (root / "del.txt").write_text("gone\n", encoding="utf-8")
    (root / "old.txt").write_text("renamed\n", encoding="utf-8")
    _run(root, "add", "del.txt", "old.txt")
    _run(root, "commit", "-q", "-m", "add files")
    (root / "del.txt").unlink()
    _run(root, "mv", "old.txt", "new.txt")
    res = worktree_changes.changes(str(root), str(root))
    assert "del.txt" in res["deleted"]
    assert len(res["renamed"]) == 1
    assert "new.txt" in res["renamed"][0]
    assert "old.txt" in res["renamed"][0]
    assert res["clean"] is False
    assert res["dirty"] is True


def test_staged_deletion(tmp_path):
    root = _git_init(tmp_path / "repo")
    (root / "gone.txt").write_text("gone\n", encoding="utf-8")
    _run(root, "add", "gone.txt")
    _run(root, "commit", "-q", "-m", "add gone")
    _run(root, "rm", "-q", "gone.txt")
    res = worktree_changes.changes(str(root), str(root))
    assert "gone.txt" in res["deleted"]
    assert "gone.txt" in res["staged"]
    assert "gone.txt" not in res["unstaged"]
    assert res["clean"] is False


def test_quoted_path_with_space(tmp_path):
    root = _git_init(tmp_path / "repo")
    (root / "space file.txt").write_text("demo\n", encoding="utf-8")
    _run(root, "add", "space file.txt")
    _run(root, "commit", "-q", "-m", "add spaced file")
    (root / "space file.txt").write_text("changed\n", encoding="utf-8")
    res = worktree_changes.changes(str(root), str(root))
    assert "space file.txt" in res["unstaged"]
    assert res["clean"] is False


def test_path_outside_root_raises(tmp_path):
    root = _git_init(tmp_path / "repo")
    outside = tmp_path / "outside"
    outside.mkdir()
    with pytest.raises(ValueError):
        worktree_changes.changes(str(root), str(outside))


def test_conflicted_merge(tmp_path):
    root = _git_init(tmp_path / "repo")
    (root / "conflict.txt").write_text("base\n", encoding="utf-8")
    _run(root, "add", "conflict.txt")
    _run(root, "commit", "-q", "-m", "base file")
    _run(root, "checkout", "-q", "-b", "other")
    (root / "conflict.txt").write_text("other\n", encoding="utf-8")
    _run(root, "commit", "-q", "-a", "-m", "other change")
    _run(root, "checkout", "-q", "main")
    (root / "conflict.txt").write_text("main\n", encoding="utf-8")
    _run(root, "commit", "-q", "-a", "-m", "main change")
    subprocess.run(["git", "merge", "other"], cwd=str(root))
    res = worktree_changes.changes(str(root), str(root))
    assert "conflict.txt" in res["conflicted"]
    assert res["clean"] is False
    assert res["dirty"] is True
