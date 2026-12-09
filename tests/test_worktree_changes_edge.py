"""Edge cases for superleader.worktree_changes: messy, missing and hostile input.

The module's only external call is ``git status`` through subprocess; tests
that inject a failure fake that call. The porcelain parser is also exercised
directly, because malformed and unicode output is the input that used to crash
before it could be categorized.
"""

import os
import subprocess

import pytest

from superleader import worktree_changes


LISTS = ("staged", "unstaged", "untracked", "deleted", "renamed", "conflicted")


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


def _assert_error(res, piece=""):
    """An error result is a dict with empty lists, no dirty flag and a reason."""
    assert isinstance(res, dict)
    assert res["clean"] is False
    assert res["dirty"] is False
    assert isinstance(res["error"], str) and res["error"]
    if piece:
        assert piece in res["error"]
    for key in LISTS:
        assert res[key] == [], key


def test_none_and_wrong_typed_arguments_return_error(tmp_path):
    """None, numbers, lists and objects that refuse str() yield a result."""
    root = _git_init(tmp_path / "repo")

    class BadStr:
        def __str__(self):
            raise RuntimeError("cannot render")

    pairs = [
        (None, None),
        (None, str(root)),
        (str(root), None),
        (123, str(root)),
        (str(root), 123),
        (str(root), ["not", "a", "path"]),
        (BadStr(), str(root)),
        (str(root), BadStr()),
    ]
    for bad_root, bad_wt in pairs:
        _assert_error(worktree_changes.changes(bad_root, bad_wt), "invalid")


def test_missing_and_non_directory_worktree_return_error(tmp_path):
    """A missing path, a file and a missing root do not raise."""
    root = _git_init(tmp_path / "repo")
    missing = root / "no-such-worktree"
    _assert_error(worktree_changes.changes(str(root), str(missing)), "missing")

    file_path = root / "README.md"
    _assert_error(worktree_changes.changes(str(root), str(file_path)), "directory")

    _assert_error(
        worktree_changes.changes(str(missing), str(missing)), "missing")


def test_null_byte_paths_return_error(tmp_path):
    """A NUL in either path is reported, not raised by os.path.isdir()."""
    root = _git_init(tmp_path / "repo")
    _assert_error(worktree_changes.changes(str(root) + "\x00bad", str(root)))
    _assert_error(worktree_changes.changes(str(root), str(root) + "\x00bad"))


def test_plain_directory_that_is_not_a_worktree_returns_error(tmp_path):
    """A directory outside any repository is reported, not raised."""
    plain = tmp_path / "plain"
    plain.mkdir()
    _assert_error(worktree_changes.changes(str(plain), str(plain)), "not a git")


def test_subprocess_failure_returns_error(tmp_path, monkeypatch):
    """Git missing from PATH surfaces as an error result, never a crash."""
    root = _git_init(tmp_path / "repo")

    def boom(*args, **kwargs):
        raise OSError("git vanished")

    monkeypatch.setattr(worktree_changes.subprocess, "run", boom)
    _assert_error(worktree_changes.changes(str(root), str(root)), "git")


def test_bytes_and_pathlike_arguments_are_supported(tmp_path):
    """Bytes and path-like objects work instead of turning into b'...' text."""
    root = _git_init(tmp_path / "repo")
    (root / "new.txt").write_text("new\n", encoding="utf-8")

    res = worktree_changes.changes(os.fsencode(root), os.fsencode(root))
    assert res["error"] is None
    assert res["path"] == str(root)
    assert "new.txt" in res["untracked"]

    res = worktree_changes.changes(root, root)
    assert res["error"] is None
    assert res["path"] == str(root)


def test_categorize_wrong_types_and_empty_input_do_not_crash():
    """None, bytes, lists, numbers and bad str() all parse to lists of strings."""
    for value in (None, b"", bytearray(), [], 12345, 3.5):
        res = worktree_changes._categorize(value)
        for key in LISTS:
            assert res[key] == [], (value, key)

    class BadStr:
        def __str__(self):
            raise RuntimeError("cannot render")

    res = worktree_changes._categorize(BadStr())
    for key in LISTS:
        assert res[key] == []


def test_categorize_accepts_bytes_and_line_lists():
    """Bytes decode as UTF-8 and a list of lines is joined, not splatted."""
    res = worktree_changes._categorize([b"?? caf\xc3\xa9.txt", "A  two.txt"])
    assert res["untracked"] == ["caf\u00e9.txt"]
    assert res["staged"] == ["two.txt"]


def test_malformed_porcelain_does_not_crash_or_emit_empty_paths():
    """Truncated, blank, NUL and unterminated-quote lines are tolerated."""
    text = "\n".join([
        "",
        "??",
        "A",
        "M",
        "   ",
        "D  ",
        "\x00\x00\x00",
        ' M "unterminated',
        "?? ",
        "R  ",
    ])
    res = worktree_changes._categorize(text)
    for key in LISTS:
        assert isinstance(res[key], list)
        assert all(isinstance(path, str) and path for path in res[key]), key


def test_unicode_paths_in_real_porcelain(tmp_path):
    """Non-ASCII names survive git's C-style octal quoting."""
    root = _git_init(tmp_path / "repo")
    name = "caf\u00e9-\u4e2d\u6587.txt"
    (root / name).write_text("x\n", encoding="utf-8")
    res = worktree_changes.changes(str(root), str(root))
    assert name in res["untracked"]

    _run(root, "add", name)
    (root / name).write_text("changed\n", encoding="utf-8")
    res = worktree_changes.changes(str(root), str(root))
    assert name in res["staged"]
    assert name in res["unstaged"]


def test_unicode_and_octal_escaped_porcelain_entries():
    """Quoted unicode and plain unicode paths decode, including renames."""
    text = (
        'A  "caf\\303\\251-\\344\\270\\255\\346\\226\\207.txt"\n'
        'R  "old\\303\\251.txt" -> "new\\303\\251.txt"\n'
        " M plain-\u00e9.txt\n"
    )
    res = worktree_changes._categorize(text)
    assert res["staged"] == ["caf\u00e9-\u4e2d\u6587.txt", "new\u00e9.txt"]
    assert res["unstaged"] == ["plain-\u00e9.txt"]
    assert res["renamed"] == ["old\u00e9.txt -> new\u00e9.txt"]


def test_very_long_and_windows_style_paths_are_preserved():
    """Long and backslash paths are data, not a crash or a mangled value."""
    long_name = "x" * 10000 + ".txt"
    res = worktree_changes._categorize(" M %s\n" % long_name)
    assert res["unstaged"] == [long_name]

    windows = r"C:\repo\row file.txt"
    res = worktree_changes._categorize(" M %s\n" % windows)
    assert res["unstaged"] == [windows]


def test_outside_root_still_raises(tmp_path):
    """The path guard keeps its documented ValueError; hardening does not
    turn a path-escape into a quiet error result."""
    root = _git_init(tmp_path / "repo")
    outside = tmp_path / "outside"
    outside.mkdir()
    with pytest.raises(ValueError):
        worktree_changes.changes(str(root), str(outside))
