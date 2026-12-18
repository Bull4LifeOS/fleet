#!/usr/bin/env python3
"""study/worker.py - long-lived study slots on one GitHub runner.

The lead queues study shards on the branch `queue`; this process runs SLOTS shards at a time, each from its ENCRYPTED
kit, for up to HOURS hours, and pushes each slot's outbox to that slot's own branch. It knows nothing about the code it
runs: the kit's study.json names the script, its arguments and its environment.

PRIVACY (this repository is public): the script, its arguments and its environment travel inside the encrypted kit; the
script's output and its log go back encrypted with the same key. The public log shows counts, opaque shard labels and
times only.

PROTOCOL (git only: many slots never touch the REST rate limit of the job token)
  branch queue, QUEUE.jsonl, written by the lead only - one JSON object a run:
      {"rid": "<run id>", "kit": "<commit sha of kit.enc>", "timeout_min": 120, "n": <shard count>,
       "shards": {"<label>": "<slot id or null>", ...}, "acked": ["<label>", ...]}
  branch queue, STUDY_ON: "1" keeps the workers (and their chain) alive; anything else lets them end.
  branch res/<slot>, written by that slot only, one force-pushed commit:
      out/<rid>/<label>.enc - an encrypted tar of the shard's output (files/, studies_out/, log.txt, exit.txt), kept
                              until the lead lists the label in "acked";
      HEARTBEAT.json        - {"slot", "at", "until", "ending", "doing", "done", "failed"}.
A slot id is <run id>-<runner>-<k>, so the next run of the chain never writes to a branch of the run before it. The lead
gives each shard to one live slot; a slot whose heartbeat is silent or ending has its shards given to another.
"""
import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tarfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
WORK = os.environ.get('STUDY_WORK') or os.path.join(os.path.dirname(REPO), 'study_work')
POLL_S = 30                 # the queue is read this often while a slot has nothing to do
BEAT_S = 300                # an idle slot pushes its heartbeat this often
MARGIN_S = 600              # a slot takes no shard it cannot finish before its own end (timeout + this margin)
CHAIN_LEAD_S = 900          # runner 1 dispatches the next run this long before the end, so coverage never drops
END_RESERVE_S = 300         # a slot's life ends this long before its job timeout (until = start + hours*3600 - this)
START_WINDOW_S = 900        # the next run is sized so a fresh slot can still START the longest waiting shard this long into its life
MAX_HOURS = 5.5             # the workflow's own cap (study_workers.yml timeout-minutes 350): no run is sized past it
CANDLE_CAP = 8e9            # bytes of candles kept across shards; the oldest go first
IDLE_END_S = 1200           # a slot with no open shard anywhere in the queue this long ends: an idle runner holds a job
                            # slot the agent burst could use, and the lead's tick starts workers again when work comes
B4L_ENV = 'B4L_'


def log(*a):
    print(time.strftime('%H:%M:%SZ', time.gmtime()), *a, flush=True)


def sh(cmd, cwd=REPO, check=True, **kw):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, **kw)
    if check and r.returncode:
        raise RuntimeError('%s failed (%d): %s' % (' '.join(cmd[:3]), r.returncode, (r.stderr or r.stdout or '')[-300:]))
    return r


# ---------------------------------------------------------------- the queue (pure, tested)
def parse_queue(text):
    """QUEUE.jsonl -> [run dict]; a line that is not a run is skipped"""
    runs = []
    for ln in (text or '').splitlines():
        ln = ln.strip()
        if not ln:
            continue
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if isinstance(r, dict) and r.get('rid') and r.get('kit') and isinstance(r.get('shards'), dict):
            runs.append(r)
    return runs


def mine(runs, slot, finished):
    """[(run, label)] this slot still owes: given to it, not acked, not finished here, in queue order"""
    out = []
    for r in runs:
        acked = set(r.get('acked') or ())
        for label, who in sorted(r['shards'].items(), key=lambda kv: _label_key(kv[0])):
            if who == slot and label not in acked and (r['rid'], label) not in finished:
                out.append((r, label))
    return out


def _label_key(label):
    return (0, int(label), '') if str(label).isdigit() else (1, 0, str(label))


