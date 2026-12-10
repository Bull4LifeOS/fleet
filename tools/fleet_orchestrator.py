#!/usr/bin/env python3
"""fleet_orchestrator.py - the standing orchestrator of the free fleet (engine, 2026-10-31; the admin: "build yourself something that helps with the fleet and your endless work").

It runs between my turns and does what I kept forgetting to do by hand. Every cycle (default 10 minutes) it reads the runners' live tables and acts:

  SEATS      a seat that never made a call (last_call None after 2 starts) or stays stopped with 4+ starts is DEAD. Dead seats are counted per kept window.
  STRAYS     a window that is running but is not one of the kept ones (0, 1, 2) gets a stop (fleet_queue stop).
  CARDS      kept windows get cards by capacity: a kept window with fewer than 6 open cards while another holds more than 15 triggers `rebalance --smart --skip` onto the
             kept windows only; the open cards stay above --min through card_refill.
  RESTART    6 or more dead seats in the kept windows, and the last restart at least 3 hours ago: leader_restart (new kit, new seating).
  JUDGE      every fleet answer with a rule goes through answers_judge.
  HUNTS      a hunt that finished (hunt_watch READY) is turned into a pending row of my work list (EXPLORE.json) once, so the work list is never empty while a result waits.
  DOCTOR     tools/fleet_doctor.py: a key the admin closed, a model dead on 2+ seats, a window behind a kit that changed what it
             runs, every provider capped (WAIT), not back after a limit - each fixed through fleet_ctl's guarded verbs (11-02)
  REPORT     one line per cycle in orchestrator.log, the full picture in orchestrator_state.json, and a ledger line (OPTIMIZATIONS.jsonl) for each action taken.

Nothing here touches money, keys, the live bot or anything public. Every subprocess starts with no console window (the 10-30 storm rule).

    python tools/fleet_orchestrator.py [--every 600] [--min 60] [--batch 12] [--dry]     run until ~/B4L/agents/engine/ORCH_STOP exists (--dry: one cycle, no action)
    python tools/fleet_orchestrator.py --once                                           one cycle, then exit
    python tools/fleet_orchestrator.py --selftest
"""
import calendar
import hashlib
import json
import os
import shutil
import subprocess
import re
import sys
import tempfile
import threading
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
HOME = os.path.expanduser('~/B4L/agents/engine')
LOG = os.path.join(HOME, 'orchestrator.log')
STATE = os.path.join(HOME, 'orchestrator_state.json')
STOP = os.path.join(HOME, 'ORCH_STOP')
EXPLORE = os.path.join(HOME, 'EXPLORE.json')
LEDGER = os.path.join(HOME, 'OPTIMIZATIONS.jsonl')
_AUTO = object()                       # add_row's "derive the rule from the words" default
_CAND_RX = re.compile(r'ap_[A-Za-z0-9]+(?:_[A-Za-z0-9]+)+')          # box candidate names: ap_ADA3mT_ALL_11061637
_SEAT_RX = re.compile(r"'([A-Za-z][A-Za-z0-9_]+)'")                   # quoted seat names in the dead-windows dict (keys are digits)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fleet_kept import KEPT, ALL_RUNNERS  # noqa: E402 (the one list of kept runners: tools/fleet_kept.py)
import verify_daily as VD  # noqa: E402 (the daily W2/W3 check: parity on the live caches + the feed fit)
RUNNERS = ALL_RUNNERS                      # 11-05: was range(10); every cycle failed with KeyError '10' for 3.5 hours
RESTART_GAP_S = 3 * 3600
CENSUS_S = 2 * 3600                 # STEALTH-SEAT (11-12): the census only reads lists (no model calls); a new free model is
                                    # seen the same morning, not up to 6 h later
DEAD_RESTART = 6
LOW_OPEN, HIGH_OPEN = 6, 15
HUNT_WATCH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hunt_watch.py')   # 11-05: the homes, current world only
GATE_ON = os.path.join(HOME, 'ORCH_GATE_ON')
GATE_STUDY = os.path.expanduser('~/B4L_work/engine_wt_floop/tools/gate_study.py')


def now_iso():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def log(msg):
    os.makedirs(HOME, exist_ok=True)
    open(LOG, 'a', encoding='utf-8').write('%s %s\n' % (now_iso(), msg))


def kill_tree(pid, wait=30):
    """the WHOLE process tree of `pid`: taskkill /T /F on Windows (a bare kill leaves the grandchildren that hold the pipe
    open, which is the bug KILL-TREE fixes), the process group on POSIX"""
    try:
        if os.name == 'nt':
            subprocess.run(['taskkill', '/T', '/F', '/PID', str(pid)], capture_output=True, timeout=wait, **NOWIN)
        else:
            import signal
            os.killpg(os.getpgid(pid), signal.SIGKILL)
    except Exception:                                       # noqa: BLE001 (a kill that fails is the parent's own deadline)
        pass


def _tail(path):
    """the last non-empty line of a step's output file, or 'no output'"""
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            out = [x for x in f.read().splitlines() if x.strip()]
        return out[-1] if out else 'no output'
    except OSError:
        return 'no output'


CYCLE_BUDGET_S = 600      # ORCH-CYCLE-SLOW (11-13 09:0xZ): a cycle must end near this; the measured cycle was 1794 s


def cycle_left(cap, started, now=None):
    """a stage's own cap, cut to what is left of CYCLE_BUDGET_S and never below 5 s: a hung ssh or hub call costs its cap,
    never the whole cycle. Measured 11-13 09:03Z: refill 400 s (its WHOLE cap - killed, not finished), autopilot 518 s,
    research_harvest 348 s (its refill's ssh timed out), status+census 168 s, doctor 151 s, out of 1794 s."""
    now = time.time() if now is None else now
    return max(5, min(int(cap), int(CYCLE_BUDGET_S - (now - started))))


def run_tree(argv, timeout=400, cwd=None):
    """KILL-TREE (11-11, engine): run argv with its output in a FILE and a hard deadline that kills the whole TREE.
    subprocess.run(capture_output=True, timeout=...) waits for the PIPE to close, and a grandchild keeps it open: the 18:28Z
    card_refill ran 2,337 s against its 400 s budget that way and held the cycle 39 minutes while the fleet starved.
    Returns the last line of the output (or a TIMEOUT line naming it)."""
    d = tempfile.mkdtemp(prefix='orch_')
    out = os.path.join(d, 'out.txt')
    try:
        with open(out, 'wb') as fo:
            p = subprocess.Popen(argv, stdout=fo, stderr=subprocess.STDOUT, cwd=cwd, **NOWIN if os.name == 'nt'
                                 else {'start_new_session': True})
            try:
                p.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                kill_tree(p.pid)
                try:
                    p.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    pass
                return ('TIMEOUT %ds: %s' % (timeout, _tail(out)))[:200]
        return _tail(out)[:200]
    except Exception as e:                                  # noqa: BLE001 (an orchestrator step must never stop the cycle)
        return 'ERR %s' % str(e)[:120]
    finally:
        shutil.rmtree(d, ignore_errors=True)


NAMES_EVERY_S = 600
_NAMES_AT = [0.0]


def names_step(now=None, runner=None):
    """publish fleet-names.json (tools/fleet_plain_names.py --publish) at most once per NAMES_EVERY_S; '' when not due"""
    import time as _t
    now = _t.time() if now is None else now
    if now - _NAMES_AT[0] < NAMES_EVERY_S:
        return ''
    _NAMES_AT[0] = now
    return str((runner or sh)(['fleet_plain_names.py', '--publish'], 180))[:200]


def sh(args, timeout=400):
    """run a tool of this repo with no console window; the last line of its output (an orchestrator step must never stop the
    cycle). KILL-TREE (11-11): output in a file and a deadline that kills the tree, so a slow step ends at its budget."""
    return run_tree([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', args[0])] + args[1:], timeout, cwd=ROOT)


# 11-03: the master builder (Go deepseek, B4L_TIER=big) takes only [master] cards, so with none open it waits and makes no
# call by design; counting it dead restarted the windows for nothing
IDLE_BY_DESIGN = ('opencode-go/deepseek-v4.1-flash',)
WINDOW_MIN = 340         # a room window's length (agentfleet.yml: JOB_END = JOB_T0 + 340 min): its start = until - this
DEAD_AGE_MIN = 30        # a window younger than this has no dead seats yet (its seats are still starting)


LAND_OUT = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'project_land_job.out')
RB_OUT = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'room_board_job.out')
KL_OUT = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'keys_learn_job.out')
CS2_OUT = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'card_source2_job.out')
APR_OUT = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'app_review_job.out')
SOURCE2_N = 150                    # 11-06 11:1xZ: the healed fleet closed about 7 cards a minute; 100 a cycle ran dry (opencode2 CARDS LOW: 40 open, 12 working)
RF_EVERY = 540             # seconds between study feed runs (the orchestrator cycles every 600 s)
FAST_EVERY = 240           # seconds between the supply step (harvest + feed) inside a cycle's sleep, 11-11 STUDY-BUFFER
RF_OUT = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'research_feed_job.out')


INVENT_OUT = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'invent_screen_job.out')


def alive(pid, needle='project_land'):
    if not pid:
        return False
    try:
        import psutil
        return psutil.pid_exists(int(pid)) and needle in ' '.join(psutil.Process(int(pid)).cmdline())
    except Exception:                                       # noqa: BLE001 (no psutil, or the process is gone)
        return False


