#!/usr/bin/env python3
"""phone_compute.py - THE COMPUTE CARD: a data slice + a small payload + a result shape + a nonce, and its door
(OFF-CARD-FORMAT, piece 3 of forge's PHONE-OFFLOAD plan, 11-17).

Why it exists: the phone's free seats take TEXT cards today (phone_dispatch.py -> phone_queue -> phone_runner.py).
A compute card is the second kind: the phone runs a few lines of python over a slice of real data and posts the
numbers, which is the CPU the plan moves off this laptop (piece 6 ports sweep_core's fresh-account read to one).

The card (schema b4l.phone_compute/1), one JSON object:

    {"schema": "b4l.phone_compute/1", "id": "c-1f3a2b4c5d6e", "nonce": "<16 hex>", "at": "<iso>",
     "kind": "compute", "slice": {"name": "xrp_close_64", "values": [0.51, ...]},
     "payload": {"fn": "mean_stdev", "args": {}}, "result": {"fields": ["n", "mean", "stdev", "last"]}}

- the SLICE is inline: the phone has no repository and no candle folder, and the card must be reproducible.
- the PAYLOAD is a NAME in FN plus numeric args, never code: a phone runs what this file already carries, so a
  result can always be re-run on the laptop (the twin) and compared bit for bit (piece 5 does the sampling).
  The door publishes only a name in PHONE_FNS too: the ones the B4L Seat app's own b4l_card.py carries (COMPUTE-FN-GATE).
- the RESULT SHAPE is the exact field list, in order; post_result refuses a result that misses or invents a field.
- the NONCE ties a result to its card: a result with the wrong nonce is refused, so an answer to an old card can
  never be read as an answer to a new one that reused its id.

THE DOOR, beside the queue door (same hub artifact space, same writer discipline as phone_dispatch.py):

    canonical state  engine/current/fleet/phone-compute.json      (slug phone-compute-card, writer engine)
    phone-readable   phone_runner/current/data/phone-compute.json (the runner's scoped token reads only its prefix)
    a phone's answer phone_runner/current/data/phone-cres-<id>.json

The state is ONE body (b4l.phone_compute_door/1) holding cards, leases and results, replaced on every publish with
history off - the queue's own rule. The laptop is the only writer and the arbiter: a claim and a post are pure
functions over that body, so two phones racing is one laptop decision, not a hub compare-and-swap the scoped token
could not do anyway (measured 11-14: the phone's token cannot read engine/current/ and holds no board rights).
The lease is the board's: {by, at, until}; a live lease refuses a second claim, an expired one is claimable, and
only the holder (or a seat after its lease expired) may post that card's result.

    python -X utf8 -B tools/phone_compute.py --selftest              fake hub, fake phone: no network, no hub write
    python -X utf8 -B tools/phone_compute.py --fixture               print the fixture card and its laptop result
    python -X utf8 -B tools/phone_compute.py --publish-fixture       publish the fixture card (engine's rel + mirror)
    python -X utf8 -B tools/phone_compute.py --claim phone_s23       claim the next open card for a seat
    python -X utf8 -B tools/phone_compute.py --post <id> --nonce N --result '<json>' --seat phone_s23
    python -X utf8 -B tools/phone_compute.py --show                  the door's state, one line per card
    python -X utf8 -B tools/phone_compute.py --ingest                post every answer the phones have left (OFF-INGEST)

THE ANSWER'S ROAD (OFF-INGEST, piece 7 of the plan, forge 11-17): the phone cannot write this door and this door
cannot see the phone_runner/ prefix, so both sides name the same file - phone_runner/current/data/phone-cres-<id>.json,
a b4l.phone_cres/1 body {schema, id, nonce, seat, ok, result, secs, at}, derived from the card's own id. The phone
writes it with write_answer() (which refuses a result off the card's field list), and the laptop reads it with
ingest() and posts it through post_result() - the door's nonce, shape and lease rules, unchanged, so a phone's answer
is worth exactly what a CLI post is worth. "No file" is a WAITING card, never a refusal; a hub that cannot answer
raises, because an outage read as "no answer yet" would report a working phone as silent.
"""
import argparse
import calendar
import hashlib
import json
import math
import os
import re
import secrets
import statistics
import sys
import time

SCHEMA_CARD = "b4l.phone_compute/1"
SCHEMA_DOOR = "b4l.phone_compute_door/1"
CANON_SLUG = "phone-compute-card"
CANON_AS = "engine"                                    # the writer the hub scopes engine/current/ to (the queue's rule)
CANON_REL = "engine/current/fleet/phone-compute-card.json"
MIRROR_AS = "phone_runner"                             # a SCOPED token reads only its own prefix (measured 11-14)
MIRROR_REL = "phone_runner/current/data/phone-compute.json"
LEASE_S = 900                                          # the board's default lease: a phone that died does not hold a card
SLICE_MAX = 20000                                      # a card is inline text: a whole candle file is not a card
CARD_MAX = 500                                         # one door body stays readable (and the phone's read small)


class Refused(Exception):
    """a claim or a post the door does not allow; the message is the reason a seat reads"""


class Garbled(ValueError):
    """a phone's answer file that is there but cannot be read as an answer (cut off mid-write, or JSON in no answer
    shape). It is that ONE card's fault, never the hub's: ingest() refuses the card by name and reads the next one
    (GARBLED-ANSWER, t_261121160933f1257a: one cut-off file stalled ingest for every card behind it)."""


def iso(now=None):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now if now is not None else time.time()))


def _ep(stamp):
    """an ISO UTC stamp to epoch seconds; None when unreadable (a lease nobody can read counts as expired)"""
    try:
        return calendar.timegm(time.strptime(str(stamp), "%Y-%m-%dT%H:%M:%SZ"))
    except (TypeError, ValueError):
        return None


# ----------------------------------------------------------------------------------------------- the payloads
def _values(card):
    sl = (card or {}).get("slice") or {}
    vals = sl.get("values") if isinstance(sl, dict) else None
    if not isinstance(vals, list) or not vals or len(vals) > SLICE_MAX:
        raise Refused("the slice must be a list of 1..%d numbers" % SLICE_MAX)
    out = []
    for v in vals:
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise Refused("every slice value must be a number, got %r" % (v,))
        out.append(v)
    return out


def _args(card, allowed=()):
    a = (card.get("payload") or {}).get("args") or {}
    if not isinstance(a, dict):
        raise Refused("payload.args must be an object")
    extra = [k for k in a if k not in allowed]
    if extra:
        raise Refused("unknown payload arg(s): %s" % ", ".join(sorted(extra)))
    for k, v in a.items():
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise Refused("payload arg %s must be a number" % k)
    return a


def _fn_mean_stdev(card):
    v = _values(card)
    _args(card)
    return {"n": len(v), "mean": statistics.fmean(v), "stdev": statistics.pstdev(v), "last": v[-1]}


def _fn_minmax(card):
    v = _values(card)
    _args(card)
    lo, hi = min(v), max(v)
    return {"n": len(v), "min": lo, "max": hi, "span": hi - lo}


def _fn_pct_change(card):
    v = _values(card)
    a = _args(card, allowed=("lag",))
    lag = int(a.get("lag", 1))
    if lag < 1 or lag >= len(v):
        raise Refused("lag must be 1..%d for this slice" % (len(v) - 1))
    first, last = v[0], v[-1]
    if first == 0:
        raise Refused("pct_change over a slice whose first value is 0")
    return {"n": len(v), "pct": (last - first) / abs(first) * 100.0,
            "step_pct": (v[lag] - first) / abs(first) * 100.0}


