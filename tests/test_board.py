import json

from superleader import board


TOKEN = 'super-secret-token-do-not-leak'


def make_board(transport, base='http://example.com'):
    return board.Board(base, 'agent-a', TOKEN, transport=transport)


def test_rows_builds_query_and_returns_tasks():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 200, json.dumps({'tasks': [{'id': '1'}]}).encode()

    b = make_board(transport)
    assert b.rows(assignee='me', status='open') == [{'id': '1'}]
    assert calls[0][0] == 'GET'
    assert calls[0][1] == 'http://example.com/api/v2/tasks?assignee=me&status=open'
    assert calls[0][3] is None

    # only given params
    calls.clear()

    def transport2(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 200, b'{}'

    b2 = make_board(transport2)
    assert b2.rows(status='claimed') == []
    assert calls[0][1] == 'http://example.com/api/v2/tasks?status=claimed'


def test_row_returns_task_or_json():
    def transport(method, url, headers, body_bytes):
        return 200, json.dumps({'task': {'id': '42', 'title': 'x'}}).encode()

    b = make_board(transport)
    assert b.row('42') == {'id': '42', 'title': 'x'}

    def transport2(method, url, headers, body_bytes):
        return 200, json.dumps({'foo': 'bar'}).encode()

    b2 = make_board(transport2)
    assert b2.row('9') == {'foo': 'bar'}


def test_claim_posts_correct_body_and_url():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 200, b'{}'

    b = make_board(transport)
    b.claim('7')
    assert calls[0][0] == 'POST'
    assert calls[0][1] == 'http://example.com/api/v2/tasks/7/claim'
    body = json.loads(calls[0][3])
    assert body == {'agent': 'agent-a', 'by': 'agent-a'}


def test_note_posts_correct_body_and_url():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 200, b'{}'

    b = make_board(transport)
    b.note('7', 'hello')
    assert calls[0][0] == 'POST'
    assert calls[0][1] == 'http://example.com/api/v2/tasks/7/update'
    body = json.loads(calls[0][3])
    assert body == {'by': 'agent-a', 'note': 'hello'}


def test_headers_on_every_call():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append((method, url, headers, body_bytes))
        return 200, b'{}'

    b = make_board(transport)
    b.rows()
    b.row('1')
    b.claim('1')
    b.note('1', 't')
    for c in calls:
        h = c[2]
        assert h['Authorization'] == 'Bearer ' + TOKEN
        assert h['X-CC-Agent'] == 'agent-a'
        assert h['Content-Type'] == 'application/json'


def test_status_ge_400_raises_board_error():
    def transport(method, url, headers, body_bytes):
        return 404, b'{"error":"not found"}'

    b = make_board(transport)
    try:
        b.row('missing')
    except board.BoardError as e:
        assert e.status == 404
    else:
        raise AssertionError('expected BoardError')


def test_token_not_in_str_or_repr():
    b = make_board(lambda *a, **k: (200, b'{}'))
    assert TOKEN not in repr(b)
    assert TOKEN not in str(b)
    err = board.BoardError(401, 'unauthorized')
    assert TOKEN not in str(err)
    assert TOKEN not in repr(err)


def test_url_encoding_in_rows():
    calls = []

    def transport(method, url, headers, body_bytes):
        calls.append(url)
        return 200, b'{"tasks":[]}'

    b = make_board(transport)
    b.rows(assignee='a b', status='open')
    assert 'assignee=a+b' in calls[0] or 'assignee=a%20b' in calls[0]


def test_default_transport_uses_urllib_timeout_60(monkeypatch):
    import urllib.request

    class FakeResp:
        status = 200

        def read(self):
            return b'{"tasks":[]}'

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    captured = {}

    def fake_urlopen(req, timeout=None):
        captured['timeout'] = timeout
        captured['method'] = req.get_method()
        captured['url'] = req.full_url
        return FakeResp()

    monkeypatch.setattr(urllib.request, 'urlopen', fake_urlopen)
    b = board.Board('http://example.com', 'agent-a', TOKEN, transport=None)
    assert b.rows() == []
    assert captured['timeout'] == 60