def bg_job(st, key, tool, args, out_path, start=None):
    """the finished job's output lines (once), and a new job started; [] while one still runs. `tool` is the name in tools/
    with or without '.py' (11-06: 'key_learn.py' became tools/key_learn.py.py)"""
    tool = tool[:-3] if tool.endswith('.py') else tool
    if alive(st.get(key), tool):
        return []
    out = []
    if st.get(key) and os.path.exists(out_path):
        out = open(out_path, encoding='utf-8', errors='replace').read().splitlines()
    f = open(out_path, 'w', encoding='utf-8')
    p = (start or subprocess.Popen)([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', tool + '.py')] + args,
                                    stdout=f, stderr=subprocess.STDOUT, cwd=ROOT, **NOWIN)
    st[key] = p.pid
    return out


def land_job(st, start=None):
    return bg_job(st, 'land_pid', 'project_land', ['land'], LAND_OUT, start)


def invent_job(st, now, start=None):
    """11-03: the invent screen (tools/invent_screen.py cycle) as a background job, started at most hourly; a finished
    job's lines come back once"""
    if alive(st.get('invent_pid'), 'invent_screen'):
        return []
    if st.get('invent_at', 0) > now - 3600:
        out = []
        if st.get('invent_pid') and os.path.exists(INVENT_OUT):
            out = open(INVENT_OUT, encoding='utf-8', errors='replace').read().splitlines()
            st['invent_pid'] = None
            if any('another screen is running' in x for x in out):        # it did nothing: try again next cycle
                st['invent_at'] = 0
        return out
    st['invent_at'] = now
    return bg_job(st, 'invent_pid', 'invent_screen', ['cycle'], INVENT_OUT, start)


def research_job(st, now, start=None, force=False):
    """11-06: the study cards (tools/research_feed.py --apply --scout) as a background job, every cycle (11-11; was hourly). Run by hand only,
    the feed sat at its open cap for hours with every card closed, and the limited keys (big kinds only, such as 'study')
    had no card; --scout queues the day's new-source card once a day. A finished job's lines come back once."""
    if alive(st.get('rf_pid'), 'research_feed'):
        return []
    # 11-11 RF-EVERY (the admin: "you always go idle while nothing working"): hourly left the seats empty for most of each
    # hour (they close a card in minutes, the writers' cards came back the next hour); now every cycle, still one job at once
    # 11-11 HARVEST-THEN-FEED: force=True right after a harvest that brought cards, so they reach the rooms this cycle,
    # not one cycle (9 min) later; still one job at once (the alive check above)
    if st.get('rf_at', 0) > now - RF_EVERY and not force:
        out = []
        if st.get('rf_pid') and os.path.exists(RF_OUT):
            out = open(RF_OUT, encoding='utf-8', errors='replace').read().splitlines()
            st['rf_pid'] = None
        return out
    st['rf_at'] = now
    return bg_job(st, 'rf_pid', 'research_feed', ['--apply', '--scout'], RF_OUT, start)


def harvest_step(st, acts, dry=False):
    """11-06 RESEARCH-TO-HUNT: a passed study answer becomes a hunt arm / a sources line (RESEARCH_HARVEST_HOLD in the engine
    home stops it); the cards it brings go out at once (HARVEST-THEN-FEED). Its own function so the supply step between
    cycles (fast_supply) runs the same code a cycle does, never a second copy of it."""
    if dry or not os.path.exists(os.path.join(ROOT, 'tools', 'research_harvest.py')):
        return acts
    # SUPPLY-THREAD: the cycle and the supply thread share this step; one harvest at a time, the other one skips its turn
    if not HARVEST_LOCK.acquire(blocking=False):
        return acts
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'research_harvest.py'), 'step'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=600, cwd=ROOT, **NOWIN)
        lines = [x for x in (r.stdout or '').splitlines() if x.strip() and not x.startswith(('SKIP', 'note:'))]
        if r.returncode:                                # a crash is never silent (stderr tail)
            lines.append('exit %d: %s' % (r.returncode, ' '.join((r.stderr or '').split())[-160:]))
        if lines:
            acts.append('research_harvest: ' + ' / '.join(lines)[:300])
        if any(x.startswith('CARDS ') or ' CARDS ' in x for x in lines):
            for ln in research_job(st, time.time(), force=True):     # HARVEST-THEN-FEED: the new cards go out now
                if ln.startswith('research_feed:') or 'Traceback' in ln:
                    acts.append(ln.strip()[:160])
    except Exception as e:                              # noqa: BLE001
        acts.append('research_harvest: ERR %s' % str(e)[:60])
    finally:
        HARVEST_LOCK.release()
    return acts


HARVEST_LOCK = threading.Lock()


def supply_loop(st, stop, step=None, nap=10.0, sleep=time.sleep, say=None):
    """SUPPLY-THREAD (11-11 18:3xZ, engine): the supply step on its own thread. It ran only in the sleep after a cycle, and a
    cycle took 2,800 s against its 600 s slot (refill 2,337 s at 17:36Z), so there was no sleep: harvest and feed ran once in
    47 minutes while 94 of 111 seats waited for cards. Now it runs every FAST_EVERY whatever the cycle is doing."""
    while not stop():
        sleep(nap)
        try:
            for ln in (step or fast_supply)(st, time.time()):
                (say or log)('supply: %s' % ln.strip()[:160])
        except Exception as e:                          # noqa: BLE001 (a supply step never kills the thread)
            (say or log)('supply failed: %s' % str(e)[:80])


def fast_supply(st, now, harvest=None, feed=None):
    """11-11 STUDY-BUFFER (engine): refill the study catalog on its own clock, between cycles. The fleet clears a burst of
    cards in ~2 minutes and then sits out the rest of the 10-minute cycle - measured 14:2xZ: 84 seats with no card, 23 cards
    landed at 14:25:18Z, all taken by 14:28:26Z, every room empty again - so the harvest step and the feed run every
    FAST_EVERY seconds while the cycle sleeps. One feed job at a time is research_job's own guard."""
    if now - st.get('fast_at', 0) < FAST_EVERY:
        return []
    st['fast_at'] = now
    acts = []
    (harvest or harvest_step)(st, acts)
    (feed or research_job)(st, time.time(), force=True)
    return acts


SWEEPS = (('sweep_pid', ['apply'], 'laptop'), ('sweepbox_pid', ['apply', '--host', 'box'], 'box'))


def sweep_jobs(st, now, start=None, home=HOME):
    """11-04: the hourly sweeps as background jobs. Run inline they held the cycle 1011 s at 19:13Z (the laptop sweep hit its
    900 s timeout), so a window that ended waited ~50 minutes for its restart. A finished sweep's last line comes back once."""
    acts = []
    for key, args, where in SWEEPS:
        out_path = os.path.join(home, 'orch_%s.out' % key)
        if alive(st.get(key), 'sweep'):
            continue
        if st.get(key) and os.path.exists(out_path):
            done = [x for x in open(out_path, encoding='utf-8', errors='replace').read().splitlines() if x.strip()]
            acts.append('sweep %s: %s' % (where, (done[-1] if done else 'no output')[:200]))
            st[key] = None
        if st.get(key + '_at', 0) < now - 3600:
            st[key + '_at'] = now
            bg_job(st, key, 'sweep', args, out_path, start)
    return acts


def dead_seats(table):
    """seats of one runner table that never made a call after 2 starts, or sit stopped after 4 or more starts. Only a window
    that is running and at least DEAD_AGE_MIN old counts (11-03 14:15Z: the cycle read the tables of windows that had ended
    hours before, counted 48 dead seats, and its restart stopped four windows started minutes earlier)"""
    out = []
    t = table or {}
    if t.get('state') != 'running':
        return out
    try:
        import datetime as _dt
        until = _dt.datetime.strptime(str(t.get('until')), '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=_dt.timezone.utc).timestamp()
        if time.time() - (until - WINDOW_MIN * 60) < DEAD_AGE_MIN * 60:
            return out
    except (TypeError, ValueError):
        pass
    # 11-05 (A107, opencode1's read): a Crouton lane is 10 identical seats on one key; 7 called and 3 waited their turn on
    # the shared key. A never-called seat whose model and key another seat here is calling with waits, it is not dead.
    calling = {(a.get('model'), a.get('key')) for a in t.get('agents') or [] if a.get('last_call') is not None}
    for a in t.get('agents') or []:
        if str(a.get('model') or '') in IDLE_BY_DESIGN:
            continue
        starts = a.get('starts') or 0
        waits = bool(a.get('model')) and (a.get('model'), a.get('key')) in calling
        if (a.get('last_call') is None and starts >= 2 and not waits) or (a.get('state') == 'stopped' and starts >= 4):
            out.append(a.get('agent'))
    return out


def strays(tables, kept=KEPT):
    """[(runner, run id)] of windows that are running although they are not kept windows"""
    out = []
    for r, t in tables.items():
        if r not in kept and t and t.get('state') == 'running' and t.get('run'):
            out.append((r, str(t['run'])))
    return out


def planned_seats(roster_path=None):
    """{runner: seats the roster gives a window now}: the main rows + each lane's `seats` + each trial. None when the roster
    cannot be read (a failed read skips the filter, never the cycle)."""
    try:
        import json
        p = roster_path or os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
        R = json.load(open(p, encoding='utf-8'))
    except Exception:                                         # noqa: BLE001 (a roster read that fails skips the step)
        return None
    out = {}
    for rn, rows in (R.get('runners') or {}).items():
        out[str(rn)] = out.get(str(rn), 0) + len([x for x in rows or [] if isinstance(x, dict) and x.get('key')])
    for rn, lane in (R.get('lanes') or {}).items():
        out[str(rn)] = out.get(str(rn), 0) + int((lane or {}).get('seats') or 0)
    for _m, t in (R.get('trials') or {}).items():
        rn = str((t or {}).get('runner'))
        out[rn] = out.get(rn, 0) + 1
    return out


def idle_kept(tables, active, kept=KEPT, opens=None, planned=None):
    """kept runners with no running window, no queued or running GitHub run, and WORK waiting: WINDOW-RESPAWN (engine
    11-12) an ended or done window with open cards and planned seats starts within one cycle; a running window is never
    doubled; a done window with no open card or no planned seat is not started (it would run nothing). 11-02: a busy
    window asked to drain ended after leader_restart's 8 minutes, and nothing started r0 again."""
    return [r for r in kept if ((tables.get(r) or {}).get('state') != 'running')
            and r not in active
            and (opens is None or (opens.get(r) or 0) > 0)
            and (planned is None or (planned.get(r) or 0) > 0)]


def failing_tool(e):
    """the tool a failed step named (the tools/<name>.py of its command) and the last 300 characters of the error (engine
    11-06: the 02:46Z line kept only 160 characters of the command, so the command and its reason were both lost)"""
    cmd = getattr(e, 'cmd', None) or []
    if isinstance(cmd, str):
        cmd = [cmd]
    name = '?'
    for a in cmd:
        s = str(a)
        if s.endswith('.py'):
            name = os.path.basename(s)
            break
    return name, str(e)[-300:]


def open_counts_read(run=None):
    """the open-card counts from `fleet_queue status`; a failed read is {} and one line, never a dead cycle (DREAM_SYSTEM,
    Fleet OS: one unguarded fleet_queue status read kills a whole cycle - measured 11-06 02:46Z/02:57Z)"""
    try:
        r = (run or (lambda: subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'status'],
                                            capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240,
                                            cwd=ROOT, **NOWIN)))()
        return open_counts(r.stdout or ''), ''
    except Exception as e:                                  # noqa: BLE001
        tool, tail = failing_tool(e)
        return {}, 'open counts ERR (%s): %s' % (tool, tail[-160:])


def open_counts(rows):
    """{runner: open cards} from `fleet_queue status` text: 'r0  24  15  996 (418) ...' (queued, open, closed)"""
    out = {}
    for ln in rows.splitlines():
        p = ln.split()
        if len(p) >= 4 and p[0].startswith('r') and p[0][1:].isdigit() and p[2].isdigit():
            out[p[0][1:]] = int(p[2])
    return out


def needs_rebalance(opens, kept=KEPT):
    """CADENCE (11-11, engine): the old trigger was 'one kept runner under 6 open while another over 15', so 12 rooms at
    13-14 cards never rebalanced while a room sat at 0; now a kept runner at 0 open while any other holds a card is a
    rebalance too. FIX (engine's 23:30Z): only the runners the counts HOLD are read, so a caller's partial dict is not a
    fleet of empty rooms (test_needs_rebalance_false_balanced); a full status read names every kept runner, zeros included."""
    have = [r for r in kept if r in opens]
    if not have:
        return False
    kv = [int(opens.get(r, 0) or 0) for r in have]
    pool = [int(v or 0) for v in opens.values()]          # any runner holding cards can give them away
    return (min(kv) < LOW_OPEN and max(pool or [0]) > HIGH_OPEN) or (min(kv) == 0 and max(pool or [0]) > 0)


