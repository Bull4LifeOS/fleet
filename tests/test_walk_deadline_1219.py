"""WALK-DEADLINE (engine 12-19, row t_26121909374229071d): the end of a runner job - no door after the deadline, rows to the end.

Run 50440266657 runner4 (fleet code of 03:53Z) logged 'until 09:02Z'. agent_loop starts a row only with AGENT_S + ROW_MARGIN_S left,
but run_row's walk never looked at the clock again: from 08:57Z every door got the budget floor, max(60, until - now - 300) = 60 s,
and the six agents made 46 door attempts after 09:02:30Z (refused, busy, silent) until the job ended at 09:30:17Z - 28 minutes of
six agents, about 8 % of the job; 2 of those 60-second doors (resumed sessions) committed. Meanwhile agent_loop started a row only
with AGENT_S + ROW_MARGIN_S (65 min) left, so the agents whose rows ended earlier stopped one by one and sat idle while the job ran
on: git33 from 08:00Z, git35 from 08:45Z (211 agent-minutes); the job before it (until 03:20Z, ended 03:53Z) left four agents idle
28-97 min, 289 of 1212 agent-minutes. Now a row starts with MIN_ROW_S + ROW_MARGIN_S left, no door starts when its budget would
fall to the floor, and the code after the walk commits and pushes the row's work as before (a cut branch is judged like any other).
These tests drive run_row on the RESUME-BRANCH harness (a real git origin, a fake run_agent) and agent_loop, with a fake clock."""
import importlib.util
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('resume_branch_harness_walk_1219', os.path.join(HERE, 'test_resume_branch_1218.py'))
rb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rb)
sup = rb.sup
_dc = importlib.util.spec_from_file_location('door_carry_harness_walk_1219', os.path.join(HERE, 'test_door_carry_1219.py'))
dc = importlib.util.module_from_spec(_dc)
_dc.loader.exec_module(dc)


class Clock:
    """the supervisor's time module with a clock the test moves; everything else is the real module"""
    def __init__(self):
        self.now = 1_800_000_000.0

    def time(self):
        return self.now

    def sleep(self, s):
        self.now += s

    def __getattr__(self, name):
        return getattr(time, name)


def drive(tmp_path, monkeypatch, doors, turns, left):
    """run one row over `doors` with `left` seconds to the job's deadline; turns[i](cmd, cwd, clock) answers the i-th agent call"""
    root, _, _, _ = rb._origin(tmp_path)
    logs, cmds = [], []
    rb._env(monkeypatch, tmp_path, root, logs)
    clock = Clock()
    monkeypatch.setattr(sup, 'time', clock)
    monkeypatch.setattr(sup, 'walk_doors', lambda entries, offset, slow: iter(      # on this module's copy of the supervisor
        [('p/%s' % m, 'p', m, 0, 'k') for m in doors]))
    monkeypatch.setattr(sup, 'oc_config', lambda prov, mname: ({}, 'x-p/' + mname))
    monkeypatch.setattr(sup, 'preflight', lambda prov, mname, key: True)
    monkeypatch.setattr(sup, 'cool', lambda *a, **k: None)
    monkeypatch.setattr(sup, 'answered', lambda *a, **k: None)

    def agent(cmd, cwd=None, env=None, budget=None, stall=None, alive=None):
        cmds.append((list(cmd), budget))
        return turns[min(len(cmds), len(turns)) - 1](cmd, cwd, clock)
    monkeypatch.setattr(sup, 'run_agent', agent)
    pushes = []
    real_sh = sup.sh

    def sh(cmd, cwd=None, timeout=600, env=None):
        if cmd[:2] == ['git', 'push']:
            pushes.append(cmd[-1])
        return real_sh(cmd, cwd=cwd, timeout=timeout, env=env)
    monkeypatch.setattr(sup, 'sh', sh)
    hub = rb.Hub()
    verdict = sup.run_row('git1', hub, rb._row('BURST git1: working on this row now'), [], 0, clock.now + left)
    return verdict, cmds, logs, hub, pushes


def cut_dirty(cmd, cwd, clock):
    """a door that wrote a file, did not commit it, and was cut by its budget, which ran to the job's deadline"""
    with open(os.path.join(cwd, 'wip.txt'), 'w', encoding='utf-8') as f:
        f.write('half of the row\n')
    clock.now += 3600
    return 124, dc.explored('ses_cut')


def never(cmd, cwd, clock):
    raise AssertionError('a door started after the deadline: %s' % cmd)


