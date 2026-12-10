"""context_compaction.py - when to compact a seat's context, and what that would save on a REAL request series.

(FEED-AGENTS fact 171, arXiv 2611.05306: frequent compaction costs little to no accuracy; a long-horizon task still
succeeds taking at most one action per compacted context; later tokens cost up to 7x earlier ones.) The brief's number is
token cost per task (-20 % or better) with no drop in pass rate.

This module answers three questions and refuses to fake the third:

  * WHEN to compact: `plan(series, threshold)` names the action after which the context crosses the threshold and re-arms
    from the compacted floor; `decide(tokens, threshold)` is the same one-shot, and `allow(n, budget)` holds the fact's
    one-action-per-compacted-context rule.
  * WHAT it would have saved: `simulate(series, every, floor)` takes a REAL per-request input-token series (one number per
    request, read off the transcripts by `load_series`) and charges each action the drift since the last compaction plus
    the floor, instead of the whole accumulated context. The saving it prints is a MODEL over measured growth - it never
    claims to be an ON arm.
  * WHETHER it kept quality: `study(off, on, margin)` pairs tasks by name, compares tokens per task and pass rate, and
    says GO only when tokens fell AND the pass rate is not worse by more than `margin`. Too few paired tasks is
    INCONCLUSIVE - never a pass by default.

    python -X utf8 -B tools/context_compaction.py --series s.jsonl --every 1,3,10 --floor 40000
    python -X utf8 -B tools/context_compaction.py --series s.jsonl --threshold 150000 [--json]
    python -X utf8 -B tools/context_compaction.py --study off.jsonl on.jsonl --margin 0.02
    python -X utf8 -B tools/context_compaction.py --selftest

MEASURED (this row, real transcripts, ~/.claude/projects): one 1.8 GB session, 1266 requests, median input 196201 tokens,
p90 271515; the last ten requests carry 2.9x the input of the first ten. That is the growth this policy charges for.

Pure stdlib.
"""
import argparse
import json
import os
import statistics
import sys
import time

DEFAULT_THRESHOLD = 150000         # a context this long is what the real transcripts show at the top of a session
DEFAULT_MARGIN = 0.02              # the pass rate the ON arm may lose before a study says NO-GO
WEIGHTS = (1.0, 0.1, 1.25)         # price per token: fresh 1x, cache read 0.1x, cache write 1.25x (Claude's public shape)


def floor(series, k=4):
    """the irreducible per-request context: the median of the first k requests (declared, not fitted)."""
    first = [float(x) for x in list(series or [])[:max(1, int(k))]]
    return int(statistics.median(first)) if first else 0


def decide(tokens, threshold=DEFAULT_THRESHOLD):
    """'compact' once the context is at or over the threshold, else 'continue'."""
    return 'compact' if float(tokens) >= float(threshold) else 'continue'


def allow(actions_since_compaction, budget=1):
    """the fact's one-action rule: at most `budget` actions per compacted context."""
    budget = int(budget)
    if budget < 1:
        raise ValueError('a budget of %d actions per context leaves no action to take' % budget)
    return int(actions_since_compaction) < budget


def plan(series, threshold=DEFAULT_THRESHOLD, floor=None):
    """where a compacting runner would compact: {'compactions', 'actions_per_context', 'threshold', 'floor'}.

    One model, used by simulate() too: request i really carried s[i] tokens. Before the first compaction the context IS
    that number; after a compaction at j the runner pays `floor + (s[i] - s[j])`, so the first request at or over the
    threshold is where it compacts, and it re-arms from the same floor. `floor` defaults to the series' first-k median;
    simulate() passes the floor it charges with, so the two policies charge identically."""
    s = [float(x) for x in (series or [])]
    fl = int(floor) if floor is not None else globals()['floor'](s)
    marks, per, count, last = [], [], 0, None
    for i, tok in enumerate(s):
        count += 1
        seen = tok if last is None else fl + max(0.0, tok - s[last])
        if seen >= threshold:
            marks.append(i)
            per.append(count)
            count, last = 0, i
    return {'compactions': marks, 'actions_per_context': per, 'threshold': threshold, 'floor': fl}


