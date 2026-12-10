#!/usr/bin/env python3
"""fleet_ctl.py - the ONE control layer of the free fleet (engine, 2026-11-01).

The admin 11-01: "a control panel ... so in the future a small model could take control without breaking or losing herself".
On 11-01 a leader ran a second copy of the room windows on another repository, rewrote the rosters for it, and the
hunter sat idle for 21 hours because every start failed silently. Every rule that day broke is written into this file as
code, so the B4L Suite panel (FleetPanel) and any agent drive the fleet through the same guarded verbs.

    python tools/fleet_ctl.py status [--json] [--fast|--cached] everything in one document (--fast: skip ssh and gh;
                                                                --cached: the last document at once, refreshed behind)
    python tools/fleet_ctl.py plan <verb> [k=v ...] [--json]    what the verb would do, the guards it passed, and a token
    python tools/fleet_ctl.py do <verb> [k=v ...] --token T [--job]   run it (the token from plan, at most 10 minutes
                                                                old; --job always answers a job id at once)
    python tools/fleet_ctl.py run <verb> [k=v ...] [--job]      plan and do on one read of the facts (the doctor's call)
    python tools/fleet_ctl.py screen                            the ONE screen: the verdict first, windows, keys, output, hunter,
                                                                what the doctor did, the leader's rows, the verbs you may run
    python tools/fleet_ctl.py verbs [--json]                    every verb, its arguments and what it changes
    python tools/fleet_ctl.py tools [--gaps]                    THE TOOLS PANEL: every fleet tool by the question it answers
                                                                (--gaps: fleet-looking tools no row names yet)
    python tools/fleet_ctl.py job <id>                          a background job's state and the tail of its log
    python tools/fleet_ctl.py --selftest

Rules enforced here (each refusal says which):
  R1 the room windows run on ONE repository, the partner fleet (FLEET_REPO); never another (the 11-01 double windows);
  R2 a runner never gets a second window while one is running or queued on GitHub;
  R3 only the kept runners (0, 1, 2) are started;
  R4 every roster seat names a key its runner holds (HELD), and no roster names a paid key;
  R5 the kit is published only from a clean detached checkout of a pushed HEAD (never the working tree);
  R6 a hunt controller is stopped only by its PID after checking its command line (hunt_start kill); never pkill -f;
  R7 a mutating verb needs a plan token made from the same verb, arguments and fleet facts within 10 minutes;
  R8 one mutating job at a time per verb family; every verb and its result go to fleet_ctl.log (UTC);
  R9 nothing here touches money, the live bot, a key value or anything public; key NAMES only;
  R10 one instance per tool: a verb is refused while its tool (leader_restart, card_refill, autopilot, answers_judge) runs;
      NO-WAIT (11-11 20:4xZ, the admin: "what is the reason of wait"): the roster verbs wait only for another roster writer, never
      for a runner restart (it does not write the roster; a 35-min restart held 26 capped seats on their dead keys);
      a window restart only while a restart runs on one of the SAME windows (11-10).
  R12 Windows Python only: under WSL every verb is refused (11-04: a WSL kit.publish left a 'C:/kw' worktree in the repo).
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
HOME = os.path.expanduser('~/B4L/agents/engine')
LOG = os.path.join(HOME, 'fleet_ctl.log')
JOBS = os.path.join(HOME, 'fleet_ctl_jobs')
SECRET = os.path.join(HOME, 'fleet_ctl.secret')            # signs plan tokens; never leaves the laptop
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
PY = [sys.executable, '-X', 'utf8', '-B']

FLEET_REPO = 'xxxxxxxx/xxxxxxxxxxxxxxx'                    # R1: the one repository the room windows run on
OTHER_REPOS = ('xxxxxxxxx-glitch/xxxxxxxxxxxxxxxxx', 'Bull4Life/xxxxxxxxxxxxxxxxx')   # an agentfleet run here is a fault
PARTNER_TOKEN = os.path.expanduser('~/.b4l_partner_xxxxx_github.token')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT, HELD  # noqa: E402 (the one list of kept runners: tools/fleet_kept.py)  # R3
ROSTERS = ('ai_fleet.json',)
# 11-05 (the admin, through site: command windows kept opening on the screen): CREATE_NO_WINDOW and its own process group,
# never DETACHED_PROCESS. Windows ignores CREATE_NO_WINDOW beside DETACHED_PROCESS, so a detached job had no console and
# every ssh, git, gh or powershell it ran opened a console window of its own (the 5-minute status refresh among them).
HIDDEN = 0x08000000 | 0x00000200 if os.name == 'nt' else 0
LIVE_ROSTER = 'ai_fleet.json'                               # 11-01 (the admin): ONE AI fleet, one roster
ROSTER_DIR = os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane')
# R4: the keys each runner holds, from the partner workflow's room step (FLEET_OPERATING_RULES.md 3b). A live table's
# own `keys` field, when present, is the truth and replaces this.
# HELD: tools/fleet_kept.py (the partner workflow's room step, per runner)
TOKEN_TTL_S = 600
KIT_WT = 'C:/kw' if os.name == 'nt' else '/tmp/kw'


# ---------------------------------------------------------------------------------------------------------------- utils
def now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def sh(cmd, timeout=120, env=None, cwd=ROOT):
    """(code, stdout+stderr) of a command, no console window, never raises"""
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=timeout, env=env, **NOWIN)
        out = (r.stdout or b'').decode('utf-8', 'replace') + (r.stderr or b'').decode('utf-8', 'replace')
        return r.returncode, out
    except (OSError, subprocess.SubprocessError) as e:
        return 99, '%s: %s' % (type(e).__name__, e)


def tool(args, timeout=300):
    return sh(PY + [os.path.join(ROOT, 'tools', args[0])] + list(args[1:]), timeout)


def log(row):
    os.makedirs(HOME, exist_ok=True)
    row = dict(row, at=now())
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(json.dumps(row, sort_keys=True) + '\n')


def load(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def partner_env():
    try:
        tok = open(PARTNER_TOKEN, encoding='utf-8').read().strip()
    except OSError:
        return None
    return dict(os.environ, GH_TOKEN=tok)


def scrub(text):
    """a token never reaches a log or the panel, even if a tool echoes one"""
    try:
        tok = open(PARTNER_TOKEN, encoding='utf-8').read().strip()
        if tok:
            text = text.replace(tok, '<token>')
    except OSError:
        pass
    return re.sub(r'(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,})', '<token>', text)


# ---------------------------------------------------------------------------------------------------------------- reads
def tables():
    """per kept runner: its room table. ENGINE-CYCLE (b) (engine 11-05): one hub read takes 1.5-7 s under load, so 12
    of them in a row held the doctor's status read ~54 s; they are independent, so they run side by side (the same
    pattern fleet_queue.read_all uses)."""
    import fleet_queue as F
    from concurrent.futures import ThreadPoolExecutor
    runners = list(KEPT)
    with ThreadPoolExecutor(max_workers=min(8, len(runners) or 1)) as ex:
        got = dict(zip(runners, ex.map(lambda r: F.cc_read('room-r%s' % r), runners)))
    return {r: (got.get(r) or {}) for r in runners}


def roster_seats(name):
    d = load(os.path.join(ROSTER_DIR, name), {})
    return d.get('runners') or {}


def roster_faults(name, held=None):
    """R4: [fault text] for a roster: a seat (or its fallback) on a key its runner does not hold, a paid key, a Vercel
    model the router does not class free (Vercel's own price list; the admin 11-03: ling-3.1-flash-1019 lists Free, so
    the 11-01 'free only by its name' rule was wrong). With no router to read, the runner's money guard still decides."""
    import fleet_queue as F
    held = held or HELD
    out = []
    free_v = router_free('vercel')
    text = open(os.path.join(ROSTER_DIR, name), encoding='utf-8').read()
    out += ['names the paid key %s' % k for k in F.PAID_KEYS if k in text]
    seats_of = roster_seats(name)
    # 11-04: runners 3-9 of the 157-seat fleet sat in the live roster for a day (102 seats nobody ran) and sized the swap
    # spread (key_seats OC_KEY_A1 37 while 13 seats ran). The panel now says so instead of the leader finding it by hand.
    doc = json.loads(text)
    live = 'key_seats' in doc                               # the live roster (the one the runners swap by)
    ghost = sorted(r for r in seats_of if r not in KEPT)
    if live and ghost:
        out.append('runners %s are in the roster but not kept (%d seats nobody runs; roster_top5 --apply drops them)' % (
            ', '.join(ghost), sum(len(seats_of[r]) for r in ghost)))
    if live:
        cnt = {}
        for r in KEPT:
            for s in seats_of.get(r) or []:
                cnt[s.get('key')] = cnt.get(s.get('key'), 0) + 1
        ks = doc.get('key_seats') or {}
        # 11-10 22:5xZ (engine, Rule 0): key_seats also orders the SWAP seats a runner puts on a key, so a key with one home
        # seat can carry more swapped ones (r8 ran 10 working seats on the one Vercel key). A count above the home seats
        # passes only with the runner evidence written beside it (key_seats_measured {KEY: evidence}); one with none is
        # still a fault, as before.
        measured = {k for k, v in (doc.get('key_seats_measured') or {}).items() if str(v or '').strip()}
        wrong = sorted(k for k, n in ks.items() if n > cnt.get(k, 0) and n > 0 and k not in measured)
        if wrong:
            out.append('key_seats over the seats that run: %s (the swap spread is sized for seats that do not exist)' % ', '.join(
                '%s %d > %d' % (k, ks[k], cnt.get(k, 0)) for k in wrong))
    try:
        sys.path.insert(0, ROSTER_DIR)
        import room_check as RC
    except Exception:                                       # noqa: BLE001
        RC = None
    for r, seats in seats_of.items():
        if RC is not None:
            # 11-04 13:55Z: roster_top5 gave runner 4's lane seats a ninth field ('lane'); the runner refused all 10 and its
            # window ended in 3 minutes, twice. The runner's own slot check, run here, says so before a publish
            for s in seats:
                for why in RC.slot_problems(s):
                    out.append('r%s slot %s: the runner refuses it: %s' % (r, s.get('slot'), why))
                # 11-04 15:0xZ: hermes_room_try refuses a seat whose backups sit on another account's keys (its guard), so
                # all 10 Crouton seats of runner 4 ran no turn; the panel says so before a publish
                acct = re.search(r'_A(\d+)$', str(s.get('key') or ''))
                other = sorted({f.get('key') for f in s.get('fallback') or []
                                if acct and re.search(r'_A(\d+)$', str(f.get('key') or '')) and not str(f.get('key')).endswith('_A' + acct.group(1))})
                if other:
                    out.append('r%s slot %s: the runner refuses it: backup keys of another account than %s: %s' % (r, s.get('slot'), s.get('key'), ', '.join(other)))
        if r not in held:
            continue
        for s in seats:
            if s.get('key') not in held[r]:
                out.append('r%s slot %s: %s on %s, which runner %s does not hold (the seat never starts)' % (
                    r, s.get('slot'), s.get('model'), s.get('key'), r))
            for m in [s] + list(s.get('fallback') or []):
                if m.get('provider') == 'vercel' and free_v is not None and m.get('model') not in free_v:
                    out.append('r%s slot %s: Vercel model %s is not free on the Vercel price list (the router)' % (r, s.get('slot'), m.get('model')))
    return out


ROUTER_JSON = os.path.expanduser('~/B4L/agents/engine/router_home/census/router.json')


def router_free(provider, path=None):
    """the models the router classes free (not paid) for a provider, or None when the router cannot be read"""
    try:
        r = json.load(open(path or ROUTER_JSON, encoding='utf-8'))
    except (OSError, ValueError):
        return None
    return {m['model'] for m in r.get('models') or [] if m.get('provider') == provider and m.get('class') != 'paid'}


def held_now(tabs):
    """the keys each runner holds: its live table's `keys` when it has them, else HELD"""
    h = {r: set(HELD[r]) for r in KEPT}
    for r, t in tabs.items():
        if t.get('keys'):
            h[r] = set(t['keys'])
    return h


def repo_env(repo):
    """the environment a GitHub read of `repo` must carry: the partner's token for a partner-owned repository
    (fleet_offload's owner map), else None so gh uses our own login.

    GH-QUOTA (11-13): a partner repo read on OUR token spends our 5000 core calls an hour, and our quota was spent
    inside the hour that day while the partner's sat at 787/5000. Every run list here is a read of whatever repo
    the caller names, so the token is chosen from the repo, not from the caller's habit."""
    try:
        import fleet_offload as FO
        tok = FO._fleet_tok(repo)
    except Exception:                                        # noqa: BLE001 - a missing map only means our own token
        tok = ''
    return dict(os.environ, GH_TOKEN=tok) if tok else None


def gh_runs(repo, env=None, limit=15):
    if env is None:
        env = repo_env(repo)
    code, out = sh(['gh', 'run', 'list', '-R', repo, '--workflow', 'agentfleet.yml', '-L', str(limit), '--json',
                    'databaseId,status,conclusion,createdAt,displayTitle'], 90, env)
    if code:
        return None, scrub(out.strip()[-200:])
    try:
        return json.loads(out[out.index('['):]), ''
    except ValueError:
        return None, scrub(out.strip()[-200:])


