"""Edge-case tests for superleader.queue public functions.

Covers empty/missing input, wrong types, unicode and very long strings,
Windows-style path ids, injected failures (the module makes no I/O,
subprocess or network calls, so those are faked to explode if ever used,
and failing mappings/iterables stand in for a failing upstream board),
and boundary numeric values. Tests that found a bug say so in their
docstring; the rest pin behaviour that already worked so a refactor
cannot silently change it.
"""

import builtins
import math
import socket
import subprocess
from decimal import Decimal

import pytest

from superleader import queue


def test_empty_and_missing_containers_return_an_empty_queue():
    """Found a bug: rank(None)/biggest(None) raised TypeError and
    rank(42) raised TypeError instead of meaning 'no rows yet'."""
    assert queue.rank(None) == []
    assert queue.biggest(None) is None
    assert queue.rank([]) == []
    assert queue.biggest([]) is None
    assert queue.rank(()) == []
    assert queue.rank(iter([])) == []
    assert queue.biggest(()) is None


def test_wrong_type_containers_are_not_iterated_into_rows():
    """Found a bug: rank('abc') and rank(42) crashed, and rank({...})
    iterated a single row's keys. Strings/bytes/numbers are not boards;
    a single mapping is treated as one row so a caller passing one row
    instead of a list still gets it ranked."""
    assert queue.rank('abc') == []
    assert queue.rank(b'abc') == []
    assert queue.rank(42) == []
    assert queue.rank(3.5) == []
    assert queue.biggest('abc') is None
    row = {'id': 'a', 'score': 2, 'cost': 1}
    assert queue.rank(row) == [row]
    assert queue.biggest(row) is row
    blocked = {'id': 'a', 'score': 2, 'cost': 1, 'blocked': True}
    assert queue.rank(blocked) == []
    assert queue.biggest(blocked) is None


def test_non_mapping_rows_are_skipped_and_value_of_them_is_zero():
    """Found a bug: value(None) and any non-dict row in rank() raised
    AttributeError ('... object has no attribute get'), sinking the
    whole ranking over one junk row."""
    for item in (None, 'junk', 42, 3.5, [], ['x'], b'x', object()):
        assert queue.value(item) == 0.0
    good = {'id': 'ok', 'score': 1, 'cost': 1}
    assert queue.rank([None, 'junk', 42, [], good, None]) == [good]
    assert queue.biggest([None, 'junk', 42]) is None


def test_unparseable_numeric_fields_count_as_missing():
    """Found a bug: float('abc'), float([1]) and similar raised
    ValueError/TypeError. A bad score is unscored (0) and a bad cost
    is no cost (score alone), matching how missing/None already behaved
    in tests/test_queue_hardening.py."""
    assert queue.value({'score': 'abc', 'cost': 1}) == 0.0
    assert queue.value({'score': '   ', 'cost': 1}) == 0.0
    assert queue.value({'score': '1,000', 'cost': 1}) == 0.0
    assert queue.value({'score': [9], 'cost': 1}) == 0.0
    assert queue.value({'score': {'gain': 9}, 'cost': 1}) == 0.0
    assert queue.value({'score': object(), 'cost': 1}) == 0.0
    assert queue.value({'score': 6, 'cost': 'cheap'}) == 6.0
    assert queue.value({'score': 6, 'cost': [2]}) == 6.0
    # A bad age_h ties as a missing age (0), then the id decides.
    items = [
        {'id': 'b', 'score': 2, 'cost': 1, 'age_h': 'soon'},
        {'id': 'a', 'score': 2, 'cost': 1},
        {'id': 'c', 'score': 2, 'cost': 1, 'age_h': 2},
    ]
    assert [i['id'] for i in queue.rank(items)] == ['c', 'a', 'b']


def test_non_finite_and_overflow_numbers_count_as_missing():
    """Found a bug: NaN scores gave input-order-dependent rankings,
    inf/inf gave NaN, float(10**400) raised OverflowError, and a
    quotient overflowing float range returned inf. Non-finite or
    unrepresentable numbers now count as missing, so every sort key
    stays finite and the order is total."""
    nan = float('nan')
    inf = float('inf')
    assert queue.value({'score': nan, 'cost': 1}) == 0.0
    assert queue.value({'score': 'nan', 'cost': 1}) == 0.0
    assert queue.value({'score': Decimal('NaN'), 'cost': 1}) == 0.0
    assert queue.value({'score': inf, 'cost': 1}) == 0.0
    assert queue.value({'score': 'inf', 'cost': 1}) == 0.0
    assert queue.value({'score': 5, 'cost': inf}) == 5.0
    assert queue.value({'score': inf, 'cost': inf}) == 0.0
    assert queue.value({'score': 10 ** 400, 'cost': 1}) == 0.0
    assert queue.value({'score': 5, 'cost': 10 ** 400}) == 5.0
    assert queue.value({'score': -10 ** 400, 'cost': 1}) == 0.0
    # Quotient overflows float range even though both fields are finite.
    assert queue.value({'score': 1e308, 'cost': 1e-308}) == 0.0
    assert math.isfinite(queue.value({'score': 1e308, 'cost': 1e-308}))
    # Ranking is the same whichever order the NaN row arrives in.
    nan_row = {'id': 'b', 'score': nan, 'cost': 1}
    real_row = {'id': 'a', 'score': 1, 'cost': 1}
    for items in ([nan_row, real_row], [real_row, nan_row]):
        assert [i['id'] for i in queue.rank(items)] == ['a', 'b']
    # Non-finite/huge ages tie as missing (0), then the id decides.
    aged = [
        {'id': 'b', 'score': 2, 'cost': 1, 'age_h': inf},
        {'id': 'a', 'score': 2, 'cost': 1, 'age_h': 10 ** 400},
    ]
    assert [i['id'] for i in queue.rank(aged)] == ['a', 'b']


