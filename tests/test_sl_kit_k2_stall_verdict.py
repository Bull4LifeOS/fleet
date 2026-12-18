"""Tests for SL-KIT K2 STALL-VERDICT (superleader/stall.py + superleader/wake.py).

The verdict: every claimed row is classed from the evidence read for it - seat_gone,
no_progress, waiting, looping - and a wake routes by that class (answer / hand / unblock /
stop) and refuses a wake that has no trigger evidence. Spec: docs/research/sl-q2.md "Take
first" (line 85) with its sources 2 (CG-Lateral: a scheduled nudge measures zero), 3 (Think
Again: the trigger is the repeated action), 4 (FieldMedic: declare from the machine's live
state) and 6 (MGraph: slow and stalled are different measurements).

Red-first: the no-evidence refusal and the four classes do not exist on fleet main.
"""

from superleader import stall, wake

ME = 'me'
NOW = 1000


def _row(rid='r1', **kw):
    """One board row: claimed by ME, healthy queue numbers."""
    row = {'id': rid, 'assignee': ME, 'score': 1.0, 'cost': 1.0, 'age_h': 1.0}
    row.update(kw)
    return row





# ------------------------------------------------------- fixtures, one per class

def test_a_dead_seat_beside_a_claim_is_seat_gone():
    verdict = stall.verdict(_row(), {'session_live': False, 'last_seen_at': 900}, NOW)
    assert verdict['class'] == 'seat_gone'
    assert verdict['row'] == 'r1'
    assert verdict['stalled'] is True
    # The deciding evidence is read from the seat, never from the row's own text.
    assert verdict['evidence']['session_live'] is False


def test_a_named_blocker_is_waiting():
    evidence = {'session_live': True, 'last_seen_at': 100, 'blocked_on': 'ready r2',
                'pace_seconds': 60}
    verdict = stall.verdict(_row(), evidence, NOW + 5000)
    assert verdict['class'] == 'waiting'
    assert verdict['evidence']['blocked_on'] == 'ready r2'


def test_the_same_action_committed_twice_is_looping():
    evidence = {'session_live': True, 'last_seen_at': 100,
                'actions': ['edit stall.py', 'edit stall.py'], 'pace_seconds': 60}
    verdict = stall.verdict(_row(), evidence, NOW + 5000)
    assert verdict['class'] == 'looping'
    assert verdict['evidence']['action'] == 'edit stall.py'


def test_the_same_action_twice_by_count_is_looping():
    evidence = {'session_live': True, 'last_seen_at': 100, 'last_action': 'run tests',
                'times': 2, 'pace_seconds': 60}
    verdict = stall.verdict(_row(), evidence, NOW + 5000)
    assert verdict['class'] == 'looping'


def test_silence_past_the_rows_own_pace_is_no_progress():
    evidence = {'session_live': True, 'last_seen_at': 940, 'pace_seconds': 30}
    verdict = stall.verdict(_row(), evidence, NOW)
    assert verdict['class'] == 'no_progress'
    assert verdict['evidence']['silence_s'] == 60
    assert verdict['evidence']['pace_s'] == 30


def test_progress_inside_the_rows_pace_is_not_a_stall():
    evidence = {'session_live': True, 'last_seen_at': 990, 'pace_seconds': 600}
    verdict = stall.verdict(_row(), evidence, NOW)
    assert verdict['class'] == 'unknown'
    assert verdict['stalled'] is False
    assert verdict['evidence_seen'] is True


# ------------------------------------------------------- missing evidence

def test_missing_evidence_is_unknown():
    for missing in (None, 'seat r1', 7, [], {}):
        verdict = stall.verdict(_row(), missing, NOW)
        assert verdict['class'] == 'unknown', missing
        assert verdict['stalled'] is False
        assert verdict['evidence_seen'] is False
        assert verdict['evidence'] == {}


def test_a_seat_never_read_live_is_not_seat_gone():
    """A missing liveness read is not a dead seat (H10: the seat is read, never assumed)."""
    evidence = {'last_seen_at': 100, 'pace_seconds': 30}
    verdict = stall.verdict(_row(), evidence, NOW + 5000)
    assert verdict['class'] == 'unknown'
    assert verdict['evidence_seen'] is True


def test_a_row_with_no_measured_pace_has_no_progress_verdict():
    """No pace means no stall claim: the verdict comes from the row's own measure."""
    evidence = {'session_live': True, 'last_seen_at': 100}
    verdict = stall.verdict(_row(), evidence, NOW + 5000)
    assert verdict['class'] == 'unknown'
    assert verdict['evidence_seen'] is True