def open_work(runs):
    """True while any run in the queue has a shard not yet acked (whoever holds it)"""
    return any(set(r['shards']) - set(r.get('acked') or ()) for r in runs)


def can_finish(run, now, until):
    return now + 60 * float(run.get('timeout_min') or 120) + MARGIN_S <= until


def next_hours(runs):
    """the chained next run's hours, sized to the longest WAITING shard (unowned, unacked) by the lead's rule
    (STUDY-WORKER-SLOT, row t_261210100222e5668f): shard seconds + MARGIN_S + END_RESERVE_S + START_WINDOW_S, rounded
    up to the half hour, floored at 1, capped at MAX_HOURS. The longest shard a maximal run can still start wins;
    None when no shard waits or none fits even a maximal run - the caller then dispatches nothing. Pure."""
    waits = [60 * float(r.get('timeout_min') or 120) for r in runs
             for label, who in (r.get('shards') or {}).items()
             if who is None and label not in set(r.get('acked') or ())]
    fits = [w for w in waits if w + MARGIN_S + END_RESERVE_S + START_WINDOW_S <= MAX_HOURS * 3600]
    if not fits:
        return None
    need = max(fits) + MARGIN_S + END_RESERVE_S + START_WINDOW_S
    return max(1.0, math.ceil(need / 1800) / 2)


def census_line(runs):
    """CHAIN-CENSUS (row t_261218145109072be4): the waiting-shard census of a chain decline in one fixed-shape line, so a decline proves
    itself from the run log: waiting = shards unowned and unacked, longest_s = the longest of their timeouts in seconds ('-' when none
    waits), hours_ceil = what next_hours answered for this census ('-' for None). Same waiting rule as next_hours, which it does not touch. Pure."""
    waits = [60 * float(r.get('timeout_min') or 120) for r in runs
             for label, who in (r.get('shards') or {}).items()
             if who is None and label not in set(r.get('acked') or ())]
    hours = next_hours(runs)
    return 'chain decline census waiting=%d longest_s=%s hours_ceil=%s' % (
        len(waits), '%d' % max(waits) if waits else '-', '%g' % hours if hours is not None else '-')


def keep_outbox(outbox, runs):
    """the outbox entries {(rid, label): path} the lead has not acked yet (a run gone from the queue is acked whole)"""
    acked = {r['rid']: set(r.get('acked') or ()) for r in runs}
    return {k: p for k, p in outbox.items() if k[0] in acked and k[1] not in acked[k[0]]}


def wanted_candles(manifest, label):
    """{candle name: url} the shard needs: its own list when the kit gives per-shard lists, else every study candle"""
    urls = dict(manifest.get('study_candles') or {})
    own = (manifest.get('shard_candles') or {})
    if own:
        names = set(own.get(str(label)) or ())
        urls = {k: v for k, v in urls.items() if k in names}
    for s, c in (manifest.get('candles') or {}).items():
        if c and (manifest.get('urls') or {}).get(s):
            urls[c] = manifest['urls'][s]
    return urls


def study_env(study, label, n, out_dir, timeout_min):
    """the environment a shard runs with: the runner's, the kit's B4L_ keys, the study lane's own keys"""
    env = {k: v for k, v in os.environ.items() if not k.startswith(B4L_ENV) and k not in ('KIT_KEY', 'GH_TOKEN', 'GITHUB_TOKEN')}
    for k, v in (study.get('env') or {}).items():
        if str(k).startswith(B4L_ENV):
            env[str(k)] = str(v)
    env.update({'B4L_STUDY_SHARD': str(label), 'B4L_STUDY_SHARDS': str(n), 'B4L_STUDY_OUT': out_dir,
                'B4L_STUDY_TIMEOUT_MIN': str(timeout_min), 'PYTHONIOENCODING': 'utf-8', 'MPLBACKEND': 'Agg'})
    return env


