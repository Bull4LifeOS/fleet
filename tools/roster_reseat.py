#!/usr/bin/env python3
"""roster_reseat.py - move the AI fleet's seats off one key (or one model on a key) onto their own fallbacks (engine, 2026-11-02).

The admin 11-02 23:1xZ: "improve your control panel to the level you could automate most of the plumbing". The plumbing I did
by hand most often on 11-02 was this: a provider stops answering (NVIDIA, Orca's free tier, a model a provider dropped) or a key
is closed by the admin, and its seats have to move. Every seat already carries a fallback chain on
keys its own runner holds, ordered best first by roster_top5, so the move needs no new choice:

  a seat whose primary is on KEY (and MODEL, when named) takes the first entry of its own fallback chain that is
    - on another key, a key its runner holds (fleet_ctl.HELD), and
    - on a provider its harness can run (a Hermes seat: openrouter, nous, orca, vercel; an OpenCode seat: opencode);
  the entry it takes leaves the chain; every chain (moved or not) loses its entries on KEY (MODEL);
  a seat with no such entry is left as it is and named (its runner needs a new seat from roster_top5).

    python tools/roster_reseat.py --key VERCEL_AI_GATEWAY_KEY [--model M]      what it would change (nothing written)
    python tools/roster_reseat.py --key K [--model M] --apply                    write ai_fleet.json (then fleet_ctl's roster check)
    python tools/roster_reseat.py --selftest

fleet_ctl's verb roster.reseat runs --apply, the roster check, and commits only the roster file; kit.publish and
window.restart put it under the windows. Key NAMES only; nothing here reads a key value.
"""
import argparse
import copy
import re
import time
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROSTER = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT  # noqa: E402 (the one list of kept runners: tools/fleet_kept.py)
import day_cap as DC  # noqa: E402 (DAY-CAP-RULE: the one day-cap predicate; OpenRouter's day binds only ':free' ids)
HARNESS_PROVIDERS = {'hermes': {'openrouter', 'nous', 'orca', 'vercel'}, 'opencode': {'opencode'}}


def _hits(m, key, model):
    return m.get('key') == key and (model is None or m.get('model') == model)


def _acct(key):
    """the account a key belongs to (KEY_A3 -> '3'); None for a key that names no account"""
    m = re.search(r'_A(\d+)$', str(key or ''))
    return m.group(1) if m else None


def seat_refused(runner, tkey, chain, held):
    """UNCAP-NO-CHAIN, the apply's own two rules (fleet_ctl.roster_faults, lines 192-205): engine's 11-12 06:0xZ uncap for
    OR_KEY_A3 wrote two moves the apply then refused - 'r2 slot 3: ... NOUS_KEY_A1, which runner 2 does not hold (the seat
    never starts)' and 'r11 slot 3: the runner refuses it: backup keys of another account than NOUS_KEY_A1: GEMINI_KEY_A3,
    NVIDIA_KEY_A3'. The search runs these before it takes a target, so a dry run and an apply give one answer. []: the
    seat starts."""
    out = []
    if tkey not in (held.get(runner) or ()):
        out.append("runner %s does not hold %s" % (runner, tkey))
    a = _acct(tkey)
    other = sorted({str(f.get("key")) for f in chain or () if _acct(f.get("key")) not in (None, a)})
    if other:
        out.append("chain keys of another account than %s: %s" % (tkey, ', '.join(other)))
    return out


def reseat(roster, key, model=None, held=None):
    """(new roster, [change lines], [stuck lines]); the input is not changed"""
    if held is None:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_ctl
        held = fleet_ctl.HELD
    new = copy.deepcopy(roster)
    changes, stuck = [], []
    for r in KEPT:
        for s in (new.get('runners') or {}).get(r) or []:
            chain = [f for f in s.get('fallback') or [] if not _hits(f, key, model)]
            dropped = len(s.get('fallback') or []) - len(chain)
            if _hits(s, key, model):
                ok = HARNESS_PROVIDERS.get(s.get('harness'), set())
                pick = next((f for f in chain if f.get('key') != key and f.get('key') in held.get(r, ()) and f.get('provider') in ok), None)
                if pick is None:
                    stuck.append('r%s slot %s (%s on %s): no fallback on another held key its harness runs' % (r, s.get('slot'), s.get('model'), s.get('key')))
                    if dropped:
                        s['fallback'] = chain
                    continue
                chain.remove(pick)
                changes.append('r%s slot %s: %s on %s -> %s on %s' % (r, s.get('slot'), s.get('model'), s.get('key'), pick['model'], pick['key']))
                s['provider'], s['key'], s['model'] = pick['provider'], pick['key'], pick['model']
            elif dropped:
                changes.append('r%s slot %s: %d fallback(s) on %s%s dropped' % (r, s.get('slot'), dropped, key, (' ' + model) if model else ''))
            if 'fallback' in s or chain:
                s['fallback'] = chain
    return new, changes, stuck


HARNESS_OF = {'opencode': 'opencode', 'openrouter': 'hermes', 'nous': 'hermes', 'orca': 'hermes', 'vercel': 'hermes',
              'nvidia': 'hermes', 'google': 'hermes'}


def live_cooling(now=None):
    """{'provider|model|key'} of every model the fleet's own seats report cooling now (their line or the table's
    cooling_until). SEAT-HEAL-LIVE item 16: a roster move must never put a seat ONTO one of these."""
    import time as _t
    now = _t.time() if now is None else now
    try:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_seats as S
        import fleet_doctor as D
        rows = S.seat_rows(S.read_tables(), now)
    except Exception:  # noqa: BLE001 (no hub read: an empty set is the old behaviour)
        return set()
    out = set()
    for x in rows:
        hold = D.seat_hold(x, now)
        if hold and hold > now and x.get('key') and x.get('model'):
            out.add('%s|%s|%s' % (x.get('provider'), x.get('model'), x.get('key')))
    return out


def live_answering(now=None):
    """{(provider, model)} the fleet's own seats called in the last 10 minutes: a model that is answering SOMEWHERE is a
    target the uncap may take; one with no live call must prove itself with a probe (SEAT-HEAL-LIVE item 16)."""
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import fleet_seats as S
        rows = S.seat_rows(S.read_tables(), now or time.time())
    except Exception:  # noqa: BLE001 (no hub read: no preference, the probe decides)
        return set()
    return {(x.get("provider"), x.get("model")) for x in rows if (x.get("calls10") or 0) > 0}


def live_caps(roster):
    """{KEY: seats} the move caps: the meter's measured working count per key, else the roster's key_seats"""
    try:
        sys.path.insert(0, os.path.join(ROOT, "compute", "fleet_kit", "room_lane"))
        import room_swap as RS
        return RS.key_capacity(roster, RS.meter_seats())
    except Exception:  # noqa: BLE001
        return {str(k): int(v) for k, v in ((roster or {}).get("key_seats") or {}).items() if int(v or 0) > 0}


