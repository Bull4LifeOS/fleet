"""Exclusive-claim tests for the local SQLite board.

Why these tests share one database file through two ``SqliteBoard``
instances: a fleet points several agents at one local board, so the claim
must be decided by the file, not by one process's memory. A second agent
that takes a row another agent already holds is the race this backend must
refuse, while the holder re-claiming its own row stays a harmless no-op.
"""

import pytest

from superleader.sqlite_board import BoardError, SqliteBoard


def _open_pair(tmp_path):
    """Open two board instances on the same database file."""
    db_path = tmp_path / "board.db"
    return SqliteBoard(db_path), SqliteBoard(db_path)


def test_second_agent_claim_is_refused_naming_the_holder(tmp_path):
    """A row held by one agent cannot be claimed by another agent."""
    first, second = _open_pair(tmp_path)
    try:
        created = first.create(title="shared row")
        row_id = created["id"]

        first.claim(row_id, agent="agent-a")

        with pytest.raises(BoardError) as caught:
            second.claim(row_id, agent="agent-b")

        assert "agent-a" in str(caught.value)
        assert second.row(row_id)["claimed_by"] == "agent-a"
    finally:
        first.close()
        second.close()


def test_holder_reclaim_is_a_noop_with_exactly_one_claim(tmp_path):
    """The holder claiming its own row again succeeds and claims it once."""
    board = SqliteBoard(tmp_path / "board.db")
    try:
        row_id = board.create(title="one row")["id"]

        first = board.claim(row_id, agent="agent-a")
        again = board.claim(row_id, agent="agent-a")

        assert first["claimed_by"] == again["claimed_by"] == "agent-a"
        assert again["status"] == "claimed"
        assert len(board.rows(status="claimed")) == 1
        assert [row["id"] for row in board.rows()] == [row_id]
    finally:
        board.close()


def test_unclaimed_row_is_claimable_by_any_agent(tmp_path):
    """An open row has no holder, so any agent may take it."""
    board = SqliteBoard(tmp_path / "board.db")
    try:
        row_id = board.create(title="open row")["id"]

        claimed = board.claim(row_id, agent="agent-b")

        assert claimed["status"] == "claimed"
        assert claimed["claimed_by"] == "agent-b"
    finally:
        board.close()


def test_row_and_rows_report_claimer_without_touching_notes_or_score(tmp_path):
    """After a claim, reads expose the claimer and keep notes and score intact."""
    board = SqliteBoard(tmp_path / "board.db")
    try:
        notes = [{"note": "existing work", "by": "agent-a"}]
        created = board.create(title="kept row", score=7, notes=notes)
        row_id = created["id"]

        board.claim(row_id, agent="agent-a")

        fetched = board.row(row_id)
        listed = board.rows()[0]
        for row in (fetched, listed):
            assert row["claimed_by"] == "agent-a"
            assert row["status"] == "claimed"
            assert row["notes"] == notes
            assert row["score"] == 7
    finally:
        board.close()


def test_claiming_a_missing_id_raises_board_error(tmp_path):
    """A claim on an absent row fails the same way ``row`` does."""
    board = SqliteBoard(tmp_path / "board.db")
    try:
        with pytest.raises(BoardError):
            board.claim("does-not-exist", agent="agent-a")
    finally:
        board.close()


def test_refused_claim_leaves_stored_row_byte_for_byte(tmp_path):
    """A refused claim must not rewrite any field of the stored row."""
    first, second = _open_pair(tmp_path)
    try:
        created = first.create(title="unchanged", score=3, notes=["keep"])
        row_id = created["id"]
        first.claim(row_id, agent="agent-a")
        before = first._conn.execute(
            "SELECT data FROM rows WHERE id = ?", (row_id,)
        ).fetchone()["data"]

        with pytest.raises(BoardError):
            second.claim(row_id, agent="agent-b")

        after = first._conn.execute(
            "SELECT data FROM rows WHERE id = ?", (row_id,)
        ).fetchone()["data"]
        assert after == before
    finally:
        first.close()
        second.close()
