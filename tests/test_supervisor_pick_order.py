"""F-queue-wire (engine 12-09, row t_2612190659271d7ff6): agent_loop picks by gain per cost via pick_first.

The runner seat used to take todo[0] in board order; it now ranks its todo by
superleader.queue.value (gain per cost), falling back to board order when the kit
is absent or the rows are unscored.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'burst'))
import supervisor as S  # noqa: E402


def entry(score=None, cost=None, blocked=False, ident='x', full=None):
    row = {'id': ident, 'score': score, 'cost': cost, 'blocked': blocked}
    if full is None:
        full = {'id': ident}
    return (row, full, (ident, None, None))


def test_gain_per_cost_picks_the_higher_ratio_entry():
    todo = [entry(score=2, cost=1, ident='a'), entry(score=9, cost=1, ident='b')]
    assert S.pick_first(todo) is todo[1]


def test_blocked_entry_is_never_picked():
    todo = [entry(score=9, cost=1, blocked=True, ident='a'),
            entry(score=1, cost=1, ident='b')]
    assert S.pick_first(todo) is todo[1]


def test_two_unscored_entries_keep_board_order():
    todo = [entry(ident='a'), entry(ident='b')]
    assert S.pick_first(todo) is todo[0]


def test_one_entry_todo_returns_itself():
    todo = [entry(score=5, cost=2, ident='a')]
    assert S.pick_first(todo) is todo[0]


def test_fallback_when_kit_absent(monkeypatch):
    # simulate a broken import by hiding superleader
    real_import = __builtins__.__import__ if hasattr(__builtins__, '__import__') else __import__

    def fake_import(name, *a, **k):
        if name == 'superleader' or name.startswith('superleader.'):
            raise ImportError('boom')
        return real_import(name, *a, **k)

    monkeypatch.setattr('builtins.__import__', fake_import)
    todo = [entry(score=2, cost=1, ident='a'), entry(score=9, cost=1, ident='b')]
    assert S.pick_first(todo) is todo[0]