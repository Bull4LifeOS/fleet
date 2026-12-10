#!/usr/bin/env python3
"""free_limit_study.py - what trips an OpenCode free key, measured from the room windows' own artifacts (engine, 2026-11-02).

11-02: key_pace held each OpenCode key to 40-46 calls a minute, yet runner 1 still had 10 of 12 seats cooling. The seats'
own logs name the reason: "provider.free-limit (429): Free usage limit reached" (FreeUsageLimitError), not a per-minute
rate. On runner 1 four models hit it within 32 seconds of each other after very different use, while
nemotron-3.5-lightning-free ran 310 sessions on the same key after them, never limited. This tool reads every finished
window's rooms-r<N> artifact to find the rule: which models share the quota, how much use came before it, and how long
until the key works again.

    python tools/free_limit_study.py fetch [N]     download the last N finished room windows (default 12), keep the small parts
    python tools/free_limit_study.py report        per window and key: use before the first limit, models limited and not
    python tools/free_limit_study.py --selftest
Cache: ~/B4L/agents/engine/land_cache/<run>/ (usage/, limits.jsonl, cooling.json, pool.json, room_*/ledger.jsonl and
answers/); the workspace trees are not kept. project_land reads the same cache for slimmed answers.
"""
import calendar
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import defaultdict

CACHE = os.path.expanduser('~/B4L/agents/engine/land_cache')
FLEET_REPO = 'xxxxxxxx/xxxxxxxxxxxxxxx'
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
LIMIT_WORDS = ('free-limit', 'FreeUsageLimit', 'rate limit', 'rate_limit', 'Too Many Requests', '"status":429')
KEYISH = re.compile(r'(?:sk|pk|rk|ghp|gho|xox[bp])[-_][A-Za-z0-9_\-]{12,}')


def _num(v, default=0):
    """coerce v to a number; default when missing or not a number (NaN included)"""
    try:
        n = float(v)
    except (TypeError, ValueError, OverflowError):
        return default
    return n if n == n else default


def gh(args, seconds=None):
    return subprocess.run(['gh'] + args, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=seconds, **NOWIN)


def finished_runs(n):
    """[(run id, runner)] of the last n finished room windows

    A room title is `agentfleet room [2, 3]` (one window can host several runners, fleet_ctl.runners_of is the ONE parser of
    it), so a single-digit pattern both missed `room [12]` and dropped every multi-runner window whole (forge 12-03, row
    t_26120315003260c5a2): one pair per runner in the title, the same run twice when it hosted two.
    """
    from fleet_ctl import runners_of                      # lazy: fleet_ctl is the fleet's one control layer, not a leaf
    r = gh(['run', 'list', '-R', FLEET_REPO, '-L', str(max(80, n)), '--json', 'databaseId,displayTitle,status'])
    out = []
    windows = 0
    for x in json.loads(r.stdout or '[]'):
        if x.get('status') != 'completed':
            continue
        runners = runners_of(x.get('displayTitle') or '')
        if not runners:
            continue                                    # a window with no runners counts as no finished window
        windows += 1
        if windows > n:
            break
        for runner in runners:
            out.append((str(x['databaseId']), runner))
    return out


def limit_rows(run_json):
    """the limit events in one seat's opencode event log: [{t, type, message}] (key shapes masked)"""
    out = []
    try:
        f = open(run_json, encoding='utf-8', errors='replace')
    except OSError:
        return out
    with f:
        for ln in f:
            if not any(w in ln for w in LIMIT_WORDS):
                continue
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            if not isinstance(d, dict):
                continue
            e = d.get('error') if isinstance(d.get('error'), dict) else {}
            out.append({'t': _num(d.get('timestamp')) / 1000.0, 'type': e.get('type') or d.get('type'),
                        'message': KEYISH.sub('[masked]', str(e.get('message') if e.get('message') is not None else ''))[:200]})
    return out


