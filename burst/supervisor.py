#!/usr/bin/env python3
"""burst/supervisor.py - the SuperLeader burst on one runner.

Each agent has its own board identity (gitN). It takes its own open rows from the task board one at a time, builds each in
its own git worktree of this repository with the OpenCode CLI, checks it with the repository's tests, pushes a branch
burst/<row> and posts READY on the row. A lead reviews the branch and merges it to main.

The supervisor holds every token. The agent process gets only its model key (in its environment, never in a file of the
worktree). PUBLIC LOGS: counts, row ids, durations and model names only, never a token, a key, a brief or an answer.

    python3 burst/supervisor.py --runner 1 --agents 2 --model opencode-go/beam-contributor --hours 5.5
    python3 burst/supervisor.py --selftest
"""
import argparse
import json
import os
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CC = os.environ.get('B4L_CC_BASE', 'https://bull4life.com/cc')
OUT = os.path.join(ROOT, 'burst_out')
WORK = os.path.join(os.path.dirname(ROOT), 'burst_work')
IDLE_S = 20 * 60          # an agent with no open row for this long ends
AGENT_S = 60 * 60         # one agent turn on one row
TEST_S = 10 * 60
PER_RUNNER = 10           # agent numbers: runner r holds git(10(r-1)+1) ..
LOCK = threading.Lock()


def log(*a):
    with LOCK:
        print(time.strftime('%H:%M:%SZ', time.gmtime()), *a, flush=True)


def free_models(path=os.path.join(HERE, 'free_models.txt')):
    """THE MONEY GUARD: the only models an agent may run (each free on its provider's own price list)"""
    with open(path, encoding='utf-8') as f:
        return {ln.split('#')[0].strip() for ln in f if ln.split('#')[0].strip()}


def agent_numbers(runner, agents):
    base = (int(runner) - 1) * PER_RUNNER
    return [base + i for i in range(1, min(int(agents), PER_RUNNER) + 1)]


class Hub:
    def __init__(self, name, token, opener=None):
        self.name, self.token = name, token
        self.opener = opener or urllib.request.urlopen

    def call(self, path, payload=None):
        data = None if payload is None else json.dumps(payload).encode('utf-8')
        req = urllib.request.Request(CC + path, data=data, method='GET' if payload is None else 'POST',
                                     headers={'Authorization': 'Bearer ' + self.token, 'X-CC-Agent': self.name,
                                              'Content-Type': 'application/json', 'User-Agent': 'superleader-burst'})
        with self.opener(req, timeout=60) as r:
            body = r.read()
        return json.loads(body or b'{}')

    def rows(self):
        out = []
        for st in ('open', 'claimed'):
            q = urllib.parse.urlencode({'assignee': self.name, 'status': st})
            out += self.call('/api/v2/tasks?' + q).get('tasks') or []
        return out

    def row(self, rid):
        d = self.call('/api/v2/tasks/' + rid)
        return d.get('task') or d

    def note(self, rid, text):
        return self.call('/api/v2/tasks/%s/update' % rid, {'by': self.name, 'note': text})

    def claim(self, rid):
        return self.call('/api/v2/tasks/%s/claim' % rid, {'agent': self.name, 'by': self.name})

    def brief(self, rel):
        if not rel:
            return ''
        return self.call('/api/artifacts/read?rel=' + urllib.parse.quote(rel)).get('body') or ''


def notes_of(row):
    """the row's notes, oldest first: the board keeps them as events [{'by', 'at', 'data': {'note'}}]"""
    out = [{'by': e.get('by'), 'note': (e.get('data') or {}).get('note')} for e in row.get('events') or []
           if (e.get('data') or {}).get('note')]
    return out or list(row.get('notes') or [])


def waiting(row, name):
    """a row this agent should work now: no READY of its own after the newest FIX"""
    state = True
    for n in notes_of(row):
        text = str(n.get('note') or n.get('text') or '') if isinstance(n, dict) else str(n)
        who = n.get('by') if isinstance(n, dict) else ''
        if text.startswith('READY ') and who in (name, '', None):
            state = False
        elif text.startswith('FIX'):
            state = True
    return state


