"""DOOR-CARRY (engine 12-19, row t_2612190810066165d9): a door cut after real work hands its OpenCode session to the next door.

Measured 12-19 05:00-07:45Z (board door notes): 98 refused door tries cost 31,214 runner-seconds against 11 agent turns that ended
(16,661 s); inkling-2-small alone 20 tries = 18,337 s, each 'rc 125 in 685-1066 s, no change; 11-16 lines' - it explored, then hung.
run_row kept a session only on rc 124 and only for the SAME door (cut_sessions.get(full)), so the next door of the walk started the
row from zero. tmp/carry_exp (12-19 07:57Z, 08:02Z): `opencode run --session <id> -m <another model>` continues the stored session.
These tests drive run_row on the RESUME-BRANCH harness (a real git origin, a fake run_agent) with a walk of several doors."""
import importlib.util
import json
import os
import time
from types import SimpleNamespace

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('resume_branch_harness_1219', os.path.join(HERE, 'test_resume_branch_1218.py'))
rb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rb)
sup = rb.sup


def ev(kind, sid, **more):
    return json.dumps(dict({'type': kind, 'sessionID': sid}, **more)) + '\n'


def explored(sid, tools=3):
    """the stream of a turn that read files with its tools and then hung (no change in the worktree)"""
    out = ev('step_start', sid)
    for n in range(tools):
        out += ev('tool_use', sid, part={'tool': 'read', 'state': {'status': 'completed', 'output': 'file %d' % n}})
    return out


def refused(sid):
    """the stream of a quick 429: the step starts, OpenCode retries, then gives up"""
    return ev('step_start', sid) + ev('retry', sid, attempt=1) + ev('retry', sid, attempt=2) + \
        ev('error', sid, error={'message': 'Provider request failed with HTTP 429: Too Many Requests'})


def walk(monkeypatch, doors):
    monkeypatch.setattr(sup, 'walk_doors', lambda entries, offset, slow: iter(
        [('p/%s' % m, 'p', m, 0, 'k') for m in doors]))
    monkeypatch.setattr(sup, 'oc_config', lambda prov, mname: ({}, 'x-p/' + mname))


def drive(tmp_path, monkeypatch, doors, turns):
    """run one row over `doors`; turns[i](cmd, cwd) answers the i-th agent call; returns (cmds, logs, hub)"""
    row = rb._row('BURST git1: working on this row now')
    cmds, logs, hub, _ = drive_rows(tmp_path, monkeypatch, [(doors, row)], turns)
    return cmds, logs, hub


def drive_rows(tmp_path, monkeypatch, runs, turns):
    root, _, _, _ = rb._origin(tmp_path)
    logs, cmds = [], []
    rb._env(monkeypatch, tmp_path, root, logs)
    monkeypatch.setattr(sup, 'preflight', lambda prov, mname, key: True)
    monkeypatch.setattr(sup, 'cool', lambda *a, **k: None)
    monkeypatch.setattr(sup, 'answered', lambda *a, **k: None)

    def agent(cmd, cwd=None, env=None, budget=None, stall=None, alive=None):
        cmds.append(list(cmd))
        return turns[min(len(cmds), len(turns)) - 1](cmd, cwd)
    monkeypatch.setattr(sup, 'run_agent', agent)
    hub = rb.Hub()
    results = []
    for doors, row in runs:
        walk(monkeypatch, doors)
        results.append(sup.run_row('git1', hub, row, [], 0, time.time() + 3600))
    return cmds, logs, hub, results


def works(cmd, cwd):
    rb._commit(cwd, 'done.txt', 'the row, done\n', 'the row')
    return 0, ev('step_start', 'ses_next') + ev('text', 'ses_next')


def resumed(cmd):
    return cmd[-2] if '--session' in cmd and cmd[-3] == '--session' else None


def test_a_door_cut_after_work_hands_its_session_to_the_next_door(tmp_path, monkeypatch):
    cmds, logs, _ = drive(tmp_path, monkeypatch, ['m1', 'm2'], [lambda cmd, cwd: (125, explored('ses_cut')), works])
    assert len(cmds) == 2, cmds
    assert resumed(cmds[0]) is None                                   # the first door starts the row
    assert resumed(cmds[1]) == 'ses_cut', cmds[1]                     # the next door continues the cut session
    assert cmds[1][cmds[1].index('-m') + 1] == 'x-p/m2'               # on its own model
    assert any('resuming the cut session' in ln and 'p/m2' in ln for ln in logs), logs


