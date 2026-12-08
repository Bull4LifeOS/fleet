"""Edge cases for superleader.fleet_data: messy real-world input must not
crash (or hang) a lead agent's report.

Bug-finding tests say so in their docstring. All tests are fast and use
no network; I/O failures are injected by monkeypatching.
"""

import json
import os
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import fleet_data


def _dumps(data):
    """Strict JSON dump: raises on inf/nan and non-serializable values."""
    return json.dumps(data, allow_nan=False)


def test_no_args_and_missing_inputs():
    for data in (
        fleet_data.collect(),
        fleet_data.collect(None, None),
        fleet_data.collect("", "", now=0),
        fleet_data.collect([], "/definitely/missing/events.json", now=0),
        fleet_data.collect(Path("/definitely/missing/rows.json"), [], now=0),
    ):
        assert data["rows"] == []
        assert data["events_count"] == 0
        assert data["assignments"] == {}
        assert data["idle_minutes"] == {}
        _dumps(data)


def test_wrong_top_level_types_and_iterables():
    """Bug found: generators/sets were treated as one bare row/event (and
    bytes paths as row ids), losing the real rows and breaking JSON."""
    rows = (r for r in [{"id": "r1", "status": "open", "assignee": "a"}])
    events = (e for e in [{"t": 0, "agent": "a", "kind": "row_done", "row": "r1"}])
    data = fleet_data.collect(rows, events, now=10)
    assert [r["id"] for r in data["rows"]] == ["r1"]
    assert data["events_count"] == 1
    assert data["rows_landed_per_hour"] == 1

    data = fleet_data.collect({"r2", "r1"}, [], now=0)
    assert {r["id"] for r in data["rows"]} == {"r1", "r2"}

    # Bytes are paths (like str), not single rows; scalars stay bare rows.
    assert fleet_data.collect(b"/definitely/missing/rows.json", [], now=0)["rows"] == []
    data = fleet_data.collect(123, 456, now=0)
    assert data["rows"] == [{"id": 123}]
    _dumps(data)


def test_unhashable_owner_and_agent_names():
    """Bug found: a list/dict owner (or event agent) crashed with
    ``TypeError: unhashable type`` when building the agent roster."""
    rows = [
        {"id": "r1", "assignee": ["a"]},
        {"id": "r2", "owner": {"n": 1}},
    ]
    events = [{"t": 0, "agent": {"x": 1}, "kind": "idle"}]
    data = fleet_data.collect(rows, events, now=0)
    assert "['a']" in data["agents"]
    assert "{'n': 1}" in data["agents"]
    assert "{'x': 1}" in data["agents"]
    assert set(data["assignments"]) == {"['a']", "{'n': 1}"}
    _dumps(data)


def test_explicit_agents_wrong_types():
    """Bug found: agents=[None] produced an agent literally named "None",
    and a generator of agents became one name with a memory address."""
    assert fleet_data.collect([], [], now=0, agents=["a", None, "b"])["agents"] == ["a", "b"]
    assert fleet_data.collect([], [], now=0, agents=(a for a in ["g", "h"]))["agents"] == ["g", "h"]
    assert fleet_data.collect([], [], now=0, agents=123)["agents"] == ["123"]
    assert fleet_data.collect([], [], now=0, agents={"a": 1})["agents"] == ["a"]
    assert fleet_data.collect([], [], now=0, agents=b"a,b")["agents"] == ["a", "b"]
    assert fleet_data.collect([], [], now=0, agents="a,,b,")["agents"] == ["a", "b"]


def test_huge_and_nonfinite_now_and_hours():
    """Bug found: now=10**400 (and hours likewise) crashed with
    OverflowError; inf/nan leaked into the report, breaking strict JSON."""
    for bad_now in (10**400, float("inf"), float("nan"), "inf", "nan", "1e999"):
        data = fleet_data.collect([], [], now=bad_now)
        assert data["now"] == 0.0
        _dumps(data)
    # A huge event timestamp must not crash the derived-now path either.
    data = fleet_data.collect([], [{"t": 10**400, "agent": "a", "kind": "row_done"}])
    assert data["now"] == 0.0
    assert data["rows_landed_per_hour"] == 1
    for bad_hours in (10**400, float("inf"), float("nan"), True, 0, -3, "soon"):
        data = fleet_data.collect([], [], now=0, hours=bad_hours)
        assert data["hours"] == 2.0
        _dumps(data)


def test_boundary_numeric_values_still_work():
    assert fleet_data.collect([], [], now=-1000)["now"] == -1000.0
    assert fleet_data.collect([], [], now=" 1000 ")["now"] == 1000.0
    assert fleet_data.collect([], [], now=0, hours="2.5")["hours"] == 2.5
    assert fleet_data.collect([], [], now=0, hours=0.25)["hours"] == 0.25
    # Numeric-string event times participate in the derived now.
    data = fleet_data.collect([], [{"t": "500", "agent": "a", "kind": "row_done"}])
    assert data["now"] == 500.0


