"""Edge-case tests for superleader.board public functions.

These pin how the board client treats empty/missing input, wrong types,
unicode and very long strings, Windows-style path separators, injected
transport/network failures, and boundary status values. Tests that found
a bug say so in their docstring; the fix is in superleader/board.py.

Fakes are patched onto attributes of the board module itself (``board.time``,
``board.json``, ``board.urllib``), never onto the shared stdlib modules, so a
patched sleep/urlopen/json can never leak into a later test and stall the
suite (the lander timeout this guards against).
"""

import json
import urllib.error
import urllib.request
from types import SimpleNamespace

import pytest

from superleader import board


TOKEN = 'test-token-do-not-leak'


def make_board(transport, base='http://example.com', agent='agent-a', token=TOKEN):
    return board.Board(base, agent, token, transport=transport)


def _patch_sleep(monkeypatch, sleeps):
    """Replace board's ``time`` module attribute with a recording fake.

    Patching the attribute on the board module (not ``time.sleep`` itself)
    keeps the stdlib ``time`` module untouched, so nothing can leak a
    no-op/real sleep into later tests and stall the suite.
    """
    monkeypatch.setattr(board, 'time', SimpleNamespace(sleep=lambda d: sleeps.append(d)))


def _patch_urlopen(monkeypatch, fake_urlopen):
    """Replace board's ``urllib`` attribute with a fake carrying ``fake_urlopen``.

    Same reason as ``_patch_sleep``: the stdlib ``urllib.request`` module is
    never mutated, so the fake cannot outlive this test.
    """
    fake_urllib = SimpleNamespace(
        request=SimpleNamespace(Request=urllib.request.Request, urlopen=fake_urlopen),
        error=urllib.error,
        parse=urllib.parse,
    )
    monkeypatch.setattr(board, 'urllib', fake_urllib)


def test_empty_and_missing_inputs_do_not_crash():
    """Pin: None/empty board, ids and responses come back as {} / []."""
    b = make_board(lambda *a: (200, b''))
    assert b.rows() == []
    assert b.row(None) == {}
    assert b.claim(None) == {}
    assert b.note(None, 'text') == {}

    b2 = board.Board(None, None, None, transport=lambda *a: (200, b'null'))
    assert b2.rows() == []
    # JSON null echo: row() returns the JSON itself, which is None (pinned).
    assert b2.row('') is None

    b3 = make_board(lambda *a: (200, b'not json at all'))
    assert b3.rows() == []
    assert b3.row('1') == {}


def test_base_url_wrong_types_do_not_crash():
    """Bug found: int/float/bytes base_url raised AttributeError/TypeError."""
    cases = [
        (123, '123'),
        (12.5, '12.5'),
        (b'http://example.com/', 'http://example.com'),
        (bytearray(b'http://example.com'), 'http://example.com'),
    ]
    for base, expected_base in cases:
        calls = []

        def transport(method, url, headers, body_bytes):
            calls.append(url)
            return 200, b'{}'

        b = make_board(transport, base=base)
        assert b.base_url == expected_base
        assert b.rows() == []
        assert calls[0] == expected_base + '/api/v2/tasks'


def test_base_url_trailing_separators_whitespace_and_windows():
    """Bug found: trailing backslash/whitespace was left in the request URL."""
    bases = [
        'http://example.com',
        'http://example.com/',
        'http://example.com///',
        'http://example.com\\',
        'http://example.com\\/\\',
        '  http://example.com/  ',
        'http://example.com\n',
    ]
    for base in bases:
        calls = []

        def transport(method, url, headers, body_bytes):
            calls.append(url)
            return 200, b'{}'

        b = make_board(transport, base=base)
        assert b.rows() == []
        assert calls[0] == 'http://example.com/api/v2/tasks', base


