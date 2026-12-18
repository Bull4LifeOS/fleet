"""superleader.outbox - a transactional, action-acked DM outbox with dead-letter.

What this does: records every accepted DM durably before any send, keeps one stable
logical message id across resends, lets the receiving side dedupe on that id, completes
a message only when the receiver records the row action or check it ran, and moves an
exhausted message to an owned dead letter that a counted, audited replay returns to due.
An accepted message is therefore never silently dropped, and a repeated delivery is
refused instead of acting twice. Transactional here means the durable record lands
before any send, as one atomic write, so a crash mid-send leaves the message due
instead of lost.

Research file and source it copies: docs/research/sl-q11.md (DM-DELIVERY), whose
"Take first" section builds this outbox. The mechanics it copies are source 4, the
a2a-dotnet durable push-sender guide (PR 571): durable admission before success, a
stable delivery ID across retries, persisted attempt state, transactional outbox
insertion, and protected dead-letter storage with reason, attempts, timestamps and
audited replay. The retry shape comes from source 7, Permission to Retry
(arXiv 2610.31916): reconcile the original message_id before any fresh dispatch - a
stable key, not a fresh one.

Counters exposed as its measure: put, sent, retried, duplicates_refused, acked,
dead_lettered, replayed.

The module is pure Python standard library and performs no network calls. The store is
one JSON file written by os.replace, so a crash mid-write cannot lose or truncate the
accepted messages a lead agent depends on.
"""

import hashlib
import json
import os
import tempfile
import time

from . import retry as _retry

#: Attempts one message gets before it moves to dead-letter; it is never silently
#: dropped, and no attempt past the budget is recorded until it is replayed.
MAX_ATTEMPTS = 3

#: First delay between two attempts of one message. The delay for the next attempt is
#: ``BACKOFF_BASE * 2 ** (attempts - 1)`` passed through retry._clamp_delay - the same
#: backoff formula retry.call uses - so there is never a second backoff formula.
BACKOFF_BASE = 0.5

#: The module's measure, mutated in place; reset_counters() starts a new window.
counters = {
    "put": 0,
    "sent": 0,
    "retried": 0,
    "duplicates_refused": 0,
    "acked": 0,
    "dead_lettered": 0,
    "replayed": 0,
}


def reset_counters():
    """Zero every counter so the next measurement window starts clean."""
    for name in counters:
        counters[name] = 0


def _freeze(payload):
    """Return a JSON round-trip of ``payload``: the record cannot drift from it.

    Freezing makes two things true: a mutation of the caller's dict after the put
    cannot change what the store holds, and two payloads compare equal only when their
    JSON forms match - which is what decides an idempotent re-put from a refused one.
    """
    return json.loads(json.dumps(payload, sort_keys=True, default=str))


def stable_id(payload, row=None):
    """The stable logical id of one message: same payload and row -> same id.

    A logical message keeps its id across routes and resends, so the receiver can
    dedupe on it and an uncertain prior action reconciles to the original id instead
    of dispatching a fresh one. Any change to the payload or the row it asks about
    names a different message.
    """
    seed = json.dumps({"payload": _freeze(payload), "row": row}, sort_keys=True, default=str)
    return hashlib.sha256(seed.encode("utf-8")).hexdigest()


def _load(store):
    """Read the store, returning its message and dedupe tables.

    A missing file is an empty store (nothing has been accepted yet); a file that is
    not a JSON object with those tables is refused loudly, because silently starting
    over would drop every accepted message a caller still believes is in the outbox.
    """
    path = os.fspath(store)
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        return {"messages": {}, "seen": {}}
    except ValueError as exc:
        raise ValueError("outbox store %s is not valid JSON: %s" % (path, exc))
    if not isinstance(data, dict):
        raise ValueError("outbox store %s does not hold a message table" % path)
    messages = data.setdefault("messages", {})
    seen = data.setdefault("seen", {})
    if not isinstance(messages, dict) or not isinstance(seen, dict):
        raise ValueError("outbox store %s does not hold a message table" % path)
    return data


def _write(store, data):
    """Write the store atomically: a temp file in its own directory, then os.replace.

    The durable record must exist before any send, and a crash mid-write must leave
    either the old store or the new one - never a truncated file that reads as an
    empty outbox.
    """
    path = os.fspath(store)
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(prefix=os.path.basename(path) + ".", suffix=".tmp", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, default=str)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def _key(message_id):
    """A store key: JSON object keys are strings, and an id names one message.

    A caller that passes a non-string id gets it coerced once, here, so a later lookup
    finds the record the earlier put wrote instead of silently creating a second one.
    """
    return message_id if isinstance(message_id, str) else str(message_id)


def _message(data, message_id):
    """The record for ``message_id`` in loaded store ``data``, or None."""
    record = data["messages"].get(_key(message_id))
    return record if isinstance(record, dict) else None


def put(store, message_id, payload, row):
    """Record one message durably, before any send.

    An id names one message forever: a second put of the same id with the same payload
    is idempotent and returns the record already stored, and one with a different
    payload is refused - the stored message never changes under an existing id.
    """
    data = _load(store)
    key = _key(message_id)
    record = _message(data, key)
    frozen = _freeze(payload)
    if record is not None:
        if record.get("payload") == frozen:
            return {"ok": True, "record": dict(record), "idempotent": True}
        counters["duplicates_refused"] += 1
        return {"ok": False,
                "why": "message id %r already names a different message: an id names one message forever"
                       % (message_id,)}
    record = {
        "message_id": key,
        "payload": frozen,
        "row": row,
        "state": "due",
        "attempts": [],
        "ack": None,
        "dead": None,
        "late_ack": False,
        "replays": [],
    }
    data["messages"][key] = record
    _write(store, data)
    counters["put"] += 1
    return {"ok": True, "record": dict(record), "idempotent": False}