def test_unhashable_and_nonstring_status():
    """Bug found: list/bytes/tuple statuses crashed status counting or
    put unhashable/non-JSON keys into ``counts`` (counts fell back to {})."""
    rows = [
        {"id": "r1", "status": ["open"]},
        {"id": "r2", "status": b"open"},
        {"id": "r3", "status": ("a", "b")},
        {"id": "r4", "status": 123},
    ]
    data = fleet_data.collect(rows, [], now=0)
    assert data["counts"] == {"['open']": 1, "open": 1, "('a', 'b')": 1, 123: 1}
    _dumps(data)


def test_bytes_and_exotic_values_stay_json_serializable():
    """Bug found: bytes rows/ids/owners and other exotic values made the
    report non-JSON-serializable despite the module promising otherwise."""
    data = fleet_data.collect(
        [b"abc", {"id": b"r9", "assignee": b"agent1", "status": b"open",
                  "tags": {"b", "a"}, "score": float("nan")}],
        [], now=0)
    assert data["rows"][0] == {"id": "abc"}
    assert data["rows"][1]["id"] == "r9"
    assert data["rows"][1]["assignee"] == "agent1"
    assert data["rows"][1]["tags"] == ["a", "b"]
    assert data["agents"] == ["agent1"]
    assert data["assignments"] == {"agent1": ["r9"]}
    _dumps(data)

    # A bare exotic object as a row becomes its text form.
    data = fleet_data.collect([object()], [], now=0)
    assert isinstance(data["rows"][0]["id"], str)
    _dumps(data)

    # Deeply nested and even cyclic bare rows terminate and serialize.
    deep = "leaf"
    for _ in range(50):
        deep = [deep]
    _dumps(fleet_data.collect([deep], [], now=0))
    cyclic = []
    cyclic.append(cyclic)
    _dumps(fleet_data.collect([cyclic], [], now=0))


def test_unicode_and_very_long_strings():
    title = "✓é漢字" * 20000  # 80k characters
    rows = [{"id": "r-✓", "status": "open", "assignee": "ågent", "title": title}]
    data = fleet_data.collect(rows, [], now=0)
    assert data["rows"][0]["title"] == title
    assert data["assignments"] == {"ågent": ["r-✓"]}
    assert data["agents"] == ["ågent"]
    _dumps(data)


def test_windows_style_nullbyte_and_missing_paths():
    for rows_arg, events_arg in (
        (r"C:\data\rows.json", r"C:\data\events.json"),
        ("bad\x00path.json", "bad\x00path.json"),
        (r"\\server\share\rows.json", None),
    ):
        data = fleet_data.collect(rows_arg, events_arg, now=0)
        assert data["rows"] == []
        assert data["events_count"] == 0


@pytest.mark.skipif(os.name != "posix", reason="backslash is a filename char only on POSIX")
def test_backslash_filename_on_disk(tmp_path):
    path = tmp_path / r"weird\name.json"
    path.write_text(json.dumps([{"id": "r1", "assignee": "a"}]), encoding="utf-8")
    data = fleet_data.collect(str(path), [], now=0)
    assert [r["id"] for r in data["rows"]] == ["r1"]


def test_bom_invalid_and_malformed_files(tmp_path):
    """Bug found: a UTF-8 BOM (typical of Windows editors) made the rows
    file unreadable. Invalid UTF-8 / malformed JSON degrade to empty."""
    bom_rows = tmp_path / "bom.json"
    bom_rows.write_bytes(
        b"\xef\xbb\xbf" + json.dumps({"rows": [{"id": "r1", "assignee": "a"}]}).encode())
    data = fleet_data.collect(str(bom_rows), [], now=0)
    assert [r["id"] for r in data["rows"]] == ["r1"]

    bad = tmp_path / "bad.json"
    bad.write_bytes(b"\xff\xfe[{\"id\": \"r1\"}]")
    assert fleet_data.collect(str(bad), [], now=0)["rows"] == []

    malformed = tmp_path / "malformed.json"
    malformed.write_text("{not json", encoding="utf-8")
    assert fleet_data.collect(str(malformed), str(malformed), now=0)["rows"] == []

    empty = tmp_path / "empty.json"
    empty.write_text("", encoding="utf-8")
    assert fleet_data.collect(str(empty), str(empty), now=0)["events_count"] == 0

    # A directory where a file was expected is just "no data".
    assert fleet_data.collect(str(tmp_path), str(tmp_path), now=0)["rows"] == []


def test_deeply_nested_json_files_do_not_crash(tmp_path):
    """Bug found: _read_json_path did not catch RecursionError, so a
    pathologically nested JSON file crashed the report."""
    deep = tmp_path / "deep.json"
    deep.write_text("[" * 30000 + "]" * 30000, encoding="utf-8")
    _dumps(fleet_data.collect(str(deep), [], now=0))
    _dumps(fleet_data.collect([], str(deep), now=0))


