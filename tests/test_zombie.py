"""Tests for superleader.zombie - classing an agent from its record.

The fleet meters count idle time and status flags stale claims, but neither
classes a dead session still holding a claim. These tests pin the four
states (working, idle, stalled, zombie) to the evidence on a record: a
claim, a live session, and how long the agent has been silent.
"""

import datetime
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import zombie

NOW = 1_700_000_000
HOUR = 3600


def _recent():
    return NOW - 60


def _old():
    return NOW - 70 * 60


# --- zombie: a claim with no live session -------------------------------------


def test_claim_with_dead_session_is_zombie():
    record = {"claim": "r1", "session_live": False, "last_seen_at": _recent()}
    assert zombie.classify(record, NOW) == "zombie"


def test_claimed_status_with_no_session_is_zombie():
    record = {
        "id": "r1", "status": "claimed", "assignee": "agent-a",
        "session": None, "last_seen_at": _old(),
    }
    assert zombie.classify(record, NOW) == "zombie"


def test_claim_and_no_live_evidence_at_all_is_zombie():
    # No live flag, no session, no sign of life: a claim alone is stranded.
    assert zombie.classify({"claim": "r1"}, NOW) == "zombie"
    assert zombie.classify({"claimed": True}, NOW) == "zombie"
    assert zombie.classify({"has_claim": True, "alive": False}, NOW) == "zombie"


def test_zombie_spellings_for_claim_and_dead_session():
    records = [
        {"claimed_row": "r1", "live": False},
        {"current_task": "r2", "is_alive": False},
        {"claim_id": "r3", "session_id": None, "pid": None},
        {"status": "in-progress", "session_state": "dead"},
        {"claim": {"id": "r5"}, "process": None},
        {"status": "claimed", "agent": {"live": False}},
    ]
    for record in records:
        assert zombie.classify(record, NOW) == "zombie", record


def test_nested_session_dead_flag_is_zombie():
    record = {"claim": "r1", "session": {"live": False, "last_seen": _recent()}}
    assert zombie.classify(record, NOW) == "zombie"


# --- stalled: a live session silent past its limit ----------------------------


def test_live_session_silent_past_default_limit_is_stalled():
    # The worked example from the fleet-health notes: live, last log line
    # 70 minutes old, past the one-hour default limit.
    record = {"claim": "r1", "session_live": True, "last_seen_at": _old()}
    assert zombie.classify(record, NOW) == "stalled"


def test_live_session_silent_is_stalled_without_a_claim_too():
    # The rule as stated: a live session silent past its limit is stalled.
    record = {"session_live": True, "last_seen_at": _old()}
    assert zombie.classify(record, NOW) == "stalled"


def test_silence_exactly_at_the_limit_is_not_past_it():
    record = {
        "claim": "r1", "session_live": True,
        "last_seen_at": NOW - HOUR, "silence_limit": HOUR,
    }
    assert zombie.classify(record, NOW) == "working"
    record["last_seen_at"] = NOW - HOUR - 1
    assert zombie.classify(record, NOW) == "stalled"


def test_record_limit_in_minutes_and_hours():
    base = {"claim": "r1", "session_live": True, "last_seen_at": NOW - 45 * 60}
    assert zombie.classify({**base, "silence_limit_minutes": 30}, NOW) == "stalled"
    assert zombie.classify({**base, "silence_limit_minutes": 60}, NOW) == "working"
    assert zombie.classify({**base, "stall_after_hours": 0.5}, NOW) == "stalled"
    assert zombie.classify({**base, "stale_after_seconds": 3600}, NOW) == "working"


def test_caller_limit_overrides_the_record_limit():
    record = {"claim": "r1", "session_live": True, "last_seen_at": NOW - 7200}
    assert zombie.classify(record, NOW, silence_limit=10_000) == "working"
    assert zombie.classify(record, NOW, 3600) == "stalled"
    assert zombie.classify(record, NOW, stall_after_minutes=200) == "working"
    assert zombie.classify(record, NOW, {"silence_limit_minutes": 200}) == "working"


