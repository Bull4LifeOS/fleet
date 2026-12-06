import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import queue, wake


def _dm(seq, kind, extra=''):
    text = kind if not extra else '%s %s' % (kind, extra)
    return {'seq': seq, 'sender': 'x', 'text': text}


def test_answer_order_and_exclusion():
    inbox = [
        _dm(3, 'HELP', 'me'),
        _dm(1, 'ANSWER', 'done'),
        _dm(2, 'STOP', 'now'),
        _dm(4, 'MERGE', 'pr'),
        _dm(5, 'ALARM', 'fire'),
        _dm(6, 'FIX', 'bug'),
    ]
    res = wake.plan(inbox, [], 'me')
    assert [d['seq'] for d in res['answer']] == [2, 5, 6, 3, 4]


def test_answer_groups_in_seq_order():
    inbox = [_dm(2, 'HELP'), _dm(1, 'HELP'), _dm(3, 'ALARM')]
    res = wake.plan(inbox, [], 'me')
    assert [d['seq'] for d in res['answer']] == [3, 1, 2]


def test_take_assigned_to_me():
    rows = [
        {'id': 'a', 'score': 1, 'cost': 1, 'assignee': 'me', 'fits': ['me']},
        {'id': 'b', 'score': 9, 'cost': 1, 'assignee': None, 'fits': ['me']},
    ]
    res = wake.plan([], rows, 'me')
    assert res['take']['id'] == 'a'


def test_take_unassigned_fits_me():
    rows = [
        {'id': 'a', 'score': 1, 'cost': 1, 'assignee': None, 'fits': ['other']},
        {'id': 'b', 'score': 5, 'cost': 1, 'assignee': None, 'fits': ['me']},
    ]
    res = wake.plan([], rows, 'me')
    assert res['take']['id'] == 'b'


def test_hand_unassigned_for_others_ranked():
    rows = [
        {'id': 'a', 'score': 1, 'cost': 1, 'assignee': None, 'fits': ['other']},
        {'id': 'b', 'score': 9, 'cost': 1, 'assignee': None, 'fits': ['me']},
        {'id': 'c', 'score': 4, 'cost': 1, 'assignee': None, 'fits': ['other2']},
    ]
    res = wake.plan([], rows, 'me')
    assert [r['id'] for r in res['hand']] == ['c', 'a']


def test_idle_when_nothing():
    res = wake.plan([], [], 'me')
    assert res['idle'] is True
    assert res['take'] is None
    assert res['answer'] == []
    assert res['hand'] == []


def test_not_idle_when_hand_only():
    rows = [{'id': 'a', 'score': 1, 'cost': 1, 'assignee': None, 'fits': ['other']}]
    res = wake.plan([], rows, 'me')
    assert res['idle'] is True
