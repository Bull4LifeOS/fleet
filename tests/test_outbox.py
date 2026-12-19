"""SL-D D-q11 OUTBOX-DRIVER: reconcile, redispatch, the dead-letter owner, the receive lock.

RED-FIRST: on fleet main ``superleader.outbox`` stores messages but drives none of them -
no module calls ``due``, ``receive``, ``ack`` or ``replay`` - so an ambiguous send is
retried blind and a dead letter has no owner. Every test here fails on main (the names
under test do not exist yet) and the change (``superleader/outbox.py`` extended) makes
them pass. The four planted cases come from docs/research/sl-q11.md: a DM whose row
action already ran is acked by reconcile instead of redelivered (source 2), a message
retries on the next lane under the same logical id when a send is uncertain (source 6),
a dead letter replays only for its named owner (source 4), and the receiver's dedupe
decision is one atomic step (source 1).
"""

import json
import os
import threading

import pytest

try:
    from superleader import outbox
except ImportError:  # keep the red-first run a test failure, not a collection error
    outbox = None


def _module():
    assert outbox is not None, "D-q11 outbox module must exist"
    return outbox


def _store(tmp_path, name="outbox.json"):
    return str(tmp_path / name)


def _payload(text="HELP the row action"):
    return {"text": text, "content": text}


def _record(store_path, message_id):
    return json.loads(open(store_path, encoding="utf-8").read())["messages"][message_id]


def _exhaust(mod, store, message_id, route="webhook", start=100.0):
    """Drive one message to its dead letter: MAX_ATTEMPTS attempts, no ack."""
    now = None
    for i in range(mod.MAX_ATTEMPTS):
        now = mod.sent(store, message_id, route, start + i)
    return now


