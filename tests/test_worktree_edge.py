"""Edge-case hardening tests for superleader.worktree.

Messy real input -- empty and missing values, wrong types, unicode and
very long strings, Windows-spelled paths, and failing subprocess calls --
must surface as the documented exceptions (``ValueError`` for unsafe or
invalid input, ``RuntimeError`` for git failures), never as a crash, a
silently mangled path, or a deletion aimed at the wrong directory.
Tests whose docstring starts with ``Bug:`` found a real bug in the module;
the fix landed with the test.
"""

import os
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


def _make_repo(tmp_path):
    """Create a fresh repo on branch ``main`` with one committed file."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t@t.invalid")
    _git(repo, "config", "user.name", "t")
    (repo / "a.txt").write_text("hi\n")
    _git(repo, "add", "a.txt")
    _git(repo, "commit", "-q", "-m", "init")
    return repo


def _completed(args, returncode=0, stdout="", stderr=""):
    """A fake completed git process with the given output."""
    return subprocess.CompletedProcess(list(args), returncode, stdout, stderr)


# -- parse_porcelain: types, separators and boundary records ---------------


def test_parse_porcelain_accepts_bytes():
    """Bug: bytes output (the stdlib default) was str()-mangled to
    ``b'...'`` and parsed to nothing; it is now decoded as UTF-8."""
    text = b"worktree /some/repo\nHEAD abc\nbranch refs/heads/main\n"
    records = worktree.parse_porcelain(text)
    assert len(records) == 1
    assert records[0]["worktree"] == "/some/repo"
    assert records[0]["branch_name"] == "main"
    # bytearray is accepted the same way.
    assert worktree.parse_porcelain(bytearray(text)) == records


def test_parse_porcelain_wrong_types_are_empty_not_crashes():
    """Wrong-typed input parses to no records instead of raising."""
    assert worktree.parse_porcelain(12345) == []
    assert worktree.parse_porcelain(["worktree /x"]) == []
    assert worktree.parse_porcelain(3.5) == []
    assert worktree.parse_porcelain(b"") == []
    assert worktree.parse_porcelain(bytearray()) == []


def test_parse_porcelain_skips_record_with_empty_worktree():
    """Bug: a record whose ``worktree`` value is empty (or the key is a
    bare flag) produced a record with an empty path; such records are
    now skipped like records with no ``worktree`` key at all."""
    assert worktree.parse_porcelain("worktree \nHEAD abc\n") == []
    assert worktree.parse_porcelain("worktree\nHEAD abc\n") == []
    # A following well-formed record is still returned.
    text = "worktree \nHEAD abc\n\nworktree /real\nHEAD def\n"
    records = worktree.parse_porcelain(text)
    assert [r["worktree"] for r in records] == ["/real"]


def test_parse_porcelain_whitespace_line_separates_records():
    """Bug: a whitespace-only line did not separate records, so the
    second ``worktree`` line overwrote (and lost) the first record."""
    text = "worktree /a\nHEAD 1\n   \nworktree /b\nHEAD 2\n"
    records = worktree.parse_porcelain(text)
    assert [r["worktree"] for r in records] == ["/a", "/b"]
    assert records[0]["HEAD"] == "1"


def test_parse_porcelain_empty_branch_ref_has_no_branch_name():
    """Bug: ``branch refs/heads/`` yielded ``branch_name == ""`` while
    ``branch`` was None; the short name is now None too."""
    records = worktree.parse_porcelain("worktree /a\nbranch refs/heads/\n")
    assert records[0]["branch_name"] is None
    assert records[0]["branch"] is None
    assert records[0]["ref"] == "refs/heads/"


def test_parse_porcelain_record_at_eof_without_blank_line():
    """Boundary: a final record with no trailing blank line (and no
    trailing newline at all) is still returned."""
    records = worktree.parse_porcelain("worktree /a\nHEAD 1\nbranch refs/heads/main")
    assert len(records) == 1
    assert records[0]["branch_name"] == "main"


def test_parse_porcelain_windows_paths_and_crlf():
    """Windows-spelled paths in CRLF output keep their backslashes."""
    text = (
        "worktree C:\\repo\r\n"
        "HEAD abc\r\n"
        "branch refs/heads/main\r\n"
        "\r\n"
        "worktree C:\\repo\\.worktrees\\row-1\r\n"
        "HEAD def\r\n"
        "branch refs/heads/burst/row-1\r\n"
    )
    records = worktree.parse_porcelain(text)
    assert [r["worktree"] for r in records] == [
        r"C:\repo", r"C:\repo\.worktrees\row-1"]
    assert records[1]["branch_name"] == "burst/row-1"


def test_parse_porcelain_unicode_and_very_long_values():
    """Unicode and very long path/branch values survive parsing intact."""
    long_path = "/repo/" + "w" * 5000
    text = "worktree %s\nbranch refs/heads/burst/café-中文\n" % long_path
    records = worktree.parse_porcelain(text)
    assert records[0]["worktree"] == long_path
    assert records[0]["branch_name"] == "burst/café-中文"


# -- inside_root: boundaries, Windows spelling, wrong types ----------------


def test_inside_root_boundaries(tmp_path):
    """Equal paths, the filesystem root, trailing slashes, the
    prefix-sibling trap and very long candidates."""
    assert worktree.inside_root("/", "/anything/deep") is True
    assert worktree.inside_root(str(tmp_path), str(tmp_path) + "/") is True
    assert worktree.inside_root("/tmp/repo", "/tmp/repo-evil/x") is False
    long_inside = str(tmp_path / ("a" * 5000))
    assert worktree.inside_root(str(tmp_path), long_inside) is True
    assert worktree.inside_root("", "/definitely/not/under/cwd") is False


def test_inside_root_windows_style_paths():
    """On Windows ``C:\\repo\\wt`` is inside ``C:\\repo``; on POSIX the
    backslash is an ordinary filename character, so both spellings are
    single components under the cwd and neither contains the other."""
    same = worktree.inside_root(r"C:\repo", r"C:\repo\wt")
    mixed = worktree.inside_root("C:/repo", r"C:\repo\wt")
    if os.name == "nt":
        assert same is True
        assert mixed is True
    else:
        assert same is False
        assert mixed is False


def test_inside_root_bytes_paths():
    """Bug: bytes paths were str()-mangled (``b'/tmp'``) and reported
    outside a root they plainly sit under; bytes are now decoded."""
    assert worktree.inside_root(b"/tmp/repo", b"/tmp/repo/wt") is True
    assert worktree.inside_root(b"/tmp/repo", b"/tmp/other") is False


def test_inside_root_wrong_types_do_not_crash(tmp_path):
    """Wrong-typed arguments fail closed (False) instead of raising."""
    assert worktree.inside_root(12345, None) is False
    assert worktree.inside_root(None, 12345) is False
    assert worktree.inside_root(str(tmp_path), ["not", "a", "path"]) is False
    assert worktree.inside_root(object(), str(tmp_path)) is False


# -- missing / empty / wrong-typed roots -----------------------------------


def test_missing_and_wrong_typed_roots(tmp_path):
    """Missing directories and wrong types raise the documented errors.

    Bug: an empty root silently meant the *current* repository --
    ``git -C ""`` runs in the cwd -- so ``repo_root("")`` returned the
    cwd's toplevel instead of raising; empty roots now fail closed.
    """
    missing = tmp_path / "no-such-dir"
    with pytest.raises(ValueError):
        worktree.repo_root(missing)
    with pytest.raises(ValueError):
        worktree.repo_root(None)
    with pytest.raises(ValueError):
        worktree.repo_root(12345)
    with pytest.raises(ValueError):
        worktree.repo_root("")
    with pytest.raises(ValueError):
        worktree.list_worktrees(missing)
    with pytest.raises(ValueError):
        worktree.list_worktrees(None)
    with pytest.raises(ValueError):
        worktree.list_worktrees("")


def test_prune_missing_directory_is_runtime_error(tmp_path):
    """Prune documents RuntimeError (not ValueError) for git failures,
    including a nonexistent repository directory."""
    with pytest.raises(RuntimeError, match="git worktree prune failed"):
        worktree.prune_worktrees(tmp_path / "no-such-dir")


# -- injected subprocess failures (faked; no real git or network) ----------


def test_git_env_never_prompts_for_credentials(monkeypatch):
    """Bug: a preset ``GIT_TERMINAL_PROMPT=1`` was respected, despite the
    never-prompt promise; the variable is now forced to ``0``."""
    monkeypatch.setenv("GIT_TERMINAL_PROMPT", "1")
    captured = {}

    def fake_run(args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs
        return _completed(
            args, stdout="worktree /some/repo\nbranch refs/heads/main\n")

    monkeypatch.setattr(subprocess, "run", fake_run)
    records = worktree.list_worktrees(".")
    assert records[0]["branch_name"] == "main"
    assert "--porcelain" in captured["args"]
    assert captured["kwargs"]["env"]["GIT_TERMINAL_PROMPT"] == "0"


def test_subprocess_oserror_becomes_documented_errors(monkeypatch):
    """Git not on PATH (OSError from the spawn) maps to ValueError for
    read operations and RuntimeError for prune, per their docstrings."""

    def fake_run(args, **kwargs):
        raise OSError("git not on PATH")

    monkeypatch.setattr(subprocess, "run", fake_run)
    with pytest.raises(ValueError, match="not a git repository"):
        worktree.repo_root(".")
    with pytest.raises(ValueError, match="not a git repository"):
        worktree.list_worktrees(".")
    with pytest.raises(RuntimeError, match="git worktree prune failed"):
        worktree.prune_worktrees(".")


def test_subprocess_value_error_is_contained(monkeypatch):
    """Bug: ``_run_git`` promised never to raise, but a ValueError from
    the spawn (e.g. an embedded NUL in an argument) escaped raw. It is
    now contained and mapped to each caller's documented error."""

    def fake_run(args, **kwargs):
        raise ValueError("embedded null byte")

    monkeypatch.setattr(subprocess, "run", fake_run)
    with pytest.raises(RuntimeError, match="git worktree prune failed"):
        worktree.prune_worktrees(".")
    with pytest.raises(ValueError, match="not a git repository"):
        worktree.list_worktrees(".")
    with pytest.raises(ValueError, match="not a git repository"):
        worktree.repo_root(".")