def run_jobs(repo, run_id, env=None):
    """{runner: job status} of one run, from its jobs named 'room (N)': a run of runners [1, 2] can hold runner 1's job
    in progress while runner 2's waits, so the run's own status says nothing about one runner"""
    code, out = sh(['gh', 'run', 'view', str(run_id), '-R', repo, '--json', 'jobs'], 20, env)   # ENGINE-CYCLE 11-05: 90 s x 11 runs was the doctor's 26-min sit
    try:
        jobs = json.loads(out[out.index('{'):]).get('jobs') or []
    except ValueError:
        return None
    res = {}
    for j in jobs:
        m = re.match(r'room \((\d+)\)', j.get('name') or '')
        if m:
            res[m.group(1)] = j.get('status') or ''
    return res


def runners_of(title):
    m = re.search(r'room \[([\d,\s]*)\]', title or '')
    return [x.strip() for x in m.group(1).split(',') if x.strip()] if m else []


def par(fns, workers=12):
    """the results of the calls in order, run side by side (11-06, engine_helper: the doctor pass was 221 s of reads done in
    a row); one call, or a pool that cannot start, runs them in a row as before. A call that raises raises here."""
    fns = list(fns)
    if len(fns) < 2:
        return [f() for f in fns]
    try:
        from concurrent.futures import ThreadPoolExecutor
        ex = ThreadPoolExecutor(max_workers=max(1, min(workers, len(fns))))
        futs = [ex.submit(f) for f in fns]
    except RuntimeError:                                    # the pool cannot start a thread
        return [f() for f in fns]
    try:
        return [f.result() for f in futs]
    finally:
        ex.shutdown(wait=True)


ROOM_CONFIRM_S = 600   # HUB-READS (engine 11-13): a room fact is confirmed against GitHub at most once per 10 min.
                       # The hub's room-r<N> table answers FIRST (tools/room_state.py: state, run id, seats, the queue);
                       # GitHub is asked to dispatch, and to confirm a room whose table is older than this window.
_ROOM_GH = {}          # {(kind, key): (at, value)}


def gh_cached(kind, key, fn, ttl=None, force=False):
    """one GitHub read about a room, kept ROOM_CONFIRM_S so a fleet pass cannot buy the same fact twice.

    HUB-READS' rule: the hub answers first, GitHub at most once per 10 min - and at once (force) when a room's own
    table is stale, because then the confirm is the only answer there is. Measured 11-13: the fleet spent ~2,600 core
    calls an hour, and a status pass asked the same run list again and again inside the window."""
    ttl = ROOM_CONFIRM_S if ttl is None else ttl
    hit = _ROOM_GH.get((kind, key))
    now = time.time()
    if hit and not force and now - hit[0] < ttl:
        return hit[1]
    val = fn()
    _ROOM_GH[(kind, key)] = (now, val)
    return val


def window_gh(fast=False):
    """(runs, github facts, faults): the GitHub half of window_facts. It needs no table, so status reads it beside the tables;
    its two run lists, and each live run's jobs, are asked side by side (in a row they took 41 s). ENGINE-CYCLE (engine 11-05):
    one `gh run view` per run in a row took 26 min when GitHub hung (11 calls x 90 s); only a run whose title names a KEPT
    runner can say anything about one, and a call that fails is answered by the run's own status (each bounded by 20 s)."""
    github, faults, runs = {}, [], []
    if fast:
        return runs, github, faults
    env = partner_env()
    stale = []
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import room_state as RS
        stale = RS.needs_confirm(RS.rooms(KEPT))     # the rooms the hub has not heard from inside the window
    except Exception:                                   # noqa: BLE001 (an unread hub is no reason to skip the confirm)
        stale = []
    lists = par([lambda: gh_cached("runs", FLEET_REPO, lambda: gh_runs(FLEET_REPO, env), force=bool(stale))]
                + [lambda repo=repo: gh_runs(repo, None, 5) for repo in OTHER_REPOS[:1]])
    runs, err = lists[0]
    github[FLEET_REPO] = err or 'ok'
    runs = runs or []
    for repo, (other, err2) in zip(OTHER_REPOS[:1], lists[1:]):
        live = [x for x in (other or []) if x.get('status') in ('in_progress', 'queued', 'pending', 'waiting')]
        github[repo] = err2 or ('%d live' % len(live))
        for x in live:
            faults.append('R1: an agentfleet run %s is %s on %s (windows run on %s only): cancel it' % (
                x['databaseId'], x['status'], repo, FLEET_REPO))
    open_runs = [(x, sorted(set(runners_of(x.get('displayTitle'))) & set(KEPT))) for x in runs if x.get('status') != 'completed']
    asked = [(x, w) for x, w in open_runs if w]
    got = par([lambda x=x: gh_cached('jobs', (FLEET_REPO, str(x['databaseId'])),
                                        lambda: run_jobs(FLEET_REPO, x['databaseId'], env), force=bool(stale))
                for x, _w in asked])
    byid = {id(x): j for (x, _w), j in zip(asked, got)}
    for x, wanted in open_runs:
        jobs = byid.get(id(x))
        x['jobs'] = jobs if jobs is not None else {r: x['status'] for r in wanted}
    return runs, github, faults


def window_facts(tabs, fast=False, gh=None):
    """per kept runner: its table, the partner runs that hold or wait for it, and faults (R1, R2). gh: window_gh()'s answer when
    the caller already read it beside the tables"""
    runs, github, gh_faults = gh if gh is not None else window_gh(fast)
    facts = {'runners': {}, 'faults': list(gh_faults), 'github': dict(github)}
    for r in KEPT:
        t = tabs.get(r) or {}
        mine = [dict(x, status=x['jobs'][r]) for x in runs
                if x.get('status') != 'completed' and r in (x.get('jobs') or {}) and x['jobs'][r] != 'completed']
        agents = t.get('agents') or []
        row = {'state': t.get('state') or 'none', 'run': str(t.get('run') or ''), 'roster': t.get('roster'), 'at': t.get('at'),
               'until': t.get('until'), 'room': t.get('room'), 'keys': t.get('keys') or [],
               'working': sum(1 for a in agents if a.get('state') == 'working'), 'seats': len(agents),
               'queue': t.get('queue') or {}, 'github': [{'run': str(x['databaseId']), 'status': x['status'],
                                                          'created': x['createdAt']} for x in mine]}
        inprog = [x for x in mine if x['status'] == 'in_progress']
        if len(inprog) > 1:
            facts['faults'].append('R2: runner %s has %d windows in progress (%s)' % (r, len(inprog), ', '.join(str(x['databaseId']) for x in inprog)))
        if t.get('roster') and t.get('roster') != LIVE_ROSTER and t.get('state') == 'running':
            facts['faults'].append('runner %s runs %s; the kept windows run %s (the layers room returns other cards SPENT)' % (r, t.get('roster'), LIVE_ROSTER))
        facts['runners'][r] = row
    return facts


def seat_rows(tabs):
    out = []
    t_now = time.time()
    for r, t in tabs.items():
        for a in t.get('agents') or []:
            lc = a.get('last_call')
            age = None
            if lc:
                try:
                    age = int((t_now - time.mktime(time.strptime(lc, '%Y-%m-%dT%H:%M:%SZ')) + time.timezone) / 60)
                except ValueError:
                    age = None
            out.append({'runner': r, 'agent': a.get('agent'), 'model': a.get('model'), 'provider': a.get('provider'),
                        'key': a.get('key'), 'state': a.get('state'), 'last_call_min': age, 'passed': a.get('passed'),
                        'starts': a.get('starts'), 'cooling_until': a.get('cooling_until'), 'task': a.get('task'),
                        'note': scrub(str(a.get('note') or ''))[:160],
                        'dead': bool((a.get('starts') or 0) >= 2 and not lc)})
    return out


def card_facts():
    import card_refill as C
    st = load(C.STATE, {'used': []})
    used = set(st.get('used') or [])
    pools = {'topics': (sum(t[0] not in used for t in C.TOPICS), len(C.TOPICS)),
             'mechanism': (sum(C.mech_card(i)[0] not in used for i in range(len(C.MECH_BRIEFS) * 5)), len(C.MECH_BRIEFS) * 5),
             'grid': (sum(C.grid_card(i)[0] not in used for i in range(len(C.GRID_BRIEFS) * 5)), len(C.GRID_BRIEFS) * 5),
             'rule': (sum(C.rule_card(i)[0] not in used for i in range(len(C.FAMILIES) * len(C.ANGLES))), len(C.FAMILIES) * len(C.ANGLES))}
    passes = [int(m.group(1)) for u in used for m in [re.search(r' pass (\d+)$', u)] if m]
    return {'pools_left': {k: {'left': a, 'of': b} for k, (a, b) in pools.items()}, 'used': len(used),
            'refine_pass': max(passes) if passes else 1, 'refine_cards': len(passes), 'endless': True}


def hunter_facts(fast=False):
    st = load(os.path.join(HOME, 'autopilot_state.json'), {'started': [], 'recorded': {}})
    board = load(os.path.join(HOME, 'scoreboard.json'), [])
    out = {'autopilot': {'started': st.get('started') or [], 'recorded': st.get('recorded') or {}},
           'scoreboard_rows': len(board), 'controllers': None, 'homes': []}
    try:
        import autopilot as A
        out['best_stacks'] = {c: A.stack_key(k) for c, k in A.best_stacks(board).items()}
        out['next'] = None
    except Exception as e:                                  # noqa: BLE001
        out['best_stacks'] = {'error': str(e)[:80]}
    if fast:
        return out
    code, txt = sh(['ssh', '-o', 'ConnectTimeout=15', 'vultr',
                    "ps -eo pid,lstart,args | grep '[c]oin_hunt.py run'; echo ===; "
                    "for h in ~/engine_loop/ap_* ~/engine_loop/cs_*; do [ -d \"$h\" ] || continue; "
                    "echo \"$(basename $h)|$(tail -1 $h/run.log 2>/dev/null | cut -c1-220)\"; done"], 60)
    if code:
        out['controllers'] = 'ssh failed: %s' % txt.strip()[-120:]
        return out
    ps, _, homes = txt.partition('===')
    out['controllers'] = [{'pid': ln.split()[0], 'tag': ln.split()[-1], 'started': ' '.join(ln.split()[1:6])}
                          for ln in ps.strip().splitlines() if ln.strip()]
    out['homes'] = [{'home': ln.split('|', 1)[0], 'last': ln.split('|', 1)[1] if '|' in ln else ''}
                    for ln in homes.strip().splitlines() if ln.strip()]
    return out


def orch_facts():
    o = load(os.path.join(HOME, 'orchestrator_state.json'), {})
    age = None
    try:
        age = int((time.time() - (time.mktime(time.strptime(o['at'], '%Y-%m-%dT%H:%M:%SZ')) - time.timezone)) / 60)
    except (KeyError, ValueError):
        pass
    tail = []
    try:
        with open(os.path.join(HOME, 'orchestrator.log'), encoding='utf-8') as f:
            tail = [ln.rstrip()[:300] for ln in f.readlines()[-5:]]
    except OSError:
        pass
    return {'state': o, 'age_min': age, 'paused': os.path.exists(os.path.join(HOME, 'ORCH_STOP')), 'log_tail': tail}


def research_facts():
    judged = os.path.join(HOME, 'judged_rules.jsonl')
    n = p = 0
    try:
        with open(judged, encoding='utf-8') as f:
            for ln in f:
                n += 1
                p += '"PASS"' in ln
    except OSError:
        pass
    return {'rules_judged': n, 'rules_passed': p,
            'note': 'rules are judged by event_study (direction); 0 pass is the known result: the gain is in the ladder (hunter), not entry rules'}


def kit_facts():
    code, head = sh(['git', 'rev-parse', '--short=8', 'HEAD'], 30)
    code2, sb = sh(['git', '--no-optional-locks', 'status', '-sb', '--', 'compute/fleet_kit'], 30)
    last = None
    try:
        with open(LOG, encoding='utf-8') as f:
            for ln in f:
                if '"kit.publish"' in ln and '"ok": true' in ln:
                    last = json.loads(ln)
    except OSError:
        pass
    dirty = [ln for ln in sb.splitlines()[1:] if ln.strip()]
    return {'head': head.strip(), 'branch_line': (sb.splitlines() or [''])[0], 'kit_dirty_files': len(dirty),
            'last_publish': {'at': last.get('at'), 'sha': last.get('sha'), 'head': last.get('head')} if last else None,
            'roster_faults': {name: roster_faults(name) for name in ROSTERS}}


KEYS_CACHE = os.path.join(HOME, 'fleet_ctl_keys.json')
KEYS_MAX_AGE_S = 600


