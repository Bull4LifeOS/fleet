"""Audit tests for superleader.board: edge cases and bad input.

STUDY (written before the first edit, per FIRST-GO):
- ASKS: audit the one named module ``superleader/board.py`` (confirmed
  path; 415 lines) end to end; prove each defect with a test that fails
  on the unmodified module, then fix the module minimally. Files: this
  new audit file + bug fixes in ``superleader/board.py`` only.
- BEST: keep the house refusal style the module already ships - a bad
  shape raises ``BoardError(400, ...)`` before any transport call
  (``superleader/board.py:392,397-398``) and retryable statuses are the
  ones ``_is_retryable`` already names (``:181-184``) - instead of
  inventing new error shapes.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed. Prior hardening lives in
  ``tests/test_board.py``, ``tests/test_board_edge.py``,
  ``tests/test_board_create.py`` and ``tests/test_retry.py``.
- PLAN: probe bad-input classes -> write these tests -> watch the
  defect tests go red on the unmodified module (``--runxfail``) ->
  minimal fixes in the module -> this file and the whole suite green.
- DONE-10/10: baseline recorded; red tests named below; each fix names
  its test; full suite green after; probed classes listed (including
  honest negatives).

ROUND 2 (lead FIX: changed files outside the brief's FILES -
``superleader/board.py``, burst_lander round 1): the brief has no
``FILES:`` heading the house parser can read
(``superleader/files_disjoint.py:405`` ``files_of``), so the lander
allowed only this test file. Per that FIX this branch changes this
file only; the module fixes are a READY-PATCH for the lead to apply
to ``superleader/board.py``, each tied to its named xfail(strict) test:

- None id (``test_none_id_does_not_target_literal_none_segment``):
  in ``_id_text`` return ``''`` for ``None`` (``board.py:32-39``), so
  ``row``/``claim``/``note`` target an empty segment instead of the
  literal ``None`` segment - the SQLite/GitHub backends raise for a
  missing id instead of addressing a fake ``None`` row.
- dot-segment ids (``test_dot_segment_ids_are_percent_encoded``): add
  a ``_quoted_id`` helper that quotes with ``safe=''`` and replaces
  ``.`` in a bare ``'.'``/``'..'`` id with ``%2E``, and use it in
  ``row``/``claim``/``note`` (``board.py:362,372,413``) - ``quote``
  never encodes ``.``, so a dot-segment id can be normalised away
  from ``/api/v2/tasks/<id>`` by a server or proxy.
- blank titles (``test_create_blank_text_title_raises_before_request``):
  in ``create``, reject a title that is ``None`` or a text-like value
  (str/bytes/bytearray/memoryview) blank after ``strip()``
  (``board.py:396-398`` today rejects only ``None``/``''``) - the
  hosted ``''`` refusal is the module's own rule, applied evenly.
- hostile mapping (``test_create_hostile_mapping_raises_board_error_not_runtime``):
  wrap ``row.update(first)`` in ``create`` (``board.py:385-386``) so a
  mapping whose accessors raise becomes ``BoardError(400, ...)``
  before any transport call, not a leaked ``RuntimeError``.
- Retry-After on retryable 5xx
  (``test_retry_after_honoured_on_retryable_5xx_statuses``): parse
  Retry-After also on 502/503/504, i.e. ``status in (429, 502, 503,
  504)`` at ``board.py:321`` (the ``_is_retryable`` set), not only 429.
- invalid Retry-After fall-through
  (``test_invalid_retry_after_candidate_falls_through_to_valid_one``):
  collect every candidate in ``_parse_retry_after`` (header entries,
  then body keys ``retry_after``/``retry-after``/``Retry-After``/
  ``retryAfter``) and return the first one ``_coerce_retry_after``
  accepts, instead of letting a garbage first candidate win.
- negative/bool Retry-After
  (``test_negative_and_bool_retry_after_are_not_stored``): in
  ``_coerce_retry_after`` (``board.py:56-64``) reject ``bool`` values
  and negative finite values, so ``-5``/JSON ``true`` are not stored.
- non-list ``tasks`` (``test_rows_non_list_tasks_returns_empty_list``):
  in ``rows`` return ``tasks`` only when it is a list, else ``[]``
  (``board.py:357-358`` today returns a str/dict/int verbatim).
- control characters
  (``test_error_message_has_no_control_characters``): flatten every
  character with ``ord < 32`` or ``== 127`` to a space in
  ``_short_message`` (``board.py:165-168`` today replaces only
  ``'\\n'``), including the status-fallback text.
- token split by truncation
  (``test_long_token_split_by_truncation_does_not_leak``): replace the
  token with ``[redacted]`` inside ``_short_message`` *before* the
  160-char truncation (new ``secret=`` parameter; call sites pass the
  board token and keep the existing ``_redact`` afterwards), so a
  token straddling the cut cannot leak its leading fragment.

Each defect test is ``xfail(strict=True)``: after the READY-PATCH
lands it XPASSes and fails the suite until the marker is removed, so
the defects stay visible rather than silently skipped. RESULTS
round 2 (this branch, module unmodified): baseline re-verified
3650 passed, 6 skipped, 100 xfailed; this file 4 passed, 10 xfailed
(``--runxfail``: 10 failed, 4 passed - the red proof); full suite
3654 passed, 6 skipped, 110 xfailed. Applying the READY-PATCH
temporarily made all 10 defect tests pass (this file 14 passed under
``--runxfail``), then the module was restored untouched.

Classes probed (each test below names its class; "Bug" tests were red
on the unmodified module, the rest pin behaviour that already worked):

- ids: ``None`` (targets literal ``/None`` today), ``'.'``/``'..'``
  dot-segments left unencoded by ``quote(safe='')``, and honest
  negatives ``'...'``/``'a..b'``/``'..\\\\win'`` (pinned unchanged).
- create titles: whitespace-only str, empty/blank bytes-like,
  mapping/kwargs/positional shapes; only ``None``/``''`` were rejected
  before. Padded real titles are sent unchanged (pin).
- hostile mapping input: a ``Mapping`` whose ``__getitem__`` raises
  leaked ``RuntimeError`` out of ``create`` (``board.py:386``).
- Retry-After: honoured only on 429 (``board.py:321-324``) though
  502/503/504 are retryable (``:181-184``); a garbage first candidate
  suppressed valid body/duplicate-header/alternate-key values;
  negative and JSON-``true`` values were stored verbatim. A 401
  carries no ``retry_after`` (pin - scope stays minimal).
- ``rows()`` payloads: a string/dict/int ``tasks`` value was returned
  verbatim, so callers would iterate characters or keys.
- error messages: CR/NUL/BEL/ESC/TAB from a hostile body survived
  into ``BoardError`` text (only ``'\\n'`` was flattened); the token
  was redacted only after the 160-char truncation, so a long or
  boundary-straddling token leaked its first ~157 characters.
- honest negatives probed with no defect found (pinned below or in
  prior suites): ``'...'``/``'a..b'`` ids; padded titles sent
  unchanged; extra ``create`` positionals ignored, as in the
  SQLite/GitHub backends; ``Retry-After`` ignored on non-retryable
  401; numeric/bool/list titles still sent (other backends accept any
  non-``None`` title); ``0``/``False`` ids via ``str()``; a 500 is not
  a retryable read status by design.
"""

