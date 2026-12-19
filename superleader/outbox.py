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

The store is driven, not merely kept. ``reconcile`` asks the caller-injected lookup
whether the row action or check already ran durably for a message - a poster that
timed out keeps its idempotency claim, so the retry is acked instead of applying the
event twice (source 2). ``redispatch`` drives the due list lane by lane: one
destination lane in flight per message, every attempt recorded through ``sent``
before its dispatch, an uncertain send (an exception, no ack) leaving the message
due rather than sent, and the next lane - never a fresh id - carrying the retry,
because retries are isolated by destination and nothing is dropped (source 6).
``receive`` takes an injectable lock so its dedupe decision is one atomic step
(source 1: the listener's replay check rejects the duplicate). A dead letter carries
an ``owner``, and only that owner replays it, counted and audited - the duplicate
action is the failure this exists to stop, and source 9 measured it at 508 of 1,906
consensus-team checks (27%) under limited radio while no source publishes a
production duplicate-action rate.

Counters exposed as its measure: put, sent, retried, duplicates_refused, acked,
dead_lettered, replays_refused, replayed.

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
    "replays_refused": 0,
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
        # the owner is a property of the message, not of one dead-lettering: a claim
        # made on an earlier dead letter survives the next one
        previous = record.get("dead") or {}
        record["dead"] = {"reason": "max_attempts", "at": now,
                          "attempts": len(record["attempts"]),
                          "owner": previous.get("owner")}
        counters["dead_lettered"] += 1
    else:
        record["state"] = "awaiting_ack"
    _write(store, data)
    return {"ok": True, "record": dict(record)}


class _NoLock:
    """A stand-in for no lock: a single-threaded caller has nothing to serialize."""

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


#: What ``receive`` wraps its decision in when the caller passes no lock.
_NO_LOCK = _NoLock()


def receive(inbox, message_id, payload, lock=None):
    """Receiver-side dedupe on the logical message id, as one atomic step.

    The first delivery is recorded and reported as ``received``; every later delivery
    of the same id is refused as ``duplicate``, so the requested action runs once even
    when the route repeats the message after a lost acknowledgement. The decision is
    written to the inbox store, so a restart does not replay the action either.

    ``lock`` is an injectable context manager, as ``threading.Lock`` is: the
    read-modify-write runs inside it, so two receivers that race on the same id cannot
    both read "not seen" and both act - the duplicate is refused instead of executing
    the task twice (source 1: the listener's replay check rejects the duplicate). With
    no lock the step keeps its single-threaded behaviour and the caller owns
    concurrency.
    """
    gate = lock if lock is not None else _NO_LOCK
    with gate:
        return _receive_locked(inbox, message_id, payload)


def _receive_locked(inbox, message_id, payload):
    """The dedupe decision's read-modify-write; the caller holds the lock around it.

    Nothing here may run outside the lock: the read, the count and the durable write
    are one step, so a repeat is refused on the store's own record of the first
    delivery rather than on a read that a racing receiver has not written yet.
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


def reconcile(store, message_id, asked, now):
    """Reconcile an uncertain prior action before any redispatch.

    ``asked(message_id)`` is caller-injected: it returns the row action or check
    reference the receiving side already durably recorded for this message, or None.
    A reference completes the message with it - one ack, no redelivery - so a retry
    after a timed-out attempt reconciles to the original id instead of applying the
    event twice (source 2: a poster that times out keeps its idempotency claim, so
    its retry gets a duplicate instead of a second application; source 7: query and
    durably reconcile the original message_id before any fresh dispatch). No
    reference leaves the message exactly as it was: an unanswered ask proves nothing
    about the receiver, so the message stays due for its own next attempt. A
    reconciliation nobody can see is a guess either way, so the no-reference
    decision is appended to the record with the caller's ``now``; the reference
    path completes through ``ack`` and carries that ack's own timestamp.
    """
    data = _load(store)
    record = _message(data, message_id)
    if record is None:
        return {"ok": False, "why": "no message %r in the store" % (message_id,)}
    if record.get("state") == "acked":
        return {"ok": True, "reconciled": True, "record": dict(record)}
    ref = asked(message_id) if asked is not None else None
    # a reference is accepted in any shape an ack accepts, by the same coercion
    ref = ref if isinstance(ref, str) else ("" if ref is None else str(ref))
    if ref.strip():
        done = ack(store, message_id, ref)
        if done["ok"]:
            return {"ok": True, "reconciled": True, "record": done["record"]}
        return {"ok": False, "why": done["why"]}
    record.setdefault("reconciles", []).append({"at": now, "action_ref": None})
    _write(store, data)
    return {"ok": True, "reconciled": False, "record": dict(record)}


def _next_route(routes, attempts):
    """The next lane for a message: the first route with no recorded attempt.

    When every route has been tried, the next lane is the one after the last attempt,
    which cycles back to the first route: the retry budget, not the lane list, is what
    stops a message, so a message whose every lane has failed still exhausts to a dead
    letter with an owner instead of stalling in the due list forever.
    """
    if not routes:
        return None
    # an attempt's route comes back from the store JSON-typed, so a lane is
    # compared by its string form: a non-string route is neither re-picked
    # forever nor skipped because its stored shape differs from the live one
    tried = [str(a.get("route")) for a in attempts if isinstance(a, dict)]
    for route in routes:
        if str(route) not in tried:
            return route
    if not tried:
        return routes[0]
    last = tried[-1]
    for index, route in enumerate(routes):
        if str(route) == last:
            return routes[(index + 1) % len(routes)]
    return routes[0]


def _is_ack(outcome):
    """True when a send's outcome carries a delivery ack; None or a blank is uncertain."""
    if outcome is None:
        return False
    if isinstance(outcome, str):
        return bool(outcome.strip())
    return bool(outcome)


def redispatch(store, routes, now, send, asked=None):
    """Redispatch every due message, one destination lane at a time, same logical id.

    The driver reads the due list, and for each message it reconciles the uncertain
    prior action first (``reconcile``): a message whose row action already ran is
    acked there and never redelivered. Only then does it send on the next route - the
    first route of ``routes`` with no recorded attempt on that message, cycling back to
    the first lane after a full pass - always under the message's existing logical id,
    so the receiver's dedupe sees a retry and not a second message (source 1: a
    resend carries the same envelope and the listener refuses the replay).

    Exactly one lane is in flight per message at a time and the lanes are isolated by
    destination: a lane whose send is uncertain - an exception, or no ack - advances to
    the next lane instead of stalling the message, and nothing is dropped because the
    message stays due (source 6: backpressure instead of dropping; one slow destination
    need not stall the others). Every attempt is recorded through ``sent`` before its
    dispatch, exactly as the notify wiring does, so a send that raises still leaves the
    attempt on the record - and every recorded attempt is a real one, including the
    attempt that spends the budget. A send whose outcome is uncertain leaves the message
    due rather than sent: this driver never marks a message sent, because only the
    receiver's row action completes one - a delivery ack only stops the lane advance.

    ``send(message_id, route, payload, row)`` performs the dispatch on one lane and
    returns the delivery ack or None; an exception from it is an uncertain outcome, not
    a crash of the driver. ``asked(message_id)``, when given, is the reconcile lookup
    (see ``reconcile``); with none, nothing is recorded to reconcile against. Returns
    one result per due message: its id, whether reconcile completed it, the routes
    dispatched on this pass, and the state the message ended in.
    """
    lanes = [route for route in (routes or [])]
    results = []
    for record in due(store, now):
        message_id = record.get("message_id")
        verdict = reconcile(store, message_id, asked, now)
        if not verdict["ok"]:
            results.append({"message_id": message_id, "reconciled": False,
                            "dispatched": [], "state": "unknown"})
            continue
        if verdict["reconciled"]:
            results.append({"message_id": message_id, "reconciled": True,
                            "dispatched": [], "state": verdict["record"].get("state")})
            continue
        current = verdict["record"]
        dispatched = []
        for _ in range(len(lanes)):
            route = _next_route(lanes, current.get("attempts") or [])
            if route is None:
                break
            attempt = sent(store, message_id, route, now)
            if not attempt["ok"]:
                break  # acked, dead or gone before this attempt: nothing to dispatch
            current = attempt["record"]
            dispatched.append(route)
            # the attempt is recorded before its dispatch, as the notify wiring does,
            # so a send that raises still leaves it on the record - and the recorded
            # attempt is a real one, even the attempt that spends the budget
            try:
                outcome = send(message_id, route, current.get("payload"),
                              current.get("row"))
            except Exception:
                outcome = None  # uncertain: the attempt stands, the message stays due
            if current.get("state") == "dead":
                break  # the budget is spent: an owned dead letter, not a drop
            if _is_ack(outcome):
                break  # this lane delivered: one lane at a time, wait for the action ack
        results.append({"message_id": message_id, "reconciled": False,
                        "dispatched": dispatched, "state": current.get("state")})
    return results


def replay(store, message_id, owner=None):
    """Move a dead-letter message back to due, counted and audited on the record.

    Replay is the only way a dead letter sends again: it resets the attempt budget and
    appends the reason it was dead-lettered to the message's replay history, so every
    replay stays visible on the record. A live or unknown message is refused.

    The dead-letter record carries an ``owner`` (source 4: protected dead-letter storage
    with audited authorized replay): the dead letter belongs to one named seat, and a
    replay is authorized only for that owner. A replay whose owner does not match is
    refused and counted, changing nothing - an unauthorized replay is a duplicate action
    waiting to happen. The first replay that names an owner claims the unowned dead
    letter for that seat, which is the explicit authorization the source asks for; an
    unowned dead letter still replays without an owner, as it did before, so an existing
    caller is never locked out by the claim. Every replay - owned or not - appends an
    audited entry with its time, owner and reason.
    """
    data = _load(store)
    record = _message(data, message_id)
    if record is None:
        return {"ok": False, "why": "no message %r in the store" % (message_id,)}
    if record.get("state") != "dead":
        return {"ok": False,
                "why": "message %r is %s: only a dead letter replays"
                       % (message_id, record.get("state"))}
    # an empty owner is no owner: naming nothing authorizes nothing
    owner = owner if isinstance(owner, str) and owner.strip() else None
    dead = dict(record.get("dead") or {})
    held = dead.get("owner")
    if held is not None and owner != held:
        counters["replays_refused"] += 1
        return {"ok": False,
                "why": "dead letter %r is owned by %r: a replay needs that owner"
                       % (message_id, held)}
    if held is None and owner is not None:
        dead["owner"] = owner  # the first owned replay claims this dead letter
        record["dead"] = dead
    acting = owner if owner is not None else held
    record["state"] = "due"
    record["attempts"] = []
    record.setdefault("replays", []).append(
        {"at": time.time(), "reason": dead.get("reason"), "owner": acting})
    _write(store, data)
    counters["replayed"] += 1
    return {"ok": True, "record": dict(record)}