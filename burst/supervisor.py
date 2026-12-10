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
STALL_S = 7 * 60          # HANG-COOL (engine 12-09): an agent turn with no new output this long is hung
HANG_COOL_S = 3 * 60 * 60 # a hung door cools this long (OpenCode's Go plan retried one 429 for 9.7 h on 11-30)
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


def run_agent(cmd, cwd, env, budget, stall=None):
    """HANG-COOL (engine 12-09): one agent turn with its output streamed. rc 124 past its budget, rc 125 after `stall`
    seconds with no new output; the output read so far is kept. 12-09 08:36-12:20Z the 50 burst seats burned 3600 s a row
    on a door stuck in a 429 retry (opencode-go/beam-contributor): the timeout read as 'no change', so no seat moved on."""
    stall = STALL_S if stall is None else stall
    p = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                         encoding='utf-8', errors='replace')
    buf, last = [], [time.time()]

    def _read():
        for line in p.stdout:
            buf.append(line)
            last[0] = time.time()
    t = threading.Thread(target=_read, daemon=True)
    t.start()
    t0 = time.time()
    while True:
        rc = p.poll()
        if rc is not None:
            break
        now = time.time()
        if now - t0 > budget or now - last[0] > stall:
            rc = 124 if now - t0 > budget else 125
            p.kill()
            try:
                p.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass
            break
        time.sleep(0.5)
    t.join(timeout=5)
    return rc, ''.join(buf)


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


def kit_text(path):
    """The SuperLeader kit preamble, or '' when the file is missing, unreadable or empty (then the prompt is unchanged)."""
    try:
        with open(path, encoding='utf-8') as f:
            return f.read().strip()
    except (OSError, ValueError):
        return ''


def prompt_for(name, row, brief, kit_path=os.path.join(HERE, 'KIT_PREAMBLE.txt')):
    with open(os.path.join(HERE, 'AGENT.md'), encoding='utf-8') as f:
        rules = f.read()
    kit = kit_text(kit_path)
    if kit:
        rules = kit + '\n\n' + rules
    fix = newest_fix(row)
    return (rules.replace('{name}', name) + '\n\n' + DELEGATE + '\n\n## Your row\n%s %s\n\n## Its brief\n%s\n' %
            (row.get('id'), row.get('title'), brief or '(no brief: the title is the whole task)') +
            ('\n## The lead sent it back: do this first\n%s\n' % fix if fix else ''))


# THE MODEL CHAIN (the admin 12-06 21:49Z: "we always use all our keys as fallbacks!!!!!! all off them!! not just 1"): every
# agent walks burst/model_chain.json in order (free models only, ranked by public score, Tinsel Alpha first), each model on
# every key of its provider; a door that refuses (429, quota, 401/403/404, 5xx, or no answer within DOOR_S) cools for
# COOL_S on this runner and the agent takes the next. Each entry must also be on free_models.txt (the money guard).
DOORS = {'openrouter': 'https://openrouter.ai/api/v1', 'google': 'https://generativelanguage.googleapis.com/v1beta/openai',
         'vercel': 'https://ai-gateway.vercel.sh/v1', 'nvidia': 'https://integrate.api.nvidia.com/v1',
         'nous': 'https://inference-api.nousresearch.com/v1', 'orca': 'https://api.orcarouter.ai/v1',
         'ifm': 'https://api.ifm.ai/v1'}
KEY_PREFIX = {'openrouter': 'OPENROUTER_', 'google': 'GEMINI_', 'vercel': 'VERCEL_', 'nvidia': 'NVIDIA_', 'nous': 'NOUS_',
              'orca': 'ORCA_', 'ifm': 'IFM_', 'opencode-go': 'OC_KEY_A'}
SECRET_PREFIXES = tuple(KEY_PREFIX.values()) + ('HUB_GIT_',)
DOOR_S, COOL_S, ATTEMPTS = 150, 900, 6
REFUSED = ('429', 'rate limit', 'rate_limit', 'quota', 'unauthorized', '401', '403', '404', 'not found', '502', '503',
           'overloaded', 'insufficient', 'payment required', '402')
COOL = {}


def load_chain(path=os.path.join(HERE, 'model_chain.json')):
    """the ordered model chain: ['provider/model', ...] (a missing file: [])"""
    try:
        with open(path, encoding='utf-8') as f:
            return [str(x) for x in json.load(f).get('chain') or []]
    except (OSError, ValueError):
        return []