import json
from collections.abc import Mapping
from types import SimpleNamespace

import pytest

from superleader import board

TOKEN = 'audit-token-do-not-leak'


def make_board(transport, base='http://example.com', agent='agent-a', token=TOKEN):
    return board.Board(base, agent, token, transport=transport)


class Recorder:
    """Fake transport recording calls and answering 200 {}."""

    def __init__(self, result=(200, b'{}')):
        self.calls = []
        self.result = result

    def __call__(self, method, url, headers, body_bytes):
        self.calls.append((method, url, headers, body_bytes))
        return self.result

    @property
    def urls(self):
        return [c[1] for c in self.calls]


# -- ids --------------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: _id_text(None) targets literal None segment')
def test_none_id_does_not_target_literal_none_segment():
    """Bug: _id_text(None) is 'None', so row/claim/note(None) hit /tasks/None."""
    rec = Recorder()
    b = make_board(rec)
    b.row(None)
    assert rec.urls[-1] == 'http://example.com/api/v2/tasks/'
    b.claim(None)
    assert rec.urls[-1] == 'http://example.com/api/v2/tasks//claim'
    b.note(None, 'x')
    assert rec.urls[-1] == 'http://example.com/api/v2/tasks//update'
    assert '/None' not in rec.urls[-1]


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: dot-segment ids are not percent-encoded')
def test_dot_segment_ids_are_percent_encoded():
    """Bug: quote(safe='') never encodes '.', so '.'/'..' stayed dot-segments
    that a server/proxy may normalize away from /api/v2/tasks/<id>."""
    rec = Recorder()
    b = make_board(rec)
    b.row('.')
    assert rec.urls[-1].endswith('/api/v2/tasks/%2E')
    b.row('..')
    assert rec.urls[-1].endswith('/api/v2/tasks/%2E%2E')
    b.claim('..')
    assert rec.urls[-1].endswith('/api/v2/tasks/%2E%2E/claim')
    b.note('.', 'x')
    assert rec.urls[-1].endswith('/api/v2/tasks/%2E/update')


