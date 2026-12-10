#!/usr/bin/env python3
"""round.py - ROUND-END: the free fleet's round ends when its cards run out, and that is a TRIGGER (engine, 11-18).

The admin 11-18 23:4xZ: the round's end "should trigger only when the free fleet is out of test so you and fourse could
grill each other and optimize and improve the loop before sending new 2000 tasks". Before this, engine treated the end of
2,000 rows as something to wait for, and the feeds refilled the lane for ever, so a round never ended at all.

A round: engine and forge each post up to QUOTA free-lane rows (counted from the board: lane free, created_by the
feed's author, created at or after the round's start). While the round is OPEN a feed may post only its room
(`room(feed, rows)`). When fewer than LOW of the round's rows are still open (todo, claimed, running) and no round row
was made for QUIET_MIN minutes, `watch` flips the round to GRILL and sends ONE DM to engine and forge: read the funnel
once, grill each other, change the loop. `next --why` opens the next round.

GRILL-NEVER-WAITS (engine 11-19 02:3xZ, measured): round 1 went to GRILL at 02:12:08Z with the feeds' room at 0, and
the phones sat with no card for 17 minutes while engine waited on forge's grill answer. The admin: "free fleet got
broken stuck in waitting waiting nothing moving". So the grill runs BESIDE the fleet, never in front of it: in GRILL
each feed keeps GRILL_FLOOR rows of room (counted from grill_at), and `watch` opens the next round by itself when the
grill is GRILL_MAX_MIN old, carrying the last round's why.

    python tools/round.py                 the round's state and counts (read-only)
    python tools/round.py watch           the job: flip OPEN -> GRILL and DM once when the round's cards ran out
    python tools/round.py next --why "<the change the grill made>"
    python tools/round.py --selftest
"""
import calendar
import datetime as _dt
import json
import math
import os
import sys
import time

HOME = os.path.expanduser('~')
STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'round.json')
QUOTA = {'engine': 1000, 'forge': 1000}
LOW = 20                   # the round's open rows under this: the fleet is out of cards
QUIET_MIN = 15             # and no round row made for this long: the feeds have stopped
OPEN_STATUSES = ('todo', 'claimed', 'running')
DONE_SINCE_S = 7 * 86400   # BOARD-SMALL: the hub read's done window, the same as board_snapshot.KEEP_CLOSED_S
GRILL_FLOOR = 150          # rows a feed may still post during the grill: the phones never run dry (the least)
GRILL_FLOOR_MAX = 600      # GRILL-FLOOR-RATE: the most, whatever the pace (a burst never mints without bound)
GRILL_MAX_MIN = 30         # the grill's clock: watch opens the next round by itself after this
STALL_MIN = 15             # PHONE-STALL: phone cards open and no phone took or answered one for this long
STALL_DM_EVERY_MIN = 30    # one alarm per this many minutes, never a stream
FIRST = {'round': 1, 'started': '2026-11-18T21:50:00Z', 'state': 'open',
         'why': 'round 1: engine e1000 feed + FORGE-1000 (t_261118204024a5ebb2)'}


def now_iso(t=None):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() if t is None else t))


def _instant(s):
    """a timestamp as epoch seconds, tolerating datetime objects and offsets ('...+00:00'); None when unreadable"""
    if s is None:
        return None
    if isinstance(s, (int, float)):
        try:
            f = float(s)
        except (OverflowError, ValueError):
            return None   # '10**400' and the like are not readable instants
        return f if math.isfinite(f) else None   # inf/nan raise neither error: they are not instants either
    if isinstance(s, _dt.datetime):
        dt = s
        if dt.tzinfo:
            return dt.timestamp()
        # a naive instant keeps its microseconds: utctimetuple() drops them, so
        # 00:00:00.100000 and 00:00:00.900000 would compare equal otherwise
        return float(calendar.timegm(dt.utctimetuple())) + dt.microsecond / 1_000_000
    t = str(s).strip()
    if not t:
        return None
    try:
        dt = _dt.datetime.fromisoformat(t.replace('Z', '+00:00'))   # handles offsets and Z
        if dt.tzinfo:
            return dt.timestamp()
        return float(calendar.timegm(dt.utctimetuple())) + dt.microsecond / 1_000_000
    except Exception:
        pass
    try:
        head = t[:19]
        if len(t) > 19 and t[19:].strip():
            return None          # '2026-01-02T00:00:00+garbage' is not a timestamp
        return float(calendar.timegm(time.strptime(head, '%Y-%m-%dT%H:%M:%S')))
    except (ValueError, TypeError):
        return None


def _newest(rows, key='created_at'):
    """the newest value of `key` by INSTANT (AUDIT-FIX(t_261206210514a3c0e5) 3): a negative-offset timestamp
    ('...-05:00') sorts before an earlier UTC one as a string, so the max is by parsed instant, not by text."""
    vals = [str(r.get(key) or '') for r in rows or []]
    if not vals:
        return ''
    return max(vals, key=lambda s: _instant(s) if _instant(s) is not None else float('-inf'))


def _ge(a, b):
    """a >= b as instants; an unreadable b is no lower bound (True), an unreadable a never passes"""
    ta, tb = _instant(a), _instant(b)
    # AUDIT-UNREADABLE-A (row t_26120423014622b93c, finding 10): the docstring says an unreadable a NEVER passes, but
    # the unreadable-b branch came first, so an unreadable b made an unreadable a PASS. a is checked first.
    if ta is None:
        return False
    if tb is None:
        return True
    return ta >= tb


def _nonneg_int(v):
    """a non-negative integer or None for anything not a finite, non-negative number (NaN/inf/negative/garbage -> None)"""
    # AUDIT-FIX(t_261206210514a3c0e5) 2: a huge finite int (10**100) is a real non-negative integer - float(v)
    # overflows on it, so an int input is returned as itself (it is already an int).
    if isinstance(v, int):
        return v if v >= 0 else None
    try:
        f = float(v)
    except (TypeError, ValueError, OverflowError):     # AUDIT-OVERFLOW (finding 11): float(10**1000) raises OverflowError
        return None
    if f != f or f in (float('inf'), float('-inf')) or f < 0:
        return None
    return int(f)


def _intish(v):
    """an int for anything numeric, 0 for NaN/inf/garbage/missing - never raises"""
    # AUDIT-FIX(t_261206210514a3c0e5) 6: a huge int (10**400) overflowed float(v); an int is already an int.
    if isinstance(v, int):
        return v
    try:
        f = float(v) if v is not None else 0.0
    except (TypeError, ValueError, OverflowError):
        return 0
    if f != f or f in (float('inf'), float('-inf')):
        return 0
    return int(f)


def _round_no(v):
    """the round number: the stored value as an int; 1 when missing/NaN/inf (never 0-masked-to-1, an honest 0 stays 0)"""
    try:
        f = float(v)
    except (TypeError, ValueError, OverflowError):   # float(10**400) overflows: a huge stored round is no round number
        return 1
    if f != f or f in (float('inf'), float('-inf')):
        return 1
    return int(f)


_LAST_GOOD = {}


def read(path=None):
    """the round's state. AUDIT-M13 (forge 11-21, row t_2611201559485e29c6): a MISSING round.json is genesis and answers round 1, but a
    file that EXISTS and cannot be read in this instant - a Windows lock (PermissionError/OSError while another process replaces it) or a
    malformed/half-written body (ValueError) - fell into the same branch and answered round 1 too, sending the whole fleet back a round on a
    transient fault. The two cases are split now: a read fault is retried briefly (a lock is momentary); if it still fails the answer is the
    LAST GOOD state this process read, carrying 'unreadable' with the fault - and round 1 only when the file is not there at all. A caller
    that re-reads and re-writes sees 'unreadable' in the dict, so it can refuse to act on a state it could not read."""
    p = path or STATE
    last = None
    for attempt in range(3):
        try:
            st = json.load(open(p, encoding='utf-8'))
            _LAST_GOOD[p] = st
            return st
        except FileNotFoundError:
            return dict(FIRST)                                  # genesis, not a fault
        except (OSError, ValueError) as e:                      # a lock or a malformed body: NOT genesis
            last = e
            time.sleep(0.05 * (attempt + 1))
    why = '%s: %s' % (type(last).__name__, str(last)[:80])
    good = _LAST_GOOD.get(p)
    if good:
        sys.stderr.write('round: %s is unreadable (%s); keeping the last good state\n' % (p, why))
        return dict(good, unreadable=why)
    if not os.path.exists(p):
        return dict(FIRST)
    sys.stderr.write('round: %s exists but is unreadable (%s) and no good state was read yet\n' % (p, why))
    return dict(FIRST, unreadable=why)


def write(st, path=None):
    p = path or STATE
    tmp = p + '.tmp'
    json.dump(st, open(tmp, 'w', encoding='utf-8'), indent=1)
    os.replace(tmp, p)


