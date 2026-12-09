"""superleader.board_backup - copy a live SQLite board without a torn file.

The SQLite board is one file, so the obvious way to back it up -- copying that
file -- is only safe while nothing writes to it: a fleet claims rows and posts
notes continuously, and a copy taken mid-write can produce a database that fails
to open. This module lets SQLite itself write the copy instead, through
``sqlite3.Connection.backup``, which reads the source under its own lock and
writes whole pages. The source stays open throughout, so other agents keep
claiming and noting while the backup runs.

The copy lands on a sibling temporary file and is moved into place only once it
is complete, so a failed backup cannot leave a half-written database where a
good backup used to be. An unusable source -- a missing file, a directory, a
file that is not a database -- raises one :exc:`BoardBackupError` naming it and
leaves the destination exactly as it was.

The copy is the whole file: schema, rows, notes and any constraint the stored
backend carries, which is what a later read (for example the board doctor) or a
restore needs.
"""

import os
import sqlite3
import threading
from pathlib import Path
from urllib.parse import quote

__all__ = ["backup_board", "BoardBackupError"]


class BoardBackupError(Exception):
    """Raised when a board cannot be backed up.

    The destination is left untouched, so the caller can try another path (or
    keep using the previous backup) instead of wondering whether a half-written
    file is safe to read.
    """


def _open_source(source):
    """Return ``(connection, was_opened_here)`` for a board ``source``.

    A live board is taken as it is: an open ``sqlite3.Connection``, or a board
    object carrying one (the SQLite backend keeps its in ``_conn``). That is the
    case worth optimising for, because it is the only way to snapshot a board
    other agents are writing to right now without re-opening the file beside
    them. Anything else is a path, opened read-only so the backup can never
    create a missing file, write to the source, or recover its journal file.
    """
    if isinstance(source, sqlite3.Connection):
        return source, False
    conn = getattr(source, "_conn", None)
    if isinstance(conn, sqlite3.Connection):
        return conn, False
    # mode=ro plus URI quoting: a '?' or '#' inside a path must stay part of it.
    path = os.fsdecode(source)
    return sqlite3.connect("file:" + quote(path) + "?mode=ro", uri=True), True


def backup_board(source, destination):
    """Copy the SQLite board at ``source`` into ``destination``; return the path.

    ``source`` is an open board connection, a board object holding one, or a
    path to a SQLite file; ``destination`` is the path of the copy, whose parent
    folders are created when they are missing. The copy is a snapshot taken now:
    rows written to the source afterwards are not in it, and the source stays
    open either way.

    Raises :exc:`BoardBackupError` when the source is not a readable database or
    the copy cannot be finished. An existing destination backup survives such a
    failure byte for byte, because the copy only replaces it once it is whole.
    """
    dest = Path(os.fsdecode(destination))
    parent = dest.parent
    # Written next to the destination, then moved: a move within one folder is
    # atomic, so the destination is either the old file or the whole new one.
    # The name is unique per call because a lead and a worker can back the same
    # board up to the same path at the same time; sharing one temporary file
    # would let a half-written part be moved into place.
    part = parent / ("%s.backup-%d-%d-part" % (
        dest.name, os.getpid(), threading.get_ident()
    ))
    source_conn = None
    opened_here = False
    try:
        source_conn, opened_here = _open_source(source)
        if str(parent) not in ("", "."):
            parent.mkdir(parents=True, exist_ok=True)
        part.unlink(missing_ok=True)
        copy_conn = sqlite3.connect(str(part))
        try:
            source_conn.backup(copy_conn)
        finally:
            copy_conn.close()
        os.replace(str(part), str(dest))
    except (sqlite3.Error, OSError) as exc:
        raise BoardBackupError("cannot back up %s: %s" % (source, exc)) from exc
    finally:
        if opened_here and source_conn is not None:
            source_conn.close()
        # No-op after a successful replace; the leftover half-copy otherwise.
        part.unlink(missing_ok=True)
    return dest