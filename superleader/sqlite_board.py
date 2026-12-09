"""superleader.sqlite_board - a task board backend stored in a local SQLite file.

A user with no hosted board and no network can point the kit at a SQLite database
file (by default under the repo's ``.superleader/`` folder) and get the same five
calls as the hosted :class:`superleader.board.Board`: ``rows``, ``row``, ``claim``,
``note`` and ``create``. Rows and their notes live in one table in that file, so
the whole board is a single portable artifact.
"""
import json
import os
import sqlite3
import threading
import time
from pathlib import Path

try:
    from .board_backend import BoardBackend
except Exception:  # noqa: BLE001 - base module may not have landed yet
    BoardBackend = object

try:
    from . import board as _board_mod
except Exception:  # noqa: BLE001
    _board_mod = None

BoardError = getattr(_board_mod, "BoardError", Exception)

_PATH_KEYS = ("path", "db_path", "database", "db", "file", "filename", "sqlite_path")


def _is_missing_path(path):
    """Whether a database path counts as missing (``None`` or empty)."""
    return path is None or (isinstance(path, (str, bytes, bytearray)) and path in ("", b""))


def _resolve_path(path, kwargs):
    """Pick a database path from positional/keyword arguments."""
    if _is_missing_path(path):
        for key in _PATH_KEYS:
            if key in kwargs and not _is_missing_path(kwargs[key]):
                path = kwargs[key]
                kwargs.pop(key, None)
                break
    if _is_missing_path(path):
        path = os.path.join(".superleader", "board.db")
    return path


def _as_str_path(path):
    """Normalise a database path to its public string spelling.

    PathLike values go through ``os.fspath`` and bytes are decoded, so the
    usual path types all work. The spelling itself is kept exactly as the
    caller wrote it: ``db_path`` is public, and rewriting it (for example
    turning a Windows-style backslash into a slash) broke callers that
    compare it with the path they passed in.
    """
    if isinstance(path, (bytes, bytearray)):
        return bytes(path).decode("utf-8", "replace")
    if isinstance(path, os.PathLike):
        raw = os.fspath(path)
        return raw.decode("utf-8", "replace") if isinstance(raw, (bytes, bytearray)) else raw
    return path


def _openable_path(path):
    """Return the path actually handed to ``mkdir``/SQLite.

    On POSIX a backslash from a Windows-style path is treated as a
    separator (so a ``sub`` backslash ``dir`` path creates the nested
    folder), and a leading ``~`` is expanded: the parent folder was
    already expanded for ``mkdir`` while the path handed to SQLite was
    not, which made a ``~/board.db`` path fail to open. Only this
    internal copy is rewritten; the public ``db_path`` keeps the
    caller's spelling.
    """
    if isinstance(path, str):
        if os.sep != "\\":
            path = path.replace("\\", os.sep)
        path = os.path.expanduser(path)
    return path


