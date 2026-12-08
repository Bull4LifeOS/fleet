"""Edge-case tests for superleader.fleet_rate public functions.

Pins behaviour on empty/missing input, wrong types, unicode and long
strings, Windows-style paths, injected I/O failures, and boundary
values. Every fake iterable/generator here is finite and every string
is modest, no test sleeps or touches the network, so the file runs in
well under a second and can never hang the suite. Tests that found a
bug in ``fleet_rate`` say so in their docstring.
"""

import os
import pathlib

from superleader import events, fleet_rate

NOW = 7200.0  # default 2h window is [0, 7200]


def _done(agent, t, row="r1"):
    return {"t": t, "agent": agent, "kind": "row_done", "row": row}


def test_missing_and_empty_inputs_give_zero(tmp_path):
    """Empty containers and missing paths are an empty log, not a crash."""
    missing = tmp_path / "nope.jsonl"
    for value in (None, [], (), {}, "", missing, str(missing), tmp_path):
        assert fleet_rate.landed_per_hour(value, NOW) == 0.0
        assert fleet_rate.per_agent(value, NOW) == {}


def test_wrong_type_containers_give_zero():
    """Non-iterable, scalar, bytes, and single-dict inputs count nothing."""
    single = _done("a", NOW - 10)
    for value in (42, 3.14, True, b"not a log", bytearray(b"x"), single, object()):
        assert fleet_rate.landed_per_hour(value, NOW) == 0.0
        assert fleet_rate.per_agent(value, NOW) == {}
    # A finite generator of events is a supported container and works.
    def finite():
        yield _done("a", NOW - 10)
        yield _done("b", NOW - 20)

    assert fleet_rate.landed_per_hour(finite(), NOW) == 1.0
    assert fleet_rate.per_agent(finite(), NOW) == {"a": 0.5, "b": 0.5}


def test_iterable_failure_is_an_empty_log():
    """Bug found: an iterable raising mid-iteration (not TypeError) crashed.

    ``_load_events`` caught only ``TypeError`` from ``list(events)``, so a
    generator (or ``__iter__``) raising ``RuntimeError``/``ValueError``
    propagated out of both public functions. A damaged log is now an
    empty log, matching the path branch.
    """
    def raising_gen():
        yield _done("a", NOW - 10)
        raise RuntimeError("boom")

    def raising_value_gen():
        yield _done("a", NOW - 10)
        raise ValueError("boom")

    class EvilIterable:
        def __iter__(self):
            raise RuntimeError("boom")

    for value in (raising_gen(), raising_value_gen(), EvilIterable()):
        assert fleet_rate.landed_per_hour(value, NOW) == 0.0
        assert fleet_rate.per_agent(value, NOW) == {}


def test_wrong_type_scalars_give_zero():
    """Complex/list/dict/bytes scalars for ``now``/``hours``/``t`` are invalid."""
    ev = [_done("a", NOW - 10)]
    bad_events = [
        [_done("a", complex(NOW - 10, 0))],
        [{"t": b"7190", "agent": "a", "kind": "row_done"}],
        [{"t": [NOW - 10], "agent": "a", "kind": b"row_done"}],
    ]
    for events_in in bad_events:
        assert fleet_rate.landed_per_hour(events_in, NOW) == 0.0
        assert fleet_rate.per_agent(events_in, NOW) == {}
    for now, hours in [
        (complex(NOW, 0), 2),
        ([NOW], 2),
        ({"now": NOW}, 2),
        (NOW, complex(2, 0)),
        (NOW, [2]),
        (NOW, b"2"),
    ]:
        assert fleet_rate.landed_per_hour(ev, now, hours=hours) == 0.0
        assert fleet_rate.per_agent(ev, now, hours=hours) == {}


def test_broken_float_subclasses_are_invalid():
    """Bug found: ``__float__`` raising RuntimeError crashed ``_finite_number``.

    It caught only TypeError/ValueError/OverflowError from ``float()``,
    so an int/float subclass whose ``__float__`` raises anything else
    crashed as ``now``, ``hours``, or an event timestamp.
    """
    class BrokenFloat(int):
        def __float__(self):
            raise RuntimeError("boom")

    ev = [_done("a", NOW - 10)]
    assert fleet_rate.landed_per_hour(ev, BrokenFloat(7200)) == 0.0
    assert fleet_rate.landed_per_hour(ev, NOW, hours=BrokenFloat(2)) == 0.0
    assert fleet_rate.per_agent(ev, NOW, hours=BrokenFloat(2)) == {}
    # As a timestamp it is ignored; the valid row still counts.
    mixed = [_done("a", BrokenFloat(7190)), _done("a", NOW - 10)]
    assert fleet_rate.landed_per_hour(mixed, NOW) == 0.5
    assert fleet_rate.per_agent(mixed, NOW) == {"a": 0.5}