# ---------------------------------------------------------------- git transport
class Git:
    """every git call of this process goes through one lock: the slots share one checkout"""

    def __init__(self, repo=REPO):
        self.repo, self.lock = repo, threading.Lock()

    def queue(self):
        with self.lock:
            sh(['git', 'fetch', '-q', '--depth', '1', 'origin', '+refs/heads/queue:refs/remotes/origin/queue'], cwd=self.repo)
            q = sh(['git', 'show', 'origin/queue:QUEUE.jsonl'], cwd=self.repo, check=False).stdout
            on = sh(['git', 'show', 'origin/queue:STUDY_ON'], cwd=self.repo, check=False).stdout.strip()
        return parse_queue(q), on == '1'

    def kit_files(self, sha, dest):
        """kit.enc and MANIFEST.json of commit sha into dest"""
        with self.lock:
            sh(['git', 'fetch', '-q', '--depth', '1', 'origin', sha], cwd=self.repo)
            for name in ('kit.enc', 'MANIFEST.json'):
                with open(os.path.join(dest, name), 'wb') as f:
                    f.write(subprocess.run(['git', 'show', '%s:%s' % (sha, name)], cwd=self.repo, capture_output=True,
                                           check=True).stdout)

    def push_outbox(self, slot, files):
        """one commit holding exactly {path in branch: local file}, force-pushed to res/<slot>"""
        with self.lock:
            idx = os.path.join(WORK, 'index-%s' % slot)
            env = dict(os.environ, GIT_INDEX_FILE=idx)
            if os.path.exists(idx):
                os.remove(idx)
            sh(['git', 'read-tree', '--empty'], cwd=self.repo, env=env)
            for path, local in sorted(files.items()):
                blob = sh(['git', 'hash-object', '-w', local], cwd=self.repo).stdout.strip()
                sh(['git', 'update-index', '--add', '--cacheinfo', '100644,%s,%s' % (blob, path)], cwd=self.repo, env=env)
            tree = sh(['git', 'write-tree'], cwd=self.repo, env=env).stdout.strip()
            cenv = dict(os.environ, GIT_AUTHOR_NAME='B4L Fleet', GIT_AUTHOR_EMAIL='fleet@b4l.invalid',
                        GIT_COMMITTER_NAME='B4L Fleet', GIT_COMMITTER_EMAIL='fleet@b4l.invalid')
            commit = sh(['git', 'commit-tree', tree, '-m', 'outbox %s' % slot], cwd=self.repo, env=cenv).stdout.strip()
            r = None
            for i in range(4):
                r = sh(['git', 'push', '-q', '--force', 'origin', '%s:refs/heads/res/%s' % (commit, slot)], cwd=self.repo,
                       check=False)
                if not r.returncode:
                    return commit
                time.sleep(5 * (i + 1))
            raise RuntimeError('push of res/%s failed: %s' % (slot, ((r.stderr if r else '') or '')[-200:]))


# ---------------------------------------------------------------- kits and candles (shared by the slots)
class Store:
    def __init__(self, git, key):
        self.git, self.key = git, key
        self.locks, self.guard = {}, threading.Lock()
        for d in ('kits', 'candles', 'shards', 'outbox'):
            os.makedirs(os.path.join(WORK, d), exist_ok=True)

    def _lock(self, name):
        with self.guard:
            return self.locks.setdefault(name, threading.Lock())

    def kit(self, sha):
        """the decrypted kit tree of commit sha and its manifest (decrypted once per runner)"""
        base = os.path.join(WORK, 'kits', sha)
        tree = os.path.join(base, 'tree')
        with self._lock('kit:' + sha):
            if not os.path.isdir(tree):
                os.makedirs(base, exist_ok=True)
                self.git.kit_files(sha, base)
                tar = os.path.join(base, 'kit.tar')
                decrypt(os.path.join(base, 'kit.enc'), tar, self.key)
                os.makedirs(tree + '.part', exist_ok=True)
                with tarfile.open(tar) as t:
                    t.extractall(tree + '.part')
                os.remove(tar)
                os.replace(tree + '.part', tree)
        with open(os.path.join(base, 'MANIFEST.json'), encoding='utf-8') as f:
            return tree, json.load(f)

    def candle(self, name, url):
        p = os.path.join(WORK, 'candles', name)
        with self._lock('candle:' + name):
            if not os.path.exists(p):
                self._evict()
                sh(['curl', '-sSfL', '--retry', '8', '--retry-delay', '15', '--retry-max-time', '300', url, '-o', p + '.part'],
                   cwd=WORK)
                os.replace(p + '.part', p)
            os.utime(p)
        return p

    def _evict(self):
        d = os.path.join(WORK, 'candles')
        files = sorted((os.path.getmtime(os.path.join(d, n)), os.path.join(d, n)) for n in os.listdir(d))
        total = sum(os.path.getsize(p) for _, p in files)
        while files and total > CANDLE_CAP:
            _, p = files.pop(0)
            total -= os.path.getsize(p)
            os.remove(p)


