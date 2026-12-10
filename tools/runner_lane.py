#!/usr/bin/env python3
"""runner_lane.py - the study/runner lane's numbers, and the one switch that turns dispatch off (RL6, row
t_261207165955bfd382; plan engine/current/plan/runner-lane.md).

The queue is tools/study_queue.py's: branch `queue` holds QUEUE.jsonl + STUDY_ON, and each worker slot pushes
`res/<slot>` with a HEARTBEAT.json. Measured 12-07 17:2xZ on this laptop: 20 live slot branches of run 47832401363,
each `{"slot": ..., "at": 1796657581, "until": ..., "ending": false, "doing": "", "done": 7, "failed": 3}`.

WHAT THIS FILE OWNS
  - the numbers vitals' `runner_lane` meter shows: shard exits ok/failed over 24 h, the runner-minutes a burst buys (the
    number GitHub bills, in study_queue.gated's own window and ledger), turnaround from the queue's own 'queued' stamp
    to a shard's exit, live slots and the idle ones, and shards the queue owes;
  - the dispatch switch: `dispatch_allowed()` refuses a new burst once the 24 h runner-minute budget is spent, a timeout
    streak is in the ledger, or a drain is latched, and `trip()`/`clear_off()` are the latch's pen.
    study_queue.dispatch_workers() asks it before any `gh` call, so it is ONE choke point for the tick, enqueue and
    fleet_offload alike; study_queue.gated() writes the ledger row (runner_min) this meter spends.

WHAT IT CANNOT READ, AND WHY IT SAYS SO INSTEAD OF 0
  The queue stamps no shard START time and no CPU-seconds: a shard's queue wait (queued -> started) and the tick's or
  the test step's laptop CPU-minutes have no writer yet, so they read None and are named in the meter's `unmeasured`.
  Both become live without a change here the day the writer records them: a shard's assignment as
  `{"slot": s, "at": epoch}` in QUEUE.jsonl (summarize reads it), and `cpu_s` (+ `kind: tick|test`, `idle_s`) on a
  dispatch row.

  python tools/runner_lane.py status          # the numbers, as JSON
  python tools/runner_lane.py off | on        # latch dispatch off / clear the latch (off 'drain: <why>' reads RED)
"""
import calendar
import json
import math
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HOME = os.path.expanduser('~')
STATE = os.environ.get('B4L_STUDY_QUEUE_STATE') or os.path.join(HOME, 'B4L', 'agents', 'engine', 'state', 'study_queue')
LEDGER = os.path.join(STATE, 'dispatches.jsonl')       # one row per dispatch: what the day's runner-minutes bought
OFF = os.path.join(STATE, 'dispatch_off.json')         # the latch, when a person or a streak turns dispatch off
OUT_ROOT = os.environ.get('B4L_STUDY_QUEUE_OUT') or os.path.join(ROOT, 'studies', 'out', 'fleet')   # study_queue.out_root
RUNNER_MIN_DAY = float(os.environ.get('B4L_STUDY_BUDGET_MIN') or 4000.0)
# The day's bar in runner-minutes, and the ONE number the queue's own gate uses: study_queue.BUDGET_MIN reads the same
# env (default 4000 = one full burst, runners 8 x hours 5.5 = 2640, plus a short one). A runner-minute is what GitHub
# bills: one runner machine for one minute, so slots sharing a machine do not multiply it (study_queue.runner_minutes).
MAX_TIMEOUTS = 2           # a timeout streak that turns dispatch off (plan RL2b's "auto-off after 2 timeouts in a row")
LIVE_S = 600               # study_queue.LIVE_S: a heartbeat older than this is a dead slot
MARGIN_S = 600             # study_queue.MARGIN_S: a slot takes no shard it has no time left for
WINDOW_S = 86400           # the meter's window: "runs ok/failed 24 h", and study_queue.gated's own budget window
WINDOW_H = 24.0
_FRAC = re.compile(r'\.\d+(?=Z?$)')


