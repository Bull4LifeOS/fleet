"""BURST-QUOTA-CHECKPASS (row t_261220103734f76d05): 429 quota-aborted turns must not break out on partial edits,
push broken stubs, fail CHECK-PASS on the exhausted key, or poison session_counts() / vitals free_power.
"""
import importlib.util
import json
import os
import sqlite3
import subprocess
from contextlib import closing

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('burst_supervisor_quota_checkpass', os.path.join(ROOT, 'burst', 'supervisor.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)

BRIEF = '# W-x: a study\n\n## FILES\n\n- studies/x-r1.md\n\n## CHECK\n\npytest\n'
FULL = '# x\n' + ''.join('\n## %d section\n\n%s\n' % (n, 'a measured line with its source. ' * 80) for n in (1, 2, 3))
TWO_DOORS = [
    ('google/gemini-3.1-flash-lite', 'google', 'gemini-3.1-flash-lite', ['k1']),
    ('nvidia/inkling-2-small', 'nvidia', 'inkling-2-small', ['k2']),
]


def git(cwd, *args):
    subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@b4l.invalid'] + list(args),
                   cwd=cwd, check=True, capture_output=True)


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
    with open(os.path.join(root, 'tests', 'test_ok.py'), 'w', encoding='utf-8') as f:
        f.write('def test_ok():\n    pass\n')
    git(root, 'checkout', '-q', '-B', 'main')
    git(root, 'add', '-A')
    git(root, 'commit', '-q', '-m', 'base')
    git(root, 'push', '-q', 'origin', 'main')
    pushed = []
    monkeypatch.setattr(sv, 'study_file', lambda brief: 'studies/x-r1.md')
    monkeypatch.setattr(sv, 'ROOT', root)
    monkeypatch.setattr(sv, 'WORK', str(tmp_path / 'work'))
    monkeypatch.setattr(sv, 'OUT', str(tmp_path / 'out'))
    monkeypatch.setattr(sv, 'COOL', {})
    monkeypatch.setattr(sv, 'FAILS', {})
    monkeypatch.setattr(sv, 'REFUSED_SIDS', set())
    monkeypatch.setattr(sv, 'CUT_SESSIONS', {})
    monkeypatch.setattr(sv, 'RETRY_TRIES', 0)
    monkeypatch.setattr(sv, 'door_gate', lambda *a, **k: (True, 0))
    monkeypatch.setattr(sv, 'oc_config', lambda prov, name: ({}, prov + '/' + name))
    monkeypatch.setattr(sv, 'prompt_for', lambda name, row, brief: 'PROMPT')
    monkeypatch.setattr(sv, 'root_session', lambda wt, db=None: None)
    monkeypatch.setattr(sv, 'push_branch', lambda *a: pushed.append(a) or None)
    return tmp_path, pushed


def test_door_refused_reads_only_door_text_and_excludes_clean_or_cut_turns():
    quota_retry = json.dumps({'type': 'retry', 'error': '429 You exceeded your current quota'})
    tool_read = json.dumps({'type': 'tool_use', 'part': {'type': 'tool', 'state': {'output': 'HTTP 429 quota exceeded'}}})
    assert sv.door_refused(1, quota_retry) is True
    assert sv.door_refused(1, 'Error: HTTP 402 Payment Required') is True
    assert sv.door_refused(0, quota_retry) is False              # recovered turn finished rc=0
    assert sv.door_refused(124, quota_retry) is False            # budget cut keeps partial work
    assert sv.door_refused(125, quota_retry) is False            # stall cut keeps partial work
    assert sv.door_refused(1, tool_read) is False                # DOOR-LINES: never tool reads
    assert sv.door_refused(1, 'pytest failed: 1 error') is False


def test_quota_aborted_turn_with_dirty_edits_does_not_break_out_and_falls_back_to_healthy_door(world, monkeypatch):
    tmp_path, pushed = world
    hub = Hub()
    seen_calls = []
    door2_saw_stub = []
    kids_by_sid = {}
    monkeypatch.setattr(sv, 'check_ask', lambda sid: sv.CHECK_PROMPT)
    monkeypatch.setattr(sv, 'children_of', lambda sid, db=sv.OC_DB: kids_by_sid.get(sid, 0))

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        key = env['OC_KEY']
        is_check = sv.CHECK_PROMPT in cmd[-1]
        seen_calls.append((key, is_check, list(cmd)))
        target = os.path.join(cwd, 'studies', 'x-r1.md')
        if not is_check and key == 'k1':
            # Door 1 writes a broken 5-line stub then dies rc=1 with HTTP 429 PerDay quota (0 tools -> no carry)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, 'w', encoding='utf-8') as f:
                f.write('broken stub\n')
            out = (json.dumps({'type': 'step_start', 'sessionID': 'ses_q1'}) + '\n'
                   + json.dumps({'type': 'retry', 'error': 'HTTP 429 You exceeded your current quota (RequestsPerDay)'}))
            return 1, out
        if not is_check and key == 'k2':
            door2_saw_stub.append(os.path.exists(target))
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, 'w', encoding='utf-8') as f:
                f.write(FULL)
            return 0, json.dumps({'type': 'step_start', 'sessionID': 'ses_ok2'})
        # CHECK-PASS
        assert is_check and key == 'k2', (key, cmd)
        kids_by_sid['ses_ok2'] = 2
        return 0, json.dumps({'type': 'step_start', 'sessionID': 'ses_ok2'})

    monkeypatch.setattr(sv, 'run_agent', agent)
    verdict = sv.run_row('git1', hub, {'id': 't_q1', 'brief_rel': 'b'}, TWO_DOORS, 0, sv.time.time() + 3 * 3600)
    assert verdict == 'ready', (verdict, hub.notes)
    assert len(pushed) == 1
    assert 'ses_q1' in sv.REFUSED_SIDS
    assert 'ses_ok2' not in sv.REFUSED_SIDS
    assert sv.COOL.get(('google/gemini-3.1-flash-lite', 0), 0) > sv.time.time()
    assert door2_saw_stub == [False], 'fresh fallback door must start clean without leftover 429 stub'
    assert [(k, ck) for k, ck, _ in seen_calls] == [('k1', False), ('k2', False), ('k2', True)]
    # Verify session_counts() excludes the quota-aborted ses_q1 while keeping healthy ses_ok2 + its 2 children
    db = str(tmp_path / 'oc.db')
    with closing(sqlite3.connect(db)) as con, con:
        con.execute('create table session_v2 (id text, parent_id text, model text)')
        m1 = json.dumps({'providerID': 'x-google', 'id': 'gemini-3.1-flash-lite'})
        m2 = json.dumps({'providerID': 'x-nvidia', 'id': 'inkling-2-small'})
        con.executemany('insert into session_v2 values (?,?,?)', [
            ('ses_q1', None, m1),
            ('ses_ok2', None, m2), ('ses_ok2_c1', 'ses_ok2', m2), ('ses_ok2_c2', 'ses_ok2', m2),
        ])
    counts = sv.session_counts(db)
    assert 'x-google/gemini-3.1-flash-lite' not in counts, counts
    assert counts['x-nvidia/inkling-2-small'] == [3, 2], counts


