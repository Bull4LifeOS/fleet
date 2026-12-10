"""THE ROOMS' HEALTH (engine 10-26, the admin: "review the health of the fleet and optimize from the errors"): every agent
of every room run saved on the loop box in the last N hours, with WHY each seat ended. Piped to the box's python by
tools/live_loop_feed.py (read only; the box needs no copy):
    ssh <box> python3 - [hours] < tools/room_errors.py
Prints one JSON line: per provider|model the seats, seats that did no work, answers, passes, minutes, limit ends, and the
reasons; and the reasons over the whole fleet. A reason is one of a few plain kinds, so the page can count them.

USEFUL, NOT ONLY PASSED (engine 10-27): `passed` is the room's own count, the tasks whose judge said PASS. A layer task
never says PASS: its good answer is CARRIES (or WEAK) INFORMATION. So `passed` showed beam and laguna at 1 in 376 answers
while, by their ledgers, 94 % and 91 % of the tasks they touched got a good verdict. From the rooms' ledgers each model
also gets: `tasks` (distinct tasks it answered), `useful` (of them, the tasks with a PASS, CARRIES or WEAK verdict),
`broken` (answers the judge could not use: ERROR, VOID, REFUSED, TIMEOUT, FAIL) and `verdicts` (the mix).
"""
import glob
import json
import os
import re
import sys
import time

HOURS = float(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] not in ('-', '--selftest') else 12
ROOT = os.path.expanduser('~/engine_loop/loop2/rooms')
KINDS = (   # (kind, pattern over the agent's last log lines), first match wins
    ('daily cap (429 for the day)', r'per-day|per day|free-models-per-day|Limit resets at 00:00'),
    ('rate limit (429)', r'\b429\b|rate.?limit|too many requests'),
    ('needs paid credits (402/403)', r'\b40[23]\b.*(credit|plan|payment|purchase)|insufficient|requires an active'),
    ('price rule refused a paid model', r'REFUSED: an agent runs only on'),
    ('harness gateway did not start', r'Gateway (starting|connection failed)'),
    ('provider error (5xx / timeout)', r'\b50[0234]\b|timed? ?out|timeout|connection (reset|refused)'),
    ('called no tool of the room', r'called no tool of the room'),
)


def kind_of(adir):
    txt = ''
    for f in ('run.log', 'stderr.txt'):
        p = os.path.join(adir, f)
        if os.path.exists(p):
            txt += open(p, encoding='utf-8', errors='replace').read()[-5000:]
    for k, pat in KINDS:
        if re.search(pat, txt, re.I):
            return k
    starts, ends = txt.rfind(' start: agent '), txt.rfind(' end: rc ')
    if starts > ends:                                   # started, never ended: the room's stall rule stopped it (10 min)
        return 'stalled (no answer in 10 minutes)'
    return 'no task reached it' if 'closed: none' in txt or not txt else 'other'


GOOD = ('PASS', 'CARRIES INFORMATION', 'WEAK INFORMATION')
BROKEN = ('ERROR', 'VOID', 'REFUSED', 'TIMEOUT', 'FAIL')


def ledger_rows(run_dir):
    """every row of the room ledgers of one runner's save (room_r7, room_r7_layers, ...)"""
    out = []
    for led in glob.glob(os.path.join(run_dir, 'room_r*', 'ledger.jsonl')):
        try:
            for line in open(led, encoding='utf-8', errors='replace'):
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass
        except OSError:
            pass
    return out


def tally_verdicts(rows, model_of, run_key, tasks, useful, verdicts):
    """adds each ledger row to its model: the task it touched, a useful task, the verdict mix (model_of: agent -> key)"""
    for r in rows:
        k = model_of.get(r.get('agent'))
        if not k:
            continue
        t = '%s|%s' % (run_key, r.get('task'))
        v = str(r.get('verdict') or '?')
        tasks.setdefault(k, set()).add(t)
        verdicts.setdefault(k, {})[v] = verdicts.setdefault(k, {}).get(v, 0) + 1
        if v in GOOD:
            useful.setdefault(k, set()).add(t)