def _epoch(v):
    """epoch seconds from what the writers use: a number, or 'YYYY-MM-DDTHH:MM:SSZ' (a fractional second keeps its
    clock second). None when it is neither - never 0, which would read as 1970 and land in no window."""
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    t = str(v).strip()
    if not t:
        return None
    t = _FRAC.sub('', t.rstrip('Z'))
    for fmt in ('%Y-%m-%dT%H:%M:%S', '%Y-%m-%dT%H:%M', '%Y-%m-%d'):
        try:
            return float(calendar.timegm(time.strptime(t, fmt)))
        except ValueError:
            continue
    return None


def _iso(ts):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(ts))


def day_start(now):
    """the UTC day a latch belongs to (the latch's default end is the next 00:00Z; the budget itself rolls on the last
    24 h, the window study_queue.gated counts in)"""
    return int(now - (now % 86400))


def pct(vals, q):
    """nearest-rank percentile: with 20 values p50 is the 10th and p95 the 19th, so a small sample keeps a real reading
    instead of an interpolated number nobody measured; None on no values"""
    v = sorted(x for x in vals if x is not None)
    if not v:
        return None
    k = max(1, math.ceil(q * len(v) - 1e-9))
    return v[min(k, len(v)) - 1]


def rows(path=None):
    """the JSONL rows of `path` (LEDGER by default), in file order; a line that is not an object is skipped. OSError
    when the file itself cannot be read (a meter counts that as unreadable)."""
    out = []
    with open(path or LEDGER, encoding='utf-8') as f:
        for ln in f:
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            if isinstance(d, dict):
                out.append(d)
    return out


def _at(r):
    return _epoch(r.get('at_s') if r.get('at_s') is not None else r.get('at'))


def _int(v):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return 0


def in_window(rs, now):
    """the rows of the last WINDOW_S: the window study_queue.gated spends its budget over, so the meter's day and the
    gate's refusal are the same number. PHONE-REVIEW (engine 12-07 20:04Z, row t_261207165955bfd382): the window has an
    UPPER bound too - a row stamped ahead of `now` (a clock skew, or a writer that dated its record forward) is not in the
    last 24 h: it counted here and inflated the runner-minutes, the timeout streak and the budget until `now` caught it."""
    lo = now - WINDOW_S
    return [r for r in rs if (a := _at(r)) is not None and lo < a <= now]


def _bought(r):
    """the runner-minutes one row bought: `runner_min` (study_queue.gated's key, the number GitHub bills) when the row
    carries it, else the older `slot_min`, else runners x hours x 60 from the size the row names"""
    for k in ('runner_min', 'slot_min'):
        if r.get(k) is not None:
            return float(r[k])
    if r.get('runners') is not None and r.get('hours') is not None:
        return float(r['runners']) * float(r['hours']) * 60.0
    return 0.0


def minutes_used(rs, now):
    """the runner-minutes the rows of the last 24 h bought (the window the gate refuses on)"""
    return round(sum(_bought(r) for r in in_window(rs, now)), 1)


def timeout_streak(rs, now):
    """how many of the window's newest dispatch rows in a row ended in a timeout (a row with no state ends the streak)"""
    streak = 0
    for r in sorted(in_window(rs, now), key=lambda r: _at(r) or 0, reverse=True):
        if str(r.get('state') or '') != 'timeout':
            break
        streak += 1
    return streak


def read_off(path=None):
    """the latch object (OFF by default), or None (no latch, a file it cannot read, or a root that is no object)"""
    try:
        with open(path or OFF, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return None
    return d if isinstance(d, dict) else None


def _ensure_dir(path):
    """the file's folder, created when the path names one (a bare 'x.jsonl' has none)"""
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)


def trip(why, now=None, until=None, off_path=None):
    """latch dispatch off until `until` (default: the next 00:00Z) with the one-line why"""
    now = time.time() if now is None else now
    off_path = off_path or OFF
    rec = {'at_s': int(now), 'at': _iso(now), 'why': str(why), 'until_s': int(until) if until else day_start(now) + 86400}
    _ensure_dir(off_path)
    with open(off_path, 'w', encoding='utf-8') as f:
        json.dump(rec, f, indent=1)
    return rec


