"""BUSY-SESSIONS (engine 12-18, row t_2612181231314a10a7): a quick busy refusal's session is no session to judge.

Measured 12-18 13:35Z: vitals free_power RED for git33, git35 and git36 - "0 child sessions in 84 burst sessions of
deepseek-v4.1-flash-1214". In the runner logs every deepseek door that day was a 429 in 2 s ("door busy ... the same door again",
then "door refused"); no deepseek turn ran. run_row noted the final refusal's session (refused_session) but not the busy retries
before it, so each 429 retry stayed in session_counts as a root session with no sub-agent, and the meter read a model that never
worked as one that works without sub-agents."""
import importlib.util
import json
import os
import sqlite3

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location('burst_supervisor_busy_sessions', os.path.join(ROOT, 'burst', 'supervisor.py'))
sup = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sup)


class Hub:
    def __init__(self):
        self.notes = []

    def brief(self, rel):
        return 'a brief'

    def note(self, rid, text):
        self.notes.append(text)


class NoWrite:
    def __init__(self, wt, every=None):
        pass

    def stop(self):
        return None


def _db(path, sids):
    con = sqlite3.connect(path)
    con.execute('create table session_v2 (id text, parent_id text, model text)')
    m = json.dumps({'providerID': 'x-orca', 'id': 'deepseek/deepseek-v4.1-flash-1214-free'})
    con.executemany('insert into session_v2 values (?,?,?)', [(s, None, m) for s in sids])
    con.commit()
    con.close()


def test_the_busy_retries_of_a_refused_door_are_not_sessions_to_judge(tmp_path, monkeypatch):
    work, out_dir = tmp_path / 'work', tmp_path / 'out'
    monkeypatch.setattr(sup, 'WORK', str(work))
    monkeypatch.setattr(sup, 'OUT', str(out_dir))
    monkeypatch.setattr(sup, 'FirstWrite', NoWrite)
    monkeypatch.setattr(sup, 'pulse', lambda hub, rid, text: None)
    monkeypatch.setattr(sup, 'prompt_for', lambda name, row, brief: 'p')
    monkeypatch.setattr(sup, 'log', lambda *a: None)
    monkeypatch.setattr(sup.time, 'sleep', lambda s: None)
    monkeypatch.setattr(sup, 'walk_doors', lambda entries, offset, slow: iter([('orca/deepseek/x', 'orca', 'deepseek/x', 0, 'k')]))
    monkeypatch.setattr(sup, 'oc_config', lambda prov, mname: ({}, 'x-orca/deepseek/x'))

    def fake_sh(cmd, cwd=None, env=None, timeout=None):
        if cmd[:3] == ['git', 'worktree', 'add']:
            wt = cmd[-2]
            os.makedirs(os.path.join(str(tmp_path), 'gd'), exist_ok=True)
            os.makedirs(wt, exist_ok=True)
            with open(os.path.join(wt, '.git'), 'w', encoding='utf-8') as f:
                f.write('gitdir: ' + os.path.join(str(tmp_path), 'gd'))
        if cmd[:3] == ['git', 'rev-list', '--count']:
            return 0, '0'
        return 0, ''
    monkeypatch.setattr(sup, 'sh', fake_sh)
    said = iter(['s1', 's2', 's3'])                  # two busy 429s (RETRY_TRIES), then the refusal that moves to the next door

    def fake_agent(cmd, cwd=None, env=None, budget=None, stall=None, alive=None):
        return 1, '{"type":"error","sessionID":"%s","error":"429 Too Many Requests: rate_limit"}\n' % next(said)
    monkeypatch.setattr(sup, 'run_agent', fake_agent)
    sup.REFUSED_SIDS.clear()
    sup.COOL.clear()
    try:
        got = sup.run_row('git33', Hub(), {'id': 't_busy', 'brief_rel': 'b.md'}, [], 0, sup.time.time() + 3600)
        assert got == 'nothing'
        assert sup.REFUSED_SIDS == {'s1', 's2', 's3'}, sup.REFUSED_SIDS
        db = str(tmp_path / 'opencode.db')
        _db(db, ['s1', 's2', 's3'])
        assert sup.session_counts(db) == {}, sup.session_counts(db)     # no deepseek session left to read as "no sub-agent"
    finally:
        sup.REFUSED_SIDS.clear()
        sup.COOL.clear()