def keys_facts(refresh=True):
    """the key budget (tools/fleet_budget.py --json, day average per hour against each key's hold). The read takes minutes,
    so status serves the cached copy and starts one background refresh when it is older than 10 minutes"""
    d = load(KEYS_CACHE, None)
    age = None
    if d:
        try:
            age = int(time.time() - (time.mktime(time.strptime(d['at'], '%Y-%m-%dT%H:%M:%SZ')) - time.timezone))
        except (KeyError, ValueError):
            age = None
    lock = KEYS_CACHE + '.lock'
    stale_lock = os.path.exists(lock) and time.time() - os.path.getmtime(lock) > 900
    if refresh and (age is None or age > KEYS_MAX_AGE_S) and (not os.path.exists(lock) or stale_lock):
        open(lock, 'w').write(now())
        code = ("import subprocess,os,sys;r=subprocess.run([sys.executable,'-X','utf8','-B','tools/fleet_budget.py','--json'],"
                "capture_output=True,text=True,encoding='utf-8',timeout=600);"
                "o=(r.stdout or '').strip().splitlines();"
                "t=%r+'.tmp';open(t,'w',encoding='utf-8').write(o[-1] if o and o[-1].startswith('{') else '');"
                "os.replace(t,%r) if os.path.getsize(t) else os.remove(t);os.remove(%r)" % (KEYS_CACHE, KEYS_CACHE, lock))
        subprocess.Popen(PY + ['-c', code], cwd=ROOT, creationflags=HIDDEN, close_fds=True)
    keys = (d or {}).get('keys') or {}
    return {'at': (d or {}).get('at'), 'age_s': age, 'refreshing': os.path.exists(lock), 'keys': keys,
            'over': [k for k, v in keys.items() if str(v.get('action', '')).startswith('over')]}


def jobs_list(n=8):
    out = []
    if not os.path.isdir(JOBS):
        return out
    for name in sorted(os.listdir(JOBS))[-n:]:
        if name.endswith('.json'):
            out.append(load(os.path.join(JOBS, name), {}))
    return out


def compute_facts(fast=False):
    """the GitHub compute runners: the hunt and study runs (studies/out/*_runs.jsonl, newest last) and the runs open now
    on each study pool (the hunter's rounds send their arms there)"""
    def tail(path, n=6):
        rows = []
        try:
            with open(os.path.join(ROOT, path), encoding='utf-8') as f:
                for ln in f.readlines()[-n:]:
                    try:
                        x = json.loads(ln)
                        rows.append({k: x.get(k) for k in ('name', 'slug', 'run', 'repo', 'ts', 'label', 'objective') if k in x})
                    except ValueError:
                        pass
        except OSError:
            pass
        return rows[::-1]
    out = {'hunt_runs': tail('studies/out/std_hunt_runs.jsonl'), 'eval_runs': tail('studies/out/std_eval_runs.jsonl'), 'pools': {}}
    if not fast:
        for repo, env in (('xxxxxxxxx-glitch/xxxxxxxxxxxxxxxxx', None), (FLEET_REPO, partner_env())):
            code, txt = sh(['gh', 'run', 'list', '-R', repo, '-L', '40', '--json', 'status,workflowName'], 90, env)
            try:
                rows = json.loads(txt[txt.index('['):])
                live = [x for x in rows if x.get('status') != 'completed']
                byw = {}
                for x in live:
                    byw[x.get('workflowName')] = byw.get(x.get('workflowName'), 0) + 1
                out['pools'][repo] = {'open': len(live), 'by_workflow': byw}
            except ValueError:
                out['pools'][repo] = {'error': scrub(txt.strip()[-120:])}
    return out


STATUS_CACHE = os.path.join(HOME, 'fleet_ctl_status.json')


def status_cached(fresh_s=60, max_s=900):
    """the last full status at once (the full read takes ~40 s: gh and ssh): under fresh_s old it is served as it is; older
    than that a background refresh starts and the cached copy is served with its age; none, or older than max_s: read now"""
    d = load(STATUS_CACHE, None)
    age = None
    if d:
        try:
            age = int(time.time() - (time.mktime(time.strptime(d['at'], '%Y-%m-%dT%H:%M:%SZ')) - time.timezone))
        except (KeyError, ValueError):
            age = None
    if d is None or age is None or age > max_s:
        return write_status(status())
    if age > fresh_s:
        lock = STATUS_CACHE + '.lock'
        if not os.path.exists(lock) or time.time() - os.path.getmtime(lock) > 300:
            open(lock, 'w').write(now())
            code = ("import sys,os;sys.path.insert(0,'tools');import fleet_ctl as C\n"
                    "try:\n C.write_status(C.status())\nfinally:\n os.remove(%r)" % lock)
            subprocess.Popen(PY + ['-c', code], cwd=ROOT, creationflags=HIDDEN, close_fds=True)
    return dict(d, cache_age_s=age)


def write_status(d):
    tmp = STATUS_CACHE + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(d, f, default=str)
    os.replace(tmp, STATUS_CACHE)
    return dict(d, cache_age_s=0)


def recent_actions(n=15):
    try:
        with open(LOG, encoding='utf-8') as f:
            rows = f.readlines()[-n:]
    except OSError:
        return []
    out = []
    for ln in rows:
        try:
            out.append(json.loads(ln))
        except ValueError:
            pass
    return out[::-1]


def roster_agents():
    """the AI fleet's agents: the seats of ai_fleet.json (an agent is a seat; a runner only hosts agents)"""
    try:
        return sum(len(v) for v in json.load(open(os.path.join(ROSTER_DIR, LIVE_ROSTER), encoding='utf-8'))['runners'].values())
    except (OSError, ValueError, KeyError):
        return 0


MINT_REPO = 'xxxxxxxxx-glitch/xxxxxxxx'                     # the mint runners: mandatory, watched only, never driven from here


def mint_facts(fast=False):
    """THE MINT RUNNERS (xxxxxxxx's scheduled workflows: verify + mint, the signed chain state, the drain, the peg watch). They
    must always run; this reads their last run per workflow and never starts, stops or counts them with the other fleets."""
    if fast:
        return {'repo': MINT_REPO, 'workflows': None}
    code, txt = sh(['gh', 'run', 'list', '-R', MINT_REPO, '-L', '30', '--json', 'workflowName,status,conclusion,createdAt'], 90)
    try:
        rows = json.loads(txt[txt.index('['):])
    except ValueError:
        return {'repo': MINT_REPO, 'workflows': None, 'error': scrub(txt.strip()[-120:])}
    last = {}
    for x in rows:                                            # newest first: the first row of a workflow is its last run
        last.setdefault(x.get('workflowName'), {'status': x.get('status'), 'conclusion': x.get('conclusion'), 'at': x.get('createdAt')})
    return {'repo': MINT_REPO, 'workflows': last,
            'failed': sorted(k for k, v in last.items() if v['status'] == 'completed' and v['conclusion'] not in ('success', 'skipped'))}


def queue_doc():
    """the queue status document, read in this process (11-06, engine_helper: the subprocess of `fleet_queue.py status --json`
    took 36 s of the doctor's pass and re-read the tables); {'error': ...} when it cannot be read"""
    try:
        import fleet_queue as F
        return json.loads(json.dumps(F.status_doc()))
    except Exception as e:                                  # noqa: BLE001
        return {'error': str(e)[:120]}


def status(fast=False):
    """the whole status. 11-06 (engine_helper, the doctor pass took 221 s): the fact blocks are independent reads (hub, gh, ssh,
    git), so they run side by side"""
    names = ['gh', 'tables', 'cards', 'hunter', 'orchestrator', 'research', 'kit', 'jobs', 'keys', 'compute', 'mint', 'queue']
    calls = [lambda: window_gh(fast), tables, card_facts, lambda: hunter_facts(fast), orch_facts, research_facts, kit_facts,
             jobs_list, lambda: keys_facts(refresh=not fast), lambda: compute_facts(fast), lambda: mint_facts(fast), queue_doc]
    got = dict(zip(names, par(calls)))
    tabs = got['tables']
    w = window_facts(tabs, fast, got['gh'])
    seats = seat_rows(tabs)
    doc = {'schema': 'b4l.fleet_ctl_status/1', 'at': now(), 'fleet_repo': FLEET_REPO, 'kept': list(KEPT),
           'windows': w, 'seats': seats, 'cards': got['cards'], 'hunter': got['hunter'], 'orchestrator': got['orchestrator'],
           'research': got['research'], 'kit': got['kit'], 'jobs': got['jobs'], 'keys': got['keys'],
           'actions': recent_actions(), 'compute': got['compute'], 'mint': got['mint'], 'queue': got['queue']}
    faults = list(w['faults'])
    for name, fl in doc['kit']['roster_faults'].items():
        faults += ['R4 %s: %s' % (name, x) for x in fl]
    for k in doc['keys']['over']:
        faults.append('key %s is over its hold: %s' % (k, doc['keys']['keys'][k]['action']))
    if isinstance(doc['hunter'].get('controllers'), list) and not doc['hunter']['controllers']:
        faults.append('the hunter is idle (0 controllers): plan hunter.step')
    fleet_off = os.path.exists(os.path.join(HOME, 'FLEET_OFF'))
    if (doc['orchestrator'].get('age_min') or 0) > 30 and not fleet_off:     # paused with the fleet by the admin's stop: not a fault
        faults.append('the orchestrator wrote no cycle for %s minutes' % doc['orchestrator']['age_min'])
    working = sum(x['working'] for x in w['runners'].values())
    seats_n = sum(x['seats'] for x in w['runners'].values())
    opens = {r['runner']: r.get('open', 0) for r in (doc['queue'].get('runners') or [])}
    if sum(opens.values()) < 12 and not fleet_off:     # the admin's stop: no cards wanted while the AI fleet is OFF
        faults.append('only %d open cards on the kept runners: plan cards.refill' % sum(opens.values()))
    for wf in doc['mint'].get('failed') or []:
        faults.append('MINT: %s failed its last run: read it on %s (the mint runners are never stopped from here)' % (wf, MINT_REPO))
    doc['summary'] = {'working': working, 'seats': seats_n, 'open_cards': opens, 'faults': len(faults),
                      'word': 'OK' if not faults else ('FAULT' if any(f.startswith(('R1', 'R2', 'R4', 'MINT')) for f in faults) else 'ATTENTION')}
    # 11-01 (the admin): three fleets, never mixed. The AI fleet counts AGENTS (a runner only hosts them); the compute fleet counts
    # JOBS; the mint runners count their workflows' last runs
    pools = doc['compute'].get('pools') or {}
    ctl = doc['hunter'].get('controllers')
    doc['fleets'] = {
        'ai_fleet': {'agents_working': working, 'agents': roster_agents(), 'off': fleet_off,
                     'roster': LIVE_ROSTER, 'hosted_on': FLEET_REPO},
        'compute_fleet': {'jobs_open': (pools.get('xxxxxxxxx-glitch/xxxxxxxxxxxxxxxxx') or {}).get('open'),
                          'hunt_controllers': len(ctl) if isinstance(ctl, list) else None, 'repo': 'xxxxxxxxx-glitch/xxxxxxxxxxxxxxxxx'},
        'mint': {'workflows': len(doc['mint'].get('workflows') or {}), 'failed': doc['mint'].get('failed'), 'repo': MINT_REPO}}
    doc['faults'] = faults
    return doc


# --------------------------------------------------------------------------------------------------------------- verbs
def _runners_arg(a):
    rs = [x.strip() for x in str(a.get('runners') or a.get('runner') or '').split(',') if x.strip()]
    return rs


def g_runners_kept(a, f):
    rs = _runners_arg(a)
    if not rs:
        return 'name runners=0,1,2 (any of the kept)'
    bad = [r for r in rs if r not in KEPT]
    return ('R3: runners %s are not kept (%s)' % (','.join(bad), ','.join(KEPT))) if bad else ''


def g_no_live_window(a, f):
    for r in _runners_arg(a):
        row = f['windows']['runners'].get(r) or {}
        live = [g for g in row.get('github') or [] if g['status'] in ('in_progress', 'queued', 'pending', 'waiting')]
        if live:
            return 'R2: runner %s already has window %s (%s) on GitHub: it takes new cards by itself; stop it first to restart' % (
                r, live[0]['run'], live[0]['status'])
        if row.get('state') == 'running':
            return 'R2: runner %s has a running table (run %s): stop it first' % (r, row.get('run'))
    return ''


def g_roster_clean(a, f):
    name = a.get('roster') or LIVE_ROSTER
    if name not in ROSTERS:
        return 'roster %s is not one of %s' % (name, ', '.join(ROSTERS))
    fl = roster_faults(name)
    return ('R4: %s: %s' % (name, '; '.join(fl[:3]))) if fl else ''


def g_stop_target(a, f):
    rs = _runners_arg(a)
    if len(rs) != 1 or rs[0] not in KEPT:
        return 'name one kept runner: runner=0|1|2'
    row = f['windows']['runners'][rs[0]]
    if row.get('state') != 'running' or not row.get('run'):
        return 'runner %s has no running window to stop' % rs[0]
    return ''


