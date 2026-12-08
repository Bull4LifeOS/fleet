"""Edge-case tests for superleader.loop under messy real-world input.

The fake board stands in for the network/board calls ``loop`` makes, so
failures can be injected without any real network. Tests that found a bug
in ``loop.py`` say so in their docstring; the rest pin behaviour that
already worked so a refactor cannot silently change it.
"""

import copy

from superleader import loop


class FakeBoard:
    """In-memory board double recording claims/notes and injecting failures."""

    def __init__(self, assigned=(), open_rows=(), rows_exc=None,
                 claim_exc=None, note_exc=None):
        self.assigned_rows = assigned
        self.open_rows = open_rows
        self.rows_exc = rows_exc
        self.claim_exc = claim_exc
        self.note_exc = note_exc
        self.claim_calls = []
        self.note_calls = []

    def rows(self, assignee=None, status=None):
        if self.rows_exc is not None:
            raise self.rows_exc
        if status is not None:
            return self.open_rows
        return self.assigned_rows

    def claim(self, row_id):
        self.claim_calls.append(row_id)
        if self.claim_exc is not None:
            raise self.claim_exc

    def note(self, row_id, text):
        self.note_calls.append((row_id, text))
        if self.note_exc is not None:
            raise self.note_exc


def make_row(row_id='a', **overrides):
    """One assigned-to-agent-a board row, with optional field overrides."""
    row = {'id': row_id, 'score': 5, 'cost': 1, 'assignee': 'agent-a',
           'fits': ['agent-a']}
    row.update(overrides)
    return row


def test_empty_board_and_missing_rows_are_idle():
    """Pin: a board returning None/[] rows yields an idle plan, no posts."""
    for assigned, open_rows in ((None, None), ([], [])):
        board = FakeBoard(assigned=assigned, open_rows=open_rows)
        res = loop.run_once(board, 'agent-a', inbox=())
        assert res['idle'] is True
        assert res['take'] is None
        assert res['claimed'] is None
        assert board.claim_calls == []
        assert board.note_calls == []


def test_board_is_none_or_has_no_rows_returns_error():
    """Bug found: run_once(None/int/object, ...) crashed with AttributeError
    because only BoardError was caught around the board reads."""
    for bad_board in (None, 123, object()):
        res = loop.run_once(bad_board, 'agent-a', inbox=())
        assert isinstance(res.get('error'), str)
        assert res['error']
        assert 'claimed' not in res


def test_board_rows_generic_failure_returns_error():
    """Bug found: board.rows raising OSError/ConnectionError/RuntimeError
    (a network failure in a real board) crashed instead of returning the
    documented {"error": ...} dict, as BoardError already did."""
    for exc in (OSError('net down'), ConnectionError('refused'),
                RuntimeError('boom'), loop.BoardError(400, 'nope')):
        board = FakeBoard(rows_exc=exc)
        res = loop.run_once(board, 'agent-a', inbox=())
        assert res == {'error': str(exc)}


def test_rows_wrong_types_do_not_crash():
    """Bug found: rows() returning an int crashed list(int); returning a
    string was iterated character by character and a single row dict was
    iterated by its keys, so an assigned row was silently dropped."""
    board = FakeBoard(assigned=123, open_rows=[])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] is None
    assert res['idle'] is True

    board = FakeBoard(assigned='agent-a', open_rows=[])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] is None
    assert res['idle'] is True

    board = FakeBoard(assigned=make_row(), open_rows=[])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] == 'a'


def test_rows_iterator_failure_returns_error():
    """Bug found: a board-rows generator raising mid-iteration crashed,
    because the rows were materialised outside the BoardError handler."""
    def stream():
        yield make_row()
        raise RuntimeError('stream broke')

    board = FakeBoard(assigned=stream(), open_rows=[])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res == {'error': 'stream broke'}