def sh(cmd, cwd=None, timeout=600, env=None):
    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)
    return p.returncode, (p.stdout or '') + (p.stderr or '')


def newest_fix(row):
    """the lead's newest FIX note on the row, or '' (a FIX sends the row back with what to change)"""
    fix = ''
    for n in notes_of(row):
        text = str(n.get('note') or n.get('text') or '') if isinstance(n, dict) else str(n)
        if text.startswith('FIX'):
            fix = text
        elif text.startswith('READY '):
            fix = ''
    return fix


def prompt_for(name, row, brief):
    with open(os.path.join(HERE, 'AGENT.md'), encoding='utf-8') as f:
        rules = f.read()
    fix = newest_fix(row)
    return (rules.replace('{name}', name) + '\n\n## Your row\n%s %s\n\n## Its brief\n%s\n' %
            (row.get('id'), row.get('title'), brief or '(no brief: the title is the whole task)') +
            ('\n## The lead sent it back: do this first\n%s\n' % fix if fix else ''))


def run_row(name, hub, row, model, key, until):
    rid = row['id']
    branch = 'burst/' + rid
    wt = os.path.join(WORK, rid)
    sh(['git', 'fetch', '-q', 'origin'], cwd=ROOT)
    sh(['git', 'worktree', 'remove', '--force', wt], cwd=ROOT)
    rc, out = sh(['git', 'worktree', 'add', '-q', '-B', branch, wt, 'origin/main'], cwd=ROOT)
    if rc:
        log(name, rid, 'worktree failed rc', rc)
        return 'error'
    with open(os.path.join(wt, '.git'), encoding='utf-8') as f:
        gitdir = f.read().split(':', 1)[1].strip()
    os.makedirs(os.path.join(gitdir, 'info'), exist_ok=True)
    with open(os.path.join(gitdir, 'info', 'exclude'), 'a', encoding='utf-8') as f:
        f.write('\nopencode.json\n.opencode/\n')
    cfg = {'$schema': 'https://opencode.ai/config.json', 'model': model, 'small_model': model,
           'provider': {model.split('/')[0]: {'options': {'apiKey': '{env:OC_KEY}'}}}}
    with open(os.path.join(wt, 'opencode.json'), 'w', encoding='utf-8') as f:
        json.dump(cfg, f)
    env = {'PATH': os.environ.get('PATH', ''), 'HOME': os.environ.get('HOME', ''), 'OC_KEY': key,
           'LANG': 'C.UTF-8', 'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': name + '@b4l.invalid',
           'GIT_COMMITTER_NAME': name, 'GIT_COMMITTER_EMAIL': name + '@b4l.invalid'}
    prompt = prompt_for(name, row, hub.brief(row.get('brief_rel')))
    t0 = time.time()
    budget = max(60, min(AGENT_S, until - time.time() - 300))
    try:
        rc, out = sh(['opencode', 'run', '--format', 'json', '--standalone', '--auto', '-m', model, prompt],
                     cwd=wt, timeout=budget, env=env)
    except subprocess.TimeoutExpired:
        rc, out = 124, ''
    took = int(time.time() - t0)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, '%s_%s.jsonl' % (name, rid)), 'w', encoding='utf-8') as f:
        f.write(out)
    sh(['git', 'add', '-A'], cwd=wt, env=dict(os.environ, **{k: v for k, v in env.items() if k.startswith('GIT_')}))
    sh(['git', 'commit', '-q', '-m', '%s: the agent left these changes uncommitted' % rid], cwd=wt,
       env=dict(os.environ, **{k: v for k, v in env.items() if k.startswith('GIT_')}))
    _, ahead = sh(['git', 'rev-list', '--count', 'origin/main..HEAD'], cwd=wt)
    ahead = int(ahead.strip() or 0) if ahead.strip().isdigit() else 0
    log(name, rid, 'agent rc', rc, 'in', took, 's,', ahead, 'commit(s)')
    if not ahead:
        hub.note(rid, 'BURST %s: no change after %d s (agent rc %s); the row stays open for the lead' % (name, took, rc))
        return 'nothing'
    trc, tout = sh([sys.executable, '-m', 'pytest', '-q', '-p', 'no:cacheprovider'], cwd=wt, timeout=TEST_S)
    tail = [ln for ln in tout.strip().splitlines() if ln.strip()][-1:] or ['no test output']
    _, sha = sh(['git', 'rev-parse', 'HEAD'], cwd=wt)
    prc, _ = sh(['git', 'push', '-q', '-f', 'origin', 'HEAD:refs/heads/' + branch], cwd=wt)
    if prc:
        hub.note(rid, 'BURST %s: the push of %s failed (rc %s)' % (name, branch, prc))
        return 'error'
    if trc == 0:
        hub.note(rid, 'SEEN: pytest on the branch: %s (agent %d s, model %s)' % (tail[0][:160], took, model))
        hub.note(rid, 'READY %s %s' % (branch, sha.strip()[:12]))
        return 'ready'
    hub.note(rid, 'BURST %s: %s pushed with RED tests: %s' % (name, branch, tail[0][:160]))
    return 'red'


