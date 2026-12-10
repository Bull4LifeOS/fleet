"""Tests for tools/cc_read.py - identity, cursor, the since-window fetch, poll_new and main.

No network: urllib.request.urlopen is replaced by a recorder, the env loader is stubbed, and the
cursor lives in tmp_path. No file outside the test's temp dir is written.
"""
import json
import os
import subprocess
import sys
import types

import pytest

try:
    import cc_read as cc
except ImportError:  # imported as a package from the repo root
    from tools import cc_read as cc


# ---------------------------------------------------------------- helpers

class Resp:
    """A urlopen() result: .read() gives the payload, and it works as a context manager."""

    def __init__(self, payload):
        self.payload = payload

    def read(self):
        if isinstance(self.payload, (bytes, bytearray)):
            return bytes(self.payload)
        return json.dumps(self.payload).encode('utf-8')

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def hdr(req, name):
    for k, v in req.headers.items():
        if k.lower() == name.lower():
            return v
    return None


class UrlOpen:
    """Records every request; answers per X-CC-Agent, else with the default payload."""

    def __init__(self, payload=None, by_agent=None, exc=None):
        self.calls = []
        self.payload = payload if payload is not None else {}
        self.by_agent = by_agent or {}
        self.exc = exc

    def __call__(self, req, timeout=None):
        self.calls.append((req, timeout))
        if self.exc is not None:
            raise self.exc
        agent = hdr(req, 'X-CC-Agent')
        if agent in self.by_agent:
            return Resp(self.by_agent[agent])
        return Resp(self.payload)

    @property
    def urls(self):
        return [r.full_url for r, _ in self.calls]


ENV = {'CC_BASE': 'https://cc.example', 'CC_AGENT_TOKEN': 'tok-1'}


def write_cursor(path, obj):
    path.write_text(json.dumps(obj), encoding='utf-8')
    return str(path)


@pytest.fixture(autouse=True)
def clean_env():
    keys = ('CC_SELF', 'CC_AGENT', 'CC_READ_LEGACY')
    saved = {k: os.environ.get(k) for k in keys}
    for k in keys:
        os.environ.pop(k, None)
    yield
    for k, v in saved.items():
        if v is None:
            os.environ.pop(k, None)
        else:
            os.environ[k] = v


@pytest.fixture
def cursor(tmp_path, monkeypatch):
    p = tmp_path / 'cursor.json'
    monkeypatch.setattr(cc, 'CURSOR', str(p))
    return p


# ---------------------------------------------------------------- _resolve_me

def test_resolve_me_precedence():
    assert cc._resolve_me('explicit') == 'explicit'
    os.environ['CC_SELF'] = 'self_agent'
    assert cc._resolve_me() == 'self_agent'
    os.environ['CC_AGENT'] = 'agent_env'
    assert cc._resolve_me() == 'self_agent'
    os.environ.pop('CC_SELF')
    assert cc._resolve_me() == 'agent_env'
    os.environ.pop('CC_AGENT')
    assert cc._resolve_me() == 'engine'


def test_resolve_me_explicit_wins_over_env():
    os.environ['CC_SELF'] = 'self_agent'
    assert cc._resolve_me('who') == 'who'


# ---------------------------------------------------------------- _shim_log

def test_shim_log_appends_one_json_line_without_a_body(tmp_path, monkeypatch):
    monkeypatch.setattr(cc.os.path, 'expanduser', lambda p: str(tmp_path) + p[len('~'):])
    cc._shim_log('cc_read', 'x_standin')
    cc._shim_log('cc_read', 'x_standin')
    lines = (tmp_path / '.b4l_shim_calls.jsonl').read_text(encoding='utf-8').splitlines()
    assert len(lines) == 2
    rec = json.loads(lines[0])
    assert rec['shim'] == 'cc_read' and rec['agent'] == 'x_standin'
    assert 'body' not in rec
    assert rec['ts'].endswith('Z') and 'ppid' in rec and 'cwd' in rec


def test_shim_log_never_raises(monkeypatch):
    def boom(p):
        raise RuntimeError('no home')
    monkeypatch.setattr(cc.os.path, 'expanduser', boom)
    assert cc._shim_log('cc_read', 'engine') is None


# ---------------------------------------------------------------- cursor

def test_load_cursor_defaults_to_zero_when_missing_or_bad(tmp_path, monkeypatch):
    monkeypatch.setattr(cc, 'CURSOR', str(tmp_path / 'none.json'))
    assert cc._load_cursor() == {'dm': 0}
    bad = tmp_path / 'bad.json'
    bad.write_text('{oops', encoding='utf-8')
    monkeypatch.setattr(cc, 'CURSOR', str(bad))
    assert cc._load_cursor() == {'dm': 0}
    good = write_cursor(tmp_path / 'good.json', {'dm': 7, 'pipeline': 3})
    monkeypatch.setattr(cc, 'CURSOR', good)
    assert cc._load_cursor() == {'dm': 7, 'pipeline': 3}