def test_agent_and_token_wrong_types_in_headers():
    """Bug found: non-string agent stayed raw; bytes token became "b'...'"."""
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(headers)
        return 200, b'{}'

    b = make_board(transport, agent=123, token=b'tok-bytes')
    b.rows()
    assert calls[0]['X-CC-Agent'] == '123'
    assert calls[0]['Authorization'] == 'Bearer tok-bytes'

    calls.clear()
    b2 = make_board(transport, agent=b'agent-bytes', token=None)
    b2.rows()
    assert calls[0]['X-CC-Agent'] == 'agent-bytes'
    assert calls[0]['Authorization'] == 'Bearer '

    calls.clear()
    b3 = make_board(transport, agent=None, token=None)
    b3.rows()
    assert calls[0]['X-CC-Agent'] == ''


def test_token_redaction_with_non_string_token():
    """Bug found: int/bytes token made error paths raise TypeError on replace."""
    for token in (12345, b'secret-bytes-token'):
        secret = '12345' if isinstance(token, int) else 'secret-bytes-token'
        body = ('{"error":"bad %s"}' % secret).encode()

        def transport(method, url, headers, body_bytes):
            return 401, body

        b = make_board(transport, token=token)
        with pytest.raises(board.BoardError) as excinfo:
            b.claim('1')
        assert excinfo.value.status == 401
        assert '[redacted]' in str(excinfo.value)
        assert secret not in str(excinfo.value)


def test_status_wrong_types_are_coerced():
    """Bug found: str/bytes/float status raised TypeError on comparison."""
    b = make_board(lambda *a: ('404', b'{"error":"not found"}'))
    with pytest.raises(board.BoardError) as excinfo:
        b.row('missing')
    assert excinfo.value.status == 404

    b = make_board(lambda *a: (b'404', b'{"error":"not found"}'))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('missing')
    assert excinfo.value.status == 404

    b = make_board(lambda *a: ('200', b'{"task":{"id":"9"}}'))
    assert b.row('9') == {'id': '9'}

    b = make_board(lambda *a: (404.0, b'{"error":"not found"}'))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('missing')
    assert excinfo.value.status == 404


def test_string_503_status_is_retryable_for_rows(monkeypatch):
    """Bug found: '503' status could not be compared, so reads crashed."""
    sleeps = []
    _patch_sleep(monkeypatch, sleeps)
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(url)
        if len(calls) == 1:
            return '503', b'{"error":"boom"}'
        return '200', b'{"tasks":[{"id":"1"}]}'

    b = make_board(transport)
    assert b.rows() == [{'id': '1'}]
    assert len(calls) == 2


def test_status_boundary_values():
    """Bug found: inf/nan/list status crashed or was silently treated as OK."""
    # 399 is still success, 400 is the first error status (pinned behaviour).
    b = make_board(lambda *a: (399, b'{"task":{"id":"1"}}'))
    assert b.row('1') == {'id': '1'}
    b = make_board(lambda *a: (400, b'{"error":"bad request"}'))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status == 400

    # Zero is < 400, so it follows the success path (pinned behaviour).
    b = make_board(lambda *a: (0, b'{}'))
    assert b.claim('1') == {}

    # Unusable statuses become a network-style BoardError, not a crash.
    for status, body in [
        (float('inf'), b''),
        (float('nan'), b'{}'),
        ([404], b'{"error":"weird"}'),
        ('not-a-status', b''),
    ]:
        b = make_board(lambda *a, status=status, body=body: (status, body))
        with pytest.raises(board.BoardError) as excinfo:
            b.claim('1')
        assert excinfo.value.status is None


