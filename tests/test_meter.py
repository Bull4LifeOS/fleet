import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import meter


def test_idle_minutes_basic():
    now = 1000
    events = [
        {"t": 0, "agent": "a", "kind": "idle", "row": None},
        {"t": 600, "agent": "a", "kind": "start", "row": "r1"},
    ]
    assert meter.idle_minutes(events, now) == {"a": 10.0}


def test_idle_minutes_open_counts_to_now():
    events = [{"t": 0, "agent": "a", "kind": "idle", "row": None}]
    assert meter.idle_minutes(events, 300) == {"a": 5.0}


def test_idle_minutes_multiple_agents_and_periods():
    events = [
        {"t": 0, "agent": "a", "kind": "idle", "row": None},
        {"t": 60, "agent": "a", "kind": "start", "row": None},
        {"t": 120, "agent": "b", "kind": "idle", "row": None},
        {"t": 300, "agent": "b", "kind": "start", "row": None},
    ]
    # a: 1 minute, b: 3 minutes
    assert meter.idle_minutes(events, 1000) == {"a": 1.0, "b": 3.0}


def test_idle_minutes_omits_agents_without_idle():
    events = [{"t": 0, "agent": "a", "kind": "start", "row": None}]
    assert meter.idle_minutes(events, 10) == {}


def test_busy_no_gain_basic():
    now = 1000
    events = [
        {"t": now - 100, "agent": "a", "kind": "start", "row": None},
        {"t": now - 50, "agent": "a", "kind": "end", "row": None},
        {"t": now - 200, "agent": "b", "kind": "start", "row": None},
        {"t": now - 150, "agent": "b", "kind": "row_done", "row": "r1"},
    ]
    assert meter.busy_no_gain(events, now, hours=2) == ["a"]


def test_busy_no_gain_window_excludes_old_activity():
    now = 1000
    events = [
        {"t": now - 3 * 3600, "agent": "a", "kind": "start", "row": None},
    ]
    assert meter.busy_no_gain(events, now, hours=2) == []


def test_busy_no_gain_row_done_in_window_excludes():
    now = 1000
    events = [
        {"t": now - 100, "agent": "a", "kind": "start", "row": None},
        {"t": now - 50, "agent": "a", "kind": "row_done", "row": "r1"},
    ]
    assert meter.busy_no_gain(events, now, hours=2) == []


def test_summary_format_and_sort():
    now = 1000
    events = [
        {"t": 0, "agent": "a", "kind": "idle", "row": None},
        {"t": 600, "agent": "a", "kind": "start", "row": None},
        {"t": 0, "agent": "a", "kind": "row_done", "row": "r1"},
        {"t": 0, "agent": "b", "kind": "idle", "row": None},
        {"t": 120, "agent": "b", "kind": "start", "row": None},
    ]
    lines = meter.summary(events, now)
    # a idle 10m rows1, b idle 2m rows0 -> a first
    assert lines == ["a: idle 10m, rows 1", "b: idle 2m, rows 0"]


def test_summary_includes_all_agents():
    events = [{"t": 0, "agent": "z", "kind": "start", "row": None}]
    assert meter.summary(events, 10) == ["z: idle 0m, rows 0"]


def test_summary_tie_break_by_agent():
    events = [
        {"t": 0, "agent": "b", "kind": "idle", "row": None},
        {"t": 60, "agent": "b", "kind": "start", "row": None},
        {"t": 0, "agent": "a", "kind": "idle", "row": None},
        {"t": 60, "agent": "a", "kind": "start", "row": None},
    ]
    lines = meter.summary(events, 100)
    assert [l.split(":")[0] for l in lines] == ["a", "b"]