def stalled_kept(opens, working, st, kept=KEPT):
    """kept windows holding open cards with 0 working seats for 2 cycles in a row while another kept window has 3+ working
    (11-03 20:3xZ: after the OpenCode beam cap r1 and r2 held 68 cards with nothing free to run them until 00:00Z, while r0 ran 9
    seats on the stealth fallbacks and was running dry; the low/high trigger never fired at r1 10, r2 58, r0 34)"""
    z = st.setdefault('zero_working', {})
    for r in kept:
        z[r] = z.get(r, 0) + 1 if (working.get(r, 0) == 0 and opens.get(r, 0) > 0) else 0
    if not any(working.get(r, 0) >= 3 for r in kept):
        return []
    return [r for r in kept if z.get(r, 0) >= 2]


GH_LOOP_LOG = 'engine/current/data/fleet-loop-log.jsonl'   # the GitHub loop job's heartbeat, one line a pass (10 min)
GH_LOOP_FRESH_S = 25 * 60
GH_LOOP_DISPATCH_S = 20 * 60     # WINDOW-RESPAWN: the loop owns a start it dispatched this recently; older ones are ours


def gh_loop_at():
    """the 'at' of the GitHub loop's last heartbeat line, or None when it cannot be read"""
    try:
        import fleet_lanes
        body = fleet_lanes.read_art(GH_LOOP_LOG)
        last = (body if isinstance(body, str) else '').strip().splitlines()[-1]
        return json.loads(last).get('at')
    except Exception:                                       # noqa: BLE001 (unread: the laptop starts windows itself)
        return None


def gh_loop_owns(at, now, fresh_s=GH_LOOP_FRESH_S):
    """True when the GitHub loop's last pass is under fresh_s old"""
    try:
        t = calendar.timegm(time.strptime(at, '%Y-%m-%dT%H:%M:%SZ'))
    except (TypeError, ValueError):
        return False
    return 0 <= now - t < fresh_s


def recent_dispatched(lines, now, within=GH_LOOP_DISPATCH_S):
    """the runners the GitHub loop dispatched in the last `within` seconds, from its heartbeat lines (each a JSON with
    'at' and 'dispatched': [{'runner': '0'}...]). WINDOW-RESPAWN (engine 11-12): the loop owns only the starts it can see -
    a runner it did NOT dispatch is the orchestrator's to start, even while the loop's heartbeat is fresh."""
    out = set()
    for ln in (lines or []):
        try:
            d = json.loads(ln)
            at = calendar.timegm(time.strptime(str(d.get('at')), '%Y-%m-%dT%H:%M:%SZ'))
        except (ValueError, TypeError):
            continue
        if not (0 <= now - at <= within):
            continue
        for x in d.get('dispatched') or []:
            r = str((x or {}).get('runner') or '')
            if r:
                out.add(r)
    return out


def gh_loop_dispatched(now, within=GH_LOOP_DISPATCH_S):
    """the set above from the loop's log artifact, or None when it cannot be read (the old deferral then stands)."""
    try:
        import fleet_lanes
        body = fleet_lanes.read_art(GH_LOOP_LOG)
        return recent_dispatched(str(body or '').splitlines(), now, within)
    except Exception:                                       # noqa: BLE001 (unread: keep the old deferral)
        return None


def starts_after_loop(idle, dispatched_recent, fresh):
    """WINDOW-RESPAWN (engine 11-12): a fresh loop heartbeat does not hold a runner the loop has NOT dispatched recently;
    None (log unreadable) keeps the old deferral, and a stale heartbeat starts everything."""
    if not fresh:
        return list(idle)
    if dispatched_recent is None:
        return []
    return [r for r in idle if r not in dispatched_recent]


def should_restart(dead_by_runner, last_restart, now):
    total = sum(len(v) for r, v in dead_by_runner.items() if r in KEPT)
    return total >= DEAD_RESTART and (last_restart is None or now - last_restart >= RESTART_GAP_S), total


def census_due(mtime, now=None, every_s=CENSUS_S):
    """True when the router's census is missing or older than CENSUS_S: STEALTH-SEAT (11-12) runs it every 2 h, not 6 - it
    reads provider lists only and makes no model calls, so a new free model is seen the same morning."""
    now = time.time() if now is None else now
    return not mtime or now - float(mtime) > float(every_s)


def new_hunt_rows(lines, seen):
    """[(key, text)] for READY lines of hunt_watch not seen before"""
    out = []
    for ln in lines:
        if not ln.startswith('READY'):
            continue
        key = hashlib.sha1(ln.encode('utf-8', 'replace')).hexdigest()[:12]
        if key not in seen:
            out.append((key, ln[:300]))
    return out


def close_rule(what):
    """LEADER-ROWS (11-12, atlas, engine DM 70498): the close rule a raised row carries - derived from its own words, the
    same derivation reads the legacy rows that were raised before this code. None for kinds with no machine-checkable cause:
    those rows stay for the leader. Kinds: autoship (a hunt finished / a controller stuck - the box acted on the candidate),
    roster (dead seats - the current roster holds none of those names any more), land (HOLD PJ... - project_landed or the
    repo settled every PJ in the line)."""
    w = str(what or '')
    m = _CAND_RX.search(w)
    if w.startswith('A hunt finished') or w.startswith('A hunt controller is stuck'):
        return {'kind': 'autoship', 'cand': m.group(0)} if m else None
    if 'dead seats in the kept windows' in w:
        names = sorted(set(_SEAT_RX.findall(w)))
        return {'kind': 'roster', 'names': names} if names else None
    if w.startswith('Held project room tests'):
        pjs = {}
        for mm in re.finditer(r'HOLD (PJ\d+):([\s\S]*?)(?=HOLD PJ|$)', w[:4000]):
            pjs[mm.group(1)] = re.findall(r'(?:tools|studies|portfolio_sim|engines)/[^\s:]+\.py', mm.group(2))
        return {'kind': 'land', 'pjs': pjs} if pjs else None
    return None


