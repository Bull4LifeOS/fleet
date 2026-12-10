#!/usr/bin/env python
"""lead_clock.py - the lead's delegation clock (engine 11-16, LEAD-CLOCK).

The admin, 11-16: "AND YOU WAIT FOR JESUS ? GOD ? AGNELS?" - rows I handed off sat with no claim or no progress until the
admin shouted (site's enrol door, forge's spent context, lyra's routed rows). The lead card's rule 2: every hand-off has a
check time - 15 min to be claimed, 60 min to a READY or a note - and at the check the lead acts (wake, re-route, or do it).
This tool lists every open row the lead created that is past its check time, and every seat owing DMs by the hub's read
cursors, so the wake reads one list instead of remembering.

    python -X utf8 tools/lead_clock.py            the overdue list (plain lines)
    python -X utf8 tools/lead_clock.py --json     the same as JSON
    python -X utf8 tools/lead_clock.py --selftest planted rows, no hub

Reads only. Standard library plus the hub client.
"""
import json
import math
import re
import os
import sys
from datetime import datetime, timezone

CLAIM_S = 15 * 60          # a routed row must be claimed within 15 min
PROGRESS_S = 60 * 60       # a claimed row must show a note or a READY within 60 min
UNREAD_S = 10 * 60         # a DM unread this long means the seat is not hearing
LEAD = 'engine'
# BOARD-SMALL (engine 11-28, measured on the hub at 07:4xZ: the whole board is 70,797 rows, 72 pages, 49.9 s; on 11-26 this
# read alone ran past 280 s): the clock reads the open rows (4 calls, 101 rows, 1.8 s) and the rows done in the last
# DONE_WINDOW_S, which is all its readers use - overdue() and screen_backlog() open rows only, lead_queue's STUCK-SEATS
# (its fallback reader) a seat's last done row within DONE_S, 12 h.
OPEN_STATUSES = ('todo', 'claimed', 'running', 'blocked')
DONE_WINDOW_S = 24 * 3600


def ts(s):
    """an epoch from a hub timestamp: an ISO 'YYYY-MM-DDTHH:MM:SS...' string, or a number (0 is the epoch, a value - only
    None and an unparseable value are missing)"""
    if s is None or isinstance(s, bool):
        return None
    if isinstance(s, (int, float)):
        return float(s)
    try:
        return datetime.strptime(str(s)[:19], '%Y-%m-%dT%H:%M:%S').replace(tzinfo=timezone.utc).timestamp()
    except (TypeError, ValueError):
        return None