def test_fresh_heartbeat_with_old_progress_is_stalled():
    # Progress keys outrank heartbeat keys: the session is up (heartbeat)
    # but nothing has progressed, which is the stalled case.
    record = {
        "claim": "r1", "session_live": True,
        "last_progress_at": _old(), "last_heartbeat_at": _recent(),
    }
    assert zombie.classify(record, NOW) == "stalled"
    # With only a heartbeat, it is the last sign of life there is.
    only_beat = {
        "claim": "r1", "session_live": True,
        "last_heartbeat_at": _recent(),
    }
    assert zombie.classify(only_beat, NOW) == "working"


def test_measured_silence_duration_on_the_record():
    record = {"claim": "r1", "session_live": True, "minutes_since_activity": 90}
    assert zombie.classify(record, NOW) == "stalled"
    record["minutes_since_activity"] = 5
    assert zombie.classify(record, NOW) == "working"
    # ``silence_minutes`` measures elapsed silence; it is not a limit.
    duration = {"claim": "r1", "session_live": True, "silence_minutes": 90}
    assert zombie.classify(duration, NOW) == "stalled"


def test_newest_note_time_counts_as_last_activity():
    record = {
        "claim": "r1", "session_live": True,
        "notes": [{"at": NOW - 600, "note": "working"}, {"at": _old(), "note": "start"}],
    }
    # Newest note is 10 minutes old (list order does not matter).
    assert zombie.classify(record, NOW) == "working"
    record["notes"] = [{"at": _old(), "note": "start"}]
    assert zombie.classify(record, NOW) == "stalled"


# --- working: live, holding a claim, not silent past the limit ----------------


def test_live_claim_recent_activity_is_working():
    record = {"claim": "r1", "session_live": True, "last_seen_at": _recent()}
    assert zombie.classify(record, NOW) == "working"


def test_live_claim_with_no_timestamp_is_working():
    # Live is known; with no sign of silence there is nothing to stall on.
    assert zombie.classify({"claim": "r1", "session_live": True}, NOW) == "working"
    assert zombie.classify({"status": "claimed", "pid": 4242}, NOW) == "working"


def test_recent_activity_infers_a_live_session():
    # No live flag or identifier, but a sign of life a minute ago beside a
    # claim can only be a working agent.
    assert zombie.classify({"claim": "r1", "last_seen": _recent()}, NOW) == "working"
    assert zombie.classify({"claim": "r1", "updated_at": _recent()}, NOW) == "working"


def test_future_last_seen_clamps_rather_than_stalling():
    record = {"claim": "r1", "session_live": True, "last_seen_at": NOW + 9999}
    assert zombie.classify(record, NOW) == "working"


def test_session_identifier_counts_as_live():
    record = {"claim": "r1", "session_id": "sess-1", "last_seen_at": _old()}
    # Identified but silent past the limit: stalled, not zombie.
    assert zombie.classify(record, NOW) == "stalled"
    record["last_seen_at"] = _recent()
    assert zombie.classify(record, NOW) == "working"


# --- idle: everything else ----------------------------------------------------


def test_live_without_a_claim_is_idle():
    assert zombie.classify({"session_live": True, "last_seen_at": _recent()}, NOW) == "idle"
    assert zombie.classify({"agent": "a", "alive": True}, NOW) == "idle"
    assert zombie.classify({"agent": "a", "last_seen": _recent()}, NOW) == "idle"


def test_no_session_and_no_claim_is_idle_not_zombie():
    assert zombie.classify({"session_live": False}, NOW) == "idle"
    assert zombie.classify({"agent": "a", "alive": False}, NOW) == "idle"


def test_empty_and_missing_records_are_idle():
    assert zombie.classify({}, NOW) == "idle"
    assert zombie.classify(None, NOW) == "idle"
    assert zombie.classify({"agent": "a"}, NOW) == "idle"


