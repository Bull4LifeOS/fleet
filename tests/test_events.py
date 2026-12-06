import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from superleader import events, loop, meter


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


def test_loop_events_path_writes_start_on_claim(tmp_path):
    assigned = [{'id': 'a', 'score': 5, 'cost': 1, 'assignee': 'agent-a', 'fits': ['agent-a']}]
    open_rows = [{'id': 'b', 'score': 1, 'cost': 1, 'assignee': None, 'fits': ['other']}]
    b = make_board(_transport(assigned, open_rows))
    p = tmp_path / 'events.jsonl'
    res = loop.run_once(b, 'agent-a', inbox=(), events_path=p)
    assert res['claimed'] == 'a'
    ev = events.read(p)
    assert len(ev) == 1
    assert ev[0]['kind'] == 'start'
    assert ev[0]['agent'] == 'agent-a'
    assert ev[0]['row'] == 'a'


def test_loop_events_path_writes_idle_when_idle(tmp_path):
    assigned = []
    open_rows = [{'id': 'b', 'score': 1, 'cost': 1, 'assignee': None, 'fits': ['other']}]
    b = make_board(_transport(assigned, open_rows))
    p = tmp_path / 'events.jsonl'
    res = loop.run_once(b, 'agent-a', inbox=(), events_path=p)
    assert res['idle'] is True
    ev = events.read(p)
    assert len(ev) == 1
    assert ev[0]['kind'] == 'idle'
    assert ev[0]['agent'] == 'agent-a'


def test_loop_events_path_none_writes_nothing(tmp_path):
    assigned = [{'id': 'a', 'score': 5, 'cost': 1, 'assignee': 'agent-a', 'fits': ['agent-a']}]
    open_rows = []
    b = make_board(_transport(assigned, open_rows))
    p = tmp_path / 'events.jsonl'
    loop.run_once(b, 'agent-a', inbox=(), events_path=None)
    assert not p.exists()


def test_meter_idle_minutes_reads_file_written_by_events(tmp_path):
    p = tmp_path / 'events.jsonl'
    events.append(p, 'idle', 'a', row=None, t=0)
    events.append(p, 'start', 'a', row='r1', t=600)
    ev = events.read(p)
    assert meter.idle_minutes(ev, 1000) == {'a': 10.0}
