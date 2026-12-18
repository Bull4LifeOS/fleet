"""RETRY-LOOP-CUT (engine 12-18, row t_26121807030567c0e9): a turn whose output since its last other line is refusal lines only
(429, quota, 402, overloaded ...) for RETRY_LOOP_S is cut like a stall (rc 125), so the next door takes the row.

12-18 02:22-08:22Z the board's door notes: 5 kimi-k3.1-pro doors took 3.72 h and changed nothing, 4 of them ending on quota/402
after ~55 min each; the stall cut (420 s with no output) never fired because each retry line reset it. Numbers only in logs.
"""
import importlib.util
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('burst_supervisor_retry_loop', os.path.join(ROOT, 'burst', 'supervisor.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)


def child(script):
    return [sys.executable, '-u', '-c', script]


LOOP = "import time\nwhile True:\n    print('Error: 402 quota exhausted for this key, retrying in 0.1s', flush=True)\n    time.sleep(0.1)\n"


def test_a_refusal_only_stream_is_cut_as_a_stall(monkeypatch):
    monkeypatch.setattr(sv, 'RETRY_LOOP_S', 1.0, raising=False)
    t0 = time.time()
    rc, out = sv.run_agent(child(LOOP), cwd=ROOT, env=dict(os.environ), budget=6, stall=30)
    assert rc == 125 and time.time() - t0 < 4, (rc, time.time() - t0)
    assert sv.out_shape(out)[1] >= 3


def test_a_turn_that_recovers_after_refusals_is_not_cut(monkeypatch):
    monkeypatch.setattr(sv, 'RETRY_LOOP_S', 1.0, raising=False)
    script = ("import time\nfor i in range(4):\n    print('429 Too Many Requests, retrying', flush=True); time.sleep(0.1)\n"
              "for i in range(12):\n    print('{\"type\": \"tool_use\", \"step\": %d}' % i, flush=True); time.sleep(0.2)\n")
    rc, out = sv.run_agent(child(script), cwd=ROOT, env=dict(os.environ), budget=10, stall=30)
    assert rc == 0, rc


def test_work_lines_between_refusals_keep_the_turn(monkeypatch):
    monkeypatch.setattr(sv, 'RETRY_LOOP_S', 1.0, raising=False)
    script = ("import time\nfor i in range(10):\n    print('503 overloaded, retrying', flush=True); time.sleep(0.15)\n"
              "    print('wrote superleader/a.py', flush=True); time.sleep(0.15)\n")
    rc, out = sv.run_agent(child(script), cwd=ROOT, env=dict(os.environ), budget=10, stall=30)
    assert rc == 0, rc


def test_quota_and_payment_lines_count_as_refusal_lines():
    assert sv.out_shape('quota exceeded\n402 Payment Required\nresource exhausted\nreading a file\n') == (4, 3)
