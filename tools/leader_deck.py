#!/usr/bin/env python3
"""leader_deck.py - the leader's own cockpit and optimization ledger (engine, 2026-10-29; the admin: "create yourself
tools to help you control the fleet better as you fly endlessly").

    python tools/leader_deck.py deck            one screen from real sources (11-14, DECK-FREE): IDLE, WAITS FOR LEAD,
                                                LANDING, WORKING, DEPTH, BACKLOG, the work list's open count, the ledger's tail
    python tools/leader_deck.py deck --json     the same as one JSON answer (b4l.leader_deck/2) for the live page
    python tools/leader_deck.py opt add "<what>" --kind fleet|leader|loop|tool --evidence "<number or path>" [--status found|applied|proven|dropped]
    python tools/leader_deck.py opt set <id> <status> ["evidence"]
    python tools/leader_deck.py opt list        every optimization found, newest last
    python tools/leader_deck.py --selftest

The ledger is ~/B4L/agents/engine/OPTIMIZATIONS.jsonl (one JSON object per line; an update appends a new line with the same id,
the last line of an id wins). Nothing here prints a key, a token, an address or a repository name. Read-only except the ledger.

The deck's sources (the GitHub runners r0-r11 are gone since 11-14 and never show): the agents from
`B4L_CommandCenter/agent_ctl.py list --json` (working / idle / paused / stopped), the open board rows from the hub
(cc.Hub('engine').all_tasks()), and the lander's run from site_jobs_logs/engine_autoland.log (and slot 2's log). The box,
the room tables and the runner functions below stay for their own verbs and tests; `deck` and `publish` no longer call them.
"""
import argparse
import calendar
import json
import os
import re
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser('~/B4L/agents/engine')
LEDGER = os.path.join(HOME, 'OPTIMIZATIONS.jsonl')
QUEUE = os.path.join(HOME, 'QUEUE.md')
PLAN = os.path.join(HOME, 'LEADER_MASTER_PLAN.md')
GAUGE = os.path.join(HOME, 'GAUGE.jsonl')
TREND = os.path.join(HOME, 'DECK_TREND.jsonl')
STATUSES = ('found', 'applied', 'proven', 'dropped')
KINDS = ('fleet', 'leader', 'loop', 'tool')


def iso():
    return time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())


def sh(args, timeout=100):
    try:
        r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', timeout=timeout, cwd=ROOT)
        return r.stdout or ''
    except (OSError, subprocess.TimeoutExpired):
        return ''


# ── the runners ───────────────────────────────────────────────────────────────────────────────────────────────────
def judge_runner(r, agents=None, now=None):
    """one runner's call from its queue row and its agents: IDLE (nothing open or queued), DOWN (its room lane is not running
    and work waits), COOLING (work waits and every agent not working sits in a rate-limit cooldown: the free models' own
    limit, nothing to fix), STARVED (work waits, nobody works and somebody is not cooling: look at it), THIN (under half the
    seats work while 2 or more cards wait), else OK"""
    closed, passed = r.get('closed') or 0, r.get('passed') or 0
    live = r.get('live') or {}
    state, working = live.get('state'), live.get('working') or 0
    opened, queued = r.get('open') or 0, r.get('queued') or 0
    now = now or time.strftime('%H:%MZ', time.gmtime())
    cooling = len([a for a in agents or [] if a.get('state') != 'working' and str(a.get('cooling_until') or '') > now])
    # COOLING is "every agent not working sits in a cooldown" (the docstring above), so idle_ok counts EVERY seat that is
    # not working, not only the waiting ones: a room whose seats ended, or are in any other state, is somebody to look at
    # and reads STARVED, never COOLING "nothing to fix" (forge 12-03, row t_261203145853d251f2; measured that day 6 of 12
    # rooms carry an ended seat with no cooling_until).
    idle_ok = len([a for a in agents or [] if a.get('state') != 'working' and not str(a.get('cooling_until') or '') > now])
    if state != 'running' and (opened or queued):
        call = 'DOWN'
    elif not opened and not queued:
        call = 'IDLE'
    elif opened >= 5 and agents and len([a for a in agents if a.get('state') == 'stopped']) >= 3 and working <= 1:
        call = 'STARVED'                                     # 10-31: r0 held 60 open cards with 4 of 5 seats stopped (struck out) and one working: a fresh window
    elif working and working * 2 < (live.get('agents') or 0) and opened - working >= 2:
        call = 'THIN'                                        # 11-04: r0 read OK with 3 of 6 seats working and 6 cards waiting
    elif working:
        call = 'OK'
    elif agents is not None and cooling and not idle_ok:
        call = 'COOLING'
    else:
        call = 'STARVED' if (opened or queued) else 'OK'     # AUDIT-FIX leader_deck T75: cards queued with nobody working is work waiting (the docstring's STARVED), not OK
    return {'runner': r.get('runner'), 'call': call, 'open': opened, 'queued': queued, 'working': working,
            'agents': live.get('agents'), 'cooling': cooling, 'closed': closed, 'rate': round(passed / closed, 3) if closed else None}


def runners():
    out = sh([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'status', '--json'])
    try:
        rows = json.loads(out).get('runners') or []
    except ValueError:
        return []
    tables = {}
    try:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_queue as Q
    except Exception:                                           # noqa: BLE001 - the deck still shows the queue rows
        Q = None
    for r in rows:                                              # one failing cc_read must not abort every later runner
        try:
            tables[str(r.get('runner'))] = ((Q.cc_read('room-r%s' % r.get('runner')) or {}).get('agents')
                                            if Q is not None else None)
        except Exception:                                       # noqa: BLE001 - this runner's table stays unknown
            tables[str(r.get('runner'))] = None
    return [judge_runner(r, tables.get(str(r.get('runner')))) for r in rows]


# ── the loop and the proof, from the box ────────────────────────────────────────────────────────────────────────────
BOX_PY = r'''
import json, os, sys
home = os.path.expanduser("~/engine_loop")
sys.path.insert(0, os.path.join(home, "repo", "tools"))
os.environ.setdefault("B4L_LOOP2_HOME", os.path.join(home, "loop2"))
os.environ.setdefault("B4L_VAULT_LOCAL", os.path.join(home, "no_keys.env"))
out = {}
try:
    import loop_v2 as L
    t = L.variant_tally()
    out["variants"] = {k: v for k, v in sorted(t.items())}
    out["parked"] = sorted(L.parked_variants(t))
except Exception as e:
    out["loop_error"] = type(e).__name__
try:
    import csv
    nz = [0, 0, 0]; rl = [0, 0, 0]
    for r in csv.DictReader(open(os.path.join(home, "loop2", "ledger.tsv")), delimiter="	"):
        if r["stage"] != "monthly" or r["status"] == "crash" or not r["layer"]:
            continue
        t = nz if r["arm"].startswith("nullz") else rl
        t[0] += 1; t[1] += r["status"] in ("pass", "keep"); t[2] += r["status"] == "lean"
    out["fdr"] = {"null": nz, "real": rl}
except Exception as e:
    out["fdr_error"] = type(e).__name__
try:
    p = json.load(open(os.path.join(home, "loop2", "proof", "proof.json")))
    out["proof"] = {r["tag"]: r.get("state") for r in p.get("rows", [])}
    out["optimize"] = {k: len(v.get("rounds", [])) for k, v in (json.load(open(os.path.join(home, "loop2", "proof", "optimize_state.json")))).items()}
except Exception as e:
    out["proof_error"] = type(e).__name__
print(json.dumps(out))
'''


def box():
    try:
        r = subprocess.run(['ssh', '-o', 'ConnectTimeout=15', 'vultr', 'python3 -'], input=BOX_PY, capture_output=True, text=True,
                           encoding='utf-8', timeout=90)
        return json.loads((r.stdout or '').strip().splitlines()[-1])
    except (OSError, subprocess.TimeoutExpired, ValueError, IndexError):
        return {'box_error': 'unreachable'}


def variant_rows(variants):
    """[(variant, passes, screens, rate)] most screens first"""
    rows = [(k, v[0], v[1], (v[0] / v[1]) if v[1] else 0.0) for k, v in (variants or {}).items()]
    return sorted(rows, key=lambda x: -x[2])


# ── the seats: which models earn their minutes (the SI000003 study: a bandit over seats, parked by an interval, not a hunch) ──
def wilson(passed, n, z=1.64):
    """the 90 % Wilson interval of a pass rate: (low, high); (0, 1) with no answers"""
    if n <= 0:
        return 0.0, 1.0
    p = passed / n
    d = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return max(0.0, mid - half), min(1.0, mid + half)


def seat_calls(models, min_tasks=15):
    """one row per (provider, model), scored on USEFUL TASKS (a task whose judge verdict is PASS, CARRIES or WEAK information),
    never on `passed`: a layer task never says PASS (room_errors' own note, 10-27), so `passed` made a model that is useful on
    94 % of its tasks look dead. The rate is useful / tasks with its 90 % Wilson interval; the fleet median is the pooled rate.
    PARK when the interval's top is under a quarter of the median after min_tasks tasks, STRONG when its bottom is over the
    median, WAIT when it touched too few tasks, DEAD when it never answered and only ended on a limit. Also useful tasks per
    100 minutes of seat time. Advice only: a human or a reseat step acts."""
    rows = []
    models = [dict(m, tasks=m.get('answers') or 0, useful=m.get('useful_stint') or 0) if 'useful_stint' in m else m for m in models]
    tot_t = sum(m.get('tasks') or 0 for m in models)
    tot_u = sum(m.get('useful') or 0 for m in models)
    med = tot_u / tot_t if tot_t else 0.0
    # PER-STINT ATTRIBUTION (10-29): room_errors' `tasks` / `useful` come from the room ledgers by agent, so a seat that swapped models was
    # credited to its LAST model (nemotron looked like 17.7 per 100 minutes on tasks done by deepseek and mimo before the swap). When
    # `useful_stint` (the seat's own count per stint) is there, the rate is useful_stint over answers, the yield useful_stint per minute.
    for m in models:
        if 'useful_stint' in m:
            m = dict(m, tasks=m.get('answers') or 0, useful=m.get('useful_stint') or 0)
        t, u, mins = m.get('tasks') or 0, m.get('useful') or 0, m.get('minutes') or 0.0
        lo, hi = wilson(u, t)
        if (m.get('answers') or 0) == 0 and t == 0 and (m.get('rate_ends') or 0):
            call = 'DEAD'
        elif t < min_tasks:
            call = 'WAIT'
        elif hi < med / 4:
            call = 'PARK'
        elif lo > med:
            call = 'STRONG'
        else:
            call = 'OK'
        rows.append({'provider': m.get('provider'), 'model': m.get('model'), 'seats': m.get('seats'), 'tasks': t, 'useful': u,
                     'rate': round(u / t, 3) if t else None, 'lo': round(lo, 3), 'hi': round(hi, 3),
                     'per100min': round(100 * u / mins, 1) if mins else None, 'minutes': round(mins), 'call': call})
    tot_m = sum(r['minutes'] for r in rows) or 1
    tot_u = sum(r['useful'] for r in rows) or 1
    for r in rows:                                   # seat-minutes against useful tasks: who is under-seated, who over-seated
        r['min_share'] = round(r['minutes'] / tot_m, 3)
        r['useful_share'] = round(r['useful'] / tot_u, 3)
        r['seating'] = ('UNDER' if r['useful_share'] > 2 * r['min_share'] and r['tasks'] >= min_tasks else
                        'OVER' if r['min_share'] > 2 * r['useful_share'] and r['minutes'] >= 300 else '')
    order = {'PARK': 0, 'DEAD': 1, 'STRONG': 2, 'OK': 3, 'WAIT': 4}
    return sorted(rows, key=lambda r: (order[r['call']], -(r['per100min'] or 0)))