def test_quota_aborted_turn_with_carried_session_keeps_partial_edits_for_resumed_door(world, monkeypatch):
    _, pushed = world
    hub = Hub()
    seen_calls = []
    door2_saw_partial = []
    monkeypatch.setattr(sv, 'check_ask', lambda sid: None)

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        key = env['OC_KEY']
        seen_calls.append((key, list(cmd)))
        target = os.path.join(cwd, 'studies', 'x-r1.md')
        if key == 'k1':
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, 'w', encoding='utf-8') as f:
                f.write('# partial draft\n')
            tools = '\n'.join(json.dumps({'type': 'tool_use', 'part': {'tool': 'read'}}) for _ in range(sv.CARRY_TOOLS))
            out = (json.dumps({'type': 'step_start', 'sessionID': 'ses_carry1'}) + '\n' + tools + '\n'
                   + json.dumps({'type': 'retry', 'error': 'HTTP 429 quota exceeded'}))
            return 1, out
        if os.path.exists(target):
            with open(target, encoding='utf-8') as f:
                door2_saw_partial.append('partial draft' in f.read())
        else:
            door2_saw_partial.append(False)
        with open(target, 'w', encoding='utf-8') as f:
            f.write(FULL)
        return 0, json.dumps({'type': 'step_start', 'sessionID': 'ses_carry1'})

    monkeypatch.setattr(sv, 'run_agent', agent)
    verdict = sv.run_row('git5', hub, {'id': 't_q2', 'brief_rel': 'b'}, TWO_DOORS, 0, sv.time.time() + 3 * 3600)
    assert verdict == 'ready', (verdict, hub.notes)
    assert len(pushed) == 1
    assert door2_saw_partial == [True], 'resumed session must keep its partial edits'
    assert '--session' in seen_calls[1][1] and 'ses_carry1' in seen_calls[1][1]
    assert 'ses_carry1' not in sv.REFUSED_SIDS


