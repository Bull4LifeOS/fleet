"""Edge cases for superleader.fleet_waiting: empty/missing/wrong-typed input,
unicode and very long strings, Windows-style paths, injected collaborator
failures, and boundary values.

Tests whose docstring says "Bug found" pin behaviour that raised (or produced
nonsense) before the fix in superleader/fleet_waiting.py; the rest pin
behaviour that already held, so a future refactor cannot silently lose it.
"""

import math

from superleader import fleet_waiting, ready_note, status

NOW = 100000.0


def _row(rid="r1", title=None, notes=None, **extra):
    row = {"id": rid}
    if title is not None:
        row["title"] = title
    if notes is not None:
        row["notes"] = notes
    row.update(extra)
    return row


def _ready(branch, sha, minutes_ago):
    return {"note": "READY %s %s" % (branch, sha), "at": NOW - minutes_ago * 60}


def _good(rid="r1", minutes_ago=90, **kw):
    return _row(rid, notes=[_ready("feat/a", "aaaaaaa1111", minutes_ago)], **kw)


class _EvilStr:
    """str() raises: a damaged value must degrade to a placeholder/None."""

    def __str__(self):
        raise RuntimeError("boom from __str__")


class _EvilFloat:
    """float() raises a non-TypeError: must fall back, never propagate."""

    def __float__(self):
        raise RuntimeError("boom from __float__")


class _EvilBool:
    def __bool__(self):
        raise RuntimeError("boom from __bool__")


def test_empty_and_missing_input():
    """Empty boards, missing notes and None yield no waits and no lines."""
    assert fleet_waiting.waiting(None, NOW) == []
    assert fleet_waiting.waiting([], NOW) == []
    assert fleet_waiting.waiting([{"id": "x"}], NOW) == []  # no notes at all
    assert fleet_waiting.waiting([_row(notes=[])], NOW) == []
    assert fleet_waiting.waiting([_row(notes=None)], NOW) == []
    # Notes under the wrong shape are ignored, not crashed on.
    assert fleet_waiting.waiting([_row(notes="READY feat/a aaaaaaa1111")], NOW) == []
    assert fleet_waiting.waiting([_row(events=[None, 42, {}, {"data": None}])], NOW) == []
    assert fleet_waiting.text([]) == ""
    assert fleet_waiting.text(None) == ""


def test_wrong_type_rows_never_crash():
    """Non-iterables, text and mappings as ``rows`` yield []; junk rows are skipped."""
    for rows in (42, 3.5, True, "rows", b"rows", {"r1": _good()}, object()):
        assert fleet_waiting.waiting(rows, NOW) == []
    mixed = [None, 42, "not-a-row", [], {}, _good(), object()]
    assert [w["id"] for w in fleet_waiting.waiting(mixed, NOW)] == ["r1"]


def test_wrong_type_now_and_min_minutes_fall_back():
    """Bad ``now`` yields no waits; bad ``min_minutes`` falls back to the 30 default."""
    rows = [_good("old", 90), _good("fresh", 10)]
    for now in (None, "soon", [], {}, object(), True):
        assert fleet_waiting.waiting(rows, now) == []
    for bad in (None, True, False, "soon", [], {}, math.nan, math.inf,
                "1e400", 10 ** 400):
        waits = fleet_waiting.waiting(rows, NOW, min_minutes=bad)
        assert [w["id"] for w in waits] == ["old"]


def test_rows_iterable_failure_midway_keeps_seen_rows():
    """Bug found: a rows iterable raising RuntimeError part-way (a board read
    dying mid-stream) propagated out of ``waiting``. Rows already read are
    kept, matching the one-damaged-row-must-not-hide-the-rest rule."""

    def rows():
        yield _good()
        raise RuntimeError("board read failed midway")

    waits = fleet_waiting.waiting(rows(), NOW)  # must not raise
    assert [w["id"] for w in waits] == ["r1"]


def test_min_minutes_with_exploding_float_falls_back_to_default():
    """Bug found: ``float()`` raising RuntimeError (only Type/Value/Overflow
    were caught) escaped ``_min_minutes``. Any conversion failure defaults."""
    rows = [_good("old", 90), _good("fresh", 10)]
    waits = fleet_waiting.waiting(rows, NOW, min_minutes=_EvilFloat())
    assert [w["id"] for w in waits] == ["old"]


