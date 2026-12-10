#!/usr/bin/env python3
"""fleet_hour.py - the leader's hourly look at the free fleet (engine, 2026-11-04).

The admin, 11-04: "you ... dont keep eye on them". master_builds/FLEET_PLAN_1104.md section 4: one block, read at every wake,
that says whether the seats work, whether each key's day lasts, and whether the cards produce anything that is USED.

    python tools/fleet_hour.py [--day 2026-11-04] [--json]
    python tools/fleet_hour.py --selftest

What it reads (nothing new is collected):
  seats now     the kept runners' live tables (fleet_seats.read_tables): a seat works when it made a call in 10 minutes
  calls by key  proving_day.jsonl (one sample a cycle, each seat's call times): the distinct call times of the day per key
  cards         card_rating.collect (closed and passed by kind, today)
  landed        today's 'Land PJ...' commits; USED = a card id named in any other commit of the day (a switch, a study step)
Flags:
  SILENT  a seat with no call in 10 minutes on a running window
  KEY     an OpenCode key whose day (room_runner.KEY_DAY) runs out before 23:00Z at the last hour's rate
  CUT     a card kind with 10 or more closed today and nothing landed or used
"""
import datetime
import json
import os
import re
import subprocess
import sys
import time

import gh_down   # __ROOMS_GONE__: the one switch that says GitHub is off

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit'))
sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane'))
SAMPLES = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'proving_day.jsonl')
CUT_MIN = 10
CTL_LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'fleet_ctl.log')
JOB_HOURS = 3
KEY_END_HOUR = 23
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}


def day_bounds(day):
    t0 = datetime.datetime.strptime(day, '%Y-%m-%d').replace(tzinfo=datetime.timezone.utc).timestamp()
    return t0, t0 + 86400


def key_day():
    try:
        import room_runner as RR
        return dict(RR.KEY_DAY)
    except Exception:                                         # noqa: BLE001 (the kit not importable here: no day budget known)
        return {}


def calls_by_key(samples, t0, t1):
    """{key: sorted distinct call times in [t0, t1)} from the samples' seats (a call seen in several samples counts once)"""
    out = {}
    for row in samples:
        for tab in (row.get('runners') or {}).values():
            for s in tab.get('seats') or []:
                k = s.get('key') or '?'
                for c in s.get('calls') or []:
                    if t0 <= c < t1:
                        out.setdefault(k, set()).add(int(c))
    return {k: sorted(v) for k, v in out.items()}


def key_lines(calls, now, budgets, oc_prefix='OC_KEY'):
    """[{key, today, last_hour, budget, runs_out}] ; runs_out is the UTC hour the budget ends at the last hour's rate (None: lasts)"""
    lines = []
    for k, ts in sorted(calls.items()):
        hour = sum(1 for c in ts if now - c < 3600)
        budget = budgets.get('opencode') if k.startswith(oc_prefix) else None
        runs_out = None
        if budget and hour > 0:
            left = max(0, budget - len(ts))
            end = now + left / hour * 3600.0
            day_end = (now // 86400) * 86400 + KEY_END_HOUR * 3600
            if end < day_end:
                runs_out = time.strftime('%H:%MZ', time.gmtime(end))
        idle = time.strftime('%H:%MZ', time.gmtime(ts[-1])) if ts and hour == 0 else None     # 11-04: a capped key read 'lasts the day'
        lines.append({'key': k, 'today': len(ts), 'last_hour': hour, 'budget': budget, 'runs_out': runs_out, 'idle_since': idle})
    return lines


def card_lines(rows, day):
    out = {}
    for r in rows:
        if not str(r.get('at') or '').startswith(day):
            continue
        k = out.setdefault(r.get('kind') or '?', {'closed': 0, 'passed': 0})
        k['closed'] += 1
        k['passed'] += 1 if r.get('pass') in (True, 'True', 'true', 1) else 0
    return out


def commits(day):
    t0, t1 = day_bounds(day)
    since, until = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0)), time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t1))
    r = subprocess.run(['git', '-C', ROOT, 'log', '--since', since, '--until', until, '--format=%s%n%b%x00'], capture_output=True,
                       text=True, encoding='utf-8', errors='replace', **NOWIN)
    return [c.strip() for c in (r.stdout or '').split('\x00') if c.strip()]


def landed_used(msgs, ids_kind):
    """({kind: landed ids}, {kind: used ids}): landed = named in a 'Land PJ' commit; used = named in any other commit"""
    landed, used = {}, {}
    for m in msgs:
        ids = set(re.findall(r'\b[A-Z]{2,4}\d{4,6}\b', m))
        target = landed if m.startswith('Land PJ') else used
        for i in ids:
            if i in ids_kind:
                target.setdefault(ids_kind[i], set()).add(i)
    return landed, used


