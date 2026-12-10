#!/usr/bin/env python3
"""turn_check.py - the empty-turn check of ENGINE-FIX-2 (site's DOCTOR brief, 11-03), read from the hub's event spine.

A seat's turn is its 'working' event followed by its next 'idle' event in the same room. A turn is EMPTY when it lasted under
30 s and the room's list of cards left ("its turn ended; left: ...") is the same as at the room's previous turn end. The check
passes when, over the window, no room has more than 30 % empty turns. A turn-end that names no list at all left an empty list,
so repeating it is empty too; a room is whatever stands between "room " and the next ":" (agents name it after themselves).
Reading nothing is not a pass: the check exits 2 with NO DATA, and the spine walk is bounded to PAGES pages.

    python tools/turn_check.py [--minutes 60] [--json]
    python tools/turn_check.py --selftest
"""
import json
import os
import re
import sys
import time
import datetime

CC = os.path.expanduser('~/B4L_work/cc_fallback')
SHORT_S = 30
MAX_SHARE = 0.30
PAGES = 40  # a read walks at most this many 200-event pages (the 4000-event window needs 20)
ROOM_RE = re.compile(r'room ([A-Za-z0-9_.\-]+):')
LEFT_RE = re.compile(r'left: (.*)$')
# PROVIDER-TABLES-3-adjacent row t_261127220902f76abb: WHICH STORE the gate reads, said in every verdict line.
# DECIDED: the hub's event spine - a turn becomes an event (its start and its end), not a state that the next write
# overwrites. Proved on live data 11-28 02:24Z: a presence post lands on the spine as an agent_status_changed event whose
# payload.current_task holds the exact turn-end text (event seq 460333: "room forge_store_test: its turn ended; left:
# PJ1, PJ2"). The presence ROSTER (/api/v2/registry) cannot be the store: one row per agent, one `task` + `task_age_s`,
# no history - and the cards under tools/agent_cards/cards/ are a snapshot of it, not a log.
STORE = "the hub's event spine (agent_status_changed, payload.current_task)"
QUERY = '/api/v2/events?since_seq=<seq>&limit=200, walked %d of at most %d pages from last_seq'
WALK = {'pages': 0}                                  # F3: the pages the last fetch() really read (never the cap)
PRESENCE_RECORD = os.path.expanduser('~/B4L/jobs/presence_writes.json')


def ts(s):
    return datetime.datetime.fromisoformat(str(s).replace('Z', '+00:00')).timestamp()


def turns(events):
    """{room: [(seconds, left_text, same_as_before)]} from events in seq order"""
    start, last_left, out = {}, {}, {}
    for e in events:
        p = e.get('payload') or {}
        task = str(p.get('current_task') or '')
        m = ROOM_RE.search(task)
        agent = p.get('agent') or e.get('source_agent')
        if not m or not agent:
            continue
        room = m.group(1)
        if p.get('to') == 'working' or p.get('state') == 'working':
            start[(room, agent)] = ts(e['ts'])
        elif p.get('to') == 'idle' and 'turn ended' in task:
            t0 = start.pop((room, agent), None)
            lm = LEFT_RE.search(task)
            left = lm.group(1).strip() if lm else ''
            if t0 is not None:
                out.setdefault(room, []).append((ts(e['ts']) - t0, left, room in last_left and last_left[room] == left))
            last_left[room] = left
    return out


def spine_stats(events):
    """what the walk actually held, so a read that measured nothing can NAME the reason it measured nothing (row
    t_261127220902f76abb): how many events, how many are the spine's status transitions, how many of those carry a
    current_task at all, and how many hold a turn-end. A zero here is a fact about the WRITERS, not about the rooms."""
    st = {'events': len(events), 'agent_status_changed': 0, 'with_current_task': 0, 'turn_ended': 0, 'rooms': 0}
    rooms = set()
    for e in events:
        if e.get('kind') != 'agent_status_changed':
            continue
        st['agent_status_changed'] += 1
        task = str((e.get('payload') or {}).get('current_task') or '')
        if task:
            st['with_current_task'] += 1
        if 'turn ended' in task:
            st['turn_ended'] += 1
            m = ROOM_RE.search(task)
            if m:
                rooms.add(m.group(1))
    st['rooms'] = len(rooms)
    return st


