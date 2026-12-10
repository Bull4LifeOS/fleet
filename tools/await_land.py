#!/usr/bin/env python3
"""await_land.py - wait for a READY to land OR to be answered with a FIX, and say which (engine 11-22).

Measured 11-22 01:43Z-01:58Z: the lander answered engine's READY (SWEEP-FRESH-VENV) with a FIX on the row - red at the
tool's own --selftest - and engine's wait loop only asked git 'is the sha on origin/master?', so the FIX sat unread for
15 minutes while engine waited. The lander does not DM engine on a red (no test wakes), so the row is where the answer
is. This waits on both: the sha reaching origin/master, or a FIX/void line newer than the READY on the row.

    python -X utf8 -B tools/await_land.py <row id> <sha> [--minutes 10]
        exit 0 LANDED, 3 FIX (the FIX text printed), 4 still waiting when the minutes ran out
    python -X utf8 -B tools/await_land.py --selftest
"""
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}


def landed(sha, run=None):
    run = run or (lambda argv: subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=120, **NOWIN))
    run(['git', 'fetch', '-q', 'origin'])
    return run(['git', 'merge-base', '--is-ancestor', sha, 'origin/master']).returncode == 0


def answer(events, sha):
    """the newest FIX or void line on the row that names this sha (or comes after its READY), else None"""
    ready_at, out = '', None
    for e in sorted(events or [], key=lambda e: str(e.get('at') or '')):
        note = str((e.get('data') or {}).get('note') or '')
        if note.startswith('READY') and sha[:8] in note:
            ready_at, out = str(e.get('at') or ''), None
        elif ready_at and str(e.get('at') or '') >= ready_at and (note.startswith('FIX') or note.lower().startswith('void')):
            out = note
    return out


def wait(row, sha, minutes, events_of, is_landed, sleep=time.sleep, clock=time.time, every=25.0):
    """-> ('LANDED', None) | ('FIX', text) | ('WAITING', None)"""
    end = clock() + 60.0 * minutes
    while True:
        if is_landed(sha):
            return 'LANDED', None
        fx = answer(events_of(row), sha)
        if fx:
            return 'FIX', fx
        if clock() >= end:
            return 'WAITING', None
        sleep(every)


def selftest():
    ok, n = 0, 0

    def t(cond, what):
        nonlocal ok, n
        n += 1
        ok += 1 if cond else 0
        print(('ok   ' if cond else 'FAIL ') + what)
    ev = [{'at': '01:40', 'data': {'note': 'READY engine/x 532ed72f1e36'}},
          {'at': '01:43', 'data': {'note': 'FIX engine/x 532ed72f1e36: red at tools/x.py --selftest'}}]
    t(answer(ev, '532ed72f1e36').startswith('FIX'), 'a FIX after the READY is the answer (the 01:43Z one sat unread 15 min)')
    t(answer(ev + [{'at': '02:01', 'data': {'note': 'READY engine/x 67c4e0f5d1e7'}}], '67c4e0f5d1e7') is None,
      'a FIX before a newer READY of another sha does not answer the new one')
    t(answer([{'at': '01:00', 'data': {'note': 'FIX old'}}, {'at': '01:40', 'data': {'note': 'READY engine/x abcdef12'}}], 'abcdef12') is None,
      'a FIX older than the READY is not its answer')
    clk = [0.0]
    r = wait('t', 'abcdef12', 1, lambda row: ev, lambda s: False, sleep=lambda s: clk.__setitem__(0, clk[0] + s), clock=lambda: clk[0])
    t(r == ('WAITING', None), 'no FIX for this sha and not landed: waiting when the minutes run out')
    r = wait('t', '532ed72f1e36', 1, lambda row: ev, lambda s: False, sleep=lambda s: None, clock=lambda: 0.0)
    t(r[0] == 'FIX', 'a FIX ends the wait at once')
    r = wait('t', 'x', 1, lambda row: [], lambda s: True, sleep=lambda s: None, clock=lambda: 0.0)
    t(r == ('LANDED', None), 'a landed sha ends the wait')
    # FREE-PLANTS tools-await-land (row t_261123163927310061): the seven PROVEN plants of
    # atlas/current/audit/atlas-current-audit-free-mutate-tools-await-land.md - each kills its own named mutant.
    t((answer([{'at': '01:43', 'data': {'note': 'FIX engine/x 532ed72f1e36: red'}}, {'at': '01:40', 'data': {'note': 'READY engine/x 532ed72f1e36'}}], '532ed72f1e36') or '').startswith('FIX'), 'events out of order still answer: the walk sorts by time, not arrival')
    t(answer([{'at': '01:40', 'data': {'note': 'READY engine/x abcdef12'}}, {'at': '01:41', 'data': {'note': 'FIX abcdef12: red at x'}}, {'at': '01:42', 'data': {'note': 'just a note that mentions READY abcdef12'}}], 'abcdef12') == 'FIX abcdef12: red at x', 'only a note that STARTS with READY marks the ready point')
    t(answer([{'at': '01:40', 'data': {'note': 'READY engine/x abcdef12'}}, {'at': '01:40', 'data': {'note': 'FIX abcdef12: same instant'}}], 'abcdef12') is not None, 'a FIX stamped exactly with its READY answers it (>=, not >)')
    t(answer([{'at': '01:40', 'data': {'note': 'READY engine/x abcdef12'}}, {'at': '01:41', 'data': {'note': 'VOIDED: twin row'}}], 'abcdef12') is not None, 'a void after the READY answers it too, not only a FIX')
    t(landed('a', run=lambda argv: __import__('types').SimpleNamespace(returncode=0)) is True and landed('a', run=lambda argv: __import__('types').SimpleNamespace(returncode=1)) is False, 'landed is the git exit code: 0 means ancestor')
    t(answer([{'at': '01:40', 'data': {'note': 'READY engine/x abcdef12'}}, {'at': '01:41', 'data': {'note': 'FIX abcdef12: red'}}], 'abcdef1234567890') is not None, 'the READY answers a longer sha by its 8-char prefix')
    t(main(['x']) == 2, 'a row without a sha prints usage and exits 2')
    print('AWAIT LAND SELFTEST: %d of %d' % (ok, n))
    return 0 if ok == n else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if len(argv) < 2:
        print(__doc__)
        return 2
    row, sha = argv[0], argv[1]
    minutes = float(argv[argv.index('--minutes') + 1]) if '--minutes' in argv else 10.0
    sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
    import cc
    h = cc.Hub('engine')
    def events_of(r):
        try:
            return ((h.call('/api/v2/tasks/' + r) or {}).get('task') or {}).get('events') or []
        except BaseException as e:                         # noqa: BLE001 - a hub error is no answer: keep waiting on git
            print('row %s: not readable (%s); waiting on git alone' % (r, str(e)[:80]))
            return []
    state, text = wait(row, sha, minutes, events_of, landed)
    print('%s %s %s%s' % (state, row, sha[:8], (': ' + text[:400]) if text else ''))
    return {'LANDED': 0, 'FIX': 3}.get(state, 4)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
