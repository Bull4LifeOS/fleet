"""Edge-case tests for superleader.board_transfer.

These pin behaviour for messy real input: empty and missing files, wrong
types, unicode and very long strings, Windows-style paths, injected I/O and
board (network) failures, and boundary values. Everything is faked in
memory or in ``tmp_path`` -- no network, no subprocess, nothing slow, so
this file can never hang the suite. Tests whose docstring says "Bug found"
failed against the original module and drove the fix noted there.
"""

import json
from pathlib import Path

import pytest

from superleader import board_transfer

_SENTINEL = object()


class FakeBoard:
    """In-memory board double recording creates and notes."""

    def __init__(
        self,
        rows=_SENTINEL,
        create_results=None,
        fail_create_on=None,
        fail_note_on=None,
        rows_exc=None,
    ):
        self._rows = [] if rows is _SENTINEL else rows
        self._create_results = (
            list(create_results) if create_results is not None else None
        )
        self._fail_create_on = fail_create_on
        self._fail_note_on = fail_note_on
        self._rows_exc = rows_exc
        self.creates = []
        self.notes = []

    def rows(self):
        if self._rows_exc is not None:
            raise self._rows_exc
        return self._rows

    def create(self, **payload):
        if (
            self._fail_create_on is not None
            and len(self.creates) + 1 == self._fail_create_on
        ):
            raise ConnectionError("fake board unavailable")
        self.creates.append(dict(payload))
        if self._create_results is not None:
            if not self._create_results:
                raise AssertionError("no fake create result left")
            return self._create_results.pop(0)
        return {"id": 100 + len(self.creates)}

    def note(self, row_id, text):
        if (
            self._fail_note_on is not None
            and len(self.notes) + 1 == self._fail_note_on
        ):
            raise ConnectionError("fake board unavailable")
        self.notes.append((row_id, text))


def _write(tmp_path, content, name="rows.json"):
    """Write ``content`` (data, str, or bytes) under tmp_path; return the path."""
    path = tmp_path / name
    if isinstance(content, bytes):
        path.write_bytes(content)
    elif isinstance(content, str):
        path.write_text(content, encoding="utf-8")
    else:
        path.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
    return path


def test_export_empty_none_tuple_and_generator_rows(tmp_path):
    """Empty, None, tuple, and generator row collections export cleanly."""
    for index, rows in enumerate(
        [None, [], (), ({"title": "a"},), (row for row in [{"title": "g"}])]
    ):
        path = tmp_path / ("out%d.json" % index)
        board = FakeBoard(rows=rows)
        count = board_transfer.export_rows(board, path)
        exported = json.loads(path.read_text(encoding="utf-8"))
        if index < 3:
            assert count == 0
            assert exported == []
        else:
            assert count == 1
            assert exported[0]["title"] in ("a", "g")


def test_export_unicode_and_very_long_strings_round_trip(tmp_path):
    """Unicode titles are written as UTF-8 and long strings survive intact."""
    long_title = "café 🚀 日本語" + ("x" * 100_000)
    board = FakeBoard(rows=[{"title": long_title, "body": "é" * 50_000}])
    path = tmp_path / "unicode.json"

    assert board_transfer.export_rows(board, path) == 1
    raw = path.read_text(encoding="utf-8")
    # ensure_ascii=False: the characters themselves, not \uXXXX escapes.
    assert "café 🚀 日本語" in raw

    target = FakeBoard()
    assert board_transfer.import_rows(target, path) == [101]
    assert target.creates[0]["title"] == long_title
    assert len(target.creates[0]["body"]) == 50_000


def test_export_rejects_string_dict_and_int_rows_without_touching_file(tmp_path):
    """Bug found: rows() returning "abc" exported ['a','b','c'] and a dict
    exported its keys, silently corrupting the backup. Both now raise
    TypeError before the destination is touched."""
    path = tmp_path / "out.json"
    path.write_text("ORIGINAL", encoding="utf-8")
    for rows in ("abc", "", {"title": "x"}, 42):
        with pytest.raises(TypeError):
            board_transfer.export_rows(FakeBoard(rows=rows), path)
        assert path.read_text(encoding="utf-8") == "ORIGINAL"


def test_export_surrogate_title_preserves_existing_file(tmp_path):
    """Bug found: a lone surrogate title truncated the existing export to
    zero bytes and then raised UnicodeEncodeError, destroying the backup.
    The text is now encoded before the file is opened."""
    path = tmp_path / "out.json"
    path.write_text("ORIGINAL", encoding="utf-8")
    board = FakeBoard(rows=[{"title": "bad \ud800"}])
    with pytest.raises(ValueError):
        board_transfer.export_rows(board, path)
    assert path.read_text(encoding="utf-8") == "ORIGINAL"

    missing = tmp_path / "missing.json"
    with pytest.raises(ValueError):
        board_transfer.export_rows(board, missing)
    assert not missing.exists()


