"""DOOR-PULSE (engine 12-18): a row whose door fails says so on the board before the next door takes it.

A runner row walks its door chain: each door that fails with no change (a hang cut at its budget, rc 124, or a refusal) hands
the row to the next door with a fresh agent budget of up to AGENT_S. The board heard only the turn's start and its end, so a
row went 101 min silent (git1 Q1, 12-18 01:22:32Z -> 03:03:52Z, its note naming only the last door's 2814 s), its claim lease
expired at 1 h, and the free leader filed STALL on live seats (gitlead 03:00Z on Q1, Q2, Q4).
"""
import importlib.util
import os
import sqlite3
import subprocess
from contextlib import closing
from unittest.mock import Mock

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('burst_supervisor_door_pulse', os.path.join(ROOT, 'burst', 'supervisor.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)
read_root_session = sv.root_session

BRIEF = '# W-x: a study\n\n## FILES\n\n- studies/x-r1.md\n\n## CHECK\n\npytest\n'
FULL = '# x\n' + ''.join('\n## %d section\n\n%s\n' % (n, 'a measured line with its source. ' * 80) for n in (1, 2, 3))
TWO_MODELS = [('p/m1', 'p', 'm1', ['k1']), ('p/m2', 'p', 'm2', ['k2'])]


def git(cwd, *args):
    subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@b4l.invalid'] + list(args), cwd=cwd, check=True,
                   capture_output=True)


class Hub:
    def __init__(self):
        self.notes = []

    def brief(self, rel):
        return BRIEF

    def note(self, rid, text):
        self.notes.append(text)


@pytest.fixture
def world(tmp_path, monkeypatch):
    origin, root = str(tmp_path / 'origin.git'), str(tmp_path / 'root')
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', origin], check=True)
    subprocess.run(['git', 'clone', '-q', origin, root], check=True, capture_output=True)
    os.makedirs(os.path.join(root, 'tests'))
    with open(os.path.join(root, 'tests', 'test_ok.py'), 'w') as f:
        f.write('def test_ok():\n    pass\n')
    git(root, 'checkout', '-q', '-B', 'main')
    git(root, 'add', '-A')
    git(root, 'commit', '-q', '-m', 'base')
    git(root, 'push', '-q', 'origin', 'main')
    monkeypatch.setattr(sv, 'study_file', lambda brief: 'studies/x-r1.md')
    monkeypatch.setattr(sv, 'ROOT', root)
    monkeypatch.setattr(sv, 'WORK', str(tmp_path / 'work'))
    monkeypatch.setattr(sv, 'OUT', str(tmp_path / 'out'))
    monkeypatch.setattr(sv, 'COOL', {})
    monkeypatch.setattr(sv, 'FAILS', {})
    monkeypatch.setattr(sv, 'REFUSED_SIDS', set())
    monkeypatch.setattr(sv, 'oc_config', lambda prov, name: ({}, prov + '/' + name))
    monkeypatch.setattr(sv, 'prompt_for', lambda name, row, brief: 'PROMPT')
    monkeypatch.setattr(sv, 'check_ask', lambda sid: None)
    monkeypatch.setattr(sv, 'root_session', lambda wt, db=None: None)
    monkeypatch.setattr(sv, 'push_branch', lambda *a: None)
    return tmp_path


def test_a_failed_door_notes_the_row_before_the_next_door_takes_it(world, monkeypatch):
    hub, calls = Hub(), []

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        calls.append(len(hub.notes))
        if len(calls) == 1:
            return 124, ''                       # the first door hangs to its budget with no change
        os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
        with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
            f.write(FULL)
        return 0, ''
    monkeypatch.setattr(sv, 'run_agent', agent)
    verdict = sv.run_row('git1', hub, {'id': 't_x', 'brief_rel': 'b'}, TWO_MODELS, 0, sv.time.time() + 3 * 3600)
    assert verdict == 'ready' and len(calls) == 2
    door = [n for n in hub.notes if n.startswith('BURST git1: door p/m1 ')]
    assert len(door) == 1, hub.notes
    assert 'rc 124' in door[0] and 'next door' in door[0]
    assert calls[1] > calls[0], 'the door note is on the board before the second door starts'


def test_a_row_whose_first_door_answers_gets_no_door_note(world, monkeypatch):
    hub = Hub()

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
        with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
            f.write(FULL)
        return 0, ''
    monkeypatch.setattr(sv, 'run_agent', agent)
    assert sv.run_row('git1', hub, {'id': 't_x', 'brief_rel': 'b'}, TWO_MODELS, 0, sv.time.time() + 3 * 3600) == 'ready'
    assert not [n for n in hub.notes if n.startswith('BURST git1: door ')]


@pytest.mark.parametrize('session_source', ['stream', 'new store session', 'stale store session'])
def test_budget_cut_session_survives_busy_same_model_keys(world, monkeypatch, session_source):
    hub, calls = Hub(), []
    entries = [('p/m1', 'p', 'm1', ['k1', 'k2', 'k3']), TWO_MODELS[1]]
    clock = sv.time.time()
    session_db = str(world / 'opencode.db')
    directory = str(world / 'work' / 't_x')
    with closing(sqlite3.connect(session_db)) as store, store:
        store.execute('create table session_v2 (id text, parent_id text, directory text)')
        store.execute('insert into session_v2 values (?, null, ?)', ('ses_old', directory))
    fake_time = Mock(wraps=sv.time)
    fake_time.time.side_effect = lambda: clock
    fake_time.sleep.return_value = None
    monkeypatch.setattr(sv, 'time', fake_time)
    monkeypatch.setattr(sv, 'RETRY_TRIES', 1)
    monkeypatch.setattr(sv, 'root_session', lambda wt, db=None: read_root_session(wt, session_db))
    sv.FAILS[('p/m1', 0)] = sv.FAIL_STREAK - 1

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        nonlocal clock
        key = env['OC_KEY']
        calls.append((key, cmd))
        if key == 'k1':
            # UNCAP-1221: a turn's budget is the job's time left (no AGENT_S cap); a door that hangs with no output is cut by
            # the stall watch (STALL_S of silence), which is what ends it here
            assert budget == 3 * 3600 - sv.ROW_MARGIN_S
            clock += sv.STALL_S
            if session_source == 'stream':
                return 124, '{"type":"step_start","sessionID":"ses_cut"}\n' + 'exploring\n' * 300_000
            if session_source == 'new store session':
                with closing(sqlite3.connect(session_db)) as store, store:
                    store.execute('insert into session_v2 values (?, null, ?)', ('ses_cut', cwd))
            return 124, ''
        if key == 'k2':
            clock += 2
            return 1, '{"type":"error","sessionID":"ses_busy","error":"429 Too Many Requests"}\n'
        os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
        with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
            f.write(FULL)
        return 0, ''

    monkeypatch.setattr(sv, 'run_agent', agent)
    assert sv.run_row('git1', hub, {'id': 't_x', 'brief_rel': 'b'}, entries, 0, clock + 3 * 3600) == 'ready'
    assert [key for key, _ in calls] == ['k1', 'k2', 'k2', 'k3']
    assert ('p/m1', 0) in sv.COOL and ('p/m1', 1) not in sv.COOL
    assert '--session' not in calls[0][1]
    for _, cmd in calls[1:]:
        assert cmd[cmd.index('-m') + 1] == 'p/m1'
        if session_source == 'stale store session':
            assert '--session' not in cmd
        else:
            assert cmd[cmd.index('--session') + 1] == 'ses_cut'
    assert 'ses_cut' not in sv.REFUSED_SIDS


def test_quick_429_does_not_handoff_its_session_to_the_next_model(world, monkeypatch):
    hub, calls = Hub(), []
    monkeypatch.setattr(sv, 'RETRY_TRIES', 0)
    monkeypatch.setattr(sv, 'REFUSED_SIDS', set())

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        calls.append(cmd)
        if len(calls) == 1:
            return 1, '{"type":"error","sessionID":"ses_429","error":"429 Too Many Requests"}\n'
        os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
        with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
            f.write(FULL)
        return 0, ''

    monkeypatch.setattr(sv, 'run_agent', agent)
    assert sv.run_row('git1', hub, {'id': 't_x', 'brief_rel': 'b'}, TWO_MODELS, 0, sv.time.time() + 3 * 3600) == 'ready'
    assert len(calls) == 2
    assert '--session' not in calls[1]
    assert calls[1][calls[1].index('-m') + 1] == 'p/m2'
    assert sv.REFUSED_SIDS == {'ses_429'}