def chain_for(chain, secrets, allowed):
    """[(full, provider, model, [key values])] of the chain entries on the free list whose provider has a key here"""
    out = []
    for full in chain:
        prov, _, model = full.partition('/')
        if full not in allowed or prov not in KEY_PREFIX or not model:
            continue
        keys = [secrets[k] for k in sorted(secrets) if k.startswith(KEY_PREFIX[prov]) and secrets[k]]
        if keys:
            out.append((full, prov, model, keys))
    return out


CONTEXT7 = {'type': 'remote', 'url': 'https://mcp.context7.com/mcp', 'enabled': True}   # current library docs, no key


# STRONG-HARNESS-FINISH (12-10): the same reader and checker the desktop seats and phones run with
SUBAGENTS = {
    'reader': {'description': 'Read only: finds the files, callers, facts and numbers a row needs and answers with file:line '
                              'evidence. Never edits, writes or runs a command that changes anything.',
               'mode': 'subagent', 'tools': {'write': False, 'edit': False, 'patch': False, 'bash': False}},
    'checker': {'description': "Runs the row's own checks (its tests, the file's selftest) and reports each pass or fail with its "
                               'numbers. Never edits a file.',
                'mode': 'subagent', 'tools': {'write': False, 'edit': False, 'patch': False}},
}
SUB_CONFIG = {'permission': {'task': 'allow', 'subagent': 'allow'}, 'agent': SUBAGENTS}    # both names OpenCode has used
DELEGATE = 'Hand file reads and checks to the reader and checker sub-agents (the task tool); you keep every edit and every decision.'
OC_DB = os.path.join(os.path.expanduser('~'), '.local', 'share', 'opencode', 'opencode.db')


def session_counts(db=OC_DB):
    """{'provider/model': [sessions, child sessions]} of this runner's OpenCode store, read-only; {} when there is none"""
    import sqlite3
    out = {}
    if not os.path.exists(db):
        return out
    try:
        con = sqlite3.connect('file:' + db.replace('\\', '/') + '?mode=ro', uri=True, timeout=5)
        try:
            for model, parent in con.execute('select model, parent_id from session_v2'):
                try:
                    m = json.loads(model)
                    key = '%s/%s' % (m['providerID'], m['id'])
                except (TypeError, ValueError, KeyError):
                    key = '?'
                got = out.setdefault(key, [0, 0])
                got[0] += 1
                got[1] += 1 if parent else 0
        finally:
            con.close()
    except sqlite3.Error:
        return {}
    return out


def oc_config(prov, model):
    """(opencode.json, the -m model id) for one door: the Go plan through its own provider, every other door as an
    OpenAI-compatible provider of its own name (x-<provider>), its key read from OC_KEY"""
    if prov == 'opencode-go':
        full = 'opencode-go/' + model
        return ({'$schema': 'https://opencode.ai/config.json', 'model': full, 'small_model': full, 'mcp': {'context7': CONTEXT7},
                 'provider': {'opencode-go': {'options': {'apiKey': '{env:OC_KEY}'}}}, **SUB_CONFIG}, full)
    pid = 'x-' + prov
    full = pid + '/' + model
    return ({'$schema': 'https://opencode.ai/config.json', 'model': full, 'small_model': full, 'mcp': {'context7': CONTEXT7}, **SUB_CONFIG,
             'provider': {pid: {'npm': '@ai-sdk/openai-compatible', 'name': pid,   # a built-in's name (openrouter) clashes: no route
                                'options': {'baseURL': DOORS[prov], 'apiKey': '{env:OC_KEY}'},
                                'models': {model: {'name': model}}}}}, full)


def door_failed(rc, out, took):
    """True when the door, not the model, failed: a refusal word in the output, or a non-zero exit within DOOR_S"""
    low = (out or '').lower()
    if rc in (124, 125):        # HANG-COOL: a turn cut at its budget or its stall, with no change, is the door's fault
        return True
    return rc != 0 and (took < DOOR_S or any(w in low for w in REFUSED))


def attempts(entries, offset, now=None):
    """the (full, prov, model, key index, key) order for one row: each entry's keys from this agent's offset, cooled pairs
    left out, at most ATTEMPTS"""
    now = time.time() if now is None else now
    out = []
    for full, prov, model, keys in entries:
        for j in range(len(keys)):
            i = (offset + j) % len(keys)
            if COOL.get((full, i), 0) > now:
                continue
            out.append((full, prov, model, i, keys[i]))
            if len(out) >= ATTEMPTS:
                return out
    return out


def skills_loaded(out):
    """The skills a run really loaded, read from opencode's JSON events: the log's proof that the kit reached it."""
    names = []
    for line in out.splitlines():
        if '"tool":"skill"' not in line:
            continue
        try:
            inp = json.loads(line)['part']['state']['input']
            name = inp.get('id') or inp.get('name')
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
        if name and name not in names:
            names.append(name)
    return names