def test_export_bad_paths(tmp_path, monkeypatch):
    """Wrong-type paths raise TypeError; a directory destination or a
    regular file as a parent component raises OSError; nothing is
    half-written in any of these cases."""
    monkeypatch.chdir(tmp_path)
    board = FakeBoard(rows=[{"title": "a"}])
    for bad_path in (None, 123, b"rows.json"):
        with pytest.raises(TypeError):
            board_transfer.export_rows(board, bad_path)
    with pytest.raises(OSError):
        board_transfer.export_rows(board, "")
    with pytest.raises(OSError):
        board_transfer.export_rows(board, tmp_path)  # a directory

    blocker = tmp_path / "blocker"
    blocker.write_text("not a dir", encoding="utf-8")
    with pytest.raises(OSError):
        board_transfer.export_rows(board, blocker / "sub" / "out.json")
    assert blocker.read_text(encoding="utf-8") == "not a dir"


def test_windows_style_paths(tmp_path, monkeypatch):
    """Windows-style separators do not crash export or import.

    On POSIX a backslash is an ordinary filename character, so the same
    string names one literal file in the cwd; on Windows the same string
    names a nested file. Either way the string round-trips. Forward
    slashes create real parent folders on both."""
    monkeypatch.chdir(tmp_path)
    board = FakeBoard(rows=[{"title": "win"}])

    win = r"backups\board.json"
    parent = Path(win).parent
    if str(parent) not in ("", "."):
        parent.mkdir(parents=True, exist_ok=True)
    assert board_transfer.export_rows(board, win) == 1
    assert Path(win).is_file()
    target = FakeBoard()
    assert board_transfer.import_rows(target, win) == [101]
    assert target.creates[0]["title"] == "win"

    nested = tmp_path / "fwd" / "deep" / "board.json"
    assert board_transfer.export_rows(board, str(nested)) == 1
    assert json.loads(nested.read_text(encoding="utf-8"))[0]["title"] == "win"


def test_import_missing_empty_malformed_and_non_utf8_creates_nothing(tmp_path):
    """Missing, empty, malformed, and non-UTF-8 files raise before any
    row is created; wrong-type paths raise TypeError."""
    board = FakeBoard()
    with pytest.raises(FileNotFoundError):
        board_transfer.import_rows(board, tmp_path / "nope.json")
    with pytest.raises(OSError):
        board_transfer.import_rows(board, tmp_path)  # a directory
    for bad in (None, 123, b"rows.json"):
        with pytest.raises(TypeError):
            board_transfer.import_rows(board, bad)

    cases = [
        ("empty.json", ""),
        ("junk.json", "{not json"),
        ("truncated.json", '[{"title": "x"},'),
        ("utf8.json", b"\xff\xfe[]"),
    ]
    for name, content in cases:
        path = _write(tmp_path, content, name)
        with pytest.raises(ValueError):
            board_transfer.import_rows(board, path)
    assert board.creates == []
    assert board.notes == []


def test_import_bom_and_crlf_file(tmp_path):
    """Bug found: a UTF-8 BOM (common in Windows-editor files) made
    json.loads fail with "Unexpected UTF-8 BOM". utf-8-sig decoding
    accepts BOM files and plain UTF-8 files alike; CRLF is fine too."""
    payload = (
        b"\xef\xbb\xbf"
        + json.dumps([{"title": "café", "notes": ["n"]}], ensure_ascii=False).encode(
            "utf-8"
        )
        + b"\r\n"
    )
    path = _write(tmp_path, payload, "bom.json")
    board = FakeBoard()
    assert board_transfer.import_rows(board, path) == [101]
    assert board.creates[0]["title"] == "café"
    assert board.notes == [(101, "n")]


def test_import_top_level_and_row_wrong_types_create_nothing(tmp_path):
    """Non-list top levels and non-object / title-less rows are ValueError
    up front, so a bad later row creates nothing at all."""
    bad_documents = [
        {"title": "not a list"},
        "just a string",
        42,
        None,
        True,
        [42],
        ["row as string"],
        [None],
        [["nested", "list"]],
        [{}],
        [{"body": "no title"}],
        [{"title": None}],
        [{"title": 123}],
        [{"title": ["x"]}],
        [{"title": {"t": "x"}}],
        [{"title": True}],
        [{"title": " \t\r\n "}],
        [{"title": "fine"}, {"title": ""}],
    ]
    for index, document in enumerate(bad_documents):
        path = _write(tmp_path, document, "bad%d.json" % index)
        board = FakeBoard()
        with pytest.raises(ValueError):
            board_transfer.import_rows(board, path)
        assert board.creates == [], document


