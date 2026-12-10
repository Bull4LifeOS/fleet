#!/usr/bin/env python3
"""vitals_reds_live.py - a fresh read of the hourly vitals record's RED meters, run by a job every 300 s.

The Stop hold (tools/lead_hold.py) re-reads a red older than RECHECK_AFTER_S live through live_state(), which runs
vitals.py --only <name> - a ~10 s start-up dominated run that spent the hook's 22 s budget 4 times on the night of
12-01/02, so a stale red held while the live meter had already cleared. This tool runs once every 300 s (a new job,
class light: cpu waited behind long runs, engine 12-02): it reads the NEWEST vitals.jsonl record's RED meter names (VITALS-REDS-ONLY 12-07: ambers never hold), runs ONE vitals.py --only <those
names>, and writes ~/B4L/agents/engine/state/vitals_live_reds.json atomically:
    {at, meters: {name: GREEN|AMBER|RED|BLIND}}
With nothing red or amber in the record it writes the empty map and spends no vitals run. lead_hold.still_red reads
this file first (under 10 min old) and spends no vitals time; a stale file falls back to live_state().

The hourly vitals job and vitals.jsonl are exactly as they are: this job never appends to vitals.jsonl.

    python -X utf8 -B tools/vitals_reds_live.py --selftest
    python -X utf8 -B tools/vitals_reds_live.py           one pass, writes the state file
    python -X utf8 -B tools/vitals_reds_live.py --job-row  the jobs.json entry (name, every=300, class=light)
"""
import calendar
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vitals as V                     # noqa: E402
from state_io import write_json       # noqa: E402

STATE_DIR = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'state')
STATE_PATH = os.path.join(STATE_DIR, 'vitals_live_reds.json')
VITALS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vitals.py')
STATE_FRESH_S = 10 * 60               # a state file under 10 min old answers a meter without a vitals run
# VITALS-LIVE-TIMEOUT (engine 12-03, row t_26120319481942fd11; forge 94508): the one --only run had 90 s and died with
# TimeoutExpired at 19:41Z, when the laptop ran two study runs and a GPU hunt; each of the 6 amber meters measured
# 21-27 s alone at that hour. The job runs every 300 s, so the run gets 240 s, and a run past it keeps the last state file
# as it is (it ages out to live_state() after STATE_FRESH_S) instead of failing the job.
RUN_TIMEOUT_S = 240


# VITALS-REDS-ONLY (engine 12-07, the admin: "you have hooks that time out you should fix that"): the job re-read every
# RED and AMBER meter each 300 s, but its one reader (lead_hold.still_red) asks only about REDs - an AMBER lets go. With 7
# ambers and 1 red on 12-07 each run took 242 s median and up to 2.8 GB, so the "light" job was busy 14.7 of 18.3 h and
# stacked disk load under the seats' hook starts (every hook timed out together 18:08-18:13Z). Reds only now.
def _red_names(reading):
    """the meter names that are RED in the newest record (an AMBER never holds, so it is never re-read)"""
    out = []
    for m in (reading or {}).get('meters') or []:
        if m.get('state') == V.RED:
            n = m.get('name')
            if n:
                out.append(n)
    return out


def run_once(reading=None, run=None):
    """one pass: read the newest record's red names (or `reading` when given), run ONE vitals --only, write the
    state file atomically. With nothing red or amber, writes the empty map and spends no vitals run. -> the state dict"""
    run = run or subprocess.run
    reading = reading if reading is not None else V.last_reading()
    names = _red_names(reading)
    meters = {}
    if names:
        try:
            res = run([sys.executable, '-X', 'utf8', '-B', VITALS, '--only', ','.join(names)],
                      capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=RUN_TIMEOUT_S)
        except subprocess.TimeoutExpired:
            print('vitals_reds_live: vitals --only %s ran past %d s; the last state file is kept' % (','.join(names), RUN_TIMEOUT_S))
            return {'at': None, 'meters': {}, 'timeout': True}
        for line in str(res.stdout or '').splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[0] in (V.GREEN, V.AMBER, V.RED, 'BLIND'):
                meters[parts[1]] = parts[0]
        if not meters:   # a crash or a missing vitals.py answers nothing: it must not replace the last good file
            print('vitals_reds_live: vitals --only %s named no meter; the last state file is kept. %s' % (
                ','.join(names), str(getattr(res, 'stderr', '') or '').strip()[-300:]))
            return {'at': None, 'meters': {}, 'failed': True}
    state = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'meters': meters}
    os.makedirs(STATE_DIR, exist_ok=True)
    write_json(STATE_PATH, state)
    return state