def _fn_fresh_read(card):
    v = _values(card)
    a = _args(card, allowed=())
    n = len(v)
    if n < 2:
        raise Refused("fresh_read needs at least 2 values")
    mean = statistics.fmean(v)
    stdev = statistics.pstdev(v)
    lo, hi = min(v), max(v)
    # linear slope over the slice (least squares), a deterministic summary of the fresh account's trend
    xs = list(range(n))
    mx = sum(xs) / n
    my = mean
    vx = sum((x - mx) ** 2 for x in xs)                    # xs = range(n) with n >= 2 (the floor above), so vx >= 0.5:
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, v)) / vx     # this division is never by zero (FREE-PLANTS mut 5)
    return {"n": n, "mean": mean, "stdev": stdev, "min": lo, "max": hi, "last": v[-1], "slope": slope}


FN = {"mean_stdev": _fn_mean_stdev, "minmax": _fn_minmax, "pct_change": _fn_pct_change, "fresh_read": _fn_fresh_read}

# COMPUTE-FN-GATE (engine 11-28, measured): card c-da010aab4f53 (fn fresh_read, published 11-24) failed on both phones
# every 5 s for 4 days - "unknown payload fn 'fresh_read' (the phone only runs what this file carries)". fresh_read
# joined FN above on 11-16 (85de5848); the B4L Seat app's own copy of the payloads (app/src/main/python/b4l_card.py,
# its FN) never got it, and add_card checked only that the LAPTOP could run a card. FN is what the laptop twin runs;
# PHONE_FNS is what the app runs, and the door publishes only those. A name joins PHONE_FNS only once the app's
# b4l_card.py carries it at its master: the selftest (and tools/test_phone_compute_fn_gate.py) read that file and
# refuse a PHONE_FNS name it lacks. The gate itself never reads another repo, so it holds on any machine.
# PHONE-FNS-FRESH (engine 11-29, row t_26112905082130dfba): B4L Seat 1.88 (b4l-seat master e11b0f7, installed on both
# phones, twin parity 7/7 on fixture_fresh_read.json) carries fresh_read, so the door may publish it again.
PHONE_FNS = ("mean_stdev", "minmax", "pct_change", "fresh_read")
APP_REPO = (os.environ.get("B4L_SEAT_GIT")                                    # the app checkout (no remote: its master)
            or os.path.join(os.path.expanduser("~"), "B4L_Android", "b4l-seat"))
APP_CARD_REL = "app/src/main/python/b4l_card.py"


def phone_can_run(card):
    """True when the B4L Seat app carries this card's payload, so a phone can answer it (the door's publish rule)"""
    return ((card or {}).get("payload") or {}).get("fn") in PHONE_FNS


def app_fns_in(src):
    """the payload names an app b4l_card.py source carries: the string keys of its top-level `FN = {...}`, read with
    ast (the app's file is parsed, never imported or run)"""
    import ast
    for node in ast.parse(src).body:
        targets = (node.targets if isinstance(node, ast.Assign)
                   else [node.target] if isinstance(node, ast.AnnAssign) else [])      # FN = {...} or FN: dict = {...}
        if (any(isinstance(t, ast.Name) and t.id == "FN" for t in targets) and isinstance(node.value, ast.Dict)):
            names = tuple(k.value for k in node.value.keys if isinstance(k, ast.Constant) and isinstance(k.value, str))
            if names:                                      # no name read is an unreadable app file, never "carries nothing"
                return names
    raise ValueError("the app's %s has no top-level FN = {...} with payload names" % APP_CARD_REL)


def app_fns(repo=APP_REPO, ref="master"):
    """the app's own payload names, from b4l_card.py at its newest `ref` (git show: read only, the work tree is never
    touched). None when this machine has no app checkout - the cross-check is skipped, the gate still holds. An app
    checkout whose file cannot be read at that ref RAISES: a moved file must not read as "the check passed"."""
    if not os.path.isdir(repo):
        return None
    import subprocess
    p = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (ref, APP_CARD_REL)], capture_output=True, timeout=30)
    if p.returncode != 0:
        raise RuntimeError("git show %s:%s in %s: %s" % (ref, APP_CARD_REL, repo,
                                                         p.stderr.decode("utf-8", "replace").strip()[:200]))
    return app_fns_in(p.stdout.decode("utf-8"))


def run_card(card):
    """the LAPTOP TWIN: run a card here, exactly as a phone would. Returns {field: value} in the card's shape."""
    shape = list((card or {}).get("result", {}).get("fields") or [])
    if not shape:
        raise Refused("the card names no result fields")
    fn = FN.get((card.get("payload") or {}).get("fn"))
    if fn is None:
        raise Refused("unknown payload %r (known: %s)" % ((card.get("payload") or {}).get("fn"), ", ".join(sorted(FN))))
    out = fn(card)
    if sorted(out) != sorted(shape):                       # exactly the card's fields: a field has a name, not a place
        raise Refused("payload %s returns %s, the card asks for %s" % (card["payload"]["fn"], list(out), shape))
    return {k: out[k] for k in shape}                      # in the card's order, as the phone's run_card returns them


# ----------------------------------------------------------------------------------------------- the card
def _card_id(sl, payload, fields):
    raw = json.dumps({"slice": sl, "payload": payload, "result": fields}, sort_keys=True, separators=(",", ":"))
    return "c-" + hashlib.sha1(raw.encode("utf-8")).hexdigest()[:12]


def new_card(slice_name, values, fn, args=None, fields=None, nonce=None, now=None):
    """build and validate a card; the id is its content, the nonce is fresh unless given (a replay wants the same one)"""
    payload = {"fn": str(fn), "args": dict(args or {})}
    card = {"schema": SCHEMA_CARD, "at": iso(now), "kind": "compute",
            "slice": {"name": str(slice_name), "values": list(values)},
            "payload": payload, "result": {"fields": list(fields or [])}}
    if not card["result"]["fields"]:                       # the payload itself names the shape (a card that cannot run
        impl = FN.get(payload["fn"])                       # here is never published)
        if impl is None:
            raise Refused("unknown payload %r (known: %s)" % (payload["fn"], ", ".join(sorted(FN))))
        card["result"]["fields"] = list(impl(card))
    run_card(card)                                         # full validation against the declared shape
    card["id"] = _card_id(card["slice"], payload, card["result"]["fields"])
    card["nonce"] = nonce or secrets.token_hex(8)
    return card


FIXTURE = {
    "slice": "xrp_1m_close_64",
    "values": [0.5123, 0.5141, 0.5109, 0.5177, 0.5192, 0.5168, 0.5214, 0.5231,
               0.5206, 0.5188, 0.5225, 0.5259, 0.5244, 0.5267, 0.5238, 0.5215,
               0.5197, 0.5223, 0.5256, 0.5278, 0.5302, 0.5287, 0.5264, 0.5241,
               0.5229, 0.5252, 0.5281, 0.5305, 0.5331, 0.5312, 0.5298, 0.5327,
               0.5351, 0.5374, 0.5349, 0.5326, 0.5307, 0.5283, 0.5301, 0.5328,
               0.5355, 0.5381, 0.5406, 0.5388, 0.5365, 0.5342, 0.5321, 0.5297,
               0.5274, 0.5299, 0.5324, 0.5348, 0.5372, 0.5396, 0.5421, 0.5404,
               0.5382, 0.5359, 0.5336, 0.5358, 0.5385, 0.5412, 0.5438, 0.5461],
}


FRESH_FIXTURE = {
    "slice": "xrp_fresh_account_32",
    "values": [100.0, 101.2, 99.8, 102.1, 100.5, 101.7, 103.2, 102.4,
               101.0, 102.8, 104.1, 103.5, 102.0, 103.9, 105.2, 104.7,
               103.1, 104.8, 106.0, 105.3, 103.9, 105.6, 107.1, 106.4,
               104.8, 106.5, 108.0, 107.2, 105.6, 107.3, 108.9, 108.1],
}


