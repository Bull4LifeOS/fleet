"""RECORD-EVERY-TRY (engine_helper2 12-21, row t_261221122628f4f331): a door that ends at the 1-token preflight ends in the hub's
record like any other door end.

12-21 05:53-11:21Z on one runner, nvidia/z-ai/glm-5.3-flash: key 1 gave 'no response headers in 45 s' 47 times and key 2 an
instant 429 94 times (47 refusals after the re-asks); the hub's runner_doors read tried 54, answered 0, ended 2 - the two
preflight branches of run_row logged to the job's stdout and appended to the row's tried list, then 'continue'd before the
pulse() that writes 'BURST gitN: door X ended (rc .. in .. s, no change: <codes>; ..)', the only note the hub counts
as an end with its codes (hub runner_doors.py DOOR_RX, copied below). A door that stays silent or refuses now writes that
note, one per key it was asked, before the next door takes the row.
"""
import importlib.util
import os
import re
import subprocess

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('burst_supervisor_preflight_notes', os.path.join(ROOT, 'burst', 'supervisor.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)

# the hub's own reader of a door end (command_center/runner_doors.py DOOR_RX, read 12-21): a note this does not match is no end to it
HUB_DOOR_RX = re.compile(r"^BURST (git\d+): door (\S+) ended \(rc \S+ in \d+ s, [^:;]*: ([^;]*);")

BRIEF = '# W-x: a study\n\n## FILES\n\n- studies/x-r1.md\n\n## CHECK\n\npytest\n'
FULL = '# x\n' + ''.join('\n## %d section\n\n%s\n' % (n, 'a measured line with its source. ' * 80) for n in (1, 2, 3))
TWO_MODELS = [('p/m1', 'p', 'm1', ['k1']), ('p/m2', 'p', 'm2', ['k2'])]
TWO_KEYS = [('p/m1', 'p', 'm1', ['k1', 'k2']), ('p/m2', 'p', 'm2', ['k3'])]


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
    monkeypatch.setattr(sv, 'PREFLIGHT_S', dict(sv.PREFLIGHT_S, p=45))
    return tmp_path


def walk(monkeypatch, hub, entries, gates):
    """run one row: the door gate answers from gates in order (False: silent, a str: refused, True: answers); the agent turn
    writes the study file and records how many notes the board held when it started"""
    asked, started = [], []        # started: the notes the board held when each agent turn began

    def gate(prov, model, key, say=None, wait=None, timeout=None, base=None):
        asked.append(key)
        return gates[len(asked) - 1]

    def agent(cmd, cwd, env, budget, stall=None, alive=None):
        started.append(list(hub.notes))
        os.makedirs(os.path.join(cwd, 'studies'), exist_ok=True)
        with open(os.path.join(cwd, 'studies', 'x-r1.md'), 'w', encoding='utf-8') as f:
            f.write(FULL)
        return 0, ''
    monkeypatch.setattr(sv, 'door_gate', gate)
    monkeypatch.setattr(sv, 'run_agent', agent)
    verdict = sv.run_row('git1', hub, {'id': 't_x', 'brief_rel': 'b'}, entries, 0, sv.time.time() + 3 * 3600)
    return verdict, asked, started


def ends(hub):
    out = []
    for n in hub.notes:
        m = HUB_DOOR_RX.match(n)
        if m:
            out.append((m.group(1), m.group(2), [c.strip() for c in m.group(3).split(',')], n))
    return out


def test_a_silent_door_writes_its_end_before_the_next_door_takes_the_row(world, monkeypatch):
    hub = Hub()
    verdict, asked, started = walk(monkeypatch, hub, TWO_MODELS, [(False, 45), (True, 1)])
    assert verdict == 'ready' and asked == ['k1', 'k2']
    got = ends(hub)
    assert len(got) == 1, hub.notes
    runner, door, codes, text = got[0]
    assert (runner, door, codes) == ('git1', 'p/m1', ['no_headers'])
    assert 'rc 125 in 45 s' in text and 'next door' in text
    assert text in started[0], 'the end is on the board before the answering door starts'


def test_a_refused_preflight_writes_its_end_with_the_doors_own_words(world, monkeypatch):
    hub = Hub()
    verdict, asked, started = walk(monkeypatch, hub, TWO_MODELS, [('HTTP 429 rate_limit', 1), (True, 1)])
    assert verdict == 'ready'
    got = ends(hub)
    assert len(got) == 1, hub.notes
    assert got[0][1] == 'p/m1' and got[0][2] == ['429', 'rate_limit'], got
    assert 'rc 1 in 1 s' in got[0][3]


def test_each_key_asked_writes_its_own_end_so_a_door_with_two_keys_counts_two_tries(world, monkeypatch):
    hub = Hub()
    verdict, asked, started = walk(monkeypatch, hub, TWO_KEYS, [(False, 45), ('HTTP 429', 1), (True, 1)])
    assert verdict == 'ready' and asked == ['k1', 'k2', 'k3']
    got = ends(hub)
    assert [(g[1], g[2]) for g in got] == [('p/m1', ['no_headers']), ('p/m1', ['429'])], hub.notes
    assert started and all(g[3] in started[0] for g in got), 'both ends are on the board before the answering turn starts'


def test_a_door_that_answers_its_preflight_writes_no_end(world, monkeypatch):
    hub = Hub()
    verdict, asked, started = walk(monkeypatch, hub, TWO_MODELS, [(True, 1)])
    assert verdict == 'ready' and asked == ['k1']
    assert ends(hub) == []


def test_the_note_is_the_one_the_hubs_chooser_reads_codes_from():
    text = sv.preflight_end_note('git3', 'nvidia/z-ai/glm-5.3-flash', 125, 45, 'no_headers', 60)
    m = HUB_DOOR_RX.match(text)
    assert m and m.group(1) == 'git3' and m.group(2) == 'nvidia/z-ai/glm-5.3-flash' and m.group(3) == 'no_headers'
    assert 'no turn' in text, 'a reader of the row sees that no agent turn ran'