def run_row(name, hub, row, entries, offset, until):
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
    prompt = prompt_for(name, row, hub.brief(row.get('brief_rel')))
    genv = {'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': name + '@b4l.invalid', 'GIT_COMMITTER_NAME': name,
            'GIT_COMMITTER_EMAIL': name + '@b4l.invalid'}
    env = dict({'PATH': os.environ.get('PATH', ''), 'HOME': os.environ.get('HOME', ''), 'LANG': 'C.UTF-8'}, **genv)
    rc, out, took, model, tried = 1, '', 0, '', []
    for full, prov, mname, i, key in attempts(entries, offset):
        cfg, model = oc_config(prov, mname)
        with open(os.path.join(wt, 'opencode.json'), 'w', encoding='utf-8') as f:
            json.dump(cfg, f)
        budget = max(60, min(AGENT_S, until - time.time() - 300))
        t0 = time.time()
        rc, out = run_agent(['opencode', 'run', '--format', 'json', '--standalone', '--auto', '-m', model, prompt],
                            cwd=wt, env=dict(env, OC_KEY=key), budget=budget)
        took = int(time.time() - t0)
        tried.append('%s#%d rc %s %ds' % (full, i + 1, rc, took))
        _, n_ahead = sh(['git', 'rev-list', '--count', 'origin/main..HEAD'], cwd=wt)
        _, dirty = sh(['git', 'status', '--porcelain', '--', '.', ':!opencode.json'], cwd=wt)
        if (n_ahead.strip() not in ('', '0')) or dirty.strip() or not door_failed(rc, out, took):
            break
        with LOCK:
            COOL[(full, i)] = time.time() + (HANG_COOL_S if rc in (124, 125) else COOL_S)                  # this door refused: the next one, and no agent here for COOL_S
        log(name, rid, 'door refused:', full, 'key', i + 1, 'rc', rc, 'in', took, 's: the next door')
    else:
        if not tried:
            hub.note(rid, 'BURST %s: every door of the chain is cooling on this runner; the row waits' % name)
            return 'cooling'
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, '%s_%s.jsonl' % (name, rid)), 'w', encoding='utf-8') as f:
        f.write(out)
    sh(['git', 'add', '-A', '--', '.', ':!opencode.json'], cwd=wt, env=dict(os.environ, **genv))
    sh(['git', 'commit', '-q', '-m', '%s: the agent left these changes uncommitted' % rid], cwd=wt, env=dict(os.environ, **genv))
    _, ahead = sh(['git', 'rev-list', '--count', 'origin/main..HEAD'], cwd=wt)
    ahead = int(ahead.strip() or 0) if ahead.strip().isdigit() else 0
    log(name, rid, 'agent rc', rc, 'in', took, 's,', ahead, 'commit(s)')
    log(name, rid, 'skills loaded:', ', '.join(skills_loaded(out)) or 'none')
    if not ahead:
        hub.note(rid, 'BURST %s: no change after %d s (agent rc %s; doors tried: %s); the row stays open for the lead'
                 % (name, took, rc, ', '.join(tried)[:400]))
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