def propose(rows):
    """advice lines from the seat scores: a PARK or DEAD model is replaced, on its own provider, by that provider's best model
    by useful tasks per 100 seat-minutes when one scores higher; with no better model on the provider the line says so
    (a human or a reseat step applies it, then the gauge judges it)"""
    out = []
    for r in rows:
        if r['call'] not in ('PARK', 'DEAD'):
            continue
        same = [x for x in rows if x['provider'] == r['provider'] and x['call'] in ('STRONG', 'OK') and (x['per100min'] or 0) > (r['per100min'] or 0)]
        best = max(same, key=lambda x: x['per100min']) if same else None
        out.append('%s %s/%s: %s' % (r['call'], r['provider'], r['model'], ('move its seats to %s (%.1f per 100 min against %.1f)' % (
            best['model'], best['per100min'], r['per100min'] or 0)) if best else 'no better model on this provider; leave or drop the seats'))
    return out


def seats(hours=12):
    """the last hours of room runs on the loop box (tools/room_errors.py piped over ssh), scored"""
    try:
        with open(os.path.join(ROOT, 'tools', 'room_errors.py'), 'rb') as f:
            r = subprocess.run(['ssh', '-o', 'ConnectTimeout=15', 'vultr', 'python3 - %d' % hours], stdin=f, capture_output=True,
                               timeout=240)
        j = json.loads(r.stdout.decode('utf-8', 'replace').strip().splitlines()[-1])
    except (OSError, subprocess.TimeoutExpired, ValueError, IndexError):
        return []
    return seat_calls(j.get('models') or [])


def gauge_snapshot(rows, path=None):
    """append one dated snapshot of the seat scores to GAUGE.jsonl: the fleet gauge a roster change is judged by"""
    rec = {'at': iso(), 'models': {'%s|%s' % (r['provider'], r['model']): {k: r[k] for k in ('seats', 'tasks', 'useful', 'minutes', 'per100min')}
                                   for r in rows}}
    with open(path or GAUGE, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec) + chr(10))
    return rec


def gauge_diff(path=None, since_h=None):
    """the last two snapshots side by side: per model the change of seats and of useful tasks per 100 seat-minutes"""
    try:
        snaps = [json.loads(x) for x in open(path or GAUGE, encoding='utf-8').read().splitlines() if x.strip()]
    except (OSError, ValueError):
        return []
    if len(snaps) < 2:
        return []
    a, b = snaps[-2], snaps[-1]
    if since_h:                                       # the newest snapshot at least since_h hours before the last one (else the oldest)
        import datetime as _dt
        t = lambda r: _dt.datetime.strptime(r['at'][:16], '%Y-%m-%dT%H:%M')
        old = [r for r in snaps[:-1] if (t(b) - t(r)).total_seconds() >= since_h * 3600]
        a = old[-1] if old else snaps[0]
    out = []
    for k in sorted(set(a['models']) | set(b['models'])):
        x, y = a['models'].get(k) or {}, b['models'].get(k) or {}
        out.append({'model': k, 'seats': [x.get('seats'), y.get('seats')], 'per100min': [x.get('per100min'), y.get('per100min')],
                    'from': a['at'], 'to': b['at']})
    return out


ACT_STAMP = os.path.join(HOME, 'act_stamp.txt')
PUBLISHED = os.path.join(HOME, 'router_home', 'leader_deck.json')     # what the live feed serves (live_loop_feed.LEADER_FILE)
LAYER_RUNNERS = [str(i) for i in range(8)]
RESEARCH_RUNNERS = ('2', '3', '8')       # the runners of the research room (now the AI fleet's one roster, ai_fleet.json)
DEAD_RUNNERS = ('4', '5', '6', '7', '9')   # the fleet keeps FIVE runners (0, 1, 2, 3, 8; the admin 10-30); r4 is also an OpenRouter-only account out until 00:00Z


def rebalance_due(rs):
    """True when the cards can be spread better: a layers runner sits IDLE while another holds 6 or more queued cards behind agents
    that are not working, or a heavy runner (6 or more queued cards, at most one agent working) sits beside a runner with free agents
    (waiting agents with no card). The smart rebalance is a no-op when nothing moves, so a false alarm costs one hub read."""
    lay = [r for r in rs if str(r['runner']) in LAYER_RUNNERS and str(r['runner']) not in DEAD_RUNNERS]
    # AUDIT-FIX leader_deck 11/15: a row with no 'working' (or 'queued') count reads as 0, as the free line below always did
    heavy = [r for r in lay if (r.get('queued') or 0) >= 6 and (r.get('working') or 0) <= 1]
    idle = [r for r in lay if r.get('call') == 'IDLE']
    free = [r for r in lay if (r.get('agents') or 0) - (r.get('working') or 0) - (r.get('cooling') or 0) > 0 and (r.get('queued') or 0) <= 1]
    dead_loaded = [r for r in rs if str(r['runner']) in DEAD_RUNNERS and (r.get('open') or 0) > 0]      # cards stuck on a runner whose provider is out
    # AUDIT-FIX leader_deck 2: the cards go to ANOTHER runner; one runner that reads both heavy and idle has nowhere to spread them
    spread = any(o is not h for h in heavy for o in idle + free)
    return bool(spread or dead_loaded)


def _old_rebalance_due(rs):
    """True when a layers runner sits IDLE (nothing open or queued) while another holds 6 or more queued cards behind agents
    that are not working: the smart rebalance moves cards to where agents can work"""
    lay = [r for r in rs if str(r['runner']) in LAYER_RUNNERS and str(r['runner']) not in DEAD_RUNNERS]
    idle = [r for r in lay if r['call'] == 'IDLE' and (r.get('queued') or 0) == 0 and (r.get('open') or 0) == 0]
    stuck = [r for r in lay if r['queued'] >= 6 and r['working'] <= 1]
    return bool(idle and stuck)


def down_runners(rs):
    """runners whose room lane is not running while cards wait: ({layers}, {research}) runner numbers to start (not r4: its provider is
    out for the day)"""
    down = [str(r['runner']) for r in rs if r['call'] == 'DOWN' and str(r['runner']) not in DEAD_RUNNERS]
    return [r for r in down if r not in RESEARCH_RUNNERS], [r for r in down if r in RESEARCH_RUNNERS]


def start_down(rs, every_s=600, dispatch=None):
    """start the room lane on runners that are DOWN with cards waiting (the loop only starts lanes when it queues cards, so a lane that
    ended while its queue still held cards stayed down: 10-29 r2 held 11 cards with no lane). At most every 10 minutes."""
    stamp = ACT_STAMP + '.down'
    try:
        if time.time() - os.path.getmtime(stamp) < every_s:
            return None
    except OSError:
        pass
    lay, res = down_runners(rs)
    if not (lay or res):
        return None
    open(stamp, 'w').write(iso())
    if dispatch is None:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_queue as FQ
        dispatch = FQ.dispatch
    dispatch(lay + res, 'ai_fleet.json')            # 11-01: one AI fleet, one roster (master_builds/FLEETS.md)
    return 'started lanes: layers %s research %s' % (lay or '-', res or '-')


STARVED_AFTER_S = 1800        # a layers runner with cards waiting and nobody working for this long gets a fresh window


STALE_TABLE_S = 45 * 60      # a live window posts its table every minute or two; 45 minutes without a post means the job is gone


def reap_stale(tables, now=None, max_age_s=STALE_TABLE_S, mark=None):
    """STALE TABLES (10-30): runner 4's job died at 09:16Z without its closing step, its table kept state "running" and four seats "working", and the live
    page showed agents on a task for 8 hours (the admin saw it). A table that says running but was last posted over `max_age_s` ago belongs to a job that
    is gone: it is closed with room_runner.mark_ended (the same closing the workflow's own last step does: state ended, no seat working). Returns the
    runners closed. `tables` = {runner: table}; `mark(runner, run_id, how)` does the closing."""
    import calendar
    now = now or time.time()
    done = []
    for r, t in sorted((tables or {}).items()):
        if not isinstance(t, dict) or t.get('state') != 'running' or not t.get('run'):
            continue
        try:
            at = calendar.timegm(time.strptime(str(t.get('at')), '%Y-%m-%dT%H:%M:%SZ'))
        except ValueError:
            continue
        if now - at > max_age_s and mark:
            # mark performs the closing; record the runner as closed whether or not mark returns 'ended' (a real mark
            # that returns None still closed the table, and ignoring it left a stale 'running' runner off the list).
            mark(str(r), str(t['run']), 'lost: no table post for %d minutes' % ((now - at) // 60))
            done.append(str(r))
    return done


def recycle_starved(rs, every_s=3600, stop=None, now=None):
    """STARVED RUNNERS (10-30): a window whose seats ran out of swaps (strike-out) or sit on a key at its daily cap keeps its cards and does
    nothing until its 6 hours end (r1 and r7 held 20+ cards with 0 of 5 working). Ask such a window to end (its closed tasks are sent, its open
    cards stay): the next start_down pass starts a fresh one on the newest kit. A runner is asked at most once an hour, and only after it was
    seen STARVED on two passes STARVED_AFTER_S apart. Returns a note or None."""
    state_f = ACT_STAMP + '.starved'
    try:
        seen = json.load(open(state_f, encoding='utf-8'))
    except (OSError, ValueError):
        seen = {}
    now = now or time.time()
    note = []
    default = stop is None
    if default:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_queue as FQ

        def default_stop(kk, rid):
            return subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'stop',
                                   '--runner', kk, '--run', str(rid)], capture_output=True, text=True, timeout=120, cwd=ROOT)
        stop = default_stop
    for r in rs:
        k = str(r['runner'])
        if k in DEAD_RUNNERS or r['call'] != 'STARVED' or (r.get('queued') or 0) < 3:
            seen.pop(k, None)
            continue
        e = seen.setdefault(k, {'first': now, 'asked': None})
        if now - e['first'] >= STARVED_AFTER_S and (e['asked'] is None or now - e['asked'] >= every_s):
            # run_id is read for EVERY runner, not just the first: the old code read it only inside `if stop is None`
            # (the first iteration), so every starved runner after the first was stopped with the first runner's run.
            run_id = (FQ.cc_read('room-r%s' % k) or {}).get('run') if default else None
            if default and not run_id:
                continue          # AUDIT-FIX leader_deck 14: no run to stop: ask nothing, record nothing, look again next pass
            e['asked'] = now
            stop(k, run_id)
            note.append('r%s' % k)
    try:
        json.dump(seen, open(state_f, 'w', encoding='utf-8'))
    except OSError:
        pass
    return ('asked starved windows to end: %s' % ', '.join(note)) if note else None


def act(rs, every_s=600, run=None):
    """the leader's own safe action, at most every 10 minutes: rebalance when due. Returns a note or None."""
    try:
        if time.time() - os.path.getmtime(ACT_STAMP) < every_s:
            return None
    except OSError:
        pass
    if not rebalance_due(rs):
        return None
    open(ACT_STAMP, 'w').write(iso())
    run = run or (lambda a: subprocess.run(a, capture_output=True, text=True, encoding='utf-8', timeout=300, cwd=ROOT))
    r = run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'rebalance', '--smart', '--skip', ','.join(sorted({str(x) for x in DEAD_RUNNERS} | {'8'})),
             '--roster', 'ai_fleet.json', '--dispatch'])
    note = 'rebalance at %s rc %s' % (iso(), getattr(r, 'returncode', '?'))
    try:                                              # one ledger line an hour: the action may repeat every ten minutes
        quiet = time.time() - os.path.getmtime(ACT_STAMP + '.ledger') < 3600
    except OSError:
        quiet = False
    if not quiet:
        opt_add('Auto rebalance: ' + note + ' (an idle layers runner beside a stuck one)', 'fleet', 'leader_deck.act', 'applied')
        open(ACT_STAMP + '.ledger', 'w').write(iso())
    return note