def test_dot_like_but_not_dot_segment_ids_unchanged():
    """Pin: '...', 'a..b' and '..\\win' are not dot-segments; encoding is unchanged."""
    rec = Recorder()
    b = make_board(rec)
    b.row('...')
    assert rec.urls[-1].endswith('/api/v2/tasks/...')
    b.row('a..b')
    assert rec.urls[-1].endswith('/api/v2/tasks/a..b')
    b.row('..\\win')
    assert rec.urls[-1].endswith('/api/v2/tasks/..%5Cwin')


# -- create() ---------------------------------------------------------------


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: blank text titles are sent to the server')
def test_create_blank_text_title_raises_before_request():
    """Bug: only ''/None titles were rejected; '   ' and b'' were sent to the server."""
    rec = Recorder()
    b = make_board(rec)
    bad_calls = [
        lambda: b.create('   '),
        lambda: b.create(title=''),
        lambda: b.create(title=b''),
        lambda: b.create(title=bytearray(b'  ')),
        lambda: b.create(title=memoryview(b' ')),
        lambda: b.create({'title': ' \t\n'}),
        lambda: b.create({'title': b'\t'}),
    ]
    for call in bad_calls:
        with pytest.raises(board.BoardError) as excinfo:
            call()
        assert excinfo.value.status == 400
    assert rec.calls == []


def test_create_padded_title_is_sent_unchanged():
    """Pin: validation rejects blank titles but never strips a real one."""
    rec = Recorder()
    b = make_board(rec)
    b.create(' padded ')
    assert json.loads(rec.calls[-1][3])['title'] == ' padded '


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: hostile mapping leaks RuntimeError from create()')
def test_create_hostile_mapping_raises_board_error_not_runtime():
    """Bug: a Mapping whose __getitem__ raises leaked RuntimeError out of create()."""

    class BadMap(Mapping):
        def __getitem__(self, key):
            raise RuntimeError('boom-getitem')

        def __iter__(self):
            return iter(['title'])

        def __len__(self):
            return 1

    rec = Recorder()
    b = make_board(rec)
    with pytest.raises(board.BoardError) as excinfo:
        b.create(BadMap())
    assert excinfo.value.status == 400
    assert rec.calls == []


def test_create_extra_positional_args_ignored():
    """Pin: positionals past cost are ignored, as in the SQLite/GitHub backends."""
    rec = Recorder()
    b = make_board(rec)
    b.create('t', 'a1', 9, 2, 'EXTRA', 'MORE')
    assert json.loads(rec.calls[-1][3]) == {
        'title': 't', 'assignee': 'a1', 'score': 9, 'cost': 2}


# -- Retry-After ------------------------------------------------------------