def test_unicode_ids_tie_break_by_code_point():
    """Pins existing behaviour: ids are compared as strings, so unicode
    ids (accented, emoji, combining marks) order deterministically by
    code point and never crash the ranking."""
    items = [
        {'id': '\U0001f600row', 'score': 2, 'cost': 1, 'age_h': 1, 'title': 'emoji'},
        {'id': 'éclair', 'score': 2, 'cost': 1, 'age_h': 1, 'title': 'café ☕'},
        {'id': 'café', 'score': 2, 'cost': 1, 'age_h': 1, 'title': 'e\u0301tude'},
    ]
    assert [i['id'] for i in queue.rank(items)] == ['café', 'éclair', '\U0001f600row']
    # Python's float() accepts some unicode decimal digits; that
    # coercion is existing behaviour and is preserved.
    assert queue.value({'score': '٣', 'cost': 1}) == 3.0


def test_very_long_strings_do_not_crash():
    """Found a bug (numeric part): a 5000-digit score string overflowed
    to inf. Long ids/titles simply take part in the comparison, and a
    long string of leading zeros still parses to its small value."""
    long_a = 'a' * 100_000
    items = [
        {'id': long_a + 'b', 'score': 2, 'cost': 1, 'title': 'é' * 50_000},
        {'id': long_a, 'score': 2, 'cost': 1, 'title': 'x' * 50_000},
    ]
    assert [i['id'] for i in queue.rank(items)] == [long_a, long_a + 'b']
    assert queue.value({'id': 'a\x00b', 'score': '0' * 5000 + '2', 'cost': 1}) == 2.0
    assert queue.value({'score': '9' * 5000, 'cost': 1}) == 0.0
    assert queue.value({'score': '1e999', 'cost': 1}) == 0.0


def test_windows_style_paths_in_ids_are_opaque_tie_breakers():
    """Pins existing behaviour: queue.py never touches the filesystem,
    so backslash/UNC/forward-slash path ids are opaque strings ordered
    by code point ('/' < '\\\\'), never normalised or opened."""
    items = [
        {'id': r'\\server\share\row.md', 'score': 2, 'cost': 1},
        {'id': r'C:\boards\z row.md', 'score': 2, 'cost': 1},
        {'id': 'C:/boards/a row.md', 'score': 2, 'cost': 1},
        {'id': r'C:\boards\café.md', 'score': 2, 'cost': 1},
    ]
    ranked = queue.rank(items)
    assert [i['id'] for i in ranked] == [
        'C:/boards/a row.md',
        r'C:\boards\café.md',
        r'C:\boards\z row.md',
        r'\\server\share\row.md',
    ]
    # The rows come back untouched (same objects, same ids).
    assert ranked[0] is items[2]


def test_module_needs_no_io_subprocess_or_network():
    """Pins existing behaviour: queue.py is pure in-memory. If open(),
    sockets or subprocesses are made to explode, ranking still works.
    This is the injected-failure case for calls the module makes:
    there are none to fake, so faking them all must change nothing."""
    def boom(*args, **kwargs):
        raise OSError('injected failure: no I/O allowed')

    items = [{'id': 'a', 'score': 10, 'cost': 10}, {'id': 'b', 'score': 4, 'cost': 1}]
    with pytest.MonkeyPatch.context() as m:
        m.setattr(builtins, 'open', boom)
        m.setattr(socket, 'socket', boom)
        m.setattr(socket, 'create_connection', boom)
        m.setattr(subprocess, 'Popen', boom)
        m.setattr(subprocess, 'run', boom)
        assert queue.value(items[0]) == 1.0
        assert [i['id'] for i in queue.rank(items)] == ['b', 'a']
        assert queue.biggest(items)['id'] == 'b'


