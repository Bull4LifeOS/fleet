import json

from superleader import board, retry


TOKEN = 'super-secret-token-do-not-leak'


def make_board(transport, base='http://example.com'):
    return board.Board(base, 'agent-a', TOKEN, transport=transport)


def test_get_retries_twice_then_succeeds():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(method)
        if len(calls) < 3:
            return 503, b'{"error":"boom"}'
        return 200, json.dumps({'tasks': []}).encode()

    sleeps = []
    b = make_board(transport)
    import superleader.board as board_mod
    orig = board_mod.time.sleep
    board_mod.time.sleep = lambda d: sleeps.append(d)
    try:
        assert b.rows() == []
    finally:
        board_mod.time.sleep = orig
    assert len(calls) == 3
    assert sleeps == [0.5, 1.0]


def test_get_keeps_failing_raises_after_three_tries():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(1)
        return 503, b'{"error":"boom"}'

    b = make_board(transport)
    import superleader.board as board_mod
    orig = board_mod.time.sleep      # board_mod.time IS the time module: a stub left here makes every later test's sleep a no-op
    board_mod.time.sleep = lambda d: None
    try:
        try:
            b.rows()
        except board.BoardError as e:
            assert e.status == 503
        else:
            raise AssertionError('expected BoardError')
    finally:
        board_mod.time.sleep = orig
    assert len(calls) == 3


def test_404_not_retried():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(1)
        return 404, b'{"error":"not found"}'

    b = make_board(transport)
    try:
        b.row('missing')
    except board.BoardError as e:
        assert e.status == 404
    else:
        raise AssertionError('expected BoardError')
    assert len(calls) == 1


def test_429_retry_after_sleeps_seven():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(1)
        if len(calls) == 1:
            return 429, b'{"error":"rate limited","retry_after":7}'
        return 200, json.dumps({'tasks': []}).encode()

    sleeps = []
    b = make_board(transport)
    import superleader.board as board_mod
    orig = board_mod.time.sleep
    board_mod.time.sleep = lambda d: sleeps.append(d)
    try:
        assert b.rows() == []
    finally:
        board_mod.time.sleep = orig
    assert sleeps == [7]


def test_post_claim_not_retried():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(method)
        return 503, b'{"error":"boom"}'

    b = make_board(transport)
    try:
        b.claim('7')
    except board.BoardError as e:
        assert e.status == 503
    else:
        raise AssertionError('expected BoardError')
    assert len(calls) == 1


def test_retry_call_none_never_retries():
    calls = []

    def fn():
        calls.append(1)
        raise ValueError('nope')

    sleeps = []
    try:
        retry.call(fn, retry_if=None, sleep=lambda d: sleeps.append(d))
    except ValueError:
        pass
    else:
        raise AssertionError('expected ValueError')
    assert len(calls) == 1
    assert sleeps == []


def test_retry_call_alone_retry_after():
    class Err(Exception):
        retry_after = 7

    calls = []

    def fn():
        calls.append(1)
        if len(calls) < 2:
            raise Err('boom')
        return 'ok'

    sleeps = []
    assert retry.call(fn, retry_if=lambda e: True, sleep=lambda d: sleeps.append(d)) == 'ok'
    assert sleeps == [7]


def test_retry_call_backoff_sequence():
    calls = []

    def fn():
        calls.append(1)
        if len(calls) < 3:
            raise ValueError('boom')
        return 'ok'

    sleeps = []
    assert retry.call(fn, retry_if=lambda e: True, sleep=lambda d: sleeps.append(d)) == 'ok'
    assert sleeps == [0.5, 1.0]