def fresh_state(now=None):
    """{name: state} from the state file when it is under STATE_FRESH_S old and not dated ahead of `now`, else {}
    (stale, future-dated or absent -> live_state())"""
    now = time.time() if now is None else now
    try:
        with open(STATE_PATH, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return {}
    if not isinstance(d, dict):
        return {}
    at = str(d.get('at') or '')[:19]
    try:
        file_at = calendar.timegm(time.strptime(at, '%Y-%m-%dT%H:%M:%S'))   # 'at' is UTC; mktime was 1 h off in summer time
        age = now - file_at
    except (TypeError, ValueError):
        return {}
    if age < 0 or age >= STATE_FRESH_S:   # a file dated ahead of `now` (a moved clock, another box's file) is never fresh
        return {}
    meters = d.get('meters')
    if not isinstance(meters, dict):
        return {}
    return {str(k): str(v) for k, v in meters.items() if k is not None and v is not None}


def job_entry():
    """the ~/B4L/jobs/jobs.json entry for this tool (name, every=300, class=light)"""
    return {'name': 'vitals_reds_live', 'owner': 'engine', 'every': 300, 'limit': RUN_TIMEOUT_S + 10, 'enabled': True,
            'class': 'light', 'why_class': 'VITALS-REDS-LIVE: light, never cpu - the Stop hold needs this cache exactly when long '
                                          'runs hold both cpu slots (12-02 23:08-23:52Z a cleared gpu_duty red stood 45 min)',
            'argv': ['{PY}', '-X', 'utf8', '-B', 'tools/vitals_reds_live.py'],
            'cwd': '{HOME}/Desktop/bull4life_engine_v9',
            'why': 'VITALS-REDS-LIVE (vega, row t_261202083720c72571): every 300 s reads the newest vitals.jsonl record\'s '
                   'red meters and runs ONE vitals.py --only so the hold never spends 10 s re-reading a stale red'}


def selftest(log=print):
    ok = fail = 0

    def t(cond, what):
        nonlocal ok, fail
        ok += 1 if cond else 0
        fail += 0 if cond else 1
        log(('ok   ' if cond else 'FAIL ') + what)

    class _Res:
        def __init__(self, out):
            self.stdout = out

    def rd(at, meters):
        return {'at': at, 'meters': meters}

    t(_red_names(None) == [] and _red_names({'meters': []}) == [],
      '_red_names: nothing to read')
    t(_red_names({'meters': [
        {'name': 'phone_seats', 'state': 'RED'}, {'name': 'gpu_duty', 'state': 'AMBER'},
        {'name': 'ships', 'state': 'GREEN'}]}) == ['phone_seats'],
      '_red_names: RED only - the AMBER gpu_duty is not re-read (the hold lets an amber go), GREEN ships is not named')

    now_s = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    # run_once with nothing red/amber writes the empty map and never calls vitals
    runs = []
    st = run_once(reading=rd(now_s, [{'name': 'phone_seats', 'state': 'GREEN'}, {'name': 'ships', 'state': 'GREEN'}]),
                  run=lambda argv, **kw: (runs.append(argv), _Res(''))[1])
    t(runs == [] and st['meters'] == {} and st['at'][:19] <= time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime()),
      'run_once: nothing red/amber -> empty map, no vitals run')

    # run_once with reds runs ONE vitals --only (the reds comma-joined, the amber left out) and records each meter's state
    runs = []
    fake = 'GREEN phone_seats        14/15          14 of 15\nRED gpu_duty        8 of 15           8 of 15\n'
    st = run_once(reading=rd(now_s, [{'name': 'phone_seats', 'state': 'RED'},
                                     {'name': 'gpu_duty', 'state': 'RED'},
                                     {'name': 'job_load', 'state': 'AMBER'},
                                     {'name': 'ships', 'state': 'GREEN'}]),
                  run=lambda argv, **kw: (runs.append(argv), _Res(fake))[1])
    t(len(runs) == 1 and runs[0][-1] == 'phone_seats,gpu_duty' and '--only' in runs[0],
      'run_once: ONE vitals run with the red names comma-joined, the amber job_load not re-read')
    t(st['meters'] == {'phone_seats': 'GREEN', 'gpu_duty': 'RED'},
      'run_once: parses GREEN/RED per meter from the one vitals run')
    # VITALS-LIVE-TIMEOUT: a run past the budget keeps the state file untouched and returns, never raises
    before = None
    try:
        before = os.path.getmtime(STATE_PATH)
    except OSError:
        pass

    def _late(argv, **kw):
        raise subprocess.TimeoutExpired(argv, kw.get('timeout'))
    try:
        st = run_once(reading=rd(now_s, [{'name': 'phone_seats', 'state': 'RED'}]), run=_late)
        raised = False
    except subprocess.TimeoutExpired:
        st, raised = {}, True
    after = None
    try:
        after = os.path.getmtime(STATE_PATH)
    except OSError:
        pass
    t(not raised and st.get('timeout') is True and before == after,
      'run_once: a vitals run past RUN_TIMEOUT_S returns timeout=True and leaves the state file as it was')
    t(RUN_TIMEOUT_S < job_entry()['every'], 'RUN_TIMEOUT_S stays under the job period')
    # jobs.json entry shape
    je = job_entry()
    t(je['name'] == 'vitals_reds_live' and je['every'] == 300 and je['class'] == 'light'
      and je['argv'][-1] == 'tools/vitals_reds_live.py' and '--only' not in ' '.join(je['argv']),
      'job_entry: vitals_reds_live, every 300 s, class light (no slot), no --only (the job feeds the record, not a meter list)')
    # VITALS-REDS-LIMIT (engine 12-06, measured): the site jobs loop kills a job after its limit in s of NO PROGRESS (no
    # output, no CPU); the one --only run captures its output and waits on reads, so the window must cover RUN_TIMEOUT_S.
    # 12-06 the limit was 60 s, the run took 80 s with 12 red/amber meters, and every pass was killed.
    t(je.get('limit', 0) >= RUN_TIMEOUT_S and je.get('limit', 0) < je.get('every', 0),
      'job_entry: the no-progress window covers the vitals run (limit >= RUN_TIMEOUT_S) and ends before the next pass')
    # fresh_state never trusts a malformed file over a live read, and never raises inside the hook
    now_e = time.time()
    _was = STATE_PATH
    try:
        import tempfile
        tp = os.path.join(tempfile.mkdtemp(), 's.json')
        globals()['STATE_PATH'] = tp
        for raw, why in [('', 'an empty file'), ('not json', 'a non-JSON file'), ('[]', 'a JSON list'),
                         ('"x"', 'a JSON string'), ('{"at": null}', 'no at'), ('{"meters": []}', 'no at'),
                         ('{"at": "not-a-time", "meters": {"m": "GREEN"}}', 'an unparsable at')]:
            with open(tp, 'w', encoding='utf-8') as f:
                f.write(raw)
            t(fresh_state(now_e) == {}, 'fresh_state: %s reads nothing (blind, never a crash)' % why)
        good = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now_e))
        with open(tp, 'w', encoding='utf-8') as f:
            json.dump({'at': good, 'meters': {'phone_seats': 'GREEN', 'x': None}}, f)
        t(fresh_state(now_e) == {'phone_seats': 'GREEN'}, 'fresh_state: a fresh file answers by name; a null value is '
                                                          'not named')
        old = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now_e - STATE_FRESH_S - 60))
        with open(tp, 'w', encoding='utf-8') as f:
            json.dump({'at': old, 'meters': {'phone_seats': 'GREEN'}}, f)
        t(fresh_state(now_e) == {}, 'fresh_state: a file over 10 min old is stale, the live read is asked')
        # a file dated AHEAD of now is never fresh: this bit the lead_hold selftest (row t_261202083720c72571 15:0xZ) -
        # its fixed 2026-11-23 `now` read the live box's 2026-12-02 file as fresh, so a pre-existing check went red on a
        # day the box's own cache had moved. A moved clock or another box's file answers nothing; the live read is asked.
        ahead = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now_e + 120))
        with open(tp, 'w', encoding='utf-8') as f:
            json.dump({'at': ahead, 'meters': {'phone_seats': 'GREEN'}}, f)
        t(fresh_state(now_e) == {}, 'fresh_state: a file dated ahead of now is stale, not fresh')
    finally:
        globals()['STATE_PATH'] = _was
    print('VITALS-REDS-LIVE SELFTEST: %d of %d' % (ok, ok + fail))
    return 0 if fail == 0 else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--job-row' in argv:
        print(json.dumps(job_entry()))
        return 0
    return 1 if run_once().get('failed') else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
