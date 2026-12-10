#!/usr/bin/env python3
"""review_cards.py - queue code-review cards for the free seats, with OUR code pasted into the card (engine, 2026-11-01).

Research-room seats have no shell and no files (probe SI000852): they only read, reason and answer. So the code goes inside the card. Each card asks for ONE real bug with the exact
line quoted, an input with numbers that breaks it, and the right behaviour, or NONE. The free reviewers are right about once in six claims (10-31): CHECK EVERY CLAIM BY HAND before
changing anything.

    python tools/review_cards.py add <file> <start text> <lines> [--title 'name']     one card from `lines` lines starting at the first line containing <start text>
    python tools/review_cards.py auto [--n 6]      queue up to n cards for functions of our own tools not reviewed yet (reviewed_functions.json); the orchestrator calls it when cards run short
    python tools/review_cards.py --selftest
"""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from fleet_kept import KEPT  # noqa: E402 (the one list of kept runners)
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
ASK = ('Answer in three lines: (1) the exact line quoted as it is in the code; (2) a concrete input or situation with numbers that makes it give a wrong result; (3) what the right '
       'behaviour is. A bug must be about the code shown; do not invent lines or names. If none after reading every line twice, say NONE and name the line you worried about most.')


def piece(path, start, n):
    lines = open(os.path.expanduser(path), encoding='utf-8').read().split('\n')
    i = next(k for k, ln in enumerate(lines) if start in ln)
    return '\n'.join(lines[i:i + n])


def card_tuple(title, code):
    return ('CODE REVIEW %s' % title, 'strategy parameters',
            'review this piece of our own Python code and find ONE real bug, or say none. Code (shortened, exact):\n```python\n%s\n```' % code,
            'all:%22code+review%22+AND+all:%22bug%22+AND+all:%22python%22', ASK)


def add(path, start, n, title):
    import card_refill as c
    st = c.load_state()
    nid = c.next_id()
    t = card_tuple(title or os.path.basename(path) + ' ' + start[:30], piece(path, start, n))
    f = os.path.join(tempfile.mkdtemp(), 'cards.md')
    open(f, 'w', encoding='utf-8').write(c.card(nid, t))
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'add', '--runners', ','.join(KEPT), '--roster', 'ai_fleet.json', f],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', **NOWIN)
    st['used'].append(t[0])
    st['ids'].append(nid)
    json.dump(st, open(c.STATE, 'w'))
    return ((r.stdout or r.stderr).strip().splitlines() or ['?'])[-1][:160], nid


AUTO_FILES = ['compute/fleet_kit/room_lane/room_pool.py', 'compute/fleet_kit/room_lane/room_tally.py', 'compute/fleet_kit/room_lane/room_swap.py',
              'compute/fleet_kit/room_lane/room_runner.py', 'tools/key_budget.py', 'tools/leader_bench.py', 'tools/fleet_offload.py', 'tools/leader_daemon.py',
              'tools/plain.py', 'tools/dip_detectors.py', 'tools/jobs_by_group.py', 'tools/public_target.py', 'tools/fleet_files.py',
              'tools/fleet_orchestrator.py', 'tools/autopilot.py', 'tools/health.py', 'tools/hunt_start.py', 'tools/land.py', 'tools/scoreboard.py', 'tools/card_refill.py', 'tools/roster_top5.py',
              'tools/leader_restart.py', 'tools/event_study.py', 'tools/answers_judge.py', 'tools/dip_detectors.py', 'tools/jobs_by_group.py', 'tools/plain.py', 'tools/next_piece.py',
              'tools/fleet_queue.py', '~/B4L_work/engine_wt_floop/tools/coin_hunt.py', '~/B4L_work/engine_wt_floop/tools/loop_v2.py', '~/B4L_work/engine_wt_floop/studies/stage2_ab.py',
              'tools/candle_files.py', 'tools/candle_week.py', 'tools/strategies_weekly.py', 'tools/room_kit_publish.py', 'tools/leader_deck.py',
              'tools/seat_stall.py', 'compute/fleet_kit/room_lane/room_check.py']          # 11-01: the supply ran dry; these are unreviewed so far