def test_reconcile_completes_instead_of_redelivering(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    mod.sent(store, "m1", "webhook", 100.0)  # an uncertain send: awaiting_ack, due after backoff

    # the row action already ran durably: the sender asks before any redispatch
    asked = []

    def ask(message_id):
        asked.append(message_id)
        return "row t_row1 action 42"

    result = mod.reconcile(store, "m1", ask, 500.0)
    assert result["ok"] is True
    assert result["reconciled"] is True
    assert asked == ["m1"]  # the reconcile asks about the message it was given
    record = _record(store, "m1")
    assert record["state"] == "acked"  # one ack completes it: no redelivery
    assert record["ack"]["action_ref"] == "row t_row1 action 42"
    assert mod.counters["acked"] == 1
    assert mod.due(store, 10 ** 6) == []  # an acked message is never resent

    # with nothing durably recorded, the message stays due for its next attempt
    mod.put(store, "m2", _payload(), "t_row1")
    mod.sent(store, "m2", "webhook", 100.0)
    stayed = mod.reconcile(store, "m2", lambda message_id: None, 500.0)
    assert stayed["ok"] is True
    assert stayed["reconciled"] is False
    assert _record(store, "m2")["state"] == "awaiting_ack"  # unchanged: still its own retry
    assert [m["message_id"] for m in mod.due(store, 100.5)] == ["m2"]
    assert mod.reconcile(store, "ghost", lambda message_id: None, 500.0)["ok"] is False
    assert mod.counters["acked"] == 1  # a ghost reconcile completes nothing

    # a reference of any shape completes it exactly as an ack accepts it
    mod.put(store, "m3", _payload(), "t_row1")
    shaped = mod.reconcile(store, "m3", lambda message_id: 42, 500.0)
    assert shaped["reconciled"] is True
    assert _record(store, "m3")["ack"]["action_ref"] == "42"


def test_replay_requires_the_owner(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    _exhaust(mod, store, "m1")

    # a dead letter owned by a named seat replays and is due again
    claimed = mod.replay(store, "m1", owner="seat-a")
    assert claimed["ok"] is True
    record = claimed["record"]
    assert record["state"] == "due"
    assert record["attempts"] == []  # a fresh attempt budget, as before
    entry = record["replays"][-1]
    assert (entry["reason"], entry["owner"]) == ("max_attempts", "seat-a")
    assert "at" in entry  # the audited entry carries time, owner and reason
    assert mod.counters["replayed"] == 1
    assert [m["message_id"] for m in mod.due(store, 10 ** 6)] == ["m1"]

    # the claim stays on the message: exhaust it again and another owner is refused
    _exhaust(mod, store, "m1", start=200.0)
    refused = mod.replay(store, "m1", owner="seat-b")
    assert refused["ok"] is False
    assert "owner" in refused["why"]
    assert mod.counters["replays_refused"] == 1
    assert _record(store, "m1")["state"] == "dead"  # a refused replay changes nothing
    # a replay with no owner at all is refused on an owned letter too
    assert mod.replay(store, "m1")["ok"] is False
    assert mod.counters["replays_refused"] == 2
    # and the named owner replays it
    again = mod.replay(store, "m1", owner="seat-a")
    assert again["ok"] is True
    assert again["record"]["state"] == "due"
    assert mod.counters["replayed"] == 2

    # an unowned dead letter still replays without an owner, as it did before
    mod.put(store, "m2", _payload(), "t_row1")
    _exhaust(mod, store, "m2")
    legacy = mod.replay(store, "m2")
    assert legacy["ok"] is True
    assert legacy["record"]["state"] == "due"
    assert legacy["record"]["dead"]["owner"] is None  # the field is there, unclaimed


def test_redispatch_same_id_next_route(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")

    # a webhook send that raises is uncertain: the attempt stands and the lane advances
    sent_calls = []

    def send(message_id, route, payload, row):
        sent_calls.append((message_id, route))
        if route == "webhook":
            raise RuntimeError("webhook is down")
        return None  # no ack on the file lane either: the outcome stays uncertain

    results = mod.redispatch(store, ["webhook", "file"], 100.0, send)
    assert [c[1] for c in sent_calls] == ["webhook", "file"]  # one lane at a time, in order
    assert {c[0] for c in sent_calls} == {"m1"}  # the same logical id on every lane
    stored = _record(store, "m1")
    assert [a["route"] for a in stored["attempts"]] == ["webhook", "file"]  # every attempt recorded
    assert stored["state"] == "awaiting_ack"  # never marked sent
    assert stored["ack"] is None
    assert (mod.counters["sent"], mod.counters["retried"]) == (2, 1)
    assert [r["message_id"] for r in results] == ["m1"]
    assert results[0]["dispatched"] == ["webhook", "file"]
    # an uncertain send leaves the message due rather than sent
    assert mod.due(store, 100.9) == []                              # inside its backoff
    assert [m["message_id"] for m in mod.due(store, 101.0)] == ["m1"]  # and due again after it


def test_redispatch_stops_on_one_lane_when_the_send_is_acked(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    sent_calls = []

    def send(message_id, route, payload, row):
        sent_calls.append(route)
        return "delivery ack 200"

    mod.redispatch(store, ["webhook", "file"], 100.0, send)
    assert sent_calls == ["webhook"]  # the acked lane is the only lane used
    assert [a["route"] for a in _record(store, "m1")["attempts"]] == ["webhook"]
    # only the receiver's row action completes it: the message is due for its next pass
    assert _record(store, "m1")["state"] == "awaiting_ack"
    assert [m["message_id"] for m in mod.due(store, 100.5)] == ["m1"]


def test_redispatch_reconciles_each_message_before_any_redispatch(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    sent_calls = []

    def send(message_id, route, payload, row):
        sent_calls.append(route)
        return "delivery ack 200"

    results = mod.redispatch(store, ["webhook"], 100.0, send,
                             asked=lambda message_id: "row t_row1 action 9")
    assert sent_calls == []  # the row action already ran: reconciled, never resent
    record = _record(store, "m1")
    assert record["state"] == "acked"
    assert record["ack"]["action_ref"] == "row t_row1 action 9"
    assert results[0]["reconciled"] is True
    assert results[0]["dispatched"] == []


def test_redispatch_exhausts_to_an_owned_dead_letter_then_replays(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    sent_calls = []

    def send(message_id, route, payload, row):
        sent_calls.append(route)
        raise RuntimeError("every lane is down")

    # one pass per lane-set: webhook then file, both uncertain, nothing dropped
    mod.redispatch(store, ["webhook", "file"], 0.0, send)
    assert sent_calls == ["webhook", "file"]
    # the next pass is due after the backoff and spends the last attempt: a dead letter
    mod.redispatch(store, ["webhook", "file"], 10.0, send)
    assert sent_calls == ["webhook", "file", "webhook"]  # the budget's last attempt really goes out
    stored = _record(store, "m1")
    assert stored["state"] == "dead"
    assert [a["route"] for a in stored["attempts"]] == ["webhook", "file", "webhook"]
    assert stored["dead"]["reason"] == "max_attempts"
    assert stored["dead"]["attempts"] == mod.MAX_ATTEMPTS
    assert mod.counters["dead_lettered"] == 1
    # a dead message records no further attempt: a later pass dispatches nothing
    mod.redispatch(store, ["webhook", "file"], 20.0, send)
    assert sent_calls == ["webhook", "file", "webhook"]
    assert len(_record(store, "m1")["attempts"]) == mod.MAX_ATTEMPTS
    # the named owner replays it, and the next pass retries on the fresh budget
    claimed = mod.replay(store, "m1", owner="seat-a")
    assert claimed["ok"] is True
    mod.redispatch(store, ["webhook", "file"], 100.0, send)
    assert sent_calls == ["webhook", "file", "webhook", "webhook", "file"]  # a fresh budget, both lanes
    assert [a["route"] for a in _record(store, "m1")["attempts"]] == ["webhook", "file"]
    assert (mod.counters["sent"], mod.counters["replayed"]) == (5, 1)


def test_redispatch_advances_a_non_string_route_by_its_recorded_lane(tmp_path):
    """A JSON-typed route is compared by its stored form, so a lane is tried once.

    An attempt's route round-trips through JSON, so an int route comes back as an
    int while the comparison against the lane list is by string: without that
    normalisation a lane ``1`` never matches its recorded attempt and is re-picked
    forever, starving every later lane of its one try.
    """
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    sent_calls = []

    def send(message_id, route, payload, row):
        sent_calls.append(route)
        raise RuntimeError("every lane is down")

    mod.redispatch(store, [1, "file"], 100.0, send)
    assert sent_calls == [1, "file"]  # each lane once, in order
    assert [a["route"] for a in _record(store, "m1")["attempts"]] == [1, "file"]


def test_redispatch_with_no_routes_sends_nothing(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    sent_calls = []
    results = mod.redispatch(store, [], 100.0, lambda *a: sent_calls.append(a))
    assert sent_calls == []
    assert results[0]["dispatched"] == []
    assert _record(store, "m1")["attempts"] == []  # the message stays due, never dropped
    assert [m["message_id"] for m in mod.due(store, 100.0)] == ["m1"]


class _Gate:
    """A lock double: exclusive, and it counts how often the decision ran under it."""

    def __init__(self):
        self.entries = 0
        self.depth = 0

    def __enter__(self):
        self.entries += 1
        self.depth += 1
        return self

    def __exit__(self, *exc):
        self.depth -= 1
        return False


class _RefusingGate:
    """A lock nobody can acquire: if the decision ran outside it, the store would move."""

    def __enter__(self):
        raise RuntimeError("the lock is held elsewhere")

    def __exit__(self, *exc):
        return False


def test_receive_dedupes_under_the_lock(tmp_path):
    mod = _module()
    mod.reset_counters()
    inbox = _store(tmp_path, "inbox.json")
    gate = _Gate()
    first = mod.receive(inbox, "m1", _payload(), lock=gate)
    second = mod.receive(inbox, "m1", _payload(), lock=gate)
    assert (first, second) == ("received", "duplicate")
    assert gate.entries == 2  # every decision ran inside the lock, once
    assert gate.depth == 0    # and the lock was released again
    data = json.loads(open(inbox, encoding="utf-8").read())
    assert list(data["seen"]) == ["m1"]  # exactly one stored record
    assert data["seen"]["m1"]["count"] == 2
    assert mod.counters["duplicates_refused"] == 1


def test_receive_runs_the_read_modify_write_inside_the_lock(tmp_path):
    mod = _module()
    mod.reset_counters()
    inbox = _store(tmp_path, "inbox.json")
    assert mod.receive(inbox, "m1", _payload(), lock=_Gate()) == "received"
    # a lock nobody can get the second time stops the decision: nothing is written
    with pytest.raises(RuntimeError):
        mod.receive(inbox, "m1", _payload(), lock=_RefusingGate())
    data = json.loads(open(inbox, encoding="utf-8").read())
    assert data["seen"]["m1"]["count"] == 1  # the repeat never reached the store
    assert mod.counters["duplicates_refused"] == 0


def test_receive_dedupes_atomically_across_threads(tmp_path):
    mod = _module()
    mod.reset_counters()
    inbox = _store(tmp_path, "inbox.json")
    gate = threading.Lock()  # a real lock: the dedupe decision is one atomic step
    verdicts = []
    start = threading.Barrier(8)

    def receive_one():
        start.wait()
        verdicts.append(mod.receive(inbox, "m1", _payload(), lock=gate))

    threads = [threading.Thread(target=receive_one) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert sorted(verdicts) == ["duplicate"] * 7 + ["received"]
    data = json.loads(open(inbox, encoding="utf-8").read())
    assert list(data["seen"]) == ["m1"]  # exactly one stored record, one action
    assert data["seen"]["m1"]["count"] == 8
    assert mod.counters["duplicates_refused"] == 7
    # and with no lock at all the single-threaded decision is unchanged
    assert mod.receive(inbox, "m2", _payload()) == "received"
    assert mod.receive(inbox, "m2", _payload(), lock=None) == "duplicate"