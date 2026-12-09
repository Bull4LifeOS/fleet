"""Tests for the sqlite parent-folder permission check in
superleader.board_config_check.

The offline check already rejects a ``db_path`` that is a directory or sits
under a file; these pin the case it missed: a ``db_path`` whose nearest
existing parent folder the current user cannot write, which made the first
wake fail with a database error instead of the check naming the setting.

Everything is offline and read-only: real folders under ``tmp_path``, a fake
environ mapping, no network, no config file and no subprocess.
"""

import os
from types import SimpleNamespace as NS

import pytest

from superleader import board_config_check
from superleader.board_config_check import problems

SENTINEL = "sentinel-token-value-do-not-leak"
TOKEN_ENV = "MY_TOKEN"


def _joined(result):
    return "\n".join(result)


def _sqlite(db_path, **overrides):
    """Settings that select the sqlite backend with one ``db_path``."""
    fields = {"backend": "sqlite", "db_path": db_path, "token_env": TOKEN_ENV}
    fields.update(overrides)
    return NS(**fields)


def _read_only_folder(tmp_path, prepare=None):
    """Make a folder the current user cannot write, or skip if impossible.

    ``prepare`` is an optional callable that fills the folder before it is
    made read-only, because nothing can be written into it afterwards.
    """
    folder = tmp_path / "read-only"
    folder.mkdir()
    if prepare is not None:
        prepare(folder)
    os.chmod(folder, 0o500)
    if os.access(folder, os.W_OK):
        # A root user can write a 0o500 folder, so the case this row names
        # cannot be built for that user; the check is not at fault.
        pytest.skip("the current user can write a 0o500 folder")
    return folder


def test_read_only_parent_folder_is_reported(tmp_path):
    """A db_path in a folder the user cannot write is a db_path problem."""
    folder = _read_only_folder(tmp_path)
    db_path = folder / "board.db"
    result = problems(_sqlite(str(db_path)), environ={TOKEN_ENV: SENTINEL})
    text = _joined(result)
    assert result
    assert "db_path" in text
    assert str(db_path) in text
    assert str(folder) in text
    assert "cannot write" in text


def test_read_only_parent_folder_blocks_a_missing_child_folder(tmp_path):
    """The folder that would have to be created first is read-only too."""
    folder = _read_only_folder(tmp_path)
    db_path = folder / "rows" / "board.db"
    result = problems(_sqlite(str(db_path)), environ={})
    text = _joined(result)
    assert result
    assert "db_path" in text
    assert str(db_path) in text


def test_read_only_parent_folder_with_existing_db_file_is_reported(tmp_path):
    """An existing writable db file does not rescue a read-only folder.

    SQLite writes a journal beside the database file, so the folder matters
    even when the file itself can be opened.
    """

    def prepare(folder):
        db_file = folder / "board.db"
        db_file.write_text("", encoding="utf-8")
        os.chmod(db_file, 0o600)

    folder = _read_only_folder(tmp_path, prepare=prepare)
    result = problems(_sqlite(str(folder / "board.db")), environ={})
    assert "db_path" in _joined(result)


def test_writable_parent_folder_stays_clean(tmp_path):
    """A folder the user can write is not a problem."""
    folder = tmp_path / "writable"
    folder.mkdir()
    db_path = folder / "board.db"
    assert problems(_sqlite(str(db_path)), environ={}) == []


def test_not_yet_created_path_stays_clean(tmp_path):
    """A db_path whose parent folders do not exist yet stays clean.

    The missing folders are the backend's job to create, and the user can
    create them because the nearest existing parent is writable.
    """
    db_path = tmp_path / "missing" / "rows" / "board.db"
    assert problems(_sqlite(str(db_path)), environ={}) == []


def test_write_only_folder_stays_clean(tmp_path):
    """A folder the user can write but not read stays clean.

    Creating the database file needs the write bit alone, so the check does
    not report a 0o300 folder.
    """
    folder = tmp_path / "write-only"
    folder.mkdir()
    os.chmod(folder, 0o300)
    if not os.access(folder, os.W_OK):
        pytest.skip("the write bit alone does not grant writing here")
    assert problems(_sqlite(str(folder / "board.db")), environ={}) == []


def test_permission_problem_never_leaks_a_token_shaped_value(tmp_path):
    """The problem names the path only, never a value the settings hold."""

    def prepare(folder):
        (folder / "secret.txt").write_text(SENTINEL, encoding="utf-8")

    folder = _read_only_folder(tmp_path, prepare=prepare)
    db_path = folder / "board.db"
    result = problems(_sqlite(str(db_path)), environ={TOKEN_ENV: SENTINEL})
    assert result
    for problem in result:
        assert isinstance(problem, str)
        assert SENTINEL not in problem
        assert TOKEN_ENV not in problem


def test_check_leaves_a_read_only_folder_untouched(tmp_path):
    """The check stats the path and creates or deletes nothing."""

    def prepare(folder):
        (folder / "notes.txt").write_text(SENTINEL, encoding="utf-8")

    folder = _read_only_folder(tmp_path, prepare=prepare)
    db_path = folder / "board.db"
    before = sorted(entry.name for entry in folder.iterdir())
    problems(_sqlite(str(db_path)), environ={})
    assert sorted(entry.name for entry in folder.iterdir()) == before
    assert (folder / "notes.txt").read_text(encoding="utf-8") == SENTINEL


def test_permission_answer_drives_the_verdict(tmp_path, monkeypatch):
    """The verdict follows the answer about the parent folder.

    This pins the branch directly, so the check is still covered where a
    real read-only folder cannot be built (a root user, for example).
    """
    db_path = str(tmp_path / "board.db")
    settings = NS(backend="sqlite", db_path=db_path)
    monkeypatch.setattr(board_config_check.os, "access", lambda *a, **k: False)
    text = _joined(problems(settings, environ={}))
    assert "db_path" in text
    assert db_path in text
    monkeypatch.setattr(board_config_check.os, "access", lambda *a, **k: True)
    assert problems(settings, environ={}) == []


def test_permission_answer_failure_is_left_to_the_backend(tmp_path, monkeypatch):
    """A folder whose permissions cannot be asked about stays clean."""

    def boom(*args, **kwargs):
        raise OSError("boom-access")

    monkeypatch.setattr(board_config_check.os, "access", boom)
    settings = NS(backend="sqlite", db_path=str(tmp_path / "board.db"))
    assert problems(settings, environ={}) == []