def live_load(now=None):
    """{KEY: seats} the live seats each key carries now, from the fleet's room tables"""
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import fleet_seats as S
        rows = S.seat_rows(S.read_tables(), now or time.time())
    except Exception:  # noqa: BLE001
        return {}
    out = {}
    for x in rows:
        if x.get("key"):
            out[x["key"]] = out.get(x["key"], 0) + 1
    return out


def live_probe():
    """a probe(entry) -> True/False (one tiny call on the model and its own key, read by NAME, never printed), or None when
    this machine cannot probe (no vault): then the live seats' calls are the only signal."""
    try:
        sys.path.insert(0, os.path.join(ROOT, "compute", "fleet_kit", "room_lane"))
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import room_pool as PO
        import vault_keys as V
    except Exception:  # noqa: BLE001
        return None

    def probe(e):
        try:
            ok, _secs, _why = PO.probe_slot({"provider": e.get("provider"), "model": e.get("model"), "key": e.get("key")},
                                            lambda n: V.key(n) or os.environ.get(n, ""), timeout=20)
            return bool(ok)
        except Exception:  # noqa: BLE001 (a probe that cannot run is not an answer)
            return False
    return probe


def _mk(e, keyname):
    return '%s|%s|%s' % (e.get('provider'), e.get('model'), keyname)


def _stealth(provider, model):
    """True when the census's own class of a roster entry is STEALTH (a model OpenCode serves without the key's free
    day): classify is a pure map of model ids, so this makes no network call and prints no key value."""
    try:
        import model_census as MC
    except ImportError:
        return False
    mid = str(model or '').split('/', 1)[-1]
    try:
        return (MC.classify(str(provider or ''), {'id': mid}) or (None, None))[0] == 'stealth'
    except Exception:  # noqa: BLE001
        return False


def answer_chain(answering, prov_keys, table, mine, target, tkey, harness, cool):
    """UNCAP-NO-CHAIN (t_261112044504b31d95, engine 11-12): the chain for a seat moved onto a key whose own table carries
    one model and no other, on a seat that has no chain of its own - the r1 slot 6 park (19 h on a day-capped key while a
    target answered). A target that answers NOW beats a parked seat, so the chain comes from what exists: the other
    answering (provider, model) pairs on keys this runner holds (`mine`, the same set tail() uses), the SAME harness first,
    and only where the roster's own unlimited_by_key vouches that key carries that model. A key at its measured capacity, or
    cooling now, is skipped (`cool`, the herd rule) and never named. An OpenCode target takes OpenCode entries only
    (room_check's own rule for a fallback). [] when nothing else answers: the seat still moves and the room's own swap
    (room_swap.pick_swap -> capacity_pool) takes the next limit end."""
    cands = []
    for pv, mdl in sorted(answering or ()):
        if (pv, mdl) == (target.get("provider"), target.get("model")):
            continue
        h = HARNESS_OF.get(pv, "hermes")
        if harness == "opencode" and h != "opencode":
            continue
        for k in sorted(mine):
            if k != tkey and k in (prov_keys.get(pv) or ()) and _acct(k) == _acct(tkey) \
                    and any(e.get("model") == mdl for e in (table.get(k) or [])):
                cands.append({"provider": pv, "key": k, "model": mdl, "same": h == harness})
    out, seen = [], set()
    for same_first in (True, False):                     # the same harness first, per engine's 11-12 word
        for e in [c for c in cands if c["same"] is same_first]:
            mk = _mk(e, e["key"])
            if mk in seen:
                continue
            seen.add(mk)
            if cool(e, e["key"]):
                out.append({"provider": e["provider"], "key": e["key"], "model": e["model"]})
    return out