def clear_off(off_path=None):
    """the latch's pen, the other way: dispatch is allowed again"""
    try:
        os.remove(off_path or OFF)
        return True
    except OSError:
        return False


def dispatch_allowed(rs=None, now=None, budget_min=RUNNER_MIN_DAY, off=None, path=None):
    """(may the tick start workers now?, one line saying why). Three refusals, each its own reason so the meter can read
    a drain (RED) apart from the day's budget spent (AMBER, by design, dispatch resumes at 00:00Z).

    `off` is the latch OBJECT, not a path: off=None means "no latch", so every caller that should honor a latched drain
    hands in read_off() (summarize does; study_queue.dispatch_workers must too - CODEX-VERIFY 12-08 found it passing
    nothing, so a latched drain never stopped a worker)."""
    now = time.time() if now is None else now
    if off and float(off.get('until_s') or 0) > now:
        return False, 'OFF until %sZ: %s' % (_iso(float(off['until_s']))[11:16], str(off.get('why') or 'no reason written'))
    rs = rows(path) if rs is None else rs
    used = minutes_used(rs, now)
    if used >= budget_min:
        return False, 'the day is spent: %d of %d runner-minutes in the last 24 h (dispatch resumes as they age out)' % (
            used, budget_min)
    streak = timeout_streak(rs, now)
    if streak >= MAX_TIMEOUTS:
        return False, '%d timeouts in a row: dispatch off until a run comes back ok' % streak
    return True, '%d of %d runner-minutes in the last 24 h' % (used, budget_min)


def cpu_min(rs, now, kinds):
    """the CPU-minutes the rows of these kinds recorded in the window (None: no row carries cpu_s, so nothing was
    measured - never 0). A row writes `cpu_s` and `kind: tick|test`; the tick and the lander's test step are the farmers."""
    vals = [float(r['cpu_s']) for r in in_window(rs, now) if r.get('kind') in kinds and r.get('cpu_s') is not None]
    return round(sum(vals) / 60.0, 1) if vals else None


def idle_min(rs, now):
    """idle slot-minutes the rows recorded in the window (`idle_s` on a worker row), None when nothing wrote one"""
    vals = [float(r['idle_s']) for r in in_window(rs, now) if r.get('idle_s') is not None]
    return round(sum(vals) / 60.0, 1) if vals else None


# ---------------------------------------------------------------- the queue's own local clone (no network)
def _git(repo, *a, timeout=30):
    r = subprocess.run(['git', '-C', repo] + list(a), capture_output=True, text=True, encoding='utf-8',
                       errors='replace', timeout=timeout)
    if r.returncode:
        raise RuntimeError('git %s: %s' % (a[0], (r.stderr or '').strip()[:120]))
    return r.stdout


def refs(state=None):
    """the queue clone's remote refs: origin/queue and origin/res/<slot> (git for-each-ref's view)"""
    repo = os.path.join(state or STATE, 'repo')
    if not os.path.isdir(repo):
        raise OSError('no queue clone at %s' % repo)
    return [x for x in _git(repo, 'for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin').split() if x]


def _show_for(repo):
    def show(ref, path):
        r = subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (ref, path)], capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=30)
        return r.stdout if not r.returncode else None
    return show


def _refs_of(fn, state):
    """the clone's ref list: the module's own git call when nothing was injected, a callable with its state, or a list"""
    if fn is None:
        return refs(state)
    return list(fn(state) if callable(fn) else fn)


def queue(state=None, refs=None, show=None):
    """(the queue's runs, STUDY_ON's text) from origin/queue; ([], '') when the clone has no queue branch yet or no
    clone at all (the meter reads that as 'no queue on this laptop')"""
    state = state or STATE
    try:
        refs = _refs_of(refs, state)
    except (OSError, RuntimeError):
        return [], ''
    show = show or _show_for(os.path.join(state, 'repo'))
    if 'origin/queue' not in refs:
        return [], ''
    runs = []
    for ln in (show('origin/queue', 'QUEUE.jsonl') or '').splitlines():
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if isinstance(r, dict) and r.get('rid') and isinstance(r.get('shards'), dict):
            runs.append(r)
    return runs, (show('origin/queue', 'STUDY_ON') or '').strip()


