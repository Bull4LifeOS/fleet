import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_waiting

NOW = 100000.0


def _row(rid, title=None, notes=None, **extra):
    row = {"id": rid}
    if title is not None:
        row["title"] = title
    if notes is not None:
        row["notes"] = notes
    row.update(extra)
    return row


def _ready(branch, sha, minutes_ago):
    return {"note": "READY %s %s" % (branch, sha), "at": NOW - minutes_ago * 60}


def test_branch_and_sha_come_from_newest_ready_note():
    rows = [
        _row(
            "r1",
            title="Add the thing",
            notes=[
                _ready("old-branch", "1111111aaaa", 300),
                {"note": "SEEN: checked", "at": NOW - 200 * 60},
                _ready("feat/new-branch", "abc1234def5", 90),
            ],
        )
    ]
    waits = fleet_waiting.waiting(rows, NOW)
    assert len(waits) == 1
    wait = waits[0]
    assert wait["id"] == "r1"
    assert wait["title"] == "Add the thing"
    assert wait["branch"] == "feat/new-branch"
    assert wait["sha"] == "abc1234def5"
    assert wait["age_minutes"] == 90


def test_oldest_first_and_min_minutes_filter():
    rows = [
        _row("newer", notes=[_ready("b2", "2222222bbbb", 45)]),
        _row("oldest", notes=[_ready("b1", "1111111aaaa", 120)]),
        _row("too-fresh", notes=[_ready("b3", "3333333cccc", 10)]),
        _row("exactly-30", notes=[_ready("b4", "4444444dddd", 30)]),
    ]
    waits = fleet_waiting.waiting(rows, NOW)
    # Default min_minutes=30 keeps only waits strictly longer than 30,
    # oldest first.
    assert [w["id"] for w in waits] == ["oldest", "newer"]
    assert [w["age_minutes"] for w in waits] == [120, 45]

    waits = fleet_waiting.waiting(rows, NOW, min_minutes=60)
    assert [w["id"] for w in waits] == ["oldest"]

    waits = fleet_waiting.waiting(rows, NOW, min_minutes=0)
    assert [w["id"] for w in waits] == ["oldest", "newer", "exactly-30", "too-fresh"]


def test_later_non_ready_note_removes_the_wait():
    rows = [
        _row(
            "fixed",
            notes=[
                _ready("feat/a", "aaaaaaa1111", 120),
                {"note": "FIX: tests fail", "at": NOW - 60 * 60},
            ],
        ),
        _row(
            "still-ready",
            notes=[
                {"note": "FIX: earlier problem", "at": NOW - 200 * 60},
                _ready("feat/b", "bbbbbbb2222", 50),
            ],
        ),
    ]
    waits = fleet_waiting.waiting(rows, NOW)
    assert [w["id"] for w in waits] == ["still-ready"]
    assert waits[0]["branch"] == "feat/b"


def test_malformed_ready_does_not_raise():
    rows = [
        _row("bare", notes=[{"note": "READY", "at": NOW - 90 * 60}]),
        _row("no-sha", notes=[{"note": "READY feat/only-branch", "at": NOW - 80 * 60}]),
        _row("odd-sha", notes=[{"note": "READY feat/odd not-a-sha", "at": NOW - 70 * 60}]),
    ]
    waits = fleet_waiting.waiting(rows, NOW)  # must not raise
    by_id = {w["id"]: w for w in waits}
    # A malformed READY is still the lead being waited on; the missing
    # parts come back as None instead of raising or hiding the row.
    assert by_id["bare"]["branch"] is None
    assert by_id["bare"]["sha"] is None
    assert by_id["no-sha"]["branch"] == "feat/only-branch"
    assert by_id["no-sha"]["sha"] is None
    assert by_id["odd-sha"]["branch"] == "feat/odd"
    assert by_id["odd-sha"]["sha"] == "not-a-sha"


def test_missing_note_time_does_not_raise_and_is_skipped():
    rows = [
        _row("no-time", notes=[{"note": "READY feat/a aaaaaaa1111"}]),
        _row("bad-time", notes=[{"note": "READY feat/b bbbbbbb2222", "at": "soon"}]),
        _row("timed", notes=[_ready("feat/c", "ccccccc3333", 90)]),
    ]
    waits = fleet_waiting.waiting(rows, NOW)  # must not raise
    # Without a usable time the age is unknown, so the row cannot be
    # shown to have waited longer than min_minutes.
    assert [w["id"] for w in waits] == ["timed"]


def test_events_shape_from_status_is_reused():
    rows = [
        {
            "id": "e1",
            "title": "Event row",
            "events": [
                {"by": "g", "at": NOW - 90 * 60,
                 "data": {"note": "READY feat/e1 eeeeeee5555"}},
            ],
        }
    ]
    waits = fleet_waiting.waiting(rows, NOW)
    assert [w["id"] for w in waits] == ["e1"]
    assert waits[0]["branch"] == "feat/e1"
    assert waits[0]["sha"] == "eeeeeee5555"


def test_text_prints_one_line_per_wait():
    rows = [
        _row("r2", title="Second task", notes=[_ready("feat/two", "2222222bbbb", 45)]),
        _row("r1", title="First task", notes=[_ready("feat/one", "1111111aaaa", 90)]),
    ]
    out = fleet_waiting.text(fleet_waiting.waiting(rows, NOW))
    lines = out.splitlines()
    assert len(lines) == 2
    # Oldest first, and each line carries id, title, branch, sha and age.
    for needle in ("r1", "First task", "feat/one", "1111111aaaa", "90"):
        assert needle in lines[0]
    for needle in ("r2", "Second task", "feat/two", "2222222bbbb", "45"):
        assert needle in lines[1]
    assert fleet_waiting.text([]) == ""


def test_bad_inputs_do_not_raise():
    assert fleet_waiting.waiting(None, NOW) == []
    assert fleet_waiting.waiting([], NOW) == []
    assert fleet_waiting.waiting([{"id": "x"}], NOW) == []
    assert fleet_waiting.waiting(["not-a-row", None, 42], NOW) == []
    rows = [_row("r1", notes=[_ready("feat/a", "aaaaaaa1111", 90)])]
    assert fleet_waiting.waiting(rows, None) == []
    assert fleet_waiting.waiting(rows, "not-a-time") == []
    # A bad min_minutes falls back to the default of 30.
    assert [w["id"] for w in fleet_waiting.waiting(rows, NOW, min_minutes=None)] == ["r1"]
    assert fleet_waiting.text(None) == ""
