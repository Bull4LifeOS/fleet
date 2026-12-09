"""Tests for superleader.board_doctor.

Every board file here is built with the real SqliteBoard backend, then looked
at read-only through the doctor. The planted note bodies prove the doctor
never prints a stored payload, and the byte comparisons prove it never writes.
No network and no board backend call happens inside the doctor itself.
"""

import json
import sqlite3

from superleader.sqlite_board import SqliteBoard
from superleader import board_doctor

# A note body planted in stored rows; it must never reach a problem string.
SECRET_BODY = "SECRET-NOTE-BODY-DO-NOT-PRINT"


def _make_board(path, notes=()):
    """Build a stored board file at ``path``; return the created row ids.

    The backend creates the file and its ``rows`` table on construction, so a
    board with no notes still yields a valid, empty file.
    """
    board = SqliteBoard(str(path))
    try:
        ids = []
        for title, note in notes:
            row = board.create(title)
            ids.append(str(row["id"]))
            if note:
                board.note(row["id"], note)
        return ids
    finally:
        board.close()


def _corrupt_payload(path, row_id, payload):
    """Rewrite one stored payload directly, as a broken writer would."""
    conn = sqlite3.connect(str(path))
    try:
        conn.execute(
            "UPDATE rows SET data = ? WHERE id = ?", (payload, str(row_id))
        )
        conn.commit()
    finally:
        conn.close()


def _joined(problems):
    return "\n".join(problems)


def test_healthy_file_reports_path_row_count_and_no_problems(tmp_path):
    path = tmp_path / "board.db"
    _make_board(path, notes=[("row one", "plain note"), ("row two", SECRET_BODY)])
    report = board_doctor.inspect(path)
    assert report["path"] == str(path)
    assert report["exists"] is True
    assert report["table_exists"] is True
    assert report["row_count"] == 2
    assert report["invalid_json_ids"] == []
    assert report["problems"] == []


def test_missing_file_is_a_problem_not_an_exception(tmp_path):
    path = tmp_path / "missing.db"
    report = board_doctor.inspect(str(path))
    assert report["exists"] is False
    assert report["table_exists"] is False
    assert report["row_count"] == 0
    assert report["invalid_json_ids"] == []
    problems = _joined(report["problems"])
    assert report["problems"]
    assert str(path) in problems
    assert "not found" in problems
    # The doctor never creates the file (or its folder) it was asked about.
    assert not path.exists()
    assert list(tmp_path.iterdir()) == []


def test_corrupt_json_payload_is_a_problem_not_an_exception(tmp_path):
    path = tmp_path / "board.db"
    ids = _make_board(path, notes=[("row one", "fine"), ("row two", SECRET_BODY)])
    # A half-written note payload still holding its note body.
    _corrupt_payload(path, ids[1], '{"notes": [{"note": "' + SECRET_BODY + '"')
    report = board_doctor.inspect(path)
    assert report["exists"] is True
    assert report["table_exists"] is True
    assert report["row_count"] == 2
    assert report["invalid_json_ids"] == [ids[1]]
    problems = _joined(report["problems"])
    assert "JSON" in problems
    assert ids[1] in problems
    # A payload body is never printed, not even a broken one.
    assert SECRET_BODY not in problems
    assert SECRET_BODY not in json.dumps(report, default=str)


def test_doctor_writes_nothing_and_leaves_bytes_unchanged(tmp_path):
    path = tmp_path / "board.db"
    _make_board(path, notes=[("row one", SECRET_BODY)])
    before = path.read_bytes()
    before_entries = sorted(p.name for p in tmp_path.iterdir())
    report = board_doctor.inspect(path)
    assert report["problems"] == []
    assert path.read_bytes() == before
    # No journal, wal or side file appears next to the board.
    assert sorted(p.name for p in tmp_path.iterdir()) == before_entries


def test_row_count_counts_stored_rows_even_with_repeated_ids(tmp_path):
    path = tmp_path / "board.db"
    conn = sqlite3.connect(str(path))
    try:
        # A board table written without the primary key can hold a repeated
        # id; the doctor still counts the stored rows, and invents no rule.
        conn.execute("CREATE TABLE rows (id TEXT, data TEXT)")
        conn.execute(
            "INSERT INTO rows (id, data) VALUES ('7', ?)",
            (json.dumps({"id": "7"}),),
        )
        conn.execute(
            "INSERT INTO rows (id, data) VALUES ('7', ?)",
            (json.dumps({"id": "7", "second": True}),),
        )
        conn.commit()
    finally:
        conn.close()
    report = board_doctor.inspect(path)
    assert report["table_exists"] is True
    assert report["row_count"] == 2
    assert report["invalid_json_ids"] == []
    assert report["problems"] == []


def test_file_that_is_not_sqlite_is_a_problem_and_stays_unchanged(tmp_path):
    path = tmp_path / "board.db"
    path.write_text("this is not a database", encoding="utf-8")
    before = path.read_bytes()
    report = board_doctor.inspect(path)
    assert report["exists"] is True
    assert report["table_exists"] is False
    assert report["row_count"] == 0
    problems = _joined(report["problems"])
    assert report["problems"]
    assert "SQLite" in problems
    assert path.read_bytes() == before


def test_directory_path_is_a_problem(tmp_path):
    path = tmp_path / "boarddir"
    path.mkdir()
    report = board_doctor.inspect(path)
    assert report["exists"] is True
    assert report["table_exists"] is False
    assert report["row_count"] == 0
    problems = _joined(report["problems"])
    assert report["problems"]
    assert "directory" in problems


def test_empty_board_reports_zero_rows_and_no_problems(tmp_path):
    path = tmp_path / "board.db"
    _make_board(path)
    report = board_doctor.inspect(path)
    assert report["exists"] is True
    assert report["table_exists"] is True
    assert report["row_count"] == 0
    assert report["problems"] == []


def test_valid_json_that_is_not_an_object_is_not_a_problem(tmp_path):
    path = tmp_path / "board.db"
    conn = sqlite3.connect(str(path))
    try:
        conn.execute("CREATE TABLE rows (id TEXT PRIMARY KEY, data TEXT NOT NULL)")
        conn.execute("INSERT INTO rows (id, data) VALUES ('1', '[1, 2]')")
        conn.commit()
    finally:
        conn.close()
    # Only JSON validity is the doctor's question; nothing else is invented.
    report = board_doctor.inspect(path)
    assert report["row_count"] == 1
    assert report["invalid_json_ids"] == []
    assert report["problems"] == []