def simulate(series, every=1, floor=None, threshold=None):
    """the token model: {'baseline', 'tokens', 'saved', 'saving_pct', 'compactions', 'drift_mean'}.

    Without compaction request i pays s[i]. With compaction every `every` actions it pays the floor plus what grew since
    the last compaction (s[i] - s[last]); `every=1` compacts after each action, `every<=0` never compacts. With
    `threshold` the compaction points are plan()'s own, so the two policies charge the same way. A negative saving is
    reported as it is (never clamped): a policy that costs more must not be able to look free."""
    s = [float(x) for x in (series or [])]
    if not s:
        return {'baseline': 0, 'tokens': 0, 'saved': 0, 'saving_pct': 0.0, 'compactions': 0, 'drift_mean': 0.0,
                'every': every, 'floor': int(floor or 0)}
    fl = int(floor if floor is not None else globals()['floor'](s))
    base = sum(s)
    if threshold is not None:
        marks = plan(s, threshold=threshold, floor=fl)['compactions']
    elif int(every) > 0:
        marks = list(range(int(every) - 1, len(s) - 1, int(every)))
    else:
        marks = []
    tokens = 0.0
    for i, tok in enumerate(s):
        prev = [m for m in marks if m < i]
        if not prev:
            tokens += tok
        else:
            tokens += fl + max(0.0, tok - s[prev[-1]])
    steps = [max(0.0, s[i] - s[i - 1]) for i in range(1, len(s))]
    return {'baseline': base, 'tokens': tokens, 'saved': base - tokens,
            'saving_pct': (base - tokens) / base if base else 0.0, 'compactions': len(marks),
            'drift_mean': statistics.mean(steps) if steps else 0.0, 'every': every, 'floor': fl}


def _rows(items):
    out = []
    for r in items or []:
        try:
            out.append({'task': str(r['task']), 'tokens': float(r['tokens']), 'pass': bool(r['pass'])})
        except (KeyError, TypeError, ValueError):
            raise ValueError('a study row needs task, tokens and pass: %r' % (r,))
    return out


def priced(rows, every=1, floor=None, threshold=None, weights=WEIGHTS, cached_floor=True):
    """the same policy charged the way the bill actually arrives: {'baseline_paid', 'policy_paid', 'saving_pct_paid',
    'raw_saving_pct', 'compactions', 'mix'}.

    `rows` are REAL per-request components ({'fresh', 'read', 'write'}); `weights` are price weights per token
    (fresh 1.0, cache read 0.1, cache write 1.25 - Claude's public shape). The baseline is each request's own mix. The
    policy is the floor plus the drift since the last compaction, and the floor is paid as a cache READ when
    `cached_floor` (the compacted prefix stays warm) or as FRESH otherwise, plus one cache WRITE of the floor per
    compaction - because re-building the prefix is what a compaction costs and the token count hides it. The raw saving
    is printed beside it so the two are never quoted as one number."""
    comp = [{'fresh': float(r.get('fresh', 0)), 'read': float(r.get('read', 0)), 'write': float(r.get('write', 0))}
            for r in (rows or [])]
    if not comp:
        raise ValueError('priced() needs per-request {fresh, read, write} rows')
    wf, wr, ww = weights
    totals = [c['fresh'] + c['read'] + c['write'] for c in comp]
    fl = int(floor) if floor is not None else globals()['floor'](totals)
    base = sum(c['fresh'] * wf + c['read'] * wr + c['write'] * ww for c in comp)
    if threshold is not None:
        marks = plan(totals, threshold=threshold, floor=fl)['compactions']
    elif int(every) > 0:
        marks = list(range(int(every) - 1, len(comp) - 1, int(every)))
    else:
        marks = []
    pol, raw_pol = 0.0, 0.0
    for i, c in enumerate(comp):
        prev = [m for m in marks if m < i]
        if not prev:
            pol += c['fresh'] * wf + c['read'] * wr + c['write'] * ww
            raw_pol += totals[i]
        else:
            drift = max(0.0, totals[i] - totals[prev[-1]])
            # the compacted prefix is paid as a cache WRITE once per compaction, then as a read on every later request
            first_after = (prev[-1] == i - 1)
            pol += (fl * ww if first_after else (fl * wr if cached_floor else fl * wf)) + drift * wf
            raw_pol += fl + drift
    raw_base = sum(totals)
    share = sum(c['read'] for c in comp) / raw_base if raw_base else 0.0
    return {'baseline_paid': base, 'policy_paid': pol, 'saving_pct_paid': (base - pol) / base if base else 0.0,
            'raw_saving_pct': (raw_base - raw_pol) / raw_base if raw_base else 0.0,
            'compactions': len(marks), 'mix': {'read_share': share, 'floor': fl},
            'weights': {'fresh': wf, 'read': wr, 'write': ww}, 'cached_floor': cached_floor}


