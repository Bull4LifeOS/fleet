"""Edge-case tests for superleader.wake.plan on messy real input.

These pin how a wake behaves on empty/missing input, wrong types, unicode
and very long strings, Windows-style paths (as opaque strings: wake does no
path handling), garbled numeric fields, an injected failure of its only
collaborator call, and boundary values. Tests that found a bug say so.
"""

import math

import pytest

from superleader import wake


def _dm(seq, text):
    return {'seq': seq, 'sender': 'x', 'text': text}


def _row(row_id, score=5, cost=1, assignee=None, fits=(), **extra):
    # fits is stored exactly as given, so wrong-type fits values reach plan() faithfully.
    row = {'id': row_id, 'score': score, 'cost': cost,
           'assignee': assignee, 'fits': fits}
    row.update(extra)
    return row


def test_empty_and_missing_input_is_idle():
    """None/empty inbox and rows, and dicts with missing fields, idle cleanly."""
    for inbox, rows in [(None, None), ([], []), ([{}], [{}]),
                        ([_dm(None, '')], [_row('a', fits=[])])]:
        res = wake.plan(inbox, rows, 'me')
        assert res == {'answer': [], 'take': None, 'hand': [], 'idle': True}
    # A DM with no text and a row with no assignee/fits are simply skipped.
    res = wake.plan([{'seq': 1}], [{'id': 'a', 'score': 5, 'cost': 1}], 'me')
    assert res['idle'] is True and res['take'] is None


def test_non_iterable_inbox_and_rows_do_not_crash():
    """Bug found: list(123) raised TypeError, so a non-iterable inbox/rows crashed the wake."""
    for bad in (123, 1.5, True, object()):
        for inbox, rows in [(bad, []), ([], bad), (bad, bad)]:
            res = wake.plan(inbox, rows, 'me')
            assert res == {'answer': [], 'take': None, 'hand': [], 'idle': True}


def test_string_and_dict_inbox_and_rows_are_treated_as_empty():
    """A bare string/dict where a collection belongs is no input, not chars/keys to iterate."""
    res = wake.plan('HELP me', 'abc', 'me')
    assert res == {'answer': [], 'take': None, 'hand': [], 'idle': True}
    # A single DM/row dict is not auto-wrapped into a one-item collection.
    res = wake.plan({'seq': 1, 'text': 'HELP x'},
                    {'id': 'a', 'score': 5, 'cost': 1, 'assignee': 'me'}, 'me')
    assert res == {'answer': [], 'take': None, 'hand': [], 'idle': True}
    res = wake.plan(b'HELP me', b'abc', 'me')
    assert res['idle'] is True


def test_generator_inbox_and_rows_still_work():
    """Generators are materialised once, so every part of the plan sees the same items."""
    inbox = (d for d in [_dm(1, 'HELP x'), _dm(2, 'STOP y')])
    rows = (r for r in [_row('a', assignee='me'), _row('b', fits=['other'])])
    res = wake.plan(inbox, rows, 'me')
    assert [d['seq'] for d in res['answer']] == [2, 1]
    assert res['take']['id'] == 'a'
    assert [r['id'] for r in res['hand']] == ['b']


def test_inbox_and_row_elements_of_wrong_types_are_skipped():
    """Non-dict DMs/rows are ignored; the valid dicts among them still plan normally."""
    inbox = [None, 42, 'HELP me', [], b'HELP x',
             _dm(2, 'HELP real'), _dm(1, 'STOP real'), _dm(3, 'ANSWER done')]
    rows = [None, 'x', 42, [], _row('a', assignee='me')]
    res = wake.plan(inbox, rows, 'me')
    assert [d['seq'] for d in res['answer']] == [1, 2]
    assert res['take'] is rows[-1]
    assert res['hand'] == [] and res['idle'] is False


def test_fits_of_wrong_scalar_types_do_not_crash():
    """Bug found: fits=123 (or 1.5/True) raised TypeError from `me in fits`."""
    for fits in (123, 1.5, True, 0, object(), {'me': 1}):
        res = wake.plan([], [_row('a', fits=fits)], 'me')
        assert res['take'] is None, fits
        assert res['hand'] == [], fits
        assert res['idle'] is True, fits


def test_fits_string_is_not_a_collection_of_names():
    """Bug found: string fits matched by substring/characters ('a' in 'abc' claimed the row)."""
    # Substring must not claim: 'a' is not a name in the string 'abc'.
    res = wake.plan([], [_row('a', fits='abc')], 'a')
    assert res['take'] is None and res['hand'] == []
    # Even the exact string is not a fits collection: only a list/tuple/set names seats.
    res = wake.plan([], [_row('a', fits='me')], 'me')
    assert res['take'] is None and res['hand'] == []
    # 'other' as a string went to hand character by character; now it names nobody.
    res = wake.plan([], [_row('a', fits='other')], 'me')
    assert res['take'] is None and res['hand'] == []


