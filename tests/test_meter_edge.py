"""Edge-case hardening tests for superleader.meter.

The meter is the entry point for cost tracking, so one damaged usage record
must never abort the pass. These tests pin that a missing, empty or non-JSON
usage file is an empty log, a malformed record is skipped while the rest of
the log still counts, and bad numeric input (None, strings, booleans,
non-finite or out-of-range values) never raises.

The module does no network or subprocess work; the only file access is the
read-through of an event log, and the tests below check it leaves that file
untouched.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import events, meter


NOW = 1000.0


def _event(t, agent="a", kind="idle", row=None):
    return {"t": t, "agent": agent, "kind": kind, "row": row}


class ExplodingDict(dict):
    """A mapping whose field lookup raises, as a damaged log line might."""

    def get(self, key, default=None):
        raise RuntimeError("simulated damaged record")


class BrokenStr:
    """A hashable agent whose string conversion fails."""

    def __hash__(self):
        return 123


def test_none_empty_and_wrong_type_containers_are_an_empty_log():
    """None, empty containers and non-log scalars are no events, not a crash."""
    for value in (
        None, [], (), {}, "", b"junk", bytearray(b"x"), 42, 3.5, True, object()
    ):
        assert meter.idle_minutes(value, NOW) == {}
        assert meter.busy_no_gain(value, NOW) == []
        assert meter.summary(value, NOW) == []


def test_missing_empty_and_non_json_usage_files_are_an_empty_log(tmp_path):
    """Missing, empty and malformed files read as no usage, without raising."""
    missing = tmp_path / "missing.jsonl"
    empty = tmp_path / "empty.jsonl"
    empty.write_text("", encoding="utf-8")
    junk_text = "not json\n[]\n12\n\"text\"\n{\"t\": }\n"
    junk = tmp_path / "junk.jsonl"
    junk.write_text(junk_text, encoding="utf-8")

    for path in (missing, str(missing), empty, str(empty), junk, str(junk)):
        assert meter.idle_minutes(path, NOW) == {}
        assert meter.busy_no_gain(path, NOW) == []
        assert meter.summary(path, NOW) == []

    assert not missing.exists()
    assert empty.read_text(encoding="utf-8") == ""
    assert junk.read_text(encoding="utf-8") == junk_text
    assert sorted(p.name for p in tmp_path.iterdir()) == ["empty.jsonl", "junk.jsonl"]


def test_valid_usage_file_reads_like_an_event_list(tmp_path):
    """A real log path and its events produce the same meters; reading writes nothing."""
    path = tmp_path / "events.jsonl"
    events.append(path, "idle", "a", t=0)
    events.append(path, "start", "a", t=600)
    before = path.read_bytes()

    loaded = events.read(path)
    assert meter.idle_minutes(path, NOW) == meter.idle_minutes(loaded, NOW) == {"a": 10.0}
    assert meter.busy_no_gain(path, NOW) == meter.busy_no_gain(loaded, NOW) == ["a"]
    assert meter.summary(path, NOW) == meter.summary(loaded, NOW)
    assert path.read_bytes() == before


def test_malformed_records_are_skipped_and_the_pass_continues():
    """Bad timestamps and agents are skipped; the valid idle still resolves."""
    log = [
        _event(None, agent="b"),
        _event("soon", agent="b"),
        _event(0, agent=["unhashable"]),
        _event(float("nan"), agent="b"),
        _event(10 ** 400, agent="b"),
        _event(0, agent="a"),
        _event("bad", agent="a", kind="start"),
        _event(60, agent="a", kind="start"),
    ]
    assert meter.idle_minutes(log, 600) == {"a": 1.0}


def test_damaged_record_whose_get_raises_is_skipped():
    """A mapping that raises on lookup is one bad record, not a failed pass."""
    log = [
        ExplodingDict(t=0, agent="x", kind="idle"),
        _event(0, agent="a"),
        _event(60, agent="a", kind="start"),
    ]
    assert meter.idle_minutes(log, 600) == {"a": 1.0}
    assert meter.busy_no_gain(log, 600) == ["a"]
    assert meter.summary(log, 600) == ["a: idle 1m, rows 0"]


def test_busy_no_gain_skips_bad_times_and_unusable_agents():
    """A bad record is skipped while a valid busy agent still reports."""
    log = [
        _event(None, agent="x", kind="start"),
        _event("soon", agent="x", kind="start"),
        _event(float("nan"), agent="x", kind="start"),
        _event(float("inf"), agent="x", kind="start"),
        _event(10 ** 400, agent="x", kind="start"),
        _event(NOW - 100, agent=["unhashable"], kind="start"),
        _event(NOW - 100, agent={"x": 1}, kind="start"),
        _event(NOW - 100, agent="a", kind="start"),
    ]
    assert meter.busy_no_gain(log, NOW) == ["a"]


def test_bad_now_numeric_inputs_do_not_raise():
    """None, strings, bools, non-finite and huge values are rejected, not raised."""
    closed = [_event(0), _event(60, kind="start")]
    open_idle = [_event(0)]
    busy = [_event(0, kind="start")]

    for bad_now in (
        None, "soon", "", float("nan"), float("inf"), float("-inf"),
        10 ** 400, True, complex(1, 0),
    ):
        # A closed idle/start interval needs no ``now``.
        assert meter.idle_minutes(closed, bad_now) == {"a": 1.0}
        # An open idle cannot be measured against a bad ``now``.
        assert meter.idle_minutes(open_idle, bad_now) == {}
        assert meter.busy_no_gain(busy, bad_now) == []
        assert meter.summary(closed, bad_now) == ["a: idle 1m, rows 0"]


def test_bad_or_out_of_range_hours_fall_back_to_the_default_window():
    """Invalid and non-positive windows use the documented 2-hour default."""
    log = [_event(NOW - 100, kind="start")]
    for bad_hours in (
        None, "soon", "", float("nan"), float("inf"), float("-inf"),
        10 ** 400, True, complex(1, 0), 0, -3, -0.0,
    ):
        assert meter.busy_no_gain(log, NOW, hours=bad_hours) == ["a"]


def test_boundary_numbers_overflow_and_negative_durations_are_safe():
    """Numeric strings are rejected, overflows skipped, negative gaps clamp."""
    # A numeric string is not a timestamp.
    assert meter.idle_minutes([_event("0"), _event(60, kind="start")], 600) == {}
    # An out-of-range start is skipped, so the idle stays open to ``now``.
    assert meter.idle_minutes([_event(0), _event(10 ** 400, kind="start")], 600) == {"a": 10.0}
    # A finite difference can overflow to infinity; that record is skipped.
    assert meter.idle_minutes([_event(1e308), _event(-1e308, kind="start")], 0) == {}
    # A start before the idle is a zero-length, never a negative, idle.
    assert meter.idle_minutes([_event(100), _event(0, kind="start")], NOW) == {"a": 0.0}
    # A numeric string for ``now`` is rejected, same as any other bad now.
    assert meter.idle_minutes([_event(0)], "600") == {}
    assert math.isfinite(meter.idle_minutes([_event(0), _event(60, kind="start")], "600")["a"])


def test_summary_skips_malformed_records_but_counts_valid_rows():
    """Junk agents and bad times are skipped; valid rows still sum and sort."""
    log = [
        _event(0, agent="a"),
        _event(60, agent="a", kind="start"),
        _event(0, agent="a", kind="row_done", row="r1"),
        _event("soon", agent="b"),
        _event(0, agent="b", kind="row_done", row="r2"),
        {"agent": "c", "kind": "row_done", "row": "r3"},
        _event(0, agent=["unhashable"], kind="row_done"),
        {"kind": "start"},
    ]
    assert meter.summary(log, NOW) == [
        "a: idle 1m, rows 1",
        "b: idle 0m, rows 1",
        "c: idle 0m, rows 1",
    ]


def test_unusual_agents_do_not_crash_summary_or_sorting():
    """Mixed agent types and a broken ``__str__`` must not sink the whole line."""
    broken = BrokenStr()
    log = [
        _event(NOW - 100, agent="a", kind="start"),
        _event(NOW - 100, agent=2, kind="start"),
        _event(NOW - 100, agent=broken, kind="start"),
    ]
    busy = meter.busy_no_gain(log, NOW)
    assert set(busy) == {"a", 2, broken}
    assert busy == sorted(busy, key=str)
    lines = meter.summary(log, NOW)
    assert len(lines) == 3
    assert "a: idle 0m, rows 0" in lines


def test_meter_never_creates_or_modifies_a_usage_file(tmp_path):
    """Reading and malformed input leave every usage file exactly as found."""
    empty = tmp_path / "empty.jsonl"
    empty.write_text("", encoding="utf-8")
    junk = tmp_path / "junk.jsonl"
    junk.write_text("not json\n", encoding="utf-8")
    missing = tmp_path / "missing.jsonl"

    def snapshot(path):
        stat = path.stat()
        return (stat.st_mtime_ns, stat.st_size, path.read_bytes())

    before = {p: snapshot(p) for p in (empty, junk)}

    for path in (empty, junk, missing, str(empty), str(junk), str(missing)):
        meter.idle_minutes(path, NOW)
        meter.busy_no_gain(path, NOW)
        meter.summary(path, NOW)

    assert all(snapshot(p) == before[p] for p in before)
    assert not missing.exists()
    assert sorted(p.name for p in tmp_path.iterdir()) == ["empty.jsonl", "junk.jsonl"]