def test_failing_mapping_iterable_and_field_objects_are_not_fatal():
    """Found a bug: a row whose get() raised, an iterable that failed
    mid-stream, or a field object whose __float__/__bool__/__str__
    raised, crashed the whole ranking. Unreadable rows are skipped
    (their blocked flag cannot be trusted), unreadable fields count
    as missing, and rows read before a stream failure are kept."""
    class FlakyDict(dict):
        def get(self, key, default=None):
            raise OSError('board backend down')

    class FlakyFloat:
        def __float__(self):
            raise RuntimeError('cannot convert')

    class FlakyBool:
        def __bool__(self):
            raise RuntimeError('cannot decide')

    class FlakyStr:
        def __str__(self):
            raise RuntimeError('cannot stringify')

    good = {'id': 'ok', 'score': 1, 'cost': 1}
    assert queue.value(FlakyDict()) == 0.0
    assert queue.rank([FlakyDict(), good]) == [good]
    assert queue.biggest([FlakyDict()]) is None
    assert queue.value({'score': FlakyFloat(), 'cost': 1}) == 0.0
    assert queue.value({'score': FlakyBool(), 'cost': 1}) == 0.0
    assert queue.value({'score': 6, 'cost': FlakyFloat()}) == 6.0
    assert queue.rank([{'id': 'x', 'score': 9, 'cost': 1, 'blocked': FlakyBool()}]) == []

    flaky_id_row = {'id': FlakyStr(), 'score': 2, 'cost': 1}
    plain = {'id': 'a', 'score': 2, 'cost': 1}
    ranked = queue.rank([plain, flaky_id_row])
    assert ranked[0] is flaky_id_row  # unstringifiable id ties as ''
    assert ranked[1] is plain

    class BadIterable:
        def __iter__(self):
            raise OSError('stream down')

    assert queue.rank(BadIterable()) == []

    def half_broken_stream():
        yield good
        raise RuntimeError('stream died midway')

    assert queue.rank(half_broken_stream()) == [good]
    assert queue.biggest(half_broken_stream()) == good


def test_boundary_numeric_values_keep_their_existing_meaning():
    """Pins existing behaviour for finite boundaries (see also
    tests/test_queue_hardening.py): zero/negative costs count the
    score alone, negative scores stay negative, and ordinary string
    numbers are coerced, whitespace included."""
    assert queue.value({'score': 0, 'cost': 0}) == 0.0
    assert queue.value({'score': 5, 'cost': -0.0}) == 5.0
    assert queue.value({'score': -4, 'cost': 2}) == -2.0
    assert queue.value({'score': -4, 'cost': 0}) == -4.0
    assert queue.value({'score': 5, 'cost': 1e-300}) == pytest.approx(5e300)
    assert queue.value({'score': ' 6 ', 'cost': ' 2 '}) == 3.0
    assert queue.value({'score': True, 'cost': True}) == 1.0
    assert queue.value({'score': b'3', 'cost': 1}) == 3.0
    assert queue.value({'score': Decimal('2.5'), 'cost': Decimal('0.5')}) == 5.0
    # Negative age sorts after zero age on a tie; a huge finite age first.
    items = [
        {'id': 'neg', 'score': 2, 'cost': 1, 'age_h': -5},
        {'id': 'zero', 'score': 2, 'cost': 1, 'age_h': 0},
        {'id': 'old', 'score': 2, 'cost': 1, 'age_h': 1e308},
    ]
    assert [i['id'] for i in queue.rank(items)] == ['old', 'zero', 'neg']


def test_missing_and_unusual_ids_tie_break_deterministically():
    """Pins existing behaviour: the id tie-break is str(id), so missing
    ids compare as 'None', numeric ids compare digit by digit as text
    ('10' before '2'), and container ids compare by their str()."""
    items = [
        {'score': 2, 'cost': 1},
        {'id': 2, 'score': 2, 'cost': 1},
        {'id': '', 'score': 2, 'cost': 1},
        {'id': None, 'score': 2, 'cost': 1},
        {'id': 10, 'score': 2, 'cost': 1},
        {'id': 0, 'score': 2, 'cost': 1},
    ]
    assert [str(i.get('id')) for i in queue.rank(items)] == ['', '0', '10', '2', 'None', 'None']
    rows = [
        {'id': ['x'], 'score': 2, 'cost': 1},
        {'id': 'a', 'score': 2, 'cost': 1},
    ]
    assert queue.biggest(rows) is rows[0]  # "['x']" ('[' is 0x5B) sorts before 'a'


def test_rank_accepts_generators_and_tuples_without_mutating_input():
    """Pins existing behaviour: rank() returns a new list and leaves the
    caller's list and row dicts untouched; tuples and one-shot
    generators are accepted as the container."""
    import copy

    items = [
        {'id': 'a', 'score': 10, 'cost': 10, 'age_h': 1},
        {'id': 'b', 'score': 4, 'cost': 1, 'age_h': 2},
    ]
    snapshot = copy.deepcopy(items)
    ranked = queue.rank(items)
    assert [i['id'] for i in ranked] == ['b', 'a']
    assert items == snapshot
    assert queue.rank(tuple(items)) == ranked
    assert queue.rank(iter(items)) == ranked
    assert queue.biggest(iter(items))['id'] == 'b'
    # Duplicate/equal rows are kept, in input order (stable sort).
    dup_a = {'id': 'd', 'score': 1, 'cost': 1}
    dup_b = {'id': 'd', 'score': 1, 'cost': 1}
    assert queue.rank([dup_a, dup_b]) == [dup_a, dup_b]
