"""DOOR-PREFLIGHT (engine 12-19, row t_2612190329122a38b6): before an agent turn on a door that queues requests without
answering (NVIDIA: kimi-k3.1-pro and step-5-preview gave no headers in 900 s on 12-19 02:00-02:37Z), one 1-token request
must get response headers within PREFLIGHT_S; silence skips that turn and counts one failure on that key (NO-ONE-HIT), any
HTTP answer runs the turn as before.

STATUS-PREFLIGHT (engine 12-19, row t_261219120258087f1b): a 429 to that request is the door's refusal: door_gate asks the same
door again like a quick busy turn (RUNNER-STRONG) and then refuses it with no turn started; OpenRouter gets the status read
only (STATUS_S), where silence still runs the turn."""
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


def test_an_answering_door_runs_its_turn_and_a_busy_one_is_its_refusal(door):
    base, _ = door
    assert S.preflight('nvidia', 'm', 'k', timeout=1, base=base + '/ok') is True
    assert S.preflight('nvidia', 'm', 'k', timeout=1, base=base + '/busy') == 'HTTP 429'   # STATUS-PREFLIGHT: no 10-min turn of 429s


def test_a_door_with_no_preflight_sends_nothing(door):
    base, seen = door
    for prov in S.DOORS:
        if prov not in S.PREFLIGHT_S and prov not in S.STATUS_S:
            assert S.preflight(prov, 'm', 'k', base=base + '/silent') is True
    assert seen == []


def test_a_status_only_door_sends_one_request_and_runs_its_turn_on_silence(door):
    base, seen = door
    assert 'openrouter' in S.STATUS_S and 'openrouter' not in S.PREFLIGHT_S
    assert S.preflight('openrouter', 'm', 'k', timeout=1, base=base + '/silent') is True
    assert len(seen) == 1


def test_a_busy_door_is_asked_again_then_refused_with_no_turn(door):
    base, seen = door
    heard = []
    got, took = S.door_gate('nvidia', 'm', 'k', say=lambda why, w, t: heard.append((why, w)), wait=lambda n: 0, timeout=1,
                            base=base + '/busy')
    assert got == 'HTTP 429' and len(heard) == S.RETRY_TRIES and len(seen) == S.RETRY_TRIES + 1 and took >= 1
    assert S.transient(1, got, 1) and S.refusal_words(got) == '429'


def test_a_per_day_refusal_rests_the_key_and_keeps_no_word_of_the_body():
    why = S.preflight_refusal(429, '{"error": {"message": "Rate limit exceeded: free-models-per-day", "org": "org-abc"}}')
    assert why == 'HTTP 429 rate_limit per-day' and S.day_spent(why) and not S.transient(1, why, 1)
    assert S.preflight_refusal(503, 'overloaded') == '' and S.preflight_refusal(404, 'not found') == ''


def test_the_preflight_wait_is_shorter_than_the_header_cut():
    assert 0 < S.PREFLIGHT_S['nvidia'] * 1000 < S.HEADER_MS['nvidia']


def test_run_row_asks_the_preflight_before_it_writes_a_door_config_and_counts_silence_as_one_failure():
    src = inspect.getsource(S.run_row)
    loop = src.index('walk_doors(entries, offset, slow)')
    pf = src.index('door_gate(prov, mname, key', loop)
    assert pf < src.index('oc_config(prov, mname)', loop) < src.index('run_agent(cmd', loop)
    silent = src.index('if pf is False', pf)
    block = src[silent:src.index('continue', silent)]
    assert 'cool(full, i, 125)' in block and 'tried.append' in block
    refused = src.index('isinstance(pf, str)', pf)
    block = src[refused:src.index('continue', refused)]
    assert 'cool(full, i, 1, nkeys' in block and 'tried.append' in block and 'run_agent' not in block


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
