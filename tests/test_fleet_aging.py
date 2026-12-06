"""Tests for superleader.fleet_aging: aging every open row, not only READY waits.

The lead sees how long each piece of work has waited, whether or not its newest
note is a READY call, and which rows have waited past a limit.
"""

import copy
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_aging, status

NOW = 1000.0
MIN = 60.0
HOUR = 3600.0


def _row(rid, status_="open", **extra):
    row = {"id": rid, "status": status_}
    row.update(extra)
    return row


def _note(text, at):
    return {"note": text, "at": at}


def _ids(entries):
    return [e["id"] for e in entries]


# --- shape and basics -------------------------------------------------------

def test_entry_shape():
    rows = [_row("a", "claimed", assignee="bot", claimed_at=NOW - 5 * MIN)]
    entries = fleet_aging.ages(rows, NOW)
    assert len(entries) == 1
    assert set(entries[0]) == {"id", "status", "owner", "age_minutes", "source"}
    assert entries[0]["id"] == "a"
    assert entries[0]["status"] == "claimed"
    assert entries[0]["owner"] == "bot"
    assert entries[0]["age_minutes"] == 5.0
    assert entries[0]["source"] == "claimed_at"
    assert isinstance(entries[0]["age_minutes"], float)


def test_no_rows():
    assert fleet_aging.ages([], NOW) == []
    assert fleet_aging.ages(None, NOW) == []
    assert fleet_aging.overdue(None, NOW) == []


def test_rows_may_come_in_a_wrapper():
    rows = {"rows": [_row("a", updated_at=NOW - 3 * MIN)]}
    assert _ids(fleet_aging.ages(rows, NOW)) == ["a"]


def test_rows_may_come_in_other_shapes():
    row = _row("a", "open", updated_at=NOW - 5 * MIN)
    for wrapped in ({"rows": [row]}, {"tasks": [row]}, {"items": [row]}):
        assert _ids(fleet_aging.ages(wrapped, NOW)) == ["a"]
    # A single row dict on its own, and a bare row id.
    assert _ids(fleet_aging.ages(row, NOW)) == ["a"]
    assert _ids(fleet_aging.ages("bare", NOW)) == ["bare"]


def test_unusable_now_falls_back_to_the_wall_clock():
    limit = time.time() - HOUR
    rows = [_row("a", "open", updated_at=limit)]
    entries = fleet_aging.ages(rows, "sometime")
    assert 55 < entries[0]["age_minutes"] < 65


def test_ages_does_not_change_the_input():
    rows = [
        _row("a", "open", updated_at=NOW - 5 * MIN, notes=[_note("WIP", NOW - 2 * MIN)]),
        _row("b", "landed", updated_at=NOW - 5 * MIN),
    ]
    before = copy.deepcopy(rows)
    fleet_aging.ages(rows, NOW)
    fleet_aging.ages(rows, NOW, include_done=True)
    assert rows == before


def test_now_defaults_to_the_wall_clock():
    limit = time.time() - HOUR
    rows = [_row("a", "open", updated_at=limit)]
    entries = fleet_aging.ages(rows)
    assert 55 < entries[0]["age_minutes"] < 65
    assert fleet_aging.overdue(rows, max_hours=0.5)[0]["id"] == "a"


# --- note time wins ---------------------------------------------------------

def test_note_time_is_preferred_over_a_row_time():
    rows = [_row("a", "open", updated_at=NOW - 30 * MIN,
                 notes=[_note("WIP", NOW - 5 * MIN)])]
    entry = fleet_aging.ages(rows, NOW)[0]
    assert entry["age_minutes"] == 5.0
    assert entry["source"] == "note"


def test_newest_note_wins():
    rows = [_row("a", "open", updated_at=NOW - 4 * HOUR,
                 notes=[_note("WIP", NOW - 90 * MIN), _note("READY b sha", NOW - 10 * MIN)])]
    entry = fleet_aging.ages(rows, NOW)[0]
    assert entry["age_minutes"] == 10.0
    assert entry["source"] == "note"


def test_note_without_a_time_falls_back_to_the_row():
    rows = [_row("a", "open", created_at=NOW - 7 * MIN,
                 notes=["READY b sha", {"note": "SEEN:"}])]
    entry = fleet_aging.ages(rows, NOW)[0]
    assert entry["age_minutes"] == 7.0
    assert entry["source"] == "created_at"


