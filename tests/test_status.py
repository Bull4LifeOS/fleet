import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import cli, status


def _row(rid, status="open", notes=None, assignee=None, claimed_by=None):
    r = {"id": rid, "status": status}
    if notes is not None:
        r["notes"] = notes
    if assignee is not None:
        r["assignee"] = assignee
    if claimed_by is not None:
        r["claimed_by"] = claimed_by
    return r


def test_counts():
    now = 1000
    rows = [
        _row("a", "open"),
        _row("b", "open"),
        _row("c", "claimed"),
    ]
    rep = status.report(rows, now)
    assert rep["counts"] == {"open": 2, "claimed": 1}


def test_ready_waiting_45_not_10():
    now = 1000
    rows = [
        _row("r45", "open", notes=[{"note": "READY b sha", "at": now - 45 * 60}]),
        _row("r10", "open", notes=[{"note": "READY b sha", "at": now - 10 * 60}]),
    ]
    rep = status.report(rows, now)
    assert [r["id"] for r in rep["ready_waiting"]] == ["r45"]
    # 10-minute one is not waiting
    assert "r10" not in [r["id"] for r in rep["ready_waiting"]]


def test_stale_claim():
    now = 1000
    rows = [
        _row("stale", "claimed", notes=[{"note": "WIP", "at": now - 90 * 60}], claimed_by="git1"),
    ]
    rep = status.report(rows, now)
    assert [r["id"] for r in rep["stale_claims"]] == ["stale"]


def test_no_work():
    now = 1000
    rows = [
        _row("r1", "open", assignee="a"),
    ]
    rep = status.report(rows, now, agents=["a", "b"])
    assert rep["no_work"] == ["b"]


def test_twelve_line_cap():
    now = 1000
    rows = []
    for i in range(20):
        rows.append(_row("r%d" % i, "open", notes=[{"note": "READY b sha", "at": now - 60 * 60}]))
    rep = status.report(rows, now)
    lines = status.text(rep).splitlines()
    assert len(lines) <= 12


def test_empty_case():
    now = 1000
    rep = status.report([], now)
    assert "nothing waits" in status.text(rep)


def test_cli_status(tmp_path, capsys):
    now = 1000
    rows = [_row("r1", "open", notes=[{"note": "READY b sha", "at": now - 45 * 60}])]
    p = tmp_path / "rows.json"
    p.write_text(json.dumps(rows))
    rc = cli.main(["status", "--rows", str(p), "--now", str(now)])
    out = capsys.readouterr()
    assert rc == 0
    assert "r1" in out.out


def test_events_shape():
    now = 1000
    rows = [
        {"id": "e1", "status": "open", "events": [
            {"by": "g", "at": now - 45 * 60, "data": {"note": "READY b sha"}},
        ]},
    ]
    rep = status.report(rows, now)
    assert [r["id"] for r in rep["ready_waiting"]] == ["e1"]


def test_text_ready_minutes():
    now = 1000
    rows = [_row("r1", "open", notes=[{"note": "READY b sha", "at": now - 45 * 60}])]
    rep = status.report(rows, now)
    assert "45" in status.text(rep)