def test_save_cursor_round_trips_and_creates_the_folder(tmp_path, monkeypatch):
    target = tmp_path / 'sub' / 'deep' / 'cursor.json'
    monkeypatch.setattr(cc, 'CURSOR', str(target))
    cc._save_cursor({'dm': 4, 'dm_engine': 9})
    assert json.loads(target.read_text(encoding='utf-8')) == {'dm': 4, 'dm_engine': 9}
    assert cc._load_cursor() == {'dm': 4, 'dm_engine': 9}


def test_save_cursor_swallows_an_unwritable_path(tmp_path, monkeypatch):
    blocker = tmp_path / 'blocker'
    blocker.write_text('x', encoding='utf-8')
    monkeypatch.setattr(cc, 'CURSOR', str(blocker / 'cursor.json'))
    assert cc._save_cursor({'dm': 1}) is None


# ---------------------------------------------------------------- _fetch

def test_fetch_asks_for_strictly_newer_messages_with_no_cache_headers(monkeypatch):
    fake = UrlOpen({'messages': [{'seq': 5}, {'seq': 6}, {'seq': '7'}]})
    monkeypatch.setattr(cc.urllib.request, 'urlopen', fake)
    out = cc._fetch('https://cc.example', 'tok-1', 'dm:engine', 5)
    assert [m['seq'] for m in out] == [6, '7']
    req, timeout = fake.calls[0]
    assert timeout == 12
    assert hdr(req, 'Authorization') == 'Bearer tok-1'
    assert hdr(req, 'X-CC-Agent') == 'engine'
    assert hdr(req, 'Cache-Control') == 'no-cache' and hdr(req, 'Pragma') == 'no-cache'
    url = req.full_url
    assert 'channel=dm:engine' in url and 'since=5' in url and '_cb=' in url


def test_fetch_honours_cc_self_and_the_agent_override(monkeypatch):
    fake = UrlOpen({'messages': []})
    monkeypatch.setattr(cc.urllib.request, 'urlopen', fake)
    os.environ['CC_SELF'] = 'site_standin'
    cc._fetch('https://cc.example', 't', 'dm:site_standin', 0)
    assert hdr(fake.calls[0][0], 'X-CC-Agent') == 'site_standin'
    cc._fetch('https://cc.example', 't', 'dm:engine', 0, agent='engine')
    assert hdr(fake.calls[1][0], 'X-CC-Agent') == 'engine'


def test_fetch_reads_items_and_bare_lists(monkeypatch):
    monkeypatch.setattr(cc.urllib.request, 'urlopen', UrlOpen({'items': [{'seq': 2}]}))
    assert cc._fetch('https://x', 't', 'dm:engine', 1) == [{'seq': 2}]
    monkeypatch.setattr(cc.urllib.request, 'urlopen', UrlOpen({'nope': 1}))
    assert cc._fetch('https://x', 't', 'dm:engine', 0) == []


def test_fetch_returns_empty_on_any_error(monkeypatch):
    monkeypatch.setattr(cc.urllib.request, 'urlopen', UrlOpen(exc=OSError('down')))
    assert cc._fetch('https://x', 't', 'dm:engine', 0) == []
    monkeypatch.setattr(cc.urllib.request, 'urlopen', UrlOpen(b'not json at all'))
    assert cc._fetch('https://x', 't', 'dm:engine', 0) == []


# ---------------------------------------------------------------- _is_for_me

def test_is_for_me_branches():
    assert cc._is_for_me({'needs_master': True}) is True
    assert cc._is_for_me({'body': 'hello @engine please', 'sender': 'site'}) is True
    assert cc._is_for_me({'body': 'hi', 'sender': 'Master'}) is True
    assert cc._is_for_me({'body': 'hi', 'sender': 'x_master_y'}) is True
    assert cc._is_for_me({'body': 'engine do this', 'sender': 'site'}) is True
    assert cc._is_for_me({'body': 'x' * 50 + 'engine', 'sender': 'site'}) is False
    assert cc._is_for_me({'body': 'hi', 'sender': 'site'}) is False
    assert cc._is_for_me({}) is False
    assert cc._is_for_me({'body': '@ENGINE', 'sender': 'SITE'}) is True


# ---------------------------------------------------------------- poll_new

def test_poll_new_engine_advances_cursor(tmp_path, monkeypatch):
    monkeypatch.setattr(cc, 'CURSOR', str(tmp_path / 'c.json'))
    monkeypatch.setattr(cc.H, '_load_env', lambda: ENV)
    def fake_fetch(base, token, channel, since, agent=None):
        if channel == 'dm:engine':
            return [{'seq': 5, 'body': 'a'}, {'seq': 7, 'body': 'b'}]
        if channel == 'dm:pipeline':
            return [{'seq': 3, 'body': 'p'}]
        return []
    monkeypatch.setattr(cc, '_fetch', fake_fetch)
    new, c = cc.poll_new(advance=True)
    assert [m['seq'] for m in new] == [3, 5, 7]
    assert c['dm'] == 7 and c['pipeline'] == 3
    assert 'dm_engine' not in c
    assert json.loads((tmp_path / 'c.json').read_text()) == c


