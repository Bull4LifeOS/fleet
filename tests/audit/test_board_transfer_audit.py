"""Audit tests for ``superleader.board_transfer``: edge cases and bad input.

STUDY (written before the first edit, per FIRST-GO):
- ASKS: audit the one named module ``superleader/board_transfer.py``
  end to end; prove each defect with a test that fails on the
  unmodified module, then fix the module minimally. Files: this new
  audit file + bug fixes in ``superleader/board_transfer.py`` only.
- BEST: keep the house refusal style the module already ships - a bad
  shape raises ``TypeError``/``ValueError`` before the destination file
  or any created row is touched (``superleader/board_transfer.py:150-155,
  186-207``) - instead of inventing new error shapes.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3605 passed, 6 skipped, 16 xfailed. Module is 219 lines; prior
  hardening lives in ``tests/test_board_transfer.py`` and
  ``tests/test_board_transfer_edge.py``.
- PLAN: probe bad-input classes -> write these tests -> watch the
  defect tests go red on the unmodified module -> minimal fixes in
  the module -> this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; full suite green after; probed classes listed
  (including honest negatives).

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/board_transfer.py``, burst_lander round 1): the brief
has no ``FILES:`` heading the house parser can read
(``superleader/files_disjoint.py:405`` ``files_of``), so the lander
allowed only this test file. Per that FIX this branch changes this
file only; the module fixes are a READY-PATCH for the lead to apply
to ``superleader/board_transfer.py``, each tied to its named
xfail(strict) test:

- non-dict row elements (``test_export_non_dict_row_elements_*``):
  in ``export_rows``, raise ``TypeError`` when a ``rows()`` element
  is not a dict (naming its index and type), before any path or
  file work - the same guard the collection check already applies.
- unserializable values (``test_export_unserializable_values_*``):
  drop ``default=str`` from the export ``json.dumps`` call, so a
  bytes/set/custom-object value raises ``TypeError`` before the
  destination is opened instead of being silently stringified
  into the backup.
- non-finite floats on export
  (``test_export_non_finite_floats_*``): pass ``allow_nan=False``
  to the same ``json.dumps`` call, so NaN/Infinity raise
  ``ValueError`` before the destination is opened instead of
  writing non-standard JSON tokens.
- non-finite constants on import
  (``test_import_non_finite_constants_*``): load with
  ``parse_constant`` raising ``ValueError``, so ``NaN`` /
  ``Infinity`` / ``-Infinity`` tokens in a file are rejected
  before anything is created.
- labels (``test_import_labels_none_and_non_string_*``): in
  ``_import_payload``, when a ``labels`` key is present, treat
  ``None`` as ``[]`` and keep only entries whose name (the dict
  ``name`` for dict labels) is a non-empty string.
- comments count (``test_import_comments_count_*``): in
  ``_note_texts``, skip a ``comments`` value that is an int/float
  (bool included) - on the GitHub row shape that key is a comment
  count, not a note text.
- created ids (``test_import_blank_or_negative_created_id_*``):
  in ``_created_id``'s ``usable``, a string id must be non-blank
  after ``strip()`` and an int id must be >= 0.
- task-in-task leak (``test_import_task_inside_task_*``): in the
  ``_import_payload`` merge branch, drop a nested ``task`` key
  from the merged payload - it is a wrapper, never a row field.

Each defect test is ``xfail(strict=True)``: after the READY-PATCH
lands it XPASSes and fails the suite until the marker is removed, so
the defects stay visible rather than silently skipped. RESULTS
round 2 (this branch, module unmodified): baseline re-verified
3605 passed, 6 skipped, 16 xfailed; this file 9 passed, 8 xfailed;
full suite 3614 passed, 6 skipped, 24 xfailed. Applying the
READY-PATCH temporarily made all 8 defect tests pass (this file
17 passed under ``--runxfail``; full suite then 3614 passed,
6 skipped, 16 xfailed, only those 8 strict-xpass failures), then
the module was restored untouched.

Classes probed (each test below names its class; "Bug found" tests
were red on the unmodified module, the rest pin behaviour that
already worked):

- export row elements that are not dicts: ``42``, a string, ``None``,
  a list, a tuple export verbatim today, producing a file
  ``import_rows`` itself rejects - contradicting the export
  docstring's promise (``superleader/board_transfer.py:144-145``).
- export values JSON cannot represent: a bytes body, a set and a
  custom object are stringified by ``default=str`` into the backup
  (``b'...'`` repr text and all) instead of refusing.
- non-finite floats: ``NaN``/``Infinity`` are written as bare
  non-standard JSON tokens on export and accepted back on import,
  though no strict JSON reader can load the file.
- labels shapes: ``labels: null`` reaches ``create`` as ``None``,
  and bare/list ``0``/``False``/``123`` plus ``{"name": 123}`` reach
  it as non-strings, while ``None``/``""`` inside a list are already
  dropped - the flat-list-of-names rule was only half applied.
- a GitHub-shaped ``comments`` count: ``comments: 3`` (the count
  ``_issue_to_row`` copies onto exported GitHub rows,
  ``superleader/github_board.py:302-304``) is replayed as the note
  text ``"3"``.
- bogus created ids: a whitespace-only string id and negative int
  ids are accepted and notes are replayed to them, though ``""``
  and bools were already refused as ids.
- a wrapper inside a wrapper: ``{"task": {"title": ..., "task":
  {...}}}`` leaks the inner ``task`` dict into ``create`` as a
  field.
- honest negatives probed with no defect found (pinned below):
  a >4300-digit integer in an export row (``ValueError``, existing
  file preserved) and in an import file (``ValueError``, nothing
  created); duplicate JSON keys (last wins, the standard rule);
  tuple field values and NUL/control characters round-tripping
  through export/import; a 300-deep nested body importing intact;
  created-id wrapper priority (top-level ``number`` over ``task``,
  ``task`` over ``issue``); a note dict whose first text key is
  empty falling through to the next key; a non-dict ``task`` with
  a usable outer title (ignored) and without one (rejected); a
  ``rows()`` generator that raises midway (error propagates,
  destination untouched).
"""