def study(off, on, margin=DEFAULT_MARGIN, min_tasks=3):
    """OFF vs ON over REAL tasks, paired by task name: {'verdict', 'token_ratio', 'pass_off', 'pass_on', 'why', ...}.

    GO needs both: fewer tokens per task AND a pass rate not worse than `margin` below OFF. Fewer than `min_tasks` paired
    tasks is INCONCLUSIVE, because a pass rate over two tasks is not a measurement."""
    o, n = _rows(off), _rows(on)
    by = {r['task']: r for r in o}
    on_by = {r['task']: r for r in n}
    pairs = [t for t in by if t in on_by]
    unpaired = sorted(t for t in by if t not in on_by) + sorted(t for t in on_by if t not in by)
    token_ratio = (sum(on_by[t]['tokens'] for t in pairs) / sum(by[t]['tokens'] for t in pairs)) if pairs else 1.0
    p_off = sum(1 for t in pairs if by[t]['pass']) / float(len(pairs)) if pairs else 0.0
    p_on = sum(1 for t in pairs if on_by[t]['pass']) / float(len(pairs)) if pairs else 0.0
    out = {'paired': len(pairs), 'unpaired': unpaired, 'token_ratio': token_ratio,
           'saving_pct': 1.0 - token_ratio, 'pass_off': p_off, 'pass_on': p_on, 'margin': margin}
    if len(pairs) < int(min_tasks):
        out['verdict'] = 'INCONCLUSIVE'
        out['why'] = 'too few paired tasks (%d < %d): a pass rate over this many is not a measurement' % (len(pairs), min_tasks)
    elif token_ratio >= 1.0:
        out['verdict'] = 'NO-GO'
        out['why'] = 'ON costs %.1f%% of OFF tokens (ratio %.3f): nothing saved, so the pass rate does not matter' % (
            100 * token_ratio, token_ratio)
    elif p_on < p_off - margin:
        out['verdict'] = 'NO-GO'
        out['why'] = 'ON pass rate %.3f is below OFF %.3f by more than the %.3f margin' % (p_on, p_off, margin)
    else:
        out['verdict'] = 'GO'
        out['why'] = 'ON saves %.1f%% of tokens per task with pass rate %.3f vs %.3f (margin %.3f)' % (
            100 * (1 - token_ratio), p_on, p_off, margin)
    return out


def load_series(path):
    """a JSONL of real per-request input tokens: one object per line with a numeric 'input' (or 'tokens')."""
    vals = []
    with open(path, encoding='utf-8', errors='replace') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if not isinstance(d, dict):
                continue
            for k in ('input', 'tokens', 'input_tokens'):
                if isinstance(d.get(k), (int, float)):
                    vals.append(int(d[k]))
                    break
    if not vals:
        raise ValueError('%s holds no per-request token readings (need {"input": n} per line)' % path)
    return vals


def load_rows(path):
    """a JSONL of real per-request price components: {'fresh', 'read', 'write'} per line (an 'input' total is enough,
    it is charged as fresh)."""
    rows = []
    with open(path, encoding='utf-8', errors='replace') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if not isinstance(d, dict):
                continue
            if any(isinstance(d.get(k), (int, float)) for k in ('fresh', 'read', 'write')):
                rows.append({'fresh': float(d.get('fresh', 0) or 0), 'read': float(d.get('read', 0) or 0),
                             'write': float(d.get('write', 0) or 0)})
            elif isinstance(d.get('input'), (int, float)):
                rows.append({'fresh': float(d['input']), 'read': 0.0, 'write': 0.0})
    if not rows:
        raise ValueError('%s holds no per-request price readings (need {"fresh","read","write"} or {"input"} per line)'
                         % path)
    return rows