# ------------------------------------------------------- order and evidence carried

def test_a_dead_seat_outranks_a_named_blocker():
    evidence = {'session_live': False, 'blocked_on': 'ready r2', 'last_seen_at': 900}
    verdict = stall.verdict(_row(), evidence, NOW)
    assert verdict['class'] == 'seat_gone'


def test_a_named_blocker_outranks_a_missed_pace():
    evidence = {'session_live': True, 'last_seen_at': 100, 'blocked_on': 'ready r2',
                'pace_seconds': 30}
    verdict = stall.verdict(_row(), evidence, NOW + 5000)
    assert verdict['class'] == 'waiting'


def test_the_verdict_carries_the_pace_and_the_row_when_no_pace_is_given():
    evidence = {'session_live': True, 'last_seen_at': 100, 'pace_seconds': 60}
    assert stall.verdict(_row(pace_seconds=20), evidence, NOW)['class'] == 'no_progress'


def test_verdict_uses_the_evidence_clock_when_now_is_missing():
    evidence = {'session_live': True, 'last_seen_at': 990, 'pace_seconds': 5, 'now': NOW}
    assert stall.verdict(_row(), evidence, None)['class'] == 'no_progress'


def test_a_row_id_that_is_not_a_string_is_reported_as_given():
    verdict = stall.verdict({'id': 7}, {'session_live': False}, NOW)
    assert verdict['row'] == 7
    assert verdict['class'] == 'seat_gone'


# ------------------------------------------------------- what counts as a read

def test_evidence_seen_names_a_field_that_was_read():
    assert stall.evidence_seen({'session_live': True}) is True
    assert stall.evidence_seen({'last_seen_at': 900}) is True
    assert stall.evidence_seen({'blocked_on': 'ready r2'}) is True
    assert stall.evidence_seen({'actions': ['a']}) is True
    assert stall.evidence_seen({'pace_seconds': 60}) is True


def test_evidence_seen_is_false_for_nothing_read():
    for empty in (None, 7, 'seat r1', [], {}, {'r1': {'session_live': False}}):
        assert stall.evidence_seen(empty) is False, empty


# ------------------------------------------------------- the measure (counters)

def test_counts_count_verdicts_by_class():
    stall.reset_counts()
    stall.verdict(_row(), {'session_live': False}, NOW)
    stall.verdict(_row(), {'session_live': True, 'last_seen_at': 990, 'pace_seconds': 600}, NOW)
    stall.verdict(_row(), None, NOW)
    counts = stall.counts()
    assert counts['seat_gone'] == 1
    assert counts['unknown'] == 2


def test_counts_returns_a_copy_the_caller_cannot_mutate():
    stall.reset_counts()
    stall.counts()['seat_gone'] = 99
    assert stall.counts()['seat_gone'] == 0


def test_reset_counts_clears_every_class():
    stall.verdict(_row(), {'session_live': False}, NOW)
    stall.verdict(_row(), {'session_live': False}, NOW)
    stall.reset_counts()
    assert set(stall.counts().values()) == {0}
    assert sorted(stall.counts()) == ['looping', 'no_progress', 'seat_gone', 'unknown', 'waiting']


# ------------------------------------------------------- wake.plan routing

def test_plan_without_evidence_is_exactly_todays_wake():
    """No read step ran, so the wake is the four-key wake it was before (KEEP)."""
    rows = [_row('r1'), _row('r2', assignee='', fits=['she'], score=2.0)]
    inbox = [{'seq': 1, 'text': 'HELP x'}]
    plan = wake.plan(inbox, rows, ME)
    assert plan == {'answer': inbox, 'take': rows[0], 'hand': [rows[1]], 'idle': False}


def test_a_held_row_no_evidence_named_is_refused_not_woken():
    """A read that found nothing cannot pass for a wake (sl-q2.md:81)."""
    wake.reset_refusals()
    plan = wake.plan([], [_row()], ME, evidence={}, now=NOW)
    assert plan['route'] == []
    assert plan['verdicts']['r1']['evidence_seen'] is False
    assert [r['row'] for r in plan['refused']] == ['r1']
    assert wake.refusals() == 1


def test_a_held_row_never_named_in_a_read_mapping_is_refused():
    plan = wake.plan([], [_row()], ME, evidence={'r9': {'session_live': True}}, now=NOW)
    assert plan['route'] == []
    assert [r['row'] for r in plan['refused']] == ['r1']


