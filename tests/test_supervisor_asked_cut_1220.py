"""ASKED-CUT (engine 12-20, row t_2612200126117f7f6f): a retry event that asks a wait longer than either cut of ours ends the turn at once.

24 h to 12-19 23:36Z: opencode-go/beam-contributor printed 92 retry runs, every one asked 900 s by the provider (nextRetryAt), and none
recovered: each held its runner seat until the stall cut (420 s) or the loop cut (600 s). Runs that recovered took 373 s at most and
were asked 12 s at most, so a short ask is still waited out.
"""
import importlib.util
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('burst_supervisor_asked_cut', os.path.join(ROOT, 'burst', 'supervisor.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)


def child(script):
    return [sys.executable, '-u', '-c', script]


def retry_then(wait_s, then):
    """a child that prints one OpenCode retry event asking wait_s seconds, then runs 'then'"""
    return ("import json, time\n"
            "print(json.dumps({'type': 'retry', 'attempt': 1, 'error': '429 Too Many Requests', "
            "'nextRetryAt': int((time.time() + %d) * 1000)}), flush=True)\n%s" % (wait_s, then))


def test_a_retry_that_asks_longer_than_the_cuts_ends_the_turn_at_once():
    t0 = time.time()
    st = {}
    rc, out = sv.run_agent(child(retry_then(900, 'time.sleep(30)\n')), cwd=ROOT, env=dict(os.environ), budget=40, stall=20, stats=st)
    took = time.time() - t0
    assert rc == 125 and took < 8, (rc, took)
    assert st['asked'] >= 895 and st['asked_cut'] >= 880 and st['retries'] == 1
    assert not sv.transient(rc, out, int(took))          # an rc 125 door is never asked again in the same row


def test_a_short_ask_is_waited_out_and_the_turn_recovers():
    then = "time.sleep(2)\nfor i in range(3):\n    print(json.dumps({'type': 'text', 'step': i}), flush=True); time.sleep(0.1)\n"
    st = {}
    rc, out = sv.run_agent(child(retry_then(2, then)), cwd=ROOT, env=dict(os.environ), budget=20, stall=10, stats=st)
    assert rc == 0, rc
    assert 'asked_cut' not in st and st['recovered'] and st['recovered'][0][1] == 1


def test_a_long_ask_followed_by_work_is_not_cut():
    """the ask is cleared by a work line: an old ask never cuts a turn that went on working"""
    then = "for i in range(6):\n    print(json.dumps({'type': 'tool_use', 'step': i}), flush=True); time.sleep(0.5)\n"
    st = {}
    rc, out = sv.run_agent(child(retry_then(900, then)), cwd=ROOT, env=dict(os.environ), budget=20, stall=10, stats=st)
    assert rc == 0, rc
    assert 'asked_cut' not in st