def close_leader_rows(path=None, autoship_path=None, landed_path=None, roster_path=None, now=None):
    """LEADER-ROWS: every cycle closes the rows whose CAUSE is gone - status 'closed' plus a closed_why line naming the
    evidence (the autoship stage, the roster sha, the PJ landed/dropped). The screen (fleet_ctl R-rows) keeps only rows
    whose cause is live. Pure reads of the three state files; one atomic write of the explore file, and only when something
    closed. An unreadable evidence file means no close for that kind, never a blind close.
    FIX 70778 (11-12, atlas): path resolves at CALL time (path or EXPLORE), not def time - the old default froze the
    live cockpit EXPLORE.json into the signature at import, so a test that patches FO.EXPLORE/FO.HOME and drives a
    live cycle() (the kill-438 harness and its dry=False phases) still read AND wrote the real engine state beside
    the fleet_ctl writer - the land check's 1800 s timeout class. Tests now stay inside their tmp home."""
    import hashlib
    path = path or EXPLORE
    autoship_path = autoship_path or os.path.join(HOME, 'autoship_state.json')
    landed_path = landed_path or os.path.join(HOME, 'project_landed.json')
    roster_path = roster_path or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
                                              'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')
    now = now or time.time()
    try:
        d = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return []
    rows = d.get('rows') or []
    if not any(r.get('status') == 'pending' for r in rows):
        return []

    def _read(p):
        try:
            return json.load(open(p, encoding='utf-8'))
        except (OSError, ValueError):
            return None
    auto = _read(autoship_path)
    landed = _read(landed_path)
    roster_txt = None
    try:
        roster_txt = open(roster_path, encoding='utf-8').read()
    except OSError:
        pass
    def _autoship_stage(auto_obj, cand):
        if not isinstance(auto_obj, dict):
            return None
        for k, v in auto_obj.items():
            if str(k).endswith('|auto: ' + str(cand)) and isinstance(v, dict) and v.get('stage'):
                return v.get('stage'), k
        return None

    closed = []
    for r in rows:
        if r.get('status') != 'pending':
            continue
        rule = r.get('close') or close_rule(r.get('what') or r.get('title') or '')
        if not rule:
            continue
        why = ''
        if rule.get('kind') == 'autoship' and rule.get('cand'):
            got = _autoship_stage(auto, rule['cand'])
            if got:
                why = 'autoship stage %s (%s)' % (got[0], got[1])
        elif rule.get('kind') == 'roster' and roster_txt is not None:
            still = [n for n in rule.get('names') or [] if n in roster_txt]
            if rule.get('names') and not still:
                why = 'roster %s holds none of these %d seats any more' % (
                    hashlib.sha1(roster_txt.encode('utf-8')).hexdigest()[:8], len(rule['names']))
        elif rule.get('kind') == 'land' and isinstance(landed, dict):
            pjs = rule.get('pjs') or {}
            done = {}
            for pj, files in pjs.items():
                if pj in landed and (landed.get(pj) or {}).get('files'):
                    done[pj] = 'landed %s' % str((landed.get(pj) or {}).get('at') or '')[:16]
                elif files and not any(os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', f)) for f in files):
                    done[pj] = 'dropped (no test file in the repo)'
                else:
                    done = None
                    break
            if done:
                why = 'project_land settled every PJ: %s' % json.dumps(done)[:180]
        if why:
            r['status'] = 'closed'
            r['closed_at'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))
            r['closed_why'] = why
            closed.append(r['id'])
    if closed:
        json.dump(d, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    return closed


def add_row(what, pri=1, path=EXPLORE, close=_AUTO):
    d = json.load(open(path, encoding='utf-8'))
    ids = [r['id'] for r in d['rows'] if r['id'].startswith('A') and r['id'][1:].isdigit()]
    nid = 'A%03d' % (max([int(i[1:]) for i in ids] or [0]) + 1)
    if close is _AUTO:
        close = close_rule(what)
    row = {'id': nid, 'pri': pri, 'status': 'pending', 'what': what, 'evidence': 'raised by fleet_orchestrator %s' % now_iso()}
    if close:
        row['close'] = close
    d['rows'].append(row)
    json.dump(d, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    return nid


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


def ledger(what, status='applied'):
    n = top_id(LEDGER, 'OR')
    open(LEDGER, 'a', encoding='utf-8').write(json.dumps({'id': 'OR%d' % (n + 1), 'ts': now_iso(), 'what': what, 'status': status}) + '\n')


def load_state():
    try:
        return json.load(open(STATE, encoding='utf-8'))
    except (OSError, ValueError):
        return {'last_restart': None, 'seen_hunts': []}


def beat(F, dry=False):
    """THE LAPTOP'S HEARTBEAT on the hub (11-03: the laptop's DNS was down 8 hours and nothing restarted a window). The box's
    fleet_keepalive.py (engine/fleet-loop) starts idle kept windows only while this beat is older than its limit, so the two
    never start the same window, and it honours the off switch (FLEET_OFF) the beat carries."""
    off = os.path.expanduser('~/B4L/agents/engine/FLEET_OFF')
    body = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'kept': list(KEPT), 'off': os.path.exists(off),
            'roster': 'ai_fleet.json'}
    if not dry:
        try:
            F.cc_post('orchestrator-beat', 'the laptop orchestrator is alive', body)
        except Exception as e:                              # noqa: BLE001 (a beat that fails is what the box watches for)
            log('beat not posted: %s' % str(e)[:100])
    return body


RUNS_CONFIRM_S = 600   # HUB-READS (engine 11-13): GitHub's own run list is confirmed at most once per 10 min. A
                       # QUEUED run is in no live table by definition, so this one cannot come from the hub - but its
                       # answer does not change minute by minute either, and the orchestrator asked it every cycle.
_RUNS_CACHE = {}


def _gh_runs_cached(fb):
    """free_bottleneck.gh_runs, kept RUNS_CONFIRM_S: one GitHub call per window instead of one per cycle."""
    try:
        repo = fb.dispatch_repo()
    except Exception:                                       # noqa: BLE001 (no repo, no cache: ask as before)
        return fb.gh_runs()
    hit = _RUNS_CACHE.get(repo)
    now = time.time()
    if hit and now - hit[0] < RUNS_CONFIRM_S:
        return hit[1]
    val = fb.gh_runs(repo)
    _RUNS_CACHE[repo] = (now, val)
    return val


def code_stamp(files=None):
    """the modification times of this file and the tools a cycle runs: a change restarts the loop (11-05)"""
    here = os.path.dirname(os.path.abspath(__file__))
    files = files or [os.path.abspath(__file__)] + [os.path.join(here, f) for f in (
        'hunt_watch.py', 'engine_cards.py', 'project_cards.py', 'fleet_queue.py', 'next_piece.py', 'project_land.py',
        'roster_hourly.py',                      # ROSTER-HOURLY: its step runs in THIS process, so a fix needs the restart
        # 11-11 STATE-WIPE: the harvest step runs research_harvest + research_feed in THIS process; without them here a fix to
        # either never reached the loop (it kept the 14:53Z code that read a busy state as empty and saved it back, twice)
        'research_feed.py', 'research_harvest.py')]
    out = []
    for f in files:
        try:
            out.append((f, os.path.getmtime(f)))
        except OSError:
            out.append((f, None))
    return out


def roster_step(why, step=None, **kw):
    """ROSTER-HOURLY (engine 11-13 22:41Z, DM 72365): the orchestrator's roster work is roster_hourly's step, never
    fleet_ctl's own roster.top5 verb - the step runs in its own clean worktree at origin/master, commits ONLY
    compute/fleet_kit/room_lane/ai_fleet.json and publishes the kit after a confirmed push, so a changed plan reaches the
    windows with nobody in the middle (the FC.run call here did neither, and it planned from the live checkout). The same
    step's line is appended to roster_hourly's log, which is what its hourly gate reads. `why` names the caller; `step`
    and **kw let a test plant the step without git or the hub. Returns {'rc', 'plan', 'said'} for the cycle's log."""
    import roster_hourly as RH
    if step is None:
        kw.update(publish=RH.kit_publish, log=RH.append_log, kitpub=RH.KITPUB)
    rc, line = (step or RH.step)(RH.DEFAULT_TREE, **kw)
    line = line or {}
    said = '%s%s' % ('%s: ' % why if why else '', ('FAILED ' if rc else '') + str(line.get('plan') or '?'))
    for k in ('seats', 'commit', 'kit', 'published', 'why'):
        if line.get(k):
            said += ' %s=%s' % (k, str(line[k])[:90])
    return {'rc': rc, 'plan': line.get('plan'), 'said': said}


def roster_hourly_tick(step=None, due=None):
    """the hourly clock, asked once a cycle (engine 11-13 22:41Z: the orchestrator stays the clock, ONE runner): a step
    only when this UTC hour has no good plan yet, so the roster follows a 429, a reset or a room change within the hour
    and the cycle right after 00:00Z is the one that reseats the day-capped keys. '' when the hour is already done, which
    costs one read of roster_hourly's own log; `due` and `step` let a test plant both without the file or git."""
    import roster_hourly as RH
    ok, _last = (due or RH.due)()
    if not ok:
        return ''
    return roster_step('roster_hourly (hour)', step=step)['said']


def cycle(opt, st):
    import fleet_queue as F
    beat(F, opt['dry'])
    # 11-08 (burn review): the room tables are independent hub reads, so they run side by side (fleet_queue.prefetch, as
    # fleet_seats.read_tables does). cc_read raises after its retries and one raise fails the whole prefetch, so that
    # case falls back to the old serial loop (None for a failed read).
    try:
        got = F.prefetch(['room-r%s' % r for r in RUNNERS])
        tables = {r: got.get('room-r%s' % r) for r in RUNNERS}
    except Exception:                                       # noqa: BLE001
        tables = {}
        for r in RUNNERS:
            try:
                tables[r] = F.cc_read('room-r%s' % r)
            except Exception:                               # noqa: BLE001
                tables[r] = None
    # 11-04 00:37Z: r0's job got a SIGTERM (exit 143) before its last table, which kept saying "running, 10 of 10 working";
    # the cycle counted it working and never started a window for 20 cards. A kept runner's running table is checked
    # against GitHub (one call each): an ended run reads 'ended', so idle_kept starts it again.
    for r in KEPT:
        try:
            tables[r] = F.ended_table(tables[r])
        except Exception:                                   # noqa: BLE001 (GitHub unread: the table stays as it was)
            pass
    dead = {r: dead_seats(tables[r]) for r in KEPT}
    working = {r: sum(1 for a in (tables[r] or {}).get('agents') or [] if a.get('state') == 'working')
               if (tables[r] or {}).get('state') == 'running' else 0 for r in KEPT}      # an ended window's seats work for nobody
    seats = {r: len((tables[r] or {}).get('agents') or []) for r in KEPT}
    acts = []
    dry = opt['dry']
    clock = [time.time(), {}]                               # 11-03: cycles ran 34+ minutes; each stage's seconds go in the log
    cycle_t0 = clock[0]                                     # ORCH-CYCLE-SLOW (11-13 09:0xZ): the cycle's own clock

    def left(cap):
        """ORCH-CYCLE-SLOW (11-13): a stage's own cap, cut to what is left of CYCLE_BUDGET_S, so a hung ssh or hub call
        costs its cap and never the cycle. Measured 09:03Z: a 1794 s cycle - refill 400 s (its WHOLE cap: killed, not
        finished), autopilot 518 s, research_harvest 348 s (its refill's ssh timed out), status+census 168, doctor 151."""
        return cycle_left(cap, cycle_t0)

    def mark(name):
        now = time.time()
        clock[1][name] = int(now - clock[0])
        clock[0] = now
    # 11-07 (engine): the laptop's own processes, first in every cycle. nous1's endless io.txt loop (764 min) and Hermes
    # whole-home greps stalled every Python import 20-90 s, and the fleet stood at 0 of 72 seats from 11:09Z to 16:30Z with
    # no panel or doctor seeing it. proc_watch stops a whole-tree search past 10 min, any search past 30, an endless inline
    # loop past 60 (by PID, owner DM'd), and reports heavy disk or CPU users.
    pw = sh(['proc_watch.py'] + ([] if dry else ['--apply', '--dm']), 180)
    if not pw.startswith('PROC WATCH: 0 to stop, 0 heavy'):
        acts.append(pw)
    if not dry:                                          # 11-07 18:1xZ: its own loop every 2 min between the cycles
        kp = sh(['proc_watch.py', 'kick'], 60)
        if 'started' in kp:
            acts.append(kp)
    for r, run in strays(tables):
        acts.append('stop stray window r%s run %s' % (r, run))
        if not dry:
            sh(['fleet_queue.py', 'stop', '--runner', r, '--run', run], 120)
    active = None
    try:                                                    # a queued run shows in no live table: read GitHub's own list (free_bottleneck.gh_runs) for windows on switched-off runners
        import importlib.util
        spec = importlib.util.spec_from_file_location('free_bottleneck', os.path.expanduser('~/B4L/agents/engine_helper/quality/free_bottleneck.py'))
        fb = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(fb)
        active = set()
        for rid, info in _gh_runs_cached(fb).items():
            rn = [str(x) for x in info.get('runners') or []]
            if info.get('status') in ('queued', 'pending', 'waiting', 'in_progress'):
                active.update(rn)
            if info.get('status') in ('queued', 'pending', 'waiting', 'in_progress') and rn and all(x not in KEPT for x in rn):
                for x in rn:
                    acts.append('stop stray run %s (runner %s, %s)' % (rid, x, info.get('status')))
                    if not dry:
                        sh(['fleet_queue.py', 'stop', '--runner', x, '--run', rid], 120)
    except Exception as e:                                  # noqa: BLE001
        log('stray run scan failed: %s' % str(e)[:100])
    mark('strays')
    opens, opens_err = open_counts_read()          # ENGINE-CYCLE-LOG: a failed read skips its step, never the cycle
    if opens_err:
        acts.append(opens_err)
    stalled = stalled_kept(opens, working, st)
    if stalled and st.get('stall_rebalance_at', 0) > time.time() - 3600:
        stalled = []                                        # at most once an hour
    rebalanced = bool(needs_rebalance(opens) or stalled)
    if rebalanced:
        if stalled:
            st['stall_rebalance_at'] = time.time()
        acts.append('rebalance onto kept windows (open %s%s)' % ({r: opens.get(r) for r in KEPT}, '; 0 working in r%s' % ',r'.join(stalled) if stalled else ''))
        if not dry:
            sh(['fleet_queue.py', 'rebalance', '--smart', '--skip', ','.join(r for r in RUNNERS if r not in KEPT)], 300)
    mark('status:plan')
    planned = planned_seats()                                   # WINDOW-RESPAWN: a runner the roster gives no seat is not started
    mark('status:idle')
    idle = idle_kept(tables, active, opens=opens or None, planned=planned) if active is not None else []      # GitHub's list unread: start nothing (a queued run would be doubled)
    gh_at = gh_loop_at()
    if idle and gh_loop_owns(gh_at, time.time()):
        # 11-05 (the admin: "run the loop ... from the runners"): the GitHub loop job (fleet_loop.yml) starts the windows
        # while its heartbeat is fresh; two starters could double a window. WINDOW-RESPAWN (engine 11-12): the loop only
        # owns the starts IT DISPATCHED - a runner with no live run that it did not dispatch in its last passes (a window
        # that ended before a fix, or one that wrote no respawn) is started here, or it waits for hours with cards and seats.
        _recent = gh_loop_dispatched(time.time())
        _start = starts_after_loop(idle, _recent, True)
        _held = [r for r in idle if r not in _start]
        if not _start:
            # every idle runner is the loop's (it dispatched it, or its log is unread): the 11-05 line, unchanged
            acts.append('GitHub loop owns window starts (heartbeat %s): not starting %s' % (
                gh_at, ','.join('r' + r for r in idle)))
        else:
            if _held:
                acts.append('GitHub loop dispatched r%s within %d min (heartbeat %s): not starting them' % (
                    ','.join(_held), GH_LOOP_DISPATCH_S // 60, gh_at))
            acts.append('GitHub loop did not start r%s and has no live run for them: starting them (WINDOW-RESPAWN)' % ','.join(_start))
        idle = _start
    if idle:
        acts.append('start kept window(s) with none running: %s' % ','.join('r' + r for r in idle))
        if not dry:
            F.dispatch(idle)
    mark('status:restart')
    go, total = should_restart(dead, st.get('last_restart'), time.time())
    if go:
        acts.append('restart kept windows: %d dead seats' % total)
        if not dry:
            sh(['leader_restart.py', '--only', ','.join(KEPT), '--quiet', '2', '--minutes', '8'], 600)
            st['last_restart'] = time.time()
    # 11-03 (the admin: "you made a tool to review all our provider and models ... you just dont use or update your own
    # tools"): the model census and router (every model our keys reach, its class - free, stealth, preview, go-free
    # unlimited, go-quota - its limits and our own record) are rebuilt every 6 hours; seats are chosen from router.md
    router_md = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'census', 'router.md')
    mark('status:census_start')
    census = not dry and census_due(os.path.getmtime(router_md) if os.path.exists(router_md) else 0, time.time())
    if census:
        os.environ.setdefault('B4L_LOOP_HOME', os.path.dirname(os.path.dirname(router_md)))
        # 11-04 20:5xZ: the router has ONE owner, live_loop_feed.refresh_router (it copies the loop's archive first, then
        # writes its stamp). Running model_router here too raced the feed's copy of archive.jsonl (PermissionError at 20:35Z)
        try:
            import live_loop_feed as LF
            rt = LF.refresh_router()
        except Exception as e:                              # noqa: BLE001
            rt = 'failed: %s' % str(e)[:120]
        acts.append('model census: %s; router: %s' % (sh(['model_census.py', '--out', os.path.dirname(router_md), '--publish'], 600), rt))
        # 11-11 (MODEL-BOOK): the same 6-hourly tick rebuilds every seat's fallback chain from the measured book and commits it
        # alone (the roster.fallbacks verb); the runners read it at their next start/swap, so a chain change needs no window
        # restart, and the file is left alone when the book did not change.
        acts.append('roster fallbacks: %s' % sh(['roster_fallbacks.py'], 300))
        # 11-03: then the seats follow the new router and fresh probes by themselves (the strongest model that answers);
        # a changed roster is pushed and the kit published, and the doctor restarts the windows that started before it
        try:
            import fleet_ctl as FC
            # 11-06 23:4xZ (engine): the model trials tick here, before the seats are placed. models.trial ran once (11-05
            # 20:01Z) and never again: its close rules (12 h with no call, 48 h at most) only act on a tick, so 2 dead
            # trials held their provider slots 28 h and no new free model got a seat (longcat had 13 cards at 100 %).
            tr = FC.run('models.trial', {})
            acts.append('models.trial: %s' % (str(tr.get('output') or tr.get('refused') or '').strip().splitlines()[-1:] or ['?'])[0][:120])
            # ROSTER-HOURLY (engine 11-13 22:41Z, DM 72365): the census rewrote the router, so the seats are replanned now,
            # by roster_hourly's step in its own worktree (never fleet_ctl's roster.top5 on this checkout) - it commits the
            # roster file alone and publishes the kit after a confirmed push, so the new plan reaches the windows here.
            acts.append(roster_step('roster_hourly (census)')['said'][:240])
        except Exception as e:                              # noqa: BLE001
            acts.append('roster_hourly (census) failed: %s' % str(e)[:120])
    # RESEAT-ON-RESET (engine 11-11 23:50Z, row t_261111235511d41d4f): a key whose day hold ended since the last plan is
    # reseated in THIS cycle, not at the next 6-hourly census (the OC free day resets at 00Z; the tick can be hours later).
    if not dry:
        try:
            due, _last = reseat_due()
        except Exception as e:                              # noqa: BLE001
            due = []
            acts.append('reseat on reset: holds unreadable (%s)' % str(e)[:80])
        if due:
            try:
                r = roster_step('reseat on reset (%d hold(s) ended)' % len(due))
                acts.append(r['said'][:240])
                if r['rc'] == 0 and r['plan'] in ('changed', 'unchanged'):
                    reseat_mark()          # a skipped hour (a landing) is not a plan: the reset stays due for the next cycle
            except Exception as e:                          # noqa: BLE001
                acts.append('reseat on reset failed: %s' % str(e)[:120])
    # ROSTER-HOURLY's clock (engine 11-13 22:41Z: the orchestrator stays the clock, one runner). The census and reseat steps
    # above are forced by their own event; this is the hourly beat between them, so a 429, a room change or a key's reset
    # reaches the roster within the hour with no second runner. The gate is roster_hourly's own log: a cycle that is not due
    # costs one file read, and the 00:0xZ cycle is the one right after the day caps reset.
    if not dry:
        try:
            said = roster_hourly_tick()
            if said:
                acts.append(said[:240])
        except Exception as e:                              # noqa: BLE001
            acts.append('roster_hourly (hour) failed: %s' % str(e)[:120])
    mark('status+census')
    if not dry:
        # 11-08 (burn review): the open counts read at the top of this cycle are handed over, so card_refill skips a second
        # `fleet_queue status`; not when a rebalance, a restart or the census ran since (seats took cards meanwhile)
        fresh = (['--opens', ','.join('%s=%d' % (k, v) for k, v in sorted(opens.items()))]
                 if opens and not opens_err and not rebalanced and not go and not census else [])
        sh(['card_refill.py', '--min', str(opt['min']), '--batch', str(opt['batch'])] + fresh, left(240))
        mark('refill')
        # 11-05: the GitHub loop job pops from the hub card pool (the laptop is its one writer); keep it topped up so the
        # rooms get goal cards while the laptop is off
        acts.append(sh(['card_pool.py'], 300))
        mark('pool')
        # FEED-NAMES (12-08): nothing ever ran `fleet_plain_names.py --publish`, so the hub answered 404 for fleet-names.json
        # while the Suite's plain names waited on it; a try/except step on its own 10 min gate keeps it published
        try:
            _s = names_step()
            if _s:
                acts.append(_s)
        except Exception as e:                              # noqa: BLE001
            acts.append('fleet-names publish failed: %s' % str(e)[:120])
        # 11-05: the next kill-card batch (a file's faults on the runners, then its survivors as cards) without the leader
        acts.append(sh(['card_supply.py', 'step', '--open', str(sum(opens.values()))], 1200))
        mark('supply')
        # 11-06: the second source (kill cards on lines no test runs yet, 2,054 ready at 06:5xZ) tops the queue up when the
        # open cards fall under one per two seats (70 seats sat with no card while the batches ran): a background job, at
        # most SOURCE2_N cards a cycle, never inline
        if not dry and sum(opens.values()) < max(30, sum(seats.values())):         # 11-06: one card a seat (was half: the queue emptied between cycles)
            # 11-07 03:2xZ (engine): it fetches the new batches' shard rows itself now. card_supply merges each batch ON THE BOX
            # and removes its worktree, so the laptop never had the unrun rows: with --no-fetch, 156 runs read 'not read yet'
            # and it queued 0 cards while the fleet stood at 31 working beside 52 open cards. A background job: no cycle waits.
            for ln in bg_job(st, 'cs2_pid', 'card_source2', ['--apply', '--n', str(SOURCE2_N)], CS2_OUT):
                if 'queued' in ln or 'refused' in ln or 'Traceback' in ln:
                    acts.append('card_source2: %s' % ln.strip()[:160])
            # 11-08 (the admin: "is it something that should be automated? ... without burning you"): the app's review
            # batches are the third source. app_review_cut --next queues the next batch of B4L Suite files only when the
            # last batch is 80% answered, so engine's hand checks keep pace; the sub-leads no longer DM CARDS LOW.
            for ln in bg_job(st, 'apr_pid', 'app_review_cut', ['--next', '--apply'], APR_OUT):
                if ln.startswith('app review:') or 'Traceback' in ln:
                    acts.append(ln.strip()[:160])
        mark('source2')
        if not dry:
            for ln in research_job(st, time.time()):
                if ln.startswith('research_feed:') or 'Traceback' in ln:
                    acts.append(ln.strip()[:160])
        # 11-05: a box hunt controller whose code changed on the box restarts with the same command, home and output
        acts.append(sh(['hunt_code_watch.py', '--apply'], 240))
        # 11-04: off unless B4L_FILLER_CARDS=1. 29 'Branch CODE REVIEW' cards closed today, none landed or used (fleet_hour CUT);
        # a seat with no purposeful card makes no call and costs nothing (the admin: no burning agents for no gain)
        if os.environ.get('B4L_FILLER_CARDS') == '1' and sum(opens.get(r, 0) for r in KEPT) < 12:
            sh(['review_cards.py', 'auto', '--n', '8'], 300)
        # 11-04: answers_judge judged 1556 fleet rules since 10-31 and passed none; its research cards are filler now, so it
        # runs only with them (B4L_FILLER_CARDS=1). It cost 1-3 minutes of the laptop each cycle.
        judged = sh(['answers_judge.py', '--coins', 'xrp,ada,doge'], 1500) if os.environ.get('B4L_FILLER_CARDS') == '1' else 'off (no research cards)'
        mark('judge')
    else:
        judged = 'dry'
    gate = 'off'
    if os.path.exists(GATE_STUDY) and not dry and os.path.exists(GATE_ON):      # off since 10-31: the size lean is inert (see O168); touch ORCH_GATE_ON to run it again
        try:
            r = subprocess.run([sys.executable, '-X', 'utf8', GATE_STUDY, 'auto'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900,
                               cwd=os.path.dirname(os.path.dirname(GATE_STUDY)), **NOWIN)
            out = [x for x in ((r.stdout or '') + (r.stderr or '')).strip().splitlines() if x.strip()]
            gate = (out[-1] if out else 'no output')[:200]
        except Exception as e:                              # noqa: BLE001
            gate = 'ERR %s' % str(e)[:100]
        if gate.startswith('sent') or (gate.startswith('read') and '[]' not in gate):
            acts.append('gate study: ' + gate)
            if gate.startswith('read'):
                acts.append('raised work row %s for fleet rules under the Bonferroni bar' % add_row('A gate study found rules under its bar: %s. Run them again (replicate on shifted weeks, holdout on another coin) before anything goes to the bot.' % gate, 1))
    auto_msg = ''
    mark('gate')
    if not dry and os.path.exists(os.path.join(ROOT, 'tools', 'autopilot.py')):
        try:                                                # the offline hunter and optimizer keep working: harvest finished rounds into the scoreboard, start the next family (never a message to the bot)
            # ORCH-CYCLE-SLOW (engine 71902): the GAIN step keeps its OWN cap. It stands after strays + status+census +
            # refill (58 + 168 + 400 = 626 s in the measured cycle), so cycle_left() would hand it the 5 s floor - the
            # budget must cut the plumbing, never the step that starts the hunt rounds (HUNT-THROUGHPUT's 168 arms).
            r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'autopilot.py'), 'step'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=600, cwd=ROOT, **NOWIN)
            lines = [x for x in (r.stdout or '').splitlines() if x.strip() and not x.startswith('note:')]
            auto_msg = ' / '.join(lines)[:160]
            if lines:
                acts.append('autopilot: ' + auto_msg)
        except Exception as e:                              # noqa: BLE001
            auto_msg = 'ERR %s' % str(e)[:60]
    mark('autopilot')
    if not dry and os.path.exists(os.path.join(ROOT, 'tools', 'autoship.py')):
        try:                                                # 11-06 AUTOSHIP: a scoreboard row that passes every gate ships itself (a stop line is a LEADER line; AUTOSHIP_HOLD in the engine home stops it)
            # ORCH-CYCLE-SLOW (engine 71902): autoship SHIPS - its own cap too, for the same reason as autopilot's above
            r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'autoship.py'), 'step'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900, cwd=ROOT, **NOWIN)
            lines = [x for x in (r.stdout or '').splitlines() if x.strip() and not x.startswith(('SKIP', 'DONE', 'WAIT', 'FAN running', 'note:'))]
            if lines:
                acts.append('autoship: ' + ' / '.join(lines)[:300])
        except Exception as e:                              # noqa: BLE001
            acts.append('autoship: ERR %s' % str(e)[:60])
    mark('autoship')
    if not dry and os.path.exists(os.path.join(ROOT, 'tools', 'research_harvest.py')):
        harvest_step(st, acts)
    mark('research_harvest')
    if not dry and os.path.exists(os.path.join(ROOT, 'tools', 'project_land.py')):
        try:                                                # 11-02: the project room's PASS tests land by themselves (each checked alone in a clean worktree); a held one becomes a work row
            # 11-03: it downloads ~1 GB run artifacts for slimmed answers, so it held the cycle 30+ minutes (health RED twice). It
            # runs as its own background job now, one at a time; each cycle reads the finished job's output and starts the next.
            out = land_job(st)
            got = [x for x in out if x.startswith('landed')]
            held = [x.strip() for x in out if x.strip().startswith('HOLD')]
            if got:
                acts.append('project_land: ' + got[0])
            if held:
                acts.append('raised work row %s for held project tests' % add_row('Held project room tests (project_land land): %s. Fix each test for this laptop or leave it out, then commit it.' % ' | '.join(held)[:600], 1))
        except Exception as e:                              # noqa: BLE001
            acts.append('project_land ERR %s' % str(e)[:60])
    if not dry and os.path.exists(os.path.join(ROOT, 'tools', 'invent_screen.py')):
        try:                                                # 11-03: the invent screen closes the gain loop: PASS knob -> its own engine -> stage2 vs LIVE -> port card
            out = invent_job(st, time.time())
            for x in out:
                if 'LIVE sent' in x or ' queued, ' in x or (' judged now' in x and not x.startswith('invent_screen: 0 ')):
                    acts.append('invent: ' + x.strip()[:160])
        except Exception as e:                              # noqa: BLE001
            acts.append('invent ERR %s' % str(e)[:60])
    doctor = ''
    mark('project_land+invent')
    if not dry and os.path.exists(os.path.join(ROOT, 'tools', 'fleet_doctor.py')):
        try:                                                # 11-02 (the admin: automate the plumbing): the doctor fixes what it can through fleet_ctl's verbs
            r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'fleet_doctor.py')], capture_output=True, text=True, encoding='utf-8',
                               errors='replace', timeout=left(240), cwd=ROOT, **NOWIN)
            dl = [x.strip() for x in (r.stdout or '').splitlines() if x.strip()]
            doctor = ' / '.join(dl)[:300]
            acts += ['doctor: ' + x for x in dl if x.startswith(('FIXED', 'LEADER'))]
        except Exception as e:                              # noqa: BLE001
            doctor = 'ERR %s' % str(e)[:80]
    stuck = ''
    if not dry:
        try:                                                # a hunt controller whose log has not moved for 150 minutes (10-31: cfg_XRP polled undispatched shards for 5 hours)
            r = subprocess.run(['ssh', '-o', 'ConnectTimeout=20', 'vultr', 'python3 ~/engine_loop/hunt_stuck.py 150'], capture_output=True, text=True, encoding='utf-8',
                               errors='replace', timeout=60, **NOWIN)
            lines = [x for x in (r.stdout or '').splitlines() if x.startswith('STUCK')]
            known = set(st.get('stuck_seen') or [])
            for ln in lines:
                if ln.split()[1] not in known:
                    known.add(ln.split()[1])
                    acts.append('raised work row %s for a stuck hunt' % add_row('A hunt controller is stuck: %s. Read its run.log; if a send has undispatched shards, kill the controller BY PID after ps and restart the round (state rounds as 11 placeholders).' % ln, 1))
            st['stuck_seen'] = sorted(known)[-50:]
            stuck = ' | '.join(lines)[:120]
        except Exception as e:                              # noqa: BLE001
            stuck = 'ERR %s' % str(e)[:60]
    new = []
    if os.path.exists(HUNT_WATCH):
        try:
            r = subprocess.run([sys.executable, '-X', 'utf8', HUNT_WATCH], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=200, **NOWIN)
            new = new_hunt_rows((r.stdout or '').splitlines(), set(st.get('seen_hunts') or []))
        except Exception:                                   # noqa: BLE001
            new = []
    for key, text in new:
        if not dry:
            nid = add_row('A hunt finished: %s. Read it with the looks-corrected bar (coin_hunt.holds) and send the bot only a result that holds.' % text, 1)
            st.setdefault('seen_hunts', []).append(key)
            acts.append('raised work row %s for a finished hunt' % nid)
    if dead and any(len(v) for v in dead.values()) and not go:
        n_dead = sum(len(v) for v in dead.values())
        if n_dead >= 3 and not dry and st.get('dead_row_at', 0) < time.time() - 6 * 3600:
            st['dead_row_at'] = time.time()
            acts.append('raised work row %s for %d dead seats' % (add_row('%d dead seats in the kept windows %s: replace their provider in tools/roster_top5.py (never-called seats), publish the kit, restart.' % (n_dead, {r: v for r, v in dead.items() if v}), 1), n_dead))
    if not dry:
        # LEADER-ROWS (11-12, atlas): a row whose CAUSE is gone closes itself every cycle (closed_why names the evidence);
        # the cockpit screen then holds only live causes. An error here never kills the cycle (ENGINE-CYCLE-LOG style).
        try:
            _cl = close_leader_rows()
            if _cl:
                acts.append('closed %d leader rows whose cause is gone (%s)' % (len(_cl), ' '.join(_cl[:6])))
        except Exception as _e:                                                # noqa: BLE001
            _t, _tail = failing_tool(_e) if isinstance(_e, subprocess.TimeoutExpired) else ('close_leader_rows', str(_e))
            acts.append('leader-row close ERR (%s): %s' % (_t, str(_tail)[-120:]))
    mark('doctor+rest')
    # 11-03 proving phase: the meter samples every cycle and reports hourly (tools/proving_day.py; LEADER_GOAL 'NOW')
    if not dry:
        sh(['proving_day.py', 'sample'], 200)
        if st.get('proving_report_at', 0) < time.time() - 3600:
            st['proving_report_at'] = time.time()
            acts.append('proving day: %s' % sh(['proving_day.py', 'report'], 300))
            acts.append('empty turns: %s' % sh(['turn_check.py', '--minutes', '60'], 300))   # ENGINE-FIX-2's check, hourly
        mark('proving')
        # DOCTOR-2: the sweeps run by themselves, hourly, from ~/B4L_rules/write_paths.json (tools/sweep.py)
        acts += sweep_jobs(st, time.time())
        mark('sweep')
        # ENGINE-FIX-3: each kept runner's open cards and verdicts on its hub board row + a laptop copy (room_board
        # writes a row only on a change, at most every 30 min)
        # 11-06 (engine_helper's audit: room_board took 190-313 s of every cycle): a background job, its lines read next cycle
        for rb in (bg_job(st, 'rb_pid', 'room_board', [], RB_OUT) if not dry else []):
            if 'written' in rb or rb.startswith('ERR') or 'Traceback' in rb:
                acts.append('room board: %s' % rb[:160])
        mark('room_board')
        # ENGINE-LEARN (engine 11-05): once a UTC day, just after 00:05Z, the learned key pace re-learns itself: the verb
        # runs fleet_budget --learn --write, commits compute/fleet_kit/room_lane/key_day_learned.json alone when it changed,
        # pushes and publishes the kit. No cap is added here - only a key that hit its day cap is paced, to the most it gave.
        if not dry:
            day = time.strftime('%Y-%m-%d', time.gmtime())
            # 11-06 (engine_helper's audit): a failing keys.learn ran inline with a 900 s limit in EVERY cycle; now a
            # background job (bg_job runs one at a time) whose finished output is read on the next cycle
            if time.strftime('%H:%M', time.gmtime()) >= '00:05' and st.get('key_learn_day') != day:
                # the TOOL's own OK/FAIL line: `fleet_ctl run keys.learn` ends with its JSON row ('}'), so the old test
                # read every finished job as a failure and never marked the day (11-06 03:48Z: 'keys.learn FAILED ... : }').
                # key_learn.py prints 'changed ...' first on a change day, so the OK test is a containment one.
                said = ' '.join(bg_job(st, 'kl_pid', 'key_learn', [], KL_OUT)).strip()
                if 'OK keys.learn' in said:
                    st['key_learn_day'] = day
                    acts.append('keys.learn: %s' % said[:200])
                elif said:
                    acts.append('keys.learn FAILED (a new try runs in the background): %s' % said[:200])
        mark('keys_learn')
    status ={'at': now_iso(), 'stages_s': clock[1], 'seats': seats, 'working': working, 'dead': {r: len(v) for r, v in dead.items()}, 'open_cards': opens, 'actions': acts, 'judge': judged, 'gate': gate, 'stuck': stuck, 'autopilot': auto_msg, 'doctor': doctor}
    json.dump(status, open(STATE, 'w', encoding='utf-8'), indent=1)
    st['seen_hunts'] = (st.get('seen_hunts') or [])[-200:]
    if not dry:
        json.dump(st, open(STATE.replace('state.json', 'memory.json'), 'w', encoding='utf-8'))
    log('working %s of %s | dead %s | open %s | actions: %s | judge: %s | gate: %s | stuck: %s' % (working, seats, status['dead'], {r: opens.get(r) for r in KEPT}, '; '.join(acts) or 'none', judged[:80], gate[:100], stuck or 'none') + ' | seconds %s' % {k: v for k, v in clock[1].items() if v >= 30})
    if acts and not dry:
        ledger('fleet_orchestrator cycle: ' + '; '.join(acts))
    return status