def fresh_fixture_card(now=None):
    """the fresh-account compute card: one account slice, the laptop's result as its shape (bit-for-bit twin)"""
    return new_card(FRESH_FIXTURE["slice"], FRESH_FIXTURE["values"], "fresh_read", now=now)


def fixture_card(now=None):
    """the ONE card both sides are checked on: fixed numbers, a fresh nonce, the laptop's result as its shape"""
    return new_card(FIXTURE["slice"], FIXTURE["values"], "mean_stdev", now=now)


# ----------------------------------------------------------------------------------------------- the door
def empty_door(now=None):
    return {"schema": SCHEMA_DOOR, "at": iso(now), "cards": [], "leases": {}, "results": []}


def _live(state, card_id, now):
    lease = (state.get("leases") or {}).get(card_id)
    if not lease:
        return None
    until = _ep(lease.get("until"))
    if until is None or until <= now:
        return None
    return lease


def done(state, card_id):
    return any(r.get("card") == card_id for r in (state.get("results") or []))


def open_cards(state, now=None):
    """the cards a seat may take now: not done, no live lease, oldest first"""
    now = now if now is not None else time.time()
    out = [c for c in (state.get("cards") or [])
           if not done(state, c.get("id")) and not _live(state, c.get("id"), now)]
    return sorted(out, key=lambda c: str(c.get("at") or ""))


def add_card(state, card, now=None):
    """publish a card into the state; the same id is refused, so a re-publish of the same content writes nothing"""
    if any(c.get("id") == card.get("id") for c in state.get("cards") or []):
        raise Refused("a card %s is already open or done" % card.get("id"))
    run_card(card)                                         # validated here too: the door never stores a card that cannot run
    if not phone_can_run(card):                            # ...here OR on the phone (COMPUTE-FN-GATE, 11-28)
        raise Refused("payload %r is not in the phone app's %s (the phones run only %s): a phone would fail this card "
                      "on every pass" % ((card.get("payload") or {}).get("fn"), APP_CARD_REL, ", ".join(PHONE_FNS)))
    if len(state.get("cards") or []) >= CARD_MAX:
        raise Refused("the door holds %d cards, its limit" % CARD_MAX)
    state.setdefault("cards", []).append(dict(card))
    state["at"] = iso(now)
    return card


def claim(state, seat, lease_s=LEASE_S, now=None, card_id=None):
    """take the next open card (or one named), with the board's lease. Returns (state, card)."""
    now = now if now is not None else time.time()
    seat = str(seat or "").strip()
    if not seat:
        raise Refused("a claim names the seat")
    if card_id:
        card = next((c for c in state.get("cards") or [] if c.get("id") == card_id), None)
        if card is None:
            raise Refused("no card %s in the door" % card_id)
        if done(state, card_id):
            raise Refused("card %s is already answered" % card_id)
        live = _live(state, card_id, now)
        if live:
            raise Refused("card %s is leased by %s until %s" % (card_id, live.get("by"), live.get("until")))
    else:
        opens = open_cards(state, now)
        if not opens:
            raise Refused("no open card")
        card = opens[0]
    leases = state.get("leases") or {}                     # "leases": null is a door with none, as _live reads it
    leases[card["id"]] = {"by": seat, "at": iso(now), "until": iso(now + float(lease_s))}
    state["leases"], state["at"] = leases, iso(now)
    return state, card


def post_result(state, card_id, nonce, seat, result, now=None):
    """record a phone's result: the nonce ties it to its card, the shape must match, the lease must be this seat's."""
    now = now if now is not None else time.time()
    card = next((c for c in state.get("cards") or [] if c.get("id") == card_id), None)
    if card is None:
        raise Refused("no card %s in the door" % card_id)
    if done(state, card_id):
        raise Refused("card %s is already answered" % card_id)
    if str(nonce or "") != str(card.get("nonce") or ""):
        raise Refused("the nonce does not match card %s" % card_id)
    lease = (state.get("leases") or {}).get(card_id) or {}
    if lease.get("by") and lease.get("by") != str(seat) and _live(state, card_id, now):
        raise Refused("card %s is leased by %s until %s" % (card_id, lease.get("by"), lease.get("until")))
    if not isinstance(result, dict):
        raise Refused("the result must be an object of the card's fields")
    fields = list((card.get("result") or {}).get("fields") or [])
    # COMPUTE-INGEST: exactly the card's fields, in any order - a JSON object has no order, and the app's JSON writes its
    # keys sorted ('last, mean, n, stdev' for 'n, mean, stdev, last'); the record keeps the card's own order
    if sorted(result) != sorted(fields) or len(result) != len(fields):
        raise Refused("the result must carry exactly %s, got %s" % (fields, list(result)))
    result = {k: result[k] for k in fields}
    for k, v in result.items():
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise Refused("field %s must be a number, got %r" % (k, v))
        if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
            raise Refused("field %s is not a finite number" % k)
    results = state.get("results") or []
    results.append({"card": card_id, "nonce": str(nonce), "seat": str(seat), "result": result, "at": iso(now)})
    state["results"] = results
    (state.get("leases") or {}).pop(card_id, None)
    state["at"] = iso(now)
    return state


# --------------------------------------------------------------------------------------- OFF-INGEST (piece 7, forge)
# The door cannot see the phone_runner/ prefix and the phone cannot write engine/current/, so an answer crosses the gap
# through ONE rel both sides can name: the card's own id. The phone writes it, the laptop reads it and posts it through
# post_result's own rules (nonce, shape, lease) - the door stays the single arbiter, and a phone never writes the door.
SCHEMA_CRES = "b4l.phone_cres/1"


def cres_rel(card_id):
    """where a phone leaves its answer: derived from the card id, so neither side has to be told the other's rel"""
    return "phone_runner/current/data/phone-cres-%s.json" % str(card_id)


def write_answer(factory, card, seat, result, secs=0.0, ok=True, now=None):
    """THE PHONE'S SIDE: publish this card's answer as the file the laptop reads. Refuses an answer that is off the
    card's own field list, so a bad answer never becomes a file that looks like a good one."""
    now = now if now is not None else time.time()
    fields = list((card.get("result") or {}).get("fields") or [])
    if ok and list(result or {}) != fields:
        # a FAILED run (ok=False) carries no numbers and must still be able to say so: ingest() refuses it by name
        # ("the phone could not run the card"), so no bad answer ever becomes a good one (PHONE-COMPUTE-POST).
        raise Refused("the answer must carry exactly %s, got %s" % (fields, list(result or {})))
    body = {"schema": SCHEMA_CRES, "id": str(card.get("id")), "nonce": str(card.get("nonce") or ""),
            "seat": str(seat or ""), "ok": bool(ok), "result": dict(result or {}), "secs": round(float(secs), 3),
            "at": iso(now)}
    h = factory(MIRROR_AS)
    r = h.call("/api/artifacts", {"slug": "phone-cres-%s" % card.get("id"), "type": "data", "ext": "json",
                                 "history": False, "title": "a compute card's answer from %s" % (seat or "a phone"),
                                 "body": json.dumps(body, indent=1)})   # NOT sorted: the result keeps the card's ORDER
    return (r.get("rel") if isinstance(r, dict) else None) or cres_rel(card.get("id"))