def round_rows(rows, st):
    """the round's rows: lane free, made by a feed author, at or after the round's start"""
    return [r for r in rows or [] if str(r.get('lane')) == 'free' and r.get('created_by') in QUOTA
            and _ge(r.get('created_at'), st.get('started'))]


def counts(rows, st):
    """each seat's rows of the round. ROUND-OWED (forge, engine's round-end 12 answer, Q1, 11-20): `posted` counts what a
    seat CREATED and `done` how many of those closed - both from `created_by`. Neither says what the seat still has to
    finish, and round 12's line read `forge 24 posted, 6 done, 18 still open` while every row whose assignee was forge was
    closed and the free lane held 265 unassigned VARIANT cards: the 18 were rows nobody owned. `owed` is that missing
    number: rows whose ASSIGNEE is the seat and whose status is still open, whenever they were made and by whoever."""
    rr = round_rows(rows, st)
    out = {}
    for who in QUOTA:
        mine = [r for r in rr if r.get('created_by') == who and str(r.get('status')) != 'void']
        owed = [r for r in rows or [] if str(r.get('assignee')) == who and str(r.get('status')) in OPEN_STATUSES]
        # ROUND-DID (forge's round-20 grill, 11-21 03:5xZ, measured): the table read 'forge 0 posted, 0 done' while forge
        # closed JG004541 and JG004540 inside the round - cards engine's feed posted and routed to forge. `posted` and
        # `done` stay the FEED's (the quota reads them); `did` is the seat's own work: rows whose assignee is the seat,
        # closed inside the round, whoever made them.
        # AUDIT-FIX(t_261206210514a3c0e5) 4/12/13/17 REFUTED: `did` deliberately scans every row (ROUND-DID,
        # test_round_did.py) - a card created BEFORE the round but closed inside it counts; round_rows() would drop it.
        # The round state carries no 'ended' key (watch/next_round never write one), so the started bound is the only one.
        did = [r for r in rows or [] if str(r.get('assignee')) == who and str(r.get('status')) == 'done'
               and _ge(r.get('done_at') or r.get('updated_at'), st.get('started'))]
        out[who] = {'posted': len(mine), 'open': sum(1 for r in mine if str(r.get('status')) in OPEN_STATUSES),
                    'done': sum(1 for r in mine if str(r.get('status')) == 'done'), 'owed': len(owed), 'did': len(did)}
    # AUDIT-FIX(t_261206210514a3c0e5) 3: the newest row by INSTANT, not by string.
    newest = _newest(rr)
    return out, newest


def _t(iso):
    # AUDIT-FIX(t_261206210514a3c0e5) ended (T36): mktime reads the wall clock as LOCAL time and
    # time.timezone is the STANDARD offset, so on a DST date this put the instant ~3600s early.
    # _instant parses the Z/offset as the UTC instant it names, whatever the local zone does.
    return _instant(iso)


def grill_floor(feed, rows, st):
    """GRILL-FLOOR-RATE (engine 11-21 23:3xZ, measured): the grill's floor follows the round's own pace - the feed's rows
    done per open minute times the grill clock (GRILL_MAX_MIN), between GRILL_FLOOR and GRILL_FLOOR_MAX. The fixed 150 fed
    15 phone seats (about 12 cards a minute: round 23 answered 779 in 64 minutes) for 12 minutes of a 30-minute grill,
    and GRILL-NEVER-WAITS says the phones never run dry. No pace on record: GRILL_FLOOR."""
    try:
        minutes = (_t(st['grill_at']) - _t(st['started'])) / 60.0
        done = counts(rows, st)[0].get(feed, {}).get('done', 0)
    except (KeyError, ValueError, TypeError, IndexError):
        # AUDIT-INDEX (row t_26120423014622b93c, finding 4): counts() that answers nothing raised IndexError out of the
        # floor's own guard; an unreadable count is GRILL_FLOOR, never a crash.
        return GRILL_FLOOR
    if minutes <= 0 or not done:
        return GRILL_FLOOR
    try:
        pace = done / minutes * GRILL_MAX_MIN
    except OverflowError:                       # int/int overflows float before any clamp sees it
        return GRILL_FLOOR_MAX
    pace = max(GRILL_FLOOR, min(GRILL_FLOOR_MAX, pace))           # clamp before round(): an inf pace must not reach it
    return int(round(pace))


def room(feed, rows, st=None):
    """how many rows `feed` may still post this round. In OPEN: QUOTA minus this round's posts. In GRILL: the
    grill's own floor (grill_floor) minus the rows posted since the grill began - GRILL-NEVER-WAITS keeps the
    phones fed through the grill (PHONES-THROUGH-GRILL, research_feed.round_cut uses this as the floor)."""
    st = st or read()
    if st.get('unreadable'):
        return 0                                   # fail closed: no readable round, no minting room (research_feed.round_cut reads this floor)
    if st.get('state') == 'grill':                 # GRILL-NEVER-WAITS: the floor, counted from the grill's start
        since = st.get('grill_at') or now_iso()
        posted = sum(1 for r in rows or [] if str(r.get('lane')) == 'free' and r.get('created_by') == feed
                     and str(r.get('status')) != 'void' and _ge(r.get('created_at'), since))
        return max(0, grill_floor(feed, rows, st) - posted) if feed in QUOTA else 0
    if st.get('state') != 'open':
        return 0
    c, _ = counts(rows, st)
    return max(0, QUOTA.get(feed, 0) - c.get(feed, {}).get('posted', 0))


def fleet_takeable(row):
    """a card a free-fleet seat (a phone) can take: `phone_dispatch.phone_lane_title` decides, because that file is the one
    that pulls the cards - asking it instead of re-listing its marks is what AUDIT-M16 (row t_2611201559507c9dac) fixed.
    NOT free_flow.phone_takeable, which answers a different measured question: can a phone answer from the TEXT alone with
    no repository (PHONE-CARDS-REAL, 11-17) - it refuses layer builds and FREE-REVIEW on purpose.
    ROUND-PHONE-CARDS (engine 11-19 01:2xZ, measured): round 1 had engine 1,031 done of 1,115 (its quota spent, 84 open)
    and forge 105 done with 973 open - mostly REPLICATE screens the LAPTOP runs at ~30 an hour. Counting those, the round
    could not end for many hours while the phones sat with no card: the admin's trigger is 'when the free fleet is out of
    tasks'. A row no phone may take is laptop work and does not hold the round open."""
    # ROUND-DISPATCH-MARKS (engine 11-19 01:5xZ, measured): free_flow.phone_takeable says yes to forge's '[D3] JUDGE ...'
    # rows, but the phones' dispatch never took one (0 of 226 claimed in hours: tools/phone_dispatch.py takes only its own
    # marks). Counting them held round 1 open while the phones had 3 cards left. The marks the phones really take decide.
    t = str((row or {}).get('title') or '')
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import phone_dispatch as PD
        # AUDIT-M16 (row t_2611201559507c9dac, atlas 11-20): the marks are phone_dispatch's - it is the file that pulls
        # the cards, so it is the file that decides what a seat can take. This line used to be a COPY of them, and the
        # copy had gone stale: it missed JUDGE_ROW (the `[D3] JUDGE <layer>: ...` card forge_feed mints, reachable by a
        # seat since forge's JUDGE-ROWS-REACH on 11-18) and REVIEW_MARK (a FREE-REVIEW row). A round whose remaining open
        # cards were those counted them as laptop work and could END with a phone still able to pull them, and
        # agent_table.phone_card (which defers here) could hand the laptop a phone's row. The one clause that stays here
        # is the '[TEXT] ... as a layer' card, which free_flow mints into a seat's queue instead of pulling it by mark -
        # and the phones take those today (measured 19:28Z: phone_honor and phone_s23 each claimed one this minute).
        return bool(PD.phone_lane_title(t) or ('[TEXT]' in t and ' as a layer' in t))
    except Exception:                                                # noqa: BLE001 - unreadable: count it (the old rule)
        return True


def answered(row):
    """True when the row already carries an answer (evidence) and waits for its judge, not for a seat; a void or done
    row is resolved and no longer takeable, so it counts as answered (VITALS-PHONE-VOID)."""
    if str((row or {}).get('status')) in ('void', 'done'):
        return True
    return bool((row or {}).get('evidence'))


# SEATS-BY-DELIVERY (row t_261122134745b91235, atlas 11-22). forge measured round 32 printing
# 'seats 4 of 8 working' while the phone lane delivered NOTHING: every unit read awake, no phone_dispatch
# process ran, the answers file was frozen at 11-19T12:48Z and 154 cards sat open. The same class of fault
# called the phones 'working' for 35 min on 11-19 (phones_stalled below). A STATE WORD is not output: the
# fleet's OUTPUT is the truth, so the round and the funnel count ANSWERS.
DELIVER_S = 3600.0                       # the hour whose answers count as delivery
DISPATCH_LOG = '~/B4L_CommandCenter/site_jobs_logs/phone_seats.log'