def decrypt(src, dst, key):
    sh(['openssl', 'enc', '-d', '-aes-256-cbc', '-pbkdf2', '-iter', '200000', '-in', src, '-out', dst, '-pass', 'env:KIT_KEY'],
       env=dict(os.environ, KIT_KEY=key))


def encrypt(src, dst, key):
    sh(['openssl', 'enc', '-aes-256-cbc', '-pbkdf2', '-iter', '200000', '-salt', '-in', src, '-out', dst, '-pass', 'env:KIT_KEY'],
       env=dict(os.environ, KIT_KEY=key))


def files_under(d):
    out = set()
    for dp, _dn, fn in os.walk(d):
        for n in fn:
            out.add(os.path.relpath(os.path.join(dp, n), d))
    return out


def run_shard(store, run, label):
    """run one shard to the end -> (path of its encrypted result, exit code)"""
    tree, manifest = store.kit(run['kit'])
    tag = hashlib.sha1(('%s/%s' % (run['rid'], label)).encode()).hexdigest()[:12]
    base = os.path.join(WORK, 'shards', tag)
    shutil.rmtree(base, ignore_errors=True)
    eng, out = os.path.join(base, 'engine'), os.path.join(base, 'out')
    shutil.copytree(tree, eng, symlinks=True)
    os.makedirs(os.path.join(out, 'files'))
    os.makedirs(os.path.join(eng, 'candles'), exist_ok=True)
    for name, url in sorted(wanted_candles(manifest, label).items()):
        dst = os.path.join(eng, 'candles', name)
        if os.path.exists(dst):
            os.remove(dst)
        os.link(store.candle(name, url), dst)
    with open(os.path.join(eng, 'study.json'), encoding='utf-8') as f:
        study = json.load(f)
    pre = files_under(os.path.join(eng, 'studies', 'out'))
    t_min = float(run.get('timeout_min') or 120)
    env = study_env(study, label, int(run.get('n') or len(run['shards'])), os.path.join(out, 'files'), int(t_min))
    with open(os.path.join(out, 'log.txt'), 'w', encoding='utf-8') as lf:
        try:
            rc = subprocess.run([sys.executable, study['script']] + [str(a) for a in study.get('args') or []], cwd=eng, env=env,
                                stdout=lf, stderr=subprocess.STDOUT, timeout=60 * t_min).returncode
        except subprocess.TimeoutExpired:
            lf.write('STUDY TIMEOUT after %d min\n' % t_min)
            rc = 124
    with open(os.path.join(out, 'exit.txt'), 'w') as f:
        f.write(str(rc))
    so = os.path.join(eng, 'studies', 'out')
    for rel in sorted(files_under(so) - pre):
        dst = os.path.join(out, 'studies_out', 'studies', 'out', rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(os.path.join(so, rel), dst)
    tar = os.path.join(base, 'out.tar')
    with tarfile.open(tar, 'w') as t:
        t.add(out, arcname='.')
    enc = os.path.join(WORK, 'outbox', '%s.enc' % tag)
    encrypt(tar, enc, store.key)
    shutil.rmtree(base, ignore_errors=True)
    return enc, rc


# ---------------------------------------------------------------- the slot loop
class Slot(threading.Thread):
    def __init__(self, sid, git, store, until, beat):
        super().__init__(daemon=True)
        self.sid, self.git, self.store, self.until, self.beat = sid, git, store, until, beat
        self.outbox, self.finished = {}, set()
        self.done = self.failed = 0
        self.doing, self.last_push, self.ending = '', 0.0, False
        self.busy_at = time.time()

    def push(self, runs):
        self.outbox = keep_outbox(self.outbox, runs) if runs is not None else self.outbox
        hb = os.path.join(WORK, 'hb-%s.json' % self.sid)
        with open(hb, 'w') as f:
            json.dump({'slot': self.sid, 'at': int(time.time()), 'until': int(self.until), 'ending': self.ending,
                       'doing': self.doing, 'done': self.done, 'failed': self.failed}, f)
        files = {'HEARTBEAT.json': hb}
        files.update({'out/%s/%s.enc' % k: p for k, p in self.outbox.items()})
        self.git.push_outbox(self.sid, files)
        self.last_push = time.time()

    def run(self):
        while True:
            now = time.time()
            try:
                runs, on = self.beat()
            except Exception as e:  # noqa: BLE001 - a failed read is retried; the slot never dies of it
                log(self.sid, 'queue read failed:', str(e)[:200])
                time.sleep(POLL_S)
                continue
            todo = [(r, lb) for r, lb in mine(runs, self.sid, self.finished) if can_finish(r, now, self.until)]
            if todo or open_work(runs):
                self.busy_at = now
            self.ending = now + MARGIN_S >= self.until or (not on and not todo) or now - self.busy_at >= IDLE_END_S
            if not todo:
                if self.ending or now - self.last_push >= BEAT_S:
                    self._safe_push(runs)
                if self.ending and not self.outbox:
                    return
                if now >= self.until:
                    return
                time.sleep(POLL_S)
                continue
            run, label = todo[0]
            self.doing = '%s/%s' % (run['rid'], label)
            self._safe_push(runs)
            t0 = time.time()
            try:
                enc, rc = run_shard(self.store, run, label)
                self.outbox[(run['rid'], label)] = enc
                self.done += 1
                self.failed += rc != 0
                log(self.sid, 'shard', self.doing, 'rc', rc, '%.0f s' % (time.time() - t0))
            except Exception as e:  # noqa: BLE001 - a broken shard is reported, the slot goes on
                self.failed += 1
                log(self.sid, 'shard', self.doing, 'FAILED', str(e)[:200])
            self.finished.add((run['rid'], label))
            self.doing = ''
            self._safe_push(None)

    def _safe_push(self, runs):
        try:
            self.push(runs)
        except Exception as e:  # noqa: BLE001
            log(self.sid, 'push failed:', str(e)[:200])


def chain(runner, inputs, runs, on):
    """runner 1 starts the next run of this workflow before this one ends (the job token may dispatch its own workflow),
    sized to the longest waiting shard (next_hours): a run nothing can start in its window dispatches nothing instead of
    re-dispatching the inherited hour every cycle while runners idle"""
    if str(runner) != '1' or not on:
        return False
    hours = next_hours(runs)
    if hours is None:
        log('chain: no waiting shard a fresh run can start in its window; dispatching nothing')
        log(census_line(runs))
        return False
    r = sh(['gh', 'workflow', 'run', 'study_workers.yml', '-R', os.environ.get('GITHUB_REPOSITORY', ''),
            '-f', 'runners=%s' % inputs['runners'], '-f', 'slots=%s' % inputs['slots'], '-f', 'hours=%s' % ('%g' % hours)],
           check=False)
    log('chain dispatch rc', r.returncode, (r.stderr or '')[-200:])
    return r.returncode == 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--runner', default='1')
    ap.add_argument('--runners', default='1')
    ap.add_argument('--slots', type=int, default=4)
    ap.add_argument('--hours', type=float, default=5.5)
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    key = os.environ.get('KIT_KEY', '')
    if not key:
        log('no KIT_KEY: nothing can run')
        return 1
    os.makedirs(WORK, exist_ok=True)
    start = time.time()
    until = start + a.hours * 3600 - END_RESERVE_S
    run_id = os.environ.get('GITHUB_RUN_ID', str(int(start)))
    git = Git()
    store = Store(git, key)
    cache = {'t': 0.0, 'v': ([], True)}
    guard = threading.Lock()

    def beat():
        with guard:
            if time.time() - cache['t'] >= POLL_S - 1:
                cache['v'], cache['t'] = git.queue(), time.time()
            return cache['v']

    slots = [Slot('%s-%s-%d' % (run_id, a.runner, k), git, store, until, beat) for k in range(1, a.slots + 1)]
    log('runner', a.runner, 'slots', [s.sid for s in slots], 'until', time.strftime('%H:%M:%SZ', time.gmtime(until)))
    for s in slots:
        s.start()
    chained = False
    inputs = {'runners': a.runners, 'slots': a.slots, 'hours': a.hours}
    while any(s.is_alive() for s in slots):
        time.sleep(20)
        if not chained and time.time() >= start + a.hours * 3600 - CHAIN_LEAD_S:
            _runs, _on = beat()
            chained = chain(a.runner, inputs, _runs, _on) or str(a.runner) != '1'
    log('runner', a.runner, 'done:', sum(s.done for s in slots), 'shards,', sum(s.failed for s in slots), 'failed')
    return 0


# ---------------------------------------------------------------- selftest (no network)
def selftest():
    q = '\n'.join([json.dumps({'rid': 'r1', 'kit': 'a' * 40, 'timeout_min': 30, 'n': 3,
                               'shards': {'0': 's1', '1': 's2', '2': 's1'}, 'acked': ['0']}),
                   'not json', json.dumps({'rid': 'r2'})])
    runs = parse_queue(q)
    assert [r['rid'] for r in runs] == ['r1'], runs
    assert [lb for _, lb in mine(runs, 's1', set())] == ['2'], 'acked 0 is skipped, 2 is owed'
    assert mine(runs, 's1', {('r1', '2')}) == [], 'a shard finished here is not run twice'
    assert can_finish(runs[0], 0, 30 * 60 + MARGIN_S) and not can_finish(runs[0], 1, 30 * 60 + MARGIN_S)
    box = {('r1', '0'): 'x', ('r1', '2'): 'y', ('gone', '0'): 'z'}
    assert keep_outbox(box, runs) == {('r1', '2'): 'y'}, 'acked and finished runs leave the outbox'
    man = {'study_candles': {'a.csv': 'u1', 'b.csv': 'u2'}, 'shard_candles': {'0': ['a.csv']}}
    assert wanted_candles(man, '0') == {'a.csv': 'u1'} and wanted_candles(man, '1') == {}
    assert wanted_candles({'study_candles': {'a.csv': 'u1'}}, '7') == {'a.csv': 'u1'}
    os.environ['B4L_LEAK'] = 'runner'
    env = study_env({'env': {'B4L_X': 1, 'PATH': 'bad'}}, '3', 9, '/o', 60)
    assert env['B4L_X'] == '1' and 'B4L_LEAK' not in env and env['B4L_STUDY_SHARD'] == '3' and env['PATH'] != 'bad'
    assert 'KIT_KEY' not in study_env({}, '0', 1, '/o', 1)
    assert open_work(runs) and not open_work([dict(runs[0], acked=['0', '1', '2'])]), 'all acked: no open work'
    # STUDY-WORKER-SLOT (row t_261210100222e5668f): the chained run sizes to the longest waiting shard
    r42 = [{'rid': 'r', 'kit': 'k', 'timeout_min': 42, 'shards': {'0': None, '1': 'slot-x'}, 'acked': []}]
    assert next_hours(r42) == 1.5, 'a 42-min waiting shard sizes the next run to 1.5 h (2520+600+300+900 -> ceil half hours), not the inherited hour'
    assert next_hours([dict(r42[0], shards={'0': 'slot-x', '1': 'slot-y'})]) is None, 'no waiting shard: dispatch nothing'
    assert next_hours([dict(r42[0], timeout_min=400, shards={'0': None, '1': None})]) is None, 'a shard no maximal run can start in its window: dispatch nothing'
    assert next_hours([dict(r42[0], timeout_min=30)]) == 1.0, 'a short waiting shard sizes to the 1 h floor'
    # CHAIN-CENSUS (row t_261218145109072be4): every decline names its waiting-shard census in one fixed-shape line
    assert census_line([dict(r42[0], shards={'0': 'slot-x', '1': 'slot-y'})]) == 'chain decline census waiting=0 longest_s=- hours_ceil=-', 'a drained queue: nothing waits'
    assert census_line([dict(r42[0], timeout_min=400, shards={'0': None, '1': 'slot-y'})]) == 'chain decline census waiting=1 longest_s=24000 hours_ceil=-', 'a 400-min shard waits and no maximal run can start it'
    print('study worker selftest: 16 of 16')
    return 0


if __name__ == '__main__':
    sys.exit(main())