def g_head_pushed(a, f):
    code, sb = sh(['git', '--no-optional-locks', 'status', '-sb'], 30)
    first = (sb.splitlines() or [''])[0]
    if 'ahead' in first:
        return 'R5: HEAD is not pushed (%s): push first, the kit is packed from HEAD' % first
    code, d = sh(['git', 'diff', '--name-only', 'HEAD', '--', 'compute/fleet_kit'], 30)
    if code == 99:                       # 11-06 (engine_helper's audit): a timeout came back as 'TimeoutExpired', read as a file
        code, d = sh(['git', 'diff', '--name-only', 'HEAD', '--', 'compute/fleet_kit'], 90)
        if code == 99:
            return 'R5: git diff timed out twice (30 s, 90 s): the machine is loaded; try again'
    # 11-04: git's "warning: in the working copy of '...', LF will be replaced by CRLF" (stderr) read as file names
    d = [ln.strip() for ln in d.splitlines() if ln.strip() and not ln.startswith('warning:')]
    if d:
        return 'R5: compute/fleet_kit has uncommitted changes (%s): commit or drop them; the kit is HEAD only' % ', '.join(d[:4])
    if os.path.isdir(KIT_WT) and os.listdir(KIT_WT):     # an EMPTY one is a leftover: the publish clears it first and last
        return 'R5: %s exists (a publish is running or was left): wait, or remove that folder' % KIT_WT
    return g_roster_clean({'roster': LIVE_ROSTER}, f)


LAND_LOCK = os.path.expanduser('~/B4L_work/land_suite.lock')          # the suite's lander (tools/landguard.py in b4l-suite)


def landing_holds(path=LAND_LOCK):
    """'' when no landing holds the machine, else the R11 sentence. The lock is '<pid> <since>'; a lock whose pid is gone is
    stale and holds nobody; a lock that cannot be read holds the machine (fail closed, as landguard)."""
    try:
        text = open(path, encoding='utf-8').read().strip()
    except OSError:
        return ''
    parts = text.split(None, 1)
    pid = parts[0] if parts and parts[0].isdigit() else ''
    if pid and os.name == 'nt':
        code, out = sh(['tasklist', '/FI', 'PID eq %s' % pid, '/NH'], 20)
        live = code != 0 or pid in out
    elif pid:
        try:
            os.kill(int(pid), 0)
            live = True
        except PermissionError:
            live = True
        except OSError:
            live = False
    else:
        live = True
    return ('R11: a landing or build holds the machine (%s, pid %s): wait for it to end' % (path, pid or '?')) if live else ''


def g_pid(a, f):
    pid = str(a.get('pid') or '')
    if not pid.isdigit():
        return 'name pid=<controller pid> (from status hunter.controllers)'
    ctl = f['hunter'].get('controllers')
    if not isinstance(ctl, list):
        return 'R6: the hunt controllers could not be read on the box (%s): nothing is stopped blind' % ctl
    if pid not in {c['pid'] for c in ctl}:
        return 'R6: pid %s is not a hunt controller on the box (%s)' % (pid, ', '.join(c['pid'] for c in ctl) or 'none')
    return ''


def g_batch(a, f):
    b = str(a.get('batch') or '24')
    return '' if b.isdigit() and 1 <= int(b) <= 60 else 'batch must be 1..60'


def g_none(a, f):
    return ''


def running_lines(names):
    """[(tool file, pid, command line)] of the named tools running on the laptop now"""
    if os.name != 'nt':
        return []
    ps = ("Get-CimInstance Win32_Process -Filter \"Name like 'python%'\" | "
          "ForEach-Object { '{0} {1}' -f $_.ProcessId, $_.CommandLine }")
    code, out = sh(['powershell', '-NoProfile', '-Command', ps], 60)
    got = []
    for line in out.splitlines():
        pid, _, cmdline = line.strip().partition(' ')
        for n in names:                                       # a job wrapper and its tool both count: both mean busy
            if runs_tool(cmdline, n) and pid.isdigit() and int(pid) != os.getpid():
                got.append((n, pid, cmdline))
    return got


def runs_tool(cmdline, name):
    """True when the command line names the tool file itself (11-10, engine): a pytest of tools/test_roster_reseat.py
    and test_kill_roster_reseat_187.py also hold the text 'roster_reseat', and R10 read that test run as a reseat and
    refused every window restart for 20 min while 103 seats waited. The name must start after a path mark, a quote or a
    space, and end at one."""
    return re.search(r"(?:^|[\s'\"/\\])%s(?=$|[\s'\",])" % re.escape(name), cmdline) is not None


def running_tools(names):
    """{tool file: [pids]} of the named tools running on the laptop now (R10: one instance per tool)"""
    hits = {}
    for n, pid, _ in running_lines(names):
        hits.setdefault(n, []).append(pid)
    return hits


def restart_runners(cmdline):
    """the runners a leader_restart command line works on: its --only list; None (every runner) without one"""
    m = re.search(r"--only'?,?\s*'?([0-9][0-9,]*)", cmdline)
    return set(m.group(1).strip(',').split(',')) if m else None


def g_restart_apart(a, f):
    """R10 for the window verbs (11-10, engine; Rule 0): two restarts may never work on ONE window, but a restart of r0
    held the lanes r3-r11 for 50 min (one 27-min drain after another, 15:23Z and 15:26Z) while 78 seats waited. A running
    leader_restart refuses only a request that shares a runner with it (or when either names no runner list)."""
    want = set(_runners_arg(a))
    busy = []
    for _, pid, line in running_lines(('leader_restart.py',)):
        theirs = restart_runners(line)
        if theirs is None or not want or theirs & want:
            busy.append('%s (runners %s)' % (pid, ','.join(sorted(theirs, key=int)) if theirs else 'all'))
    return ('R10: leader_restart.py already running on the same windows (pid %s): wait for it to end' % ', '.join(busy)) if busy else ''


def g_one_instance(*names):
    def g(a, f):
        hits = running_tools(names)
        return ('R10: %s already running (pid %s): wait for it to end' % (
            ', '.join(hits), ', '.join(p for v in hits.values() for p in v))) if hits else ''
    g.__name__ = 'g_one_instance(%s)' % ','.join(names)
    return g


def g_reseat(a, f):
    """roster.reseat: a key NAME the roster uses, an optional model, and a roster file with no hand edit waiting (the verb
    commits that one file, so it must hold only its own change)"""
    key, model = str(a.get('key') or ''), a.get('model')
    if not re.match(r'^[A-Z0-9_]{3,40}$', key):
        return 'name key=<KEY NAME> (a name, never a value)'
    # 11-08 (burn review; the 11-04 inkling revert): a reseat moves seats fleet-wide, so it carries its reason, and a
    # laptop probe is never one (read the runner seats' calls first). fleet_doctor passes its D1/D2 reason here.
    why = str(a.get('why') or '').strip()
    if len(why) < 8 or 'laptop' in why.lower():
        return "R6: name why=<the runner seats' failing calls on %s (count, error, window)>; a laptop probe is not evidence" % key
    text = open(os.path.join(ROSTER_DIR, LIVE_ROSTER), encoding='utf-8').read()
    if '"%s"' % key not in text or (model and '"%s"' % model not in text):
        return 'the roster has no seat or fallback on %s%s' % (key, (' ' + model) if model else '')
    code, d = sh(['git', 'diff', '--name-only', 'HEAD', '--', 'compute/fleet_kit/room_lane/' + LIVE_ROSTER], 30)
    if d.strip():
        return 'R5: %s has uncommitted edits: commit or drop them first (this verb commits that file)' % LIVE_ROSTER
    return ''


def g_roster_committed(a, f):
    """a verb that commits the roster file needs it free of hand edits (it commits only that file)"""
    code, d = sh(['git', 'diff', '--name-only', 'HEAD', '--', 'compute/fleet_kit/room_lane/' + LIVE_ROSTER], 30)
    return ('R5: %s has uncommitted edits: commit or drop them first (this verb commits that file)' % LIVE_ROSTER) if d.strip() else ''


def c_reseat(a):
    cmd = PY + ['tools/roster_reseat.py', '--key', str(a['key']), '--apply', '--commit']
    if a.get('model'):
        cmd += ['--model', str(a['model'])]
    if a.get('why'):
        cmd += ['--why', str(a['why'])[:200]]
    return cmd


def c_uncap(a):
    cmd = PY + ['tools/roster_reseat.py', '--key', str(a['key']), '--uncap', '--apply', '--commit']
    if a.get('why'):
        cmd += ['--why', str(a['why'])[:200]]
    return cmd


def c_window_start(a):
    rs = _runners_arg(a)
    code = ("import sys;sys.path.insert(0,'tools');import fleet_queue as F;"
            "sys.exit(F.dispatch(%r,%r))" % (rs, a.get('roster') or LIVE_ROSTER))
    return PY + ['-c', code]


def stop_run(row):
    """the run to stop: the window GitHub says is in progress for this runner (the hub table can name an older run), else the table's"""
    live = [g['run'] for g in row.get('github') or [] if g['status'] == 'in_progress']
    return live[0] if live else row.get('run')


def c_window_stop(a):
    r = _runners_arg(a)[0]
    return PY + ['tools/fleet_queue.py', 'stop', '--runner', r, '--run', str(a['_run'])]


