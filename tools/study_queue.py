#!/usr/bin/env python3
"""study_queue.py - the lead's side of the long-lived study workers (STUDY-WORKERS t_2612062226199de313).

The admin 12-06: engine's strategy and indicator studies run as long-lived runner workers that pull study shards
non-stop for 5.5 h, like the phones and the agent burst. The workers are Bull4LifeOS/fleet's study/worker.py
(workflow study_workers.yml); this tool's tick is the queue's only writer:

  python tools/study_queue.py enqueue --script S [--args JSON] [--files a,b] [--candles a,b] [--shards N|JSON]
                                      [--extra-env B4L_K=v ...] [--timeout MIN]      -> the run id
  python tools/study_queue.py tick      # the ONLY queue writer, one at a time: drain requests, unpack and ack results,
                                        # give shards to live slots, start workers when due (job study_queue_tick)
  python tools/study_queue.py status    # runs, shards, live slots
  python tools/study_queue.py fetch --run RID   # tick, then the run's shards in ~/B4L_work/study_queue/out/<rid>/<shard>/
                                        # (fleet_offload's study_fetch copies them into the caller's studies/out/fleet)
  python tools/study_queue.py on|off    # queue/STUDY_ON: off lets the workers and their chain end
  python tools/study_queue.py --selftest

PROTOCOL (study/worker.py's header is the other half): branch queue holds QUEUE.jsonl (one run a line: rid, kit sha,
timeout_min, n, shards {label: slot or null}, acked [labels]) and STUDY_ON; each slot pushes res/<slot> (out/<rid>/<label>.enc
+ HEARTBEAT.json). Everything moves over git, so 80 slots never touch the job token's REST limit. A shard is given to a
LIVE slot only (heartbeat under 10 min old, not ending, time left for the run's timeout), at most DEPTH owed at once, so a
slot joining late gets work and a silent slot's shards move on the next tick.

DISPATCH (RL2 QUEUE-CORE): only while the fleet repo's burst/BURST_ON reads 1, sized to the shards waiting, GAP_S apart,
within BUDGET_MIN runner-minutes asked for in 24 h (dispatches.jsonl), and not while the run gate holds a landing or a GPU
run (for HOLD_MAX_S at most).

REUSE-CHECKED: tools/lead_queue.py ranks the lead's board rows and tools/phone_study.py pushes shards to the phones over ssh
from the laptop; neither can hand work to GitHub runners, which reach us only through git. fleet_offload.py stays the kit,
key, candle and auth owner: this tool imports those parts and adds only the queue.

GH-ON-BY-OWNER (12-07): GitHub calls are on for the LIVE FLEET OWNER only (B4L_FLEET_REPO's owner, default
Bull4LifeOS). gh() returns rc 2 with the reason and _fo() exits 2 before the token is read when the owner is any
other one (the old accounts were suspended 12-06 for drain), whatever GH_OFF says.

PRIVACY: the script, its args and its env travel in the encrypted kit (study.json 'env'); results come back encrypted; the
public queue holds run ids, kit shas and opaque shard labels only.
"""
import argparse
import contextlib
import json
import math
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HOME = os.path.expanduser('~')
os.environ.setdefault('B4L_FLEET_REPO', 'Bull4LifeOS/fleet')
os.environ.setdefault('B4L_FLEET_CANDLE_REPO', os.environ['B4L_FLEET_REPO'])
os.environ.setdefault('B4L_FLEET_TOKEN_FILE', os.path.join(HOME, '.b4l_gh_fleet.token'))
STATE = os.environ.get('B4L_STUDY_QUEUE_STATE') or os.path.join(HOME, 'B4L', 'agents', 'engine', 'state', 'study_queue')
QUEUE_RUN_BASE = 96_000_000_000          # above fleet_offload's LOCAL_RUN_BASE (95e9) and every GitHub run id (~5e10)
LIVE_S = 600                             # a heartbeat older than this is a dead slot
MARGIN_S = 600                           # study/worker.py's MARGIN_S: a slot takes no shard it cannot finish
DEPTH = 2                                # shards one slot may owe at once (one running, one waiting)
DEAD_BRANCH_S = 1800                     # a dead slot's branch goes once its outbox is acked and it is this old
WORKERS = {'runners': '8', 'slots': '4', 'hours': '5.5'}        # the most one dispatch asks for
OUT_DEFAULT = os.path.join(HOME, 'B4L_work', 'study_queue', 'out')   # never a checkout (RL2 QUEUE-CORE)
PUSH_TRIES = 4                           # a refused push is fetched, rebuilt on the new tip and pushed again
MAX_UNPACK = 40                          # shards unpacked in one pass; the rest wait for the next tick
GAP_S = 900                              # the least time between two dispatches
BUDGET_MIN = float(os.environ.get('B4L_STUDY_BUDGET_MIN') or 4000)   # runner-minutes asked for in 24 h (a full run is 2640)
HOLD_MAX_S = 1800                        # a dispatch waits for the lander or a GPU hunt at most this long
WORKER_END_S = 300                       # study/worker.py main(): a slot's until = its start + hours * 3600 - 300
START_S = 900                            # SLOT-TIME: a fresh slot's start window (3 ticks of the 5-min job + the worker's 30 s poll)


class Refused(RuntimeError):
    """the queue branch moved under the push"""


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- pure parts (selftest)
def parse_queue(text):
    runs = []
    for ln in (text or '').splitlines():
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if isinstance(r, dict) and r.get('rid') and r.get('kit') and isinstance(r.get('shards'), dict):
            runs.append(r)
    return runs


def dump_queue(runs):
    return ''.join(json.dumps(r, sort_keys=True) + '\n' for r in runs)