def compact(src, dst, add=False):
    """copy the small parts of an unpacked rooms-r<N> artifact from src to dst. add: dst already holds another runner's
    artifact of the same run (one run id carries rooms-r3 .. rooms-r9): keep its pool/cooling/score, add this one's rooms,
    usage and limit rows"""
    os.makedirs(dst, exist_ok=True)
    if src:
        for name in ('cooling.json', 'pool.json', 'score.json'):
            if os.path.exists(os.path.join(src, name)) and not (add and os.path.exists(os.path.join(dst, name))):
                shutil.copyfile(os.path.join(src, name), os.path.join(dst, name))
        if os.path.isdir(os.path.join(src, 'usage')):
            shutil.copytree(os.path.join(src, 'usage'), os.path.join(dst, 'usage'), dirs_exist_ok=True)
    rows = []
    for room in (glob.glob(os.path.join(src, 'room_*')) if src else ()):
        name = os.path.basename(room)
        if os.path.exists(os.path.join(room, 'ledger.jsonl')):
            os.makedirs(os.path.join(dst, name), exist_ok=True)
            shutil.copyfile(os.path.join(room, 'ledger.jsonl'), os.path.join(dst, name, 'ledger.jsonl'))
        if os.path.isdir(os.path.join(room, 'answers')):
            shutil.copytree(os.path.join(room, 'answers'), os.path.join(dst, name, 'answers'), dirs_exist_ok=True)
        for rj in glob.glob(os.path.join(room, 'agents', '*', 'run.json')):
            agent = os.path.basename(os.path.dirname(rj))
            rows += [dict(r, agent=agent, room=name) for r in limit_rows(rj)]
    lim_path = os.path.join(dst, 'limits.jsonl')
    rows_to_write = sorted(rows, key=lambda r: r['t'])
    if add and os.path.exists(lim_path):
        try:
            existing = [json.loads(ln) for ln in open(lim_path, encoding='utf-8')]
        except (OSError, ValueError):
            existing = []
        rows_to_write = sorted(existing + rows, key=lambda r: r['t'])
    with open(lim_path, 'w', encoding='utf-8') as f:
        for r in rows_to_write:
            f.write(json.dumps(r) + '\n')
    open(os.path.join(dst, '.compact'), 'w').write(time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))


def _has_runner(dst, runner):
    """the cache folder holds this runner's artifact (its rooms, or the marker left when it held none)"""
    return bool(glob.glob(os.path.join(dst, 'room_r%s_*' % runner))) or os.path.exists(os.path.join(dst, '.got_r%s' % runner))


FETCH_S = 600            # 11-06 (engine): one artifact download at most 10 min (was 60): the old windows' artifacts held whole
FETCH_SKIP_S = 6 * 3600  # project workspaces (up to 2 GB) and a landing waited 1 h a run on them; a timed-out run is skipped 6 h


def fetch_skipped(run, runner, now=None, cache=None):
    """True while an earlier download of this run and runner timed out less than FETCH_SKIP_S ago"""
    f = os.path.join(cache or CACHE, '.timeout_%s_r%s' % (run, runner))
    try:
        if now is None:
            now = time.time()
        return now - os.path.getmtime(f) < FETCH_SKIP_S
    except OSError:
        return False


