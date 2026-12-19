"""DOOR-LINES (engine 12-19, row t_261219000825d0b3c2): a door's refusals are read only from OpenCode's retry and error events and
from plain (non-JSON) lines, never from the agent's own work events (text, reasoning, tool_use, step_start, step_finish).

12-18 22:51Z-00:08Z every door of the five round-70 planners ended 'rc 125 in 907 s, no change: none; 4 lines, 3 refusal lines' on
nvidia step-5-preview and minimax-m3.1-flash: no refusal word at all, only 'retry' inside tool_use lines (the planners read our
brief and code, which talk about retries), so RETRY-LOOP-CUT cut slow working turns at the 3rd such line past RETRY_LOOP_S; 0 rows
from 5 planners in 2 h. day_spent() read 'daily' anywhere in the output, so a tool read of a file saying 'daily' held a key to
its provider's reset (NO-ONE-HIT). OpenCode's own run command (@opencode/cli, 'run --format json') prints a 429 backoff as a
'retry' event and a tool result as a 'tool_use' event, one JSON object a line.
"""
import importlib.util
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('burst_supervisor_door_lines', os.path.join(ROOT, 'burst', 'supervisor.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)

WORDS = 'the brief: a 429 rate limit retry loop hit the daily quota, 401 403 404 not found, 503 overloaded, resource exhausted'


def tool(i=0, text=WORDS):
    return json.dumps({'type': 'tool_use', 'timestamp': i, 'sessionID': 'ses_x',
                       'part': {'type': 'tool', 'tool': 'read', 'state': {'status': 'completed', 'output': text}}})


def event(kind, message, i=0):
    return json.dumps({'type': kind, 'timestamp': i, 'sessionID': 'ses_x', 'attempt': i,
                       'error': {'name': 'APIError', 'data': {'message': message}}})


def child(script):
    return [sys.executable, '-u', '-c', script]


def test_tool_output_with_refusal_words_is_work_never_a_refusal_line():
    out = '\n'.join([json.dumps({'type': 'step_start', 'part': {}}), tool(1), tool(2), tool(3)])
    assert sv.out_shape(out) == (4, 0)
    assert sv.refusal_words(out) == 'none'


def test_retry_events_and_plain_refusal_lines_still_count():
    out = '\n'.join([event('retry', 'Too Many Requests', 1), event('retry', 'Too Many Requests', 2), tool(3),
                     'Error: 429 Too Many Requests - retrying in 5s'])
    assert sv.out_shape(out) == (4, 3)
    assert '429' in sv.refusal_words(out)


def test_a_slow_working_turn_whose_tool_reads_mention_retries_is_not_cut(monkeypatch):
    monkeypatch.setattr(sv, 'RETRY_LOOP_S', 1.0, raising=False)
    lines = [json.dumps({'type': 'step_start', 'part': {}})] + [tool(i) for i in range(5)]
    script = 'import time\nfor ln in %r:\n    print(ln, flush=True); time.sleep(0.5)\n' % (lines,)
    rc, out = sv.run_agent(child(script), cwd=ROOT, env=dict(os.environ), budget=10, stall=30)
    assert rc == 0, rc


def test_a_retry_event_loop_is_still_cut(monkeypatch):
    monkeypatch.setattr(sv, 'RETRY_LOOP_S', 1.0, raising=False)
    ln = event('retry', 'Too Many Requests', 1)
    script = 'import time\nwhile True:\n    print(%r, flush=True); time.sleep(0.1)\n' % (ln,)
    t0 = time.time()
    rc, out = sv.run_agent(child(script), cwd=ROOT, env=dict(os.environ), budget=6, stall=30)
    assert rc == 125 and time.time() - t0 < 4, (rc, time.time() - t0)


def test_a_tool_read_saying_daily_never_holds_a_key_and_a_per_day_refusal_does():
    assert not sv.day_spent(tool(1, 'bot daily restart report; free-models-per-day is documented here'))
    assert sv.day_spent(event('error', 'Quota exceeded for quotaId GenerateRequestsPerDayPerProjectPerModel-FreeTier'))
    assert sv.day_spent('Rate limit exceeded: free-models-per-day')


def test_door_failed_and_transient_read_only_refusal_lines():
    assert not sv.door_failed(1, tool(1), 900)                                   # words only inside a tool read: the model's turn
    assert sv.door_failed(1, event('error', 'rate limit exceeded'), 900)
    assert sv.door_failed(1, 'Error: 429 Too Many Requests', 400)
    assert not sv.transient(1, tool(1, '429 rate limit'), 5)
    assert sv.transient(1, event('retry', '429 Too Many Requests'), 5)
