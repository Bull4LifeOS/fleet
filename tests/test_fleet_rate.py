import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import events, fleet_rate


NOW = 7200.0  # 2h mark; default window is [0, 7200]


def _done(agent, t, row="r1"):
    return {"t": t, "agent": agent, "kind": "row_done", "row": row}


def test_row_done_inside_window_counts_before_and_after_do_not():
    ev = [
        _done("a", NOW - 7200 - 1),  # just before the 2h window
        _done("a", NOW - 3600),  # inside
        _done("b", NOW),  # inside (top end below also checked)
        _done("b", NOW + 1),  # just after ``now``
        {"t": NOW - 10, "agent": "a", "kind": "start", "row": None},
        {"t": NOW - 10, "agent": "a", "kind": "note", "row": None},
    ]
    # 2 landed in the default 2h window -> 2 / 2 = 1.0
    assert fleet_rate.landed_per_hour(ev, NOW) == 1.0


def test_window_includes_both_ends():
    ev = [
        _done("a", NOW - 7200),  # exactly at the lower end
        _done("a", NOW),  # exactly at ``now``
    ]
    assert fleet_rate.landed_per_hour(ev, NOW, hours=2) == 1.0
    assert fleet_rate.per_agent(ev, NOW, hours=2) == {"a": 1.0}


def test_rate_is_count_divided_by_hours():
    ev = [_done("a", NOW - 1), _done("a", NOW - 2), _done("b", NOW - 3), _done("b", NOW - 4)]
    assert fleet_rate.landed_per_hour(ev, NOW, hours=2) == 2.0
    assert fleet_rate.landed_per_hour(ev, NOW, hours=4) == 1.0
    assert fleet_rate.landed_per_hour(ev, NOW, hours=0.5) == 8.0
    assert isinstance(fleet_rate.landed_per_hour(ev, NOW), float)


def test_per_agent_reports_only_agents_with_a_landed_row_in_window():
    ev = [
        _done("a", NOW - 10),
        _done("a", NOW - 20),
        _done("b", NOW - 30),
        _done("c", NOW - 7201),  # landed, but before the window
        {"t": NOW - 10, "agent": "d", "kind": "start", "row": None},
        {"t": NOW - 10, "agent": "e", "kind": "end", "row": None},
    ]
    result = fleet_rate.per_agent(ev, NOW, hours=2)
    assert result == {"a": 1.0, "b": 0.5}
    assert fleet_rate.per_agent(ev, NOW, hours=1) == {"a": 2.0, "b": 1.0}


def test_empty_log_gives_zero_without_crash():
    assert fleet_rate.landed_per_hour([], NOW) == 0.0
    assert fleet_rate.landed_per_hour(None, NOW) == 0.0
    assert fleet_rate.per_agent([], NOW) == {}
    assert fleet_rate.per_agent(None, NOW) == {}


def test_non_positive_or_bad_window_gives_zero_without_crash():
    ev = [_done("a", NOW - 10)]
    for hours in (0, -1, -2.5, None, True, "bad", float("nan"), float("inf")):
        assert fleet_rate.landed_per_hour(ev, NOW, hours=hours) == 0.0
        assert fleet_rate.per_agent(ev, NOW, hours=hours) == {}


def test_bad_now_gives_zero_without_crash():
    ev = [_done("a", NOW - 10)]
    for now in (None, True, False, "bad", "7200", float("nan"), float("inf")):
        assert fleet_rate.landed_per_hour(ev, now) == 0.0
        assert fleet_rate.per_agent(ev, now) == {}


def test_bad_timestamps_are_ignored_without_crash():
    ev = [
        _done("a", NOW - 10),  # the only valid landed row
        {"agent": "a", "kind": "row_done", "row": "r2"},  # missing t
        _done("a", None),
        _done("a", True),  # booleans are not timestamps
        _done("a", False),
        _done("a", "soon"),
        _done("b", [NOW]),
        _done("b", {"t": NOW}),
        "not-a-dict",
        None,
        42,
    ]
    assert fleet_rate.landed_per_hour(ev, NOW) == 0.5
    assert fleet_rate.per_agent(ev, NOW) == {"a": 0.5}


def test_events_may_be_a_path_read_through_events_read(tmp_path):
    path = tmp_path / "events.jsonl"
    events.append(path, "row_done", "a", row="r1", t=NOW - 60)
    events.append(path, "row_done", "b", row="r2", t=NOW - 7201)  # outside
    events.append(path, "start", "a", row=None, t=NOW - 60)
    # Path and string paths both work.
    assert fleet_rate.landed_per_hour(path, NOW, hours=2) == 0.5
    assert fleet_rate.landed_per_hour(str(path), NOW, hours=2) == 0.5
    assert fleet_rate.per_agent(path, NOW, hours=2) == {"a": 0.5}


def test_missing_path_gives_zero_without_crash(tmp_path):
    missing = tmp_path / "nope.jsonl"
    assert fleet_rate.landed_per_hour(missing, NOW) == 0.0
    assert fleet_rate.landed_per_hour(str(missing), NOW) == 0.0
    assert fleet_rate.per_agent(missing, NOW) == {}
