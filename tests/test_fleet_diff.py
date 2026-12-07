import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_data, fleet_diff


def _rep(rows=(), wait_ids=None, waits=None, idle=None):
    """Build a report dict shaped like ``fleet_data.collect`` output."""
    rep = {"rows": list(rows), "idle_minutes": dict(idle or {})}
    if wait_ids is not None:
        rep["lead_wait_ids"] = list(wait_ids)
    if waits is not None:
        rep["lead_waits"] = waits
    return rep


def _empty():
    return {
        "new_rows": [],
        "gone_rows": [],
        "new_lead_waits": [],
        "cleared_lead_waits": [],
        "newly_landed": [],
        "idle_delta": {},
    }


def test_new_and_gone_rows_sorted():
    before = _rep(rows=[{"id": "r3", "status": "open"}, {"id": "r1", "status": "open"}])
    after = _rep(rows=[{"id": "r2", "status": "open"}, {"id": "r3", "status": "open"}])
    result = fleet_diff.diff(before, after)
    assert result["new_rows"] == ["r2"]
    assert result["gone_rows"] == ["r1"]

    # Input order must not leak into the output: ids come back sorted.
    shuffled = fleet_diff.diff(
        _rep(rows=[]),
        _rep(rows=[{"id": "r3"}, {"id": "r1"}, {"id": "r2"}]),
    )
    assert shuffled["new_rows"] == ["r1", "r2", "r3"]


def test_new_and_cleared_lead_waits_from_lead_wait_ids():
    before = _rep(wait_ids=["r2", "r1"])
    after = _rep(wait_ids=["r2", "r3"])
    result = fleet_diff.diff(before, after)
    assert result["new_lead_waits"] == ["r3"]
    assert result["cleared_lead_waits"] == ["r1"]


def test_lead_waits_fall_back_to_lead_waits_rows():
    # Without lead_wait_ids, ids come from the lead_waits row dicts.
    before = _rep(waits=[{"id": "r2", "status": "open"}, {"id": "r1", "status": "open"}])
    after = _rep(waits=[{"id": "r2", "status": "open"}, "r3"])
    result = fleet_diff.diff(before, after)
    assert result["new_lead_waits"] == ["r3"]
    assert result["cleared_lead_waits"] == ["r1"]


def test_lead_wait_ids_take_priority_over_lead_waits():
    before = _rep(wait_ids=["r1"], waits=[{"id": "r9"}])
    after = _rep(wait_ids=["r1", "r2"], waits=[{"id": "r8"}])
    result = fleet_diff.diff(before, after)
    assert result["new_lead_waits"] == ["r2"]
    assert result["cleared_lead_waits"] == []


def test_newly_landed_only_when_status_becomes_landed():
    before = _rep(rows=[
        {"id": "r1", "status": "open"},
        {"id": "r2", "status": "claimed"},
        {"id": "r3", "status": "done"},
        {"id": "r4", "status": "open"},
        {"id": "r5", "status": "merged"},
        {"id": "r6", "status": "open"},
        {"id": "r7", "status": "in_progress"},
        {"id": "r8", "status": "open"},
        {"id": "r9", "status": "open"},
        {"id": "r10", "state": "open"},
    ])
    after = _rep(rows=[
        {"id": "r1", "status": "done"},       # open -> done: newly landed
        {"id": "r2", "status": "open"},       # claimed -> open: no
        {"id": "r3", "status": "landed"},     # already landed before: no
        {"id": "r4", "status": "claimed"},    # still in flight: no
        {"id": "r5", "status": "closed"},     # already landed before: no
        # r6 gone: no
        {"id": "r7", "status": "merged"},     # -> merged: newly landed
        {"id": "r8", "status": "closed"},     # -> closed: newly landed
        {"id": "r9", "status": "landed"},     # -> landed: newly landed
        {"id": "r10", "state": "Done"},       # state alias, any case: newly landed
    ])
    result = fleet_diff.diff(before, after)
    assert result["newly_landed"] == ["r1", "r10", "r7", "r8", "r9"]


def test_row_first_seen_already_landed_counts_as_newly_landed():
    result = fleet_diff.diff(
        _rep(rows=[]),
        _rep(rows=[{"id": "r1", "status": "landed"}]),
    )
    assert result["new_rows"] == ["r1"]
    assert result["newly_landed"] == ["r1"]


