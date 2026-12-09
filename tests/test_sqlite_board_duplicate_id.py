"""Tests for refusing a duplicate id on create.

A create with an explicit id that already exists must report a collision
instead of overwriting the stored row, and must leave that row byte for byte
unchanged.
"""

import pytest

from superleader.sqlite_board import BoardError, SqliteBoard


def test_create_with_existing_id_is_refused(tmp_path):
    """A create with an explicit id that already exists raises BoardError 409."""
    with SqliteBoard(tmp_path / "board.db") as board:
        first = board.create(id="existing-id", title="first row")
        assert first["id"] == "existing-id"

        with pytest.raises(BoardError) as caught:
            board.create(id="existing-id", title="second row")

        assert caught.value.status == 409
        assert "existing-id" in str(caught.value)
        assert board.row("existing-id")["title"] == "first row"


def test_duplicate_create_leaves_original_row_unchanged(tmp_path):
    """The stored row keeps its title, notes and score after a refused create."""
    with SqliteBoard(tmp_path / "board.db") as board:
        created = board.create(
            id="original-id",
            title="original title",
            notes=["existing note", "another note"],
            score=42,
            cost=5,
        )
        stored_before = board._conn.execute(
            "SELECT data FROM rows WHERE id = ?", (created["id"],)
        ).fetchone()["data"]

        with pytest.raises(BoardError):
            board.create(id="original-id", title="replacement title", score=100)

        stored_after = board._conn.execute(
            "SELECT data FROM rows WHERE id = ?", (created["id"],)
        ).fetchone()["data"]
        assert stored_after == stored_before

        kept = board.row("original-id")
        assert kept["title"] == "original title"
        assert kept["notes"] == ["existing note", "another note"]
        assert kept["score"] == 42


def test_distinct_explicit_ids_still_create_rows(tmp_path):
    """Only a collision is refused; different explicit ids still create rows."""
    with SqliteBoard(tmp_path / "board.db") as board:
        board.create(id="one", title="first")
        board.create(id="two", title="second")
        assert [row["id"] for row in board.rows()] == ["one", "two"]
