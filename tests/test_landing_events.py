"""Tests for superleader.landing_events.

No network is used: the record tests feed result dicts straight to the
recorder, and the pass tests build temp git repos exactly as
tests/test_landing_process.py does.
"""

import subprocess
import time
from pathlib import Path

import pytest

pytest.importorskip("superleader.landing_queue")
pytest.importorskip("superleader.landing_merge")
pytest.importorskip("superleader.landing_runner")
pytest.importorskip("superleader.landing_decide")

from superleader import (  # noqa: E402 - imported after the importorskip checks
    events,
<<<<<<< HEAD
    fleet_data,
    fleet_rate,
=======
>>>>>>> origin/main
    landing_events,
    landing_process,
    landing_queue,
)


AGENT = "agent-a"
PASSING_TEST = "def test_ok():\n    assert True\n"
FAILING_TEST = "def test_bad():\n    assert 1 == 2\n"


def _git(cwd, *args):
    return subprocess.run(
        ["git", "-C", str(cwd), *args], capture_output=True, text=True, check=True
    )


def _head(cwd, ref="HEAD"):
    return _git(cwd, "rev-parse", ref).stdout.strip()


def _commit_all(cwd, message):
    _git(cwd, "add", ".")
    _git(cwd, "commit", "-q", "-m", message)


