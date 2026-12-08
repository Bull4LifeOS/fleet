"""Edge-case tests for superleader.sqlite_board.

These pin how the SQLite board treats empty and missing input, wrong types,
unicode and very long strings, Windows-style paths, injected I/O failures
(faked; no real network or subprocess is involved -- the module makes
neither call), and boundary values. Tests whose docstring says a bug was
found failed against the module as first written and pass only because of
the smallest fix recorded there.

Anti-hang notes (the first landing timed out at 600s without finishing):
thread joins use one bounded deadline and daemon threads, so a deadlock
would fail fast instead of hanging the whole suite, and injected failures
patch only this module's namespace (``sqlite_board.Path`` /
``sqlite_board.sqlite3`` / an instance's connection), never the global
``pathlib`` or ``sqlite3`` modules, so no test can leave global state
patched for the tests that follow it.
"""

import os
import sqlite3
import threading
import time
import types

import pytest

from superleader import sqlite_board
from superleader.sqlite_board import BoardError, SqliteBoard


@pytest.fixture
def board():
    """Yield a fresh in-memory board, closed after the test."""
    b = SqliteBoard(":memory:")
    try:
        yield b
    finally:
        b.close()


def test_empty_board_missing_rows_and_bare_create(board):
    """Empty board lists nothing; missing ids raise BoardError(404), not a crash."""
    assert board.rows() == []
    for fn in (
        lambda: board.row("missing"),
        lambda: board.row(None),
        lambda: board.row(""),
        lambda: board.row(999999),
        lambda: board.claim("missing"),
        lambda: board.claim(None),
        lambda: board.note("missing", "hello"),
    ):
        with pytest.raises(BoardError) as excinfo:
            fn()
        assert excinfo.value.status == 404

    created = board.create()
    assert created["id"]
    assert created["status"] == "open"
    assert board.row(created["id"])["status"] == "open"
    assert len(board.rows()) == 1


def test_empty_string_path_uses_default_board_file(tmp_path, monkeypatch):
    """Bug found: SqliteBoard("") opened an ephemeral temp database that
    vanished on close, instead of falling back to the default board file
    the way None does. An empty path (as from an unset config value) now
    counts as missing."""
    monkeypatch.chdir(tmp_path)
    b = SqliteBoard("")
    try:
        assert b.db_path == os.path.join(".superleader", "board.db")
        b.create(title="kept")
    finally:
        b.close()
    assert (tmp_path / ".superleader" / "board.db").is_file()

    b2 = SqliteBoard(db_path="")
    try:
        assert [r["title"] for r in b2.rows()] == ["kept"]
    finally:
        b2.close()


def test_tilde_path_is_expanded_before_opening(tmp_path, monkeypatch):
    """Bug found: the parent folder was created from the expanded path but
    SQLite was handed the literal '~/board.db', so opening it raised
    OperationalError. The path handed to SQLite is now expanded too,
    while the public ``db_path`` keeps the caller's spelling."""
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.chdir(tmp_path)

    b = SqliteBoard("~/board.db")
    try:
        assert b.db_path == "~/board.db"
        b.create(title="home board")
    finally:
        b.close()
    assert (home / "board.db").is_file()

    b2 = SqliteBoard("~/board.db")
    try:
        assert [r["title"] for r in b2.rows()] == ["home board"]
    finally:
        b2.close()


def test_missing_parent_folders_are_created(tmp_path):
    """A database path whose parent folders do not exist yet is created."""
    db_path = tmp_path / "new" / "nested" / "board.db"
    assert not db_path.parent.exists()
    b = SqliteBoard(str(db_path))
    try:
        b.create(title="deep")
        assert [r["title"] for r in b.rows()] == ["deep"]
    finally:
        b.close()
    assert db_path.is_file()


def test_windows_style_separators_create_nested_folders(tmp_path, monkeypatch):
    """Bug found: on POSIX a backslash was kept as a literal filename
    character, so 'sub\\dir\\board.db' landed as one flat file instead of
    nested folders. Backslashes are now treated as separators when the
    database is opened, while ``db_path`` keeps the caller's spelling."""
    monkeypatch.chdir(tmp_path)
    b = SqliteBoard(r"sub\dir\board.db")
    try:
        assert b.db_path == r"sub\dir\board.db"
        b.create(title="windows")
    finally:
        b.close()
    assert (tmp_path / "sub" / "dir" / "board.db").is_file()

    b2 = SqliteBoard(r"sub\dir\board.db")
    try:
        assert [r["title"] for r in b2.rows()] == ["windows"]
    finally:
        b2.close()