def test_title_with_exploding_str_falls_back():
    """Bug found: a title/summary whose str() raises escaped ``waiting``
    (entry building sat outside the per-row guard). It now falls through to
    the next title key, or None, and the wait is still reported."""
    row = _row(title=_EvilStr(), summary="Summary title",
               notes=[_ready("feat/a", "aaaaaaa1111", 90)])
    waits = fleet_waiting.waiting([row], NOW)  # must not raise
    assert waits[0]["title"] == "Summary title"

    row = _row(title=_EvilStr(), notes=[_ready("feat/a", "aaaaaaa1111", 90)])
    waits = fleet_waiting.waiting([row], NOW)
    assert waits[0]["title"] is None
    assert waits[0]["id"] == "r1"


def test_row_id_failure_falls_back():
    """Bug found: ``status._row_id`` raising escaped ``waiting`` because the
    id was resolved outside the per-row guard. The fallback id keys are now
    tried, and the wait survives with id None when none are usable."""
    original = status._row_id

    def boom(row):
        raise RuntimeError("injected _row_id failure")

    status._row_id = boom
    try:
        with_key = {"task_id": "t-9", "title": "T",
                    "notes": [_ready("feat/a", "aaaaaaa1111", 90)]}
        without_key = _good("r2")
        waits = fleet_waiting.waiting([with_key, without_key], NOW)
    finally:
        status._row_id = original
    by_title = {w["title"]: w for w in waits}
    assert by_title["T"]["id"] == "t-9"
    assert by_title[None]["id"] is None


def test_injected_collaborator_failures_are_contained():
    """Injected failures (faked; this module does no I/O of its own): a
    collaborator raising for one row skips only that row, and raising for
    every row yields [] rather than crashing the lead's report."""
    original_notes = status._row_notes
    original_parse = ready_note.parse

    def flaky_notes(row):
        if isinstance(row, dict) and row.get("id") == "bad":
            raise RuntimeError("injected _row_notes failure")
        return original_notes(row)

    status._row_notes = flaky_notes
    try:
        waits = fleet_waiting.waiting([_good("bad"), _good("good")], NOW)
    finally:
        status._row_notes = original_notes
    assert [w["id"] for w in waits] == ["good"]

    def boom(note):
        raise RuntimeError("injected parse failure")

    ready_note.parse = boom
    try:
        assert fleet_waiting.waiting([_good()], NOW) == []
    finally:
        ready_note.parse = original_parse


def test_unicode_titles_branches_and_notes():
    """Unicode (accented, combining, emoji, RTL) survives the round trip and
    rendering, in the title, the READY branch and the rendered line."""
    title = "café é 🚀 réforme"
    branch = "feat/café-🚀"
    rows = [_row(title=title, notes=[_ready(branch, "aaaaaaa1111", 90)])]
    waits = fleet_waiting.waiting(rows, NOW)
    assert waits[0]["title"] == title
    assert waits[0]["branch"] == branch
    out = fleet_waiting.text(waits)
    assert out.count("\n") == 0
    assert title in out
    assert branch in out


def test_very_long_strings_do_not_crash_or_truncate():
    """A 100k-character title (and long branch) is preserved whole and still
    renders as a single line; length alone must not break or cut it."""
    title = "x" * 100000
    branch = "feat/" + "b" * 5000
    rows = [_row(title=title, notes=[_ready(branch, "aaaaaaa1111", 90)])]
    waits = fleet_waiting.waiting(rows, NOW)
    assert waits[0]["title"] == title
    assert waits[0]["branch"] == branch
    out = fleet_waiting.text(waits)
    assert "\n" not in out
    assert title in out


def test_windows_style_paths_are_preserved():
    """Backslash paths (drive-letter, UNC, branch-shaped) are ordinary text
    here: preserved verbatim and never treated as separators or newlines."""
    title = r"C:\work\board\row file.txt"
    branch = r"feat\windows\branch"
    rows = [_row(title=title, notes=[_ready(branch, "aaaaaaa1111", 90)])]
    waits = fleet_waiting.waiting(rows, NOW)
    assert waits[0]["title"] == title
    assert waits[0]["branch"] == branch
    out = fleet_waiting.text(waits)
    assert "\n" not in out
    assert title in out
    assert branch in out
    unc = _row(title=r"\\server\share\board.db",
               notes=[_ready(r"\\server\share\feat", "bbbbbbb2222", 90)])
    assert fleet_waiting.waiting([unc], NOW)[0]["title"] == r"\\server\share\board.db"