def test_poll_new_standin_watches_lead(tmp_path, monkeypatch):
    monkeypatch.setattr(cc, 'CURSOR', str(tmp_path / 'c.json'))
    monkeypatch.setattr(cc.H, '_load_env', lambda: ENV)
    monkeypatch.setenv('CC_SELF', 'site_standin')
    seen = []
    def fake_fetch(base, token, channel, since, agent=None):
        seen.append((channel, agent))
        if channel == 'dm:site_standin':
            return [{'seq': 10}]
        if channel == 'dm:engine':
            return [{'seq': 20}]
        if channel == 'dm:pipeline':
            return []
        return []
    monkeypatch.setattr(cc, '_fetch', fake_fetch)
    new, c = cc.poll_new(advance=True)
    assert [m['seq'] for m in new] == [10, 20]
    assert c['dm'] == 10 and c['dm_engine'] == 20
    assert ('dm:engine', 'engine') in seen


def test_poll_new_peek_does_not_save(tmp_path, monkeypatch):
    cur = tmp_path / 'c.json'
    monkeypatch.setattr(cc, 'CURSOR', str(cur))
    monkeypatch.setattr(cc.H, '_load_env', lambda: ENV)
    monkeypatch.setattr(cc, '_fetch', lambda *a, **k: [{'seq': 9}])
    new, c = cc.poll_new(advance=False)
    assert [m['seq'] for m in new] == [9, 9]
    assert not cur.exists()


def test_poll_new_empty_advances_file(tmp_path, monkeypatch):
    monkeypatch.setattr(cc, 'CURSOR', str(tmp_path / 'c.json'))
    monkeypatch.setattr(cc.H, '_load_env', lambda: ENV)
    monkeypatch.setattr(cc, '_fetch', lambda *a, **k: [])
    new, c = cc.poll_new(advance=True)
    assert new == []
    assert (tmp_path / 'c.json').exists()


# ---------------------------------------------------------------- main

def test_main_reset_sets_cursor(tmp_path, monkeypatch):
    monkeypatch.setattr(cc, 'CURSOR', str(tmp_path / 'c.json'))
    monkeypatch.setattr(cc.os.path, 'expanduser', lambda p: str(tmp_path) + p[len('~'):])
    rc = cc.main(['--reset', '5'])
    assert rc == 0
    assert json.loads((tmp_path / 'c.json').read_text()) == {'dm': 5}


def test_main_peek_no_new(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cc, 'CURSOR', str(tmp_path / 'c.json'))
    monkeypatch.setattr(cc.H, '_load_env', lambda: ENV)
    monkeypatch.setattr(cc, '_fetch', lambda *a, **k: [])
    monkeypatch.setattr(cc.os.path, 'expanduser', lambda p: str(tmp_path) + p[len('~'):])
    monkeypatch.setenv('CC_READ_LEGACY', '1')
    rc = cc.main(['--peek'])
    assert rc == 0
    assert 'no new CC messages' in capsys.readouterr().out


def test_main_prints_new_messages(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cc, 'CURSOR', str(tmp_path / 'c.json'))
    monkeypatch.setattr(cc.H, '_load_env', lambda: ENV)
    def fake_fetch(base, token, channel, since, agent=None):
        if channel == 'dm:engine':
            return [{'seq': 1, 'sender': 'Master', 'body': 'hi', 'channel': 'dm:engine', 'needs_master': False}]
        return []
    monkeypatch.setattr(cc, '_fetch', fake_fetch)
    monkeypatch.setattr(cc.os.path, 'expanduser', lambda p: str(tmp_path) + p[len('~'):])
    monkeypatch.setenv('CC_READ_LEGACY', '1')
    rc = cc.main(['--peek'])
    assert rc == 0
    out = capsys.readouterr().out
    assert 'NEW CC message' in out
    assert '<<< ACT' in out


def test_main_as_sets_identity(tmp_path, monkeypatch):
    monkeypatch.setattr(cc, 'CURSOR', str(tmp_path / 'c.json'))
    monkeypatch.setattr(cc.H, '_load_env', lambda: ENV)
    monkeypatch.setattr(cc, '_fetch', lambda *a, **k: [])
    monkeypatch.setattr(cc.os.path, 'expanduser', lambda p: str(tmp_path) + p[len('~'):])
    rc = cc.main(['--as', 'bot', '--peek'])
    assert rc == 0
    assert os.environ.get('CC_SELF') == 'bot'


def test_main_full_not_found(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cc.H, '_load_env', lambda: ENV)
    monkeypatch.setattr(cc.os.path, 'expanduser', lambda p: str(tmp_path) + p[len('~'):])
    monkeypatch.setattr(cc.urllib.request, 'urlopen', UrlOpen({'messages': [{'seq': 1}]}))
    rc = cc.main(['--full', '999'])
    assert rc == 1
    assert 'not found' in capsys.readouterr().out