@pytest.mark.skipif(os.sep == "\\", reason="drive-letter path is native on Windows")
def test_windows_drive_path_is_usable_on_posix(tmp_path, monkeypatch):
    """Bug found: a Windows drive path was one literal filename on POSIX.
    With separators normalised it becomes a nested relative path that
    opens, persists, and reopens."""
    monkeypatch.chdir(tmp_path)
    b = SqliteBoard(r"C:\work\board.db")
    try:
        assert b.db_path == r"C:\work\board.db"
        b.create(title="drive")
    finally:
        b.close()
    assert (tmp_path / "C:" / "work" / "board.db").is_file()

    b2 = SqliteBoard(r"C:\work\board.db")
    try:
        assert [r["title"] for r in b2.rows()] == ["drive"]
    finally:
        b2.close()


def test_windows_db_path_spelling_is_preserved_publicly(tmp_path, monkeypatch):
    """Bug found on the runner (round 2): rewriting ``db_path`` itself
    ('.superleader\\board.db' -> '.superleader/board.db') broke
    test_board_factory_edge's exact-preservation contract, failing
    ``test_sqlite_build_with_a_windows_style_path`` in the full suite.
    Only the internal path handed to SQLite is normalised now; the
    public ``db_path`` is the caller's spelling, verbatim."""
    monkeypatch.chdir(tmp_path)
    windows = r".superleader\board.db"
    b = SqliteBoard(windows)
    try:
        assert b.db_path == windows
        assert b.rows() == []
        b.create(title="kept")
    finally:
        b.close()
    assert (tmp_path / ".superleader" / "board.db").is_file()

    b2 = SqliteBoard(windows)
    try:
        assert [r["title"] for r in b2.rows()] == ["kept"]
    finally:
        b2.close()


def test_wrong_type_paths_raise_type_error():
    """Non-path types for the database path raise TypeError, not a crash
    deep inside sqlite3."""
    for bad in (123, ["board.db"], {"path": "board.db"}, object()):
        with pytest.raises(TypeError):
            SqliteBoard(bad)
    with pytest.raises(ValueError):
        SqliteBoard("a\x00b.db")


def test_wrong_type_ids_filters_and_notes_do_not_crash(board):
    """Wrong-typed ids, filters, note text and agents are handled by string
    coercion on lookup and JSON round-tripping on storage."""
    board.create(id=0, title="zero")
    assert board.row(0)["title"] == "zero"
    assert board.row("0")["title"] == "zero"
    with pytest.raises(BoardError):
        board.row(["not", "an", "id"])

    board.create(id=1.5, title="float id")
    assert board.row(1.5)["title"] == "float id"
    assert board.row("1.5")["title"] == "float id"

    assert board.rows(assignee=123) == []
    assert board.rows(status=123) == []

    board.create(title="notes", assignee="someone")
    board.note(board.rows(assignee="someone")[0]["id"], 123, by=456)
    fetched = board.rows(assignee="someone")[0]
    assert fetched["notes"][-1]["text"] == 123
    assert fetched["notes"][-1]["by"] == 456

    board.note(fetched["id"], None, note="fallback text")
    assert board.row(fetched["id"])["notes"][-1]["text"] == "fallback text"

    board.claim(fetched["id"], agent=789)
    assert board.row(fetched["id"])["claimed_by"] == 789


def test_unicode_titles_paths_and_notes_round_trip(tmp_path):
    """Unicode in paths, titles, assignees and notes survives a round trip
    through the file and a reopen."""
    db_path = tmp_path / "café board 📋.db"
    b = SqliteBoard(str(db_path))
    try:
        created = b.create(title="café 🎉 ☃", assignee="üser")
        b.note(created["id"], "nöte 🎉")
    finally:
        b.close()

    b2 = SqliteBoard(str(db_path))
    try:
        rows = b2.rows(assignee="üser")
        assert len(rows) == 1
        assert rows[0]["title"] == "café 🎉 ☃"
        assert rows[0]["notes"][-1]["text"] == "nöte 🎉"
    finally:
        b2.close()