BURST_ON_URL = 'https://raw.githubusercontent.com/%s/main/burst/BURST_ON' % os.environ.get('GITHUB_REPOSITORY',
                                                                                    'Bull4LifeOS/fleet')
_ON = {'t': 0.0, 'on': True}


def burst_on(read=None):
    """burst/BURST_ON on main, read at most every 10 min: a commit of 0 ends every worker within ~15 min (raw cache)"""
    with LOCK:
        if time.time() - _ON['t'] < 600:
            return _ON['on']
        _ON['t'] = time.time()
    try:
        if read:
            text = read()
        else:
            with urllib.request.urlopen(BURST_ON_URL + '?t=%d' % int(time.time()), timeout=20) as r:
                text = r.read().decode('utf-8', 'replace')
        on = text.strip() == '1'
    except Exception:  # noqa: BLE001 - an unreadable file keeps the last answer
        on = _ON['on']
    with LOCK:
        _ON['on'] = on
    return on


def agent_loop(n, model, key, token, until, stats):
    """WORKER LOOP (the admin 12-06 21:30Z: "the runner should stay alive and taking tasks non stop for 5.5hours just like
    the phones do"): claim the next row, work it, post the result, claim the next; an empty queue waits 60 s and asks
    again, never ends. It ends only at the job's time, on BURST_ON 0, or when the board refuses the seat (401/403).
    A row is tried at most twice per FIX the lead sends (a row that keeps failing never eats the seat)."""
    name = 'git%d' % n
    hub = Hub(name, token)
    tries = {}
    while time.time() < until - 600:
        if not burst_on():
            log(name, 'burst/BURST_ON is 0: ends')
            return
        try:
            todo = []
            for r in hub.rows():
                full = hub.row(r['id'])
                k = (r['id'], newest_fix(full))
                if tries.get(k, 0) < 2 and waiting(full, name):
                    todo.append((r, full, k))
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                log(name, 'board refused the seat (HTTP %s): ends' % e.code)
                return
            log(name, 'board answered HTTP %s: waits 60 s' % e.code)
            time.sleep(60)
            continue
        except Exception as e:  # noqa: BLE001 - a flaky link: wait and ask again
            log(name, 'board unreachable:', type(e).__name__)
            time.sleep(60)
            continue
        if not todo:
            time.sleep(60)
            continue
        row, full, k = todo[0]
        tries[k] = tries.get(k, 0) + 1
        try:
            if row.get('status') == 'open':
                hub.claim(row['id'])
            verdict = run_row(name, hub, full, model, key, until)   # the full row: its notes carry a FIX
        except Exception as e:  # noqa: BLE001 - one row's fault never ends the agent
            log(name, row['id'], 'error', type(e).__name__)
            verdict = 'error'
        with LOCK:
            stats.setdefault(name, {}).setdefault(verdict, 0)
            stats[name][verdict] += 1


