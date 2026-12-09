"""Tests for superleader.board_backup: copying a live SQLite board safely.

Each test seeds a real temp board file through ``superleader.sqlite_board`` and
copies it, so what passes here is a copy written by ``sqlite3`` itself rather
than a hand-built stub. No network, no subprocess, and the source board stays
open for the whole copy so the point of the module -- a consistent snapshot of a
board other agents are still writing to -- is what gets exercised.
"""

import json
import sqlite3
import threading
from pathlib import Path

import pytest

from superleader import board_backup, sqlite_board


def _note_texts(row):
    """Pull note texts out of a row in the order the backend stored them."""
    texts = []
    for entry in row.get("notes") or []:
        if isinstance(entry, dict):
            texts.append(entry.get("text") or entry.get("note") or entry.get("body"))
        else:
            texts.append(str(entry))
    return texts


def test_backup_copies_rows_and_notes_while_source_stays_open(tmp_path):
    source_path = tmp_path / "live.db"
    copy_path = tmp_path / "backups" / "board.db"

    with sqlite_board.SqliteBoard(str(source_path)) as source:
        first = source.create(
            title="write the guide",
            assignee="worker-1",
            status="open",
            score=8,
            cost=2,
        )
        second = source.create(title="fix the queue", status="open", assignee="worker-2")
        source.note(first["id"], "started exploring")
        source.note(first["id"], "guide outline ready")
        source.note(second["id"], "claimed by worker-2")
        source.claim(second["id"], "worker-2")

        returned = board_backup.backup_board(source, copy_path)

        # The board the copy came from is still open and still writable.
        source.create(title="row added after the backup")
        assert len(source.rows()) == 3

    assert Path(returned) == copy_path
    assert copy_path.is_file()

    # The copy is a file of its own: it opens as a board, and the row written
    # after the copy is not in it.
    with sqlite_board.SqliteBoard(str(copy_path)) as copy:
        rows = {row["title"]: row for row in copy.rows()}
        assert set(rows) == {"write the guide", "fix the queue"}
        assert rows["write the guide"]["assignee"] == "worker-1"
        assert rows["write the guide"]["score"] == 8
        assert _note_texts(rows["write the guide"]) == [
            "started exploring",
            "guide outline ready",
        ]
        assert rows["fix the queue"]["claimed_by"] == "worker-2"
        assert _note_texts(rows["fix the queue"]) == ["claimed by worker-2"]


def test_backup_creates_missing_parent_folder(tmp_path):
    source_path = tmp_path / "source.db"
    copy_path = tmp_path / "backups" / "deep" / "deeper" / "board.db"

    with sqlite_board.SqliteBoard(str(source_path)) as source:
        source.create(title="only row")
        assert not copy_path.parent.exists()

        board_backup.backup_board(source, copy_path)

    assert copy_path.is_file()
    with sqlite_board.SqliteBoard(str(copy_path)) as copy:
        assert [row["title"] for row in copy.rows()] == ["only row"]


@pytest.mark.parametrize("case", ["missing file", "not a database"])
def test_unusable_source_raises_one_error_and_writes_no_copy(tmp_path, case):
    if case == "not a database":
        source = tmp_path / "garbage.db"
        source.write_text("this is not a sqlite database\n", encoding="utf-8")
    else:
        source = tmp_path / "nowhere.db"
    copy_path = tmp_path / "backups" / "board.db"

    with pytest.raises(board_backup.BoardBackupError) as excinfo:
        board_backup.backup_board(source, copy_path)

    # One error, and it names the source it could not read.
    assert str(source) in str(excinfo.value)
    assert not copy_path.exists()
    if copy_path.parent.exists():
        assert list(copy_path.parent.iterdir()) == []


def test_failed_copy_leaves_the_previous_backup_untouched(tmp_path):
    source_path = tmp_path / "garbage.db"
    source_path.write_text("this is not a sqlite database\n", encoding="utf-8")
    copy_path = tmp_path / "backups" / "board.db"

    with sqlite_board.SqliteBoard(str(copy_path)) as previous:
        previous.create(title="the older backup")
        older_bytes = copy_path.read_bytes()

    with pytest.raises(board_backup.BoardBackupError):
        board_backup.backup_board(source_path, copy_path)

    # The half-written copy never replaced the backup that was already there.
    assert copy_path.read_bytes() == older_bytes
    with sqlite_board.SqliteBoard(str(copy_path)) as still_there:
        assert [row["title"] for row in still_there.rows()] == ["the older backup"]