def test_jsonl_events_file_still_read(tmp_path):
    events_path = tmp_path / "events.jsonl"
    events_path.write_text(
        '{"t": 0, "agent": "a", "kind": "idle"}\n'
        '{"t": 600, "agent": "a", "kind": "start"}\n'
        '{"t": 700, "agent": "a", "kind": "row_done"}\n',
        encoding="utf-8")
    data = fleet_data.collect([], str(events_path), now=1000)
    assert data["events_count"] == 3
    assert data["idle_minutes"] == {"a": 10.0}
    assert data["rows_landed_per_hour"] == 1


def test_injected_io_failures_are_swallowed(tmp_path, monkeypatch):
    """Bug found: Path.exists raising (I/O error) crashed collect.
    Permission/open failures and a failing events.read degrade to empty."""
    rows_path = tmp_path / "rows.json"
    rows_path.write_text(json.dumps([{"id": "r1"}]), encoding="utf-8")

    def exists_boom(self):
        raise OSError("injected exists failure")

    monkeypatch.setattr(Path, "exists", exists_boom)
    data = fleet_data.collect(str(rows_path), str(rows_path), now=0)
    assert data["rows"] == []
    assert data["events_count"] == 0
    monkeypatch.undo()

    def open_boom(*args, **kwargs):
        raise PermissionError("injected open failure")

    monkeypatch.setattr("builtins.open", open_boom)
    data = fleet_data.collect(str(rows_path), str(rows_path), now=0)
    assert data["rows"] == []
    assert data["events_count"] == 0
    monkeypatch.undo()

    def read_boom(*args, **kwargs):
        raise RuntimeError("injected events.read failure")

    events_path = tmp_path / "events.jsonl"
    events_path.write_text('{"t": 0, "agent": "a", "kind": "row_done"}\n', encoding="utf-8")
    monkeypatch.setattr(fleet_data._events_mod, "read", read_boom)
    data = fleet_data.collect([], str(events_path), now=0)
    assert data["events_count"] == 0


def test_injected_meter_and_status_failures_are_swallowed(monkeypatch):
    """The module makes no subprocess/network calls; its meter/status
    collaborators failing must still yield a usable (degraded) report."""
    def boom(*args, **kwargs):
        raise RuntimeError("injected collaborator failure")

    rows = [{"id": "r1", "status": "open", "assignee": "a"}]
    events = [{"t": 0, "agent": "a", "kind": "row_done", "row": "r1"}]
    monkeypatch.setattr(fleet_data._meter_mod, "idle_minutes", boom)
    monkeypatch.setattr(fleet_data._meter_mod, "busy_no_gain", boom)
    data = fleet_data.collect(rows, events, now=10)
    assert data["idle_minutes"] == {}
    assert data["busy_agents"] == []
    assert data["rows_landed_per_hour"] == 1  # counted without the meter

    monkeypatch.setattr(fleet_data._status_mod, "report", boom)
    data = fleet_data.collect(rows, events, now=10)
    assert data["rows"] == rows
    assert data["counts"] == {}
    assert data["assignments"] == {"a": ["r1"]}
    _dumps(data)


def test_many_idle_events_stay_fast_and_exact():
    """Bug found (the 600s suite timeout): meter.idle_minutes scans
    forward from every idle event, so a long all-idle log is quadratic
    in fleet_data.collect. Long logs take the linear-time twin path."""
    n = 20000
    events = [{"t": i, "agent": "a", "kind": "idle"} for i in range(n)]
    start = time.monotonic()
    data = fleet_data.collect([], events, now=n)
    assert time.monotonic() - start < 10
    expected = n * (n + 1) / 2 / 60.0  # each idle runs to `now`
    assert data["idle_minutes"]["a"] == pytest.approx(expected, rel=1e-9)

    # Idles followed by one final start resolve to that start, in bulk.
    events = [{"t": i * 60, "agent": "a", "kind": "idle"} for i in range(1200)]
    events.append({"t": 120000, "agent": "a", "kind": "start"})
    data = fleet_data.collect([], events, now=120000)
    expected = sum((120000 - 60 * i) / 60.0 for i in range(1200))
    assert data["idle_minutes"]["a"] == pytest.approx(expected, rel=1e-9)


def test_one_bad_event_does_not_crash_the_report():
    """A malformed event degrades idle/busy (meter rejects the log) but
    the rest of the report — landed count, roster — survives."""
    events = [
        {"t": 0, "agent": "a", "kind": "row_done", "row": "r1"},
        "junk-not-a-dict",
        {"t": "soon", "agent": "a", "kind": "idle"},
    ]
    data = fleet_data.collect([], events, now=1000)
    assert data["rows_landed_per_hour"] == 1
    assert data["events_count"] == 3
    assert data["agents"] == ["a"]
    assert data["idle_minutes"] == {}
    _dumps(data)
