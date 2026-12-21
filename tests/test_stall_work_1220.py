"""STALL-WORK (engine 12-20, row t_261220081029c5d9ca): a turn that has already written STALL_WORK_BYTES gets STALL_WORK_S of
silence before the stall cut; a turn under it (a dead door: the request never answered) keeps STALL_S. 24 h to 12-20 08:03Z:
inkling-2-small had 122 turns cut at 420 s while its recovering silences ran to 418 s; working turns were cut at 2424-2458 s
with 109-185 KB out."""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'burst'))
import supervisor as S  # noqa: E402


def _work_then_quiet(kb, pause):
    return [sys.executable, '-c', 'import time\nfor _ in range(%d): print("x" * 1023, flush=True)\nprint("a", flush=True)\n'
            'time.sleep(%s)\nprint("b", flush=True)' % (kb, pause)]


def test_a_turn_that_has_written_work_gets_the_longer_silence(monkeypatch):
    monkeypatch.setattr(S, 'STALL_WORK_S', 8, raising=False)
    rc, out = S.run_agent(_work_then_quiet(20, 4), None, None, 60, stall=2)
    assert rc == 0 and 'b' in out, (rc, out[-40:])          # 20 KB written, silent 4 s: waited out, not cut at 2 s


def test_a_dead_door_with_almost_no_output_keeps_the_short_cut(monkeypatch):
    monkeypatch.setattr(S, 'STALL_WORK_S', 60, raising=False)
    t0 = time.time()
    rc, out = S.run_agent(_work_then_quiet(0, 30), None, None, 60, stall=2)
    assert rc == 125 and 'b' not in out and time.time() - t0 < 15, (rc, time.time() - t0)


def test_the_working_cut_still_ends_a_real_hang(monkeypatch):
    monkeypatch.setattr(S, 'STALL_WORK_S', 3, raising=False)
    t0 = time.time()
    stats = {}
    rc, out = S.run_agent(_work_then_quiet(20, 30), None, None, 60, stall=1, stats=stats)
    assert rc == 125 and 'b' not in out and time.time() - t0 < 15 and stats.get('work_cut') is True, (rc, stats)


def test_the_cuts_are_the_measured_ones():
    # STALL-WORK-TAIL (engine 12-20, row t_26122017565100ff30): 565 silences that recovered 09-13Z 12-20, max 415 s, none in
    # 420-900 s: the working-turn cut is the stall cut until the gap log shows a recovering tail past it.
    # UNCAP-1221 (engine 12-21, row t_2612211653377e3167): the 24 h to 16:55Z 12-21 showed 4 silences past 420 s that recovered
    # (longest 569 s) and 6 working turns cut at 420 s: a turn that has written STALL_WORK_BYTES waits 20 min; a dead door keeps 420 s.
    assert S.STALL_S == 420 and S.STALL_WORK_S == 20 * 60 and S.STALL_WORK_BYTES == 16 * 1024
