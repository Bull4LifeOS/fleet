#!/usr/bin/env python3
"""leader_bench.py - the leader's own regression bench (engine, 2026-10-29; the admin: make the leader stronger as it goes).

A self-improving worker needs a test that decides: before any change of mine ships, every tool I depend on must still pass its
own selftest, and the count of passes may never fall. This runs each tool's selftest in its own process (a timeout each), reads
"N of M" (or a PASS line), appends the run to ~/B4L/agents/engine/BENCH.jsonl and says which tool fell against the best count
ever seen (the ratchet).

The tool process must exit successfully before its check count can qualify as a pass.

    python tools/leader_bench.py            run the bench; exit 1 when a tool failed or fell below its best count
    python tools/leader_bench.py --list     the tools and their best counts
    python tools/leader_bench.py --selftest

A tool whose folder is missing on this machine is SKIPPED (named), never counted as a pass. Nothing here prints a key or a path
with a user name.
"""
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLOOP = os.path.expanduser('~/B4L_work/engine_wt_floop')
HOME = os.path.expanduser('~/B4L/agents/engine')
HISTORY = os.path.join(HOME, 'BENCH.jsonl')
# (name, folder, command after python, seconds)
TOOLS = [
    ('fleet_queue', ROOT, ['-X', 'utf8', 'tools/fleet_queue.py', '--selftest'], 240),
    ('mine', ROOT, ['-X', 'utf8', 'tools/mine.py', '--selftest'], 60),
    ('leader_deck', ROOT, ['tools/leader_deck.py', '--selftest'], 60),
    ('leader_restart', ROOT, ['tools/leader_restart.py', '--selftest'], 60),
    ('proof_null', FLOOP, ['tools/proof_null.py', '--selftest'], 60),
    ('fleet_plain_names', ROOT, ['-X', 'utf8', 'tools/fleet_plain_names.py', '--selftest'], 60),
    ('roster_top5', ROOT, ['tools/roster_top5.py', '--selftest'], 60),
    ('model_trial', ROOT, ['-X', 'utf8', 'tools/model_trial.py', '--selftest'], 60),
    ('agent_calls', ROOT, ['-X', 'utf8', 'tools/agent_calls.py', '--selftest'], 60),
    ('fleet_hour', ROOT, ['-X', 'utf8', 'tools/fleet_hour.py', '--selftest'], 120),
    ('model_score', ROOT, ['-X', 'utf8', 'tools/model_score.py', '--selftest'], 120),
    ('card_refill', ROOT, ['tools/card_refill.py', '--selftest'], 60),
    ('fleet_orchestrator', ROOT, ['tools/fleet_orchestrator.py', '--selftest'], 60),
    ('scoreboard', ROOT, ['tools/scoreboard.py', '--selftest'], 60),
    ('health', ROOT, ['tools/health.py', '--selftest'], 60),
    ('hunt_start', ROOT, ['tools/hunt_start.py', '--selftest'], 60),
    ('review_cards', ROOT, ['tools/review_cards.py', '--selftest'], 60),
    ('land', ROOT, ['tools/land.py', '--selftest'], 60),
    # BENCH-DROP-AUTOPILOT (engine 11-24 07:4xZ, LEAD-SKILLS-STUDY): tools/autopilot.py runs nowhere - no laptop job, no box cron, no process, last changed 11-15 - and its selftest rotted (KeyError 'CS_'); it left the bench.
    ('leader_restart', ROOT, ['tools/leader_restart.py', '--selftest'], 60),
    ('plain', ROOT, ['tools/plain.py', '--selftest'], 120),
    ('card_supply', ROOT, ['tools/card_supply.py', '--selftest'], 240),   # 78 s measured 11-18 (93 checks): 60 s timed it out
    ('hunt_code_watch', ROOT, ['tools/hunt_code_watch.py', '--selftest'], 60),
    ('leader_daemon', ROOT, ['tools/leader_daemon.py', '--selftest'], 60),
    ('next_piece', ROOT, ['tools/next_piece.py', '--selftest'], 60),
    ('key_budget', ROOT, ['tools/key_budget.py', '--selftest'], 60),
    ('event_study', ROOT, ['tools/event_study.py', '--selftest'], 300),
    ('dip_detectors', ROOT, ['tools/dip_detectors.py', '--selftest'], 120),
    ('fleet_inventory', ROOT, ['tools/fleet_inventory.py', '--selftest'], 60),
    ('vnext_compare', FLOOP, ['tools/vnext_compare.py', '--selftest'], 60),
    ('wt_core_parity', FLOOP, ['tools/wt_core_parity.py', '--selftest'], 120),
    ('coin_hunt', FLOOP, ['tools/coin_hunt.py', '--selftest'], 120),
    ('weekly_pack', FLOOP, ['tools/weekly_pack.py', '--selftest'], 60),
    ('hlev_rate', ROOT, ['-X', 'utf8', 'tools/hlev_rate.py', '--selftest'], 60),
    ('leader_playbook', ROOT, ['tools/leader_playbook.py', '--selftest'], 60),
    ('leader_bandit', ROOT, ['tools/leader_bandit.py', '--selftest'], 60),
    ('leader_ab', ROOT, ['tools/leader_ab.py', '--selftest'], 120),
    ('seat_stall', ROOT, ['tools/seat_stall.py', '--selftest'], 60),
    ('live_loop_feed', ROOT, ['tools/live_loop_feed.py', '--selftest'], 120),
    ('room_check', os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane'), ['room_check.py', '--selftest'], 240),
    ('room_swap', os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane'), ['room_swap.py', '--selftest'], 120),
    ('room_runner', os.path.join(ROOT, 'compute', 'fleet_kit', 'room_lane'), ['room_runner.py', '--selftest'], 240),
    ('loop_v2', FLOOP, ['tools/loop_v2.py', '--selftest'], 240),
    ('proof_xrp3m', FLOOP, ['tools/proof_xrp3m.py', '--selftest'], 120),
    ('layer_screen', FLOOP, ['studies/layer_screen.py', '--selftest'], 300),
    ('hlev_hunt', FLOOP, ['studies/hlev_hunt.py', '--selftest'], 240),
    ('sweep_hunt', FLOOP, ['studies/sweep_hunt.py', '--selftest'], 240),
    ('provider_check', ROOT, ['-X', 'utf8', 'tools/provider_check.py', '--selftest'], 60),
    ('live_change', ROOT, ['-X', 'utf8', 'tools/live_change.py', '--selftest'], 60),
    ('project_snap_publish', ROOT, ['-X', 'utf8', 'tools/project_snap_publish.py', '--selftest'], 60),
]


def count_of(text):
    """(passed, total) from the selftest's own summary line - the last line holding 'SELFTEST' with 'N of M' or 'N/M' -
    else the last 'N of M' anywhere; a PASS line alone is (1, 1); a FAIL line is (0, 1). BENCH-SUMMARY (engine 11-18):
    card_supply prints 'card_supply selftest: 93/93' and its check texts hold '40 of 1, 10 of 4', so the old 'last N of M'
    read 10 of 4 and called a green tool red."""
    summary = [l for l in (text or '').splitlines() if 'SELFTEST' in l.upper()]
    for line in reversed(summary):
        m = re.findall(r'(\d+)\s*(?:of|/)\s*(\d+)', line)
        if m:
            return int(m[-1][0]), int(m[-1][1])
    pairs = re.findall(r'(\d+)\s+of\s+(\d+)', text or '')
    if pairs:
        a, b = pairs[-1]
        return int(a), int(b)
    if re.search(r'\bFAIL(ED)?\b', text or ''):
        return 0, 1
    if re.search(r'\bPASS\b|\bOK\b', text or ''):
        return 1, 1
    return None


def history():
    out = []
    try:
        for ln in open(HISTORY, encoding='utf-8'):
            try:
                out.append(json.loads(ln))
            except ValueError:
                pass
    except OSError:
        pass
    return out


def best_counts(rows):
    best = {}
    for r in rows:
        for name, t in (r.get('tools') or {}).items():
            if t.get('total') and t.get('passed') == t.get('total'):
                best[name] = max(best.get(name, 0), t['passed'])
    return best


def judge(name, got, best):
    """OK / FELL / FAIL / SKIP for one tool: FAIL when not every check passed, FELL when it passes all but fewer checks than
    its best ever (a check was deleted), SKIP when it could not run"""
    if got is None:
        return 'SKIP'
    passed, total = got
    if passed != total:
        return 'FAIL'
    if passed < best.get(name, 0):
        return 'FELL'
    return 'OK'


def run_tool(folder, args, seconds):
    if not os.path.isdir(folder):
        return None, 0.0
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable] + args, cwd=folder, capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=seconds, env=dict(os.environ, PYTHONIOENCODING='utf-8'),
                           check=True,
                           creationflags=0x08000000 if os.name == 'nt' else 0)     # CREATE_NO_WINDOW: no console flash
        return count_of((r.stdout or '') + (r.stderr or '')) or (0, 1), time.time() - t0
    except subprocess.CalledProcessError as e:
        counts = count_of((e.stdout or '') + (e.stderr or ''))
        if counts and counts[0] < counts[1]:
            return counts, time.time() - t0
        return (0, 1), time.time() - t0
    except subprocess.TimeoutExpired:
        return (0, 1), time.time() - t0
    except OSError:
        return None, 0.0


