#!/usr/bin/env python3
"""fleet_doctor.py - the control panel fixes the AI fleet's plumbing by itself (engine, 2026-11-02).

The admin 11-02 23:1xZ: "improve your control panel to the level you could automate most of the plumbing ... so good ... even
haiku would be able to do it". On 11-02 the leader spent most of the day on the same few faults by hand. Each one is a rule
here: what it sees (from fleet_ctl status and the seats' own last lines), the ONE fleet_ctl verb that fixes it (run through
fleet_ctl's guards and token, never around them), and how often it may act. What no rule can fix is written as a LEADER line.

  D1 NEVER_KEY    a seat or fallback on a key the ADMIN closed (doctor_rules.json never_keys; empty: every entry needs the
                  admin's quoted words, never a limit of our own)        -> roster.reseat key=K, then kit.publish
  D2 DEAD_MODEL   2+ seats of one model on one key ended DEAD (not a rate limit: the provider refused the model or the
                  session) and none of them called in 30 min            -> roster.reseat key=K model=M, then kit.publish
  D3 KIT_BEHIND   a window started before the newest kit, while the providers answer (never during D4: a restart then
                  gains nothing)                                         -> window.restart for that runner (a busy one drains:
                                                                            no new card, its held cards finish; once per kit:
                                                                            a newer kit restarts it at once)
  D4 ALL_CAPPED   3 of 4 seats or more ended on a provider limit and nobody called in 10 min -> WAIT, with the time the
                  limits end (a seat cools and comes back by itself: nothing to do)
  D5 NOT_BACK     20 min after D4's end time fewer than 3 seats call -> window.restart of the kept runners (once in 3 h)
  D7 IDLE_WITH_CARDS a running window holds a card no seat took for 30+ min while 2+ of its seats wait and none of
                  them cools (11-06: 61 of 111 seats waited 4 h beside free cards; the doctor said OK)
                                                                         -> window.restart for that runner (once in 2 h)
  D8 DAY_CAP     a key whose seats are held 2 h or more ahead (a day cap) and none of them called in 10 min
                  (11-10: 78 lane seats sat 11 h on the OpenRouter day cap while D4 said WAIT)
                                                                         -> roster.uncap key=K: the same key's models of no day limit first, then a held key with room (never wait)
  D6 NO_FIX       a reseat that left a seat with nothing to move to, a verb fleet_ctl refused -> LEADER line

Every action and every refusal goes to doctor.log and the leader's ledger (OPTIMIZATIONS.jsonl). Nothing here touches money,
a key value, the live bot or anything public; the verbs' own rules (R1-R11) hold.

    python tools/fleet_doctor.py            look and act (the orchestrator runs this every cycle)
    python tools/fleet_doctor.py --dry      look only: the lines it would act on
    python tools/fleet_doctor.py --selftest
"""
import json
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
HOME = os.path.expanduser('~/B4L/agents/engine')
STATE = os.path.join(HOME, 'doctor_state.json')
LOG = os.path.join(HOME, 'doctor.log')
RULES = os.path.join(HOME, 'doctor_rules.json')
LEDGER = os.path.join(HOME, 'OPTIMIZATIONS.jsonl')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT  # noqa: E402 (the one list of kept runners: tools/fleet_kept.py)
import day_cap as DC  # noqa: E402 (DAY-CAP-RULE: the one day-cap predicate; OpenRouter's day binds only ':free' ids)
sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit'))
import engine_mcp as EM  # noqa: E402 (THE ONE card rule: a waiting seat's model against a stranded card's kind)
DEFAULT_RULES = {'never_keys': {}}      # 11-02: a key closes only on the admin's quoted words (the Vercel 'tripwire' was invented)
KIT_SETTLE_S = 600   # 11-06: D3 waits until the newest kit is 10 min old, so a burst of publishes restarts the windows once
GAP = {'D1': 1800, 'D2': 6 * 3600, 'D3': 2 * 3600, 'D5': 3 * 3600, 'D7': 2 * 3600, 'D8': 2 * 3600}
DAY_CAP_S = 2 * 3600   # D8: a hold this far ahead is a day cap, not a minute's rate limit


def now_iso(t=None):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t if t is not None else time.time()))


def epoch(iso):
    try:
        return time.mktime(time.strptime(str(iso)[:19], '%Y-%m-%dT%H:%M:%S')) - time.timezone
    except (ValueError, TypeError):
        return None


def load(path, default):
    try:
        return json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return default


def ended_how(note):
    """'RATE' | 'DEAD' | '' from a seat's last line (room_runner writes RATE/DEAD first)"""
    # 11-10: a seat's note starts with its time ('15:15 RATE ...'); before this D2/D4/D5/D8 never matched a live seat and the
    # doctor read OK at 1 of 111 seats working
    m = re.match(r'\s*(?:\d\d:\d\d\s+)?(RATE|DEAD)\b', str(note or ''))
    return m.group(1) if m else ''


def note_model(note):
    """the model an end note names ('15:15 RATE opencode-go/beam-free: ...' -> opencode-go/beam-free), or None. 11-11: a seat
    that MOVED to another key carries its old key's note, so a note may not describe the key the seat is on now - D8 named
    VERCEL_KEY as day-capped when those 7 seats were only carrying the cap of the key they left."""
    # DAY-CAP-RULE (12-08): the model ends at the colon its words follow - an OpenRouter ':free' id keeps its ':free' (the lazy
    # match cut 'a/b:free: ...' to 'a/b', so a ':free' seat's own RATE line never matched its model and D8 never saw its hold)
    m = re.search(r'(?:RATE|DEAD)\s+(\S+?):(?=\s|$)', str(note or ''))
    return m.group(1) if m else None