# ── the work list and the ledger ────────────────────────────────────────────────────────────────────────────────────
def queue_open():
    """open rows of the work list: lines that start '- <id> ' and carry OPEN (the file's own mark)"""
    try:
        text = open(QUEUE, encoding='utf-8').read()
    except OSError:
        return None
    return len([ln for ln in text.splitlines() if re.match(r'^- \S+ .*\bOPEN\b', ln)])


def ledger():
    last = {}
    try:
        for ln in open(LEDGER, encoding='utf-8'):
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            last[r['id']] = dict(last.get(r['id'], {}), **r)
    except OSError:
        pass
    return sorted(last.values(), key=lambda r: r['id'])


OPT_ID = re.compile(r'^O(\d+)([a-z]?)$')


def optimizations():
    """the ledger's optimizations only (O ids, O157b too), oldest first by their number: the file also holds the old
    orchestrator's cycles (OR), the doctor's actions (DR) and judged rules (J..._1), and a string sort put 'OR4013' (11-14)
    after 'O2200' (11-19) as the newest (row leader-ledger-newest-wrong)"""
    rows = [r for r in ledger() if OPT_ID.match(str(r.get('id')))]
    return sorted(rows, key=lambda r: (int(OPT_ID.match(r['id']).group(1)), OPT_ID.match(r['id']).group(2)))


def opt_add(what, kind, evidence, status='found'):
    assert kind in KINDS and status in STATUSES
    rows = ledger()
    nid = 'O%03d' % (1 + max([int(r['id'][1:]) for r in rows if re.match(r'^O\d+$', str(r.get('id')))] or [0]))  # the doctor's DR ids share the file
    row = {'id': nid, 'at': iso(), 'kind': kind, 'what': what, 'evidence': evidence, 'status': status}
    os.makedirs(HOME, exist_ok=True)
    with open(LEDGER, 'a', encoding='utf-8') as f:
        f.write(json.dumps(row) + '\n')
    return row


def opt_set(oid, status, evidence=None):
    assert status in STATUSES
    cur = {r['id']: r for r in ledger()}
    if oid not in cur:
        raise SystemExit('no such id: ' + oid)
    row = {'id': oid, 'at': iso(), 'status': status}
    if evidence:
        row['evidence'] = evidence
    with open(LEDGER, 'a', encoding='utf-8') as f:
        f.write(json.dumps(row) + '\n')
    return dict(cur[oid], **row)


def plan():
    """the master plan's checklist: [{'done': bool, 'text': str}] from LEADER_MASTER_PLAN.md's '- [x]' / '- [ ]' lines"""
    try:
        lines = open(PLAN, encoding='utf-8').read().splitlines()
    except OSError:
        return []
    return [{'done': m.group(1) == 'x', 'text': m.group(2).strip()} for m in (re.match(r'^- \[([ x])\] (.+)$', ln) for ln in lines) if m]


# ── the deck ─────────────────────────────────────────────────────────────────────────────────────────────────────────
# ── the free deck (11-14: the 12 GitHub runners r0-r11 are gone with GitHub; the deck reads the agents, the board and the lander) ──
CC_DIR = os.environ.get('B4L_CC_DIR') or os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
LANDER_LOGS = (('land', 'engine_autoland.log'), ('land2', 'engine_autoland2.log'))
OPEN_STATUS = ('todo', 'claimed', 'running', 'blocked')
HELD_STATUS = ('claimed', 'running')
LANDER_SILENT_S = 1800          # a run whose log has not moved in 30 minutes and wrote no end line: STALE
LAND_WORDS = {'READY': 'queued', 'merged': 'testing', 'LANDED': 'landed', 'RED': 'red', 'BLAME': 'red', 'CONFLICT': 'conflict',
              'PARKED': 'parked', 'TIMEOUT': 'timeout', 'SUPERSEDED': 'superseded', 'REFUSED': 'refused', 'LATER': 'later',
              'ELSEWHERE': 'elsewhere'}


def _epoch(s):
    """'2026-11-15T04:01:23Z' -> epoch seconds, None when it is no such time"""
    try:
        return calendar.timegm(time.strptime(str(s)[:19], '%Y-%m-%dT%H:%M:%S'))
    except ValueError:
        return None


def agent_state(a):
    """agent_ctl's health word -> the deck's state: working (mid-turn), idle (runs, not mid-turn: awake or deaf), paused
    (dormant on the admin's word), stopped, far (the bot: no seat the lead gives rows to)"""
    h = a.get('health')
    if a.get('harness') == 'server' or h == 'far':
        return 'far'
    if h == 'dormant':
        return 'paused'
    if h == 'stopped':
        return 'stopped'
    if h == 'working':
        return 'working'
    if h in ('awake', 'deaf'):
        return 'idle'
    return 'far'


MODES = os.path.join(CC_DIR, 'agent_modes.json')


def dormant_seats(path=None):
    """DORMANT-NOT-IDLE (engine 11-16, row t_261116210225e3efff): the seats OFF ON THE ADMIN'S WORD, from agent_ctl's own
    mode file (the file agent_press refuses a Wake from), mode == 'paused'. It cannot be read from `agent_ctl list`: a
    desktop app session (engine_standin) reports health 'awake' and presses [wake, pause] though its mode is paused, so the
    deck listed it IDLE. A file that cannot be read is no dormant seat: a running seat shown is better than work hidden."""
    try:
        m = json.load(open(path or MODES, encoding='utf-8'))
    except (OSError, ValueError):
        return set()
    return {str(k) for k, v in (m or {}).items() if isinstance(v, dict) and str(v.get('mode')) == 'paused'}


def read_agents(timeout=150):
    """(agents, error) from `agent_ctl.py list --json` (read only)"""
    out = sh([sys.executable, '-X', 'utf8', '-B', os.path.join(CC_DIR, 'agent_ctl.py'), 'list', '--json'], timeout=timeout)
    try:
        return json.loads(out).get('agents') or [], None
    except (ValueError, AttributeError):
        return [], 'agent_ctl list unread'


def read_rows():
    """(open board rows, error) from the hub as engine: todo, claimed, running, blocked"""
    try:
        if CC_DIR not in sys.path:
            sys.path.insert(0, CC_DIR)
        import cc
        hub = cc.Hub('engine')
        return [r for st in OPEN_STATUS for r in hub.all_tasks(status=st) if r.get('status') == st], None   # one status a call: 1-2 s, not the whole board
    except (Exception, SystemExit) as e:                # noqa: BLE001 (cc.die exits; the deck still prints)
        return [], 'hub unread (%s)' % type(e).__name__


def parse_lander(text, slot='land', age_s=None):
    """one lander run's log (site_jobs rotates the log each run) -> {'slot', 'call', 'branches', 'test', 'ok', 'red', 'landed',
    'age_s'}. call: IDLE (no READY line), DONE (its end line), RUNNING, STALE (no end line and silent LANDER_SILENT_S)."""
    br, order, test, ok, red, ended, landed = {}, [], None, 0, 0, False, None
    for raw in (text or '').splitlines():
        line = raw.rstrip()
        m = re.match(r'^(\d\d:\d\d:\d\dZ) (.*)$', line)
        at, body = (m.group(1), m.group(2)) if m else (None, line)
        if body.startswith('DM ') or not body.strip():
            continue
        s = body.strip()
        if s.startswith('run: '):
            test = s[5:].split(' (cwd ')[0]
            continue
        if raw.startswith('  ') and s.split()[0] in ('ok', 'RED'):          # a test's result line ('  ok   <test>', '  RED  <test>')
            ok, red = ok + (s.split()[0] == 'ok'), red + (s.split()[0] == 'RED')
            continue
        e = re.match(r'^landed (\d+), fixed (\d+)', s)
        if e:
            ended, landed = True, int(e.group(1))
            continue
        if s.startswith('no READY line') or s.startswith('slot 2: no landing') or s.startswith('BUSY:'):
            ended = True
            continue
        word = s.split(' ', 1)[0]
        if word not in LAND_WORDS or ' ' not in s:
            continue
        rest = s.split(' ', 1)[1]
        names = [x.strip() for x in rest.split(':')[0].split(', ')] if word in ('PARKED', 'LATER') else [rest.split()[0].rstrip(',:')]
        # sha: for PARKED/LATER it follows the colon ('PARKED a, b: abc1234'), otherwise it is the second token.
        m_sha = re.search(r':\s*([0-9a-f]{7,40})\b', rest)
        sha = m_sha.group(1) if m_sha else (rest.split()[1] if len(rest.split()) > 1 and re.match(r'^[0-9a-f]{7,40}$', rest.split()[1]) else None)
        for b in names:
            if not b or ' ' in b:
                continue
            if b not in br:
                br[b] = {'branch': b, 'sha': None, 'sender': None, 'row': None}
                order.append(b)
            rec = br[b]
            rec['status'] = LAND_WORDS[word]
            rec['at'] = at or rec.get('at')
            rec['sha'] = (sha or rec['sha'] or '')[:12] or None
            if word == 'READY':
                f = re.search(r' from (\S+)', rest)
                rw = re.search(r'\(row (t_\w+)\)', rest)
                rec['sender'], rec['row'] = (f.group(1) if f else None), (rw.group(1) if rw else None)
    if not order and ended:
        call = 'IDLE'
    elif ended:
        call = 'DONE'
    elif not order and not (text or '').strip():
        call = 'IDLE'
    elif age_s is not None and age_s > LANDER_SILENT_S:
        call = 'STALE'
    else:
        call = 'RUNNING'
    return {'slot': slot, 'call': call, 'branches': [br[b] for b in order], 'test': test if call in ('RUNNING', 'STALE', 'DONE') else None,
            'ok': ok, 'red': red, 'landed': landed, 'age_s': age_s}


def read_landers(logs_dir=None, now=None):
    """each lander slot's current run, plus 'last': the newest of its kept runs that saw a branch"""
    logs_dir = logs_dir or os.path.join(CC_DIR, 'site_jobs_logs')
    now = now or time.time()
    out = []
    for slot, name in LANDER_LOGS:
        p = os.path.join(logs_dir, name)
        try:
            try:
                cur = parse_lander(open(p, encoding='utf-8', errors='replace').read(), slot, max(0, int(now - os.path.getmtime(p))))
            except OSError:                               # site_jobs rotates the log between runs: one more look a moment later
                time.sleep(1)
                now = time.time()                         # recompute age_s with the current time after the rotation wait
                cur = parse_lander(open(p, encoding='utf-8', errors='replace').read(), slot, max(0, int(now - os.path.getmtime(p))))
        except OSError:
            out.append({'slot': slot, 'call': 'NONE', 'branches': [], 'test': None, 'ok': 0, 'red': 0, 'landed': None, 'age_s': None})
            continue
        for i in range(1, 5):
            try:
                q = p + '.%d' % i
                old = parse_lander(open(q, encoding='utf-8', errors='replace').read(), slot, max(0, int(now - os.path.getmtime(q))))
            except OSError:
                break
            if old['branches']:
                cur['last'] = {'age_s': old['age_s'], 'call': old['call'],
                               'branches': [{'branch': b['branch'], 'status': b['status']} for b in old['branches']]}
                break
        out.append(cur)
    return out


def _holder(r):
    return (r.get('claim') or {}).get('by') or r.get('assignee')