def _retry_after(transport_result):
    b = make_board(lambda *a: transport_result)
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    return excinfo.value.retry_after


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: Retry-After ignored on retryable 502/503/504')
def test_retry_after_honoured_on_retryable_5xx_statuses(monkeypatch):
    """Bug: only 429 parsed Retry-After, so a 503's server delay was ignored
    and reads fell back to the 0.5s backoff instead of the stated delay."""
    for status in (502, 503, 504):
        assert _retry_after((status, b'{"error":"down"}', {'Retry-After': '7'})) == 7.0

    sleeps = []
    monkeypatch.setattr(board, 'time', SimpleNamespace(sleep=lambda d: sleeps.append(d)))
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(url)
        if len(calls) == 1:
            return 503, b'{"error":"down"}', {'Retry-After': '7'}
        return 200, b'{"tasks":[]}'

    assert make_board(transport).rows() == []
    assert sleeps == [7.0]


def test_retry_after_not_parsed_for_non_retryable_401():
    """Pin: a non-retryable status carries no retry_after (scope stays minimal)."""
    assert _retry_after((401, b'{"error":"nope"}', {'Retry-After': '7'})) is None


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: garbage Retry-After candidate suppresses valid sources')
def test_invalid_retry_after_candidate_falls_through_to_valid_one():
    """Bug: the first Retry-After candidate won even when garbage, suppressing
    a valid body value, a valid duplicate header, or an alternate body key."""
    assert _retry_after((429, b'{"error":"lim","retry_after":7}', {'Retry-After': 'abc'})) == 7.0
    assert _retry_after((429, b'{}', [('Retry-After', 'abc'), ('Retry-After', '9')])) == 9.0
    assert _retry_after((429, b'{"retry_after":null,"retry-after":5}')) == 5.0
    assert _retry_after((429, b'{"retry_after":7}', {'Retry-After': '-5'})) == 7.0


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: negative/bool Retry-After values are stored')
def test_negative_and_bool_retry_after_are_not_stored():
    """Bug: Retry-After -5 was stored as -5.0 and JSON true as 1.0."""
    assert _retry_after((429, b'{"error":"lim"}', {'Retry-After': '-5'})) is None
    assert _retry_after((429, b'{"error":"lim","retry_after":true}')) is None
    assert _retry_after((429, b'{"error":"lim","retry_after":-3}')) is None


# -- rows() / error messages ------------------------------------------------


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: rows() returns non-list tasks verbatim')
def test_rows_non_list_tasks_returns_empty_list():
    """Bug: a string/dict/int ``tasks`` value was returned verbatim, so callers
    iterating rows() would iterate characters or keys instead of tasks."""
    for body in (b'{"tasks":"oops"}', b'{"tasks":{"id":"1"}}', b'{"tasks":42}'):
        b = make_board(lambda *a, body=body: (200, body))
        assert b.rows() == []


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: control characters survive into BoardError messages')
def test_error_message_has_no_control_characters():
    """Bug: only '\\n' was flattened; CR, NUL, BEL, ESC and TAB from a hostile
    or messy error body survived into the BoardError message (log/terminal)."""
    b = make_board(lambda *a: (500, b'a\x00b\x07c\x1bd\re\tf'))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert str(excinfo.value) == 'a b c d e f'

    b = make_board(lambda *a: (500, b'{"error":"x\\r\\ny"}'))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert str(excinfo.value) == 'x  y'
    assert all(ord(ch) >= 32 and ord(ch) != 127 for ch in str(excinfo.value))


@pytest.mark.xfail(strict=True, reason='READY-PATCH pending: token redacted after truncation leaks its fragment')
def test_long_token_split_by_truncation_does_not_leak():
    """Bug: redaction ran after the 160-char truncation, so a token longer
    than the window (or straddling it) leaked its first ~157 chars."""
    token = 'SECRETTOKEN-' + 'x' * 200
    body = json.dumps({'error': token + ' tail'}).encode()
    b = make_board(lambda *a: (500, body), token=token)
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    message = str(excinfo.value)
    assert token not in message
    assert token[:40] not in message
    assert '[redacted]' in message

    short = 'boundary-token-12345'
    body = b'x' * 150 + short.encode() + b' more text here'
    b = make_board(lambda *a: (500, body), token=short)
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    message = str(excinfo.value)
    assert short[:10] not in message
    # the replacement itself may be cut by the 160-char truncation
    assert '[redact' in message