def c_publish(a):
    # R5: a copy of HEAD's files, the publish from it, the copy removed (also when the publish fails: 11-04, under set -e a
    # failed publish exited before the remove and left C:/kw, so the next publish was refused by R5).
    # 11-04 22:2xZ: the copy comes from 'git archive' (it reads objects only: no worktree, no index, no lock in this repo),
    # so a publish can run beside a suite landing (LOCK_FREE). The worktree it replaced wrote into .git while the lander
    # committed, and two refused publishes each left a stale .git/index.lock (21:19Z, 22:10Z).
    # No set -e: a failed copy (git or tar) also reaches the remove (22:29Z: under set -e a failed tar left an empty C:/kw).
    # 11-05 01:0xZ: the pack and the upload run ON THE BOX (the admin: "what are you trying to do from the laptop that you need
    # so much wifi"): the laptop's 3.6 MB upload timed out (WinError 10060); the box published the same HEAD in seconds. The box
    # fetches master (its clone tracks engine/fleet-loop only), packs HEAD in a throwaway worktree, publishes with engine's hub
    # token, and removes the worktree whatever happened. R5 (HEAD pushed) still guards it here.
    sha = subprocess.run(['git', '-C', ROOT, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    return ['ssh', '-o', 'ConnectTimeout=30', '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=2', 'vultr', box_publish_script(sha)]


def box_publish_script(sha):
    # 11-10 16:4xZ: one worktree per run ($$ = the box shell's pid). Two publishes of one HEAD (the doctor's and mine) shared
    # /tmp/kitwt_<sha>; each began by removing it, so the first lost its files mid-pack (No module named 'fleet_lanes').
    wt = '/tmp/kitwt_%s_$$' % sha[:12]
    return ('set -u; cd ~/engine_loop/repo && git fetch -q origin master && git cat-file -e %s^{commit} '
            '|| { echo "BOX: %s is not on origin master"; exit 3; }; '
            'git worktree remove --force %s 2>/dev/null; git worktree prune; git worktree add -q --detach %s %s || exit 4; '
            'cd %s && python3 -X utf8 -B tools/room_kit_publish.py; rc=$?; '
            'cd ~/engine_loop/repo && git worktree remove --force %s; git worktree prune; exit $rc') % (
                sha, sha[:12], wt, wt, sha, wt, wt)


def git_bash(which=None, isfile=None):
    """Git's own bash, never WSL's. 11-04: on forge's PATH a bare 'bash' found WindowsApps\\bash.exe (WSL); the publish
    died at exit 127 (no Windows Python there) and left a worktree named 'C:/kw' inside the repo, 5000 files."""
    import shutil
    which = which or shutil.which
    isfile = isfile or os.path.isfile
    if os.name != 'nt':
        return 'bash'
    git = which('git') or ''
    roots = [os.path.dirname(os.path.dirname(git))] if git else []
    roots += [r'C:\Program Files\Git', r'C:\Program Files (x86)\Git']
    for r in roots:
        for sub in (('bin', 'bash.exe'), ('usr', 'bin', 'bash.exe')):
            p = os.path.join(r, *sub)
            if isfile(p):
                return p
    raise RuntimeError("Git's bash.exe was not found (a bare 'bash' may be WSL's): install Git for Windows")


ORCH_ARGS = ['--every', '600', '--min', '20', '--batch', '6']   # 11-05: 2 open cards a lane seat (10 seats), so a window never ends empty
LOCK_FREE = {'orchestrator.pause', 'orchestrator.restart',   # R11 spares them: they touch no repo file and load nothing
             'kit.publish', 'window.restart', 'window.stop',  # 11-04: the kit is a git archive now; a restart or a stop is hub/GitHub calls
             'window.start',                                  # 11-04 23:5xZ: a start is one workflow dispatch (R11 held 5 new lanes back)
             'cards.refill',                                  # 11-05 03:0xZ: hub calls + temp files only; a 20-min site landing held 81 idle seats
             'models.trial',                                  # 11-05: hub reads and one laptop file outside the repo
             'cards.review', 'cards.rebalance',               # 11-06 (Rule 0): reads + hub calls; a landing held them while 81 seats waited for cards
             'roster.top5', 'roster.reseat', 'roster.uncap'}                  # 11-07 (Rule 0, site's view): provider probes + one roster file committed alone; site's
                                                              # checkpoint lands in site's own repo and held them 3.5 h (two model trials unseated)


def _kill_pid(pid):
    if os.name == 'nt':
        subprocess.run(['taskkill', '/PID', str(pid), '/F'], capture_output=True, timeout=30, **NOWIN)
    else:
        os.kill(pid, 15)


def orch_restart(ps=None, start=None, kill=None):
    """stop every process whose command line runs tools/fleet_orchestrator.py --every (by pid, after reading its command line;
    never by name) and start one hidden with ORCH_ARGS. ps() -> [(pid, cmdline)], start(argv) -> pid; both are for the selftest."""
    if ps is None:
        def ps():
            r = subprocess.run(['powershell', '-NoProfile', '-Command',
                                "Get-CimInstance Win32_Process -Filter \"Name='python.exe' or Name='pythonw.exe'\" | "
                                "ForEach-Object { '{0}|{1}' -f $_.ProcessId, $_.CommandLine }"],
                               capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=40, **NOWIN)
            return [(int(x.split('|', 1)[0]), x.split('|', 1)[1]) for x in (r.stdout or '').splitlines() if '|' in x and x.split('|', 1)[0].isdigit()]
    if start is None:
        def start(argv):
            flags = HIDDEN                                                    # no window, its own group
            return subprocess.Popen(argv, cwd=ROOT, creationflags=flags, stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL).pid
    stopped = []
    for pid, cmd in ps():
        if 'fleet_orchestrator.py' in cmd and '--every' in cmd and pid != os.getpid():
            (kill or _kill_pid)(pid)
            stopped.append(pid)
    if kill is None:                                                # the selftest leaves a real ORCH_STOP alone
        try:
            os.remove(os.path.join(HOME, 'ORCH_STOP'))
        except OSError:
            pass
    new = start([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_orchestrator.py')] + ORCH_ARGS)
    return 'restarted: stopped %s, started pid %s' % (stopped or 'none', new)


VERBS = {
    # name: (what it changes, args, guards, command builder, timeout s, background?)
    'window.start': ('starts a room window on the partner fleet for the named runners (GitHub Actions minutes, no key)',
                     'runners=0,1,2', (g_runners_kept, g_no_live_window, g_roster_clean, g_restart_apart), c_window_start, 240, False),
    'window.stop': ('asks one runner\'s running window to end at its next minute (its open cards stay queued)',
                    'runner=0|1|2', (g_stop_target,), c_window_stop, 120, False),
    'window.restart': ('ends the named windows (a quiet one at once, a busy one drains: no new card, its held cards finish), then starts them on the published kit',
                       'runners=0,1,2', (g_runners_kept, g_roster_clean, g_restart_apart),
                       lambda a: PY + ['tools/leader_restart.py', '--only', ','.join(_runners_arg(a)), '--quiet', '2', '--minutes', '35', '--hard', '22'], 2400, True),
    'cards.refill': ('adds research cards to the kept runners\' queues (the endless refine passes after the fixed pools)',
                     '[batch=24]', (g_batch, g_one_instance('card_refill.py', 'review_cards.py')), lambda a: PY + ['tools/card_refill.py', '--min', '20', '--batch', str(a.get('batch') or 24)], 600, True),
    'cards.rebalance': ('spreads open cards over the kept runners', '', (g_none,),
                        lambda a: PY + ['tools/fleet_queue.py', 'rebalance', '--smart', '--skip', rebalance_skip()], 300, False),
    'cards.review': ('adds 8 code-review cards for our own functions', '', (g_one_instance('card_refill.py', 'review_cards.py'),),
                     lambda a: PY + ['tools/review_cards.py', 'auto', '--n', '8'], 300, False),
    'roster.reseat': ('moves every seat off one key (or one model on it) onto its own first fallback on another held key, drops that key from every chain, commits and pushes the roster (then kit.publish, window.restart)',
                      'key=<KEY NAME> [model=<model>] why=<runner-call evidence>', (g_reseat, g_one_instance('roster_reseat.py')), c_reseat, 400, False),
    'roster.uncap': ('moves every seat of one key held to its day reset onto the first model of no day limit on another key its runner holds (roster unlimited_by_key; the seat may change harness), commits and pushes the roster (then kit.publish, window.restart)',
                     'key=<KEY NAME> why=<the seats held to the reset: count, until>', (g_reseat, g_one_instance('roster_reseat.py')), c_uncap, 400, False),
    'roster.top5': ('probes each limited key\'s best models, seats every runner from the router (strongest first) and the measured agents a key, and when the seats changed commits and pushes the roster (then kit.publish)',
                    '', (g_roster_clean, g_roster_committed, g_one_instance('roster_reseat.py', 'roster_top5.py')),
                    lambda a: PY + ['tools/roster_top5.py', '--probe', '--apply', '--commit'], 900, False),
    # 11-05 (the admin: "you never scored them, never reviewed new models in our suppliers ... give a few daily tasks"): the
    # census's unscored free / stealth / preview models get a 20-card trial seat each; roster.top5 seats them after this
    'models.trial': ('closes the model trials that reached 20 cards (verdict by card_rating) and opens new ones from the census: one seat a new free model, one a provider, for roster.top5 to place (writes only the laptop\'s trials.json)',
                     '', (g_one_instance('model_trial.py', 'roster_top5.py'),), lambda a: PY + ['tools/model_trial.py', '--tick'], 400, False),
    # 11-05 (engine's TASK): the learned key pace re-learns itself once a day, just after 00:05Z. The admin's rule is
    # NO CAPS: fleet_budget --learn paces only a key that hit its day cap, to the most it gave; every other key is unpaced.
    'keys.learn': ('re-learns the learned day pace from the two full UTC days before (fleet_budget --learn --write); if compute/fleet_kit/room_lane/key_day_learned.json changed it commits that file alone, pushes and publishes the room kit',
                   '', (g_none,), lambda a: PY + ['tools/key_learn.py'], 900, False),
    'roster.fallbacks': ('builds every seat\'s fallback chain from the measured model book (model_census.py fallbacks) and commits compute/fleet_kit/room_lane/fallbacks.json alone; the runners read it at each start and swap, so no window restart, and the last entry is an unlimited model on a held key',
                         '', (g_none,), lambda a: PY + ['tools/roster_fallbacks.py'], 300, False),
    'kit.publish': ('packs HEAD from a clean detached checkout and publishes the room kit (windows read it at their start)',
                    '', (g_head_pushed,), c_publish, 400, False),
    'snap.publish': ('packs the project room\'s code snapshot at the pushed HEAD and uploads it from the box (the laptop Wi-Fi '
                     'timed out on the ~15 MB twice, 11-04), then records the commit for the project cards',
                     '', (g_head_pushed, g_one_instance('project_snap_publish.py')),
                     lambda a: PY + ['tools/project_snap_publish.py', '--via-box'], 900, True),
    'hunter.step': ('harvests finished hunt rounds into the scoreboard and starts the next one on the loop box',
                    '', (g_one_instance('autopilot.py', 'hunt_start.py'),), lambda a: PY + ['tools/autopilot.py', 'step'], 600, False),
    'hunter.kill': ('stops one hunt controller on the box by its PID (checked to be coin_hunt.py run)',
                    'pid=<n>', (g_pid,), lambda a: PY + ['tools/hunt_start.py', 'kill', str(a['pid'])], 120, False),
    'judge.run': ('judges the fleet answers that carry fire(df) rules', '', (g_one_instance('answers_judge.py'),),
                  lambda a: PY + ['tools/answers_judge.py', '--coins', 'xrp,ada,doge'], 1500, True),
    'orchestrator.pause': ('makes the orchestrator stop after its cycle (writes ORCH_STOP)', '', (g_none,), None, 5, False),
    'orchestrator.restart': ('stops the running orchestrator (found by its command line, stopped by pid) and starts it hidden '
                             'with the same options, so a change to its code takes effect', '', (g_none,), None, 60, False),
    'health.run': ('reads the health panel (read only)', '', (g_none,), lambda a: PY + ['tools/health.py'], 240, False),
    'provider.check': ('every free provider across the 11 places the fleet needs it (held, vault, secret, workflow, census, roster, check, hermes, pool, seats, calls), with the gaps (read only)',
                       '', (g_none,), lambda a: PY + ['tools/provider_check.py', '--offline'], 200, False),
}
READ_ONLY = {'health.run', 'provider.check'}


def facts_key(verb, a, f):
    """the fleet facts a token is bound to: a plan made before the fleet changed is refused"""
    rel = {r: (x['state'], x['run'], [g['run'] for g in x['github']]) for r, x in f['windows']['runners'].items()}
    return json.dumps({'verb': verb, 'args': {k: v for k, v in sorted(a.items()) if not k.startswith('_')}, 'windows': rel},
                      sort_keys=True)


def secret():
    os.makedirs(HOME, exist_ok=True)
    if not os.path.exists(SECRET):
        with open(SECRET, 'w', encoding='utf-8') as fh:
            fh.write(hashlib.sha256(os.urandom(32)).hexdigest())
    return open(SECRET, encoding='utf-8').read().strip()


def make_token(key, t=None):
    t = int(t if t is not None else time.time())
    return '%d.%s' % (t, hashlib.sha256(('%s|%d|%s' % (secret(), t, key)).encode()).hexdigest()[:20])


def check_token(tok, key, t_now=None):
    try:
        t, _ = str(tok).split('.', 1)
        t = int(t)
    except ValueError:
        return 'R7: no plan token: run plan first'
    if (t_now or time.time()) - t > TOKEN_TTL_S:
        return 'R7: the plan is older than 10 minutes: plan again'
    return '' if make_token(key, t) == tok else 'R7: the fleet or the arguments changed since the plan: plan again'


def plan(verb, a, f=None):
    if verb not in VERBS:
        return {'ok': False, 'verb': verb, 'refused': 'unknown verb (python tools/fleet_ctl.py verbs)'}
    what, usage, guards, build, timeout, bg = VERBS[verb]
    f = f or status(fast=(verb in ('cards.refill', 'cards.review', 'cards.rebalance', 'judge.run', 'health.run', 'orchestrator.pause')))
    if verb == 'window.stop' and not g_stop_target(a, f):
        a = dict(a, _run=stop_run(f['windows']['runners'][_runners_arg(a)[0]]))
    refusals = [m for m in (g(a, f) for g in guards) if m]
    out = {'ok': not refusals, 'verb': verb, 'what': what, 'usage': usage, 'args': {k: v for k, v in a.items() if not k.startswith('_')},
           'guards': [g.__name__ for g in guards], 'background': bg}
    if refusals:
        out['refused'] = '; '.join(refusals)
        return out
    out['command'] = ' '.join(build(a)) if build else 'touch ORCH_STOP'
    out['token'] = make_token(facts_key(verb, a, f))
    return out


JOB_WRAPPER = '''import subprocess, json, time
cmd, cwd, logf, timeout, meta, actions, verb, jid, tok6 = %r
try:
    code = subprocess.run(cmd, cwd=cwd, stdout=open(logf, 'ab'), stderr=subprocess.STDOUT, timeout=timeout).returncode
    why = ''
except subprocess.TimeoutExpired:
    code, why = -9, 'timed out after %%d s' %% timeout
except OSError as e:
    code, why = -8, 'could not start: %%s' %% type(e).__name__
at = time.strftime('%%Y-%%m-%%dT%%H:%%M:%%SZ', time.gmtime())
d = json.load(open(meta))
d.update(state='done', code=code, ended=at, why=why)
json.dump(d, open(meta, 'w'))
with open(actions, 'a', encoding='utf-8') as fh:
    fh.write(json.dumps({'verb': verb, 'job': jid, 'ok': code == 0, 'code': code, 'result': why or ('done' if code == 0 else 'failed'),
                         'token6': tok6, 'at': at}, sort_keys=True) + '\\n')
'''


def start_job(verb, cmd, timeout, tok6=''):
    os.makedirs(JOBS, exist_ok=True)
    jid = '%s_%s' % (time.strftime('%Y%m%d%H%M%S', time.gmtime()), verb.replace('.', '_'))
    logf = os.path.join(JOBS, jid + '.log')
    wrapper = JOB_WRAPPER % ((cmd, ROOT, logf, timeout, os.path.join(JOBS, jid + '.json'), LOG, verb, jid, tok6),)
    meta = {'id': jid, 'verb': verb, 'state': 'running', 'started': now(), 'log': logf}
    json.dump(meta, open(os.path.join(JOBS, jid + '.json'), 'w'))
    # no window and its own process group; never DETACHED_PROCESS: the tools' children must inherit a hidden console
    flags = 0x08000000 | 0x00000200 if os.name == 'nt' else 0
    subprocess.Popen(PY + ['-c', wrapper], cwd=ROOT, creationflags=flags, close_fds=True)
    return jid


def family_busy(verb):
    fam = verb.split('.')[0]
    for j in jobs_list(30):
        if j.get('state') == 'running' and str(j.get('verb', '')).split('.')[0] == fam:
            return j['id']
    return ''


def do(verb, a, token, as_job=False, f=None):
    f = f or status(fast=(verb in ('cards.refill', 'cards.review', 'cards.rebalance', 'judge.run', 'health.run', 'orchestrator.pause')))
    p = plan(verb, a, f)
    if not p['ok']:
        log({'verb': verb, 'args': p.get('args'), 'ok': False, 'refused': p['refused'], 'token6': str(token or '').split('.')[-1][:6]})
        return p
    tok6 = str(token or '').split('.')[-1][:6]                         # site's note 3: the token's first 6, never all of it
    if verb not in READ_ONLY:
        why = check_token(token, facts_key(verb, a, f)) or ('' if verb in LOCK_FREE else landing_holds())
        if why:
            log({'verb': verb, 'args': p['args'], 'ok': False, 'refused': why, 'token6': tok6})
            return dict(p, ok=False, refused=why, token=None)
        busy = family_busy(verb)
        if busy:
            log({'verb': verb, 'args': p['args'], 'ok': False, 'refused': 'R8 busy ' + busy, 'token6': tok6})
            return dict(p, ok=False, refused='R8: job %s of this family is still running' % busy, token=None)
        used = os.path.join(HOME, 'fleet_ctl_used_tokens.txt')            # R7: a token works once
        seen = open(used, encoding='utf-8').read().split() if os.path.exists(used) else []
        if token in seen:
            return dict(p, ok=False, refused='R7: this plan token was used already: plan again', token=None)
        with open(used, 'a', encoding='utf-8') as fh:
            fh.write(token + '\n')
    what, usage, guards, build, timeout, bg = VERBS[verb]
    if verb == 'window.stop':
        a = dict(a, _run=stop_run(f['windows']['runners'][_runners_arg(a)[0]]))
    if verb == 'orchestrator.restart':                              # 11-04: a gate added to its code did nothing until a restart by hand
        out = orch_restart()
        log({'verb': verb, 'ok': out.startswith('restarted'), 'token6': tok6})
        return {'ok': out.startswith('restarted'), 'verb': verb, 'output': out}
    if verb == 'orchestrator.pause':
        open(os.path.join(HOME, 'ORCH_STOP'), 'w').write(now())
        res = {'ok': True, 'verb': verb, 'output': 'ORCH_STOP written: the orchestrator ends after its cycle'}
        log({'verb': verb, 'ok': True, 'token6': tok6})
        return res
    cmd = build(a)
    if bg or as_job:                                                    # --job: the panel never waits on the host
        jid = start_job(verb, cmd, timeout, tok6)
        log({'verb': verb, 'args': p['args'], 'ok': True, 'job': jid, 'result': 'started', 'token6': tok6})
        return {'ok': True, 'verb': verb, 'job': jid, 'output': 'started in the background: python tools/fleet_ctl.py job %s' % jid}
    code, out = sh(cmd, timeout)
    out = scrub(out)
    row = {'verb': verb, 'args': p['args'], 'ok': code == 0, 'code': code, 'tail': out.strip()[-600:], 'token6': tok6}
    if verb == 'kit.publish':
        m = re.search(r'sha ([0-9a-f]{12,})', out)
        row.update(sha=m.group(1) if m else None, head=kit_facts()['head'], ok=code == 0 and 'MATCH' in out)
    log(row)
    return {'ok': row['ok'], 'verb': verb, 'code': code, 'output': out.strip()[-1500:]}


def run(verb, a, as_job=False):
    """plan and do on one read of the fleet facts: the guards and R7's token both see the same fleet (the doctor's and a
    small operator's one call). A refusal comes back as the plan's own refusal."""
    if verb not in VERBS:
        return {'ok': False, 'verb': verb, 'refused': 'unknown verb (python tools/fleet_ctl.py verbs)'}
    f = status(fast=(verb in ('cards.refill', 'cards.review', 'cards.rebalance', 'judge.run', 'health.run', 'orchestrator.pause')))
    p = plan(verb, a, f)
    if not p.get('ok'):
        log({'verb': verb, 'args': p.get('args'), 'ok': False, 'refused': p.get('refused'), 'via': 'run'})
        return p
    return do(verb, a, p['token'], as_job=as_job, f=f)


def job(jid):
    if not re.match(r'^\d{14}_[a-z_]{3,40}$', str(jid)):
        return {'ok': False, 'refused': 'not a job id'}
    meta = load(os.path.join(JOBS, jid + '.json'), None)
    if meta is None:
        return {'ok': False, 'refused': 'no job %s' % jid}
    try:
        tail = scrub(open(meta['log'], encoding='utf-8', errors='replace').read()[-1500:])
    except OSError:
        tail = ''
    return dict(meta, ok=True, tail=tail)


# --------------------------------------------------------------------------------------------------------------- screen
SCREEN_VERBS = ('window.restart runners=N', 'cards.refill', 'kit.publish', 'roster.reseat key=K [model=M]', 'hunter.step')


def meter_hour(path=None, t_now=None):
    """{key: calls in the last hour} from the request meter (a sample every 10 minutes)"""
    path = path or os.path.join(HOME, 'router_home', 'request_meter.jsonl')
    t_now = t_now or time.time()
    out = {}
    try:
        lines = open(path, encoding='utf-8').read().splitlines()[-12:]
    except OSError:
        return out
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if t_now - float(r.get('t') or 0) <= 3600:
            for k, v in (r.get('keys') or {}).items():
                out[k] = out.get(k, 0) + int(v.get('calls_10m') or 0)
    return out


def screen_lines(d, doc, explore, hour):
    """the one screen: the verdict first, then the windows, the keys, the output, the hunter, the doctor, the leader's rows.
    Plain words; every line says what it is. Pure: the documents in, the lines out."""
    out = []
    lines = doc.get('lines') or []
    leader = [x for x in lines if x.startswith('LEADER')]
    wait = [x for x in lines if x.startswith('WAIT')]
    fixed = [x for x in lines if x.startswith('FIXED')]
    pending = [r for r in explore.get('rows') or [] if r.get('status') == 'pending']
    if leader:
        verdict = 'NEEDS LEADER: %s' % leader[0][7:]
    elif wait:
        verdict = 'WAITING: %s' % wait[0][6:]
    elif fixed:
        verdict = 'FIXING: the doctor acted (%d) - see DOCTOR' % len(fixed)
    else:
        verdict = 'OK: nothing for the doctor'
    s = d.get('summary') or {}
    out.append('FLEET  %s' % verdict)
    out.append('       %s of %s seats working; doctor checked %s; this screen %s' % (s.get('working'), s.get('seats'), doc.get('at', 'never'), d.get('at')))
    out.append('')
    out.append('WINDOWS (runner, run, started, seats working, open cards)')
    for r, w in sorted((d.get('windows') or {}).get('runners', {}).items()):
        live = [g for g in w.get('github') or [] if g.get('status') == 'in_progress']
        out.append('  r%s  %-11s %-6s started %s  %2d of %2d working  %s open' % (
            r, w.get('run') or '-', w.get('state') or '-', (live[0].get('created') or '')[11:16] + 'Z' if live else '  -   ',
            w.get('working') or 0, w.get('seats') or 0, (w.get('queue') or {}).get('open', '?')))
    out.append('')
    out.append('KEYS (calls in the last hour; seats; what the seats ended on)')
    seats = d.get('seats') or []
    keys = sorted(set([x.get('key') for x in seats if x.get('key')]) | set(hour))
    for k in keys:
        xs = [x for x in seats if x.get('key') == k]
        cool = sorted({x.get('cooling_until') for x in xs if x.get('cooling_until')})
        out.append('  %-22s %5d calls  %2d seats  %s' % (k, hour.get(k, 0), len(xs), ('cooling until %s' % cool[-1]) if cool else ''))
    out.append('')
    q = (d.get('queue') or {}).get('runners') or []
    out.append('OUTPUT  passed answers per runner: %s' % ', '.join('r%s %s of %s' % (x.get('runner'), x.get('passed'), x.get('closed')) for x in q))
    h = d.get('hunter') or {}
    ctl = h.get('controllers')
    out.append('HUNTER  %s; scoreboard %s rows' % (('%d running: %s' % (len(ctl), ', '.join(c.get('tag', '?') for c in ctl))) if isinstance(ctl, list) else ctl,
                                              h.get('scoreboard_rows')))
    out.append('')
    out.append('DOCTOR  (what the panel did by itself at %s)' % doc.get('at', 'never'))
    out += ['  ' + x for x in lines] or ['  nothing yet']
    out.append('')
    out.append('LEADER ROWS  %d pending; first: %s' % (len(pending), '; '.join('%s %s' % (r['id'], str(r.get('title') or r.get('what') or '')[:70]) for r in pending[:3]) or 'none'))
    out.append('')
    out.append('YOU MAY RUN  python tools/fleet_ctl.py run <verb>   verbs: %s' % ', '.join(SCREEN_VERBS))
    out.append('NEVER        a key value, money, the live bot, anything public, a rule the admin did not say (master_builds/LIMITS_AUDIT.md)')
    return out


# ------------------------------------------------------------------------------------------------------------- printing
def print_status(d):
    s = d['summary']
    fl = d.get('fleets') or {}
    a, c, m = fl.get('ai_fleet') or {}, fl.get('compute_fleet') or {}, fl.get('mint') or {}
    print('AI fleet       %s%d of %d agents working (roster %s)' % ('OFF  ' if a.get('off') else '', a.get('agents_working', 0), a.get('agents', 0), a.get('roster')))
    print('compute fleet  %s jobs open, %s hunt controllers' % (c.get('jobs_open'), c.get('hunt_controllers')))
    print('mint runners   %s workflows, failed: %s' % (m.get('workflows'), ', '.join(m.get('failed') or []) or 'none'))
    print('%s  %s  open cards %s' % (d['at'], s['word'], s['open_cards']))
    for r, w in d['windows']['runners'].items():
        print('  AI fleet window on runner %s: %-8s run %-12s %-22s agents %d/%d working  github %s' % (r, w['state'], w['run'], w['roster'] or '-', w['working'], w['seats'],
                                                                         ', '.join('%s %s' % (g['run'], g['status']) for g in w['github']) or '-'))
    h = d['hunter']
    ctl = h.get('controllers')
    print('  hunter  %s  scoreboard %d rows  started %d' % (
        ('%d controller(s): %s' % (len(ctl), ', '.join('%s %s' % (c['pid'], c['tag']) for c in ctl))) if isinstance(ctl, list) else ctl,
        h['scoreboard_rows'], len(h['autopilot']['started'])))
    c = d['cards']
    print('  cards   refine pass %d (%d refine cards), pools left %s' % (c['refine_pass'], c['refine_cards'],
                                                                      {k: v['left'] for k, v in c['pools_left'].items()}))
    o = d['orchestrator']
    print('  orch    last cycle %s min ago%s' % (o['age_min'], ', PAUSED' if o['paused'] else ''))
    k = d['kit']
    print('  kit     HEAD %s, last publish %s' % (k['head'], (k['last_publish'] or {}).get('at')))
    for fl in d['faults']:
        print('  FAULT   ' + fl)


def parse_kv(argv):
    a = {}
    for x in argv:
        if '=' in x and not x.startswith('--'):
            k, v = x.split('=', 1)
            a[k] = v
    return a


# -------------------------------------------------------------------------------------------------------------- selftest
def rebalance_skip(roster_dir=None, kept=None):
    """the runners cards.rebalance gives no card: the roster's runners outside KEPT. 11-06 22:3xZ (engine): the verb had
    '3,4,5,6,7,8,9' written in from the days only r0-r2, r10 and r11 ran; after r3-r9 opened, every call (about every 15 min)
    took all open cards off seven running windows (r3 27 -> 0, r6 25 -> 0, r0 18 -> 54) and 60 of their seats waited beside
    them. The orchestrator's own rebalance already skipped only the runners outside KEPT."""
    kept = set(KEPT if kept is None else kept)
    try:
        roster = json.load(open(os.path.join(roster_dir or ROSTER_DIR, 'ai_fleet.json'), encoding='utf-8'))
        runners = sorted(roster.get('runners') or {}, key=int)
    except (OSError, ValueError):
        runners = []
    return ','.join(r for r in runners if r not in kept)


def selftest():
    checks = []
    f = {'windows': {'runners': {'0': {'state': 'running', 'run': '9', 'github': [{'run': '9', 'status': 'in_progress'}]},
                                 '1': {'state': 'ended', 'run': '8', 'github': []},
                                 '2': {'state': 'ended', 'run': '8', 'github': [{'run': '7', 'status': 'pending'}]}}},
         'hunter': {'controllers': [{'pid': '123', 'tag': 'DOGE3mW_C'}]}}
    checks.append(('R3 refuses runner 14 (not kept)', g_runners_kept({'runners': '14'}, f).startswith('R3')))
    src = open(os.path.abspath(__file__), encoding='utf-8').read()
    checks.append(('no spawn is DETACHED_PROCESS (each console child of one opened a window on the screen of the admin)',
                   ('0x0000' + '0008') not in src and (os.name != 'nt' or (HIDDEN & 0x08000000 and not HIDDEN & 0x8))))
    checks.append(('R3 takes 0,1', g_runners_kept({'runners': '0,1'}, f) == ''))
    import tempfile
    _rd = tempfile.mkdtemp()
    json.dump({'runners': {str(i): [] for i in range(12)}}, open(os.path.join(_rd, 'ai_fleet.json'), 'w', encoding='utf-8'))
    _cmd = VERBS['cards.rebalance'][3]({})
    checks.append(('cards.rebalance skips only the runners outside KEPT (it had 3-9 written in: every call emptied seven running windows)',
                   rebalance_skip(_rd, [str(i) for i in range(12)]) == '' and rebalance_skip(_rd, ['0', '1', '2']) == '3,4,5,6,7,8,9,10,11'
                   and _cmd[_cmd.index('--skip') + 1] == rebalance_skip() and '3,4,5,6,7,8,9' != _cmd[_cmd.index('--skip') + 1]))
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        rp = os.path.join(td, 'router.json')
        json.dump({'models': [{'provider': 'vercel', 'model': 'inclusionai/ling-3.1-flash-1019', 'class': 'free'},
                              {'provider': 'vercel', 'model': 'x/paid', 'class': 'paid'}]}, open(rp, 'w'))
        checks.append(('R4 reads Vercel free from the router price class, not the name',
                       router_free('vercel', rp) == {'inclusionai/ling-3.1-flash-1019'} and router_free('vercel', rp + '.none') is None))
    checks.append(('R2 refuses a runner with a window in progress', g_no_live_window({'runners': '0'}, f).startswith('R2')))
    checks.append(('R2 refuses a runner with a window pending', g_no_live_window({'runners': '2'}, f).startswith('R2')))
    checks.append(('R2 lets an ended runner start', g_no_live_window({'runners': '1'}, f) == ''))
    checks.append(('stop needs a running window', g_stop_target({'runner': '1'}, f) != '' and g_stop_target({'runner': '0'}, f) == ''))
    checks.append(('R6 refuses a pid that is not a controller', g_pid({'pid': '999'}, f).startswith('R6') and g_pid({'pid': '123'}, f) == ''))
    checks.append(('batch bounds', g_batch({'batch': '0'}, f) != '' and g_batch({'batch': '24'}, f) == ''))
    sl = screen_lines({'summary': {'working': 3, 'seats': 36}, 'windows': {'runners': {}}, 'seats': [], 'at': 'x'},
                      {'lines': ['WAIT  every provider is at its limit'], 'at': 'y'}, {'rows': [{'id': 'A1', 'status': 'pending', 'title': 't'}]}, {})
    checks.append(('the screen leads with the verdict and names the leader rows', sl[0].startswith('FLEET  WAITING') and any('A1 t' in x for x in sl)))
    sl2 = screen_lines({'summary': {}, 'windows': {'runners': {}}}, {'lines': ['FIXED a', 'LEADER b needs you']}, {}, {})
    checks.append(('a LEADER line beats a FIXED one on the verdict', sl2[0] == 'FLEET  NEEDS LEADER: b needs you'))
    key = facts_key('window.start', {'runners': '1'}, f)
    tok = make_token(key)
    checks.append(('R7 a fresh token passes', check_token(tok, key) == ''))
    checks.append(('R7 a token for other arguments is refused', check_token(tok, facts_key('window.start', {'runners': '2'}, f)).startswith('R7')))
    f2 = json.loads(json.dumps(f))
    f2['windows']['runners']['1']['state'] = 'running'
    checks.append(('R7 a token made before the fleet changed is refused', check_token(tok, facts_key('window.start', {'runners': '1'}, f2)).startswith('R7')))
    checks.append(('R7 an old token is refused', check_token(make_token(key, time.time() - 700), key).startswith('R7')))
    checks.append(('R7 no token is refused', check_token('', key).startswith('R7')))
    checks.append(('titles name runners', runners_of('agentfleet room [1, 2]') == ['1', '2'] and runners_of('agentfleet room [0]') == ['0']))
    checks.append(('the token never reaches a log', '<token>' in scrub('x ghp_' + 'a' * 30)))
    checks.append(('the live roster passes R4', roster_faults(LIVE_ROSTER) == []))
    bad = {'0': {'OC_KEY_A1'}, '1': set(), '2': set()}
    checks.append(('R4 flags a seat on a key its runner does not hold', any('does not hold' in x for x in roster_faults(LIVE_ROSTER, bad))))
    ghost_doc = json.loads(open(os.path.join(ROSTER_DIR, LIVE_ROSTER), encoding='utf-8').read())
    ghost_doc['runners']['14'] = [{'slot': 1, 'key': 'OC_KEY_A1', 'model': 'm', 'provider': 'opencode'}]
    ghost_doc['key_seats'] = dict(ghost_doc.get('key_seats') or {}, OC_KEY_A1=37)
    gp = os.path.join(ROSTER_DIR, '_selftest_ghost.json')
    try:
        open(gp, 'w', encoding='utf-8').write(json.dumps(ghost_doc))
        gf = roster_faults('_selftest_ghost.json')
    finally:
        os.remove(gp)
    checks.append(('R4 flags runners that are not kept and key_seats sized for them',
                   any('runners 14 are in the roster but not kept' in x for x in gf) and any('OC_KEY_A1 37 >' in x for x in gf)))
    seen = []
    o = orch_restart(ps=lambda: [(11, 'python tools/fleet_orchestrator.py --every 600'), (12, 'python tools/card_refill.py')],
                     start=lambda argv: seen.append(argv) or 99, kill=lambda pid: seen.append(('kill', pid)))
    checks.append(('orchestrator.restart starts one with the same options', o.startswith('restarted') and 'pid 99' in o
                   and seen[0] == ('kill', 11) and len(seen) == 2 and seen[1][-6:] == ORCH_ARGS))
    checks.append(('every verb has a description and guards', all(len(v) == 6 and v[0] and v[2] for v in VERBS.values())))
    # R10 apart (11-10): a running restart refuses only a request on one of its own windows
    _rl = globals()['running_lines']
    globals()['running_lines'] = lambda names: [('leader_restart.py', '7', "python tools/leader_restart.py --only 0 --quiet 2")]
    try:
        checks.append(('R10 a restart of r0 lets the lanes restart beside it', g_restart_apart({'runners': '3,5,6'}, None) == ''))
        checks.append(('R10 a restart of r0 refuses another on r0', g_restart_apart({'runners': '0,1'}, None).startswith('R10')))
        globals()['running_lines'] = lambda names: [('leader_restart.py', '7', "python tools/leader_restart.py --quiet 2")]
        checks.append(('R10 a restart of every window refuses any', g_restart_apart({'runners': '5'}, None).startswith('R10')))
    finally:
        globals()['running_lines'] = _rl
    checks.append(('R10 reads the --only list from a job wrapper too',
                   restart_runners("['py', 'tools/leader_restart.py', '--only', '0,1,2', '--quiet']") == {'0', '1', '2'}))
    import tempfile
    lk = os.path.join(tempfile.mkdtemp(prefix='fleet_ctl_lk_'), 'land_suite.lock')
    checks.append(('R11 no lock file holds nobody', landing_holds(lk) == ''))
    bad_r = os.path.join(os.path.dirname(lk), 'bad_roster.json')
    json.dump({'runners': {'0': [{'harness': 'hermes', 'provider': 'openrouter', 'key': 'OR_KEY_A1', 'model': 'm', 'word': 'w', 'slot': 1,
                                  'fallback': [{'provider': 'nous', 'key': 'NOUS_KEY_A2', 'model': 'm'}], 'lane': True}]}}, open(bad_r, 'w', encoding='utf-8'))
    checks.append(('R4 a seat field the runner refuses is a fault', any('the runner refuses it: field outside the list of eight: lane' in f
                                                                        for f in roster_faults(bad_r))))
    checks.append(('R4 a backup key of another account is a fault', any('backup keys of another account than OR_KEY_A1: NOUS_KEY_A2' in f
                                                                       for f in roster_faults(bad_r))))
    open(lk, 'w').write('%d 2026-11-01T23:00:00Z' % os.getpid())
    checks.append(('R11 a live landing refuses', landing_holds(lk).startswith('R11')))
    open(lk, 'w').write('999999 2026-11-01T23:00:00Z')
    checks.append(('R11 a stale lock (pid gone) holds nobody', landing_holds(lk) == ''))
    checks.append(('R11 spares the roster verbs and still holds the heavy ones (11-07)', {'roster.top5', 'roster.reseat'} <= LOCK_FREE and 'window.restart' in LOCK_FREE and 'judge.run' not in LOCK_FREE))
    checks.append(('R6 an unread controller list stops nothing', g_pid({'pid': '123'}, {'hunter': {'controllers': 'ssh failed'}}).startswith('R6')))
    try:
        compile(JOB_WRAPPER % (([PY[0], '-c', 'pass'], ROOT, 'x.log', 5, 'x.json', 'a.log', 'v.v', 'j', 'abcdef'),), 'w', 'exec')
        checks.append(('the job wrapper compiles', True))
    except SyntaxError:
        checks.append(('the job wrapper compiles', False))
    checks.append(('a job id cannot name a path', job('../fleet_ctl')['ok'] is False and job('20261101000000_x/..')['ok'] is False))
    checks.append(('the fleet repo is the partner fleet', FLEET_REPO == 'xxxxxxxx/xxxxxxxxxxxxxxx' and FLEET_REPO not in OTHER_REPOS))
    if os.name == 'nt':
        gb = git_bash(which=lambda n: r'C:\Program Files\Git\cmd\git.exe',
                      isfile=lambda p: p == os.path.join(r'C:\Program Files\Git', 'bin', 'bash.exe'))
        checks.append(("Git's bash is found, never a bare 'bash' (WSL's on some PATHs); the publish runs on the box",
                       gb == os.path.join(r'C:\Program Files\Git', 'bin', 'bash.exe') and c_publish({})[:1] == ['ssh']
                       and c_publish({})[-2] == 'vultr'))
        # 11-05: the box script, run here with git and python3 stubbed: a failed publish removes the worktree and fails;
        # a commit the box cannot find publishes nothing
        import tempfile
        mark = os.path.join(tempfile.mkdtemp(prefix='fctl_pub_'), 'calls.txt')
        body = box_publish_script('ab' * 20)
        try:
            stubs = ('git(){ echo "git $*" >> "$M"; [ "$1" != cat-file ] || return ${CATRC:-0}; }; '
                     'python3(){ echo "python3 $*" >> "$M"; return 1; }; cd(){ :; }; ')
            r = subprocess.run([gb if os.path.isfile(gb) else git_bash(), '-c', stubs + body], env=dict(os.environ, M=mark),
                               capture_output=True, text=True, timeout=60, **NOWIN)
            calls = open(mark, encoding='utf-8').read() if os.path.exists(mark) else ''
            checks.append(('a failed publish on the box still removes its worktree and fails',
                           r.returncode == 1 and 'git fetch -q origin master' in calls and 'room_kit_publish.py' in calls
                           and calls.count('git worktree remove --force /tmp/kitwt_abababababab') == 2))
            mark2 = mark + '.2'
            r2 = subprocess.run([gb if os.path.isfile(gb) else git_bash(), '-c', stubs.replace('"$M"', '"$M2"') + body],
                                env=dict(os.environ, M2=mark2, CATRC='1'), capture_output=True, text=True, timeout=60, **NOWIN)
            c2 = open(mark2, encoding='utf-8').read() if os.path.exists(mark2) else ''
            checks.append(('a commit the box cannot find publishes nothing and fails (exit 3)',
                           r2.returncode == 3 and 'room_kit_publish.py' not in c2 and 'worktree add' not in c2))
        except (OSError, subprocess.SubprocessError):
            checks.append(('a failed publish on the box still removes its worktree and fails', False))
    _missing = [c for _g, _q, c in TOOLS if tool_file(c) and not tool_file(c).startswith(os.path.expanduser('~'))
                and not os.path.isfile(os.path.join(ROOT, tool_file(c)))]
    checks.append(('TOOLS PANEL: every row names a file that exists; a gap is found; a named tool is no gap (missing: %s)'
                   % (', '.join(_missing) or 'none'),
                   not _missing and tools_gaps(names=['fleet_new_meter', 'fleet_hour', 'plain']) == ['fleet_new_meter']
                   and tool_file('python tools/x_y.py --a') == 'tools/x_y.py' and tool_file('gh api rate_limit') is None))
    checks.append(('R12 WSL refuses, Windows and plain Linux run',
                   wsl_refusal('linux', '5.15.167.4-microsoft-standard-WSL2').startswith('R12')
                   and wsl_refusal('win32', '') == '' and wsl_refusal('linux', '6.8.0-45-generic') == ''))
    ok = sum(1 for _, g in checks if g)
    for name, g in checks:
        print('%s %s' % ('ok  ' if g else 'FAIL', name))
    print('FLEET_CTL SELFTEST: %d of %d' % (ok, len(checks)))
    return 0 if ok == len(checks) else 1


# THE TOOLS PANEL (the admin 11-13 18:5xZ: "find all your tools for the fleet and merge them into your control panal so
# they will always be there infront of you"; the same day: "you made tool for it and you dont use your own tools again").
# Each row: (group, the question it answers, the command). `fleet_ctl.py tools` prints it, `screen` ends with its first
# lines, and `tools --gaps` names every fleet-looking tool that is in no row, so the panel cannot go stale in silence.
TOOLS = (
    ('look', 'how is the fleet this hour: seats working, cards, windows', 'python tools/fleet_hour.py'),
    ('look', 'the one screen: verdict, windows, keys, doctor, verbs', 'python tools/fleet_ctl.py screen'),
    ('look', 'every seat: what it does, why a silent one is silent', 'python tools/fleet_seats.py'),
    ('look', 'the goal meter (LIVE headline): faults alive, money path', 'python tools/fleet_goal_feed.py'),
    ('look', 'the RSI loop: ideas -> hunts -> fresh reads -> ships, who waits', 'python tools/rsi_meter.py'),
    ('look', 'the full strategy table and who covers each cell', 'python tools/full_table.py'),
    ('look', 'hunt yield per family (rounds -> holdout -> fresh -> live)', 'python tools/hunt_yield.py'),
    ('look', 'the standing orchestrator (runs between turns, writes the leader rows)', 'python tools/fleet_orchestrator.py'),
    ('look', 'is every engine worker working: busy, idle, or stale per pool', 'python tools/fleet_census.py'),
    ('look', 'plain names and one-line words for every fleet node, room, runner and agent', 'python tools/fleet_plain_names.py'),
    ('keys', 'every provider in its 11 places + the vault keys no provider uses', 'python tools/provider_check.py  (= fleet_ctl run provider.check)'),
    ('keys', 'put ONE vault key into the fleet repo secrets, named by its account (never a value shown)', 'python tools/fleet_secret_put.py'),
    ('keys', 'how many keys we really hold, and whose each is', 'python tools/fleet_keys_truth.py'),
    ('keys', 'new public key names as fleet secrets from their vault names', 'python tools/key_names_secrets.py'),
    ('keys', 'every key with its calls of the last 24 h, or why it has none', 'python tools/key_use.py'),
    ('keys', 'calls an hour per key against its budget', 'python tools/fleet_budget.py --hour'),
    ('keys', 'size keys by calls an hour, not seat count', 'python tools/key_budget.py'),
    ('keys', 'agents a key carries for 24 h, runners needed', 'python tools/fleet_sizing.py'),
    ('keys', 'the learned key pace (daily, after 00:05Z)', 'python tools/key_learn.py'),
    ('keys', 'trace every ledger answer to a runner and a key slot by name', 'python tools/ledger_key_trace.py'),
    ('keys', 'which key NAMES resolve in the vault (never a value)', 'python -c "import vault_keys"  (tools/vault_keys.py key/names)'),
    ('models', 'every model our keys reach (census -> router.json classes: unlimited/stealth/preview/free/paid)', 'python tools/model_census.py'),
    ('models', 'which free model does which job (the router)', 'python tools/model_router.py'),
    ('models', 'a new free/stealth/preview model gets a 20-card trial', 'python tools/model_trial.py'),
    ('models', 'each model\'s measured power per card kind', 'python tools/card_rating.py'),
    ('models', 'a code-checked score for a free model with no record yet', 'python tools/model_score.py'),
    ('models', 'the endless hunt for new free / stealth / preview models anywhere', 'python tools/model_scout_loop.py'),
    ('seats', 'the roster: 8 seats a runner, no cut, chains from the router (dry; --apply --commit writes)', 'python tools/roster_top5.py'),
    ('seats', 'move seats off one key or model onto their fallbacks', 'python tools/roster_reseat.py  (= fleet_ctl run roster.reseat key=K)'),
    ('seats', 'every seat chain from the measured model book', 'python tools/roster_fallbacks.py  (= fleet_ctl run roster.fallbacks)'),
    ('seats', 'is every seat on its provider best model', 'python tools/seat_audit.py'),
    ('seats', 'a seat that works but gets nothing done (call trace)', 'python tools/seat_stall.py'),
    ('seats', 'the kept runners and the keys each holds (HELD)', 'tools/fleet_kept.py'),
    ('seats', 'the swap in place on a 429 (no restart) - runs on the runners', 'compute/fleet_kit/room_lane/room_swap.py'),
    ('seats', 'the free list a runner accepts; the check before a runner changes', 'compute/fleet_kit/room_lane/room_check.py'),
    ('seats', 'why a silent seat sits silent beside an open card (the fill read)', 'python tools/fleet_fill.py'),
    ('rooms', 'start every room with cards and seats and no window (one read)', 'python tools/rooms_loop.py --dry'),
    ('rooms', 'start/stop/restart windows through the guards', 'python tools/fleet_ctl.py run window.start runners=r1,r3'),
    ('rooms', 'put the newest kit under the windows', 'python tools/leader_restart.py'),
    ('rooms', 'pack and publish the room kit', 'python tools/room_kit_publish.py  (= fleet_ctl run kit.publish)'),
    ('rooms', 'every room agent errors, to optimize from', 'python tools/room_errors.py'),
    ('rooms', 'the free fleet scoreboard per agent and model', 'python tools/room_scores.py'),
    ('rooms', 'every GitHub run of the fleet per account', 'python tools/fleet_inventory.py'),
    ('rooms', 'the GitHub half of the live fleet picture', 'python tools/gh_fleet_live.py'),
    ('rooms', 'one Hermes agent on one model in a room: the measured recipe', 'python tools/hermes_room_try.py'),
    ('rooms', 'one OpenCode agent in a room: the measured recipe', 'python tools/opencode_room_try.py'),
    ('rooms', 'start, stop and list AI agents in an engine room from the app', 'python tools/room_agents.py list --room <dir>'),
    ('rooms', 'run free agents in a room and read/judge what they found', 'python tools/room_pilot.py status --room <dir>'),
    ('rooms', 'build an engine room folder with facts, queue and code judge', 'python tools/engine_room.py build --room <dir>'),
    ('rooms', 'our compute fleet on a user own GitHub runners (start/stop/status)', 'python tools/user_runners.py status'),
    ('cards', 'the queue: open cards per room, rebalance by seats', 'python tools/fleet_queue.py'),
    ('cards', 'next kill cards, made without the leader', 'python tools/card_supply.py'),
    ('cards', 'keep the queue full', 'python tools/card_refill.py  (= fleet_ctl run cards.refill)'),
    ('cards', 'study cards from the research catalog', 'python tools/research_feed.py'),
    ('cards', 'judge the answers by the rules they carry', 'python tools/answers_judge.py'),
    ('cards', 'the room boards on the hub', 'python tools/room_board.py'),
    ('cards', 'reserve of fleet cards on the hub for the loop job to pop when laptop is off', 'python tools/card_pool.py --dry'),
    ('cards', 'long cover cards on the trading engine itself, one part of the file per card', 'python tools/engine_cards.py add --dry'),
    ('cards', 'cover cards for the project room from engine untested files', 'python tools/project_cards.py add 6 --dry'),
    ('cards', 'queue code-review cards for free seats with engine code pasted in', 'python tools/review_cards.py auto --n 6'),
    ('cards', 'audit landed hunt results on held-out slices and trade execution costs', 'python tools/verify_cards.py --dry'),
    ('heal', 'the doctor fixes the fleet plumbing by itself', 'python tools/fleet_doctor.py'),
    ('heal', 'every helper agent: start, wake, restart (fresh with a HANDOFF), keep', 'python ~/B4L_CommandCenter/agent_ctl.py list'),
    ('heal', 'calls an hour per laptop agent', 'python tools/agent_calls.py'),
    ('land', 'land READY lines from open rows and DMs', 'python tools/engine_autoland.py'),
    ('land', 're-run the test claims in commit messages', 'python tools/claim_rerun.py'),
    ('github', 'GitHub REST quota (5000/h); conditional reads cost 0', 'gh api rate_limit  (tools/gh_cache.py ETag cache)'),
    ('github', 'a compute job on the GitHub fleet and back', 'python tools/fleet_offload.py'),
    ('hunt', 'the offline hunter + optimizer without a person', 'python tools/autopilot.py'),
    ('hunt', 'old against new settings on bars no hunt traded', 'python tools/unseen_read.py'),
    ('hunt', 'watch, start, stop and read back fleet hunts on GitHub runners', 'python tools/fleet_hunts.py status'),
    ('page', 'the LIVE page: workflows and agents tree', 'python tools/live_workflows.py'),
    ('page', 'identity-free public JSON feed of compute nodes and AI fleet census for live tab', 'python tools/public_fleet_feed.py --dry'),
    ('page', 'the free fleet as a live workflow in the Command Center (JSON feed)', 'python tools/fleet_workflow_live.py'),
    ('page', 'public HLEV card with true forward numbers for bull4life.com', 'python tools/hlev_card.py'),
    ('page', 'one card per agent in the hub (registry -> cards)', 'python tools/agent_cards.py build --dry'),
    ('page', 'laptop runner for the Bull4Life YouTube broadcast', 'python tools/broadcast_runner.py --dry 20'),
)
# Fleet library modules and runner parts (called by other tools or runner workflows)
TOOLS_PARTS = (
    'app_engine_room_check',
    'box_study_runner',
    'card_source2',
    'fleet_files',
    'fleet_intake',
    'fleet_lanes',
    'fleet_off',
    'key_names_switch',
    'room_kit',
)

TOOL_WORDS = ('fleet', 'seat', 'roster', 'room', 'card', 'key_', 'model_', 'provider', 'swap', 'quota', 'runner')


def tool_file(cmd):
    """the file a TOOLS command runs (tools/x.py or compute/.../x.py), or None for a shell line"""
    m = re.search(r'((?:tools|compute/[\w/]+)/[\w]+\.py)', cmd)
    if m:
        return m.group(1)
    m = re.search(r'~/B4L_CommandCenter/(\w+\.py)', cmd)
    return os.path.join(os.path.expanduser('~/B4L_CommandCenter'), m.group(1)) if m else None


def tools_gaps(root=None, names=None):
    """the fleet-looking tools/*.py (a TOOL_WORDS word in the name) that no TOOLS row names"""
    root = root or ROOT
    names = names if names is not None else [f[:-3] for f in os.listdir(os.path.join(root, 'tools'))
                                             if f.endswith('.py') and not f.startswith(('test_', 'conftest'))]
    have = {os.path.basename(tool_file(c) or '')[:-3] for _g, _q, c in TOOLS} | set(TOOLS_PARTS)
    return sorted(n for n in names if any(w in n for w in TOOL_WORDS) and n not in have)


def tools_lines(gaps=False):
    out, last = [], None
    for g, q, c in TOOLS:
        if g != last:
            out.append('[%s]' % g)
            last = g
        out.append('  %-70s %s' % (q[:70], c))
    if gaps:
        out += ['', 'not on the panel yet (add a row or retire the file): ' + (', '.join(tools_gaps()) or 'none')]
    return out


def wsl_refusal(platform=None, release=None):
    """R12 (11-04): the panel runs under Windows Python only. Under WSL its Windows paths do not resolve: forge's kit.publish
    from WSL bash died with exit 127 and left a worktree named 'C:/kw' INSIDE the repository (5000 untracked files)."""
    platform = sys.platform if platform is None else platform
    if release is None:
        try:
            release = os.uname().release if hasattr(os, 'uname') else ''
        except OSError:
            release = ''
    if platform.startswith('linux') and 'microsoft' in (release or '').lower():
        return ('R12: fleet_ctl runs under Windows Python, not WSL (its paths are Windows paths): run it from PowerShell, '
                'python -X utf8 -B tools/fleet_ctl.py ...')
    return ''


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if argv[0] == '--selftest':
        return selftest()
    said = wsl_refusal()
    if said:
        print(json.dumps({'ok': False, 'refused': said}, indent=1))
        return 2
    js = '--json' in argv
    if argv[0] == 'status':
        d = status_cached() if '--cached' in argv else (write_status(status()) if '--fast' not in argv else status(fast=True))
        print(json.dumps(d, indent=1, default=str)) if js else print_status(d)
        return 0
    if argv[0] == 'screen':                           # the one screen a small operator reads (the admin 11-02: "so good even haiku")
        d = status_cached()
        doc = load(os.path.join(HOME, 'doctor_state.json'), {})
        print('\n'.join(screen_lines(d, doc, load(os.path.join(HOME, 'EXPLORE.json'), {}), meter_hour())))
        print('TOOLS PANEL: python tools/fleet_ctl.py tools  (%d fleet tools by the question each answers; --gaps for the rest)'
              % len(TOOLS))
        return 0
    if argv[0] == 'tools':                            # THE TOOLS PANEL (the admin 11-13): every fleet tool by its question
        print('\n'.join(tools_lines(gaps='--gaps' in argv)))
        return 0
    if argv[0] == 'verbs':
        rows = {k: {'what': v[0], 'args': v[1], 'guards': [g.__name__ for g in v[2]], 'background': v[5]} for k, v in VERBS.items()}
        print(json.dumps(rows, indent=1)) if js else [print('%-20s %-34s %s' % (k, r['args'], r['what'])) for k, r in rows.items()]
        return 0
    if argv[0] == 'job' and len(argv) > 1:
        print(json.dumps(job(argv[1]), indent=1))
        return 0
    if argv[0] == 'run' and len(argv) > 1:            # plan + do on ONE read of the facts (a GitHub run state that moves between two calls broke R7)
        r = run(argv[1], parse_kv(argv[2:]), as_job='--job' in argv)
        print(json.dumps(r, indent=1))
        return 0 if r.get('ok') else 3
    if argv[0] in ('plan', 'do') and len(argv) > 1:
        a = parse_kv(argv[2:])
        if argv[0] == 'plan':
            r = plan(argv[1], a)
        else:
            tok = argv[argv.index('--token') + 1] if '--token' in argv and argv.index('--token') + 1 < len(argv) else ''
            r = do(argv[1], a, tok, as_job='--job' in argv)
        print(json.dumps(r, indent=1)) if js or argv[0] == 'do' else print(json.dumps(r, indent=1))
        return 0 if r.get('ok') else 3
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
