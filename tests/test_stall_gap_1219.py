"""STALL-GAP (engine 12-19, row t_261219120258087f1b): run_agent keeps each silence of GAP_MIN_S or more that ended in a new
line, as the stall rule saw it (a session-store write counts as life), and run_row logs them, so STALL_S is set from the silences
that recover. 24 h to 12-19 20:47Z: inkling-2-small 59.2 h of doors with no change, 87 turns cut by the 7-min stall (rc 125)."""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'burst'))
import supervisor as S  # noqa: E402


def _quiet(pause):
    return [sys.executable, '-c', 'import time; print("a", flush=True); time.sleep(%s); print("b", flush=True)' % pause]


def test_a_silence_that_ends_in_more_output_is_recorded(monkeypatch):
    monkeypatch.setattr(S, 'GAP_MIN_S', 1)
    stats = {}
    rc, out = S.run_agent(_quiet(1.6), None, None, 60, stall=20, stats=stats)
    assert rc == 0 and 'b' in out, (rc, out)
    assert len(stats['gaps']) == 1 and 1 <= stats['gaps'][0] <= 3, stats


def test_short_pauses_are_not_gaps(monkeypatch):
    monkeypatch.setattr(S, 'GAP_MIN_S', 1)
    stats = {}
    S.run_agent(_quiet(0.2), None, None, 60, stall=20, stats=stats)
    assert stats['gaps'] == [], stats


def test_a_silence_the_stall_cut_is_not_a_recovered_gap(monkeypatch):
    monkeypatch.setattr(S, 'GAP_MIN_S', 1)
    stats = {}
    rc, out = S.run_agent(_quiet(30), None, None, 60, stall=2, stats=stats)
    assert rc == 125 and 'b' not in out, (rc, out)
    assert stats['gaps'] == [], stats


def test_a_store_write_is_life_so_the_gap_is_the_one_the_stall_rule_saw(monkeypatch):
    monkeypatch.setattr(S, 'GAP_MIN_S', 2)
    stats = {}
    rc, out = S.run_agent(_quiet(3), None, None, 60, stall=1, alive=time.time, stats=stats)
    assert rc == 0 and 'b' in out, (rc, out)                    # quiet stdout, live store: not cut (HANG-COOL)
    assert stats['gaps'] == [], stats                           # the store kept it alive: no 3 s silence as the cut saw it


def test_run_row_logs_the_silent_gaps_line():
    src = open(S.__file__, encoding='utf-8').read()
    assert "rstats.get('gaps')" in src and "'silent gaps:'" in src and "'stall cut', STALL_S" in src, \
        'run_row must log the silent gaps line with the stall cut it ran under'


def test_the_gap_floor_is_a_minute():
    assert S.GAP_MIN_S == 60