def uncap(roster, key, held=None, cooling=None, answering=None, probe=None, caps=None, load=None, capped_models=None):
    """UNCAP (11-10, engine; SEAT-HEAL-LIVE item 16, 11-11): every seat whose primary is on KEY, a key held to its day
    reset, moves onto a model that ANSWERS NOW, tried in this order: the SAME key's stealth/unlimited models, the runner's
    other held keys from the roster's unlimited_by_key, then an entry of the seat's own chain on another held key. A
    candidate is skipped when the fleet reports it cooling now, and when the live seats do not show it answering its probe
    must pass (the provider's own answer, never our guess). The first that passes takes the key's seats. Its chain is the
    remaining answering models, else the seat's own chain; when both are empty the seat STILL MOVES, its chain built from
    the other answering pairs on the runner's held keys (answer_chain), else left empty - a target that answers now beats a
    parked seat and the room's own swap takes the next limit end. A seat with no
    target is left as it is and named. -> (new roster, [change lines], [stuck lines]); the input is not changed.
    DAY-CAP-RULE (the admin 12-08, after the fleet lost the stealth model on OpenRouter): the key's day cap is the day of its
    routes a day cap can bind (tools/day_cap.py: on OpenRouter its ':free' ids). A seat on any other route (stealth/...,
    priced 0 without ':free') stays where it is, and the same key's such routes are the first targets. capped_models (a set),
    when given, moves only the seats on those models; None moves every day-capped seat on the key, because OpenRouter's and
    OpenCode's free day is one budget a key (the doctor's live verb leaves it None)."""
    if held is None:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import fleet_ctl
        held = fleet_ctl.HELD
    cooling = set(cooling or ())
    answering = set(answering or ())
    caps = dict(caps or {})
    load = dict(load or {})
    probed = {}
    new = copy.deepcopy(roster)
    table = new.get("unlimited_by_key") or {}
    same = [e for e in (table.get(key) or []) if e.get("model")]
    steam = [e for e in same if _stealth(e.get("provider"), e.get("model"))
             or not DC.day_capped(e.get("provider") or DC.key_provider(key), e.get("model"))]   # DAY-CAP-RULE: no day first
    best = steam or same

    def cool(e, k):
        if _mk(e, k) in cooling:
            return False
        if k in caps and int(load.get(k) or 0) >= int(caps[k]):
            return False                                  # at its measured capacity: the herd rule (engine 11-11)
        return True

    def ok(e, k):
        """answers now: not cooling in the fleet, under its measured capacity, and either a live seat is calling it or its
        probe passes (once a run)"""
        mk = _mk(e, k)
        if mk in cooling:
            return False
        if k in caps and int(load.get(k) or 0) >= int(caps[k]):
            return False                                  # at its measured capacity: the herd rule (engine 11-11)
        pv = (e.get("provider"), e.get("model"))
        if answering and pv in answering:
            return True
        if mk in probed:
            return probed[mk]
        res = True
        if probe is not None and len(probed) < 4:                    # at most 4 probes a run: the doctor's cycle is short
            res = bool(probe({"provider": e.get("provider"), "model": e.get("model"), "key": k}))
        probed[mk] = res
        return res

    changes, stuck = [], []
    prov_keys = new.get("fallback_keys") or {}          # every key every runner holds (also the empty-chain builder's pool)
    for r in KEPT:
        seats = (new.get("runners") or {}).get(r) or []
        mine = sorted(held.get(r, ()))
        tos = [k for k in mine if k != key and table.get(k)]
        same_first = next((e for e in best if ok(e, key)), None)
        other, other_key = None, None
        if same_first is None:
            for k in tos:
                other = next((e for e in table[k] if e.get("model") and ok(e, k)), None)
                if other is not None:
                    other_key = k
                    break
        moved = None
        for s in seats:
            if s.get("key") != key or s.get("vision"):
                continue
            if not DC.day_capped(s.get("provider") or DC.key_provider(key), s.get("model")):
                continue                                  # DAY-CAP-RULE: no day cap binds its route - it stays and answers
            if capped_models is not None and s.get("model") not in capped_models:
                continue
            if any(e.get("model") == s.get("model") for e in best):
                continue
            cands = []
            if same_first is not None and HARNESS_OF.get(same_first.get("provider"), "hermes") == s.get("harness"):
                cands.append((same_first, key))
            for f in (s.get("fallback") or []):
                if f.get("key") and f.get("key") != key and f.get("key") in mine and ok(f, f.get("key")):
                    cands.append((f, f.get("key")))
            # ANY provider with room (engine 11-11): a model the live seats say answers now, on a key this runner holds;
            # the roster's fallback_keys name every key every runner holds. UNCAP-NO-CHAIN (11-12): the same `cool` rule
            # as every other target, so a key at its measured capacity is skipped here too (HERD-SPREAD), and `mine` keeps
            # only keys THIS runner holds - the apply's own rule ('which runner 2 does not hold (the seat never starts)',
            # engine 06:0xZ on OR_KEY_A3) refused targets another runner holds.
            for pv, mdl in sorted(answering):
                keys = [k for k in mine if k != key and k in (prov_keys.get(pv) or ())]
                kk = next((k for k in keys if cool({"provider": pv, "model": mdl}, k)), None)
                if kk:
                    cands.append(({"provider": pv, "model": mdl}, kk))
            if other is not None:
                cands.append((other, other_key))
            seen, plan, refused = set(), None, []
            for target, tkey in cands:
                if (tkey, target.get("model")) in seen:              # one candidate once, whatever found it
                    continue
                seen.add((tkey, target.get("model")))
                es = same if tkey == key else (table.get(tkey) or [])
                rest = [e for e in es if e.get("model") and e.get("model") != target.get("model") and cool(e, tkey)]
                th = HARNESS_OF.get(target.get("provider"), "hermes")
                fb = [{"provider": e["provider"], "key": tkey, "model": e["model"]} for e in rest
                      if HARNESS_OF.get(e.get("provider"), "hermes") == th]
                if not fb and s.get("fallback"):
                    # the seat's own chain, kept on its models - but only the entries of the target key's account: the
                    # apply refuses a seat whose backups sit on another account's keys ('backup keys of another account
                    # than NOUS_KEY_A1: GEMINI_KEY_A3, NVIDIA_KEY_A3', engine 06:0xZ on OR_KEY_A3 r11 slot 3)
                    fb = [dict(e) for e in s["fallback"] if _acct(e.get("key")) == _acct(tkey)]
                no_chain = False
                if not fb:
                    # UNCAP-NO-CHAIN (t_261112044504b31d95, engine 11-12; the r1 slot 6 park: 19 h on a day-capped key
                    # while a target answered): a target that answers NOW beats a parked seat. room_check accepts a slot
                    # with no chain, and the room's own swap (room_swap.pick_swap -> capacity_pool) takes the next limit
                    # end without one - so the seat MOVES, its chain built from the other answering pairs on the
                    # runner's held keys.
                    fb = answer_chain(answering, prov_keys, table, mine, target, tkey, th, cool)
                    no_chain = not fb
                why = seat_refused(r, tkey, fb, held)
                if why:                                              # the apply would refuse it: take the next target
                    refused.append("%s on %s: %s" % (target.get("model"), tkey, "; ".join(why)))
                    continue
                plan = (target, tkey, th, fb, no_chain)
                break
            if plan is None:
                stuck.append("r%s slot %s (%s on %s): no %s" % (
                    r, s.get("slot"), s.get("model"), key,
                    ("target the apply accepts (%s)" % '; '.join(refused[:3])) if refused else
                    "model on a held key answers now"))
                continue
            target, tkey, th, fb, no_chain = plan
            changes.append("r%s slot %s: %s on %s -> %s on %s%s%s" % (
                r, s.get("slot"), s.get("model"), key, target["model"], tkey,
                " (the same key's model that answers)" if tkey == key else "",
                " (no chain: the room's own swap takes the next limit end)" if no_chain else ""))
            if tkey == key:
                s.update(provider=target["provider"], model=target["model"], fallback=fb)
            else:
                s.update(harness=th, provider=target["provider"], key=tkey, model=target["model"], fallback=fb)
            if no_chain:
                # room_check.fallback_problems refuses an empty list ('fallback is not a list of entries') and allows a
                # slot that carries no fallback at all (slot_problems line 173), so the no-chain move drops the field
                s.pop("fallback", None)
            moved = s
        lane = (new.get("lanes") or {}).get(r)
        # DAY-CAP-RULE: a lane on a route no day cap binds (a stealth lane on the capped key) stays with its own model
        if moved is not None and lane and lane.get("key") == key \
                and DC.day_capped(lane.get("provider") or DC.key_provider(key), lane.get("model")):
            lane.update(provider=moved["provider"], key=moved["key"], model=moved["model"],
                        backups=list(moved.get("fallback") or ()))
    return new, changes, stuck

SEAT_RX = re.compile(r'r(\d+) slot (\S+)')


def seats_in_faults(faults):
    """[(runner, slot)] named by roster-check faults: 'r11 slot 2: ... NOUS_KEY_A1, which runner 11 does not hold'"""
    out = []
    for f in faults or ():
        for m in SEAT_RX.finditer(str(f)):
            pair = (m.group(1), m.group(2).rstrip(':,'))
            if pair not in out:
                out.append(pair)
    return out