# COMPUTE-INGEST (engine 11-20 17:5xZ, measured on the hub): the B4L Seat app publishes its answer under ITS OWN
# identity, so the hub files it at <device>/current/data/phone-cres-<id>.json, and in the app's own shape
# {card, nonce, device, result} (Compute.postPayload). The laptop read only phone_runner/... in the b4l.phone_cres/1
# shape, so card c-ebc2280a1235 sat answered by BOTH phones and unread: the door kept it, each phone skipped it as done,
# and the lane did nothing. The laptop now also reads each phone's own folder and takes the app's shape.
PHONE_DEVICES = ("phone_s23", "phone_honor")


def answer_rels(card_id):
    """every place a phone's answer to this card can be: the shared mirror name first, then each phone's own folder"""
    return [cres_rel(card_id)] + ["%s/current/data/phone-cres-%s.json" % (d, card_id) for d in PHONE_DEVICES]


def as_cres(body):
    """a phone answer in either shape as a b4l.phone_cres/1 body, or None when it is neither"""
    if not isinstance(body, dict):
        return None
    if body.get("schema") == SCHEMA_CRES:
        return body
    if body.get("card") and isinstance(body.get("result"), dict):          # the app's shape (Compute.postPayload)
        try:
            secs = float(body.get("secs") or 0)
        except (TypeError, ValueError):                    # information only: a junk one must not cost a good answer
            secs = 0.0
        return {"schema": SCHEMA_CRES, "id": str(body.get("card")), "nonce": str(body.get("nonce") or ""),
                "seat": str(body.get("device") or ""), "ok": bool(body.get("ok", True)),
                "result": dict(body["result"]), "secs": secs, "at": str(body.get("at") or "")}
    return None


def _missing(e):
    """True only for the hub's own "no such file": its status, or a message that STARTS with it (cc.py raises
    "HTTP 404 ..."). "404" anywhere else (a card id, a rel inside a 403) is a hub fault, never an absent file"""
    return getattr(e, "code", None) == 404 or re.match(r"(HTTP )?404\b", str(e)) is not None


def read_answer(factory, card_id):
    """THE LAPTOP'S SIDE: the phone's answer, or None when it has not left one yet.

    A MISSING file is "not yet" - that is a waiting card, not a failure. Any other error is raised: a hub outage
    read as "no answer" would report a working phone as silent (the door's load() rule, one prefix over).
    COMPUTE-INGEST: every place in answer_rels() is read, in that order; the first answer found wins. The shared name is
    read as phone_runner (a scoped token reads only its own prefix, measured 11-14); a phone's own folder as engine,
    the laptop's full reader (phone_runner gets a 404 there, measured 11-20)."""
    for rel in answer_rels(card_id):
        h = factory(MIRROR_AS if rel.startswith("phone_runner/") else CANON_AS)
        try:
            got = h.call("/api/artifacts/read?rel=" + rel) or {}
        except Exception as e:                             # noqa: BLE001
            if _missing(e):
                continue
            raise
        try:                                               # only the BODY is the phone's: a hub error above still raises
            body = as_cres(json.loads(got.get("body") or "null"))
        except (TypeError, ValueError) as e:               # cut off mid-write, or a field as_cres cannot read
            raise Garbled("%s: %s: %s" % (rel, type(e).__name__, str(e)[:120])) from e
        if body is None:
            raise Garbled("%s is not a %s body" % (rel, SCHEMA_CRES))
        return body
    return None


def ingest(state, factory, now=None, log=None):
    """OFF-INGEST: post every answer the phones have already left, and say what is waiting.

    Returns (state, report) with posted ids, refused {card, why} and waiting (a card with no answer file yet). The
    door is saved by the caller, exactly as a claim or a post from the CLI would be; this function only decides."""
    now = now if now is not None else time.time()
    log = log or (lambda m: None)
    posted, refused, waiting = [], [], []
    for c in state.get("cards") or []:
        cid = c.get("id")
        if done(state, cid):
            continue
        try:
            body = read_answer(factory, cid)               # None = the phone has not answered yet
        except Garbled as e:                               # this card's file only; a hub error is not caught here
            refused.append({"card": cid, "why": "garbled answer: %s" % e})
            continue
        if body is None:
            waiting.append(cid)
            continue
        if str(body.get("id") or "") != str(cid):
            refused.append({"card": cid, "why": "the answer names card %r, not %r" % (body.get("id"), cid)})
            continue
        if not body.get("ok", True):
            refused.append({"card": cid, "why": "the phone could not run the card"})
            continue
        try:
            state = post_result(state, cid, body.get("nonce"), body.get("seat"), body.get("result"), now)
            posted.append(cid)
            log("posted %s by %s" % (cid, body.get("seat")))
        except Refused as e:
            refused.append({"card": cid, "why": str(e)})
    return state, {"posted": posted, "refused": refused, "waiting": len(waiting)}


def hub_for(name):
    """the hub client cc.py builds for one identity (its token is read by NAME and never printed)"""
    sys.path.insert(0, os.path.join(os.path.expanduser("~"), "B4L_CommandCenter"))
    from cc import Hub
    return Hub(name)


def publish(hub, state):
    """write the canonical door body; returns its rel"""
    r = hub.call("/api/artifacts", {"slug": CANON_SLUG, "type": "fleet", "ext": "json", "history": False,
                                    "title": "The compute card door: cards, leases and results (b4l.phone_compute_door/1)",
                                    "body": json.dumps(state, indent=1, sort_keys=True)})
    return r.get("rel") if isinstance(r, dict) else None


def mirror(factory, state, now=None):
    """the copy the phone's scoped token can read: the open cards only (a done or leased card is not offered).

    PHONE-COMPUTE-POST (forge, 11-17): returns (rel, error). The error used to be swallowed (`except: return None`),
    so a mirror that failed to publish stayed on the hub offering a card the door had already answered - the phone ran
    it, and its answer was refused by post_result() or dropped by ingest() as "already answered". A phone that is
    handed a done card can never post, which is the header's "0 card(s) done, last one failed: the result could not be
    posted". A missing phone identity is still not a crash (the canonical body stands): it is a named error now.
    """
    body = {"schema": SCHEMA_DOOR, "at": iso(now), "cards": open_cards(state, now), "leases": {}, "results": []}
    try:
        h = factory(MIRROR_AS)
        r = h.call("/api/artifacts", {"slug": "phone-compute", "type": "data", "ext": "json", "history": False,
                                      "title": "The compute cards open to a phone (same cards as the door, open only)",
                                      "body": json.dumps(body, indent=1, sort_keys=True)})
        rel = (r.get("rel") if isinstance(r, dict) else None) or MIRROR_REL
        return rel, None
    except Exception as e:                                # noqa: BLE001 (no phone identity: the canonical body stands)
        return None, "%s: %s" % (type(e).__name__, str(e)[:160])


def mirror_drift(state, mirror_body, now=None):
    """the ids the MIRROR still offers that the door does not offer now (answered, leased, or gone from the door).

    A non-empty answer is the trap this row measured: every one of these cards costs a phone a full run whose result
    can never be posted. `--show`, `--claim`, `--post` and `--ingest` publish the mirror from the door they loaded, so
    one laptop run clears it; this function is what says it was there.
    """
    offered = [str(c.get("id")) for c in ((mirror_body or {}).get("cards") or []) if c.get("id")]
    open_now = {str(c.get("id")) for c in open_cards(state, now)}
    return [i for i in offered if i not in open_now]


def load(hub):
    """the door body from the canonical rel.

    A MISSING artifact is an empty door (the first publish). A HUB ERROR is raised, never read as "empty": a run that
    took an outage for an empty door would publish the empty body back and wipe every card, lease and result on it.
    """
    try:
        got = hub.call("/api/artifacts/read?rel=" + CANON_REL) or {}
    except Exception as e:                                 # noqa: BLE001
        if _missing(e):
            return empty_door()
        raise
    try:
        body = json.loads(got.get("body") or "")
    except ValueError:
        raise                                            # a body we cannot read is not an empty door either
    if not isinstance(body, dict) or body.get("schema") != SCHEMA_DOOR:
        raise ValueError("%s is not a %s body" % (CANON_REL, SCHEMA_DOOR))
    return body


