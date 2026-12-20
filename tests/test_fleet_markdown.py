import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_markdown


def _report():
    return {
        "assignments": {
            "agent-a": "row-1",
            "agent-b": ["row-2", "row-3"],
        },
        "lead_waits": [{"id": "row-9", "title": "needs approval"}],
        "idle_minutes": {"agent-a": 4.5, "agent-c": 0},
        "rows_landed_per_hour": 2.25,
    }


def test_headings_present():
    md = fleet_markdown.render(_report())
    for heading in (
        "## Who works on what",
        "## What waits on the lead",
        "## Idle minutes",
        "## Rows landed per hour",
    ):
        assert heading in md


def test_deterministic():
    a = fleet_markdown.render(_report())
    b = fleet_markdown.render(_report())
    assert a == b


def test_content():
    md = fleet_markdown.render(_report())
    assert "agent-a" in md
    assert "row-1" in md
    assert "row-9" in md
    assert "needs approval" in md
    assert "4.5" in md
    assert "2.25" in md


def test_aliases():
    md1 = fleet_markdown.render(_report())
    assert fleet_markdown.render_markdown(_report()) == md1
    assert fleet_markdown.markdown(_report()) == md1
    assert fleet_markdown.to_markdown(_report()) == md1


def test_empty():
    md = fleet_markdown.render({})
    assert "## Who works on what" in md
    assert "none" in md


def test_list_report():
    rows = [{"id": "r1", "assignee": "a", "status": "claimed"}]
    md = fleet_markdown.render(rows)
    assert "a" in md
    assert "r1" in md