def fetch_run(run, runner, seconds=FETCH_S):
    """the compact cache folder of one finished window (downloaded once); None when it has no artifact (still running).
    11-06: the folder is per RUN but one run id carries the artifacts of several runners (run 41549986022: rooms-r3 .. r9), so
    the first runner's download made every later runner of that run read 'cached' and find none of its own rooms: 129 invent
    PASS answers of runners 5-9 read as lost. A runner whose rooms are not in the folder is fetched into it."""
    dst = os.path.join(CACHE, str(run))
    done = os.path.exists(os.path.join(dst, '.compact'))
    if done and _has_runner(dst, runner):
        return dst
    if not done and os.path.isdir(os.path.join(dst, 'room_r%s_project' % runner)):
        tmp = dst + '.full'                              # an older whole download: compact it in place
        os.replace(dst, tmp)
        compact(tmp, dst)
        shutil.rmtree(tmp, ignore_errors=True)
        return dst
    if fetch_skipped(run, runner):
        return dst if done else None
    for old in glob.glob(os.path.join(CACHE, 'rooms_*')):   # 11-03: a killed fetch skips its finally (5 left, 7.6 GB)
        try:
            if time.time() - os.path.getmtime(old) > 2 * 3600:
                shutil.rmtree(old, ignore_errors=True)
        except OSError:
            pass
    tmp = tempfile.mkdtemp(prefix='rooms_', dir=CACHE if os.path.isdir(CACHE) else None)
    try:
        try:
            r = gh(['run', 'download', str(run), '-R', FLEET_REPO, '-n', 'rooms-r%s' % runner, '-D', tmp], seconds)
        except subprocess.TimeoutExpired:                # too big or the wifi dropped: skipped FETCH_SKIP_S, then tried again
            try:
                os.makedirs(CACHE, exist_ok=True)
                open(os.path.join(CACHE, '.timeout_%s_r%s' % (run, runner)), 'w').write(time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
            except OSError:
                pass
            return dst if done else None
        if r.returncode != 0:
            return dst if done else None
        compact(tmp, dst, add=done)
        open(os.path.join(dst, '.got_r%s' % runner), 'w').write(time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
        return dst
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def stamp(at):
    return float(calendar.timegm(time.strptime(at[:19], '%Y-%m-%dT%H:%M:%S')))


def study(top):
    """one window: {key, start, end, models: {model: {sessions, in_tok, limits, first_limit, ok_after}}, first_limit, before}"""
    keys = sorted(set(re.findall(r'OC_KEY_[A-Z0-9]+', open(os.path.join(top, 'pool.json'), encoding='utf-8').read()))) \
        if os.path.exists(os.path.join(top, 'pool.json')) else []
    use = []
    for f in glob.glob(os.path.join(top, 'usage', '*.jsonl')):
        for ln in open(f, encoding='utf-8', errors='replace'):
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if r.get('provider') == 'opencode' and r.get('at') and r.get('model'):
                use.append(dict(r, t=stamp(r['at'])))
    use.sort(key=lambda r: r['t'])
    seat = defaultdict(list)
    for r in use:
        seat[r['agent']].append((r['t'], r['model']))
    lims = []
    try:
        with open(os.path.join(top, 'limits.jsonl'), encoding='utf-8') as _lf:
            for ln in _lf:
                try:
                    lims.append(json.loads(ln))
                except ValueError:
                    continue
    except OSError:
        pass
    for x in lims:                                      # a limit belongs to the model its seat used last before it
        prior = [m for t, m in seat.get(x['agent'], []) if t < x['t']]
        x['model'] = prior[-1] if prior else '?'
    models = {}
    for m in sorted({r['model'] for r in use} | {x['model'] for x in lims}):
        mu = [r for r in use if r['model'] == m]
        ml = sorted(x['t'] for x in lims if x['model'] == m)
        models[m] = {'sessions': len(mu), 'in_tok': sum(int(_num(r.get('in_tokens'))) for r in mu),
                     'limits': len(ml),
                     'first_limit': ml[0] if ml else None, 'ok_after': sum(1 for r in mu if ml and r['t'] > ml[0])}
    first = min((x['t'] for x in lims), default=None)
    before = [r for r in use if first is None or r['t'] < first]
    return {'key': ','.join(keys), 'start': use[0]['t'] if use else None, 'end': use[-1]['t'] if use else None, 'models': models,
            'first_limit': first, 'before': {'sessions': len(before), 'in_tok': sum(int(_num(r.get('in_tokens'))) for r in before),
                                             'out_tok': sum(int(_num(r.get('out_tokens'))) for r in before)},
            'types': sorted({str(x.get('type')) for x in lims})}


def hm(t):
    return time.strftime('%H:%M:%S', time.gmtime(t)) if t else '-'


def report():
    out = []
    for top in sorted(glob.glob(os.path.join(CACHE, '*', '.compact'))):
        top = os.path.dirname(top)
        s = study(top)
        if s['start'] is None:
            continue
        out.append((s['start'], os.path.basename(top), s))
    for _, run, s in sorted(out):
        mins = (s['first_limit'] - s['start']) / 60 if s['first_limit'] else None
        print('%s %s %s..%s  first limit %s%s  before it: %d sessions, %d in_tok  %s' % (
            run, s['key'] or '?', hm(s['start']), hm(s['end']), hm(s['first_limit']),
            ' (+%.1f min)' % mins if mins is not None else '', s['before']['sessions'], s['before']['in_tok'], ','.join(s['types'])))
        for m, v in s['models'].items():
            print('    %-40s %4d sessions %9d in_tok  %s' % (m, v['sessions'], v['in_tok'], (
                'limited %d at %s, %d ok after' % (v['limits'], hm(v['first_limit']), v['ok_after'])) if v['limits'] else 'never limited'))
    return out


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['fetch']:
        n = int(argv[1]) if len(argv) > 1 else 12
        os.makedirs(CACHE, exist_ok=True)
        for run, runner in finished_runs(n):
            print(run, 'r' + str(runner), 'ok' if fetch_run(run, runner) else 'no artifact')
        return 0
    if argv[:1] == ['report']:
        report()
        return 0
    print(__doc__)
    return 2


def selftest():
    n = [0, 0]

    def ok(c, what):
        n[0] += 1
        n[1] += bool(c)
        print('%s %s' % ('ok  ' if c else 'FAIL', what))
    _c = tempfile.mkdtemp(prefix='fls_skip_')
    open(os.path.join(_c, '.timeout_77_r3'), 'w').write('x')
    ok(fetch_skipped(77, 3, cache=_c) and not fetch_skipped(77, 4, cache=_c)
       and not fetch_skipped(77, 3, now=time.time() + FETCH_SKIP_S + 5, cache=_c) and FETCH_S == 600,
       '11-06: a run whose download timed out is skipped 6 h for that runner only, then tried again; a download waits 10 min')
    shutil.rmtree(_c, ignore_errors=True)
    src = tempfile.mkdtemp(prefix='fls_src_')
    os.makedirs(os.path.join(src, 'usage'))
    os.makedirs(os.path.join(src, 'room_r1_project', 'agents', 'a1'))
    os.makedirs(os.path.join(src, 'room_r1_project', 'answers', 'a1'))
    os.makedirs(os.path.join(src, 'room_r1_project', 'ws', 'a1'))
    open(os.path.join(src, 'room_r1_project', 'ws', 'a1', 'big.py'), 'w').write('x' * 1000)
    open(os.path.join(src, 'room_r1_project', 'answers', 'a1', 'P1.1.diff'), 'w').write('diff')
    open(os.path.join(src, 'room_r1_project', 'ledger.jsonl'), 'w').write('{"task": "P1"}\n')
    open(os.path.join(src, 'pool.json'), 'w').write('{"runners": {"1": {"keys": ["OC_KEY_A2", "OR_KEY_A2"]}}}')
    t0 = stamp('2026-11-02T04:00:00Z')
    with open(os.path.join(src, 'usage', 'u.jsonl'), 'w') as f:
        for k in range(5):
            f.write(json.dumps({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0 + 60 * k)), 'agent': 'a1', 'provider': 'opencode',
                                'model': 'opencode/m1', 'in_tokens': 100}) + '\n')
        f.write(json.dumps({'at': '2026-11-02T04:10:00Z', 'agent': 'a2', 'provider': 'opencode', 'model': 'opencode/m2', 'in_tokens': 7}) + '\n')
    with open(os.path.join(src, 'room_r1_project', 'agents', 'a1', 'run.json'), 'w') as f:
        f.write(json.dumps({'type': 'text', 'timestamp': (t0 + 30) * 1000}) + '\n')
        f.write(json.dumps({'type': 'error', 'timestamp': (t0 + 150) * 1000, 'error': {'type': 'provider.free-limit',
                            'message': 'Free usage limit reached sk-abcdefghijklmnop1234', 'status': 429}}) + '\n')
    dst = os.path.join(tempfile.mkdtemp(prefix='fls_dst_'), 'r')
    compact(src, dst)
    ok(not os.path.exists(os.path.join(dst, 'room_r1_project', 'ws')), 'the workspace trees are not kept')
    ok(os.path.exists(os.path.join(dst, 'room_r1_project', 'answers', 'a1', 'P1.1.diff')), 'answers and ledger are kept')
    lim = [json.loads(ln) for ln in open(os.path.join(dst, 'limits.jsonl'))]
    ok(len(lim) == 1 and lim[0]['type'] == 'provider.free-limit' and 'sk-' not in lim[0]['message'], 'one limit event, key shape masked')
    s = study(dst)
    ok(s['key'] == 'OC_KEY_A2', 'the window names its key')
    ok(s['before']['sessions'] == 3 and s['models']['opencode/m1']['limits'] == 1 and s['models']['opencode/m1']['ok_after'] == 2,
       'use before the first limit and the ok calls after it')
    ok(s['models']['opencode/m2']['limits'] == 0, 'a model with no limit event is never limited')
    shutil.rmtree(src, ignore_errors=True)
    print('FREE LIMIT STUDY SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
