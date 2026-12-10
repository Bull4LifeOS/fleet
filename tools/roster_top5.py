#!/usr/bin/env python3
"""roster_top5.py - every kept runner's seats, built from the model router (engine, 2026-10-30; rebuilt 2026-11-03).

The admin 11-03 00:0xZ: "you made a tool to review all our provider and models we can use ... what with limit and what
unlimited you just dont use or update your own tools ... update your tools to cover all keys and providers and use your own
tools". So the seats come from the router (tools/model_router.py: every model our 14 keys reach, its class, its limits per
key - documented, or the 429s our windows met - and its record on our own cards), never by hand, and with no cap of mine.

Each provider is used for what it is (the admin 11-02 23:5xZ: "you treat them all the same and that what make you fail"):

  BUILDER    one seat on a runner with an OpenCode key: the Go plan's paid model ranked best for 'strategy' (its class
             go-quota). It takes only the heavy cards (engine_mcp BIG_KINDS) and runs only inside the month's pace (go_paced).
  UNLIMITED  the rest of the runner's base seats (BASE - 1) on the STRONGEST Go free model for 'bug_hunt' (class go-free:
             no limit on the plan's own page); a second one shares them only when it scores within TIE of the best (the
             admin 11-03: "should be all the strongest not the weakests": iceman 38.4 against beam 52 took 5 of 12 seats).
  LIMITED    each other key (Vercel, Nous, OpenRouter, Orca, NVIDIA) gets the agents tools/fleet_sizing.py measured for it
             (its busiest clean hour, the provider's own daily limit), spread over the runners that hold it, on its best
             (up to TOP_PER_KEY) models. A key the meter never saw answer (NVIDIA, never seated on a model that answers)
             starts at fleet_sizing.RAMP_START once a probe answered on it. Their own 429 stops them; the chain moves them.
  OUT        a model the roster's pool_out names, a preview model, a paid model (each provider's own price list; the
             router's class), a model the router calls dead on that key, and a model whose last probe on that key failed
             (not a 429) in the last PROBE_HOURS (--probe: 11-03 NVIDIA deepseek and glm timed out at 30 s while
             step-5-preview answered in 1.4 s; the old rule threw out every NVIDIA model for that).

Every seat's chain: its runner's other models of the same harness, best first (an OpenCode seat only OpenCode; a Hermes
seat its Hermes providers, then the OpenCode unlimited models, which the runner moves it onto), then
roster_reseat --tail adds the always-on tier.

    python tools/roster_top5.py --probe       probe each limited key's best models (one short call each) into probes.json
    python tools/roster_top5.py --show        the seats it would write
    python tools/roster_top5.py --apply       write them into ai_fleet.json (then fleet_ctl's roster check; reverted on a fault)
                                              (--commit: commit and push only the roster file; fleet_ctl verb roster.top5)
    python tools/roster_top5.py --selftest
"""
import ast
import calendar
import json
import math
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANE = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane')
ROSTER = os.path.join(LANE, 'ai_fleet.json')
ROUTER = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'census', 'router.json')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT, HELD  # noqa: E402
import day_cap as DC  # noqa: E402  (DAY-CAP-RULE: the one day-cap predicate; OpenRouter's day binds only ':free' ids)

PROBES = os.path.join(os.path.dirname(ROUTER), 'probes.json')
BOOK = os.path.join(os.path.dirname(ROUTER), 'census.json')      # the measured book: calls, last call and day cap a model x key
HOLDS_SEEN = os.environ.get('B4L_ROSTER_HOLDS') or os.path.join(os.path.expanduser('~'), 'B4L_work', 'roster_top5_holds.json')
HOLD_KEEP_S = 24 * 3600      # a remembered hold is kept at most a day (a day cap resets at 00:00Z, not later)
SAVED_HOLD_GRACE_S = 600     # a call this close after a saved hold's start is the event itself, never proof it ended
LEARNED_DAY = os.path.join(LANE, 'key_day_learned.json')   # the day each capped key gave (keys.learn / fleet_budget --learn)
METER = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'request_meter.jsonl')
SEAT_HOUR_FALLBACK = 200     # engine's measured calls a seat-hour, when the meter has no rate for a key
BOOK_FRESH_H = 24                # a model last called on a key longer ago than this is not seated from the book
BOOK_MIN_CALLS = 20              # fewer calls than this on a key is noise, not evidence
TRIALS = os.path.join(os.path.dirname(ROUTER), 'trials.json')     # tools/model_trial.py --tick (the orchestrator's census step)
BASE = 2                        # 11-04 (the admin: "lower you self to 2-3 runners and max 15 till you prove you can maintain them"): 1 beam-free + 1 builder; the key's day is paced (room_runner.KEY_DAY), so one seat carries it. Was 3: 2 beam-free + 1 builder. The admin 11-03 18:0xZ:
                                # "first prove you can manage it in healty way with less runners then grow". The day of one key,
                                # measured 11-03: beam-free capped at 12-16k calls a key (16:44-17:05Z), a working seat makes
                                # 150-280 calls an hour, so 12k / 24 h / ~250 = 2 beam seats a key last the day (12 drained it by 17Z)
MAX_SEATS_PER_RUNNER = 15       # 11-11 KEYS-ALL (every held key works until its own 429, then the unlimited
                                # fallbacks; engine's reading, not a quote): --apply refuses a plan over 15 seats a main runner. The 11-04 "max 15" counted a
                                # 3-runner fleet; with 12 kept runners it refused every full plan. A bound, not a target.
TIE = 1.0                       # a second Go free model shares the unlimited seats only within this of the best score
TOP_PER_KEY = 3                 # a limited key's seats rotate over its best three models (a provider's 429 is often per model)
PROBE_HOURS = 6                 # a failed probe (not a 429) keeps that model off that key this long
PLAN_HOLD_S = 300               # a PLAN ignores a hold that ends within this (a bare 429 holds a minute; the seat's start checks it)
CODE, STRAT = 'bug_hunt', 'strategy'
WORDS = {'opencode-go/beam-free': 'beamgo', 'opencode-go/iceman-contributor-free': 'iceman', 'opencode-go/deepseek-v4.1-flash': 'dsgo',
         'reflection/beam-free': 'beamvc', 'reflection/beam-1.0-501b-a23b:free': 'beamnous', 'stepfun/step-3.7-flash:free': 'stepnous',
         'thinkingmachines/inkling-small:free': 'orinkling', 'openrouter/free': 'free', 'tencent/hy3-free': 'hythree'}


def full_name(provider, model):
    """the name a seat runs: Go models 'opencode-go/<id>', old gate models 'opencode/<id>', others as listed"""
    if provider == 'opencode-go':
        return 'opencode-go/' + model
    if provider == 'opencode':
        return 'opencode/' + model
    return model


def seat_provider(provider):
    return 'opencode' if provider in ('opencode', 'opencode-go') else provider


def unlimited_table(router, roster):
    """11-06 (the admin: a stealth model is unlimited on some providers; a key at its daily limit is not the end): {key: [{provider,
    model}, ...]}, the models each key may fall back to when its seat's model caps, from what router.json proves: a limits source
    that says unlimited (OpenCode Go free models) first, then stealth models, then a preview model the roster's all_kinds names
    (Pulse Alpha). Never a model with a 429 seen on that key (window_429_days), nor one out of the pool; an all_kinds model that is
    neither stealth nor preview (a good pass rate is no proof of no limit) is not in it. Read by room_swap.unlimited_for and
    fleet_budget; the seat names are those a seat runs (full_name, seat_provider)."""
    gone = set(roster.get('pool_out') or []) | set(roster.get('trials') or {})   # a model on trial stays out: its seats wait on their own key (lane_hold)
    passed = set(roster.get('trials_passed') or [])      # a stealth model whose trial passed: a proven answer, not a guess
    kinds = set(roster.get('all_kinds') or [])
    rows = {}
    for m in router.get('models') or []:
        name = full_name(m.get('provider'), m.get('model'))
        if (name in gone or m.get('model') in gone) and name not in passed:
            continue
        if m.get('class') in ('stealth', 'go-free') and name in passed:
            # STEALTH-SEAT (11-12): the brief's chain rule - a key whose main model is held falls back to the stealth model
            # that PASSED its trial on that provider's keys, even when the router has no limits entry for it (unlimited_on []).
            for key in m.get('keys') or []:
                if ((m.get('limits') or {}).get(key) or {}).get('window_429_days') \
                        and DC.day_capped(m.get('provider'), m.get('model'), m.get('class')):
                    continue                             # a DAY 429 seen on that key keeps it out of that key's chain
                rows.setdefault(key, []).append((0, -float(m.get('forge_power') or 0), name, seat_provider(m.get('provider'))))
            continue
        for key, lim in (m.get('limits') or {}).items():
            # DAY-CAP-RULE (the admin 12-08): a window's day mark keeps out only a route a day cap can bind; a stealth or
            # go-free route's 429 is a short rate rest that the live cooling path already holds (tools/day_cap.py)
            if lim.get('window_429_days') and DC.day_capped(m.get('provider'), m.get('model'), m.get('class')):
                continue
            doc = 'unlimited' in str(lim.get('source') or '').lower()
            if doc or m.get('class') == 'stealth' or (m.get('class') == 'preview' and name in kinds):
                rows.setdefault(key, []).append((0 if doc else 1, -float(m.get('forge_power') or 0), name, seat_provider(m.get('provider'))))
    return {k: [{'provider': p, 'model': n} for _r, _f, n, p in sorted(v)] for k, v in sorted(rows.items())}


def word(model):
    w = WORDS.get(model) or re.sub(r'[^a-z]', '', model.split('/')[-1].lower())[:8]
    return w or 'agent'


def load_probes(path=PROBES):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}


PROBE_INCONCLUSIVE = ('429', 'HTTP 400', 'HTTP 401', 'HTTP 403')   # 11-03: Nous step-3.7 (400) and inkling (403) refused
                                                                   # the laptop's probe but passed 18 and 2 cards on runner 0
PROBE_TIMEOUT_CALLS = 3    # DEAD-MARKS (11-12): a timeout is a retry or a slower model, not death, for a model our own
                           # runners answered this many times on that key (NVIDIA deepseek-v4.1-flash: 841 calls, a 30 s
                           # probe timeout marked it dead and emptied the key)


def probe_timed_out(p):
    """True when the probe failed by waiting too long (a timeout, not a refusal): the request may simply be slower."""
    w = str((p or {}).get('words') or '')
    return 'TimeoutError' in w or 'timed out' in w.lower()


def book_calls(book, key, model):
    """the answered calls the measured book records for this model on this key (its exact name or its family), 0 if none."""
    fam = family(model)
    return max([int(c or 0) for (_p, k, m), (c, _l, _cap) in (book or {}).items()
                if k == key and (m == model or family(m) == fam)] or [0])


def probe_bad(probes, key, model, now=None, proven=(), book=None):
    """True when the last probe of this model on this key says it is gone (404, 410, 5xx) within PROBE_HOURS and no runner
    passed a card on it: a runner's pass outranks the laptop's probe (another machine, another request body). A TIMEOUT is
    inconclusive when our own runners answered this model on this key (PROBE_TIMEOUT_CALLS): a slower model or a short probe
    wait is a retry, never death (DEAD-MARKS 11-12)."""
    p = (probes or {}).get('%s|%s' % (key, model))
    proven = proven or (probes or {}).get('__proven__') or ()
    if not p or p.get('ok') or (key, model) in proven or any(w in str(p.get('words')) for w in PROBE_INCONCLUSIVE):
        return False
    if probe_timed_out(p) and book_calls(book_table() if book is None else book, key, model) >= PROBE_TIMEOUT_CALLS:
        return False
    return (now or time.time()) - float(p.get('at') or 0) < PROBE_HOURS * 3600


def probe_busy(probes, key, model, now=None):
    """True when the last probe of this model on this key answered 429 WITH a Retry-After still running: the key refuses
    capacity NOW, so a seat there only swaps away. 11-11 (engine; the admin: 'did you forget orca?'): ORCA's three keys
    answered 429 retry-after 7297 s at the probe and the plan still seated 17 seats on them. A bare 429 stays inconclusive
    (the old rule, an existing plant keeps it): the runner's own call decides. This is proof of a full key, never of death
    (that stays probe_bad, and a runner's pass outranks both)."""
    p = (probes or {}).get('%s|%s' % (key, model))
    if not p or p.get('ok') or (key, model) in ((probes or {}).get('__proven__') or ()):
        return False
    m = re.search(r'retry-after\s+(\d+)', str(p.get('words') or ''), re.I)
    if '429' not in str(p.get('words') or '') or not m:
        return False
    try:
        at = float(p.get('at') or 0)
    except (TypeError, ValueError):
        at = 0
    return at + int(m.group(1)) > (now or time.time())



_BOOK = None              # the measured book, read once a run (the selftest sets {} so its synthetic routers stay isolated)


def measured_book(path=BOOK):
    """{(provider, key, model): (calls, last_s, cap)} from the census's measured block: what OUR runners' own calls did on that
    key. The route can only rank a model some table knows; the fleet's own calls are the evidence (11-11 KEYS-ALL)."""
    try:
        d = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    out = {}
    for m in d.get('models') or []:
        for k, meas in (m.get('measured') or {}).items():
            if not isinstance(meas, dict):
                continue
            try:
                last = calendar.timegm(time.strptime(str(meas.get('last'))[:19], '%Y-%m-%dT%H:%M:%S'))
            except (TypeError, ValueError):
                last = 0
            out[(m.get('provider'), k, m.get('model'))] = (int(meas.get('calls') or 0), last, meas.get('cap'))
    return out


def book_table():
    global _BOOK
    if _BOOK is None:
        _BOOK = measured_book()
    return _BOOK


def capped_today(cap, now):
    """True when the book's cap (the HH:MMZ a model last answered 429 on that key) is today's: its day is spent until 00:00Z,
    so the next model of the key takes the seat (a cap time after now is yesterday's, its reset has passed)."""
    m = re.match(r'^(\d\d):(\d\d)', str(cap or ''))
    if not m:
        return False
    t = time.gmtime(now)
    ts = calendar.timegm((t.tm_year, t.tm_mon, t.tm_mday, int(m.group(1)), int(m.group(2)), 0))
    return 0 <= now - ts < 24 * 3600


_HELD = None              # {(key, model or family): until} from the runners' own cooling maps, read once a run


def iso_epoch(text):
    """the epoch of an ISO 'YYYY-MM-DDTHH:MM:SSZ' stamp (a cooling map's own `at`), 0 when it is not one."""
    try:
        return calendar.timegm(time.strptime(str(text)[:19], '%Y-%m-%dT%H:%M:%S'))
    except (TypeError, ValueError):
        return 0


BODY_FAULT_HOLD = re.compile(r'rejected this request as malformed|failed to deserialize the json body'
                             r'|duplicate field\s+`?reasoning_content`?'
                             r'|empty content is not allowed for assistant messages', re.I)


def body_fault_hold(why):
    """True when a hold's own words are a malformed REQUEST BODY (the harness's or the provider's): the model never saw a
    valid request, so a request fault is never saved as a day's death - the live minutes' hold stands and it clears by
    itself when the harness is fixed (DEAD-MARKS 11-12, engine: the duplicate-field reasoning_content 400)."""
    return bool(BODY_FAULT_HOLD.search(str(why or '')))


NOTE_LINE_MODEL = re.compile(r'^(\d\d):(\d\d)\s+[A-Z][A-Z-]*\s+(\S+):\s*(.*)$', re.S)
# a runner's own line, as fleet_seats.seat_rows reads it: '22:38 RATE reflection/beam-free: custom rejected this request as
# malformed, ...' - the time, its kind, the model it tried, then its words. The model is the pair (the seat whose model
# differs was already swapped: its line still speaks of the model it last tried).
BODY_FAULT_HOLD_S = 3600     # engine 22:50Z: a pair is out for the hour after its own 400, then back (beam-free's own room is
#                              98 calls/min, so a day-long hold would waste it)


def body_fault_line(why):
    """True when a seat's own line is a REFUSED REQUEST: the malformed body of body_fault_hold, or any HTTP 400 (the
    provider's 'This request is not valid' too: the model answered nothing, so the pair is unproven and never a seat)."""
    t = str(why or '')
    return body_fault_hold(t) or bool(re.search(r'\bHTTP 400\b', t, re.I))


_SEAT_TABLES = None


def _seat_tables():
    """the live room tables, read once a run: the 400 filter below reads the seats' own lines (a hub read, 40-80 s)."""
    global _SEAT_TABLES
    if _SEAT_TABLES is None:
        try:
            _SEAT_TABLES = _tables() or {}
        except Exception:                                # noqa: BLE001 (the hub unread: no line known, never a crash)
            _SEAT_TABLES = {}
    return _SEAT_TABLES


def body_fault_pairs(tables=None, now=None):
    """{(key, model)} a live seat's own line says were refused with a 400 IN THE LAST HOUR (FILL-400, engine 11-13 22:50Z:
    'A pair is out for 60 min after its own 400, then back' - beam-free answers 98 calls/min, so a day-long hold would waste
    it). The pair answered nothing, and a 400 is never saved as a hold (body_fault_hold), so `held_out` cannot keep it out
    and the plan seats it again. The line names the model the runner tried, which is the pair; its own HH:MM is placed on the
    seat's own clock (a line ahead of it is last night's), so a 400 at 23:50Z still counts at 00:05Z and one 61 min old does
    not. Each name is given in full and as its family, the same two forms `held_out` matches."""
    tab = _seat_tables() if tables is None else (tables or {})
    out = set()
    for t in (tab or {}).values():
        clock = iso_epoch((t or {}).get('at')) or now or time.time()
        day = clock % 86400
        for a in (t or {}).get('agents') or []:
            line = str(a.get('last_end') or a.get('note') or '')
            m = NOTE_LINE_MODEL.match(line)
            if not m or not a.get('key'):
                continue
            at = clock - day + int(m.group(1)) * 3600 + int(m.group(2)) * 60   # the line, on the seat's own day
            if at > clock + 300:                         # written just before midnight: last night's line
                at -= 86400
            if not 0 <= clock - at <= BODY_FAULT_HOLD_S:
                continue                                 # older than the hour after its own 400: the pair is back
            if not body_fault_line(m.group(4)):
                continue
            out.add((a.get('key'), m.group(3)))
            if family(m.group(3)) != m.group(3):
                out.add((a.get('key'), family(m.group(3))))
    return out


def not_bad_pair(seat, bad):
    """True when a seat's pair is not one body_fault_pairs put out for the hour (FILL-400). NEVER-CUT's keep tests it too: a
    kept seat on that pair only 400s again when its window restarts (it is no seat at all), so the keep skips it and the
    fill seats the slot from a pair with room; when no key has room the runner is one short, which is the truth."""
    key, model = (seat or {}).get('key'), (seat or {}).get('model')
    if not key or not model:
        return False                        # no pair, no seat: never keepable (family() would raise on None)
    bad = bad or ()
    return (key, model) not in bad and (key, family(model)) not in bad


def book_last(book, key, model):
    """the last call the measured book records for this model on this key (exact name or family), 0 if none."""
    fam = family(model)
    return max([int(l or 0) for (_p, k, m), (_c, l, _cap) in (book or {}).items()
                if k == key and (m == model or family(m) == fam)] or [0])


def seat_cooling(tables, key, model):
    """the bare HH:MMZ a seat's own cooling_until names for this model on this key, '' when none: a short hold's own time,
    which a saved hold of tomorrow's same time is a rollover of, never a new day cap (DEAD-MARKS 11-12)."""
    for t in (tables or {}).values():
        for a in (t or {}).get('agents') or []:
            if a.get('key') != key:
                continue
            m = str(a.get('model') or '')
            if m and m != model and family(m) != family(model):
                continue
            txt = str(a.get('cooling_until') or '').strip()
            if re.match(r'^\d\d:\d\dZ$', txt):
                return txt
    return ''


def live_calls_after(tables, key, model, at):
    """the newest epoch a LIVE seat on this key and model (or its family) called at, after `at`; 0 when none. The runner's
    own table is proof the pair ANSWERED while a saved hold still kept it out (HOLD-LIVE, engine 11-13 21:3xZ: Vercel
    reflection/beam-free was held to 00:00Z by a saved hold while 5 seats on it made 985 calls in 10 minutes). A seat whose
    model differs is a swapped seat (its calls belong to another model), so it is never evidence for this pair."""
    at = float(at or 0)
    if at <= 0:
        return 0
    best, ceiling = 0, time.time() + 300
    for t in (tables or {}).values():
        for a in (t or {}).get('agents') or []:
            if a.get('key') != key:
                continue
            m = str(a.get('model') or '')
            if m and m != model and family(m) != family(model):
                continue
            cs = a.get('calls_45') or []
            if isinstance(cs, str):
                try:
                    cs = ast.literal_eval(cs)
                except (ValueError, SyntaxError):
                    cs = []
            if not isinstance(cs, (list, tuple)):
                continue
            for e in cs:
                try:
                    e = float(e)
                except (TypeError, ValueError):
                    continue
                if at < e <= ceiling and e > best:
                    best = e
    return best


def saved_hold_stale(mk, until, at=None, book=None, tables=None, now=None, why=''):
    """True when a hold an earlier run saved outlived its cause (DEAD-MARKS 11-12): the seat's own short HH:MMZ hold was
    read as tomorrow's same time, a live seat on the pair answered after the hold began (HOLD-LIVE 11-13), or the measured
    book saw a call after it. The saved file keeps a hold across a runner's window; this keeps it from keeping a model out
    after it answered. A hold with no `why` has no provenance: the live evidence against it counts without a grace."""
    try:
        key, model = str(mk).split('|', 1)
    except ValueError:
        return False
    if not key or model == '*':
        return False                       # a key-wide OC day cap: its own budget, never a model's rollover
    until = int(until or 0)
    legacy = at is None
    at = int(at or (until - HOLD_KEEP_S))
    if at <= 0:
        return False                       # no real start (a synthetic/past stamp): no evidence it ended, keep it
    if legacy:
        g = time.gmtime(at)
        if g.tm_hour == 0 and g.tm_min == 0:
            return False                   # a saved hold to 00:00Z is the provider's real day end
    txt = seat_cooling(tables, key, model)
    if txt:
        g = time.gmtime(at)
        if txt == '%02d:%02dZ' % (g.tm_hour, g.tm_min):
            return True                    # the seat's short hold, rolled to tomorrow and saved for a day
    if now is not None and until <= now:
        return True
    if live_calls_after(tables, key, model, at if not str(why or '').strip() else at + SAVED_HOLD_GRACE_S):
        return True                        # HOLD-LIVE: a seat on the pair called after the hold began: it answers
    last = book_last(book_table() if book is None else book, key, model)
    return bool(last) and last > at + SAVED_HOLD_GRACE_S      # no call in the book is no evidence it ended


def held_now():
    """{(key, model), (key, family(model)): until_epoch} the models a runner's OWN 429 holds, from the cooling maps the
    runners publish (cooling-r0..r11). 11-11 (engine): --show planned 78 seats on opencode/big-pickle while the runners
    held it to 00:00Z; the runner's own call is the only proof a model cannot answer before then."""
    global _HELD
    if _HELD is not None:
        return _HELD
    out, src, why = {}, {}, {}
    try:
        import fleet_queue as FQ
        for r in KEPT:
            c = FQ.cc_read('cooling-r%d' % int(r)) or {}
            for mk, v in (c.get('holds') or {}).items():
                parts = str(mk).split('|')
                if len(parts) != 3:
                    continue
                until = int(v.get('until') or 0)
                at = iso_epoch(v.get('at'))
                w = str(v.get('why') or '')
                for k in ((parts[2], parts[1]), (parts[2], family(parts[1]))):
                    out[k] = max(out.get(k, 0), until)
                    src[k] = max(src.get(k, 0), at)
                    why[k] = w if len(w) >= len(why.get(k) or '') else why.get(k)
                if str(parts[1]).startswith('opencode'):
                    # OpenCode's free day is ONE budget a key (model_census P1): a hold on one free model spends the key
                    out[(parts[2], '*')] = max(out.get((parts[2], '*'), 0), until)
    except Exception:                                   # noqa: BLE001 (the hub unread: no hold known, never a crash)
        out, src, why = {}, {}, {}
    now = time.time()
    try:
        tables = _tables() or {}
    except Exception:                                   # noqa: BLE001
        tables = {}
    for k, until in table_holds(tables, now=now).items():   # DAY-HOLD: a dated seat hold (the day cap) holds the key
        out[k] = max(out.get(k, 0), until)
        src[k] = max(src.get(k, 0), now)
    for k, until in doctor_day_holds().items():             # DAY-HOLD: the doctor's own line (the hold outlives its seats)
        out[k] = max(out.get(k, 0), until)
        src[k] = max(src.get(k, 0), now)
    # 11-11 (engine's 22:35Z ask; the admin 'did you forget orca?'): the maps are PER WINDOW and a restart clears them, so a
    # spent key looked clean at the next plan and was seated again (ORCA 17 seats, then 0 calls). Keep what an earlier run
    # saw, merge it with the runners' own words now, and save it: a key spent to its reset stays out until then.
    try:
        prev = json.loads(open(HOLDS_SEEN, encoding='utf-8').read())
    except (OSError, ValueError):
        prev = {}
    for mk, v in (prev or {}).items():
        try:
            key, model = str(mk).split('|', 1)
            at = int(v.get('at') or 0) if isinstance(v, dict) else None
            until = int(v.get('until') or 0) if isinstance(v, dict) else int(v)
            w = str(v.get('why') or '') if isinstance(v, dict) else ''
        except (TypeError, ValueError):
            continue
        if model == '*' and not key.startswith('OC_KEY'):
            continue          # HOLD-ROLLOVER: a KEY hold saved here has no provenance (NOUS's 06:15Z 429 became a day)
        if body_fault_hold(w):
            continue          # DEAD-MARKS: a malformed request is never a model's day; its live minutes' hold stands
        if not (now < until <= now + HOLD_KEEP_S):
            continue
        if saved_hold_stale(mk, until, at=at, tables=tables, now=now, why=w):
            continue          # DEAD-MARKS: a mark older than its cause (it answered after it, or a short hold was rolled)
        out[(key, model)] = max(out.get((key, model), 0), until)
        src[(key, model)] = max(src.get((key, model), 0), at or 0)
    try:
        os.makedirs(os.path.dirname(HOLDS_SEEN), exist_ok=True)
        keep = {}
        for k, v in out.items():
            if not (now < v <= now + HOLD_KEEP_S):
                continue
            if body_fault_hold(why.get(k)):
                continue      # a request fault is not a day's death: never save it (it clears when the harness is fixed)
            if saved_hold_stale('%s|%s' % k, v, at=src.get(k) or now, tables=tables, now=now,
                                why=why.get(k)):
                continue      # never save a hold the evidence already contradicts
            keep['%s|%s' % k] = {'until': int(v), 'at': int(src.get(k) or now), 'why': str(why.get(k) or '')[:200]}
        open(HOLDS_SEEN, 'w', encoding='utf-8', newline='\n').write(json.dumps(keep, indent=0, sort_keys=True))
    except OSError:
        pass
    _HELD = out
    return out



