import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import events


TOKEN = 'super-secret-token-do-not-leak'


def make_board(transport, base='http://example.com'):
    from superleader import board
    return board.Board(base, 'agent-a', TOKEN, transport=transport)


def _transport(assigned, open_rows):
    def transport(method, url, headers, body_bytes):
        if method == 'GET':
            if 'assignee=' in url:
                return 200, json.dumps({'tasks': assigned}).encode()
            if 'status=open' in url or 'status=' in url:
                return 200, json.dumps({'tasks': open_rows}).encode()
            return 200, b'{"tasks":[]}'
        if method == 'POST':
            if '/claim' in url:
                return 200, b'{}'
            if '/update' in url:
                return 200, b'{}'
        return 200, b'{}'

    return transport


def test_round_trip(tmp_path):
    p = tmp_path / 'events.jsonl'
    events.append(p, 'start', 'agent-a', row='r1', t=123.0, foo='bar')
    assert events.read(p) == [
        {'t': 123.0, 'agent': 'agent-a', 'kind': 'start', 'row': 'r1', 'foo': 'bar'}
    ]


def test_since_filter(tmp_path):
    p = tmp_path / 'events.jsonl'
    events.append(p, 'start', 'a', row=None, t=10)
    events.append(p, 'end', 'a', row=None, t=20)
    events.append(p, 'idle', 'a', row=None, t=30)
    assert [e['kind'] for e in events.read(p, since=15)] == ['end', 'idle']
    assert [e['kind'] for e in events.read(p, since=20)] == ['end', 'idle']
    assert events.read(p, since=100) == []


def test_malformed_line_skipped(tmp_path):
    p = tmp_path / 'events.jsonl'
    events.append(p, 'start', 'a', row=None, t=1)
    with open(p, 'a', encoding='utf-8') as f:
        f.write('not json\n')
        f.write('\n')
        f.write(json.dumps({'t': 2, 'agent': 'b', 'kind': 'idle', 'row': None}) + '\n')
    assert len(events.read(p)) == 2
    assert [e['agent'] for e in events.read(p)] == ['a', 'b']


def test_missing_file(tmp_path):
    assert events.read(tmp_path / 'nope.jsonl') == []


def test_unknown_kind_raises(tmp_path):
    import pytest
    with pytest.raises(ValueError) as exc:
        events.append(tmp_path / 'x.jsonl', 'bogus', 'a')
    msg = str(exc.value)
    assert 'bogus' in msg
    assert 'start' in msg


def test_creates_folder(tmp_path):
    p = tmp_path / 'nested' / 'dir' / 'events.jsonl'
    events.append(p, 'note', 'a', row=None, t=5)
    assert p.exists()
    assert events.read(p)[0]['kind'] == 'note'



