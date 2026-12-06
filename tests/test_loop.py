import json

from superleader import board, loop


TOKEN = 'super-secret-token-do-not-leak'


def make_board(transport, base='http://example.com'):
    return board.Board(base, 'agent-a', TOKEN, transport=transport)


def _transport(assigned, open_rows, calls=None, fail_first=False, fail_claim=False, fail_note=False):
    state = {'calls': 0}

    def transport(method, url, headers, body_bytes):
        if calls is not None:
            calls.append((method, url, headers, body_bytes))
        if fail_first and method == 'GET':
            raise_state = True
        # error on first GET
        if fail_first:
            # only fail the very first request
            if state['calls'] == 0:
                state['calls'] += 1
                return 400, b'{"error":"boom"}'
            state['calls'] += 1
        else:
            state['calls'] += 1

        if method == 'GET':
            if 'assignee=' in url:
                return 200, json.dumps({'tasks': assigned}).encode()
            if 'status=open' in url or 'status=' in url:
                return 200, json.dumps({'tasks': open_rows}).encode()
            return 200, b'{"tasks":[]}'
        if method == 'POST':
            if '/claim' in url:
                if fail_claim:
                    return 400, b'{"error":"nope"}'
                return 200, b'{}'
            if '/update' in url:
                if fail_note:
                    return 400, b'{"error":"nonote"}'
                return 200, b'{}'
        return 200, b'{}'

    return transport


def test_take_claims_and_returns_claimed():
    assigned = [{'id': 'a', 'score': 5, 'cost': 1, 'assignee': 'agent-a', 'fits': ['agent-a']}]
    open_rows = [{'id': 'b', 'score': 1, 'cost': 1, 'assignee': None, 'fits': ['other']}]
    calls = []
    b = make_board(_transport(assigned, open_rows, calls=calls))
    res = loop.run_once(b, 'agent-a', inbox=())
    assert res['claimed'] == 'a'
    assert res['take']['id'] == 'a'
    assert res['idle'] is False
    # claim called
    claim_calls = [c for c in calls if c[0] == 'POST' and '/claim' in c[1]]
    assert len(claim_calls) == 1
    assert '/tasks/a/claim' in claim_calls[0][1]


def test_idle_claims_nothing():
    assigned = []
    open_rows = [{'id': 'b', 'score': 1, 'cost': 1, 'assignee': None, 'fits': ['other']}]
    calls = []
    b = make_board(_transport(assigned, open_rows, calls=calls))
    res = loop.run_once(b, 'agent-a', inbox=())
    # take is None -> idle True
    assert res['take'] is None
    assert res['idle'] is True
    assert res['claimed'] is None
    assert not any(c[0] == 'POST' for c in calls)


def test_board_error_returns_error():
    calls = []
    b = make_board(_transport([], [], calls=calls, fail_first=True))
    res = loop.run_once(b, 'agent-a', inbox=())
    assert 'error' in res
    assert res['error'] == 'boom'
    assert 'claimed' not in res


def test_note_text():
    assigned = [{'id': 'a', 'score': 5, 'cost': 1, 'assignee': 'agent-a', 'fits': ['agent-a']}]
    open_rows = [{'id': 'b', 'score': 1, 'cost': 1, 'assignee': None, 'fits': ['other']}]
    calls = []
    b = make_board(_transport(assigned, open_rows, calls=calls))
    inbox = [{'seq': 1, 'sender': 'x', 'text': 'STOP now'}]
    res = loop.run_once(b, 'agent-a', inbox=inbox)
    assert res['claimed'] == 'a'
    note_calls = [c for c in calls if c[0] == 'POST' and '/update' in c[1]]
    assert len(note_calls) == 1
    body = json.loads(note_calls[0][3])
    assert body['note'] == 'WAKE agent-a: took a, answers 1, handed 1'


def test_defaults_score_cost():
    assigned = [{'id': 'a', 'assignee': 'agent-a'}]
    open_rows = []
    b = make_board(_transport(assigned, open_rows))
    res = loop.run_once(b, 'agent-a', inbox=())
    assert res['claimed'] == 'a'
