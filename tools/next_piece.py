#!/usr/bin/env python3
"""next_piece.py - the leader's wake routine: smoke test, watchdog, refill, and the NEXT PIECE (engine, 2026-10-31).

The admin 10-31: "you go idle ... study and fix your logic". The study (Anthropic's long-running-agent harness notes, the Ralph-loop and hand-over write-ups, the
Stop hook's own text) says the same four things: keep the work as a feature list in a FILE that only moves by evidence, begin every session with a smoke test,
decide 'done' from the file and not from the agent's feeling, and write what is established vs only hypothesis before a hand-over. My failures this day were each
one of those missing: the queue ran dry (no refill check), two hunts stalled for 5 hours (no watchdog), results sat unsent (no 'ready' list), waiting was counted
as work (no rule that a turn may end only when the list has no pending row).

    python tools/next_piece.py          run at the START of every wake and BEFORE any stop: prints the smoke test, the watchdog, then NEXT PIECES
    python tools/next_piece.py --can-stop   exit 0 only when no row is pending (every row verified or blocked on a named owner / time)
    python tools/next_piece.py --selftest

The list is ~/B4L/agents/engine/EXPLORE.json (only status and evidence change; a row is never deleted). Statuses: pending | running | verified | blocked
(blocked needs waits_on). 'running' rows are NOT work for me to wait on: the printout still names the next pending row, and a stop is allowed only with none.
"""
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = os.path.expanduser(os.environ.get('B4L_EXPLORE', '~/B4L/agents/engine/EXPLORE.json'))
HUNT_WATCH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hunt_watch.py')   # 11-05: the homes, current world only
MIN_WORKING = 8           # seats working across the five kept runners under which the fleet counts as starved


def load(path=LIST):
    return json.load(open(path, encoding='utf-8'))['rows']


def pending(rows):
    """pending rows by priority; a blocked row without waits_on counts as pending (an unnamed block is a stop in disguise)"""
    out = [r for r in rows if r['status'] == 'pending' or (r['status'] == 'blocked' and not r.get('waits_on'))]
    return sorted(out, key=lambda r: (r.get('pri', 9), r['id']))


def working(table):
    """seats working across runners 0,1,2 from `fleet_queue status` text"""
    n = 0
    for ln in table.splitlines():
        m = re.match(r'\s*r([012])\s.*?(\d+) of (\d+) agents working', ln)
        if m:
            n += int(m.group(2))
    return n


def open_cards(table):
    """open cards across runners 0,1,2 from `fleet_queue status` text (the third number of a runner's row)"""
    n = 0
    for ln in table.splitlines():
        m = re.match(r'\s*r([012])\s+(\d+)\s+(\d+)\s', ln)
        if m:
            n += int(m.group(3))
    return n


def run(cmd, timeout=240):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout, cwd=ROOT)
        return (r.stdout or '') + (r.stderr or '')
    except Exception as e:                         # noqa: BLE001 (a probe must never stop the routine)
        return 'ERR %s' % e


def smoke():
    out = []
    t = run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'status'])
    w = working(t)
    if os.path.exists(os.path.expanduser('~/B4L/agents/engine/FLEET_OFF')):    # the admin's stop (11-01): no refill while the AI fleet is OFF
        out.append('SEATS   %d working: the AI fleet is OFF by order of the admin (FLEET_OFF); no refill until master_builds/FLEET_GOAL.md cards are shown' % w)
    else:
        o = open_cards(t)
        # 11-02: 0 seats with 646 open cards was a window restart, not a dry queue: refill only when the cards are few
        why = 'ok' if w >= MIN_WORKING else ('(STARVED: run tools/card_refill.py now)' if o < 12 * 3 else
                                            '(%d open cards: the windows are not taking them; check the windows, a refill does not help)' % o)
        out.append('SEATS   %d working on r0,r1,r2 %s' % (w, why))
    ps = run(['powershell', '-NoProfile', '-Command', "(Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -match 'cc.py wake --as engine( |$)' } | Measure-Object).Count"], 30).strip()
    out.append('WAITER  %s DM waiter process(es) %s' % (ps, '' if ps and ps != '0' else '(NOT ARMED: re-arm it)'))
    st = os.path.expanduser('~/B4L/agents/engine/orchestrator_state.json')
    try:
        o = json.load(open(st, encoding='utf-8'))
        out.append('ORCH    %s working %s of %s, dead %s, last actions: %s' % (o.get('at'), o.get('working'), o.get('seats'), o.get('dead'), '; '.join(o.get('actions') or []) or 'none'))
    except (OSError, ValueError, KeyError):
        out.append('ORCH    NO STATE FILE: start tools/fleet_orchestrator.py (hidden)')
    if os.path.exists(HUNT_WATCH):
        hw = [ln for ln in run([sys.executable, '-X', 'utf8', HUNT_WATCH], 150).splitlines() if re.match(r'(STALL|READY|IDLE)\b', ln)]
        out.extend('HUNTS   ' + ln[:200] for ln in hw[:8])
        if not hw:
            out.append('HUNTS   nothing stalled, nothing ready')
    return out


def selftest():
    rows = [{'id': 'A', 'pri': 2, 'status': 'pending'}, {'id': 'B', 'pri': 1, 'status': 'pending'}, {'id': 'C', 'pri': 1, 'status': 'running'},
            {'id': 'D', 'pri': 1, 'status': 'blocked', 'waits_on': 'bot'}, {'id': 'E', 'pri': 1, 'status': 'blocked'}, {'id': 'F', 'pri': 1, 'status': 'verified'}]
    assert [r['id'] for r in pending(rows)] == ['B', 'E', 'A'], pending(rows)
    assert pending([r for r in rows if r['id'] in ('C', 'D', 'F')]) == []
    tbl = '  r0  4  4  10 (5)  running at x, 4 of 9 agents working, run 1\n  r4  5  3  4 (3)  ended, 0 of 5 agents working\n  r8  1  0  1 (1)  running at x, 2 of 9 agents working, run 2'
    assert working(tbl) == 4                                     # r8 is switched off since 10-31: only r0, r1, r2 count
    p = os.path.join(os.environ.get('TEMP', '/tmp'), 'explore_selftest.json')
    json.dump({'rows': rows}, open(p, 'w'))
    assert len(load(p)) == 6
    os.remove(p)
    print('NEXT_PIECE SELFTEST: 4 of 4')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    rows = load()
    todo = pending(rows)
    if argv[:1] == ['--can-stop']:
        print('CAN STOP' if not todo else 'DO NOT STOP: %d pending (%s)' % (len(todo), ', '.join(r['id'] for r in todo[:5])))
        return 0 if not todo else 1
    print('== %s ==' % time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()))
    for ln in smoke():
        print(ln)
    by = {}
    for r in rows:
        by[r['status']] = by.get(r['status'], 0) + 1
    print('LIST    %s' % by)
    for r in todo[:3]:
        print('NEXT    %s [p%s] %s' % (r['id'], r.get('pri'), (r.get('what') or r.get('title') or '')[:230]))   # a row may carry title, not what
    if not todo:
        print('NEXT    none pending: write the next rows into EXPLORE.json from the newest answers and hunt results (that IS the next piece)')
    for r in rows:
        if r['status'] == 'blocked' and r.get('waits_on'):
            print('BLOCKED %s waits on %s' % (r['id'], r['waits_on']))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