def test_plan_routes_each_class_to_its_action():
    cases = [
        ({'session_live': False, 'last_seen_at': 900}, 'stop'),
        ({'session_live': True, 'last_seen_at': 100, 'blocked_on': 'ready r2',
          'pace_seconds': 60}, 'unblock'),
        ({'session_live': True, 'last_seen_at': 100, 'actions': ['a', 'a'],
          'pace_seconds': 60}, 'stop'),
        ({'session_live': True, 'last_seen_at': 900, 'pace_seconds': 30}, 'answer'),
    ]
    for evidence, action in cases:
        plan = wake.plan([], [_row()], ME, evidence=evidence, now=NOW + 5000)
        assert len(plan['route']) == 1, evidence
        entry = plan['route'][0]
        assert entry['action'] == action, evidence
        assert entry['row'] == 'r1'
        assert entry['class'] == stall.verdict(_row(), evidence, NOW + 5000)['class']
        assert entry['why']
        assert plan['refused'] == []


def test_plan_never_wakes_a_row_with_no_trigger_evidence():
    """Red-first: a wake with no logged trigger is refused, not sent."""
    wake.reset_refusals()
    plan = wake.plan([], [_row()], ME, evidence={}, now=NOW)
    assert plan['route'] == []
    assert plan['verdicts']['r1']['class'] == 'unknown'
    assert plan['verdicts']['r1']['evidence_seen'] is False
    # The refusal is logged with its reason and is countable (sl-q2.md:76-81).
    assert [r['row'] for r in plan['refused']] == ['r1']
    assert 'no evidence' in plan['refused'][0]['why']
    assert wake.refusals() == 1
    wake.reset_refusals()
    assert wake.refusals() == 0


def test_plan_routes_a_stalled_row_and_refuses_the_unread_one():
    rows = [_row('r1'), _row('r2')]
    evidence = {'r1': {'session_live': True, 'last_seen_at': 900, 'pace_seconds': 30}}
    plan = wake.plan([], rows, ME, evidence=evidence, now=NOW)
    assert [e['row'] for e in plan['route']] == ['r1']
    assert [e['row'] for e in plan['refused']] == ['r2']
    assert sorted(plan['verdicts']) == ['r1', 'r2']


def test_plan_accepts_one_evidence_dict_for_every_row():
    evidence = {'session_live': True, 'last_seen_at': 900, 'pace_seconds': 30}
    plan = wake.plan([], [_row('r1'), _row('r2')], ME, evidence=evidence, now=NOW)
    assert [e['action'] for e in plan['route']] == ['answer', 'answer']


def test_plan_does_not_wake_a_healthy_claimed_row():
    evidence = {'session_live': True, 'last_seen_at': 990, 'pace_seconds': 600}
    plan = wake.plan([], [_row()], ME, evidence=evidence, now=NOW)
    assert plan['route'] == []
    assert plan['refused'] == []
    assert plan['verdicts']['r1']['stalled'] is False


def test_plan_routes_only_the_rows_this_lead_holds():
    other = _row('r2', assignee='she')
    evidence = {'session_live': True, 'last_seen_at': 900, 'pace_seconds': 30}
    plan = wake.plan([], [_row('r1'), other], ME, evidence=evidence, now=NOW)
    assert [e['row'] for e in plan['route']] == ['r1']
    assert 'r2' not in plan['verdicts']


def test_a_claimed_row_with_no_verdict_keeps_the_wake_idle_rule_unchanged():
    """idle is still (take is None and not answer): evidence is not required for it."""
    plan = wake.plan([], [], ME, evidence=None, now=NOW)
    assert plan['idle'] is True


def test_plan_does_not_mutate_its_inputs():
    rows = [_row('r1'), _row('r2', assignee='')]
    inbox = [{'seq': 2, 'text': 'HELP x'}]
    evidence = {'session_live': True, 'last_seen_at': 900, 'pace_seconds': 30}
    wake.plan(inbox, rows, ME, evidence=evidence, now=NOW)
    assert rows[0] == _row('r1')
    assert rows[1] == _row('r2', assignee='')
    assert inbox == [{'seq': 2, 'text': 'HELP x'}]
    assert evidence == {'session_live': True, 'last_seen_at': 900, 'pace_seconds': 30}


def test_plan_keeps_the_answer_list_and_the_take_row_when_routing():
    inbox = [{'seq': 1, 'text': 'FIX x'}]
    evidence = {'session_live': True, 'last_seen_at': 900, 'pace_seconds': 30}
    plan = wake.plan(inbox, [_row()], ME, evidence=evidence, now=NOW)
    assert plan['answer'] == inbox
    assert plan['take']['id'] == 'r1'
    assert plan['idle'] is False