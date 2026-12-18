"""DOOR-YIELD (engine 12-18, row t_26121807030567c0e9): each runner turn logs its door and the seconds to its first worktree change.

The engine reads the runner seats' goodput from these job logs (tools/runner_goodput.py). 12-17..12-18: 63 % of 115 timed seat-h
left a commit and 23 % went to doors that ran up to 3600 s and wrote nothing, but the agent line named no door and no write
time - so goodput per model, and the point where a door that writes nothing can be left safely, could not be read.
"""
import importlib.util
import os
import subprocess
import threading
import time

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('burst_supervisor_door_yield', os.path.join(ROOT, 'burst', 'supervisor.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)

BRIEF = '# W-x: a study\n\n## FILES\n\n- studies/x-r1.md\n\n## CHECK\n\npytest\n'
# pause, never time.sleep: 12-18 07:21Z and 07:27Z (fleet CI) the full suite ran this file after tests/test_retry.py had left
# time.sleep stubbed to a no-op, so the 'first change' test read the write before its pause had run
pause = threading.Event().wait
FULL = '# x\n' + ''.join('\n## %d section\n\n%s\n' % (n, 'a measured line with its source. ' * 80) for n in (1, 2, 3))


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
def repo(tmp_path):
    r = str(tmp_path / 'r')
    subprocess.run(['git', 'init', '-q', '-b', 'main', r], check=True)
    with open(os.path.join(r, 'a.txt'), 'w') as f:
        f.write('a\n')
    git(r, 'add', '-A')
    git(r, 'commit', '-q', '-m', 'base')
    return r


def test_first_write_reads_none_when_the_turn_changed_nothing(repo):
    fw = sv.FirstWrite(repo, every=0.05)
    with open(os.path.join(repo, 'opencode.json'), 'w') as f:     # the supervisor's own config is no write of the turn
        f.write('{}')
    pause(0.3)
    assert fw.stop() is None


def test_first_write_reads_the_seconds_to_the_first_change(repo):
    fw = sv.FirstWrite(repo, every=0.05)
    pause(0.3)
    wrote = time.time() - fw.t0
    with open(os.path.join(repo, 'b.txt'), 'w') as f:
        f.write('b\n')
    pause(0.4)
    got = fw.stop()
    assert got is not None and wrote <= got <= wrote + 10, (wrote, got)     # never before the write; a loaded machine polls late


def test_a_git_warning_on_stderr_is_no_write(repo, monkeypatch):
    # sh() merges stderr into its output: a warning git prints there must never read as a dirty worktree (FirstWrite reads
    # stdout only)
    real = subprocess.run

    def noisy(cmd, *a, **k):
        p = real(cmd, *a, **k)
        if cmd[:1] == ['git'] and k.get('capture_output'):
            p.stderr = (p.stderr or '') + 'warning: unable to access a config file\n'
        return p
    monkeypatch.setattr(sv.subprocess, 'run', noisy)
    fw = sv.FirstWrite(repo, every=0.05)
    pause(0.3)
    assert fw.stop() is None


def test_a_commit_made_and_left_clean_is_a_write(repo):
    fw = sv.FirstWrite(repo, every=10)                             # no poll inside the turn: stop() reads the end
    with open(os.path.join(repo, 'c.txt'), 'w') as f:
        f.write('c\n')
    git(repo, 'add', '-A')
    git(repo, 'commit', '-q', '-m', 'turn')
    assert fw.stop() is not None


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
    monkeypatch.setattr(sv, 'walk_doors', lambda entries, offset, slow: iter([('p/m1', 'p', 'm1', 0, 'k'),
                                                                              ('p/m2', 'p', 'm2', 1, 'k')]))
    monkeypatch.setattr(sv, 'oc_config', lambda prov, name: ({}, prov + '/' + name))
    monkeypatch.setattr(sv, 'prompt_for', lambda name, row, brief: 'PROMPT')
    monkeypatch.setattr(sv, 'check_ask', lambda sid: None)
    monkeypatch.setattr(sv, 'root_session', lambda wt, db=None: None)
    monkeypatch.setattr(sv, 'push_branch', lambda *a: None)
    return tmp_path


def test_the_agent_line_names_the_door_that_ran_the_turn_and_its_first_write(world, monkeypatch, capsys):
    hub, calls = Hub(), []

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        calls.append(1)
        if len(calls) == 1:
            return 124, ''                       # the first door writes nothing to its budget
        os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
        with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
            f.write(FULL)
        return 0, ''
    monkeypatch.setattr(sv, 'run_agent', agent)
    assert sv.run_row('git1', hub, {'id': 't_x', 'brief_rel': 'b'}, [], 0, sv.time.time() + 3 * 3600) == 'ready'
    lines = [ln for ln in capsys.readouterr().out.splitlines() if ' agent rc ' in ln]
    assert len(lines) == 1, lines
    assert 'commit(s), door p/m2 key 2 first write ' in lines[0] and not lines[0].endswith('first write none'), lines[0]