def job_flags(lines, now, hours=JOB_HOURS):
    """a panel job that failed in the last `hours` and no later run of the same verb succeeded (11-04: the 21:18Z window
    restart failed at 21:20Z, kit.publish refused under R11, and nobody saw it for 27 minutes)"""
    last = {}
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if r.get('job') and r.get('result') in ('failed', 'done', 'ok'):
            last[r.get('verb')] = r
    out = []
    for verb, r in sorted(last.items()):
        try:
            t = datetime.datetime.strptime(r['at'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc).timestamp()
        except (KeyError, ValueError):
            continue
        if r['result'] == 'failed' and now - t <= hours * 3600:
            out.append('JOB %s FAILED at %s (job %s): read fleet_ctl_jobs/%s.log' % (verb, r['at'][11:16] + 'Z', r['job'], r['job']))
    return out


def open_cards():
    """{runner: [(id, title, room)]} of each runner's open cards: its queue file's tasks not yet closed (fleet_queue.read_all);
    {} when they cannot be read. 11-05: the queue file still lists a card for a while after its done row is written.
    11-12 (GOAL-S2): the card's room is kept: a runner in the research room cannot take a card queued for project, which is
    where 8 of the 14 open cards sat at 14:10Z while 11 seats worked (CARD-SEAT-FIT)."""
    try:
        import fleet_queue as FQ
        queues, _dones, _queued, closed = FQ.read_all([str(i) for i in range(12)])
        return {r: [(t['id'], str(t.get('title') or ''), str(t.get('room') or '')) for t in (v or {}).get('tasks') or []
                    if t.get('id') and t['id'] not in closed]
                for r, v in queues.items()}
    except Exception:                                       # noqa: BLE001
        return {}


def left_alone_rooms():
    """the rooms a window of another room never takes a card of: fleet_queue's own set (the ONE room wall), else the plain one"""
    try:
        import fleet_queue as FQ
        return set(getattr(FQ, 'LEFT_ALONE_ROOMS', ())) or {'canary', 'vision', 'walk_app'}
    except Exception:                      # noqa: BLE001 - the plain set keeps the check working without the module
        return {'canary', 'vision', 'walk_app'}


def takeable(cards, held, model, rating=None, trials=None, room=None):
    """the open cards a seat on `model` could take now: not held by a seat, in the seat's OWN room when one is named or in any
    other room that is not left alone, and engine_mcp.seat_may_take - the ONE rule the runner's next_task and the queue already
    read. 11-12 (engine 11:10Z): this kept its own copy of the by_limit half without the trials list, so a seat on a TRIAL
    model was counted waiting for cards beside a kill card it could take (r1/r3/r5 at 11:16Z, each HOLDING one open card);
    fleet_hour and the runner must answer the same question the same way. NO-LIMITED-RULE (11-13): that half is gone, so
    the only refusals left are a [master] card's tier and a kind the model's rating skips.
    ROOMS-NOT-A-WALL (11-13, engine_helper; Fable H5): GOAL-S2 11-12 made a card of another room not takeable. The runner does
    not (room_runner.queue_picks, the admin 10-21 "why cap our agents": a card of the window's own room first, then the oldest
    card of any other room while an agent is idle; only a left-alone room waits for its own window), and fit_lines already
    says so. With 62 project cards open on research windows this line counted 8 silent seats as waiting for cards."""
    import engine_mcp as EM
    rating = EM.card_rating() if rating is None else rating
    trials = EM.trial_models() if trials is None else trials
    left = left_alone_rooms()
    return [row[0] for row in cards if row[0] not in held
            and (room is None or len(row) < 3 or not row[2] or row[2] == room or str(row[2]) not in left)
            and EM.seat_may_take(row[1], str(model or ''), '', rating, trials)]


def seat_blocker(title, model='', tier='', rating=None, trials=None):
    """WHY a seat may not take the card, in words ('' = it may). The decision is engine_mcp.seat_may_take, never a copy:
    this only names the branch that refused, in seat_may_take's own order, so fleet_hour and the runner answer the same
    question the same way (the 11-05 lesson: a second copy of the rule drifted)."""
    import engine_mcp as EM
    if EM.seat_may_take(title, model, tier, rating, trials):
        return ''
    kind = EM.card_kind(title)
    if kind == 'master':
        return 'a [master] card is only the tier-big seat\'s'
    if tier == 'big':
        return 'the big seat takes only [master] cards'
    m = str(model or '')
    if m and rating and kind in set((rating.get('skip') or {}).get(m) or ()):
        return 'its model\'s rating says skip %s' % kind
    return 'its model may not take it'


def fit_lines(tables, cards, rating=None, trials=None):
    """CARD-SEAT-FIT (GOAL-S2 11-12, opencode1): per runner, the open cards NO seat of that runner's models may take, the
    blocker and the model set. A card held by a seat is skipped (it is being worked, not mismatched). Blocker one is the
    ROOM (a card queued for project is nobody's card in a research window), blocker two the seat's model (seat_may_take).
    14:10Z: 8 of the 14 open cards were project kill cards in six research runners, and fleet_hour only said "1 silent seat"."""
    import engine_mcp as EM
    try:                                  # CARD-ROOM-FIT (engine 21:35Z): the ONE room wall is fleet_queue's, not a second copy
        import fleet_queue as FQ
        left_alone = set(getattr(FQ, 'LEFT_ALONE_ROOMS', ()))
    except Exception:                      # noqa: BLE001 - the plain set keeps the check working without the module
        left_alone = {'canary', 'vision', 'walk_app'}
    if cards is None:
        return []
    rating = EM.card_rating() if rating is None else rating
    trials = EM.trial_models() if trials is None else trials
    held = {str(a.get('task')) for t in (tables or {}).values() for a in (t or {}).get('agents') or [] if a.get('task')}
    out = []
    for r in sorted((tables or {}), key=lambda v: int(v) if str(v).isdigit() else 99):
        agents = (tables.get(r) or {}).get('agents') or []
        models = sorted({str(((a.get('column') or {}).get('model') or a.get('model') or '')).split('#')[0]
                         for a in agents if ((a.get('column') or {}).get('model') or a.get('model'))})
        room = str((tables.get(r) or {}).get('room') or '')
        open_rows = [(row[0], row[1], (row[2] if len(row) > 2 else ''))
                     for row in (cards.get(r) or []) if str(row[0]) not in held]
        if not open_rows:
            continue
        no, why = [], {}
        for i, t, rm in open_rows:
            # a room mismatch is a blocker ONLY for a left-alone room (canary, vision, walk_app): for every other room the
            # runner takes the cards after its own-room ones, when it has spare seats (room_runner.pick: take then other).
            # Flagging project-vs-research called 22 takeable cards 'no seat may take' at 21:33Z.
            if room and rm and rm != room and rm in left_alone:
                why.setdefault(('room', 'queued for %s; this runner is in %s' % (rm, room)), []).append(i)
                no.append(i)
                continue
            blk = [seat_blocker(t, m, '', rating, trials) for m in models]
            if blk and all(blk):
                no.append(i)
                why.setdefault((EM.card_kind(t) or 'other', blk[0]), []).append(i)
        if not no:
            continue
        parts = ['%d %s (%s)' % (len(ids), k, w) for (k, w), ids in sorted(why.items(), key=lambda x: -len(x[1]))]
        out.append('CARD-SEAT-FIT r%s: %d of %d open card(s) no seat may take: %s; seats %s; first %s' % (
            r, len(no), len(open_rows), ', '.join(parts)[:260], ', '.join(models)[:120] or '-', no[0]))
    return out


def silent_flags(seats, cards=None, held=None, rating=None, trials=None, rooms=None):
    """(SILENT lines, the WAITING line). A silent seat (no call in 10 min) is a fault only when its runner has an open card
    it could take (takeable); one with no card to take waits for cards, and all of those are counted in ONE line.
    cards None (the queues unread): every silent seat counts as a fault. A faulty seat with a note (a rate limit, a fault)
    gets its own line; those with no note are counted per runner in one line.
    11-05 18:52Z: 89 lines of bare SILENT hid the cause, which was no card to take (15 of 104 working)."""
    out, bare, waiting = [], {}, {}
    held = held or {}
    if cards is not None:                                   # the roster's rating and trials, read once (takeable would each)
        import engine_mcp as EM
        rating = EM.card_rating() if rating is None else rating
        trials = EM.trial_models() if trials is None else trials
    for x in seats:
        if x['calls10']:
            continue
        r = str(x['runner'])
        room = (rooms or {}).get(r)
        if cards is not None and not takeable(cards.get(r) or [], held.get(r) or set(), x.get('model'), rating, trials, room):
            waiting[r] = waiting.get(r, 0) + 1
            continue
        if (x.get('note') or '').strip():
            out.append('SILENT %s r%s %s: %s' % (x['agent'], x['runner'], x['model'], x['note'][:90]))
        else:
            bare.setdefault(r, []).append(x)
    for r in sorted(bare, key=lambda v: int(v) if v.isdigit() else 99):
        n = sum(1 for x in seats if str(x['runner']) == r)
        models = sorted({x['model'] for x in bare[r]})
        room = (rooms or {}).get(r)
        k = len(takeable(cards.get(r) or [], held.get(r) or set(), '', rating, trials, room)) if cards is not None else 0
        out.append('SILENT r%s: %d of %d seats made no call in 10 min, %s, no note %s' % (
            r, len(bare[r]), n, ('%d card(s) open to take' % k) if cards is not None else 'the queue unread', ', '.join(models)[:80]))
    line = ''
    if waiting:
        line = 'WAITING FOR CARDS: %d silent seats on %d runners have no open card they could take (%s)' % (
            sum(waiting.values()), len(waiting), ', '.join('r%s %d' % (r, waiting[r]) for r in sorted(waiting, key=lambda v: int(v) if v.isdigit() else 99)))
    return out, line


AGENT_CTL = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'agent_ctl.py')
APP_WORK_S = 600          # a seat "works" when its own log moved in the last 10 minutes, the runner seats' own window