def test_backup_under_concurrent_writers_leaves_a_consistent_copy(tmp_path):
    """Three agents writing during the copy still leave a copy that opens.

    A fleet claims and notes rows while the backup runs, which is exactly the
    case a plain file copy gets wrong; the copy has to come out readable with
    the rows that were already there, and the source has to stay writable.
    """
    source_path = tmp_path / "busy.db"
    copy_path = tmp_path / "backups" / "board.db"
    board = sqlite_board.SqliteBoard(str(source_path))
    board.create(title="before the copy")
    board.note("1", "note before the copy")
    errors = []

    def write(worker):
        try:
            for n in range(15):
                created = board.create(title="worker %d row %d" % (worker, n))
                board.note(created["id"], "note %d-%d" % (worker, n))
        except Exception as exc:  # noqa: BLE001 - recorded, never left in a thread
            errors.append(exc)

    try:
        writers = [threading.Thread(target=write, args=(i,)) for i in range(3)]
        for writer in writers:
            writer.start()
        board_backup.backup_board(board, copy_path)
        for writer in writers:
            writer.join()

        assert errors == []
        # The copy is a whole database, not a snapshot of some mid-write page.
        copy_conn = sqlite3.connect(str(copy_path))
        try:
            assert copy_conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            stored = [
                json.loads(data)["title"]
                for (data,) in copy_conn.execute("SELECT data FROM rows ORDER BY rowid")
            ]
        finally:
            copy_conn.close()
        assert "before the copy" in stored
        assert len(stored) <= len(board.rows())

        # The source kept taking writes through the whole copy: the 46 rows
        # already stored (1 + 3 workers x 15) were all given ids, so the next
        # write lands on the id after the last of them.
        assert board.create(title="after the copy")["id"] == "47"
    finally:
        board.close()


def test_two_backups_of_one_board_do_not_share_a_temporary_file(tmp_path):
    """Two agents backing the same board up to one path both come out whole.

    If they wrote through one temporary file, a half-written part could be moved
    into place -- the torn copy this module exists to prevent. The copy left
    behind is a whole board, and the destination folder holds nothing else.
    """
    source_path = tmp_path / "live.db"
    copy_path = tmp_path / "backups" / "board.db"
    with sqlite_board.SqliteBoard(str(source_path)) as source:
        source.create(title="row one")
        source.note("1", "note one")
        errors = []

        def take_backup():
            try:
                board_backup.backup_board(source, copy_path)
            except Exception as exc:  # noqa: BLE001 - recorded, never left in a thread
                errors.append(exc)

        writers = [threading.Thread(target=take_backup) for _ in range(2)]
        for writer in writers:
            writer.start()
        for writer in writers:
            writer.join()

        assert errors == []
        assert list(copy_path.parent.iterdir()) == [copy_path]

    with sqlite_board.SqliteBoard(str(copy_path)) as copy:
        rows = copy.rows()
        assert [row["title"] for row in rows] == ["row one"]
        assert _note_texts(rows[0]) == ["note one"]


def test_backup_accepts_a_live_connection(tmp_path):
    source_path = tmp_path / "raw.db"
    copy_path = tmp_path / "copy.db"
    conn = sqlite3.connect(str(source_path))
    conn.execute("CREATE TABLE rows (id TEXT PRIMARY KEY, data TEXT NOT NULL)")
    conn.execute(
        "INSERT INTO rows (id, data) VALUES (?, ?)",
        ("1", json.dumps({"id": "1", "title": "from a raw connection"})),
    )
    conn.commit()

    board_backup.backup_board(conn, copy_path)

    # The connection the copy read from stays usable afterwards.
    conn.execute(
        "INSERT INTO rows (id, data) VALUES (?, ?)",
        ("2", json.dumps({"id": "2", "title": "written after the copy"})),
    )
    conn.commit()
    conn.close()

    copy_conn = sqlite3.connect(str(copy_path))
    try:
        titles = [
            json.loads(data)["title"]
            for (data,) in copy_conn.execute("SELECT data FROM rows ORDER BY rowid")
        ]
    finally:
        copy_conn.close()
    assert titles == ["from a raw connection"]