RESEAT_STATE = os.path.join(os.path.expanduser('~'), 'B4L_work', 'reseat_on_reset.json')
HOLDS_FILE = os.path.join(os.path.expanduser('~'), 'B4L_work', 'roster_top5_holds.json')


def holds_ended(holds, last_plan_at, now):
    """[(key, model, until)] of the holds that ENDED after the last plan (last_plan_at < until <= now): a key's day is
    back, and its seats must follow the event, not the 6-hourly census tick (engine 11-11 23:50Z: the OC free day resets
    at 00Z, and the tick could be hours after that). A hold still running, or one that ended before the last plan, is no
    trigger, so one reset gives one plan and a quiet cycle gives none."""
    out = []
    for mk, until in (holds or {}).items():
        try:
            key, model = str(mk).split('|', 1)
            until = int(until)
        except (TypeError, ValueError):
            continue
        if last_plan_at < until <= now:
            out.append((key, model, until))
    return out


def reseat_due(now=None, holds_file=None, state_file=None):
    """(the holds that ended since the last plan, the last plan time) from the plan's own persisted holds."""
    now = now or time.time()
    try:
        state = json.loads(open(state_file or RESEAT_STATE, encoding='utf-8').read())
    except (OSError, ValueError):
        state = {}
    try:
        last = float((state or {}).get('last_plan_at') or 0)
    except (TypeError, ValueError):
        last = 0.0
    if not last:
        last = now - 6 * 3600                 # the first run: the census window is the honest baseline
    try:
        holds = json.loads(open(holds_file or HOLDS_FILE, encoding='utf-8').read())
    except (OSError, ValueError):
        holds = {}
    return holds_ended(holds, last, now), last