def test_inbox_wrong_types_do_not_crash():
    """Bug found: inbox=123 crashed inside wake.plan (list of an int), and
    a single DM dict was iterated by keys so its answer was lost."""
    board = FakeBoard(assigned=[make_row()])
    res = loop.run_once(board, 'agent-a', inbox=123)
    assert res['claimed'] == 'a'
    assert board.note_calls[0][1].endswith('answers 0, handed 0')

    board = FakeBoard(assigned=[make_row()])
    dm = {'seq': 1, 'sender': 'x', 'text': 'STOP now'}
    res = loop.run_once(board, 'agent-a', inbox=dm)
    assert res['claimed'] == 'a'
    assert len(res['answer']) == 1
    assert board.note_calls[0][1].endswith('answers 1, handed 0')

    for inbox in ('STOP now', None, 0):
        board = FakeBoard(assigned=[make_row()])
        res = loop.run_once(board, 'agent-a', inbox=inbox)
        assert res['claimed'] == 'a'
        assert res['answer'] == []


def test_inbox_messy_dms_do_not_crash():
    """Pin: non-dict DMs, non-string text and bad seq values are ignored or
    coerced by wake.plan rather than crashing the wake."""
    inbox = [None, 123, 'STOP', {'text': 123},
             {'seq': 'bad', 'text': 'STOP now'},
             {'seq': None, 'text': 'ALARM x'},
             {'text': 'ANSWER hi'}]
    board = FakeBoard(assigned=[make_row()])
    res = loop.run_once(board, 'agent-a', inbox=inbox)
    assert res['claimed'] == 'a'
    assert [dm['text'] for dm in res['answer']] == ['STOP now', 'ALARM x']
    assert board.note_calls[0][1].endswith('answers 2, handed 0')


def test_bad_score_cost_and_age_do_not_crash_ranking():
    """Bug found: score='abc', cost=[1] or age_h='abc' crashed float()
    inside queue, via wake.plan, so one messy row killed the whole wake."""
    bad = make_row('a', score='x' * 10000, cost=[1], age_h={'h': 1})
    good = make_row('c', score=2, cost=1)
    open_bad_age = {'id': 'b', 'score': 1, 'cost': 1, 'assignee': None,
                    'fits': ['other'], 'age_h': 'abc'}
    board = FakeBoard(assigned=[bad, good], open_rows=[open_bad_age])
    res = loop.run_once(board, 'agent-a', inbox=())
    # Sanitised row 'a' counts score/cost 1 (value 1); 'c' (value 2) wins.
    assert res['claimed'] == 'c'
    assert [row['id'] for row in res['hand']] == ['b']
    assert res['hand'][0]['age_h'] == 0


def test_non_finite_and_huge_numbers_do_not_poison_ranking():
    """Bug found: an inf/nan score outranked every finite row (nan/inf
    comparisons), and a huge int score raised OverflowError in float()."""
    for bad_score in (float('inf'), float('nan'), 10 ** 400):
        good = make_row('c', score=10, cost=1)
        bad = make_row('a', score=bad_score, cost=1)
        board = FakeBoard(assigned=[bad, good])
        res = loop.run_once(board, 'agent-a', inbox=())
        assert res['claimed'] == 'c'


def test_numeric_strings_and_zero_negative_boundaries_still_rank():
    """Pin preserved behaviour: numeric strings coerce via queue, and a
    zero/negative-cost row keeps its score alone (so zero rows still take)."""
    by_string = make_row('a', score='9', cost='2')   # value 4.5
    by_zero_cost = make_row('b', score=4, cost=0)    # value 4
    board = FakeBoard(assigned=[by_string, by_zero_cost])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] == 'a'

    for score, cost in ((0, 0), (-5, -1), (0, 1)):
        board = FakeBoard(assigned=[make_row('z', score=score, cost=cost)])
        res = loop.run_once(board, 'agent-a', inbox=())
        assert res['claimed'] == 'z'


def test_bad_fits_types_do_not_crash_or_false_match():
    """Bug found: fits=123 crashed `me in 123` in wake.plan, and a string
    fits='agent-a' substring-matched a different agent name 'agent'."""
    board = FakeBoard(assigned=[],
                      open_rows=[make_row('b', assignee=None, fits=123)])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] is None
    assert res['idle'] is True
    assert res['hand'] == []

    board = FakeBoard(assigned=[],
                      open_rows=[make_row('b', assignee=None, fits='agent-a')])
    res = loop.run_once(board, 'agent', inbox=())
    assert res['claimed'] is None
    assert [row['id'] for row in res['hand']] == ['b']

    board = FakeBoard(assigned=[],
                      open_rows=[make_row('b', assignee=None, fits='agent-a')])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] == 'b'
    assert res['take']['fits'] == ['agent-a']