def test_fits_tuple_set_and_frozenset_still_count():
    """Real non-list collections of names keep working exactly as before."""
    res = wake.plan([], [_row('a', fits=('me',))], 'me')
    assert res['take']['id'] == 'a'
    res = wake.plan([], [_row('a', fits={'me'})], 'me')
    assert res['take']['id'] == 'a'
    res = wake.plan([], [_row('a', fits=frozenset({'other'}))], 'me')
    assert res['take'] is None and [r['id'] for r in res['hand']] == ['a']


def test_fits_list_with_mixed_member_types():
    """Non-string members of a fits list never match a string identity, and never crash."""
    res = wake.plan([], [_row('a', fits=[42, None, ['me']])], 'me')
    assert res['take'] is None
    assert [r['id'] for r in res['hand']] == ['a']  # 42 and None are someone-else-ish
    res = wake.plan([], [_row('a', fits=[None, 'me'])], 'me')
    assert res['take']['id'] == 'a'


def test_garbled_numeric_row_fields_do_not_crash_or_mutate():
    """Bug found: score='bad' reached queue.float() and crashed the whole wake."""
    for bad in ('bad', [1], {'x': 1}, 10 ** 400):
        row = _row('a', score=bad, assignee='me')
        res = wake.plan([], [row], 'me')
        assert res['take'] is row, bad          # garbled score counts as 0, row still taken
        assert row['score'] == bad              # caller's row is never rewritten
    row = _row('a', score='bad', cost='bad', age_h='bad', assignee='me')
    assert wake.plan([], [row], 'me')['take'] is row
    # A good row outranks a garbled one; a garbled age_h cannot crash hand ranking.
    good = _row('good', score=5, assignee='me')
    garbled = _row('bad', score='bad', assignee='me')
    assert wake.plan([], [garbled, good], 'me')['take'] is good
    hand_rows = [_row('a', score=10, age_h='bad', fits=['other']),
                 _row('b', score=5, fits=['other'])]
    res = wake.plan([], hand_rows, 'me')
    assert [r['id'] for r in res['hand']] == ['a', 'b']


def test_invalid_me_cannot_claim_rows():
    """Bug found: me='' matched assignee='' rows, claiming work for a missing identity."""
    res = wake.plan([], [_row('a', assignee='', fits=['other'])], '')
    assert res['take'] is None
    assert [r['id'] for r in res['hand']] == ['a'] and res['idle'] is True
    res = wake.plan([], [_row('a', assignee=None, fits=[''])], '')
    assert res['take'] is None and res['hand'] == []
    # Existing None behaviour is kept: no identity, nothing claimed, hand still listed.
    res = wake.plan([], [_row('a', fits=['me'])], None)
    assert res['take'] is None and [r['id'] for r in res['hand']] == ['a']
    # A non-string identity is no identity (seat names are strings).
    res = wake.plan([], [_row('a', assignee=123, fits=[123])], 123)
    assert res['take'] is None and res['hand'] == []
    res = wake.plan([], [_row('a', assignee=None, fits=['me'])], ['me'])
    assert res['take'] is None and [r['id'] for r in res['hand']] == ['a']


def test_unicode_bom_and_whitespace_before_kind():
    """Bug found: a BOM glued to the kind ('\\ufeffHELP') made the DM invisible to the wake."""
    inbox = [_dm(1, '\ufeffHELP me'),
             _dm(2, '\u00a0HELP me'),          # non-breaking space is whitespace to split()
             _dm(3, '  \t\nHELP me'),
             _dm(4, 'HELP café 👍')]
    res = wake.plan(inbox, [], 'me')
    assert [d['seq'] for d in res['answer']] == [1, 2, 3, 4]
    assert res['answer'][-1]['text'] == 'HELP café 👍'


def test_kind_is_the_exact_first_word():
    """Kinds are the exact uppercase first word; lookalikes are not answered."""
    inbox = [_dm(1, 'help me'), _dm(2, 'HELP: me'), _dm(3, 'HELPFUL me'),
             _dm(4, 'STOP🛑 now'), _dm(5, ''), _dm(6, '   '), _dm(7, 'ANSWER done')]
    res = wake.plan(inbox, [], 'me')
    assert res['answer'] == [] and res['idle'] is True
    res = wake.plan([_dm(1, 'STOP')], [], 'me')
    assert [d['seq'] for d in res['answer']] == [1]


def test_unicode_identity_matches_by_exact_code_points():
    """Seat names compare exactly: composed and decomposed spellings differ."""
    res = wake.plan([], [_row('a', fits=['caf\u00e9'])], 'caf\u00e9')
    assert res['take']['id'] == 'a'
    res = wake.plan([], [_row('a', fits=['cafe\u0301'])], 'caf\u00e9')
    assert res['take'] is None and [r['id'] for r in res['hand']] == ['a']