def _init_repo(tmp_path):
    """Create a repo on main with one base commit."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t\u0040example.com")
    _git(repo, "config", "user.name", "t")
    (repo / "README.md").write_text("base\n")
    _commit_all(repo, "base")
    return repo


def _make_row(repo, tmp_path, row_id, files):
    """Create a worktree on a fresh row branch holding *files*; return (wt, sha)."""
    branch = "row/%s" % row_id
    wt = tmp_path / ("wt-%s" % row_id)
    _git(repo, "worktree", "add", "-q", "-b", branch, str(wt), "main")
    _git(wt, "config", "user.email", "t\u0040example.com")
    _git(wt, "config", "user.name", "t")
    for name, text in files.items():
        path = wt / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    _commit_all(wt, "row %s" % row_id)
    return wt, _head(wt)


def _queue(qpath, row_id, wt, sha, notes=None):
    """Enqueue one row; by default with SEEN-before-READY notes naming *sha*."""
    if notes is None:
        notes = [
            {"note": "SEEN: checked"},
            {"note": "READY row/%s %s" % (row_id, sha)},
        ]
    return landing_queue.enqueue(
        qpath,
        row=row_id,
        branch="row/%s" % row_id,
        worktree=str(wt),
        status="queued",
        sha=sha,
        notes=notes,
    )


def _clean(cwd):
    return _git(cwd, "status", "--porcelain").stdout.strip() == ""


class _Board:
    """Fake board recording every note posted to it."""

    def __init__(self):
        self.calls = []

    def note(self, row_id, text):
        self.calls.append((row_id, text))
        return {"ok": True}


def test_landed_writes_row_done_event(tmp_path):
    path = tmp_path / "events.jsonl"
    results = [{"row": "r1", "status": "landed", "reason": "landed"}]

    counts = landing_events.record_results(results, path, AGENT, now=1000.0)

    assert counts == {"row_done": 1, "note": 0}
    assert events.read(path) == [
        {"t": 1000.0, "agent": AGENT, "kind": "row_done", "row": "r1"}
    ]


def test_note_events_carry_outcome_and_reason(tmp_path):
    path = tmp_path / "events.jsonl"
    results = [
        {"row": "r1", "status": "send_back", "reason": "FIX: test_a.py::test_a"},
        {"row": "r2", "status": "conflict", "reason": "merge conflict in f.py"},
    ]

    counts = landing_events.record_results(results, path, AGENT, now=1000.0)

    assert counts == {"row_done": 0, "note": 2}
    assert events.read(path) == [
        {"t": 1000.0, "agent": AGENT, "kind": "note", "row": "r1",
         "outcome": "send_back", "reason": "FIX: test_a.py::test_a"},
        {"t": 1000.0, "agent": AGENT, "kind": "note", "row": "r2",
         "outcome": "conflict", "reason": "merge conflict in f.py"},
    ]


def test_hold_and_error_write_note_events(tmp_path):
    path = tmp_path / "events.jsonl"
    results = [
        {"row": "r1", "status": "hold", "reason": "SEEN missing"},
        {"row": "r2", "status": "error", "reason": "tests failed"},
    ]

    counts = landing_events.record_results(results, path, AGENT, now=1000.0)

    assert counts == {"row_done": 0, "note": 2}
    logged = events.read(path)
    assert [e["outcome"] for e in logged] == ["hold", "error"]
    assert [e["reason"] for e in logged] == ["SEEN missing", "tests failed"]


def test_rowresult_dicts_are_recorded(tmp_path):
    path = tmp_path / "events.jsonl"
    results = [
        landing_process.RowResult(status="landed", row="r2", reason="landed"),
        landing_process.RowResult(status="send_back", row="r3", reason="FIX: x"),
    ]

    counts = landing_events.record_results(results, path, AGENT, now=1000.0)

    assert counts == {"row_done": 1, "note": 1}
    logged = events.read(path)
    assert [(e["kind"], e["row"]) for e in logged] == [("row_done", "r2"), ("note", "r3")]


def test_no_events_path_writes_nothing(tmp_path):
    path = tmp_path / "events.jsonl"
    results = [{"row": "r1", "status": "landed"}]

    assert landing_events.record_results(results, None, AGENT) == {"row_done": 0, "note": 0}
    assert landing_events.record_results(results, "", AGENT) == {"row_done": 0, "note": 0}
    assert not path.exists()

    qpath = tmp_path / "queue.json"
    qpath.write_text("[]\n")
    _, counts = landing_events.process_and_record(qpath, tmp_path, AGENT)
    assert counts == {"row_done": 0, "note": 0}
    assert not path.exists()


def test_result_without_row_id_is_skipped(tmp_path):
    path = tmp_path / "events.jsonl"
    results = [
        {"status": "landed", "reason": "landed"},
        {"row": "", "status": "send_back", "reason": "FIX: x"},
        {"status": "error", "reason": "boom"},
    ]

    counts = landing_events.record_results(results, path, AGENT, now=1000.0)

    assert counts == {"row_done": 0, "note": 0}
    assert events.read(path) == []


def test_row_id_alias_is_recorded(tmp_path):
    path = tmp_path / "events.jsonl"

    counts = landing_events.record_results(
        [{"row_id": "r9", "status": "landed"}], path, AGENT, now=1000.0
    )

    assert counts == {"row_done": 1, "note": 0}
    assert events.read(path) == [
        {"t": 1000.0, "agent": AGENT, "kind": "row_done", "row": "r9"}
    ]


def test_outcome_alias_names_the_same_result(tmp_path):
    path = tmp_path / "events.jsonl"

    counts = landing_events.record_results(
        [{"row": "r8", "outcome": "Landed"}], path, AGENT, now=1000.0
    )

    assert counts == {"row_done": 1, "note": 0}
    assert events.read(path) == [
        {"t": 1000.0, "agent": AGENT, "kind": "row_done", "row": "r8"}
    ]


def test_note_without_a_reason_records_an_empty_reason(tmp_path):
    path = tmp_path / "events.jsonl"

    counts = landing_events.record_results(
        [{"row": "r7", "status": "hold"}], path, AGENT, now=1000.0
    )

    assert counts == {"row_done": 0, "note": 1}
    assert events.read(path) == [
        {"t": 1000.0, "agent": AGENT, "kind": "note", "row": "r7",
         "outcome": "hold", "reason": ""}
    ]


def test_junk_rows_are_skipped(tmp_path):
    path = tmp_path / "events.jsonl"
    results = ["not-a-dict", 5, None, {"row": "r6", "status": "landed"}]

    counts = landing_events.record_results(results, path, AGENT, now=1000.0)

    assert counts == {"row_done": 1, "note": 0}
    assert [e["row"] for e in events.read(path)] == ["r6"]


def test_none_results_writes_nothing(tmp_path):
    path = tmp_path / "events.jsonl"

    assert landing_events.record_results(None, path, AGENT) == {"row_done": 0, "note": 0}
    assert not path.exists()


def test_timestamps_pinned_by_now(tmp_path):
    path = tmp_path / "events.jsonl"
    results = [
        {"row": "r1", "status": "landed"},
        {"row": "r2", "status": "hold", "reason": "SEEN missing"},
    ]

    counts = landing_events.record_results(results, path, AGENT, now=42.5)

    assert counts == {"row_done": 1, "note": 1}
    assert [e["t"] for e in events.read(path)] == [42.5, 42.5]

    # Without now the log still gets a real, current timestamp.
    other = tmp_path / "live.jsonl"
    landing_events.record_results(
        [{"row": "r3", "status": "landed"}], other, AGENT
    )
    stamped = events.read(other)[0]["t"]
    assert isinstance(stamped, float)
    assert stamped >= time.time() - 60


def test_existing_events_are_kept(tmp_path):
    path = tmp_path / "events.jsonl"
    events.append(path, "start", AGENT, row="r0", t=1.0)

    counts = landing_events.record_results(
        [{"row": "r1", "status": "landed"}], path, AGENT, now=2.0
    )

    assert counts == {"row_done": 1, "note": 0}
    logged = events.read(path)
    assert [e["kind"] for e in logged] == ["start", "row_done"]


def test_process_and_record_empty_queue_touches_nothing(tmp_path):
    repo = _init_repo(tmp_path)
    qpath = tmp_path / "queue.json"
    qpath.write_text("[]\n")
    before = qpath.read_bytes()
    main_before = _head(repo)
    elog = tmp_path / "events.jsonl"

    result, counts = landing_events.process_and_record(
        qpath, repo, AGENT, events_path=elog
    )

    assert counts == {"row_done": 0, "note": 0}
    assert result.results == []
    assert result.counts["total"] == 0
    assert qpath.read_bytes() == before
    assert _head(repo) == main_before
    assert _clean(repo)
    assert not elog.exists()

    # A missing queue file is an empty queue: nothing is created anywhere.
    missing = tmp_path / "missing.json"
    result2, counts2 = landing_events.process_and_record(
        missing, repo, AGENT, events_path=elog
    )

    assert counts2 == {"row_done": 0, "note": 0}
    assert result2.counts["total"] == 0
    assert not missing.exists()
    assert not elog.exists()


def test_process_and_record_records_a_landed_row(tmp_path):
    repo = _init_repo(tmp_path)
    wt, sha = _make_row(repo, tmp_path, "r1", {"test_ok.py": PASSING_TEST})
    # Advance main with a non-conflicting change landing must merge in first.
    (repo / "main.txt").write_text("main work\n")
    _commit_all(repo, "main work")
    qpath = tmp_path / "queue.json"
    _queue(qpath, "r1", wt, sha)
    elog = tmp_path / "events.jsonl"

    result, counts = landing_events.process_and_record(
        qpath, repo, AGENT, events_path=elog
    )

    assert result.counts["landed"] == 1
    assert counts == {"row_done": 1, "note": 0}
    logged = events.read(elog)
    assert len(logged) == 1
    event = logged[0]
    assert event["kind"] == "row_done"
    assert event["agent"] == AGENT
    assert event["row"] == "r1"
    assert isinstance(event["t"], float)
    # The row really landed into main.
    assert (repo / "test_ok.py").exists()
    assert (repo / "main.txt").exists()
    assert landing_queue.list(qpath) == []


def test_process_and_record_records_a_sent_back_row(tmp_path):
    repo = _init_repo(tmp_path)
    wt, sha = _make_row(repo, tmp_path, "r2", {"test_bad.py": FAILING_TEST})
    qpath = tmp_path / "queue.json"
    _queue(qpath, "r2", wt, sha)
    elog = tmp_path / "events.jsonl"

    result, counts = landing_events.process_and_record(
        qpath, repo, AGENT, board=_Board(), events_path=elog
    )

    assert result.counts["send_back"] == 1
    assert counts == {"row_done": 0, "note": 1}
    logged = events.read(elog)
    assert len(logged) == 1
    event = logged[0]
    assert event["kind"] == "note"
    assert event["agent"] == AGENT
    assert event["row"] == "r2"
    assert event["outcome"] == "send_back"
    assert "test_bad.py::test_bad" in event["reason"]


def test_fleet_views_read_the_recorded_log(tmp_path):
    repo = _init_repo(tmp_path)
    wt, sha = _make_row(repo, tmp_path, "r1", {"test_ok.py": PASSING_TEST})
    qpath = tmp_path / "queue.json"
    _queue(qpath, "r1", wt, sha)
    elog = tmp_path / "events.jsonl"

    landing_events.process_and_record(qpath, repo, AGENT, events_path=elog)

    logged = events.read(elog)
    assert len(logged) == 1
    now = logged[0]["t"] + 1
<<<<<<< HEAD
    # The recorded log reads back through the fleet views: the agent is on
    # the roster, has no idle minutes, and landed one row.
    rep = fleet_data.collect([], logged, now=now)
    assert rep["agents"] == [AGENT]
    assert rep["idle_minutes"] == {}
    assert rep["rows_landed_per_hour"] == 1
    assert fleet_rate.landed_per_hour(elog, now, hours=1) == 1.0
    assert fleet_rate.per_agent(elog, now, hours=1) == {AGENT: 1.0}
=======
    assert meter.summary(logged, now) == ["%s: idle 0m, rows 1" % AGENT]
    # The windowed-rate reader that also read this log was retired on
    # 2026-12-19 by row A-fleet-rate-retire, so only the meter view is pinned
    # here; the log this test writes is still the one a fleet view reads.
>>>>>>> origin/main