def overdue(tasks, now, lead=LEAD):
    """[(row id, kind, minutes, owner, title)] for the lead's open rows past their check time. kind: UNCLAIMED (todo
    past CLAIM_S since created) or STALLED (claimed/running, newest note older than PROGRESS_S)."""
    out = []
    for t in tasks or []:
        if t.get('created_by') != lead or t.get('status') not in ('todo', 'claimed', 'running'):
            continue
        # POOL-NOT-HANDOFF (engine 11-21): the lead's jobs mint study cards into the free lane's pool (2,000+ on 11-21),
        # and the card read 'overdue hand-offs 2062'. A pool card waits for whichever seat pulls it; a hand-off names a
        # seat or a seat's lane. Only those are counted.
        if t.get('lane') == 'free' and not t.get('assignee') and t.get('status') == 'todo':
            continue
        if is_screen_card(t):
            continue                              # SCREEN-QUEUE: a machine queue, counted by screen_backlog()
        notes = t.get('notes') or t.get('events') or []
        stamps = [ts(n.get('at')) for n in notes if isinstance(n, dict)]
        # a stamp of 0 (the epoch) is a VALUE: only None/unparseable fall through (AUDIT-FIX, row t_261203175949f374be)
        last = max([s for s in stamps if s is not None]
                   or [v for v in (ts(t.get('updated_at')), ts(t.get('created_at'))) if v is not None] or [now])
        made = ts(t.get('created_at'))
        made = now if made is None else made
        owner = t.get('assignee') or (t.get('claim') or {}).get('by') or t.get('lane') or '?'
        if t.get('status') == 'todo':
            if t.get('evidence'):
                continue                          # work is on the row: a todo with evidence waits for its closer, not a seat
            age = now - made
            if age > CLAIM_S:
                out.append((t['id'], 'UNCLAIMED', int(age // 60), owner, str(t.get('title', ''))[:90]))
        else:
            age = now - last
            if age > PROGRESS_S:
                out.append((t['id'], 'STALLED', int(age // 60), owner, str(t.get('title', ''))[:90]))
    return sorted(out, key=lambda r: -r[2])


SCREEN_RE = re.compile(r'RSI-CARD\s+SC\d+\s+Screen\s+LZ\d+')


def is_screen_card(t):
    """SCREEN-QUEUE (engine 11-21 18:4xZ, measured): loop_v2's Screen cards (lane free, assignee engine) are served one
    at a time by the screen_runner job on the GPU. They are a MACHINE queue, not a hand-off to a seat: 27 of the 34
    'overdue hand-offs' on 11-21 were Screen cards waiting 12-21 h for the card. screen_backlog() counts them.
    A missing or non-row card is not one (AUDIT-FIX, row t_261203175949f374be): it must not raise."""
    if not isinstance(t, dict):
        return False
    return t.get('lane') == 'free' and t.get('status') == 'todo' and bool(SCREEN_RE.search(str(t.get('title') or '')))


def screen_backlog(tasks, now):
    """(n, oldest hours) of the Screen cards waiting for the screen_runner job; a created_at of 0 is the epoch, not a
    missing stamp (AUDIT-FIX, row t_261203175949f374be)"""
    ages = []
    for t in tasks or []:
        if not is_screen_card(t):
            continue
        made = ts(t.get('created_at'))
        ages.append(now - (now if made is None else made))
    return len(ages), round(max(ages) / 3600.0, 1) if ages else 0.0


def deaf(regs, now, paused=()):
    """[(seat, unread, oldest minutes)] seats owing DMs past UNREAD_S by the hub's read cursors.

    A seat that cannot answer right now is NOT deaf (polaris 11-18, SCORECARD-FLAGS):
    - a STOPPED seat (registry state stopped/paused, or a SEAT-STOP hold) takes no turn at all,
    - a HELD waiter is mid-turn: its turn is running and the DM is queued for it, not ignored.
    Both are skipped here; dm_deaf is KEPT as the hub computes it - the card still reports the hub's
    own flag, it just does not ALSO count that seat in this list.
    `paused=None` is no pause list (AUDIT-FIX, row t_261203175949f374be): it must not raise.
    """
    out = []
    paused = paused or ()
    for name, r in (regs or {}).items():
        st = str(r.get('state') or r.get('status') or '').lower()
        if st in ('stopped', 'paused', 'seat-stop', 'seat_stop') or r.get('paused') or name in paused:
            continue                                  # PAUSED-NOT-IDLE (11-21): agent_modes.json's pauses count too
        w = r.get('waiter') or {}
        if isinstance(w, dict) and w.get('held'):
            continue
        n, oldest = r.get('unread_dm'), r.get('oldest_unread_s')
        if isinstance(n, int) and n > 0 and isinstance(oldest, (int, float)) and oldest > UNREAD_S:
            out.append((name, n, int(oldest // 60)))
    return sorted(out, key=lambda r: -r[2])


def sane_now(now):
    """a usable epoch for board_rows: None, a NaN/inf or a value datetime cannot hold falls back to the real clock (a
    clock read must never crash the lead's wake; AUDIT-FIX, row t_261203175949f374be)"""
    try:
        v = float(now) if now is not None else None
    except (TypeError, ValueError):
        v = None
    if v is None or not math.isfinite(v) or abs(v) > 2.5e10:     # datetime.fromtimestamp's own range ends ~year 2762
        v = datetime.now(timezone.utc).timestamp()
    return v


def board_rows(h, now=None):
    """BOARD-SMALL: the open rows, one status a call, and the rows done in the last DONE_WINDOW_S (the hub's `since`,
    an updated_at filter: a row done in the window was updated in it). Never the whole board."""
    now = sane_now(now)
    tasks = []
    for st in OPEN_STATUSES:
        tasks += h.all_tasks(status=st) or []
    since = datetime.fromtimestamp(now - DONE_WINDOW_S, timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    tasks += h.all_tasks(status='done', since=since) or []
    return tasks


def read_hub():
    sys.path.insert(0, os.path.expanduser('~/B4L_CommandCenter'))
    import cc  # the one hub client
    h = cc.Hub(LEAD)
    tasks = board_rows(h)
    regs = {}
    for r in (h.call('/api/v2/registry') or {}).get('agents') or []:
        rid = r.get('id') if isinstance(r, dict) else None
        if rid is not None and rid not in regs:      # AUDIT-FIX: the FIRST agent of a duplicate id wins, never replaced
            regs[rid] = r
    return tasks, regs


def selftest():
    now = ts('2026-11-16T22:00:00Z')
    rows = [
        {'id': 'r_new', 'created_by': 'engine', 'status': 'todo', 'created_at': '2026-11-16T21:55:00Z', 'title': 'fresh'},
        {'id': 'r_old', 'created_by': 'engine', 'status': 'todo', 'created_at': '2026-11-16T21:30:00Z', 'title': 'old todo'},
        {'id': 'r_run', 'created_by': 'engine', 'status': 'claimed', 'created_at': '2026-11-16T20:00:00Z',
         'claim': {'by': 'lyra'}, 'notes': [{'at': '2026-11-16T20:30:00Z'}], 'title': 'stalled'},
        {'id': 'r_ok', 'created_by': 'engine', 'status': 'claimed', 'created_at': '2026-11-16T20:00:00Z',
         'notes': [{'at': '2026-11-16T21:40:00Z'}], 'title': 'moving'},
        {'id': 'r_site', 'created_by': 'site', 'status': 'todo', 'created_at': '2026-11-16T20:00:00Z', 'title': 'not mine'},
        {'id': 'r_done', 'created_by': 'engine', 'status': 'done', 'created_at': '2026-11-16T10:00:00Z', 'title': 'closed'},
        {'id': 'r_ev', 'created_by': 'engine', 'status': 'todo', 'created_at': '2026-11-16T10:00:00Z', 'title': 'has proof',
         'evidence': [{'type': 'run', 'ref': 'x'}]},
        # plants for the survivors of FREE-MUTATE tools-lead-clock (vega): boundaries, max/min, sort
        {'id': 'r_two', 'created_by': 'engine', 'status': 'claimed', 'created_at': '2026-11-16T20:00:00Z',
         'notes': [{'at': '2026-11-16T20:30:00Z'}, {'at': '2026-11-16T21:40:00Z'}], 'title': 'two notes'},
        {'id': 'r_b15', 'created_by': 'engine', 'status': 'todo', 'created_at': '2026-11-16T21:45:00Z', 'title': 'exactly 15 min'},
        {'id': 'r_b60', 'created_by': 'engine', 'status': 'claimed', 'created_at': '2026-11-16T20:00:00Z',
         'notes': [{'at': '2026-11-16T21:00:00Z'}], 'title': 'note exactly 60 min ago'},
        {'id': 'r_b1530', 'created_by': 'engine', 'status': 'todo', 'created_at': '2026-11-16T21:44:30Z', 'title': '15 min 30 s'},
        # from FREE-REVIEW lead-clock-the-lead c0fd57f7 (altair): the running arm had no planted row either
        {'id': 'r_running', 'created_by': 'engine', 'status': 'running', 'created_at': '2026-11-16T20:00:00Z',
         'claim': {'by': 'antares'}, 'notes': [{'at': '2026-11-16T20:30:00Z'}], 'title': 'running, stalled'},
    ]
    got = overdue(rows, now)
    ids = [(r[0], r[1]) for r in got]
    checks = [
        ('a todo row past 15 min is UNCLAIMED', ('r_old', 'UNCLAIMED') in ids),
        ('a fresh todo row is not listed', all(i != 'r_new' for i, _ in ids)),
        ('a claimed row with no note for 90 min is STALLED, owner named', ('r_run', 'STALLED') in ids
         and [r for r in got if r[0] == 'r_run'][0][3] == 'lyra'),
        ('a claimed row with a note 20 min ago is not listed', all(i != 'r_ok' for i, _ in ids)),
        ("another lead's row and a done row are not listed", all(i not in ('r_site', 'r_done') for i, _ in ids)),
        ('a todo row that already carries evidence is not UNCLAIMED', all(i != 'r_ev' for i, _ in ids)),
        ('a seat owing a DM 15 min is deaf, one 5 min is not',
         deaf({'site': {'unread_dm': 2, 'oldest_unread_s': 900}, 'lyra': {'unread_dm': 1, 'oldest_unread_s': 300}}, now)
         == [('site', 2, 15)]),
        ('a claimed row uses its NEWEST note, not the oldest', all(i != 'r_two' for i, _ in ids)),
        ('a todo row created exactly 15 min ago is not yet UNCLAIMED', all(i != 'r_b15' for i, _ in ids)),
        ('a claimed row whose newest note is exactly 60 min ago is not STALLED', all(i != 'r_b60' for i, _ in ids)),
        ('a seat with no unread DM is not deaf', deaf({'zero': {'unread_dm': 0, 'oldest_unread_s': 900}}, now) == []),
        ('a DM read exactly at UNREAD_S is not deaf', deaf({'edge': {'unread_dm': 1, 'oldest_unread_s': 600}}, now) == []),
        ('deaf seats are sorted by minutes descending',
         deaf({'a': {'unread_dm': 1, 'oldest_unread_s': 700}, 'b': {'unread_dm': 3, 'oldest_unread_s': 1800}}, now)
         == [('b', 3, 30), ('a', 1, 11)]),
        ('overdue rows are sorted by minutes descending', [r[2] for r in got] == sorted([r[2] for r in got], reverse=True)),
        ('a todo row created 15 min 30 s ago is UNCLAIMED', ('r_b1530', 'UNCLAIMED') in ids),
        ('a running row past 60 min with no fresh note is STALLED', ('r_running', 'STALLED') in ids),
        # SCORECARD-FLAGS (polaris 11-18): a seat that cannot answer is not deaf
        ('a stopped seat with unread DMs is not deaf',
         deaf({'paused_seat': {'unread_dm': 2, 'oldest_unread_s': 900, 'state': 'stopped'}}, now) == []),
        ('a seat whose waiter is held is mid-turn, not deaf',
         deaf({'busy': {'unread_dm': 2, 'oldest_unread_s': 900, 'waiter': {'held': True}}}, now) == []),
        ('a seat with an UNHELD waiter is still deaf',
         deaf({'slow': {'unread_dm': 1, 'oldest_unread_s': 900, 'waiter': {'held': False}}}, now) == [('slow', 1, 15)]),
        ('dm_deaf stays as the hub computes it, stopped or not',
         deaf({'x': {'unread_dm': 1, 'oldest_unread_s': 900, 'state': 'stopped', 'dm_deaf': True}}, now) == []),
        # PAUSED-NOT-IDLE / POOL-NOT-HANDOFF (engine 11-21)
        ('a seat paused in agent_modes is not deaf',
         deaf({'router1': {'unread_dm': 3, 'oldest_unread_s': 9000}}, now, paused={'router1'}) == []
         and deaf({'router1': {'unread_dm': 3, 'oldest_unread_s': 9000}}, now) == [('router1', 3, 150)]),
        ('a pool card in the free lane is no hand-off; one that names a seat still is',
         [r[0] for r in overdue([{'id': 'pool', 'created_by': LEAD, 'status': 'todo', 'lane': 'free',
                                  'created_at': '2026-11-16T10:00:00Z'},
                                 {'id': 'named', 'created_by': LEAD, 'status': 'todo', 'lane': 'free',
                                  'assignee': 'phone_s23', 'created_at': '2026-11-16T10:00:00Z'}], now)] == ['named']),
        # SCREEN-QUEUE (engine 11-21): a Screen card waiting for the GPU is the screen backlog, never an overdue hand-off
        ('a Screen card waiting for the GPU is backlog, not an overdue hand-off; a TEXT card named to a seat still is',
         [r[0] for r in overdue([{'id': 'scr', 'created_by': LEAD, 'status': 'todo', 'lane': 'free', 'assignee': 'engine',
                                  'title': '[D3] RSI-CARD SC003786 Screen LZ810216: ladder-screen the landed layer',
                                  'created_at': '2026-11-16T10:00:00Z'},
                                 {'id': 'txt', 'created_by': LEAD, 'status': 'todo', 'lane': 'free', 'assignee': 'phone_s23',
                                  'title': '[D3] RSI-CARD LZ003988 [TEXT] Build RS000448 method 4 as a layer',
                                  'created_at': '2026-11-16T10:00:00Z'}], now)] == ['txt']
         and screen_backlog([{'status': 'todo', 'lane': 'free', 'created_at': '2026-11-16T10:00:00Z',
                              'title': '[D3] RSI-CARD SC003786 Screen LZ810216: x'}], now)[0] == 1),
    ]

    # BOARD-SMALL plant (red on b553d208: read_hub paged the whole board, 72 pages, with no status and no since)
    class _Hub:
        def __init__(self):
            self.asked = []

        def all_tasks(self, **f):
            self.asked.append(f)
            return [{'id': 'x_%s' % f.get('status'), 'status': f.get('status') or 'done'}]
    _h = _Hub()
    _got = board_rows(_h, now)
    checks.append(('BOARD-SMALL: the board read is the open statuses one a call, plus done rows by since; never the whole board',
                   all(f.get('status') for f in _h.asked)
                   and sorted(f['status'] for f in _h.asked) == sorted(OPEN_STATUSES + ('done',))
                   and [f.get('since') for f in _h.asked if f['status'] == 'done'] == ['2026-11-15T22:00:00Z']
                   and not [f for f in _h.asked if f['status'] != 'done' and f.get('since')] and len(_got) == 5))
    bad = [w for w, ok in checks if not ok]
    for w, ok in checks:
        print(('ok   ' if ok else 'FAIL ') + w)
    print('LEAD CLOCK SELFTEST: %d of %d' % (len(checks) - len(bad), len(checks)))
    return 1 if bad else 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    now = datetime.now(timezone.utc).timestamp()
    tasks, regs = read_hub()
    rows, seats = overdue(tasks, now), deaf(regs, now)
    if '--json' in argv:
        print(json.dumps({'overdue': rows, 'deaf': seats}))
        return 0
    sb_n, sb_h = screen_backlog(tasks, now)
    print('LEAD CLOCK %s: %d overdue hand-offs, %d deaf seats | screen backlog %d cards, oldest %.1f h (a GPU queue)' % (
        datetime.now(timezone.utc).strftime('%H:%MZ'), len(rows), len(seats), sb_n, sb_h))
    for rid, kind, mins, owner, title in rows:
        print('  %-9s %4d min  %-12s %s  %s' % (kind, mins, owner, rid, title))
    for name, n, mins in seats:
        print('  DEAF      %4d min  %-12s %d unread' % (mins, name, n))
    # PAUSE-LEDGER (engine 11-20, R3): the burn's pauses outlived the burn by a day; every wake now sees the ones with no
    # end or past it (tools/pause_ledger.py lists them)
    try:
        import pause_ledger as PL
        flagged, lines = PL.report(PL.pauses())
        print('PAUSES: %d flagged (NO-END or DUE) - python -X utf8 -B tools/pause_ledger.py' % flagged)
    except Exception as e:                           # noqa: BLE001 (the clock still prints)
        print('PAUSES: not readable (%s)' % str(e)[:80])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