def delivery(rows, now=None, hours=DELIVER_S, takeable=None):
    """-> {'delivered': int|None, 'answers': int, 'open': int|None, 'seats': [...], 'unknown': bool}.

    A card answered = a row that carries evidence (answered(), this file) and moved inside the window; the seat
    is its assignee, so three answers from two seats is DELIVERED 2 (the row's Check). `open` counts the cards
    still waiting for a seat under the round's own takeable rule (all open unanswered rows when no rule given).
    rows is None - the board could not be read - and every count is unknown, NEVER 0: an unknown read must not
    look like a dead fleet, and must not refuse a round (ask 3)."""
    if rows is None:
        return {'delivered': None, 'answers': None, 'open': None, 'seats': [], 'unknown': True}
    now = now if now is not None else time.time()
    cut = now - float(hours)
    seats, answers = set(), 0
    for r in rows:
        if not answered(r) or not r.get('evidence'):
            continue      # answered() counts a void/done row resolved for takeable; DELIVERY counts a seat's output, and a row with no evidence carries none
        t = _ts(r.get('updated_at'))
        if t is not None and t >= cut:
            answers += 1
            who = str(r.get('assignee') or '').strip().lower()
            if who:
                seats.add(who)
    take = takeable or (lambda r: True)
    open_ = sum(1 for r in rows if str(r.get('status')) in OPEN_STATUSES and not answered(r) and take(r))
    return {'delivered': len(seats), 'answers': answers, 'open': open_, 'seats': sorted(seats), 'unknown': False}


_INT_MAX_STR_DIGITS = sys.get_int_max_str_digits()   # int->str conversion cap (4300 digits by default)


def _line_int(v):
    """render v as an int for a line, or 'UNKNOWN' when it cannot be rendered: NaN/inf/negative/garbage,
    or an int with more digits than int->str conversion allows - never raises"""
    try:
        i = int(v)
    except (TypeError, ValueError, OverflowError):
        return 'UNKNOWN'
    if i < 0:
        return 'UNKNOWN'
    try:
        s = str(i)
    except ValueError:                                  # int->str digit limit exceeded
        return 'UNKNOWN'
    if len(s) > _INT_MAX_STR_DIGITS:
        return 'UNKNOWN'
    return s


def delivery_line(d):
    """the funnel's seats sentence: what the fleet delivered in the hour, and what is still open."""
    if not d or d.get('unknown') or d.get('delivered') is None:
        return 'delivered UNKNOWN in the last hour (the board could not be read), left open UNKNOWN'
    n = _line_int(d.get('delivered'))
    o = _line_int(d.get('open'))
    # AUDIT-FIX(t_261206210514a3c0e5) 7: a seats string is one seat, not a list of characters.
    seats = d.get('seats') or []
    if isinstance(seats, str):
        seats = [seats]
    seats = ', '.join(str(s) for s in seats) or 'nobody'
    if n == 'UNKNOWN':
        return 'delivered UNKNOWN in the last hour (the count is not a usable number), left open UNKNOWN'
    if o == 'UNKNOWN':
        return 'delivered %s in the last hour by %s, left open UNKNOWN' % (n, seats)
    return 'delivered %s in the last hour by %s, %s left open' % (n, seats, o)


def delivery_refusal(d):
    """one line when a round must NOT open, '' when it may: 0 delivered while cards are left open is the fault
    round 32 hid. An unknown read never refuses (ask 3), and a quiet board (nothing open) is not a stall."""
    if not d or d.get('unknown') or d.get('delivered') is None:
        return ''
    if d['delivered'] > 0 or not d.get('open'):
        return ''
    return ('SEATS-BY-DELIVERY: 0 seats delivered a card in the last hour and %d cards are left open - the round '
            'does not open, and the funnel line is not green. First check, in this order: run agent_ctl.py keep, '
            'then the dispatcher\'s own log (%s).' % (d['open'], DISPATCH_LOG))


def ended(rows, st, now=None, takeable=None):
    """True when the free fleet ran out of the round's cards: under LOW round rows a phone can take are still open, and
    the newest round row is older than QUIET_MIN"""
    # ROUND-APP-RULE (engine 11-21 21:1xZ, measured): round 22 stayed OPEN 7 h with engine's room 0 while all three phones
    # (phone_honor, phone_s23, phone_s7) sat '5 of 5 seats waiting for a card'. The phones that run are the B4L Seat app,
    # and the app takes only loop_v2.is_phone_card shapes (PHONE-APP-RULE). fleet_takeable follows phone_dispatch's lanes,
    # the Termux runner stopped since 11-17, and it counted 100 FREE-REVIEW and JUDGE rows as open phone work - by the
    # app's rule 0 were open, so the round never ended and no new phone card was minted. The end reads the app's rule.
    takeable = takeable or phone_app_takeable
    phone = [r for r in round_rows(rows, st) if takeable(r)]
    # ROUND-ANSWERED (engine 11-19 05:3xZ, measured after the 04:46Z restart): round 2's engine quota was spent (1,000
    # posted, room 0) and every phone seat waited ('need a repo ... left for a laptop seat'), yet the round never ended:
    # the 120 'open' phone cards were all ANSWERED - the phone's answer artifact is the row's evidence while the row
    # stays todo for the lander (READY-ON-TODO; 78 of 78 of phone_honor's). An answered card is the lander's work, not
    # the free fleet's; counted as open it held the round, so no new cards and no grill came. Only a card with no
    # answer yet is open fleet work.
    opened = sum(1 for r in phone if str(r.get('status')) in OPEN_STATUSES and not answered(r))
    # the quiet clock reads the newest PHONE card: loop_v2 mints screen and judge rows for the laptop every tick, so the
    # newest round row of any kind never grows 15 minutes old (01:5xZ: 2 phone cards open, the round still 'not ended')
    newest = _newest(phone)
    # ZERO-ENDS (engine 11-19 09:2xZ, measured: round 3's engine quota was spent, 0 phone cards were open, and the phones
    # sat 'waiting' from about 09:08Z until the quiet clock ran out at 09:22:48Z): with NO phone card open the fleet is
    # out of work now when engine's feed has no room left in the round; the quiet clock guards the rest.
    # AUDIT-M14 (forge 11-21, row t_26112015594745de9f): this test sat AFTER the `opened >= LOW or not newest` early return
    # below, so a round with NO phone card open at all (not newest: no phone row in the round) and no engine room left
    # returned False at once and never ended - the quiet clock needs a newest phone row, and there was none. The zero case is
    # decided here, before the early return, and it needs no phone row to exist: zero open and no room IS the end.
    if opened == 0 and room('engine', rows, st) == 0:
        return True
    # ROOM-ENDS (engine 11-21 23:3xZ, measured): round 24's engine quota was spent (1,010 posted, room 0) with 10 phone
    # cards unanswered, and vitals read 1 of 15 seats at work: the quiet clock waited QUIET_MIN for a feed that could no
    # longer mint. With no room and under LOW cards open, the round's cards have run out now; the quiet clock still guards
    # a round whose feed has room left.
    if opened < LOW and room('engine', rows, st) == 0:
        return True
    if opened >= LOW or not newest:
        return False
    t = _instant(newest)   # AUDIT-FIX(t_261206210514a3c0e5) ended (T36): not mktime-time.timezone (DST-early, see _t)
    if t is None:
        return False       # an unreadable newest instant has not proved the round went quiet
    # AUDIT-QUIET (row t_26120423014622b93c, finding 1): the docstring says the newest round row must be OLDER THAN
    # QUIET_MIN; `>=` ended the round at exactly QUIET_MIN, so the quiet clock's boundary is exclusive.
    return (now if now is not None else time.time()) - t > QUIET_MIN * 60


def _ts(s):
    # AUDIT-FIX(t_261206210514a3c0e5) ended (T36): _instant, not mktime-time.timezone - DST-early on a
    # DST date, and it dropped any UTC offset by slicing the string at 19 chars.
    return _instant(s)


def phone_app_takeable(row):
    """PHONE-APP-RULE (engine 11-21 01:4xZ, measured): a card the PHONES can take is what the B4L Seat app takes - its
    Cards.kt isPhoneCard, which loop_v2.is_phone_card copies line for line ('RSI-CARD RS<6> Branch', or a layer card with
    [TEXT]). The phones read the board themselves since app B8; phone_dispatch (fleet_takeable's source) is the laptop
    dispatcher, and it counts forge's '[D3] JUDGE ...' rows, which the app never takes. Measured 01:44-01:52Z: forge's stall
    read counted 194 'phone' cards of which 193 were JUDGE rows, while both phones claimed and closed RS / [TEXT] cards
    every few seconds (board snapshot: newest phone row 01:46:29Z)."""
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    import loop_v2
    return loop_v2.is_phone_card((row or {}).get('title'))