def main():
    since = time.time() - HOURS * 3600
    by_pm, by_kind, runs = {}, {}, 0
    tasks, useful, verdicts = {}, {}, {}
    for sc in glob.glob(os.path.join(ROOT, '*', 'rooms-r*', 'score.json')):
        if os.path.getmtime(sc) < since:
            continue
        try:
            agents = json.load(open(sc)).get('agents') or []
        except Exception:  # noqa: BLE001 (a half-written score is skipped)
            continue
        runs += 1
        rooms = glob.glob(os.path.join(os.path.dirname(sc), 'room_r*'))   # room_r7, room_r7_layers: the agent's own folder
        tally_verdicts(ledger_rows(os.path.dirname(sc)), {a.get('agent'): '%s|%s' % (a.get('provider'), a.get('model')) for a in agents},
                       os.path.dirname(sc), tasks, useful, verdicts)
        for a in agents:
            # a slot that swapped did its work on earlier models: its stints (10-28 score.json) say which; an older score has
            # none, and its whole run goes to its last model
            stints = a.get('stints') or [a]
            for x in [x for x in stints[:-1] if x.get('answers') or x.get('minutes')]:
                k = '%s|%s' % (x.get('provider'), x.get('model'))
                s = by_pm.setdefault(k, {'provider': x.get('provider'), 'model': x.get('model'), 'harness': None,
                                         'seats': 0, 'idle_seats': 0, 'answers': 0, 'passed': 0, 'minutes': 0.0,
                                         'rate_ends': 0, 'useful_stint': 0, 'kinds': {}})
                s['seats'] += 1
                for f in ('answers', 'passed', 'rate_ends', 'useful_stint'):
                    s[f] += int(x.get(f if f != 'useful_stint' else 'useful') or 0)
                s['minutes'] += float(x.get('minutes') or 0)
            last = stints[-1]
            k = '%s|%s' % (a.get('provider'), a.get('model'))
            s = by_pm.setdefault(k, {'provider': a.get('provider'), 'model': a.get('model'), 'harness': a.get('harness'),
                                     'seats': 0, 'idle_seats': 0, 'answers': 0, 'passed': 0, 'minutes': 0.0,
                                     'rate_ends': 0, 'useful_stint': 0, 'kinds': {}})
            s['harness'] = s['harness'] or a.get('harness')
            s['seats'] += 1
            for f in ('answers', 'passed', 'rate_ends', 'useful_stint'):
                s[f] += int(last.get(f if f != 'useful_stint' else 'useful') or 0)
            s['minutes'] += float(last.get('minutes') or 0)
            if not (last.get('answers') or last.get('tool_calls')):
                s['idle_seats'] += 1
                ad = next((d for d in (os.path.join(r, 'agents', a.get('agent', '')) for r in rooms) if os.path.isdir(d)), '')
                kd = kind_of(ad) if ad else 'never started (no task for it)'
                s['kinds'][kd] = s['kinds'].get(kd, 0) + 1
                by_kind[kd] = by_kind.get(kd, 0) + 1
    for k, s in by_pm.items():
        s['minutes'] = round(s['minutes'], 1)
        v = verdicts.get(k) or {}
        s['tasks'], s['useful'] = len(tasks.get(k) or ()), len(useful.get(k) or ())
        s['broken'] = sum(n for x, n in v.items() if x in BROKEN)
        s['verdicts'] = dict(sorted(v.items(), key=lambda x: -x[1])[:6])
    rows = sorted(by_pm.values(), key=lambda s: (-s['seats'], s['model'] or ''))
    print(json.dumps({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'hours': HOURS, 'runs': runs,
                      'kinds': dict(sorted(by_kind.items(), key=lambda x: -x[1])), 'models': rows}))


def selftest():
    """the verdict tally on planted rows: a layer task with CARRIES is useful though it never says PASS"""
    tasks, useful, verdicts = {}, {}, {}
    rows = [{'agent': 'a', 'task': 'L1', 'verdict': 'NO INFORMATION'}, {'agent': 'a', 'task': 'L1', 'verdict': 'CARRIES INFORMATION'},
            {'agent': 'a', 'task': 'L2', 'verdict': 'VOID'}, {'agent': 'b', 'task': 'C1', 'verdict': 'PASS'},
            {'agent': 'z', 'task': 'X', 'verdict': 'PASS'}]
    tally_verdicts(rows, {'a': 'p|beam', 'b': 'p|ds'}, 'run1', tasks, useful, verdicts)
    ok = (len(tasks['p|beam']) == 2 and len(useful['p|beam']) == 1 and len(useful['p|ds']) == 1 and 'p|' not in str(list(tasks))[:0]
          and verdicts['p|beam'] == {'NO INFORMATION': 1, 'CARRIES INFORMATION': 1, 'VOID': 1} and len(tasks) == 2)
    # a slot that did its work on one model and then swapped onto a second that did nothing: the work stays the first's
    import contextlib
    import io
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp()
    old_root = globals()['ROOT']
    try:
        d = os.path.join(tmp, 'run1', 'rooms-r3')
        os.makedirs(d)
        ag = {'agent': 'engine_x31', 'provider': 'orca', 'model': 'hy4', 'harness': 'hermes', 'answers': 31, 'passed': 2,
              'tool_calls': 119, 'minutes': 58.8, 'stints': [
                  {'provider': 'opencode', 'model': 'ds', 'answers': 31, 'passed': 2, 'tool_calls': 119, 'minutes': 50.0},
                  {'provider': 'orca', 'model': 'hy4', 'answers': 0, 'passed': 0, 'tool_calls': 0, 'minutes': 0}]}
        json.dump({'agents': [ag]}, open(os.path.join(d, 'score.json'), 'w'))
        globals()['ROOT'] = tmp
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            main()
        m = {r['model']: r for r in json.loads(out.getvalue())['models']}
        ok2 = m['ds']['answers'] == 31 and m['ds']['passed'] == 2 and m['hy4']['answers'] == 0 and m['hy4']['idle_seats'] == 1
    finally:
        globals()['ROOT'] = old_root
        shutil.rmtree(tmp, ignore_errors=True)
    print('room_errors selftest: %d of 2' % (int(ok) + int(ok2)))
    return 0 if ok and ok2 else 1


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--selftest':
        sys.exit(selftest())
    main()
