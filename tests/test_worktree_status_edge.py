"""Edge-case hardening tests for superleader.worktree_status.

The lead and builders feed this module roots and paths that are missing,
wrong-typed, empty, symlinked or outside the repository. `status` and `scan`
must answer with a clear verdict (or the documented escape `ValueError` for
`status`) instead of crashing, and a symlink must never drag a scan outside
its root. Porcelain output from git is also untrusted and may be bytes, a
list, malformed or missing; it must never raise.

Tests whose docstring starts with ``Bug:`` found a real hole in the module;
the fix landed with the test.
"""

import shutil
import subprocess

import pytest

from superleader import worktree_status


def _git_init(root):
    """Create a repository with one committed file and return its path."""
    root.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(
        ["git", "config", "user.email", "a@b.invalid"], cwd=str(root), check=True
    )
    subprocess.run(
        ["git", "config", "user.name", "demo"], cwd=str(root), check=True
    )
    (root / "README.md").write_text("demo\n", encoding="utf-8")
    subprocess.run(["git", "add", "README.md"], cwd=str(root), check=True)
    subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=str(root), check=True)
    return root


def _make_worktree(root, name):
    """Add a linked worktree below ``root`` and return its path."""
    wt = root / ".worktrees" / name
    wt.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["git", "worktree", "add", "-b", "burst/" + name, str(wt), "HEAD"],
        cwd=str(root),
        check=True,
    )
    return wt


class _BadStr:
    """An object that cannot even be turned into text."""

    def __str__(self):
        raise RuntimeError("no text here")


# -- scan: missing, None, non-directory and wrong-typed roots --------------


def test_scan_none_root_is_an_error_verdict_not_a_crash():
    """Bug: ``scan(None)`` silently scanned the current directory."""
    res = worktree_status.scan(None)
    assert isinstance(res, list)
    assert res["ok"] is False
    assert res[0]["error"]


def test_scan_missing_root_is_an_error_verdict(tmp_path):
    """A root that does not exist must not reach ``git status``."""
    res = worktree_status.scan(str(tmp_path / "no-such-root"))
    assert res["ok"] is False
    assert "does not exist" in res[0]["error"]


def test_scan_non_directory_root_is_an_error_verdict(tmp_path):
    """A plain file is not a repository root."""
    root_file = tmp_path / "root.txt"
    root_file.write_text("not a directory\n", encoding="utf-8")
    res = worktree_status.scan(str(root_file))
    assert res["ok"] is False
    assert "not a directory" in res[0]["error"]


@pytest.mark.parametrize("bad_root", [123, 4.5, [], object(), _BadStr()])
def test_scan_wrong_typed_roots_do_not_raise(bad_root):
    """Wrong-typed roots answer with an error verdict, never an exception."""
    res = worktree_status.scan(bad_root)
    assert res["ok"] is False
    assert res[0]["error"]


def test_scan_survives_git_failure(tmp_path, monkeypatch):
    """A failing ``git status`` becomes a per-worktree error, not a crash."""
    root = _git_init(tmp_path / "root")

    def boom(_path):
        raise FileNotFoundError("git vanished")

    monkeypatch.setattr(worktree_status, "_git_status_porcelain", boom)
    res = worktree_status.scan(str(root))
    assert len(res) >= 1
    assert res["ok"] is False
    assert all(item["ok"] is False and item["error"] for item in res)


# -- scan: symlinked and escaped paths are not followed --------------------