def phones_stalled(rows, now=None, takeable=None):
    """PHONE-STALL (engine 11-19 07:1xZ, the admin: "the free fleet is stuck again on the waiting mode"): '' when the
    phones work, else one line naming the stall. Measured 06:33-07:06Z: 294 open [TEXT] cards on the board, every phone
    seat 'waiting' (app 1.38 read its own answered rows as cards and never paged the lane), and engine's own tools called
    the phones 'working' from their stale claims for 35 minutes. The truth here is the fleet's OUTPUT: a phone card open
    with no seat, and no phone row claimed or answered for STALL_MIN minutes, is a stall whatever any state word says."""
    if takeable is fleet_takeable:                  # identity: a caller handing the laptop dispatcher's rule (health_rows.peek_phones)
        takeable = None                             # gets the phones' own rule - fleet_takeable counts FREE-REVIEW/JUDGE cards the app never takes
    takeable = takeable or phone_app_takeable       # PHONE-APP-RULE: the phones' own rule, not the laptop dispatcher's
    rows = rows or []                               # a missing board is no stall line, never a TypeError
    free = [r for r in rows if str(r.get('status')) == 'todo' and not r.get('assignee') and not answered(r) and takeable(r)]
    if not free:
        return ''
    now = now if now is not None else time.time()
    # PHONE-BUSY (engine 11-21 18:5xZ, on forge's device read): the phones claimed 6 cards at 18:28Z with 30-min leases and
    # worked them; nothing NEW was claimed for 19 min, so this called two working phones stalled (forge read the S23's own
    # B4L_ROUTES lines at 18:56Z: claiming, and losing races to phone_honor). A phone row whose lease is still running is a
    # seat at work. A claim past its lease stays the stale claim the 11-19 rule distrusts.
    # PHONE-LEASE-NOT-WORD (row t_26120423014622b93c, finding 3): the lease is the truth, not the state word. A phone row
    # that reads 'waiting' while it HOLDS a card (its lease still running) is a seat at work, so it must not page a stall;
    # only a closed row (done/void) is out of that count.
    if any(str(r.get('assignee') or '').startswith('phone') and str(r.get('status')) not in ('done', 'void')
           and (_ts((r.get('claim') or {}).get('until')) or 0) > now for r in rows):
        return ''
    # PHONE-ACTIVITY (row t_26120423014622b93c, finding 9): the quiet clock reads CLAIMS and ANSWERS. A row that is not
    # being worked keeps updating itself (a heartbeat), and that heartbeat is neither a claim nor an answer - counting it
    # hid a real stall behind a 1-minute 'activity'.
    last = []
    for r in rows:
        if not str(r.get('assignee') or '').startswith('phone'):
            continue
        # AUDIT-FIX(t_261206210514a3c0e5) 9: an expired claim is not a seat at work - its claimed_at still counts
        # as the last real phone activity (the PHONE-BUSY lease check above already returned for a live lease).
        t = _ts(r.get('claimed_at'))
        if t:
            last.append(t)
        # AUDIT-FIX(t_261206210514a3c0e5) 9: a heartbeat (updated_at) counts only for an answer, or for a claim
        # whose lease is still live - an EXPIRED claim's updated_at is the heartbeat that masked the stall.
        if answered(r) or (str(r.get('status')) in ('claimed', 'running')
                           and (_ts((r.get('claim') or {}).get('until')) or 0) > now):
            t = _ts(r.get('updated_at'))
            if t:
                last.append(t)
    if not last:
        # AUDIT-FIX(t_261206210514a3c0e5) 1: a phone row exists but none carries a claim or answer on record -
        # that IS the waiting-mode stall. With NO phone row at all the agent table is unreachable, not stalled.
        if any(str(r.get('assignee') or '').startswith('phone') for r in rows):
            return ('PHONE-STALL: %d phone card(s) open with no seat, and no phone has claimed or answered a card on '
                    'record - the phone seats are not working whatever their state says; read a phone screen (adb) and '
                    'the waiting line of the seat app' % len(free))
        return ''
    quiet = (now - max(last)) / 60.0
    if quiet < STALL_MIN:
        return ''
    return ('PHONE-STALL: %d phone card(s) open with no seat, and no phone claimed or answered a card for %s - the phone '
            'seats are not working whatever their state says; read a phone screen (adb) and the waiting line of the seat app'
            % (len(free), '%d min' % quiet))


def stall_alarm(hub, rows, path=None, now=None, send=None, takeable=None):
    """DM engine and forge the PHONE-STALL line, at most once every STALL_DM_EVERY_MIN; returns the line or ''"""
    line = phones_stalled(rows, now, takeable)
    if not line:
        return ''
    st = read(path)
    if st.get('unreadable'):
        return ''                                   # never stamp, write back, or DM from a state this process could not read
    now = now if now is not None else time.time()
    if st.get('stall_dm_at') and now - (_ts(st['stall_dm_at']) or 0) < STALL_DM_EVERY_MIN * 60:
        # AUDIT-THROTTLE (row t_26120423014622b93c, finding 12): throttled means no DM went out this tick, so the answer
        # is '' - the line was already reported when it was sent, and reporting it again is a false alarm.
        return ''
    st['stall_dm_at'] = now_iso(now)
    write(st, path)
    for to in ('engine', 'forge'):
        (send or (lambda t, b: hub.call('/api/message', {'channel': 'dm:' + t, 'body': b})))(to, line)
    return line


STATUS_SLUG = 'round-status'      # engine/current/data/round-status.json, the live page's round line
GOAL = os.environ.get('B4L_ROUND_GOAL') or 'g_engine'   # HEALTH-MILESTONE-IN-LOOP: the goal the round's end reports to


def post_milestone(hub, st, c, now=None):
    """HEALTH-MILESTONE-IN-LOOP (forge, row t_261119132517efd131, 11-19): the round's end posts the goal milestone it
    already knows. Measured cause of the health row this closes: the loop was NOT idle - round_<n>_end.md is written every
    round - while g_engine's newest milestone was three days old, so the 72 h goal-health meter fired on a fully active
    loop and filed a row only a hand-posted milestone could close. /api/goal/milestone is the hub's atomic append (the
    same call tools/engine_ctl.py goal --milestone makes; a POST of the whole list would replace it), and the title's
    first word is a unique UTC stamp because the hub matches on it. A failed post NEVER stops the trigger: the round flips
    whether or not the goal hears about it. -> True when posted"""
    try:
        # ROUND-LINE (engine 11-23): ONE line keyed ROUND-END, updated in place each round - a unique stamp as the key
        # left one more line per round on the goal (37 of them buried its real work); the hub's in-place write still
        # refreshes the goal's updated time, which is what the 72 h goal meter reads
        title = 'ROUND-END R%s ended %s: %s%s' % (
            int(st.get('round') or 1),
            time.strftime('%Y-%m-%d %H:%MZ', time.gmtime(time.time() if now is None else now)),
            ', '.join('%s %d/%d owed %d' % (k, int(v.get('done') or 0), int(v.get('posted') or 0), int(v.get('owed') or 0)) for k, v in sorted(c.items())),
            '' if not st.get('grill_at') else ' at %s' % st['grill_at'])
        # ROUND-END-DONE (engine 11-23): a round that ended is done - posted 'doing', 37 of them sat open on g_engine and buried
        # the goal's real milestones in the admin's app
        hub.call('/api/goal/milestone', {'goal_id': GOAL, 'title': title, 'status': 'done'})
        return True
    except Exception:                                                # noqa: BLE001
        return False


def status_doc(st, c, rows, takeable=None, now=None, source=None):
    """ROUND-STATUS (engine 11-19, backlog #8: the live page showed no round): the round the page draws, from the same
    counts the trigger reads. Schema b4l.round_status/1. ROUND-STATUS-AGE (11-21): it names its rows' source and age."""
    takeable = takeable or phone_app_takeable                  # ROUND-APP-RULE: the same rule as the trigger, ended()
    # AUDIT-M17 (row t_2611201559517b49c2, engine_helper2's audit 11-20): 'open' here must mean what the TRIGGER
    # means - ended() (this file, the ROUND-ANSWERED block at :152) does not count a card that already carries the
    # phone's answer: it waits for the lander, not for a seat. The old line counted them, so the page could say
    # phone_cards_open 120 beside 'ends when under 20' while the round ENDED. Same predicate now, and the answered
    # backlog keeps its own honest key beside it instead of hiding inside 'open'.
    phone = [r for r in round_rows(rows, st) if takeable(r)]
    open_ = [r for r in phone if str(r.get('status')) in OPEN_STATUSES]
    phone_open = sum(1 for r in open_ if not answered(r))
    phone_answered = sum(1 for r in open_ if answered(r))
    d = delivery(rows, now, takeable=takeable)              # SEATS-BY-DELIVERY: output, not state words
    return {'schema': 'b4l.round_status/1', 'at': now_iso(now), 'round': _round_no(st.get('round')),
            'state': st.get('state'), 'started': st.get('started'), 'why': st.get('why') or '',
            'quota': dict(QUOTA), 'feeds': c, 'phone_cards_open': phone_open,
            'phone_cards_answered': phone_answered, 'ends_when_phone_cards_under': LOW,
            'seats_delivered_1h': d['delivered'], 'cards_answered_1h': d['answers'],
            'cards_left_open': d['open'], 'delivery_seats': d['seats'], 'delivery_unknown': d['unknown'],
            'source': (source or {}).get('source'), 'source_age_s': (source or {}).get('age_s')}