def revert_seats(doc, original, seats):
    """put exactly these seats back as they were in `original` and say each one: UNCAP-PICK (11-12, engine) - a seat the
    roster check refuses must fail ALONE, never park every other seat of the capped key. `doc` is changed in place."""
    out = []
    for r, slot in seats:
        rows = (doc.get('runners') or {}).get(r) or []
        orig = (original.get('runners') or {}).get(r) or []
        o = next((x for x in orig if str(x.get('slot')) == str(slot)), None)
        hit = False
        for i, s in enumerate(rows):
            if str(s.get('slot')) == str(slot):
                hit = True
                if o is not None:
                    rows[i] = copy.deepcopy(o)
                (doc.get('seat_why') or {}).pop('r%s slot %s' % (r, slot), None)
                out.append('r%s slot %s: left as it was (the roster check refused it)' % (r, slot))
        if not hit:
            out.append('r%s slot %s: named by the roster check but not in the roster' % (r, slot))
    return out


def apply_isolated(path, doc, keep_text, faults_of, passes=3):
    """write `doc`; when the roster check names particular seats, put exactly those seats back and write again, so the rest
    still moves. -> ([stuck lines], the faults left). `faults_of(path)` reads the check on a written file."""
    original = json.loads(keep_text) if keep_text else {}
    dropped = []
    faults = []
    for _ in range(passes):
        with open(path + '.tmp', 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(doc, fh, indent=1, ensure_ascii=False)
            fh.write('\n')
        os.replace(path + '.tmp', path)
        faults = faults_of(path)
        bad = seats_in_faults(faults)
        if not faults or not bad:
            return dropped, faults
        dropped += revert_seats(doc, original, bad)
    return dropped, faults_of(path)


# THE ALWAYS-ON TIER (goal item 3, 11-02 23:34Z, tools/stealth_probe.py): the free models that still answered while every other
# free model of our keys said 429. Each seat ends its chain with the ones its runner holds a key for, so a capped seat moves
# onto them instead of waiting to midnight. Orca hy4-preview answered the probe too but is NOT here: on real cards it
# timed out or was "rejected as malformed" every time (roster orca_order). Orca hy3-free is here for its record
# (57% PASS), not for the probe. 'own' = the seat's own key of that provider; else the key named.
# 11-03 (the admin: iceman-contributor is "the weakest model from all the stealth/preview/free"): iceman is out of this
# tier and of every pool (roster pool_out); a capped seat goes to the strong always-on models only
ALWAYS_ON = (
    ('orca', 'own', 'tencent/hy3-free'),
    ('vercel', 'VERCEL_AI_GATEWAY_KEY', 'reflection/beam-free'),
    ('nous', 'NOUS_KEY_A1', 'reflection/beam-1.0-501b-a23b:free'),
)
PROVIDER_KEY = {'opencode': 'OC_KEY_', 'orca': 'ORCA_KEY_', 'openrouter': 'OR_KEY_', 'nous': 'NOUS_KEY_', 'vercel': 'VERCEL_'}


def tail(roster, held=None, tier=ALWAYS_ON):
    """(new roster, [change lines]): every seat's chain ends with the always-on entries its runner holds a key for and its
    harness can reach (an OpenCode seat: OpenCode only; a Hermes seat: all, an OpenCode entry by the runner's move onto the
    OpenCode harness). An entry already in the chain or equal to the primary is not added twice. A vision seat has no chain."""
    if held is None:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_ctl
        held = fleet_ctl.HELD
    new = copy.deepcopy(roster)
    changes = []
    for r in KEPT:
        keys = held.get(r, ())
        for s in (new.get('runners') or {}).get(r) or []:
            if s.get('vision') or s.get('harness') not in HARNESS_PROVIDERS:
                continue
            chain = list(s.get('fallback') or [])
            added = []
            for prov, key, model in tier:
                if s['harness'] == 'opencode' and prov != 'opencode':
                    continue
                if key == 'own':
                    key = s['key'] if s.get('provider') == prov else next((k for k in sorted(keys) if k.startswith(PROVIDER_KEY[prov])), None)
                if not key or key not in keys:
                    continue
                e = {'provider': prov, 'key': key, 'model': model}
                if (s.get('provider'), s.get('model')) == (prov, model) or any(
                        (f.get('provider'), f.get('key'), f.get('model')) == (prov, key, model) for f in chain):
                    continue
                chain.append(e)
                added.append(model)
            if added:
                s['fallback'] = chain
                changes.append('r%s slot %s: + %s' % (r, s.get('slot'), ', '.join(added)))
    return new, changes


def git(*args, timeout=120):
    import subprocess
    r = subprocess.run(['git'] + list(args), cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout,
                       **({'creationflags': 0x08000000} if os.name == 'nt' else {}))
    return r.returncode, (r.stdout or '') + (r.stderr or '')


def commit(path, msg):
    """commit ONLY the roster file (the working tree may hold other work) and push; a rejected push merges origin once
    (never a stash, never a rebase: the main checkout's rule) and pushes again. 0 = pushed."""
    rel = os.path.relpath(path, ROOT).replace('\\', '/')
    code, out = git('commit', '-q', '-m', msg + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>', '--', rel)
    if code:
        print('NOT COMMITTED: %s' % out.strip()[-300:])
        return 1
    code, out = git('push', '-q', 'origin', 'HEAD:master', timeout=180)
    if code:
        git('fetch', '-q', 'origin', timeout=180)
        mc, mo = git('merge', '--no-edit', '-q', 'origin/master', timeout=180)
        if mc:
            git('merge', '--abort')
            print('COMMITTED, NOT PUSHED: the merge with origin/master stopped (%s): a person merges' % mo.strip()[-200:])
            return 1
        code, out = git('push', '-q', 'origin', 'HEAD:master', timeout=180)
    _, head = git('rev-parse', '--short', 'HEAD')
    print(('pushed %s' % head.strip()) if not code else 'COMMITTED, NOT PUSHED: %s' % out.strip()[-200:])
    return 0 if not code else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--key')
    ap.add_argument('--model')
    ap.add_argument('--tail', action='store_true', help='end every chain with the always-on tier (ALWAYS_ON) its runner holds')
    ap.add_argument('--uncap', action='store_true', help='with --key: move the seats of a key held to its day reset onto a model of no day limit')
    ap.add_argument('--models', default='', help="with --uncap: move only the seats on these models (comma separated); default every seat on a route a day cap binds (tools/day_cap.py)")
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--commit', action='store_true', help='with --apply: commit only the roster file and push (kit.publish needs a pushed HEAD)')
    ap.add_argument('--why', default='', help='one plain line kept on the seat and in the commit')
    ap.add_argument('--roster', default=ROSTER)
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.key and not a.tail:
        ap.error('--key KEY_NAME, or --tail')
    roster = json.load(open(a.roster, encoding='utf-8'))
    if a.tail:
        (new, changes), stuck = tail(roster), []
    elif a.uncap:
        new, changes, stuck = uncap(roster, a.key, cooling=live_cooling(), answering=live_answering(), probe=live_probe(),
                                    caps=live_caps(roster), load=live_load(),
                                    capped_models={x.strip() for x in a.models.split(',') if x.strip()} or None)
    else:
        new, changes, stuck = reseat(roster, a.key, a.model)
    for c in changes:
        print(('TAIL  ' if a.tail else 'MOVE  ') + c)
    for c in stuck:
        print('STUCK ' + c)
    if not changes:
        if stuck:                                             # UNCAP-NO-CHAIN: a parked seat is not "nothing to change" -
            return 2                                          # the STUCK lines above said why, and a stuck run exits 2
        print('nothing to change: %s' % ('every chain already ends with the always-on tier' if a.tail else
                                          'no seat or fallback on %s%s' % (a.key, (' ' + a.model) if a.model else '')))
        return 0
    if a.apply:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_ctl
        keep = open(a.roster, encoding='utf-8').read()
        new.setdefault('key_seats', {})
        if not a.tail and not a.uncap and a.model is None and a.key in new['key_seats']:   # an uncapped key comes back at its reset
            new['key_seats'][a.key] = 0                       # a key we leave: no swap may move a seat back onto it
        fit_key_seats(new)
        new.setdefault('seat_why', {})
        for c in changes:
            if '->' in c:
                new['seat_why'][c.split(':')[0]] = 'roster_reseat %s: %s%s' % (fleet_ctl.now(), c.split(': ', 1)[1], (' (%s)' % a.why) if a.why else '')
        # UNCAP-PICK (11-12, engine): ONE write, owned by apply_isolated (it writes the .tmp in text mode and replaces,
        # then rewrites only when the roster check names seats) - a seat the check refuses must fail ALONE. The check
        # used to refuse the WHOLE
        # file, so one bad pick (r11 slot 2 on a key r11 does not hold) parked every seat of the capped key.
        faults_of = (lambda p: fleet_ctl.roster_faults(os.path.basename(p))) if a.roster == ROSTER else (lambda p: [])
        dropped, faults = apply_isolated(a.roster, new, keep, faults_of)
        for d in dropped:
            print('STUCK ' + d)
        stuck.extend(dropped)
        if faults:
            open(a.roster, 'w', encoding='utf-8', newline='\n').write(keep)
            print('REFUSED (roster check): %s; the roster is as it was' % '; '.join(faults[:3]))
            return 1
        print('written %s: %d change(s), %d stuck' % (os.path.basename(a.roster), len(changes), len(stuck)))
        if a.commit:
            if a.tail:
                return commit(a.roster, 'roster_reseat --tail: %d chains end with the always-on tier%s' % (len(changes), (': ' + a.why) if a.why else ''))
            if a.uncap:
                return commit(a.roster, 'roster_reseat --uncap: %d seats off %s (day cap) onto models of no day limit, %d stuck%s' % (
                    sum('->' in c for c in changes), a.key, len(stuck), (': ' + a.why) if a.why else ''))
            return commit(a.roster, 'roster_reseat: seats off %s%s (%d moved, %d stuck)%s' % (
                a.key, (' ' + a.model) if a.model else '', sum('->' in c for c in changes), len(stuck), (': ' + a.why) if a.why else ''))
    else:
        print('dry: %d change(s), %d stuck (add --apply to write)' % (len(changes), len(stuck)))
    return 2 if stuck else 0


def fit_key_seats(doc, kept=None):
    """FIT-KEY-SEATS (11-09, engine): a reseat moves seats from one key to another, so key_seats must follow the seats or
    fleet_ctl's R4 check refuses the result ('key_seats over the seats that run: OR_KEY_A1 31 > 30', forge 22:15Z, while
    Crouton on OpenRouter was down and 92 seats waited on it). Each key's number becomes its seat count on the kept
    runners; a key set to 0 (a key we left) stays 0. Returns {key: (old, new)} for what changed."""
    if kept is None:
        if sys.path[:1] != [os.path.join(ROOT, 'tools')]:          # main's --apply put it there already: not twice
            sys.path.insert(0, os.path.join(ROOT, 'tools'))
        from fleet_kept import KEPT as kept
    cnt = {}
    for r in kept:
        for s in (doc.get('runners') or {}).get(str(r)) or []:
            cnt[s.get('key')] = cnt.get(s.get('key'), 0) + 1
    ks = doc.setdefault('key_seats', {})
    changed = {}
    for k in sorted(set(ks) | set(cnt)):
        if k is None:
            continue
        old = ks.get(k)
        new = 0 if old == 0 else cnt.get(k, 0)
        if new != old:
            ks[k] = new
            changed[k] = (old, new)
    return changed


def selftest():
    held = {'0': {'V', 'OR1', 'OC1'}, '1': {'OC2', 'OR2'}, '2': {'OC3'}}
    seat = lambda slot, h, p, k, m, fb: {'harness': h, 'provider': p, 'key': k, 'model': m, 'word': 'w%d' % slot, 'slot': slot,
                                          'fallback': [{'provider': x, 'key': y, 'model': z} for x, y, z in fb]}
    roster = {'runners': {
        '0': [seat(1, 'hermes', 'vercel', 'V', 'beam', [('vercel', 'V', 'nemo'), ('openrouter', 'OR1', 'orfree'), ('opencode', 'OC1', 'ocb')]),
              seat(2, 'hermes', 'vercel', 'V', 'beam', [('opencode', 'OC1', 'ocb')]),
              seat(3, 'hermes', 'openrouter', 'OR1', 'orfree', [('vercel', 'V', 'beam'), ('nous', 'NOUS1', 'x')])],
        '1': [seat(1, 'opencode', 'opencode', 'OC2', 'go-beam', [])]}}
    ok = 0
    new, ch, st = reseat(roster, 'V', None, held)
    s1, s2, s3 = new['runners']['0']
    assert (s1['provider'], s1['key'], s1['model']) == ('openrouter', 'OR1', 'orfree') and s1['fallback'] == [{'provider': 'opencode', 'key': 'OC1', 'model': 'ocb'}], s1; ok += 1
    assert s2['key'] == 'V' and s2['fallback'] == [{'provider': 'opencode', 'key': 'OC1', 'model': 'ocb'}] and len(st) == 1 and 'r0 slot 2' in st[0], (s2, st); ok += 1   # a Hermes seat never takes an OpenCode primary
    assert s3['key'] == 'OR1' and s3['fallback'] == [{'provider': 'nous', 'key': 'NOUS1', 'model': 'x'}], s3; ok += 1                 # a chain loses its V entries
    assert roster['runners']['0'][0]['key'] == 'V'; ok += 1                                                                                  # the input is untouched
    new2, ch2, st2 = reseat(roster, 'V', 'nemo', held)
    assert new2['runners']['0'][0]['key'] == 'V' and new2['runners']['0'][0]['fallback'][0]['model'] == 'orfree' and len(ch2) == 1 and not st2, (ch2, st2); ok += 1   # one model only
    new3, ch3, st3 = reseat(roster, 'OC2', 'go-beam', held)
    assert new3['runners']['1'][0]['key'] == 'OC2' and len(st3) == 1 and not ch3; ok += 1                                                 # nothing to take: stuck, not broken
    tier = (('opencode', 'own', 'go-ice'), ('orca', 'own', 'hy3'), ('vercel', 'V', 'beam'), ('nous', 'NOUS1', 'b1'))
    held_t = {'0': {'V', 'OR1', 'OC_KEY_A1', 'NOUS1', 'ORCA_KEY_A1'}, '1': {'OC2', 'OR2'}, '2': set()}
    roster_t = {'runners': {'0': [seat(1, 'hermes', 'vercel', 'V', 'beam', [('opencode', 'OC_KEY_A1', 'ocb')]),
                                  seat(2, 'opencode', 'opencode', 'OC_KEY_A1', 'go-beam', [('opencode', 'OC_KEY_A1', 'go-ice')])],
                            '1': [seat(1, 'opencode', 'opencode', 'OC2', 'go-beam', [])]}}
    nt, cht = tail(roster_t, held_t, tier)
    fb1 = [(f['provider'], f['key'], f['model']) for f in nt['runners']['0'][0]['fallback']]
    assert fb1 == [('opencode', 'OC_KEY_A1', 'ocb'), ('opencode', 'OC_KEY_A1', 'go-ice'), ('orca', 'ORCA_KEY_A1', 'hy3'), ('nous', 'NOUS1', 'b1')], fb1; ok += 1   # never its own primary twice
    assert nt['runners']['0'][1]['fallback'] == roster_t['runners']['0'][1]['fallback'] and nt['runners']['1'][0]['fallback'] == [
        {'provider': 'opencode', 'key': 'OC2', 'model': 'go-ice'}] and len(cht) == 2, (nt, cht); ok += 1          # an OpenCode seat takes only OpenCode; no twice
    assert tail(nt, held_t, tier)[1] == []; ok += 1                                                                                          # a second run changes nothing
    # FIT-KEY-SEATS (11-09): key_seats follows the seats after a move; a left key (0) stays 0; ghost runners do not count
    fk = {'key_seats': {'A': 3, 'B': 1, 'C': 0, 'D': 2}, 'runners': {'0': [{'key': 'A'}, {'key': 'B'}, {'key': 'B'}], '1': [{'key': 'A'}],
                                                                   '9': [{'key': 'D'}]}}
    chg = fit_key_seats(fk, kept=['0', '1'])
    assert fk['key_seats'] == {'A': 2, 'B': 2, 'C': 0, 'D': 0} and chg == {'A': (3, 2), 'B': (1, 2), 'D': (2, 0)}, (fk, chg); ok += 1
    # UNCAP (11-10): a Hermes lane seat on a capped OpenRouter key becomes an OpenCode seat on its runner's OC key; the lane
    # follows; a runner with no other unlimited key is stuck, not broken; the capped key is left off the moved chains
    ub = {'OC1': [{'provider': 'opencode', 'model': 'go-long'}, {'provider': 'opencode', 'model': 'pickle'}]}
    # DAY-CAP-RULE (the admin 12-08): OpenRouter's day cap is its ':free' ids', so the capped seats here are ':free' ones
    ru = {'unlimited_by_key': ub, 'lanes': {'0': {'key': 'OR1', 'provider': 'openrouter', 'model': 'nemo:free', 'backups': []}},
          'runners': {'0': [seat(1, 'hermes', 'openrouter', 'OR1', 'nemo:free', [('openrouter', 'OR1', 'gemma:free')]),
                            seat(2, 'opencode', 'opencode', 'OC1', 'go-beam', [])],
                      '2': [seat(1, 'hermes', 'openrouter', 'OR1', 'nemo:free', [])]}}
    nu, chu, stu = uncap(ru, 'OR1', {'0': {'OR1', 'OC1'}, '2': {'OR1'}})
    s0 = nu['runners']['0'][0]
    assert (s0['harness'], s0['provider'], s0['key'], s0['model']) == ('opencode', 'opencode', 'OC1', 'go-long') and s0['fallback'] == [
        {'provider': 'opencode', 'key': 'OC1', 'model': 'pickle'}], s0; ok += 1                                            # harness switch, the key's own list
    assert nu['lanes']['0']['model'] == 'go-long' and nu['lanes']['0']['key'] == 'OC1' and nu['runners']['0'][1] == ru['runners']['0'][1]; ok += 1
    assert len(chu) == 1 and len(stu) == 1 and nu['runners']['2'][0]['key'] == 'OR1' and ru['runners']['0'][0]['key'] == 'OR1', (chu, stu); ok += 1
    # OC-SEATS-MOVE (11-11, engine's DONE 2): 20 seats on a key cooling to its reset give 0 seats left on its capped model
    # after ONE step - they move onto the SAME key's model of no day limit first; a seat already on it is left alone; only
    # then does another held key serve (the 11-10 case above stays green).
    ru2 = {'unlimited_by_key': {'OC1': [{'provider': 'opencode', 'model': 'go-long'}, {'provider': 'opencode', 'model': 'pickle'}],
                                'OC3': [{'provider': 'opencode', 'model': 'go-beam'}]},
           'runners': {'0': [seat(i + 1, 'opencode', 'opencode', 'OC1', 'go-deep', []) for i in range(20)]
                       + [seat(21, 'opencode', 'opencode', 'OC1', 'go-long', [])]}}
    nu2, chu2, stu2 = uncap(ru2, 'OC1', {'0': {'OC1', 'OC3'}})
    left = [s for s in nu2['runners']['0'] if s['key'] == 'OC1' and s['model'] == 'go-deep']
    on_unlim = [s for s in nu2['runners']['0'] if s['key'] == 'OC1' and s['model'] == 'go-long']
    assert len(left) == 0 and len(on_unlim) == 21 and not stu2 and len(chu2) == 20, (len(left), len(on_unlim), len(chu2), stu2)
    assert all(s['fallback'] == [{'provider': 'opencode', 'key': 'OC1', 'model': 'pickle'}]
               for s in on_unlim if s['slot'] <= 20), on_unlim[0]
    assert [s for s in on_unlim if s['slot'] == 21][0]['fallback'] == []      # the seat already on it is left alone
    ok += 1
    # SEAT-HEAL-LIVE item 16 (11-11): a target the fleet reports COOLING now is never taken - the same key's next model,
    # else another held key; a roster move must never put a seat ONTO a capped model (the live 20:4xZ longcat move)
    ru3 = {'unlimited_by_key': {'OC1': [{'provider': 'opencode', 'model': 'go-long'}, {'provider': 'opencode', 'model': 'go-pickle'}],
                                'OC3': [{'provider': 'opencode', 'model': 'go-beam'}]},
           'runners': {'0': [seat(1, 'opencode', 'opencode', 'OC1', 'go-deep', [('opencode', 'OC1', 'keep-me')])]}}
    nu3, chu3, stu3 = uncap(ru3, 'OC1', {'0': {'OC1', 'OC3'}}, cooling={'opencode|go-long|OC1'})
    assert nu3['runners']['0'][0]['model'] == 'go-pickle' and not stu3, (chu3, stu3); ok += 1
    nu4, chu4, stu4 = uncap(ru3, 'OC1', {'0': {'OC1', 'OC3'}},
                            cooling={'opencode|go-long|OC1', 'opencode|go-pickle|OC1'})
    assert nu4['runners']['0'][0]['key'] == 'OC3' and nu4['runners']['0'][0]['model'] == 'go-beam', (chu4, stu4); ok += 1
    # SEAT-HEAL-LIVE item 16 done right (engine 11-11): the target is a model that ANSWERS NOW - the live seats' calls or
    # the probe - and any provider with a held key, never the same key's other free model that 429s too
    ru5 = {'unlimited_by_key': {'OC1': [{'provider': 'opencode', 'model': 'go-long'}, {'provider': 'opencode', 'model': 'go-pickle'}]},
           'fallback_keys': {'opencode': ['OC1', 'OC3'], 'vercel': ['VK']},
           'runners': {'0': [seat(1, 'opencode', 'opencode', 'OC1', 'go-deep', [('opencode', 'OC1', 'keep-me')])]}}
    nu5, chu5, stu5 = uncap(ru5, 'OC1', {'0': {'OC1', 'OC3', 'VK'}},
                            cooling={'opencode|go-long|OC1'}, answering={('opencode', 'go-pickle')})
    assert nu5['runners']['0'][0]['model'] == 'go-pickle' and not stu5, (chu5, stu5); ok += 1
    seen = []
    nu6, chu6, stu6 = uncap(ru5, 'OC1', {'0': {'OC1', 'OC3', 'VK'}},
                            cooling={'opencode|go-long|OC1'}, answering=set(),
                            probe=lambda e: seen.append((e['provider'], e['model'])) or False)
    assert stu6 and not chu6 and seen and seen[0] == ('opencode', 'go-pickle'), (chu6, stu6, seen); ok += 1
    nu7, chu7, stu7 = uncap(ru5, 'OC1', {'0': {'OC1', 'OC3', 'VK'}},
                            cooling={'opencode|go-long|OC1', 'opencode|go-pickle|OC1'}, answering={('vercel', 'reflection/beam-free')})
    s7 = nu7['runners']['0'][0]
    assert s7['provider'] == 'vercel' and s7['key'] == 'VK' and s7['model'] == 'reflection/beam-free' and not stu7, (s7, stu7); ok += 1
    # HERD FIX (engine 11-11 22:1xZ): a target key already at its measured capacity is never taken - the move goes to the
    # next key with spare (83 seats on one Vercel key cooled the whole fleet)
    ru8 = {'unlimited_by_key': {'OC1': [{'provider': 'opencode', 'model': 'go-long'}, {'provider': 'opencode', 'model': 'go-pickle'}],
                                'OC3': [{'provider': 'opencode', 'model': 'go-beam'}]},
           'runners': {'0': [seat(1, 'opencode', 'opencode', 'OC1', 'go-deep', [('opencode', 'OC1', 'keep-me')])]}}
    nu8, chu8, stu8 = uncap(ru8, 'OC1', {'0': {'OC1', 'OC3'}}, answering={('opencode', 'go-long'), ('opencode', 'go-beam')},
                            caps={'OC1': 1, 'OC3': 5}, load={'OC1': 1, 'OC3': 0})
    assert nu8['runners']['0'][0]['key'] == 'OC3' and nu8['runners']['0'][0]['model'] == 'go-beam', (chu8, stu8); ok += 1
    # UNCAP-NO-CHAIN (t_261112044504b31d95, engine 11-12): a seat parked on a day-capped key whose only answering target's
    # key carries ONE model and whose own chain is empty MOVES now - it was STUCK for 19 h (the r1 slot 6 park). The chain
    # comes from the other answering pairs on the runner's held keys, same harness first, and a key at its measured
    # capacity is never taken and never named; no answering key at all is still STUCK.
    ru9 = {'unlimited_by_key': {'NOUS1': [{'provider': 'nous', 'model': 'b1'}],
                                'OC3': [{'provider': 'opencode', 'model': 'go-beam'}],
                                'OC4': [{'provider': 'opencode', 'model': 'go-ice'}]},
           'fallback_keys': {'nous': ['NOUS1'], 'opencode': ['OC3', 'OC4']},
           'runners': {'0': [seat(6, 'hermes', 'orca', 'ORCA1', 'deepseek-flash-free', [])]}}
    nu9, chu9, stu9 = uncap(ru9, 'ORCA1', {'0': {'ORCA1', 'NOUS1', 'OC3', 'OC4'}}, answering={('nous', 'b1')})
    s9 = nu9['runners']['0'][0]
    assert (s9['provider'], s9['key'], s9['model']) == ('nous', 'NOUS1', 'b1') and not stu9 and len(chu9) == 1, (s9, chu9, stu9); ok += 1
    assert 'fallback' not in s9 and 'no chain' in chu9[0], (s9, chu9); ok += 1                    # nothing else answers: it moves anyway
    nu10, chu10, stu10 = uncap(ru9, 'ORCA1', {'0': {'ORCA1', 'NOUS1', 'OC3', 'OC4'}},
                               answering={('nous', 'b1'), ('opencode', 'go-beam')})
    s10 = nu10['runners']['0'][0]
    assert s10['key'] == 'NOUS1' and s10['fallback'] == [{'provider': 'opencode', 'key': 'OC3', 'model': 'go-beam'}], (s10, chu10, stu10); ok += 1
    nu11, chu11, stu11 = uncap(ru9, 'ORCA1', {'0': {'ORCA1', 'NOUS1', 'OC3', 'OC4'}}, answering=set(),
                               probe=lambda e: False)
    assert not chu11 and nu11['runners']['0'][0]['key'] == 'ORCA1' and len(stu11) == 1 and 'r0 slot 6' in stu11[0], (chu11, stu11); ok += 1
    nu12, chu12, stu12 = uncap(ru9, 'ORCA1', {'0': {'ORCA1', 'NOUS1', 'OC3', 'OC4'}},
                               answering={('nous', 'b1'), ('opencode', 'go-beam'), ('opencode', 'go-ice')},
                               caps={'NOUS1': 1, 'OC3': 1, 'OC4': 9}, load={'NOUS1': 1, 'OC3': 1, 'OC4': 0})
    s12 = nu12['runners']['0'][0]
    assert (s12['key'], s12['model']) == ('OC4', 'go-beam') and not stu12, (s12, chu12, stu12); ok += 1
    named = [f['key'] for f in s12['fallback']]
    assert named == ['OC4'] and 'NOUS1' not in named and 'OC3' not in named, (s12, named); ok += 1   # a key at capacity is never named
    # UNCAP-NO-CHAIN part 2 (engine 06:0xZ): the move search uses the APPLY's own two rules - a key the runner holds and a
    # chain of the target key's ACCOUNT only - so a first target the apply would refuse (another account's key: NOUS_A1 for
    # a runner on the A3 account) is skipped for the next valid one instead of being printed and then refused by the apply.
    h13 = {'2': {'ORK_A3', 'OC_A3', 'NVA_A3'}}
    ru11 = {'unlimited_by_key': {'OC_A3': [{'provider': 'opencode', 'model': 'ice'},
                                           {'provider': 'opencode', 'model': 'iceman'}],
                                 'NVA_A3': [{'provider': 'nvidia', 'model': 'kimi'}]},
            'fallback_keys': {'nous': ['NOUS_A1'], 'nvidia': ['NVA_A3'],
                              'opencode': ['OC_A3'], 'openrouter': ['ORK_A3']},
            'runners': {'2': [seat(3, 'hermes', 'openrouter', 'ORK_A3', 'inkling:free', [])]}}   # DAY-CAP-RULE: a ':free' id's day
    nu13, chu13, stu13 = uncap(ru11, 'ORK_A3', h13, answering={('nous', 'longcat'), ('nvidia', 'kimi')})
    s13 = nu13['runners']['2'][0]
    assert (s13['key'], s13['model']) == ('NVA_A3', 'kimi') and not stu13 and len(chu13) == 1, (s13, chu13, stu13); ok += 1
    assert 'NOUS_A1' not in (chu13[0] + str(s13)), (chu13, s13); ok += 1     # refused by the apply: never taken nor named
    nu14, chu14, stu14 = uncap(ru11, 'ORK_A3', h13, answering={('nous', 'longcat'), ('opencode', 'ice')})
    s14 = nu14['runners']['2'][0]
    assert (s14['key'], s14['model']) == ('OC_A3', 'ice') and not stu14, (s14, chu14, stu14); ok += 1
    assert [f['key'] for f in s14['fallback']] == ['OC_A3'], s14; ok += 1           # the chain is the target key's account only
    # dry == apply: every seat the dry run moves passes the apply's own checks (the two roster_faults rules)
    bad = [w for r, ss in (nu14.get('runners') or {}).items() for s in ss
           for w in [seat_refused(r, s.get('key'), s.get('fallback') or [], h13)] if w]
    assert not bad and not stu14, (bad, stu14); ok += 1
    # the run's own report (main): a seat that stays parked is not "nothing to change" - a STUCK-only run said why above
    # and exits 2, the same code the end of main gives a stuck run, so the caller reads one answer from the code and the
    # line together (before this the run printed STUCK and then 'nothing to change: no seat or fallback on ORCA1', exit 0)
    import contextlib
    import io
    import tempfile
    fd, path = tempfile.mkstemp(suffix='.json')
    with os.fdopen(fd, 'w', encoding='utf-8') as fh:
        json.dump(ru9, fh)
    live = {n: globals()[n] for n in ('live_cooling', 'live_answering', 'live_probe', 'live_caps', 'live_load')}
    globals().update(live_cooling=lambda now=None: set(), live_answering=lambda now=None: set(),
                     live_probe=lambda: (lambda e: False), live_caps=lambda r=None: {}, live_load=lambda: {})
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            code = main(['--key', 'ORCA1', '--uncap', '--roster', path])
    finally:
        globals().update(live)
        os.unlink(path)
    out = buf.getvalue()
    assert code == 2 and 'nothing to change' not in out and 'STUCK r0 slot 6' in out, (code, out); ok += 1
    # UNCAP-PICK (11-12, engine; the measured 16:15Z refusal): the picker used the roster-wide fallback_keys, so r11 slot 2
    # was offered NOUS_KEY_A1 - a key runner 11 does not hold - and the roster check refused the whole move. Only a held key
    # may be offered, and a refused seat must never park the others.
    rp = {'unlimited_by_key': {'OC1': [{'provider': 'opencode', 'model': 'go-long'}]},
          'fallback_keys': {'nous': ['NOUS_KEY_A1', 'OC1'], 'opencode': ['OC1']},
          'runners': {'1': [seat(2, 'opencode', 'opencode', 'OC1', 'go-deep', [('opencode', 'OC1', 'keep-me')])]}}
    npa, chpa, stpa = uncap(rp, 'OC1', {'1': {'OC1'}}, cooling={'opencode|go-long|OC1'},
                            answering={('nous', 'reflection/beam-1.0-501b-a23b:free')})
    assert not chpa and stpa and 'NOUS_KEY_A1' not in ' '.join(stpa), (chpa, stpa); ok += 1
    npb, chpb, stpb = uncap(rp, 'OC1', {'1': {'OC1'}},
                            answering={('nous', 'reflection/beam-1.0-501b-a23b:free'), ('opencode', 'go-long')})
    spb = npb['runners']['1'][0]
    assert spb['key'] == 'OC1' and spb['model'] == 'go-long' and not stpb, (spb, stpb); ok += 1   # the held key, never NOUS
    # one refused seat fails alone: the roster check names r2 slot 6, the r1 seat keeps its move
    alone = {'runners': {'1': [seat(1, 'opencode', 'opencode', 'OC1', 'go-long', [{'provider': 'opencode', 'key': 'OC1', 'model': 'keep'}])],
                         '2': [seat(6, 'opencode', 'opencode', 'OC1', 'go-long', [])]}}
    keep_text = json.dumps({'runners': {'1': [seat(1, 'opencode', 'opencode', 'OC1', 'go-deep', [])],
                                        '2': [seat(6, 'opencode', 'opencode', 'OC1', 'go-deep', [])]}})
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        path = os.path.join(td, 'roster.json')
        calls = []

        def faults_of(p):
            doc = json.load(open(p, encoding='utf-8'))
            bad = [s for s in doc['runners']['2'] if s['model'] != 'go-deep']
            calls.append(bool(bad))
            return ['r2 slot 6: ... refused'] if bad else []
        dropped, left = apply_isolated(path, copy.deepcopy(alone), keep_text, faults_of)
        fin = json.load(open(path, encoding='utf-8'))
        assert fin['runners']['1'][0]['model'] == 'go-long' and fin['runners']['2'][0]['model'] == 'go-deep' and not left, fin
        assert dropped and 'r2 slot 6' in dropped[0] and len(calls) == 2, (dropped, calls); ok += 1
    print('roster_reseat selftest: %d/35' % ok)
    return 0


if __name__ == '__main__':
    sys.exit(main())