def test_subprocess_empty_success_output(monkeypatch):
    """Boundary: a successful git call with empty/blank output lists no
    worktrees, and repo_root treats blank output as not-a-repository."""

    def fake_run(args, **kwargs):
        if "rev-parse" in args:
            return _completed(args, stdout="  \n")
        return _completed(args, stdout="")

    monkeypatch.setattr(subprocess, "run", fake_run)
    assert worktree.list_worktrees(".") == []
    with pytest.raises(ValueError, match="not a git repository"):
        worktree.repo_root(".")


def test_create_git_add_oserror_surfaces_as_runtime_error(tmp_path, monkeypatch):
    """An OSError spawning the ``worktree add`` git call is a RuntimeError
    naming the failed operation, and no directory is left behind."""
    repo = _make_repo(tmp_path)
    wt = repo / ".worktrees" / "row-1"
    real_run = subprocess.run
    attempted = []

    def fake_run(args, **kwargs):
        if "worktree" in args and "add" in args:
            attempted.append(args)
            raise OSError("git vanished")
        return real_run(args, **kwargs)

    monkeypatch.setattr(subprocess, "run", fake_run)
    with pytest.raises(RuntimeError, match="git worktree add failed"):
        worktree.create(repo, wt, branch="burst/row-1")
    assert attempted, "the worktree add call was never attempted"
    assert not wt.exists()


