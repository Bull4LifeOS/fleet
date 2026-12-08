"""Tests for superleader.stall: the per-row counter that forces a re-plan."""

from superleader import stall


def test_first_stalled_cycle_returns_one():
    state = {}
    assert stall.update(state, 'row-1', False) == 1


def test_update_stores_the_count_it_returns():
    state = {}
    assert stall.update(state, 'row-1', False) == 1
    assert stall.update(state, 'row-1', False) == 2
    assert state['row-1'] == 2


def test_replan_is_false_through_two_stalled_cycles():
    state = {}
    assert stall.replan(state, 'row-1') is False
    stall.update(state, 'row-1', False)
    assert stall.replan(state, 'row-1') is False
    stall.update(state, 'row-1', False)
    assert stall.replan(state, 'row-1') is False


def test_replan_is_true_on_the_third_stalled_cycle():
    state = {}
    stall.update(state, 'row-1', False)
    stall.update(state, 'row-1', False)
    assert stall.update(state, 'row-1', False) == 3
    assert stall.replan(state, 'row-1') is True


def test_progress_resets_the_count_to_zero():
    state = {'row-1': 3}
    assert stall.update(state, 'row-1', True) == 0
    assert state['row-1'] == 0
    assert stall.replan(state, 'row-1') is False


def test_a_reset_cycle_restarts_the_stall_count():
    state = {}
    for _ in range(3):
        stall.update(state, 'row-1', False)
    stall.update(state, 'row-1', True)
    assert stall.update(state, 'row-1', False) == 1
    assert stall.replan(state, 'row-1') is False


def test_truthy_progress_value_resets_the_count():
    state = {'row-1': 4}
    assert stall.update(state, 'row-1', 1) == 0


def test_rows_are_counted_independently():
    state = {}
    stall.update(state, 'row-1', False)
    stall.update(state, 'row-1', False)
    stall.update(state, 'row-1', False)
    stall.update(state, 'row-2', False)
    assert state == {'row-1': 3, 'row-2': 1}
    assert stall.replan(state, 'row-1') is True
    assert stall.replan(state, 'row-2') is False


def test_missing_row_never_needs_a_replan():
    assert stall.replan({}, 'never-seen') is False


def test_unreadable_state_never_needs_a_replan():
    assert stall.replan(None, 'row-1') is False
    assert stall.replan([], 'row-1') is False


def test_garbled_counts_are_sanitised():
    # A hand-edited state may hold strings, negatives, None or bools.
    assert stall.update({'row-1': '2'}, 'row-1', False) == 3
    assert stall.update({'row-1': -7}, 'row-1', False) == 1
    assert stall.update({'row-1': None}, 'row-1', False) == 1
    assert stall.update({'row-1': 'many'}, 'row-1', False) == 1
    assert stall.update({'row-1': True}, 'row-1', False) == 2


def test_update_rejects_a_non_mapping_state():
    for bad in (None, [], 'state', 3):
        try:
            stall.update(bad, 'row-1', False)
        except TypeError as exc:
            assert 'state' in str(exc)
        else:
            raise AssertionError('expected TypeError for %r' % (bad,))


def test_update_rejects_an_unhashable_row():
    try:
        stall.update({}, ['row-1'], False)
    except TypeError as exc:
        assert 'row' in str(exc)
    else:
        raise AssertionError('expected TypeError for an unhashable row')