def seat_hold_until(text, now=None):
    """the epoch a seat's `cooling_until` names, or 0: '11-13 00:00Z' is that month-day at midnight UTC (the year of `now`,
    next year when it is more than half a year behind), 'HH:MMZ' is today at that time (tomorrow when it has passed). The
    doctor's D8 reads the same line (fleet_doctor.seat_hold); this is the copy the plan needs without importing it."""
    now = now or time.time()
    t = str(text or '').strip()
    m = re.match(r'^(\d\d)-(\d\d)[ T](\d\d):(\d\d)Z$', t)
    if m:
        y = time.gmtime(now).tm_year
        mo, d, hh, mm = (int(m.group(i)) for i in range(1, 5))
        try:
            ts = calendar.timegm((y, mo, d, hh, mm, 0))
        except (ValueError, OverflowError):
            return 0
        if ts < now - 180 * 86400:                      # a December hold read in January: the next year
            try:
                ts = calendar.timegm((y + 1, mo, d, hh, mm, 0))
            except (ValueError, OverflowError):
                return 0
        return ts
    m = re.match(r'^(\d\d):(\d\d)Z$', t)
    if m:
        g = time.gmtime(now)
        hh, mm = int(m.group(1)), int(m.group(2))
        ts = calendar.timegm((g.tm_year, g.tm_mon, g.tm_mday, hh, mm, 0))
        return ts if ts > now else 0                     # HOLD-ROLLOVER: a bare time already passed is OVER
    return 0


DOCTOR_LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'doctor.log')
DOCTOR_TAIL = 400_000        # bytes of the log's tail read: the day caps of the last day or two, never the whole file


def doctor_day_holds(now=None, path=None):
    """{(key, '*')} every key the doctor's own D8 lines hold to a FUTURE time. 11-12 (engine 05:58Z): the roster re-seated
    OR_KEY_A3 after the doctor moved its seats at 04:29Z - roster.uncap took the hold off the live tables, so the doctor's
    log ('DAY_CAP_MOVE OR_KEY_A3: 1 of 4 seats held to 11-13T00:00Z') is where the hold outlives its seats. A hold already
    passed is no hold, so a key gets its seats back at the reset with no line to clear."""
    now = now or time.time()
    out = {}
    try:
        with open(path or DOCTOR_LOG, 'rb') as f:
            f.seek(0, 2)
            size = f.tell()
            f.seek(max(0, size - DOCTOR_TAIL))
            text = f.read().decode('utf-8', 'replace')
    except OSError:
        return out
    for ln in text.splitlines():
        if 'DAY_CAP' not in ln:
            continue
        _ts = re.match(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)Z', ln)      # HOLD-ROLLOVER: the doctor re-writes a live
        if _ts:
            try:
                _age = now - calendar.timegm(time.strptime(_ts.group(1), '%Y-%m-%dT%H:%M:%S'))
            except ValueError:
                _age = 0
            if _age > DOCTOR_FRESH_S:
                continue                                    # hold while it lasts; an old line is no evidence
        m = re.search(r'DAY_CAP_MOVE (\S+?):', ln)
        key = m.group(1) if m else ''
        if not key:                                      # the plan's own words: '... off OR_KEY_A2 (day cap) ... DAY_CAP to X'
            km = re.search(r'([A-Z][A-Z0-9_]*_KEY_[A-Z0-9]+)', ln)
            key = km.group(1) if km else ''
        hm = re.search(r'(\d\d-\d\d[ T]\d\d:\d\dZ)', ln)
        if not key or not hm:
            continue
        until = seat_hold_until(hm.group(1), now)
        if until <= now:
            continue
        named = re.search(r'held to \d\d-\d\d[ T]\d\d:\d\dZ \(([^)]+)\)', ln)
        if named:                                        # the doctor names the models (11-12): hold those models only
            for mname in named.group(1).split():
                for mk in ((key, mname), (key, family(mname))):
                    out[mk] = max(out.get(mk, 0), until)
            continue
        cnt = re.search(r'(\d+) of (\d+) seats held', ln)
        if cnt and cnt.group(1) == cnt.group(2):         # EVERY seat of the key held: the key's day cap
            out[(key, '*')] = max(out.get((key, '*'), 0), until)
        # else: the line cannot name the model, and a model's cap is not the key's day (engine 06:46Z)
    return out


def table_holds(tables=None, now=None):
    """{(key, model), (key, '*')} the seats' own cooling_until: a DAY hold (DAY_HOLD_S ahead or more) is the key's
    (engine 05:58Z: OR_KEY_A3 held to 11-13T00:00Z while the roster re-seated it), a minute's 429 is that MODEL's only -
    under MODEL-SPREAD each model has its own budget, so one model cooling must not empty the key. Passed: no hold."""
    now = now or time.time()
    out = {}
    try:
        got = tables if tables is not None else _tables()
        for t in (got or {}).values():
            for a in (t or {}).get('agents') or []:
                k, until, model = a.get('key'), seat_hold_until(a.get('cooling_until'), now), a.get('model')
                if not k or until <= now:
                    continue
                if model:                                   # MODEL-HOLD: a model's hold is never the key's day
                    for mk in ((k, model), (k, family(model))):
                        out[mk] = max(out.get(mk, 0), until)
                elif until > now + DAY_HOLD_S:              # an entry with no model, long: the key's
                    out[(k, '*')] = max(out.get((k, '*'), 0), until)
    except Exception:                                   # noqa: BLE001 (no tables: no dated hold known, never a crash)
        return {}
    return out


def held_out(held, key, model, now=None, min_left=0):
    """True when a runner's own 429 holds this key's model past now (the exact name or the model family on that key). Under
    OpenCode the whole free day is one budget a key, so a hold on any of its free models holds every model on the key.
    min_left: a PLAN ignores a hold that ends within it (a bare 429 holds a minute and would empty a key for six hours);
    the seat's own start check passes 0 and still waits or swaps (DEAD-MARKS 11-12)."""
    now = now or time.time()
    # DAY-CAP-RULE (the admin 12-08): a key-wide day hold holds only the key's routes a day cap can bind (tools/day_cap.py:
    # on OpenRouter its ':free' ids); a stealth route on the same key answers through it. Its own exact hold still holds it.
    if (held.get((key, '*')) or 0) > now + min_left and DC.day_capped(DC.key_provider(key), model):
        return True
    return (held.get((key, model)) or held.get((key, family(model))) or 0) > now + min_left


def book_candidates(book, keys, roster, probes=None, now=None):
    """[(score, provider, key, model, class, limited)] one a key: the model our runners called last on it, from the book.
    11-11 KEYS-ALL (every held key works until its own 429, then the unlimited fallbacks): a key whose route
    lists no model - Nous's longcat, Vercel's beam-free - is still seated from its own measured calls, never by a guess."""
    now = now or time.time()
    out_models = set((roster or {}).get('pool_out') or [])
    best = {}
    for (prov, key, model), (calls, last, cap) in (book or {}).items():
        if key not in keys or calls < BOOK_MIN_CALLS or not last or now - last > BOOK_FRESH_H * 3600:
            continue
        if model in out_models or full_name(prov, model) in out_models or capped_today(cap, now):
            continue
        if probe_bad(probes, key, model, now):          # a laptop probe that says gone, with no runner pass
            continue
        if probe_busy(probes, key, model, now):         # its own probe says 429, capacity: no seat until the Retry-After
            continue
        if held_out(held_now(), key, model, now, PLAN_HOLD_S):   # a runner's own 429 holds it: no seat before that time
            continue
        if silent_out(key, model):                       # SEAT-HOUR: seated, live and silent for an hour: not seated again
            continue
        score = round(38.0 + min(8.0, 2.0 * math.log10(1 + calls)), 1)
        if key not in best or (last, calls) > best[key][0]:
            best[key] = ((last, calls), (score, prov, key, model, 'measured', bool(cap)))
    return [v for _k, v in best.values()]


STRONG_MARK = 40.0              # a model with no top-half record of ours is strong only at this stealthmark or above
_RANK = re.compile(r'rank (\d+) of (\d+) measured')


def family(model):
    """one name for a model on every provider: 'reflection/beam-free' and 'opencode-go/beam-free' are both 'beam'"""
    f = model.split('/')[-1].lower().replace(':free', '')
    return re.sub(r'-free$', '', f)


def weak_models(router, rating=None):
    """{(provider, model): why} for every free model that is not strong. The admin 11-03 15:0xZ: iceman "thats the weakest
    model from all the stealth/preview/free ... you choose to made you self weak insted of strong". The router's scores
    could not tell: its own-record scores reuse the benchmark slots, so iceman (rank 13 of 21) and beam (rank 11 on the
    same provider) were both 46.1 and TIE let iceman share the unlimited seats. Strong now means one of two pieces of
    evidence: a record of ours in the top half of the measured models on any provider (any kind), or a stealthmark of
    STRONG_MARK or more (mimo, minimax: strong on paper, their OpenCode records hurt by the room-rights bug of 11-03).
    A model with neither, unknown ones included, takes no seat and backs no seat.
    The measured record outranks all of that (tools/card_rating.py, the roster's card_rating; the admin 11-03 15:3xZ):
    a model with card_rating.MIN_CARDS closed cards is weak only when card_rating calls it weak ("measured: ..."; iceman
    18 %, openrouter/free 8 %) and strong otherwise (inkling-small 75 %, weak on paper). A why that starts "unmeasured"
    keeps the model off the unlimited seats and every chain, but a limited key may still spend its own calls on it."""
    rating = rating or {}
    cards, mweak = rating.get('cards_by_model') or {}, rating.get('weak') or {}
    # the same weights on another provider fail the same cards (11-03: nemotron-3.5-lightning weak as nvidia/..-free still
    # took OpenRouter's nvidia/..:free seat): a measured weak counts for the family unless that exact name passed its own
    mweak_f = {family(n): '%s (as %s)' % (w, n) for n, w in mweak.items()}
    best = {}
    for route in (router.get('routes') or {}).values():
        for e in route:
            m = _RANK.search(e.get('by') or '')
            if m:
                rank, of = int(m.group(1)), int(m.group(2))
                f = family(e['model'])
                best[f] = min(best.get(f, (99, of)), (rank, of))
    out = {}
    for m in router.get('models') or []:
        if m.get('class') not in ('free', 'go-free', 'stealth'):
            continue
        name = full_name(m['provider'], m['model'])
        if name in mweak:
            out[(m['provider'], m['model'])] = 'measured: %s' % mweak[name]
            continue
        if int(cards.get(name) or 0) >= int(rating.get('min_cards') or 6):
            continue                                                # measured and not weak: strong on our own cards
        if family(m['model']) in mweak_f:
            out[(m['provider'], m['model'])] = 'measured: %s' % mweak_f[family(m['model'])]
            continue
        if m['model'].endswith('router/free'):
            out[(m['provider'], m['model'])] = 'unmeasured: a router that picks any free model, the weak ones too'
            continue
        f = family(m['model'])
        rank, of = best.get(f, (None, None))
        mark = m.get('stealthmark')
        if rank is not None and rank <= (of + 1) // 2:
            continue
        if mark is not None and float(mark) >= STRONG_MARK:
            continue
        n, k = SCORES.get((m['provider'], m['model']), (0, 0))
        if n >= SCORE_MIN_TASKS and k * 6 >= n * 5:
            # 11-04 (the admin on Crouton Alpha: "first review it score it if it worth out time"): a new stealth model has no
            # record of ours and could never earn one; a code-checked score of 5 in 6 or better lets a limited key try it
            out[(m['provider'], m['model'])] = 'unmeasured: code-checked %d of %d tasks (tools/model_score.py), on trial' % (k, n)
            continue
        out[(m['provider'], m['model'])] = 'unmeasured: %s, stealthmark %s' % (
            'best record rank %d of %d' % (rank, of) if rank else 'no record of ours', mark if mark is not None else 'none')
    return out


SCORE_MIN_TASKS = 5
try:
    import model_score as _MS
    SCORES = _MS.pass_rates()           # {(provider, model): (tasks, passed)}; tests set it
except Exception:                       # noqa: BLE001  (no record, or room_pool unreadable: no score evidence)
    SCORES = {}


LANE_MAX = 15                           # the admin 11-04: "10-15 agents per runner" on a stealth model with no rate limit


def lane_seats(lane):
    """a stealth lane's seats (roster 'lanes': {runner: {key, provider, model, seats, backups}}). The admin 11-04 on Crouton
    Alpha: "unlimited api calls for that model so you could run many many of those 10-15 agents per runner ... that we can
    burn without killing open code/orca/other providers". Its seats count apart from MAX_SEATS; its backups are the same
    model on other keys only, so a lane seat never takes another provider's better models."""
    n = min(int(lane.get('seats') or 0), LANE_MAX)
    model = lane['model']
    chain = [{'provider': b['provider'], 'key': b['key'], 'model': b.get('model', model)} for b in lane.get('backups') or []][:5]
    seats = [{'harness': 'opencode' if seat_provider(lane['provider']) == 'opencode' else 'hermes',
              'provider': seat_provider(lane['provider']), 'key': lane['key'], 'model': model, 'word': word(model),
              'slot': i, 'fallback': chain} for i in range(1, n + 1)]
    if not chain:                       # the runner refuses an empty fallback list; a seat with no backup has no such field
        for x in seats:
            del x['fallback']
    return seats          # the runner's eight fields only (room_check)


OFF_LIST = set()   # (provider, model) its provider's public list no longer names; main() fills it (health.LISTS), tests set it


def read_off_list(router, fetch=None):
    """11-03 23:5xZ: Orca took deepseek-v4.1-flash-free off its list while the router (19:50Z) still named it, and the roster
    kept it as a backup on 7 seats; health saw it, this tool did not. A list that cannot be read, or reads empty, removes nothing."""
    import health as H
    fetch = fetch or H.fetch_ids
    off = set()
    for prov in sorted({m.get('provider') for m in router.get('models') or []} & set(H.LISTS)):
        try:
            ids = fetch(H.LISTS[prov])
        except Exception:                                       # noqa: BLE001
            continue
        if not ids:
            continue
        for m in router.get('models') or []:
            if m.get('provider') == prov and not ({m['model'], m['model'].split('/', 1)[-1], full_name(prov, m['model'])} & ids):
                off.add((prov, m['model']))
    return off


def ranked(router, kind, keys, roster, probes=None, limited_ok=False):
    """[(score, provider, key, model, class, limited)] best first: the route for `kind` crossed with the keys held.
    limited_ok: a limited key's own seats (the admin 11-03: "open router should be used till you drain it and replaced
    by unlimited models till his limit rating restart"): a model weak only on paper may spend that key's calls; a model
    weak on our own cards never takes a seat"""
    by = {(m['provider'], m['model']): m for m in router.get('models') or []}
    out_models = set(roster.get('pool_out') or [])
    weak = weak_models(router, roster.get('card_rating'))
    out = []
    for e in (router.get('routes') or {}).get(kind) or []:
        m = by.get((e['provider'], e['model'])) or {}
        cls = m.get('class')
        name = full_name(e['provider'], e['model'])
        w = weak.get((e['provider'], e['model']))
        if (e['provider'], e['model']) in OFF_LIST:
            continue
        if cls == 'paid' or (cls == 'preview' and name not in set(roster.get('trials_passed') or [])) or name in out_models or e['model'] in out_models or                 (w and not (limited_ok and w.startswith('unmeasured') and 'no record of ours, stealthmark none' not in w)):
            # 11-03 16:3xZ: a model with no evidence at all (NVIDIA muse-glimmer-30b, llama-3.2-90b-vision) took the NVIDIA
            # seats when the key's known models timed out, and hung there with 0 calls: a limited key needs some evidence too
            continue
        for k in e.get('keys') or []:
            if k not in keys or k in (m.get('dead_keys') or []) or probe_bad(probes, k, e['model']) \
                    or probe_busy(probes, k, e['model']) or held_out(held_now(), k, e['model'], min_left=PLAN_HOLD_S) \
                    or silent_out(k, e['model']):
                continue
            lim = (m.get('limits') or {}).get(k) or {}
            out.append((float(e.get('score') or 0), e['provider'], k, e['model'], cls,
                        bool(lim.get('window_429_days')) and DC.day_capped(e['provider'], e['model'], cls)))   # DAY-CAP-RULE
    seen = {(c[1], c[2], c[3]) for c in out}
    for c in book_candidates(book_table(), keys, roster, probes):
        if (c[1], c[2], c[3]) not in seen:      # a key no route lists: the fleet's own calls seat it
            out.append(c)
    if limited_ok:
        # a limited key's own seats go best-measured first: our pass rate on closed cards (card_rating), a model with too
        # few cards at nine tenths of the fleet's rate (tried, below the proven ones); the route's score breaks ties
        cr = roster.get('card_rating') or {}
        rates, cards, fr = cr.get('rates') or {}, cr.get('cards_by_model') or {}, float(cr.get('fleet_rate') or 0.4)
        def power(x):
            nm = full_name(x[1], x[3])
            return rates[nm] if int(cards.get(nm) or 0) >= int(cr.get('min_cards') or 6) and nm in rates else 0.9 * fr
        return sorted(out, key=lambda x: (-power(x), -x[0]))
    return sorted(out, key=lambda x: -x[0])


def go_models(router, cls):
    return [m for m in router.get('models') or [] if m.get('provider') == 'opencode-go' and m.get('class') == cls]


def inside_pace(router, oc_key, now=None):
    """True while the key's MONTHLY Go use is under the month's even pace (opencode_room_try.month_cap, the same rule the
    seat applies at its start). 11-03: A2 and A3 at 41 % against 36.9 % allowed: their builder seats started paced,
    stalled on no tool call and passed 0, while A1 (35 %) passed 21; such a seat is better on the unlimited model."""
    import opencode_room_try as OT
    u = (((router.get('keys') or {}).get(oc_key) or {}).get('usage') or {}).get('usage') or {}
    cap = OT.month_cap(u, now)
    if cap is None:
        return True                                         # no monthly window read: the seat's own start check decides
    return float((u.get('monthly') or {}).get('percent') or 0) < cap


def builder(router, oc_key):
    """the Go quota model whose family ranks best for strategy on our record (the router's norm groups a family)"""
    best = {}
    for e in (router.get('routes') or {}).get(STRAT) or []:
        fam = re.sub(r'[^a-z0-9.]', '', e['model'].split('/')[-1].lower().replace(':free', '').replace('-free', ''))
        best[fam] = max(best.get(fam, 0.0), float(e.get('score') or 0))
    cands = []
    for m in go_models(router, 'go-quota'):
        fam = re.sub(r'[^a-z0-9.]', '', m['model'].lower())
        if fam in best:
            cands.append((best[fam], m['model']))
    if not cands:
        return None
    return ('opencode-go', oc_key, sorted(cands, key=lambda x: -x[0])[0][1])