def test_very_long_title_round_trips(board):
    """A 100k-character (multi-byte) title is stored and fetched intact."""
    title = "é" * 100_000
    created = board.create(title=title)
    assert board.row(created["id"])["title"] == title
    assert board.rows()[0]["title"] == title


def test_empty_id_is_auto_assigned(board):
    """Bug found: create(id="") stored the row under the empty id, which
    looks exactly like a missing id to every caller. An empty id now gets
    an auto-assigned id like a missing one (id=0 is still honoured)."""
    created = board.create(id="", title="empty id")
    assert created["id"]
    assert board.row(created["id"])["title"] == "empty id"
    with pytest.raises(BoardError):
        board.row("")


def test_negative_manual_id_does_not_poison_auto_ids(board):
    """Bug found: with only a negative manual id present, the next auto id
    was negative too (-4 after -5). Auto ids now stay positive."""
    board.create(id=-5, title="negative")
    assert board.create(title="auto")["id"] == "1"
    assert board.create(title="auto two")["id"] == "2"


def test_zero_and_huge_ids_round_trip(board):
    """Boundary ids: 0 is fetchable as int and str; a huge int id is kept
    and the next auto id follows it."""
    zero = board.create(id=0, title="zero")
    assert zero["id"] == 0
    assert board.row("0")["title"] == "zero"

    huge = 10**40
    assert board.create(id=huge, title="huge")["id"] == huge
    assert board.row(huge)["title"] == "huge"
    assert board.row(str(huge))["title"] == "huge"
    assert board.create(title="after huge")["id"] == str(huge + 1)


def test_non_json_values_are_returned_as_stored(board):
    """Bug found: create/claim/note returned the caller's original values
    (sets, bytes, objects, int dict keys) while the stored row held their
    JSON-converted forms, so the returned row differed from a refetch and
    could not itself be serialised. Returns now match what is stored."""

    class Struggled:
        def __str__(self):
            return "struggled-title"

    created = board.create(title=Struggled(), payload=b"bytes", tags={1, 2})
    fetched = board.row(created["id"])
    assert created["title"] == "struggled-title" == fetched["title"]
    assert created["payload"] == fetched["payload"] == "b'bytes'"
    assert created["tags"] == fetched["tags"]

    keyed = board.create({1: "one"})
    assert "1" in keyed and 1 not in keyed
    assert board.row(keyed["id"])["1"] == "one"


def test_circular_input_raises_value_error_without_partial_row(board):
    """A self-referencing row cannot be stored: json raises ValueError and
    no partial row is left behind."""
    row = {"title": "loop"}
    row["self"] = row
    with pytest.raises(ValueError):
        board.create(row)
    assert board.rows() == []


def test_sql_injection_strings_are_stored_as_data(board):
    """Quotes and SQL fragments in titles and ids are data, never SQL: the
    table survives and the strings come back verbatim."""
    evil_title = "x'); DROP TABLE rows; --"
    created = board.create(title=evil_title)
    assert board.row(created["id"])["title"] == evil_title

    quoted = board.create(id="a'b", title="quoted")
    assert board.row("a'b")["title"] == "quoted"

    with pytest.raises(BoardError):
        board.row("1' OR '1'='1")
    assert len(board.rows()) == 2


def test_corrupt_stored_rows_fall_back_to_id_only(board):
    """Rows whose stored JSON is unreadable (bad text, a JSON list/string,
    or a blob) are read back as an id-only row instead of failing the
    whole listing, and healthy rows are unaffected."""
    good = board.create(title="good")
    board._conn.execute(
        "INSERT INTO rows (id, data) VALUES (?, ?)", ("badtext", "not json at all")
    )
    board._conn.execute(
        "INSERT INTO rows (id, data) VALUES (?, ?)", ("badlist", "[1, 2, 3]")
    )
    board._conn.execute(
        "INSERT INTO rows (id, data) VALUES (?, ?)", ("badblob", b"\xff\xfe raw")
    )
    board._conn.commit()

    by_id = {r["id"]: r for r in board.rows()}
    assert by_id[good["id"]]["title"] == "good"
    assert by_id["badtext"] == {"id": "badtext"}
    assert by_id["badlist"] == {"id": "badlist", "value": [1, 2, 3]}
    assert by_id["badblob"] == {"id": "badblob"}
    assert board.row("badtext") == {"id": "badtext"}