def canary():
    """a planted failing selftest ('1 of 2'): the bench must call it FAIL, or the bench itself cannot fail (SI000005: a check that
    cannot fail proves nothing). True when the bench is alive."""
    got, _ = run_tool(ROOT, ['-c', "print('1 of 2')"], 30)
    return judge('canary', got, {}) == 'FAIL'


def bench():
    rows = history()
    best = best_counts(rows)
    res, bad = {}, []
    for name, folder, args, secs in TOOLS:
        got, took = run_tool(folder, args, secs)
        call = judge(name, got, best)
        res[name] = {'passed': got[0] if got else None, 'total': got[1] if got else None, 'call': call, 'secs': round(took, 1)}
        if call in ('FAIL', 'FELL'):
            bad.append(name)
    if not canary():
        bad.append('CANARY: the bench passed a planted failure')
    rec = {'at': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'tools': res, 'bad': bad}
    os.makedirs(HOME, exist_ok=True)
    with open(HISTORY, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec) + '\n')
    return rec


def selftest():
    assert count_of('x\nFLEET QUEUE SELFTEST: 75 of 75\n') == (75, 75)
    assert count_of('SELFTEST PASS') == (1, 1) and count_of('3 of 5 checks\nFAIL') == (3, 5) and count_of('boom') is None
    assert count_of('ok   JOB-FILL: 40 of 1, 10 of 4\ncard_supply selftest: 93/93\n') == (93, 93)   # BENCH-SUMMARY
    assert count_of('ok   a: 10 of 4\nX SELFTEST: 92/93\n') == (92, 93)                               # its red stays red
    assert count_of('FAIL: nothing counted') == (0, 1)
    best = {'a': 10}
    assert judge('a', (10, 10), best) == 'OK' and judge('a', (9, 9), best) == 'FELL' and judge('a', (9, 10), best) == 'FAIL'
    assert judge('a', None, best) == 'SKIP' and judge('b', (1, 1), best) == 'OK'
    rows = [{'tools': {'a': {'passed': 8, 'total': 8}, 'b': {'passed': 3, 'total': 4}}}, {'tools': {'a': {'passed': 10, 'total': 10}}}]
    assert best_counts(rows) == {'a': 10}
    assert run_tool(os.path.join(ROOT, 'no_such_folder'), ['x'], 5) == (None, 0.0)
    assert canary()
    print('LEADER_BENCH SELFTEST: 6 of 6')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--list']:
        for k, v in sorted(best_counts(history()).items()):
            print('%-16s best %d' % (k, v))
        return 0
    rec = bench()
    for name, t in rec['tools'].items():
        print('%-16s %-5s %s of %s  (%.0f s)' % (name, t['call'], t['passed'], t['total'], t['secs']))
    print('BENCH: %d tools, bad %s' % (len(rec['tools']), rec['bad'] or 'none'))
    return 1 if rec['bad'] else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