def save(factory, state, now=None):
    """publish the canonical body and the phone's mirror; (canon_rel, mirror_rel, mirror_error)

    A mirror failure is returned, never swallowed: the door is the truth and the mirror is the phone's only view of it,
    so a stale mirror is a fault the caller must be able to print (PHONE-COMPUTE-POST)."""
    canon = publish(factory(CANON_AS), state)
    mir, err = mirror(factory, state, now)
    return canon, mir, err


# ----------------------------------------------------------------------------------------------- selftest
def selftest():
    class FakeHub:
        arts = {}                                          # one store shared by every identity, as the hub is

        def __init__(self, who="engine"):
            self.who = who

        def call(self, path, body=None):
            if path == "/api/artifacts" and body:
                kind = "fleet" if body.get("type") == "fleet" else "data"      # the hub's own rel rule
                rel = "%s/current/%s/%s.%s" % (self.who, kind, body["slug"], body.get("ext") or "json")
                self.arts[rel] = body["body"]
                return {"rel": rel}
            if path.startswith("/api/artifacts/read"):
                rel = path.split("rel=", 1)[-1]
                if rel not in self.arts:
                    raise RuntimeError("404 " + rel)
                return {"body": self.arts[rel]}
            raise RuntimeError("fake hub: unknown call " + path)

    factory = lambda name: FakeHub(name)                  # noqa: E731
    now = 1_800_000_000.0
    card = fixture_card(now)
    twin = run_card(card)

    # 1. the fixture card is well formed and its twin is stable
    assert card["schema"] == SCHEMA_CARD and card["id"].startswith("c-") and len(card["nonce"]) == 16, card
    assert twin == run_card(fixture_card(now)), "the laptop twin must be deterministic"
    assert card["result"]["fields"] == ["n", "mean", "stdev", "last"], card["result"]

    # 2. a bad card never enters the door (a payload that cannot run here is refused at the door, not on the phone)
    st = empty_door(now)
    bad = dict(card, payload={"fn": "no_such_fn", "args": {}})
    try:
        add_card(st, bad, now)
        raise AssertionError("an unknown payload must be refused")
    except Refused:
        pass
    assert st["cards"] == []

    # 3. publish -> claim -> post -> read back: the result equals the laptop twin, bit for bit
    add_card(st, card, now)
    st, got = claim(st, "phone_s23", lease_s=LEASE_S, now=now)
    assert got["id"] == card["id"] and st["leases"][card["id"]]["by"] == "phone_s23"
    st = post_result(st, card["id"], card["nonce"], "phone_s23", twin, now=now + 5)
    assert st["results"][0]["result"] == twin, "the posted result must read back as the twin, field for field"
    assert card["id"] not in st["leases"], "a posted card drops its lease"

    # 4. a claimed card cannot be claimed twice: another seat is refused while the lease is live
    st2 = empty_door(now)
    add_card(st2, card, now)
    st2, _ = claim(st2, "phone_s23", lease_s=60, now=now)
    try:                                                  # the next-card door does not even offer it
        claim(st2, "phone_honor", lease_s=60, now=now + 10)
        raise AssertionError("a live lease must not offer the card to another seat")
    except Refused as e:
        assert "no open card" in str(e), e
    try:                                                  # and naming it says who holds it
        claim(st2, "phone_honor", lease_s=60, now=now + 10, card_id=card["id"])
        raise AssertionError("a live lease must refuse a second claim")
    except Refused as e:
        assert "leased by phone_s23" in str(e), e
    try:                                                  # the holder cannot re-claim it either (one lease per card)
        claim(st2, "phone_s23", lease_s=60, now=now + 10, card_id=card["id"])
        raise AssertionError("a live lease must refuse a re-claim")
    except Refused:
        pass
    # ...but an EXPIRED lease is claimable (the board's rule), and the second seat then holds it
    st3, _ = claim(st2, "phone_honor", lease_s=60, now=now + 61, card_id=card["id"])
    assert st3["leases"][card["id"]]["by"] == "phone_honor", st3["leases"]

    # 5. the nonce ties the result to the card
    st4 = empty_door(now)
    add_card(st4, card, now)
    st4, _ = claim(st4, "phone_s23", now=now)
    try:
        post_result(st4, card["id"], "0" * 16, "phone_s23", twin, now=now + 1)
        raise AssertionError("a wrong nonce must be refused")
    except Refused as e:
        assert "nonce" in str(e), e
    assert st4["results"] == [], "a refused result writes nothing"

    # 6. the result shape is the card's, field for field: a missing field, an extra field and a non-number are refused
    for bad_result in ({"n": 1, "mean": 1.0, "stdev": 0.0}, dict(twin, extra=1), dict(twin, mean="a")):
        try:
            post_result(dict(st4), card["id"], card["nonce"], "phone_s23", bad_result, now=now + 2)
            raise AssertionError("a result off the card's shape must be refused: %r" % (bad_result,))
        except Refused:
            pass
    # ...and a seat that does not hold the lease cannot post while it is live
    try:
        post_result(dict(st4), card["id"], card["nonce"], "phone_honor", twin, now=now + 2)
        raise AssertionError("a non-holder must not post a live card")
    except Refused:
        pass

    # 7. a done card is never offered or claimed again
    st5 = empty_door(now)
    add_card(st5, card, now)
    st5, _ = claim(st5, "phone_s23", now=now)
    st5 = post_result(st5, card["id"], card["nonce"], "phone_s23", twin, now=now + 3)
    assert open_cards(st5, now + 4) == [], "a done card must not be offered"
    try:
        claim(st5, "phone_honor", card_id=card["id"], now=now + 4)
        raise AssertionError("a done card must not be claimable")
    except Refused:
        pass

    # 8. the door round-trips through a hub, and the phone's mirror offers only the open cards
    h = FakeHub("engine")
    state = load(h)
    assert state["schema"] == SCHEMA_DOOR and state["cards"] == [], "an unpublished door reads as empty"
    state = empty_door(now)
    add_card(state, card, now)
    canon, mir, merr = save(factory, state, now)
    assert canon == CANON_REL, canon
    assert mir == MIRROR_REL and merr is None, (mir, merr)
    back = json.loads(h.arts[CANON_REL])
    assert back["cards"][0]["id"] == card["id"] and back["cards"][0]["nonce"] == card["nonce"]
    assert load(h)["cards"][0]["id"] == card["id"], "publish then read back must return the card"
    assert json.loads(h.arts[MIRROR_REL])["cards"][0]["id"] == card["id"], "the mirror carries the open card"
    claimed, _ = claim(back, "phone_s23", now=now)
    assert open_cards(claimed, now) == [], "a card under a live lease is not open"

    # 9. the door refuses a second publish of the same card (the same content is one card, not two)
    try:
        add_card(dict(state), card, now)
        raise AssertionError("the same card id must not be added twice")
    except Refused:
        pass

    # 10. a hub that cannot answer is NOT an empty door: reading empty would let the next publish wipe cards, leases
    # and results (the outage would look like a fresh door). A 404 is the only "never published".
    class DeadHub:
        def call(self, path, body=None):
            raise RuntimeError("connection refused")
    try:
        load(DeadHub())
        raise AssertionError("a hub error must be raised, never read as an empty door")
    except AssertionError:
        raise
    except Exception:
        pass

    class MissingHub(FakeHub):
        def call(self, path, body=None):
            if path.startswith("/api/artifacts/read"):
                raise RuntimeError("404 no such artifact")
            return FakeHub.call(self, path, body)
    assert load(MissingHub())["cards"] == [], "a missing artifact is an empty door"

    # OFF-FRESH-READS (piece 6): the fresh-account compute card runs on the laptop twin bit for bit
    fcard = fresh_fixture_card(now)
    ftwin = run_card(fcard)
    assert fcard["schema"] == SCHEMA_CARD and fcard["payload"]["fn"] == "fresh_read", fcard
    assert ftwin == run_card(fresh_fixture_card(now)), "the fresh-read twin must be deterministic"
    assert list(ftwin) == ["n", "mean", "stdev", "min", "max", "last", "slope"], ftwin
    # and a bad payload is still refused at the door
    stf = empty_door(now)
    try:
        add_card(stf, dict(fcard, payload={"fn": "no_such_fn", "args": {}}), now)
        raise AssertionError("an unknown fresh payload must be refused")
    except Refused:
        pass

    # OFF-INGEST (piece 7): the phone writes an answer file, the laptop reads it and posts it - or says it is waiting
    FakeHub.arts.clear()
    sti = empty_door(now)
    add_card(sti, card, now)
    sti, _ = claim(sti, "phone_s23", now=now)
    # 12. a card with no answer file is WAITING - not refused, not posted (the difference between "not yet" and "bad")
    sti2, rep = ingest(sti, factory, now=now + 5)
    assert rep == {"posted": [], "refused": [], "waiting": 1}, rep
    assert sti2["results"] == [], "a waiting card writes nothing"
    # 13. the answer the phone leaves reaches the door, with the twin's numbers, and the lease is dropped
    rel = write_answer(factory, card, "phone_s23", twin, secs=0.25, now=now + 6)
    assert rel == cres_rel(card["id"]), rel
    sti3, rep = ingest(sti, factory, now=now + 7)
    assert rep["posted"] == [card["id"]] and rep["refused"] == [], rep
    assert sti3["results"][0]["result"] == twin, "the ingested result must equal the laptop twin"
    assert card["id"] not in sti3["leases"], "an ingested answer drops the lease"
    # ...and a second ingest posts nothing (a done card is never answered twice)
    _, rep = ingest(sti3, factory, now=now + 8)
    assert rep == {"posted": [], "refused": [], "waiting": 0}, rep
    # 14. an answer tied to another nonce is REFUSED and writes nothing (a file cannot answer a different card)
    sti4 = empty_door(now)
    add_card(sti4, card, now)
    stu = dict(card, id="c-aaaaaaaaaaaa", nonce="f" * 16)
    add_card(sti4, stu, now)
    write_answer(factory, card, "phone_s23", twin, now=now + 9)          # card's answer file, under card's own id
    body = json.loads(FakeHub.arts[cres_rel(card["id"])])
    FakeHub.arts[cres_rel(stu["id"])] = json.dumps(dict(body, id=stu["id"], nonce=card["nonce"]))
    _, rep = ingest(sti4, factory, now=now + 10)
    assert rep["posted"] == [card["id"]], rep
    assert [r["card"] for r in rep["refused"]] == [stu["id"]] and "nonce" in rep["refused"][0]["why"], rep
    # ...and the phone cannot WRITE an answer off the card's shape (a bad answer never becomes a good-looking file)
    try:
        write_answer(factory, card, "phone_s23", {"n": 1}, now=now + 11)
        raise AssertionError("an answer off the card's field list must be refused before it is written")
    except Refused:
        pass
    # 15. a hub that cannot answer is NOT "the phone said nothing": the read raises, the pass fails, nothing is posted
    class DeadAnswerHub(FakeHub):
        def call(self, path, body=None):
            if path.startswith("/api/artifacts/read") and "phone-cres-" in path:
                raise RuntimeError("connection refused")
            return FakeHub.call(self, path, body)
    try:
        stdead = empty_door(now)
        add_card(stdead, card, now)
        ingest(stdead, lambda n: DeadAnswerHub(n), now=now + 12)
        raise AssertionError("a hub error on the answer read must be raised, never read as 'not answered yet'")
    except AssertionError:
        raise
    except Exception:
        pass
    # 15b. GARBLED-ANSWER (t_261121160933f1257a): a phone's answer that is cut off, or is JSON in no answer shape, is
    # refused BY NAME for that card alone; the cards after it are still read and posted (one bad file froze the loop)
    FakeHub.arts.clear()
    stg = empty_door(now)
    cut = dict(card, id="c-bbbbbbbbbbbb", nonce="b" * 16)
    alien = dict(card, id="c-cccccccccccc", nonce="c" * 16)
    for c in (cut, alien, card):                                          # both bad ones BEFORE the good one
        add_card(stg, c, now)
    FakeHub.arts[cres_rel(cut["id"])] = '{"schema": "not-a-cres", "id": "%s"' % cut["id"]
    FakeHub.arts[cres_rel(alien["id"])] = json.dumps({"schema": "not-a-cres", "id": alien["id"]})
    write_answer(factory, card, "phone_s23", twin, now=now + 13)
    stg2, rep = ingest(stg, factory, now=now + 14)
    assert rep["posted"] == [card["id"]], rep
    assert [r["card"] for r in rep["refused"]] == [cut["id"], alien["id"]], rep
    assert all(r["why"].startswith("garbled answer") for r in rep["refused"]), rep
    assert stg2["results"][0]["card"] == card["id"] and len(stg2["results"]) == 1, "only the good answer is posted"

    # PHONE-COMPUTE-POST (forge, 11-17): the trap that left the phones at "0 card(s) done" - a posted card stayed on
    # the mirror (--post published the door and never the mirror), so the next phone ran a card the door had answered
    # and its answer was refused as "already answered" (or silently skipped by ingest()).
    # 16. a card answered on the door leaves the mirror in the SAME pass
    FakeHub.arts.clear()
    stp = empty_door(now)
    add_card(stp, card, now)
    save(factory, stp, now)
    assert [c["id"] for c in json.loads(FakeHub.arts[MIRROR_REL])["cards"]] == [card["id"]], "an open card is offered"
    stp = post_result(stp, card["id"], card["nonce"], "phone_s23", twin, now=now + 1)
    save(factory, stp, now + 1)
    assert json.loads(FakeHub.arts[MIRROR_REL])["cards"] == [], \
        "a posted card must leave the mirror in the same pass, or the phone runs a card it can never post"

    # 17. the drift finder names the cards a phone would waste a run on (answered or gone), and sees an empty mirror
    stale = {"cards": [{"id": card["id"]}, {"id": "c-stale000000"}]}
    assert mirror_drift(stp, stale, now + 2) == [card["id"], "c-stale000000"], mirror_drift(stp, stale, now + 2)
    assert mirror_drift(stp, {"cards": []}, now + 2) == [] and mirror_drift(stp, None, now + 2) == [], \
        "a mirror with no cards has no drift"

    # 18. a mirror the hub refuses is REPORTED (rel None, the reason returned), never swallowed - and the door publishes
    class NoMirrorHub(FakeHub):
        def call(self, path, body=None):
            if path == "/api/artifacts" and body and body.get("slug") == "phone-compute":
                raise RuntimeError("403 phone_runner cannot write this rel")
            return FakeHub.call(self, path, body)
    FakeHub.arts.clear()
    canon2, mir2, merr2 = save(lambda n: NoMirrorHub(n), stp, now + 3)
    assert canon2 == CANON_REL and mir2 is None and merr2 and "403" in merr2, (canon2, mir2, merr2)

    # 19. a run with nothing to post still re-publishes the mirror: the reading side heals the phone's view
    FakeHub.arts.clear()
    stw = empty_door(now)
    add_card(stw, card, now)
    _, repw = ingest(stw, factory, now=now + 4)
    assert repw == {"posted": [], "refused": [], "waiting": 1}, repw
    FakeHub.arts[MIRROR_REL] = json.dumps({"schema": SCHEMA_DOOR, "cards": []})     # a stale, empty mirror
    mirw, errw = mirror(factory, stw, now + 4)            # what --ingest always does now
    assert errw is None and [c["id"] for c in json.loads(FakeHub.arts[MIRROR_REL])["cards"]] == [card["id"]], \
        "a laptop run with nothing to post must still publish the open card to the phone"

    # 20. THE CLI ITSELF: `--post` publishes the door AND the mirror (the bug was here: --post never published the
    # mirror, so the answered card stayed offered; the phone ran it and post_result refused it as "already answered")
    class _Args(object):
        def __init__(self, **kw):
            base = dict(show=False, publish_fixture=False, claim=None, post=None, nonce=None,
                        result=None, result_file=None, seat=None, ingest=False, lease=LEASE_S)
            base.update(kw)
            self.__dict__.update(base)

    FakeHub.arts.clear()
    stc = empty_door(now)
    add_card(stc, card, now)
    save(factory, stc, now)
    real_hub_for = globals()["hub_for"]
    globals()["hub_for"] = lambda name: FakeHub(name)
    try:
        rc_post = _cli(_Args(post=card["id"], nonce=card["nonce"], result=json.dumps(twin), seat="phone_s23"), card)
        after_post = json.loads(FakeHub.arts[MIRROR_REL])["cards"]
        door_after = json.loads(FakeHub.arts[CANON_REL])
        # 21. and a `--show` on a stale mirror re-publishes it and says what it was offering
        FakeHub.arts[MIRROR_REL] = json.dumps({"schema": SCHEMA_DOOR, "cards": [{"id": card["id"]}]})
        rc_show = _cli(_Args(show=True), card)
        healed = json.loads(FakeHub.arts[MIRROR_REL])["cards"]
    finally:
        globals()["hub_for"] = real_hub_for
    assert rc_post == 0 and rc_show == 0, (rc_post, rc_show)
    assert door_after["results"] and door_after["results"][0]["result"] == twin, door_after.get("results")
    assert after_post == [], "CLI --post must clear the answered card from the mirror in the same pass"
    assert healed == [], "CLI --show must re-publish a mirror that still offers an answered card"

    # FREE-PLANTS (t_261121145945371c42): the eight lines the FREE-MUTATE run of tools/phone_compute.py changed with the
    # selftest still green (artifact forge/current/report/free-current-mutate-tools-phone-compute.md). Each plant is a
    # hand-written input and its expected value, written down from the unchanged module - never computed the way the
    # code computes it. Mutant 5 of that list (`slope`'s `if vx else 0.0`) is not plantable: xs = range(n) with the
    # n >= 2 floor above gives vx >= 0.5, so the fallback never ran; it is gone instead of tested (see _fn_fresh_read).
    # 23. mean_stdev's sigma is the POPULATION one: [1,2,3,4] -> 1.118033988749895 (the sample sigma is 1.2909944487358056)
    got = run_card(new_card("plant_mean_stdev_4", [1.0, 2.0, 3.0, 4.0], "mean_stdev", now=now))
    assert got == {"n": 4, "mean": 2.5, "stdev": 1.118033988749895, "last": 4.0}, got
    # 24. minmax's span is hi - lo and cannot be negative: [1,3,2] -> 2.0 (the inverted mutant gives -2.0)
    got = run_card(new_card("plant_minmax_3", [1.0, 3.0, 2.0], "minmax", now=now))
    assert got == {"n": 3, "min": 1.0, "max": 3.0, "span": 2.0}, got
    # 25. pct_change divides by |first|, so a slice that only rises reads positive from a NEGATIVE start: [-2,-1] -> 50.0
    got = run_card(new_card("plant_pct_neg", [-2.0, -1.0], "pct_change", args={"lag": 1}, now=now))
    assert got == {"n": 2, "pct": 50.0, "step_pct": 50.0}, got
    got = run_card(new_card("plant_pct_pos", [2.0, 1.0], "pct_change", args={"lag": 1}, now=now))
    assert got == {"n": 2, "pct": -50.0, "step_pct": -50.0}, got     # a fall reads negative: the sign rule both ways
    # 26. fresh_read accepts the 2-point boundary (the floor is n < 2, not n < 3) and reports the exact dict below
    got = run_card(new_card("plant_fresh_2", [0.0, 2.0], "fresh_read", now=now))
    assert got == {"n": 2, "mean": 1.0, "stdev": 1.0, "min": 0.0, "max": 2.0, "last": 2.0, "slope": 2.0}, got
    try:                                                    # ...and one value is still refused, by that same floor
        run_card(new_card("plant_fresh_1", [1.0], "fresh_read", now=now))
        raise AssertionError("fresh_read must refuse a one-value slice")
    except Refused as e:
        assert "at least 2 values" in str(e), e
    # 28. a payload arg the payload does not take is refused BY NAME: {bogus: 1} on fresh_read
    try:
        run_card(new_card("plant_args_bogus", [1.0, 2.0], "fresh_read", args={"bogus": 1}, now=now))
        raise AssertionError("an unknown payload arg must be refused")
    except Refused as e:
        assert str(e) == "unknown payload arg(s): bogus", e
    # 29. a lease that expires EXACTLY now is not live: the card is open again on that same second, and only then
    stb = empty_door(now)
    add_card(stb, card, now)
    stb, _ = claim(stb, "phone_s23", lease_s=60, now=now)
    assert open_cards(stb, now + 59) == [], "a lease one second short of its end still holds the card"
    assert [c["id"] for c in open_cards(stb, now + 60)] == [card["id"]], "a lease expiring exactly now is not live"
    # 30. the door holds CARD_MAX cards and refuses the next one, writing nothing (the cap is >=, not >)
    full = empty_door(now)
    full["cards"] = [dict(card, id="c-full%08d" % i) for i in range(CARD_MAX - 1)]
    add_card(full, dict(card, id="c-last00000000"), now)
    assert len(full["cards"]) == CARD_MAX, len(full["cards"])
    try:
        add_card(full, dict(card, id="c-over00000000"), now)
        raise AssertionError("the door must refuse a card past its limit")
    except Refused as e:
        assert str(e) == "the door holds %d cards, its limit" % CARD_MAX, e
    assert len(full["cards"]) == CARD_MAX, "a refused card writes nothing"

    # COMPUTE-FN-GATE (engine 11-28): c-da010aab4f53 (fresh_read) failed on both phones every 5 s for 4 days, because
    # add_card checked only that the LAPTOP could run it.
    # 31. a card the laptop twin runs but the app lacks is REFUSED at the door, by name, and writes nothing (fresh_read
    # played that part until app 1.88 carried it; the plant now takes it out of PHONE_FNS for its own check)
    global PHONE_FNS
    held = PHONE_FNS
    PHONE_FNS = tuple(f for f in held if f != "fresh_read")
    stg31 = empty_door(now)
    try:
        add_card(stg31, fcard, now)
        raise AssertionError("a fresh_read card must be refused while the phone app lacks fresh_read")
    except Refused as e:
        assert "'fresh_read'" in str(e) and APP_CARD_REL in str(e), e
    finally:
        PHONE_FNS = held
    assert stg31["cards"] == [], "a refused card writes nothing"
    stg31f = empty_door(now)
    add_card(stg31f, fcard, now)                      # PHONE-FNS-FRESH: with app 1.88's list, fresh_read publishes
    assert [c["payload"]["fn"] for c in stg31f["cards"]] == ["fresh_read"], stg31f["cards"]
    stg31 = empty_door(now)
    # ...while every payload the app carries still publishes (mean_stdev, minmax, pct_change)
    for fn in PHONE_FNS:
        add_card(stg31, new_card("plant_gate_%s" % fn, [1.0, 2.0, 3.0, 4.0], fn, now=now), now)
    assert [c["payload"]["fn"] for c in stg31["cards"]] == list(PHONE_FNS), stg31["cards"]
    assert (phone_can_run(card) and phone_can_run(fcard) and not phone_can_run({})          # PHONE-FNS-FRESH: app 1.88
            and not phone_can_run({"payload": {"fn": "not_in_the_app"}})), "phone_can_run is the gate"
    # 32. the app's list is read from its FN dict by ast: a source carrying fresh_read names it; no FN is an error
    assert app_fns_in('import x\nFN = {"mean_stdev": a, "fresh_read": b}\n') == ("mean_stdev", "fresh_read")
    try:
        app_fns_in("FNX = {}\n")
        raise AssertionError("a source with no FN dict must raise, never read as an empty list")
    except ValueError:
        pass
    # 33. PHONE_FNS is a subset of FN (the laptop twins every phone card) and of the app's FN at its master
    assert set(PHONE_FNS) <= set(FN), [f for f in PHONE_FNS if f not in FN]
    app = app_fns()
    if app is not None:
        assert not [f for f in PHONE_FNS if f not in app], \
            "PHONE_FNS names %s the app's %s at master lacks" % ([f for f in PHONE_FNS if f not in app], APP_CARD_REL)

    print("ok  phone_compute selftest: 33 plants (app fns %s), fixture %s %s -> %s; fresh %s %s -> %s" % (
        ",".join(app) if app is not None else "not on this machine",
        card["id"], card["payload"]["fn"], json.dumps(twin, sort_keys=True),
        fcard["id"], fcard["payload"]["fn"], json.dumps(ftwin, sort_keys=True)))
    return 0