def test_windows_style_paths_are_opaque_strings():
    """Backslash paths are plain seat/id/text strings: exact match only, no normalisation."""
    me = r'C:\seats\lead'
    res = wake.plan([], [_row(r'C:\rows\a', assignee=me, fits=['other'])], me)
    assert res['take']['id'] == r'C:\rows\a'
    res = wake.plan([], [_row('a', fits=[r'C:/seats/lead'])], me)
    assert res['take'] is None and [r['id'] for r in res['hand']] == ['a']
    dm = _dm(1, r'HELP C:\seats\board.json is missing')
    res = wake.plan([dm], [], me)
    assert res['answer'] == [dm]


def test_very_long_strings_and_large_collections():
    """Long texts, long seat names, huge seqs and long fits lists plan without issue."""
    long_text = 'HELP ' + 'x' * 20000
    res = wake.plan([_dm(10 ** 30 + 1, long_text), _dm(10 ** 30, 'HELP small')], [], 'me')
    assert [d['seq'] for d in res['answer']] == [10 ** 30, 10 ** 30 + 1]
    assert res['answer'][1]['text'] == long_text
    long_me = 'm' * 5000
    res = wake.plan([], [_row('a', fits=['other'] * 5000 + [long_me])], long_me)
    assert res['take']['id'] == 'a'


def test_infinite_seq_does_not_crash_the_sort():
    """Bug found: int(float('inf')) raises OverflowError, which _seq did not catch."""
    inbox = [_dm(float('inf'), 'HELP inf'), _dm(1, 'HELP one'), _dm(0, 'HELP zero')]
    res = wake.plan(inbox, [], 'me')
    # Infinity counts as seq 0, ties keep input order, then seq 1.
    assert [d['seq'] for d in res['answer']] == [float('inf'), 0, 1]


def test_seq_boundaries_and_coercions():
    """Boundary seqs coerce as documented: None/bad -> 0, numeric strings numerically."""
    inbox = [_dm('10', 'HELP ten'), _dm('2', 'HELP two'), _dm(-5, 'HELP neg')]
    res = wake.plan(inbox, [], 'me')
    assert [d['seq'] for d in res['answer']] == [-5, '2', '10']
    inbox = [_dm(float('nan'), 'HELP nan'), _dm(1, 'HELP one')]
    res = wake.plan(inbox, [], 'me')
    assert len(res['answer']) == 2 and math.isnan(res['answer'][0]['seq'])
    # bool -> int, float truncates, uncoercible values count as 0 without crashing.
    inbox = [_dm(2, 'HELP two'), _dm(1.9, 'HELP one-nine'),
             _dm(True, 'HELP true'), _dm([1], 'HELP list'), _dm({}, 'HELP dict'),
             _dm('bad', 'HELP bad'), _dm(None, 'HELP none')]
    res = wake.plan(inbox, [], 'me')
    texts = [d['text'] for d in res['answer']]
    assert texts[0] in ('HELP list', 'HELP dict', 'HELP bad', 'HELP none')
    assert texts[-1] == 'HELP two'
    assert texts.index('HELP one-nine') < texts.index('HELP two')
    assert texts.index('HELP true') < texts.index('HELP two')


def test_injected_queue_failure_is_not_swallowed(monkeypatch):
    """Wake has no I/O of its own; its one collaborator call is queue.biggest.

    Faking that call to raise pins that an unexpected collaborator failure
    surfaces loudly instead of silently idling the lead. (Bad *data* reaching
    queue is handled before the call; see the garbled-numeric-fields test.)
    """
    def boom(items):
        raise RuntimeError('boom')

    monkeypatch.setattr(wake.queue, 'biggest', boom)
    with pytest.raises(RuntimeError, match='boom'):
        wake.plan([], [_row('a', assignee='me')], 'me')


def test_inputs_are_not_mutated_and_original_rows_are_returned():
    """plan copies its inputs: inbox order, rows list and row dicts are untouched."""
    inbox = [_dm(2, 'HELP y'), _dm(1, 'STOP x')]
    taken = _row('a', assignee='me')
    handed = _row('b', fits=['other'])
    rows = [handed, taken]
    res = wake.plan(inbox, rows, 'me')
    assert [d['seq'] for d in inbox] == [2, 1]
    assert rows == [handed, taken]
    assert res['take'] is taken
    assert res['hand'] == [handed] and res['hand'][0] is handed


def test_falsy_assignee_and_other_boundaries():
    """Empty/0/None assignee is unassigned; a blocked-only assignment takes nothing."""
    for assignee in ('', 0, None):
        res = wake.plan([], [_row('a', assignee=assignee, fits=['me'])], 'me')
        assert res['take']['id'] == 'a', assignee
    res = wake.plan([], [_row('a', assignee='me', blocked=True)], 'me')
    assert res['take'] is None and res['idle'] is True
    # Cost 0 is a boundary queue handles as score-alone; wake still takes the row.
    res = wake.plan([], [_row('a', score=7, cost=0, assignee=None, fits=['me'])], 'me')
    assert res['take']['id'] == 'a' and res['idle'] is False