def presence_writes(path=None):
    """the writers' own LAST presence post - {at, agent, ok, why} - written by hermes_room_try._presence_record for both
    runners. It exists because presence() used to fail silently (measured: HTTP 401 from the token in cc.env), so the
    gate could see an empty spine and never the cause. A missing file is {}: no guess."""
    try:
        with open(path or PRESENCE_RECORD, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def judge(tr):
    rows, ok = {}, True
    for room, ts_ in sorted(tr.items()):
        empty = sum(1 for s, _l, same in ts_ if s < SHORT_S and same)
        share = empty / len(ts_) if ts_ else 0.0
        rows[room] = {'turns': len(ts_), 'empty': empty, 'share': round(share, 3)}
        ok = ok and share <= MAX_SHARE
    return ok, rows


def fetch(minutes):
    """the spine's events at or after now - minutes, in seq order; the walk is bounded (PAGES) and refuses a spine with no
    last_seq. F3 (row t_261128080332da339c, review of 3b9c3ec9): it also records the pages it REALLY walked in WALK, so the
    verdict can say "walked 1 of at most 40 pages" instead of claiming the cap: a short spine and a broken writer are the two
    states the counts exist to separate, and the cap alone cannot tell them apart."""
    sys.path.insert(0, CC)
    import cc
    WALK['pages'] = 0
    h = cc.Hub('engine')
    head = h.call('/api/v2/events?limit=1')
    if head.get('last_seq') is None:
        raise SystemExit('turn_check: the spine gave no last_seq - refusing to walk from seq 0')
    last = int(head['last_seq'])
    since, cut, got = max(0, last - 4000), time.time() - minutes * 60, []
    pages = 0
    while True:
        pages += 1
        WALK['pages'] = pages - 1                      # the pages that COMPLETED before this one
        if pages > PAGES:
            print('turn_check: stopped at the %d-page cap at seq %d - the window read is shorter than %g min' % (PAGES, since, minutes))
            return got
        d = h.call('/api/v2/events?since_seq=%d&limit=200' % since)
        ev = d.get('events') or []
        got += [e for e in ev if ts(e['ts']) >= cut]
        if len(ev) < 200:
            WALK['pages'] = pages                      # this page was read in full: it counts
            return got
        WALK['pages'] = pages
        since = ev[-1]['seq']


def selftest():
    def ev(seq, t, agent, to, task):
        return {'seq': seq, 'ts': '2026-11-03T19:%s:00Z' % t, 'payload': {'agent': agent, 'to': to, 'current_task': task}}

    def card(seq, t, agent, to, task):
        return {'seq': seq, 'ts': t, 'payload': {'agent': agent, 'to': to, 'current_task': task}}
    checks = []

    def chk(name, cond, got):
        checks.append(name)
        if not cond:
            raise AssertionError('FAILED %s -> %s' % (name, got))
    w = 'room room_r2_project: taking tasks'
    end = 'room room_r2_project: its turn ended; left: PJ1, PJ2'
    es = [ev(1, '00', 'a', 'working', w), ev(2, '01', 'a', 'idle', end),          # 60 s: first end, nothing to compare
          ev(3, '02', 'b', 'working', w), {'seq': 4, 'ts': '2026-11-03T19:02:10Z', 'payload': {'agent': 'b', 'to': 'idle', 'current_task': end}},
          ev(5, '03', 'c', 'working', 'room room_r0_project: taking tasks'),
          {'seq': 6, 'ts': '2026-11-03T19:03:10Z', 'payload': {'agent': 'c', 'to': 'idle', 'current_task': 'room room_r0_project: its turn ended'}}]
    tr = turns(es)
    chk('durations and the first-end pin', [round(s) for s, _l, _same in tr['room_r2_project']] == [60, 10] and [same for _s, _l, same in tr['room_r2_project']] == [False, True], tr)
    ok, rows = judge(tr)
    chk('the 50 % room fails, the 0 % room passes', not ok and rows['room_r2_project'] == {'turns': 2, 'empty': 1, 'share': 0.5} and rows['room_r0_project']['empty'] == 0, rows)
    chk('a short turn that changed the cards is not empty', judge({'r': [(10, 'x', False), (40, 'x', True), (5, 'y', True), (50, '', False)]}) == (True, {'r': {'turns': 4, 'empty': 1, 'share': 0.25}}), 'judge')
    # H1 (review t_261127003022375b4a): 43 % of the fleet names its room after the agent, not room_r<N>
    ag = [card(11, '2026-11-03T19:20:00Z', 'mika', 'working', 'room engine_bigpickle102: [D2] take a row'),
          card(12, '2026-11-03T19:20:03Z', 'mika', 'idle', 'room engine_bigpickle102: its turn ended; left: PJ1, PJ2'),
          card(13, '2026-11-03T19:20:10Z', 'mika', 'working', 'room engine_bigpickle102: [D2] take a row'),
          card(14, '2026-11-03T19:20:13Z', 'mika', 'idle', 'room engine_bigpickle102: its turn ended; left: PJ1, PJ2')]
    arows = judge(turns(ag))[1]
    chk('an agent-named room is measured', arows.get('engine_bigpickle102', {}).get('turns') == 2 and arows['engine_bigpickle102']['empty'] == 1, arows)
    # H2: a turn-end that writes no `left:` list can still be an empty turn
    nl = [card(21, '2026-11-03T19:30:00Z', 'no', 'working', 'room room_r9_project: [D2] take a row'),
          card(22, '2026-11-03T19:30:03Z', 'no', 'idle', 'room room_r9_project: its turn ended'),
          card(23, '2026-11-03T19:30:10Z', 'no', 'working', 'room room_r9_project: [D2] take a row'),
          card(24, '2026-11-03T19:30:13Z', 'no', 'idle', 'room room_r9_project: its turn ended')]
    nres = judge(turns(nl))
    chk('a repeated no-left list counts empty', nres[1]['room_r9_project']['empty'] == 1 and not nres[0], nres)
    # H3: a read that measured nothing is not a PASS
    import io
    import types
    _fetch, _out = globals()['fetch'], sys.stdout
    globals()['fetch'] = lambda minutes: []
    buf = io.StringIO()
    sys.stdout = buf
    try:
        code = main(['--minutes', '60', '--json'])
    finally:
        sys.stdout, globals()['fetch'] = _out, _fetch
    chk('a blind read exits 2 and says no_data', code == 2 and '"no_data": true' in buf.getvalue() and 'PASS' not in buf.getvalue(), (code, buf.getvalue()))

    # M1: the spine walk is bounded, and says so when it hits the cap
    class _Endless:
        def __init__(self, name):  # name: cc.Hub('engine') calls it positionally
            self.n = 0

        def call(self, url):
            if 'limit=1' in url:
                return {'last_seq': 10 ** 7}
            self.n += 1
            top = self.n * 200
            now = datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00', 'Z')
            return {'events': [{'seq': s, 'ts': now, 'payload': {}} for s in range(top - 199, top + 1)]}

    class _Cc(types.ModuleType):
        Hub = _Endless
    _saved, sys.modules['cc'] = sys.modules.get('cc'), _Cc('cc')
    buf2, sys.stdout = io.StringIO(), io.StringIO()
    sys.stdout = buf2
    try:
        got = fetch(1)
    finally:
        sys.stdout = _out
        if _saved is None:
            sys.modules.pop('cc', None)
        else:
            sys.modules['cc'] = _saved
    chk('the paged walk stops at the cap and reports it', len(got) == 200 * PAGES and 'cap' in buf2.getvalue(), (len(got), buf2.getvalue().strip()))

    # STORE (row t_261127220902f76abb): the gate reads the hub's event spine, and this pins it on a REAL captured event -
    # seq 460333, 2026-11-28T02:24:29.758Z, a live presence post by forge, verbatim and not invented. The same store carries
    # a turn's start and its end, so one working->idle pair in that shape is one measured turn, with its left list.
    real_end = {'seq': 460333, 'ts': '2026-11-28T02:24:29.758Z', 'kind': 'agent_status_changed',
                'payload': {'agent': 'forge', 'from': 'working', 'to': 'idle',
                            'current_task': 'room forge_store_test: its turn ended; left: PJ1, PJ2'}}
    real_start = {'seq': 460331, 'ts': '2026-11-28T02:23:59.758Z', 'kind': 'agent_status_changed',
                  'payload': {'agent': 'forge', 'from': 'idle', 'to': 'working',
                              'current_task': 'room forge_store_test: taking tasks'}}
    real = turns([real_start, real_end])
    chk('the store this gate reads is the spine: one live-captured event pair is one turn',
        real == {'forge_store_test': [(30.0, 'PJ1, PJ2', False)]}, real)
    rs = spine_stats([real_start, real_end])
    chk('the spine counts a real turn-end', rs == {'events': 2, 'agent_status_changed': 2, 'with_current_task': 2,
                                                  'turn_ended': 1, 'rooms': 1}, rs)
    # a spine full of events but with NO turn-end says so: the zero is the writers', and the line carries their own reason
    only_tasks = [{'seq': 1, 'ts': '2026-11-28T02:24:29Z', 'kind': 'task_status_changed',
                   'payload': {'id': 't_1', 'to': 'done'}}]
    chk('a spine without a turn-end counts 0 turn-ends, not a guess', spine_stats(only_tasks)['turn_ended'] == 0
        and spine_stats(only_tasks)['events'] == 1, spine_stats(only_tasks))
    _saved_rec = globals().get('PRESENCE_RECORD')
    import tempfile as _tf
    _rec = os.path.join(_tf.mkdtemp(prefix='pw_'), 'presence_writes.json')
    with open(_rec, 'w', encoding='utf-8') as _f:
        json.dump({'at': '2026-11-28T02:24:00Z', 'agent': 'forge', 'ok': False, 'why': 'HTTP 401 unauthorized'}, _f)
    globals()['PRESENCE_RECORD'] = _rec
    globals()['fetch'] = lambda minutes: only_tasks
    buf3, sys.stdout = io.StringIO(), io.StringIO()
    sys.stdout = buf3
    try:
        code2 = main(['--minutes', '60'])
    finally:
        sys.stdout, globals()['fetch'] = _out, _fetch
        globals()['PRESENCE_RECORD'] = _saved_rec
    line = buf3.getvalue().strip()
    chk('NO DATA names the store, the query, the counts and the writers\' own reason',
        code2 == 2 and 'store the hub' in line and 'since_seq' in line and 'agent_status_changed 0' in line
        and 'HTTP 401 unauthorized' in line and 'TURN CHECK PASS' not in line and 'TURN CHECK NO DATA' in line, (code2, line))
    chk('the presence record is read, never guessed', presence_writes(_rec).get('why') == 'HTTP 401 unauthorized'
        and presence_writes(os.path.join(_rec, 'nope.json')) == {}, presence_writes(_rec))
    # F2 (row t_261128080332da339c, review of 3b9c3ec9, its mutant M3): the read-error branch is the fail-closed path this
    # commit exists for - a dropped read must never exit like a PASS. The review survived `return 2` -> `return 0` here because
    # nothing raised where fetch() is; this does.
    def _boom(minutes):
        raise RuntimeError('cc.Down: the link dropped mid-walk')
    globals()['fetch'] = _boom
    buf4, sys.stdout = io.StringIO(), io.StringIO()
    sys.stdout = buf4
    try:
        code3 = main(['--minutes', '60', '--json'])
    finally:
        sys.stdout, globals()['fetch'] = _out, _fetch
    out3 = buf4.getvalue().strip()
    chk('a read that could not happen exits 2 with no_data and the read_error named, never a PASS',
        code3 == 2 and '"no_data": true' in out3 and '"read_error"' in out3 and '"ok": true' not in out3,
        (code3, out3[:200]))
    # F3 (same review): the verdict names the pages the walk REALLY read. The cap alone cannot separate "40 pages, all silent"
    # (the writers are broken) from "the spine is nearly empty" (the reader is pointed at the wrong place).
    def _one_page(minutes):
        WALK['pages'] = 1
        return only_tasks
    globals()['fetch'] = _one_page
    buf5, sys.stdout = io.StringIO(), io.StringIO()
    sys.stdout = buf5
    try:
        code4 = main(['--minutes', '60'])
    finally:
        sys.stdout, globals()['fetch'] = _out, _fetch
    line5 = [ln for ln in buf5.getvalue().splitlines() if 'NO DATA' in ln]
    chk('the NO DATA line reports the pages walked (1), not the 40-page cap',
        code4 == 2 and bool(line5) and 'walked 1 of at most %d pages' % PAGES in line5[0], (code4, line5[:1]))
    chk('the query text separates a short spine from a long one', (QUERY % (1, PAGES)) != (QUERY % (PAGES, PAGES))
        and 'walked 1 of at most' in (QUERY % (1, PAGES)), QUERY % (1, PAGES))
    print('TURN_CHECK SELFTEST: %d of %d' % (len(checks), len(checks)))
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    minutes = float(argv[argv.index('--minutes') + 1]) if '--minutes' in argv else 60.0
    WALK['pages'] = 0                                  # F3: a fetch that dies before its first page really walked nothing
    query = QUERY % (WALK['pages'], PAGES)
    try:
        ev = fetch(minutes)
        query = QUERY % (WALK['pages'], PAGES)         # F3: the pages the walk really read, not the cap
    except Exception as e:                                  # noqa: BLE001 (a refused or dropped read is NO DATA, never a PASS)
        # the link drops (measured 11-28 02:2xZ: cc.Down on a page of the walk). A read that could not happen names the
        # store, the query and the reason and fails closed - it never reaches the rooms, and it never pretends they passed.
        if '--json' in argv:
            print(json.dumps({'ok': False, 'no_data': True, 'minutes': minutes, 'store': STORE, 'query': query,
                              'read_error': '%s: %s' % (type(e).__name__, str(e)[:160]),
                              'presence_last_write': presence_writes(), 'rooms': {}}, indent=1))
        else:
            print('TURN CHECK NO DATA over %d min: store %s; query %s; the read itself failed (%s: %s); the writers\' '
                  'last presence post: %s - a read that could not happen is never a PASS' % (
                      minutes, STORE, query, type(e).__name__, str(e)[:120],
                      ('%s at %s by %s (%s)' % ('ok' if presence_writes().get('ok') else 'FAILED',
                                                presence_writes().get('at'), presence_writes().get('agent'),
                                                presence_writes().get('why') or 'no reason given'))
                      if presence_writes() else 'no record at %s' % PRESENCE_RECORD))
        return 2
    measured = turns(ev)
    ok, rows = judge(measured)
    turns_n = sum(len(v) for v in measured.values())
    stat = spine_stats(ev)
    writes = presence_writes()
    span = '%s..%s' % (ev[0].get('ts'), ev[-1].get('ts')) if ev else 'no event'
    if not turns_n:
        # a check that measured nothing has not checked anything: it fails closed (exit 2), never PASS - and it names the
        # store, the query, the counts and the writers' own last failure, so the reader is never left to guess
        if '--json' in argv:
            print(json.dumps({'ok': False, 'no_data': True, 'minutes': minutes, 'store': STORE, 'query': query,
                              'events': len(ev), 'read': span, 'spine': stat, 'presence_last_write': writes,
                              'rooms': {}}, indent=1))
        else:
            print('TURN CHECK NO DATA over %d min: store %s; query %s; read %d events (%s); of them agent_status_changed '
                  '%d, with a current_task %d, holding "turn ended" %d in %d room(s); the writers\' last presence post: %s '
                  '- a blind read is never a PASS' % (
                      minutes, STORE, query, len(ev), span, stat['agent_status_changed'], stat['with_current_task'],
                      stat['turn_ended'], stat['rooms'],
                      ('%s at %s by %s (%s)' % ('ok' if writes.get('ok') else 'FAILED', writes.get('at'), writes.get('agent'),
                                                writes.get('why') or 'no reason given')) if writes else
                      'no record at %s (the writers have not run, or ran before this reader existed)' % PRESENCE_RECORD))
        return 2
    if '--json' in argv:
        print(json.dumps({'ok': ok, 'minutes': minutes, 'store': STORE, 'query': query, 'events': len(ev), 'read': span,
                          'turn_ends': stat['turn_ended'], 'turns': turns_n, 'presence_last_write': writes,
                          'rooms': rows}, indent=1))
    else:
        for room, r in rows.items():
            print('%-18s turns %3d  empty %3d  (%4.0f %%)' % (room, r['turns'], r['empty'], 100 * r['share']))
        print('TURN CHECK %s over %d min (store %s: %d events, %d turn-ends, %d turns, %s): at most %d %% empty turns a room' % (
            'PASS' if ok else 'FAIL', minutes, STORE, len(ev), stat['turn_ended'], turns_n, span, 100 * MAX_SHARE))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