def test_all_doors_quota_refused_after_partial_edits_never_pushes_or_posts_ready(world, monkeypatch):
    _, pushed = world
    hub = Hub()
    monkeypatch.setattr(sv, 'check_ask', lambda sid: sv.CHECK_PROMPT)

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        key = env['OC_KEY']
        if key == 'k1':
            os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
            with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
                f.write('broken 5-line stub\n')
            # Real git5 shape: >= CARRY_TOOLS tool calls before 429 quota -> carry stays non-None across doors
            tools = '\n'.join(json.dumps({'type': 'tool_use', 'part': {'tool': 'read'}}) for _ in range(sv.CARRY_TOOLS))
            return 1, (json.dumps({'type': 'step_start', 'sessionID': 'ses_r1'}) + '\n' + tools + '\n'
                       + json.dumps({'type': 'retry', 'error': 'HTTP 429 You exceeded your current quota'}))
        return 1, (json.dumps({'type': 'step_start', 'sessionID': 'ses_r2'}) + '\n'
                   + json.dumps({'type': 'retry', 'error': 'HTTP 429 rate limit exceeded'}))

    monkeypatch.setattr(sv, 'run_agent', agent)
    verdict = sv.run_row('git5', hub, {'id': 't_q3', 'brief_rel': 'b'}, TWO_DOORS, 0, sv.time.time() + 3 * 3600)
    assert verdict == 'nothing', (verdict, hub.notes)
    assert pushed == [], 'quota-aborted partial edits must never be pushed when no door succeeded'
    assert not any(n.startswith('READY ') for n in hub.notes), hub.notes
    assert 'ses_r1' in sv.REFUSED_SIDS and 'ses_r2' in sv.REFUSED_SIDS
    assert sv.CUT_SESSIONS == {}, 'discarded partial edits must not retain stale CUT_SESSIONS carry'