def test_boundary_exactly_at_threshold_is_excluded():
    """The wait must be *strictly* more than min_minutes: exactly at the
    threshold (default 30, or 0) and future-dated notes are excluded, one
    second past the threshold is included, and ties keep input order."""
    at_30 = _row("at-30", notes=[_ready("feat/a", "aaaaaaa1111", 30)])
    past_30 = _row("past-30", notes=[{"note": "READY feat/a aaaaaaa1111",
                                     "at": NOW - 30 * 60 - 1}])
    assert [w["id"] for w in fleet_waiting.waiting([at_30, past_30], NOW)] == ["past-30"]

    age_zero = _row("zero", notes=[_ready("feat/a", "aaaaaaa1111", 0)])
    future = _row("future", notes=[_ready("feat/a", "aaaaaaa1111", -5)])
    assert fleet_waiting.waiting([age_zero, future], NOW, min_minutes=0) == []

    tied = [_good("first", 90), _good("second", 90)]
    assert [w["id"] for w in fleet_waiting.waiting(tied, NOW)] == ["first", "second"]


def test_negative_min_minutes_falls_back_to_default():
    """Bug found: a negative threshold admitted future-dated notes as
    'waiting' (age -5 > -100). A negative wait is meaningless, so like other
    bad thresholds it now falls back to the 30-minute default."""
    future = _row("future", notes=[_ready("feat/a", "aaaaaaa1111", -5)])
    rows = [future, _good("fresh", 10), _good("old", 90)]
    waits = fleet_waiting.waiting(rows, NOW, min_minutes=-100)
    assert [w["id"] for w in waits] == ["old"]


def test_bad_note_times_are_skipped():
    """Missing/unusable note times (including bool, inf, nan and absurdly
    large ints) skip the row instead of raising or inventing an age; a
    numeric-string time is still accepted, as before."""
    bad_times = [None, "soon", True, [], {}, math.inf, math.nan, 10 ** 400]
    rows = [_row("bad-%d" % i, notes=[{"note": "READY feat/a aaaaaaa1111", "at": t}])
            for i, t in enumerate(bad_times)]
    rows.append(_row("no-time", notes=[{"note": "READY feat/a aaaaaaa1111"}]))
    rows.append(_row("string-time", notes=[{"note": "READY feat/a aaaaaaa1111",
                                            "at": str(NOW - 90 * 60)}]))
    waits = fleet_waiting.waiting(rows, NOW)  # must not raise
    assert [w["id"] for w in waits] == ["string-time"]


def test_text_wrong_types_render_empty():
    """Bug found: text() of a string/bytes rendered one line per character,
    of a dict one line per key, and of an object with exploding __bool__
    raised. Wrong-typed input now renders as empty, like None."""
    for waits in (42, 3.5, True, "r1", b"r1", {"id": "r1", "age_minutes": 90},
                  object(), _EvilBool()):
        assert fleet_waiting.text(waits) == ""


def test_text_iterable_failure_midway_keeps_seen_lines():
    """Bug found: a waits iterable raising RuntimeError part-way propagated
    out of ``text``. Lines already read are kept instead of losing all."""

    def waits():
        yield {"id": "r1", "title": "Title", "branch": "feat/a",
               "sha": "aaaaaaa1111", "age_minutes": 90}
        raise RuntimeError("render source failed midway")

    out = fleet_waiting.text(waits())  # must not raise
    assert "r1" in out
    assert "Title" in out


def test_text_fields_with_exploding_str_render_placeholder():
    """Bug found: any field (id, title, branch, sha, or a non-dict entry)
    whose str() raises escaped ``text``. Such a field now renders as '-' and
    the rest of the line still shows."""
    entry = {"id": _EvilStr(), "title": _EvilStr(), "branch": _EvilStr(),
             "sha": "aaaaaaa1111", "age_minutes": 90}
    out = fleet_waiting.text([entry, _EvilStr()])  # must not raise
    lines = out.splitlines()
    assert len(lines) == 2
    assert "sha=aaaaaaa1111" in lines[0]
    assert "waiting 90m" in lines[0]
    assert lines[1] == "-"
    # Mixed junk entries render, good entries unaffected.
    mixed = fleet_waiting.text([None, 123,
                                {"id": "r9", "branch": "feat/z", "age_minutes": 5}])
    assert mixed.splitlines()[0] == "-"
    assert "r9" in mixed.splitlines()[-1]


def test_text_age_bad_values_render_question_mark():
    """Bug found: nan/inf ages rendered literally ('waiting nanm') and an
    age whose float() raises RuntimeError escaped ``_age_text``. Non-finite,
    bool and unconvertible ages now render '?'; numeric strings still work."""
    def line_for(age):
        return fleet_waiting.text([{"id": "r", "age_minutes": age}])

    for bad in (math.nan, math.inf, -math.inf, 10 ** 400, True, _EvilFloat(), "soon"):
        assert "waiting ?m" in line_for(bad)
    assert "waiting 90m" in line_for("90")
    assert "waiting 0m" in line_for(0)
    # None falls through the alias keys, as before.
    assert "waiting 42m" in fleet_waiting.text([{"id": "r", "minutes": 42}])
