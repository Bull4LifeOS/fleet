"""SL-KIT r3 K10 DM-OUTBOX: a transactional, action-acked DM outbox with dead-letter.

RED-FIRST (history): on fleet main ``superleader.outbox`` did not exist, so every
test here failed at ``_module()``; the module landed with its store and with the
two red-first cases that carried the row: a receiver that gets the same id twice
acts once (still pinned below), and a send that raises after the message is
recorded leaves it due — that second case rode the outbox wiring in
``superleader/notify.py``, which was retired on 2026-12-19 by row E-notify-retire
together with the wiring tests; the outbox store tests remain unchanged.
"""

import json
import os

import pytest

try:
    from superleader import outbox
except ImportError:  # keep the red-first run a test failure, not a collection error
    outbox = None


def _module():
    assert outbox is not None, "K10 outbox module must exist"
    return outbox


def _store(tmp_path, name="outbox.json"):
    return str(tmp_path / name)


def _payload(text="HELP the row action"):
    return {"text": text, "content": text}


def _record(store_path, message_id):
    return json.loads(open(store_path, encoding="utf-8").read())["messages"][message_id]


def test_put_records_the_message_durably_before_any_send(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    payload = _payload()
    result = mod.put(store, "m1", payload, "t_row1")
    assert result["ok"] is True
    record = result["record"]
    assert record["message_id"] == "m1"
    assert record["row"] == "t_row1"
    assert record["state"] == "due"
    assert record["attempts"] == []
    # the store file itself holds the message: no send has happened yet
    stored = _record(store, "m1")
    assert stored["row"] == "t_row1"
    assert stored["payload"]["text"] == "HELP the row action"
    # the payload is frozen as JSON: a later mutation of the caller's dict cannot change it
    payload["text"] = "MUTATED"
    assert _record(store, "m1")["payload"]["text"] == "HELP the row action"
    assert mod.counters["put"] == 1


def test_put_writes_the_store_with_os_replace(tmp_path, monkeypatch):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    calls = []
    real_replace = mod.os.replace

    def spy(src, dst):
        calls.append((str(src), str(dst)))
        return real_replace(src, dst)

    monkeypatch.setattr(mod.os, "replace", spy)
    mod.put(store, "m1", _payload(), "t_row1")
    assert calls and calls[0][1] == store          # the durable write lands by os.replace
    assert calls[0][0].startswith(str(tmp_path))   # the temp file sits in the store's own directory
    assert os.listdir(tmp_path) == ["outbox.json"]  # no temp file is left behind


def test_put_of_the_same_id_and_payload_is_idempotent(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    first = mod.put(store, "m1", _payload(), "t_row1")
    second = mod.put(store, "m1", _payload(), "t_row1")
    assert first["record"] == second["record"]
    assert second["idempotent"] is True
    assert mod.counters["put"] == 1
    assert list(_record(store, "m1")["payload"]) == list(first["record"]["payload"])


def test_red_first_put_refuses_the_same_id_with_a_different_payload(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload("HELP one"), "t_row1")
    refused = mod.put(store, "m1", _payload("HELP something else"), "t_row1")
    assert refused["ok"] is False
    assert "one message" in refused["why"]
    assert _record(store, "m1")["payload"]["text"] == "HELP one"  # the stored message never changes
    assert mod.counters["duplicates_refused"] == 1


def test_due_lists_a_message_that_was_never_sent(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    assert [m["message_id"] for m in mod.due(store, 1000.0)] == ["m1"]


def test_due_holds_back_an_unacked_message_until_its_backoff_ends(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    mod.sent(store, "m1", "webhook", 100.0)
    assert mod.due(store, 100.4) == []                              # inside the backoff
    assert [m["message_id"] for m in mod.due(store, 100.5)] == ["m1"]  # the backoff is over


def test_due_never_uses_a_second_backoff_formula(tmp_path, monkeypatch):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    mod.sent(store, "m1", "webhook", 100.0)
    # the delay comes from retry.py's clamp: a patched clamp moves the due time
    monkeypatch.setattr(mod._retry, "_clamp_delay", lambda value, fallback: 30.0)
    assert mod.due(store, 129.9) == []
    assert [m["message_id"] for m in mod.due(store, 130.0)] == ["m1"]
    monkeypatch.undo()
    # and the real clamp bounds a runaway backoff at retry.py's MAX_DELAY
    monkeypatch.setattr(mod, "BACKOFF_BASE", 10 ** 9)
    mod.sent(store, "m1", "webhook", 200.0)
    assert mod.due(store, 229.9) == []
    assert [m["message_id"] for m in mod.due(store, 230.0)] == ["m1"]


def test_sent_records_one_attempt_per_route(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    first = mod.sent(store, "m1", "webhook", 100.0)
    assert first["ok"] is True
    assert first["record"]["state"] == "awaiting_ack"
    assert first["record"]["attempts"] == [{"route": "webhook", "at": 100.0}]
    second = mod.sent(store, "m1", "file", 101.0)
    assert second["record"]["attempts"][-1]["route"] == "file"
    assert (mod.counters["sent"], mod.counters["retried"]) == (2, 1)
    unknown = mod.sent(store, "nope", "webhook", 102.0)
    assert unknown["ok"] is False
    assert mod.counters["sent"] == 2  # an unknown id records nothing


def test_sent_dead_letters_after_max_attempts_and_never_drops_the_message(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    for i in range(mod.MAX_ATTEMPTS):
        result = mod.sent(store, "m1", "webhook", 100.0 + i)
    record = result["record"]
    assert record["state"] == "dead"
    assert record["dead"]["reason"] == "max_attempts"
    assert record["dead"]["attempts"] == mod.MAX_ATTEMPTS
    assert mod.counters["dead_lettered"] == 1
    # never silently dropped: the message is still in the store and no longer due
    assert _record(store, "m1")["state"] == "dead"
    assert mod.due(store, 10 ** 6) == []
    # and it records no further attempt until it is replayed
    assert mod.sent(store, "m1", "webhook", 500.0)["ok"] is False


def test_red_first_receive_dedupes_and_a_repeat_never_acts_twice(tmp_path):
    mod = _module()
    mod.reset_counters()
    inbox = _store(tmp_path, "inbox.json")
    acted = []
    for _ in range(2):
        verdict = mod.receive(inbox, "m1", _payload())
        if verdict != "duplicate":
            acted.append(verdict)
    assert acted == ["received"]
    assert mod.counters["duplicates_refused"] == 1
    # the decision is durable: a re-read of the inbox store sees both deliveries counted
    assert json.loads(open(inbox, encoding="utf-8").read())["seen"]["m1"]["count"] == 2


def test_ack_completes_a_message_only_with_the_row_action_reference(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    without = mod.ack(store, "m1", None)
    assert without["ok"] is False
    assert "action" in without["why"]
    assert mod.ack(store, "m1", "   ")["ok"] is False
    assert mod.counters["acked"] == 0
    assert _record(store, "m1")["state"] == "due"  # an ack without the reference changes nothing
    done = mod.ack(store, "m1", "row t_row1 action 42")
    assert done["ok"] is True
    assert done["record"]["state"] == "acked"
    assert done["record"]["ack"]["action_ref"] == "row t_row1 action 42"
    assert mod.counters["acked"] == 1
    assert mod.due(store, 10 ** 6) == []  # an acked message is never resent
    # a repeat ack is refused: the action was applied once
    assert mod.ack(store, "m1", "row t_row1 action 42")["ok"] is False
    assert mod.counters["acked"] == 1
    # and an ack for a message nobody put is refused
    assert mod.ack(store, "ghost", "row t_row1 action 1")["ok"] is False


def test_a_late_action_ack_completes_a_dead_letter(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    for i in range(mod.MAX_ATTEMPTS):
        mod.sent(store, "m1", "webhook", 100.0 + i)
    # dead-lettering does not prove the receiver never acted: a late action still completes it
    late = mod.ack(store, "m1", "row t_row1 action 7")
    assert late["ok"] is True
    record = late["record"]
    assert record["state"] == "acked"
    assert record["late_ack"] is True
    assert record["dead"]["reason"] == "max_attempts"  # the dead-letter audit stays on the record
    assert (mod.counters["acked"], mod.counters["dead_lettered"]) == (1, 1)


def test_replay_moves_a_dead_letter_back_to_due_counted(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, "m1", _payload(), "t_row1")
    for i in range(mod.MAX_ATTEMPTS):
        mod.sent(store, "m1", "webhook", 100.0 + i)
    replayed = mod.replay(store, "m1")
    assert replayed["ok"] is True
    record = replayed["record"]
    assert record["state"] == "due"
    assert record["attempts"] == []  # a fresh attempt budget
    assert record["replays"]         # the replay is audited on the record
    assert mod.counters["replayed"] == 1
    assert [m["message_id"] for m in mod.due(store, 10 ** 6)] == ["m1"]
    # a live message is not replayable, and a replay of nothing is refused
    assert mod.replay(store, "m1")["ok"] is False
    assert mod.replay(store, "ghost")["ok"] is False
    assert mod.counters["replayed"] == 1


def test_stable_id_names_one_message_across_resends():
    mod = _module()
    same = mod.stable_id(_payload("same"), "t_row1")
    assert same == mod.stable_id(_payload("same"), "t_row1")
    assert same != mod.stable_id(_payload("other"), "t_row1")
    assert same != mod.stable_id(_payload("same"), "t_row2")


def test_a_non_string_id_still_names_one_message(tmp_path):
    mod = _module()
    mod.reset_counters()
    store = _store(tmp_path)
    mod.put(store, 7, _payload(), "t_row1")
    first = mod.sent(store, 7, "webhook", 100.0)
    assert first["ok"] is True
    assert [a["route"] for a in first["record"]["attempts"]] == ["webhook"]
    mod.sent(store, "7", "webhook", 101.0)  # the same id, spelled as the store spells it
    records = json.loads(open(store, encoding="utf-8").read())["messages"]
    assert len(records) == 1
    assert len(list(records.values())[0]["attempts"]) == 2


def test_receive_refuses_a_repeat_recorded_in_any_form(tmp_path):
    mod = _module()
    mod.reset_counters()
    inbox = _store(tmp_path, "inbox.json")
    mod.receive(inbox, "m1", _payload())
    with open(inbox, encoding="utf-8") as handle:
        data = json.load(handle)
    data["seen"]["m1"] = 5  # an older or hand-edited store still names the message
    with open(inbox, "w", encoding="utf-8") as handle:
        json.dump(data, handle)
    assert mod.receive(inbox, "m1", _payload()) == "duplicate"
    assert mod.counters["duplicates_refused"] == 1


def test_a_corrupt_store_is_refused_loudly_instead_of_losing_the_message(tmp_path):
    mod = _module()
    store = _store(tmp_path)
    with open(store, "w", encoding="utf-8") as handle:
        handle.write("{ not json")
    with pytest.raises(ValueError):
        mod.put(store, "m1", _payload(), "t_row1")


def test_reset_counters_zeroes_every_counter(tmp_path):
    mod = _module()
    mod.put(_store(tmp_path), "m1", _payload(), "t_row1")
    assert any(mod.counters.values())
    mod.reset_counters()
    assert all(value == 0 for value in mod.counters.values())


def test_module_docstring_names_research_source_and_counters():
    mod = _module()
    doc = mod.__doc__
    assert "sl-q11" in doc
    assert "2610.31916" in doc
    for name in ("put", "sent", "retried", "duplicates_refused", "acked",
                 "dead_lettered", "replayed"):
        assert name in doc