def test_owner_name_alone_is_not_a_claim():
    # An open row naming a dead agent strands no claim, so it is not zombie.
    record = {
        "id": "r1", "status": "open", "assignee": "ghost",
        "session_live": False, "last_seen_at": _recent(),
    }
    assert zombie.classify(record, NOW) == "idle"
    # ``claimed_by`` is different: it names who took the claim. On a row
    # that is not open again that is a held claim; on an open row, history.
    held = {"claimed_by": "ghost", "session_live": False}
    assert zombie.classify(held, NOW) == "zombie"
    released = {"status": "open", "claimed_by": "ghost", "session_live": False}
    assert zombie.classify(released, NOW) == "idle"
    # The meter vocabulary for "the row this agent is on" counts too.
    on_row = {"agent": "a", "row": "r1", "session_live": True,
              "last_seen_at": _recent()}
    assert zombie.classify(on_row, NOW) == "working"
    idle_event = {"agent": "a", "row": None, "kind": "idle",
                  "session_live": True, "last_seen_at": _recent()}
    assert zombie.classify(idle_event, NOW) == "idle"


# --- a state named on the record: honoured, but measured evidence wins -------


def test_declared_state_is_honoured_when_evidence_is_quiet():
    assert zombie.classify({"state": "idle", "session_live": True}, NOW) == "idle"
    assert zombie.classify({"state": "zombie"}, NOW) == "zombie"
    assert zombie.classify({"agent_state": "stalled"}, NOW) == "stalled"
    assert zombie.classify({"kind": "idle", "agent": "a"}, NOW) == "idle"


def test_measured_evidence_outranks_a_declared_state():
    # Nobody should be believed over the record: a dead session holding a
    # claim is zombie however the record describes itself, and a live
    # session silent past its limit is stalled however it calls itself.
    dead = {"state": "working", "claim": "r1", "session_live": False}
    assert zombie.classify(dead, NOW) == "zombie"
    silent = {
        "state": "working", "claim": "r1", "session_live": True,
        "last_seen_at": _old(),
    }
    assert zombie.classify(silent, NOW) == "stalled"
    busy_but_dead = {"status": "working", "claim": "r1", "alive": False}
    assert zombie.classify(busy_but_dead, NOW) == "zombie"


# --- inputs: now spellings, alias timestamps, bad values ---------------------


def test_now_accepts_datetime_and_numeric_strings():
    record = {"claim": "r1", "session_live": True, "last_seen_at": _old()}
    moment = datetime.datetime.fromtimestamp(NOW, tz=datetime.timezone.utc)
    assert zombie.classify(record, moment) == "stalled"
    assert zombie.classify(record, str(NOW)) == "stalled"
    assert zombie.classify(record, now=NOW) == "stalled"


def test_iso_last_seen_and_now_from_the_record():
    record = {
        "claim": "r1", "session_live": True,
        "last_seen_at": "2023-11-14T21:13:20",
        "now": "2023-11-14T22:20:00",
    }
    # 22:20:00 is 4000 seconds after 21:13:20 (naive stamps read as UTC).
    assert zombie.classify(record) == "stalled"


def test_timestamp_aliases_all_count():
    for key in ("last_seen_at", "last_seen", "last_activity_at", "last_activity",
                "last_active_at", "last_log_at", "last_heartbeat_at",
                "heartbeat_at", "updated_at", "at", "timestamp"):
        record = {"claim": "r1", "session_live": True, key: _recent()}
        assert zombie.classify(record, NOW) == "working", key
        record[key] = _old()
        assert zombie.classify(record, NOW) == "stalled", key


def test_bad_limit_values_fall_back_instead_of_raising():
    record = {"claim": "r1", "session_live": True, "last_seen_at": _old()}
    assert zombie.classify(record, NOW, silence_limit="soon") == "stalled"
    assert zombie.classify(record, NOW, silence_limit=-5) == "stalled"
    assert zombie.classify(record, NOW, silence_limit=True) == "stalled"
    assert zombie.classify({**record, "silence_limit": None}, NOW) == "stalled"


def test_object_records_with_attributes():
    record = SimpleNamespace(claim="r1", session_live=True, last_seen_at=_recent())
    assert zombie.classify(record, NOW) == "working"
    nested = SimpleNamespace(
        claim="r1", session=SimpleNamespace(live=False, last_seen_at=_recent()),
    )
    assert zombie.classify(nested, NOW) == "zombie"