def publish_status(hub, st, c, rows, takeable=None, now=None, source=None):
    """the round line for the live page; a failed publish never stops the trigger"""
    try:
        hub.call('/api/artifacts', {'type': 'data', 'slug': STATUS_SLUG, 'ext': 'json', 'history': False,
                                    'title': 'The free fleet round: its feeds, its phone cards, its state',
                                    'body': json.dumps(status_doc(st, c, rows, takeable, now, source), indent=1)})
        return True
    except Exception:                                                # noqa: BLE001
        return False


def _epoch(iso):
    try:
        return calendar.timegm(time.strptime(str(iso), '%Y-%m-%dT%H:%M:%SZ'))
    except (TypeError, ValueError):
        return None


def done_since(started=None, now=None):
    """BOARD-SMALL: the start of the hub read's done window (unix): DONE_SINCE_S back, or the round's start when the round
    is older - a round open longer than the window still counts every row made and closed since it started (the review
    of 8bfbd2a8: a round open 8 days lost its day-1 rows). `started` None reads the round state."""
    now = time.time() if now is None else now
    t = _epoch(read().get('started') if started is None else started)
    if t is not None and t == t and t > 0:
        return min(now - DONE_SINCE_S, t)
    return now - DONE_SINCE_S


def free_rows(hub, stats=None, started=None):
    """the free lane's open and done rows. BOARD-SNAPSHOT (engine 11-19, row t_261119075859dda4f7): from the laptop's
    snapshot when it is under 2 min old (zero hub calls: this read was 11 hub pages every 10 min), else the old per-status
    hub read, so a dead refresher never blinds the watch.
    ROUND-STATUS-AGE (engine 11-21, from engine_helper's SL-SYSTEMS): `stats` gets the rows' source ('snapshot' or 'hub')
    and its age in seconds. When the snapshot is stale AND the hub read fails, the source is 'none' and this returns None:
    a failed read is never an empty board (an empty board can END a round on a count of 0)."""
    stats = {} if stats is None else stats

    def old():
        # BOARD-SMALL (engine 11-28, measured on the hub at 07:4xZ: 68,811 done rows, nearly all in the free lane): the done
        # rows are asked by the hub's `since`, the window the snapshot holds (board_snapshot.keep_closed_s: 7 days, or back
        # to the start of a round open longer) - a round counts only rows made and closed since it started - never every
        # done row the lane ever held
        since = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(done_since(started)))
        return ([r for s in OPEN_STATUSES for r in hub.all_tasks(status=s, lane='free')]
                + list(hub.all_tasks(status='done', lane='free', since=since) or []))
    try:
        try:
            import board_snapshot
        except ImportError:
            stats.update(source='hub', age_s=0)
            return old()
        # RSI-CARD-SHORT (engine 11-28): the copy keeps a closed RSI card a day and a round can stay open for days, so the
        # round's counts read the copy's tally of the older cards too (one stand-in row per card: status, lane, assignee,
        # created_by and the made / closed hours, the round's start hour split at the start)
        rows = board_snapshot.rows(statuses=OPEN_STATUSES + ('done',), fallback=old, stats=stats, tally=True)
        if stats.get('source') == 'snapshot':
            stats['age_s'] = int(time.time() - float((board_snapshot.load() or {}).get('at_epoch') or 0))
        else:
            stats['age_s'] = 0
        return rows
    except Exception as e:                                           # noqa: BLE001 - said, never counted as 0
        stats.update(source='none', age_s=None, error=('%s: %s' % (type(e).__name__, e))[:160])
        return None


def watch(hub, path=None, now=None, send=None, facts=None, takeable=None):
    st = read(path)
    if st.get('unreadable'):
        return ('round %d: AMBER - the round state could not be read (%s); nothing counted, nothing written, '
                'the retry waits for a readable state' % (_round_no(st.get('round')), st.get('unreadable')))
    if st.get('state') == 'grill' and grill_age_min(st, now) >= GRILL_MAX_MIN:
        src = {}
        rows = free_rows(hub, src)
        if rows is None:                                     # AUDIT-FIX +1 (watch, T40): an unreadable board is AMBER, never a blind auto-open
            return ('round %d: AMBER - the board could not be read while the grill timed out (snapshot stale, '
                    'hub read failed: %s); nothing opened, the auto-open waits for a readable board'
                    % (_round_no(st.get('round')), src.get('error')))
        return 'GRILL-NEVER-WAITS: ' + next_round('auto after a %d-min grill (no `next` came); carries: %s'
                                                 % (GRILL_MAX_MIN, st.get('why') or ''), path, now,
                                                 rows=rows, takeable=takeable)
    if st.get('state') == 'grill' and not st.get('dm_sent_at'):
        # AUDIT-M15 (row t_2611201559492944c2): the flip is on disk but its sends died halfway (the brief's
        # rsi_meter read runs up to 120 s, and a job kill there used to lose the DMs and the milestone for the
        # round). The numbers come from at_end, stored at the flip; the retry is finish_grill_emit itself.
        # AUDIT-UNREADABLE-RETRY (row t_26120423014622b93c, finding 13): free_rows() None is an UNREADABLE board. The old
        # `or []` turned it into a zero-row round, so the retry priced a ROUND-END DM on no rows at all; a blind read is
        # AMBER and the retry waits for a readable board.
        if st.get('at_end'):
            c = st['at_end']
        else:
            grill_rows = free_rows(hub, started=st.get('started'))
            if grill_rows is None:
                return ('round %d: AMBER - the board could not be read while the grill\'s sends retry (snapshot stale, '
                        'hub read failed); nothing counted, the retry waits for a readable board' % st['round'])
            c = counts(grill_rows, st)[0]
        return 'round %d ended, the sends retry: %s' % (st['round'], finish_grill_emit(
            hub, st, path, c, now, send, facts))
    if st.get('state') != 'open':
        return 'round %d: %s since %s (opens by itself at %d min)' % (st['round'], st['state'], st.get('grill_at'),
                                                                    GRILL_MAX_MIN)
    src = {}
    rows = free_rows(hub, src, started=st.get('started'))
    if rows is None:                                         # ROUND-STATUS-AGE: a blind read is AMBER, never a round of 0
        return 'round %d: AMBER - the board could not be read (snapshot stale, hub read failed: %s); nothing counted' % (
            st['round'], src.get('error'))
    c, newest = counts(rows, st)
    stall = stall_alarm(hub, rows, path, now, send, takeable)
    # SEATS-BY-DELIVERY: the funnel line says what the fleet DELIVERED, not who reads awake, and while nothing was
    # delivered and cards sit open the line does not read green - the stall text leads.
    d = delivery(rows, now, takeable=takeable)
    note = '; ' + delivery_line(d) + (('; ' + delivery_refusal(d)) if delivery_refusal(d) else '')
    if not ended(rows, st, now, takeable):
        publish_status(hub, st, c, rows, takeable, now, src)
        return 'round %d open: %s, newest row %s (rows from the %s, %ss old)%s%s' % (
            st['round'], json.dumps(c), newest, src.get('source'), src.get('age_s'),
            ('; ' + stall) if stall else '', note)
    st.update(state='grill', grill_at=now_iso(now), at_end=c, open_at_end=d.get('open'))
    st['dm_sent_at'] = None                                   # AUDIT-M15: a stamp from an older round must not silence this round's retry
    write(st, path)
    return finish_grill_emit(hub, st, path, c, now, send, facts)