def free_at(note, t_now):
    """the epoch a rate-limited seat is free again, from its last line ('cooling until 00:00Z' / 'retry-after 3210'), or None"""
    note = str(note or '')
    m = re.search(r'until (\d\d)-(\d\d) (\d\d):(\d\d)Z', note)      # 11-10: a dated hold ('cooling until 11-11 00:00Z', a day cap)
    if m:
        y = int(time.strftime('%Y', time.gmtime(t_now)))
        t = epoch('%04d-%s-%sT%s:%s:00' % (y, m.group(1), m.group(2), m.group(3), m.group(4)))
        if t is not None and t < t_now - 180 * 86400:                     # December's hold read in January's year: next year
            t = epoch('%04d-%s-%sT%s:%s:00' % (y + 1, m.group(1), m.group(2), m.group(3), m.group(4)))
        return t
    m = re.search(r'until (\d\d):(\d\d)Z', note)
    if m:
        day = time.strftime('%Y-%m-%d', time.gmtime(t_now))
        t = epoch('%sT%s:%s:00' % (day, m.group(1), m.group(2)))
        if t is not None and t_now - t > 12 * 3600:      # HOLD-ROLLOVER: '00:00Z' read at 23:30 is the NEXT midnight,
            return t + 86400                          # but '05:27Z' read at 08:29 (3 h past) is over - not tomorrow
        return t                                      # None for an unparseable time ('99:99Z'), as this function's
                                                      # docstring says and every pre-11-12 path did: 60b579b81 wrote
                                                      # 'else 0', an undocumented 1970 epoch no caller needs
    m = re.search(r'retry-after (\d+)', note)
    return t_now + int(m.group(1)) if m else None


def seat_hold(x, t_now):
    """(epoch a seat is held to, or None) from its own line (RATE ... cooling until X) or the table's own cooling_until
    ('23:59Z', '11-12 00:00Z'). OC-SEATS-MOVE (11-11): a seat that never started has no line, and its key's day cap lives
    in the table's field - without it 30 parked seats look merely idle instead of day-capped."""
    note = str(x.get('note') or '')
    if ended_how(note) == 'RATE' and (note_model(note) or x.get('model')) == x.get('model'):
        t = free_at(note, t_now)
        if t:
            return t
    cu = str(x.get('cooling_until') or '').strip()
    if cu:
        return free_at('cooling until ' + cu, t_now)
    return None


def roster_hits(roster, key):
    """seats and fallbacks of the kept runners on key"""
    n = 0
    for r in KEPT:
        for s in (roster.get('runners') or {}).get(r) or []:
            n += (s.get('key') == key) + sum(1 for f in s.get('fallback') or [] if f.get('key') == key)
    return n


def key_day_counts(path=None, cache=None, reuse_s=900):
    """{key: calls today} and {key: learned day} from the kept samples and key_day_learned.json, cached `reuse_s` s. The book's
    rule for the doctor (11-11): a key with room left (calls today under its learned day) beside an idle seat is a fault."""
    cache = cache if cache is not None else os.path.join(HOME, 'key_day_counts.json')
    now = time.time()
    try:
        if os.path.getmtime(cache) > now - reuse_s:
            with open(cache, encoding='utf-8') as f:
                d = json.load(f)
            return d['calls'], d['day']
    except (OSError, ValueError, KeyError):
        pass
    path = path or os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'proving_day.jsonl')
    day = time.strftime('%Y-%m-%d', time.gmtime(now))
    calls = {}
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            for line in f:
                if not line.startswith('{"at":"%s' % day):
                    continue
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                for tab in (r.get('runners') or {}).values():
                    for s in (tab or {}).get('seats') or []:
                        k = s.get('key')
                        if not k:
                            continue
                        for c in s.get('calls') or []:
                            calls.setdefault(k, set()).add(int(c))
                        lc = epoch(s.get('last_call'))
                        if lc:
                            calls.setdefault(k, set()).add(int(lc))
    except OSError:
        calls = {}
    counts = {k: len(v) for k, v in calls.items()}
    try:
        with open(os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'key_day_learned.json'), encoding='utf-8') as f:
            learned = {k: int(v.get('day') or 0) for k, v in ((json.load(f) or {}).get('keys') or {}).items()}
    except (OSError, ValueError, AttributeError):
        learned = {}
    try:
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        with open(cache + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps({'at': now_iso(now), 'calls': counts, 'day': learned}))
        os.replace(cache + '.tmp', cache)
    except OSError:
        pass
    return counts, learned


def roster_keys_of(roster, runner):
    """the keys one runner holds (its slots), or None"""
    if runner is None:
        return None
    slots = (roster.get('runners') or {}).get(str(runner))
    if not isinstance(slots, list):
        return None
    return {s.get('key') for s in slots if isinstance(s, dict) and s.get('key')}