def agent_list(run=None):
    """agent_ctl.py list --json: the agents that actually exist on this laptop ('' -> {} when unreadable)."""
    run = run or subprocess.run
    try:
        p = run([sys.executable, '-X', 'utf8', AGENT_CTL, 'list', '--json'], capture_output=True, text=True,
                encoding='utf-8', errors='replace', timeout=120, **NOWIN)
        return json.loads(p.stdout or '{}')
    except (OSError, ValueError, subprocess.SubprocessError):
        return {}


def existing_seats(now=None, doc=None):
    """__ROOMS_GONE__ (engine 11-14): the seats that EXIST while GitHub is off - the app agents agent_ctl reports running,
    plus its `phone` row - in fleet_seats.seat_rows' shape so the meters need no second code path. None while GitHub is
    ON: then the runner tables are the truth and nothing here runs.

    A seat works when its own log moved in the last 10 minutes (log_age_s), the same window the runner seats are judged
    by. A gone runner room contributes NO seat and NO SILENT line: a room nobody can enter is not an idle seat."""
    import gh_down
    if not gh_down.gh_off():
        return None
    doc = doc if doc is not None else agent_list()
    rows = []
    for a in (doc.get('agents') or []):
        name = str(a.get('name') or '')
        if not name:
            continue
        # SEATS-REAL (engine 11-19 08:1xZ, measured on the live page: "7 of 24 seats working" while 11 of the 24 were
        # dormant retired seats, the bot is no seat, and each phone counted as ONE seat): a seat is an agent that RUNS;
        # a phone counts as its own seats (agent_ctl's 'seats').
        if a.get('running') is not True:
            continue
        age = a.get('log_age_s')
        phone = name == 'phone' or name.startswith('phone_')
        fresh = isinstance(age, (int, float)) and age <= APP_WORK_S
        n, busy = (phone_seats(a) if phone else (None, None))
        n = n or (max(1, int(a.get('seats') or 1)) if phone else 1)
        for i in range(n):
            rows.append({'runner': 'phone' if phone else 'app', 'agent': name if not i else '%s#%d' % (name, i + 1),
                         'model': str(a.get('what') or '')[:60], 'provider': None, 'key': None, 'state': 'running',
                         'calls10': 1 if fresh and (busy is None or i < busy) else 0,
                         'note': str(a.get('health') or '')[:140], 'cooling_until': None})
    return rows


# PHONE-SEATS-OWN-WORDS (engine 11-19 13:1xZ, live-page truth): the page read '13 of 13 seats working' while each phone said
# '1 of 5 seat(s) answering' on the hub. agent_ctl gives every phone 3 seats (PHONE_SEATS_ELSE: the app sends no 'seats'),
# and a fresh heartbeat made all 3 'working'. The phone's own status line (Runner.kt post(), copied into agent_ctl's 'last')
# says both numbers: 'W of N seat(s) answering' (W work), 'X of N seat(s) waiting for a card' (X are IDLE: none works),
# 'paused: ...' / 'starting' (none works, no count).
PHONE_ANSWERING = re.compile(r'(\d+) of (\d+) seat\(s\) answering')
PHONE_WAITING = re.compile(r'(\d+) of (\d+) seat\(s\) waiting for a card')