def test_inconsistent_float_hours_uses_validated_value():
    """Bug found: public functions re-converted ``hours`` after validation.

    A numeric subclass whose second ``float()`` returned 0 crashed with
    ZeroDivisionError (or inf silently divided). The validated float
    from the shared window check is now divided by directly.
    """
    class FlipFloat(int):
        def __init__(self, value):
            super().__init__()
            self.calls = 0

        def __float__(self):
            self.calls += 1
            return 2.0 if self.calls == 1 else 0.0

    ev = [_done("a", NOW - 10)]
    assert fleet_rate.landed_per_hour(ev, NOW, hours=FlipFloat(2)) == 0.5
    assert fleet_rate.per_agent(ev, NOW, hours=FlipFloat(2)) == {"a": 0.5}


def test_damaged_event_dict_is_skipped_not_fatal():
    """Bug found: a dict whose ``get`` raises crashed the whole count.

    ``event.get(...)`` was called unguarded, so one damaged event lost
    the entire report. Such an event is now skipped and valid rows
    around it still count.
    """
    class EvilDict(dict):
        def get(self, key, default=None):
            raise RuntimeError("boom")

    ev = [EvilDict(_done("x", NOW - 10)), _done("a", NOW - 10)]
    assert fleet_rate.landed_per_hour(ev, NOW) == 0.5
    assert fleet_rate.per_agent(ev, NOW) == {"a": 0.5}


def test_evil_and_unhashable_agents_do_not_crash():
    """Bug found: agent hashing/equality raising RuntimeError crashed.

    Only ``TypeError`` from ``hash(agent)`` was caught, and dict
    insertion could also raise via ``__eq__``. Now such a row counts
    toward the total (like an unhashable agent) but gets no per-agent
    entry, while well-behaved agents still report.
    """
    class EvilHash:
        def __hash__(self):
            raise RuntimeError("boom")

    class EvilEq:
        def __hash__(self):
            return 999

        def __eq__(self, other):
            raise RuntimeError("boom")

    ev = [_done(EvilHash(), NOW - 10), _done(["unhashable"], NOW - 10),
          _done("a", NOW - 10)]
    assert fleet_rate.landed_per_hour(ev, NOW) == 1.5
    assert fleet_rate.per_agent(ev, NOW) == {"a": 0.5}

    ev_eq = [_done(EvilEq(), NOW - 10), _done(EvilEq(), NOW - 10)]
    assert fleet_rate.landed_per_hour(ev_eq, NOW) == 1.0
    result = fleet_rate.per_agent(ev_eq, NOW)
    assert len(result) == 1
    assert list(result.values()) == [0.5]


def test_agent_with_broken_str_still_reports():
    """Bug found: ``per_agent`` sorted agents with ``str(agent)`` unguarded.

    An agent whose ``__str__`` raises crashed the sort. Such an agent
    now sorts by an empty key and still appears in the result.
    """
    class EvilStr:
        def __hash__(self):
            return 123

        def __str__(self):
            raise RuntimeError("boom")

        __repr__ = __str__

    evil = EvilStr()
    ev = [_done(evil, NOW - 10), _done("a", NOW - 10)]
    assert fleet_rate.landed_per_hour(ev, NOW) == 1.0
    result = fleet_rate.per_agent(ev, NOW)
    assert len(result) == 2
    assert result[evil] == 0.5
    assert result["a"] == 0.5


def test_unicode_and_very_long_strings():
    """Unicode agents survive in memory and on disk; long strings are safe."""
    agent = "αβγ-🎉-é"
    ev = [_done(agent, NOW - 10), _done(agent, NOW - 20)]
    assert fleet_rate.per_agent(ev, NOW) == {agent: 1.0}

    long_agent = "x" * 10000
    ev_long = [
        _done(long_agent, NOW - 10),
        {"t": NOW - 10, "agent": "a", "kind": "row_done" + "x" * 10000},
    ]
    result = fleet_rate.per_agent(ev_long, NOW)
    assert list(result) == [long_agent]
    assert fleet_rate.landed_per_hour(ev_long, NOW) == 0.5
    # A very long missing path is just a missing file.
    assert fleet_rate.landed_per_hour("x" * 5000 + "/nope.jsonl", NOW) == 0.0
    assert fleet_rate.per_agent("x" * 5000 + "/nope.jsonl", NOW) == {}


def test_unicode_agent_round_trips_through_a_file(tmp_path):
    """A unicode agent written by events.append is read back unchanged."""
    path = tmp_path / "events.jsonl"
    events.append(path, "row_done", "αβγ-🎉", row="r-ü", t=NOW - 10)
    assert fleet_rate.per_agent(path, NOW) == {"αβγ-🎉": 0.5}
    assert fleet_rate.landed_per_hour(path, NOW) == 0.5


