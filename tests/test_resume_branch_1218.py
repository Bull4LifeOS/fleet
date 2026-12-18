"""RESUME-BRANCH (engine 12-18, row t_26121814395965b63c): a sent-back runner row resumes its pushed branch.

Measured 12-18 (the 27 newest finished runner jobs): 48 of 79 rows ran 2+ agent turns and those repeats were 51 % of all agent
seconds, because run_row started every attempt from origin/main. K1 FENCED-JOURNAL (t_261218060724dbb151) took three 60-minute
turns although its first attempt was right but for one extra file; K8 GOAL-CONTRACT (t_2612180734288f7b0d) redid 58 minutes of
work to fix 1 failing test of 6213. These tests drive run_row against a real git origin: a narrow FIX starts the next attempt
from the pushed branch (merged with the newer main), and an end that built nothing still starts from main."""
import importlib.util
import os
import subprocess
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location('burst_supervisor_resume_branch', os.path.join(ROOT, 'burst', 'supervisor.py'))
sup = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sup)

ID = ['-c', 'user.name=t', '-c', 'user.email=t@x.invalid', '-c', 'commit.gpgsign=false']
NARROW = "FIX: changed files outside the brief's FILES: studies/x.md [burst_lander round 1]"


def _git(cwd, *args):
    p = subprocess.run(['git'] + list(args), cwd=str(cwd), capture_output=True, text=True)
    assert p.returncode == 0, (args, p.stdout, p.stderr)
    return p.stdout.strip()


def _commit(cwd, fname, text, msg):
    with open(os.path.join(str(cwd), fname), 'w', encoding='utf-8') as f:
        f.write(text)
    _git(cwd, 'add', '.')
    _git(cwd, *(ID + ['commit', '-q', '-m', msg]))
    return _git(cwd, 'rev-parse', 'HEAD')


def _origin(tmp_path, clash=False):
    """a bare origin: main = A then C (newer main); burst/t_1 = A + B (the last attempt's pushed work); a full clone as ROOT"""
    bare, seed, root = tmp_path / 'origin.git', tmp_path / 'seed', tmp_path / 'root'
    _git(tmp_path, 'init', '-q', '--bare', str(bare))
    _git(tmp_path, 'init', '-q', str(seed))
    _git(seed, 'checkout', '-q', '-b', 'main')
    _commit(seed, 'a.txt', 'a\n', 'A')
    _git(seed, 'remote', 'add', 'origin', str(bare))
    _git(seed, 'push', '-q', 'origin', 'main')
    _git(seed, 'checkout', '-q', '-b', 'burst/t_1')
    b = _commit(seed, 'a.txt' if clash else 'b.txt', 'the last attempt\n', 'B')
    _git(seed, 'push', '-q', 'origin', 'burst/t_1')
    _git(seed, 'checkout', '-q', 'main')
    c = _commit(seed, 'a.txt' if clash else 'c.txt', 'newer main\n', 'C')
    _git(seed, 'push', '-q', 'origin', 'main')
    _git(tmp_path, 'clone', '-q', str(bare), str(root))
    return root, bare, b, c


def _has(cwd, sha):
    return subprocess.run(['git', 'merge-base', '--is-ancestor', sha, 'HEAD'], cwd=str(cwd), capture_output=True).returncode == 0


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


def _env(monkeypatch, tmp_path, root, logs):
    cfg = tmp_path / 'gitconfig'
    cfg.write_text('')
    monkeypatch.setenv('GIT_CONFIG_GLOBAL', str(cfg))         # the machine's own git config (signing, hooks) stays out
    monkeypatch.setenv('GIT_CONFIG_NOSYSTEM', '1')
    monkeypatch.setattr(sup, 'ROOT', str(root))
    monkeypatch.setattr(sup, 'WORK', str(tmp_path / 'work'))
    monkeypatch.setattr(sup, 'OUT', str(tmp_path / 'out'))
    monkeypatch.setattr(sup, 'FirstWrite', NoWrite)
    monkeypatch.setattr(sup, 'pulse', lambda hub, rid, text: None)
    monkeypatch.setattr(sup, 'log', lambda *a: logs.append(' '.join(str(x) for x in a)))
    monkeypatch.setattr(sup.time, 'sleep', lambda s: None)
    monkeypatch.setattr(sup, 'walk_doors', lambda entries, offset, slow: iter([('p/m', 'p', 'm', 0, 'k')]))
    monkeypatch.setattr(sup, 'oc_config', lambda prov, mname: ({}, 'x-p/m'))
    monkeypatch.setattr(sup, 'study_file', lambda brief: None)
    monkeypatch.setattr(sup, 'check_ask', lambda sid, db=None: None)
    monkeypatch.setattr(sup, 'root_session', lambda wt, db=None: None)
    real_sh = sup.sh

    def sh(cmd, cwd=None, timeout=600, env=None):
        if cmd[1:3] == ['-m', 'pytest']:
            return 0, '1 passed in 0.01s'
        return real_sh(cmd, cwd=cwd, timeout=timeout, env=env)
    monkeypatch.setattr(sup, 'sh', sh)


def _row(note):
    return {'id': 't_1', 'brief_rel': 'b.md', 'events': [{'by': 'engine', 'data': {'note': note}}]}