def test_stored_id_mismatch_is_repaired_and_claim_updates_same_row(board):
    """Bug found: a payload whose inner id disagreed with its primary key
    was returned under the wrong id, and claim() then saved a second row
    under that wrong id, leaving the original row untouched and the board
    listing duplicate ids. Reads now trust the primary key."""
    board._conn.execute(
        "INSERT INTO rows (id, data) VALUES (?, ?)",
        ("stored1", '{"id": "OTHER", "title": "mismatch"}'),
    )
    board._conn.commit()

    assert board.row("stored1")["id"] == "stored1"
    claimed = board.claim("stored1")
    assert claimed["id"] == "stored1"
    assert claimed["status"] == "claimed"
    assert [r["id"] for r in board.rows()] == ["stored1"]
    assert board.row("stored1")["status"] == "claimed"


def test_returned_rows_are_isolated_copies(board):
    """Mutating a returned row (including nested lists) or the caller's
    input list never changes what is stored."""
    input_notes = [{"note": "a"}]
    created = board.create({"title": "orig", "notes": input_notes})
    created["title"] = "mutated"
    created["notes"].append({"note": "evil"})
    input_notes.append({"note": "evil too"})

    fetched = board.row(created["id"])
    assert fetched["title"] == "orig"
    assert fetched["notes"] == [{"note": "a"}]

    fetched["notes"].append({"note": "evil"})
    assert board.row(created["id"])["notes"] == [{"note": "a"}]
    assert board.rows()[0]["notes"] == [{"note": "a"}]


def test_injected_connect_failure_propagates(tmp_path, monkeypatch):
    """If opening the database fails (faked sqlite3.connect), the
    constructor raises that sqlite error instead of swallowing it or
    returning a half-built board."""

    def failing_connect(*args, **kwargs):
        raise sqlite3.OperationalError("unable to open database file (injected)")

    # Patch only this module's namespace, never the global sqlite3 module.
    monkeypatch.setattr(
        sqlite_board, "sqlite3", types.SimpleNamespace(connect=failing_connect)
    )
    with pytest.raises(sqlite3.OperationalError, match="injected"):
        SqliteBoard(str(tmp_path / "board.db"))


def test_injected_mkdir_failure_is_tolerated_when_parent_exists(tmp_path, monkeypatch):
    """Parent-folder creation is best-effort: a (faked) OSError from mkdir
    does not stop a board whose parent folder already exists."""

    class FailingPath:
        """Stand-in for ``sqlite_board.Path`` whose ``mkdir`` always fails."""

        def __init__(self, text=""):
            self._text = str(text)

        def expanduser(self):
            return self

        @property
        def parent(self):
            return FailingPath(os.path.dirname(self._text) or ".")

        def mkdir(self, *args, **kwargs):
            raise OSError("injected mkdir failure")

        def __str__(self):
            return self._text

    # Patch only this module's namespace, never the global pathlib.Path.
    monkeypatch.setattr(sqlite_board, "Path", FailingPath)
    b = SqliteBoard(str(tmp_path / "board.db"))
    try:
        b.create(title="still works")
        assert [r["title"] for r in b.rows()] == ["still works"]
    finally:
        b.close()


def test_injected_insert_failure_leaves_existing_rows_intact(board):
    """If the INSERT fails (faked connection), create raises and the rows
    that were already stored are unchanged and still readable."""

    class FailingConn:
        """Delegate to the real connection but fail every INSERT."""

        def __init__(self, real):
            self._real = real

        def execute(self, sql, params=()):
            if sql.lstrip().upper().startswith("INSERT"):
                raise sqlite3.OperationalError("injected insert failure")
            return self._real.execute(sql, params)

        def __getattr__(self, name):
            return getattr(self._real, name)

    board.create(title="before")
    real_conn = board._conn
    board._conn = FailingConn(real_conn)
    try:
        with pytest.raises(sqlite3.OperationalError, match="injected"):
            board.create(title="never stored")
    finally:
        board._conn = real_conn

    assert [r["title"] for r in board.rows()] == ["before"]
    board.create(title="after")
    assert [r["title"] for r in board.rows()] == ["before", "after"]