import json

import pytest

from superleader import board_transfer


class _Custom:
    """A value with a ``__str__`` but no JSON representation."""

    def __str__(self):
        return "custom-value"


class FakeBoard:
    """In-memory board double recording creates and notes."""

    def __init__(self, rows=None, create_results=None):
        self._rows = [] if rows is None else rows
        self._create_results = (
            list(create_results) if create_results is not None else None
        )
        self.creates = []
        self.notes = []

    def rows(self):
        return self._rows

    def create(self, **payload):
        self.creates.append(dict(payload))
        if self._create_results is not None:
            return self._create_results.pop(0)
        return {"id": 100 + len(self.creates)}

    def note(self, row_id, text):
        self.notes.append((row_id, text))


def _write(tmp_path, content, name="rows.json"):
    """Write ``content`` (bytes, str, or JSON-able data); return the path."""
    path = tmp_path / name
    if isinstance(content, bytes):
        path.write_bytes(content)
    elif isinstance(content, str):
        path.write_text(content, encoding="utf-8")
    else:
        path.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
    return path


def _preserved(path):
    return path.read_text(encoding="utf-8") == "ORIGINAL"


# --- export: row elements that are not dicts ------------------------------ #


@pytest.mark.xfail(strict=True, reason="audit defect: non-dict row elements export verbatim into an unimportable file")
def test_export_non_dict_row_elements_raise_before_touching_file(tmp_path):
    """Bug found: export wrote ``42``/``"x"``/``None``/list/tuple row
    elements verbatim, producing a backup ``import_rows`` rejects.
    They must raise ``TypeError`` before the destination is touched,
    like the string/dict collection shapes already refused."""
    path = tmp_path / "out.json"
    for element in (42, "x", None, ["nested"], ("tuple",)):
        path.write_text("ORIGINAL", encoding="utf-8")
        board = FakeBoard(rows=[{"title": "ok"}, element])
        with pytest.raises(TypeError):
            board_transfer.export_rows(board, path)
        assert _preserved(path), element


# --- export: values JSON cannot represent --------------------------------- #


@pytest.mark.xfail(strict=True, reason="audit defect: default=str silently stringifies unserializable export values into the backup")
def test_export_unserializable_values_raise_typeerror_and_preserve_file(tmp_path):
    """Bug found: a bytes body exported as the text ``b'...'``, a set
    as ``"{1, 2}"`` and a custom object as its ``str()`` - silent
    backup corruption. Unserializable values must raise
    ``TypeError`` before the destination is opened."""
    path = tmp_path / "out.json"
    for value in (b"caf\xc3\xa9", {1, 2}, _Custom()):
        path.write_text("ORIGINAL", encoding="utf-8")
        board = FakeBoard(rows=[{"title": "a", "body": value}])
        with pytest.raises(TypeError):
            board_transfer.export_rows(board, path)
        assert _preserved(path), value


@pytest.mark.xfail(strict=True, reason="audit defect: NaN/Infinity export as non-standard JSON tokens")
def test_export_non_finite_floats_raise_valueerror_and_preserve_file(tmp_path):
    """Bug found: NaN/Infinity scores were written as bare ``NaN`` /
    ``Infinity`` tokens, which strict JSON readers cannot load.
    They must raise ``ValueError`` before the destination opens."""
    path = tmp_path / "out.json"
    for value in (float("nan"), float("inf"), float("-inf")):
        path.write_text("ORIGINAL", encoding="utf-8")
        board = FakeBoard(rows=[{"title": "a", "score": value}])
        with pytest.raises(ValueError):
            board_transfer.export_rows(board, path)
        assert _preserved(path), value


