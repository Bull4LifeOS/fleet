"""DOOR-PREFLIGHT (engine 12-19, row t_2612190329122a38b6): before an agent turn on a door that queues requests without
answering (NVIDIA: kimi-k3.1-pro and step-5-preview gave no headers in 900 s on 12-19 02:00-02:37Z), one 1-token request
must get response headers within PREFLIGHT_S; silence skips that turn and counts one failure on that key (NO-ONE-HIT), any
HTTP answer runs the turn as before."""
import http.server
import inspect
import os
import sys
import threading
import time

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'burst'))
import supervisor as S  # noqa: E402


@pytest.fixture()
def door():
    stop = threading.Event()
    seen = []

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            seen.append((self.path, self.headers.get('Authorization'), self.rfile.read(int(self.headers.get('Content-Length') or 0))))
            if self.path.startswith('/silent/'):
                stop.wait(5)
                return
            self.send_response(429 if self.path.startswith('/busy/') else 200)
            self.end_headers()
            self.wfile.write(b'data: {}\n\n')

    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield 'http://127.0.0.1:%d' % srv.server_address[1], seen
    stop.set()
    srv.shutdown()
    srv.server_close()


def test_a_silent_door_is_skipped_within_the_preflight_wait(door):
    base, seen = door
    t0 = time.time()
    assert S.preflight('nvidia', 'moonshotai/kimi-k3.1-pro', 'key-x', timeout=1, base=base + '/silent') is False
    assert time.time() - t0 < 4
    path, auth, body = seen[0]
    assert path == '/silent/chat/completions' and auth == 'Bearer key-x'
    assert b'"max_tokens": 1' in body and b'"stream": true' in body and b'kimi-k3.1-pro' in body


def test_an_answering_door_runs_its_turn_even_when_busy(door):
    base, _ = door
    assert S.preflight('nvidia', 'm', 'k', timeout=1, base=base + '/ok') is True
    assert S.preflight('nvidia', 'm', 'k', timeout=1, base=base + '/busy') is True   # a 429 is an answer: RUNNER-STRONG retries it


def test_a_door_with_no_preflight_sends_nothing(door):
    base, seen = door
    for prov in S.DOORS:
        if prov not in S.PREFLIGHT_S:
            assert S.preflight(prov, 'm', 'k', base=base + '/silent') is True
    assert seen == []


def test_the_preflight_wait_is_shorter_than_the_header_cut():
    assert 0 < S.PREFLIGHT_S['nvidia'] * 1000 < S.HEADER_MS['nvidia']


def test_run_row_asks_the_preflight_before_it_writes_a_door_config_and_counts_silence_as_one_failure():
    src = inspect.getsource(S.run_row)
    loop = src.index('walk_doors(entries, offset, slow)')
    pf = src.index('preflight(prov, mname, key)', loop)
    assert pf < src.index('oc_config(prov, mname)', loop)
    block = src[pf:src.index('continue', pf)]
    assert 'cool(full, i, 125)' in block and 'tried.append' in block


def test_no_one_hit_one_silent_preflight_holds_nothing_and_three_hold_one_key():
    S.COOL.clear()
    S.FAILS.clear()
    S.cool('nvidia/moonshotai/kimi-k3.1-pro', 0, 125)
    assert S.COOL == {}
    S.cool('nvidia/moonshotai/kimi-k3.1-pro', 0, 125)
    S.cool('nvidia/moonshotai/kimi-k3.1-pro', 0, 125)
    assert list(S.COOL) == [('nvidia/moonshotai/kimi-k3.1-pro', 0)]
    assert S.COOL[('nvidia/moonshotai/kimi-k3.1-pro', 0)] - time.time() <= S.STREAK_COOL_S
    S.COOL.clear()
    S.FAILS.clear()