def phone_seats(a):
    """(seats, working) from the phone's own words in a['last']; (None, 0) when it is paused or starting (no count, none
    works); (None, None) when it said nothing we know (the old rule: agent_ctl's seats, all working when fresh)"""
    last = str(a.get('last') or '')
    m = PHONE_ANSWERING.search(last)
    if m:
        return int(m.group(2)), int(m.group(1))
    m = PHONE_WAITING.search(last)
    if m:
        return int(m.group(2)), 0
    if last.startswith('paused:') or last.startswith('starting'):
        return None, 0
    return None, None


def build(day, now=None, tables=None, samples=None, rows=None, msgs=None, budgets=None, ctl=None, titles=None,
          cards=None, gh=None, exist=None):
    """the hour's document. `cards` is the runner queues' open cards; `titles` is kept for the callers that must not touch
    the hub: passing it (even {}) says the card titles were not read, so build does not read them either (a test passes
    titles={} and cards stays None). NO-LIMITED-RULE (11-13): the MISROUTED flag is gone with the 11-05 rule - a seat on
    any model may hold a small card now, so it no longer says anything."""
    now = now or time.time()
    if cards is None and titles is None:
        cards = open_cards() or None                     # unread: every silent seat is judged as before
    t0, t1 = day_bounds(day)
    if tables is None:
        import fleet_seats as FS
        tables = FS.read_tables()
    if samples is None:
        samples = []
        if os.path.exists(SAMPLES):
            with open(SAMPLES, encoding='utf-8') as f:
                for line in f:
                    if line.startswith('{"at":"%s' % day):
                        try:
                            samples.append(json.loads(line))
                        except ValueError:
                            pass
    if rows is None:
        import card_rating as CR
        rows = CR.collect()
    msgs = commits(day) if msgs is None else msgs
    budgets = key_day() if budgets is None else budgets
    import fleet_seats as FS
    # __ROOMS_GONE__: gh=True/False forces the switch for a test; None asks the real one. exist is the seat list that
    # exists under gh_off (agent_ctl's app agents + phone), injectable so no test reads the live agents.
    # Master's marker is kept: every reader of the tables sees the rooms as gone (state 'gone (engine compute stays off GitHub by rule)'),
    # and on top of it the SEAT COUNT is the seats that exist - the app agents and the phone - not 0 of 0.
    import gh_down
    _off = (gh_down.gh_off() if gh is None else bool(gh))
    if _off:
        tables = {r: dict(t or {}, state='gone (engine compute stays off GitHub by rule)') for r, t in tables.items()}
        if exist is None:
            exist = existing_seats(now)
        exist = exist or []
        seats = exist
        flags_gone = ['ROOMS GONE: engine compute stays off GitHub by rule; the seat count is the app agents '
                      'agent_ctl reports running plus its phone row, and a runner queue is read as gone']
    else:
        seats = [s for r, t in sorted(tables.items()) if t and t.get('state') == 'running' for s in FS.seat_rows({r: t}, now)]
        flags_gone = []
    working = [s for s in seats if s['calls10'] > 0]
    kinds = card_lines(rows, day)
    landed, used = landed_used(msgs, {r['id']: r.get('kind') or '?' for r in rows})
    for k, v in kinds.items():
        v['landed'] = len(landed.get(k, ()))
        v['used'] = len(used.get(k, ()))
    keys = key_lines(calls_by_key(samples, t0, t1), now, budgets)
    held = {str(r): {a.get('task') for a in (t or {}).get('agents') or [] if a.get('task')} for r, t in tables.items()}
    rooms = {str(r): (t or {}).get('room') for r, t in tables.items()}
    if exist is not None:
        flags, waiting = [], ''
        quiet = [x['agent'] for x in seats if x['calls10'] == 0]
        if quiet:
            flags.append('APP SEATS quiet (no call in 10 min): %s' % ', '.join(quiet[:12]))
    else:
        flags, waiting = silent_flags(seats, cards, held, rooms=rooms)
    flags += ['KEY %s runs out at %s (%d of %d used, %d in the last hour)' % (k['key'], k['runs_out'], k['today'], k['budget'], k['last_hour'])
              for k in keys if k['runs_out']]
    flags += ['IDLE %s: no call since %s (%d today)' % (k['key'], k['idle_since'], k['today']) for k in keys if k.get('idle_since')]
    if ctl is None:
        try:
            ctl = open(CTL_LOG, encoding='utf-8', errors='replace').read().splitlines()[-400:]
        except OSError:
            ctl = []
    flags += flags_gone
    flags += job_flags(ctl, now)
    flags += fit_lines(tables, cards)
    flags += ['CUT %s: %d closed today, nothing landed or used' % (k, v['closed']) for k, v in sorted(kinds.items())
              if v['closed'] >= CUT_MIN and not v['landed'] and not v['used']]
    return {'day': day, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)), 'seats': len(seats), 'working': len(working),
            'gone': exist is not None,
            'windows': {r: (t or {}).get('state') for r, t in sorted(tables.items())}, 'keys': keys, 'cards': kinds, 'flags': flags,
            'waiting': waiting, 'open': {r: len(v) for r, v in sorted((cards or {}).items())} if cards is not None else None}


def goal_left(doc, done, root=ROOT):
    """the G1 regions of the coverage file not carded yet (engine_cards.goal_regions on the measured engine); None unknown"""
    try:
        import engine_cards as EC
        f = next(v for k, v in doc['files'].items() if k.replace(os.sep, '/').endswith(EC.GOAL_TARGET))
        ref = (doc.get('meta') or {}).get('commit')
        r = subprocess.run(['git', '-C', root, 'show', '%s:%s' % (ref or 'HEAD', EC.GOAL_TARGET)], capture_output=True,
                           text=True, encoding='utf-8', errors='replace', **NOWIN)
        if r.returncode:
            return None
        return sum(1 for x in EC.goal_regions(r.stdout.replace(chr(13), ''), f['missing_lines'])
                   if 'G1:%d-%d' % (x[0], x[1]) not in done)
    except Exception:                                        # noqa: BLE001
        return None


