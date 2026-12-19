import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_data, status


def test_empty_inputs():
    data = fleet_data.collect([], [])
    assert data["rows"] == []
    assert data["assignments"] == {}
    assert data["lead_waits"] == []
    assert data["ready_waiting"] == []
    assert data["idle_minutes"] == {}
    assert data["busy_agents"] == []
    assert data["rows_landed_per_hour"] == 0
    assert data["counts"] == {}
    assert data["no_work"] == []


def test_missing_events():
    rows = [{"id": "r1", "status": "open", "assignee": "a"}]
    data = fleet_data.collect(rows, None)
    assert data["idle_minutes"] == {}
    assert data["rows_landed_per_hour"] == 0
    assert data["events_count"] == 0
    data2 = fleet_data.collect(rows, [])
    assert data == data2


def test_mixed_board_shapes():
    now = 1000
    rows = [
        {"id": "r1", "status": "open", "assignee": "a", "notes": [{"note": "READY b sha", "at": now - 45 * 60}]},
        {"row": "r2", "state": "claimed", "claimed_by": "b", "events": [
            {"by": "x", "at": now - 10 * 60, "data": {"note": "READY c sha"}},
        ]},
        "bare",
        {"tasks": []},  # wrapper-ish nested not a row? handled as empty-ish
    ]
    # flatten top-level list manually: remove wrapper dict without id
    rows = [r for r in rows if not (isinstance(r, dict) and "tasks" in r and "id" not in r and "row" not in r)]
    events = [
        {"t": 0, "agent": "a", "kind": "idle", "row": None},
        {"t": 600, "agent": "a", "kind": "start", "row": None},
        {"t": 0, "agent": "a", "kind": "row_done", "row": "r1"},
    ]
    data = fleet_data.collect(rows, events, now=now, agents=["a", "b", "c"])
    assert data["idle_minutes"] == {"a": 10.0}
    assert data["rows_landed_per_hour"] == 1
    assert "a" in data["assignments"] or "b" in data["assignments"]


def test_idle_and_landed_match_meter_and_hand_count():
    now = 2000
    events = [
        {"t": 0, "agent": "a", "kind": "idle", "row": None},
        {"t": 600, "agent": "a", "kind": "start", "row": None},
        {"t": 100, "agent": "b", "kind": "idle", "row": None},
        {"t": 400, "agent": "b", "kind": "start", "row": None},
        {"t": 10, "agent": "a", "kind": "row_done", "row": "r1"},
        {"t": 20, "agent": "b", "kind": "row_done", "row": "r2"},
        {"t": 30, "agent": "b", "kind": "row_done", "row": "r3"},
    ]
    data = fleet_data.collect([], events, now=now)
    assert data["idle_minutes"] == {"a": 10.0, "b": 5.0}
    hand = sum(1 for e in events if e.get("kind") == "row_done")
    assert data["rows_landed_per_hour"] == hand


def test_busy_no_gain_window_scan():
    """The report's own window scan: start/end activity inside the hours
    window with no row_done in the same window; damaged records skipped."""
    now = 10000
    events = [
        {"t": now - 60, "agent": "a", "kind": "start"},
        {"t": now - 60, "agent": "b", "kind": "end"},
        {"t": now - 60, "agent": "b", "kind": "row_done", "row": "r1"},
        {"t": now - 3 * 3600, "agent": "c", "kind": "start"},
        "junk-not-a-dict",
        {"t": "soon", "agent": "d", "kind": "start"},
    ]
    assert fleet_data._busy_no_gain(events, now, 2) == ["a"]
    data = fleet_data.collect([], events, now=now)
    assert data["busy_agents"] == ["a"]
    assert data["busy_no_gain"] == ["a"]


def test_json_serializable_and_stable():
    now = 1000
    rows = [{"id": "r1", "status": "open", "assignee": "a"}]
    events = [{"t": 0, "agent": "a", "kind": "idle", "row": None}, {"t": 60, "agent": "a", "kind": "start", "row": None}]
    d1 = fleet_data.collect(rows, events, now=now)
    d2 = fleet_data.collect(rows, events, now=now)
    assert d1 == d2
    json.dumps(d1, sort_keys=True)


def test_dict_wrapper_and_file_input(tmp_path):
    rows = [{"id": "r1", "status": "open", "assignee": "a"}]
    events = [{"t": 0, "agent": "a", "kind": "row_done", "row": "r1"}]
    rp = tmp_path / "rows.json"
    ep = tmp_path / "events.json"
    rp.write_text(json.dumps({"tasks": rows}))
    ep.write_text(json.dumps({"events": events}))
    data = fleet_data.collect(str(rp), str(ep), now=10)
    assert data["rows_landed_per_hour"] == 1
    assert data["assignments"].get("a") == ["r1"]


def test_missing_events_file(tmp_path):
    data = fleet_data.collect([], str(tmp_path / "nope.json"), now=5)
    assert data["events_count"] == 0


def test_lead_waits_ids():
    now = 1000
    rows = [{"id": "r1", "status": "open", "notes": [{"note": "READY b sha", "at": now - 60 * 60}]}]
    data = fleet_data.collect(rows, [], now=now)
    assert data["lead_waits"] == status.report(rows, now)["ready_waiting"]
    assert data["lead_wait_ids"] == ["r1"]