def heartbeats(state=None, refs=None, show=None):
    """every res/<slot> branch's HEARTBEAT.json as a dict (a branch with no readable beat is skipped)"""
    state = state or STATE
    try:
        refs = _refs_of(refs, state)
    except (OSError, RuntimeError):
        return []
    show = show or _show_for(os.path.join(state, 'repo'))
    out = []
    for ref in refs:
        if not ref.startswith('origin/res/'):
            continue
        try:
            hb = json.loads(show(ref, 'HEARTBEAT.json') or '{}')
        except ValueError:
            continue
        if isinstance(hb, dict):
            hb.setdefault('slot', ref.split('origin/res/', 1)[-1])
            out.append(hb)
    return out


def queue_seen_s(state=None, now=None):
    """seconds since the clone last fetched the queue (FETCH_HEAD's mtime), None when it never has"""
    p = os.path.join(state or STATE, 'repo', '.git', 'FETCH_HEAD')
    now = time.time() if now is None else now
    try:
        return max(0.0, now - os.path.getmtime(p))
    except OSError:
        return None


def live_slots(beats, now):
    """{slot: beat} of the slots that may take a shard now: the same rule study_queue.live_slots applies"""
    out = {}
    for b in beats:
        at, until = float(b.get('at') or 0), float(b.get('until') or 0)
        if now - at <= LIVE_S and not b.get('ending') and until - now > MARGIN_S and b.get('slot'):
            out[b['slot']] = b
    return out


def complete(run):
    return set(run.get('shards') or {}) <= set(run.get('acked') or ())


def owed(runs, live):
    """shards nobody is working: unacked, and either unassigned or held by a slot that is not live"""
    return sum(1 for r in runs for lb, s in (r.get('shards') or {}).items()
               if lb not in (r.get('acked') or ()) and not (isinstance(s, str) and s in live))


# ---------------------------------------------------------------- results (what actually ran)
def shard_exits(out_root=None, now=None, window_h=WINDOW_H):
    """[{rid, label, exit, at}] of the shards whose result the tick unpacked in the window, newest last. exit.txt is
    study_queue.unpack's own file: its content is the worker's exit code, its mtime the clock the tick wrote it"""
    out_root = out_root or OUT_ROOT
    now = time.time() if now is None else now
    got = []
    try:
        rids = [e.name for e in os.scandir(out_root) if e.is_dir()]
    except OSError:
        return got
    for rid in rids:
        try:
            labels = [e.name for e in os.scandir(os.path.join(out_root, rid)) if e.is_dir()]
        except OSError:
            continue
        for label in labels:
            p = os.path.join(out_root, rid, label, 'exit.txt')
            try:
                at = os.path.getmtime(p)
                if now - at > window_h * 3600:
                    continue
                with open(p, encoding='utf-8', errors='replace') as f:
                    code = int((f.read().strip() or '-1').split()[0])
            except (OSError, ValueError):
                continue
            got.append({'rid': rid, 'label': label, 'exit': code, 'at': at})
    return sorted(got, key=lambda g: (g['rid'], g['label']))