# ----------------------------------------------------------------------------------------------- CLI
def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--fixture", action="store_true")
    ap.add_argument("--publish-fixture", action="store_true")
    ap.add_argument("--claim", metavar="SEAT")
    ap.add_argument("--post")
    ap.add_argument("--nonce")
    ap.add_argument("--result")
    ap.add_argument("--result-file")                     # PowerShell eats the quotes of an inline --result JSON
    ap.add_argument("--seat")
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--ingest", action="store_true", help="post every answer the phones have left; publish the door")
    ap.add_argument("--lease", type=int, default=LEASE_S)
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    card = fixture_card()
    if a.fixture:
        print(json.dumps(card, indent=1))
        print("laptop twin:", json.dumps(run_card(card), sort_keys=True))
        return 0
    try:
        code = _cli(a, card)
    except Refused as e:                                  # a door refusal is a seat's answer, not a crash
        print("refused: %s" % e)
        return 2
    except Exception as e:                                # noqa: BLE001 (a hub outage is one line, exit 1)
        print("phone_compute: %s" % str(e)[:200])
        return 1
    if code is None:
        print("no action given (--selftest, --fixture, --publish-fixture, --claim, --post, --show)")
        return 1
    return code


def _mirror_line(mir, err):
    """one line the CLI prints for the mirror: the rel, or the reason it could not be written (never silence)."""
    if err:
        print("MIRROR: %s (the phone still reads the copy already on the hub, so a card the door has answered stays "
              "offered to it)" % err)
    return mir