def test_nul_bytes_in_arguments_are_contained(tmp_path):
    """Bug: a NUL in the root argument escaped ``_run_git`` as a raw
    ``ValueError: embedded null byte`` (wrong type for prune); prune now
    reports its documented RuntimeError, reads report ValueError."""
    nul_root = str(tmp_path / "repo") + "\x00bad"
    with pytest.raises(RuntimeError, match="git worktree prune failed"):
        worktree.prune_worktrees(nul_root)
    with pytest.raises(ValueError, match="not a git repository"):
        worktree.list_worktrees(nul_root)


# -- create: empty/control/NUL input, slugs, coercion ----------------------


def test_create_rejects_empty_and_whitespace_paths(tmp_path, monkeypatch):
    """Bug: an empty path silently meant the current directory -- from a
    repository subdirectory it created a worktree *at* the cwd -- and a
    whitespace path created a directory of spaces. Both now raise
    ValueError before git runs."""
    repo = _make_repo(tmp_path)
    sub = repo / "sub"
    sub.mkdir()
    monkeypatch.chdir(sub)
    with pytest.raises(ValueError, match="invalid worktree path"):
        worktree.create(repo, "", branch="burst/empty")
    with pytest.raises(ValueError, match="invalid worktree path"):
        worktree.create(repo, "   ", branch="burst/spaces")
    assert not (sub / ".git").exists()
    assert not (sub / "   ").exists()


def test_remove_rejects_empty_and_whitespace_paths(tmp_path, monkeypatch):
    """Bug: removing an empty path aimed git at the current directory
    (deleting it under force); it now raises ValueError up front."""
    repo = _make_repo(tmp_path)
    sub = repo / "sub"
    sub.mkdir()
    monkeypatch.chdir(sub)
    with pytest.raises(ValueError, match="invalid worktree path"):
        worktree.remove_worktree(repo, "")
    with pytest.raises(ValueError, match="invalid worktree path"):
        worktree.remove_worktree(repo, "  ")
    assert sub.is_dir()