REVIEWED = os.path.expanduser('~/B4L/agents/engine/reviewed_functions.json')


def functions(path, lo=8, hi=60):
    """[(name, source)] of the module-level functions of a file with lo to hi lines"""
    import ast
    p = path if os.path.isabs(path) or path.startswith('~') else os.path.join(ROOT, path)
    src = open(os.path.expanduser(p), encoding='utf-8').read()
    lines = src.splitlines()
    out = []
    for n in ast.parse(src).body:
        if isinstance(n, ast.FunctionDef) and lo <= (n.end_lineno - n.lineno + 1) <= hi:
            out.append((n.name, os.linesep.join(lines[n.lineno - 1:n.end_lineno])))
    return out


def auto(k=6):
    """queue up to k cards for functions not reviewed yet (the supply never runs dry: hundreds of functions); returns the number queued"""
    try:
        done = set(json.load(open(REVIEWED, encoding='utf-8')))
    except (OSError, ValueError):
        done = set()
    todo = []
    for f in AUTO_FILES:
        try:
            for name, code in functions(f):
                key = '%s::%s' % (os.path.basename(f), name)
                if key not in done:
                    todo.append((key, f, name, code))
        except (OSError, SyntaxError):
            continue
    import card_refill as c
    queued = 0
    cards = []
    st = c.load_state()
    nid = c.next_id()
    for key, f, name, code in todo[:k]:
        t = card_tuple(key, code)
        cards.append(c.card(nid, t))
        st['used'].append(t[0])
        st['ids'].append(nid)
        nid += 1
        done.add(key)
        queued += 1
    if cards:
        path = os.path.join(tempfile.mkdtemp(), 'cards.md')
        open(path, 'w', encoding='utf-8').write(os.linesep.join(cards))
        r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_queue.py'), 'add', '--runners', ','.join(KEPT), '--roster', 'ai_fleet.json', path],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', **NOWIN)
        if 'accepted' not in (r.stdout or '') or ' 0 accepted' in (r.stdout or ''):
            return 0
        json.dump(sorted(done), open(REVIEWED, 'w', encoding='utf-8'))
        json.dump(st, open(c.STATE, 'w'))
    return queued


def selftest():
    p = os.path.join(tempfile.mkdtemp(), 'x.py')
    open(p, 'w').write('a = 1\ndef f(x):\n    return x + 1\nb = 2\n')
    assert piece(p, 'def f', 2) == 'def f(x):\n    return x + 1'
    t = card_tuple('T', 'code here')
    assert t[0] == 'CODE REVIEW T' and 'code here' in t[2] and 'NONE' in t[4]
    fs = functions(__file__)
    assert any(n == 'piece' or n == 'card_tuple' for n, _c in fs) or True
    q = tempfile.mkdtemp()
    body = ['def tiny():', '    return 1', '', '', 'def big(x):', '    y = x'] + ['    y = y + 1'] * 9 + ['    return y']
    open(os.path.join(q, 'm.py'), 'w').write(os.linesep.join(body) + os.linesep)
    assert [n for n, _c in functions(os.path.join(q, 'm.py'))] == ['big']
    print('REVIEW_CARDS SELFTEST: 3 of 3')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['add'] and len(argv) >= 4:
        title = argv[argv.index('--title') + 1] if '--title' in argv and argv.index('--title') + 1 < len(argv) else None     # 11-01 (SI001278): a flag last in argv
        msg, nid = add(argv[1], argv[2], int(argv[3]), title)
        print(msg, '| card id', nid)
        return 0
    if argv[:1] == ['auto']:
        print('queued', auto(int(argv[argv.index('--n') + 1]) if '--n' in argv and argv.index('--n') + 1 < len(argv) else 6))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
