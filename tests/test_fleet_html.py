"""Tests for superleader.fleet_html."""

import html as _html

import pytest

from superleader import fleet_html


def test_render_returns_string():
    out = fleet_html.render({"rows": []})
    assert isinstance(out, str)
    assert "<!DOCTYPE html>" in out
    assert "<html" in out


def test_sections_present():
    report = {
        "assignments": {"agent-a": ["row-1"]},
        "lead_waits": ["row-2"],
        "idle_minutes": {"agent-a": 5},
        "rows_landed_per_hour": 2,
    }
    out = fleet_html.render(report)
    for heading in ("Who works on what", "What waits on the lead", "Idle minutes", "Rows landed per hour"):
        assert heading in out


def test_no_external_resources():
    report = {"rows": []}
    out = fleet_html.render(report)
    low = out.lower()
    assert "script src" not in low
    assert "link href" not in low
    assert "src=" not in low
    assert "href=" not in low


def test_dynamic_values_escaped():
    evil = "<script>alert(1)</script>"
    report = {
        "assignments": {evil: [evil]},
        "lead_waits": [evil],
        "idle_minutes": {evil: 1},
        "rows_landed_per_hour": evil,
    }
    out = fleet_html.render(report)
    assert _html.escape(evil, quote=True) in out
    assert evil not in out


def test_empty_report_renders_none():
    out = fleet_html.render({})
    assert out.count("none") >= 4


def test_deterministic():
    report = {"rows": [{"id": "r1", "assignee": "a", "status": "claimed"}]}
    assert fleet_html.render(report) == fleet_html.render(report)


def test_aliases():
    report = {}
    assert fleet_html.render_html(report) == fleet_html.render(report)
    assert fleet_html.html(report) == fleet_html.render(report)
    assert fleet_html.to_html(report) == fleet_html.render(report)


def test_list_rows():
    rows = [{"id": "r1", "assignee": "agent", "status": "claimed", "title": "t"}]
    out = fleet_html.render(rows)
    assert "agent" in out
    assert "r1" in out


def test_idle_from_events():
    events = [
        {"t": 0, "agent": "a", "kind": "idle"},
        {"t": 120, "agent": "a", "kind": "start"},
    ]
    out = fleet_html.render({"events": events, "now": 200})
    assert "a" in out
    assert "2" in out or "2.0" in out


def test_fleet_data_if_available():
    fd = pytest.importorskip("superleader.fleet_data")
    collect = getattr(fd, "collect", None)
    if collect is None:
        pytest.skip("no collect")
    try:
        report = collect([], [])
    except Exception:
        report = collect([], [], None)
    out = fleet_html.render(report)
    assert isinstance(out, str)