def test_error_body_str_memoryview_and_dict_preserved():
    """Bug found: str/memoryview/dict error bodies lost their message."""
    b = make_board(lambda *a: (404, '{"error":"str-e"}'))
    with pytest.raises(board.BoardError) as excinfo:
        b.row('1')
    assert str(excinfo.value) == 'str-e'

    b = make_board(lambda *a: (404, memoryview(b'{"error":"mv-e"}')))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert str(excinfo.value) == 'mv-e'

    b = make_board(lambda *a: (404, {'error': 'dict-e'}))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert str(excinfo.value) == 'dict-e'

    # Invalid UTF-8 in an error body must not hide the status (pinned).
    b = make_board(lambda *a: (404, b'\xff\xfe broken'))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status == 404
    assert str(excinfo.value)


def test_success_body_already_parsed_and_invalid_json():
    """Bug found: already-parsed dict/list bodies were discarded as {}."""
    b = make_board(lambda *a: (200, {'task': {'id': '9'}}))
    assert b.row('9') == {'id': '9'}

    b = make_board(lambda *a: (200, {'tasks': [{'id': '1'}]}))
    assert b.rows() == [{'id': '1'}]

    b = make_board(lambda *a: (200, '{"tasks":[]}'))
    assert b.rows() == []

    # Non-JSON / scalar success bodies come back as {} (pinned behaviour).
    for body in (b'<html>nope</html>', 123, b'   '):
        b = make_board(lambda *a, body=body: (200, body))
        assert b.row('1') == {}


def test_rows_bare_list_and_missing_tasks():
    """Bug found: a bare JSON list response was discarded, returning []."""
    b = make_board(lambda *a: (200, b'[{"id":"1"},{"id":"2"}]'))
    assert b.rows() == [{'id': '1'}, {'id': '2'}]

    for payload in (b'{"tasks":null}', b'{"other":[]}', b'null', b'', b'{"tasks":[]}'):
        b = make_board(lambda *a, payload=payload: (200, payload))
        assert b.rows() == []


def test_transport_return_shapes():
    """Bug found: a list transport result was treated as a network error."""
    b = make_board(lambda *a: [200, b'{"task":{"id":"9"}}'])
    assert b.row('9') == {'id': '9'}

    # Single-element tuple: no body (pinned behaviour).
    b = make_board(lambda *a: (200,))
    assert b.row('9') == {}

    # Empty / missing results are network-style errors (pinned behaviour).
    for result in (None, (), [], 'nope', 123):
        b = make_board(lambda *a, result=result: result)
        with pytest.raises(board.BoardError) as excinfo:
            b.claim('1')
        assert excinfo.value.status is None


def test_transport_object_and_raising_property():
    """Bug found: an object whose .status raises crashed out of _request."""
    class Obj:
        status = 200
        body = b'{"task":{"id":"9"}}'
        headers = {}

    b = make_board(lambda *a: Obj())
    assert b.row('9') == {'id': '9'}

    class BadStatus:
        body = b'{}'
        headers = {}

        @property
        def status(self):
            raise RuntimeError('property boom')

    b = make_board(lambda *a: BadStatus())
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status is None


def test_injected_transport_failures_become_board_error():
    """Bug found: transport raising BoardError('503') raised TypeError instead."""
    for exc in (OSError('down'), ValueError('boom'), TimeoutError('slow')):
        def transport(method, url, headers, body_bytes, exc=exc):
            raise exc

        b = make_board(transport)
        with pytest.raises(board.BoardError) as excinfo:
            b.claim('1')
        assert excinfo.value.status is None
        assert str(excinfo.value) == 'network error'

    # A BoardError raised by the transport keeps its (coerced) status.
    def transport503(method, url, headers, body_bytes):
        raise board.BoardError('503', 'svc down')

    b = make_board(transport503)
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status == 503

    # An exception whose .status property raises is still a BoardError.
    class BadExc(Exception):
        body = b'{"error":"exc-bad"}'

        @property
        def status(self):
            raise RuntimeError('property boom')

    def transport_bad(method, url, headers, body_bytes):
        raise BadExc()

    b = make_board(transport_bad)
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status is None

    # A non-callable transport is a BoardError, not a crash (pinned).
    b = make_board(123)
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status is None