def busy_grace(beat, runs):
    """seconds a slot's last beat may age before the slot counts as dead: LIVE_S for an idle slot; for a slot whose beat
    names the shard it is doing (rid/label of a queued run), that shard's own timeout plus LIVE_S. RUNNER-BUSY-LIVE (engine
    12-09): study/worker.py beats right before a shard and not during it, so a shard over 10 min (a 1-arm 16-start shard
    runs 555-699 s alone, longer beside 3 other slots) made its slot 'silent' and the next tick gave the shard to a second
    slot: at 23:22Z 13 of 24 top-up slots were silent with done 0 while their GitHub jobs ran."""
    doing = str(beat.get('doing') or '')
    rid = doing.split('/', 1)[0] if '/' in doing else ''
    for r in runs or ():
        if rid and str(r.get('rid')) == rid:
            return 60 * float(r.get('timeout_min') or 120) + LIVE_S
    return LIVE_S


def live_slots(beats, runs, now):
    """{slot: seconds left} of the slots that may take a shard now (a slot busy on a shard stays live: busy_grace)"""
    out = {}
    for b in beats:
        left = float(b.get('until') or 0) - now
        if now - float(b.get('at') or 0) <= busy_grace(b, runs) and not b.get('ending') and left > MARGIN_S:
            out[b['slot']] = left
    return out


def assign(runs, live, now=None, doing=None):
    """give unowned shards (no slot, a slot not live, or a live slot that can no longer start it) to live slots, least
    owed first, at most DEPTH owed each and only where the slot has the run's timeout left; -> how many shards moved.
    doing: {slot: 'rid/label'} from the beats. SLOT-TIME (engine 12-10): study/worker.py starts a shard only while
    now + timeout + MARGIN_S <= until (can_finish), so a live slot past that point never starts it; keeping the shard there
    held 24 shards of runs 97796890569/97796891008 on 12 live, idle slots (done 0) for their whole hour. A shard stays
    with its slot while the slot may still start it, or while its beat names it (it is running it: never a second copy)."""
    doing = doing or {}

    def held(r, lb, s):
        return s in live and (live[s] >= 60 * float(r.get('timeout_min') or 120) + MARGIN_S
                              or str(doing.get(s) or '') == '%s/%s' % (r['rid'], lb))
    owed = {s: 0 for s in live}
    for r in runs:
        acked = set(r.get('acked') or ())
        for lb, s in r['shards'].items():
            if lb not in acked and held(r, lb, s):
                owed[s] += 1
    moved = 0
    for r in runs:
        acked = set(r.get('acked') or ())
        need = 60 * float(r.get('timeout_min') or 120) + MARGIN_S
        for lb in sorted(r['shards'], key=lambda x: (0, int(x), '') if str(x).isdigit() else (1, 0, str(x))):
            s = r['shards'][lb]
            if lb in acked or held(r, lb, s):
                continue
            ok = [x for x in live if owed[x] < DEPTH and live[x] >= need]
            if not ok:
                if s is not None:
                    r['shards'][lb], moved = None, moved + 1       # its slot is gone or out of time: free it for the next tick
                continue
            pick = min(ok, key=lambda x: (owed[x], x))
            r['shards'][lb] = pick
            owed[pick] += 1
            moved += 1
    return moved


def tree_entries(data):
    """[(name, sha, is a folder)] of a git tree object's bytes; [] for none"""
    out, at = [], 0
    while data and at < len(data):
        nul = data.index(b'\0', at)
        mode, name = data[at:nul].split(b' ', 1)
        out.append((name.decode('utf-8'), data[nul + 1:nul + 21].hex(), mode == b'40000'))
        at = nul + 21
    return out


def complete(run):
    return set(run['shards']) <= set(run.get('acked') or ())


def size_for(timeouts_min):
    """the workflow inputs for these waiting shards (one timeout each): no more slots than shards, hours enough for the
    longest one and for the work behind each slot, never above WORKERS"""
    timeouts_min = list(timeouts_min) if timeouts_min else [60]   # AUDIT-FIX (t_26121009193217fcaa F1/F2/F3/F9/F17): None (no waiting shards) is one default shard, as the `or [60]` fallbacks below always meant
    n = max(1, min(len(timeouts_min), int(WORKERS['runners']) * int(WORKERS['slots'])))
    runners = math.ceil(n / int(WORKERS['slots']))
    slots = int(WORKERS['slots']) if runners > 1 else n
    longest = 60 * max(timeouts_min or [60]) + MARGIN_S
    queued = 60 * sum(timeouts_min or [60]) / (runners * slots) + MARGIN_S
    # SLOT-TIME (engine 12-10): the worker ends WORKER_END_S before hours and starts a shard only while it can finish it,
    # so 1 h for a 42-min shard left a 180 s start window, under one 5-min tick: 0 of 52 shards started. START_S keeps one.
    hours = min(float(WORKERS['hours']), max(1.0, math.ceil((max(longest, queued) + WORKER_END_S + START_S) / 1800) / 2))
    size = {'runners': str(runners), 'slots': str(slots), 'hours': '%g' % hours}
    for kv in (os.environ.get('B4L_STUDY_WORKERS') or '').split(','):    # "runners=1,slots=2,hours=1" overrides a size
        k, _, v = kv.partition('=')
        if k.strip() in size and v.strip():
            try:
                _v = float(v.strip())   # AUDIT-FIX (t_26121009193217fcaa F10): runners=abc must not reach runner_minutes as a crash
            except ValueError:
                raise ValueError('B4L_STUDY_WORKERS: %s=%r is not a number' % (k.strip(), v.strip()))
            if not math.isfinite(_v) or _v <= 0:
                raise ValueError('B4L_STUDY_WORKERS: %s=%r must be finite and > 0' % (k.strip(), v.strip()))
            size[k.strip()] = v.strip()
    return size


def runner_minutes(size):
    return float(size['runners']) * float(size['hours']) * 60


