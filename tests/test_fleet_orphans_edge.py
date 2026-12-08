"""Edge-case tests for superleader.fleet_orphans - messy real input.

The module is pure (no I/O, subprocess or network of its own), so the
hardening here is about the shapes a lead's board actually arrives in:
empty and missing reports, wrong types, unicode and very long strings,
Windows-style paths, generators, and collaborators that fail part-way.
Tests that found a bug say so in their docstring; the fix is the smallest
change in ``superleader/fleet_orphans.py`` that makes the test pass.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_data, fleet_orphans

ROSTER = ["agent-a", "agent-b"]


def _ids(findings):
    return [f["id"] for f in findings]


# --- empty, missing and wrong-type input -------------------------------------


def test_empty_and_missing_reports_read_as_no_problems():
    """Empty and missing reports are pins: they already read as []."""
    assert fleet_orphans.orphans(None, ROSTER) == []
    assert fleet_orphans.orphans([], ROSTER) == []
    assert fleet_orphans.orphans({}, ROSTER) == []
    assert fleet_orphans.orphans({"rows": []}, ROSTER) == []
    assert fleet_orphans.orphans({"rows": None}, ROSTER) == []
    assert fleet_orphans.unowned(None) == []
    assert fleet_orphans.unowned("not a report dict") == []


def test_wrong_type_reports_and_roster_do_not_crash():
    """Wrong types degrade to the collect-normalized reading, never a crash."""
    # A bare scalar is one row id to collect, hence one unowned finding.
    assert fleet_orphans.orphans(42, ROSTER) == [
        {"id": 42, "status": None, "owner": None, "reason": "no owner"}
    ]
    assert _ids(fleet_orphans.orphans([None], ROSTER)) == [None]
    assert _ids(fleet_orphans.orphans([42], ROSTER)) == [42]
    # Rows that are not dicts, a non-list "rows", and a non-iterable roster.
    assert fleet_orphans.orphans({"rows": "r1"}, ROSTER) == []
    claimed = [{"id": "r1", "status": "claimed", "assignee": "ghost"}]
    assert _ids(fleet_orphans.orphans(claimed, 42)) == ["r1"]
    assert fleet_orphans._roster(0) == set()
    assert fleet_orphans._roster(True) == set()
    # A dict roster contributes its keys, as iterating it always did.
    assert fleet_orphans._roster({"agent-a": 1}) == {"agent-a"}


# --- blank / non-text fields must not shadow fallback keys --------------------


def test_blank_or_nonstring_status_falls_through_to_state():
    """Found a bug: a blank or non-string status shadowed the state key.

    ``{"status": "", "state": "claimed"}`` and ``{"status": 123, ...}``
    classified as open instead of claimed, hiding the orphan.
    """
    rows = [
        {"id": "r1", "status": "", "state": "claimed", "assignee": "ghost"},
        {"id": "r2", "status": 123, "state": "claimed", "assignee": "ghost"},
        {"id": "r3", "status": True, "state": "claimed", "assignee": "ghost"},
        {"id": "r4", "status": "  ", "state": "claimed", "assignee": "ghost"},
    ]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert _ids(found) == ["r1", "r2", "r3", "r4"]
    assert {f["status"] for f in found} == {"claimed"}
    assert fleet_orphans._status_text({"status": " ", "state": "claimed"}) == "claimed"
    assert fleet_orphans._status_text({"status": 123}) is None


def test_blank_owner_falls_through_to_next_owner_key():
    """Found a bug: a blank assignee shadowed a real owner under another key."""
    rows = [
        {"id": "r1", "status": "open", "assignee": "", "owner": "agent-a"},
        {"id": "r2", "status": "claimed", "assignee": "  ", "owner": "agent-a"},
    ]
    assert fleet_orphans.orphans(rows, ROSTER) == []
    assert fleet_orphans.unowned(rows) == []
    assert fleet_orphans._owner_text({"assignee": "", "owner": "agent-a"}) == "agent-a"
    assert fleet_orphans._owner_text({"assignee": ""}) is None


def test_blank_id_falls_through_but_zero_id_is_kept():
    """Found a bug: a blank id shadowed the slug; boundary id 0 must survive."""
    rows = [
        {"id": "", "slug": "r9", "status": "open"},
        {"id": "  ", "slug": "r8", "status": "open"},
        {"id": 0, "status": "open"},
    ]
    assert _ids(fleet_orphans.orphans(rows, ROSTER)) == [0, "r8", "r9"]
    assert fleet_orphans._row_id_value({"id": "", "slug": "r9"}) == "r9"
    assert fleet_orphans._row_id_value({"id": 0}) == 0


# --- status spellings, bytes, containers --------------------------------------


def test_status_separator_runs_collapse_to_one_underscore():
    """Found a bug: "in  progress" / tab / "In - Progress" were not claimed."""
    rows = [
        {"id": "r1", "status": "in  progress", "assignee": "ghost"},
        {"id": "r2", "status": "in\tprogress", "assignee": "ghost"},
        {"id": "r3", "status": "In - Progress", "assignee": "ghost"},
        {"id": "r4", "status": "in\n-progress", "assignee": "ghost"},
    ]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert _ids(found) == ["r1", "r2", "r3", "r4"]
    assert {f["status"] for f in found} == {"in_progress"}


def test_bytes_names_decode_instead_of_repr_or_ints():
    """Found a bug: bytes owners read as "b'agent-a'" and a bytes roster as ints."""
    rows = [
        {"id": "r1", "status": "claimed", "assignee": b"agent-a"},
        {"id": "r2", "status": b"claimed", "assignee": "ghost"},
    ]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert found == [
        {"id": "r2", "status": "claimed", "owner": "ghost",
         "reason": "unknown owner"}
    ]
    assert fleet_orphans._roster(b"agent-a, agent-b") == {"agent-a", "agent-b"}
    assert fleet_orphans._roster([b"agent-a"]) == {"agent-a"}
    assert fleet_orphans.orphans(
        [{"id": "r1", "status": "claimed", "assignee": "agent-b"}],
        b"agent-a, agent-b",
    ) == []


def test_container_owners_and_roster_entries_are_unwrapped():
    """Found a bug: list owners dropped the whole report inside collect.

    ``collect`` raised TypeError on the unhashable owner and ``_rows_of``
    answered ``[]``; nested and comma-carrying roster entries never matched,
    and a ``None`` roster entry became the literal name ``"None"``.
    """
    rows = [
        {"id": "r1", "status": "claimed", "assignee": ["ghost"]},
        {"id": "r2", "status": "claimed", "assignee": ["agent-a"]},
    ]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert found == [
        {"id": "r1", "status": "claimed", "owner": "ghost",
         "reason": "unknown owner"}
    ]
    claimed_a = [{"id": "r1", "status": "claimed", "assignee": "agent-a"}]
    assert fleet_orphans.orphans(claimed_a, [["agent-a"]]) == []
    assert fleet_orphans.orphans(claimed_a, ["agent-a, agent-b"]) == []
    assert fleet_orphans._roster([None, "agent-a"]) == {"agent-a"}
    none_named = [{"id": "r1", "status": "claimed", "assignee": "None"}]
    assert _ids(fleet_orphans.orphans(none_named, [None])) == ["r1"]


# --- unicode and very long strings --------------------------------------------


def test_unicode_names_match_across_normalization_forms():
    """Found a bug: decomposed and composed spellings of a name did not match."""
    decomposed = "cafe\u0301"  # e + combining acute
    composed = "caf\u00e9"      # single code point
    assert decomposed != composed
    rows = [{"id": "r1", "status": "claimed", "assignee": decomposed}]
    assert fleet_orphans.orphans(rows, [composed]) == []
    # The owner reported back is the composed (NFC) spelling.
    ghost = [{"id": "r1", "status": "claimed", "assignee": decomposed + "-x"}]
    assert fleet_orphans.orphans(ghost, ROSTER)[0]["owner"] == composed + "-x"
    # Emoji / CJK names match exactly as carried.
    named = [{"id": "r1", "status": "claimed", "assignee": "agent-\U0001F600-\u4e2d"}]
    assert fleet_orphans.orphans(named, ["agent-\U0001F600-\u4e2d"]) == []


def test_very_long_strings_and_ids_survive_intact():
    """Very long ids, owners and statuses pass through without truncation."""
    long_id = "r" + "x" * 50_000
    long_owner = "g" * 50_000
    rows = [{"id": long_id, "status": "claimed", "assignee": long_owner}]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert len(found) == 1
    assert found[0]["id"] == long_id
    assert found[0]["owner"] == long_owner
    weird = [{"id": "r1", "status": "s" * 10_000}]
    assert fleet_orphans.unowned(weird)[0]["status"] == "s" * 10_000


# --- paths (the only path-shaped input is a report passed to collect) ---------


def test_windows_style_paths_do_not_crash():
    """Windows paths and a NUL byte read as a missing report; ids keep theirs."""
    assert fleet_orphans.orphans(r"C:\boards\missing.json", ROSTER) == []
    assert fleet_orphans.orphans(r"\\server\share\board.json", ROSTER) == []
    assert fleet_orphans.orphans("bad\x00path.json", ROSTER) == []
    rows = [{"id": r"C:\boards\r1.json", "status": "open"}]
    assert _ids(fleet_orphans.unowned(rows)) == [r"C:\boards\r1.json"]


# --- injected failures: the collect call and the roster/report iterables ------


def test_injected_collect_failure_salvages_the_rows(monkeypatch):
    """Found a bug: collect raising (e.g. on a bad row) dropped every row.

    The module makes no I/O, subprocess or network call of its own; the one
    call it can fail inside is ``fleet_data.collect`` (which may read a path
    for a string report). Faking that failure with OSError and with a fried
    ``Path.exists`` must salvage plain-list rows by hand, not return [].
    """

    def boom(*args, **kwargs):
        raise OSError("simulated I/O failure")

    real_collect = fleet_data.collect
    monkeypatch.setattr(fleet_data, "collect", boom)
    rows = [{"id": "r1", "status": "claimed", "assignee": "ghost"}]
    assert fleet_orphans.orphans(rows, ROSTER) == [
        {"id": "r1", "status": "claimed", "owner": "ghost",
         "reason": "unknown owner"}
    ]
    wrapper = {"tasks": rows}
    assert _ids(fleet_orphans.orphans(wrapper, ROSTER)) == ["r1"]
    # A string report whose collect fails reads as no rows, not an exception.
    assert fleet_orphans.orphans(r"C:\boards\missing.json", ROSTER) == []

    def no_disk(self):
        raise OSError("simulated disk failure")

    monkeypatch.setattr(fleet_data, "collect", real_collect)
    monkeypatch.setattr(Path, "exists", no_disk)
    assert fleet_orphans.orphans(r"C:\boards\missing.json", ROSTER) == []


def test_raising_roster_iterable_keeps_names_gathered():
    """Found a bug: a roster generator that raised mid-stream crashed the scan.

    A roster entry whose ``__str__`` raises is likewise skipped, not fatal.
    """

    def flaky():
        yield "agent-a"
        raise RuntimeError("roster source died")

    claimed = [{"id": "r1", "status": "claimed", "assignee": "agent-a"}]
    assert fleet_orphans.orphans(claimed, flaky()) == []

    class Boom:
        def __str__(self):
            raise RuntimeError("no string form")

    assert fleet_orphans.orphans(claimed, [Boom(), "agent-a"]) == []
    ghost = [{"id": "r2", "status": "claimed", "assignee": Boom()}]
    assert fleet_orphans.orphans(ghost, ROSTER) == [
        {"id": "r2", "status": "claimed", "owner": None,
         "reason": "unknown owner"}
    ]


def test_generator_report_rows_are_read_not_filed_as_an_id():
    """Found a bug: a generator report became one row whose id was the generator.

    A generator that fails part-way keeps the rows gathered before it failed.
    """

    def rows_gen():
        yield {"id": "r1", "status": "open"}
        yield {"id": "r2", "status": "claimed", "assignee": "ghost"}

    assert _ids(fleet_orphans.orphans(rows_gen(), ROSTER)) == ["r1", "r2"]

    def dying_gen():
        yield {"id": "r9", "status": "open"}
        raise RuntimeError("report source died")

    assert _ids(fleet_orphans.unowned(dying_gen())) == ["r9"]


def test_hostile_row_dict_and_unprintable_id_do_not_crash():
    """Found a bug: a dict whose get() raises crashed via the {"rows": ...} path.

    Copying the row with ``dict(row)`` reads its stored items, so the row is
    still classified. An id whose ``__str__`` raises sorts by "" instead of
    aborting the sort.
    """

    class EvilDict(dict):
        def get(self, key, default=None):
            raise RuntimeError("get boom")

    report = {"rows": [EvilDict(id="r1", status="open")]}
    assert fleet_orphans.unowned(report) == [
        {"id": "r1", "status": "open", "owner": None, "reason": "no owner"}
    ]

    class Boom:
        def __str__(self):
            raise RuntimeError("no string form")

    rows = [{"id": Boom(), "status": "open"}, {"id": "r1", "status": "open"}]
    found = fleet_orphans.orphans(rows, ROSTER)
    assert len(found) == 2
    assert any(f["id"] == "r1" for f in found)