def _heal_mirror(h, state, say=None):
    """re-publish the mirror from the door just loaded; the drift it FOUND is read before it is healed."""
    drift, read_err = [], None
    try:
        got = hub_for(MIRROR_AS).call("/api/artifacts/read?rel=" + MIRROR_REL) or {}
        drift = mirror_drift(state, json.loads(got.get("body") or "null"))
    except Exception as e:                                # noqa: BLE001 (a mirror nobody can read is reported below)
        read_err = "%s: %s" % (type(e).__name__, str(e)[:160])
    if drift and say:
        say("MIRROR STALE: it offered %d card(s) the door no longer offers (%s)"
            % (len(drift), ", ".join(drift[:3])))
    mir, err = mirror(hub_for, state)
    _mirror_line(mir, err or read_err)
    return drift


def _cli(a, card):
    if a.show:
        st = load(hub_for(CANON_AS))
        res = {r["card"]: r for r in st.get("results") or []}
        for c in st.get("cards") or []:
            lease = (st.get("leases") or {}).get(c["id"]) or {}
            print("%s %-9s %-22s %s" % (c["id"], "done" if c["id"] in res else ("leased" if lease else "open"),
                                        (c.get("slice") or {}).get("name", "")[:22],
                                        (c.get("payload") or {}).get("fn", "")))
        print("cards %d, results %d" % (len(st.get("cards") or []), len(st.get("results") or [])))
        _heal_mirror(hub_for(CANON_AS), st, say=print)     # a read heals the phone's view (PHONE-COMPUTE-POST)
        return 0
    if a.publish_fixture:
        state = load(hub_for(CANON_AS))                   # the EXISTING door, never a fresh body: a re-run must not wipe
        add_card(state, card)
        canon, mir, err = save(hub_for, state)
        print("published %s | mirror %s %s | card %s nonce %s"
              % (canon, mir, ("MIRROR: " + err) if err else "", card["id"], card["nonce"]))
        return 0 if canon else 1
    if a.claim:
        h = hub_for(CANON_AS)
        state = load(h)
        state, got = claim(state, a.claim, lease_s=a.lease)
        canon = publish(h, state)
        mir, err = mirror(hub_for, state)                  # a leased card must leave the phone's offer at once
        _mirror_line(mir, err)
        print(json.dumps({"card": got, "lease_until": state["leases"][got["id"]]["until"], "rel": canon}, indent=1))
        return 0 if canon else 1
    if a.post:
        h = hub_for(CANON_AS)
        state = load(h)
        try:
            if a.result_file:
                with open(a.result_file, encoding="utf-8") as f:
                    result = json.load(f)
            else:
                result = json.loads(a.result or "{}")
        except (OSError, ValueError) as e:                 # the caller's own input: a refusal, never a hub outage
            raise Refused("the result cannot be read: %s" % str(e)[:160]) from e
        state = post_result(state, a.post, a.nonce, a.seat or "", result)
        canon = publish(h, state)
        if not canon:                                      # not recorded, so the phone's mirror stays as it was
            print("NOT PUBLISHED: the hub gave no rel for the door; %s is not recorded, post it again" % a.post)
            return 1
        mir, err = mirror(hub_for, state)                  # THE FIX: the answered card leaves the mirror in the same pass
        print("posted %s by %s; rel %s" % (a.post, a.seat or "?", canon))
        _mirror_line(mir, err)
        return 0
    if a.ingest:
        h = hub_for(CANON_AS)
        state = load(h)
        state, rep = ingest(state, hub_for, log=print)
        if rep["posted"] and not publish(h, state):
            print("NOT PUBLISHED: the hub gave no rel for the door; %d answer(s) are not recorded, run --ingest again"
                  % len(rep["posted"]))
            return 1
        mir, err = mirror(hub_for, state)                  # always: an ingest with nothing to post still heals the view
        print("ingest: posted %d, refused %d, waiting %d" % (len(rep["posted"]), len(rep["refused"]), rep["waiting"]))
        for r in rep["refused"]:
            print("  refused %s: %s" % (r["card"], r["why"][:160]))
        _mirror_line(mir, err)
        return 0
    return None


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
