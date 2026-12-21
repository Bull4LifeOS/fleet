"""UNCAP-1221 (engine 12-21, row t_2612211653377e3167; the admin 12-21 ~16:5xZ: "you place timer on them ... non were able to
finsh in your stupid cap ... you burned an agent and api call for nothing"). A runner agent that is still working is never cut by
a clock of ours: a row's turn, the check pass and the study turn may use the job's own time left (GitHub's job limit is the only
wall), and a turn that has written STALL_WORK_BYTES waits STALL_WORK_S of silence, longer than a dead door's STALL_S.
Measured 12-20 16:55Z - 12-21 16:55Z (runner_goodput_jobs.json): 37 of 283 check passes cut at CHECK_S 15 min (super-vl 17 of 42),
2 working turns cut at AGENT_S 60 min, 6 working turns (16 KB+ written) cut at the 7 min stall, while 4 silences past 420 s
(longest 569 s) ended in more output."""
import os
import re

SUP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'burst', 'supervisor.py')


def _src():
    with open(SUP, encoding='utf-8') as f:
        return f.read()


def test_no_turn_budget_is_capped_by_a_clock_of_ours():
    s = _src()
    assert not re.search(r'min\(\s*(AGENT_S|CHECK_S)\s*,', s), 'a turn budget is min(AGENT_S|CHECK_S, time left): a cap of ours'


def test_a_working_turn_waits_longer_than_a_dead_door():
    ns = {}
    for name in ('STALL_S', 'STALL_WORK_S'):
        m = re.search(r'^%s = (.+?)(\s+#.*)?$' % name, _src(), re.M)
        ns[name] = eval(m.group(1), {}, dict(ns))    # noqa: S307 - our own constant lines (7 * 60, STALL_S, 20 * 60)
    assert ns['STALL_WORK_S'] >= 20 * 60 > ns['STALL_S']