def test_notes_given_as_events_still_age():
    rows = [_row("a", "claimed", claimed_by="bot",
                 events=[{"by": "bot", "at": NOW - 40 * MIN, "data": {"note": "WIP"}}])]
    entry = fleet_aging.ages(rows, NOW)[0]
    assert entry["age_minutes"] == 40.0
    assert entry["source"] == "note"


# --- row timestamps ---------------------------------------------------------

def test_row_timestamp_order():
    rows = [
        _row("upd", "open", updated_at=NOW - 20 * MIN, created_at=NOW - 90 * MIN),
        _row("cre", "open", created_at=NOW - 90 * MIN),
        _row("clm", "claimed", claimed_at=NOW - 15 * MIN, assignee="bot"),
        # An ISO-ish string is coerced as UTC, like superleader.status does.
        _row("iso", "open", updated_at="1970-01-01T00:15:10"),
    ]
    by_id = {e["id"]: e for e in fleet_aging.ages(rows, NOW)}
    assert by_id["upd"]["age_minutes"] == 20.0 and by_id["upd"]["source"] == "updated_at"
    assert by_id["cre"]["age_minutes"] == 90.0 and by_id["cre"]["source"] == "created_at"
    assert by_id["clm"]["age_minutes"] == 15.0 and by_id["clm"]["source"] == "claimed_at"
    # 1000 - 910 seconds = 90 seconds of waiting.
    assert by_id["iso"]["age_minutes"] == 1.5 and by_id["iso"]["source"] == "updated_at"


def test_other_status_time_keys_are_accepted():
    rows = [
        _row("t", "open", ts=NOW - 12 * MIN),
        _row("d", "open", data={"updated_at": NOW - 6 * MIN}),
    ]
    by_id = {e["id"]: e for e in fleet_aging.ages(rows, NOW)}
    assert by_id["t"]["age_minutes"] == 12.0 and by_id["t"]["source"] == "ts"
    assert by_id["d"]["age_minutes"] == 6.0 and by_id["d"]["source"] == "data.updated_at"


def test_unusable_timestamps_are_skipped():
    rows = [
        _row("a", "open", updated_at="not a time", created_at=NOW - 25 * MIN),
        _row("b", "open", updated_at=None),
    ]
    by_id = {e["id"]: e for e in fleet_aging.ages(rows, NOW)}
    assert by_id["a"]["age_minutes"] == 25.0
    assert by_id["b"]["age_minutes"] is None


# --- order ------------------------------------------------------------------

def test_oldest_row_comes_first():
    rows = [
        _row("fresh", "open", updated_at=NOW - 5 * MIN),
        _row("old", "open", created_at=NOW - 5 * HOUR),
        _row("mid", "claimed", claimed_at=NOW - HOUR, assignee="bot"),
    ]
    entries = fleet_aging.ages(rows, NOW)
    assert _ids(entries) == ["old", "mid", "fresh"]
    assert [e["age_minutes"] for e in entries] == [300.0, 60.0, 5.0]


def test_rows_with_no_time_sort_last():
    rows = [
        _row("notime", "open", owner="bot"),
        _row("timed", "open", updated_at=NOW - 30 * MIN),
    ]
    entries = fleet_aging.ages(rows, NOW)
    assert _ids(entries) == ["timed", "notime"]
    assert entries[-1]["age_minutes"] is None
    assert entries[-1]["source"] is None


def test_equal_ages_keep_the_given_order():
    rows = [
        _row("first", "open", updated_at=NOW - 30 * MIN),
        _row("second", "open", updated_at=NOW - 30 * MIN),
    ]
    assert _ids(fleet_aging.ages(rows, NOW)) == ["first", "second"]


def test_rows_without_ids_still_reported():
    entries = fleet_aging.ages(["bare", 7], NOW)
    assert _ids(entries) == ["bare", 7]
    assert all(e["age_minutes"] is None for e in entries)
    assert all(e["status"] is None and e["owner"] is None for e in entries)


# --- which rows are aged ----------------------------------------------------