def test_a_door_refused_before_any_work_hands_nothing_on(tmp_path, monkeypatch):
    cmds, _, _ = drive(tmp_path, monkeypatch, ['m1', 'm2'], [lambda cmd, cwd: (125, ev('step_start', 'ses_idle')), works])
    assert resumed(cmds[-1]) is None, cmds[-1]                         # no tool ran: nothing to carry


def test_a_refused_door_between_keeps_the_carried_session(tmp_path, monkeypatch):
    seq = [lambda cmd, cwd: (125, explored('ses_cut'))] + [lambda cmd, cwd: (1, refused('ses_cut'))] * (sup.RETRY_TRIES + 1) + [works]
    cmds, _, _ = drive(tmp_path, monkeypatch, ['m1', 'm2', 'm3'], seq)
    assert [resumed(c) for c in cmds[1:]] == ['ses_cut'] * (len(cmds) - 1), cmds    # the 429 door said nothing about the session
    assert cmds[-1][cmds[-1].index('-m') + 1] == 'x-p/m3'


def test_a_resumed_door_that_rejects_the_session_lets_the_next_door_start_fresh(tmp_path, monkeypatch):
    bad = ev('error', 'ses_cut', error={'message': 'Bad request: this model does not accept the stored history'})
    cmds, _, _ = drive(tmp_path, monkeypatch, ['m1', 'm2', 'm3'],
                       [lambda cmd, cwd: (125, explored('ses_cut')), lambda cmd, cwd: (1, bad), works])
    assert resumed(cmds[1]) == 'ses_cut'
    assert resumed(cmds[2]) is None and 'a brief' in cmds[2][-1], cmds[2]     # the full row prompt again


def test_a_resumed_door_that_works_and_is_cut_again_hands_on_the_same_session(tmp_path, monkeypatch):
    cmds, _, _ = drive(tmp_path, monkeypatch, ['m1', 'm2', 'm3'],
                       [lambda cmd, cwd: (125, explored('ses_cut')), lambda cmd, cwd: (124, explored('ses_cut', 5)), works])
    assert [resumed(c) for c in cmds] == [None, 'ses_cut', 'ses_cut'], cmds


def test_carry_survives_cooldown_and_repeated_refusals_across_rows(tmp_path, monkeypatch):
    row = rb._row('BURST git1: working on this row now')
    runs = [(['m1'], row), ([], row), (['m2'], row), (['m3'], row)]
    busy = [lambda cmd, cwd: (1, refused('ses_cut'))] * (sup.RETRY_TRIES + 1)
    turns = [lambda cmd, cwd: (124, explored('ses_cut')), *busy, works]
    cmds, _, _, results = drive_rows(tmp_path, monkeypatch, runs, turns)

    assert [resumed(c) for c in cmds] == [None] + ['ses_cut'] * (len(turns) - 1), cmds
    assert results == ['cut', 'cut', 'cut', 'ready']


@pytest.mark.parametrize('updated', [rb._row(rb.NARROW), {**rb._row('progress'), 'brief_rel': 'new.md'}])
def test_changed_row_instructions_start_without_the_carried_session(tmp_path, monkeypatch, updated):
    row = rb._row('BURST git1: working on this row now')
    cmds, _, _, results = drive_rows(tmp_path, monkeypatch, [(['m1'], row), (['m2'], updated)],
                                     [lambda cmd, cwd: (124, explored('ses_old')), works])

    assert resumed(cmds[-1]) is None, cmds[-1]
    assert results == ['cut', 'ready']


def test_cut_retries_wait_without_exhausting_the_worker_attempts(monkeypatch):
    now = 3600
    starts = []
    row = {**rb._row('progress'), 'status': 'claimed'}
    hub = SimpleNamespace(rows=lambda: [row], row=lambda rid: row)

    def sleep(seconds):
        nonlocal now
        now += seconds

    def run_row(*args):
        starts.append(now)
        return 'cut' if len(starts) < 3 else 'ready'

    monkeypatch.setattr(sup, 'time', SimpleNamespace(time=lambda: now, sleep=sleep))
    monkeypatch.setattr(sup, 'RUNNER', {'busy': set(), 'last_busy': 0})
    monkeypatch.setattr(sup, 'burst_on', lambda: len(starts) < 3)
    monkeypatch.setattr(sup, 'log', lambda *args: None)
    monkeypatch.setattr(sup, 'pick_first', lambda todo: todo[0])
    monkeypatch.setattr(sup, 'run_row', run_row)

    stats = {}
    assert sup.agent_loop(1, [], '', now + 7200, stats, hub=hub) == 'off'
    assert starts == [3600, 3600 + sup.NAP_S, 3600 + 2 * sup.NAP_S]
    assert stats == {'git1': {'cut': 2, 'ready': 1}}