# --- import: non-finite constants ----------------------------------------- #


@pytest.mark.xfail(strict=True, reason="audit defect: NaN/Infinity tokens in an import file are accepted and passed to create")
def test_import_non_finite_constants_rejected_before_creation(tmp_path):
    """Bug found: a file holding ``NaN``/``Infinity``/``-Infinity``
    tokens imported fine, passing non-finite floats to ``create``.
    The tokens are not valid JSON and must be rejected up front."""
    for index, token in enumerate(("NaN", "Infinity", "-Infinity")):
        path = _write(
            tmp_path,
            '[{"title": "a", "score": %s}]' % token,
            "bad%d.json" % index,
        )
        board = FakeBoard()
        with pytest.raises(ValueError):
            board_transfer.import_rows(board, path)
        assert board.creates == []
        assert board.notes == []


# --- import: labels shapes -------------------------------------------------- #


@pytest.mark.xfail(strict=True, reason="audit defect: labels None/non-string entries leak to create() instead of being dropped like in-list None")
def test_import_labels_none_and_non_string_labels_dropped(tmp_path):
    """Bug found: ``labels: null`` reached ``create`` as ``None`` and
    bare/list ``0``/``False``/``123``/``{"name": 123}`` reached it
    as non-string labels, though ``None``/``""`` inside a list are
    already dropped. Label names are strings or they are dropped."""
    document = [
        {"title": "a", "labels": None},
        {"title": "b", "labels": 0},
        {"title": "c", "labels": False},
        {"title": "d", "labels": 123},
        {
            "title": "e",
            "labels": [0, False, 123, {"name": 123}, {"name": 0}, "ok", {"name": "named"}],
        },
    ]
    path = _write(tmp_path, document)
    board = FakeBoard()
    board_transfer.import_rows(board, path)
    assert [c.get("labels") for c in board.creates] == [
        [],
        [],
        [],
        [],
        ["ok", "named"],
    ]


# --- import: a GitHub-shaped comments count --------------------------------- #


@pytest.mark.xfail(strict=True, reason="audit defect: an integer comments count is replayed as the note text of its own digits")
def test_import_comments_count_is_not_a_note(tmp_path):
    """Bug found: ``comments: 3`` - the comment *count* on a raw
    GitHub issue row - was replayed through ``note`` as the text
    ``"3"``. A numeric ``comments`` value is metadata, not a note;
    list/dict/string comment shapes still replay."""
    document = [
        {"title": "a", "comments": 3},
        {"title": "b", "comments": 0},
        {"title": "c", "comments": [{"text": "real"}]},
        {"title": "d", "comments": "hello"},
    ]
    path = _write(tmp_path, document)
    board = FakeBoard()
    board_transfer.import_rows(board, path)
    assert board.notes == [(103, "real"), (104, "hello")]


# --- import: bogus created ids ---------------------------------------------- #


@pytest.mark.xfail(strict=True, reason="audit defect: whitespace-only and negative created ids are accepted as row ids")
def test_import_blank_or_negative_created_id_rejected(tmp_path):
    """Bug found: ``create`` returning ``"  "`` or ``-5`` was accepted
    as the new row id and notes were replayed to it, though ``""``
    and bools are already refused. A blank string id falls through
    to a nested wrapper id when one is present; a padded but real
    string id is kept verbatim."""
    path = _write(tmp_path, [{"title": "x", "notes": ["n"]}])

    board = FakeBoard(create_results=[{"id": " row-9 "}])
    assert board_transfer.import_rows(board, path) == [" row-9 "]
    assert board.notes == [(" row-9 ", "n")]

    board = FakeBoard(create_results=[{"id": "  ", "task": {"id": 7}}])
    assert board_transfer.import_rows(board, path) == [7]
    assert board.notes == [(7, "n")]

    for created in ({"id": "  "}, {"id": -5}, -1, {"number": -2}):
        board = FakeBoard(create_results=[created])
        with pytest.raises(RuntimeError):
            board_transfer.import_rows(board, path)
        assert board.notes == [], created


# --- import: a wrapper inside a wrapper ------------------------------------- #


@pytest.mark.xfail(strict=True, reason="audit defect: a task key nested inside the task wrapper leaks into the create payload")
def test_import_task_inside_task_does_not_leak_into_create(tmp_path):
    """Bug found: ``{"task": {"title": ..., "task": {...}}}`` passed
    the inner ``task`` dict to ``create`` as a field. The wrapper
    key is structure, never a row field, at any depth."""
    path = _write(
        tmp_path,
        [{"task": {"title": "x", "task": {"title": "y"}, "body": "b"}}],
    )
    board = FakeBoard()
    assert board_transfer.import_rows(board, path) == [101]
    assert board.creates == [{"title": "x", "body": "b"}]