def test_board_rows_are_not_mutated():
    """Pin: score/cost defaults and fits normalisation apply to the copied
    queue item, never to the board's own row dicts."""
    row = {'id': 'a', 'assignee': 'agent-a', 'fits': 'agent-a'}
    before = copy.deepcopy(row)
    board = FakeBoard(assigned=[row])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] == 'a'
    assert row == before
    assert res['take']['score'] == 1
    assert res['take']['cost'] == 1
    assert res['take']['fits'] == ['agent-a']


def test_claim_and_note_generic_failures_return_error():
    """Bug found: claim/note raising a non-BoardError crashed; only
    BoardError was caught, though the documented contract is {"error": ...}."""
    board = FakeBoard(assigned=[make_row()],
                      claim_exc=ConnectionError('claim down'))
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res == {'error': 'claim down'}
    assert board.note_calls == []

    board = FakeBoard(assigned=[make_row()],
                      note_exc=RuntimeError('note boom'))
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res == {'error': 'note boom'}
    assert board.claim_calls == ['a']  # claim succeeded before note failed

    board = FakeBoard(assigned=[make_row()],
                      claim_exc=loop.BoardError(400, 'nope'))
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res == {'error': 'nope'}
    assert board.note_calls == []


def test_events_failure_never_loses_claim_or_note(tmp_path, monkeypatch):
    """Bug found: an events.append failure (path is a directory, empty or
    non-string path, disk error) crashed the wake and, on the claim path,
    the WAKE note was never posted even though the claim had succeeded."""
    def claimed_with(events_path):
        board = FakeBoard(assigned=[make_row()])
        res = loop.run_once(board, 'agent-a', inbox=(),
                            events_path=events_path)
        assert res['claimed'] == 'a'
        assert len(board.note_calls) == 1

    claimed_with(str(tmp_path))                      # path is a directory
    claimed_with('')                                 # empty path
    claimed_with(123)                                # wrong type
    blocker = tmp_path / 'blocker'
    blocker.write_text('not a folder', encoding='utf-8')
    claimed_with(str(blocker / 'events.jsonl'))      # parent is a file

    def boom(*args, **kwargs):
        raise RuntimeError('disk full')

    monkeypatch.setattr(loop.events, 'append', boom)
    claimed_with(str(tmp_path / 'events.jsonl'))


def test_events_failure_on_idle_returns_idle_plan(tmp_path, monkeypatch):
    """Bug found: on the idle path events.append sat outside any handler,
    so an unwritable events path crashed instead of returning the plan."""
    board = FakeBoard(assigned=[], open_rows=[])
    res = loop.run_once(board, 'agent-a', inbox=(),
                        events_path=str(tmp_path))
    assert res['idle'] is True
    assert res['claimed'] is None

    def boom(*args, **kwargs):
        raise OSError('disk full')

    monkeypatch.setattr(loop.events, 'append', boom)
    res = loop.run_once(board, 'agent-a', inbox=(),
                        events_path=str(tmp_path / 'events.jsonl'))
    assert res['idle'] is True
    assert res['claimed'] is None


def test_events_path_windows_style_and_nested(tmp_path, monkeypatch):
    """Pin: a Windows-style events path must not crash the wake (on POSIX
    the backslashes are a literal filename; elsewhere event logging is
    best-effort), and a nested POSIX path still creates its folders."""
    monkeypatch.chdir(tmp_path)
    board = FakeBoard(assigned=[make_row()])
    res = loop.run_once(board, 'agent-a', inbox=(),
                        events_path=r'C:\Users\x\events.jsonl')
    assert res['claimed'] == 'a'
    assert len(board.note_calls) == 1

    nested = tmp_path / 'deep' / 'deeper' / 'events.jsonl'
    board = FakeBoard(assigned=[make_row()])
    res = loop.run_once(board, 'agent-a', inbox=(), events_path=nested)
    assert res['claimed'] == 'a'
    board = FakeBoard(assigned=[], open_rows=[])
    res = loop.run_once(board, 'agent-a', inbox=(), events_path=nested)
    assert res['idle'] is True
    kinds = [ev['kind'] for ev in loop.events.read(nested)]
    assert kinds == ['start', 'idle']