def agent_loop(n, entries, token, until, stats):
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
            verdict = run_row(name, hub, full, entries, n, until)   # the full row: its notes carry a FIX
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
    allowed = free_models()
    secrets = {k: v for k, v in os.environ.items() if k.startswith(SECRET_PREFIXES) and v}   # each named in the job
    chain = load_chain() or [a.model]
    entries = chain_for(chain, secrets, allowed)
    skipped = [c for c in chain if c not in allowed]
    if skipped:
        log('REFUSED (not on burst/free_models.txt, the money guard): %s' % ', '.join(skipped))
    if not entries:
        log('no chain entry is both free-listed and keyed here: nothing to run')
        return 2
    log('chain: %s' % ' > '.join('%s (%d keys)' % (e[0], len(e[3])) for e in entries))
    until = time.time() + a.hours * 3600
    stats, threads = {}, []
    for i, n in enumerate(agent_numbers(a.runner, a.agents)):
        tok = secrets.get('HUB_GIT_%d' % n)
        if not tok:
            log('git%d has no HUB_GIT_%d secret: skipped' % (n, n))
            continue
        t = threading.Thread(target=agent_loop, args=(n, entries, tok, until, stats), daemon=True)
        t.start()
        threads.append(t)
        time.sleep(5)
    log('runner %d: %d agent(s) on the chain from %s until %s' % (a.runner, len(threads), entries[0][0],
                                                  time.strftime('%H:%MZ', time.gmtime(until))))
    for t in threads:
        t.join()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8') as f:
        json.dump({'runner': a.runner, 'chain': [e[0] for e in entries], 'stats': stats, 'subagents': session_counts()}, f, indent=1)
    log('summary', json.dumps(stats))
    log('sessions [all, child] by model', json.dumps(session_counts()))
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
    # the chain: only free-listed, keyed entries, in order; the Go plan keeps its provider; a door's refusal moves on
    sec = {'OPENROUTER_1': 'a', 'OPENROUTER_2': 'b', 'OC_KEY_A1': 'c', 'NOUS_1': ''}
    ents = chain_for(['nous/stealth/tinsel-alpha', 'openrouter/stealth/tinsel-alpha', 'openrouter/paid/model',
                      'opencode-go/beam-contributor'], sec,
                     {'nous/stealth/tinsel-alpha', 'openrouter/stealth/tinsel-alpha', 'opencode-go/beam-contributor'})
    assert [e[0] for e in ents] == ['openrouter/stealth/tinsel-alpha', 'opencode-go/beam-contributor'], ents   # no Nous key, paid out
    assert ents[0][3] == ['a', 'b']
    cfg, mid = oc_config('openrouter', 'stealth/tinsel-alpha')
    assert mid == 'x-openrouter/stealth/tinsel-alpha' and cfg['provider']['x-openrouter']['options']['baseURL'] == DOORS['openrouter']
    assert 'stealth/tinsel-alpha' in cfg['provider']['x-openrouter']['models'] and '{env:OC_KEY}' in json.dumps(cfg)
    assert oc_config('opencode-go', 'beam-contributor')[1] == 'opencode-go/beam-contributor'
    for p in ('opencode-go', next(iter(DOORS))):      # sub-agents on every door: the task tool allowed, a reader and a checker
        c = oc_config(p, 'm')[0]
        assert c['permission']['task'] == 'allow' and sorted(c['agent']) == ['checker', 'reader']
        assert all(a['mode'] == 'subagent' and a['tools']['edit'] is False for a in c['agent'].values())
    assert DELEGATE in prompt_for('git1', {'id': 'r1', 'title': 't', 'notes': []}, 'b')
    import sqlite3
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        db = os.path.join(d, 'opencode.db')
        assert session_counts(db) == {}                  # no store yet: nothing, never a crash
        con = sqlite3.connect(db)
        con.execute('create table session_v2 (id text, parent_id text, model text)')
        m = '{"providerID":"opencode-go","id":"muse"}'
        con.executemany('insert into session_v2 values (?,?,?)', [('a', None, m), ('b', 'a', m), ('c', None, None)])
        con.commit()
        con.close()
        assert session_counts(db) == {'opencode-go/muse': [2, 1], '?': [1, 0]}, session_counts(db)
    assert door_failed(1, 'Error: 429 Too Many Requests', 400) and door_failed(1, '', 20) and not door_failed(0, '', 20)
    assert not door_failed(1, 'the tests failed', 900)
    assert door_failed(124, '', 3600) and door_failed(125, '', 420)            # HANG-COOL: a cut turn is the door's fault
    rc, out = run_agent([sys.executable, '-c', 'import time; print("a", flush=True); time.sleep(30)'], None, None, 60, stall=2)
    assert rc == 125 and 'a' in out, (rc, out)                                      # silent 2 s: cut as hung, output kept
    rc, out = run_agent([sys.executable, '-c', 'print("done")'], None, None, 60, stall=5)
    assert rc == 0 and 'done' in out, (rc, out)
    COOL.clear()
    order = attempts(ents, 1, now=100.0)
    assert [(o[0], o[3]) for o in order] == [('openrouter/stealth/tinsel-alpha', 1), ('openrouter/stealth/tinsel-alpha', 0),
                                             ('opencode-go/beam-contributor', 0)], order
    COOL[('openrouter/stealth/tinsel-alpha', 1)] = 200.0
    assert attempts(ents, 1, now=100.0)[0][3] == 0 and attempts(ents, 1, now=300.0)[0][3] == 1
    COOL.clear()
    ev = '{"type":"tool_use","part":{"type":"tool","tool":"skill","state":{"input":{"id":"ponytail"}}}}'
    assert all(oc_config(p, 'm')[0]['mcp']['context7'] == CONTEXT7 for p in ('opencode-go', next(iter(DOORS))))   # library docs, both door kinds
    assert skills_loaded(ev + '\n' + ev + '\n{"tool":"skill" cut\ntext') == ['ponytail'] and skills_loaded('') == []
    print('burst supervisor selftest: 17 of 17')
    return 0


if __name__ == '__main__':
    sys.exit(main())
