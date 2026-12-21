import datetime
import os
import sys
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import status


def _row(rid, stat="open", notes=None, **extra):
    row = {"id": rid, "status": stat}
    if notes is not None:
        row["notes"] = notes
    row.update(extra)
    return row


def _ready(at):
    return [{"note": "READY feature-branch abc1234", "at": at}]


def test_empty_and_missing_inputs():
    """Pins existing behaviour, plus a bug found: empty agent text was
    reported as one blank-named agent with no work."""
    rep = status.report(None, 1000)
    assert rep["counts"] == {}
    assert rep["ready_waiting"] == []
    assert rep["stale_claims"] == []
    assert rep["no_work"] == []
    assert "nothing waits" in status.text(rep)

    assert status.report([], 1000)["counts"] == {}
    assert status.report({}, 1000)["counts"] == {}
    # A bad ``now`` still counts rows; it just proves no ages.
    rep = status.report([_row("r1", notes=_ready(0))], None)
    assert rep["counts"] == {"open": 1}
    assert rep["ready_waiting"] == []

    for agents in (None, "", "   ", ", ,"):
        assert status.report([], 1000, agents=agents)["no_work"] == []

    assert "nothing waits" in status.text(None)
    assert "nothing waits" in status.text({})


def test_wrong_type_rows_do_not_crash():
    """Bug found: report(123, ...) raised TypeError, a string was counted
    character by character, and a dict was counted by its keys."""
    assert status.report(123, 1000)["counts"] == {}
    assert status.report("abc", 1000)["counts"] == {}
    assert status.report(b"abc", 1000)["counts"] == {}
    assert status.report([None, "x", 42], 1000)["counts"] == {None: 3}

    single = {"id": "one", "status": "open"}
    assert status.report(single, 1000)["counts"] == {"open": 1}
    wrapped = {"rows": [_row("a"), _row("b", "claimed")]}
    assert status.report(wrapped, 1000)["counts"] == {"open": 1, "claimed": 1}
    assert status.report({"unrelated": 1}, 1000)["counts"] == {}


def test_raising_iterators_keep_what_they_yielded():
    """Bug found: a rows/agents iterator that raised part-way crashed the
    report instead of reporting the rows already seen."""
    def rows():
        yield _row("seen", "open")
        raise RuntimeError("board went away")

    assert status.report(rows(), 1000)["counts"] == {"open": 1}

    def agents():
        yield "a"
        raise RuntimeError("agent list went away")

    assert status.report([], 1000, agents=agents())["no_work"] == ["a"]


def test_wrong_type_agents_and_comma_spacing():
    """Bug found: agents=123 raised TypeError, and "a, b" kept the leading
    space on "b" so agent b was wrongly reported as having no work."""
    rep = status.report([_row("r1", assignee="b")], 1000, agents="a, b")
    assert rep["no_work"] == ["a"]

    rep = status.report([_row("r1", assignee="b")], 1000, agents=" b ")
    assert rep["no_work"] == []

    assert status.report([], 1000, agents=123)["no_work"] == [123]
    rep = status.report([], 1000, agents=[None, "", "  ", "x"])
    assert rep["no_work"] == ["x"]


def test_bad_thresholds_fall_back_to_defaults():
    """Bug found: a None/text threshold crashed with TypeError, and NaN
    silently filtered out every READY/stale row."""
    ready_row = _row("r45", notes=_ready(1000 - 45 * 60))
    stale_row = _row("s90", "claimed", notes=[{"note": "WIP", "at": 1000 - 90 * 60}])
    for bad in (None, "bad", "", True, float("nan"), float("inf"), 10 ** 400):
        rep = status.report([ready_row], 1000, ready_wait_min=bad)
        assert [r["id"] for r in rep["ready_waiting"]] == ["r45"], bad
        rep = status.report([stale_row], 1000, stale_claim_min=bad)
        assert [r["id"] for r in rep["stale_claims"]] == ["s90"], bad
    # A numeric text threshold is still honoured.
    rep = status.report([ready_row], 1000, ready_wait_min="60")
    assert rep["ready_waiting"] == []


def test_unhashable_and_nonfinite_statuses_are_counted():
    """Bug found: a list/dict status crashed the counts loop with
    "unhashable type", and each NaN status formed its own count entry."""
    rows = [
        _row("a", ["open"]),
        _row("b", {"x": 1}),
        _row("c", float("nan")),
        _row("d", float("nan")),
        _row("e", float("inf")),
    ]
    counts = status.report(rows, 1000)["counts"]
    assert counts["['open']"] == 1
    assert counts["{'x': 1}"] == 1
    assert counts["nan"] == 2
    assert counts["inf"] == 1
    assert len(status.text({"counts": counts, "now": 1000}).splitlines()) <= 12