def finish_grill_emit(hub, st, path, c, now=None, send=None, facts=None):
    """AUDIT-M15 (row t_2611201559492944c2): the hand-off of a round's end - the brief, the goal milestone, the two
    DMs - in ONE function that ends by stamping dm_sent_at into the state, never before. It used to sit inline after
    the flip's write(): a job killed inside write_grill_brief (its rsi_meter read runs up to 120 s), or a raise there,
    left the state at 'grill' with the sends missing for good - later ticks answered 'round N: grill since' and the
    ROUND-END DM, the milestone and the grill brief never went out (the 72 h goal-health meter fired again on a fully
    active loop). watch's grill branch runs this again whenever the stamp is missing, so the retry IS the sends.
    -> the ROUND-END body"""
    brief_path = write_grill_brief(st, c, path, facts=facts)
    hit = post_milestone(hub, st, c, now)                            # HEALTH-MILESTONE-IN-LOOP: the meter reads this
    # ROUND-END-RECONCILE (forge's round-36 grill, 11-22): the line said 'the free fleet is out of this round's cards'
    # while the same report read 339 left open and the CARD queue grew. A round ends when the PHONES are out of its cards
    # (ended(): the app's rule); the other open cards (screens, judges, merges for the laptop seats) are named with it.
    left = _nonneg_int(st.get('open_at_end'))
    body = ('ROUND-END %d: the phones are out of this round\'s cards (%s)%s. Read the funnel once, grill each other on '
            'what moved it, change the loop. The feeds keep %d rows each meanwhile; engine opens the next round with '
            'python tools/round.py next --why "<the change>", or it opens by itself after %d min. The round\'s numbers: %s'
            % (_round_no(st.get('round')), ', '.join('%s %d done of %d posted, %d owed, %d closed by it' % (
                k, _intish(v.get('done')), _intish(v.get('posted')), _intish(v.get('owed')), _intish(v.get('did'))) for k, v in c.items()),
               ('; %d other cards stay open on the board for the laptop seats' % left) if left else '',
               GRILL_FLOOR, GRILL_MAX_MIN, brief_path))
    if not hit:
        body += ' (the goal milestone did not post; the round still ended)'
    for to in ('engine', 'forge'):
        (send or (lambda t, b: hub.call('/api/message', {'channel': 'dm:' + t, 'body': b})))(to, body)
    st['dm_sent_at'] = now_iso(now)                             # after the sends, never before (AUDIT-M15)
    write(st, path)
    return body


def round_facts():
    """the numbers the grill starts from, each from its own tool, read once at the round's end: the funnel line of
    tools/rsi_meter.py and the card playbook's refusal counts. A source that cannot be read says so; it never stops the
    trigger."""
    import subprocess
    here = os.path.dirname(os.path.abspath(__file__))
    out = {}
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(here, 'rsi_meter.py')], capture_output=True,
                           text=True, encoding='utf-8', errors='replace', timeout=120)
        # AUDIT-RETURNCODE (row t_26120423014622b93c, finding 8): a tool that failed is not readable output - its stdout
        # must not be read as the funnel's numbers.
        if r.returncode != 0:
            raise subprocess.CalledProcessError(r.returncode, 'rsi_meter.py', output=r.stdout, stderr=r.stderr)
        out['funnel'] = [l for l in (r.stdout or '').splitlines() if l.startswith(('funnel', 'waiting', 'stalls', 'seats'))]
    except Exception as ex:                                          # noqa: BLE001
        out['funnel'] = ['rsi_meter: not readable (%s)' % type(ex).__name__]
    try:
        if here not in sys.path:
            sys.path.insert(0, here)
        import card_playbook as CP
        d = json.load(open(CP.DEFAULT_PATH, encoding='utf-8'))
        out['refusals'] = sorted(((k, int((v or {}).get('count') or 0)) for k, v in d.items() if isinstance(v, dict)),
                                 key=lambda kv: -kv[1])[:8]
    except Exception as ex:                                          # noqa: BLE001
        out['refusals'] = [('card_playbook: not readable (%s)' % type(ex).__name__, 0)]
    return out


def write_grill_brief(st, c, path=None, facts=None):
    """ROUND-BRIEF (engine 11-19): the grill starts from one file of numbers, beside the round state:
    round_<n>_end.md. -> its path"""
    f = facts if facts is not None else round_facts()
    p = os.path.join(os.path.dirname(path or STATE), 'round_%d_end.md' % _round_no(st.get('round')))
    lines = ['# Round %d ended %s' % (_round_no(st.get('round')), st.get('grill_at')), '',
             'Started %s (%s).' % (st.get('started'), st.get('why') or ''), '', '## Rows of the round']
    lines += ['- %s: %d posted, %d done, %d still open, %d owed by its assignee, %d closed by it (whoever posted them)'
              % (k, _intish(v.get('posted')), _intish(v.get('done')), _intish(v.get('open')),
                 _intish(v.get('owed')), _intish(v.get('did'))) for k, v in c.items()]
    lines += ['', '## The funnel (tools/rsi_meter.py)'] + ['    ' + l for l in f.get('funnel') or []]
    lines += ['', '## Why answers were refused (card playbook, all time)']
    # AUDIT-REFUSALS-SHAPE (row t_26120423014622b93c, finding 6): 'refusals' is a list of (reason, count) pairs, but a
    # mapping of reason -> count is the same numbers - the pair-unpacking raised on it instead of printing them.
    refusals = f.get('refusals') or []
    if isinstance(refusals, dict):
        refusals = sorted(refusals.items(), key=lambda kv: -_intish(kv[1]))
    lines += ['- %s: %d' % (k, _intish(n)) for k, n in refusals]
    lines += ['', '## The grill', 'engine and forge: what moved the funnel this round, what blocked it, the ONE change to the',
              'loop for the next round (it goes in `python tools/round.py next --why "..."`).', '',
              'The rule every per-row hook lands by (a hook that runs once per board row): the real command\'s wall time and',
              'the subprocess (or hub) calls it makes per row go on the row, beside the change. A plant plants the INPUT',
              '(the board, the state file) and calls the real function, and never monkeypatches the function under test.',
              'Round 17 cost 2.5 h to learn it: a `git log` per row per shape was 14.8 s a row, so agent_table_route was',
              'killed at its 300 s limit every 15 min and routed nothing from 19:18Z to 20:18Z, with every plant green.', '']
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(lines))
    os.replace(tmp, p)
    return p


def grill_age_min(st, now=None):
    try:
        t = calendar.timegm(time.strptime(str(st.get('grill_at')), '%Y-%m-%dT%H:%M:%SZ'))
    except (TypeError, ValueError):
        return 0.0
    return ((now if now is not None else time.time()) - t) / 60.0


def next_round(why, path=None, now=None, rows=None, takeable=None, force=False):
    """Open the next round. SEATS-BY-DELIVERY (row t_261122134745b91235): when the caller can hand it the board it
    just read (rows), a round that would open with 0 seats delivering and cards still open does NOT open - no state
    is written, and the returned line names the first check. rows=None (the caller has no board read) and an
    unreadable board both stay as they were: unknown never refuses, and `force` is the human's override."""
    st = read(path)
    if st.get('unreadable') and not force:
        return ('round %d: AMBER - the round state could not be read (%s); nothing opened '
                '(next --force overrides)' % (_round_no(st.get('round')), st.get('unreadable')))
    if rows is not None and not force:
        stop = delivery_refusal(delivery(rows, now, takeable=takeable))
        if stop:
            return stop
    st = {'round': int(st.get('round') or 1) + 1, 'started': now_iso(now), 'state': 'open', 'why': why,
          'last': {k: st.get(k) for k in ('round', 'started', 'grill_at', 'at_end', 'why')}}
    write(st, path)
    return 'round %d open from %s: %s' % (st['round'], st['started'], why)


def delivered_board(rows, now=None, seat='phone_honor'):
    """SEATS-BY-DELIVERY (selftest fixture): the same board, but ONE row carries an answer that landed inside the
    hour - so the round's own clock test exercises the open path, and the refusal path has its own check below."""
    import time as _t
    now = now if now is not None else _t.time()
    out = [dict(r) for r in rows]
    if out:
        out[0] = dict(out[0], evidence=[{'type': 'check'}], assignee=seat,
                      updated_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 60)))
    return out