def test_create_rejects_control_characters(tmp_path):
    """Bug: NUL/control characters in branch, base and path values passed
    validation and exploded later (raw subprocess ValueError, or a git
    RuntimeError for a name the module itself should have rejected)."""
    repo = _make_repo(tmp_path)
    wt = repo / ".worktrees" / "row-1"
    with pytest.raises(ValueError, match="invalid branch name"):
        worktree.create(repo, wt, branch="burst/\x00row")
    with pytest.raises(ValueError, match="invalid branch name"):
        worktree.create(repo, wt, branch="burst/\x01row")
    with pytest.raises(ValueError, match="invalid base ref"):
        worktree.create(repo, wt, branch="burst/row", base="HE\x00AD")
    with pytest.raises(ValueError, match="invalid worktree path"):
        worktree.create(repo, repo / ".worktrees" / "x\x00y", branch="burst/row")
    assert not wt.exists()


def test_create_worktree_rejects_unusable_row_ids(tmp_path):
    """Bug: a row id with a space, ``..`` or a control character derived
    an invalid default branch (``burst/<slug>`` bypassed branch checks)
    and failed late inside git as RuntimeError; the row id itself is
    now rejected with ValueError."""
    repo = _make_repo(tmp_path)
    for bad in ("my row", "a..b", "a\x01b", "row\tname"):
        with pytest.raises(ValueError, match="invalid row id"):
            worktree.create_worktree(repo, bad)
    assert not (repo / ".worktrees").exists()


def test_create_worktree_unicode_and_int_row_ids(tmp_path):
    """Unicode row ids create real worktrees, and a non-string row id is
    coerced the same way other name arguments are."""
    repo = _make_repo(tmp_path)

    path, branch = worktree.create_worktree(repo, "café-中文")
    assert Path(path) == repo / ".worktrees" / "café-中文"
    assert branch == "burst/café-中文"
    assert (repo / ".worktrees" / "café-中文" / ".git").exists()

    path, branch = worktree.create_worktree(repo, 0)
    assert Path(path) == repo / ".worktrees" / "0"
    assert branch == "burst/0"
    assert (repo / ".worktrees" / "0" / ".git").exists()


def test_create_worktree_very_long_row_id_fails_cleanly(tmp_path):
    """Boundary: a row id far beyond filesystem limits fails as a git
    RuntimeError, not as a leaked OSError/ValueError from path handling."""
    repo = _make_repo(tmp_path)
    slug = "x" * 300
    with pytest.raises(RuntimeError, match="git worktree add failed"):
        worktree.create_worktree(repo, slug)
    assert not (repo / ".worktrees" / slug).exists()


def test_bytes_paths_are_decoded_not_mangled(tmp_path):
    """Bug: bytes paths/roots were str()-mangled (``b'/some/dir'``), so
    a valid repository was reported as not-a-repository and creations
    aimed at a literal ``b'...'`` directory. Bytes are now decoded."""
    repo = _make_repo(tmp_path)
    assert worktree.repo_root(os.fsencode(repo)) == repo.resolve()

    wt = repo / ".worktrees" / "bytes-row"
    result = worktree.create(repo, os.fsencode(wt), branch="burst/bytes-row")
    assert result.path == wt
    assert (wt / ".git").exists()

    assert worktree.remove_worktree(
        os.fsencode(repo), os.fsencode(wt)) is True
    assert not wt.exists()

    path, branch = worktree.create_worktree(os.fsencode(repo), b"bytes-row-2")
    assert Path(path) == repo / ".worktrees" / "bytes-row-2"
    assert branch == "burst/bytes-row-2"


# -- WorktreeResult boundaries ---------------------------------------------


def test_worktree_result_empty_dict_is_not_equal():
    """Bug: ``result == {}`` was True -- ``all()`` over zero items is
    vacuously true, so an empty dict "matched" every result."""
    result = worktree.WorktreeResult("/some/wt", "burst/row-1")
    assert not (result == {})
    assert result != {}
    assert result == {"path": "/some/wt"}
    assert result != {"path": "/somewhere/else"}
    # Tuple boundary: still a (path, branch) pair that unpacks to two.
    path, branch = result
    assert (path, branch) == ("/some/wt", "burst/row-1")
    assert len(result) == 2
