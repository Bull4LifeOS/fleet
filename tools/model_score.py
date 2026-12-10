#!/usr/bin/env python3
"""model_score.py - a code-checked score for a free model before it has a record of ours (engine, 2026-11-04).

The admin 11-04: a fresh stealth model (Crouton Alpha) should be reviewed, scored, and given work if it is worth it. The
router ranks a model with no record of ours "tried last", and roster_top5 calls it weak, so a new model could never earn
a record. This gives it one: six small tasks (pinball loss, Kupiec POF, a rolling-mean fix, EWMA volatility, max drawdown,
a block-bootstrap p), each answer run against a test in a fresh process, pass or fail decided by code only.

    python tools/model_score.py run provider:KEY_NAME:model [...]   score each model, one line per task, appended to the record
    python tools/model_score.py report                              per model: tasks, passed, rate, median seconds
    python tools/model_score.py --selftest
Record: ~/B4L/agents/engine/model_score.jsonl. Keys by NAME from the vault, never printed.
"""
import json
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECORD = os.path.expanduser('~/B4L/agents/engine/model_score.jsonl')
sys.path.insert(0, os.path.join(ROOT, 'tools'))

sys.path.insert(0, os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane'))
import room_pool as P  # noqa: E402
BASES = P.BASE

TASKS = [
    ('pinball', 'Write a Python function pinball(y, q, tau) that returns the mean pinball (quantile) loss of predictions q for '
                'observations y (two equal-length lists of floats) at quantile level tau in (0,1). Only the standard library.',
     '''
import random
random.seed(1)
for _ in range(50):
    n = random.randint(1, 30); tau = random.random()
    y = [random.gauss(0, 1) for _ in range(n)]; q = [random.gauss(0, 1) for _ in range(n)]
    ref = sum((tau * (a - b) if a >= b else (tau - 1) * (a - b)) for a, b in zip(y, q)) / n
    assert abs(pinball(y, q, tau) - ref) < 1e-9
print("PASS")
'''),
    ('kupiec', 'Write a Python function kupiec_pof(n, x, p) returning the Kupiec proportion-of-failures likelihood-ratio '
               'statistic LR_POF for n observations with x exceptions at expected exception rate p. Handle x == 0 and x == n '
               '(use the limit 0*log(0) = 0). Only the standard library.',
     '''
import math
def ref(n, x, p):
    def xl(a, b): return 0.0 if a == 0 else a * math.log(b)
    ph = x / n
    return -2 * ((xl(n - x, 1 - p) + xl(x, p)) - (xl(n - x, 1 - ph) + xl(x, ph)))
for n, x, p in [(250, 5, 0.01), (250, 0, 0.01), (100, 100, 0.05), (500, 30, 0.05), (1000, 12, 0.01), (20, 3, 0.1)]:
    assert abs(kupiec_pof(n, x, p) - ref(n, x, p)) < 1e-6, (n, x, p, kupiec_pof(n, x, p), ref(n, x, p))
print("PASS")
'''),
    ('rollfix', 'This function should return the rolling mean of the last w values for every index i >= w-1 (a list of '
                'len(xs)-w+1 floats), but it is wrong. Return the fixed function, same name.\n\n'
                'def roll_mean(xs, w):\n    out = []\n    s = sum(xs[:w])\n    for i in range(w, len(xs)):\n'
                '        out.append(s / w)\n        s += xs[i] - xs[i - w + 1]\n    return out\n',
     '''
import random
random.seed(2)
for _ in range(60):
    n = random.randint(1, 40); w = random.randint(1, n)
    xs = [random.uniform(-5, 5) for _ in range(n)]
    ref = [sum(xs[i - w + 1:i + 1]) / w for i in range(w - 1, n)]
    got = roll_mean(xs, w)
    assert len(got) == len(ref) and all(abs(a - b) < 1e-9 for a, b in zip(got, ref)), (n, w)
print("PASS")
'''),
    ('ewma_vol', 'Write a Python function ewma_vol(returns, lam) returning the list of RiskMetrics EWMA volatilities: '
                 's2[0] = returns[0]**2, s2[t] = lam*s2[t-1] + (1-lam)*returns[t]**2, and the result is [sqrt(v) for v in s2]. '
                 'Only the standard library.',
     '''
import random, math
random.seed(3)
for _ in range(30):
    r = [random.gauss(0, 0.02) for _ in range(random.randint(1, 50))]; lam = random.uniform(0.8, 0.99)
    s = [r[0] ** 2]
    for x in r[1:]: s.append(lam * s[-1] + (1 - lam) * x * x)
    ref = [math.sqrt(v) for v in s]; got = ewma_vol(r, lam)
    assert len(got) == len(ref) and all(abs(a - b) < 1e-12 for a, b in zip(got, ref))
print("PASS")
'''),
    ('drawdown', 'Write a Python function max_drawdown(equity) returning the largest peak-to-trough fall as a fraction of the '
                 'peak (a float in [0, 1]; 0.0 for an empty or never-falling list). equity is a list of positive floats.',
     '''
import random
random.seed(4)
assert max_drawdown([]) == 0.0 and max_drawdown([1, 2, 3]) == 0.0
for _ in range(60):
    e = [100.0]
    for _ in range(random.randint(0, 60)): e.append(e[-1] * (1 + random.gauss(0, 0.05)))
    pk, dd = e[0], 0.0
    for v in e:
        pk = max(pk, v); dd = max(dd, (pk - v) / pk)
    assert abs(max_drawdown(e) - dd) < 1e-12
print("PASS")
'''),
    ('blockboot', 'Write a Python function block_boot_mean_p(diffs, block, reps, seed) for a one-sided moving-block bootstrap '
                  'test that the mean of diffs is above 0: centre diffs on their mean, draw reps resamples of len(diffs) made '
                  'of blocks of length block starting at uniform random positions in [0, len(diffs)-block] (truncate the last '
                  'block), using random.Random(seed); return the fraction of resample means that are >= the observed mean '
                  '(of the uncentred diffs). Only the standard library.',
     '''
import random
g = random.Random(9)
d = [0.5 + g.gauss(0, 1) for _ in range(40)]
p = block_boot_mean_p(d, 4, 2000, 7)
assert 0.0 <= p <= 0.05, p
h = random.Random(10)
z = [h.gauss(0, 1) for i in range(40)]
z = [x - sum(z) / len(z) for x in z]
q = block_boot_mean_p(z, 4, 2000, 7)
assert 0.3 <= q <= 0.7, q
print("PASS")
'''),
]


# MODEL-SCORES (c) (engine_helper 12-04, row t_261204135628b5fb92): OpenCode's old free door answers a raw API call to a stealth
# model with HTTP 429 FreeUsageLimitError ("Free models work in OpenCode"), keyless or with the public bearer, but the OpenCode
# CLIENT reaches it: `opencode run -m opencode/seaglass-alpha-free` answered OK in 14 s (12-04 14:00Z). This door scores such a
# model with the client and no key. It is a MEASURING door only: the old free door is never a seat's route (OLD-GATE-PURGE, the
# admin 11-16 and 11-24, tools/model_census.py:58), so a score from here never makes a model routable.
CLIENT = 'opencode-client'
CLIENT_SYSTEM = 'You write correct Python. Answer with one ```python code block and nothing else.\n\n'
CLIENT_MESSAGE = ('The attached file task.txt holds one task. Do it. Use no tool, ask no question, and reply with the python code '
                  'block only.')
ANSI = re.compile(r'\x1b\[[0-9;?]*[A-Za-z]')


def client_text(raw):
    """the model's answer out of the client's printout: no colour codes, no '> build · <model>' header line"""
    lines = [ln for ln in ANSI.sub('', raw or '').replace('\r', '').split('\n')]
    lines = [ln for ln in lines if not re.match(r'^\s*>\s*\w+\s*[\u00b7.]\s*\S+\s*$', ln)]
    return '\n'.join(lines).strip()


def ask_client(model, prompt, timeout=240, run_fn=None):
    """one task through the OpenCode client -> (text, secs, usage); a non-zero exit or an empty answer raises (a failed call is
    no verdict on the model: score() records it as 'call failed' and pass_rates skips it)"""
    import shutil
    exe = shutil.which('opencode') or 'opencode'
    d = tempfile.mkdtemp(prefix='ocscore_')
    # the task goes in an attached FILE: on Windows the opencode shim is a .cmd and cmd.exe cuts an argument at its first newline,
    # so a multi-line message arrived as its first line only and the model answered 'Hello, world' / 'no task provided' (12-04: six
    # false fails on seaglass-alpha-free). No 'plan' agent either: it asks the user a question a scripted run cannot answer.
    path = os.path.join(d, 'task.txt')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(CLIENT_SYSTEM + prompt)
    cmd = [exe, 'run', '-m', 'opencode/' + str(model), '--archived', '--title', 'model_score', '-f', path, CLIENT_MESSAGE]
    t0 = time.time()
    try:
        r = (run_fn or subprocess.run)(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout, cwd=d)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    text = client_text(r.stdout)
    if r.returncode != 0 or not text:
        raise RuntimeError('opencode run exit %s: %s' % (r.returncode, (ANSI.sub('', r.stderr or r.stdout or 'no output')).strip()[-120:]))
    return text, time.time() - t0, {}


def ask(prov, model, keyname, prompt, timeout=120):
    if prov == CLIENT:
        return ask_client(model, prompt, max(timeout, 240))
    import vault_keys as V
    base = BASES[prov]
    key = V.key(V.load_names_map().get(keyname, keyname)) or ''
    head = {'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.5.0'}
    if prov == 'opencode' and str(model).startswith('opencode-go/'):   # SCORE-SWEEP: the Go plan's own door, as room_pool's probe
        base, model = P.GO_BASE, model.split('/', 1)[1]
        head['x-opencode-session'] = 'ses_score%d' % int(time.time())
    body = {'model': model, 'max_tokens': 4000, 'messages': [
        {'role': 'system', 'content': 'You write correct Python. Answer with one ```python code block and nothing else.'},
        {'role': 'user', 'content': prompt}]}
    if prov == 'nous':
        body['tags'] = P.NOUS_TAGS                       # SCORE-SWEEP: the Nous API refuses a call without its tags
    # a User-Agent as room_pool sends: OpenCode answers Python's default agent with 403 (11-04, read as a key fault before)
    req = urllib.request.Request(base + '/chat/completions', json.dumps(body).encode(), head)
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.loads(r.read())
    return (d['choices'][0]['message'].get('content') or ''), time.time() - t0, d.get('usage') or {}


def code_of(text):
    m = re.findall(r'```(?:python)?\s*\n(.*?)```', text, re.S)
    return max(m, key=len) if m else text


def run(code, test):
    import shutil                                       # the scratch dir's rm; ask_client imports it the same way
    d = tempfile.mkdtemp(prefix='crouton_')
    try:
        p = os.path.join(d, 't.py')
        open(p, 'w', encoding='utf-8').write(code + '\n\n' + test)
        try:
            r = subprocess.run([sys.executable, '-I', p], capture_output=True, text=True, timeout=60, cwd=d)
        except subprocess.TimeoutExpired:
            return False, 'timeout'
        ok = r.returncode == 0 and 'PASS' in r.stdout     # AUDIT-FIX 2 (12-03): a script that printed PASS and then raised
        return ok, '' if ok else (r.stderr or r.stdout).strip().splitlines()[-1:]   # exited 1, and no exit code may be a pass
    finally:
        shutil.rmtree(d, ignore_errors=True)          # FIX (forge, row t_2612050131062b908c): 563 crouton_ dirs leaked, one a call


def score(who, ask_fn=None, record=RECORD):
    """who: [(provider, keyname, model)]; one row a task, appended to the record; returns the rows"""
    out = []
    for prov, keyname, model in who:
        for name, prompt, test in TASKS:
            try:
                text, secs, use = (ask_fn or ask)(prov, model, keyname, prompt)
                ok, why = run(code_of(text), test)
            except Exception as e:                       # noqa: BLE001
                ok, why, secs, use = False, 'call failed: %s %s' % (type(e).__name__, str(e)[:80]), 0, {}
            out.append({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'model': model, 'provider': prov,
                        'task': name, 'pass': bool(ok), 'secs': round(secs, 1), 'out_tokens': use.get('completion_tokens'),
                        'why': str(why)[:160]})
    with open(record, 'a', encoding='utf-8') as f:
        for r in out:
            f.write(json.dumps(r) + '\n')
    return out


def pass_rates(record=RECORD):
    """{(provider, model): (tasks, passed)} over the record's newest run of each task (a rerun replaces the old row)"""
    last = {}
    try:
        for line in open(record, encoding='utf-8'):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if str(r.get('why') or '').startswith('call failed'):
                continue        # a 429, a timeout or a refusal is no verdict on the model: it never replaces an answer (11-04)
            last[(r.get('provider'), r.get('model'), r.get('task'))] = bool(r.get('pass'))
    except OSError:
        return {}
    out = {}
    for (p, m, _t), ok in last.items():
        n, k = out.get((p, m), (0, 0))
        out[(p, m)] = (n + 1, k + int(ok))
    return out


# SCORE-SWEEP (engine 11-29 ~11:3x AM local; the admin: "i noticed somthing on live,, most of the models have no score ?").
# Measured: the live model table's 86 rows carried StealthMark (an outside catalog) on 34, the router's own per-kind rank on 24,
# and this file's code-checked score on 10 models - it ran only when a lead typed `run`. `sweep` scores every free chat model
# the census serves (router.json, written hourly by router_build with model_scout inside) that the record holds no verdict for,
# one model at a time on its first key NAME, until --minutes is spent; a model whose last try failed (a 429, a dead door) rests
# a day. A job runs it, so a model the scout finds is scored within hours.
CENSUS = os.path.expanduser('~/B4L/agents/engine/router_home/census/router.json')
SWEEP_CLASSES = ('free', 'stealth', 'preview', 'go-free')
SWEEP_REST_S = 24 * 3600


def last_tries(record=RECORD):
    """{(provider, model): unix time of its newest row, a failed call included}"""
    import calendar
    out = {}
    try:
        for line in open(record, encoding='utf-8'):
            try:
                r = json.loads(line)
                t = calendar.timegm(time.strptime(str(r.get('at'))[:19], '%Y-%m-%dT%H:%M:%S'))
            except (ValueError, TypeError):
                continue
            k = (r.get('provider'), r.get('model'))
            out[k] = max(out.get(k, 0), t)
    except OSError:
        pass
    return out


def _num(x):
    """a StealthMark value as a number, 0 when it is none or not a number (SCORE-SWEEP-2, CODEX-VERIFY :234: "50" crashed)"""
    try:
        v = float(x)
    except (TypeError, ValueError, OverflowError):      # CODEX-VERIFY :233: a JSON integer like 10**400 overflows
        return 0.0
    return v if math.isfinite(v) else 0.0               # CODEX-VERIFY :243: NaN broke the strongest-first order


def sweep_targets(census, rates, tries, now):
    """[(provider, keyname, model)] of the census's free chat models with no verdict in the record and no try in the last day,
    strongest StealthMark first, then the census order (pure)"""
    out, seen = [], set()
    rows = sorted(enumerate((census or {}).get('models') or []),
                  key=lambda im: (-_num(im[1].get('stealthmark')), im[0]))
    for _i, m in rows:
        prov, model = str(m.get('provider') or ''), str(m.get('model') or '')
        if m.get('class') not in SWEEP_CLASSES or not (m.get('keys') or []) or not model:
            continue
        sp, sm = ('opencode', 'opencode-go/' + model) if prov == 'opencode-go' else (re.sub(r'-a\d+$', '', prov), model)
        if sp not in BASES or (sp, sm) in rates or (sp, sm) in seen or now - tries.get((sp, sm), 0) < SWEEP_REST_S:
            continue
        seen.add((sp, sm))
        out.append((sp, m['keys'][0], sm))
    return out


# MODEL-SCORES (d) (engine_helper 12-04, row t_2612041356335cdb98): a stealth or preview model shows up first on OpenCode's old free
# door list (model_scout writes it to scout_seen.json as 'opencode|<id>', first_seen, class, baseline) and its raw API answers 429,
# so the census never serves it to sweep_targets. client_targets hands those to the OpenCode CLIENT (door CLIENT, no key name).
CLIENT_CLASSES = ('stealth', 'preview', 'old-gate')


def client_targets(census_dir, rates, tries, now, seen_name='scout_seen.json'):
    """[(CLIENT, '', model)] of the old free door's models in scout_seen.json that are new (not baseline) or stealth, preview or
    old-gate, with no verdict from the client or any other door and no try in the last day, newest first (pure but for the read)"""
    try:
        seen = json.load(open(os.path.join(census_dir, seen_name), encoding='utf-8'))
    except (OSError, ValueError):
        return []
    if not isinstance(seen, dict):
        return []
    scored = {m for (_p, m) in rates}
    rows = []
    for key, v in seen.items():
        if not str(key).startswith('opencode|') or not isinstance(v, dict):
            continue
        model = str(key).split('|', 1)[1]
        if not model or v.get('baseline') and v.get('class') not in CLIENT_CLASSES:
            continue
        if model in scored or 'opencode-go/' + model in scored or now - tries.get((CLIENT, model), 0) < SWEEP_REST_S:
            continue
        rows.append((-_num(v.get('first_seen')), model))
    return [(CLIENT, '', m) for _t, m in sorted(rows)]


def sweep(minutes, census_path=CENSUS, record=RECORD, ask_fn=None, clock=time.time):
    """score the targets one model at a time until `minutes` are spent -> [(provider, model, passed, tasks)]"""
    try:
        census = json.load(open(census_path, encoding='utf-8'))
    except (OSError, ValueError):
        return []
    t0 = clock()
    rates, tries = pass_rates(record), last_tries(record)
    todo = sweep_targets(census, rates, tries, t0) + client_targets(os.path.dirname(os.path.abspath(census_path)), rates, tries, t0)
    done = []
    for who in todo:
        if clock() - t0 >= minutes * 60:                 # SCORE-SWEEP-2 (CODEX-VERIFY :258): a spent budget starts nothing
            break
        rows = score([who], ask_fn, record)
        came = [r for r in rows if not str(r.get('why') or '').startswith('call failed')]   # SWEEP-UNMEASURED: a 429 is no task
        done.append((who[0], who[2], sum(1 for r in came if r['pass']), len(came)))
    return done


def sweep_line(p, m, k, n):
    """one sweep result as printed: 'k of n' over the tasks whose call came back, or unmeasured when none did (SWEEP-UNMEASURED,
    11-30: five Google models read '0 of 6' on six HTTP 429s, and the job audit took it as the models failing)"""
    if not n:
        return '%-12s %-48s unmeasured: every call failed (it rests a day, then the sweep tries again)' % (p, m)
    return '%-12s %-48s %d of %d' % (p, m, k, n)


def selftest():
    good = {'pinball': 'def pinball(y, q, tau):\n    return sum((tau*(a-b) if a >= b else (tau-1)*(a-b)) for a, b in zip(y, q)) / len(y)\n'}
    fake = lambda prov, model, key, prompt: ('```python\n%s```' % next((v for k, v in good.items() if k in prompt), 'def x(): pass\n'), 0.1, {})
    rec = os.path.join(tempfile.mkdtemp(prefix='ms_'), 'r.jsonl')
    rows = score([('p', 'K', 'm')], fake, rec)
    ok = 0
    assert len(rows) == len(TASKS) and rows[0]['task'] == 'pinball' and rows[0]['pass']; ok += 1
    assert not any(r['pass'] for r in rows[1:]); ok += 1                                  # a wrong answer fails by code
    assert pass_rates(rec) == {('p', 'm'): (len(TASKS), 1)}; ok += 1
    score([('p', 'K', 'm')], lambda *a: ('```python\n%s```' % good['pinball'], 0.1, {}), rec)  # a rerun replaces the old rows
    assert pass_rates(rec) == {('p', 'm'): (len(TASKS), 1)}; ok += 1

    def down(*a):
        raise TimeoutError('the endpoint hung')
    score([('p', 'K', 'm')], down, rec)                                                   # a failed call is no verdict
    assert pass_rates(rec) == {('p', 'm'): (len(TASKS), 1)}; ok += 1
    assert code_of('x ```python\na = 1\n``` y') == 'a = 1\n'; ok += 1
    print('MODEL_SCORE SELFTEST: %d of %d' % (ok, ok))
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['report']:
        for (p, m), (n, k) in sorted(pass_rates().items()):
            print('%-12s %-40s %d of %d tasks (%.0f %%)' % (p, m, k, n, 100.0 * k / n))
        return 0
    if argv[:1] == ['run']:
        for r in score([tuple(x.split(':', 2)) for x in argv[1:]]):
            print(json.dumps(r))
        return 0
    if argv[:1] == ['sweep']:                            # SCORE-SWEEP: every unscored free model the census serves
        mins = 40.0
        if '--minutes' in argv:
            try:
                mins = float(argv[argv.index('--minutes') + 1])
            except (IndexError, ValueError, OverflowError):   # AUDIT-FIX 5 (12-03): a missing or unreadable value was a crash
                print(__doc__)
                return 2
        if not 0.0 < mins < math.inf:                # SWEEP-BUDGET (12-03): a NaN/inf budget never spends (every target
            print(__doc__)                           # runs on a paid key) and a <= 0 one stops at once - a usage error
            return 2
        for p, m, k, n in sweep(mins):
            print(sweep_line(p, m, k, n))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