def test_no_door_starts_once_the_job_deadline_has_passed(tmp_path, monkeypatch):
    verdict, cmds, logs, hub, pushes = drive(tmp_path, monkeypatch, ['m1', 'm2', 'm3'], [never], left=300 + 30)
    assert cmds == [], cmds                                          # the budget floor of 60 s is no door
    assert verdict == 'nothing' and not pushes, (verdict, pushes)
    assert any("job's time is up" in ln for ln in logs), logs
    assert any('deadline' in n for n in hub.notes), hub.notes        # the row's note says why no door ran


def test_a_walk_stops_at_the_deadline_after_a_cut_door(tmp_path, monkeypatch):
    def cut_late(cmd, cwd, clock):
        clock.now += 3600
        return 124, dc.explored('ses_cut')
    verdict, cmds, logs, hub, pushes = drive(tmp_path, monkeypatch, ['m1', 'm2', 'm3'], [cut_late, never], left=3600 + 330)
    assert len(cmds) == 1, [c for c, _ in cmds]                      # the carried session waits for no 60 s door
    assert verdict == 'nothing' and not pushes, (verdict, pushes)
    assert any("job's time is up" in ln for ln in logs), logs


def test_a_door_cut_by_the_deadline_keeps_its_work(tmp_path, monkeypatch):
    verdict, cmds, logs, hub, pushes = drive(tmp_path, monkeypatch, ['m1', 'm2', 'm3'], [cut_dirty, never], left=3600 + 600)
    assert len(cmds) == 1, [c for c, _ in cmds]                      # door 2 never starts
    assert pushes == ['HEAD:refs/heads/burst/t_1'], pushes           # the leftover change is committed and pushed
    assert verdict == 'ready', (verdict, hub.notes)
    assert any(n.startswith('READY burst/t_1 ') for n in hub.notes), hub.notes      # the walk ended on the change, as before


def test_before_the_deadline_the_walk_goes_on_down_the_chain(tmp_path, monkeypatch):
    def refused(cmd, cwd, clock):
        clock.now += 120
        return 1, dc.refused('ses_x')
    verdict, cmds, logs, hub, pushes = drive(tmp_path, monkeypatch, ['m1', 'm2'],
                                             [refused, lambda c, w, k: dc.works(c, w)], left=3600)
    assert len(cmds) == 2, [c for c, _ in cmds]                      # a refusal of 120 s is no quick busy retry: the next door
    assert cmds[-1][0][cmds[-1][0].index('-m') + 1] == 'x-p/m2'
    assert verdict == 'ready', (verdict, hub.notes)
    assert not any("job's time is up" in ln for ln in logs), logs


def test_a_door_that_starts_gets_more_than_the_floor(tmp_path, monkeypatch):
    _, cmds, _, _, _ = drive(tmp_path, monkeypatch, ['m1'], [lambda c, w, k: dc.works(c, w)], left=300 + 61)
    assert len(cmds) == 1 and cmds[0][1] >= 61, cmds                # the last door before the deadline has its real time


class Board:
    """the board as agent_loop reads it: one todo row for this agent"""
    def __init__(self):
        self.row_ = {'id': 't_9', 'title': 'R', 'status': 'todo', 'assignee': 'git1', 'brief_rel': 'b.md', 'events': []}

    def rows(self):
        return [self.row_]

    def row(self, rid):
        return self.row_

    def claim(self, rid):
        return None


def loop(monkeypatch, left):
    clock = Clock()
    monkeypatch.setattr(sup, 'time', clock)
    monkeypatch.setattr(sup, 'log', lambda *a: None)
    monkeypatch.setattr(sup, 'burst_on', lambda read=None: True)
    monkeypatch.setattr(sup, 'IDLE_S', 0)
    monkeypatch.setattr(sup, 'NAP_S', 0)
    worked = []

    def work(name, hub, row, entries, offset, until):
        worked.append((row['id'], int(until - clock.now)))
        return 'nothing'
    monkeypatch.setattr(sup, 'run_row', work)
    end = sup.agent_loop(1, [], 'x', clock.now + left, {}, hub=Board())
    return end, worked


def test_an_agent_starts_a_row_with_half_an_hour_left(monkeypatch):
    end, worked = loop(monkeypatch, 30 * 60)
    assert worked and worked[0] == ('t_9', 30 * 60), worked          # 12-19: this agent sat idle for the job's last hour
    assert end == 'idle', end


def test_an_agent_with_less_than_a_short_row_left_ends(monkeypatch):
    end, worked = loop(monkeypatch, sup.MIN_ROW_S + sup.ROW_MARGIN_S - 1)
    assert worked == [] and end == 'time', (end, worked)