def _queued(out_root, rid):
    try:
        with open(os.path.join(out_root, rid, 'QUEUE.json'), encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return None
    return _epoch(d.get('queued')) if isinstance(d, dict) else None


def turnaround(out_root, exits):
    """(minutes from a run's own `queued` stamp to each shard's exit, why when there are none): the queue's real latency
    from enqueue to a result back, which is what a shard's queue wait is a part of"""
    vals, queued = [], {}
    for e in exits:
        if e['rid'] not in queued:
            queued[e['rid']] = _queued(out_root, e['rid'])
        q = queued[e['rid']]
        if q is not None and e['at'] > q:
            vals.append(round((e['at'] - q) / 60.0, 1))
    # CODEX-VERIFY 12-08: this said 'no run carries a queued stamp' when there were NO exits at all - the two reasons
    # were swapped, so an empty window read as a missing stamp
    why = '' if vals else ('no shard exit in the window' if not exits else 'no run carries a queued stamp')
    return vals, why


def queue_wait(runs, exits):
    """minutes from a shard's assignment stamp (`{"slot": s, "at": epoch}` in QUEUE.jsonl) to its exit, for the shards
    that carry one. The queue as built stamps no assignment, so this is [] today - the field is read, never invented."""
    at_by = {(e['rid'], e['label']): e['at'] for e in exits}
    vals = []
    for r in runs:
        for lb, s in (r.get('shards') or {}).items():
            if not isinstance(s, dict):
                continue
            a, had = _epoch(s.get('at')), at_by.get((str(r.get('rid')), str(lb)))
            if a is not None and had is not None and had > a:
                vals.append(round((had - a) / 60.0, 1))
    return vals


def summarize(now=None, state=None, out_root=None, refs=None, show=None):
    """every number the meter shows, from the queue clone, the results tree and the dispatch ledger. A number nobody
    writes stays None and is named in `unmeasured`; nothing here turns an unmeasured fact into a healthy 0."""
    now = time.time() if now is None else now
    state = state or STATE
    out_root = out_root or OUT_ROOT
    try:
        rs = rows(os.path.join(state, 'dispatches.jsonl'))
    except FileNotFoundError:
        rs = []                              # no dispatch yet: 0 minutes used, not an unreadable ledger
    off = read_off(os.path.join(state, 'dispatch_off.json'))
    ok, why = dispatch_allowed(rs, now, off=off)
    runs, on = queue(state, refs=refs, show=show)
    beats = heartbeats(state, refs=refs, show=show)
    exits = shard_exits(out_root, now)
    turn, turn_why = turnaround(out_root, exits)
    wait = queue_wait(runs, exits)
    live = live_slots(beats, now)
    seen = queue_seen_s(state, now)
    ok24 = sum(1 for e in exits if e['exit'] == 0)
    s = {'dispatch': ok, 'dispatch_why': why, 'off': off,
         'minutes_today': minutes_used(rs, now),
         'ok24': ok24, 'failed24': len(exits) - ok24, 'shards24': len(exits),
         # what the slot branches themselves report (their run's cumulative done/failed): the check on a results tree
         # that is empty while a run did 140 shards - a 0 shard count is never read as "nothing ran" without it
         'beat_done': sum(_int(b.get('done')) for b in beats), 'beat_failed': sum(_int(b.get('failed')) for b in beats),
         'turnaround_p50_min': pct(turn, .5), 'turnaround_p95_min': pct(turn, .95), 'turnaround_why': turn_why,
         'wait_p50_min': pct(wait, .5), 'wait_p95_min': pct(wait, .95),
         'idle_slot_min': idle_min(rs, now), 'tick_cpu_min': cpu_min(rs, now, ('tick',)),
         'test_step_cpu_min': cpu_min(rs, now, ('test', 'land')),
         'live_slots': len(live), 'live_idle': sum(1 for b in live.values() if not b.get('doing')),
         'runs': len(runs), 'open_runs': sum(1 for r in runs if not complete(r)), 'owed': owed(runs, live),
         'on': on, 'queue_seen_s': seen}
    miss = []
    if s['wait_p50_min'] is None:
        miss.append('queue wait (the queue stamps no shard start)')
    if s['idle_slot_min'] is None:
        miss.append('idle slot-minutes (a worker writes no idle_s)')
    if s['tick_cpu_min'] is None:
        miss.append('tick cpu-minutes (the tick row carries no cpu_s)')
    if s['test_step_cpu_min'] is None:
        miss.append('test-step cpu-minutes (the lander row carries no cpu_s)')
    s['unmeasured'] = miss
    return s


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    cmd = a[0] if a else 'status'
    if cmd in ('status', 'json'):
        print(json.dumps(summarize(), indent=1))
        return 0
    if cmd == 'off':
        why = ' '.join(a[1:]) or 'held by hand'
        print(json.dumps(trip(why)))
        return 0
    if cmd == 'on':
        print('dispatch on' if clear_off() else 'dispatch already on')
        return 0
    print('usage: runner_lane.py status | off [why] | on')
    return 2


if __name__ == '__main__':
    sys.exit(main())