def goal_line(root=ROOT, cov=os.path.expanduser('~/B4L/agents/engine/engine_cov_1104.json'), state=None, left=None):
    """FLEET GOAL G1 (11-04): the engine's coverage at the last measure, the G1 regions carded so far and those left to card,
    G1 test files landed in the repo. 11-05: it said '97 region cards queued' while no G1 card was open: 97 counts every
    region ever carded (project_cards state), not cards waiting; the 321 statements of the 11-04 23:23Z measure form 11
    regions, all carded. New G1 cards come only from a new measure (studies/g1_coverage.py on the runners)."""
    try:
        doc = json.load(open(cov, encoding='utf-8'))
        f = next(iter(doc['files'].values()))['summary']
    except (OSError, ValueError, StopIteration, KeyError):
        return 'GOAL G1: no coverage baseline yet'
    if state is None:
        try:
            import project_cards as PC
            state = PC.load_state()
        except Exception:                                    # noqa: BLE001
            state = {}
    done = {str(k) for k in state.get('engine') or [] if str(k).startswith('G1:')}
    if left is None:
        left = goal_left(doc, done, root)
    at = str((doc.get('meta') or {}).get('timestamp') or '?')[:16]
    landed = len([x for x in os.listdir(os.path.join(root, 'engines')) if x.startswith('test_goal_') and x.endswith('.py')])         if os.path.isdir(os.path.join(root, 'engines')) else 0
    return ('GOAL G1 (every engine line that can place or size an order runs under a test): %.0f%% of the engine at the '
            'measure of %s, %d statements never run; %d regions carded so far, %s left to card; %d test files landed' % (
                f['percent_covered'], at, f['missing_lines'], len(done), '?' if left is None else left, landed))


def show(b):
    if b.get('gone'):
        print('FLEET HOUR %s: %d of %d seats working (engine compute stays off GitHub by rule - the seats are the app agents '
              '+ the phone row)' % (b['at'], b['working'], b['seats']))
    else:
        print('FLEET HOUR %s: %d of %d seats working (windows %s)' % (b['at'], b['working'], b['seats'], b['windows']))
    if b.get('open') is not None:
        print('  open cards %d: %s' % (sum(b['open'].values()), ', '.join('r%s %d' % (r, n) for r, n in sorted(b['open'].items(), key=lambda kv: int(kv[0])))))
    if b.get('waiting'):
        print('  ' + b['waiting'])
    print('  ' + goal_line())
    for k in b['keys']:
        tail = (', NO CALL SINCE %s' % k['idle_since']) if k.get('idle_since') else (
            ', budget %d%s' % (k['budget'], ', runs out %s' % k['runs_out'] if k['runs_out'] else ', lasts the day') if k['budget'] else '')
        print('  key %-24s %5d calls today, %4d last hour%s' % (k['key'], k['today'], k['last_hour'], tail))
    try:                                   # the agents on harnesses (not seats): their own logs, tools/agent_calls.py
        import agent_calls
        for r in agent_calls.read():
            if r.get('today') or r.get('error'):
                print('  ' + agent_calls.line(r))
    except Exception as e:  # noqa: BLE001 (the agents' line never stops the fleet's panel)
        print('  agent requests unreadable: %s' % str(e)[:100])
    for k, v in sorted(b['cards'].items()):
        print('  cards %-8s closed %4d  passed %4d  landed %3d  USED %3d' % (k, v['closed'], v['passed'], v['landed'], v['used']))
    for f in b['flags']:
        print('  ! ' + f)
    if not b['flags']:
        print('  no flags')