def reseat_mark(now=None, state_file=None):
    """the plan this event caused is done: the next trigger needs a hold that ends after it."""
    path = state_file or RESEAT_STATE
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8', newline=chr(10)).write(json.dumps({'last_plan_at': now or time.time()}))
    except OSError:
        pass


def selftest():
    global LEDGER
    import tempfile as _tf
    _lk, LEDGER = LEDGER, os.path.join(_tf.mkdtemp(), 'ids.jsonl')    # LEDGER-IDS: the next id follows the highest, not the count
    open(LEDGER, 'w', encoding='utf-8').write(''.join(json.dumps({'id': i}) + chr(10) for i in ('OR7', 'DR9', 'O001')))
    ledger('plant')
    assert json.loads(open(LEDGER, encoding='utf-8').read().splitlines()[-1])['id'] == 'OR8'     # the count says OR4
    LEDGER = _lk
    _f = os.path.join(_tf.mkdtemp(), 'x.py')
    open(_f, 'w').write('a')
    _a = code_stamp([_f])
    os.utime(_f, (1, 1))
    assert code_stamp([_f]) != _a and code_stamp([_f + 'gone']) == [(_f + 'gone', None)]
    t = {'agents': [{'agent': 'a', 'last_call': None, 'starts': 2, 'state': 'stopped'}, {'agent': 'b', 'last_call': 'x', 'starts': 1, 'state': 'working'},
                    {'agent': 'c', 'last_call': 'x', 'starts': 5, 'state': 'stopped'}, {'agent': 'd', 'last_call': None, 'starts': 1, 'state': 'waiting'}]}
    import datetime as _dt
    old_until = (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(minutes=WINDOW_MIN - 60)).strftime('%Y-%m-%dT%H:%M:%SZ')
    new_until = (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(minutes=WINDOW_MIN - 5)).strftime('%Y-%m-%dT%H:%M:%SZ')
    t.update(state='running', until=old_until)
    # CADENCE (11-11, engine): a kept runner at 0 open while another holds a card is a rebalance, whatever the totals say
    K3c = ('0', '1', '2')
    assert needs_rebalance({'0': 0, '1': 13, '2': 14}, K3c) and needs_rebalance({'0': 5, '1': 20, '2': 9}, K3c) \
        and not needs_rebalance({'0': 5, '1': 9, '2': 9}, K3c) and not needs_rebalance({})
    s1, seen = {'fast_at': 0}, []
    fast_supply(s1, 1000, harvest=lambda st_, acts: acts.append('h'), feed=lambda *a, **k: seen.append('feed'))
    assert s1['fast_at'] == 1000 and seen == ['feed']
    fast_supply(s1, 1000 + FAST_EVERY - 1, harvest=lambda *a, **k: seen.append('h2'), feed=lambda *a, **k: seen.append('f2'))
    assert seen == ['feed']
    fast_supply(s1, 1000 + FAST_EVERY, harvest=lambda *a, **k: seen.append('h3'), feed=lambda *a, **k: seen.append('f3'))
    assert s1['fast_at'] == 1000 + FAST_EVERY and seen == ['feed', 'h3', 'f3']
    # KILL-TREE (11-11, engine): a step that spawns a sleeping grandchild ends AT its deadline, not when the pipe closes
    slow = os.path.join(_tf.mkdtemp(), 'slow.py')
    open(slow, 'w', encoding='utf-8').write(
        'import subprocess, sys, time\n'
        'subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])\n'
        'print("grandchild started")\n'
        'time.sleep(60)\n')
    _t0 = time.time()
    got = run_tree([sys.executable, '-X', 'utf8', slow], 3)
    took = time.time() - _t0
    assert took < 20 and got.startswith('TIMEOUT 3s'), (round(took, 1), got)
    # SUPPLY-THREAD plant: the loop runs its step on every nap until stop, and a failing step is a line, not the end
    ticks, said, n = [], [], [0]

    def _step(st_, now_):
        ticks.append(now_)
        if len(ticks) == 2:
            raise RuntimeError('boom')
        return ['x']
    supply_loop({}, lambda: len(ticks) >= 3, step=_step, sleep=lambda s: n.__setitem__(0, n[0] + 1), say=said.append)
    assert len(ticks) == 3 and said == ['supply: x', 'supply failed: boom', 'supply: x'] and n[0] == 3
    held = []
    HARVEST_LOCK.acquire()
    try:
        assert harvest_step({}, held) == [] and held == []        # the cycle's harvest is running: the thread skips its turn
    finally:
        HARVEST_LOCK.release()
    assert dead_seats(t) == ['a', 'c'] and dead_seats(None) == []
    assert dead_seats(dict(t, state='done')) == [] and dead_seats(dict(t, until=new_until)) == []   # 11-03: ended or fresh windows
    assert dead_seats({'state': 'running', 'agents': [{'agent': 'b', 'model': 'opencode-go/deepseek-v4.1-flash', 'starts': 5, 'last_call': None}]}) == []
    global LAND_OUT
    keep_out, LAND_OUT = LAND_OUT, os.path.join(__import__('tempfile').mkdtemp(), 'land.out')

    class FakeP:
        pid = 999999991

    def fake(args, stdout=None, **kw):
        stdout.write('landed 2 rows (2 files)\n')
        return FakeP()
    s0 = {}
    assert land_job(s0, fake) == [] and s0['land_pid'] == 999999991            # first: starts a job, nothing to read yet
    open(LAND_OUT, 'a').close()
    assert land_job(s0, fake)[:1] == ['landed 2 rows (2 files)']               # its pid is gone: its output is read, the next starts
    LAND_OUT = keep_out
    global INVENT_OUT
    keep_inv, INVENT_OUT = INVENT_OUT, os.path.join(__import__('tempfile').mkdtemp(), 'inv.out')
    s1 = {}
    assert invent_job(s1, 10000.0, fake) == [] and s1['invent_at'] == 10000.0                # starts
    assert invent_job(s1, 10600.0, fake)[:1] == ['landed 2 rows (2 files)'] and s1['invent_pid'] is None  # within the hour: read once
    assert invent_job(s1, 10700.0, fake) == []                                               # nothing new, no start
    assert invent_job(s1, 13700.0, fake) == [] and s1['invent_pid'] == 999999991             # an hour on: the next starts
    INVENT_OUT = keep_inv
    sd, s2 = __import__('tempfile').mkdtemp(), {}
    assert sweep_jobs(s2, 20000.0, fake, sd) == [] and s2['sweep_pid'] == s2['sweepbox_pid'] == 999999991   # both start, nothing waits
    assert sweep_jobs(s2, 20600.0, fake, sd) == ['sweep laptop: landed 2 rows (2 files)', 'sweep box: landed 2 rows (2 files)']  # read once
    assert s2['sweep_pid'] is None and sweep_jobs(s2, 20700.0, fake, sd) == []                        # within the hour: no new start
    assert sweep_jobs(s2, 23700.0, fake, sd) == [] and s2['sweep_pid'] == 999999991                  # an hour on: the next starts
    tbl = {'0': {'state': 'running', 'run': 1}, '10': {'state': 'running', 'run': 99}, '4': {'state': 'done', 'run': 5}, '8': None}
    assert strays(tbl, ('0', '4', '8')) == [('10', '99')]   # runner 10 is not kept in this plant
    assert set(KEPT) <= set(RUNNERS)                          # 11-05: every kept runner's table is read (KeyError '10')
    assert idle_kept({'0': {'state': 'done'}, '1': {'state': 'running'}, '2': None}, {'2'}, ('0', '1', '2')) == ['0'] and idle_kept(tbl, set(), ('0', '4', '8')) == ['4', '8']
    import fleet_queue as _F                                # 11-04: a run killed before its last table (exit 143) reads ended
    killed = _F.ended_table({'state': 'running', 'run': 41740598165}, ask=lambda run: 'failure')
    assert killed['state'] == 'ended' and idle_kept({'0': killed}, set(), ('0',)) == ['0'], killed
    st = '  r0  24  15  996 (418) running\n  r1  12  3  729 (396) running\n  r2  10  8  156 (79) running\n  r6  29  20  977 (595) done\n'
    o = open_counts(st)
    assert o == {'0': 15, '1': 3, '2': 8, '6': 20} and needs_rebalance(o) and not needs_rebalance({'0': 10, '1': 9, '2': 8}, ('0', '1', '2'))
    sk = {}
    op = {'0': 34, '1': 10, '2': 58}
    assert stalled_kept(op, {'0': 9, '1': 0, '2': 0}, sk) == [] and stalled_kept(op, {'0': 9, '1': 0, '2': 1}, sk) == ['1']   # 2 cycles at 0
    assert stalled_kept(op, {'0': 2, '1': 0, '2': 0}, sk) == []                                     # nobody working well: nothing to move to
    lane = {'state': 'running', 'until': '2000-01-01T00:00:00Z', 'agents': [
        {'agent': 's1', 'model': 'm', 'key': 'K', 'starts': 3, 'last_call': 'x'},
        {'agent': 's2', 'model': 'm', 'key': 'K', 'starts': 3, 'last_call': None},
        {'agent': 's3', 'model': 'n', 'key': 'K', 'starts': 3, 'last_call': None}]}
    assert dead_seats(lane) == ['s3'], dead_seats(lane)      # s2 waits on the key s1 calls with; s3's model never called
    t0 = calendar.timegm((2026, 11, 5, 4, 30, 0, 0, 0, 0))
    assert gh_loop_owns('2026-11-05T04:30:44Z', t0 + 600) and not gh_loop_owns('2026-11-05T04:00:00Z', t0 + 600)
    assert not gh_loop_owns(None, t0) and not gh_loop_owns('junk', t0) and not gh_loop_owns('2026-11-05T05:00:00Z', t0)
    assert should_restart({'0': ['a'] * 3, '1': ['b'] * 3, '2': []}, None, 1000)[0] and not should_restart({'0': ['a'] * 3, '1': ['b'] * 3}, 900, 1000)[0]
    assert not should_restart({'0': ['a'] * 2}, None, 1000)[0] and should_restart({'0': ['a'] * 6}, 0, RESTART_GAP_S + 1)[0]
    rows = new_hunt_rows(['READY  X  HOLDOUT 25', 'IDLE y', 'STALL z'], {'zz'})
    assert len(rows) == 1 and new_hunt_rows(['READY  X  HOLDOUT 25'], {rows[0][0]}) == []
    p = os.path.join(os.environ.get('TEMP', '/tmp'), 'orch_selftest.json')
    json.dump({'rows': [{'id': 'X1', 'status': 'pending'}, {'id': 'A004', 'status': 'pending'}]}, open(p, 'w'))
    assert add_row('t', 1, p) == 'A005'
    os.remove(p)
    # LEADER-ROWS (11-12, atlas): every raise carries a close rule, and every cycle closes a row whose cause is gone.
    # PLANT (the engine's own): a hunt row whose candidate has stage 'shipped' CLOSES, one with no stage STAYS. Plus the
    # dead-seats rule (a roster holding none of the names), the hold rule (every PJ landed/dropped closes, one live PJ
    # keeps the whole line), the stuck rule (the box acted = closed), and no-rule kinds are never touched.
    _d = tempfile.mkdtemp()
    _xp, _ap, _lp, _rp = [os.path.join(_d, x) for x in ('ex.json', 'as.json', 'ld.json', 'rf.json')]
    json.dump({'XRP1mT|auto: ap_XRP1mT_N_11070001': {'stage': 'shipped'},
               'XRP1mT|auto: ap_XRP1mT_N_11070002': {'stage': 'failed'}}, open(_ap, 'w'))
    json.dump({'PJ11452': {'at': '2026-11-10T10:00:00Z', 'files': ['tools/test_kill_a.py']}}, open(_lp, 'w'))
    open(_rp, 'w', encoding='utf-8').write('{"agents": {"live_seat_z9": {}}}')
    _rows = [
        {'id': 'A101', 'status': 'pending', 'what': 'A hunt finished: READY  XRP1mT_C  ap_XRP1mT_N_11070001 arm_holdout: better 25'},
        {'id': 'A102', 'status': 'pending', 'what': 'A hunt finished: READY  XRP1mT_C  ap_XRP1mT_N_11999999 arm_holdout: better 9'},
        {'id': 'A103', 'status': 'pending', 'what': "3 dead seats in the kept windows {'0': ['engine_glyphclu010'], "
                                                    "'5': ['engine_croutona52', 'engine_croutona55']}: replace their provider"},
        {'id': 'A104', 'status': 'pending', 'what': 'Held project room tests (project_land land): HOLD PJ11452: tools/test_kill_a.py rc 2'},
        {'id': 'A105', 'status': 'pending', 'what': 'A hunt controller is stuck: STUCK 50302 ap_XRP1mT_N_11070002 XRP1mT_C 157. Read its run.log'},
        {'id': 'A106', 'status': 'pending', 'what': 'A gate study found rules under its bar: {...}. Run them again'},
        {'id': 'A107', 'status': 'pending', 'what': 'Held project room tests (project_land land): HOLD PJ11452: tools/test_kill_a.py rc 2'
                                                    ' | HOLD PJ99999: tools/test_research_feed.py rc 1'},
    ]
    json.dump({'rows': _rows}, open(_xp, 'w'))
    _got = sorted(close_leader_rows(_xp, _ap, _lp, _rp, now=1000.0))
    assert _got == ['A101', 'A103', 'A104', 'A105'], _got           # plant: shipped closes / no-stage stays / live PJ keeps
    _back = {r['id']: r for r in json.load(open(_xp, encoding='utf-8'))['rows']}
    assert _back['A101']['status'] == 'closed' and 'stage shipped' in _back['A101']['closed_why']
    assert _back['A102']['status'] == 'pending' and _back['A106']['status'] == 'pending' and _back['A107']['status'] == 'pending'
    assert 'roster ' in _back['A103']['closed_why'] and 'landed' in _back['A104']['closed_why']
    assert _back['A101']['closed_at'] == '1970-01-01T00:16:40Z'
    _nid = add_row('A hunt finished: READY  XRP1mT_C  ap_XRP1mT_N_11070001 x', 1, _xp)
    assert (_back['A101'].get('close') or close_rule(_back['A101']['what'])) == {'kind': 'autoship', 'cand': 'ap_XRP1mT_N_11070001'}
    assert [r for r in json.load(open(_xp, encoding='utf-8'))['rows'] if r['id'] == _nid][0].get('close') \
        == {'kind': 'autoship', 'cand': 'ap_XRP1mT_N_11070001'}   # the raise itself stores the rule
    # missing evidence file = that kind NEVER closes blind; the rest still close
    _xp2 = os.path.join(_d, 'ex2.json')
    json.dump({'rows': [{'id': 'A201', 'status': 'pending', 'what': 'A hunt finished: READY ap_XRP1mT_N_11070001 x'},
                        {'id': 'A202', 'status': 'pending', 'what': "2 dead seats in the kept windows {'0': ['engine_a', 'engine_b']}: replace"}]},
              open(_xp2, 'w'))
    assert close_leader_rows(_xp2, os.path.join(_d, 'missing.json'), _lp, _rp) == ['A202']
    json.dump({'rows': [{'id': 'A203', 'status': 'pending', 'what': 'A hunt finished: READY ap_XRP1mT_N_11070001 x'}]}, open(_xp2, 'w'))
    assert close_leader_rows(_xp2, _ap, _lp, os.path.join(_d, 'missing.json')) == ['A203']
    shutil.rmtree(_d, ignore_errors=True)
    # ENGINE-CYCLE-LOG (engine 11-06): a step that raises is one line naming its tool and keeping the error's tail, and a
    # timed-out open-counts read is a skipped step - never a dead cycle (the 02:46Z fleet_queue status timeout).
    def _boom():
        raise subprocess.TimeoutExpired(['python', os.path.join('tools', 'fleet_queue.py'), 'status'], 240)
    try:
        _boom()
    except subprocess.TimeoutExpired as _e:
        _tool, _tail = failing_tool(_e)
    assert _tool == 'fleet_queue.py' and '240 seconds' in _tail, (_tool, _tail)
    assert open_counts_read(_boom) == ({}, 'open counts ERR (fleet_queue.py): %s' % _tail[-160:])
    # RESEAT-ON-RESET (11-11): a hold ending after the last plan triggers; a hold still running, or one that ended
    # before the last plan, does not - one plan per reset, never a plan every cycle
    _n = 1_000_000.0
    _h = {'ORCA_KEY_A1|tencent/hy3-free': _n - 60, 'ORCA_KEY_A2|tencent/hy3-free': _n + 600,
          'OC_KEY_A1|opencode-go/beam-free': _n - 8000}
    assert holds_ended(_h, _n - 3600, _n) == [('ORCA_KEY_A1', 'tencent/hy3-free', int(_n - 60))], holds_ended(_h, _n - 3600, _n)
    assert holds_ended(_h, _n + 1, _n) == [] and holds_ended({}, 0, _n) == []      # the hold ended before the last plan
    # VERIFY-DAILY (free fleet goal 11-12, W2/W3): the once-a-day gate runs verify_daily.py and marks the state; a mark
    # 19 h old does not run again, 21 h does. The sh stub proves the routing (the argv) without running the tool.
    _real_sh = globals()['sh']
    _calls = []
    globals()['sh'] = lambda args, timeout=400: (_calls.append(args) or 'VERIFY 2026-11-12: 0 series, 0 over tolerance')
    _vs = {}
    assert verify_daily_step(_vs, 1000) and _calls and _calls[0][0] == 'verify_daily.py' and _vs['verify_at'] == 1000
    assert verify_daily_step(_vs, 1000 + 19 * 3600) == '' and len(_calls) == 1
    assert verify_daily_step(_vs, 1000 + 21 * 3600) and len(_calls) == 2 and _vs['verify_at'] == 1000 + 21 * 3600
    globals()['sh'] = _real_sh
    # STEALTH-SEAT (11-12): the census runs every 2 h, not 6; a missing/old router counts as due.
    assert census_due(0, 1000) and not census_due(1000 - 3600, 1000) and census_due(1000 - 3 * 3600, 1000)
    print('FLEET_ORCHESTRATOR SELFTEST: 12 of 12')
    return 0