def diagnose(f, seats, roster, rules, st, t_now, days=None):
    """[(rule, verb or None, args, words)] - pure: the facts in, the decisions out"""
    out = []
    for key, why in sorted((rules.get('never_keys') or {}).items()):
        if roster_hits(roster, key):
            out.append(('D1', 'roster.reseat', {'key': key, 'why': why[:120]}, 'NEVER_KEY %s is still in the roster (%s)' % (key, why)))
    groups = {}
    for x in seats:
        groups.setdefault((x.get('model'), x.get('key')), []).append(x)
    for (model, key), xs in sorted(groups.items(), key=lambda kv: str(kv[0])):
        dead = [x for x in xs if ended_how(x.get('note')) == 'DEAD']
        if len(dead) >= 2 and not any(x.get('calls10') for x in xs) and not any(x.get('calls30') for x in xs):
            out.append(('D2', 'roster.reseat', {'key': key, 'model': model, 'why': 'DEAD on %d seats' % len(dead)},
                        'DEAD_MODEL %s on %s: %d seats ended DEAD, none called in 30 min' % (model, key, len(dead))))
    # D8 DAY_CAP (11-10, engine; the admin: "you killed the entire fleet while some stealth models have no rate limits"): a key
    # whose seats are held to their day reset and none calls is moved onto models of no day limit on another key its
    # runners hold (roster.uncap); before this, D4 said WAIT and 78 lane seats sat 11 h on the OpenRouter day cap
    by_key = {}
    for x in seats:
        by_key.setdefault(x.get('key'), []).append(x)
    for key, xs in sorted(by_key.items(), key=lambda kv: str(kv[0])):
        # a seat that moved to another key still carries the note of the key it left: only a seat still ON the model its note
        # names tells us about THIS key (11-11: 7 seats on Vercel read as Vercel day-capped when they held an OC key's cap).
        # The table's own cooling_until (OC-SEATS-MOVE) is read for the seat as it stands, so a parked seat with no line is seen.
        # DAY-CAP-RULE (the admin 12-08, after the fleet lost the stealth model on OpenRouter): a key's day cap is made by
        # its seats on a route a day cap can bind (tools/day_cap.py: on OpenRouter its ':free' ids) and only those must be
        # silent - a stealth seat's hold or silence never caps the key, and its calls never hide its ':free' seats' cap.
        capped_xs = [x for x in xs if DC.day_capped(x.get('provider') or DC.key_provider(key), x.get('model'))]
        held = [x for x in capped_xs if (seat_hold(x, t_now) or 0) - t_now >= DAY_CAP_S]
        if key and held and not any(x.get('calls10') for x in capped_xs):
            until = max(seat_hold(x, t_now) for x in held)
            # 11-11 (engine's OC-SEATS-MOVE rule; the admin: "never park on a cap ... never wait for the reset"): the key's
            # seats move NOW - roster.uncap takes the SAME key's models of no day limit first, then another held key with
            # room. 11-10's WAIT line is gone: it left 63 OpenCode seats on keys cooling to 00:00Z with 1 working.
            _hm = sorted({str(x.get('model')) for x in held if x.get('model')})
            out.append(('D8', 'roster.uncap', {'key': key, 'why': 'DAY_CAP to %sZ' % now_iso(until)[5:16], 'models': _hm},
                        'DAY_CAP_MOVE %s: %d of %d seats held to %sZ%s, none called in 10 min; roster.uncap moves them now' % (
                            key, len(held), len(xs), now_iso(until)[5:16],
                            # MODEL-HOLD (11-12, engine 06:46Z): the line names the MODELS, so the roster holds those and
                            # never the whole key; a model's fault or cap is not its key's day.
                            (' (%s)' % ' '.join(_hm)) if _hm else '')))
    # D9 ROOM_LEFT (11-11, the admin: "use the entire keys and full power ... till they all really hit the rate limits"): a key
    # that still has room in its measured day while seats wait idle is a fault the doctor NAMES (no restart: the runner's own
    # seat order puts the next start on the key under its count - key_seats/seat_caps - so a restart would only start every seat
    # at once, which is the thing the admin asked us to stop doing).
    counts, learned = days if days is not None else key_day_counts()
    waiting = [x for x in seats if x.get('state') == 'waiting' and not x.get('dead') and not x.get('note')]
    # START-WALL follow-up (11-11, engine's DM): ROOM_LEFT reads the key's REAL 429. A seat on the key held by a provider
    # day cap (RATE, and the note names the model the seat still runs) means the key has no room left, whatever the learned
    # day still shows - OC_KEY_A1 at 1329/3038 at 16:00Z was named "room left" while every seat on it was day-capped.
    real_capped = set()
    for x in seats:
        note = x.get('note')
        if not x.get('key') or ended_how(note) != 'RATE':
            continue
        if (note_model(note) or x.get('model')) != x.get('model'):   # a note from the model it left says nothing of this key
            continue
        if not DC.day_capped(x.get('provider') or DC.key_provider(x.get('key')), x.get('model')):
            continue                                     # DAY-CAP-RULE: a stealth route's rate rest never spends the key's day
        if (free_at(note, t_now) or 0) > t_now:
            real_capped.add(x.get('key'))
    for key, day in sorted(learned.items()):
        if not day or key not in counts:                 # no sample of that key today: nothing measured, nothing to name
            continue
        if key in real_capped:                           # the key's own 429 says it is spent today: never "room left"
            continue
        n = counts.get(key) or 0
        if n >= day or n >= 0.9 * day:
            continue
        mine = [x for x in waiting if key in (roster_keys_of(roster, x.get('runner')) or ())]
        if len(mine) >= 2:
            out.append(('D9', None, {}, 'ROOM_LEFT %s: %d of its %d learned calls today (%d %%), %d idle seat(s) on a runner '
                        'that holds it; the next start goes there' % (key, n, day, 100 * n // day, len(mine))))
    rated = [x for x in seats if ended_how(x.get('note')) == 'RATE']
    calling = sum(1 for x in seats if x.get('calls10'))
    capped = bool(seats) and len(rated) * 4 >= len(seats) * 3 and calling == 0
    if capped:
        ends = sorted(t for t in (free_at(x.get('note'), t_now) for x in rated) if t)
        end = ends[len(ends) // 2] if ends else None                     # the median end: most seats are back by then
        st['capped_until'] = end
        out.append(('D4', None, {}, 'WAIT: every provider is at its limit (%d of %d seats); the seats cool and come back by themselves%s' % (
            len(rated), len(seats), (' about %s' % now_iso(end)[11:16] + 'Z') if end else '')))
    elif st.get('capped_until') and calling >= 3:
        st['capped_until'] = None
    end = st.get('capped_until')
    if end and t_now > end + 1200 and calling < 3:
        out.append(('D5', 'window.restart', {'runners': ','.join(KEPT)}, 'NOT_BACK: %d seats call 20 min after the limits ended (%sZ)' % (calling, now_iso(end)[11:16])))
    pub = epoch(((f.get('kit') or {}).get('last_publish') or {}).get('at'))
    for r in KEPT:
        w = ((f.get('windows') or {}).get('runners') or {}).get(r) or {}
        live = [g for g in w.get('github') or [] if g.get('status') == 'in_progress']
        started = epoch(live[0].get('created')) if live else None
        why = (f.get('kit_changes') or {}).get(r, 'behind') if f.get('kit_changes') is not None else 'behind'
        if pub and started and started < pub and not capped and why and t_now - pub >= KIT_SETTLE_S \
                and not int(w.get('working') or 0):                             # KIT-LIVE (11-11): never a runner with a seat mid-card
            # '_once': the gap is per kit (11-02 23:5xZ): a NEW kit restarts the window at once; the same kit never twice in GAP
            out.append(('D3', 'window.restart', {'runners': r, '_once': 'kit %d' % pub}, 'KIT_BEHIND: runner %s started %sZ, before the kit of %sZ (%s; %s working)' % (
                r, now_iso(started)[11:16], now_iso(pub)[11:16], why, w.get('working') or 0)))
    out = batch_d3(out)
    # D7 IDLE_WITH_CARDS (11-06, engine): seats that wait beside cards nobody takes are a wake fault, not a lack of work.
    # A restart starts every seat of the window (each takes a card at its start); a cooling seat is not counted.
    rating, trials = EM.card_rating(), EM.trial_models()
    for r in KEPT:
        w = ((f.get('windows') or {}).get('runners') or {}).get(r) or {}
        if w.get('state') != 'running':
            continue
        stuck = [x for x in ((w.get('queue') or {}).get('stranded') or [])
                 if x.get('severity') != 'blocked' and float(x.get('minutes') or 0) >= 30]
        # IDLE_WITH_CARDS fix (11-12): a seat held to a time in the TABLE (`cooling_until`) is not idle. Before, only its
        # note was read, so 2-5 cooling seats counted as idle and D7 restarted a window that was waiting on a provider cap.
        idle = [x for x in seats if str(x.get('runner')) == str(r) and x.get('state') == 'waiting' and not x.get('dead')
                and not (free_at(x.get('note'), t_now) or 0) > t_now
                and not (seat_hold(x, t_now) or 0) > t_now]
        if not stuck or len(idle) < 2:
            continue
        kinds = sorted({str(x.get('kind') or '') for x in stuck} - {''})
        # a card NO waiting seat may take (a kind their models' rating skips; NO-LIMITED-RULE 11-13 retired the limited-model
        # refusal) is not a wake fault: a restart starts the same seats and cannot take it, while the runner's own unstrand
        # path needs the window to end and the card to move.
        # A [master] card is left alone: the seat rows carry no tier, so "nobody may take it" is not provable here.
        if kinds and 'master' not in kinds and not any(
                EM.seat_may_take(k, x.get('model') or '', '', rating, trials) for k in kinds for x in idle):
            out.append(('D7', None, {}, 'IDLE_WITH_CARDS: runner %s has %d waiting seat(s) beside %d card(s) no seat took for '
                        '30+ min, and no waiting seat may take its kind (%s): a restart cannot help - the card needs a runner '
                        'with a seat that takes it' % (r, len(idle), len(stuck), ', '.join(kinds))))
            continue
        out.append(('D7', 'window.restart', {'runners': r}, 'IDLE_WITH_CARDS: runner %s has %d waiting seats beside %d card(s) '
                    'no seat took for 30+ min (oldest %d min)' % (r, len(idle), len(stuck),
                                                                  max(float(x.get('minutes') or 0) for x in stuck))))
    # D10 FLEET_DOWN (11-11, engine from atlas's read): fewer than 20 % of the seats called in 10 min while cards are open is
    # a fleet-down line that NAMES the cause (a day cap, the kit, the cards) - at 15:0xZ the doctor logged 'OK nothing for the
    # doctor: 5 of 111 seats called in 10 min' through a whole ruined hour. It acts by verb only where a verb helps.
    def _open_n(w):
        q = (w or {}).get('queue') or {}
        try:
            return int(q.get('open') or 0) if isinstance(q, dict) else 0
        except (TypeError, ValueError):
            return 0
    opens = sum(_open_n((((f.get('windows') or {}).get('runners') or {}).get(r))) for r in KEPT)
    share_calling = (calling / float(len(seats))) if seats else 1.0
    if seats and opens > 0 and share_calling < 0.2 and not capped:
        behind = [r for r in KEPT if pub and ((f.get('kit_changes') or {}).get(r))]
        cooled = sum(1 for x in seats if (free_at(x.get('note'), t_now) or 0) > t_now)
        if behind:
            cause, verb, args = ('the kit (runner %s started before the kit of %sZ)' % (','.join(behind), now_iso(pub)[11:16]),
                                 'window.restart', {'runners': ','.join(behind), '_once': 'fleetdown %d' % (pub or 0)})
        elif cooled and cooled * 4 >= len(seats) * 3:
            cause, verb, args = ('%d of %d seats are cooling on a provider limit' % (cooled, len(seats)), None, {})
        else:
            cause, verb, args = ('the cards (%d open, none reaching the seats)' % opens, 'cards.refill', {})
        out.append(('D10', verb, args, 'FLEET-DOWN: %d of %d seats called in 10 min (%.0f %%) with %d card(s) open: %s' % (
            calling, len(seats), 100 * share_calling, opens, cause)))
    return out


def may(rule, target, st, t_now):
    last = (st.get('last') or {}).get('%s|%s' % (rule, target))
    return last is None or t_now - last >= GAP.get(rule, 3600)


def note(line):
    os.makedirs(HOME, exist_ok=True)
    with open(LOG, 'a', encoding='utf-8') as fh:
        fh.write('%s %s\n' % (now_iso(), line))


def top_id(path, prefix):
    """the highest <prefix><n> number among the shared ledger's ids, 0 when none. LEDGER-IDS (11-12, site): the id was the
    line count + 1, so a removed line made the next id repeat an older one, and leader_deck folds the rows by id: the new
    row would overwrite the old one."""
    top = 0
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            for line in f:
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                rid = str(d.get('id') or '') if isinstance(d, dict) else ''
                if rid.startswith(prefix) and rid[len(prefix):].isdigit():
                    top = max(top, int(rid[len(prefix):]))
    except OSError:
        pass
    return top


def ledger(what):
    n = top_id(LEDGER, 'DR')
    with open(LEDGER, 'a', encoding='utf-8') as fh:
        fh.write(json.dumps({'id': 'DR%d' % (n + 1), 'ts': now_iso(), 'what': what, 'status': 'applied'}) + '\n')


D3_BATCH = 4      # runners restarted onto a new kit in one call


def batch_d3(out, size=None):
    """the D3 findings of one check in calls of up to D3_BATCH runners each. 11-07 01:3xZ (engine): one window.restart per behind
    runner ran one after another (R10, one leader_restart at a time), each waiting up to 35 min for a quiet window, so a kit
    reached the 12 windows over hours; leader_restart drains every runner it is given in one pass. Never all 12 at once: a
    drain takes no new card for up to 20 min, and the fleet keeps most seats at work while a batch drains."""
    size = size or D3_BATCH
    d3 = [x for x in out if x[0] == 'D3']
    if len(d3) < 2:
        return out
    rest = [x for x in out if x[0] != 'D3']
    merged = []
    for i in range(0, len(d3), size):
        part = d3[i:i + size]
        rs = ','.join(x[2]['runners'] for x in part)
        merged.append(('D3', 'window.restart', {'runners': rs, '_once': '%s r%s' % (part[0][2].get('_once', ''), rs)},
                       '; '.join(x[3] for x in part)))
    return rest + merged


def act(findings, st, t_now, run, dry=False):
    """run each finding's verb within its rule's gap; a reseat is followed by kit.publish. -> [result lines]"""
    lines, published, busy = [], False, set()
    for rule, verb, args, words in findings:
        if verb in busy:                    # 11-03: each refused call read the whole fleet (~90 s): 9 behind runners made a 38-min cycle
            lines.append('WAIT  %s: %s is busy this cycle; again next cycle' % (words, verb))
            continue
        target = '%s %s' % (verb, json.dumps({k: v for k, v in args.items() if k != 'why'}, sort_keys=True)) if verb else words
        args = {k: v for k, v in args.items() if not k.startswith('_')}          # '_once' marks the gap's key, never a verb arg
        if verb is None:
            lines.append(('WAIT  ' if rule in ('D4', 'D8') else 'LEADER ') + words)
            continue
        if not may(rule, target, st, t_now):
            lines.append('HELD  %s (%s acted on this less than %d min ago)' % (words, rule, GAP[rule] // 60))
            continue
        if dry:
            lines.append('WOULD %s -> fleet_ctl run %s %s' % (words, verb, ' '.join('%s=%s' % kv for kv in sorted(args.items()) if kv[0] != 'why')))
            continue
        r = run(verb, args)
        why = str(r.get('refused') or '')
        if not r.get('ok') and re.match(r'R(8|10|11):', why):        # busy (one instance, one job, a landing): try again next cycle
            lines.append('WAIT  %s: %s; again next cycle' % (words, why[:160]))
            busy.add(verb)
            continue
        st.setdefault('last', {})['%s|%s' % (rule, target)] = t_now
        if r.get('ok'):
            lines.append('FIXED %s -> %s: %s' % (words, verb, str(r.get('output') or r.get('job') or 'ok').strip().splitlines()[-1][:160]))
            ledger('fleet_doctor %s: %s -> %s' % (rule, words, verb))
            if verb in ('roster.reseat', 'roster.uncap'):
                if 'STUCK' in str(r.get('output')):
                    lines.append('LEADER %s left seats with nothing to move to: give them new seats (python tools/roster_top5.py --show)' % words)
                if not published:
                    p = run('kit.publish', {})
                    published = True
                    lines.append(('FIXED kit published: %s' % str(p.get('output', '')).strip().splitlines()[-1][:120]) if p.get('ok')
                                 else 'LEADER kit.publish refused after the reseat: %s' % (p.get('refused') or p.get('output', ''))[:200])
        else:
            lines.append('LEADER %s: fleet_ctl %s refused: %s' % (words, verb, str(r.get('refused') or r.get('output') or '')[:220]))
    return lines


def git(*args):
    import subprocess
    r = subprocess.run(['git'] + list(args), cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=60,
                       **({'creationflags': 0x08000000} if os.name == 'nt' else {}))
    return r.stdout if r.returncode == 0 else ''


def window_runs(path):
    """False for a kit file no window runs: a test (test_*.py), a document (.md), a retired file, or the GitHub workflow
    mirrors (compute/fleet_kit/xxxxx/repo/: GitHub reads the installed copy, never the kit). 11-06: the test-only commit
    bdae4119 (test_run_room_room.py) made every window KIT_BEHIND and the doctor restarted r1 23 minutes into its window."""
    p = str(path).replace('\\', '/')
    b = p.rsplit('/', 1)[-1]
    return not (b.startswith('test_') or b.endswith('.md') or '/retired/' in p or '/xxxxx/repo/' in p)


def kit_changes(f, roster_rel='compute/fleet_kit/room_lane/ai_fleet.json'):
    """{runner: why its window needs the new kit, '' when nothing it runs changed} - from git: the kit files changed since the
    window started; only the roster changed -> only the runners whose seats changed"""
    out = {}
    for r in KEPT:
        w = ((f.get('windows') or {}).get('runners') or {}).get(r) or {}
        live = [g for g in w.get('github') or [] if g.get('status') == 'in_progress']
        if not live:
            continue
        since = live[0].get('created')
        files = sorted(set(x for x in git('log', '--since=' + since, '--name-only', '--format=', 'HEAD', '--', 'compute/fleet_kit').split()
                           if x and window_runs(x)))
        if not files:
            out[r] = ''
            continue
        if files != [roster_rel]:
            out[r] = 'kit files changed: %s' % ', '.join(os.path.basename(x) for x in files[:3])
            continue
        old = git('rev-list', '-1', '--before=' + since, 'HEAD', '--', roster_rel).strip()
        try:
            was = json.loads(git('show', '%s:%s' % (old, roster_rel)) or '{}') if old else {}
        except ValueError:
            was = {}
        now = load(os.path.join(ROOT, roster_rel), {})
        same = json.dumps((was.get('runners') or {}).get(r), sort_keys=True) == json.dumps((now.get('runners') or {}).get(r), sort_keys=True)
        out[r] = '' if same else 'its seats changed in the roster'
    return out


def gather():
    import fleet_ctl as C
    import fleet_seats as S
    f = C.status()
    t = time.time()
    tabs = S.read_tables()                    # 11-06: read once, side by side (these were two reads in a row, 43-80 s each)
    rows = S.seat_rows(tabs, t)
    for x in rows:                                                    # calls in 30 min too: D2 never moves a model that just worked
        for a in ((tabs.get(x['runner']) or {}).get('agents') or []):
            if a.get('agent') == x['agent']:
                x['calls30'] = S.calls_in(a, t, 1800)
    roster = load(os.path.join(C.ROSTER_DIR, C.LIVE_ROSTER), {})
    f['kit_changes'] = kit_changes(f)
    return f, rows, roster


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    dry = '--dry' in argv
    import fleet_ctl as C
    rules = load(RULES, None)
    if rules is None:
        rules = DEFAULT_RULES
        os.makedirs(HOME, exist_ok=True)
        json.dump(rules, open(RULES, 'w', encoding='utf-8'), indent=1)
    st = load(STATE, {})
    t_now = time.time()
    f, seats, roster = gather()
    lines = act(diagnose(f, seats, roster, rules, st, t_now), st, t_now, C.run, dry)
    if not lines:
        lines = ['OK    nothing for the doctor: %d of %d seats called in 10 min' % (sum(1 for x in seats if x.get('calls10')), len(seats))]
    for ln in lines:
        print(ln)
        if not dry:
            note(ln)
    if not dry:
        st['at'] = now_iso(t_now)
        st['lines'] = lines
        json.dump(st, open(STATE, 'w', encoding='utf-8'), indent=1)
    return 0


def selftest():
    global LEDGER, LOG                  # SELFTEST-LEAK (11-12): ledger() wrote its test rows into the live
    import tempfile                     # OPTIMIZATIONS.jsonl, 216 of them by 11-12; they go to the selftest's own dir
    _d = tempfile.mkdtemp(prefix='fleet_doctor_')
    LEDGER, LOG = os.path.join(_d, 'OPTIMIZATIONS.jsonl'), os.path.join(_d, 'doctor.log')
    ok = 0
    t0 = epoch('2026-11-02T23:30:00')
    assert ended_how('RATE opencode-go/beam-free: 429') == 'RATE' and ended_how('DEAD x: The session') == 'DEAD' and ended_how('ok') == ''; ok += 1
    assert free_at('silent 429 on a probe, cooling until 00:00Z', t0) == epoch('2026-11-03T00:00:00') and free_at('retry-after 600', t0) == t0 + 600; ok += 1
    seat = lambda m, k, note, c=0: {'model': m, 'key': k, 'note': note, 'calls10': c, 'calls30': c}
    roster = {'runners': {'0': [{'key': 'V', 'model': 'b', 'fallback': []}], '1': [], '2': []}}
    capped = [seat('g', 'OC1', 'RATE g: cooling until 00:00Z')] * 7 + [seat('d', 'OC2', 'RATE d: retry-after 600'), seat('x', 'NV', 'DEAD x: no'), seat('x', 'NV', 'DEAD x: no')]
    f = {'kit': {'last_publish': {'at': '2026-11-02T23:16:46Z'}},
         'windows': {'runners': {'0': {'working': 0, 'github': [{'status': 'in_progress', 'created': '2026-11-02T20:41:39Z'}]},
                                 '1': {'working': 9, 'github': [{'status': 'in_progress', 'created': '2026-11-02T23:20:00Z'}]}}}}
    st = {}
    d = diagnose(f, capped, roster, {'never_keys': {'V': 'tripwire'}}, st, t0)
    rules = [x[0] for x in d]
    assert rules[0] == 'D1' and d[0][2]['key'] == 'V'; ok += 1                                   # a never-key in the roster is moved
    assert 'D2' in rules and [x for x in d if x[0] == 'D2'][0][2] == {'key': 'NV', 'model': 'x', 'why': 'DEAD on 2 seats'}; ok += 1
    assert 'D4' in rules and st['capped_until'] == epoch('2026-11-03T00:00:00'); ok += 1         # all capped: wait for the median end
    assert not [x for x in d if x[0] == 'D3']; ok += 1                                         # every provider capped: no restart yet
    d3 = diagnose(f, [seat('g', 'OC1', '', 2)] * 4, roster, {}, {}, t0)
    assert [x[2]['runners'] for x in d3 if x[0] == 'D3'] == ['0']; ok += 1                       # answering again: r0 (before the kit) restarts; r1 started after it
    # KIT-LIVE item 2 (11-11): a runner with a seat MID-CARD is never restarted for a kit; it takes the kit between cards
    busy = dict(f, windows={'runners': {'0': {'working': 5, 'github': [{'status': 'in_progress', 'created': '2026-11-02T20:41:39Z'}]}}})
    d3b = diagnose(busy, [seat('g', 'OC1', '', 2)] * 4, roster, {}, {}, t0)
    assert not [x for x in d3b if x[0] == 'D3']; ok += 1
    d5 = diagnose(f, [seat('g', 'OC1', 'working', 0)] * 2 + [seat('g', 'OC1', '', 1)], roster, {}, {'capped_until': t0 - 1300}, t0)
    assert any(x[0] == 'D5' for x in d5); ok += 1                                               # limits ended 20+ min ago, 1 seat calls: restart
    # D9 FLEET_DOWN (11-11): 5 of 111 seats calling in 10 min with cards open is a named line, never "nothing for the doctor"
    f9 = dict(f, windows={'runners': {'0': {'working': 5, 'queue': {'open': 40}}}},
              kit_changes={'0': 'its seats changed in the roster'})
    d9 = diagnose(f9, [seat('g', 'OC1', '', 1)] * 5 + [seat('g', 'OC1', '', 0)] * 106, roster, {}, {}, t0)
    line9 = [x for x in d9 if x[0] == 'D10']
    assert line9 and 'FLEET-DOWN' in line9[0][3] and 'the kit' in line9[0][3] and line9[0][1] == 'window.restart'; ok += 1
    d9b = diagnose(dict(f9, windows={'runners': {'0': {'working': 5, 'queue': {'open': 0}}}}),
                   [seat('g', 'OC1', '', 1)] * 5 + [seat('g', 'OC1', '', 0)] * 106, roster, {}, {}, t0)
    assert not [x for x in d9b if x[0] == 'D10']; ok += 1                                       # no card open: not a fleet-down
    calls = []
    run = lambda v, a: (calls.append(v), {'ok': True, 'output': 'MOVE r0 slot 1\npushed abc'})[1]
    st2 = {}
    out = act(d, st2, t0, run)
    assert calls[:2] == ['roster.reseat', 'kit.publish'] and calls.count('kit.publish') == 1, calls; ok += 1   # one publish after the reseats
    assert any(x.startswith('WAIT') for x in out) and any(x.startswith('FIXED') for x in out); ok += 1
    calls.clear()
    out2 = act(d, st2, t0 + 60, run)
    assert 'roster.reseat' not in calls and any(x.startswith('HELD') for x in out2); ok += 1           # the gap holds a second try
    d6 = diagnose(dict(f, kit_changes={'0': 'its seats changed in the roster', '1': ''}), [seat('g', 'OC1', '', 2)] * 4, roster, {}, {}, t0)
    assert [x[2]['runners'] for x in d6 if x[0] == 'D3'] == ['0']; ok += 1                       # a runner whose kit did not change keeps its window
    busy = lambda v, a: {'ok': False, 'refused': 'R10: leader_restart.py already running (pid 1): wait for it to end'}
    st3 = {}
    out3 = act([('D3', 'window.restart', {'runners': '2'}, 'KIT_BEHIND r2')], st3, t0, busy)
    assert out3[0].startswith('WAIT') and not st3.get('last'); ok += 1                         # busy is a retry, not a leader row
    tried = []
    busy2 = lambda v, a: (tried.append(a), busy(v, a))[1]
    out3b = act([('D3', 'window.restart', {'runners': r}, 'KIT_BEHIND r%s' % r) for r in '123'], {}, t0, busy2)
    assert len(tried) == 1 and all(x.startswith('WAIT') for x in out3b), (tried, out3b); ok += 1   # one busy refusal ends the verb this cycle
    seen = []
    rec = lambda v, a: (seen.append(a), {'ok': True, 'output': 'started'})[1]
    st4 = {}
    k1 = [('D3', 'window.restart', {'runners': '2', '_once': 'kit 1'}, 'KIT_BEHIND r2')]
    act(k1, st4, t0, rec)
    held = act(k1, st4, t0 + 60, rec)
    act([('D3', 'window.restart', {'runners': '2', '_once': 'kit 2'}, 'KIT_BEHIND r2')], st4, t0 + 120, rec)
    assert seen == [{'runners': '2'}, {'runners': '2'}] and held[0].startswith('HELD'); ok += 1   # once per kit: a new kit at once, never '_once' to the verb
    # 11-06: a test, a document, a retired file or a workflow mirror never makes a window KIT_BEHIND; the code it runs does
    assert not any(window_runs(x) for x in ('compute/fleet_kit/room_lane/test_run_room_room.py', 'compute/fleet_kit/ROOMS.md',
                                             'compute/fleet_kit/room_lane/retired/roster_fix.json',
                                             'compute/fleet_kit/xxxxx/repo/.github/workflows/agentfleet.yml'))
    assert all(window_runs(x) for x in ('compute/fleet_kit/room_lane/room_swap.py', 'compute/fleet_kit/engine_mcp.py',
                                         'compute/fleet_kit/room_lane/ai_fleet.json')); ok += 1
    # D7 (11-06): waiting seats beside a 30-min stranded card restart that window; a cooling seat, a fresh card, one seat, a
    # blocked card or a window not running do not (the plant: the doctor before D7 saw nothing here)
    f7 = {'windows': {'runners': {'4': {'state': 'running', 'queue': {'stranded': [{'task': 'PJ1', 'minutes': 93.2, 'severity': 'error'}]}},
                                  '5': {'state': 'running', 'queue': {'stranded': [{'task': 'PJ2', 'minutes': 12, 'severity': 'stranded'}]}},
                                  '6': {'state': 'running', 'queue': {'stranded': [{'task': 'PJ3', 'minutes': 99, 'severity': 'blocked'}]}},
                                  '7': {'state': 'done', 'queue': {'stranded': [{'task': 'PJ4', 'minutes': 99, 'severity': 'error'}]}},
                                  '8': {'state': 'running', 'queue': {'stranded': [{'task': 'PJ5', 'minutes': 99, 'severity': 'error'}]}}}}}
    s7 = ([{'runner': r, 'state': 'waiting', 'note': '10:53:06Z end: rc 0, 17.7 s'} for r in ('4', '4', '5', '5', '6', '6', '7', '7')]
          + [{'runner': '8', 'state': 'waiting', 'note': 'RATE x: cooling until 23:59Z'}] * 2 + [{'runner': '8', 'state': 'waiting', 'note': ''}])
    d7 = [x for x in diagnose(f7, s7, roster, {}, {}, t0) if x[0] == 'D7']
    assert [x[2] for x in d7] == [{'runners': '4'}] and 'IDLE_WITH_CARDS: runner 4 has 2 waiting seats' in d7[0][3], d7; ok += 1
    # IDLE_WITH_CARDS fix (11-12): a seat held in the table (`cooling_until`, no note) is not idle - before, 2-5 cooling
    # seats counted and D7 restarted a window that was waiting on a provider cap; and a card NO waiting seat may take is a
    # LEADER line, not a restart. NO-LIMITED-RULE (11-13): a capped model takes a kill card now, so the plant pins the rating
    # skip - the one refusal a seat's model can still carry.
    f7b = {'windows': {'runners': {
        '9': {'state': 'running', 'queue': {'stranded': [{'task': 'PJ9', 'minutes': 95, 'severity': 'error', 'kind': 'kill'}]}},
        '10': {'state': 'running', 'queue': {'stranded': [{'task': 'PJ10', 'minutes': 95, 'severity': 'error', 'kind': 'kill'}]}}}}}
    s7b = ([{'runner': '9', 'state': 'waiting', 'note': '', 'cooling_until': '23:59Z', 'model': 'gemini-3.6-flash'}] * 2
           + [{'runner': '10', 'state': 'waiting', 'note': '', 'model': 'google/gemma-4-26b-a4b-it:free'}] * 2)
    _keep_r = dict(EM._RATING)
    try:
        EM._RATING.update(v={'skip': {'google/gemma-4-26b-a4b-it:free': ['kill']}}, trials={}, all_kinds=[], at=time.time())
        d7b = [x for x in diagnose(f7b, s7b, roster, {}, {}, t0) if x[0] == 'D7']
    finally:
        EM._RATING.clear()
        EM._RATING.update(_keep_r)
    assert len(d7b) == 1 and d7b[0][1] is None and 'no waiting seat may take its kind (kill)' in d7b[0][3], d7b; ok += 1
    # D9 ROOM_LEFT (11-11): a key with room in its MEASURED day beside idle seats on a runner that holds it is named; a key at
    # its day, or one with no sample today, is not (the plant: no D9 before this rule, and a fake 0-call day named every key)
    r9 = {'runners': {'2': [{'key': 'OC_KEY_A2'}]}}
    s9 = [{'runner': '2', 'state': 'waiting', 'note': '', 'key': 'OC_KEY_A1'} for _ in range(2)]
    d9 = [x for x in diagnose({}, s9, r9, {}, {}, t0, days=({'OC_KEY_A2': 50}, {'OC_KEY_A2': 3000})) if x[0] == 'D9']
    assert len(d9) == 1 and 'ROOM_LEFT OC_KEY_A2: 50 of its 3000' in d9[0][3] and '2 idle seat(s)' in d9[0][3], d9
    assert not [x for x in diagnose({}, s9, r9, {}, {}, t0, days=({'OC_KEY_A2': 2950}, {'OC_KEY_A2': 3000})) if x[0] == 'D9']
    assert not [x for x in diagnose({}, s9, r9, {}, {}, t0, days=({}, {'OC_KEY_A2': 3000})) if x[0] == 'D9']
    # START-WALL follow-up (11-11): the key's REAL 429 beats the learned day's "room" - OC_KEY_A2 at 50/3000 is not room
    # left while a seat on it is held to a provider day cap (the plant: remove the real_capped read and this line comes back)
    s9b = s9 + [{'runner': '2', 'state': 'cooling', 'key': 'OC_KEY_A2', 'model': 'opencode-go/beam-free',
                 'note': '15:15 RATE opencode-go/beam-free: capped by the provider day, cooling until 11-12 00:00Z'}]
    assert not [x for x in diagnose({}, s9b, r9, {}, {}, t0, days=({'OC_KEY_A2': 50}, {'OC_KEY_A2': 3000})) if x[0] == 'D9']
    ok += 1
    # OC-SEATS-MOVE (11-11): a key held to its day reset is an ACTION now, not a WAIT line - roster.uncap key=K moves its
    # seats at once (the same key's models of no day limit first). The plant: with the old WAIT line the verb is None.
    s8 = [{'runner': '2', 'state': 'waiting', 'key': 'OC_KEY_A2', 'model': 'opencode-go/longcat-2.5-free',
           'note': '15:15 RATE opencode-go/longcat-2.5-free: capped by the provider day, cooling until 11-12 00:00Z'}]
    d8 = [x for x in diagnose({}, s8, r9, {}, {}, t0) if x[0] == 'D8']
    assert len(d8) == 1 and d8[0][1] == 'roster.uncap' and d8[0][2].get('key') == 'OC_KEY_A2', d8
    ok += 1
    # KIT_SETTLE (11-06): a kit 5 minutes old restarts nothing yet; the same kit 11 minutes old restarts the window behind it
    fk = {'kit': {'last_publish': {'at': '2026-11-02T23:25:00Z'}},
          'windows': {'runners': {'0': {'working': 0, 'github': [{'status': 'in_progress', 'created': '2026-11-02T20:41:39Z'}]}}}}
    early = [x for x in diagnose(fk, [seat('g', 'OC1', '', 2)] * 4, roster, {}, {}, t0) if x[0] == 'D3']
    late = [x for x in diagnose(fk, [seat('g', 'OC1', '', 2)] * 4, roster, {}, {}, t0 + 360) if x[0] == 'D3']
    assert early == [] and [x[2]['runners'] for x in late] == ['0'], (early, late); ok += 1
    # D3 batches (11-07): 7 behind runners -> two calls of 4 and 3 (one restart pass drains each batch together); one stays one
    f3 = [('D1', 'x', {}, 'a')] + [('D3', 'window.restart', {'runners': r, '_once': 'kit 5'}, 'KIT_BEHIND r' + r) for r in '0123456']
    b3 = batch_d3(f3)
    assert [x[2]['runners'] for x in b3 if x[0] == 'D3'] == ['0,1,2,3', '4,5,6'] and b3[0][0] == 'D1' and batch_d3(f3[:2]) == f3[:2], b3; ok += 1
    assert os.path.getsize(os.path.join(_d, 'OPTIMIZATIONS.jsonl')) > 0; ok += 1
    _keep, LEDGER = LEDGER, os.path.join(_d, 'ids.jsonl')         # LEDGER-IDS: the next id follows the highest, not the count
    open(LEDGER, 'w', encoding='utf-8').write(''.join(json.dumps({'id': i}) + chr(10) for i in ('DR7', 'O001', 'OR3', 'DR2')))
    ledger('plant')
    assert json.loads(open(LEDGER, encoding='utf-8').read().splitlines()[-1])['id'] == 'DR8'; ok += 1     # the count says DR5
    LEDGER = _keep                # the test rows went to the temp ledger
    print('fleet_doctor selftest: %d checks ok' % ok)   # KIT-LIVE: a fixed denominator went stale with every added check
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