def main(argv=None):
    ap = argparse.ArgumentParser(description='the SuperLeader burst on one runner')
    ap.add_argument('--runner', type=int, default=1)
    ap.add_argument('--agents', type=int, default=2)
    ap.add_argument('--model', default='opencode-go/beam-contributor')
    ap.add_argument('--hours', type=float, default=5.5)
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.model not in free_models():
        log('REFUSED: %s is not on burst/free_models.txt (the money guard)' % a.model)
        return 2
    secrets = {k: v for k, v in os.environ.items() if k.startswith(('OC_KEY_', 'HUB_GIT_')) and v}   # each named in the job
    keys = [secrets[k] for k in sorted(secrets) if k.startswith('OC_KEY_') and secrets[k]]
    if not keys:
        log('no OC_KEY_* secret: nothing to run')
        return 2
    until = time.time() + a.hours * 3600
    stats, threads = {}, []
    for i, n in enumerate(agent_numbers(a.runner, a.agents)):
        tok = secrets.get('HUB_GIT_%d' % n)
        if not tok:
            log('git%d has no HUB_GIT_%d secret: skipped' % (n, n))
            continue
        t = threading.Thread(target=agent_loop, args=(n, a.model, keys[i % len(keys)], tok, until, stats), daemon=True)
        t.start()
        threads.append(t)
        time.sleep(5)
    log('runner %d: %d agent(s) on %s until %s' % (a.runner, len(threads), a.model,
                                                  time.strftime('%H:%MZ', time.gmtime(until))))
    for t in threads:
        t.join()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump({'runner': a.runner, 'model': a.model, 'stats': stats}, f, indent=1)
    log('summary', json.dumps(stats))
    return 0


def selftest():
    assert agent_numbers(1, 2) == [1, 2] and agent_numbers(5, 10)[-1] == 50 and agent_numbers(2, 99) == list(range(11, 21))
    assert waiting({'notes': []}, 'git1')
    assert not waiting({'notes': [{'by': 'git1', 'note': 'READY burst/x abc'}]}, 'git1')
    assert waiting({'notes': [{'by': 'git1', 'note': 'READY burst/x abc'}, {'by': 'lead', 'note': 'FIX: a test'}]}, 'git1')
    assert 'opencode-go/beam-contributor' in free_models()
    p = prompt_for('git7', {'id': 't_1', 'title': 'T'}, 'B')
    assert 'git7' in p and '{name}' not in p and 't_1 T' in p and 'sent it back' not in p
    p = prompt_for('git7', {'id': 't_1', 'title': 'T', 'notes': [{'note': 'READY burst/t_1 abc'}, {'note': 'FIX: red'}]}, 'B')
    assert 'sent it back' in p and 'FIX: red' in p
    ev = {'events': [{'by': 'git1', 'data': {'note': 'READY burst/x abc'}}, {'by': 'engine', 'data': {'note': 'FIX: rebuild'}}]}
    assert waiting(ev, 'git1') and 'FIX: rebuild' in prompt_for('git1', dict(ev, id='t', title='T'), 'B')
    assert not waiting({'events': [{'by': 'git1', 'data': {'note': 'READY burst/x abc'}}]}, 'git1')
    _ON['t'] = 0.0
    assert burst_on(lambda: '0\n') is False and burst_on(lambda: '1') is False   # cached for 10 min
    _ON['t'] = 0.0
    assert burst_on(lambda: '1\n') is True
    _ON['t'] = 0.0

    def _boom():
        raise OSError('down')
    assert burst_on(_boom) is True                                                 # unreadable keeps the last answer
    print('burst supervisor selftest: 12 of 12')
    return 0


if __name__ == '__main__':
    sys.exit(main())