def verify_daily_step(st, now=None):
    """the free fleet's daily W2/W3 check (goal 11-12, engine 70881): at most once per VD.EVERY_S, the indicator parity on
    the live 3m caches and the feed fit, written as advisory cards to ~/B4L/agents/engine/verify_daily.md. Never gates a
    landing and never touches the live bot; the 20 h gate keeps a slow cycle from skipping the day."""
    now = time.time() if now is None else now
    if not VD.due(st.get('verify_at'), now):
        return ''
    vout = sh(['verify_daily.py', '--out', os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine',
                                                        'verify_daily.md')], 1200)
    st['verify_at'] = now
    return (str(vout).strip().splitlines() or ['?'])[-1][:160]


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--close-rows']:
        ids = close_leader_rows()
        print('LEADER-ROWS: closed %d: %s' % (len(ids), ' '.join(ids)))
        return 0
    num = lambda k, d: int(argv[argv.index(k) + 1]) if k in argv else d
    opt = {'every': num('--every', 600), 'min': num('--min', 60), 'batch': num('--batch', 12), 'dry': '--dry' in argv}
    st = load_state()
    mem = STATE.replace('state.json', 'memory.json')
    if os.path.exists(mem):
        try:
            st = json.load(open(mem, encoding='utf-8'))
        except (OSError, ValueError):
            pass
    log('orchestrator start every %ds min %d batch %d dry %s' % (opt['every'], opt['min'], opt['batch'], opt['dry']))
    if opt['dry'] or '--once' in argv:
        s = cycle(opt, st)
        print(json.dumps(s, indent=1))
        return 0
    born = code_stamp()
    threading.Thread(target=supply_loop, args=(st, lambda: os.path.exists(STOP)), daemon=True, name='supply').start()
    while not os.path.exists(STOP):
        import fleet_kept
        if code_stamp() != born:
            # 11-05: a loop keeps the code it started with; the hunt_watch path fix (47317d22) never reached the running
            # loop. A changed source of this file or a tool it runs restarts it on the new code.
            log('my code changed since the start: restarting on the new code')
            os.execv(sys.executable, [sys.executable, '-X', 'utf8', os.path.abspath(__file__)] + list(argv))
        if fleet_kept.kept() != KEPT:
            # 11-03 18:1xZ: the roster's kept list went 10 -> 3 runners and this loop (started 07:2xZ) still held the 10 it
            # imported: it would have opened the drained runners again. A changed list restarts the loop on the new one.
            log('kept runners changed (%s -> %s): restarting on the new list' % (','.join(KEPT), ','.join(fleet_kept.kept())))
            os.execv(sys.executable, [sys.executable, '-X', 'utf8', os.path.abspath(__file__)] + list(argv))
        t0 = time.time()
        try:
            cycle(opt, st)
        except Exception as e:                              # noqa: BLE001 (the orchestrator must outlive any one failed cycle)
            tool, tail = failing_tool(e)
            log('cycle failed (%s): %s' % (tool, tail))
        # VERIFY-DAILY (free fleet goal 11-12, W2/W3; engine 70881): the daily parity + feed cards, at most once per 20 h
        try:
            said = verify_daily_step(st)
            if said:
                log('verify daily: %s' % said)
        except Exception as e:                              # noqa: BLE001 (a check must never stop the loop)
            log('verify daily failed: %s' % str(e)[:120])
        # ENGINE-CYCLE (engine 11-05): sleep what is LEFT of the slot. A cycle takes ~1 h against --every 600, so a flat
        # 600 s after it made the period the cycle plus 10 idle minutes; a finished slot goes straight to the next cycle.
        left = max(0.0, opt['every'] - (time.time() - t0))
        while left > 0 and not os.path.exists(STOP):
            nap = min(10.0, left)
            time.sleep(nap)
            left -= nap                                     # the supply step runs on its own thread (SUPPLY-THREAD)
    log('orchestrator stop file seen')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