def test_rows_network_failure_retries_then_board_error(monkeypatch):
    """Pin: reads retry a network failure three times, with backoff sleeps."""
    sleeps = []
    _patch_sleep(monkeypatch, sleeps)
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(url)
        raise ConnectionError('down')

    b = make_board(transport)
    with pytest.raises(board.BoardError) as excinfo:
        b.rows()
    assert excinfo.value.status is None
    assert len(calls) == 3
    assert sleeps == [0.5, 1.0]


def test_retry_after_huge_and_non_finite_do_not_crash():
    """Bug found: huge/non-finite Retry-After raised OverflowError."""
    huge_body = b'{"error":"limited","retry_after":' + b'9' * 400 + b'}'
    b = make_board(lambda *a: (429, huge_body))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status == 429
    assert excinfo.value.retry_after is None

    for value in (10 ** 400, 'inf', 'nan', '1e400'):
        b = make_board(lambda *a, value=value: (429, b'{"error":"limited"}', {'Retry-After': value}))
        with pytest.raises(board.BoardError) as excinfo:
            b.claim('1')
        assert excinfo.value.retry_after is None, value

    # Ordinary values still parse (pinned behaviour).
    b = make_board(lambda *a: (429, b'{"error":"limited"}', {'Retry-After': '7'}))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.retry_after == 7.0

    b = make_board(lambda *a: (429, b'{"error":"limited","retry_after":"abc"}'))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.retry_after is None


def test_note_and_claim_unserializable_bodies():
    """Bug found: bytes/object notes crashed json.dumps; circular raised ValueError."""
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(body_bytes)
        return 200, b'{}'

    b = make_board(transport)
    b.note('1', b'hello bytes')
    assert json.loads(calls[-1]) == {'by': 'agent-a', 'note': 'hello bytes'}

    sentinel = object()
    b.note('1', sentinel)
    assert json.loads(calls[-1]) == {'by': 'agent-a', 'note': str(sentinel)}

    b2 = make_board(transport, agent=sentinel)
    b2.claim('1')
    assert json.loads(calls[-1]) == {'agent': str(sentinel), 'by': str(sentinel)}

    circular = []
    circular.append(circular)
    with pytest.raises(board.BoardError) as excinfo:
        b.note('1', circular)
    assert excinfo.value.status is None
    assert str(excinfo.value) == 'invalid request body'


def test_ids_bytes_unicode_windows_and_long():
    """Bug found: bytes id became "b'42'" in the URL instead of 42."""
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(url)
        return 200, b'{}'

    b = make_board(transport)
    b.row(b'42')
    assert calls[-1] == 'http://example.com/api/v2/tasks/42'

    b.row(bytearray(b'43'))
    assert calls[-1] == 'http://example.com/api/v2/tasks/43'

    # Windows separators and URL metacharacters stay inside one segment.
    b.row('..\\win\\a b/c?d')
    assert calls[-1] == 'http://example.com/api/v2/tasks/..%5Cwin%5Ca%20b%2Fc%3Fd'

    b.row('ééé')
    assert calls[-1] == 'http://example.com/api/v2/tasks/%C3%A9%C3%A9%C3%A9'

    b.row(0)
    assert calls[-1] == 'http://example.com/api/v2/tasks/0'

    b.row('')
    assert calls[-1] == 'http://example.com/api/v2/tasks/'

    long_id = 'x' * 5000
    b.row(long_id)
    assert calls[-1].endswith('/' + long_id)


def test_rows_params_empty_unicode_bytes_and_long():
    """Pin: empty-string filters are kept; unicode/bytes/long values encode."""
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(url)
        return 200, b'{}'

    b = make_board(transport)
    b.rows(assignee='', status='')
    assert calls[-1].endswith('?assignee=&status=')

    b.rows(assignee=b'agent-bytes')
    assert calls[-1].endswith('?assignee=agent-bytes')

    b.rows(assignee=123)
    assert calls[-1].endswith('?assignee=123')

    b.rows(assignee='é agent\\win&a=b')
    assert '%C3%A9' in calls[-1]
    assert '%5C' in calls[-1]
    assert '%26' in calls[-1]

    long_status = 's' * 5000
    b.rows(status=long_status)
    assert calls[-1].endswith('?status=' + long_status)