def test_resumable_reads_the_fault_not_the_word():
    assert sup.resumable(NARROW)
    assert sup.resumable('FIX: conflicts with main in superleader/review.py; rebase your branch on origin/main and push again')
    assert sup.resumable('FIX: added lines hold a secret or private word (an email address at a.md:3); remove it')
    assert sup.resumable('FIX: the branch weakens a check (tests/test_x.py:4 assert removed); restore it')
    assert sup.resumable('RETRY (feeder): attempt 1 of 2 ended and its seat moved on: BURST git6: burst/t_1 pushed with RED tests: '
                         '4 failed, 6214 passed. Back to todo for a fresh attempt from main; fix that reason first.')
    assert not sup.resumable('RETRY (feeder): attempt 1 of 2 ended and its seat moved on: BURST git1: no change after 60 s')
    assert not sup.resumable('FIX: the branch adds nothing beyond origin/main; push the real change [burst_lander round 1]')
    assert not sup.resumable('RELEASE (engine 14:07Z): back to the queue')
    assert not sup.resumable('')


def test_a_feeder_retry_is_the_newest_send_back():
    row = {'events': [{'by': 'engine', 'data': {'note': NARROW}},
                      {'by': 'git6', 'data': {'note': 'BURST git6: burst/t_1 pushed with RED tests: 4 failed'}},
                      {'by': 'engine', 'data': {'note': 'RETRY (feeder): attempt 1 of 2 ended: 4 failed'}}]}
    assert sup.newest_fix(row, 'git34').startswith('RETRY'), sup.newest_fix(row, 'git34')


def test_a_narrow_fix_resumes_the_pushed_branch_merged_with_main(tmp_path, monkeypatch):
    root, _, b, c = _origin(tmp_path)
    logs, seen = [], {}
    _env(monkeypatch, tmp_path, root, logs)

    def agent(cmd, cwd=None, env=None, budget=None, stall=None, alive=None):
        seen.update(b=_has(cwd, b), c=_has(cwd, c), told='already holds the last attempt' in cmd[-1])
        return 0, '{"type":"text","sessionID":"ses_1"}\n' * 40
    monkeypatch.setattr(sup, 'run_agent', agent)
    hub = Hub()
    got = sup.run_row('git1', hub, _row(NARROW), [], 0, time.time() + 3600)
    assert seen == {'b': True, 'c': True, 'told': True}, seen        # the last attempt's work, on the newest main, and said so
    assert got == 'nothing', got                                    # the old commit is not this attempt's change: nothing re-pushed
    assert any('no change after' in n for n in hub.notes), hub.notes


def test_the_resumed_attempt_counts_and_pushes_only_on_top_of_the_old_work(tmp_path, monkeypatch):
    root, bare, b, c = _origin(tmp_path)
    logs = []
    _env(monkeypatch, tmp_path, root, logs)

    def agent(cmd, cwd=None, env=None, budget=None, stall=None, alive=None):
        _commit(cwd, 'fix.txt', 'the one fault, fixed\n', 'fix')
        return 0, '{"type":"text","sessionID":"ses_1"}\n' * 40
    monkeypatch.setattr(sup, 'run_agent', agent)
    hub = Hub()
    got = sup.run_row('git1', hub, _row(NARROW), [], 0, time.time() + 3600)
    assert got == 'ready', (got, hub.notes)
    assert any(ln.startswith('git1 t_1 agent rc 0') and ' 1 commit(s)' in ln for ln in logs), logs
    pushed = tmp_path / 'check'
    _git(tmp_path, 'clone', '-q', '-b', 'burst/t_1', str(bare), str(pushed))
    assert _has(pushed, b) and _has(pushed, c), 'the pushed branch keeps the last attempt and the newest main'


def test_an_end_that_built_nothing_starts_from_main(tmp_path, monkeypatch):
    root, _, b, c = _origin(tmp_path)
    logs, seen = [], {}
    _env(monkeypatch, tmp_path, root, logs)

    def agent(cmd, cwd=None, env=None, budget=None, stall=None, alive=None):
        seen.update(b=_has(cwd, b), c=_has(cwd, c), told='already holds the last attempt' in cmd[-1])
        return 0, '{"type":"text","sessionID":"ses_1"}\n' * 40
    monkeypatch.setattr(sup, 'run_agent', agent)
    sup.run_row('git1', Hub(), _row('RETRY (feeder): attempt 1 of 2 ended and its seat moved on: BURST git1: no change after 60 s'),
                [], 0, time.time() + 3600)
    assert seen == {'b': False, 'c': True, 'told': False}, seen


def test_a_conflict_with_main_leaves_the_merge_to_the_agent(tmp_path, monkeypatch):
    root, _, b, c = _origin(tmp_path, clash=True)
    logs, seen = [], {}
    _env(monkeypatch, tmp_path, root, logs)

    def agent(cmd, cwd=None, env=None, budget=None, stall=None, alive=None):
        st = subprocess.run(['git', 'status', '--porcelain'], cwd=cwd, capture_output=True, text=True).stdout
        seen.update(b=_has(cwd, b), c=_has(cwd, c), clean=not [ln for ln in st.splitlines() if 'opencode.json' not in ln],
                    told='CONFLICTS with origin/main' in cmd[-1])
        return 0, '{"type":"text","sessionID":"ses_1"}\n' * 40
    monkeypatch.setattr(sup, 'run_agent', agent)
    sup.run_row('git1', Hub(), _row('FIX: conflicts with main in a.txt; rebase your branch on origin/main and push again'),
                [], 0, time.time() + 3600)
    assert seen == {'b': True, 'c': False, 'clean': True, 'told': True}, seen