@pytest.mark.parametrize('turn_rc', [0, 124])
def test_clean_and_budget_cut_turns_with_changes_preserve_commit_checkpass_and_push(world, monkeypatch, turn_rc):
    _, pushed = world
    hub = Hub()
    cp_keys = []
    monkeypatch.setattr(sv, 'check_ask', lambda sid: sv.CHECK_PROMPT)
    monkeypatch.setattr(sv, 'children_of', lambda sid, db=sv.OC_DB: 2 if cp_keys else 0)

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        if sv.CHECK_PROMPT in cmd[-1]:
            cp_keys.append(env['OC_KEY'])
            return 0, json.dumps({'type': 'step_start', 'sessionID': 'ses_keep'})
        os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
        with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
            f.write(FULL)
        # Even if an earlier 429 retry appeared in stdout before recovery (rc=0) or budget cut (rc=124)
        out = (json.dumps({'type': 'step_start', 'sessionID': 'ses_keep'}) + '\n'
               + json.dumps({'type': 'retry', 'error': '429 Too Many Requests'}))
        return turn_rc, out

    monkeypatch.setattr(sv, 'run_agent', agent)
    verdict = sv.run_row('git2', hub, {'id': 't_keep_%d' % turn_rc, 'brief_rel': 'b'}, TWO_DOORS, 0, sv.time.time() + 3 * 3600)
    assert verdict == 'ready', (verdict, hub.notes)
    assert len(pushed) == 1 and cp_keys == ['k1']


def test_check_pass_429_cools_key_and_falls_back_to_healthy_door(world, monkeypatch):
    _, pushed = world
    hub = Hub()
    cp_attempts = []
    kids = {'n': 0}
    monkeypatch.setattr(sv, 'check_ask', lambda sid: sv.CHECK_PROMPT)
    monkeypatch.setattr(sv, 'children_of', lambda sid, db=sv.OC_DB: kids['n'])

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        key = env['OC_KEY']
        if sv.CHECK_PROMPT not in cmd[-1]:
            os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
            with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
                f.write(FULL)
            return 0, json.dumps({'type': 'step_start', 'sessionID': 'ses_m1'})
        cp_attempts.append(key)
        if key == 'k1':
            return 1, json.dumps({'type': 'retry', 'error': 'HTTP 429 quota exceeded (RequestsPerDay)'})
        kids['n'] = 2
        return 0, json.dumps({'type': 'step_start', 'sessionID': 'ses_m1'})

    monkeypatch.setattr(sv, 'run_agent', agent)
    verdict = sv.run_row('git2', hub, {'id': 't_cp1', 'brief_rel': 'b'}, TWO_DOORS, 0, sv.time.time() + 3 * 3600)
    assert verdict == 'ready' and len(pushed) == 1
    assert cp_attempts == ['k1', 'k2'], cp_attempts
    assert sv.COOL.get(('google/gemini-3.1-flash-lite', 0), 0) > sv.time.time()
    assert 'ses_m1' not in sv.REFUSED_SIDS


def test_check_pass_all_doors_refused_marks_session_refused_so_free_power_is_not_poisoned(world, monkeypatch):
    tmp_path, _ = world
    hub = Hub()
    cp_attempts = []
    monkeypatch.setattr(sv, 'check_ask', lambda sid: sv.CHECK_PROMPT)
    monkeypatch.setattr(sv, 'children_of', lambda sid, db=sv.OC_DB: 0)

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        key = env['OC_KEY']
        if sv.CHECK_PROMPT not in cmd[-1]:
            os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
            with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
                f.write(FULL)
            return 0, json.dumps({'type': 'step_start', 'sessionID': 'ses_m2'})
        cp_attempts.append(key)
        return 1, json.dumps({'type': 'retry', 'error': 'HTTP 429 quota exceeded'})

    monkeypatch.setattr(sv, 'run_agent', agent)
    sv.run_row('git2', hub, {'id': 't_cp2', 'brief_rel': 'b'}, TWO_DOORS, 0, sv.time.time() + 3 * 3600)
    assert cp_attempts == ['k1', 'k2'], cp_attempts
    assert 'ses_m2' in sv.REFUSED_SIDS
    db = str(tmp_path / 'oc2.db')
    with closing(sqlite3.connect(db)) as con, con:
        con.execute('create table session_v2 (id text, parent_id text, model text)')
        m1 = json.dumps({'providerID': 'x-google', 'id': 'gemini-3.1-flash-lite'})
        con.execute('insert into session_v2 values (?,?,?)', ('ses_m2', None, m1))
    assert sv.session_counts(db) == {}