def test_every_open_status_is_aged():
    rows = [
        _row("open", "open", updated_at=NOW - 10 * MIN),
        _row("claimed", "claimed", claimed_at=NOW - 20 * MIN, assignee="bot"),
        _row("wip", "in_progress", updated_at=NOW - 30 * MIN),
        _row("blocked", "blocked", updated_at=NOW - 40 * MIN),
        _row("review", "review", updated_at=NOW - 50 * MIN),
        _row("unknown", "whatever", updated_at=NOW - 60 * MIN),
        _row("nostatus", None, updated_at=NOW - 70 * MIN),
    ]
    assert _ids(fleet_aging.ages(rows, NOW)) == [
        "nostatus", "unknown", "review", "blocked", "wip", "claimed", "open"]


def test_finished_rows_are_left_out_but_can_be_asked_for():
    done_rows = [
        _row("landed", "landed", updated_at=NOW - 30 * HOUR),
        _row("merged", "merged", updated_at=NOW - 29 * HOUR),
        _row("done", "done", updated_at=NOW - 28 * HOUR),
        _row("closed", "closed", updated_at=NOW - 27 * HOUR),
        _row("LANDED", "LANDED", updated_at=NOW - 26 * HOUR),
    ]
    rows = [_row("open", "open", updated_at=NOW - 30 * MIN)] + done_rows
    assert _ids(fleet_aging.ages(rows, NOW)) == ["open"]
    with_done = _ids(fleet_aging.ages(rows, NOW, include_done=True))
    assert with_done == ["landed", "merged", "done", "closed", "LANDED", "open"]
    assert fleet_aging.overdue(rows, NOW, max_hours=24) == []
    assert _ids(fleet_aging.overdue(rows, NOW, max_hours=24, include_done=True)) == [
        "landed", "merged", "done", "closed", "LANDED"]


def test_finished_rows_are_left_out_even_with_an_older_note():
    rows = [_row("landed", "landed", notes=[_note("READY b sha", NOW - 9 * HOUR)])]
    assert fleet_aging.ages(rows, NOW) == []
    assert _ids(fleet_aging.ages(rows, NOW, include_done=True)) == ["landed"]


# --- overdue ----------------------------------------------------------------

def test_overdue_honours_max_hours():
    rows = [
        _row("half", "open", updated_at=NOW - 30 * MIN),
        _row("hour", "open", updated_at=NOW - HOUR),
        _row("day", "claimed", claimed_at=NOW - 30 * HOUR, assignee="bot"),
        _row("none", "open"),
    ]
    assert _ids(fleet_aging.overdue(rows, NOW, max_hours=1)) == ["day"]
    assert _ids(fleet_aging.overdue(rows, NOW, max_hours=0.5)) == ["day", "hour"]
    assert _ids(fleet_aging.overdue(rows, NOW, max_hours=24)) == ["day"]
    assert _ids(fleet_aging.overdue(rows, NOW)) == ["day"]
    assert fleet_aging.overdue(rows, NOW, max_hours=1) == [
        {"id": "day", "status": "claimed", "owner": "bot",
         "age_minutes": 1800.0, "source": "claimed_at"}]


def test_overdue_ignores_rows_with_no_time():
    rows = [_row("none", "open"), _row("missing", "open", updated_at="later")]
    assert fleet_aging.overdue(rows, NOW, max_hours=0) == []


def test_fractional_hours_work():
    rows = [_row("a", "open", updated_at=NOW - 15 * MIN)]
    assert _ids(fleet_aging.overdue(rows, NOW, max_hours=0.2)) == ["a"]
    assert fleet_aging.overdue(rows, NOW, max_hours=0.5) == []


def test_bad_max_hours_falls_back_to_the_day_default():
    rows = [
        _row("day", "open", updated_at=NOW - 25 * HOUR),
        _row("hour", "open", updated_at=NOW - HOUR),
    ]
    assert _ids(fleet_aging.overdue(rows, NOW, max_hours=None)) == ["day"]
    assert _ids(fleet_aging.overdue(rows, NOW, max_hours="soon")) == ["day"]


# --- this module adds to status without changing it -------------------------

def test_status_still_only_reports_ready_waits():
    rows = [
        _row("old", "open", updated_at=NOW - 9 * HOUR),
        _row("ready", "open", notes=[_note("READY b sha", NOW - 45 * MIN)]),
    ]
    rep = status.report(rows, NOW)
    assert [r["id"] for r in rep["ready_waiting"]] == ["ready"]
    aged = fleet_aging.ages(rows, NOW)
    assert _ids(aged) == ["old", "ready"]
    assert aged[0]["id"] == "old" and aged[0]["source"] == "updated_at"
    assert aged[1]["id"] == "ready" and aged[1]["source"] == "note"