def plan_runner(router, r, keys, roster, quota, probes=None, caps=None):
    """one runner's seats; quota: {limited key: seats on this runner}"""
    seats = []
    code = ranked(router, CODE, keys, roster, probes)
    lim = ranked(router, CODE, keys, roster, probes, limited_ok=True)
    # 11-12 (engine 02:45Z): the OC key is a LIMITED key too (its free day), so its seats come from the same ranking a
    # limited key uses - otherwise a model weak only on paper (longcat, beam: no top-half record yet) could never take a
    # seat, and a fresh-day OC key read 'no model could be seated'.
    oc_key = next((k for k in sorted({c[2] for c in lim if seat_provider(c[1]) == 'opencode'})), None)
    hermes_keys = sorted({c[2] for c in code if seat_provider(c[1]) != 'opencode'})
    if oc_key:
        b = builder(router, oc_key) if inside_pace(router, oc_key) else None
        # the OC key's free models reach it as 'opencode' (old-gate free: beam, longcat...) or 'opencode-go' (Go free);
        # both are free, and the seat takes the model's own provider, never a paid class (the builder covers that)
        free = [c for c in lim if seat_provider(c[1]) == 'opencode' and c[2] == oc_key
                and c[4] in ('go-free', 'unlimited', 'free', 'stealth', 'measured')]
        free.sort(key=lambda c: (c[1] != 'opencode-go', -c[0]))   # the Go plan's own free model first (as before); a old gate
                                                                   # free model is the second seat, never the first
        free = [c for c in free if c[0] >= free[0][0] - TIE] if free else free      # the strongest only (ties share)
        n_free = BASE - 1                                       # the builder's seat is never given to beam (a key's day)
        if free:
            per = [n_free // len(free)] * len(free)
            for i in range(n_free - sum(per)):
                per[i] += 1
            for c, n in zip(free, per):
                seats += [(c[1], oc_key, c[3])] * n
        if b:
            seats.append(b)
    hermes_keys = sorted(set(hermes_keys) | {c[2] for c in lim if seat_provider(c[1]) != 'opencode'})
    for k in hermes_keys:
        mine = [c for c in lim if c[2] == k]
        if not mine:
            continue
        mine = mine[:TOP_PER_KEY]
        n = int(quota.get(k, 1))
        if not oc_key:
            n = max(n, len(mine))                                 # a runner with no unlimited model: its key's best three
        for i in range(n):
            c = mine[i % len(mine)]
            seats.append((c[1], k, c[3]))
    if caps:
        # engine 02:45Z: VERCEL carried 1110 calls/h, never cooling, and got 4 seats because fleet_sizing says one a key.
        # A key with headroom takes the runner's spare base seats; cap_seats() trims the plan to every key's cap after.
        room = [(caps.get(k, 0), k) for k in hermes_keys if caps.get(k, 0) > int(quota.get(k, 1) or 0)]
        if room:
            best = max(room)[1]
            mine = [c for c in lim if c[2] == best][:TOP_PER_KEY]
            for i in range(max(0, BASE - 1)):
                if mine:
                    c = mine[i % len(mine)]
                    seats.append((c[1], best, c[3]))
    out = []
    for slot, (prov, key, model) in enumerate(seats, 1):
        sp = seat_provider(prov)
        harness = 'opencode' if sp == 'opencode' else 'hermes'
        chain, seen = [], {(key, full_name(prov, model))}
        best_go = next((c for c in code if c[4] == 'go-free'), None)
        for c in sorted(code, key=lambda c: c is not best_go):       # the strongest unlimited Go model first, then by score
            cp = seat_provider(c[1])
            if harness == 'opencode' and cp != 'opencode':
                continue
            if c[1] == 'opencode-go' and c[4] != 'go-free':
                continue                                           # a paid Go model is never a backup
            if c[1] == 'opencode' and harness == 'hermes':
                continue                                           # a Hermes seat's OpenCode backups are the unlimited Go ones
            nm = full_name(c[1], c[3])
            if (c[2], nm) in seen:
                continue
            seen.add((c[2], nm))
            chain.append({'provider': cp, 'key': c[2], 'model': nm})
            if len(chain) == 5:
                break
        out.append({'harness': harness, 'provider': sp, 'key': key, 'model': full_name(prov, model), 'word': word(full_name(prov, model)),
                    'slot': slot, 'fallback': chain})
    return out


KEY_PROVIDER = (('OC_KEY_', 'opencode'), ('OR_KEY_', 'openrouter'), ('NOUS_KEY_', 'nous'), ('ORCA_KEY_', 'orca'),
                ('VERCEL_', 'vercel'), ('NVIDIA_KEY_', 'nvidia'), ('GEMINI_KEY_', 'google'))


def fallback_keys(held=HELD):
    """{provider: [key, ...]} of every key the fleet holds. The admin 11-03: "runners should hold all those keys as fall
    backs ... if all runners all hold all the keys there is always a fall back". agentfleet.yml gives every runner every key
    (8ea6f213); the seats stay on each runner's own account keys (HELD), the swap pool takes these (room_pool.runner_keys)"""
    out = {}
    for k in sorted({k for ks in held.values() for k in ks}):
        prov = next((p for pre, p in KEY_PROVIDER if k.startswith(pre)), None)
        if prov:
            out.setdefault(prov, []).append(k)
    return out


def limited_keys(kept=KEPT, held=HELD):
    return sorted({k for r in kept for k in held.get(r, ()) if not k.startswith('OC_KEY')})


def key_cap(caps, key):
    """the roster's key_cap for this key (its prefix, e.g. 'ORCA_KEY_'), None when it names none"""
    return next((int(n) for pre, n in sorted((caps or {}).items(), key=lambda x: -len(x[0])) if key.startswith(pre)), None)


def hour_calls(path=None, samples=6):
    """{key: calls in the last hour} from the meter's ten-minute samples (each row's own calls_10m, or its models' sum).
    This is the screen's number (engine 06:46Z): ~960 calls in the hour at 06:41Z, against ~2,700 at 04:39Z."""
    out = {}
    try:
        with open(path or METER, encoding='utf-8') as f:
            rows = f.read().splitlines()[-samples:]
    except OSError:
        return out
    for ln in rows:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        for k, v in (r.get('keys') or {}).items():
            n = v.get('calls_10m')
            if n is None:
                n = sum(int(c or 0) for c in (v.get('models') or {}).values())
            out[k] = out.get(k, 0) + int(n or 0)
    return out


def seat_rule(n, answered, seated_before, live=True):
    """A key SEATED in the last plan that made 0 calls in the last hour gets 0 new seats; a key that answered gets at
    least one. Engine 06:46Z, measured: the 06:32Z plan kept 9 Gemini seats (0 calls in the hour) and gave NOUS 0 (140
    calls); one probe had passed Gemini and failed longcat. A key never seated is left to ramp/probe as before.
    live (ZERO-CALL-SPIRAL, engine 11-12): a 0 counts only when the key's seats had a live window that hour; after a
    crashed/never-started window the 0 means nothing and the key keeps its day's seats."""
    if answered > 0:
        return max(int(n), 1)
    if seated_before > 0 and live:
        return 0
    return int(n)


def quotas(sizing, kept=KEPT, held=HELD, probes=None, ramp=6, caps=None, calls=None, was=None, live=None, live_runners=None):
    """{runner: {limited key: seats}}: each key's measured agents (fleet_sizing) spread over the kept runners holding it,
    the first runners taking the remainder; a key the meter gives 0 starts at `ramp` once a probe answered on it.
    SEAT-LIVE (11-13, engine_helper; Fable H5): live_runners, when given, is the runners whose window runs now (window_health):
    a key's seats are spread over the holders that are live, the others get 0. Before, Vercel's five seats went one each to
    r0, r3, r5, r6 and r9 and the three windows that were done made their seats count as seated while no seat could call (the
    orchestrator said 5 of 24 working). No live holder (gh unreadable, every window done) keeps the old spread over all."""
    want = {k['key']: int(k.get('agents') or 0) for k in (sizing or {}).get('keys') or []}
    out = {r: {} for r in kept}
    for k in limited_keys(kept, held):
        holders = [r for r in kept if k in held.get(r, ())]
        n = want.get(k, 0)
        if n <= 0:
            alive = any(v.get('ok') for kk, v in (probes or {}).items() if kk.startswith(k + '|'))
            n = ramp if alive else (1 if k not in want else 0)
        if calls is not None:                # ITEM 1: the last hour's measured calls outrank one probe
            n = seat_rule(n, int(calls.get(k, 0) or 0), int((was or {}).get(k, 0) or 0),
                          True if live is None else bool(live.get(k)))
        cap = key_cap(caps, k)
        if cap is not None:
            n = min(n, cap)                  # 11-03 the admin: prove health on few seats, then grow (the roster's key_cap)
        on = [r for r in holders if str(r) in {str(x) for x in live_runners}] if live_runners else []
        if on:
            for r in holders:
                out[r][k] = 0
            holders = on
        for i, r in enumerate(holders):
            out[r][k] = n // len(holders) + (1 if i < n % len(holders) else 0)
    return out


# 11-04 (the admin through site 65845: "the best free model Google offers, even if it is only 20 calls a day"): each Gemini
# key a main runner holds gets ONE seat on the best Flash that answers, falling to the lite one only on that key's 429/503.
# The router cannot rank them yet (no record of ours, no stealthmark), so the order is the admin's, pinned here.
# Measured 11-04 19:xxZ on all three keys: 3.6-flash and 3.5-flash-lite answer 200; 3.7/3.8-flash 503; every Pro refused
# (FreeTier per-day quota). Pro goes first on judge cards only once engine's 08:12Z re-test sees it answer.
GOOGLE_ORDER = ('gemini-3.6-flash', 'gemini-3.5-flash-lite')
GOOGLE_SPREAD = ('gemini-3.6-flash', 'gemini-3.5-flash-lite', 'gemini-3.8-flash')   # one seat a model (MODEL-SPREAD)


def google_seats(r, held, roster, seats):
    """[seat] one per Gemini key runner r holds; its chain: the lite model on the same key, then the runner's Hermes chain"""
    out = []
    out_models = set((roster or {}).get('pool_out') or [])
    order = [m for m in GOOGLE_ORDER if m not in out_models]
    if not order:
        return out
    tail = next((s.get('fallback') or [] for s in seats if s.get('harness') == 'hermes'), [])
    for k in sorted(x for x in held.get(r, ()) if x.startswith('GEMINI_KEY_')):
        # MODEL-SPREAD (11-12): each Gemini model has its own free-tier budget, so one seat a model (3.6, then the lite,
        # then 3.8) - a 3.6 seat cooling no longer costs the key its lite seat. cap_seats still trims the key to its cap.
        spread = [m for m in GOOGLE_SPREAD if m not in out_models] or [order[0]]
        for n, m in enumerate(spread[:3]):
            # MODEL-SPREAD: the chain is the key's OTHER spread models (a cooling 3.6 falls to the lite on the same key),
            # then the runner's Hermes tail, never more than five (the same rule as before, one model wider)
            chain = [{'provider': 'google', 'key': k, 'model': x} for x in spread if x != m and x not in out_models][:4]
            chain += [c for c in tail if c.get('provider') != 'google'][:5 - len(chain)]
            out.append({'harness': 'hermes', 'provider': 'google', 'key': k, 'model': m, 'word': word(m),
                        'slot': len(seats) + len(out) + 1, 'fallback': chain})
    return out


def trial_seats(r, trials, seats):
    """[seat] of the model trials open on runner r (tools/model_trial.py: {model: {key, runner, provider}}). The admin 11-05:
    "you never set up free agents on other providers because you never scored them". A trial seat runs one new model until
    it closes model_trial.CARDS cards; it has no fallback, and room_swap.lane_hold keeps it on its own model (it waits on its
    own key), so every card it closes is the model's own. Counted apart from MAX_SEATS, like a lane; model_trial caps them."""
    out = []
    for model, t in sorted((trials or {}).items()):
        if str(t.get('runner')) != str(r):
            continue
        prov = seat_provider(t.get('provider') or '')
        out.append({'harness': 'opencode' if prov == 'opencode' else 'hermes', 'provider': prov, 'key': t['key'], 'model': model,
                    'word': word(model), 'slot': len(seats) + len(out) + 1})
    return out


def main_seats(new, lanes=None, trials=None):
    """the seats MAX_SEATS counts: the main runners' seats, a lane's, a Gemini seat and a model trial's counted apart"""
    tri = {(t.get('key'), m) for m, t in (trials or {}).items()}
    return sum(1 for r, seats in new.items() if r not in (lanes or {}) for s in seats
               if s.get('provider') != 'google' and (s.get('key'), s.get('model')) not in tri)



_ZERO = {}                 # {key: why} a key the plan gave no seats by a CAP (not a dead model), read by not_seated


def not_seated(new, held=HELD, probes=None):
    """{key: why} for every held key the plan gives no seat: a runner 429 holds it, its own probe answered 429 with a
    Retry-After still running, or a cap (a day hold, its spent day, ITEM 1's hour rule) zeroed it - never the old catch-all
    when the plan itself says why. 11-11 (the admin: 'did you forget orca?')."""
    seated = {s.get('key') for seats in (new or {}).values() for s in seats}
    now = time.time()
    h = held_now()
    out = {}
    for key in sorted({k for ks in held.values() for k in ks}):
        if key in seated:
            continue
        until = h.get((key, '*')) or 0
        if until > now:
            out[key] = 'a runner 429 holds the key to %s' % time.strftime('%H:%MZ', time.gmtime(until))
            continue
        busy = sorted({str(mk).split('|', 1)[1] for mk in (probes or {}) if str(mk).startswith(key + '|')
                       and probe_busy(probes, key, str(mk).split('|', 1)[1], now)})
        if busy:
            out[key] = 'its own probe answered 429 (capacity) on %s' % ', '.join(busy[:2])
        elif key in _ZERO:
            out[key] = _ZERO[key]                 # DEAD-MARKS 11-12 (engine 70815): the cap's own reason, never 'dead'
        else:
            holds = sorted({m: v for (k, m), v in h.items() if k == key and v > now}.items(), key=lambda x: -x[1])
            bad = sorted({str(mk).split('|', 1)[1] for mk in (probes or {}) if str(mk).startswith(key + '|')
                          and probe_bad(probes, key, str(mk).split('|', 1)[1], now)})
            why = []
            if holds:
                why.append('its models are held: ' + ', '.join('%s to %s' % (m, time.strftime('%H:%MZ', time.gmtime(v)))
                                                                for m, v in holds[:2]))
            if bad:
                why.append('probe says gone: ' + ', '.join(bad[:2]))
            out[key] = ('no model could be seated (%s)' % '; '.join(why)) if why else \
                'no model could be seated (every candidate is dead on it or over its limit)'
    return out



_DAY = None                # {KEY: seats} for the learned day, read once a run (the selftest sets {}), like _BOOK and _HELD


def learned_day(path=LEARNED_DAY):
    """{KEY: the calls its best capped day gave} from key_day_learned.json: only a key that hit its day cap is paced."""
    try:
        d = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    out = {}
    for k, v in (d.get('keys') or {}).items():
        try:
            n = int(v.get('day') or 0)
        except (TypeError, ValueError):
            continue
        if n > 0:
            out[str(k)] = n
    return out


def meter_window(now=None, path=METER):
    """({key: calls since 00Z}, {key: calls in the last hour}) from the request meter's 10-minute samples."""
    now = now or time.time()
    t = time.gmtime(now)
    midnight = calendar.timegm((t.tm_year, t.tm_mon, t.tm_mday, 0, 0, 0))
    today, hour = {}, {}
    try:
        lines = open(path, encoding='utf-8').read().splitlines()[-400:]
    except OSError:
        return today, hour
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        at = float(r.get('t') or 0)
        for k, v in (r.get('keys') or {}).items():
            n = int((v or {}).get('calls_10m') or 0)
            if at >= midnight:
                today[k] = today.get(k, 0) + day_calls(k, v, n)     # DAY-CAP-RULE: a stealth call never eats the day
            if now - at <= 3600:
                hour[k] = hour.get(k, 0) + n
    return today, hour


def day_calls(key, v, n):
    """DAY-CAP-RULE (the admin 12-08): of one meter sample's n calls on a key, the ones that spend its DAY - only the calls on
    a model a day cap can bind when the sample names its models (tools/day_cap.py: a stealth route on an OpenRouter key never
    eats the ':free' day), else all n (no split known)"""
    ms = (v or {}).get('models')
    if not isinstance(ms, dict) or not ms:
        return n
    prov = (v or {}).get('provider') or DC.key_provider(key)
    return sum(int(c or 0) for mdl, c in ms.items() if DC.day_capped(prov, mdl))


def day_seats(day, left, rate, now):
    """the seats a learned key may hold now: what is left of its day / (hours to the next 00Z x its measured calls a
    seat-hour). 11-12 (engine, G2-SEATS): up to 70 lane seats over 3 OC keys burned a key's free day in ~3 h; a day is a
    number of calls, so spread it with FEWER SEATS. A key with any day left may hold 1 - never 0 for the math's sake."""
    t = time.gmtime(now)
    midnight = calendar.timegm((t.tm_year, t.tm_mon, t.tm_mday, 0, 0, 0)) + 86400
    hours = max(1.0 / 60, (midnight - now) / 3600.0)
    rate = max(1.0, float(rate or SEAT_HOUR_FALLBACK))
    return max(1, int(max(0.0, left) / (hours * rate)))



def clean_hours(now=None, path=METER, span_h=24):
    """{KEY: calls in its best CLEAN hour of the last `span_h`} from the request meter: a clean hour is six 10-minute samples
    in a row in which the key had no cooling seat (limited 0) and at least one working seat. A key that never had one is
    absent (no proof of its rate -> one seat, the hour rule's floor). 11-12 (engine, HOUR-SEATS): the keys were not out of
    day, they were over their per-minute rate, and 8 seats on a key that carries 600 calls an hour only cools."""
    now = now or time.time()
    try:
        lines = open(path, encoding='utf-8').read().splitlines()
    except OSError:
        return {}
    rows = []
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        at = float(r.get('t') or 0)
        if now - at <= span_h * 3600 + 600:
            rows.append((at, r.get('keys') or {}))
    rows.sort()
    best = {}
    for i in range(len(rows) - 5):
        window = rows[i:i + 6]
        if window[-1][0] - window[0][0] > 3900:            # six samples, about an hour apart at the ends
            continue
        for k in window[0][1]:
            try:
                cells = [w[1].get(k) or {} for w in window]
                if any(int(c.get('limited') or 0) >= max(1, int(c.get('agents') or 0)) for c in cells):
                    continue          # every seat cooling: a throttle hour, no proof of a rate
                if not any(int(c.get('working') or 0) for c in cells):
                    continue
                calls = sum(int(c.get('calls_10m') or 0) for c in cells)
            except (TypeError, ValueError):
                continue
            if calls > best.get(k, 0):
                best[k] = calls
    return best


def hour_seats(clean_calls, rate):
    """seats a key's own clean hour carries: calls an hour / calls a seat-hour, at least 1; a key with no clean hour (None)
    keeps 1, so it proves its rate with one seat instead of cooling eight."""
    if clean_calls is None:
        return 1
    rate = max(1.0, float(rate or SEAT_HOUR_FALLBACK))
    return max(1, int(max(0, clean_calls) / rate))



PER_MODEL_PROVIDER = {'google'}       # documented per-model limits (Google free tier: RPM and RPD EACH model); every other
                                      # provider's limit is one budget a key, so its cap stays a key cap


def provider_key(key):
    """the provider a key name belongs to (the same split key_names uses)."""
    k = str(key)
    for pre, prov in (('OC_KEY_', 'opencode'), ('OR_KEY_', 'openrouter'), ('NOUS_KEY_', 'nous'), ('ORCA_KEY_', 'orca'),
                      ('VERCEL_', 'vercel'), ('NVIDIA_KEY_', 'nvidia'), ('GEMINI_KEY_', 'google')):
        if k.startswith(pre):
            return prov
    return ''


def model_seats(models, per_model):
    """{model: seats} for one key: per model when the provider limits per model, one seat a model (its own clean hour's
    calls / its own rate, at least 1 while it answers); None when the key is one budget (the shared cap applies).
    `models` = {model: (calls in its best clean hour or None, calls in the last sample)}: a model with 0 calls in the last
    sample while the key cools is taken as cooling itself, so it gets no extra seat, and if every model is 0 the key keeps
    the shared cap (no proof any of them answers). 11-12 (engine 04:16Z; gemini_paid's capacity map): each Gemini key was
    pinned to 3.6-flash (84-95 % cooling) while 3.5-flash-lite, 2.5/3.1-flash-lite and 3.8-flash had 0 seats."""
    if not per_model or not models:
        return None
    live = {m: c for m, (_clean, c) in models.items() if int(c or 0) > 0}
    if not live:
        return None                                       # nothing answers now: the shared cap (usually 1) applies
    out = {}
    for m, (clean, _c) in models.items():
        if m not in live and len(live) < len(models):
            continue                                      # this model shows no call this sample: it gets no extra seat
        out[m] = max(1, int((clean or 0) / SEAT_HOUR_FALLBACK)) if clean else 1
    return out or None


def day_caps(now=None, learned=None, tables=None, hour_bound=True):
    """{KEY: seats} for every learned key: its day minus the calls it made today, at its own measured calls a seat-hour.
    A key not in the learned file is absent (unlimited by this rule). hour_bound=False (FLOW-SEATS-2) leaves out the
    clean-hour bound: a key with 1 seat makes 1 seat's calls, so its clean hour held it at 1 seat for ever."""
    global _DAY
    if hour_bound and _DAY is not None and learned is None and tables is None:
        return _DAY
    now = now or time.time()
    learned = learned_day() if learned is None else learned
    today, hour = meter_window(now)
    worked = {}
    try:
        got = tables if tables is not None else _tables()
        for t in (got or {}).values():
            for a in (t or {}).get('agents') or []:
                k = a.get('key')
                if not k or not a.get('last_call'):
                    continue
                try:                                    # 11-12 (engine 03:53Z): the rate is calls a seat-hour, so only the
                    age = now - calendar.timegm(time.strptime(str(a['last_call'])[:19], '%Y-%m-%dT%H:%M:%S'))
                except (TypeError, ValueError):         # seats that CALLED in the last hour count - every seat that ever had
                    continue                            # a last_call (80 on Gemini A1) made the rate 0.27 and the cap 31
                if 0 <= age <= 3600:
                    worked[k] = worked.get(k, 0) + 1
    except Exception:                                   # noqa: BLE001 (no tables: the hourly calls are the rate of one seat)
        worked = {}
    clean = clean_hours(now)
    caps = {}
    last_models = {}                                     # MODEL-SPREAD: the meter's last sample per key and model
    try:
        for ln in open(METER, encoding='utf-8').read().splitlines()[-3:]:
            r = json.loads(ln)
            for k, v in (r.get('keys') or {}).items():
                last_models[k] = {m: int(c or 0) for m, c in (v.get('models') or {}).items()}
    except (OSError, ValueError):
        last_models = {}
    for k, day in learned.items():
        rate = (hour.get(k, 0) / max(1, worked.get(k, 1))) or SEAT_HOUR_FALLBACK
        caps[k] = day_seats(day, day - today.get(k, 0), rate, now)
        if hour_bound:
            caps[k] = min(caps[k], hour_seats(clean.get(k), rate))
    for k, calls in clean.items():                      # HOUR-SEATS: every key the meter saw is bounded by its clean hour
        if k in caps or not hour_bound:
            continue
        rate = (hour.get(k, 0) / max(1, worked.get(k, 1))) or SEAT_HOUR_FALLBACK
        caps[k] = hour_seats(calls, rate)
    every = set(caps) | set(clean) | set(learned) | (set() if hour_bound else {x for ks in HELD.values() for x in ks})
    for k in sorted(every):                             # MODEL-SPREAD: per-model providers get one seat a model
        if provider_key(k) not in PER_MODEL_PROVIDER:
            continue
        # a model with 0 calls may simply be unseated, so the meter cannot prove it cooling: every model that is not held
        # and not refused by its own probe gets one seat (its own budget), and a dead one costs one seat, not the key
        cand = [m for m in GOOGLE_SPREAD if not held_out(held_now(), k, m)]
        caps[k] = max(1, len(cand))
    if hour_bound:
        _DAY = caps
    return caps


def _tables():
    import fleet_seats as FS
    return FS.read_tables()


def live_seats(rows=None, now=None):
    """{key: seats that HOLD A START or were put out} from the runners' own room tables (state working/stopped): ITEM 1's
    hour rule zeroes a key whose seats RAN and made no calls, never one whose plan has not started (a waiting seat, no
    start). DEAD-MARKS 11-12 (engine 70815, measured live): NOUS 2 / NVIDIA_KEY_A1 4 seats planned at 12:44Z, 0 calls in
    the hour, and the 13:0xZ plan zeroed them before any window could start; the generic 'every candidate is dead' line
    then hid the real cause."""
    if rows is None:
        try:
            import fleet_seats as FS
            rows = FS.seat_rows(_tables(), now or time.time())
        except Exception:                               # noqa: BLE001 (the hub unread: no live seat known, never a crash)
            return {}
    out = {}
    for x in rows or []:
        key, state = (x or {}).get('key'), (x or {}).get('state')
        if key and state in ('working', 'stopped'):
            out[key] = out.get(key, 0) + 1
    return out


def live_calls(rows=None, now=None):
    """{key: calls our seats made in the last ten minutes} from the room tables: the meter samples every ten minutes, so a
    seat that started calling after the last sample reads 0 in the meter while its own table says it answers (DEAD-MARKS
    11-12: NVIDIA_KEY_A1's r1 was working with 4 calls, last 13:18Z, and the meter said 0 - the plan zeroed the key)."""
    if rows is None:
        try:
            import fleet_seats as FS
            rows = FS.seat_rows(_tables(), now or time.time())
        except Exception:                               # noqa: BLE001
            return {}
    out = {}
    for x in rows or []:
        key = (x or {}).get('key')
        if key:
            out[key] = out.get(key, 0) + int((x or {}).get('calls10') or 0)
    return out


CRASH_MIN_S = 300          # a window whose rooms died in its first five minutes never had a seat that could call


def window_runs():
    """{run id: row} of the fleet workflow's last 15 dispatched runs (ONE gh list), each with status, conclusion, createdAt
    and updatedAt; {} when gh or the partner token cannot answer (no window known is no crash and no silence, and the day
    caps still hold the keys they held)."""
    try:
        import fleet_ctl as FC
        out = __import__('subprocess').run(
            ['gh', 'run', 'list', '-R', FC.FLEET_REPO, '--workflow', 'agentfleet.yml', '-L', '15', '--json',
             'databaseId,status,conclusion,createdAt,updatedAt,displayTitle'],
            capture_output=True, text=True, timeout=90, env=FC.partner_env()).stdout
        rows = json.loads(out[out.index('['):])
    except Exception:                                   # noqa: BLE001 (gh, the token, a hung call: no window known)
        return {}
    return {str(r.get('databaseId')): r for r in rows if isinstance(r, dict) and r.get('databaseId') is not None}


def window_health(tables=None, now=None, runs=None):
    """{runner: {live, minutes, status, conclusion}} of the runner's own window run (the id in its room table): live when
    that run overlapped the last hour and was not a crash (its rooms died in the first CRASH_MIN_S). ZERO-CALL-SPIRAL
    (engine 11-12): a key's 0 calls count only when its seats had such a live window; a never-started, ended or crashed
    window makes the 0 meaningless, so the key keeps its day's seats."""
    now = now or time.time()
    runs = window_runs() if runs is None else runs
    out = {}
    for r, t in (tables or {}).items():
        row = (runs or {}).get(str((t or {}).get('run') or '')) or {}
        c, u = iso_epoch(row.get('createdAt')), iso_epoch(row.get('updatedAt'))
        minutes = max(0.0, (u - c) / 60.0) if c and u else 0.0
        open_ = str(row.get('status') or '').lower() in ('in_progress', 'queued', 'pending', 'waiting')
        overlapped = bool(c and u and c <= now and u >= now - 3600)
        out[str(r)] = {'live': bool(overlapped and (open_ or minutes * 60 >= CRASH_MIN_S)),
                       'minutes': round(minutes, 1), 'status': str(row.get('status') or ''),
                       'conclusion': str(row.get('conclusion') or '')}
    return out


SILENT_WINDOW_MIN = 60        # SEAT-HOUR: a seat's silence counts only after its window has run this long
ROLLOVER_GRACE_S = 1800       # SEAT-HOUR: right after 00:00Z a day cap has just lifted; the hour before it proves nothing
_SILENT = frozenset()         # {(key, family(model))} the models the last plan found seated, live and silent for an hour


def silent_models(tables=None, health=None, now=None):
    """SEAT-HOUR (11-13, engine_helper; Fable H5 part three, engine 71446): {(key, family(model))} a seat sits on in a window
    that ran at least SILENT_WINDOW_MIN minutes and live this hour, with no call from ANY seat of that model on that key in the
    last hour (last_call, or calls in the last 45 minutes). roster_top5 seated a model from the book whenever its last call was
    inside BOOK_FRESH_H = 24 h, so a model capped since 14:00Z was seated again at 23:55Z. This is the per-MODEL form of
    seat_rule (which is per key). Not counted: a window younger than the minimum (a restart has no hour yet), and the first
    ROLLOVER_GRACE_S after 00:00Z (a day cap lifts at the reset; the hour before it says nothing about the model now)."""
    now = time.time() if now is None else now
    t = time.gmtime(now)
    if t.tm_hour * 3600 + t.tm_min * 60 + t.tm_sec < ROLLOVER_GRACE_S:
        return frozenset()
    seated, called = set(), set()
    for r, tab in (tables or {}).items():
        h = (health or {}).get(str(r)) or {}
        if not h.get('live') or float(h.get('minutes') or 0) < SILENT_WINDOW_MIN:
            continue
        for a in (tab or {}).get('agents') or []:
            key, model = (a or {}).get('key'), (a or {}).get('model')
            if not key or not model:
                continue
            fk = (key, family(model))
            seated.add(fk)
            lc = iso_epoch((a or {}).get('last_call'))
            if (lc and now - lc <= 3600) or (a or {}).get('calls_45') or int((a or {}).get('calls_min') or 0) > 0:
                called.add(fk)
    return frozenset(seated - called)


def silent_out(key, model):
    """True when the last plan found this model seated on this key, live, and silent for the hour (silent_models)"""
    return (key, family(model)) in _SILENT


def key_live(key, tables=None, health=None):
    """True when a runner with a seat on this key had a live window that hour: only then does its 0 calls count against
    the key. A key whose seats were removed (the spiral) or whose rooms crashed reads False, so its seats come back."""
    for r, t in (tables or {}).items():
        if not any((a or {}).get('key') == key for a in (t or {}).get('agents') or []):
            continue
        if ((health or {}).get(str(r)) or {}).get('live'):
            return True
    return False


def cap_seats(out, caps, trials=()):
    """drop the seats over each learned key's count, across ALL runners (the key's day is one budget); a key not capped is
    untouched. The runners keep order, so the first seats (the strongest models) stay. A TRIAL seat ((key, model) in
    `trials`) is counted apart and never trimmed by the key's cap: it waits on its own key (lane_hold) and its result is
    what decides the seats (STEALTH-SEAT 11-12: big-pickle's trial on a day-held OC key never reached the roster)."""
    if not caps:
        return out
    used = {}
    for r in sorted(out):
        kept = []
        for st in out[r]:
            k = st.get('key')
            # DAY-CAP-RULE (the admin 12-08): a seat on a route no day cap binds (a stealth route on an OpenRouter key) is
            # never trimmed by its key's day and never counted in it - a ':free' day hold zeroes the key, not its stealth seats
            dayless = not DC.day_capped(st.get('provider') or DC.key_provider(k), st.get('model'))
            if k in caps and not dayless and used.get(k, 0) >= caps[k] and (k, st.get('model')) not in trials:
                continue
            kept.append(st)
            if k in caps and not dayless:
                used[k] = used.get(k, 0) + 1
        out[r] = kept
    return out


DOCTOR_FRESH_S = 30 * 60   # a doctor DAY_CAP line older than this is stale (the doctor re-emits every ~15 min)
DAY_HOLD_S = 2 * 3600       # the doctor's D8 line (fleet_doctor.DAY_CAP_S): a hold this far ahead is a day cap


SEATS_PER_RUNNER = 8          # FLOW-SEATS-2: the one seat target of a runner (rooms_loop.SEATS_PER_RUNNER is the same number)


def take_all(router, runners, old=()):
    """TAKE-ALL (11-13 19:4xZ): the roster's all_kinds list grown by every seated model (a seat's or its fallback's) that the
    router classes unlimited, stealth, preview or go-free, Google left out (its keys keep their day cap). It was written as a
    patch around the 11-05 rule (seat_may_take gave a model not on UNLIMITED/trials/all_kinds only the heavy kinds, so after
    FLOW-SEATS-2 39 of 96 seats waited beside 63 open small cards: fleet_hour 19:36Z '5 of 93 seats working'). NO-LIMITED-RULE
    (11-13) retired that rule - every seat takes every kind now - so the list no longer decides a card; it stays as the record
    of the models the router classes unlimited, and a hand entry already there is kept."""
    cls = {}
    for m in router.get('models') or []:
        if seat_provider(m.get('provider') or '') != 'google' and m.get('class') in FREE_CLASSES + ('free',):
            cls[m.get('model')] = True
    seen = set(old or ())
    for seats in (runners or {}).values():
        for s in seats:
            for x in [s] + list(s.get('fallback') or []):
                if cls.get(x.get('model')) and seat_provider(x.get('provider') or '') != 'google':
                    seen.add(x.get('model'))
    return sorted(seen)


def fill_seats(new, caps=None, target=SEATS_PER_RUNNER, kept=None, held=None, ok=None, free=None, extra=None, prooms=None):
    """FLOW-SEATS-2 (the admin 11-13 18:0xZ: "i gave you so much keys ... the keys and models can be replaced ... you just
    swap the key and model", "not a rule on rule above more rules"): every kept runner reaches `target` seats, and no seat
    is ever cut. A runner below the target takes copies of the plan's own seats that carry a fallback chain (room_swap
    moves such a seat in place on a 429, no restart), each time the copy whose key has the most measured room left
    (`caps`: day_caps - its day and its clean hour at its calls a seat-hour - with a held key at 0; a key absent from caps
    is unlimited), a (key, model) the runner does not seat yet first. A capped or held key only stops being copied: its
    seats stay and swap down their own chains. Before this, GOAL-S2 SIZE cut 27 planned seats to 15 and runners 7-10 sat at
    0 seats while 27 of 66 open cards waited in them. `held` {runner: keys}: a copy goes only onto a key its runner holds
    (fleet_ctl R4: any other never starts), its chain only on that key's own account (the runner refuses another's);
    `ok(seat)` is the runner's own slot check (a Vercel model off the free list, a malformed slot). `free` {(key, model)}:
    the models the router classes unlimited, stealth, preview or go-free on that key and no runner holds now - the admin
    11-13: "stleath/preview/free somtimes have no limits or they have extremly high limits like vercel beam opencode beam
    ... you made tool for it" - so no day cap bounds them: their own 429 swaps the seat down its chain. `prooms`
    {(key, model): room} (pair_rooms): a copy never stacks a pair past the calls a minute it carried at its first 429.
    `extra`: more templates (those models seated on keys the plan did not seat them on). Returns (plan, info)."""
    caps = dict(caps or {})
    prooms = dict(prooms or {})
    pair_room = lambda s: prooms.get((s.get('key'), s.get('model')),
                                     prooms.get((s.get('key'), family(s.get('model'))), 10 ** 6))
    order = sorted(set(new) | {str(r) for r in (kept or ())}, key=lambda v: int(v) if str(v).isdigit() else 99)
    out = {r: [dict(s) for s in new.get(r) or []] for r in order}
    used, pused = {}, {}
    for seats in out.values():
        for s in seats:
            used[s.get('key')] = used.get(s.get('key'), 0) + 1
            pused[(s.get('key'), s.get('model'))] = pused.get((s.get('key'), s.get('model')), 0) + 1
    tpl, seen = [], set()
    for r in order:
        for s in out[r]:
            kmodel = (s.get('key'), s.get('model'))
            if s.get('fallback') and kmodel not in seen:
                seen.add(kmodel)
                tpl.append(dict(s))            # a copy: the planned seat itself is never changed
    for s in extra or []:
        kmodel = (s.get('key'), s.get('model'))
        if s.get('fallback') and kmodel not in seen:
            seen.add(kmodel)
            tpl.append(dict(s))
    for s in list(tpl):                        # a chain's own entries are measured models too (8de02fa6: rebuilt from the
        chain = s.get('fallback') or []        # model book): each one heads a seat whose chain is the rest + the old head
        for i, f in enumerate(chain):
            kmodel = (f.get('key'), f.get('model'))
            if not f.get('key') or not f.get('model') or kmodel in seen:
                continue
            seen.add(kmodel)
            prov = seat_provider(f.get('provider') or s.get('provider') or '')
            head = {k: v for k, v in s.items() if k in ('provider', 'key', 'model')}
            tpl.append(dict(s, provider=prov, key=f['key'], model=f['model'], word=word(f['model']),
                            harness='opencode' if prov == 'opencode' else 'hermes',
                            fallback=[dict(x) for j, x in enumerate(chain) if j != i] + [head]))

    def account(k):
        m = re.search(r'_A(\d+)$', str(k or ''))
        return m.group(1) if m else None
    for t in tpl:                              # the runner refuses a backup on another account's key than its seat's
        a = account(t.get('key'))
        t['fallback'] = [dict(f) for f in t.get('fallback') or [] if not (a and account(f.get('key')) and account(f.get('key')) != a)]
    tpl = [t for t in tpl if t['fallback'] and (ok is None or ok(t))]
    info = {'added': 0, 'short': [], 'templates': len(tpl)}

    free = set(free or ())

    def room(s):                               # a provider's limit is per key (PER_MODEL_PROVIDER: Google is per model,
        if (s.get('key'), s.get('model')) in free:   # and day_caps has it); an unlimited-class model has no day cap
            return 10 ** 6
        return (caps[s.get('key')] if s.get('key') in caps else 10 ** 6) - used.get(s.get('key'), 0)
    for r in order:
        have = {(s.get('key'), s.get('model')) for s in out[r]}
        while len(out[r]) < int(target):
            cands = [(i, s) for i, s in enumerate(tpl) if room(s) > 0 and pair_room(s) - pused.get((s.get('key'), s.get('model')), 0) > 0
                     and (held is None or s.get('key') in held.get(r, ()))]
            if not cands:
                info['short'].append(r)
                break
            _i, pick = min(cands, key=lambda c: ((c[1].get('key'), c[1].get('model')) in have,
                                                 (c[1].get('key'), c[1].get('model')) not in free, -room(c[1]), -pair_room(c[1]), c[0]))
            c = dict(pick)
            c['fallback'] = [dict(f) for f in pick.get('fallback') or []]
            c['slot'] = len(out[r]) + 1
            out[r].append(c)
            used[c.get('key')] = used.get(c.get('key'), 0) + 1
            pused[(c.get('key'), c.get('model'))] = pused.get((c.get('key'), c.get('model')), 0) + 1
            have.add((c.get('key'), c.get('model')))
            info['added'] += 1
    info['tpl'] = tpl                          # the copies' templates: spread_pairs moves stacked seats onto these pairs
    return out, info


SAMPLES = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'proving_day.jsonl')
RATE_LINE = re.compile(r'^(\d{2}):(\d{2})\s+(RATE|PAY)')
SEAT_CALLS_MIN = 1.23        # calls a minute one seat made (11-13 20:0xZ, the median over the day's loaded pairs)
RATE_WIN_S = 600          # the window a pair's calls a minute is measured over (10 min)
RAMP_SEATS = 1            # the room an unmeasured pair starts on (the ramp a new key gets, NVIDIA_KEY_A3 style: 1 seat)


