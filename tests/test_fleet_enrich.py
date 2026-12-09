"""Tests for superleader.fleet_enrich - one enriched fleet report.

``fleet_data.collect`` counts ``row_done`` events raw, while ``fleet_rate``,
``fleet_waiting``, ``fleet_aging`` and ``fleet_orphans`` each compute one slice
that no report path calls. These tests pin the join: the true windowed landed
rate, per-agent rates, lead waits with branch and sha, overdue rows, orphan
rows, and the markdown that renders them.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_enrich

NOW = 100000.0
MIN = 60.0
HOUR = 3600.0


def _done(agent, t):
    return {"t": t, "agent": agent, "kind": "row_done", "row": "r"}


def _wait_row(rid="r-wait"):
    return {
        "id": rid,
        "status": "open",
        "assignee": "agent-a",
        "notes": [
            {"note": "READY feat/enrich abc1234def5", "at": NOW - 90 * MIN},
        ],
    }


def _section(md, heading):
    return md.split(heading, 1)[1].split("\n## ", 1)[0]


# --- true windowed rate -----------------------------------------------------


def test_windowed_rate_ignores_old_and_bad_timestamps():
    events = [
        _done("agent-a", NOW - 10 * MIN),
        _done("agent-a", NOW - 30 * MIN),
        _done("agent-b", NOW - HOUR),
        _done("agent-c", NOW - 3 * HOUR),  # older than the 2h window
        {"t": "not-a-number", "agent": "agent-d", "kind": "row_done"},
        {"agent": "agent-d", "kind": "row_done"},
        {"t": NOW - 5 * MIN, "agent": "agent-a", "kind": "start"},
    ]
    report = fleet_enrich.enrich([], events, now=NOW, agents=["agent-a", "agent-b"])

    assert report["now"] == NOW
    # Three in-window landed rows over the default two-hour window.
    assert report["rows_landed_per_hour"] == 1.5
    assert report["landed_per_hour"] == 1.5
    assert report["landed_per_agent"] == {"agent-a": 1.0, "agent-b": 0.5}
    # The raw count stays available, including the out-of-window and bad ones.
    assert report["rows_landed_total"] == 6


def test_window_ends_at_resolved_now():
    # collect resolves now to the latest event time when the caller gives none.
    events = [_done("agent-a", 10000.0), _done("agent-a", 9000.0)]
    report = fleet_enrich.enrich([], events, agents=["agent-a"])

    assert report["now"] == 10000.0
    assert report["rows_landed_per_hour"] == 1.0
    assert report["landed_per_agent"] == {"agent-a": 1.0}


def test_custom_window():
    events = [
        _done("agent-a", 1000.0 - 30 * MIN),
        _done("agent-a", 1000.0 - 5 * HOUR),
    ]
    report = fleet_enrich.enrich([], events, now=1000.0, agents=["agent-a"], hours=1)

    assert report["rows_landed_per_hour"] == 1.0
    assert report["landed_per_agent"] == {"agent-a": 1.0}


# --- slices built on the collected report -----------------------------------


def test_lead_wait_details_carry_branch_and_sha():
    report = fleet_enrich.enrich([_wait_row()], [], now=NOW, agents=["agent-a"])

    details = report["lead_wait_details"]
    assert [d["id"] for d in details] == ["r-wait"]
    assert details[0]["branch"] == "feat/enrich"
    assert details[0]["sha"] == "abc1234def5"


def test_claimed_row_off_roster_is_an_orphan():
    rows = [{"id": "r1", "status": "claimed", "assignee": "ghost"}]
    report = fleet_enrich.enrich(rows, [], now=NOW, agents=["agent-a"])

    assert report["orphans"] == [
        {"id": "r1", "status": "claimed", "owner": "ghost", "reason": "unknown owner"}
    ]


def test_long_open_row_is_overdue():
    rows = [
        {"id": "r1", "status": "open", "assignee": "agent-a",
         "updated_at": NOW - 48 * HOUR},
    ]
    report = fleet_enrich.enrich(rows, [], now=NOW, agents=["agent-a"])

    assert [entry["id"] for entry in report["overdue_rows"]] == ["r1"]


# --- markdown rendering -----------------------------------------------------


def test_render_sections_lists_every_slice():
    rows = [
        _wait_row(),
        {"id": "b-overdue", "status": "open", "assignee": "agent-a",
         "updated_at": NOW - 48 * HOUR},
        {"id": "a-overdue", "status": "open", "assignee": "agent-a",
         "updated_at": NOW - 72 * HOUR},
        {"id": "z-orphan", "status": "claimed", "assignee": "ghost"},
        {"id": "a-orphan", "status": "claimed", "assignee": "ghost"},
        {"id": "r-done", "status": "landed", "assignee": "agent-a"},
    ]
    events = [
        _done("agent-a", NOW - 10 * MIN),
        {"t": NOW - 5 * MIN, "agent": "agent-b", "kind": "start"},
        {"t": NOW - 4 * MIN, "agent": "agent-b", "kind": "end"},
    ]
    report = fleet_enrich.enrich(rows, events, now=NOW, agents=["agent-a"])

    md = fleet_enrich.render_sections(report)

    for heading in fleet_enrich.SECTION_HEADINGS:
        assert heading in md
    assert md == fleet_enrich.render_sections(report)  # deterministic
    assert "overall: 0.5" in md
    assert "agent-a: 0.5" in md
    assert "r-wait" in md and "feat/enrich" in md and "abc1234def5" in md
    assert md.index("a-overdue") < md.index("b-overdue")
    assert md.index("a-orphan") < md.index("z-orphan")
    assert "agent-b" in md  # busy without a landed row


def test_render_sections_prints_none_for_empty_slices():
    report = fleet_enrich.enrich([], [], now=NOW, agents=[])
    md = fleet_enrich.render_sections(report)

    assert "- overall: 0" in _section(md, "## Landed per hour")
    for heading in (
        "## Landed per hour per agent",
        "## Waiting on the lead",
        "## Overdue rows",
        "## Orphan rows",
        "## Busy without landing",
    ):
        assert "none" in _section(md, heading)


def test_render_sections_tolerates_missing_input():
    md = fleet_enrich.render_sections(None)

    for heading in fleet_enrich.SECTION_HEADINGS:
        assert heading in md