def test_windows_style_paths(tmp_path, monkeypatch):
    """Windows paths and backslash names never crash; existing files read."""
    for value in (
        r"C:\data\events.jsonl",
        pathlib.PureWindowsPath(r"C:\data\events.jsonl"),
        "events\x00.jsonl",
    ):
        assert fleet_rate.landed_per_hour(value, NOW) == 0.0
        assert fleet_rate.per_agent(value, NOW) == {}

    class EvilPath(os.PathLike):
        def __fspath__(self):
            raise RuntimeError("boom")

    class OddPath(os.PathLike):
        def __fspath__(self):
            return None

    for value in (EvilPath(), OddPath()):
        assert fleet_rate.landed_per_hour(value, NOW) == 0.0
        assert fleet_rate.per_agent(value, NOW) == {}

    # A backslash is an ordinary filename character here; a file with
    # that literal name is found through either path object or string.
    monkeypatch.chdir(tmp_path)
    local = pathlib.Path(r"sub\events.jsonl")
    events.append(local, "row_done", "a", row="r1", t=NOW - 10)
    assert fleet_rate.landed_per_hour(local, NOW) == 0.5
    assert fleet_rate.landed_per_hour(r"sub\events.jsonl", NOW) == 0.5


def test_injected_read_failure_is_an_empty_log(monkeypatch):
    """Any failure of the delegated events.read yields 0.0 / {} (faked)."""
    def raising(exc):
        def fake(path, since=None):
            raise exc
        return fake

    for exc in (OSError("io"), RuntimeError("boom"),
                UnicodeDecodeError("utf-8", b"\xff", 0, 1, "bad")):
        monkeypatch.setattr(fleet_rate._events_mod, "read", raising(exc))
        assert fleet_rate.landed_per_hour("/anywhere.jsonl", NOW) == 0.0
        assert fleet_rate.per_agent("/anywhere.jsonl", NOW) == {}

    def gen_fake(path, since=None):
        yield _done("a", NOW - 10)
        raise RuntimeError("mid-read boom")

    monkeypatch.setattr(fleet_rate._events_mod, "read", gen_fake)
    assert fleet_rate.landed_per_hour("/anywhere.jsonl", NOW) == 0.0

    for returned in (None, 42):
        monkeypatch.setattr(
            fleet_rate._events_mod, "read",
            lambda path, since=None, r=returned: r)
        assert fleet_rate.landed_per_hour("/anywhere.jsonl", NOW) == 0.0
        assert fleet_rate.per_agent("/anywhere.jsonl", NOW) == {}


def test_malformed_and_invalid_utf8_files_do_not_crash(tmp_path):
    """Malformed lines are skipped; a wholly undecodable file is empty."""
    path = tmp_path / "events.jsonl"
    path.write_bytes(
        b"not json\r\n"
        b'{"t": 7190, "agent": "a", "kind": "row_done"}\r\n'
        b"[]\n123\n\"text\"\n"
    )
    assert fleet_rate.landed_per_hour(path, NOW) == 0.5
    assert fleet_rate.per_agent(path, NOW) == {"a": 0.5}

    bad = tmp_path / "bad.jsonl"
    bad.write_bytes(b'\xff\xfe{"t": 7190, "agent": "a", "kind": "row_done"}\n')
    assert fleet_rate.landed_per_hour(bad, NOW) == 0.0
    assert fleet_rate.per_agent(bad, NOW) == {}


def test_boundary_values():
    """Window ends are inclusive; huge ints and -0.0 hours are invalid."""
    # now=0, 2h window is [-7200, 0]: both boundary rows count, one
    # just outside on each side does not.
    ev = [
        _done("a", -7200),
        _done("a", 0),
        _done("b", -7201),
        _done("b", 1),
    ]
    assert fleet_rate.landed_per_hour(ev, 0, hours=2) == 1.0
    assert fleet_rate.per_agent(ev, 0, hours=2) == {"a": 1.0}
    # Fractional window: [5400, 7200] for now=7200, hours=0.5.
    ev_frac = [_done("a", 5400), _done("b", 5399)]
    assert fleet_rate.landed_per_hour(ev_frac, NOW, hours=0.5) == 2.0
    # Integers too large for float() are invalid, never an exception.
    huge = 10 ** 400
    assert fleet_rate.landed_per_hour([_done("a", huge)], NOW) == 0.0
    assert fleet_rate.landed_per_hour(ev, huge) == 0.0
    assert fleet_rate.landed_per_hour(ev, NOW, hours=huge) == 0.0
    assert fleet_rate.per_agent(ev, NOW, hours=huge) == {}
    assert fleet_rate.landed_per_hour(ev, NOW, hours=-0.0) == 0.0
    # Plain int now/hours at the boundary work as floats do.
    assert fleet_rate.landed_per_hour([_done("a", 7199)], 7200, hours=2) == 0.5


def test_missing_fields_and_none_or_empty_agent():
    """Missing fields are ignored; None agent counts only in the total."""
    ev = [
        _done("a", NOW - 10),
        {"t": NOW - 10, "kind": "row_done", "row": "r2"},  # no agent
        _done(None, NOW - 10),
        _done("", NOW - 10),
        {"agent": "a", "kind": "row_done", "row": "r3"},  # no t
        {"t": NOW - 10, "agent": "a", "row": "r4"},  # no kind
    ]
    assert fleet_rate.landed_per_hour(ev, NOW) == 2.0
    assert fleet_rate.per_agent(ev, NOW) == {"a": 0.5, "": 0.5}