def selftest():
    import os as _os
    _os.environ['GH_OFF'] = '0'
    day = '2026-11-04'
    t0, _ = day_bounds(day)
    now = t0 + 10 * 3600
    tab = {'state': 'running', 'agents': [{'agent': 'a1', 'model': 'm', 'provider': 'opencode', 'key': 'OC_KEY_A1', 'state': 'working',
                                            'calls_45': [now - 30]}, {'agent': 'a2', 'model': 'm2', 'key': 'NOUS_KEY_A1', 'state': 'waiting',
                                                                     'calls_45': [], 'last_end': 'RATE m2: HTTP 429'}]}
    samples = [{'at': day, 'runners': {'0': {'seats': [{'key': 'OC_KEY_A1', 'calls': [int(now - 3000 + i) for i in range(300)] + [int(t0 + 5)]}]}}},
               {'at': day, 'runners': {'0': {'seats': [{'key': 'OC_KEY_A1', 'calls': [int(now - 3000 + i) for i in range(300)]}]}}}]
    rows = [{'id': 'PJ%04d' % i, 'kind': 'invent', 'pass': True, 'at': day + 'T05:00:00Z'} for i in range(12)]
    rows += [{'id': 'PJ0100', 'kind': 'fix', 'pass': True, 'at': day + 'T06:00:00Z'}, {'id': 'PJ0101', 'kind': 'fix', 'pass': False, 'at': day + 'T06:00:00Z'}]
    msgs = ['Land PJ0100 (fix card): one bug', 'engine: a switch from PJ0100\'s reproduced difference']
    b = build(day, now, {'0': tab, '1': None}, samples, rows, msgs, {'opencode': 2400}, [], titles={}, gh=False)
    ok = 0
    import tempfile as _tf
    d = _tf.mkdtemp()
    os.makedirs(os.path.join(d, 'engines'))
    open(os.path.join(d, 'engines', 'test_goal_x_1.py'), 'w').close()
    json.dump({'files': {'e.py': {'summary': {'percent_covered': 51.5, 'missing_lines': 2343}}}}, open(os.path.join(d, 'c.json'), 'w'))
    g = goal_line(d, os.path.join(d, 'c.json'), {'engine': ['G1:1-20', 'G1:30-60', 'x:0']}, left=0)
    assert g.endswith('52% of the engine at the measure of ?, 2343 statements never run; 2 regions carded so far, 0 left to card; '
                      '1 test files landed'), g
    assert goal_line(d, os.path.join(d, 'none.json'), {}) == 'GOAL G1: no coverage baseline yet'
    ok += 1
    assert b['seats'] == 2 and b['working'] == 1, b; ok += 1
    # plant: under gh_off the runner rooms are gone -> 0 seats, no SILENT line for them
    _os.environ['GH_OFF'] = '1'
    # __ROOMS_GONE__ (engine 17:53Z): under gh_off the count is the seats that EXIST (the app agents + the phone), and a
    # runner table adds no seat and no SILENT line. (This plant said '0 seats' when master marked the tables gone; the
    # order changed the count, not the rule about runner seats.)
    b2 = build(day, now, {'0': tab, '1': None}, samples, rows, msgs, {'opencode': 2400}, [], titles={}, gh=True,
               exist=[{'runner': 'app', 'agent': 'orion', 'model': 'x', 'provider': None, 'key': None,
                       'state': 'running', 'calls10': 1, 'note': '', 'cooling_until': None}])
    assert b2['seats'] == 1 and b2['working'] == 1, b2
    assert not any('SILENT' in f and ('r0' in f or 'r1' in f) for f in b2['flags']), b2['flags']
    _os.environ['GH_OFF'] = '0'
    ok += 1
    k = b['keys'][0]
    assert k['key'] == 'OC_KEY_A1' and k['today'] == 301 and k['last_hour'] == 300, k; ok += 1          # a call seen twice counts once
    assert k['runs_out'] is not None, k; ok += 1                                                         # 2099 left at 300 an hour: before 23:00Z
    assert b['cards']['invent'] == {'closed': 12, 'passed': 12, 'landed': 0, 'used': 0}, b['cards']; ok += 1
    assert b['cards']['fix'] == {'closed': 2, 'passed': 1, 'landed': 1, 'used': 1}, b['cards']; ok += 1
    lu, uu = landed_used(['Land PJ737239 (project room cover cards): 1 test file, each passed alone',
                          'engine: a switch from PJ742385\'s reproduced difference'],
                         {'PJ737239': 'kill', 'PJ742385': 'kill'})
    assert lu.get('kill') == {'PJ737239'} and uu.get('kill') == {'PJ742385'}, (lu, uu); ok += 1
    lu2, uu2 = landed_used(['research_cards: 1 card (SI805843, research_harvest): a study'],
                           {'SI805843': 'study', 'PJ737239': 'kill'})
    assert uu2.get('study') == {'SI805843'} and lu2 == {}, (lu2, uu2); ok += 1
    assert any(f.startswith('CUT invent') for f in b['flags']) and not any(f.startswith('CUT fix') for f in b['flags']); ok += 1
    assert any(f.startswith('SILENT a2') for f in b['flags']) and any(f.startswith('KEY OC_KEY_A1') for f in b['flags']); ok += 1
    seat = lambda a, r, m, c=0, note='': {'agent': a, 'runner': r, 'model': m, 'calls10': c, 'note': note}
    sf, wl = silent_flags([seat('b%d' % i, '3', 'c') for i in range(5)] + [seat('w', '3', 'c', 4)])
    assert sf == ['SILENT r3: 5 of 6 seats made no call in 10 min, the queue unread, no note c'] and wl == '', (sf, wl); ok += 1
    cr, bf = 'stealth/crouton-alpha', 'opencode-go/beam-free'
    seats = ([seat('b%d' % i, '3', cr) for i in range(5)] + [seat('w', '3', cr, 4)] + [seat('c%d' % i, '4', cr) for i in range(2)]
             + [seat('l5', '5', bf, note='RATE capped')] + [seat('l6', '6', bf, note='RATE capped')] + [seat('e7', '7', cr)])
    cards = {'3': [('PJ1', 'kill G2: x')], '4': [('PJ2', 'kill G2: y')], '5': [('PJ3', 'kill G2: z')], '6': [('PJ4', 'invent a layer')]}
    sf, wl = silent_flags(seats, cards, {'3': {'PJ1'}}, {}, {})
    assert sf == ['SILENT l5 r5 %s: RATE capped' % bf, 'SILENT l6 r6 %s: RATE capped' % bf,
                  'SILENT r4: 2 of 2 seats made no call in 10 min, 1 card(s) open to take, no note %s' % cr], sf
    ok += 1     # NO-LIMITED-RULE: r5's kill card and r6's invent card are both takeable now, so both are faults beside r4's
    assert wl == 'WAITING FOR CARDS: 6 silent seats on 2 runners have no open card they could take (r3 5, r7 1)', wl
    ok += 1     # r3's one card is held and r7 has none: one line, no fault
    assert takeable([('PJ1', 'kill G2: x'), ('PJ2', 'build a thing')], set(), bf, {}, {}) == ['PJ1', 'PJ2'] \
        and takeable([('PJ1', 'kill')], {'PJ1'}, cr, {}, {}) == []
    ok += 1     # NO-LIMITED-RULE: a capped model takes BOTH a kill and a build card (the 11-05 rule gave it only the build)
    # ROOMS-NOT-A-WALL (11-13): a project card is takeable by a seat of a research window (the runner takes another room's
    # card while an agent is idle); a card of a left-alone room (canary, vision, walk_app) is not
    assert takeable([('PJ1', 'goal x', 'project'), ('PJ2', 'goal y', 'research')], set(), cr, {}, {}, 'research') == ['PJ1', 'PJ2']
    assert takeable([('PJ3', 'goal z', 'canary'), ('PJ4', 'goal w', 'vision'), ('PJ5', 'goal v', 'walk_app')], set(), cr, {}, {}, 'research') == []
    assert takeable([('PJ3', 'goal z', 'canary')], set(), cr, {}, {}, 'canary') == ['PJ3']          # its own room: yes
    sf2, wl2 = silent_flags([seat('p1', '0', cr)], {'0': [('PJ1', 'goal x', 'project')]}, {}, {}, {}, rooms={'0': 'research'})
    assert wl2 == '' and sf2 == ['SILENT r0: 1 of 1 seats made no call in 10 min, 1 card(s) open to take, no note %s' % cr], (sf2, wl2)
    ok += 1
    # CARD-SPREAD (11-12, engine 11:10Z): the TRIALS half of the one rule - a seat on a TRIAL model CAN take a small card, so
    # fleet_hour must not count it waiting (measured 11:16Z: r1/r3/r5 each held a small card their trial seat could take)
    assert takeable([('PJ1', 'kill G2: x')], set(), bf, {}, {bf: {}}) == ['PJ1'], 'a trial seat takes a kill card'
    ok += 1
    idle = key_lines({'OC_KEY_A3': [int(now - 9000)]}, now, {'opencode': 2400})[0]
    assert idle['idle_since'] == time.strftime('%H:%MZ', time.gmtime(now - 9000)); ok += 1
    slow = key_lines({'OC_KEY_A2': [int(now - 60)] * 1}, now, {'opencode': 2400})[0]
    assert slow['runs_out'] is None and key_lines({'NOUS_KEY_A1': [int(now - 5)]}, now, {'opencode': 2400})[0]['budget'] is None; ok += 1
    jl = ['{"at": "2026-11-04T09:00:00Z", "job": "j1", "result": "failed", "verb": "window.restart"}',
          '{"at": "2026-11-04T09:05:00Z", "job": "j2", "result": "failed", "verb": "kit.publish"}',
          '{"at": "2026-11-04T09:30:00Z", "job": "j3", "result": "done", "verb": "kit.publish"}',
          '{"at": "2026-11-04T05:00:00Z", "job": "j0", "result": "failed", "verb": "cards.refill"}', 'not json']
    jf = job_flags(jl, t0 + 10 * 3600)
    assert jf == ['JOB window.restart FAILED at 09:00Z (job j1): read fleet_ctl_jobs/j1.log'], jf; ok += 1   # a later success clears; an old one is out
    def check(what, cond, detail=''):          # this selftest counts with ok += 1; the new plants use a helper
        nonlocal ok
        ok += 1 if cond else 0
        if not cond:
            print('FAIL %s -> %s' % (what, detail))
        assert cond, (what, detail)

    # __ROOMS_GONE__ (engine 11-14, item 1b): under gh_off a running runner table reads GONE and adds 0 seats; with
    # GH_OFF=0 the same table reads as today. Each plant goes red on the code before this change (which counted the 81
    # runner seats under gh_off).
    tab2 = {'0': {'state': 'running', 'room': 'r0', 'agents': [{'agent': 'engine_r0_s0', 'state': 'running', 'model': 'm', 'provider': 'p',
                                                                 'key': 'k', 'last_run': '2026-11-04T09:59:30Z'}]}}
    gone = build(day, now, {'0': tab2['0']}, samples, rows, msgs, {'opencode': 2400}, [], titles={}, gh=True,
                 exist=[{'runner': 'app', 'agent': 'orion', 'model': 'x', 'provider': None, 'key': None,
                         'state': 'running', 'calls10': 1, 'note': '', 'cooling_until': None},
                        {'runner': 'phone', 'agent': 'phone', 'model': 'x', 'provider': None, 'key': None,
                         'state': 'running', 'calls10': 0, 'note': '', 'cooling_until': None}])
    check('GONE under gh_off: a running runner table adds 0 seats and the count is the agents that exist',
          gone['seats'] == 2 and gone['working'] == 1 and gone['gone'] is True
          and all(str(v).startswith('gone') for v in gone['windows'].values()), gone)
    check('GONE under gh_off: no SILENT line for a runner room', not any(str(f).startswith('SILENT') for f in gone['flags']),
          gone['flags'][:3])
    on = build(day, now, {'0': tab2['0']}, samples, rows, msgs, {'opencode': 2400}, [], titles={}, gh=False)
    check('GH_OFF=0 reads as today: the runner table is the seat source', on['seats'] == 1 and on['gone'] is False, on)

    # plants for the ROOMS-GONE new code (vega): existing_seats under gh_off
    import types as _types
    _gh = _types.ModuleType('gh_down')
    _gh.gh_off = lambda: True
    sys.modules['gh_down'] = _gh
    _doc = {'agents': [{'name': 'orion', 'running': True, 'log_age_s': 0, 'health': 'awake', 'what': 'x'},
                       {'name': 'phone', 'running': True, 'log_age_s': 10000, 'health': 'ok', 'what': 'p'}]}
    _seats = existing_seats(doc=_doc)
    check('ROOMS-GONE plant 1: existing_seats returns seats when GitHub is off',
          _seats is not None and len(_seats) == 2, _seats)
    check('ROOMS-GONE plant 2: a working agent is counted (calls10 == 1)',
          _seats is not None and _seats[0]['calls10'] == 1, _seats)
    check('ROOMS-GONE plant 3: the count is 1, not 0',
          _seats is not None and _seats[0]['calls10'] == 1, _seats)
    del sys.modules['gh_down']

    # --- plants for lyra's four survivors (forge 11-17): the two window edges, the budget left, the room wall ---
    _cbk = calls_by_key([{'runners': {'0': {'seats': [{'key': 'K', 'calls': [int(t0), int(t0 + 86399), int(t0 + 86400)]}]}}}],
                        t0, t0 + 86400)
    check('CALLS-BY-KEY plant: a call exactly at t0 is counted, one exactly at t1 is not (the window is half open)',
          _cbk == {'K': [int(t0), int(t0 + 86399)]}, _cbk)
    _kedge = key_lines({'OC_KEY_B1': [int(now - 3600), int(now - 3599)]}, now, {'opencode': 2400})[0]
    check('KEY-LINES plant: a call exactly 3600 s old is out of the last hour (1 call, not 2)', _kedge['last_hour'] == 1, _kedge)
    _kbud = key_lines({'OC_KEY_B2': [int(now - 60), int(now - 120), int(now - 180)]}, now, {'opencode': 10})[0]
    check('KEY-LINES plant: 10 of budget with 3 calls leaves 7 at 3 an hour, so it runs out at 12:20Z',
          _kbud['today'] == 3 and _kbud['last_hour'] == 3 and _kbud['runs_out'] == '12:20Z', _kbud)
    import types as _types2
    _em2 = _types2.ModuleType('engine_mcp')
    _em2.card_rating = lambda: {}
    _em2.trial_models = lambda: {}
    _em2.card_kind = lambda t: 'kill'
    _em2.seat_may_take = lambda *a, **k: True
    _fq2 = _types2.ModuleType('fleet_queue')
    _fq2.LEFT_ALONE_ROOMS = {'canary', 'vision', 'walk_app'}
    _saved = {k: sys.modules.get(k) for k in ('engine_mcp', 'fleet_queue')}
    sys.modules['engine_mcp'], sys.modules['fleet_queue'] = _em2, _fq2
    try:
        _fl = fit_lines({'0': {'room': 'research', 'agents': [{'agent': 'a', 'column': {'model': 'm'}}]}},
                        {'0': [('C1', 'goal x', 'canary'), ('C2', 'goal y', 'project')]}, {}, {})
    finally:
        for _k2, _v2 in _saved.items():
            if _v2 is None:
                sys.modules.pop(_k2, None)
            else:
                sys.modules[_k2] = _v2
    check('CARD-SEAT-FIT plant: a canary card is a ROOM blocker in a research runner, a project card is not',
          len(_fl) == 1 and '1 of 2 open card(s)' in _fl[0] and 'queued for canary' in _fl[0] and 'C1' in _fl[0], _fl)
    # --- plants for a fresh measure (forge 11-17): the room wall's fallbacks, the day edge, the idle read, the hour's
    # stamp, the seat filter, the quiet line, the CUT edge, G1's prefix and the measure's stamp ---
    import types as _t3
    _fq3 = _t3.ModuleType('fleet_queue')
    _fq3.LEFT_ALONE_ROOMS = ()
    _saved3 = sys.modules.get('fleet_queue')
    sys.modules['fleet_queue'] = _fq3
    try:
        _la_empty = left_alone_rooms()
    finally:
        sys.modules['fleet_queue'] = _saved3
    check('ROOM WALL plant 1: a module that names NO left-alone room falls back to the plain three',
          _la_empty == {'canary', 'vision', 'walk_app'}, _la_empty)
    sys.modules['fleet_queue'] = None
    try:
        _la_none = left_alone_rooms()
    finally:
        if _saved3 is None:
            sys.modules.pop('fleet_queue', None)
        else:
            sys.modules['fleet_queue'] = _saved3
    check('ROOM WALL plant 2: a module that cannot be imported at all still names the plain three',
          _la_none == {'canary', 'vision', 'walk_app'}, _la_none)
    _day_edge = key_lines({'OC_KEY_C1': [int(now - 60)] + [int(now - 3700 - 100 * i) for i in range(12)]}, now, {'opencode': 26})[0]
    check('KEY-LINES plant: 26 of budget, 13 calls, 1 in the last hour ends at 23:00Z, exactly the day end: it lasts the day',
          _day_edge['today'] == 13 and _day_edge['last_hour'] == 1 and _day_edge['runs_out'] is None, _day_edge)
    _busy = key_lines({'OC_KEY_C2': [int(now - 60)]}, now, {'opencode': 2400})[0]
    check('KEY-LINES plant: a key with a call in the last hour reads no idle_since', _busy['idle_since'] is None, _busy)
    check("APP plant: the hour's stamp is the whole UTC second of its clock (2026-11-04T10:00:00Z)",
          b['at'] == day + 'T10:00:00Z', b['at'])
    _stopped = build(day, now, {'0': tab, '1': None, '9': {'state': 'stopped', 'agents': [
        {'agent': 'z9', 'model': 'm', 'key': 'OC_KEY_Z9', 'state': 'running', 'calls_45': [now - 30]}]}},
        samples, rows, msgs, {'opencode': 2400}, [], titles={}, gh=False)
    check('APP plant: a table that is not running adds no seat (2 seats, not 3)', _stopped['seats'] == 2, _stopped['seats'])
    _quiet_b = build(day, now, {'0': tab, '1': None}, samples, rows, msgs, {'opencode': 2400}, [], titles={}, gh=True,
                     exist=[{'runner': 'app', 'agent': 'w1', 'model': 'x', 'provider': None, 'key': None,
                             'state': 'running', 'calls10': 1, 'note': '', 'cooling_until': None},
                            {'runner': 'app', 'agent': 'q1', 'model': 'x', 'provider': None, 'key': None,
                             'state': 'running', 'calls10': 0, 'note': '', 'cooling_until': None}])
    _ql = [f for f in _quiet_b['flags'] if f.startswith('APP SEATS quiet')]
    check('APP plant: the quiet line names the seat with no call and not the working one',
          _ql == ['APP SEATS quiet (no call in 10 min): q1'], _ql)
    _edge_rows = [{'id': 'PJ%04d' % i, 'kind': 'edge', 'pass': True, 'at': day + 'T05:00:00Z'} for i in range(10)]
    _cut_b = build(day, now, {'0': tab, '1': None}, samples, _edge_rows, [], {'opencode': 2400}, [], titles={}, gh=False)
    check('CUT plant: exactly 10 closed with nothing landed or used is the CUT line (the line is 10, not 11)',
          [f for f in _cut_b['flags'] if f.startswith('CUT ')] == ['CUT edge: 10 closed today, nothing landed or used'],
          _cut_b['flags'])
    _g10 = goal_line(d, os.path.join(d, 'c.json'), {'engine': ['G1:1-20', 'G1:30-60', 'G10:1-2']}, left=0)
    check("GOAL plant 1: a G10 region is not a G1 region ('2 regions carded so far')",
          '2 regions carded so far' in _g10, _g10)
    _cov2 = os.path.join(d, 'c2.json')
    json.dump({'files': {'e.py': {'summary': {'percent_covered': 51.5, 'missing_lines': 2343}}},
               'meta': {'timestamp': '2026-11-04T23:23:45Z'}}, open(_cov2, 'w'))
    _g2 = goal_line(d, _cov2, {}, left=0)
    check("GOAL plant 2: the measure's stamp is cut to the minute (2026-11-04T23:23)",
          'the measure of 2026-11-04T23:23,' in _g2, _g2)
    print('FLEET_HOUR SELFTEST: %d of %d' % (ok, ok))
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    day = argv[argv.index('--day') + 1] if '--day' in argv else time.strftime('%Y-%m-%d', time.gmtime())
    b = build(day)                    # the real switch: gh_off() decides (the rooms are gone while GitHub is off)
    if '--json' in argv:
        print(json.dumps(b, indent=1))
    else:
        show(b)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
