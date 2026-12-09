"""superleader.board_doctor - a read-only look at a stored SQLite board file.

When a local board will not open or looks empty, a user needs to see the file
path, whether the expected table exists, how many rows are stored, and which
stored payloads are not valid JSON -- without changing anything. :func:`inspect`
opens the file through SQLite's read-only mode, so it can neither create a
missing file nor write to a stored one, and it names row ids instead of
payloads: a note body is never printed. Everything that is wrong with the file
becomes a plain-string problem, never an exception, so the doctor is safe to
run on a backup copy.
"""

import json
import os
import sqlite3
from urllib.request import pathname2url

__all__ = ["inspect"]

# The one table superleader.sqlite_board stores rows and their notes in.
_TABLE = "rows"


def _as_text(path):
    """Return ``path`` as its public string spelling.

    ``pathlib`` values go through ``os.fspath`` and bytes are decoded, so the
    usual path types all work; the spelling is kept exactly as the caller
    wrote it, because the report's path is the one a user recognises.
    """
    if isinstance(path, (bytes, bytearray)):
        return bytes(path).decode("utf-8", "replace")
    if isinstance(path, os.PathLike):
        raw = os.fspath(path)
        return raw.decode("utf-8", "replace") if isinstance(raw, (bytes, bytearray)) else raw
    return path


def _connect_ro(path):
    """Open ``path`` as a fresh read-only SQLite connection.

    The ``mode=ro`` URI parameter is what keeps the promise: SQLite cannot
    create a missing file and cannot write to a stored one through it, so no
    journal or side file can appear beside the board.
    """
    uri = "file:" + pathname2url(os.path.abspath(path)) + "?mode=ro"
    return sqlite3.connect(uri, uri=True)


def _table_exists(conn):
    """Whether the expected board table is present in the open database."""
    cur = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?",
        (_TABLE,),
    )
    return cur.fetchone() is not None


def _read_rows(conn):
    """Return every stored ``(id, data)`` pair in storage order."""
    # The table name is this module's own constant, never caller input.
    cur = conn.execute("SELECT id, data FROM %s ORDER BY rowid" % _TABLE)
    return cur.fetchall()


def _valid_json(data):
    """Whether one stored payload parses as JSON.

    A payload SQLite hands over as something other than text or as ``None``
    fails to parse and counts as invalid, which is the honest answer.
    """
    try:
        json.loads(data)
    except (ValueError, TypeError):
        return False
    return True


def _new_report(text):
    """Return the empty report the inspect of ``text`` fills in."""
    return {
        "path": text,
        "exists": False,
        "table_exists": False,
        "row_count": 0,
        "invalid_json_ids": [],
        "problems": [],
    }


def _inspect(path):
    """Inspect one board path, collecting problems instead of raising."""
    text = _as_text(path)
    report = _new_report(text)
    if not text:
        report["problems"].append(
            "no board file path given; pass the path of the sqlite board file"
        )
        return report
    try:
        exists = os.path.exists(text)
        is_dir = os.path.isdir(text)
        is_file = os.path.isfile(text)
    except (OSError, ValueError):
        # An un-stat-able path is reported, not raised: the doctor must still
        # answer on a board path the filesystem refuses to describe.
        report["problems"].append("board file path could not be checked: %s" % text)
        return report
    if not exists:
        report["problems"].append("board file not found: %s" % text)
        return report
    report["exists"] = True
    if is_dir:
        report["problems"].append("board file %s is a directory, not a file" % text)
        return report
    if not is_file:
        report["problems"].append("board file %s is not a regular file" % text)
        return report
    try:
        conn = _connect_ro(text)
    except (sqlite3.Error, OSError, ValueError) as exc:
        report["problems"].append(
            "board file %s could not be opened read-only: %s" % (text, exc)
        )
        return report
    try:
        if not _table_exists(conn):
            report["problems"].append(
                "expected table %r is missing in %s" % (_TABLE, text)
            )
            return report
        report["table_exists"] = True
        rows = _read_rows(conn)
        report["row_count"] = len(rows)
        # Report the ids only: a stored payload can hold a note body.
        for row_id, data in rows:
            if not _valid_json(data):
                report["invalid_json_ids"].append(row_id)
        for row_id in report["invalid_json_ids"]:
            report["problems"].append(
                "row %s holds a payload that is not valid JSON" % (row_id,)
            )
    except sqlite3.Error as exc:
        report["problems"].append(
            "board file %s could not be read as a SQLite database: %s" % (text, exc)
        )
    finally:
        conn.close()
    return report


def inspect(path):  # noqa: A001 - a doctor's one call is named for its job
    """Return a read-only report on the stored board at ``path``.

    ``path`` is the SQLite board file (a ``str``, ``bytes`` or ``os.PathLike``
    all work). The report names the path as given and says whether the file
    exists, whether the expected ``rows`` table is there, how many rows are
    stored, which of them hold payloads that are not valid JSON (by id), and
    one plain-string problem per thing that is wrong. No file is created,
    nothing is written, and no payload body is ever included, so the call is
    safe to make on a backup copy of a live board.
    """
    try:
        return _inspect(path)
    except Exception as exc:  # noqa: BLE001 - the doctor reports, never raises
        report = _new_report(_as_text(path))
        report["problems"].append(
            "board file could not be inspected: %s" % (exc,)
        )
        return report