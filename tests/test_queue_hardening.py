"""Hardening tests for superleader.queue degenerate inputs.

These pin the current treatment of zero/negative/missing/None/string
costs and scores, truthy blocked flags, and missing age, so a future
refactor cannot silently change which row a lead takes first.
"""

from superleader import queue


def test_zero_cost_returns_the_score_alone():
    assert queue.value({'score': 7, 'cost': 0}) == 7.0
    assert queue.value({'score': 7, 'cost': 0.0}) == 7.0


def test_negative_cost_returns_the_score_alone():
    assert queue.value({'score': 7, 'cost': -1}) == 7.0
    assert queue.value({'score': 7, 'cost': -2.5}) == 7.0


def test_none_cost_returns_the_score_alone():
    assert queue.value({'score': 7, 'cost': None}) == 7.0
    # A missing cost behaves the same as a None cost.
    assert queue.value({'score': 7}) == 7.0


def test_none_score_and_none_cost_counts_as_zero():
    assert queue.value({'score': None, 'cost': None}) == 0.0
    assert queue.value({'cost': None}) == 0.0


def test_none_score_with_positive_cost_counts_as_zero():
    assert queue.value({'score': None, 'cost': 2}) == 0.0


def test_string_numbers_are_coerced():
    assert queue.value({'score': '9', 'cost': '2'}) == 4.5
    assert queue.value({'score': '6', 'cost': '0'}) == 6.0
    assert queue.value({'score': '6', 'cost': '-3'}) == 6.0


def test_string_numbers_coerce_in_ranking():
    items = [
        {'id': 'a', 'score': '10', 'cost': '2'},
        {'id': 'b', 'score': '9', 'cost': '2'},
    ]
    assert queue.biggest(items)['id'] == 'a'


def test_zero_or_negative_cost_row_keeps_its_score_in_ranking():
    # value 6 (score alone, zero cost) beats a gain per cost of 5.
    items = [
        {'id': 'a', 'score': 10, 'cost': 2},
        {'id': 'b', 'score': 6, 'cost': 0},
        {'id': 'c', 'score': 4, 'cost': -1},
    ]
    assert [i['id'] for i in queue.rank(items)] == ['b', 'a', 'c']


def test_truthy_blocked_flag_excludes_a_row():
    for blocked in (True, 1, 'yes', [1]):
        items = [
            {'id': 'a', 'score': 99, 'cost': 1, 'blocked': blocked},
            {'id': 'b', 'score': 1, 'cost': 1},
        ]
        assert [i['id'] for i in queue.rank(items)] == ['b']
        assert queue.biggest(items)['id'] == 'b'


def test_zero_or_empty_blocked_flag_keeps_a_row():
    for blocked in (0, '', None, False):
        items = [
            {'id': 'a', 'score': 9, 'cost': 1, 'blocked': blocked},
            {'id': 'b', 'score': 1, 'cost': 1},
        ]
        assert queue.biggest(items)['id'] == 'a'


def test_all_truthy_blocked_rows_have_no_biggest():
    items = [
        {'id': 'a', 'score': 9, 'cost': 1, 'blocked': 1},
        {'id': 'b', 'score': 1, 'cost': 1, 'blocked': 'yes'},
    ]
    assert queue.rank(items) == []
    assert queue.biggest(items) is None


def test_set_age_outranks_missing_age_on_equal_value():
    # 'z' wins over 'a' despite the id, because a set age_h beats a missing one.
    items = [
        {'id': 'a', 'score': 2, 'cost': 1},
        {'id': 'z', 'score': 2, 'cost': 1, 'age_h': 3},
    ]
    assert [i['id'] for i in queue.rank(items)] == ['z', 'a']


def test_missing_and_none_age_tie_then_fall_back_to_id():
    items = [
        {'id': 'b', 'score': 2, 'cost': 1, 'age_h': None},
        {'id': 'a', 'score': 2, 'cost': 1},
    ]
    assert [i['id'] for i in queue.rank(items)] == ['a', 'b']


def test_zero_age_ties_with_missing_age_then_falls_back_to_id():
    items = [
        {'id': 'b', 'score': 2, 'cost': 1, 'age_h': 0},
        {'id': 'a', 'score': 2, 'cost': 1},
    ]
    assert [i['id'] for i in queue.rank(items)] == ['a', 'b']