class SqliteBoard(BoardBackend):
    """A board backend backed by a single SQLite database file.

    The file is created (along with its parent folder) on first use. Rows are
    stored as JSON blobs keyed by id, which keeps the schema stable even as row
    shapes evolve, while still allowing filtering by assignee and status.
    """

    def __init__(self, path=None, agent=None, *args, **kwargs):
        # Allow extra positional args to be interpreted loosely.
        if args:
            if path is None:
                path = args[0]
                args = args[1:]
            if agent is None and args:
                # A trailing string after the path is treated as the agent name.
                if isinstance(args[0], str):
                    agent = args[0]
                    args = args[1:]
        path = _resolve_path(path, kwargs)
        if agent is None:
            agent = kwargs.pop("agent", None)
        if agent is None:
            agent = kwargs.pop("name", None)
        if agent is None:
            agent = kwargs.pop("user", None)
        if agent is None:
            agent = "agent"

        self.agent = agent
        self.db_path = _as_str_path(path)
        # Open the normalised copy; ``self.db_path`` above stays verbatim.
        open_path = _openable_path(self.db_path)

        if open_path not in (None, "", ":memory:"):
            parent = Path(open_path).expanduser().parent
            if str(parent) not in ("", "."):
                try:
                    parent.mkdir(parents=True, exist_ok=True)
                except OSError:
                    pass

        self._lock = threading.RLock()
        if open_path == ":memory:":
            # Keep one shared connection for in-memory databases.
            self._conn = sqlite3.connect(":memory:", check_same_thread=False)
        else:
            self._conn = sqlite3.connect(open_path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        with self._lock:
            self._conn.execute(
                "CREATE TABLE IF NOT EXISTS rows (id TEXT PRIMARY KEY, data TEXT NOT NULL)"
            )
            self._conn.commit()

    @property
    def path(self):
        return self.db_path

    @property
    def database(self):
        return self.db_path

    @property
    def database_path(self):
        return self.db_path

    # -- helpers -------------------------------------------------------------
    def _rowid_order(self):
        return "rowid"

    def _load_all(self):
        with self._lock:
            cur = self._conn.execute("SELECT id, data FROM rows ORDER BY rowid")
            out = []
            for r in cur.fetchall():
                try:
                    obj = json.loads(r["data"])
                except (ValueError, TypeError):
                    obj = {"id": r["id"]}
                if not isinstance(obj, dict):
                    obj = {"id": r["id"], "value": obj}
                if "id" not in obj or str(obj["id"]) != str(r["id"]):
                    # Keep the id the row is stored under; a mismatched id
                    # inside the payload would make claim/note save a second
                    # row instead of updating this one.
                    obj["id"] = r["id"]
                out.append(obj)
            return out

    def _find(self, row_id):
        with self._lock:
            cur = self._conn.execute("SELECT data FROM rows WHERE id = ?", (str(row_id),))
            r = cur.fetchone()
            if r is None:
                return None
            try:
                obj = json.loads(r["data"])
            except (ValueError, TypeError):
                obj = {"id": row_id}
            if not isinstance(obj, dict):
                obj = {"id": row_id, "value": obj}
            if "id" not in obj:
                obj["id"] = row_id
            elif str(obj["id"]) != str(row_id):
                obj["id"] = str(row_id)
            return obj

    def _save(self, row):
        rid = str(row.get("id"))
        payload = json.dumps(row, ensure_ascii=False, default=str)
        with self._lock:
            self._conn.execute(
                "INSERT INTO rows (id, data) VALUES (?, ?) "
                "ON CONFLICT(id) DO UPDATE SET data=excluded.data",
                (rid, payload),
            )
            self._conn.commit()
        # Return the row as stored (JSON round-tripped) so callers never see
        # values JSON had to convert, such as sets, bytes or int dict keys.
        return json.loads(payload)

    def _delete(self, row_id):
        with self._lock:
            self._conn.execute("DELETE FROM rows WHERE id = ?", (str(row_id),))
            self._conn.commit()

    def _next_id(self):
        existing = [r.get("id") for r in self._load_all()]
        nums = []
        for rid in existing:
            try:
                nums.append(int(rid))
            except (TypeError, ValueError):
                pass
        # Auto ids stay positive even if a caller stored only negative ids.
        nxt = max(max(nums) if nums else 0, 0) + 1
        return str(nxt)

    def _wrap(self, row):
        """Return a result that is both the row and carries a 'task' key."""
        out = dict(row)
        out["task"] = dict(row)
        return out

    def close(self):
        try:
            self._conn.close()
        except Exception:  # noqa: BLE001
            pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
        return False

    # -- public API ---------------------------------------------------------
    def create(self, *args, **kwargs):
        """Create a new row.

        Accepts a dict, a title string, or keyword arguments. Returns the created
        row (also available under the ``task`` key, matching the hosted board's
        response shape).
        """
        row = {}
        if args:
            first = args[0]
            if isinstance(first, dict):
                row.update(first)
            elif isinstance(first, str):
                row["title"] = first
                if len(args) > 1 and isinstance(args[1], str):
                    row["assignee"] = args[1]
                if len(args) > 2:
                    # best-effort: third positional -> status
                    row.setdefault("status", args[2])
            else:
                row["title"] = str(first)
            # Any further positional kwargs-like pairs are ignored.
        row.update(kwargs)

        if "status" not in row or row.get("status") is None:
            row["status"] = "open"
        if "score" not in row:
            row["score"] = 0
        if "cost" not in row:
            row["cost"] = 0
        if "notes" not in row or row.get("notes") is None:
            row["notes"] = []

        # Allocate the id and save it under one lock: otherwise two threads
        # can pick the same next id and the second save overwrites the first.
        with self._lock:
            rid = row.get("id")
            if rid is None or (isinstance(rid, str) and rid == ""):
                row["id"] = self._next_id()
            else:
                # An explicit id that is already stored is a collision, not an
                # update: refuse it before saving so the other agent's row is
                # left byte for byte unchanged.
                rid_str = str(rid)
                cur = self._conn.execute(
                    "SELECT 1 FROM rows WHERE id = ?", (rid_str,)
                )
                if cur.fetchone() is not None:
                    raise BoardError(409, "id %s already exists" % rid_str)
            saved = self._save(row)
        return self._wrap(saved)

    def rows(self, assignee=None, status=None, **filters):
        """Return rows, optionally filtered by assignee/status (and other fields)."""
        out = self._load_all()
        if assignee is not None:
            out = [r for r in out if r.get("assignee") == assignee]
        if status is not None:
            out = [r for r in out if r.get("status") == status]
        for key, val in filters.items():
            out = [r for r in out if r.get(key) == val]
        # Return copies.
        return [dict(r) for r in out]

    def row(self, row_id):
        """Return one row by id, or raise BoardError if it does not exist."""
        found = self._find(row_id)
        if found is None:
            raise BoardError(404, "not found")
        return dict(found)

    def claim(self, row_id, agent=None):
        """Claim a row exclusively for ``agent`` (or this board's agent).

        Why one immediate transaction: two board instances on the same file
        must not both read an open row and then overwrite each other's claim.
        ``BEGIN IMMEDIATE`` takes the write lock before the read, so a second
        agent sees the stored claimer and is refused with a ``BoardError``
        that names it. Re-claiming the row as its current holder writes
        nothing, and a refused claim rolls back untouched.
        """
        who = agent if agent is not None else self.agent
        with self._lock:
            try:
                self._conn.execute("BEGIN IMMEDIATE")
                found = self._find(row_id)
                if found is None:
                    raise BoardError(404, "not found")
                holder = found.get("claimed_by")
                if holder is not None and str(holder) != str(who):
                    raise BoardError(
                        409, "row %s already claimed by %s" % (row_id, holder)
                    )
                if holder is not None:
                    # The row's own holder claiming again is a no-op: return
                    # the stored row without rewriting a single byte.
                    saved = found
                else:
                    found["status"] = "claimed"
                    found["claimed_by"] = who
                    saved = self._save(found)
                self._conn.commit()
            except Exception:
                self._conn.rollback()
                raise
        return self._wrap(saved)

    def note(self, row_id, text, by=None, note=None):
        """Post a note on a row."""
        if text is None and note is not None:
            text = note
        # Support note(id, text=...) or note(id, note=...)
        # Read-modify-write under one lock so concurrent notes are not lost.
        with self._lock:
            found = self._find(row_id)
            if found is None:
                raise BoardError(404, "not found")
            notes = found.get("notes")
            if not isinstance(notes, list):
                notes = [] if notes is None else [notes]
            entry = {"by": by if by is not None else self.agent, "note": text,
                    "text": text, "at": time.time()}
            notes.append(entry)
            found["notes"] = notes
            saved = self._save(found)
        return self._wrap(saved)


# Convenience aliases.
Board = SqliteBoard
SQLiteBoard = SqliteBoard
SqliteBackend = SqliteBoard
SqliteBoardBackend = SqliteBoard


__all__ = [
    "SqliteBoard",
    "Board",
    "SQLiteBoard",
    "SqliteBackend",
    "SqliteBoardBackend",
    "BoardError",
    "BoardBackend",
]