def test_every_result_is_one_of_the_four_states():
    records = [
        {}, None, {"claim": "r1"}, {"session_live": True},
        {"live": True, "last_seen_at": _old()},
        {"state": "anything-else"}, {"claim": object()},
    ]
    for record in records:
        assert zombie.classify(record, NOW) in zombie.STATES


# --- the helpers --------------------------------------------------------------


def test_get_searches_nested_payloads():
    record = {"session": {"live": True}, "agent": {"last_seen": 5}, "data": {"x": 1}}
    assert zombie._get(record, "live") is True
    assert zombie._get(record, "last_seen") == 5
    assert zombie._get(record, "x") == 1
    assert zombie._get(record, "absent") is zombie._MISSING
    assert zombie._get({"top": 1, "session": {"top": 2}}, "top") == 1
    assert zombie._raw_get(SimpleNamespace(a=3), "a") == 3
    assert zombie._raw_get([1], "a") is zombie._MISSING


def test_coerce_time_helpers():
    assert zombie._coerce_time(100) == 100.0
    assert zombie._coerce_time("100") == 100.0
    assert zombie._coerce_time("2023-01-01T00:00:00Z") == 1672531200.0
    assert zombie._coerce_time(None) is None
    assert zombie._coerce_time(True) is None
    assert zombie._coerce_time("never") is None
    assert zombie._coerce_time(float("inf")) is None
    aware = datetime.datetime(2023, 1, 1, tzinfo=datetime.timezone.utc)
    assert zombie._coerce_time(aware) == 1672531200.0


def test_coerce_number_rejects_bools_and_junk():
    assert zombie._coerce_number(3) == 3.0
    assert zombie._coerce_number(" 2.5 ") == 2.5
    assert zombie._coerce_number(True) is None
    assert zombie._coerce_number("soon") is None
    assert zombie._coerce_number(float("nan")) is None


def test_truthy_and_present_helpers():
    assert zombie._truthy(True) is True
    assert zombie._truthy("yes") is True
    assert zombie._truthy(0) is False
    assert zombie._truthy("dead") is False
    assert zombie._truthy("2023-01-01") is None
    assert zombie._truthy(None) is None
    assert zombie._present("r1") is True
    assert zombie._present(0) is True
    assert zombie._present(" none ") is False
    assert zombie._present([]) is False
    assert zombie._present(None) is False
    assert zombie._present(zombie._MISSING) is False


def test_normalize_word_and_status_word_helpers():
    assert zombie._normalize_word("In-Progress") == "in_progress"
    assert zombie._normalize_word("  Claimed ") == "claimed"
    assert zombie._normalize_word(7) is None
    assert zombie._status_word({"status": "claimed"}) == "claimed"
    assert zombie._status_word({"state": "open"}) == "open"
    assert zombie._status_word({}) is None


def test_has_claim_helper():
    assert zombie._has_claim({"claim": "r1"}) is True
    assert zombie._has_claim({"claims": ["r1"]}) is True
    assert zombie._has_claim({"status": "claimed"}) is True
    assert zombie._has_claim({"status": "in progress"}) is True
    assert zombie._has_claim({"claimed": NOW}) is True
    assert zombie._has_claim({"claimed": False, "claim": None}) is False
    assert zombie._has_claim({"status": "open", "assignee": "a"}) is False
    assert zombie._has_claim({"claimed_by": "a"}) is True
    assert zombie._has_claim({"status": "open", "claimed_by": "a"}) is False
    assert zombie._has_claim({"row": "r1"}) is True
    assert zombie._has_claim({"agent": "a"}) is False
    assert zombie._has_claim({}) is False


def test_explicit_live_and_session_present_helpers():
    assert zombie._explicit_live({"alive": True}) is True
    assert zombie._explicit_live({"session_live": False}) is False
    assert zombie._explicit_live({"status": "idle"}) is True
    assert zombie._explicit_live({"session_state": "gone"}) is False
    assert zombie._explicit_live({"status": "claimed"}) is None
    # The fresher flag beats a stale state word.
    assert zombie._explicit_live({"session_live": False, "status": "idle"}) is False
    assert zombie._session_present({"session_id": "s1"}) is True
    assert zombie._session_present({"pid": 12}) is True
    assert zombie._session_present({"session": {"id": "s1"}}) is True
    assert zombie._session_present({"session_id": None, "pid": 0}) is False
    assert zombie._session_present({}) is False