def test_close_failure_is_swallowed(board):
    """close() never raises, even if the underlying connection's close
    fails (faked here); closing twice is fine too."""

    class BadCloseConn:
        def close(self):
            raise RuntimeError("injected close failure")

    board._conn = BadCloseConn()
    board.close()  # must not raise


def test_corrupt_file_and_directory_paths_raise_without_clobbering(tmp_path):
    """A corrupt database file and a directory used as the database raise
    sqlite errors; the corrupt file's bytes are left untouched."""
    corrupt = tmp_path / "corrupt.db"
    data = b"not a database" * 50
    corrupt.write_bytes(data)
    with pytest.raises(sqlite3.DatabaseError):
        SqliteBoard(str(corrupt))
    assert corrupt.read_bytes() == data

    with pytest.raises(sqlite3.Error):
        SqliteBoard(str(tmp_path))

    blocker = tmp_path / "afile"
    blocker.write_text("x", encoding="utf-8")
    with pytest.raises(sqlite3.Error):
        SqliteBoard(str(blocker / "board.db"))


def test_operations_after_close_raise_sqlite_programming_error():
    """Using a closed board raises sqlite3.ProgrammingError, double close
    is harmless, and the context manager closes on exit."""
    b = SqliteBoard(":memory:")
    b.create(title="x")
    b.close()
    b.close()
    with pytest.raises(sqlite3.ProgrammingError):
        b.rows()
    with pytest.raises(sqlite3.ProgrammingError):
        b.create(title="y")
    with pytest.raises(sqlite3.ProgrammingError):
        b.row("1")

    with SqliteBoard(":memory:") as managed:
        managed.create(title="inside")
        assert len(managed.rows()) == 1
    with pytest.raises(sqlite3.ProgrammingError):
        managed.rows()


def test_concurrent_creates_do_not_lose_rows(board):
    """Bug found: parallel creates picked the same next id outside any
    lock, so later saves overwrote earlier rows (about half of 200 creates
    were lost). Id allocation and saving are now atomic."""
    errors = []

    def worker(n):
        try:
            for i in range(25):
                board.create(title="t%d-%d" % (n, i))
        except Exception as exc:  # noqa: BLE001 - collected and asserted below
            errors.append(exc)

    threads = [
        threading.Thread(target=worker, args=(n,), daemon=True) for n in range(8)
    ]
    for t in threads:
        t.start()
    deadline = time.monotonic() + 30
    for t in threads:
        t.join(timeout=max(0.0, deadline - time.monotonic()))
    assert not any(t.is_alive() for t in threads), "concurrent creates hung"

    assert errors == []
    rows = board.rows()
    assert len(rows) == 200
    assert len({r["id"] for r in rows}) == 200
    assert len({r["title"] for r in rows}) == 200


def test_concurrent_notes_do_not_lose_notes(board):
    """Bug found: parallel notes raced on read-modify-write and lost about
    half the notes. The read-modify-write is now atomic."""
    created = board.create(title="t")
    errors = []

    def worker(n):
        try:
            for i in range(20):
                board.note(created["id"], "n%d-%d" % (n, i))
        except Exception as exc:  # noqa: BLE001 - collected and asserted below
            errors.append(exc)

    threads = [
        threading.Thread(target=worker, args=(n,), daemon=True) for n in range(4)
    ]
    for t in threads:
        t.start()
    deadline = time.monotonic() + 30
    for t in threads:
        t.join(timeout=max(0.0, deadline - time.monotonic()))
    assert not any(t.is_alive() for t in threads), "concurrent notes hung"

    assert errors == []
    notes = board.row(created["id"])["notes"]
    assert len(notes) == 80
    assert {n["text"] for n in notes} == {
        "n%d-%d" % (n, i) for n in range(4) for i in range(20)
    }