def test_import_surrogate_text_rejected_before_any_creation(tmp_path):
    """Bug found: lone-surrogate text (``\\ud800`` escapes) was passed to
    board.create, where real backends fail mid-import with
    UnicodeEncodeError after earlier rows were already created. It is now
    a ValueError during up-front validation, so nothing is created."""
    path = _write(
        tmp_path,
        r'[{"title": "ok"}, {"title": "bad \ud800", "body": "b"}]',
        "surr1.json",
    )
    board = FakeBoard()
    with pytest.raises(ValueError):
        board_transfer.import_rows(board, path)
    assert board.creates == []

    path = _write(
        tmp_path,
        r'[{"title": "ok", "notes": ["bad \ud800"]}]',
        "surr2.json",
    )
    with pytest.raises(ValueError):
        board_transfer.import_rows(board, path)
    assert board.creates == []


def test_import_nested_task_wrapper_and_blank_outer_title(tmp_path):
    """Bug found: ``{"title": "", "task": {"title": "real"}}`` was rejected
    even though the nested task held a usable title. A usable nested title
    is now used when the outer one is missing/blank/non-string; a usable
    outer title still wins over the nested copy (the wrapped-create shape)."""
    document = [
        {"task": {"title": "nested only", "notes": ["n1"]}},
        {"title": "", "task": {"title": "real", "body": "from nested"}},
        {"title": 123, "task": {"title": "second"}},
        {"title": "outer", "task": {"title": "inner", "body": "inner body"}},
    ]
    path = _write(tmp_path, document, "nested.json")
    board = FakeBoard()
    assert board_transfer.import_rows(board, path) == [101, 102, 103, 104]
    assert [c["title"] for c in board.creates] == [
        "nested only",
        "real",
        "second",
        "outer",
    ]
    assert board.creates[1]["body"] == "from nested"
    assert "body" not in board.creates[3]
    assert board.notes == [(101, "n1")]


def test_import_labels_normalization(tmp_path):
    """Bug found: a single string/dict label passed through unchanged (the
    GitHub backend's ``list(labels)`` would split a string into characters
    or take a dict's keys), and an empty-string label was kept while an
    empty dict name was dropped. Labels are now always a flat list."""
    document = [
        {"title": "a", "labels": "bug"},
        {"title": "b", "labels": {"name": "bug"}},
        {
            "title": "c",
            "labels": ["", "ok", None, {"name": ""}, {"name": "named"}, {"x": 1}],
        },
        {"title": "d", "labels": ""},
        {"title": "e"},
    ]
    path = _write(tmp_path, document, "labels.json")
    board = FakeBoard()
    board_transfer.import_rows(board, path)
    assert board.creates[0]["labels"] == ["bug"]
    assert board.creates[1]["labels"] == ["bug"]
    assert board.creates[2]["labels"] == ["ok", "named"]
    assert board.creates[3]["labels"] == []
    assert "labels" not in board.creates[4]


def test_import_created_id_empty_or_bool_rejected_and_zero_kept(tmp_path):
    """Bug found: create() returning ""/True/False was accepted as the new
    row id and notes were replayed to that bogus id. Such results now raise
    RuntimeError before any note is sent, while the boundary id 0 and the
    wrapped shapes (task/issue) still work."""
    path = _write(tmp_path, [{"title": "x", "notes": ["n"]}], "one.json")
    for created in (0, {"number": 0}, "row-1", {"id": "", "task": {"id": 7}},
                    {"issue": {"number": 8}}):
        board = FakeBoard(create_results=[created])
        expected = created if isinstance(created, (str, int)) else None
        if isinstance(created, dict):
            expected = created.get("id") or created.get("number")
            if "task" in created:
                expected = created["task"]["id"]
            if "issue" in created:
                expected = created["issue"]["number"]
        assert board_transfer.import_rows(board, path) == [expected]
        assert board.notes == [(expected, "n")]

    for created in ("", True, False, None, {}, [], {"id": ""}, {"id": False},
                    {"id": None}, {"task": {}}, {"task": "nope"}):
        board = FakeBoard(create_results=[created])
        with pytest.raises(RuntimeError):
            board_transfer.import_rows(board, path)
        assert board.notes == [], created


def test_import_notes_shapes(tmp_path):
    """Note texts arrive as strings, single dicts, lists of dicts under
    several keys, and scalars (stringified); empty entries are dropped
    while whitespace-only notes are kept verbatim."""
    document = [
        {"title": "a", "notes": "single"},
        {"title": "b", "notes": {"text": "dictnote"}},
        {
            "title": "c",
            "notes": [
                {"text": "a"},
                {"note": "b"},
                {"body": "c"},
                {"message": "d"},
                {"content": "e"},
                {"comment": "f"},
                "g",
                123,
                {"text": 0},
                None,
                "",
                {},
                {"text": ""},
                "  ",
            ],
            "note": "singular",
            "comments": [{"text": "commentnote"}],
        },
    ]
    path = _write(tmp_path, document, "notes.json")
    board = FakeBoard()
    board_transfer.import_rows(board, path)
    assert board.notes == [
        (101, "single"),
        (102, "dictnote"),
        (103, "a"),
        (103, "b"),
        (103, "c"),
        (103, "d"),
        (103, "e"),
        (103, "f"),
        (103, "g"),
        (103, "123"),
        (103, "0"),
        (103, "  "),
        (103, "singular"),
        (103, "commentnote"),
    ]