def test_idle_delta_per_agent_missing_counts_as_zero():
    before = _rep(idle={"a": 10, "b": 20, "c": 5})
    after = _rep(idle={"a": 25, "c": 5, "d": 7})
    result = fleet_diff.diff(before, after)
    # a: 25-10=15, b: 0-20=-20 (missing after), c: unchanged so omitted,
    # d: 7-0=7 (missing before).
    assert result["idle_delta"] == {"a": 15, "b": -20, "d": 7}
    assert list(result["idle_delta"]) == ["a", "b", "d"]


def test_equal_reports_give_empty_diff():
    rep = _rep(
        rows=[{"id": "r1", "status": "open"}, {"id": "r2", "status": "done"}],
        wait_ids=["r1"],
        idle={"a": 10},
    )
    assert fleet_diff.diff(rep, copy.deepcopy(rep)) == _empty()
    assert fleet_diff.diff(rep, rep) == _empty()
    assert fleet_diff.diff({}, {}) == _empty()
    assert fleet_diff.diff(None, None) == _empty()


def test_diff_of_collect_reports():
    now = 10000
    ready_old = [{"note": "READY b sha", "at": now - 3600}]
    before_rows = [
        {"id": "r1", "status": "open", "notes": ready_old},
        {"id": "r2", "status": "open"},
        {"id": "r3", "status": "open"},
    ]
    after_rows = [
        {"id": "r2", "status": "done"},
        {"id": "r3", "status": "open", "notes": ready_old},
        {"id": "r4", "status": "open"},
    ]
    before_events = [
        {"t": 0, "agent": "a", "kind": "idle", "row": None},
        {"t": 600, "agent": "a", "kind": "start", "row": None},
    ]
    after_events = [
        {"t": 0, "agent": "a", "kind": "idle", "row": None},
        {"t": 1800, "agent": "a", "kind": "start", "row": None},
    ]
    before = fleet_data.collect(before_rows, before_events, now=now, agents=["a"])
    after = fleet_data.collect(after_rows, after_events, now=now, agents=["a"])

    result = fleet_diff.diff(before, after)
    assert result["new_rows"] == ["r4"]
    assert result["gone_rows"] == ["r1"]
    assert result["new_lead_waits"] == ["r3"]
    assert result["cleared_lead_waits"] == ["r1"]
    assert result["newly_landed"] == ["r2"]
    assert result["idle_delta"] == {"a": 20}


def test_render_shows_each_nonempty_group():
    before = _rep(
        rows=[{"id": "r1", "status": "open"}, {"id": "r2", "status": "open"}],
        wait_ids=["r1"],
        idle={"a": 10, "b": 30},
    )
    after = _rep(
        rows=[{"id": "r2", "status": "done"}, {"id": "r3", "status": "open"}],
        wait_ids=["r3"],
        idle={"a": 25},
    )
    text = fleet_diff.render(fleet_diff.diff(before, after))
    lines = text.splitlines()
    assert lines and all(line.startswith("- ") for line in lines)
    assert "- New rows: r3" in lines
    assert "- Gone rows: r1" in lines
    assert "- New lead waits: r3" in lines
    assert "- Cleared lead waits: r1" in lines
    assert "- Newly landed: r2" in lines
    assert "- Idle delta: a +15 minutes, b -30 minutes" in lines


def test_render_is_deterministic_regardless_of_input_order():
    first = {
        "new_rows": ["r2", "r1"],
        "gone_rows": [],
        "new_lead_waits": [],
        "cleared_lead_waits": ["r9"],
        "newly_landed": [],
        "idle_delta": {"b": 5, "a": -2},
    }
    second = {
        "idle_delta": {"a": -2, "b": 5},
        "newly_landed": [],
        "cleared_lead_waits": ["r9"],
        "new_lead_waits": [],
        "gone_rows": [],
        "new_rows": ["r1", "r2"],
    }
    assert fleet_diff.render(first) == fleet_diff.render(second)
    assert fleet_diff.render(first) == fleet_diff.render(first)


def test_render_omits_empty_groups_and_reports_no_changes():
    only_new = {"new_rows": ["r1"]}
    text = fleet_diff.render(only_new)
    assert text == "- New rows: r1"
    assert "Gone rows" not in text
    assert "Idle delta" not in text

    assert fleet_diff.render(_empty()) == "- No changes"
    assert fleet_diff.render({}) == "- No changes"
    assert fleet_diff.render(None) == "- No changes"
