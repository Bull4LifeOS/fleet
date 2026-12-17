"""STUDY-STUB-GATE: a study row whose one file is only its STUDY note gets one more agent turn, and is never READY."""
import importlib.util
import os
import subprocess

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('burst_supervisor_stub_gate', os.path.join(ROOT, 'burst', 'supervisor.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)

BRIEF = '# W-x: a study\n\n## FILES\n\n- studies/x-r1.md\n\n## CHECK\n\npytest\n'
STUB = '# x\n\n## STUDY note\n\n- **PLAN:** §1 question; §2 ranked techniques;\n  §3 record.\n- **DONE-10/10:** this file.\n'
FULL = STUB + ''.join('\n## §%d section\n\n%s\n' % (n, 'a measured line with its source. ' * 80) for n in (1, 2, 3))


def test_the_study_file_is_the_one_studies_entry_of_the_brief():
    assert sv.study_file(BRIEF) == 'studies/x-r1.md'
    assert sv.study_file('FILES: studies/x-r1.md, tools/a.py\n') is None
    assert sv.study_file('## FILES\n- superleader/a.py\n') is None
    assert sv.study_file('') is None


def test_refusal_names_the_size_and_the_missing_sections():
    why = sv.study_refusal(STUB, 'studies/x-r1.md')
    assert why and 'bytes' in why and '1, 2, 3' in why
    assert sv.study_refusal(FULL, 'studies/x-r1.md') is None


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
    # the study parser is read from the real repository, the worktrees from the temporary one
    monkeypatch.setattr(sv, 'study_file', lambda brief: 'studies/x-r1.md')
    monkeypatch.setattr(sv, 'ROOT', root)
    monkeypatch.setattr(sv, 'WORK', str(tmp_path / 'work'))
    monkeypatch.setattr(sv, 'OUT', str(tmp_path / 'out'))
    monkeypatch.setattr(sv, 'walk_doors', lambda entries, offset, slow: iter([('p/m', 'p', 'm', 0, 'k')]))
    monkeypatch.setattr(sv, 'oc_config', lambda prov, name: ({}, 'p/m'))
    monkeypatch.setattr(sv, 'prompt_for', lambda name, row, brief: 'PROMPT')
    monkeypatch.setattr(sv, 'check_ask', lambda sid: None)         # a checker ran: the CHECK-PASS turn is not asked (readers alone no longer skip it)
    monkeypatch.setattr(sv, 'root_session', lambda wt: None)
    monkeypatch.setattr(sv, 'push_branch', lambda *a: None)
    return tmp_path


def run(monkeypatch, bodies):
    """run_row with an agent that writes bodies[turn] into the study file -> (verdict, hub, the prompts it was sent)"""
    hub, asked = Hub(), []

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        asked.append(cmd[-1])
        os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
        with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
            f.write(bodies[min(len(asked), len(bodies)) - 1])
        return 0, ''
    monkeypatch.setattr(sv, 'run_agent', agent)
    verdict = sv.run_row('git1', hub, {'id': 't_x', 'brief_rel': 'b'}, [], 0, sv.time.time() + 3600)
    return verdict, hub, asked


def test_a_stub_gets_one_more_turn_and_the_full_study_is_ready(world, monkeypatch):
    verdict, hub, asked = run(monkeypatch, [STUB, FULL])
    assert verdict == 'ready' and len(asked) == 2
    assert 'the study has no body' in asked[1] and 'studies/x-r1.md' in asked[1]
    assert any(n.startswith('READY ') for n in hub.notes)


def test_a_study_still_a_stub_is_never_ready(world, monkeypatch):
    verdict, hub, asked = run(monkeypatch, [STUB])
    assert verdict == 'stub' and len(asked) == 2, 'one more turn, no more'
    assert not any(n.startswith(('READY', 'SEEN')) for n in hub.notes)
    assert any(n.startswith('BURST git1: not READY: the study has no body') for n in hub.notes)


def test_a_full_first_turn_is_asked_nothing_more(world, monkeypatch):
    verdict, hub, asked = run(monkeypatch, [FULL])
    assert verdict == 'ready' and len(asked) == 1