def test_import_payload_strips_source_keys_and_passes_extras(tmp_path):
    """Source id/locator keys and note keys never reach create(); the
    title's surrounding whitespace and unknown extra keys pass through."""
    document = [
        {
            "id": 9,
            "number": 9,
            "url": "https://example.invalid/9",
            "html_url": "https://example.invalid/9",
            "state": "closed",
            "title": "  spaced  ",
            "body": "b",
            "status": "open",
            "score": 0,
            "custom field": "kept",
            "notes": ["n"],
        }
    ]
    path = _write(tmp_path, document, "payload.json")
    board = FakeBoard()
    assert board_transfer.import_rows(board, path) == [101]
    assert board.creates == [
        {
            "title": "  spaced  ",
            "body": "b",
            "status": "open",
            "score": 0,
            "custom field": "kept",
        }
    ]
    assert board.notes == [(101, "n")]


def test_import_boundary_counts_and_duplicate_titles(tmp_path):
    """One-character titles, many rows (in order), duplicate titles, and an
    empty list with a board that lacks create() all behave sanely."""
    document = [{"title": "x"}] + [
        {"title": "row %d" % i} for i in range(200)
    ] + [{"title": "x"}]
    path = _write(tmp_path, document, "many.json")
    board = FakeBoard()
    ids = board_transfer.import_rows(board, path)
    assert ids == list(range(101, 101 + 202))
    assert board.creates[0]["title"] == "x"
    assert board.creates[-1]["title"] == "x"

    empty = _write(tmp_path, [], "empty.json")
    assert board_transfer.import_rows(object(), empty) == []


def test_board_without_create_or_rows(tmp_path):
    """A board object missing the needed call raises AttributeError for
    non-empty work, and export touches no file in that case."""
    path = _write(tmp_path, [{"title": "x"}], "one.json")
    with pytest.raises(AttributeError):
        board_transfer.import_rows(object(), path)
    with pytest.raises(AttributeError):
        board_transfer.import_rows(None, path)

    out = tmp_path / "out.json"
    with pytest.raises(AttributeError):
        board_transfer.export_rows(None, out)
    assert not out.exists()


def test_injected_board_failures_propagate(tmp_path):
    """A fake board failing like a dead network (ConnectionError) surfaces
    unchanged: export writes nothing, import keeps earlier rows created
    and does not attempt later rows or further notes."""
    out = tmp_path / "out.json"
    board = FakeBoard(rows_exc=ConnectionError("fake network down"))
    with pytest.raises(ConnectionError):
        board_transfer.export_rows(board, out)
    assert not out.exists()

    path = _write(
        tmp_path,
        [
            {"title": "one", "notes": ["n1"]},
            {"title": "two", "notes": ["n2"]},
            {"title": "three"},
        ],
        "three.json",
    )
    board = FakeBoard(fail_create_on=2)
    with pytest.raises(ConnectionError):
        board_transfer.import_rows(board, path)
    assert [c["title"] for c in board.creates] == ["one"]
    assert board.notes == [(101, "n1")]

    board = FakeBoard(fail_note_on=1)
    with pytest.raises(ConnectionError):
        board_transfer.import_rows(board, path)
    assert [c["title"] for c in board.creates] == ["one"]
    assert board.notes == []


def test_injected_io_failures_propagate(tmp_path, monkeypatch):
    """Injected disk failures (patched Path reads/writes) propagate as
    OSError: import creates nothing, and a failed export write leaves a
    pre-existing destination untouched."""
    path = _write(tmp_path, [{"title": "x"}], "one.json")
    board = FakeBoard()

    def failing_read(self, *args, **kwargs):
        raise OSError("fake disk gone")

    monkeypatch.setattr(Path, "read_text", failing_read)
    with pytest.raises(OSError):
        board_transfer.import_rows(board, path)
    assert board.creates == []
    monkeypatch.undo()

    out = tmp_path / "out.json"
    out.write_text("ORIGINAL", encoding="utf-8")

    def failing_write(self, *args, **kwargs):
        raise OSError("fake disk full")

    monkeypatch.setattr(Path, "write_text", failing_write)
    with pytest.raises(OSError):
        board_transfer.export_rows(FakeBoard(rows=[{"title": "a"}]), out)
    monkeypatch.undo()
    assert out.read_text(encoding="utf-8") == "ORIGINAL"