def _live_claim(r, now):
    c = r.get('claim') or {}
    return bool(c) and not c.get('expired') and (_epoch(c.get('until')) or 0) > now


# DECK-WAITS-TRUE (engine 11-27, measured on the live page 9:4x PM local): the waits listed every row with a READY field,
# so a branch a lead had merged by hand (atlas/adb-keep-reach, the hub repo, which no lander reads) and a sha never pushed
# from the desktop (antares 8f82ae2bc, 29.5 h) both read 'waits for the lead'. Each READY sha is looked up in our repos:
# on its repo's main line it has landed and leaves the list; in no repo it says so ('not pushed').
# DECK-LANES (engine 12-10, the landing sweep, row t_26121009503870203d): each repo names its lander ('' = the engine repo:
# engine's own land.py and lander). Measured 12-10 09:38Z: of 25 'waits for lead' lines 14 were the Suite repo's (3 of them
# already landed on s1/slice) and 3 the fleet repo's burst/* lines, most reading 'not pushed', because neither repo was
# here; engine could land none of them. Only the engine repo's READY lines are engine's to land; the rest are counted apart.
_HOME_DIR = os.path.expanduser('~')
SHA_REPOS = ((ROOT, 'origin/master', ''),
             (os.path.join(_HOME_DIR, 'B4L_CommandCenter'), 'master', 'by hand (the hub repo)'),
             (os.path.join(_HOME_DIR, 'Desktop', 'Bull4Life platform'), 'origin/site/s14-gate', 'site_land (platform repo)'),
             (os.path.join(_HOME_DIR, 'B4L_Android', 'b4l-seat'), 'master', 'APP-READY install (seat app)'),
             (os.path.join(_HOME_DIR, 'B4L', 'git', 'b4l-suite.git'), 's1/slice', 'auto_land (Suite repo)'),
             (os.path.join(_HOME_DIR, 'B4L', 'agents', 'engine', 'state', 'fleet_clone'), 'origin/main', 'burst_lander (fleet repo)'))
# a READY no repo here has: its branch prefix names the lander (the burst lander's clone fetches only on its own tick)
BRANCH_LANDERS = (('burst/', 'burst_lander (fleet repo)'), ('site/', 'site_land or auto_land (site)'))