def test_is_live_helper_inference():
    assert zombie._is_live({"alive": True}, None, 3600) is True
    assert zombie._is_live({"session_id": "s"}, 99999, 3600) is True
    assert zombie._is_live({}, 10, 3600) is True
    assert zombie._is_live({}, 7200, 3600) is False
    assert zombie._is_live({}, None, 3600) is False


def test_last_activity_and_silence_helpers():
    record = {"last_heartbeat_at": 900, "last_seen_at": 100}
    # Progress spellings win over heartbeat even when heartbeat is newer.
    assert zombie._last_activity_time(record) == 100
    assert zombie._last_activity_time({"updated_at": 50}) == 50
    assert zombie._last_activity_time({"events": [{"at": 7}, {"at": 9}]}) == 9
    assert zombie._last_activity_time({}) is None
    assert zombie._notes_time({"notes": [{"at": 3}, {"at": 8}]}) == 8
    assert zombie._entry_time({"data": {"at": 42}}) == 42
    assert zombie._entry_time({}) is None
    assert zombie._silence_seconds(record, 1000, 900) == 100.0
    assert zombie._silence_seconds(record, 1000, 9000) == 0.0
    assert zombie._silence_seconds(
        {"minutes_since_activity": 2}, 1000, None
    ) == 120.0
    assert zombie._silence_seconds({}, 1000, None) is None
    aware = datetime.datetime(1970, 1, 1, 0, 16, 40, tzinfo=datetime.timezone.utc)
    assert zombie._silence_seconds({}, aware, 900) == 100.0


def test_limit_helpers():
    get = lambda key: {"silence_limit_minutes": 30}.get(key, zombie._MISSING)
    assert zombie._limit_from(get) == 1800.0
    assert zombie._limit_from(lambda key: zombie._MISSING) is None
    assert zombie._resolve_limit({}, None, {}) == zombie.DEFAULT_SILENCE_LIMIT_SECONDS
    assert zombie._resolve_limit({"silence_limit": 60}, None, {}) == 60.0
    assert zombie._resolve_limit(
        {"silence_limit": 60}, 5, {"stall_after_minutes": 2}
    ) == 5.0
    assert zombie._resolve_limit(
        {"silence_limit": 60}, None, {"stall_after_minutes": 2}
    ) == 120.0
    assert zombie._resolve_limit({}, {"limit_hours": 2}, {}) == 7200.0
    # An unusable explicit limit falls through to the record's limit.
    assert zombie._resolve_limit({"silence_limit": 60}, "soon", {}) == 60.0


def test_declared_state_helper():
    assert zombie._declared_state({"state": "IDLE"}) == "idle"
    assert zombie._declared_state({"status": "claimed"}) is None
    assert zombie._declared_state({"agent_state": "working", "status": "claimed"}) == "working"
    assert zombie._declared_state({}) is None


# --- H-zombie-wire: the live agent_loop refuses an idle end while open rows remain ----
# A seat that would end idle with rows still open on the board now asks again instead (the gate
# of superleader.zombie wired into the idle-end point of burst/supervisor.py agent_loop). These
# tests drive the real agent_loop on a planted board with the runner's turns stubbed: the seat
# is refused "idle with N open rows" (it does not return 'idle'), keeps asking, and ends 'idle'
# only once the board drains. The gate test fails before the wiring (the unmodified loop returns
# 'idle' on the first quiet sweep with open rows on the board); the idle-clock pin passes on both
# and guards the wiring against re-introducing a premature end after a progress turn.

import importlib.util as _importlib_util
import time as _time

_SPEC = _importlib_util.spec_from_file_location(
    'burst_supervisor_zombie_wire', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'burst', 'supervisor.py'))
sup = _importlib_util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(sup)