def _ramp_room(clean_h):
    """the room an unmeasured pair may carry: RAMP_SEATS, doubled for each hour today it carried calls without a 429
    (engine 11-13 20:2xZ: 'the room doubles each clean hour'); no call today -> no clean hour -> RAMP_SEATS"""
    return RAMP_SEATS << max(0, int(clean_h))


def _sample_rows(samples=None, day=None):
    """the day's own samples (proving_day.jsonl: every runner's seats, their key, model, calls and the runner's own line,
    one sample every ~23 min), the corpus every pair room is learned from"""
    if isinstance(samples, list):
        return samples
    day = day or time.strftime('%Y-%m-%d', time.gmtime())
    out = []
    with open(samples or SAMPLES, encoding='utf-8', errors='replace') as fh:
        for ln in fh:
            ln = ln.strip()
            if not ln.startswith('{'):
                continue
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            if str(d.get('at') or '').startswith(day):
                out.append(d)
    return out


def _best_rate(cs, up_to=None, win=RATE_WIN_S):
    """the most calls a minute this set of call times carried in any `win` window (at or before up_to when given)"""
    cs = sorted(c for c in cs if up_to is None or c <= up_to)
    best, j = 0, 0
    for i, c in enumerate(cs):
        if j < i:
            j = i
        while j < len(cs) and cs[j] < c + win:
            j += 1
        if j - i > best:
            best = j - i
    return best / (win / 60.0)


def _pair_rate(cs, first=None):
    """the calls a minute a pair carried at its first 429 (the best 10 min before that line), or the day's own best when
    the 429 came before the first sample that saw the pair (the Vercel beam pair 11-13: 10395 calls, its 429 at 00:09Z)"""
    r = _best_rate(cs, first) if first is not None else _best_rate(cs)
    return r if r > 0 or first is None else _best_rate(cs)


