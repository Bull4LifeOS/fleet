"""room_state.py - a room's window state from the HUB first, GitHub only to dispatch.

HUB-READS (engine 11-13): "every tool that asks GitHub for a room's state reads the hub's room-r<N> table
first; GitHub is asked only to dispatch a window and, at most once per 10 min, to confirm a room the hub
has not heard from in 10 min."

The runners already post that table (`room_runner.py`), and it carries what the tools used to buy from
GitHub: `state` ('running'/'done'/'ended'), the `run` id, `at` (when the runner last wrote it), the
`agents` seats and the `queue`. So a fresh table answers the question for free.

Measured, 19:47Z: the fleet spend was ~2,600 core calls an hour, and the box's own biggest line was one
controller asking `gh run view` per run in a spin. The readers that still ask GitHub for room state are
fleet_ctl.window_gh, the orchestrator's run states and the live feeds - all of them can ask this module.

    python -X utf8 -B tools/room_state.py --selftest      # the rules, on planted tables, no hub
"""
import calendar
import os
import sys
import time

GH_CONFIRM_S = 600      # 10 min: after this a room's own table is old enough that one GitHub confirm is owed
SAMPLE_ROOMS = 16       # the rooms the fleet starts (r0-r11 in use; the read stops at the first gap twice)


def _utc(ts):
    try:
        return calendar.timegm(time.strptime(str(ts)[:19], '%Y-%m-%dT%H:%M:%S'))
    except (TypeError, ValueError):
        return 0


def table(room, read=None):
    """a room's hub table, or {} - `room` is 'r3' or 3, `read` is a {name: table} reader (fleet_queue.cc_read by default)"""
    name = str(room) if str(room).startswith('room-') else 'room-r%s' % str(room).lstrip('r')
    if read is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        try:
            import fleet_queue as Q
            read = Q.cc_read
        except Exception:                                   # noqa: BLE001 (no reader is no claim)
            return {}
    try:
        d = read(name) or {}
    except Exception:                                       # noqa: BLE001
        return {}
    return d if isinstance(d, dict) else {}


def fresh(d, now=None, ttl=GH_CONFIRM_S):
    """does this table's own `at` stamp say the runner wrote it inside the confirm window?"""
    at = _utc((d or {}).get('at'))
    return bool(at) and (time.time() if now is None else now) - at <= ttl


def state_of(d):
    """the room's window state as the runner reports it ('running', 'done', 'ended'), '' when the table says nothing"""
    return str((d or {}).get('state') or '')


def run_of(d):
    """the room's GitHub run id, '' when the table does not carry one"""
    r = (d or {}).get('run')
    return str(r) if r else ''


def seats_of(d):
    """the number of seats the room's table reports (its agents' count), 0 when it says nothing"""
    a = (d or {}).get('agents')
    return len(a) if isinstance(a, list) else 0


ROOM_READ_S = 5         # one room's table is a cheap GET: a hub silent this long has no table for that room, not a slow one
ROOM_READ_WORKERS = 16


def rooms(runners, read=None):
    """{runner: table} for the runners asked - {} when a room has none. Without a reader the tables are read SIDE BY SIDE,
    one try of ROOM_READ_S each (HUB-READS-BOUND): 12 rooms in a row, each 3 tries of a 30 s timeout, held fleet_ctl's
    window past 200 s when the hub did not answer - work that only decides whether GitHub is owed a confirm."""
    names = [str(r) for r in (runners or [])]
    if read is not None:
        return {n: table(n, read) for n in names}
    if not names:
        return {}
    try:
        from concurrent.futures import ThreadPoolExecutor
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import fleet_queue as Q

        def one(n):
            return table(n, lambda name: Q.cc_read(name, tries=1, timeout=ROOM_READ_S))

        with ThreadPoolExecutor(max_workers=min(ROOM_READ_WORKERS, len(names))) as ex:
            got = list(ex.map(one, names))
    except Exception:                                   # noqa: BLE001 (a room nobody read is no claim about it)
        got = [{} for _ in names]
    return dict(zip(names, got))


def needs_confirm(tables, now=None, ttl=GH_CONFIRM_S):
    """the runners whose table is missing or older than the confirm window: those, and only those, cost a GitHub call

    A room whose table is fresh answers everything the fleet asks it (state, run id, seats), so asking GitHub about
    it is a call bought for nothing - that is exactly the spend HUB-READS is about."""
    return sorted([r for r, d in (tables or {}).items() if not fresh(d, now, ttl)],
                  key=lambda x: (len(x), x))


def runs_from_tables(tables):
    """[{databaseId, status, displayTitle}] in fleet_ctl.gh_runs' shape, from the tables alone (no GitHub call)

    Only rooms with a fresh table and a run id can answer this way; a caller that needs a room with a stale table
    gets its answer from needs_confirm() and one `gh run list`, not from a guess."""
    out = []
    for r, d in (tables or {}).items():
        rid, st = run_of(d), state_of(d)
        if rid and st:
            out.append({'databaseId': rid, 'status': st,
                        'displayTitle': 'room %s (%s seats)' % (r, seats_of(d)),
                        'workflowName': 'agentfleet.yml'})
    return out


def selftest():
    checks = []

    def t(ok, what):
        checks.append(bool(ok))
        print(('%s %s' % ('ok  ' if ok else 'FAIL', what)))

    now = 1794612345.0
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 30))
    old = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 3600))
    tabs = {'0': {'state': 'running', 'run': 42, 'at': stamp, 'agents': [{'a': 1}, {'a': 2}]},
            '1': {'state': 'done', 'run': 41, 'at': old},
            '2': {}}
    t(fresh(tabs['0'], now) and not fresh(tabs['1'], now) and not fresh(tabs['2'], now),
      'a table is fresh inside the confirm window and stale outside it, and an empty table is never fresh')
    t(needs_confirm(tabs, now) == ['1', '2'], 'only the stale and the empty rooms need a GitHub confirm')
    got = runs_from_tables(tabs)
    t(len(got) == 2 and got[0]['databaseId'] == '42' and got[0]['status'] == 'running',
      'a fresh table answers a run list on its own: id and status, no GitHub call')
    t(state_of(tabs['1']) == 'done' and run_of(tabs['2']) == '' and seats_of(tabs['0']) == 2,
      'state, run id and seat count read straight from the table')
    t(rooms(['0', '1'], read=lambda n: tabs.get(n.split('-')[-1].lstrip('r')) or {}) == {'0': tabs['0'], '1': tabs['1']},
      'rooms() reads one table a runner and keeps the runner as the key')
    t(table(3, read=lambda n: {'state': 'running'} if n == 'room-r3' else {}) == {'state': 'running'},
      'a bare runner number is read as room-r<N>')
    t(table('room-r5', read=lambda n: {}) == {}, 'a missing table is {}, not an exception')
    print('%d checks, %d failed' % (len(checks), len(checks) - sum(checks)))
    return 0 if all(checks) else 1


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    print(__doc__)