# CONTEXT-METER (engine 12-09, row t_261209164632eeff98): the series above is a JSONL of one number per request. A Claude Code TRANSCRIPT
# (~/.claude-<seat>/projects/<slug>/<session>.jsonl, and <session>/subagents/agent-*.jsonl) holds the same readings inside its assistant lines, plus
# the compactions: this reads one day of one transcript. A call is one requestId (the file writes a streamed answer as several lines); its context
# is input + cache read + cache creation tokens, the engine probes' number; a system line with subtype compact_boundary carries the real
# compactMetadata.preTokens and postTokens (measured: pre 366915, post 35586). The files are time-ordered and one reaches 1.7 GB, so the day's first
# line is found by bisecting on the timestamps, never by reading the file from the top.
def _stamp_day(raw):
    """the YYYY-MM-DD of the first "timestamp":"..." in a raw line, '' when it has none"""
    i = raw.find(b'"timestamp":"')
    return raw[i + 13:i + 23].decode('ascii', 'replace') if i >= 0 else ''


def day_start(f, day, slack=1 << 20, window=1 << 14):
    """the byte offset to start reading the lines of day (UTC 'YYYY-MM-DD') from: bisect to within window bytes of its first line, then slack back
    (a few lines of a transcript are out of order). 0 when the whole file is the day or the day is not found."""
    lo, hi = 0, f.seek(0, 2)
    while hi - lo > window:
        mid = (lo + hi) // 2
        f.seek(mid)
        f.readline()                                      # the rest of a line cut in the middle
        got = ''
        for _ in range(50):                               # the next line that carries a timestamp
            raw = f.readline()
            if not raw:
                break
            got = _stamp_day(raw)
            if got:
                break
        if got and got < day:
            lo = mid
        else:
            hi = mid
    return max(0, lo - slack)


def load_transcript(path, day=None, sidechain=False, scan=False, stats=None, slack=1 << 20):
    """one day of one Claude Code transcript -> {'calls': [{'ts', 'ctx', 'start'}], 'compacts': [{'ts', 'pre', 'post', 'calls'}]}, both in file order.
    sidechain False reads the main thread (lines with isSidechain true are a sub-agent's); True reads every line (a sub-agent's own file). start is
    True on the first call after a compaction (the start load); calls is how many calls came before the compaction. scan=True reads from the top (the
    check on the bisect); stats, a dict, gets the byte offset read from and the lines examined."""
    day = day or time.strftime('%Y-%m-%d', time.gmtime())
    st = stats if stats is not None else {}
    st.update(lines=0, start=0)
    calls, compacts, seen, pending = [], [], {}, False
    with open(path, 'rb') as f:
        st['start'] = 0 if scan else day_start(f, day, slack=slack)
        f.seek(st['start'])
        for raw in f:
            st['lines'] += 1
            if b'"type":"assistant"' not in raw and b'compact_boundary' not in raw:
                continue                                  # the rest (user lines, tool results, snapshots) is never parsed
            try:
                d = json.loads(raw)
            except ValueError:
                continue
            if not isinstance(d, dict) or str(d.get('timestamp') or '')[:10] != day or (d.get('isSidechain') and not sidechain):
                continue
            if d.get('type') == 'system' and d.get('subtype') == 'compact_boundary':
                md = d.get('compactMetadata') if isinstance(d.get('compactMetadata'), dict) else {}
                compacts.append({'ts': d.get('timestamp'), 'pre': md.get('preTokens'), 'post': md.get('postTokens'), 'calls': len(calls)})
                pending = True
            elif d.get('type') == 'assistant':
                m = d.get('message') if isinstance(d.get('message'), dict) else {}
                u = m.get('usage') if isinstance(m.get('usage'), dict) else {}
                ctx = sum(int(u.get(k) or 0) for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens')
                          if isinstance(u.get(k), (int, float)))
                if ctx <= 0:
                    continue                              # a synthetic message (an API error) carries no context
                key = d.get('requestId') or m.get('id')
                if key and key in seen:
                    calls[seen[key]]['ctx'] = max(calls[seen[key]]['ctx'], ctx)
                    continue
                calls.append({'ts': d.get('timestamp'), 'ctx': ctx, 'start': pending})
                pending = False
                if key:
                    seen[key] = len(calls) - 1
    return {'calls': calls, 'compacts': compacts}