def test_huge_and_nonfinite_times_are_unusable_not_fatal():
    """Bug found: a huge int timestamp raised OverflowError in float(), and
    an infinite ``now`` made every READY row look ready with age "inf"."""
    assert status._coerce_time(10 ** 400) is None
    assert status._coerce_time(float("inf")) is None
    assert status._coerce_time(float("nan")) is None
    assert status._coerce_time("inf") is None
    assert status._coerce_time("nan") is None
    assert status._coerce_time(None) is None
    assert status._coerce_time(True) is None

    for bad_at in (10 ** 400, float("inf"), float("nan"), "inf"):
        row = _row("r1", notes=[{"note": "READY b s", "at": bad_at}])
        assert status.report([row], 1000)["ready_waiting"] == []

    row = _row("r1", notes=_ready(0))
    for bad_now in (10 ** 400, float("inf"), float("nan"), "bad"):
        rep = status.report([row], bad_now)
        assert rep["counts"] == {"open": 1}
        assert rep["ready_waiting"] == []
        assert "inf" not in status.text({"ready_waiting": [row], "now": bad_now})
        assert "nan" not in status.text({"ready_waiting": [row], "now": bad_now})


def test_iso_datetime_and_decimal_times():
    """Bug found: common ISO forms with a Z, fractional seconds or an
    offset, and datetime/Decimal timestamps, were all read as timeless."""
    assert status._coerce_time("1970-01-01T00:00:00Z") == 0.0
    assert status._coerce_time("1970-01-01T00:00:00.5") == 0.5
    assert status._coerce_time("1970-01-01T01:00:00+01:00") == 0.0
    assert status._coerce_time("1970-01-02") == 86400.0
    assert status._coerce_time(b"1000") == 1000.0
    aware = datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc)
    assert status._coerce_time(aware) == 0.0
    assert status._coerce_time(datetime.date(1970, 1, 2)) == 86400.0
    assert status._coerce_time(Decimal("1000")) == 1000.0

    row = _row("r1", notes=[{"note": "READY b s", "at": "1970-01-01T00:00:00Z"}])
    assert [r["id"] for r in status.report([row], 100000)["ready_waiting"]] == ["r1"]


def test_unicode_and_very_long_strings():
    """Pins existing behaviour: unicode ids render verbatim, and a very
    long id neither crashes nor breaks the 12-line cap."""
    uid = "caf\u00e9-\u2603-\U0001f600"
    row = _row(uid, notes=[{"note": "READY caf\u00e9/branch sha", "at": -100000}])
    rep = status.report([row], 1000)
    assert [r["id"] for r in rep["ready_waiting"]] == [uid]
    assert uid in status.text(rep)

    rep = status.report([], 1000, agents=["agent-\u2603"])
    assert rep["no_work"] == ["agent-\u2603"]
    assert "agent-\u2603" in status.text(rep)

    long_id = "x" * 100000
    row = _row(long_id, notes=_ready(-100000))
    out = status.text(status.report([row], 1000))
    assert len(out.splitlines()) <= 12
    assert long_id in out


def test_windows_style_paths_are_preserved():
    """Pins existing behaviour where paths appear (as row ids): backslashes
    in a Windows path id are data, preserved verbatim and never a crash; a
    path used as a timestamp is simply not a time."""
    wid = r"C:\work\fleet row\row-1 ü"
    row = _row(wid, notes=_ready(-100000))
    out = status.text(status.report([row], 1000))
    assert wid in out

    assert status._coerce_time(r"C:\work\not-a-time") is None
    rep = status.report([], 1000, agents=[r"C:\agents\one"])
    assert r"C:\agents\one" in status.text(rep)


def test_injected_clock_failure_never_crashes_text(monkeypatch):
    """Bug found: text() called time.time() unguarded, so a failing clock
    (the module's only external call) crashed the whole status output."""
    row = _row("old", notes=_ready(0))

    def broken_clock():
        raise OSError("no clock")

    monkeypatch.setattr(status.time, "time", broken_clock)
    out = status.text({"counts": {"open": 1}, "ready_waiting": [row]})
    assert "open 1" in out
    assert "old 0" in out

    monkeypatch.setattr(status.time, "time", lambda: float("inf"))
    out = status.text({"counts": {"open": 1}, "ready_waiting": [row]})
    assert "old 0" in out


def test_injected_note_text_failure_and_bytes_notes(monkeypatch):
    """Bug found: a failing note-text lookup crashed report(),
    and a bytes READY note was read as "b'READY ...'" so never matched."""
    ready_row = _row("r1", notes=[{"note": b"READY b s", "at": 0}])
    rep = status.report([ready_row], 100000)
    assert [r["id"] for r in rep["ready_waiting"]] == ["r1"]
    assert status._note_text(b"READY b s") == "READY b s"

    # Fail only the note-body lookup inside _note_text; time lookups
    # (_safe_get with other keys) keep working, as they did when the
    # failure was injected into the retired gate's text extraction.
    real_safe_get = status._safe_get

    def broken_lookup(obj, key):
        if key in ("note", "text"):
            raise RuntimeError("note lookup failed")
        return real_safe_get(obj, key)

    monkeypatch.setattr(status, "_safe_get", broken_lookup)
    stale_row = _row("s1", "claimed", notes=[{"note": "WIP", "at": 0}])
    rep = status.report([ready_row, stale_row], 100000)
    assert rep["counts"] == {"open": 1, "claimed": 1}
    assert rep["ready_waiting"] == []
    # Staleness needs only the note time, not its text, so it survives.
    assert [r["id"] for r in rep["stale_claims"]] == ["s1"]


