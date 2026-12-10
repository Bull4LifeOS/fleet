#!/usr/bin/env python3
"""context_load.py - CONTEXT-METER (engine 12-09, row t_261209164632eeff98): every Claude seat's context load, read from its own transcripts.

Why (the admin 12-09: why do agents run weak on long tasks; engine measured it by hand, hub report long-run-agents-1209): a Sonnet cap of 100K killed
two builders (they compacted at 59-68K, three times) and site ran all day at a median 569K context under a setting of 1000000. Both were invisible until
the transcripts were read by hand. This reads them every hour, so the next one is on the vitals the same hour.

Per seat (engine, site, engine_helper, engine_helper2: ~/.claude-<seat>/): the calls of the main thread today (UTC day), the compactions, the median and
max context per call, the start load (the first call after a compaction), and the sub-agents (<session>/subagents/agent-*.jsonl): how many ran, how
many compacted, which compacted under 100K, which compacted 3 times within 10 calls. The reader is tools/context_compaction.py load_transcript.
  RED    the median context is over 450K, or a sub-agent compacted 3 times within 10 of its calls (a cap too low), or the seat's settings.json holds
         a NUMERIC autoCompactWindow (anywhere: a number is a hard cap, 'auto' is not; 100000 killed builders, 1000000 let a seat run at 569K)
  AMBER  the median is over 300K, or a sub-agent compacted under 100K, or the seat cannot be read
  GREEN  otherwise (no calls today is GREEN: nothing to say)
Only files written today are opened, and only today's lines of them are read (the day's first line is bisected to).

    python -X utf8 -B tools/context_load.py [--seat engine] [--day YYYY-MM-DD] [--json]
    python -X utf8 -B tools/context_load.py --selftest
"""
import calendar
import json
import os
import statistics
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import context_compaction as CC  # noqa: E402

HOME = os.path.expanduser('~')
SEATS = (('engine', '.claude-engine'), ('site', '.claude-site'), ('engine_helper', '.claude-helper'), ('engine_helper2', '.claude-helper2'))
GREEN, AMBER, RED = 'GREEN', 'AMBER', 'RED'          # the words tools/vitals.py uses
RED_MEDIAN = 450000
AMBER_MEDIAN = 300000
SUB_LOW = 100000                                     # a sub-agent that compacts under this has a cap that is too low
LOOP_COMPACTS, LOOP_CALLS = 3, 10                    # 3 compactions within 10 calls: a loop


def today():
    return time.strftime('%Y-%m-%d', time.gmtime())


