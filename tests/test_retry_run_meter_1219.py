"""RETRY-RUN-METER (engine 12-19, row t_261219120258087f1b): run_agent records each refusal run that ended in a work event
(its seconds and retries) and the longest wait the provider asked for (a retry event's nextRetryAt), so the RETRY-LOOP cut is
set from measured recoveries, never guessed. 24 h to 12-19 09:44Z: 159 loop cuts, each >= 600 s of retries only."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'burst'))
import supervisor as S  # noqa: E402


def _script(lines, pause=0.3):
    body = '; '.join('print(%r, flush=True); time.sleep(%s)' % (ln, pause) for ln in lines)
    return [sys.executable, '-c', 'import time; ' + body]


def _retry(at_ms):
    return json.dumps({'type': 'retry', 'timestamp': int(time.time() * 1000), 'attempt': 1, 'nextRetryAt': at_ms,
                       'error': {'message': '429 Too Many Requests'}})


def test_a_retry_run_that_recovers_is_recorded_with_its_seconds_and_retries():
    soon = int(time.time() * 1000) + 1000
    work = json.dumps({'type': 'text', 'part': {'text': 'ok'}})
    stats = {}
    rc, out = S.run_agent(_script([work, _retry(soon), _retry(soon), work]), None, None, 60, stall=20, stats=stats)
    assert rc == 0, (rc, out)
    assert stats['retries'] == 2 and len(stats['recovered']) == 1, stats
    span, n = stats['recovered'][0]
    assert n == 2 and 0 <= span <= 5, stats


def test_the_longest_wait_the_provider_asked_is_kept():
    far = int(time.time() * 1000) + 900 * 1000                  # retry-after 900 s: past our 600 s loop cut
    stats = {}
    S.run_agent(_script([_retry(far)]), None, None, 60, stall=20, stats=stats)
    assert stats['retries'] == 1 and stats['recovered'] == [] and 890 <= stats['asked'] <= 900, stats


def test_an_iso_next_retry_and_no_retry_at_all():
    iso = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() + 120))
    stats = {}
    S.run_agent(_script([json.dumps({'type': 'retry', 'attempt': 2, 'nextRetryAt': iso, 'error': {}})]), None, None, 60,
                stall=20, stats=stats)
    assert 100 <= stats['asked'] <= 121, stats
    quiet = {}
    S.run_agent(_script([json.dumps({'type': 'text'})]), None, None, 60, stall=20, stats=quiet)
    assert quiet == {'retries': 0, 'recovered': [], 'asked': 0, 'gaps': []}, quiet


def test_run_row_logs_the_retry_runs_line():
    src = open(S.__file__, encoding='utf-8').read()
    assert 'RUN_STATS.last = None' in src and "getattr(RUN_STATS, 'last', None)" in src and "'retry runs:'" in src, \
        'run_row must read the turn\'s stats from RUN_STATS and log the retry runs line'


def test_run_agent_leaves_its_stats_for_the_seat_thread():
    S.RUN_STATS.last = None
    S.run_agent(_script([_retry(int(time.time() * 1000))]), None, None, 60, stall=20)
    assert S.RUN_STATS.last['retries'] == 1, S.RUN_STATS.last