def due(store, now):
    """The messages to (re)send at ``now``: never sent, or sent with no ack after backoff.

    A message with no attempt is always due. An unacked message is due again once its
    backoff after the last attempt has ended - the delay is retry.py's ``_clamp_delay``
    of ``BACKOFF_BASE * 2 ** (attempts - 1)``, never a second backoff formula (the same
    ``base * 2 ** i`` shape and the same clamp retry.call uses). Acked and dead-lettered
    messages are never due.
    """
    data = _load(store)
    out = []
    for record in data["messages"].values():
        if not isinstance(record, dict):
            continue
        state = record.get("state")
        if state == "due":
            out.append(record)
        elif state == "awaiting_ack":
            attempts = record.get("attempts") or []
            if not attempts:
                out.append(record)
                continue
            last = attempts[-1].get("at", 0.0)
            delay = _retry._clamp_delay(BACKOFF_BASE * (2 ** (len(attempts) - 1)), 0.0)
            if now >= last + delay:
                out.append(record)
    out.sort(key=lambda record: str(record.get("message_id")))
    return [dict(record) for record in out]


def sent(store, message_id, route, now):
    """Record one send attempt of a message on one route.

    After MAX_ATTEMPTS attempts with no ack the message moves to dead-letter with its
    reason and attempt history - never silently dropped - and records no further
    attempt until it is replayed.
    """
    data = _load(store)
    record = _message(data, message_id)
    if record is None:
        return {"ok": False, "why": "no message %r in the store" % (message_id,)}
    if record.get("state") in ("acked", "dead"):
        return {"ok": False,
                "why": "message %r is %s and records no attempt until replayed"
                       % (message_id, record.get("state"))}
    record.setdefault("attempts", []).append({"route": route, "at": now})
    counters["sent"] += 1
    if len(record["attempts"]) > 1:
        counters["retried"] += 1
    if len(record["attempts"]) >= MAX_ATTEMPTS:
        record["state"] = "dead"
        record["dead"] = {"reason": "max_attempts", "at": now,
                          "attempts": len(record["attempts"])}
        counters["dead_lettered"] += 1
    else:
        record["state"] = "awaiting_ack"
    _write(store, data)
    return {"ok": True, "record": dict(record)}


def receive(inbox, message_id, payload):
    """Receiver-side dedupe on the logical message id.

    The first delivery is recorded and reported as ``received``; every later delivery
    of the same id is refused as ``duplicate``, so the requested action runs once even
    when the route repeats the message after a lost acknowledgement. The decision is
    written to the inbox store, so a restart does not replay the action either.
    """
    data = _load(inbox)
    seen = data["seen"]
    if _key(message_id) in seen:
        # Any id already in the table names a message the receiver has: a repeat is
        # refused, so the action runs once even after a route repeats the delivery.
        entry = seen[_key(message_id)]
        if isinstance(entry, dict):
            entry["count"] = entry.get("count", 1) + 1
        _write(inbox, data)
        counters["duplicates_refused"] += 1
        return "duplicate"
    seen[_key(message_id)] = {"count": 1, "payload_hash": _hash(payload), "at": time.time()}
    _write(inbox, data)
    return "received"


def _hash(payload):
    """A stable digest of the frozen payload, for the receiver's audit of a repeat."""
    return hashlib.sha256(
        json.dumps(_freeze(payload), sort_keys=True, default=str).encode("utf-8")
    ).hexdigest()


def ack(store, message_id, action_ref):
    """Complete a message with the reference of the row action or check the receiver ran.

    Delivery is not done until the action is: an ack without that reference is refused,
    and so is an ack for a message the store does not hold or one already acked. A late
    ack on a dead-lettered message still completes it - dead-lettering does not prove
    the receiver never acted - and keeps the dead-letter audit on the record.
    """
    ref = action_ref if isinstance(action_ref, str) else ("" if action_ref is None else str(action_ref))
    if not ref.strip():
        return {"ok": False,
                "why": "an ack needs the row action or check reference the receiver recorded"}
    data = _load(store)
    record = _message(data, message_id)
    if record is None:
        return {"ok": False, "why": "no message %r in the store" % (message_id,)}
    if record.get("state") == "acked":
        return {"ok": False, "why": "message %r is already acked" % (message_id,)}
    record["ack"] = {"action_ref": ref, "at": time.time()}
    record["state"] = "acked"
    if record.get("dead") is not None:
        record["late_ack"] = True
    _write(store, data)
    counters["acked"] += 1
    return {"ok": True, "record": dict(record)}


def replay(store, message_id):
    """Move a dead-letter message back to due, counted and audited on the record.

    Replay is the only way a dead letter sends again: it resets the attempt budget and
    appends the reason it was dead-lettered to the message's replay history, so every
    replay stays visible on the record. A live or unknown message is refused.
    """
    data = _load(store)
    record = _message(data, message_id)
    if record is None:
        return {"ok": False, "why": "no message %r in the store" % (message_id,)}
    if record.get("state") != "dead":
        return {"ok": False,
                "why": "message %r is %s: only a dead letter replays"
                       % (message_id, record.get("state"))}
    dead = record.get("dead") or {}
    record["state"] = "due"
    record["attempts"] = []
    record.setdefault("replays", []).append(
        {"at": time.time(), "reason": dead.get("reason")})
    _write(store, data)
    counters["replayed"] += 1
    return {"ok": True, "record": dict(record)}