def settings_caps(config_dir):
    """[(dotted path, number)] of every numeric autoCompactWindow in the seat's settings.json; 'auto' and no file give []"""
    try:
        with open(os.path.join(config_dir, 'settings.json'), encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return []
    out = []

    def walk(x, path):
        if isinstance(x, dict):
            for k, v in x.items():
                p = path + [str(k)]
                if k == 'autoCompactWindow' and isinstance(v, (int, float)) and not isinstance(v, bool):
                    out.append(('.'.join(p), v))
                else:
                    walk(v, p)
    walk(d, [])
    return out


def files_today(config_dir, day):
    """(main transcripts, sub-agent transcripts) under <config_dir>/projects written on day or later. A session's sub-agent folder is opened only when the
    session's own file was written that day (a sub-agent's work is recorded in its parent), so the thousands of old sessions are never listed."""
    cut = calendar.timegm(time.strptime(day, '%Y-%m-%d'))
    mains, subs = [], []
    try:
        slugs = [e for e in os.scandir(os.path.join(config_dir, 'projects')) if e.is_dir()]
    except OSError:
        return mains, subs
    for slug in slugs:
        try:
            entries = list(os.scandir(slug.path))
        except OSError:
            continue
        live = set()
        for e in entries:
            if e.is_file() and e.name.endswith('.jsonl') and e.stat().st_mtime >= cut:
                mains.append(e.path)
                live.add(e.name[:-6])
        for e in entries:
            if e.is_dir() and e.name in live:
                try:
                    for g in os.scandir(os.path.join(e.path, 'subagents')):
                        if g.is_file() and g.name.endswith('.jsonl') and g.stat().st_mtime >= cut:
                            subs.append(g.path)
                except OSError:
                    pass
    return mains, subs


def loops(compacts):
    """True when LOOP_COMPACTS compactions fall within LOOP_CALLS calls of one another"""
    idx = sorted(c['calls'] for c in compacts)
    return any(idx[i + LOOP_COMPACTS - 1] - idx[i] <= LOOP_CALLS for i in range(len(idx) - LOOP_COMPACTS + 1))


def judge(r):
    """(state, why) of a seat reading r (pure)"""
    red, amber = [], []
    if r['median'] is not None and r['median'] > RED_MEDIAN:
        red.append('median context %.0fK over the %dK line (max %.0fK)' % (r['median'] / 1000.0, RED_MEDIAN // 1000, r['max'] / 1000.0))
    if r['caps']:
        red.append('settings.json holds a numeric autoCompactWindow (%s): a number is a hard cap, only "auto" is not' % ', '.join('%s = %s' % c for c in r['caps']))
    if r['sub_loop']:
        red.append('sub-agent %s compacted %d times within %d calls (a cap too low)' % (', '.join(r['sub_loop'][:3]), LOOP_COMPACTS, LOOP_CALLS))
    if r['median'] is not None and AMBER_MEDIAN < r['median'] <= RED_MEDIAN:
        amber.append('median context %.0fK over %dK' % (r['median'] / 1000.0, AMBER_MEDIAN // 1000))
    if r['sub_low']:
        amber.append('%d sub-agent(s) compacted under %dK (%s)' % (len(r['sub_low']), SUB_LOW // 1000, ', '.join(r['sub_low'][:3])))
    if red or amber:
        return (RED if red else AMBER), '; '.join(red + amber)
    if not r['calls']:
        return GREEN, 'no calls today on this thread'
    return GREEN, '%d calls, %d compaction(s), median %.0fK, max %.0fK' % (r['calls'], r['compactions'], r['median'] / 1000.0, r['max'] / 1000.0)


def seat_reading(config_dir, seat, day=None):
    """one seat's reading of the day -> the dict judge() reads, with state and why"""
    day = day or today()
    mains, subs = files_today(config_dir, day)
    ctxs, starts, comps = [], [], 0
    for p in mains:
        t = CC.load_transcript(p, day)
        ctxs += [c['ctx'] for c in t['calls']]
        starts += [c['ctx'] for c in t['calls'] if c['start']]
        comps += len(t['compacts'])
    r = {'seat': seat, 'day': day, 'calls': len(ctxs), 'compactions': comps,
         'median': int(statistics.median(ctxs)) if ctxs else None, 'max': max(ctxs) if ctxs else None,
         'start_load': int(statistics.median(starts)) if starts else None, 'starts': len(starts),
         'sub_files': 0, 'sub_calls': 0, 'sub_compactions': 0, 'sub_low': [], 'sub_loop': [], 'caps': settings_caps(config_dir), 'files': len(mains)}
    for p in subs:
        t = CC.load_transcript(p, day, sidechain=True)
        if not t['calls'] and not t['compacts']:
            continue
        name = os.path.basename(p)[:-6]
        r['sub_files'] += 1
        r['sub_calls'] += len(t['calls'])
        r['sub_compactions'] += len(t['compacts'])
        if any(isinstance(c['pre'], (int, float)) and c['pre'] < SUB_LOW for c in t['compacts']):
            r['sub_low'].append(name)
        if loops(t['compacts']):
            r['sub_loop'].append(name)
    r['state'], r['why'] = judge(r)
    return r


def all_seats(day=None, home=None):
    """one reading per Claude seat; a seat whose folder is missing says so, one that cannot be read says why (never a crash)"""
    out = []
    for seat, dirname in SEATS:
        d = os.path.join(home or HOME, dirname)
        if not os.path.isdir(d):
            out.append({'seat': seat, 'absent': True, 'state': GREEN, 'why': 'no %s folder on this machine' % dirname})
            continue
        try:
            out.append(seat_reading(d, seat, day))
        except Exception as e:                           # noqa: BLE001 - one seat never blinds the others
            out.append({'seat': seat, 'error': (str(e)[:120] or type(e).__name__)})
    return out


def selftest():
    import tempfile
    bad = []

    def t(c, m):
        print(('ok   ' if c else 'FAIL ') + m)
        if not c:
            bad.append(m)

    def asst(ts, ctx, rid, side=False):
        return json.dumps({'type': 'assistant', 'timestamp': ts, 'isSidechain': side, 'requestId': rid, 'message': {'id': 'm' + rid, 'usage': {
            'input_tokens': 2, 'cache_creation_input_tokens': 0, 'cache_read_input_tokens': ctx - 2}}}, separators=(',', ':'))

    def comp(ts, pre, side=False):
        return json.dumps({'type': 'system', 'subtype': 'compact_boundary', 'timestamp': ts, 'isSidechain': side,
                           'compactMetadata': {'preTokens': pre, 'postTokens': 20000}}, separators=(',', ':'))
    day = '2026-12-09'
    with tempfile.TemporaryDirectory() as tmp:
        base = os.path.join(tmp, '.claude-x')
        sess = os.path.join(base, 'projects', 'p')
        os.makedirs(os.path.join(sess, 's1', 'subagents'))
        with open(os.path.join(sess, 's1.jsonl'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(asst('%sT09:%02d:00.000Z' % (day, i), 500000 + i, 'r%d' % i) for i in range(1, 6)) + '\n')
        sub = []
        for i in range(1, 9):
            sub.append(asst('%sT10:%02d:00.000Z' % (day, i), 60000 + i, 'q%d' % i, True))
            if i in (2, 4, 6):
                sub.append(comp('%sT10:%02d:30.000Z' % (day, i), 68000, True))
        with open(os.path.join(sess, 's1', 'subagents', 'agent-a1.jsonl'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(sub) + '\n')
        with open(os.path.join(base, 'settings.json'), 'w', encoding='utf-8') as f:
            json.dump({'modelSettings': {'m': {'autoCompactWindow': 100000}}}, f)
        cut = calendar.timegm(time.strptime(day, '%Y-%m-%d')) + 3600
        for root, _, names in os.walk(base):
            for n in names:
                os.utime(os.path.join(root, n), (cut, cut))
        r = seat_reading(base, 'x', day)
        t(r['calls'] == 5 and r['median'] == 500003 and r['state'] == RED and 'median context 500K' in r['why'], 'a median of 500K is RED')
        t(r['caps'] == [('modelSettings.m.autoCompactWindow', 100000)] and 'autoCompactWindow' in r['why'], 'a numeric autoCompactWindow is RED, named')
        t(r['sub_loop'] == ['agent-a1'] and r['sub_low'] == ['agent-a1'] and r['sub_compactions'] == 3, 'a sub-agent compacting 3 times within 10 calls is RED, under 100K seen')
        os.remove(os.path.join(base, 'settings.json'))
        r = seat_reading(base, 'x', day)
        t(r['caps'] == [] and r['state'] == RED, 'no settings file: no cap, the other reds stand')
    print('CONTEXT-LOAD SELFTEST: ' + ('ok' if not bad else 'FAILED %d' % len(bad)))
    return 1 if bad else 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    day = argv[argv.index('--day') + 1] if '--day' in argv and argv.index('--day') + 1 < len(argv) else None
    only = argv[argv.index('--seat') + 1] if '--seat' in argv and argv.index('--seat') + 1 < len(argv) else None
    t0 = time.time()
    rs = [r for r in all_seats(day) if not only or r['seat'] == only]
    if '--json' in argv:
        print(json.dumps(rs, indent=1, default=str))
        return 0
    for r in rs:
        if r.get('error') or r.get('absent'):
            print('%-15s %s' % (r['seat'], r.get('error') or r['why']))
            continue
        k = lambda v: '-' if v is None else '%.0fK' % (v / 1000.0)   # noqa: E731
        print('%-15s %-5s calls %d, compactions %d, median %s, max %s, start load %s (%d) | sub-agents %d, compacted %d, under 100K %d, looping %d | %s'
              % (r['seat'], r['state'], r['calls'], r['compactions'], k(r['median']), k(r['max']), k(r['start_load']), r['starts'],
                 r['sub_files'], r['sub_compactions'], len(r['sub_low']), len(r['sub_loop']), r['why']))
    print('read %d seat(s) in %.1f s' % (len(rs), time.time() - t0))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