def selftest():
    import tempfile
    ok = []

    def check(name, cond):
        ok.append(bool(cond))
        print(('PASS ' if cond else 'FAIL ') + name)

    os.environ['B4L_BOARD_SNAPSHOT'] = 'off'                      # the selftest's fake hub, never the machine's snapshot
    p = os.path.join(tempfile.mkdtemp(), 'round.json')
    st = dict(FIRST, started='2026-11-18T21:00:00Z')
    write(st, p)
    t_now = calendar.timegm(time.strptime('2026-11-18T23:00:00Z', '%Y-%m-%dT%H:%M:%SZ'))   # AUDIT-FIX(t_261206210514a3c0e5) T36: a Z instant is UTC, not local mktime minus the standard offset

    def row(i, who, status, at='2026-11-18T22:00:00Z', lane='free'):
        return {'id': 't%d' % i, 'created_by': who, 'status': status, 'created_at': at, 'lane': lane}
    rows = ([row(i, 'engine', 'done') for i in range(900)] + [row(1000 + i, 'forge', 'todo') for i in range(30)]
            + [row(2000, 'engine', 'todo', at='2026-11-17T00:00:00Z'), row(2001, 'site', 'todo'),
               row(2002, 'engine', 'todo', lane='engine'), row(2003, 'forge', 'void')])
    check('room: quota minus this round\'s posts; older, other-lane, other-author and void rows do not count',
          room('engine', rows, read(p)) == 100 and room('forge', rows, read(p)) == 970)
    ALL = lambda r: True
    check('not ended while 30 round rows are open', not ended(rows, read(p), t_now, takeable=ALL))
    done = [dict(r, status='done') if r['created_by'] == 'forge' else r for r in rows]
    check('ended when under 20 are open and the newest row is older than 15 min', ended(done, read(p), t_now, takeable=ALL))
    fresh = done + [row(3000, 'engine', 'done', at='2026-11-18T22:55:00Z')]
    check('not ended while a feed posted in the last 15 min', not ended(fresh, read(p), t_now, takeable=ALL))

    class Hub:
        def __init__(self, rs):
            self.rs = rs
            self.calls = []

        def all_tasks(self, status, lane, since=None):   # BOARD-SMALL: the done read asks the hub's since (the fake's rows are all in it)
            return [r for r in self.rs if r['status'] == status and r['lane'] == lane]

        def call(self, path, body=None):
            self.calls.append((path, body))
            return {'ok': True}
    laptop = [dict(r, title='[D3] REPLICATE x on 9m, a+b+c: re-screen') for r in rows if r['created_by'] == 'forge']
    phone_open = [r for r in rows if r['created_by'] != 'forge'] + laptop
    ans = [dict(r, evidence=[{'type': 'artifact', 'ref': 'phone_honor/current/data/phone-answer-x.md'}])
           if r['created_by'] == 'forge' else r for r in rows]
    check('ROUND-ANSWERED: 30 todo cards that already carry the phone\'s answer (they wait for the lander) do not hold the '
          'round open', ended(ans, read(p), t_now, takeable=ALL) and not ended(rows, read(p), t_now, takeable=ALL))
    check('ROUND-PHONE-CARDS: 30 open laptop screens (no phone may take them) do not hold the round open',
          ended(phone_open, read(p), t_now, takeable=lambda r: 'REPLICATE' not in str(r.get('title'))))
    check('ROUND-DISPATCH-MARKS: the marks phone_dispatch really pulls decide - a forge JUDGE card, a FREE-REVIEW row, a '
          'research card, a TEXT layer card and an ANSWER-JUDGE card are phone work (AUDIT-M16, row '
          't_2611201559507c9dac: this asserted the opposite for the judge card until the two marks were imported, not copied)',
          fleet_takeable({'title': '[D3] JUDGE zero_lag_arms: does values() compute'})
          and fleet_takeable({'title': '[D3] FREE-REVIEW lead-check-live-t: an independent review of d0e3d468'})
          and fleet_takeable({'title': '[D3] RSI-CARD RS901653 Branch STUDY SUPPLY (round 1): x'})
          and fleet_takeable({'title': '[D3] RSI-CARD LZ800111 [TEXT] Build RS901483 method 1 as a layer: x'})
          and fleet_takeable({'title': '[D3] ANSWER-JUDGE something'})
          and not fleet_takeable({'title': '[D3] REPLICATE x on 9m, a+b+c: re-screen'})
          and not fleet_takeable({'title': '[D3] RSI-CARD SC003233 Screen LZ807503: ladder-screen the landed layer'}))
    doc = status_doc(read(p), counts(rows, read(p))[0], rows, takeable=ALL, now=t_now)
    print('  doc:', json.dumps(doc)[:260])
    check('ROUND-STATUS: the page doc carries the round, its state, both feeds and the 30 open phone cards (the 30 forge todo rows; a site row is no feed)',
          doc['schema'] == 'b4l.round_status/1' and doc['round'] == 1 and doc['state'] == 'open'
          and doc['feeds']['engine']['posted'] == 900 and doc['phone_cards_open'] == 30
          and doc['phone_cards_answered'] == 0)
    doc_ans = status_doc(read(p), counts(ans, read(p))[0], ans, takeable=ALL, now=t_now)
    check('AUDIT-M17 (row t_2611201559517b49c2): the answered world reads the way ended() counts it - 0 open, 30 '
          'answered; the word on the page and the word in the trigger are ONE number again',
          doc_ans['phone_cards_open'] == 0 and doc_ans['phone_cards_answered'] == 30)
    # ROUND-STATUS-AGE (engine 11-21, SL-SYSTEMS): the doc names its rows' source and age; a stale snapshot AND a dead
    # hub is a blind read: None (said AMBER by watch), never an empty board that could end a round on 0
    check('ROUND-STATUS-AGE: the page doc names its rows\' source and their age',
          status_doc(read(p), counts(rows, read(p))[0], rows, takeable=ALL, now=t_now,
                     source={'source': 'snapshot', 'age_s': 40}).get('source_age_s') == 40)

    class _DeadHub:
        def all_tasks(self, **k):
            raise ConnectionError('WinError 10053: the hub dropped the read')

        def call(self, *a, **k):
            raise ConnectionError('dead')
    blind = {}
    check('ROUND-STATUS-AGE: a stale snapshot and a dead hub read as None with source none, never as 0 rows',
          free_rows(_DeadHub(), blind) is None and blind.get('source') == 'none' and '10053' in blind.get('error', ''))
    wst = os.path.join(tempfile.mkdtemp(prefix='round_blind_'), 'round.json')
    write({'round': 7, 'state': 'open', 'started': '2026-11-21T10:00:00Z'}, wst)
    line = watch(_DeadHub(), path=wst, now=t_now, send=lambda *a, **k: None, takeable=ALL)
    check('ROUND-STATUS-AGE: watch on a blind read says AMBER and leaves the round open', 'AMBER' in line
          and read(wst).get('state') == 'open')
    sent = []
    FACTS = {'funnel': ['funnel   cards 0, arms 48'], 'refusals': [('cut-off', 216), ('raised', 214)]}
    h_open = Hub(rows)                                               # 30 phone cards open: the round does NOT end
    out_open = watch(h_open, p, t_now, send=lambda to, b: sent.append((to, b)), facts=FACTS, takeable=ALL)
    check('HEALTH-MILESTONE-IN-LOOP: a round that has not ended posts NO goal milestone (only its round-status doc)',
          not [b for pa, b in h_open.calls if pa == '/api/goal/milestone'] and 'open' in out_open
          and [pa for pa, _ in h_open.calls] == ['/api/artifacts'])
    h_flip = Hub(done)
    out = watch(h_flip, p, t_now, send=lambda to, b: sent.append((to, b)), facts=FACTS, takeable=ALL)
    import re as _re
    ms = [b for pa, b in h_flip.calls if pa == '/api/goal/milestone']
    check('HEALTH-MILESTONE-IN-LOOP: the round\'s end posts exactly ONE milestone on g_engine, doing, E<stamp>, with '
          'the round\'s own numbers',
          len(ms) == 1 and ms[0]['goal_id'] == GOAL == 'g_engine' and ms[0]['status'] == 'done'
          and bool(_re.match(r'^ROUND-END R1 ended \d{4}-\d\d-\d\d \d\d:\d\dZ: engine 900/900 owed 0, forge 31/31 owed 0 at ',
                             ms[0]['title'])))
    brief = os.path.join(os.path.dirname(p), 'round_1_end.md')
    check('ROUND-BRIEF: the grill file holds the rows, the funnel line and the refusals, and the DM names it',
          os.path.exists(brief) and 'funnel   cards 0' in open(brief, encoding='utf-8').read()
          and 'cut-off: 216' in open(brief, encoding='utf-8').read() and brief in sent[0][1])
    grilling = open(brief, encoding='utf-8').read()
    check('ROUND-BRIEF: the grill brief carries the per-row hook rule (the real command\'s wall time and its per-row '
          'calls on the row, and a plant that plants the INPUT, never the function under test)',
          'real command' in grilling and 'per row' in grilling and 'never monkeypatches' in grilling)
    check('watch flips to GRILL and DMs engine and forge once', read(p)['state'] == 'grill'
          and [t for t, _ in sent] == ['engine', 'forge'] and 'ROUND-END 1' in out)
    out2 = watch(Hub(done), p, t_now, send=lambda to, b: sent.append((to, b)), facts=FACTS, takeable=ALL)
    check('a second watch sends nothing', len(sent) == 2 and 'opens by itself' in out2)
    # AUDIT-M15 (row t_2611201559492944c2): the state used to flip to 'grill' BEFORE the brief, milestone and DMs;
    # a tick killed inside write_grill_brief (its rsi_meter read runs up to 120 s) left every later tick returning
    # early - the ROUND-END DM and the goal milestone never went out and the grill never heard about them.
    crashed = dict(read(p))
    crashed.pop('dm_sent_at', None)                                  # the pre-fix shape: flipped, but sends never finished
    write(crashed, p)
    sent_m15 = []
    h_m15 = Hub(done)
    out_m15 = watch(h_m15, p, t_now, send=lambda to, b: sent_m15.append((to, b)), facts=FACTS, takeable=ALL)
    check('AUDIT-M15: a grill whose sends never went out RESENDS them on the next tick - both DMs, one milestone, '
          'the brief on disk, and the dm_sent_at stamp lands only after the sends',
          len(sent_m15) == 2 and 'ROUND-END 1' in out_m15 and 'ROUND-END 1' in sent_m15[0][1]
          and len([b for pa, b in h_m15.calls if pa == '/api/goal/milestone']) == 1
          and bool(read(p).get('dm_sent_at'))
          and os.path.exists(os.path.join(os.path.dirname(p), 'round_1_end.md')))
    out_m15b = watch(Hub(done), p, t_now, send=lambda to, b: sent_m15.append((to, b)), facts=FACTS, takeable=ALL)
    check('AUDIT-M15: once the stamp is there, the grill sends nothing more (the retry is once, not per tick)',
          len(sent_m15) == 2 and 'opens by itself' in out_m15b)
    crashed2 = dict(read(p))
    crashed2.pop('dm_sent_at', None)
    write(crashed2, p)
    try:                                                              # a job death between the first DM and the stamp
        watch(Hub(done), p, t_now, send=lambda to, b: (_ for _ in ()).throw(RuntimeError('killed mid-DM')),
              facts=FACTS, takeable=ALL)
    except RuntimeError:
        pass
    check('AUDIT-M15: a death in the DMs leaves NO stamp - the next tick retries the sends (stamp-after is what '
          'makes the retry real; stamp-before would strand the round exactly like the old inline block did)',
          not read(p).get('dm_sent_at'))
    out_m15c = watch(Hub(done), p, t_now, send=lambda to, b: sent_m15.append((to, b)), facts=FACTS, takeable=ALL)
    check('AUDIT-M15: after a half-sent death the next tick sends BOTH DMs and stamps',
          len(sent_m15) == 4 and 'the sends retry' in out_m15c and bool(read(p).get('dm_sent_at')))
    check('GRILL-NEVER-WAITS: in GRILL each feed keeps the floor; a non-feed author none',
          room('engine', [], read(p)) == GRILL_FLOOR and room('forge', [], read(p)) == GRILL_FLOOR
          and room('site', [], read(p)) == 0)
    g = read(p)['grill_at']
    fl = grill_floor('engine', done, read(p))                   # GRILL-FLOOR-RATE: the floor follows the round's pace
    spent = [row(5000 + i, 'engine', 'todo', at=g) for i in range(fl)]
    check('GRILL-NEVER-WAITS: the floor counts only rows posted since the grill began',
          room('engine', spent + done, read(p)) == 0 and room('forge', spent + done, read(p)) == grill_floor('forge', spent + done, read(p)))
    # AUDIT-FIX(t_261206210514a3c0e5) 1/9: a free phone card with no phone claim/answer on record, or a phone
    # whose claim expired, is a stall - the free card is never silently 'no stall'.
    check('PHONE-STALL: a free phone card with no phone claim/answer on record is a stall',
          phones_stalled([{'status': 'todo', 'assignee': None}, {'assignee': 'phone-1', 'status': 'done'}],
                         now=t_now, takeable=ALL) != '')
    check('PHONE-STALL: an expired phone claim is not a seat at work (its claimed_at is the last activity)',
          phones_stalled([{'status': 'todo', 'assignee': None},
                          {'status': 'claimed', 'assignee': 'phone-1',
                           'claim': {'until': now_iso(t_now - 3600)}, 'claimed_at': now_iso(t_now - 1800),
                           'updated_at': now_iso(t_now - 60)}], now=t_now, takeable=ALL) != '')
    keep = dict(read(p))
    out3 = watch(Hub(done), p, t_now + (GRILL_MAX_MIN - 1) * 60, send=lambda to, b: sent.append((to, b)), facts=FACTS,
                 takeable=ALL)
    check('GRILL-NEVER-WAITS: a grill younger than its clock stays GRILL', read(p)['state'] == 'grill' and len(sent) == 2)
    out4 = watch(Hub(delivered_board(done, t_now + GRILL_MAX_MIN * 60)), p, t_now + GRILL_MAX_MIN * 60,
                 send=lambda to, b: sent.append((to, b)), facts=FACTS, takeable=ALL)
    s_auto = read(p)
    check('GRILL-NEVER-WAITS: at its clock the watch opens round 2 by itself, sends no DM, keeps round 1',
          s_auto['round'] == 2 and s_auto['state'] == 'open' and s_auto['last']['round'] == 1 and len(sent) == 2
          and 'GRILL-NEVER-WAITS' in out4 and 'auto after' in s_auto['why'])
    # SEATS-BY-DELIVERY (row t_261122134745b91235): the SAME clock on the SAME board, but nobody delivered in the
    # hour. Red on master: master opened round 2 off a state word while 30 cards sat unanswered - what round 32 did.
    _d0 = delivery(done, t_now + GRILL_MAX_MIN * 60, takeable=ALL)
    check('SEATS-BY-DELIVERY: the grill board reads 0 delivered with cards open, and the refusal names the first '
          'check (agent_ctl.py keep, then the dispatcher log)',
          _d0['delivered'] == 0 and _d0['answers'] == 0 and _d0['open'] > 0 and _d0['unknown'] is False
          and delivery_refusal(_d0).startswith('SEATS-BY-DELIVERY: 0 seats delivered')
          and 'agent_ctl.py keep' in delivery_refusal(_d0) and 'phone_seats.log' in delivery_refusal(_d0))
    _d1 = delivery(delivered_board(done, t_now + GRILL_MAX_MIN * 60), t_now + GRILL_MAX_MIN * 60, takeable=ALL)
    check('SEATS-BY-DELIVERY: one answer that landed inside the hour delivers the round (the gate is output, not '
          'a mood), and an unreadable board is unknown, never a refusal',
          _d1['delivered'] == 1 and delivery_refusal(_d1) == '' and delivery_refusal(delivery(None)) == '')
    write(keep, p)
    msg = next_round('cards carry the playbook top 3', p, t_now)
    s2 = read(p)
    check('next opens round 2 from now and keeps the last round', s2['round'] == 2 and s2['state'] == 'open'
          and s2['started'] == '2026-11-18T23:00:00Z' and s2['last']['round'] == 1 and 'round 2' in msg)
    check('round 2 counts only its own rows', room('engine', done, s2) == 1000)

    class DeadHub(Hub):                                              # the hub refuses the milestone; the round must not care
        def call(self, path, body=None):
            if path == '/api/goal/milestone':
                raise RuntimeError('hub down')
            return Hub.call(self, path, body)
    p3 = os.path.join(tempfile.mkdtemp(), 'round.json')
    write(dict(FIRST, round=3, started='2026-11-18T21:00:00Z'), p3)
    out5 = watch(DeadHub(done), p3, t_now, send=lambda to, b: sent.append((to, b)), facts=FACTS, takeable=ALL)
    check('HEALTH-MILESTONE-IN-LOOP: a refused goal post still ends the round, still DMs both feeds, and says so',
          read(p3)['state'] == 'grill' and len(sent) == 4 and 'did not post' in out5 and 'ROUND-END 3' in out5)
    print('ROUND SELFTEST %d/%d' % (sum(ok), len(ok)))
    return all(ok)