def test_boundary_ages_are_strict():
    """Pins existing behaviour: exposure is strictly over the threshold,
    so exactly-at-threshold, zero and future ages are not waiting/stale."""
    now = 100000
    rows = [
        _row("exact30", notes=_ready(now - 30 * 60)),
        _row("over30", notes=_ready(now - 30 * 60 - 1)),
        _row("now", notes=_ready(now)),
        _row("future", notes=_ready(now + 3600)),
        _row("exact60", "claimed", notes=[{"note": "WIP", "at": now - 60 * 60}]),
        _row("over60", "claimed", notes=[{"note": "WIP", "at": now - 60 * 60 - 1}]),
    ]
    rep = status.report(rows, now)
    assert [r["id"] for r in rep["ready_waiting"]] == ["over30"]
    assert [r["id"] for r in rep["stale_claims"]] == ["over60"]

    rep = status.report(rows, now, ready_wait_min=0, stale_claim_min=0)
    ids = [r["id"] for r in rep["ready_waiting"]]
    assert "exact30" in ids and "now" not in ids and "future" not in ids


def test_status_and_owner_case_whitespace_and_shapes():
    """Bug found: " Claimed " was never stale, "OPEN" with assignee " x "
    matched no agent, an empty assignee hid claimed_by, and a list of
    owners matched nobody."""
    rows = [
        _row("c1", " Claimed ", notes=[{"note": "WIP", "at": 0}]),
        _row("o1", "OPEN", assignee=" x "),
        _row("o2", "open", assignee="", claimed_by="y"),
        _row("o3", "open", assignee=["someone", "z"]),
    ]
    rep = status.report(rows, 100000, agents=["x", "y", "z"])
    assert rep["counts"][" Claimed "] == 1
    assert [r["id"] for r in rep["stale_claims"]] == ["c1"]
    assert rep["no_work"] == []


def test_single_and_tuple_note_shapes():
    """Bug found: notes given as a tuple, a single note dict, or a single
    string were ignored, so their READY rows never showed as waiting."""
    rows = [
        _row("tuple", notes=({"note": "READY b s", "at": 0},)),
        _row("dict", notes={"note": "READY b s", "at": 0}),
        _row("events", notes=None, events=({"by": "g", "at": 0,
                                            "data": {"note": "READY b s"}},)),
    ]
    rep = status.report(rows, 100000)
    assert [r["id"] for r in rep["ready_waiting"]] == ["tuple", "dict", "events"]

    row = {"id": "text", "status": "open", "updated_at": 0, "notes": "READY b s"}
    assert [r["id"] for r in status.report([row], 100000)["ready_waiting"]] == ["text"]

    # Junk note containers and notes without times simply prove no age.
    junk = _row("junk", notes=[None, {}, {"note": None, "at": "bad"},
                               {"note": "READY b s"}])
    assert status.report([junk], 100000)["ready_waiting"] == []
    assert status.report([_row("int", notes=123)], 100000)["ready_waiting"] == []


def test_text_wrong_types_do_not_crash():
    """Bug found: text(123) raised AttributeError, a non-iterable
    ready/no_work field raised TypeError, and a string no_work was
    joined character by character ("b, o, b")."""
    for rep in (123, "oops", ["x"], 12.5):
        assert "nothing waits" in status.text(rep)

    out = status.text({"counts": 123, "ready_waiting": 123,
                       "stale_claims": "gone", "no_work": 456, "now": 1000})
    assert "123" in out.splitlines()[0]
    assert "123 0" in out
    assert "gone 0" in out
    assert "no work: 456" in out
    assert len(out.splitlines()) <= 12

    out = status.text({"counts": {"open": 1}, "no_work": "bob", "now": 1000})
    assert "no work: bob" in out

    out = status.text({"counts": {"open": 1}, "no_work": [None, "", b"bytes-agent"],
                       "now": 1000})
    assert "no work: bytes-agent" in out


def test_rendering_objects_whose_str_raises():
    """Bug found: rendering ran str() unguarded, so an id or count key
    whose __str__ raised crashed text() (and a status whose __eq__ raised
    crashed report()). Such values now render as "?" / simply not match."""
    class BadStr:
        def __str__(self):
            raise RuntimeError("cannot render")

        def __eq__(self, other):
            raise RuntimeError("cannot compare")

        __hash__ = object.__hash__

    out = status.text({"counts": {BadStr(): 1},
                       "ready_waiting": [{"id": BadStr(), "notes": _ready(0)}],
                       "now": 100000})
    assert "? 1" in out
    assert "? 1666.67" in out

    row = _row("r1", BadStr(), assignee="x")
    rep = status.report([row], 1000, agents=["x"])
    assert rep["counts"] == {list(rep["counts"])[0]: 1}
    assert rep["no_work"] == ["x"]