def test_me_wrong_types_and_long_unicode():
    """Pin: me=None/int/'' match no agent-a row and never crash; a very
    long unicode agent name round-trips into the claim and WAKE note."""
    for me in (None, 123, ''):
        board = FakeBoard(assigned=[make_row()])
        res = loop.run_once(board, me, inbox=())
        assert res['claimed'] is None
        assert board.claim_calls == []

    me = 'é' * 5000
    row_id = 'café-🚀-' + 'x' * 5000
    board = FakeBoard(assigned=[make_row(row_id, assignee=me)])
    res = loop.run_once(board, me, inbox=())
    assert res['claimed'] == row_id
    note = board.note_calls[0][1]
    assert note.startswith('WAKE %s: took %s,' % (me, row_id))


def test_unicode_and_very_long_row_id_and_inbox_text():
    """Pin: unicode/very long row ids and DM text survive claim and note."""
    row_id = 'é🚀' + 'x' * 10000
    inbox = [{'seq': 1, 'sender': 'x', 'text': 'STOP ' + 'é' * 10000}]
    board = FakeBoard(assigned=[make_row(row_id)])
    res = loop.run_once(board, 'agent-a', inbox=inbox)
    assert res['claimed'] == row_id
    assert board.claim_calls == [row_id]
    assert row_id in board.note_calls[0][1]
    assert board.note_calls[0][1].endswith('answers 1, handed 0')


def test_empty_and_zero_and_missing_row_ids():
    """Bug found: a row with id '' was claimed, posting a claim for no id.
    Pin the boundaries instead: ''/missing id claim nothing, id 0 does."""
    board = FakeBoard(assigned=[make_row('')])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] is None
    assert board.claim_calls == []
    assert board.note_calls == []

    row = make_row('a')
    del row['id']
    board = FakeBoard(assigned=[row])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] is None
    assert board.claim_calls == []

    board = FakeBoard(assigned=[make_row(0)])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] == 0
    assert board.claim_calls == [0]
    assert 'took 0,' in board.note_calls[0][1]


def test_plan_answer_hand_wrong_types_do_not_crash_after_claim(monkeypatch):
    """Bug found: len(plan['answer']) on an int crashed with TypeError
    after the claim had already succeeded, losing the note and result."""
    def fake_plan(inbox, rows, me):
        return {'answer': 5, 'take': {'id': 'a'}, 'hand': object(),
                'idle': False}

    monkeypatch.setattr(loop.wake, 'plan', fake_plan)
    board = FakeBoard(assigned=[make_row()])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res['claimed'] == 'a'
    assert board.note_calls[0][1] == \
        'WAKE agent-a: took a, answers 0, handed 0'


def test_plan_failure_and_non_dict_plan_do_not_crash(monkeypatch):
    """Bug found: wake.plan raising crashed the wake, and a non-dict plan
    made the plan value itself the take id that got claimed."""
    def boom(inbox, rows, me):
        raise RuntimeError('plan boom')

    monkeypatch.setattr(loop.wake, 'plan', boom)
    board = FakeBoard(assigned=[make_row()])
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res == {'error': 'plan boom'}
    assert board.claim_calls == []

    monkeypatch.setattr(loop.wake, 'plan',
                        lambda inbox, rows, me: 'junk')
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res == {'plan': 'junk', 'claimed': None}
    assert board.claim_calls == []
    assert board.note_calls == []

    monkeypatch.setattr(loop.wake, 'plan',
                        lambda inbox, rows, me: None)
    res = loop.run_once(board, 'agent-a', inbox=())
    assert res == {'plan': None, 'claimed': None}
    assert board.claim_calls == []