def _selftest():
    n = 0
    s = [1000 + 500 * i for i in range(10)]
    p = plan(s, threshold=2500)
    assert p['compactions'] == [3, 5, 7, 9] and p['actions_per_context'] == [4, 2, 2, 2]
    n += 1
    assert allow(0, 1) is True and allow(1, 1) is False and allow(2, 3) is True
    try:
        allow(0, 0)
    except ValueError:
        pass
    else:
        raise AssertionError('a zero budget must be refused')
    n += 1
    assert floor([1000, 1500, 2000, 2500], k=4) == 1750 and floor([]) == 0
    assert decide(2000, 2000) == 'compact' and decide(1999, 2000) == 'continue'
    n += 1
    s6 = [10000 + 1000 * i for i in range(6)]
    one, five, never = simulate(s6, 1, floor=10000), simulate(s6, 5, floor=10000), simulate(s6, 0)
    assert one['baseline'] == sum(s6) and one['tokens'] == one['baseline'] - one['saved']
    assert one['saved'] > five['saved'] > 0 and never['saved'] == 0
    n += 1
    flat = simulate([5000] * 10, every=1, floor=5000)
    assert flat['saved'] == 0 and simulate([], every=1)['baseline'] == 0
    n += 1
    thr = simulate(s6, threshold=13000, floor=10000)
    assert thr['compactions'] == 1 and 0 <= thr['saved'] <= thr['baseline']
    n += 1
    off = [{'task': 'a', 'tokens': 1000, 'pass': True}, {'task': 'b', 'tokens': 1200, 'pass': False},
           {'task': 'c', 'tokens': 800, 'pass': True}]
    on = [{'task': 'a', 'tokens': 600, 'pass': True}, {'task': 'b', 'tokens': 700, 'pass': False},
          {'task': 'c', 'tokens': 500, 'pass': True}]
    r = study(off, on)
    assert r['verdict'] == 'GO' and abs(r['token_ratio'] - 1800 / 3000.0) < 1e-9
    assert study(off, [{'task': 'a', 'tokens': 600, 'pass': False},
                       {'task': 'b', 'tokens': 700, 'pass': False},
                       {'task': 'c', 'tokens': 500, 'pass': False}])['verdict'] == 'NO-GO'
    assert study(off, [{'task': 'a', 'tokens': 2000, 'pass': True},
                       {'task': 'b', 'tokens': 2400, 'pass': True},
                       {'task': 'c', 'tokens': 1600, 'pass': True}])['verdict'] == 'NO-GO'
    n += 1
    assert study(off[:1], on[:1], min_tasks=3)['verdict'] == 'INCONCLUSIVE'
    assert study(off, [{'task': 'a', 'tokens': 500, 'pass': True}], min_tasks=1)['unpaired'] == ['b', 'c']
    n += 1
    import tempfile
    fd, path = tempfile.mkstemp(suffix='.jsonl')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write('{"input": 10}\n{"input": 20}\n{broken\n')
        assert load_series(path) == [10, 20]
        with open(path, 'w', encoding='utf-8') as f:
            f.write('{"nope": 1}\n')
        try:
            load_series(path)
        except ValueError:
            pass
        else:
            raise AssertionError('a series with no readings must be refused')
    finally:
        os.unlink(path)
    n += 1
    # the price mix: cache reads make the raw token saving look bigger than the money it saves, and the compacted
    # prefix is written once per compaction (1.25x), then read (0.1x) - never written on every request
    prows = [{'fresh': 100.0, 'read': 900.0, 'write': 0.0}] * 10
    pr = priced(prows, every=3, floor=100)
    assert pr['mix']['read_share'] == 0.9 and pr['compactions'] == 3
    assert abs(pr['baseline_paid'] - 10 * (100 + 900 * 0.1)) < 1e-6
    assert abs(pr['policy_paid'] - (3 * 190 + 3 * 125 + 4 * 10)) < 1e-6
    assert pr['raw_saving_pct'] > pr['saving_pct_paid']
    assert priced(prows, every=3, floor=100, cached_floor=False)['policy_paid'] > pr['policy_paid']
    n += 1
    print('CONTEXT_COMPACTION SELFTEST: %d of %d' % (n, n))
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description='When to compact a context, what it would save on a real request series, '
                                             'and whether the pass rate held (fact 171).')
    ap.add_argument('--series', help='JSONL of real per-request input tokens ({"input": n} per line)')
    ap.add_argument('--every', default='1,3,5,10', help='compaction interval(s) to model, comma separated')
    ap.add_argument('--floor', type=int, default=None, help='the compacted context floor (default: first-k median)')
    ap.add_argument('--threshold', type=int, default=None, help='model the threshold policy instead of a fixed interval')
    ap.add_argument('--plan', action='store_true', help='print where the threshold policy would compact')
    ap.add_argument('--price', action='store_true', help='charge the same policy by its real price mix (needs fresh/read/write rows)')
    ap.add_argument('--study', nargs=2, metavar=('OFF', 'ON'), help='two JSONL files of {task, tokens, pass}')
    ap.add_argument('--margin', type=float, default=DEFAULT_MARGIN)
    ap.add_argument('--min-tasks', type=int, default=3)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return 0 if _selftest() else 1
    try:
        if a.study:
            def rows(p):
                out = []
                for line in open(p, encoding='utf-8', errors='replace'):
                    line = line.strip()
                    if line:
                        out.append(json.loads(line))
                return out
            r = study(rows(a.study[0]), rows(a.study[1]), margin=a.margin, min_tasks=a.min_tasks)
            print(json.dumps(r, indent=1, sort_keys=True) if a.json
                  else '%s: %s' % (r['verdict'], r['why']))
            return 0 if r['verdict'] == 'GO' else (4 if r['verdict'] == 'NO-GO' else 5)
        if not a.series:
            ap.error('--series or --study is required')
        if a.price:
            prows = load_rows(a.series)
            totals = [r['fresh'] + r['read'] + r['write'] for r in prows]
            fl = a.floor if a.floor is not None else floor(totals)
            out = []
            for e in (['thr'] if a.threshold is not None else [int(x) for x in str(a.every).split(',') if x.strip()]):
                kw = {'threshold': a.threshold} if a.threshold is not None else {'every': e}
                cached = priced(prows, floor=fl, cached_floor=True, **kw)
                freshd = priced(prows, floor=fl, cached_floor=False, **kw)
                out.append({'policy': ('threshold %d' % a.threshold) if a.threshold is not None else ('every %s' % e),
                            'cached_floor': cached, 'fresh_floor': freshd})
            if a.json:
                print(json.dumps(out, indent=1, sort_keys=True))
            else:
                print('price mix: cache reads are %.1f%% of the input tokens (weights fresh 1x, read 0.1x, write 1.25x)'
                      % (100 * out[0]['cached_floor']['mix']['read_share']))
                for r in out:
                    print('  %-14s paid tokens %-13.0f vs baseline %-13.0f -> %5.1f%% cheaper (raw tokens %5.1f%% fewer)'
                          % (r['policy'], r['cached_floor']['policy_paid'], r['cached_floor']['baseline_paid'],
                             100 * (1 - r['cached_floor']['policy_paid'] / r['cached_floor']['baseline_paid']),
                             100 * r['cached_floor']['raw_saving_pct']))
                    print('  %-14s if the compacted prefix is not cached: %5.1f%% cheaper'
                          % ('', 100 * (1 - r['fresh_floor']['policy_paid'] / r['fresh_floor']['baseline_paid'])))
            return 0
        s = load_series(a.series)
        fl = a.floor if a.floor is not None else floor(s)
        if a.plan:
            p = plan(s, threshold=a.threshold or DEFAULT_THRESHOLD)
            print(json.dumps(p, indent=1, sort_keys=True) if a.json
                  else 'series %d requests, median %d, floor %d: %d compaction(s) at %s'
                       % (len(s), statistics.median(s), p['floor'], len(p['compactions']), p['compactions'][:20]))
            return 0
        if a.threshold is not None:
            rows = [simulate(s, threshold=a.threshold, floor=fl)]
        else:
            rows = [simulate(s, every=int(e), floor=fl) for e in str(a.every).split(',') if e.strip()]
        if a.json:
            print(json.dumps({'series': len(s), 'median': statistics.median(s), 'rows': rows}, indent=1, sort_keys=True))
        else:
            print('series: %d requests, median %d tokens, floor %d' % (len(s), statistics.median(s), fl))
            for r in rows:
                lab = ('threshold %d' % a.threshold) if a.threshold is not None else ('every %s' % r['every'])
                print('  %-14s tokens %-12.0f saved %-12.0f %5.1f%%  compactions %d'
                      % (lab, r['tokens'], r['saved'], 100 * r['saving_pct'], r['compactions']))
        return 0
    except ValueError as e:
        print('context_compaction: %s' % e, file=sys.stderr)
        return 3


if __name__ == '__main__':
    sys.exit(main())