def test_unicode_and_very_long_note_and_error():
    """Pin: long unicode notes round-trip; long errors truncate to 160 chars."""
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(body_bytes)
        return 200, b'{}'

    text = 'é✓' * 3000
    b = make_board(transport)
    b.note('1', text)
    assert json.loads(calls[-1])['note'] == text

    b = make_board(lambda *a: (500, ('é' * 1000).encode('utf-8')))
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert len(str(excinfo.value)) == 160
    assert str(excinfo.value).endswith('...')


def test_board_error_non_string_message_and_status():
    """Bug found: BoardError(404, None) crashed str() with TypeError."""
    err = board.BoardError('404', None)
    assert err.status == 404
    assert err.message == ''
    assert str(err) == ''
    assert 'BoardError' in repr(err)

    err = board.BoardError(500, 123)
    assert str(err) == '123'

    err = board.BoardError(None, b'oops-bytes')
    assert err.status is None
    assert str(err) == 'oops-bytes'

    err = board.BoardError('garbage', 'x')
    assert err.status is None
    assert str(err) == 'x'


def test_deep_or_huge_json_body_does_not_crash(monkeypatch):
    """Bug found: RecursionError from deeply nested JSON escaped _request."""
    # A digits-only body hits Python's int-string limit inside json.loads.
    b = make_board(lambda *a: (200, b'9' * 5000))
    assert b.claim('1') == {}

    def boom(data, *args, **kwargs):
        raise RecursionError('deep')

    # Patch the board module's ``json`` attribute, not stdlib json.loads.
    monkeypatch.setattr(board, 'json', SimpleNamespace(loads=boom, dumps=json.dumps))
    b = make_board(lambda *a: (200, b'[[[[...]]]]'))
    assert b.claim('1') == {}


def test_default_transport_injected_io_failures(monkeypatch):
    """Bug found: HTTPError read failure lost status; non-CM responses failed."""
    # urlopen raising a network error becomes a BoardError via the client.
    def raise_urlerror(req, timeout=None):
        raise urllib.error.URLError('down')

    _patch_urlopen(monkeypatch, raise_urlerror)
    b = board.Board('http://example.com', 'agent-a', TOKEN)
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status is None

    # HTTPError whose body cannot be read keeps its HTTP status.
    class BadFP:
        def read(self, *args, **kwargs):
            raise OSError('read boom')

        def close(self):
            pass

    http_err = urllib.error.HTTPError(
        'http://example.com/api/v2/tasks/1/claim', 503, 'err', {}, BadFP())

    def raise_http_error(req, timeout=None):
        raise http_err

    _patch_urlopen(monkeypatch, raise_http_error)
    b = board.Board('http://example.com', 'agent-a', TOKEN)
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status == 503

    # A response without the context-manager protocol still works.
    class PlainResp:
        status = 200
        headers = {}

        def read(self):
            return b'{}'

    _patch_urlopen(monkeypatch, lambda req, timeout=None: PlainResp())
    b = board.Board('http://example.com', 'agent-a', TOKEN)
    assert b.claim('1') == {}

    # A success response whose read fails is a network BoardError (pinned).
    class BadReadResp:
        status = 200
        headers = {}

        def read(self):
            raise OSError('read boom')

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    _patch_urlopen(monkeypatch, lambda req, timeout=None: BadReadResp())
    b = board.Board('http://example.com', 'agent-a', TOKEN)
    with pytest.raises(board.BoardError) as excinfo:
        b.claim('1')
    assert excinfo.value.status is None