def _git_out(argv):
    try:
        r = subprocess.run(argv, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


def sha_where(sha, repos=SHA_REPOS, run=None, out=None):
    """(state, lander). state: 'landed' (an ancestor of a repo's main line), 'pushed' (a repo has it, not landed) or 'not
    pushed' (no repo has it). lander: '' when the engine repo has it (or no repo does), else the name of the repo's own
    lander. In the engine repo a READY whose every commit master holds as a patch is landed too: land.py cherry-picks, so
    a merged tip never becomes an ancestor (rung0-race d6d9d950 landed as fe9a8f97 and still read waiting, 12-10)."""
    sha = str(sha or '').strip()
    if not sha:
        return 'not pushed', ''                   # AUDIT-FIX leader_deck 8/13/16: no sha is in no repo (a READY with no sha was hidden as 'pushed')
    run = run or (lambda argv: subprocess.run(argv, capture_output=True, timeout=20).returncode)
    out = out or _git_out                         # read-only; a fake run's made-up sha makes git cherry fail -> None
    found = []                                    # (lander, landed) of every repo that has the sha
    for rp in repos:
        repo, base, lander = (tuple(rp) + ('',))[:3]
        try:
            if not os.path.isdir(repo) or run(['git', '-C', repo, 'cat-file', '-e', sha + '^{commit}']) != 0:
                continue
            landed = run(['git', '-C', repo, 'merge-base', '--is-ancestor', sha, base]) == 0
            if not landed and not lander:
                ch = out(['git', '-C', repo, 'cherry', base, sha]) or ''
                marks = [ln[:1] for ln in ch.splitlines() if ln.strip()]
                landed = bool(marks) and '+' not in marks
            found.append((lander, landed))
        except (OSError, subprocess.SubprocessError):
            continue
    if any(ld_ for _n, ld_ in found):
        return 'landed', next(n for n, ld_ in found if ld_)
    if found:
        return 'pushed', ('' if any(not n for n, _l in found) else found[0][0])
    return 'not pushed', ''


def sha_state(sha, repos=SHA_REPOS, run=None):
    """'landed', 'pushed' or 'not pushed' (sha_where without the lander)"""
    return sha_where(sha, repos, run)[0]


def free_deck(agents, rows, landers, now=None, dormant=None, sha_of=None):
    """the six sections from real sources only: IDLE, WAITS FOR LEAD, LANDING, WORKING, DEPTH, BACKLOG. A dormant seat (off
    on the admin's word) is never IDLE and never in DEPTH: it gets its one DORMANT line instead."""
    now = now or time.time()
    dormant = dormant_seats() if dormant is None else {str(x) for x in dormant}
    state = {a['name']: ('paused' if a['name'] in dormant else agent_state(a)) for a in agents if a.get('name')}
    meta = {a['name']: a for a in agents if a.get('name')}
    landing = {b['branch'] for ld_ in landers if ld_.get('call') in ('RUNNING', 'STALE')
               for b in ld_.get('branches') or [] if b.get('status') in ('queued', 'testing')}
    live, expired, todo = {}, {}, {}
    for r in rows:
        who = _holder(r)
        if r.get('status') in HELD_STATUS and who:
            (live if _live_claim(r, now) else expired).setdefault(who, []).append(r)
        elif r.get('status') == 'todo' and r.get('assignee'):
            todo.setdefault(r['assignee'], []).append(r)
    waits, others = [], []
    ready_rows = [(r, r['ready']) for r in rows if isinstance(r.get('ready'), dict) and r['ready'].get('ok')
                  and r['ready'].get('branch') not in landing]
    look = sha_of or sha_where
    if sha_of is None and len(ready_rows) > 1:          # DECK-LANES: git cherry costs ~4 s a branch; look them up side by side
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=8) as ex:
            got = list(ex.map(lambda rr: look(rr[1].get('sha')), ready_rows))
    else:
        got = [look(rd.get('sha')) for _r, rd in ready_rows]
    for (r, rd), g in zip(ready_rows, got):
        where, lander = g if isinstance(g, tuple) else (g, '')
        if where == 'landed':
            continue                                     # DECK-WAITS-TRUE: its sha is on its repo's main line
        if not lander and where == 'not pushed':
            lander = next((n for p, n in BRANCH_LANDERS if str(rd.get('branch') or '').startswith(p)), '')
        if lander:                                       # DECK-LANES: another lander's READY, never engine's to land
            word = 'other lander: %s%s' % (lander, ' - not pushed' if where == 'not pushed' else '')
        else:
            word = next((b['status'] for ld_ in landers for b in reversed(((ld_.get('last') or {}).get('branches') or []) + (ld_.get('branches') or []))
                         if b['branch'] == rd.get('branch')), None) or ('not pushed: no repo here has the sha' if where == 'not pushed' else None)
        t = _epoch(rd.get('at'))
        (others if lander else waits).append({
            'row': r.get('id'), 'branch': rd.get('branch'), 'sha': str(rd.get('sha') or '')[:12], 'by': _holder(r),
            'status': r.get('status'), 'age_min': max(0, int((now - t) // 60)) if t else None, 'lander': word,
            'title': str(r.get('title') or '')[:70]})
    waits.sort(key=lambda w: -(w['age_min'] or 0))
    others.sort(key=lambda w: -(w['age_min'] or 0))
    rowline = lambda r: {'row': r.get('id'), 'status': r.get('status'), 'lane': r.get('lane'), 'title': str(r.get('title') or '')[:70]}
    working, idle = [], []
    for name in list(state) + sorted(set(live) - set(state)):
        st = state.get(name, 'unlisted')
        if st == 'working' or live.get(name):
            working.append({'agent': name, 'state': st, 'log_age_s': (meta.get(name) or {}).get('log_age_s'),
                            'rows': [rowline(r) for r in live.get(name, [])]})
        elif st == 'idle':
            idle.append({'agent': name, 'harness': (meta.get(name) or {}).get('harness'), 'health': (meta.get(name) or {}).get('health'),
                         'todo': len(todo.get(name, [])), 'expired': [r.get('id') for r in expired.get(name, [])]})
    ready_by = {}
    for w in waits + others:
        ready_by[w['by']] = ready_by.get(w['by'], 0) + 1
    depth = []
    for name in sorted(set(state) | set(live) | set(expired) | set(todo) | set(k for k in ready_by if k)):
        if state.get(name) == 'far' or name in dormant:
            continue
        d = {'agent': name, 'state': state.get(name, 'unlisted'), 'held': len(live.get(name, [])),
             'expired': len(expired.get(name, [])), 'todo': len(todo.get(name, [])), 'ready': ready_by.get(name, 0)}
        d['total'] = d['held'] + d['expired'] + d['todo'] + d['ready']
        depth.append(d)
    depth.sort(key=lambda d: (-d['total'], d['agent']))
    lanes = {}
    for r in rows:
        if r.get('status') not in ('todo', 'blocked'):
            continue
        b = lanes.setdefault(r.get('lane') or '-', {'lane': r.get('lane') or '-', 'todo': 0, 'unassigned': 0, 'blocked': 0, 'oldest_h': None})
        if r['status'] == 'blocked':
            b['blocked'] += 1
        else:
            b['todo'] += 1
            b['unassigned'] += 0 if r.get('assignee') else 1
        t = _epoch(r.get('created_at'))
        if t:
            b['oldest_h'] = max(b['oldest_h'] or 0, round((now - t) / 3600.0, 1))
    backlog = sorted(lanes.values(), key=lambda b: (-b['todo'], -b['blocked'], b['lane']))
    dormant_list = [{'agent': nm, 'held': len(live.get(nm, [])), 'expired': len(expired.get(nm, [])),
                     'todo': len(todo.get(nm, [])), 'ready': ready_by.get(nm, 0)}
                    for nm in sorted(dormant & (set(state) | set(live) | set(expired) | set(todo)))]     # AUDIT-FIX leader_deck 'dormant': a seat known only by an expired claim gets its line too
    return {'idle': idle, 'waits_for_lead': waits, 'other_landers': others, 'landing': landers, 'working': working, 'depth': depth, 'backlog': backlog,
            'dormant': dormant_list,
            'counts': {'agents': len(state), 'rows': len(rows), 'idle': len(idle), 'waits': len(waits), 'other_landers': len(others),
                       'working': len(working),
                       'dormant': len(dormant_list),
                       'todo': sum(b['todo'] for b in backlog)}}


def show_free(d):
    c = d.get('counts') or {}
    print('LEADER DECK %s  agents %s, open rows %s' % (d['at'], c.get('agents'), c.get('rows')))
    for e in d.get('errors') or []:
        print('  SOURCE DOWN: %s' % e)
    print('IDLE (%d):' % len(d['idle']))
    for a in d['idle']:
        print('  %-16s %-8s %-6s todo %d%s' % (a['agent'], a['harness'], a['health'], a['todo'],
                                             ('  expired claims ' + ' '.join(str(x) for x in a['expired'])) if a['expired'] else ''))
    print('DORMANT (%d, off on the admin\'s word - not idle):' % len(d.get('dormant') or []))
    for a in d.get('dormant') or []:
        print('  %-16s held %d, todo %d' % (a['agent'], a['held'], a['todo']))
    print('WAITS FOR LEAD (%d engine-repo READY lines not landing):' % len(d['waits_for_lead']))
    for w in d['waits_for_lead']:
        print('  %s %-34s %-12s by %-14s %-8s %s min%s' % (w['row'], w['branch'], w['sha'], w['by'], w['status'],
                                                           w['age_min'] if w['age_min'] is not None else '-',
                                                           ('  lander: ' + w['lander']) if w['lander'] else ''))
    oth = d.get('other_landers') or []                 # DECK-LANES: another repo's READY lines, not engine's to land
    by_l = {}
    for w in oth:
        nm = str(w.get('lander') or '').replace('other lander: ', '').replace(' - not pushed', '')
        by_l[nm] = by_l.get(nm, 0) + 1
    print('OTHER LANDERS (%d READY lines, not engine\'s to land)%s' % (len(oth), (': ' + ', '.join('%s %d' % kv for kv in sorted(by_l.items()))) if by_l else ''))
    for w in oth:
        print('  %s %-34s %-12s by %-14s %-8s %s min  %s' % (w['row'], w['branch'], w['sha'], w['by'], w['status'],
                                                            w['age_min'] if w['age_min'] is not None else '-', w['lander']))
    print('LANDING:')
    for ld_ in d['landing']:
        print('  %-5s %-7s %s%s%s' % (ld_['slot'], ld_['call'], ', '.join('%s %s' % (b['branch'], b['status']) for b in ld_['branches']) or '-',
                                      ('  test: %s' % ld_['test']) if ld_.get('test') else '',
                                      ('  (log %ss old)' % ld_['age_s']) if ld_.get('age_s') is not None else ''))
        if ld_.get('last'):
            print('        last run: %s' % ', '.join('%s %s' % (b['branch'], b['status']) for b in ld_['last']['branches']))
    print('WORKING (%d):' % len(d['working']))
    for a in d['working']:
        print('  %-16s %-8s %s' % (a['agent'], a['state'], '; '.join('%s %s' % (r['row'], r['title'][:50]) for r in a['rows']) or '(mid-turn, no row held)'))
    print('DEPTH (held / expired / todo / ready):')
    for x in [x for x in d['depth'] if x['total']]:
        print('  %-16s %-8s %d / %d / %d / %d' % (x['agent'], x['state'], x['held'], x['expired'], x['todo'], x['ready']))
    print('BACKLOG (todo, unassigned, blocked, oldest h):')
    for b in d['backlog']:
        print('  %-14s %3d %3d %3d %s' % (b['lane'], b['todo'], b['unassigned'], b['blocked'], b['oldest_h']))
    print('SEAT MODELS (newest pick: provider / model on key, age):')
    for x in d.get('models') or []:
        print('  %-14s %-14s %-44s %-22s %s min' % (x['seat'], x['provider'], x['model'][:44], x['key'], x['age_min']))
    print('work list: %s open rows' % d.get('queue_open'))
    print('ledger: %d optimizations; last:' % (d.get('ledger_total') or 0))
    for r in (d.get('ledger') or [])[-5:]:
        print('  %s %-7s %-6s %s' % (r['id'], r['status'], r.get('kind'), (r.get('what') or '')[:90]))


PICK_RX = re.compile(r'^(\S+Z) night day (\S+) .*?pick (\S+) / (\S+) for ')
CTL_LOG = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'agent_ctl.log')


def _key_of(seat, provider, model):
    """the key NAME a seat's pick runs on (KEY-MAP, the admin 11-16): the seat's own Go account for opencode-go, else the
    route of agent_ctl's free chain or helpers' chain that names that provider id; '?' when agent_ctl cannot say"""
    try:
        cc = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        import agent_ctl as A
        try:
            import seat_roster as SR
        except Exception:                      # noqa: BLE001 - fall back to the old prefix when the roster is unavailable
            SR = None
        if provider in ('opencode-go', 'opencode'):
            return A.seat_oc_key(seat)
        is_free = (SR.is_free(seat) if SR is not None else str(seat) in ('orion', 'lyra', 'vega'))
        for r in list(A.HELPER_CHAIN) + (A.free_route_chain(seat) if is_free else []):
            if r.get('provider') == provider:
                return r.get('key') or '?'
    except Exception:                      # noqa: BLE001 - the deck never fails on one source
        pass
    return '?'


def seat_models(lines=None, now=None, key_of=None):
    """SEAT MODELS (KEY-MAP, the admin 11-16 02:4xZ: "mark those models with the keys they are on ... add it to your
    control panel"): each seat's newest pick from agent_ctl.log - the provider, the model, the key name it runs on, and
    how old the pick is. [{seat, provider, model, key, age_min}]"""
    now = time.time() if now is None else now
    key_of = key_of or _key_of
    if lines is None:
        try:
            with open(CTL_LOG, encoding='utf-8', errors='replace') as f:
                lines = f.readlines()[-4000:]
        except OSError:
            return []
    last = {}
    for ln in lines:
        m = PICK_RX.match(ln)
        if m:
            last[m.group(2)] = m.groups()
    out = []
    for seat in sorted(last):
        at, _s, prov, model = last[seat]
        out.append({'seat': seat, 'provider': prov, 'model': model, 'key': key_of(seat, prov, model),
                    'age_min': max(0, int((now - _epoch(at)) // 60)) if _epoch(at) else None})
    return out


def deck(with_box=True, agents=None, rows=None, landers=None, now=None):
    """the leader's deck from real sources only (b4l.leader_deck/2). with_box is kept for old callers: the box is the bot's
    alone since 11-14 and the deck never reads it. 'runners' stays an empty list for the live page's old table."""
    return build_deck(agents, rows, landers, now)


def build_deck(agents=None, rows=None, landers=None, now=None, dormant=None):
    errors = []
    if agents is None:
        agents, e = read_agents()
        errors += [e] if e else []
    if rows is None:
        rows, e = read_rows()
        errors += [e] if e else []
    if landers is None:
        landers = read_landers(now=now)
    d = free_deck(agents, rows, landers, now=now, dormant=dormant)
    led = optimizations()
    d.update({'schema': 'b4l.leader_deck/2', 'at': iso(), 'errors': errors, 'runners': [], 'box': {}, 'seats': [], 'stalled': [],
              'queue_open': queue_open(), 'ledger': led[-8:], 'ledger_total': len(led), 'models': seat_models()})
    return d


def stalled_seats():
    """the seats seat_stall.py flags from their call traces: [[runner, agent, model, LOOP|HANG|SLOW]] ([] when it cannot be read)"""
    try:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_queue as FQ
        import seat_stall as SS
        from fleet_kept import KEPT
        tabs = {str(r): FQ.cc_read('room-r%s' % r) or {} for r in KEPT}      # 11-04: range(10) showed stale seats of runners 3-9
        return [list(x) for x in SS.scan(tabs)]
    except Exception:                                     # noqa: BLE001 (the deck never fails on an extra line)
        return []


def publish(path=None):
    """build the deck, take the hourly gauge snapshot, act, and write the live feed's file whole (atomic). Run detached by the
    live feed: the deck reads the box and the hub and takes a minute or two, which a one-minute feed must never wait for."""
    path = path or PUBLISHED
    try:
        return _publish(path)
    finally:
        try:
            os.remove(path + '.lock')
        except OSError:
            pass


def trend_row(rs):
    """one line of the fleet's pulse: agents working, cooling and seated, open and queued cards, runners by call"""
    calls = {}
    for r in rs:
        calls[r['call']] = calls.get(r['call'], 0) + 1
    return {'at': iso(), 'working': sum(r['working'] or 0 for r in rs), 'cooling': sum(r['cooling'] or 0 for r in rs),
            'seats': sum(r['agents'] or 0 for r in rs), 'open': sum(r['open'] or 0 for r in rs), 'queued': sum(r['queued'] or 0 for r in rs), 'calls': calls}


def trend_summary(path=None, hours=3):
    """[(hour label, mean agents working)] over the last hours, from DECK_TREND.jsonl"""
    try:
        rows = [json.loads(x) for x in open(path or TREND, encoding='utf-8').read().splitlines()[-400:] if x.strip()]
    except (OSError, ValueError):
        return []
    by = {}
    for r in rows:
        by.setdefault(r['at'][:13], []).append(r['working'])
    return [(k[11:] + 'Z', round(sum(v) / len(v), 1)) for k, v in sorted(by.items())[-hours:]]


def _publish(path):
    dk = deck(True)
    try:
        c = dk.get('counts')
        row = trend_row(dk.get('runners') or []) if c is None else {
            'at': iso(), 'working': c['working'], 'cooling': 0, 'seats': c['agents'], 'open': c['rows'], 'queued': c['todo'],
            'calls': {'IDLE': c['idle'], 'WAITS': c['waits']}}
        with open(TREND, 'a', encoding='utf-8') as f:
            f.write(json.dumps(row) + chr(10))
        dk['trend'] = trend_summary()
    except OSError:
        pass
    try:
        if dk.get('seats') and time.time() - os.path.getmtime(GAUGE) > 3500:
            gauge_snapshot(dk.get('seats') or [])
    except OSError:
        gauge_snapshot(dk.get('seats') or [])
    # 11-01: a READING never acts. The live page's feed runs this publish when a viewer opens it, and its start_down started
    # "room [0, 1]" at 23:35Z after the admin had the fleet stopped. Windows are started and stopped by one actor only
    # (tools/fleet_ctl.py, and the orchestrator through it); act/recycle_starved/start_down stay for that actor and its tests.
    dk['acted'] = None
    out = {'at': iso(), 'deck': dk, 'ledger': optimizations(), 'plan': plan()}
    tmp = path + '.tmp'
    json.dump(out, open(tmp, 'w', encoding='utf-8'))
    os.replace(tmp, path)
    return out


def show(d):
    if d.get('schema') == 'b4l.leader_deck/2':
        return show_free(d)
    print('LEADER DECK %s' % d['at'])
    rs = d['runners']
    bad = [r for r in rs if r['call'] != 'OK']
    print('runners: %d, ok %d%s' % (len(rs), len(rs) - len(bad), ('; ' + ', '.join('r%s %s' % (r['runner'], r['call']) for r in bad)) if bad else ''))
    for r in rs:
        print('  r%-2s %-7s open %-2s queued %-2s working %s/%s cooling %s  closed %-4s pass %s' % (
            r['runner'], r['call'], r['open'], r['queued'], r['working'], r['agents'], r['cooling'], r['closed'],
            ('%.0f%%' % (100 * r['rate'])) if r['rate'] is not None else '-'))
    if d.get('stalled'):
        print('stalled seats: %s' % '; '.join('r%s %s %s' % (x[0], x[1], x[3]) for x in d['stalled']))
    b = d['box']
    if b.get('box_error'):
        print('box: unreachable')
    else:
        print('loop variants (passes/screens, rate):')
        for k, p, s, rate in variant_rows(b.get('variants'))[:10]:
            print('  %-6s %4d / %-5d %.4f%s' % (k, p, s, rate, '  PARKED' if k in (b.get('parked') or []) else ''))
        pr = b.get('proof') or {}
        f = b.get('fdr')
        if f and f['null'][0]:
            print('false discovery: noise layers %d arms, %d passed (%.1f %%), %d lean; real layers %d arms, %d passed (%.1f %%)' % (
                f['null'][0], f['null'][1], 100.0 * f['null'][1] / f['null'][0], f['null'][2], f['real'][0], f['real'][1], 100.0 * f['real'][1] / max(1, f['real'][0])))
        print('proof rows: %d, done %d; optimizer rounds %s' % (len(pr), sum(1 for v in pr.values() if v == 'done'), b.get('optimize')))
    sc = d.get('seats') or []
    if sc:
        print('seats (12 h, by model):')
        for r in sc[:14]:
            print('  %-6s %-45s tasks %-4d useful %-3d (%s-%s) per100min %s  seat-minutes %2.0f%% useful %2.0f%% %s' % (r['call'], str(r['provider']) + ' ' + str(r['model'])[:38], r['tasks'], r['useful'], r['lo'], r['hi'], r['per100min'], 100 * r.get('min_share', 0), 100 * r.get('useful_share', 0), r.get('seating', '')))
    for line in propose(sc):
        print('  PROPOSE ' + line)
    print('work list: %s open rows' % d['queue_open'])
    print('ledger: %d optimizations; last:' % d['ledger_total'])
    for r in d['ledger'][-5:]:
        print('  %s %-7s %-6s %s' % (r['id'], r['status'], r.get('kind'), (r.get('what') or '')[:90]))


def selftest():
    import tempfile
    ok = {'runner': '1', 'closed': 10, 'passed': 5, 'open': 3, 'queued': 4, 'live': {'state': 'running', 'working': 2, 'agents': 5}}
    assert judge_runner(ok)['call'] == 'OK' and judge_runner(ok)['rate'] == 0.5
    assert judge_runner(dict(ok, open=9, live={'state': 'running', 'working': 3, 'agents': 7}))['call'] == 'THIN'
    assert judge_runner(dict(ok, open=0, queued=0, live={'state': 'done'}))['call'] == 'IDLE'
    assert judge_runner(dict(ok, live={'state': 'done', 'working': 0}))['call'] == 'DOWN'
    nw = dict(ok, queued=9, live={'state': 'running', 'working': 0, 'agents': 2})
    cool = [{'state': 'waiting', 'cooling_until': '18:30Z'}, {'state': 'stopped', 'cooling_until': '18:40Z'}]
    assert judge_runner(nw, cool, now='18:00Z')['call'] == 'COOLING'
    assert judge_runner(nw, cool + [{'state': 'waiting'}], now='18:00Z')['call'] == 'STARVED'
    assert judge_runner(nw, cool + [{'state': 'ended'}], now='18:00Z')['call'] == 'STARVED'   # every seat not working must cool
    assert judge_runner(nw, cool + [{'state': 'ended', 'cooling_until': '18:50Z'}], now='18:00Z')['call'] == 'COOLING'
    assert judge_runner(nw, cool, now='19:00Z')['call'] == 'STARVED'
    assert judge_runner(dict(ok, closed=0, passed=0))['rate'] is None
    assert variant_rows({'a': [1, 10], 'b': [0, 300]})[0][0] == 'b'
    mk = lambda n, c, o=5, q=5, w=2: {'runner': n, 'call': c, 'open': o, 'queued': q, 'working': w}
    assert rebalance_due([mk('3', 'IDLE', 0, 0, 0), mk('1', 'COOLING', 5, 9, 0)]) and not rebalance_due([mk('4', 'IDLE', 0, 0, 0), mk('1', 'COOLING', 5, 9, 0)])
    assert rebalance_due([mk('4', 'STARVED', 6, 6, 0), mk('1', 'OK', 5, 2, 4)]) and not rebalance_due([mk('4', 'IDLE', 0, 0, 0), mk('1', 'OK', 5, 2, 4)])
    assert not rebalance_due([mk('3', 'IDLE', 0, 0, 0), mk('1', 'OK', 5, 9, 4)]) and not rebalance_due([mk('8', 'IDLE', 0, 0, 0), mk('1', 'COOLING', 5, 9, 0)])
    tr = trend_row([{'call': 'OK', 'working': 3, 'cooling': 1, 'agents': 5, 'open': 4, 'queued': 6}, {'call': 'IDLE', 'working': 0, 'cooling': 0, 'agents': 5, 'open': 0, 'queued': 0}])
    assert tr['working'] == 3 and tr['seats'] == 10 and tr['calls'] == {'OK': 1, 'IDLE': 1}
    assert trend_summary(os.path.join(tempfile.gettempdir(), 'no_such_trend.jsonl')) == []
    assert down_runners([mk('0', 'DOWN'), mk('4', 'DOWN'), mk('8', 'DOWN'), mk('1', 'OK'), mk('9', 'DOWN')]) == (['0'], ['8'])
    got = []
    stamp0 = ACT_STAMP
    try:
        globals()['ACT_STAMP'] = os.path.join(tempfile.mkdtemp(), 's.txt')
        note = start_down([mk('0', 'DOWN'), mk('8', 'DOWN')], dispatch=lambda r, ro: got.append((r, ro)))
        assert got == [(['0', '8'], 'ai_fleet.json')] and 'layers' in note
        assert start_down([mk('0', 'DOWN')], dispatch=lambda r, ro: got.append(1)) is None and len(got) == 1    # at most every ten minutes
    finally:
        globals()['ACT_STAMP'] = stamp0
    assert plan() == [] or all(set(x) == {'done', 'text'} for x in plan())
    lo, hi = wilson(0, 100)
    assert lo < 1e-9 and 0.02 < hi < 0.04 and wilson(0, 0) == (0.0, 1.0) and wilson(90, 100)[0] > 0.83
    ms = [{'provider': 'x', 'model': 'good', 'tasks': 500, 'useful': 450, 'minutes': 100.0, 'answers': 9},
          {'provider': 'x', 'model': 'mid', 'tasks': 500, 'useful': 250, 'minutes': 100.0, 'answers': 9},
          {'provider': 'x', 'model': 'bad', 'tasks': 300, 'useful': 3, 'minutes': 100.0, 'answers': 9},
          {'provider': 'x', 'model': 'new', 'tasks': 5, 'useful': 0, 'answers': 5},
          {'provider': 'y', 'model': 'cap', 'tasks': 0, 'useful': 0, 'answers': 0, 'rate_ends': 4},
          {'provider': 'z', 'model': 'passless', 'tasks': 100, 'useful': 90, 'passed': 0, 'answers': 400, 'minutes': 50.0}]
    pr = propose([{'provider': 'p', 'model': 'a', 'call': 'PARK', 'per100min': 1.0}, {'provider': 'p', 'model': 'b', 'call': 'STRONG', 'per100min': 9.0},
                  {'provider': 'q', 'model': 'c', 'call': 'DEAD', 'per100min': 0.0}])
    assert 'move its seats to b' in pr[0] and 'no better model' in pr[1]
    seated = {r['model']: r['seating'] for r in seat_calls([dict(m, minutes=m.get('minutes') or 600.0) for m in ms])}
    assert seated['good'] == 'UNDER' or seated['good'] == '', seated
    calls = {r['model']: r['call'] for r in seat_calls(ms)}
    assert calls == {'good': 'STRONG', 'mid': 'OK', 'bad': 'PARK', 'new': 'WAIT', 'cap': 'DEAD', 'passless': 'STRONG'}, calls
    import tempfile
    gp = os.path.join(tempfile.mkdtemp(), 'g.jsonl')
    asked = []
    # SELFTEST-LEAK (11-12): it deleted and rewrote the live act_stamp.txt.starved, recycle_starved's own state
    stamp1, globals()['ACT_STAMP'] = ACT_STAMP, os.path.join(tempfile.mkdtemp(), 'act_stamp.txt')
    _sf = ACT_STAMP + '.starved'
    if os.path.exists(_sf):
        os.remove(_sf)
    rs_t = [{'runner': 1, 'call': 'STARVED', 'queued': 5, 'open': 4, 'working': 0}, {'runner': 4, 'call': 'STARVED', 'queued': 5}, {'runner': 9, 'call': 'OK', 'queued': 5}, {'runner': 2, 'call': 'OK', 'queued': 9}]
    assert recycle_starved(rs_t, stop=lambda k, rid: asked.append(k), now=1000.0) is None and asked == []     # first sight: only noted
    assert recycle_starved(rs_t, stop=lambda k, rid: asked.append(k), now=1000.0 + STARVED_AFTER_S + 1) and asked == ['1']     # r4 (dead) and r2 (OK) never
    assert recycle_starved(rs_t, stop=lambda k, rid: asked.append(k), now=1000.0 + STARVED_AFTER_S + 60) is None and asked == ['1']     # once an hour
    os.remove(_sf)
    globals()['ACT_STAMP'] = stamp1
    gauge_snapshot([{'provider': 'p', 'model': 'm', 'seats': 5, 'tasks': 10, 'useful': 8, 'minutes': 100, 'per100min': 8.0}], gp)
    gauge_snapshot([{'provider': 'p', 'model': 'm', 'seats': 2, 'tasks': 10, 'useful': 9, 'minutes': 60, 'per100min': 15.0}], gp)
    assert gauge_diff(gp)[0]['seats'] == [5, 2] and gauge_diff(gp)[0]['per100min'] == [8.0, 15.0] and gauge_diff(os.path.join(os.path.dirname(gp), 'none')) == []
    global LEDGER
    old, LEDGER = LEDGER, os.path.join(tempfile.mkdtemp(), 'o.jsonl')
    try:
        a = opt_add('x', 'tool', 'n=1')
        b = opt_add('y', 'loop', 'n=2')
        assert (a['id'], b['id']) == ('O001', 'O002')
        assert opt_set('O001', 'proven', 'n=9')['status'] == 'proven'
        rows = ledger()
        assert [r['status'] for r in rows] == ['proven', 'found'] and rows[0]['what'] == 'x' and rows[0]['evidence'] == 'n=9', rows
    finally:
        LEDGER = old
    # stale tables: r4's real case (run 41027424950, last post 09:16:15Z, state running) is closed after 45 minutes; a fresh one, an ended one, a table without a run are left
    import calendar
    t0 = calendar.timegm(time.strptime('2026-10-30T09:16:15Z', '%Y-%m-%dT%H:%M:%SZ'))
    got = []
    mk = lambda r, rid, how: (got.append((r, rid, how)) or 'ended')
    tabs = {'4': {'state': 'running', 'run': '41027424950', 'at': '2026-10-30T09:16:15Z'}, '5': {'state': 'running', 'run': '9', 'at': '2026-10-30T17:00:00Z'},
            '6': {'state': 'ended', 'run': '8', 'at': '2026-10-30T01:00:00Z'}, '7': {'state': 'running', 'at': '2026-10-30T01:00:00Z'}}
    assert reap_stale(tabs, now=t0 + 8 * 3600 + 20 * 60 + 15, mark=mk) == ['4'] and got[0][:2] == ('4', '41027424950') and 'lost' in got[0][2]
    assert reap_stale(tabs, now=t0 + 30 * 60, mark=mk) == [] and reap_stale({}, mark=mk) == []
    assert judge_runner({'runner': '0', 'open': 60, 'queued': 61, 'live': {'state': 'running', 'working': 1, 'agents': 5}}, [{'state': 'stopped'}] * 4 + [{'state': 'working'}])['call'] == 'STARVED'
    assert judge_runner({'runner': '0', 'open': 60, 'queued': 61, 'live': {'state': 'running', 'working': 3, 'agents': 5}}, [{'state': 'stopped'}] * 2 + [{'state': 'working'}] * 3)['call'] == 'OK'
    n = free_selftest()
    print('LEADER_DECK SELFTEST: %d of %d' % (21 + n, 21 + n))
    return 0


def free_selftest():
    """planted agents, rows and lander logs: a gone runner never shows, an idle agent with no row shows in IDLE (and only
    then), a READY row the lander is landing is LANDING and not WAITS, the lander's log reads right"""
    n = [0]

    def ok(cond, what):
        assert cond, 'FREE DECK: ' + what
        n[0] += 1
    now = calendar.timegm((2026, 11, 15, 4, 30, 0, 0, 0, 0))
    soon, past = '2026-11-15T05:30:00Z', '2026-11-15T03:00:00Z'
    ag = lambda name, health, **kw: dict({'name': name, 'harness': 'opencode', 'health': health, 'running': health != 'stopped', 'log_age_s': 9}, **kw)
    agents = [ag('idle_a', 'awake'), ag('idle_deaf', 'deaf'), ag('held_b', 'awake'), ag('turn_c', 'working'), ag('expired_d', 'awake'),
              ag('nap_e', 'dormant'), ag('off_f', 'stopped'), ag('bot', 'far', harness='server', running=None)]
    rows = [{'id': 't_held', 'status': 'claimed', 'lane': 'free', 'assignee': 'held_b', 'claim': {'by': 'held_b', 'until': soon}, 'title': 'held row'},
            {'id': 't_exp', 'status': 'running', 'lane': 'free', 'assignee': 'expired_d', 'claim': {'by': 'expired_d', 'until': past, 'expired': True}, 'title': 'old'},
            {'id': 't_ghost', 'status': 'claimed', 'lane': 'study', 'assignee': 'helper_x', 'claim': {'by': 'helper_x', 'until': soon}, 'title': 'unlisted'},
            {'id': 't_q1', 'status': 'todo', 'lane': 'free', 'assignee': 'idle_deaf', 'created_at': '2026-11-14T22:30:00Z', 'title': 'q'},
            {'id': 't_q2', 'status': 'todo', 'lane': 'site', 'assignee': None, 'created_at': '2026-11-15T03:30:00Z', 'title': 'q2'},
            {'id': 't_blk', 'status': 'blocked', 'lane': 'site', 'assignee': 'nap_e', 'title': 'b'},
            {'id': 't_rdy', 'status': 'claimed', 'lane': 'free', 'assignee': 'held_b', 'claim': {'by': 'held_b', 'until': soon},
             'ready': {'ok': True, 'branch': 'held_b/done', 'sha': 'abcdef1234567', 'at': '2026-11-15T04:00:00Z'}, 'title': 'ready'},
            {'id': 't_land', 'status': 'todo', 'lane': 'study', 'assignee': None,
             'ready': {'ok': True, 'branch': 'engine/landing', 'sha': '1234567abcdef', 'at': '2026-11-15T04:20:00Z'}, 'title': 'landing'},
            {'id': 't_no', 'status': 'running', 'lane': 'free', 'assignee': 'turn_c', 'claim': {'by': 'turn_c', 'until': soon},
             'ready': {'ok': False, 'line': 'READY turn_c/x 1 timed out'}, 'title': 'refused'}]
    running = parse_lander('04:13:35Z READY engine/landing 1234567abcde from engine (row t_land)\n'
                           '---- 2026-11-15T04:14:11Z the new runner adopted this run\nmerged engine/landing 1234567abcde\n'
                           '  run: tools/x.py --selftest (cwd C:\\w\\land)\n', 'land', 30)
    ok(running['call'] == 'RUNNING' and running['branches'][0]['status'] == 'testing' and running['test'] == 'tools/x.py --selftest', 'a run with no end line is RUNNING, testing its branch')
    ok(running['branches'][0]['row'] == 't_land' and running['branches'][0]['sender'] == 'engine', 'READY names its row and sender')
    ok(parse_lander('04:13:35Z READY a/b 1234567abcde from z (row t_1)\n', 'land', 4000)['call'] == 'STALE', 'a silent run with no end line is STALE')
    done = parse_lander('04:01:26Z READY z/k 561704695af6 from z (row t_9)\nmerged z/k 561704695af6\n  ok   tools/k.py --selftest\n'
                        'LANDED z/k in z/k (1.1 min)\n04:02:35Z LANDED z/k 561704695af6 as f735bb44: green\n'
                        'DM -> z: LANDED z/k 561704695af6 as f735bb44: green\nDM -> engine: PARKED q/q: nope\nlanded 1, fixed 0\n', 'land', 10)
    ok(done['call'] == 'DONE' and done['landed'] == 1 and done['ok'] == 1 and [b['branch'] for b in done['branches']] == ['z/k']
       and done['branches'][0]['status'] == 'landed' and done['branches'][0]['sha'] == '561704695af6', 'an ended run is DONE; DM lines add no branch')
    ok(parse_lander('no READY line\n')['call'] == 'IDLE' and parse_lander('slot 2: no landing is live; the main run takes the READY lines\n', 'land2')['call'] == 'IDLE', 'no READY line is IDLE')
    pk = parse_lander('04:05:00Z PARKED a/one, b/two: 40 s left in the job\n')
    ok([(b['branch'], b['status']) for b in pk['branches']] == [('a/one', 'parked'), ('b/two', 'parked')], 'PARKED names every branch of its list')
    global runners, LEDGER, QUEUE
    real_runners, real_ledger, real_queue = runners, LEDGER, QUEUE
    import tempfile
    LEDGER = QUEUE = os.path.join(tempfile.gettempdir(), 'leader_deck_selftest_no_such_file')     # the live ledger never enters the plant
    runners = lambda: [{'runner': str(i), 'call': 'IDLE', 'open': 0, 'queued': 0, 'working': 0, 'agents': 5, 'cooling': 0, 'closed': 0, 'rate': None} for i in range(12)]
    try:
        d = build_deck(agents, rows, [running], now)
    finally:
        runners, LEDGER, QUEUE = real_runners, real_ledger, real_queue
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        show_free(d)
    text = buf.getvalue()
    ok(d['runners'] == [] and not re.search(r'\br(1[01]|[0-9])\b', text) and 'runner' not in text.lower(), 'a gone runner never shows (12 planted r0-r11)')
    idle = [a['agent'] for a in d['idle']]
    ok('idle_a' in idle and 'idle_deaf' in idle, 'an idle agent with no row shows in IDLE')
    ok('held_b' not in idle and 'turn_c' not in idle, 'an agent with a live claim, or mid-turn, is not IDLE')
    ok('nap_e' not in idle and 'off_f' not in idle and 'bot' not in idle, 'paused, stopped and the bot never show in IDLE')
    ok('expired_d' in idle and [a for a in d['idle'] if a['agent'] == 'expired_d'][0]['expired'] == ['t_exp'], 'an expired claim leaves its agent IDLE, the row named')
    ok([a for a in d['idle'] if a['agent'] == 'idle_deaf'][0]['todo'] == 1, 'IDLE carries the todo rows waiting for the agent')
    wk = {a['agent']: a for a in d['working']}
    ok(set(wk) == {'held_b', 'turn_c', 'helper_x'} and wk['helper_x']['state'] == 'unlisted', 'WORKING: live claims and mid-turn agents, an unlisted holder too')
    ok([w['row'] for w in d['waits_for_lead']] == ['t_rdy'] and d['waits_for_lead'][0]['age_min'] == 30, 'WAITS FOR LEAD: the READY row not landing (not the refused one)')
    ok('IDLE (2' not in text and 'IDLE (3):' in text and 'WAITS FOR LEAD (1' in text and 'LANDING:' in text and 'engine/landing testing' in text, 'the screen names every section')
    dp = {x['agent']: x for x in d['depth']}
    ok(dp['held_b']['held'] == 2 and dp['held_b']['ready'] == 1 and dp['expired_d']['expired'] == 1 and 'bot' not in dp, 'DEPTH per agent')
    # DECK-WAITS-TRUE: a READY whose sha is on its repo's main line leaves the waits; one no repo has reads 'not pushed'
    _calls = []

    def _git(argv):
        _calls.append(argv)
        sha = argv[5].split('^')[0]          # cat-file -e <sha>^{commit} | merge-base --is-ancestor <sha> <base>
        if argv[3] == 'cat-file':
            return 0 if sha in ('aaa1111', 'bbb2222') else 1
        return 0 if sha == 'aaa1111' else 1
    _repos = (('.', 'master'),)
    ok([sha_state('aaa1111', _repos, _git), sha_state('bbb2222', _repos, _git), sha_state('ccc3333', _repos, _git)]
       == ['landed', 'pushed', 'not pushed'], 'DECK-WAITS-TRUE: a sha is landed, pushed or not pushed, from git')
    _rw = [dict(id='t_l', status='claimed', ready={'ok': True, 'branch': 'a/landed', 'sha': 'aaa1111', 'at': '2026-11-16T09:30:00Z'}),
           dict(id='t_n', status='claimed', ready={'ok': True, 'branch': 'a/nopush', 'sha': 'ccc3333', 'at': '2026-11-16T09:30:00Z'})]
    _st = {'aaa1111': 'landed', 'ccc3333': 'not pushed'}
    _w = free_deck([], _rw, [], now=_epoch('2026-11-16T10:00:00Z'), dormant=set(), sha_of=lambda s: _st.get(s, 'pushed'))['waits_for_lead']
    ok([x['row'] for x in _w] == ['t_n'] and str(_w[0]['lander']).startswith('not pushed'),
       'DECK-WAITS-TRUE: a landed READY leaves the waits, an unpushed one says it was never pushed')
    # DECK-LANES (engine 12-10, the landing sweep): every repo names its lander, and only the engine repo's READY lines are
    # engine's to land. Measured 12-10 09:38Z: of 25 'waits for lead', 14 were Suite-repo lines (3 of them already landed
    # on s1/slice) and 3 were fleet-repo burst/* lines, most reading 'not pushed'; rung0-race, landed by land.py as a
    # cherry-pick (fe9a8f97), still read waiting because its READY tip is a merge that never becomes an ancestor.
    _td3 = tempfile.mkdtemp(prefix='ld_lanes_')
    _E, _S, _F = (os.path.join(_td3, x) for x in ('eng', 'suite', 'fleet'))
    for _p in (_E, _S, _F):
        os.makedirs(_p)
    try:
        _has = {(_E, 'eng1'), (_E, 'pick1'), (_S, 'sui1'), (_S, 'sui2'), (_F, 'bur1')}

        def _git3(argv):
            sha = argv[5].split('^')[0]
            if argv[3] == 'cat-file':
                return 0 if (argv[2], sha) in _has else 1
            return 0 if (argv[2], sha) == (_S, 'sui2') else 1
        _cher = {'pick1': '- 733f700be5b8\n', 'eng1': '+ abc1234\n- def5678\n'}
        _out3 = lambda argv: _cher.get(argv[5]) if argv[2] == _E and argv[3] == 'cherry' else None
        _repos3 = ((_E, 'origin/master', ''), (_S, 's1/slice', 'auto_land (Suite repo)'), (_F, 'origin/main', 'burst_lander (fleet repo)'))
        _got3 = [sha_where(s, _repos3, _git3, _out3) for s in ('eng1', 'pick1', 'sui1', 'sui2', 'bur1', 'none1')]
        ok(_got3 == [('pushed', ''), ('landed', ''), ('pushed', 'auto_land (Suite repo)'), ('landed', 'auto_land (Suite repo)'),
                     ('pushed', 'burst_lander (fleet repo)'), ('not pushed', '')],
           "DECK-LANES: each sha names its repo's lander; an engine branch master holds as cherry-picks is landed (%s)" % (_got3,))
        global _git_out
        _real_out = _git_out
        _git_out = _out3                       # the reader sha_where uses when the caller passes none
        try:
            _dflt = sha_where('pick1', _repos3, _git3)
        finally:
            _git_out = _real_out
        ok(_dflt == ('landed', ''), 'DECK-LANES: with no reader given, the cherry read is the real git reader (rung0-race '
                                    'd6d9d950 stayed waiting live while a fake run turned it off: %s)' % (_dflt,))
    finally:
        shutil.rmtree(_td3, ignore_errors=True)
    _rw3 = [dict(id='t_e', status='claimed', ready={'ok': True, 'branch': 'eh/x', 'sha': 'eng1', 'at': '2026-11-16T09:30:00Z'}),
            dict(id='t_s', status='claimed', ready={'ok': True, 'branch': 'site/t_s-x', 'sha': 'sui1', 'at': '2026-11-16T09:00:00Z'}),
            dict(id='t_sl', status='claimed', ready={'ok': True, 'branch': 'eh2/r04', 'sha': 'sui2', 'at': '2026-11-16T08:00:00Z'}),
            dict(id='t_b', status='blocked', ready={'ok': True, 'branch': 'burst/t_b', 'sha': 'nob1', 'at': '2026-11-16T09:40:00Z'}),
            dict(id='t_n', status='claimed', ready={'ok': True, 'branch': 'eh/nopush', 'sha': 'none1', 'at': '2026-11-16T09:50:00Z'})]
    _sw = {'eng1': ('pushed', ''), 'sui1': ('pushed', 'auto_land (Suite repo)'), 'sui2': ('landed', 'auto_land (Suite repo)'),
           'nob1': ('not pushed', ''), 'none1': ('not pushed', '')}
    _d3 = free_deck([], _rw3, [], now=_epoch('2026-11-16T10:00:00Z'), dormant=set(), sha_of=_sw.get)
    ok([x['row'] for x in _d3['waits_for_lead']] == ['t_e', 't_n'] and _d3['counts']['waits'] == 2,
       "DECK-LANES: WAITS FOR LEAD lists only the engine repo's READY lines (and one no repo has, for its author to push)")
    ok([(x['row'], x['lander']) for x in _d3.get('other_landers', [])]
       == [('t_s', 'other lander: auto_land (Suite repo)'), ('t_b', 'other lander: burst_lander (fleet repo) - not pushed')]
       and _d3['counts'].get('other_landers') == 2,
       "DECK-LANES: a Suite-repo or burst/* READY is another lander's, counted apart; a landed Suite READY leaves both lists")
    _b3 = io.StringIO()
    with contextlib.redirect_stdout(_b3):
        show_free(dict(_d3, at='2026-11-16T10:00:00Z'))
    ok('WAITS FOR LEAD (2 ' in _b3.getvalue() and 'OTHER LANDERS (2 ' in _b3.getvalue()
       and 'other lander: auto_land (Suite repo)' in _b3.getvalue(),
       "DECK-LANES: the screen shows engine's count and the other landers' count apart")
    bl = {b['lane']: b for b in d['backlog']}
    ok(bl['site']['todo'] == 1 and bl['site']['unassigned'] == 1 and bl['site']['blocked'] == 1 and bl['free']['oldest_h'] == 6.0, 'BACKLOG per lane')
    _sm = seat_models(['2026-11-16T02:00:00Z night day orion pick opencode-go / opencode-go/beam-free for orion (x)',
                       '2026-11-16T02:30:00Z night day orion FREE-ROUTE pick orca / tencent/hy4-preview-free for orion (router.json)',
                       '2026-11-16T02:10:00Z night day opencode3 pick opencode-go / opencode-go/deepseek-v4.1-flash for opencode3 (y)',
                       '2026-11-16T02:11:00Z keeper not-ready opencode2 setup not complete'],
                      now=_epoch('2026-11-16T02:40:00Z'), key_of=lambda s_, p_, m_: {'orca': 'ORCA_KEY_A3'}.get(p_, 'OC_KEY_A3'))
    ok([(x['seat'], x['provider'], x['model'], x['key'], x['age_min']) for x in _sm]
       == [('opencode3', 'opencode-go', 'opencode-go/deepseek-v4.1-flash', 'OC_KEY_A3', 30), ('orion', 'orca', 'tencent/hy4-preview-free', 'ORCA_KEY_A3', 10)],
       'SEAT MODELS: the NEWEST pick of each seat pick with its key and age; a line that is no pick is skipped (%s)' % _sm)
    ok(agent_state({'health': 'working'}) == 'working' and agent_state({'health': 'dormant'}) == 'paused' and agent_state({'health': 'stopped'}) == 'stopped'
       and agent_state({'health': 'deaf'}) == 'idle' and agent_state({'health': 'far'}) == 'far', 'agent_ctl health -> state')

    # DORMANT-NOT-IDLE (engine 11-16): engine_standin is paused on the admin's word and still runs (a desktop app session),
    # so agent_ctl's list says health awake and the deck called it IDLE. The mode file is where the pause lives.
    import tempfile
    mp = os.path.join(tempfile.mkdtemp(prefix='ld_modes_'), 'agent_modes.json')
    json.dump({'standin_x': {'mode': 'paused', 'by': 'site'}, 'day_y': {'mode': 'day'}, 'res_z': {'mode': None}}, open(mp, 'w'))
    try:
        ok(dormant_seats(mp) == {'standin_x'} and dormant_seats(mp + '.nope') == set(),
           'DORMANT: the mode file names the paused seats (and a file that cannot be read names none)')
    finally:
        os.remove(mp)
        os.rmdir(os.path.dirname(mp))
    agents_d = agents + [ag('standin_x', 'awake', harness='desktop')]
    rows_d = rows + [{'id': 't_game', 'status': 'todo', 'lane': 'engine_standin', 'assignee': 'standin_x',
                      'created_at': '2026-11-15T03:00:00Z', 'title': 'the game'}]
    old = free_deck(agents_d, rows_d, [], now, dormant=set())          # the old read: no dormant signal at all
    ok('standin_x' in [a['agent'] for a in old['idle']] and 'standin_x' in [x['agent'] for x in old['depth']],
       'PLANT DORMANT-NOT-IDLE: with no dormant read a paused-but-running seat is listed IDLE and DEPTH (the old code)')
    new = free_deck(agents_d, rows_d, [], now, dormant={'standin_x'})
    ok('standin_x' not in [a['agent'] for a in new['idle']] and 'standin_x' not in [x['agent'] for x in new['depth']]
       and [(a['agent'], a['todo']) for a in new['dormant']] == [('standin_x', 1)]
       and new['counts']['dormant'] == 1 and new['counts']['idle'] == old['counts']['idle'] - 1,
       'PLANT DORMANT-NOT-IDLE: it leaves IDLE and DEPTH and gets one DORMANT line with its todo count')
    _buf = io.StringIO()
    with contextlib.redirect_stdout(_buf):
        show_free(dict(new, at='2026-11-15T04:30:00Z'))
    ok('DORMANT (1' in _buf.getvalue() and 'standin_x' in _buf.getvalue(),
       'PLANT DORMANT-NOT-IDLE: the screen shows the DORMANT line (a seat off on the admin\'s word is not idle)')

    js = json.loads(json.dumps(d))
    ok(js['schema'] == 'b4l.leader_deck/2' and all(k in js for k in ('idle', 'waits_for_lead', 'landing', 'working', 'depth', 'backlog')), '--json carries the six sections')

    # PLANTS (t_261117024535d7bab1, orion's FREE-MUTATE survivors at 0c9a7259): every expected call below is
    # written out by hand from the Wilson interval and the pooled rate, never read from the code's own answer.
    # orion's M3/M4 plants indexed ['median'] on what seat_calls actually returns (a sorted list) and its M6
    # needed hi == med/4 EXACTLY, unreachable with integer totals - these five plants are re-derived.
    ok(next(r['call'] for r in seat_calls([{'model': 'b', 'tasks': 20, 'useful': 19, 'answers': 20, 'minutes': 10}] +
                                          [{'model': 'a%d' % i, 'minutes': 10, 'answers': 0} for i in range(10)])) == 'OK',
       'a model with no tasks key adds 0 to the pool')      # M3: with 'or 1' med drops 19/20 to 19/30 and b's lo 0.8055 reads STRONG
    ok(next(r['call'] for r in seat_calls([{'model': 'z', 'tasks': 100, 'useful': 1, 'answers': 100, 'minutes': 10}] +
                                          [{'model': 'f%d' % i, 'tasks': 100, 'answers': 100, 'minutes': 10} for i in range(5)])) == 'STRONG',
       'a model with no useful key adds 0 to the pool')   # M4: with 'or 1' med rises 1/520 to 6/520 and z's lo 0.00224 no longer beats it
    ok(seat_calls([{'model': 'b', 'tasks': 15, 'useful': 5, 'answers': 15, 'minutes': 10}])[0]['call'] == 'OK',
       'a model of exactly min_tasks tasks is scored')   # M5: with '<=' the boundary seat reads WAIT; scoring starts AT 15
    ok(seat_calls([{'model': 'z', 'tasks': 100, 'useful': 0, 'answers': 100, 'minutes': 10}])[0]['call'] == 'OK',
       'a no-useful model is not STRONG in an all-no-useful pool')   # M7: its lo clamps to EXACTLY 0.0 and med is 0.0; with '>=' equality would read STRONG (n=100 probed: lo == 0.0, n=748 is not)
    ok(judge_runner({'runner': '0', 'open': 5, 'queued': 5,
                    'live': {'state': 'running', 'working': 1, 'agents': 5}},
                   [{'state': 'stopped'}, {'state': 'stopped'}, {'state': 'working'}])['call'] == 'THIN',
       'two stopped seats are THIN, not STARVED')   # M9: with '>= 2' this reads STARVED; three struck seats is the rule
    return n[0]


def main():
    if sys.argv[1:] == ['--selftest']:
        sys.exit(selftest())
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    d = sub.add_parser('deck')
    d.add_argument('--json', action='store_true')
    d.add_argument('--no-box', action='store_true')
    sub.add_parser('publish')
    sub.add_parser('reap')
    g = sub.add_parser('gauge')
    g.add_argument('--diff', action='store_true')
    g.add_argument('--since', type=float, default=None, help='with --diff: against the snapshot this many hours before the last')
    o = sub.add_parser('opt')
    o.add_argument('act', choices=['add', 'set', 'list'])
    o.add_argument('args', nargs='*')
    o.add_argument('--kind', default='leader')
    o.add_argument('--evidence', default='')
    o.add_argument('--status', default='found')
    a = ap.parse_args()
    if a.cmd == 'deck':                                       # 11-14 DECK-FREE: no runner room tables to reap first (GitHub is gone)
        dk = deck(not a.no_box)
        print(json.dumps(dk)) if a.json else show(dk)
    elif a.cmd == 'publish':
        publish()
        print('published')
    elif a.cmd == 'reap':
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane'))
        import fleet_queue as FQ
        import room_runner as RR
        tabs = {str(r): FQ.cc_read('room-r%s' % r) or {} for r in __import__('fleet_kept').ALL_RUNNERS}
        print('closed stale tables: %s' % (', '.join('r' + x for x in reap_stale(tabs, mark=lambda rr, rid, how: RR.mark_ended(rr, rid, how, read=FQ.cc_read, post=FQ.cc_post))) or 'none'))
    elif a.cmd == 'gauge':
        if a.diff:
            for r in gauge_diff(since_h=a.since):
                print('%-52s seats %s -> %s  per100min %s -> %s' % (r['model'][:52], r['seats'][0], r['seats'][1], r['per100min'][0], r['per100min'][1]))
        else:
            print(json.dumps(gauge_snapshot(seats())['models'])[:300])
    elif a.act == 'add':
        print(json.dumps(opt_add(a.args[0], a.kind, a.evidence, a.status)))
    elif a.act == 'set':
        print(json.dumps(opt_set(a.args[0], a.args[1], a.args[2] if len(a.args) > 2 else None)))
    else:
        for r in ledger():
            print('%s %s %-7s %-6s %s | %s' % (r.get('id'), r.get('at') or '-', r.get('status'), r.get('kind'), r.get('what'), r.get('evidence')))


if __name__ == '__main__':
    main()
