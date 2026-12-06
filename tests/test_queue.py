from superleader import queue


def test_gain_per_cost_beats_raw_score():
    items = [{'id': 'a', 'score': 10, 'cost': 10}, {'id': 'b', 'score': 4, 'cost': 1}]
    assert [i['id'] for i in queue.rank(items)] == ['b', 'a']


def test_blocked_items_are_never_taken():
    items = [{'id': 'a', 'score': 9, 'cost': 1, 'blocked': True}, {'id': 'b', 'score': 1, 'cost': 1}]
    assert queue.biggest(items)['id'] == 'b'
    assert queue.biggest([{'id': 'a', 'score': 9, 'cost': 1, 'blocked': True}]) is None


def test_ties_go_to_the_older_item_then_the_id():
    items = [{'id': 'b', 'score': 2, 'cost': 1, 'age_h': 1}, {'id': 'a', 'score': 2, 'cost': 1, 'age_h': 1},
             {'id': 'c', 'score': 2, 'cost': 1, 'age_h': 5}]
    assert [i['id'] for i in queue.rank(items)] == ['c', 'a', 'b']


def test_no_cost_counts_the_score_alone():
    assert queue.value({'score': 3}) == 3.0 and queue.value({}) == 0.0