def main(argv):
    if '--selftest' in argv:
        return 0 if selftest() else 1
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    from cc import Hub
    hub = Hub('engine')
    if argv[:1] == ['watch']:
        print(watch(hub))
    elif argv[:1] == ['next']:
        i = argv.index('--why') if '--why' in argv else -1
        why = argv[i + 1] if 0 <= i < len(argv) - 1 and not str(argv[i + 1]).startswith('--') else ''  # AUDIT-FIX +1 (main, T40): '--why --force' has no why text, the flag is not the why
        if not why:
            print('next needs --why "<the change the grill made>"')
            return 2
        src = {}
        rows = free_rows(hub, src)
        if rows is None:                             # an unreadable board is AMBER here too, never a blind open (rows=None to next_round meant 'no board read')
            print('next: AMBER - the board could not be read (%s); nothing opened' % src.get('error'))
            return 1
        print(next_round(why, rows=rows, force=('--force' in argv)))
    else:
        st = read()
        src = {}
        rows = free_rows(hub, src, started=st.get('started'))
        if rows is None:
            print('round %d %s: AMBER - the board could not be read (%s); nothing counted' % (st['round'], st['state'],
                                                                                            src.get('error')))
            return 1
        c, newest = counts(rows, st)
        print('round %d %s from %s: %s; newest %s; room engine %d forge %d; rows from the %s, %ss old'
              % (st['round'], st['state'], st['started'], json.dumps(c), newest, room('engine', rows, st),
                 room('forge', rows, st), src.get('source'), src.get('age_s')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
