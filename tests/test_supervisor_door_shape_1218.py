"""DOOR-SHAPE (engine 12-18): a refused door's log line counts its output lines and its retry lines, numbers only.

12-18 03:07-04:07Z git11's step-5-preview door printed 1.3 MB in 3600 s and changed nothing; the stall cut never fired (every
printed line resets it), and the log held only the byte count, so a 429 retry loop could not be told from real work that was
cut before its first write. The job logs are public: the line carries counts, never the output's text.
"""
import importlib.util
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('burst_supervisor_door_shape', os.path.join(ROOT, 'burst', 'supervisor.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)


def test_a_retry_loop_reads_as_retry_lines():
    out = ('Error: 429 Too Many Requests - retrying in 5s\n' * 3) + 'Rate limited by provider, retry 4 of 10\n'
    assert sv.out_shape(out) == (4, 4)


def test_real_work_reads_as_plain_lines():
    out = 'Reading docs/research/sl-q8.md\n\nWrote 3 sections on merge queues\n| bash  pytest -q\n'
    assert sv.out_shape(out) == (3, 0)


def test_no_output_is_zero_and_a_mixed_hour_counts_each_kind():
    assert sv.out_shape('') == (0, 0) and sv.out_shape(None) == (0, 0)
    assert sv.out_shape('work\n503 overloaded, retrying\nmore work\n') == (3, 1)