def test_scan_does_not_follow_symlink_out_of_root(tmp_path, monkeypatch):
    """Bug: a worktree path that is a symlink out of the root was scanned,
    reading the outside repository and reporting its untracked files."""
    root = _git_init(tmp_path / "root")
    wt = _make_worktree(root, "row-1")
    outside = _git_init(tmp_path / "outside")
    (outside / "secret.txt").write_text("x\n", encoding="utf-8")
    link = root / ".worktrees" / "escape"
    try:
        link.symlink_to(outside, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("symlinks unsupported")
    monkeypatch.setattr(
        worktree_status, "_list_worktree_paths", lambda _root: [str(wt), str(link)]
    )

    res = worktree_status.scan(str(root))

    by_path = {item["path"]: item for item in res}
    assert by_path[str(wt)]["ok"] is True
    escaped = by_path[str(link)]
    assert escaped["ok"] is False
    assert "escape" in escaped["error"].lower()
    assert "secret.txt" not in res["untracked"]


def test_scan_does_not_follow_worktree_outside_root(tmp_path, monkeypatch):
    """A worktree registered outside the root is reported, never scanned."""
    root = _git_init(tmp_path / "root")
    outside = _git_init(tmp_path / "outside")
    (outside / "secret.txt").write_text("x\n", encoding="utf-8")
    monkeypatch.setattr(
        worktree_status, "_list_worktree_paths", lambda _root: [str(outside)]
    )

    res = worktree_status.scan(str(root))

    assert len(res) == 1
    assert res[0]["ok"] is False
    assert "escape" in res[0]["error"].lower()
    assert res["untracked"] == []


# -- status: missing, empty, wrong-typed and non-directory paths -----------


def test_status_missing_path_returns_error_verdict(tmp_path):
    """A path inside the root that does not exist is a clear verdict."""
    root = _git_init(tmp_path / "root")
    res = worktree_status.status(str(root), str(root / ".worktrees" / "missing"))
    assert res["ok"] is False
    assert res["dirty"] is True
    assert res["untracked"] == []
    assert "not a directory" in res["error"]


def test_status_file_path_returns_error_verdict(tmp_path):
    """A regular file is not a worktree directory."""
    root = _git_init(tmp_path / "root")
    res = worktree_status.status(str(root), str(root / "README.md"))
    assert res["ok"] is False
    assert "not a directory" in res["error"]


def test_status_empty_path_is_not_the_current_directory(tmp_path, monkeypatch):
    """Bug: an empty path reached ``git status`` in the process cwd."""
    root = _git_init(tmp_path / "root")

    def fail(_root):
        raise AssertionError("an empty path must not start a scan")

    monkeypatch.setattr(worktree_status, "_list_worktree_paths", fail)
    res = worktree_status.status(str(root), "")
    assert res["ok"] is False
    assert res["error"]
    assert res["untracked"] == []


def test_status_nul_path_returns_error_verdict(tmp_path):
    """A NUL byte would make subprocess raise; it becomes a verdict."""
    root = _git_init(tmp_path / "root")
    res = worktree_status.status(str(root), "bad\x00path")
    assert res["ok"] is False
    assert res["error"]


@pytest.mark.parametrize("bad_path", [123, 4.5, [], object(), _BadStr()])
def test_status_wrong_typed_paths_do_not_raise(tmp_path, bad_path):
    """Wrong-typed paths answer with an error verdict, never an exception."""
    root = _git_init(tmp_path / "root")
    res = worktree_status.status(str(root), bad_path)
    assert res["ok"] is False
    assert res["error"]


def test_status_wrong_typed_root_does_not_raise(tmp_path):
    """An unusable root is reported instead of being passed to git."""
    wt = _make_worktree(_git_init(tmp_path / "root"), "row-1")
    res = worktree_status.status(_BadStr(), str(wt))
    assert res["ok"] is False
    assert res["error"]


def test_status_without_root_still_reads_a_valid_path(tmp_path):
    """A single explicit path needs no root and still reports a verdict."""
    wt = _make_worktree(_git_init(tmp_path / "root"), "row-1")
    res = worktree_status.status(path=str(wt))
    assert res["ok"] is True
    assert res["path"] == str(wt)


# -- inside_root: bytes, wrong types and symlink escapes -------------------


def test_inside_root_bytes_and_wrong_types(tmp_path):
    """Bug: bytes paths were str()-mangled and wrong types could crash."""
    root = tmp_path / "root"
    root.mkdir()
    inside = root / "a"
    inside.mkdir()
    assert worktree_status.inside_root(root, inside) is True
    assert worktree_status.inside_root(
        str(root).encode(), str(inside).encode()
    ) is True
    assert worktree_status.inside_root(root, _BadStr()) is False
    assert worktree_status.inside_root(root, ["not", "a", "path"]) is False
    assert worktree_status.inside_root(12345, None) is False
    assert worktree_status.inside_root(None, str(inside)) is False


def test_inside_root_refuses_symlink_escape(tmp_path):
    """A symlink inside the root that points outside is outside."""
    root = tmp_path / "root"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    link = root / "link"
    try:
        link.symlink_to(outside, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("symlinks unsupported")
    assert worktree_status.inside_root(root, link) is False


# -- malformed porcelain output -------------------------------------------


@pytest.mark.parametrize(
    "porcelain",
    [
        None,
        123,
        b"?? bytes.txt\n",
        ["?? one.txt", "?? two.txt"],
        "?? ",
        "",
        object(),
        _BadStr(),
    ],
)
def test_malformed_porcelain_never_raises(tmp_path, monkeypatch, porcelain):
    """Porcelain is untrusted: weird shapes yield a verdict, not a crash."""
    root = _git_init(tmp_path / "root")
    wt = _make_worktree(root, "row-1")
    monkeypatch.setattr(
        worktree_status, "_git_status_porcelain", lambda _path: porcelain
    )
    res = worktree_status.status(str(root), str(wt))
    assert isinstance(res["ok"], bool)
    assert isinstance(res["untracked"], list)
    assert isinstance(res["stale"], list)


def test_bytes_porcelain_is_decoded_not_mangled(tmp_path, monkeypatch):
    """Bug: bytes porcelain became ``b'?? x'`` and the file vanished."""
    root = _git_init(tmp_path / "root")
    wt = _make_worktree(root, "row-1")
    monkeypatch.setattr(
        worktree_status, "_git_status_porcelain", lambda _path: b"?? bytes.txt\n"
    )
    res = worktree_status.status(str(root), str(wt))
    assert res["ok"] is False
    assert "bytes.txt" in res["untracked"]


def test_clean_verdict_failure_falls_back_to_local_parser(tmp_path, monkeypatch):
    """A broken ``clean.verdict`` must not abort the status check."""
    root = _git_init(tmp_path / "root")
    wt = _make_worktree(root, "row-1")
    monkeypatch.setattr(
        worktree_status, "_git_status_porcelain", lambda _path: b"?? stray.txt\n"
    )

    def boom(*_args, **_kwargs):
        raise RuntimeError("verdict broken")

    monkeypatch.setattr(worktree_status.clean, "verdict", boom)
    res = worktree_status.status(str(root), str(wt))
    assert res["ok"] is False
    assert "stray.txt" in res["untracked"]


def test_malformed_verdict_shape_does_not_raise(tmp_path, monkeypatch):
    """A verdict with wrong-typed fields is normalised, not iterated raw."""
    root = _git_init(tmp_path / "root")
    wt = _make_worktree(root, "row-1")
    monkeypatch.setattr(
        worktree_status,
        "_clean_verdict",
        lambda *_args: {"ok": True, "untracked": 5, "stale": "x", "why": None},
    )
    res = worktree_status.status(str(root), str(wt))
    assert res["ok"] is True
    assert res["untracked"] == []
    assert res["stale"] == ["x"]
    assert res["why"] == "clean"


def test_missing_worktree_directory_is_not_scanned(tmp_path):
    """A registered worktree whose directory was deleted is an error entry."""
    root = _git_init(tmp_path / "root")
    wt = _make_worktree(root, "row-1")
    shutil.rmtree(wt)
    res = worktree_status.scan(str(root))
    gone = [item for item in res if item["path"] == str(wt)]
    assert gone
    assert gone[0]["ok"] is False
    assert gone[0]["error"]