# ---------------------------------------------------------------- one writer: request files in, one tick at a time
def submit(req):
    """a change someone wants in the queue ({'run': entry} or {'on': '0'|'1'}): a file the next tick drains"""
    d = os.path.join(STATE, 'requests')
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, '%020d-%d.json' % (time.time_ns(), os.getpid()))
    with open(p + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(req, f)
    from state_io import replace_retry
    if not replace_retry(p + '.tmp', p):                    # a dropped request is a study that never runs: say it
        raise PermissionError('study_queue: %s is held by another program; the request was NOT queued' % p)
    return p


def requests():
    d = os.path.join(STATE, 'requests')
    out = []
    for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if name.endswith('.json'):
            try:
                with open(os.path.join(d, name), encoding='utf-8') as f:
                    req = json.load(f)
            except (OSError, ValueError):   # AUDIT-FIX (t_26121009193217fcaa F11): a zero-byte/truncated request is skipped (left for its writer/operator), never aborts the pass
                continue
            if isinstance(req, dict):
                out.append((os.path.join(d, name), req))
    return out


@contextlib.contextmanager
def single(name='tick.lock'):
    """True for the one tick that holds the lock, False for any other; the system frees it when the holder dies"""
    os.makedirs(STATE, exist_ok=True)
    fh = open(os.path.join(STATE, name), 'a+')
    try:
        fh.seek(0)
        try:
            if os.name == 'nt':
                import msvcrt
                msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            yield False
            return
        yield True
    finally:
        fh.close()


# ---------------------------------------------------------------- dispatch: in bursts, sized, within a budget
def dispatches():
    try:
        with open(os.path.join(STATE, 'dispatches.jsonl'), encoding='utf-8') as f:
            return [json.loads(ln) for ln in f if ln.strip()]
    except OSError:
        return []


def machine_busy():
    """'land held by <agent>' while the run gate holds a landing, else ''.
    DISPATCH-NOT-ON-GPU (engine 12-09 20:2xZ, measured): a GPU run held every dispatch too, and forge's GPU loop holds the gate
    nearly always, so the first real stage-2 runner run (97796847184) sat 'gpu held by forge' up to HOLD_MAX_S before a runner
    started. A dispatch is one API call that starts work on GitHub, never on this laptop's card; a landing still holds it."""
    try:
        import b4l_run
        for h in b4l_run.status()['running']:
            if h.get('class') == 'land':
                return '%s held by %s' % (h['class'], h.get('agent'))
    except Exception as e:                                  # noqa: BLE001 - AUDIT-FIX (t_26121009193217fcaa F4): fail CLOSED -
        log('gate not readable: %s' % str(e)[:100])         # an unreadable gate may be holding a landing; gated() bounds the hold at HOLD_MAX_S
        return 'gate not readable (%s)' % type(e).__name__
    return ''


def unhold():
    """forget how long the machine has held a dispatch back"""
    with contextlib.suppress(OSError):
        os.remove(os.path.join(STATE, 'held_since'))


def gated(repo, timeouts_min, now, start, busy=machine_busy):
    """start workers for the waiting shards when everything allows it; -> (started, why not)"""
    if (repo.show('origin/main', 'burst/BURST_ON') or '').strip() != '1':
        unhold()   # AUDIT-FIX (t_26121009193217fcaa F13): a stale held_since must not survive an off period into a fresh busy episode
        return False, 'burst/BURST_ON is not 1'
    past = dispatches()
    if past and 0 <= now - past[-1]['at'] < GAP_S:   # AUDIT-FIX (t_26121009193217fcaa F7): a future 'at' is no past dispatch
        return False, 'the last dispatch was %d s ago (gap %d s)' % (now - past[-1]['at'], GAP_S)
    try:
        size = size_for(timeouts_min)
        need = runner_minutes(size)
    except (TypeError, ValueError) as e:   # AUDIT-FIX (t_26121009193217fcaa F10): a bad B4L_STUDY_WORKERS override refuses, never crashes the tick
        return False, 'worker size unreadable: %s' % str(e)[:120]
    spent = sum(d['runner_min'] for d in past if 0 <= now - d['at'] < 86400)   # AUDIT-FIX (t_26121009193217fcaa F7): a future 'at' never counts against the budget
    if spent + need > BUDGET_MIN:
        return False, 'budget: %d of %d runner-minutes asked for in 24 h, this run needs %d' % (spent, BUDGET_MIN, need)
    mark = os.path.join(STATE, 'held_since')
    why = busy()
    if not why:
        unhold()
    else:
        if not os.path.exists(mark):
            with open(mark, 'w') as f:
                f.write(str(now))
        with open(mark) as f:
            since = float(f.read() or now)
        if now - since < HOLD_MAX_S:
            return False, why
    if not start(size):
        return False, 'a worker run is already queued or running, or the dispatch failed'
    unhold()
    with open(os.path.join(STATE, 'dispatches.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps(dict(size, at=int(now), shards=len(timeouts_min) if timeouts_min else 1, runner_min=need)) + '\n')   # VERIFY-FIX (t_26121009193217fcaa): None/[] is the one default shard size_for sized for, not 0
    return True, ''


def low_priority():
    """the tick and its git/openssl children give way to the laptop's normal work. BELOW_NORMAL, not idle: measured 12-07 on
    a loaded laptop, 6 s of the tick's work did not finish in 400 s at idle (engine's COMPILE-PRIO trap)"""
    if os.name == 'nt':
        import ctypes
        k = ctypes.windll.kernel32
        k.GetCurrentProcess.restype = ctypes.c_void_p
        k.SetPriorityClass.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
        k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)   # BELOW_NORMAL_PRIORITY_CLASS
    else:
        os.nice(10)


# ---------------------------------------------------------------- git (one local clone, the queue's only writer)
class Repo:
    def __init__(self, url=None, path=None, env=None):
        self.path = path or os.path.join(STATE, 'repo')
        self.url = url
        self.env = env

    def git(self, *a, check=True, env=None, binary=False):
        r = subprocess.run(['git'] + list(a), cwd=self.path, capture_output=True, text=not binary,
                           env=env or self.env or os.environ.copy())
        if check and r.returncode:
            err = r.stderr if not binary else r.stderr.decode('utf-8', 'replace')
            raise RuntimeError('git %s failed: %s' % (a[0], (err or '')[-300:]))
        return r

    def ready(self):
        if not os.path.isdir(os.path.join(self.path, '.git')):
            os.makedirs(self.path, exist_ok=True)
            self.git('init', '-q')
            self.git('remote', 'add', 'origin', self.url)
        return self

    def fetch(self):
        self.git('fetch', '-q', '--prune', '--depth', '1', 'origin', '+refs/heads/queue:refs/remotes/origin/queue',
                 '+refs/heads/res/*:refs/remotes/origin/res/*', check=False)
        self.git('fetch', '-q', '--depth', '1', 'origin', '+refs/heads/main:refs/remotes/origin/main', check=False)   # BURST_ON

    def show(self, ref, path, binary=False):
        r = self.git('show', '%s:%s' % (ref, path), check=False, binary=binary)
        return r.stdout if not r.returncode else None

    def queue(self):
        return parse_queue(self.show('origin/queue', 'QUEUE.jsonl') or ''), (self.show('origin/queue', 'STUDY_ON') or '').strip()

    def write_queue(self, runs, on):
        """one commit on top of origin/queue with QUEUE.jsonl and STUDY_ON, pushed (called by the tick only)"""
        files = {'QUEUE.jsonl': dump_queue(runs), 'STUDY_ON': '1\n' if on == '1' else '0\n'}
        idx = os.path.join(STATE, 'queue.index')
        env = dict(self.env or os.environ, GIT_INDEX_FILE=idx, GIT_AUTHOR_NAME='B4L Fleet', GIT_AUTHOR_EMAIL='fleet@b4l.invalid',
                   GIT_COMMITTER_NAME='B4L Fleet', GIT_COMMITTER_EMAIL='fleet@b4l.invalid')
        if os.path.exists(idx):
            os.remove(idx)
        self.git('read-tree', '--empty', env=env)
        for name, text in files.items():
            p = os.path.join(STATE, 'q_' + name)
            with open(p, 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
            blob = self.git('hash-object', '-w', p).stdout.strip()
            self.git('update-index', '--add', '--cacheinfo', '100644,%s,%s' % (blob, name), env=env)
        tree = self.git('write-tree', env=env).stdout.strip()
        parent = self.git('rev-parse', '-q', '--verify', 'refs/remotes/origin/queue', check=False).stdout.strip()
        commit = self.git('commit-tree', tree, *(['-p', parent] if parent else []), '-m', 'queue', env=env).stdout.strip()
        r = self.git('push', '-q', 'origin', '%s:refs/heads/queue' % commit, check=False)
        if r.returncode:
            raise Refused('queue push refused (%s)' % (r.stderr or '')[-200:])
        self.git('update-ref', 'refs/remotes/origin/queue', commit)

    def objects(self, names):
        """the bytes of each object named (None when there is none), all read by ONE git process"""
        if not names:
            return []
        r = subprocess.run(['git', 'cat-file', '--batch'], cwd=self.path, capture_output=True,
                           input=('\n'.join(names) + '\n').encode(), env=self.env or os.environ.copy())
        if r.returncode:
            raise RuntimeError('git cat-file failed: %s' % r.stderr.decode('utf-8', 'replace')[-300:])
        out, buf, at = [], r.stdout, 0
        for _ in names:
            end = buf.index(b'\n', at)
            head, at = buf[at:end].split(), end + 1
            if head[-1] == b'missing':
                out.append(None)
                continue
            size = int(head[-1])
            out.append(buf[at:at + size])
            at += size + 1
        return out

    def slots(self):
        """[(branch, heartbeat dict, [out/<rid>/<label>.enc paths])] of every res/* branch, in three git processes however
        many slots there are (two per branch were 67 s of one tick on the loaded laptop, 31 slots, 12-07)"""
        refs = self.git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/res', check=False).stdout.split()
        got = self.objects([ref + ':HEARTBEAT.json' for ref in refs] + [ref + ':out' for ref in refs])
        tops = [tree_entries(t) for t in got[len(refs):]]
        subs = iter(self.objects([sha for top in tops for _name, sha, is_dir in top if is_dir]))
        out = []
        for ref, beat, top in zip(refs, got, tops):
            try:
                hb = json.loads((beat or b'{}').decode('utf-8'))
            except ValueError:
                hb = {}
            names = []
            for name, _sha, is_dir in top:
                names += ['out/%s/%s' % (name, leaf) for leaf, _s, _d in tree_entries(next(subs))] if is_dir else ['out/' + name]
            hb.setdefault('slot', ref.split('/res/', 1)[-1])
            out.append((ref, hb, names))
        return out

    def drop_branches(self, slots):
        """delete res/<slot> of every slot named, in ONE push (a push each was minutes of a pass for 31 dead slots)"""
        if slots:
            self.git('push', '-q', 'origin', '--delete', *['res/%s' % s for s in slots], check=False)


# ---------------------------------------------------------------- results
def openssl():
    found = shutil.which('openssl')
    if found:
        return found
    for p in (r'C:\Program Files\Git\usr\bin\openssl.exe', r'C:\Program Files\Git\mingw64\bin\openssl.exe'):
        if os.path.exists(p):
            return p
    return 'openssl'


def unpack(blob, dest, key):
    """decrypt one shard's out.enc bytes and unpack them into dest (files/, studies_out/, log.txt, exit.txt)"""
    with tempfile.TemporaryDirectory() as td:
        enc, tar = os.path.join(td, 'out.enc'), os.path.join(td, 'out.tar')
        with open(enc, 'wb') as f:
            f.write(blob)
        try:
            r = subprocess.run([openssl(), 'enc', '-d', '-aes-256-cbc', '-pbkdf2', '-iter', '200000', '-in', enc, '-out', tar,
                                '-pass', 'env:B4L_KIT_PASS'], capture_output=True, env=dict(os.environ, B4L_KIT_PASS=key))
        except OSError as e:   # AUDIT-FIX (t_26121009193217fcaa F15): no openssl binary reads as decrypt-failed, never a bare FileNotFoundError
            raise RuntimeError('decrypt failed: openssl binary not runnable (%s)' % str(e)[:160])
        if r.returncode:
            raise RuntimeError('decrypt failed: %s' % r.stderr.decode('utf-8', 'replace')[-200:])
        part = dest + '.part'
        shutil.rmtree(part, ignore_errors=True)
        os.makedirs(part)
        with tarfile.open(tar) as t:
            t.extractall(part, filter='data')
        shutil.rmtree(dest, ignore_errors=True)
        os.replace(part, dest)


def inside_checkout(path):
    """the working tree `path` lies in, '' for none"""
    p = os.path.abspath(path)
    while True:
        if os.path.exists(os.path.join(p, '.git')):
            return p
        if os.path.dirname(p) == p:
            return ''
        p = os.path.dirname(p)


def out_root():
    p = os.environ.get('B4L_STUDY_QUEUE_OUT') or OUT_DEFAULT
    top = inside_checkout(p)
    if top:
        raise SystemExit('study_queue: results never go inside a checkout (%s is in %s); unset B4L_STUDY_QUEUE_OUT' % (p, top))
    return p


def tick(repo, key, now=None, dispatch=None, busy=machine_busy):
    """one pass, by one process at a time: requests and results in, acks and shard moves out, workers when due"""
    with single() as mine:
        if not mine:
            return {'locked': True}
        for left in range(PUSH_TRIES - 1, -1, -1):
            try:
                return _pass(repo, key, time.time() if now is None else now, dispatch, busy)
            except Refused as e:
                if not left:
                    raise
                log('%s: trying again on the new tip' % e)


def _pass(repo, key, now, dispatch, busy):
    repo.fetch()
    runs, on = repo.queue()
    wanted = requests()
    for _p, req in wanted:
        if req.get('run') and req['run']['rid'] not in {r['rid'] for r in runs}:
            runs.append(req['run'])
            on = '1'
        if req.get('on') in ('0', '1'):
            on = req['on']
    slots = repo.slots()
    by_rid = {str(r['rid']): r for r in runs}
    got = 0
    for ref, _hb, names in slots:
        for name in names:
            parts = name.split('/')
            if got >= MAX_UNPACK or len(parts) != 3 or not parts[2].endswith('.enc'):
                continue
            rid, label = parts[1], parts[2][:-4]
            run = by_rid.get(rid)
            if not run or label in (run.get('acked') or []):
                continue
            dest = os.path.join(out_root(), rid, label)
            unpack(repo.show(ref, name, binary=True), dest, key)
            run.setdefault('acked', []).append(label)
            got += 1
    live = live_slots([hb for _, hb, _ in slots], runs, now)
    moved = assign(runs, live, now, {hb.get('slot'): hb.get('doing') for _ref, hb, _n in slots})
    done = [r for r in runs if complete(r)]
    for r in done:
        os.makedirs(os.path.join(out_root(), str(r['rid'])), exist_ok=True)
        with open(os.path.join(out_root(), str(r['rid']), 'QUEUE_DONE.json'), 'w', encoding='utf-8') as f:
            json.dump({'rid': r['rid'], 'n': len(r['shards']), 'done_at': int(now)}, f)
    keep = [r for r in runs if not complete(r)]
    if got or moved or done or wanted:
        repo.write_queue(keep, on or '1')
    for p, _req in wanted:
        os.remove(p)                                       # only once the queue holds it
    owed = sum(len(set(r['shards']) - set(r.get('acked') or ())) for r in keep)
    waiting = [float(r.get('timeout_min') or 120) for r in keep for lb, s in r['shards'].items()
               if s is None and lb not in (r.get('acked') or ())]
    started, why = False, ''
    if not waiting:
        unhold()
    if waiting and on != '0' and dispatch:           # work no live slot can take (none live, or none with the time)
        started, why = gated(repo, waiting, now, dispatch, busy)
    repo.drop_branches([hb.get('slot') for _ref, hb, names in slots   # AUDIT-FIX (t_26121009193217fcaa F5/F18): a slotless heartbeat drops nothing instead of KeyError every pass
                        if hb.get('slot') and hb.get('slot') not in live and now - float(hb.get('at') or 0) > DEAD_BRANCH_S
                        and not [n for n in names if n.split('/')[1:2] and n.split('/')[1] in by_rid]])
    return {'results': got, 'moved': moved, 'done': [r['rid'] for r in done], 'open_runs': len(keep), 'owed': owed,
            'live_slots': len(live), 'workers_started': started, 'no_dispatch': why}


# ---------------------------------------------------------------- the real fleet (fleet_offload's kit, key and auth)
def _fleet_repo():
    """the fleet repo slug: the env's, else the live owner default (AUDIT-FIX t_26121009193217fcaa F14: a missing
    B4L_FLEET_REPO after import must not KeyError the refusal path)"""
    return os.environ.get('B4L_FLEET_REPO') or 'Bull4LifeOS/fleet'


def _gh_owner_off():
    """the one-line reason GitHub calls are off for the fleet repo's owner (gh_down.owner_refused), else None"""
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import gh_down
    return gh_down.owner_refused(_fleet_repo())


def _fo():
    why = _gh_owner_off()                 # GH-ON-BY-OWNER (12-07): GitHub is on for the live fleet owner only
    if why:
        raise SystemExit('study_queue: GitHub calls are off: %s' % why)
    os.environ.setdefault('GH_OFF', '0')
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import fleet_offload as FO
    return FO


def real_repo():
    FO = _fo()
    return Repo(url=FO._push_url(), env=FO._push_env()).ready()


def gh(*a):
    why = _gh_owner_off()
    if why:                               # refuse before gh runs or the fleet token is read; rc 2 keeps every caller's
        return subprocess.CompletedProcess(['gh'] + list(a), 2, '', 'refused: GitHub calls are off: %s\n' % why)
    FO = _fo()
    env = dict(os.environ, GH_OFF='0', GH_PROMPT_DISABLED='1', GH_NO_UPDATE_NOTIFIER='1')
    tok = FO._fleet_tok()
    if tok:
        env['GH_TOKEN'] = tok
    return subprocess.run(['gh'] + list(a), capture_output=True, text=True, env=env, timeout=120)


def _lane():
    """the runner lane's switch (tools/runner_lane.py), or None when it cannot be imported: a switch nobody can read
    never blocks a dispatch"""
    try:
        import runner_lane
        return runner_lane
    except Exception:                                       # noqa: BLE001
        return None


MAX_WORKER_RUNS = 2                      # RUNNER-TOPUP: one top-up run beside a live one, never a third


def runners_live(now=None, past=None):
    """the runners of the dispatches still inside their hours (dispatches.jsonl)"""
    now = time.time() if now is None else now
    return sum(int(d.get('runners') or 0) for d in (dispatches() if past is None else past)
               if now < float(d.get('at') or 0) + 3600 * float(d.get('hours') or 0))


def dispatch_workers(size):
    """start study_workers.yml at `size` unless a run of it is queued, two are in progress, or no runner is left under
    WORKERS['runners'] (when and how big: gated()), or the lane's switch is off (RL6: a latched drain, a timeout streak,
    or the day's runner-minutes spent).
    RUNNER-TOPUP (engine 12-09 22:5xZ, measured): a run in progress refused every dispatch, so 110 shards its slots could
    not take (240-min timeouts, 7,231 s left per slot) waited about 2 h for it to end while 540 of 4000 runner-minutes
    were spent. One top-up run may now start beside an in-progress one, trimmed IN PLACE to the runners left, so gated()
    records the size that started."""
    lane = _lane()
    if lane is not None:
        try:
            # the latch lives on disk (read_off), so the caller must hand it in: dispatch_allowed(off=None) reads no
            # latch and a latched `runner_lane.py off drain: ...` would never stop a worker (CODEX-VERIFY 12-08)
            allowed, lane_why = lane.dispatch_allowed(off=lane.read_off())
        except Exception as e:                              # noqa: BLE001 - AUDIT-FIX (t_26121009193217fcaa F6): fail CLOSED - an unreadable switch may be a latched drain; dispatching would bypass the choke point tick/gated rely on
            allowed, lane_why = False, 'switch unreadable: %s' % str(e)[:80]
        if not allowed:
            log('worker dispatch refused: %s' % lane_why)
            return False
    repo = _fleet_repo()
    busy = {}
    for st in ('in_progress', 'queued'):
        r = gh('run', 'list', '-R', repo, '-w', 'study_workers.yml', '-s', st, '--json', 'databaseId', '-L', '5')
        if r.returncode != 0:   # AUDIT-FIX (t_26121009193217fcaa F19): a failed run-list is not "no runs" - refuse this pass, never dispatch blind
            log('worker dispatch refused: run list (%s) failed rc %d' % (st, r.returncode))
            return False
        busy[st] = len(json.loads(r.stdout or '[]'))
    if busy['queued'] or busy['in_progress'] >= MAX_WORKER_RUNS:
        return False
    if busy['in_progress']:
        room = int(WORKERS['runners']) - runners_live()
        if room < 1:
            return False
        size['runners'] = str(min(int(size['runners']), room))
    r = gh('workflow', 'run', 'study_workers.yml', '-R', repo, *sum((['-f', '%s=%s' % kv] for kv in size.items()), []))
    log('workers dispatched %s' % size if r.returncode == 0 else 'worker dispatch failed: ' + (r.stderr or '')[-200:])
    return r.returncode == 0


def study_rules():
    """STUDY-QUALITY 12-10 (the admin: stale info is poison; read what we hold first): the STUDY RULES block of
    tools/study_fresh.py, or '' in a copy without it. The queue ships a script and its args, never a text a model reads, so
    the block goes to the agent that enqueues: printed first, before a kit is pushed or a runner minute is asked for"""
    try:
        import study_fresh as SF
    except ImportError:
        return ''
    return SF.header().rstrip('\n')


def enqueue(script, args, files, candles, shards, extra_env, timeout_min, overlay=None):
    if not script:   # AUDIT-FIX (t_26121009193217fcaa F12): no script is the intended SystemExit, not a TypeError in join
        raise SystemExit('no such script: %s' % script)
    rules = study_rules()
    if rules:
        log(rules)
    FO = _fo()
    rel = os.path.relpath(os.path.join(ROOT, script), ROOT).replace('\\', '/')
    if not os.path.isfile(os.path.join(ROOT, rel)):
        raise SystemExit('no such script: %s' % rel)
    bad = [k for k in extra_env if not k.startswith('B4L_')]
    if bad:
        raise SystemExit('refusing non-B4L env keys: %s' % bad)
    shard_c, names = {}, []
    for c in candles:
        if ':' in c:
            s, n = c.split(':', 1)
            shard_c.setdefault(s, []).append(n)
            names.append(n)
        else:
            names.append(c)
    urls = FO.resolve_candle_urls(sorted(set(names)))
    sha = FO.push_kit([], extra_files=[rel] + list(files), study={'script': rel, 'args': list(args), 'env': dict(extra_env)},
                      study_candles=urls, shard_candles=shard_c, **({'overlay': overlay} if overlay else {}))
    rid = QUEUE_RUN_BASE + int(time.time())
    while True:                                  # the folder claims the id: two enqueues in one second get two
        try:
            os.makedirs(os.path.join(out_root(), str(rid)))
            break
        except FileExistsError:
            rid += 1
    r = gh('api', '-X', 'POST', 'repos/%s/git/refs' % _fleet_repo(), '-f', 'ref=refs/tags/kit-%d' % rid,
           '-f', 'sha=%s' % sha)
    if r.returncode:
        raise SystemExit('kit tag failed: %s' % (r.stderr or '')[-200:])
    with open(os.path.join(out_root(), str(rid), 'QUEUE.json'), 'w', encoding='utf-8') as f:
        json.dump({'run': rid, 'script': rel, 'args': list(args), 'shards': [str(s) for s in shards], 'kit': sha,
                   'queued': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}, f, indent=1)
    submit({'run': {'rid': str(rid), 'kit': sha, 'timeout_min': int(timeout_min), 'n': len(shards),
                    'shards': {str(s): None for s in shards}, 'acked': []}})
    log('study run %d: %s x%d shard(s) QUEUED for the study workers (kit %s); results: %s' %
        (rid, rel, len(shards), sha[:8], os.path.join(out_root(), str(rid))))
    log(json.dumps(tick(real_repo(), FO.key(), dispatch=dispatch_workers)))   # a tick already running drains it next time
    return rid


def status(repo):
    repo.fetch()
    runs, on = repo.queue()
    now = time.time()
    slots = repo.slots()
    live = live_slots([hb for _, hb, _ in slots], runs, now)
    log('STUDY_ON=%s  live slots %d of %d branches' % (on or '?', len(live), len(slots)))
    log('  requests waiting %d; runner-minutes asked for in 24 h: %d of %d' %
        (len(requests()), sum(d['runner_min'] for d in dispatches() if 0 <= now - d['at'] < 86400), BUDGET_MIN))   # AUDIT-FIX (t_26121009193217fcaa F7): a future 'at' is not in the last 24 h
    for r in runs:
        acked = set(r.get('acked') or ())
        given = sum(1 for lb, s in r['shards'].items() if s and lb not in acked)
        log('  run %s: %d shards, %d done, %d given, %d waiting' % (r['rid'], len(r['shards']), len(acked), given,
                                                                   len(r['shards']) - len(acked) - given))
    for _ref, hb, names in slots:
        log('  slot %s: %s, doing %s, done %s, failed %s, outbox %d' % (hb.get('slot'), 'live' if hb.get('slot') in live
            else 'ending' if hb.get('ending') else 'silent', hb.get('doing') or '-', hb.get('done'), hb.get('failed'), len(names)))
    return 0


# ---------------------------------------------------------------- selftest: a local bare repo stands in for the fleet
def selftest():
    import base64
    assert 'B4L_KIT_PASS' not in os.environ
    with tempfile.TemporaryDirectory() as td:
        global STATE
        STATE = os.path.join(td, 'state')
        os.makedirs(STATE)
        os.environ['B4L_STUDY_QUEUE_OUT'] = os.path.join(td, 'out')
        bare = os.path.join(td, 'origin.git')
        subprocess.run(['git', 'init', '-q', '--bare', bare], check=True)
        repo = Repo(url=bare).ready()
        seed = os.path.join(td, 'seed')
        subprocess.run(['git', 'init', '-q', seed], check=True)
        os.makedirs(os.path.join(seed, 'burst'))
        with open(os.path.join(seed, 'burst', 'BURST_ON'), 'w') as f:
            f.write('1')
        for a in (['add', '-A'], ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'm'], ['push', '-q', bare, 'HEAD:main']):
            subprocess.run(['git', '-C', seed] + a, check=True)
        repo.fetch()
        runs = [{'rid': '96000000001', 'kit': 'a' * 40, 'timeout_min': 10, 'n': 3, 'shards': {'0': None, '1': None, '2': None},
                 'acked': []}]
        repo.write_queue(runs, '1')
        repo.fetch()
        got, on = repo.queue()
        assert got == runs and on == '1', (got, on)
        # a worker slot: heartbeat + one encrypted result, pushed as res/<slot> from a second clone
        key = base64.b64encode(os.urandom(18)).decode()
        w = Repo(url=bare, path=os.path.join(td, 'worker')).ready()
        now = time.time()
        res = os.path.join(td, 'res')
        os.makedirs(os.path.join(res, 'files'))
        with open(os.path.join(res, 'exit.txt'), 'w') as f:
            f.write('0')
        with open(os.path.join(res, 'files', 'cell.json'), 'w') as f:
            f.write('{"final": 608.5}')
        tar, enc = os.path.join(td, 'o.tar'), os.path.join(td, 'o.enc')
        with tarfile.open(tar, 'w') as t:
            t.add(res, arcname='.')
        subprocess.run([openssl(), 'enc', '-aes-256-cbc', '-pbkdf2', '-iter', '200000', '-salt', '-in', tar, '-out', enc,
                        '-pass', 'env:B4L_KIT_PASS'], check=True, env=dict(os.environ, B4L_KIT_PASS=key))
        hb = os.path.join(td, 'hb.json')
        with open(hb, 'w') as f:
            json.dump({'slot': 'r9-1-1', 'at': now, 'until': now + 3 * 3600, 'ending': False, 'done': 1}, f)
        idx = os.path.join(td, 'w.index')
        env = dict(os.environ, GIT_INDEX_FILE=idx, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t',
                   GIT_COMMITTER_EMAIL='t@t')
        w.git('read-tree', '--empty', env=env)
        for path, local in (('HEARTBEAT.json', hb), ('out/96000000001/1.enc', enc)):
            blob = w.git('hash-object', '-w', local).stdout.strip()
            w.git('update-index', '--add', '--cacheinfo', '100644,%s,%s' % (blob, path), env=env)
        tree = w.git('write-tree', env=env).stdout.strip()
        c = w.git('commit-tree', tree, '-m', 'outbox', env=env).stdout.strip()
        w.git('push', '-q', 'origin', '%s:refs/heads/res/r9-1-1' % c)
        calls = []
        s = tick(repo, key, now=now, dispatch=lambda size: calls.append(1) or True, busy=lambda: '')
        assert s['results'] == 1 and s['live_slots'] == 1, s
        with open(os.path.join(td, 'out', '96000000001', '1', 'files', 'cell.json')) as f:
            assert json.load(f)['final'] == 608.5
        repo.fetch()
        q, _ = repo.queue()
        assert q[0]['acked'] == ['1'], q
        assert sorted(v for v in q[0]['shards'].values() if v) == ['r9-1-1', 'r9-1-1'], 'DEPTH 2: two of the open shards'
        assert not calls, 'a live slot exists: no dispatch'
        # pure checks: a dead or ending slot frees its shards; a slot with too little time gets none
        runs2 = [{'rid': 'x', 'kit': 'k', 'timeout_min': 60, 'shards': {'0': 'dead', '1': None}, 'acked': []}]
        assert assign(runs2, {'s1': 3 * 3600}) == 2 and runs2[0]['shards'] == {'0': 's1', '1': 's1'}
        runs3 = [{'rid': 'x', 'kit': 'k', 'timeout_min': 60, 'shards': {'0': 'dead'}, 'acked': []}]
        assert assign(runs3, {'s1': 1800}) == 1 and runs3[0]['shards'] == {'0': None}
        beats = [{'slot': 'a', 'at': now, 'until': now + 7200}, {'slot': 'b', 'at': now - LIVE_S - 1, 'until': now + 7200},
                 {'slot': 'c', 'at': now, 'until': now + 7200, 'ending': True}, {'slot': 'd', 'at': now, 'until': now + 60}]
        assert list(live_slots(beats, [], now)) == ['a']
        # all acked -> the run leaves the queue with a QUEUE_DONE marker; no live slot + work owed -> workers dispatched
        q[0]['acked'] = ['0', '1', '2']
        q.append({'rid': '96000000002', 'kit': 'b' * 40, 'timeout_min': 10, 'n': 1, 'shards': {'0': None}, 'acked': []})
        repo.write_queue(q, '1')
        s = tick(repo, key, now=now + 2 * LIVE_S, dispatch=lambda size: calls.append(1) or True, busy=lambda: '')
        assert s['done'] == ['96000000001'] and s['open_runs'] == 1 and calls == [1], (s, calls)
        assert os.path.exists(os.path.join(td, 'out', '96000000001', 'QUEUE_DONE.json'))
        # a live slot that cannot fit a run's timeout is no slot for it: work no live slot can take starts workers (12-06
        # 23:25Z: 2 live 1 h slots, a 90 min shard, 0 given, and the tick waited on them until they idled out)
        q, _ = repo.queue()
        q.append({'rid': '96000000003', 'kit': 'c' * 40, 'timeout_min': 200, 'n': 1, 'shards': {'0': None}, 'acked': []})
        repo.write_queue(q, '1')
        os.remove(os.path.join(STATE, 'dispatches.jsonl'))                  # the gap is its own check (test_study_queue.py)
        s = tick(repo, key, now=now + 60, dispatch=lambda size: calls.append(1) or True, busy=lambda: '')
        assert s['live_slots'] == 1 and calls == [1, 1], (s, calls)
    print('study_queue selftest: 12 of 12')
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', nargs='?', choices=['enqueue', 'tick', 'status', 'fetch', 'on', 'off'])
    ap.add_argument('--script')
    ap.add_argument('--args', default='[]')
    ap.add_argument('--files', default='')
    ap.add_argument('--candles', default='')
    ap.add_argument('--shards', default='1')
    ap.add_argument('--extra-env', action='append', default=[])
    ap.add_argument('--timeout', type=int, default=120)
    ap.add_argument('--run')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.cmd == 'fetch' and not a.run:   # AUDIT-FIX (t_26121009193217fcaa F8/F16): no run id is a usage error, not 'run None: pending' rc 0
        ap.error('fetch needs --run <rid>')
    if a.cmd == 'enqueue':
        sh_ = json.loads(a.shards) if a.shards.strip().startswith('[') else [str(i) for i in range(int(a.shards))]
        env = dict(kv.split('=', 1) for kv in a.extra_env)
        enqueue(a.script, json.loads(a.args), [f for f in a.files.split(',') if f], [c for c in a.candles.split(',') if c],
                sh_, env, a.timeout)
        return 0
    if a.cmd == 'tick':
        low_priority()
    repo = real_repo()
    if a.cmd in ('tick', 'fetch'):
        s = tick(repo, _fo().key(), dispatch=dispatch_workers)
        log(json.dumps(s))
        if a.cmd == 'tick':       # RUNNER-DOOR: seats' requests, on this side where the token and the key are
            try:
                import runner_door
                log(json.dumps(runner_door.serve()))
            except (Exception, SystemExit) as e:          # noqa: BLE001 - the door never breaks the queue
                log('runner door: %s: %s' % (type(e).__name__, str(e)[:200]))
        if a.cmd == 'fetch':
            d = os.path.join(out_root(), str(a.run))
            have = sorted(x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x))) if os.path.isdir(d) else []
            log('run %s: %s, shards here: %s' % (a.run, 'complete' if os.path.exists(os.path.join(d, 'QUEUE_DONE.json'))
                                                  else 'pending', ', '.join(have) or 'none'))
        return 0
    if a.cmd == 'status':
        return status(repo)
    if a.cmd in ('on', 'off'):
        submit({'on': '1' if a.cmd == 'on' else '0'})
        log(json.dumps(tick(repo, _fo().key())))
        log('STUDY_ON=%s asked' % ('1' if a.cmd == 'on' else '0'))
        return 0
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