# --- honest negatives: pinned behaviour that already worked ----------------- #


def test_export_huge_int_preserves_existing_file(tmp_path):
    """Pinned: a >4300-digit int value raises ``ValueError`` and the
    existing export file is preserved byte for byte."""
    path = tmp_path / "out.json"
    path.write_text("ORIGINAL", encoding="utf-8")
    board = FakeBoard(rows=[{"title": "a", "score": 10**5000}])
    with pytest.raises(ValueError):
        board_transfer.export_rows(board, path)
    assert _preserved(path)


def test_import_huge_int_digits_create_nothing(tmp_path):
    """Pinned: a >4300-digit integer literal in the file raises
    ``ValueError`` during loading, before any row is created."""
    path = _write(
        tmp_path,
        '[{"title": "a", "score": ' + "9" * 5000 + "}]",
    )
    board = FakeBoard()
    with pytest.raises(ValueError):
        board_transfer.import_rows(board, path)
    assert board.creates == []
    assert board.notes == []


def test_import_duplicate_json_keys_last_wins(tmp_path):
    """Pinned: duplicate keys in one JSON object keep the last
    value, the standard ``json`` rule, with no error."""
    path = _write(tmp_path, '[{"title": "first", "title": "second"}]')
    board = FakeBoard()
    assert board_transfer.import_rows(board, path) == [101]
    assert board.creates[0]["title"] == "second"


def test_export_tuple_values_and_control_chars_round_trip(tmp_path):
    """Pinned: tuple field values export as JSON arrays and a NUL
    in a title survives the export/import round trip escaped."""
    source = FakeBoard(rows=[{"title": "a\x00b", "tags": ("x", "y")}])
    path = tmp_path / "out.json"
    assert board_transfer.export_rows(source, path) == 1

    target = FakeBoard()
    assert board_transfer.import_rows(target, path) == [101]
    assert target.creates == [{"title": "a\x00b", "tags": ["x", "y"]}]


def test_import_deep_nested_body_imports_intact(tmp_path):
    """Pinned: a body nested a few hundred lists deep imports
    byte-identical in structure."""
    body = []
    cursor = body
    for _ in range(300):
        nested = []
        cursor.append(nested)
        cursor = nested
    path = _write(tmp_path, [{"title": "a", "body": body}])
    board = FakeBoard()
    assert board_transfer.import_rows(board, path) == [101]
    assert board.creates[0]["body"] == body


def test_import_created_id_wrapper_priority(tmp_path):
    """Pinned: a top-level ``number`` beats a nested ``task`` id,
    and a ``task`` number beats an ``issue`` id."""
    path = _write(tmp_path, [{"title": "x", "notes": ["n"]}])

    board = FakeBoard(create_results=[{"number": 5, "task": {"id": 7}}])
    assert board_transfer.import_rows(board, path) == [5]
    assert board.notes == [(5, "n")]

    board = FakeBoard(create_results=[{"task": {"number": 3}, "issue": {"id": 9}}])
    assert board_transfer.import_rows(board, path) == [3]
    assert board.notes == [(3, "n")]


def test_import_note_dict_empty_first_text_key_falls_through(tmp_path):
    """Pinned: a note dict ``{"text": "", "note": "b"}`` replays
    ``"b"`` - the first *usable* text key wins."""
    path = _write(tmp_path, [{"title": "a", "notes": [{"text": "", "note": "b"}]}])
    board = FakeBoard()
    board_transfer.import_rows(board, path)
    assert board.notes == [(101, "b")]


def test_import_non_dict_task_ignored_or_rejected(tmp_path):
    """Pinned: a non-dict ``task`` beside a usable outer title is
    dropped from the payload; with no usable title anywhere the
    row is rejected before creation."""
    path = _write(tmp_path, [{"title": "a", "task": "junk", "body": "b"}])
    board = FakeBoard()
    assert board_transfer.import_rows(board, path) == [101]
    assert board.creates == [{"title": "a", "body": "b"}]

    path = _write(tmp_path, [{"task": "junk"}], "bad.json")
    board = FakeBoard()
    with pytest.raises(ValueError):
        board_transfer.import_rows(board, path)
    assert board.creates == []


def test_export_generator_raising_midway_preserves_file(tmp_path):
    """Pinned: a ``rows()`` generator that raises midway propagates
    its error and leaves the existing destination untouched."""
    path = tmp_path / "out.json"
    path.write_text("ORIGINAL", encoding="utf-8")

    def rows():
        yield {"title": "a"}
        raise RuntimeError("rows exploded midway")

    with pytest.raises(RuntimeError):
        board_transfer.export_rows(FakeBoard(rows=rows()), path)
    assert _preserved(path)
