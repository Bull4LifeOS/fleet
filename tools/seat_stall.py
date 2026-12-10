#!/usr/bin/env python3
"""seat_stall.py - spot an agent seat that works but gets nothing done, from its call trace only (engine, 2026-10-30; free-fleet study SI000036).

The room tables carry per seat `calls_45x`: [epoch, seconds, ok, tokens, tool] for the last calls. A seat that loops repeats the same
tool with the same prompt size; a seat that hangs makes no call for a long time while its state says `working`. The verdicts come from the
trace alone, so they arrive within minutes, not after 15 judged tasks.

    LOOP   at least 6 of the last 8 calls are the same (tool, tokens) pair, or the last 5 calls repeat one pair (SI000036 methods 1 and 3)
    HANG   the seat is `working` and its last call is older than HANG_S (method 6)
    SLOW   the last 4 calls took more than 10 minutes each (an upstream that answers but crawls)

    python tools/seat_stall.py            every runner's seats, the flagged ones with their kind
    python tools/seat_stall.py --selftest

Advice only: nothing here stops a seat. The leader deck shows the count; leader_deck.recycle_starved restarts a whole starved window.
"""
import collections
import sys
import time

HANG_S = 20 * 60
SLOW_S = 600
LOOP_WINDOW, LOOP_SAME, LOOP_TAIL = 8, 6, 5


def verdict(trace, state, now=None):
    """'LOOP', 'HANG', 'SLOW' or None for one seat: `trace` is calls_45x (oldest first)"""
    now = now if now is not None else time.time()
    calls = [c for c in (trace or []) if isinstance(c, (list, tuple)) and len(c) >= 5]
    if state == 'working' and (not calls or now - float(calls[-1][0]) > HANG_S):
        return 'HANG' if calls else None
    if len(calls) >= LOOP_SAME:
        last = calls[-LOOP_WINDOW:]
        pairs = [(c[4], c[3]) for c in last]
        top, n = collections.Counter(pairs).most_common(1)[0]
        tail = pairs[-LOOP_TAIL:]
        if n >= LOOP_SAME or (len(tail) == LOOP_TAIL and len(set(tail)) == 1 and len(calls) >= LOOP_TAIL + 1):
            return 'LOOP'
    if len(calls) >= 4 and all(float(c[1]) > SLOW_S for c in calls[-4:]):
        return 'SLOW'
    return None


def scan(tables, now=None):
    """tables: {runner: room table} -> [(runner, agent, model, verdict)]"""
    out = []
    for r, t in sorted((tables or {}).items()):
        for a in (t or {}).get('agents', []):
            v = verdict(a.get('calls_45x'), a.get('state'), now)
            if v:
                out.append((r, a.get('agent'), a.get('model'), v))
    return out


def selftest():
    t0 = 1_000_000.0
    c = lambda i, secs=5.0, tokens=330, tool='screen_layer': [t0 + i * 60, secs, True, tokens, tool]
    # the r7 seat of 10-30 05:00Z: five screen_layer calls of one size in a row, three of them over 40 s, then the program stopped it
    loop = [[t0, 0.01, True, 2, 'next_task'], [t0 + 6, 0.0, True, 44, 'read'], [t0 + 12, 0.0, True, 44, 'read'], c(9, 2.2, 155), c(10, 41.4), c(11, 39.5), c(12, 59.1), c(13, 661.4), c(14, 0.0)]
    assert verdict(loop, 'working', t0 + 15 * 60) == 'LOOP', verdict(loop, 'working', t0 + 15 * 60)
    ok = [c(i, 5, 100 + i, 'read' if i % 2 else 'write') for i in range(10)]
    assert verdict(ok, 'working', t0 + 10 * 60) is None
    assert verdict(ok, 'working', t0 + 10 * 60 + HANG_S + 100) == 'HANG' and verdict(ok, 'waiting', t0 + 99999) is None
    slow = [c(i, 700, 100 + i, 'a%d' % i) for i in range(6)]
    assert verdict(slow, 'working', t0 + 5 * 60) == 'SLOW'
    assert verdict([], 'working', t0) is None and verdict(None, 'waiting', t0) is None
    short = [c(i) for i in range(3)]
    assert verdict(short, 'working', t0 + 180) is None           # three alike calls are no loop
    tabs = {'7': {'agents': [{'agent': 'x', 'model': 'm', 'state': 'working', 'calls_45x': loop}, {'agent': 'y', 'state': 'working', 'calls_45x': ok}]}}
    assert scan(tabs, t0 + 15 * 60) == [('7', 'x', 'm', 'LOOP')]
    print('SEAT_STALL SELFTEST: 7 of 7')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fleet_queue as Q
    tables = {str(r): Q.cc_read('room-r%d' % r) or {} for r in range(10)}
    hits = scan(tables)
    seats = sum(len(t.get('agents', [])) for t in tables.values())
    print('seats %d, flagged %d' % (seats, len(hits)))
    for r, a, m, v in hits:
        print('  r%s %-18s %-40s %s' % (r, a, str(m)[:40], v))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