def pair_rooms(samples=None, day=None, seat_calls_min=None):
    """FILL-SEATS (engine 11-13 20:0xZ, 20:2xZ): the room of each free pair (key, model), learned and with no fixed cap.
    A pair that pushed back today carried `r` calls a minute at its first 429 (the best `r` over the 10 min before that
    line, or the day's best when the 429 came before our first sample); one seat makes `s` calls a minute (the median over
    the day's loaded pairs); so the pair's room is r / s seats. A pair that made calls today and did not 429 keeps its full
    room (10**6). A pair with NO call today is unmeasured: it gets the ramp a new key starts on, RAMP_SEATS, doubled for
    each clean hour it carries calls without a 429 - so hy3-free on ORCA_KEY_A2 (0 calls today) gets 1 seat, not 21, and
    the rest of its seats go to measured pairs. Before this, 56 of 90 seats sat silent on 429s while `fill_seats` stacked
    15 of them on dots-3-note (12.1 calls/min).
    Returns ({(key, model): room, (key, family(model)): room}, {(key, model): the numbers behind it})."""
    rows = _sample_rows(samples, day)
    calls, first, seats, clean = {}, {}, {}, {}
    for r in rows:
        d = str(r.get('at') or '')[:10]
        for v in (r.get('runners') or {}).values():
            for s in v.get('seats') or []:
                km = (s.get('key'), s.get('model'))
                for c in s.get('calls') or []:
                    calls.setdefault(km, set()).add(int(c))
                    clean.setdefault(km, set()).add(int(c) // 3600)
                le = str(s.get('last_end') or '')
                m = RATE_LINE.match(le)
                if m and ('429' in le or 'capped' in le or 'RATE' in le):
                    t = calendar.timegm(time.strptime('%sT%s:%s:00' % (d, m.group(1), m.group(2)), '%Y-%m-%dT%H:%M:%S'))
                    if km not in first or t < first[km]:
                        first[km] = t
                    clean.get(km, set()).discard(t // 3600)   # an hour it pushed back in is no clean hour
    for v in ((rows[-1] if rows else {}).get('runners') or {}).values():
        for s in v.get('seats') or []:
            seats[(s.get('key'), s.get('model'))] = seats.get((s.get('key'), s.get('model')), 0) + 1
    if seat_calls_min is None and calls:                    # one seat's own rate, measured, never a number of mine
        per = [_pair_rate(cs, first.get(km)) / seats[km] for km, cs in calls.items()
               if seats.get(km) and _pair_rate(cs, first.get(km)) > 0]
        per.sort()
        seat_calls_min = per[len(per) // 2] if per else SEAT_CALLS_MIN
    seat_calls_min = max(0.1, float(seat_calls_min or SEAT_CALLS_MIN))
    rooms, ev = {}, {('__seat__', ''): seat_calls_min}
    for km, cs in calls.items():                           # a pair that made a call today: measured
        rate = _pair_rate(cs, first.get(km))
        room = max(1, int(rate / seat_calls_min)) if km in first else 10 ** 6
        if km in first:                                    # a pair that pushed back: its measured room
            rooms[km] = room
            if family(km[1]) != km[1]:
                rooms[(km[0], family(km[1]))] = room
        ev[km] = {'calls': len(cs), 'rate': round(rate, 1), 'first': first.get(km), 'seats': seats.get(km, 0), 'room': room}
    for km in seats:                                       # a pair seated now that made no call today: the ramp
        if km in ev:
            continue
        room = _ramp_room(len(clean.get(km) or ()))
        if room < 10 ** 6:
            rooms[km] = room
            if family(km[1]) != km[1]:
                rooms[(km[0], family(km[1]))] = room
        ev[km] = {'calls': 0, 'rate': 0.0, 'first': None, 'seats': seats[km], 'room': room, 'ramp': room}
    return rooms, ev


def never_cut(plan, current, ok=None):
    """NEVER-CUT (the admin's rule, engine 11-13 21:30Z): a plan never takes a seat away. The router's plan can find no key
    with room - every key day-capped before 00:00Z - and the seats a runner already has are still its seats: each waits on
    its own key for that key's reset and swaps in place when the reset comes, instead of the runner running with none. A
    seat the runner's own check refuses is never kept (it could not start). Slots are renumbered 1..n after the keep, so a
    kept seat never shares a slot with a planned one. Returns (plan, kept count)."""
    out = {r: [dict(s) for s in seats] for r, seats in plan.items()}
    cur = {str(k): v for k, v in (current or {}).items()}
    kept = 0
    for r in list(out):
        want = cur.get(str(r)) or []
        have = out[r]
        if len(have) >= len(want):
            continue
        # NC-DUPS (engine 23:3xZ): count copies, never dedupe. A runner carries several seats on one key+model (FILL's
        # copies); a set of pairs kept one of each and cut 11 seats on r1/r7/r9 at 23:22Z (8d70c971, 92 -> 81).
        left = {}
        for s in have:
            km = (s.get('key'), s.get('model'))
            left[km] = left.get(km, 0) + 1
        for s in want:
            if len(have) >= len(want):
                break
            km = (s.get('key'), s.get('model'))
            if left.get(km, 0) > 0:                      # this current seat is already in the plan: one copy matched
                left[km] -= 1
                continue
            if ok is not None and not ok(s):
                continue
            have.append(dict(s))
            kept += 1
    for seats in out.values():
        for i, s in enumerate(seats, 1):
            s['slot'] = i
    return out, kept


def cut_refused(now, new):
    """CUT-CHECK (engine 11-13 23:4xZ; the admin's rule that seats are never cut): the apply never commits a runner with
    fewer seats than the roster it replaces. Returns [(runner, had, planned, lost)] for every runner in both, where `lost`
    is that runner's multiset deficit of (key, model) pairs, sorted; an empty list means the plan cuts nothing. 8d70c971
    cut runners 1, 7 and 9 (92 -> 81) while NEVER-CUT was in place, because it kept one seat a key+model pair and FILL
    makes several copies of one pair - a count, never a dedupe, is what a cut is measured on. A runner that leaves the
    roster on purpose is out of scope: the apply plans every runner the probes measured, so there is no such case today
    (the apply prints those separately as `dropped runners`)."""
    out = []
    for r, seats in (new or {}).items():
        was = (now or {}).get(str(r))
        if was is None or len(seats) >= len(was):
            continue
        had, got = {}, {}
        for s in was:
            km = (s.get('key'), s.get('model'))
            had[km] = had.get(km, 0) + 1
        for s in seats:
            km = (s.get('key'), s.get('model'))
            got[km] = got.get(km, 0) + 1
        lost = sorted(((k, m, had[(k, m)] - got.get((k, m), 0)) for k, m in had
                       if had[(k, m)] > got.get((k, m), 0)), key=lambda x: (str(x[0]), str(x[1])))
        out.append((str(r), len(was), len(seats), lost))
    return out


def cut_words(cuts):
    """cut_refused's output as the lines the apply prints: one CUT REFUSED a runner (at most four lost pairs a line, then
    '...'), then the summary line - fleet_orchestrator's log keeps only the LAST line of a verb run (120 chars), so the
    runners it named must be in it."""
    order = sorted(cuts, key=lambda x: int(x[0]) if x[0].isdigit() else 99)
    lines = []
    for r, had, planned, lost in order:
        why = ', '.join('%s %s x%d' % km for km in lost[:4]) + (', ...' if len(lost) > 4 else '')
        lines.append('CUT REFUSED r%s: %d -> %d (lost: %s)' % (r, had, planned, why))
    lines.append('REFUSED: a runner would have fewer seats than now (%s): seats are never cut; nothing written'
                 % ', '.join('r%s %d -> %d' % (r, had, planned) for r, had, planned, _ in order))
    return lines


def seat_counts(plan):
    """The per-runner seat counts the apply puts in its commit message: 'r0 8, r1 8, r2 4', numeric runner order, so a
    cut per runner is visible in git log instead of only the total."""
    return ', '.join('r%s %d' % (r, len(seats)) for r, seats in
                     sorted(plan.items(), key=lambda kv: int(kv[0]) if str(kv[0]).isdigit() else 99))


def spread_pairs(plan, rooms, tpls=(), held=None, ok=None):
    """FILL-SEATS (engine 11-13 20:0xZ): no pair stacks more seats than its measured room. Every seat over its pair's room
    moves to another free pair on a key its runner holds - another model on the same key first, then another key of the
    same account, then any other held key - a pair the runner does not seat yet and with the most head-room first. The new
    seat keeps its slot and takes the template's chain (that account's keys only: the runner refuses another account's
    backup). No seat is cut: a seat that finds no free pair with room stays where it is and is reported.
    Returns (plan, {'moved', 'from', 'stuck'})."""
    out = {r: [dict(s) for s in seats] for r, seats in plan.items()}
    room_of = lambda key, model: rooms.get((key, model), rooms.get((key, family(model)), 10 ** 6))
    used = {}
    for seats in out.values():
        for s in seats:
            used[(s.get('key'), s.get('model'))] = used.get((s.get('key'), s.get('model')), 0) + 1
    cand, seen = [], set()
    for t in tpls:
        km = (t.get('key'), t.get('model'))
        if not t.get('key') or not t.get('model') or not t.get('fallback') or km in seen:
            continue
        if ok is not None and not ok(t):
            continue
        seen.add(km)
        cand.append(t)

    def acct(k):
        m = re.search(r'_A(\d+)$', str(k or ''))
        return m.group(1) if m else None

    def pref(k):
        return str(k or '').split('_KEY_')[0]

    order = sorted(((used[km] - room_of(*km), km) for km in used if used[km] > room_of(*km)), reverse=True)
    info = {'moved': 0, 'from': {}, 'stuck': []}
    for _over, km in order:
        for r in out:
            for s in list(out[r]):
                if (s.get('key'), s.get('model')) != km or used.get(km, 0) <= room_of(*km):
                    continue
                have = {(x.get('key'), x.get('model')) for x in out[r]}
                pick, best = None, None
                for t in cand:
                    tkm = (t.get('key'), t.get('model'))
                    head = room_of(*tkm) - used.get(tkm, 0)
                    if (head <= 0 or (t.get('key') == s.get('key') and family(tkm[1]) == family(km[1]))
                            or (held is not None and t.get('key') not in held.get(r, ()))):
                        continue
                    rank = 0 if t.get('key') == s.get('key') else \
                        1 if (pref(t.get('key')) == pref(s.get('key')) or (acct(t.get('key')) and acct(t.get('key')) == acct(s.get('key')))) else 2
                    key = (rank + (10 if tkm in have else 0), -min(head, 10 ** 5), str(t.get('key')), str(t.get('model')))
                    if best is None or key < best:
                        pick, best = t, key
                if pick is None:
                    info['stuck'].append((r, km))
                    continue
                old = km
                s.update({k: v for k, v in pick.items() if k in ('provider', 'key', 'model', 'word', 'harness')})
                a = acct(s.get('key'))
                s['fallback'] = [dict(f) for f in pick.get('fallback') or []
                                 if not (a and acct(f.get('key')) and acct(f.get('key')) != a)]
                used[old] -= 1
                used[(s.get('key'), s.get('model'))] = used.get((s.get('key'), s.get('model')), 0) + 1
                info['moved'] += 1
                info['from'][old] = info['from'].get(old, 0) + 1
    return out, info


def key_templates(router, caps=None, used=None, held=None, ok=None, out=(), holds=None, tables=None):
    """FILL-SEATS (engine 11-13 20:2xZ): every held key with room left after the plan gets its own template from the
    router - the best free-class model on that key by forge_power, its chain the next ones on the same key - so the fill
    can seat a runner whose own keys the plan left empty (runner 10 holds OR_KEY_A2, 11 seats of room and no seat, and sat
    short of 8). Only models the runner could run: a paid one out, the provider's own `provider/free` route out (it is a
    route, not a model), a model the router calls dead on that key out, a model our pool_out or a running 429 hold names
    out, a pair whose own line is a 400 in the last hour out (body_fault_pairs: a request fault is never a hold, and engine
    22:50Z keeps it to the hour). Google is left to the plan, as in free_models: its limits are per model, not per key."""
    caps, used = dict(caps or {}), dict(used or {})
    now = time.time()
    holds = held_now() if holds is None else holds
    bad = body_fault_pairs(tables, now)
    want = set()
    for k in {k for ks in (held or {}).values() for k in ks}:
        if (caps[k] if k in caps else 10 ** 6) - used.get(k, 0) > 0:
            want.add(k)                    # a held key with room left after the plan
    out = set(out or ())
    by_key = {}
    for m in (router or {}).get('models') or []:
        prov = m.get('provider') or ''
        if m.get('class') not in FREE_CLASSES + ('free',) or seat_provider(prov) == 'google':
            continue
        name = full_name(prov, m.get('model'))
        raw = str(m.get('model') or '')
        if not name or name in out or raw in out or (raw.count('/') == 1 and raw.endswith('/free')):
            continue                   # the provider's own `openrouter/free` route is not a model: never a seat
        for key in (m.get('limits') or {}).keys() | set(m.get('keys') or []) | set(m.get('live_keys') or []):
            if key in want and key not in set(m.get('dead_keys') or ()) and not held_out(holds, key, name, now) \
                    and (key, name) not in bad and (key, family(name)) not in bad:
                by_key.setdefault(key, []).append((m, name))
    tpl = []
    for key in sorted(by_key):
        ms = sorted(by_key[key], key=lambda mp: (-float(mp[0].get('forge_power') or 0),
                                                 -float(mp[0].get('stealthmark') or 0), mp[1]))
        head = ms[0][0]
        chain = [{'provider': mp[0].get('provider'), 'key': key, 'model': mp[1]} for mp in ms[1:4]]
        t = {'harness': 'opencode' if seat_provider(head.get('provider') or '') == 'opencode' else 'hermes',
             'provider': head.get('provider'), 'key': key, 'model': ms[0][1], 'word': word(ms[0][1]),
             'slot': 0, 'fallback': chain}
        if chain and (ok is None or ok(t)):
            tpl.append(t)
    return tpl


FREE_CLASSES = ('unlimited', 'stealth', 'preview', 'go-free')


def free_models(router, plan, holds=None, now=None, out=(), tables=None):
    """({(key, seat model)}, [template]) from the census router (tools/census -> router.json, the tool made for this): every
    model it classes unlimited, stealth, preview or go-free, on every key it lists, that no runner's own 429 holds now,
    whose own line is not a 400 in the last hour (body_fault_pairs: the pair answered nothing and a 400 is never a hold) and that
    is not Google (Google's limits are per model: MODEL-SPREAD). A template seats it on that key with a chain of the
    key's other such models, then the plan's chain entries of the same account; one with no chain is left out (it could
    not swap)."""
    holds = held_now() if holds is None else holds
    now = now or time.time()
    bad = body_fault_pairs(tables, now)
    by_key = {}
    for m in (router or {}).get('models') or []:
        if m.get('class') not in FREE_CLASSES or seat_provider(m.get('provider') or '') == 'google':
            continue
        name = full_name(m.get('provider'), m.get('model'))
        if name in out or m.get('model') in out:     # pool_out: measured bad, never seated
            continue
        for key in sorted((m.get('limits') or {}).keys() | set(m.get('keys') or [])):
            if held_out(holds, key, name, now) or (key, name) in bad or (key, family(name)) in bad:
                continue
            by_key.setdefault(key, []).append((seat_provider(m.get('provider') or ''), name, -float(m.get('forge_power') or 0)))
    acct = lambda k: (re.search(r'_A(\d+)$', str(k or '')) or [None, None])[1]
    same = {}
    for seats in (plan or {}).values():
        for x in seats:
            for f in [x] + list(x.get('fallback') or []):
                same.setdefault(acct(f.get('key')), {})[(f.get('key'), f.get('model'))] = {
                    'provider': f.get('provider'), 'key': f.get('key'), 'model': f.get('model')}
    free, tpl = set(), []
    for key, ms in sorted(by_key.items()):
        ms.sort(key=lambda t: t[2])
        for prov, name, _p in ms:
            free.add((key, name))
            chain = [{'provider': p2, 'key': key, 'model': n2} for p2, n2, _q in ms if n2 != name]
            chain += [dict(f) for (k2, n2), f in sorted((same.get(acct(key)) or {}).items(), key=lambda kv: str(kv[0]))
                      if (k2, n2) != (key, name) and acct(key) and all((c['key'], c['model']) != (k2, n2) for c in chain)]
            chain = chain[:5]
            if chain:
                tpl.append({'harness': 'opencode' if prov == 'opencode' else 'hermes', 'provider': prov, 'key': key,
                            'model': name, 'word': word(name), 'slot': 0, 'fallback': chain})
    return free, tpl


def lane_room(lane, caps):
    """True when a lane's seats fit its key's cap (plan: a lane over its key's cap takes the runner's planned seats instead).
    DAY-CAP-RULE (the admin 12-08): a lane on a route no day cap binds keeps its seats whatever its key's day says - a ':free'
    day hold zeroes the key's cap (day_hold_caps), never its stealth lane (tools/day_cap.py)."""
    seats = int(lane.get('seats') or 0)
    if not DC.day_capped(lane.get('provider') or DC.key_provider(lane.get('key')), lane.get('model')):
        return True
    return (caps or {}).get(lane.get('key'), seats) >= seats


def day_hold_caps(caps, holds=None, now=None):
    """`caps` with every key a DAY hold holds set to 0 seats (DAY-HOLD, engine 05:58Z): the plan's seats follow its
    caps (cap_seats), so this is what keeps OR_KEY_A3 out after the doctor moved its seats and the hold left the live
    tables. A DAY hold is DAY_HOLD_S (2 h) ahead or more - the doctor's own line: a 20-minute 429 on one model must not
    zero the whole key, and a key's seats come back at its reset with no line to clear."""
    now = now or time.time()
    for (k, m), until in (held_now() if holds is None else holds).items():
        if m == '*' and until > now + DAY_HOLD_S:
            caps[k] = 0
    return caps


def plan(router, roster, kept=KEPT, held=HELD, sizing=None, probes=None, ramp=6, trials=None):
    global _ZERO, _SILENT, _SEAT_TABLES
    _SILENT = frozenset()
    lanes = (roster or {}).get('lanes') or {}
    main = tuple(r for r in kept if r not in lanes)
    _tabs, _rows, live = {}, [], None
    if held is HELD:                             # the live tables: a seat that RAN, and calls the meter has not sampled yet
        try:
            import fleet_seats as FS
            _tabs = _tables() or {}
            _rows = FS.seat_rows(_tabs, time.time())
        except Exception:                        # noqa: BLE001
            _tabs, _rows = {}, []
        _SEAT_TABLES = _tabs                     # the same run's read serves the 400 filter (never a second hub read)
        health = window_health(_tabs)
        _SILENT = silent_models(_tabs, health)      # SEAT-HOUR: a model seated, live and silent for an hour is not seated again
        live = {k: key_live(k, _tabs, health) for k in {kk for ks in held.values() for kk in ks}}
    was = live_seats(_rows) if held is HELD else {}   # ITEM 1 counts a key whose seats RAN, not one whose plan has not started
    hc = hour_calls()
    for _k, _n in live_calls(_rows).items():
        hc[_k] = max(int(hc.get(_k, 0) or 0), int(_n or 0))
    live_r = {str(r) for r, h in (health.items() if held is HELD else ()) if (h or {}).get('live')}
    q = quotas(sizing, main, held, probes, ramp, (roster or {}).get('key_cap'),
               calls=hc, was=was, live=live,     # ITEM 1: a 0 counts only when a window on the key was live
               live_runners=live_r)              # SEAT-LIVE: a key's seats go to the runners whose window runs
    caps = day_hold_caps(day_caps())            # G2-SEATS + HOUR-SEATS + DAY-HOLD: a held key gets 0 seats
    _ZERO = {}
    dh, dc = day_hold_caps({}), day_caps()
    for _k in {k for r in q for k, n in q[r].items() if n == 0}:
        if _k in dh:
            _ZERO[_k] = 'a day hold holds it to its reset'
        elif dc.get(_k) == 0:
            _ZERO[_k] = 'its day has no calls left (day cap 0)'
        elif int(hc.get(_k, 0) or 0) == 0 and int((was or {}).get(_k, 0) or 0) > 0:
            _ZERO[_k] = 'the hour rule zeroed it: its seats had a live window and made no call in the last hour'
        else:
            _ZERO[_k] = 'fleet_sizing or its key cap gives it 0 seats'
        caps[_k] = 0                            # ITEM 1: the hour rule zeroed it - Google seats too (added below)
    if held is HELD:                           # HOUR-SEATS: every key the meter never saw clean keeps 1 seat
        for _k in {k for ks in held.values() for k in ks}:
            caps.setdefault(_k, hour_seats(None, SEAT_HOUR_FALLBACK))
    out = {r: plan_runner(router, r, {k for k in held.get(r, ()) if k.startswith('OC_KEY') or q[r].get(k, 1) > 0},
                          roster, q[r], probes, caps) for r in main if held.get(r)}
    for r in out:
        out[r] = out[r] + google_seats(r, held, roster, out[r])   # counted apart from MAX_SEATS, like a stealth lane
        out[r] = out[r] + trial_seats(r, {m: t for m, t in (trials or {}).items() if t.get('key') in held.get(r, ())}, out[r])
    out.update({r: lane_seats(lanes[r]) for r in kept if r in lanes
                and not held_out(held_now(), lanes[r]['key'], lanes[r]['model'])
                and lane_room(lanes[r], caps)})
    for r in kept:
        if r in lanes and r not in out:
            # 11-11 (engine 21:3xZ): the lane's own model is under its runners' 429 to the reset (big-pickle/longcat on the
            # OC keys, nemotron on OR_KEY_A4): the runner takes its planned seats on the keys that answer now instead
            seats = plan_runner(router, r, {k for k in held.get(r, ()) if k.startswith('OC_KEY') or q.get(r, {}).get(k, 1) > 0},
                                roster, q.get(r) or {}, probes)
            seats += google_seats(r, held, roster, seats)
            seats += trial_seats(r, {m: t for m, t in (trials or {}).items() if t.get('key') in held.get(r, ())}, seats)
            out[r] = seats
    for seats in out.values():          # the runner refuses an empty fallback list (room_check); a seat with no backup has no such field
        for x in seats:
            if 'fallback' in x and not x['fallback']:
                del x['fallback']
    cap_seats(out, caps, {(t.get('key'), m) for m, t in (trials or {}).items()})   # a trial seat is counted apart
    return out


def probe(router, roster, kept=KEPT, held=HELD, path=PROBES):
    """one short call to each limited key's best models (bug_hunt and strategy), in parallel; written to probes.json"""
    from concurrent.futures import ThreadPoolExecutor
    import fleet_seats as FS
    probes = load_probes(path)
    cands = {k: [] for k in limited_keys(kept, held)}
    for k in cands:
        for kind in (CODE, STRAT):
            for c in ranked(router, kind, {k}, roster):
                if (c[1], c[3], k) not in cands[k]:
                    cands[k].append((c[1], c[3], k))
    done = []
    # rounds of 8 a key, best first, until each key has TOP_PER_KEY that answer (11-03: NVIDIA's best that answers,
    # minimax-m3.1-flash, sat behind a dozen retired models that 404)
    while True:
        jobs = []
        for k, cs in cands.items():
            if sum(1 for g in done if g[2] == k and probes['%s|%s' % (k, g[1])]['ok']) >= TOP_PER_KEY:
                continue
            jobs += [cs.pop(0) for _ in range(min(8, len(cs)))]
        if not jobs:
            break
        with ThreadPoolExecutor(8) as ex:
            for g, res in zip(jobs, ex.map(FS.probe_with_vault, jobs)):
                probes['%s|%s' % (g[2], g[1])] = {'ok': bool(res[0]), 'secs': round(float(res[1] or 0), 1),
                                                  'words': str(res[2])[:120], 'at': time.time()}
        done += jobs
    open(path + '.tmp', 'w', encoding='utf-8').write(json.dumps(probes, indent=1))
    os.replace(path + '.tmp', path)
    return [(g, probes['%s|%s' % (g[2], g[1])]) for g in sorted(done)]


def proven_seats():
    """{(key, model)} that passed a card in a runner's live table now: the runner's word outranks a laptop probe"""
    try:
        import fleet_seats as FS
        return {(a.get('key'), a.get('model')) for t in FS.read_tables().values() for a in (t or {}).get('agents') or []
                if int(a.get('passed') or 0) > 0}
    except Exception:                                       # noqa: BLE001
        return set()


def selftest():
    global _BOOK, _HELD, _SILENT
    global _DAY, _SEAT_TABLES
    _BOOK, _HELD, _DAY = {}, {}, {}              # the synthetic routers below are judged alone (KEYS-ALL, 11-11)
    _SEAT_TABLES = {}                            # FILL-400: the plants give their own tables; no hub read in a selftest
    OFF_LIST.clear()                             # 11-12: main() fills it from the real provider lists; a kill test that
                                                 # ran first in the same process left it set and the plants lost their models
    router = {'models': [
        {'provider': 'opencode-go', 'model': 'beam-free', 'class': 'go-free', 'limits': {}, 'stealthmark': 45},
        {'provider': 'opencode-go', 'model': 'iceman-contributor-free', 'class': 'go-free', 'limits': {}, 'stealthmark': 19.2},
        {'provider': 'opencode-go', 'model': 'deepseek-v4.1-flash', 'class': 'go-quota', 'limits': {}},
        {'provider': 'opencode', 'model': 'glm-5.3-flash-free', 'class': 'free', 'limits': {}, 'stealthmark': 45},
        {'provider': 'vercel', 'model': 'reflection/beam-free', 'class': 'free', 'limits': {'V': {'window_429_days': ['2026-11-02']}}, 'stealthmark': 45},
        {'provider': 'vercel', 'model': 'inclusionai/ling-3.1-flash-1019', 'class': 'free', 'limits': {}, 'stealthmark': 45},
        {'provider': 'openrouter', 'model': 'ink:free', 'class': 'free', 'limits': {'OR1': {'window_429_days': ['2026-11-02']}}, 'stealthmark': 45},
        {'provider': 'orca', 'model': 'tencent/hy4-preview-free', 'class': 'preview', 'limits': {}},
        {'provider': 'nvidia', 'model': 'x', 'class': 'free', 'limits': {}, 'stealthmark': 45}],
        'routes': {CODE: [{'provider': 'opencode-go', 'model': 'beam-free', 'keys': ['OC1'], 'score': 52},
                          {'provider': 'vercel', 'model': 'reflection/beam-free', 'keys': ['V'], 'score': 51},
                          {'provider': 'opencode', 'model': 'glm-5.3-flash-free', 'keys': ['OC1'], 'score': 47},
                          {'provider': 'openrouter', 'model': 'ink:free', 'keys': ['OR1'], 'score': 46},
                          {'provider': 'opencode-go', 'model': 'iceman-contributor-free', 'keys': ['OC1'], 'score': 45},
                          {'provider': 'vercel', 'model': 'inclusionai/ling-3.1-flash-1019', 'keys': ['V'], 'score': 44},
                          {'provider': 'orca', 'model': 'tencent/hy4-preview-free', 'keys': ['ORCA1'], 'score': 43},
                          {'provider': 'nvidia', 'model': 'x', 'keys': ['NVIDIA_KEY_A1'], 'score': 60}],
                   STRAT: [{'provider': 'opencode', 'model': 'deepseek-v4.1-flash-free', 'keys': ['OC1'], 'score': 52},
                           {'provider': 'opencode-go', 'model': 'beam-free', 'keys': ['OC1'], 'score': 48}]}}
    roster = {'pool_out': [], 'paid_accounts': []}
    ok = 0
    now = time.time()
    assert probe_bad({'K|m': {'ok': False, 'words': 'failed: HTTP 404', 'at': now}}, 'K', 'm')                      # gone
    assert not probe_bad({'K|m': {'ok': False, 'words': 'failed: HTTP 403', 'at': now}}, 'K', 'm')                  # inconclusive
    assert not probe_bad({'K|m': {'ok': False, 'words': 'failed: HTTP 404', 'at': now}, '__proven__': {('K', 'm')}}, 'K', 'm')   # a runner passed it
    ok += 1
    probes = {'NVIDIA_KEY_A1|x': {'ok': True, 'at': now}, 'NVIDIA_KEY_A1|slow': {'ok': False, 'words': 'failed: TimeoutError', 'at': now},
              'OR1|ink:free': {'ok': False, 'words': 'failed: HTTP 429', 'at': now}}
    router['models'].append({'provider': 'nvidia', 'model': 'slow', 'class': 'free', 'limits': {}, 'stealthmark': 45})
    router['routes'][CODE].append({'provider': 'nvidia', 'model': 'slow', 'keys': ['NVIDIA_KEY_A1'], 'score': 61})
    q1 = {'V': 1, 'OR1': 1, 'ORCA1': 1, 'NVIDIA_KEY_A1': 2}
    s = plan_runner(router, '0', {'OC1', 'V', 'OR1', 'ORCA1', 'NVIDIA_KEY_A1'}, roster, q1, probes)
    models = [x['model'] for x in s]
    assert models.count('opencode-go/beam-free') == BASE - 1 and 'opencode-go/iceman-contributor-free' not in models, models; ok += 1      # the strongest takes every unlimited seat
    assert models.count('opencode-go/deepseek-v4.1-flash') == 1, models; ok += 1                                                     # one builder, by our strategy record
    assert models.count('reflection/beam-free') == 1 and models.count('ink:free') == 1, models; ok += 1                              # the quota's one seat each; a 429 probe is no fault
    assert models.count('x') == 2 and 'slow' not in models and not any('hy4' in m for m in models), models; ok += 1                  # NVIDIA: probed alive in, timed out out; preview out
    assert any(c[3] == 'inclusionai/ling-3.1-flash-1019' for c in ranked(router, CODE, {'V'}, roster)), 'ling'; ok += 1             # Vercel lists it Free: a candidate
    s2 = plan_runner(router, '0', {'OC1', 'V', 'OR1'}, roster, {'V': 2})
    m2 = [x['model'] for x in s2]
    assert m2.count('reflection/beam-free') == 1 and m2.count('inclusionai/ling-3.1-flash-1019') == 1, m2; ok += 1                 # two seats on a key spread over its best models
    held = {'0': {'OC_KEY_T', 'V', 'NVIDIA_KEY_A1'}, '3': {'OC_KEY_T', 'V', 'NVIDIA_KEY_A1'}, '4': {'OR4'}}
    q = quotas({'keys': [{'key': 'V', 'agents': 3}, {'key': 'NVIDIA_KEY_A1', 'agents': 0}, {'key': 'OR4', 'agents': 1}]}, ('0', '3', '4'), held, probes, 6)
    assert q == {'0': {'V': 2, 'NVIDIA_KEY_A1': 3}, '3': {'V': 1, 'NVIDIA_KEY_A1': 3}, '4': {'OR4': 1}}, q; ok += 1                # measured agents spread; NVIDIA ramps once a probe answered
    go = [x for x in s if x['model'] == 'opencode-go/beam-free'][0]
    assert go['harness'] == 'opencode' and all(f['provider'] == 'opencode' for f in go['fallback']) and \
        not any(f['model'] == 'opencode-go/deepseek-v4.1-flash' for x in s for f in x['fallback']); ok += 1                         # OpenCode backs OpenCode; a paid model is never a backup
    vc = [x for x in s if x['model'] == 'reflection/beam-free'][0]
    assert vc['harness'] == 'hermes' and not any(f['model'].startswith('opencode/') for f in vc['fallback']) and \
        any(f['model'] == 'opencode-go/beam-free' for f in vc['fallback']); ok += 1                                                   # a Hermes seat backs onto the unlimited Go models
    s4 = plan_runner(router, '4', {'OR1'}, roster, {'OR1': 1})
    assert [x['model'] for x in s4] == ['ink:free'] and all(re.match(r'^[a-z]+$', x['word']) for x in s + s4); ok += 1                  # no OpenCode key: its key's models; letters-only words
    import calendar
    t = calendar.timegm((2026, 11, 3, 2, 0, 0))
    over = {'keys': {'OC1': {'usage': {'usage': {'monthly': {'percent': 41, 'resetsAt': '2026-11-23T15:20:58.000Z'}}}}}}
    under = {'keys': {'OC1': {'usage': {'usage': {'monthly': {'percent': 35, 'resetsAt': '2026-11-23T15:20:58.000Z'}}}}}}
    assert not inside_pace(over, 'OC1', t) and inside_pace(under, 'OC1', t) and inside_pace({}, 'OC1', t); ok += 1
    full = {'OC1': {'usage': {'usage': {'monthly': {'percent': 100, 'resetsAt': '2099-01-01T00:00:00.000Z'}}}}}
    s5 = plan_runner(dict(router, keys=full), '0', {'OC1'}, roster, {})
    assert 'opencode-go/deepseek-v4.1-flash' not in [x['model'] for x in s5] and len(s5) == BASE - 1, s5; ok += 1   # over pace: no builder, its seat is not given to beam
    tie = dict(router, routes=dict(router['routes'], **{CODE: [dict(e, score=52) if e['model'] == 'iceman-contributor-free' else e
                                                              for e in router['routes'][CODE]]}))
    st = [x['model'] for x in plan_runner(tie, '0', {'OC1'}, roster, {})]
    assert 'opencode-go/iceman-contributor-free' not in st and not any('iceman' in f['model'] for x in plan_runner(tie, '0', {'OC1'}, roster, {})
                                                                    for f in x['fallback']), st; ok += 1      # 11-03: a weak model tied on score stays out
    ranks = {'routes': {CODE: [{'provider': 'p', 'model': 'a', 'by': 'own record, 30 cards (rank 2 of 10 measured)'},
                               {'provider': 'p', 'model': 'b', 'by': 'own record, 30 cards (rank 7 of 10 measured)'}]},
             'models': [{'provider': 'p', 'model': 'a', 'class': 'free'}, {'provider': 'p', 'model': 'b', 'class': 'free'},
                        {'provider': 'q', 'model': 'x/a:free', 'class': 'free'}, {'provider': 'p', 'model': 'c', 'class': 'free', 'stealthmark': 44},
                        {'provider': 'q', 'model': 'openrouter/free', 'class': 'free', 'stealthmark': 50}]}
    assert set(weak_models(ranks)) == {('p', 'b'), ('q', 'openrouter/free')}, weak_models(ranks); ok += 1      # top half or mark 40+ is strong; a family shares its rank
    rt = {'weak': {'opencode-go/beam-free': 'passed 1 of 20'}, 'cards_by_model': {'opencode-go/beam-free': 20, 'opencode-go/iceman-contributor-free': 30}}
    wm = weak_models(router, rt)
    assert wm[('opencode-go', 'beam-free')].startswith('measured') and ('opencode-go', 'iceman-contributor-free') not in wm, wm; ok += 1   # our cards outrank paper
    paper = dict(router, models=router['models'] + [{'provider': 'openrouter', 'model': 'paperweak:free', 'class': 'free', 'limits': {}, 'stealthmark': 20}, {'provider': 'openrouter', 'model': 'noevidence:free', 'class': 'free', 'limits': {}}],
                 routes=dict(router['routes'], **{CODE: router['routes'][CODE] + [{'provider': 'openrouter', 'model': 'paperweak:free', 'keys': ['OR9'], 'score': 30}, {'provider': 'openrouter', 'model': 'noevidence:free', 'keys': ['OR9'], 'score': 31}]}))
    s9 = plan_runner(paper, '4', {'OR9'}, roster, {'OR9': 1})
    assert [x['model'] for x in s9] == ['paperweak:free'] and not ranked(paper, CODE, {'OR9'}, roster), s9; ok += 1   # a limited key spends its calls on a paper-weak model (never one with no evidence); never a backup
    fw = weak_models(ranks, {'weak': {'zz/a-free': 'passed 1 of 9'}, 'cards_by_model': {full_name('p', 'a'): 6}})
    assert fw[('q', 'x/a:free')].startswith('measured') and ('p', 'a') not in fw, fw; ok += 1   # a measured weak counts for the family, not over a name's own pass
    fk = fallback_keys({'0': {'OC_KEY_A1', 'VERCEL_AI_GATEWAY_KEY'}, '1': {'OC_KEY_A2', 'ORCA_KEY_A2'}, '4': {'OR_KEY_A4'}})
    assert fk == {'opencode': ['OC_KEY_A1', 'OC_KEY_A2'], 'vercel': ['VERCEL_AI_GATEWAY_KEY'], 'orca': ['ORCA_KEY_A2'],
                  'openrouter': ['OR_KEY_A4']}, fk; ok += 1                       # every key the fleet holds, by provider
    lists = {'opencode-go': {'beam-free', 'iceman-contributor-free'}, 'vercel': {'reflection/beam-free'}, 'openrouter': set()}
    import health as H
    by_url = {H.LISTS[p]: v for p, v in lists.items()}
    off = read_off_list(router, fetch=lambda url: by_url[url])                  # a list not in by_url fails to read (KeyError)
    assert ('vercel', 'inclusionai/ling-3.1-flash-1019') in off and ('vercel', 'reflection/beam-free') not in off and \
        not any(p == 'openrouter' for p, _m in off) and not any(p == 'nvidia' for p, _m in off), off; ok += 1   # an empty list removes nothing
    OFF_LIST.add(('vercel', 'reflection/beam-free'))
    try:
        assert not any(c[3] == 'reflection/beam-free' for c in ranked(router, CODE, {'V', 'OC1'}, roster, limited_ok=True)) and \
            not any(f['model'] == 'reflection/beam-free' for x in plan_runner(router, '0', {'OC1', 'V'}, roster, {'V': 1}) for f in x['fallback']); ok += 1
    finally:
        OFF_LIST.clear()                                                        # a model off its list is neither a seat nor a backup
    old_scores = dict(SCORES)
    SCORES.clear()
    SCORES.update({('openrouter', 'noevidence:free'): (6, 6)})
    try:
        s10 = plan_runner(paper, '4', {'OR9'}, roster, {'OR9': 2})
        assert 'noevidence:free' in [x['model'] for x in s10] and not ranked(paper, CODE, {'OR9'}, roster), s10; ok += 1   # a code-checked score lets a limited key try it; never an unlimited seat
        SCORES[('openrouter', 'noevidence:free')] = (6, 4)
        assert 'noevidence:free' not in [x['model'] for x in plan_runner(paper, '4', {'OR9'}, roster, {'OR9': 2})]; ok += 1   # 4 of 6 is no evidence
    finally:
        SCORES.clear()
        SCORES.update(old_scores)
    lane = {'key': 'OR_KEY_A4', 'provider': 'openrouter', 'model': 'stealth/crouton-alpha', 'seats': 20,
            'backups': [{'provider': 'openrouter', 'key': 'OR_KEY_A1'}, {'provider': 'nous', 'key': 'NOUS_KEY_A1'}]}
    ls = lane_seats(lane)
    assert len(ls) == LANE_MAX and ls[0]['harness'] == 'hermes' and ls[0]['fallback'] == [
        {'provider': 'openrouter', 'key': 'OR_KEY_A1', 'model': 'stealth/crouton-alpha'},
        {'provider': 'nous', 'key': 'NOUS_KEY_A1', 'model': 'stealth/crouton-alpha'}] and ls[-1]['slot'] == LANE_MAX, ls[0]; ok += 1
    pl = plan(router, dict(roster, lanes={'4': dict(lane, seats=10)}), kept=('0', '4'), held={'0': {'OC1'}, '4': {'OR_KEY_A4'}})
    assert len(pl['4']) == 10 and all(x['model'] == 'stealth/crouton-alpha' for x in pl['4']) and not any(x['model'] == 'stealth/crouton-alpha' for x in pl['0']), pl
    import room_check as RC
    assert not any(RC.slot_problems(x) for x in pl['4']), [RC.slot_problems(x) for x in pl['4']][:1]
    bare = lane_seats(dict(lane, backups=[], seats=2))
    assert len(bare) == 2 and 'fallback' not in bare[0] and not RC.slot_problems(bare[0]), bare; ok += 1   # a lane runner gets its lane only, in seats the runner takes
    # 11-04: a runner holding a Gemini key gets one seat on gemini-3.6-flash, the lite one behind it on the same key, then
    # the runner's Hermes chain; a runner without one gets none; pool_out drops a model from the order. Fails on the code
    # before this change (no google_seats: no seat names a GEMINI key)
    hs = [{'harness': 'hermes', 'fallback': [{'provider': 'nous', 'key': 'NOUS_KEY_A1', 'model': 'x'}]}]
    g = google_seats('0', {'0': {'GEMINI_KEY_A1', 'OC_KEY_A1'}, '1': {'OC_KEY_A2'}}, {}, hs)
    # MODEL-SPREAD (11-12): each Gemini model has its own free-tier budget, so one seat a model - 3.6 first, then the
    # lite, then 3.8; cap_seats trims the key to its own per-model cap
    assert len(g) == 3 and g[0]['key'] == 'GEMINI_KEY_A1' and g[0]['slot'] == 2 and [c['model'] for c in g] == ['gemini-3.6-flash', 'gemini-3.5-flash-lite', 'gemini-3.8-flash'], g; ok += 1
    assert [c['model'] for c in g[0]['fallback']] == ['gemini-3.5-flash-lite', 'gemini-3.8-flash', 'x'] and g[0]['fallback'][0]['key'] == 'GEMINI_KEY_A1', g; ok += 1
    assert google_seats('1', {'1': {'OC_KEY_A2'}}, {}, hs) == [] and google_seats('0', {'0': {'GEMINI_KEY_A1'}}, {'pool_out': ['gemini-3.6-flash']}, hs)[0]['model'] == 'gemini-3.5-flash-lite'; ok += 1
    assert fallback_keys({'0': {'GEMINI_KEY_A1'}}) == {'google': ['GEMINI_KEY_A1']}; ok += 1
    # 11-04 20:4xZ: trimming to 15 for the Gemini seats dropped the Vercel seat; they count apart now, a lane too
    assert main_seats({'0': [{'provider': 'vercel'}] * 13 + [{'provider': 'google'}] * 3, '4': [{'provider': 'nous'}] * 10}, {'4': {}}) == 13; ok += 1
    # 11-05 model trials: a trial seat on the runner holding its key, no fallback, the eight fields only, counted apart from
    # MAX_SEATS; a preview model is out until its trial passed. Fails on the code before (no trials: no seat, preview always out)
    tr = {'stepfun-ai/step-5-preview': {'key': 'NVIDIA_KEY_A1', 'runner': '0', 'provider': 'nvidia'},
          'opencode/pulse-alpha-free': {'key': 'OC_KEY_A2', 'runner': '1', 'provider': 'opencode'}}
    ts = trial_seats('0', tr, [{}] * 3)
    assert ts == [{'harness': 'hermes', 'provider': 'nvidia', 'key': 'NVIDIA_KEY_A1', 'model': 'stepfun-ai/step-5-preview',
                   'word': 'stepprev', 'slot': 4}], ts; ok += 1
    assert trial_seats('1', tr, [])[0]['harness'] == 'opencode' and trial_seats('2', tr, []) == []; ok += 1
    assert main_seats({'0': [{'provider': 'vercel'}] * 13 + ts}, {}, tr) == 13; ok += 1
    assert not any(c[3] == 'tencent/hy4-preview-free' for c in ranked(router, CODE, {'ORCA1'}, roster)) \
        and any(c[3] == 'tencent/hy4-preview-free' for c in ranked(router, CODE, {'ORCA1'}, dict(roster, trials_passed=['tencent/hy4-preview-free']))); ok += 1
    pl = plan(router, roster, kept=('0',), held={'0': {'OC1', 'V', 'NVIDIA_KEY_A1'}}, sizing={'keys': []}, trials=tr)
    assert [s['model'] for s in pl['0']].count('stepfun-ai/step-5-preview') == 1 and 'opencode/pulse-alpha-free' not in [s['model'] for s in pl['0']], pl; ok += 1
    # 11-06 (the admin: a stealth model is unlimited on some providers; a key at its daily limit is not the end): the per-key
    # unlimited table, from the router. Fails on the code before (no unlimited_table)
    lim = lambda src, days=None: dict({'source': src}, **({'window_429_days': days} if days else {}))
    ut_router = {'models': [
        {'provider': 'opencode-go', 'model': 'crouton-alpha-free', 'class': 'go-free', 'forge_power': 48, 'limits': {
            'OC1': lim('documented: OpenCode Go free model, unlimited'), 'OC2': lim('documented: OpenCode Go free model, unlimited')}},
        {'provider': 'opencode-go', 'model': 'beam-free', 'class': 'go-free', 'forge_power': 31, 'limits': {
            'OC1': lim('documented: OpenCode Go free model, unlimited; our windows met its 429', ['2026-11-05'])}},
        {'provider': 'opencode-go', 'model': 'iceman-contributor-free', 'class': 'go-free', 'forge_power': 19, 'limits': {
            'OC1': lim('documented: OpenCode Go free model, unlimited')}},
        {'provider': 'opencode', 'model': 'crouton-alpha-free', 'class': 'preview', 'forge_power': 48, 'limits': {
            'OC1': lim('documented: one daily limit per key per free model')}},
        {'provider': 'opencode', 'model': 'pulse-alpha-free', 'class': 'preview', 'forge_power': 0, 'limits': {
            'OC1': lim('documented: one daily limit per key per free model'),
            'OC2': lim('documented: one daily limit per key per free model; our windows met its 429', ['2026-11-06'])}},
        {'provider': 'opencode', 'model': 'mimo-v2.6-flash-free', 'class': 'free', 'forge_power': 49, 'limits': {
            'OC1': lim('documented: one daily limit per key per free model')}},
        {'provider': 'openrouter', 'model': 'stealth/crouton-alpha', 'class': 'stealth', 'forge_power': 48, 'limits': {
            'OR1': lim('none seen yet (learned at its first 429)')}},
        {'provider': 'google', 'model': 'gemini-3.6-flash', 'class': 'free', 'limits': {'G1': lim('none seen yet (learned at its first 429)')}}]}
    ut = unlimited_table(ut_router, {'pool_out': ['opencode-go/iceman-contributor-free'],
                                     'all_kinds': ['opencode/pulse-alpha-free', 'opencode/crouton-alpha-free', 'gemini-3.6-flash']})
    assert ut == {'OC1': [{'provider': 'opencode', 'model': 'opencode-go/crouton-alpha-free'},
                          {'provider': 'opencode', 'model': 'opencode/crouton-alpha-free'},
                          {'provider': 'opencode', 'model': 'opencode/pulse-alpha-free'}],
                  'OC2': [{'provider': 'opencode', 'model': 'opencode-go/crouton-alpha-free'}],
                  'OR1': [{'provider': 'openrouter', 'model': 'stealth/crouton-alpha'}]}, ut; ok += 1
    ut2 = unlimited_table(ut_router, {'pool_out': [], 'trials': {'opencode/pulse-alpha-free': {}}, 'all_kinds': ['opencode/pulse-alpha-free']})
    assert 'opencode/pulse-alpha-free' not in [x['model'] for v in ut2.values() for x in v], ut2; ok += 1      # skeptic 11-06: a trial model is no fallback
    # STEALTH-SEAT (11-12): a PASSED stealth model is in every key its provider reaches, even with no limits entry; a key
    # where it saw a 429 keeps it out, and before the trial passes it is not in any chain.
    _st = {'models': [{'provider': 'vercel', 'model': 'stealth/glyph-cluster', 'class': 'stealth', 'forge_power': 50,
                       'keys': ['V1', 'V2'], 'limits': {'V2': lim('429 seen', ['2026-11-10'])}}]}
    # DAY-CAP-RULE (the admin 12-08): a stealth route has no day, so a (pre-rule) window day mark never keeps it out of a
    # key's chain - its 429 is the live cooling path's short rest; a route a day cap binds (OpenCode Go's '-free' models
    # share the key's free day, measured 11-03) still stays out of the key where its day ran out
    _ut3 = unlimited_table(_st, {'trials_passed': ['stealth/glyph-cluster']})
    assert _ut3.get('V1') == _ut3.get('V2') == [{'provider': 'vercel', 'model': 'stealth/glyph-cluster'}], _ut3
    _go = {'models': [{'provider': 'opencode-go', 'model': 'tide-free', 'class': 'go-free', 'forge_power': 50,
                       'keys': ['OC1', 'OC2'], 'limits': {'OC2': lim('429 seen', ['2026-11-10'])}}]}
    _ut4 = unlimited_table(_go, {'trials_passed': ['opencode-go/tide-free']})
    assert _ut4.get('OC1') == [{'provider': 'opencode', 'model': 'opencode-go/tide-free'}] and 'OC2' not in _ut4, _ut4
    # before the trial passes, the stealth route is only in the chains of the keys its router limits name (the 11-06 rule):
    # V2, whose old day mark no longer keeps it out; V1 (no limits entry) joins only once the trial passed
    assert unlimited_table(_st, {}) == {'V2': [{'provider': 'vercel', 'model': 'stealth/glyph-cluster'}]}, unlimited_table(_st, {})
    assert unlimited_table(_go, {}) == {}, unlimited_table(_go, {})
    ok += 1
    # documented-unlimited first; a 429 seen on that key, a model out of the pool and an all_kinds model that is not stealth or
    # preview (Gemini: a good rate is no proof of no limit) are not in it
    # 11-11 KEYS-ALL: a key no route lists is seated from the fleet's own measured calls (Nous longcat, Vercel beam-free),
    # a stale call is not a seat, a model capped today is not a seat, and ranked() sees the book candidate.
    t_now = time.time()                                   # real now: ranked() reads the wall clock, a fixed stamp goes stale
    book = {('nous', 'NOUS2', 'meituan/longcat-2.5:free'): (8272, t_now - 600, None),
            ('nous', 'NOUS2', 'stale:free'): (900, t_now - 30 * 3600, None),
            ('vercel', 'V', 'reflection/beam-free'): (62507, t_now - 60, None)}
    got = book_candidates(book, {'NOUS2', 'V'}, {}, None, t_now)
    assert sorted((c[1], c[3]) for c in got) == [('nous', 'meituan/longcat-2.5:free'), ('vercel', 'reflection/beam-free')], got; ok += 1
    assert capped_today('20:00Z', calendar.timegm((2026, 11, 12, 21, 0, 0))) \
        and not capped_today('22:00Z', calendar.timegm((2026, 11, 12, 21, 0, 0))) \
        and not capped_today('', calendar.timegm((2026, 11, 12, 21, 0, 0))); ok += 1      # today's cap is spent, a later one is yesterday's
    _BOOK = book
    rk = ranked({'models': [], 'routes': {CODE: []}}, CODE, {'NOUS2'}, {}, limited_ok=True)
    assert [c[3] for c in rk] == ['meituan/longcat-2.5:free'], rk; ok += 1
    _BOOK = {}
    # 11-11 (engine 21:3xZ): a model a runner's own 429 holds takes no seat on that key before its time, though the same
    # model still answers on another key; the seat goes to the key that answers now, never to the held one.
    t_h = time.time()                          # real now: ranked() reads the wall clock, a fixed stamp goes stale in a day
    _HELD = {('OC_KEY_T', 'opencode-go/longcat-2.5-free'): t_h + 3600,
             ('OC_KEY_T', family('opencode-go/longcat-2.5-free')): t_h + 3600}
    rk = ranked({'models': [{'provider': 'opencode-go', 'model': 'longcat-2.5-free', 'class': 'go-free', 'limits': {}, 'stealthmark': 45}],
                 'routes': {CODE: [{'provider': 'opencode-go', 'model': 'longcat-2.5-free',
                                    'keys': ['OC_KEY_T', 'OC_KEY_OTHER'], 'score': 50}]}},
                CODE, {'OC_KEY_T', 'OC_KEY_OTHER'}, {}, limited_ok=False)
    assert [c[2] for c in rk] == ['OC_KEY_OTHER'], rk; ok += 1
    _HELD = {}
    # 11-11 (engine): a probe 429 with a Retry-After still running takes no seat on that key; an expired one does not
    t_n = time.time()
    assert probe_busy({'K|m': {'ok': False, 'words': 'failed: HTTP 429 retry-after 7297: capacity', 'at': t_n}}, 'K', 'm', t_n) \
        and not probe_busy({'K|m': {'ok': False, 'words': 'failed: HTTP 429 retry-after 6: capacity', 'at': t_n - 60}}, 'K', 'm', t_n) \
        and not probe_busy({'K|m': {'ok': True, 'at': t_n}}, 'K', 'm', t_n); ok += 1
    # DEAD-MARKS (11-12): a probe that TIMED OUT is a retry, not death, when our runners have answered the model on that
    # key: NVIDIA's deepseek-v4.1-flash (841 calls) was marked dead by a 30 s probe timeout and its key emptied. A timeout
    # on a model with no record still blocks; a 404 stays death whatever the record says.
    _to = {'K|m': {'ok': False, 'words': 'failed: TimeoutError', 'at': t_n, 'secs': 30.2}}
    assert not probe_bad(_to, 'K', 'm', t_n, book={('nvidia', 'K', 'm'): (3, t_n - 3600, None)}), \
        'a 30 s timeout on a model with 3 prior good calls is not death'
    assert probe_bad(_to, 'K', 'm', t_n, book={('nvidia', 'K', 'm'): (2, t_n - 3600, None)}), '2 prior calls: still blocked'
    assert probe_bad({'K|m': {'ok': False, 'words': 'failed: HTTP 404', 'at': t_n}}, 'K', 'm', t_n,
                     book={('nvidia', 'K', 'm'): (841, t_n - 3600, None)}), 'a 404 is gone, calls or not'
    ok += 1
    # DEAD-MARKS (11-12): a saved hold older than its cause is dropped - the model answered after it began, or a seat's
    # short HH:MMZ hold was read as tomorrow's same time. A hold nothing contradicts stays.
    _n2 = calendar.timegm((2026, 11, 12, 11, 30, 0))
    _tabs2 = {'0': {'agents': [{'key': 'NOUS_KEY_A1', 'model': 'meituan/longcat-2.5:free', 'cooling_until': '05:27Z'}]}}
    assert saved_hold_stale('NOUS_KEY_A1|meituan/longcat-2.5:free', calendar.timegm((2026, 11, 13, 5, 27, 0)),
                            book={}, tables=_tabs2, now=_n2), 'a short seat hold rolled to tomorrow is stale'
    assert saved_hold_stale('NVIDIA_KEY_A1|google/diffusiongemma-26b-a4b-it', calendar.timegm((2026, 11, 13, 4, 36, 0)),
                            book={('nvidia', 'NVIDIA_KEY_A1', 'google/diffusiongemma-26b-a4b-it'):
                                  (5956, _n2 - 6 * 3600, None)}, tables={}, now=_n2), \
        'a model that answered after its hold began is not held'
    assert not saved_hold_stale('OC_KEY_A1|beam', calendar.timegm((2026, 11, 13, 0, 0, 0)), book={}, tables={}, now=_n2), \
        'a saved day cap to 00:00Z is a real day'
    assert not saved_hold_stale('NVIDIA_KEY_A3|deepseek-v4.1-flash', calendar.timegm((2026, 11, 13, 6, 41, 0)),
                                book={('nvidia', 'NVIDIA_KEY_A3', 'deepseek-ai/deepseek-v4.1-flash'):
                                      (440, _n2 - 5 * 3600, None)}, tables={}, now=_n2), 'no call after it: the hold stays'
    ok += 1
    # DEAD-MARKS (11-12, engine): a malformed REQUEST BODY is never a model's day. A duplicate-field reasoning_content
    # 400 or the harness's own text is not saved as a hold, so once the harness is fixed the mark clears by itself.
    assert body_fault_hold("custom rejected this request as malformed, so the model didn't answer. Start a clean session") \
        and body_fault_hold('Provider said: HTTP 400: Failed to deserialize the JSON body into the target type: '
                            'duplicate field `reasoning_content` at line 1 column 21288') \
        and not body_fault_hold('failed: HTTP 429: Rate limit exceeded: free-models-per-day'); ok += 1
    assert not saved_hold_stale('K|M', int(_n2 + 50), book={}, tables={}, now=_n2), \
        'DEAD-MARKS: a saved hold the book never measured is kept (no call is no evidence it ended)'; ok += 1
    # HOLD-LIVE (engine 11-13 21:3xZ): a saved hold is stale when a LIVE seat on the pair called after the hold began.
    # Vercel reflection/beam-free was kept out to 00:00Z by a 20:52Z saved hold while 5 seats on it made 985 calls in
    # 10 minutes; the book's last call was 19:24Z, so the book alone said nothing. A seat on another model is no proof.
    _nk = 'VERCEL_AI_GATEWAY_KEY'
    _live = {_nk: {'agents': [{'key': _nk, 'model': 'reflection/beam-free', 'calls_45': [int(_n2 - 60), int(_n2 - 30)]},
                              {'key': _nk, 'model': 'parallel/parallel-decisions-fast', 'calls_45': [int(_n2 - 20)]},
                              {'key': 'OR_KEY_A1', 'model': 'reflection/beam-free', 'calls_45': [int(_n2 - 10)]}]},
             'OR_KEY_A1': {'agents': [{'key': 'OR_KEY_A1', 'model': 'reflection/beam-free',
                                       'calls_45': [int(_n2 - 10)]}]}}
    assert live_calls_after(_live, _nk, 'reflection/beam-free', _n2 - 120) == int(_n2 - 30), \
        'HOLD-LIVE: the seat on the same key and model called after the hold began'
    assert live_calls_after(_live, _nk, 'beam-free', _n2 - 120) == int(_n2 - 30), \
        'HOLD-LIVE: a family name is the same pair (beam-free and reflection/beam-free)'
    assert live_calls_after(_live, _nk, 'reflection/beam-free', _n2 - 5) == 0, 'a call before the hold is no evidence'
    assert live_calls_after(_live, _nk, 'reflection/beam-free', 0) == 0, 'no start time: no live evidence'
    assert live_calls_after({'0': {'agents': [{'key': _nk, 'model': 'reflection/beam-free', 'calls_45': '[]'}]}},
                            _nk, 'reflection/beam-free', _n2 - 120) == 0, 'a string list of no calls is no evidence'
    assert saved_hold_stale(_nk + '|reflection/beam-free', int(_n2 + 3 * 3600), at=int(_n2 - 120), book={},
                            tables=_live, now=_n2), 'HOLD-LIVE: the saved day hold goes when the pair is answering'
    assert saved_hold_stale(_nk + '|beam', int(_n2 + 3 * 3600), at=int(_n2 - 700), book={},
                            tables=_live, now=_n2), \
        'HOLD-LIVE: a hold with NO why has no provenance, so a call 11 minutes after it began already contradicts it'
    assert not saved_hold_stale(_nk + '|reflection/beam-free', int(_n2 + 3 * 3600), at=int(_n2 - 120), book={},
                                why='HTTP 429: Rate limit exceeded', tables=_live, now=_n2), \
        'DEAD-MARKS: a hold WITH words keeps its 10-minute grace (the call that made it is not proof it ended)'
    assert not saved_hold_stale(_nk + '|reflection/beam-free', int(_n2 + 3 * 3600), at=int(_n2 - 120), book={},
                                tables={'0': {'agents': [{'key': _nk, 'model': 'another/model',
                                                          'calls_45': [int(_n2 - 30)]}]}}, now=_n2), \
        'HOLD-LIVE: a swapped seat on another model is no evidence for this pair'
    ok += 1
    # NEVER-CUT (the admin's rule, engine 11-13 21:30Z): a plan never takes a seat away. No key has room before 00:00Z, so
    # the plan itself comes back empty for a runner; its own seats stay, each waiting on its own key for the reset.
    _cur = {'9': [{'slot': 1, 'key': 'OR_KEY_A3', 'model': 'a/one:free'},
                  {'slot': 2, 'key': 'OR_KEY_A3', 'model': 'b/two:free'}],
            '10': [{'slot': 1, 'key': 'ORCA_KEY_A2', 'model': 'c/three-free'}]}
    _nc, _n = never_cut({9: [], 10: []}, _cur)
    assert _n == 3 and len(_nc[9]) == 2 and len(_nc[10]) == 1, (_n, _nc)
    assert [s['slot'] for s in _nc[9]] == [1, 2] and _nc[10][0]['slot'] == 1, _nc
    assert _nc[9][0] is not _cur['9'][0], 'the kept seat is a copy, never the caller\'s row'
    _nc2, _n2k = never_cut({9: [{'slot': 1, 'key': 'X', 'model': 'x/one:free'}]},
                           {'9': [{'slot': 1, 'key': 'X', 'model': 'x/one:free'},
                                  {'slot': 2, 'key': 'Y', 'model': 'y/two:free'}]})
    assert _n2k == 1 and len(_nc2[9]) == 2 and _nc2[9][1]['key'] == 'Y', (_n2k, _nc2)
    _nc3, _n3k = never_cut({9: [{'slot': 1, 'key': 'X', 'model': 'x/one:free'}]},
                           {'9': [{'slot': 1, 'key': 'X', 'model': 'x/one:free'},
                                  {'slot': 2, 'key': 'Z', 'model': 'z/three:free'}]}, ok=lambda s: s.get('key') != 'Z')
    assert _n3k == 0 and len(_nc3[9]) == 1, (_n3k, _nc3)      # a seat the runner would refuse is never kept
    _nc4, _n4k = never_cut({9: [{'slot': 1, 'key': 'A', 'model': 'a/one:free'}]},
                           {'9': [], '10': [{'slot': 1, 'key': 'B', 'model': 'b/two:free'}]})
    assert _n4k == 0 and list(_nc4) == [9], (_n4k, _nc4)      # never invents a runner the plan does not have
    _cp = [{'slot': i, 'key': 'G', 'model': 'g/one'} for i in (1, 2, 3, 4)] + [{'slot': 5, 'key': 'O', 'model': 'o/two'}]
    _nc5, _n5k = never_cut({7: [{'slot': 1, 'key': 'G', 'model': 'g/one'}, {'slot': 2, 'key': 'O', 'model': 'o/two'}]},
                           {'7': _cp})
    assert _n5k == 3 and len(_nc5[7]) == 5 and sum(s['key'] == 'G' for s in _nc5[7]) == 4, (_n5k, _nc5)  # NC-DUPS copies
    ok += 1
    # CUT-CHECK (engine 11-13 23:4xZ; the admin's rule that seats are never cut): 8d70c971 cut runners 1, 7 and 9 from 92
    # to 81 seats with NEVER-CUT in place. The plant is that cut in miniature: a runner of 8 seats (5 copies of one
    # key+model pair, 3 of another) planned from 3, and it must be refused, named per runner, with what it lost.
    _cut_now = {'7': [{'slot': i, 'key': 'G_KEY_A2', 'model': 'g/one:free'} for i in list(range(1, 6))]
                     + [{'slot': i, 'key': 'O_KEY_A2', 'model': 'o/two:free'} for i in list(range(6, 9))]}
    _cut_new = {'7': [{'slot': 1, 'key': 'G_KEY_A2', 'model': 'g/one:free'},
                      {'slot': 2, 'key': 'G_KEY_A2', 'model': 'g/one:free'},
                      {'slot': 3, 'key': 'O_KEY_A2', 'model': 'o/two:free'}]}
    _cr = cut_refused(_cut_now, _cut_new)
    assert len(_cr) == 1 and _cr[0][0] == '7' and _cr[0][1:] == (8, 3, [('G_KEY_A2', 'g/one:free', 3),
                                                                       ('O_KEY_A2', 'o/two:free', 2)]), _cr
    assert cut_words(_cr) == [
        'CUT REFUSED r7: 8 -> 3 (lost: G_KEY_A2 g/one:free x3, O_KEY_A2 o/two:free x2)',
        'REFUSED: a runner would have fewer seats than now (r7 8 -> 3): seats are never cut; nothing written'], cut_words(_cr)
    assert cut_refused(_cut_now, _cut_now) == [] and cut_refused(_cut_now, {'7': _cut_now['7'] + [
        {'slot': 9, 'key': 'N_KEY_A2', 'model': 'n/three:free'}]}) == [], 'an equal or larger plan passes'
    assert cut_refused({}, _cut_new) == [] and cut_refused(_cut_now, {'8': _cut_new['7']}) == [], \
        'a first apply has no roster to cut, and a runner that leaves the roster is out of scope'
    _many_now = {'2': [{'slot': i, 'key': 'K%d' % i, 'model': 'm/%d' % i} for i in range(1, 7)]}
    _cw = cut_words(cut_refused(_many_now, {'2': [{'slot': 1, 'key': 'K1', 'model': 'm/1'}]}))
    assert _cw == ['CUT REFUSED r2: 6 -> 1 (lost: K2 m/2 x1, K3 m/3 x1, K4 m/4 x1, K5 m/5 x1, ...)',
                   'REFUSED: a runner would have fewer seats than now (r2 6 -> 1): seats are never cut; nothing written'], _cw
    assert seat_counts({'10': [1, 2], '2': [1, 2, 3]}) == 'r2 3, r10 2', seat_counts({'10': [1, 2], '2': [1, 2, 3]})
    ok += 1
    # ITEM 1 miss (DEAD-MARKS 11-12, engine 70815): a key whose seats are only PLANNED (waiting, never started) is not
    # 'seated before' and keeps its seats; a key with a working/stopped seat and 0 calls in the hour is still zeroed.
    _lr = [{'key': 'K', 'state': 'waiting'}, {'key': 'K', 'state': 'working'}, {'key': 'J', 'state': 'stopped'},
           {'key': 'L', 'state': 'ended'}]
    assert live_seats(_lr) == {'K': 1, 'J': 1}, live_seats(_lr)
    assert seat_rule(1, 0, live_seats(_lr).get('M', 0)) == 1 and seat_rule(1, 0, live_seats(_lr).get('J', 0)) == 0, \
        'a planned, never-started key keeps its seats; a ran-and-silent key is zeroed (the Gemini plant)'
    _lc = [{'key': 'K', 'calls10': 4}, {'key': 'K', 'calls10': 0}, {'key': 'J', 'calls10': 2}]
    assert live_calls(_lc) == {'K': 4, 'J': 2}, live_calls(_lc)
    assert seat_rule(1, live_calls(_lc).get('K', 0), live_seats(_lr).get('K', 0)) == 1, \
        'a live seat calling now answers for a meter sample it has not reached'
    # DEAD-MARKS (11-12, engine 70815): a two-minute 429 hold is not a plan mark - the seat's start check sees it; a
    # 30-minute hold still keeps the plan off that model.
    _hh = {('K', 'm'): _n2 + 120, ('K', 'n'): _n2 + 1800}
    assert not held_out(_hh, 'K', 'm', _n2, min_left=PLAN_HOLD_S) and held_out(_hh, 'K', 'n', _n2, min_left=PLAN_HOLD_S)
    assert held_out(_hh, 'K', 'm', _n2), 'the seat start still honours the minute hold'
    ok += 1
    # ZERO-CALL-SPIRAL (11-12, engine): a key's 0 calls count only when its seats had a live window that hour.
    _n3 = calendar.timegm((2026, 11, 12, 13, 30, 0))

    def _iso(ts):
        return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(ts))

    _runs = {
        '1': {'status': 'completed', 'conclusion': 'success', 'createdAt': _iso(_n3 - 3000), 'updatedAt': _iso(_n3 - 600)},
        '2': {'status': 'completed', 'conclusion': 'failure', 'createdAt': _iso(_n3 - 1200), 'updatedAt': _iso(_n3 - 1080)},
        '3': {'status': 'in_progress', 'conclusion': '', 'createdAt': _iso(_n3 - 900), 'updatedAt': _iso(_n3 - 60)},
        '4': {'status': 'completed', 'conclusion': 'success', 'createdAt': _iso(_n3 - 7200), 'updatedAt': _iso(_n3 - 4200)},
    }
    _tabs3 = {'1': {'run': '1', 'agents': [{'key': 'K'}]}, '2': {'run': '2', 'agents': [{'key': 'J'}]},
              '3': {'run': '3', 'agents': [{'key': 'L'}]}, '4': {'run': '4', 'agents': [{'key': 'M'}]},
              '5': {'agents': [{'key': 'N'}]}}
    _wh = window_health(_tabs3, _n3, _runs)
    assert _wh['1']['live'] and not _wh['2']['live'] and _wh['3']['live'] and not _wh['4']['live'] \
        and not _wh['5']['live'], _wh
    assert key_live('K', _tabs3, _wh) and not key_live('J', _tabs3, _wh) and not key_live('N', _tabs3, _wh), _wh
    assert seat_rule(1, 0, 2, live=False) == 1 and seat_rule(1, 0, 2, live=True) == 0 and seat_rule(1, 0, 2) == 0, \
        'a crashed or never-started window keeps the seats; a live, silent window still zeroes (today rule)'
    _capout = {'0': [{'key': 'K'}]}
    cap_seats(_capout, {'K': 0})
    assert _capout == {'0': []}, 'PREFLIGHT 00:0xZ: a day cap still drops the seats even with no live window'
    ok += 1
    # STEALTH-SEAT (11-12): a TRIAL seat is counted apart - a day-capped key still carries its one trial seat (big-pickle on
    # OC_KEY_A3 while the OC keys are held to 00:00Z); the normal seats over the cap are still trimmed.
    _trseats = {'0': [{'key': 'K', 'model': 'm'}, {'key': 'K', 'model': 't'}]}
    cap_seats(_trseats, {'K': 1}, {('K', 't')})
    assert [s['model'] for s in _trseats['0']] == ['m', 't'], _trseats
    ok += 1
    globals()['_ZERO'] = {'K2': 'the hour rule zeroed it: its seats ran and made no call in the last hour'}
    assert not_seated({}, {'r': ['K2']}, {})['K2'].startswith('the hour rule'), not_seated({}, {'r': ['K2']}, {})
    ok += 1
    # G2-SEATS (11-12, engine): a learned key's seats = what is left of its day / (hours to 00Z x calls a seat-hour)
    _t0 = calendar.timegm((2026, 11, 12, 0, 0, 0))
    assert day_seats(3038, 3038, 200, _t0 + 60) == 1, day_seats(3038, 3038, 200, _t0 + 60)          # the day ahead: one seat
    assert day_seats(3038, 2000, 200, _t0 + 12 * 3600) == 1, day_seats(3038, 2000, 200, _t0 + 12 * 3600)
    assert day_seats(3038, 400, 200, _t0 + 23 * 3600) == 2, day_seats(3038, 400, 200, _t0 + 23 * 3600)  # 2 h left at 200/h
    assert day_seats(3038, 0, 200, _t0 + 23 * 3600) == 1, 'a key with its day gone still holds one seat for the math'
    # HOUR-SEATS (11-12, engine): seats <= the key's own clean 429-free calls an hour / calls a seat-hour; no clean hour -> 1
    assert hour_seats(600, 200) == 3, hour_seats(600, 200)          # engine's plant: 3 seats, not 8
    assert hour_seats(1800, 200) == 9 and hour_seats(None, 200) == 1 and hour_seats(50, 2000) == 1
    _mm = model_seats({'a': (600, 0), 'b': (600, 12)}, True)
    assert _mm and list(_mm) == ['b'] and _mm['b'] == 3 and model_seats({'a': (600, 0), 'b': (300, 0)}, True) is None \
        and model_seats({'a': (600, 12), 'b': (300, 9)}, False) is None; ok += 1
    # MODEL-SPREAD (11-12, engine): a per-model provider seats the model that answers while its sibling cools; a key whose
    # models cool together keeps the shared cap
    _m = model_seats({'a': (600, 0), 'b': (600, 12)}, True)          # a cooling, b answering
    assert _m and list(_m) == ['b'] and _m['b'] == 3, _m
    assert model_seats({'a': (600, 0), 'b': (300, 0)}, True) is None   # both cooling: the shared cap applies
    assert model_seats({'a': (600, 12), 'b': (300, 9)}, False) is None # one budget a key: never split
    # DAY-HOLD (11-12, engine 05:58Z): a key held to tomorrow gets 0 seats; after the reset its seats come back
    _n = calendar.timegm((2026, 11, 12, 6, 0, 0))
    _u = seat_hold_until('11-13 00:00Z', _n)
    assert _u == calendar.timegm((2026, 11, 13, 0, 0, 0)), _u
    assert seat_hold_until('07:30Z', _n) == calendar.timegm((2026, 11, 12, 7, 30, 0)) and seat_hold_until('05:00Z', _n) == 0   # HOLD-ROLLOVER
    _tabs = {'0': {'agents': [{'key': 'OR_KEY_A3', 'cooling_until': '11-13 00:00Z'}]}}
    _hc = table_holds(_tabs, _n)
    assert _hc.get(('OR_KEY_A3', '*')) == _u and held_out(_hc, 'OR_KEY_A3', 'thinkingmachines/inkling-2-small:free', _n)
    assert not held_out(table_holds(_tabs, _u + 60), 'OR_KEY_A3', 'x', _u + 60)      # after the reset: no hold
    _sh = table_holds({'0': {'agents': [{'key': 'GEMINI_KEY_A2', 'model': 'gemini-3.6-flash', 'cooling_until': '06:50Z'}]}}, _n)
    assert ('GEMINI_KEY_A2', '*') not in _sh and _sh.get(('GEMINI_KEY_A2', 'gemini-3.6-flash')) == _n + 50 * 60, _sh   # a minute: that model
    assert day_hold_caps({'GEMINI_KEY_A2': 1}, _sh, _n) == {'GEMINI_KEY_A2': 1}, _sh   # a minute never zeroes the key
    ok += 1
    _u2 = seat_hold_until('11-13T00:00Z', _n)              # the doctor's format: a T
    assert _u2 == _u, _u2
    _dr = __import__('tempfile').mkdtemp()
    _dp = __import__('os').path.join(_dr, 'doctor.log')
    __import__('io').open(_dp, 'w', encoding='utf-8').write(
        '2026-11-12T05:45:00Z FIXED DAY_CAP_MOVE OR_KEY_A3: 4 of 4 seats held to 11-13T00:00Z, none called in 10 min; roster.uncap moves them now\n'
        '2026-11-12T05:50:00Z HELD  DAY_CAP_MOVE OC_KEY_A2: 1 of 1 seats held to 11-12T05:00Z, none called in 10 min\n'
        '2026-11-12T05:40:00Z FIXED DAY_CAP_MOVE NVIDIA_KEY_A3: 1 of 3 seats held to 11-13T03:48Z\n')
    _dh = doctor_day_holds(_n, path=_dp)
    assert set(_dh) == {('OR_KEY_A3', '*')}, _dh    # every seat held: the key's; 1 of 3 is a model's, and passed is no hold
    assert held_out(_dh, 'OR_KEY_A3', 'thinkingmachines/inkling-2-small:free', _n)
    assert not held_out(doctor_day_holds(_u + 60, path=_dp), 'OR_KEY_A3', 'x', _u + 60)   # after the reset: no hold
    assert doctor_day_holds(_n, path=_dp + '.missing') == {}
    ok += 1
    _caps = day_hold_caps({'OR_KEY_A3': 4, 'OR_KEY_A1': 4}, {('OR_KEY_A3', '*'): _u, ('OR_KEY_A1', 'm/x:free'): _u}, _n)
    assert _caps == {'OR_KEY_A3': 0, 'OR_KEY_A1': 4}, _caps          # a key-wide hold: 0 seats; a model hold: the key stays
    assert day_hold_caps({'OR_KEY_A3': 4}, {('OR_KEY_A3', '*'): _u}, _u + 60) == {'OR_KEY_A3': 4}   # after the reset: back
    _soon = day_hold_caps({'OR_KEY_A1': 4}, {('OR_KEY_A1', '*'): _n + 1200}, _n)                 # a 20-min 429: not a day
    assert _soon == {'OR_KEY_A1': 4}, _soon
    ok += 1
    # MODEL-HOLD (11-12, engine 06:46Z): a model's long fault holds the model; its key keeps the other models' seats
    _nv = table_holds({'0': {'agents': [{'key': 'NVIDIA_KEY_A3', 'model': 'deepseek-ai/deepseek-v4.1-flash', 'cooling_until': '11-13 03:48Z'}]}}, _n)
    assert ('NVIDIA_KEY_A3', '*') not in _nv, _nv                       # a model fault is never the key's day
    assert _nv.get(('NVIDIA_KEY_A3', 'deepseek-ai/deepseek-v4.1-flash')) == calendar.timegm((2026, 11, 13, 3, 48, 0)), _nv
    assert day_hold_caps({'NVIDIA_KEY_A3': 3}, _nv, _n) == {'NVIDIA_KEY_A3': 3}, _nv
    _dl = __import__('os').path.join(__import__('tempfile').mkdtemp(), 'dr.log')
    __import__('io').open(_dl, 'w', encoding='utf-8').write(
        '2026-11-12T05:45:00Z FIXED DAY_CAP_MOVE OR_KEY_A3: 1 of 4 seats held to 11-13T00:00Z, none called in 10 min\n'
        '2026-11-12T05:50:00Z FIXED DAY_CAP_MOVE OC_KEY_A9: 1 of 1 seats held to 11-13T00:00Z, none called in 10 min\n'
        '2026-11-12T05:40:00Z FIXED DAY_CAP_MOVE NVIDIA_KEY_A3: 1 of 3 seats held to 11-13T03:48Z (deepseek-ai/deepseek-v4.1-flash), none called in 10 min\n')
    _dd = doctor_day_holds(_n, path=_dl)
    assert ('OR_KEY_A3', '*') not in _dd, _dd                          # 1 of 4: not the key's day
    assert _dd.get(('OC_KEY_A9', '*')) == _u, _dd                       # 1 of 1: every seat held, the key's
    assert _dd.get(('NVIDIA_KEY_A3', 'deepseek-ai/deepseek-v4.1-flash')) == calendar.timegm((2026, 11, 13, 3, 48, 0)), _dd
    assert ('NVIDIA_KEY_A3', '*') not in _dd, _dd
    ok += 1
    # ITEM 1 (11-12, engine 06:46Z): measured calls decide, not a probe
    assert seat_rule(4, 0, 3) == 0 and seat_rule(0, 12, 0) == 1 and seat_rule(4, 12, 9) == 4, 'seat_rule'
    assert seat_rule(2, 0, 0) == 2 and seat_rule(6, 0, 0) == 6                       # never seated and silent: unchanged
    _q = quotas({'keys': [{'key': 'K1', 'agents': 4}, {'key': 'K2', 'agents': 4}]}, kept=('r1',),
                held={'r1': ('K1', 'K2')}, calls={'K1': 0, 'K2': 9}, was={'K1': 4, 'K2': 0})
    assert _q['r1'].get('K1', 0) == 0 and _q['r1'].get('K2', 0) >= 1, _q          # dead seated key 0; answering key back
    ok += 1
    # SEAT-LIVE (11-13): a key's seats go to the holders whose window runs; no live holder keeps the old spread
    _held5 = {r: ('V',) for r in ('0', '3', '5', '6', '9')}
    _sz = {'keys': [{'key': 'V', 'agents': 5}]}
    _all = quotas(_sz, kept=('0', '3', '5', '6', '9'), held=_held5)
    _liv = quotas(_sz, kept=('0', '3', '5', '6', '9'), held=_held5, live_runners={'0', '3'})
    _non = quotas(_sz, kept=('0', '3', '5', '6', '9'), held=_held5, live_runners=set())
    assert [_all[r]['V'] for r in ('0', '3', '5', '6', '9')] == [1, 1, 1, 1, 1], _all     # unchanged without the live set
    assert [_liv[r]['V'] for r in ('0', '3', '5', '6', '9')] == [3, 2, 0, 0, 0], _liv     # five seats on the two live runners
    assert _non == _all, _non                                                            # none live: the old spread over all
    ok += 1
    # SEAT-HOUR (11-13): a model seated in a live window that ran an hour and made no call in it is silent; plants by hand
    _hn = calendar.timegm((2026, 11, 13, 14, 0, 0))
    _stamp = lambda ago: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_hn - ago))
    _tabs = {'0': {'agents': [{'key': 'K1', 'model': 'opencode/mimo-v2.6-flash-free', 'last_call': _stamp(7200)},
                              {'key': 'K1', 'model': 'big-pickle', 'last_call': _stamp(60)},
                              {'key': 'K2', 'model': 'gemini-3.8-flash', 'last_call': None, 'calls_45': [_hn - 100]},
                              {'key': 'K3', 'model': 'm3', 'last_call': None}]},
             '1': {'agents': [{'key': 'K3', 'model': 'm3', 'last_call': _stamp(30)}]}}
    _live = {'0': {'live': True, 'minutes': 200.0}, '1': {'live': True, 'minutes': 200.0}}
    assert silent_models(_tabs, _live, _hn) == {('K1', 'mimo-v2.6-flash')}, silent_models(_tabs, _live, _hn)   # only the one seat that never called; K3 called on r1
    assert silent_models(_tabs, {'0': {'live': True, 'minutes': 20.0}}, _hn) == frozenset()                  # window too young: no hour yet
    assert silent_models(_tabs, {'0': {'live': False, 'minutes': 200.0}}, _hn) == frozenset()                # window not live: silence means nothing
    _gn = calendar.timegm((2026, 11, 13, 0, 10, 0))                                                          # ten minutes after 00:00Z: a day cap just lifted
    _gs = lambda ago: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_gn - ago))
    _gt = {'0': {'agents': [{'key': 'K1', 'model': 'mimo', 'last_call': _gs(7200)}]}}
    assert silent_models(_gt, _live, _gn) == frozenset()                                                     # in the grace: not held against the model
    assert silent_models(_gt, _live, _gn + ROLLOVER_GRACE_S) == {('K1', 'mimo')}                             # past it: the same seat is silent
    _SILENT = silent_models(_tabs, _live, _hn)
    try:
        assert silent_out('K1', 'mimo-v2.6-flash-free') and silent_out('K1', 'opencode/mimo-v2.6-flash-free')   # one name on every provider
        assert not silent_out('K2', 'gemini-3.8-flash') and not silent_out('K1', 'big-pickle')
        _bc = book_candidates({('opencode', 'K1', 'opencode/mimo-v2.6-flash-free'): (50, _hn - 60, ''), ('opencode', 'K1', 'big-pickle'): (50, _hn - 60, '')},
                              {'K1'}, {}, None, _hn)
        assert [c[3] for c in _bc] == ['big-pickle'], _bc                          # the silent model is not seated from the book; the other one is
    finally:
        _SILENT = frozenset()
    ok += 1
    # FLOW-SEATS-2 (the admin 11-13): every go key day-held, yet every kept runner reaches the target; nothing is cut
    _fb = [{'provider': 'nvidia', 'key': 'NVIDIA_KEY_T', 'model': 'deepseek-ai/deepseek-v4.1-flash'}]
    _nv = {'slot': 1, 'provider': 'nvidia', 'key': 'NVIDIA_KEY_T', 'model': 'deepseek-ai/deepseek-v4.1-flash', 'fallback': _fb}
    _or = {'slot': 2, 'provider': 'openrouter', 'key': 'OR_KEY_T', 'model': 'x:free', 'fallback': _fb}
    _oc = {'slot': 1, 'provider': 'opencode', 'key': 'OC_KEY_T', 'model': 'opencode/big-pickle', 'fallback': _fb}
    _tri = {'slot': 3, 'provider': 'openrouter', 'key': 'OR_KEY_T', 'model': 'trial:free'}          # no chain: never copied
    _plan = {'0': [dict(_nv), dict(_or), dict(_tri)], '5': [dict(_oc)], '7': []}
    _f, _fi = fill_seats(_plan, {'OC_KEY_T': 0, 'OR_KEY_T': 4}, target=4, kept=('0', '5', '7', '9'))
    assert [len(_f[r]) for r in ('0', '5', '7', '9')] == [4, 4, 4, 4], {r: len(v) for r, v in _f.items()}
    assert _f['5'][0]['key'] == 'OC_KEY_T' and _f['0'][2]['model'] == 'trial:free'                  # the held seat and the trial stay
    assert sum(1 for v in _f.values() for x in v if x['key'] == 'OR_KEY_T') == 4                     # OR copied up to its key's room
    assert not any(x['key'] == 'OC_KEY_T' for r in ('0', '7', '9') for x in _f[r])                  # a held key is never copied
    assert [x['slot'] for x in _f['7']] == [1, 2, 3, 4] and all(x.get('fallback') for x in _f['7'])
    assert {(x['key'], x['model']) for x in _f['5'][1:3]} == {('NVIDIA_KEY_T', _nv['model']), ('OR_KEY_T', 'x:free')}   # spread first
    assert _fi['added'] == 12 and not _fi['short'], _fi
    _ch = {'slot': 1, 'provider': 'vercel', 'key': 'VC_T', 'model': 'beam', 'fallback': [
        {'provider': 'openrouter', 'key': 'OR_KEY_T', 'model': 'y:free'}, {'provider': 'nvidia', 'key': 'NV_T', 'model': 'ds'}]}
    _f3, _fi3 = fill_seats({'0': [dict(_ch)]}, {'VC_T': 1}, target=3)
    assert [(x['key'], x['model']) for x in _f3['0']] == [('VC_T', 'beam'), ('OR_KEY_T', 'y:free'), ('NV_T', 'ds')], _f3
    assert [f['model'] for f in _f3['0'][1]['fallback']] == ['ds', 'beam'] and _f3['0'][1]['harness'] == 'hermes'
    _h = {'0': {'NVIDIA_KEY_T', 'OR_KEY_T'}, '5': {'OC_KEY_T'}, '7': {'OR_KEY_A2'}}
    _a2 = {'slot': 1, 'provider': 'openrouter', 'key': 'OR_KEY_A2', 'model': 'z:free', 'fallback': [
        {'provider': 'openrouter', 'key': 'OR_KEY_A1', 'model': 'z:free'}, {'provider': 'nvidia', 'key': 'NVIDIA_KEY_A2', 'model': 'ds'}]}
    _f4, _fi4 = fill_seats({'0': [dict(_nv)], '5': [dict(_oc)], '7': [], '9': [dict(_a2)]}, {'OC_KEY_T': 0}, target=3,
                           held=_h, ok=lambda t: t['model'] != 'x:free')
    assert [x['key'] for x in _f4['0']] == ['NVIDIA_KEY_T'] * 3 and len(_f4['5']) == 1             # only keys the runner holds
    assert [x['key'] for x in _f4['7']] == ['OR_KEY_A2'] * 3                                           # r7 holds the A2 key only
    assert [f['key'] for f in _f4['7'][0]['fallback']] == ['NVIDIA_KEY_A2'] and _fi4['short'] == ['5', '9']   # no A1 backup on A2
    assert [f['key'] for f in _f4['9'][0]['fallback']] == ['OR_KEY_A1', 'NVIDIA_KEY_A2']               # the planned seat is untouched
    _rt = {'models': [
        {'provider': 'vercel', 'model': 'reflection/beam-free', 'class': 'unlimited', 'limits': {'VERCEL_KEY_T': {}}},
        {'provider': 'vercel', 'model': 'stealth/glyph', 'class': 'stealth', 'limits': {'VERCEL_KEY_T': {}}},
        {'provider': 'opencode', 'model': 'beam-free', 'class': 'unlimited', 'limits': {'OC_KEY_A9': {}}},
        {'provider': 'google', 'model': 'gemini-x', 'class': 'unlimited', 'limits': {'GEMINI_KEY_A9': {}}},
        {'provider': 'openrouter', 'model': 'paid/x', 'class': 'free', 'limits': {'OR_KEY_A9': {}}}]}
    assert free_models(_rt, {}, holds={}, out={'stealth/glyph'})[0] == {('VERCEL_KEY_T', 'reflection/beam-free'), ('OC_KEY_A9', 'opencode/beam-free')}
    _fr, _ex = free_models(_rt, {}, holds={('OC_KEY_A9', '*'): time.time() + 9999})
    assert _fr == {('VERCEL_KEY_T', 'reflection/beam-free'), ('VERCEL_KEY_T', 'stealth/glyph')}, _fr   # held OC, Google, a 'free'-class: out
    assert [x['fallback'][0]['model'] for x in _ex] == ['stealth/glyph', 'reflection/beam-free']        # each backs the other
    _f5, _fi5 = fill_seats({'0': []}, {'VERCEL_KEY_T': 1}, target=6, held={'0': {'VERCEL_KEY_T'}}, free=_fr, extra=_ex)
    assert len(_f5['0']) == 6 and not _fi5['short']                                                     # no day cap bounds them
    _f6, _fi6 = fill_seats({'0': []}, {'VERCEL_KEY_T': 1}, target=6, held={'0': {'VERCEL_KEY_T'}}, extra=_ex)
    assert len(_f6['0']) == 1 and _fi6['short'] == ['0']                                                # red-first: capped without `free`
    _tr = {'models': [{'provider': 'openrouter', 'model': 'x/prev:free', 'class': 'preview'},
                      {'provider': 'orca', 'model': 'x/unl-free', 'class': 'unlimited'},
                      {'provider': 'google', 'model': 'gem-x', 'class': 'unlimited'},
                      {'provider': 'nvidia', 'model': 'x/paid', 'class': 'paid'},
                      {'provider': 'openrouter', 'model': 'x/zero:free', 'class': 'free'}]}
    _ta = take_all(_tr, {'0': [{'provider': 'openrouter', 'model': 'x/prev:free', 'fallback': [{'provider': 'orca', 'model': 'x/unl-free'}]},
                               {'provider': 'google', 'model': 'gem-x'}, {'provider': 'nvidia', 'model': 'x/paid'},
                               {'provider': 'openrouter', 'model': 'x/zero:free'}]}, ['hand/kept'])
    assert _ta == ['hand/kept', 'x/prev:free', 'x/unl-free', 'x/zero:free'], _ta   # TAKE-ALL: free-class seats and fallbacks; Google, paid out
    _f2, _fi2 = fill_seats({'0': [dict(_oc)]}, {'OC_KEY_T': 0, 'NVIDIA_KEY_T': 0}, target=8)
    assert len(_f2['0']) == 1 and _fi2['short'] == ['0']                                             # no room anywhere: said, never cut
    ok += 1
    # FILL-SEATS (engine 11-13 20:0xZ): a pair's room is learned from its own 429, one seat's calls a minute measured
    _t0 = calendar.timegm(time.strptime('2026-11-13T09:45:00', '%Y-%m-%dT%H:%M:%S'))
    _busy = [{'key': 'K1', 'model': 'm1', 'calls': [_t0 + i for i in range(200)], 'last_end': '09:55 RATE 429 too many requests'},
             {'key': 'K2', 'model': 'm2', 'calls': [_t0 + 3 * i for i in range(40)], 'last_end': '09:50 ok'}]
    _late = [{'key': 'K3', 'model': 'm3', 'calls': [_t0 + i for i in range(60)], 'last_end': '09:03 RATE 429'},
             {'key': 'K4', 'model': 'm4', 'calls': [], 'last_end': ''}]
    _rows = [{'at': '2026-11-13T10:00:00Z', 'runners': {'r0': {'seats': _busy + _late}}}]
    _pr, _pev = pair_rooms(samples=_rows, seat_calls_min=2.0)
    assert _pr[('K1', 'm1')] == 10 and _pev[('K1', 'm1')]['rate'] == 20.0, _pev          # 20 calls/min at its 429, 2/seat
    assert ('K2', 'm2') not in _pr                                               # no 429 today: no room, never a cap
    assert _pr[('K3', 'm3')] == 3, _pr        # its 429 came before any call we saw: the day's own best (6/min) / 2
    assert _pr[('K4', 'm4')] == 1 and _pev[('K4', 'm4')]['ramp'] == 1, _pev   # no call today: the ramp of a new key
    assert _ramp_room(0) == 1 and _ramp_room(2) == 4 and _ramp_room(6) == 64   # and it doubles each clean hour
    ok += 1
    # FILL-SEATS: no pair stacks past its room; the spread moves the rest to other pairs on the same key first
    _bp = {'slot': 1, 'provider': 'openrouter', 'key': 'OR_KEY_T', 'model': 'burner:free',
           'fallback': [{'provider': 'openrouter', 'key': 'OR_KEY_T', 'model': 'side:free'},
                        {'provider': 'nvidia', 'key': 'NVIDIA_KEY_T', 'model': 'ds'}]}
    _tp = [{'provider': 'openrouter', 'key': 'OR_KEY_T', 'model': 'side:free',
            'fallback': [{'provider': 'openrouter', 'key': 'OR_KEY_T', 'model': 'burner:free'}]},
           {'provider': 'nvidia', 'key': 'NVIDIA_KEY_T', 'model': 'ds',
            'fallback': [{'provider': 'openrouter', 'key': 'OR_KEY_T', 'model': 'burner:free'}]}]
    _hd = {'0': {'OR_KEY_T'}}
    _sp, _si = spread_pairs({'0': [dict(_bp, slot=i + 1) for i in range(15)]}, {('OR_KEY_T', 'burner:free'): 10},
                            _tp, held=_hd)
    _cnt = lambda pl: {km: sum(1 for x in pl['0'] if (x['key'], x['model']) == km) for km in
                       {w for x in pl['0'] for w in [(x['key'], x['model'])]}}
    assert _si['moved'] == 5 and _cnt(_sp)[('OR_KEY_T', 'burner:free')] == 10, (_si, _cnt(_sp))   # engine's plant
    assert _cnt(_sp)[('OR_KEY_T', 'side:free')] == 5 and _cnt(_sp).get(('NVIDIA_KEY_T', 'ds'), 0) == 0   # same key first
    _sp2, _si2 = spread_pairs({'0': [dict(_bp, slot=i + 1) for i in range(15)]},
                              {('OR_KEY_T', 'burner:free'): 10, ('OR_KEY_T', 'side:free'): 1}, _tp, held=_hd)
    assert _si2['moved'] == 1 and _cnt(_sp2)[('OR_KEY_T', 'burner:free')] == 14 and _cnt(_sp2)[('OR_KEY_T', 'side:free')] == 1, (_si2, _cnt(_sp2))
    assert _cnt(_sp2).get(('NVIDIA_KEY_T', 'ds'), 0) == 0                                # r0 holds the OR key only: no move
    assert _si2['stuck'], _si2                                                          # said, never cut
    _sp3, _si3 = spread_pairs({'0': [dict(_bp, slot=i + 1) for i in range(15)]},
                              {('OR_KEY_T', 'burner:free'): 10, ('OR_KEY_T', 'side:free'): 1},
                              _tp, held={'0': {'OR_KEY_T', 'NVIDIA_KEY_T'}})
    assert _si3['moved'] == 5 and _cnt(_sp3)[('NVIDIA_KEY_T', 'ds')] == 4, (_si3, _cnt(_sp3))     # then the account's key
    _sp4, _si4 = spread_pairs({'0': [dict(_bp, slot=i + 1) for i in range(15)]}, {}, _tp, held=_hd)
    assert _si4['moved'] == 0 and len(_sp4['0']) == 15                                  # no 429 seen: no room, all stay
    _sp5, _si5 = spread_pairs({'0': [dict(_bp, slot=i + 1) for i in range(15)]},
                              {('OR_KEY_T', 'burner:free'): 1, ('OR_KEY_T', 'side:free'): 5}, _tp,
                              held={'0': {'OR_KEY_T', 'NVIDIA_KEY_T'}})
    assert _si5['moved'] == 14 and _cnt(_sp5)[('OR_KEY_T', 'burner:free')] == 1, (_si5, _cnt(_sp5))
    assert _cnt(_sp5)[('OR_KEY_T', 'side:free')] == 5 and _cnt(_sp5)[('NVIDIA_KEY_T', 'ds')] == 9, _cnt(_sp5)
    _ft = [dict(_bp, fallback=[{'provider': 'openrouter', 'key': 'OR_KEY_T', 'model': 'side:free'}])]
    _f7, _fi7 = fill_seats({'0': []}, {'OR_KEY_T': 100}, target=8, held={'0': {'OR_KEY_T'}}, extra=_ft,
                           prooms={('OR_KEY_T', 'burner:free'): 3, ('OR_KEY_T', 'side:free'): 2})
    _fb7 = sum(1 for x in _f7['0'] if x['model'] == 'burner:free')
    assert len(_f7['0']) == 5 and _fb7 == 3 and _fi7['short'] == ['0'], (_fi7, _f7)   # a copy never stacks past the room
    _f8, _fi8 = fill_seats({'0': []}, {'OR_KEY_T': 100}, target=8, held={'0': {'OR_KEY_T'}}, extra=_ft)
    assert len(_f8['0']) == 8 and sum(1 for x in _f8['0'] if x['model'] == 'burner:free') > 3, _f8     # red-first: no prooms, it stacks
    ok += 1
    # FILL-SEATS (engine 11-13 20:2xZ): a held key with room left after the plan gets its own router template
    _kr = {'models': [
        {'provider': 'openrouter', 'model': 'openrouter/free', 'class': 'free', 'forge_power': 99, 'limits': {'OR_KEY_T': {}}},
        {'provider': 'openrouter', 'model': 'best/b:free', 'class': 'free', 'forge_power': 50, 'limits': {'OR_KEY_T': {}}},
        {'provider': 'openrouter', 'model': 'second/c:free', 'class': 'unlimited', 'forge_power': 40, 'limits': {'OR_KEY_T': {}}},
        {'provider': 'openrouter', 'model': 'third/d:free', 'class': 'free', 'forge_power': 30, 'limits': {'OR_KEY_T': {}}},
        {'provider': 'nvidia', 'model': 'paid/p', 'class': 'paid', 'forge_power': 99, 'limits': {'NV_KEY_T': {}}},
        {'provider': 'google', 'model': 'gem-x', 'class': 'free', 'forge_power': 99, 'limits': {'G_KEY_T': {}}}]}
    _kt = key_templates(_kr, {'OR_KEY_T': 5, 'NV_KEY_T': 5}, {}, {'0': {'OR_KEY_T', 'NV_KEY_T', 'G_KEY_T'}}, holds={})
    assert [t['key'] for t in _kt] == ['OR_KEY_T'] and _kt[0]['model'] == 'best/b:free', _kt   # the route, paid, Google: out
    assert [f['model'] for f in _kt[0]['fallback']] == ['second/c:free', 'third/d:free'], _kt[0]   # the chain is the next ones
    assert key_templates(_kr, {'OR_KEY_T': 0}, {}, {'0': {'OR_KEY_T'}}, holds={}) == []        # no room after the plan: none
    _kh = key_templates(_kr, {}, {}, {'0': {'OR_KEY_T'}}, holds={('OR_KEY_T', 'best/b:free'): time.time() + 9999})
    assert _kh[0]['model'] == 'second/c:free', _kh                                             # a model our 429 holds is no head
    _f9, _fi9 = fill_seats({'0': []}, {'OR_KEY_T': 5}, target=4, held={'0': {'OR_KEY_T'}})
    assert len(_f9['0']) == 0 and _fi9['short'] == ['0'], _fi9       # red-first: without key templates runner 0 is short
    _f10, _fi10 = fill_seats({'0': []}, {'OR_KEY_T': 5}, target=4, held={'0': {'OR_KEY_T'}}, extra=_kt)
    assert len(_f10['0']) == 4 and not _fi10['short'], (_fi10, _f10)  # the router template fills it
    ok += 1
    # FILL-400 (engine 11-13 20:50Z, narrowed 22:50Z to the hour): a pair whose own line is a 400 IN THE LAST HOUR is never a
    # seat. A request fault is never a day's hold (body_fault_hold), so held_out cannot see it: the plan kept seating
    # reflection/beam-free on 3 keys at 22:3xZ. Engine: 'A pair is out for 60 min after its own 400, then back' - beam-free
    # answers 98 calls/min, so a day-long hold would waste it.
    _t4 = {'r1': {'at': '2026-11-13T22:45:00Z', 'agents': [
        {'key': 'VERCEL_KEY_T', 'model': 'reflection/beam-free',
         'last_end': '22:38 RATE reflection/beam-free: custom rejected this request as malformed, so the model didn\'t answer.'},
        {'key': 'OR_KEY_T', 'model': 'x:free', 'last_end': '22:39 RATE x:free: HTTP 429: Rate limit exceeded'},
        {'key': 'NV_KEY_T', 'model': 'solar', 'last_end': '22:10 DEAD upstage/solar-mini4:free: could not answer before '
                                                     'the start: failed: HTTP 400: This request is not valid.'},
        {'key': 'OLD_KEY_T', 'model': 'solar2', 'last_end': '20:30 DEAD upstage/solar-mini4:free: could not answer before '
                                                      'the start: failed: HTTP 400: This request is not valid.'},
        {'key': 'G_KEY_T', 'model': 'gem', 'last_end': '21:00 RATE gem: HTTP 429'}]}}
    _p4 = body_fault_pairs(_t4, now=calendar.timegm((2026, 11, 13, 22, 45, 0)))
    assert ('VERCEL_KEY_T', 'reflection/beam-free') in _p4 and ('VERCEL_KEY_T', 'beam') in _p4, _p4
    assert ('NV_KEY_T', 'upstage/solar-mini4:free') in _p4 and ('NV_KEY_T', 'solar-mini4') in _p4, _p4   # a provider 400 too
    assert not any(k in ('OR_KEY_T', 'G_KEY_T') for k, _m in _p4), _p4                                # a 429 is not a 400
    assert not any(k == 'OLD_KEY_T' for k, _m in _p4), _p4       # its 400 is 2h15m old: engine's hour, the pair is back
    assert ('K1', 'm1') in body_fault_pairs({'r1': {'at': '2026-11-13T00:10:00Z', 'agents': [
        {'key': 'K1', 'model': 'm1', 'last_end': '23:50 RATE m1: custom rejected this request as malformed'}]}},
        now=calendar.timegm((2026, 11, 13, 0, 10, 0)))       # 20 min ago, across midnight: still out
    assert body_fault_pairs({'r1': {'at': '2026-11-13T01:10:00Z', 'agents': [
        {'key': 'K2', 'model': 'm2', 'last_end': '23:50 RATE m2: custom rejected this request as malformed'}]}},
        now=calendar.timegm((2026, 11, 13, 1, 10, 0))) == set()  # 80 min ago: the hour is up, the pair is back
    _t4b = {'r1': {'at': '2026-11-13T22:45:00Z', 'agents': [
        {'key': 'OR_KEY_T', 'model': 'best/b:free', 'last_end': '22:40 RATE best/b:free: failed: HTTP 400: This request '
                                                                 'is not valid. Check the request parameters.'},
        {'key': 'VERCEL_KEY_T', 'model': 'reflection/beam-free',
         'last_end': '22:38 RATE reflection/beam-free: custom rejected this request as malformed'}]}}
    _k4 = key_templates(_kr, {'OR_KEY_T': 5}, {}, {'0': {'OR_KEY_T'}}, holds={}, tables=_t4b)
    assert _k4 and _k4[0]['model'] == 'second/c:free', _k4   # the 400'd head out; the chain's next model heads it
    _f4b = free_models(_rt, {}, holds={}, out={'stealth/glyph'}, tables=_t4b)[0]
    assert _f4b == {('OC_KEY_A9', 'opencode/beam-free')}, _f4b   # the 400'd Vercel pair out, the OC pair still in
    ok += 1
    _b4 = {('K9', 'm/beam-free'), ('K9', 'beam')}
    assert not not_bad_pair({'key': 'K9', 'model': 'm/beam-free'}, _b4), 'full form out'
    assert not not_bad_pair({'key': 'K9', 'model': 'beam'}, _b4), 'family form out'
    assert not_bad_pair({'key': 'K9', 'model': 'other/x:free'}, _b4), 'another model on the key in'
    assert not_bad_pair({'key': 'K8', 'model': 'm/beam-free'}, _b4), "another key's same name in: the pair is that key's"
    assert not not_bad_pair({}, _b4) and not not_bad_pair(None, None), 'no key or no model: never keepable'
    ok += 1
    # NEVER-CUT keeps a seat only on a pair still in the room (FILL-400): a kept seat on an hour-400'd pair is no seat at
    # all, it only 400s again when its window restarts, so the keep skips it (the fill seats the slot from a pair with room)
    _cur4 = {'0': [{'slot': 1, 'key': 'K9', 'model': 'm/beam-free'},
                   {'slot': 2, 'key': 'K9', 'model': 'good/x:free'}]}
    _n4, _k4n = never_cut({'0': []}, _cur4, ok=lambda s: not_bad_pair(s, _b4))
    assert _k4n == 1 and [(s['slot'], s['model']) for s in _n4['0']] == [(1, 'good/x:free')], (_k4n, _n4)
    _src = open(os.path.abspath(__file__), encoding='utf-8').read()
    _mainsrc = _src.split('def main(argv):')[-1]                 # main's own body, so this plant cannot match itself
    _needle = 'ok=lambda s: _seat_ok(s) and ' + 'not_bad_pair(s, _bad_pairs)'
    assert _needle in _mainsrc, 'main: never_cut not wired to not_bad_pair'
    assert ('_bad_pairs = ' + 'body_fault_pairs()') in _mainsrc, 'main: the hour pairs not read'
    ok += 1
    print('ROSTER_TOP5 SELFTEST: %d of 69' % ok)
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    router = json.load(open(ROUTER, encoding='utf-8'))
    roster = json.load(open(ROSTER, encoding='utf-8'))
    if '--apply' in argv:                                     # the card rating first: the seats read it (tools/card_rating.py)
        import card_rating as CR
        try:
            r = CR.rules(CR.collect())
            roster['card_rating'] = dict({k: r[k] for k in ('built', 'by', 'cards', 'fleet_rate', 'fleet', 'skip', 'prefer', 'weak')},
                                         rates={m: v['rate'] for m, v in r['models'].items()},
                                         cards_by_model={m: v['cards'] for m, v in r['models'].items()}, min_cards=CR.MIN_CARDS)
        except Exception as e:                                # noqa: BLE001  (the hub unread: the last rating stays)
            print('card rating not refreshed: %s' % str(e)[:120])
    if '--probe' in argv:
        for g, v in probe(router, roster):
            print('  %-4s %-22s %-11s %-42s %5.1fs %s' % ('ok' if v['ok'] else 'FAIL', g[2], g[0], g[1], v['secs'], '' if v['ok'] else v['words'][:60]))
    OFF_LIST.update(read_off_list(router))
    if OFF_LIST:
        print('off their providers\' lists now (no seat, no backup): %s' % ', '.join(sorted('%s %s' % x for x in OFF_LIST)))
    import fleet_sizing as FZ
    sizing = FZ.build()
    probes = load_probes()
    probes['__proven__'] = proven_seats()
    import model_trial as MT
    trials, passed = MT.roster_trials(MT.load(TRIALS, {}))
    new = plan(router, dict(roster, trials_passed=passed), sizing=sizing, probes=probes, ramp=FZ.RAMP_START, trials=trials)
    _before = sum(len(v) for v in new.values())
    _fcaps = day_hold_caps(day_caps(hour_bound=False))   # FLOW-SEATS-2: each key's day left; a held key copies no seat
    for _k in _ZERO:
        _fcaps[_k] = 0
    try:
        import fleet_ctl as _FC
        sys.path.insert(0, _FC.ROSTER_DIR)
        import room_check as _RC
        _free_v = _FC.router_free('vercel')
    except Exception:                                    # noqa: BLE001 (no check to run: the roster check after decides)
        _RC, _free_v = None, None

    def _seat_ok(s):                                     # the runner's own slot check and fleet_ctl's Vercel free list
        if _RC is not None and _RC.slot_problems(s):
            return False
        return not any(m.get('provider') == 'vercel' and _free_v is not None and m.get('model') not in _free_v
                       for m in [s] + list(s.get('fallback') or []))
    _bad = ['r%s %s %s' % (r, x.get('key'), x.get('model')) for r, seats in new.items() for x in seats if not _seat_ok(x)]
    if _bad:                                             # the runner would refuse it (R4): a plan seat that never starts
        print('REFUSED BY THE RUNNER CHECK (not seated): %s' % ', '.join(_bad))
        new = {r: [x for x in seats if _seat_ok(x)] for r, seats in new.items()}
    # FILL-400 (engine 22:50Z, the hour): a pair whose own line is a 400 in the last hour is never a seat, NEVER-CUT's kept
    # seats included - a kept seat on that pair only 400s again when its window restarts, so the keep is no seat at all. The
    # seat it would have kept is filled from a pair with room instead, and only when no key has room is the runner one short.
    _bad_pairs = body_fault_pairs()
    if _bad_pairs:
        print('FILL-400: %d pairs out for the hour after their own 400: %s'
              % (len(_bad_pairs), ', '.join('%s %s' % x for x in sorted(_bad_pairs))))
    # NEVER-CUT (the admin's rule, engine 11-13 21:30Z): the plan never takes a seat away. When no key has room (every key
    # of the runner day-capped until 00:00Z) the seats it already has stay, each waiting on its own key for its reset.
    new, _kept = never_cut(new, roster.get('runners') or {},
                           ok=lambda s: _seat_ok(s) and not_bad_pair(s, _bad_pairs))
    if _kept:
        print('NEVER-CUT (engine 21:30Z): %d seats kept that this plan would have taken away: each waits on its own key '
              'for that key\'s reset, never removed' % _kept)
    _free, _extra = free_models(router, new, out=set(roster.get('pool_out') or []))
    _prooms, _pev = pair_rooms()
    _pused = {}
    for _seats in new.values():
        for _s in _seats:
            _pused[_s['key']] = _pused.get(_s['key'], 0) + 1
    _ktpl = key_templates(router, _fcaps, _pused, HELD, ok=_seat_ok, out=set(roster.get('pool_out') or []))
    if _ktpl:
        print('KEY TEMPLATES (engine 20:2xZ): %d from held keys with room left after the plan: %s'
              % (len(_ktpl), ', '.join('%s %s' % (t['key'], str(t['model']).split('/')[-1][:24]) for t in _ktpl)))
    new, _fill = fill_seats(new, _fcaps, SEATS_PER_RUNNER, KEPT, held=HELD, ok=_seat_ok, free=_free,
                            extra=list(_extra) + _ktpl, prooms=_prooms)
    print('FILL (FLOW-SEATS-2): %d planned seats -> %d (%d copies of chained seats on keys with room, from %d templates); '
          'no seat cut%s' % (_before, sum(len(v) for v in new.values()), _fill['added'], _fill['templates'],
                             '; short of %d seats on runner %s: no key has room' % (SEATS_PER_RUNNER, ', '.join(_fill['short']))
                             if _fill['short'] else ''))
    new, _spread = spread_pairs(new, _prooms, _fill.get('tpl') or (), held=HELD, ok=_seat_ok)
    print('SPREAD (pair rooms): %d of %d seats over a pair\'s room moved onto another free pair%s; a pair\'s room is the '
          'calls a minute it carried at its first 429 today / %.2f a seat (both measured, no fixed cap)'
          % (_spread['moved'], _spread['moved'] + len(_spread['stuck']),
             '; %d stay: no free pair of its own to go to' % len(_spread['stuck']) if _spread['stuck'] else '',
             _pev.get(('__seat__', ''), SEAT_CALLS_MIN)))
    if _spread['from']:
        print('  OVER %s' % ', '.join('%s %s +%d' % (km[0], str(km[1]).split('/')[-1][:22], n)
                                     for km, n in sorted(_spread['from'].items(), key=lambda kv: -kv[1])))
    _pc = {}
    for _seats in new.values():
        for _s in _seats:
            _pc[(_s['key'], _s['model'])] = _pc.get((_s['key'], _s['model']), 0) + 1

    def _pair_order(kv):                       # the pairs nearest their room first, the plan's own seats as counted
        e = _pev.get(kv[0]) or {}
        return (-(kv[1] - e.get('room', 10 ** 6)), kv[0])

    for _km, _n in sorted(_pc.items(), key=_pair_order):
        _e = _pev.get(_km)
        if _e is None or _e['room'] >= 10 ** 6:
            continue
        if _e.get('ramp'):
            print('  PAIR %-22s %-40s %2d / %-3d seats (no call today: the ramp of a new key, doubling each clean hour)%s'
                  % (_km[0], str(_km[1])[:40], _n, _e['room'], '  OVER' if _n > _e['room'] else ''))
            continue
        print('  PAIR %-22s %-40s %2d / %-3d seats (its %.1f calls/min at %s, %d calls today)%s'
              % (_km[0], str(_km[1])[:40], _n, _e['room'], _e['rate'],
                 time.strftime('%H:%MZ', time.gmtime(_e['first'])) if _e['first'] else '-', _e['calls'],
                 '  OVER' if _n > _e['room'] else ''))
    if trials or passed:
        print('model trials (tools/model_trial.py): open %s; passed %s' % (
            ', '.join('%s r%s' % (m, t['runner']) for m, t in trials.items()) or '-', ', '.join(passed) or '-'))
    print('router written %s; sizing %s' % (router.get('written'), {k['key']: k.get('agents') for k in sizing.get('keys') or []}))
    if _SILENT:
        print('SEAT-HOUR: seated, live and silent for an hour, so not seated again: %s' % ', '.join('%s %s' % x for x in sorted(_SILENT)))
    for _k, _n in sorted(day_caps().items()):
        print('  KEY SEATS %-24s %d (its day and its clean hour, at its calls a seat-hour)' % (_k, _n))
    ns = not_seated(new, HELD, probes)
    for _k, _why in sorted(ns.items()):
        print('  NOT SEATED %-24s %s' % (_k, _why))
    for r, seats in new.items():
        print('runner %s: %d seats' % (r, len(seats)))
        for s in seats:
            print('  s%-2d %-10s %-22s %-38s fb: %s' % (s['slot'], s['provider'], s['key'], s['model'],
                                                       ' > '.join(f['model'].split('/')[-1][:16] for f in s.get('fallback') or [])))
    if '--apply' in argv:
        import fleet_ctl
        keep = open(ROSTER, encoding='utf-8').read()
        roster['every_key'] = True                            # room_check.own_account: no account match (the admin 11-03)
        roster['fallback_keys'] = fallback_keys()
        old = json.loads(keep)
        # the model trials (engine_mcp.by_limit and room_swap.lane_hold read 'trials'); a passed trial's model leaves pool_out
        roster['trials'] = trials
        roster['trials_passed'] = passed
        roster['trials_why'] = ('tools/model_trial.py (11-05, the admin: "you never scored them, never reviewed new models in our '
                                'suppliers"): one seat a new model on a main runner until it closes %d room cards, no fallback, '
                                'every kind of card; verdict seat at %.0f %% passed or more; counted apart from MAX_SEATS, at most %d'
                                % (MT.CARDS, 100 * MT.PASS_SEAT, MT.MAX_ACTIVE))
        roster['pool_out'] = [m for m in roster.get('pool_out') or [] if m not in passed]
        roster['unlimited_by_key'] = unlimited_table(router, roster)
        roster['unlimited_why'] = ('11-06 (engine DM 67039; the admin: a stealth model is unlimited on some providers, a key at its '
                                   'daily limit is not the end): the models each key falls back to FIRST when its seat caps or '
                                   'cools (room_swap.unlimited_for, before the cross backups and the pool; fleet_budget names them). '
                                   'Written by tools/roster_top5.py unlimited_table from router.json: a limits source that says '
                                   'unlimited, a stealth model, or a preview model in all_kinds; never one with a 429 seen on that key')
        if set(roster['runners']) == set(new) and all(roster['runners'].get(r) == seats for r, seats in new.items()) and old.get('card_rating') == roster.get('card_rating') \
                and old.get('fallback_keys') == roster['fallback_keys'] and old.get('every_key') \
                and old.get('trials', {}) == trials and old.get('trials_passed', []) == passed and old.get('pool_out') == roster['pool_out'] \
                and old.get('unlimited_by_key') == roster['unlimited_by_key']:
            print('UNCHANGED: the seats are already the router\'s (nothing written)')
            return 0
        # the Gemini seats count apart (11-04 20:4xZ: trimming to 15 for them dropped the Vercel seat, 22,285 calls that day)
        total = main_seats(new, roster.get('lanes'), trials)
        if not sum(len(seats) for seats in new.values()):
            print('REFUSED: the plan has no seats (the roster is as it was; --apply writes the whole roster)')
            return 2
        bound = MAX_SEATS_PER_RUNNER * max(1, len(new))
        if total > bound:
            print('REFUSED: %d seats planned on the main runners, over %d (15 a runner x %d; a stealth lane counts apart)' % (total, bound, max(1, len(new))))
            return 2
        # 11-04: the planned runners are the whole roster. Before, runners 3-9 of the 157-seat fleet stayed in it (102 seats nobody
        # ran), and key_seats below counted them: the swap spread said OC_KEY_A1 37 and NOUS_KEY_A1 6 while 13 seats ran.
        gone = sorted(set(roster['runners']) - set(new), key=lambda x: int(x) if x.isdigit() else 99)
        if gone:
            print('dropped runners not in the plan: %s (%d seats)' % (', '.join(gone), sum(len(roster['runners'][r]) for r in gone)))
        roster['runners'] = {r: seats for r, seats in new.items()}
        _ak = take_all(router, roster['runners'], roster.get('all_kinds'))   # TAKE-ALL: a free-class seat takes every card
        if set(_ak) != set(roster.get('all_kinds') or []):
            print('TAKE-ALL: all_kinds + %s' % ', '.join(sorted(set(_ak) - set(roster.get('all_kinds') or []))))
        roster['all_kinds'] = _ak
        # the swap pool's allow list (room_pool reads it): every model a seat may take, strong anywhere or (on a limited key)
        # weak only on paper with some evidence; both spellings, the provider lists name them either way
        roster['pool_ok'] = sorted({n for kind in (CODE, STRAT) for c in ranked(router, kind, set(k for r in HELD.values() for k in r),
                                                                                roster, None, limited_ok=True)
                                    for n in (full_name(c[1], c[3]), c[3])})
        roster['pool_ok'] = sorted(set(roster['pool_ok']) | {m for m in GOOGLE_ORDER if m not in (roster.get('pool_out') or [])})
        roster['weak_out_why'] = {full_name(p, m): w for (p, m), w in sorted(weak_models(router, roster.get('card_rating')).items())
                                  if not w.startswith('unmeasured: no record of ours, stealthmark none')}
        cnt = {}
        for seats in roster['runners'].values():
            for s in seats:
                cnt[s['key']] = cnt.get(s['key'], 0) + 1
        roster['key_seats'] = dict(sorted({**{k: 0 for k in roster.get('key_seats') or {} if k.startswith('NVIDIA')}, **cnt}.items()))
        roster['not_seated'] = ns                       # the panel and the row say which keys got no seat, and why
        roster['day_seats'] = day_caps()               # G2-SEATS: each learned key's own seat count, from its day
        roster['seated_by'] = 'tools/roster_top5.py --apply %s from the router of %s' % (fleet_ctl.now(), router.get('written'))
        cuts = cut_refused(old.get('runners') or {}, new)   # CUT-CHECK: the seats the plan would take away, printed below
        if cuts:
            for line in cut_words(cuts):
                print(line)
            return 2
        open(ROSTER + '.tmp', 'w', encoding='utf-8', newline='\n').write(json.dumps(roster, indent=1, ensure_ascii=False) + '\n')
        os.replace(ROSTER + '.tmp', ROSTER)
        faults = fleet_ctl.roster_faults('ai_fleet.json')
        if faults:
            open(ROSTER, 'w', encoding='utf-8', newline='\n').write(keep)
            print('REFUSED (roster check): %s; the roster is as it was' % '; '.join(faults[:3]))
            return 1
        print('written ai_fleet.json: %d runners, %d seats' % (len(new), sum(len(v) for v in new.values())))
        if '--commit' in argv:                                # the orchestrator's 6-hour step: only the roster file, pushed
            import roster_reseat as RR
            return RR.commit(ROSTER, 'roster_top5: seats from the router of %s and the probes (%d seats: %s)'
                             % (router.get('written'), sum(len(v) for v in new.values()), seat_counts(new)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
