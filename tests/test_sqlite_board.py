import os
import tempfile

import pytest

from superleader import sqlite_board


def test_create_claim_note_read(tmp_path):
    db_path = tmp_path / "board.db"
    b = sqlite_board.SqliteBoard(db_path)
    try:
        created1 = b.create(title="first", assignee="me", score=5, cost=2)
        created2 = b.create({"title": "second", "assignee": "other"})
        task1 = created1.get("task", created1)
        assert task1["title"] == "first"
        assert task1["status"] == "open"

        rows = b.rows()
        assert len(rows) == 2

        mine = b.rows(assignee="me", status="open")
        assert len(mine) == 1
        assert mine[0]["title"] == "first"

        b.claim(task1["id"])
        fetched = b.row(task1["id"])
        assert fetched["status"] == "claimed"

        b.note(task1["id"], "hello note")
        fetched2 = b.row(task1["id"])
        notes = fetched2.get("notes", [])
        assert any("hello note" in str(n) for n in notes)

        # read all back
        all_rows = b.rows()
        assert len(all_rows) == 2
    finally:
        b.close()


def test_persists_to_file(tmp_path):
    db_path = tmp_path / "persist.db"
    b = sqlite_board.SqliteBoard(str(db_path))
    b.create(title="persisted")
    b.close()
    assert os.path.exists(db_path)
    b2 = sqlite_board.SqliteBoard(str(db_path))
    try:
        rows = b2.rows()
        assert len(rows) == 1
        assert rows[0]["title"] == "persisted"
    finally:
        b2.close()


def test_memory_db():
    b = sqlite_board.SqliteBoard(":memory:")
    try:
        b.create(title="mem")
        assert len(b.rows()) == 1
    finally:
        b.close()


def test_board_error_is_the_shared_board_error():
    """The SQLite board raises the same ``BoardError`` the hosted board defines."""
    from superleader import board
    assert sqlite_board.BoardError is board.BoardError