class _Clock:
    """the supervisor's time module with a clock the test moves; everything else is the real module"""

    def __init__(self, now=1_800_000_000.0):
        self.now = now

    def time(self):
        return self.now

    def sleep(self, s):
        self.now += s

    def __getattr__(self, name):
        return getattr(_time, name)


class _Board:
    """the board as agent_loop reads it: one todo row, drained after the seat works it"""

    def __init__(self):
        self.rows_ = [{'id': 't_a', 'title': 'R', 'status': 'todo', 'assignee': 'git1',
                       'brief_rel': 'b.md', 'events': []}]
        self.sweeps = 0

    def rows(self):
        self.sweeps += 1
        return list(self.rows_)

    def row(self, rid):
        return self.rows_[0]

    def claim(self, rid):
        return None


def _wire(monkeypatch, clock):
    """the supervisor on a fake clock, quiet logs and a live hub that drains after the turn"""
    monkeypatch.setattr(sup, 'time', clock)
    monkeypatch.setattr(sup, 'log', lambda *a: None)
    monkeypatch.setattr(sup, 'burst_on', lambda read=None: True)
    monkeypatch.setattr(sup, 'IDLE_S', 0)
    monkeypatch.setattr(sup, 'NAP_S', 5)


def _work(clock, worked, drain_after):
    def work(name, hub, row, entries, offset, until):
        clock.now += 30                     # a turn's work
        worked.append(row['id'])
        if len(worked) >= drain_after:
            hub.rows_ = []                   # the row is worked away: the board drains
            return 'ready'
        return 'cut'                          # the turn was cut: the seat retries it
    return work


def test_the_seat_does_not_end_idle_while_open_rows_remain(monkeypatch):
    """the live agent_loop: with rows still open on the board the seat is refused "idle" and keeps
    asking the board; once the board drains, it ends idle."""
    from superleader import zombie
    gate_calls = []
    real_gate = zombie.gate

    def spy_gate(record, now=None, *a, **k):
        gate_calls.append((record, now))
        return real_gate(record, now=now, *a, **k)

    monkeypatch.setattr(zombie, 'gate', spy_gate)

    clock = _Clock()
    board = _Board()
    worked = []
    _wire(monkeypatch, clock)
    monkeypatch.setattr(sup, 'run_row', _work(clock, worked, drain_after=2))

    end = sup.agent_loop(1, [], 'x', clock.now + 2 * 3600, {}, hub=board)

    assert end == 'idle', end                                        # the seat ends idle once the board drains
    assert worked == ['t_a', 't_a'], worked                          # two turns, each reported progress
    assert gate_calls, 'the seat reached the idle-end and the gate was asked (open rows remained)'
    first, first_now = gate_calls[0]
    assert first['open_rows'] == 1, first                            # one row remained open on the board
    assert first['claim'] is None and first['session_live'] is True, first
    assert first['last_seen_at'] == first_now, first                 # the record carries the sweep's now
    assert gate_calls[-1][0]['open_rows'] == 0, gate_calls           # the board drained: the last ask passed


def test_a_progress_turn_resets_the_idle_clock_so_no_premature_end_follows_it(monkeypatch):
    """a turn that reported progress resets the idle clock, so the seat does not end idle right
    after that turn - it keeps asking past the quiet threshold, then ends idle."""
    clock = _Clock()
    board = _Board()
    worked = []
    _wire(monkeypatch, clock)
    monkeypatch.setattr(sup, 'IDLE_S', 10)

    def work(name, hub, row, entries, offset, until):
        clock.now += 10                     # a turn's work: less than the IDLE_S the seat needs
        worked.append(row['id'])
        if len(worked) >= 2:
            hub.rows_ = []                   # the row is worked away: the board drains
        return 'ready'                        # the turn reported progress

    monkeypatch.setattr(sup, 'run_row', work)

    end = sup.agent_loop(1, [], 'x', clock.now + 2 * 3600, {}, hub=board)

    assert end == 'idle', end
    assert worked == ['t_a', 't_a'], worked                          # two turns reported progress
    assert board.sweeps >= 4, board.sweeps                           # the seat kept asking after the turns: no premature end
