#!/usr/bin/env python
"""lead_queue.py - what engine can take NOW, ranked (SuperLeader part 1, engine 11-21).

Why: the admin's corrections 11-08..11-21 were led by one class, ~40 of 255: engine idle or waiting with work left
(plans/SL_A_SELF_AUDIT_1121.md). "Waiting is a sin; does a superleader wait?" (11-21). A turn used to end when engine
stopped writing. This tool prints the next work engine owns, from the live sources, so "what next" is a reading and
never a memory:
  1 RED      the harness's RED lines (a live fault: fix it or hand it to its owner now), and an alarm that keeps
             arriving (dm/<word> <subject>, from the seats' DM records: its source still sends - FLEET-FIRE)
  2 FIX      engine's own rows the lander sent back (the newest note starts 'FIX '): a branch that cannot land
             until engine merges, re-runs and posts a new READY (FIX-FIRST, 11-23: one sat 1.5 h listed as plain MINE)
  2 DECIDE   rows waiting on engine's decision (a HELP DECIDE note on a row engine created, newest note)
  3 MINE     engine's own open rows (assignee engine; the screen_runner job's RSI-CARD screens are its queue, not mine),
             plus a row landed in the last day whose newest CODEX-VERIFY FAIL has no answer after it (CODEX-ON-LAND)
  4 READ     study rows engine created that carry a READY artifact to read and fold in
  5 AMBER    the harness's AMBER lines, and a guard that refused work (guards/guard_new, guard_watch's reading)
  8 STARVED  a live seat with nothing done whose own run-gate runs gave up BUSY (exit 75) in the last 6 h: it is starved
             by the gate, not dead - a wait, never a reseat (STUCK-SEAT-TRUTH; the two STUCK shapes say this instead)
Reads only. One line per item, `--json` for machines, `--selftest` on planted readings.

    python -X utf8 -B tools/lead_queue.py
"""
import json
import os
import re
import sys
import time
from state_io import replace as _safe_replace

LEAD = 'engine'
RANK = {'RED': 1, 'STUCK': 1, 'IDLE': 1.2, 'FIX': 1.5, 'DECIDE': 2, 'BRIEF': 3, 'MINE': 4, 'READ': 5, 'AMBER': 6,
        'THIN': 6.5, 'LANE': 7, 'PARKED': 7.5, 'STARVED': 8}
# QUEUE-IDLE (engine 11-24 07:0xZ, LEAD-SKILLS-STUDY t_2611240646512a0658; the admin 00:3x AM local: "list the agents you
# have under you that are idle"): fleet-doctor's cockpit puts IDLE first ("up, and holding no task: its next task is the
# lead's job, now") and keeps every agent at a depth of 2; this queue showed reds, rows and ambers but never an idle agent,
# so engine_helper2, gemini_paid and the free seats waited unseen until the admin asked. A live agent under engine
# (presence within LIVE_S) holding no open row is IDLE, one holding one row is THIN. Leads, the bot and the phones (they
# take their own cards) are left out.
LIVE_S = 900
NOT_UNDER = {'engine', 'site', 'site2', 'bot', 'engine_standin', 'phone_runner', 'phone'}
# STUCK-SEATS (engine 11-27 5:5x AM local, row t_261127110800f22b84): the four free Hermes seats finished 0 rows in 32 h
# (FREE-SEATS-DEAD t_26112708172511a1e2) and the queue still read "THIN rigel holds 1 open row" - a seat holding a row that
# can never move looked exactly like a seat about to finish one. A live seat whose EVERY open row is blocked or claimed with
# an expired claim, the youngest of those stalls over 2 h old, and nothing finished in 12 h, is STUCK: dead, not busy.
STUCK_S = 2 * 3600          # how long every one of its open rows must have been unable to move
DONE_S = 12 * 3600          # ... and how long since it last finished anything (no done row at all counts as never)
# STUCK-2 (forge 11-27 13:3xZ, row t_261127131342c84f8d, measured on the live board 13:43Z): the shape next to it, which
# STUCK-SEATS cannot fire for BY CONSTRUCTION - it needs every open row stalled, and a seat that keeps renewing its leases
# has none. `sirius` held 5 rows all claimed by itself (2 leases live to 14:00Z) and finished nothing for 10 days
# (last done 11-17); `deneb` 3 self-claims, last done 43 h; `altair` 4 (1 live claim, 1 claim released back to todo,
# 2 blocked), last done 74 h. All three read as nothing at all in the queue, because a seat holding 2+ rows gets no IDLE
# or THIN line, while `rigel` (1 self-claim, last done 4.2 h) is the healthy case that must stay THIN. So: a live seat
# that took every open row itself and has finished nothing for DONE_S is stuck too - alive enough to claim, dead enough
# to finish nothing. CLAIM_MIN=2 because one row held is exactly what THIN already says.
CLAIM_MIN = 2               # ... how many rows it must be holding for this shape to say anything
# STUCK-SEAT-TRUTH (row t_261204014612a5c8cc, measured 01:37Z): the queue printed "STUCK sirius: 4 claimed, last done
# 18.2 h ago | reseat its rows" while sirius was noting its rows at 00:24-00:55Z and its cpu runs had given up BUSY
# (the gate's exit 75) on a gate jammed until 01:26Z. STUCK counts DONE rows only, so a seat the gate starved read as a
# dead one and the line asked for a needless reseat of live work. Both STUCK shapes now ask the gate first: one or more
# of the seat's own gate ends in the last 6 h with exit 75 says STARVED, and the line names the starvation.
GATE_WINDOW_S = 6 * 3600    # how far back the gate ledger is read for the seat's busy give-ups
GATE_EXIT_BUSY = 75         # b4l_run's EXIT_BUSY: the run waited its max and never started (its ledger line is `busy`)


def _epoch(txt):
    """an ISO stamp ('2026-11-27T12:22:37Z' or +00:00) -> epoch seconds, None when unreadable"""
    import calendar
    try:
        return float(calendar.timegm(time.strptime(str(txt)[:19], '%Y-%m-%dT%H:%M:%S')))
    except (TypeError, ValueError):
        return None


def _ago(secs):
    """how long ago, worded for the queue line"""
    secs = max(0.0, float(secs))
    if secs >= 86400:
        return '%.1f days ago' % (secs / 86400.0)
    if secs >= 3600:
        return '%.1f h ago' % (secs / 3600.0)
    return '%d min ago' % (secs / 60.0)


def _stall_s(t, now):
    """how long this open row has been unable to move, or None when it can: a BLOCKED row since its last change, a CLAIMED
    row since its claim expired. A fresh claim, a running row and a todo row answer None (they can still move)."""
    st = str(t.get('status') or '')
    if st == 'blocked':
        ts = _epoch(t.get('updated_at'))
        return None if ts is None else now - ts
    if st == 'claimed':
        until = _epoch((t.get('claim') or {}).get('until'))
        return None if until is None or until >= now else now - until
    return None


def _self_held(t, who):
    """did THIS seat take this open row itself? True when it holds the claim, or when it claimed the row once (claimed_at
    is kept when a claim is released) and still owns it as assignee - the shape STUCK-2 needs, since a released claim is
    the seat giving work back, not waiting for it. A row merely assigned and never claimed answers False: that is the
    lead's routing, not the seat claiming."""
    if not who:
        return False                                    # never match a row that carries no claim.by at all
    if str((t.get('claim') or {}).get('by') or '') == who:
        return True
    return bool(t.get('claimed_at')) and str(t.get('assignee') or '') == who


def _hhmm(ep):
    """an epoch -> 'HH:MMZ', the hour a gate run gave up (the queue speaks UTC, as the rows do)"""
    return time.strftime('%H:%MZ', time.gmtime(ep))


def gate_path(path=None):
    """the run gate's ledger, found the way b4l_run.py finds it (B4L_RUN_GATE_DIR, else ~/B4L/run_gate)"""
    if path:
        return path
    root = os.environ.get('B4L_RUN_GATE_DIR') or os.path.join(os.path.expanduser('~'), 'B4L', 'run_gate')
    return os.path.join(root, 'runs.jsonl')


def gate_ends(path=None, now=None, window_s=GATE_WINDOW_S, chunk=1 << 20):
    """[(epoch, agent)] of the run gate's GIVE-UPS inside the window, read from the ledger's END in chunks. A give-up is
    written two ways and both count: a `busy` record (b4l_run.py:668 - the run waited its max and never started, and the
    caller's own exit becomes 75) and an end line carrying exit 75, should another writer record it that way (measured
    12:42Z: the live 10 MB ledger holds 463 busy records and NOT ONE end line with exit 75, so the brief's field is the
    rarer of the two). The live ledger is ~10 MB (one land's plan writes 150 lines), so reading it whole would cost seconds
    on every queue print, and the read stops once a chunk's oldest stamp is past the window. A line cut by a chunk edge is
    finished by the next chunk (never lost, never counted twice). A missing or unreadable ledger is no gate history, never
    a crash."""
    now = time.time() if now is None else now
    path = gate_path(path)
    try:
        size = os.path.getsize(path)
    except OSError:
        return []
    out, tail, floor = [], b'', None
    try:
        f = open(path, 'rb')
    except OSError:                     # present but unreadable (a lock, another user's file): no history, no crash
        return out
    with f:
        pos = size
        while pos > 0:
            step = min(chunk, pos)
            pos -= step
            try:
                f.seek(pos)
                blob = f.read(step) + tail
            except OSError:             # a read that fails mid-file keeps the give-ups it already counted
                return out
            lines = blob.split(b'\n')
            tail = lines.pop(0) if pos > 0 else b''
            oldest = None
            for raw in lines:
                if b'"busy"' not in raw and b'"end"' not in raw:
                    continue
                try:
                    d = json.loads(raw.decode('utf-8', 'replace'))
                except (ValueError, RecursionError):     # a 5000-deep nest is valid JSON and over the parser's limit
                    continue
                if not isinstance(d, dict):     # '[1, 2]' or '"busy"' is valid JSON and no record: skip it, never crash
                    continue
                ev = str(d.get('ev') or '')
                if ev == 'end':
                    try:
                        if int(d.get('exit')) != GATE_EXIT_BUSY:
                            continue
                    except (TypeError, ValueError):
                        continue
                elif ev != 'busy':
                    continue
                ep = _epoch(d.get('at'))
                if ep is None:
                    continue
                oldest = ep if oldest is None else min(oldest, ep)
                if now - window_s <= ep <= now + 300:    # a future stamp is no history (clock skew aside)
                    out.append((ep, str(d.get('agent') or '')))
            if oldest is not None:
                floor = oldest if floor is None else min(floor, oldest)
            if floor is not None and floor < now - window_s - 3600:
                break                                     # the rest of the ledger is older than the window
    return out


def starved_map(now=None, path=None, window_s=GATE_WINDOW_S, chunk=1 << 20):
    """{agent: (n, last epoch)} of the seat's own run-gate give-ups inside the window (pure on gate_ends)"""
    out = {}
    for ep, agent in gate_ends(path, now, window_s, chunk):
        if not agent:
            continue
        n, last = out.get(agent, (0, 0))
        out[agent] = (n + 1, max(last, ep))
    return out


def starved_words(hit, rows=''):
    """the STARVED line's words for a (n, last epoch) gate reading, keeping the row state the STUCK line would have said: a
    seat can hold dependency-blocked rows AND starved runs, and that count is the router's business either way"""
    w = '%d run(s) gave up busy in the run gate (last %s)' % (int(hit[0]), _hhmm(hit[1]))
    return '%s, %s' % (w, rows) if rows else w


# the hub's presence names a seat by its star name, the board by its hub name (route_row assigns router1, not rigel)
ALIAS = {'rigel': 'router1', 'deneb': 'router2', 'altair': 'router3', 'sirius': 'router4', 'orion': 'orion', 'lyra': 'lyra',
         'vega': 'vega', 'polaris': 'opencode1', 'capella': 'opencode2', 'antares': 'opencode3'}


# QUEUE-STOPPED (engine 11-24 4:5x AM local, measured): after the 3:45 AM crash the hub marked capella, lyra, nous1, orion
# and vega 'active' again with a fresh last_seen, and the queue's top read 5 IDLE seats; agent_ctl's own snapshot (its
# process read, agent_ctl_list.json) says running False for all five - they are dormant. A presence the snapshot calls
# stopped is not an idle agent; the snapshot counts only while under SNAP_FRESH_S old.
SNAP_FRESH_S = 1800


def drop_stopped(agents, snap, now=None):
    """the presence rows minus the agents agent_ctl's snapshot lists as not running (pure). `snap`: agent_ctl_list.json
    ({t, doc: {agents: [{name, running}]}}); an old or missing snapshot drops nothing."""
    now = time.time() if now is None else now
    try:
        age = now - float((snap or {}).get('t') or 0)
        if not 0 <= age < SNAP_FRESH_S:                 # too old, or dated in the future (Codex verifier, efaad465)
            return list(agents or [])
        stopped = {str(a.get('name')) for a in ((snap or {}).get('doc') or {}).get('agents') or []
                   if isinstance(a, dict) and a.get('running') is False}
    except Exception:                                    # noqa: BLE001 - a malformed snapshot drops nothing, never all IDLE lines
        return list(agents or [])
    stopped |= {ALIAS[n] for n in stopped if n in ALIAS}
    return [a for a in agents or [] if str(a.get('name') or '') not in stopped]


# QUEUE-PARKED (engine 11-27 08:0xZ, measured): the queue printed IDLE for capella, antares, orion, lyra and vega ("live 0
# min ago, holds no open row | give it a row now"), engine routed a row to capella on that line, and it would have sat
# untouched. They are the admin's parked desktop seats (SEAT-STOP 11-17 until THE-FIBER): running on the desktop, no DM
# waiter, and no log written for 6.8-10 days. The presence says 'active' with a fresh last_seen whenever the desktop app
# beats, so the LIVE_S test calls them live; agent_ctl's own snapshot has the truth. A parked seat is not an idle agent.
PARKED_LOG_AGE_S = 86400


def parked_seats(snap):
    """{name: days since its log} for the seats the snapshot shows parked: no DM waiter, still a running process, and no log
    written for over PARKED_LOG_AGE_S (pure). A seat agent_ctl calls not running is stopped, not parked (drop_stopped's
    work); a seat with no waiter yet but fresh logs (one that just started) is live work. A missing or odd snapshot parks
    nobody."""
    out = {}
    try:
        rows = ((snap or {}).get('doc') or {}).get('agents') or []
    except Exception:                                    # noqa: BLE001 - a malformed snapshot parks nobody
        return out
    for a in rows:
        # SEAT-HELD (engine_helper 12-04, row t_2612041143205b2478): a seat whose plan is out of quota (agent_ctl health 'limited')
        # takes no row either: IDLE-ROUTE and the queue must not call it idle. No log age says how long: None (from_idle names
        # these seats on a line of their own, never in the parked days).
        # ROUTE-DORMANT (engine 12-10, row t_261210014157ab1f38): a DORMANT seat (paused: the night window, a press) takes no row
        # either - the hub answers 409 'cannot take rows now: paused by night', and at 02:15Z that one refusal broke idle_route's
        # whole pass after two hand-offs, so polaris and capella got nothing.
        # ROUTE-DEAF (engine 12-10, row t_2612100446008d77bd): a DEAF seat (running, no DM waiter, its wake failed; agent_ctl
        # reads a deaf seat whose own log moved 'working' instead, so deaf = not working and not hearing) takes no row either:
        # gemini_paid read IDLE while deaf and idle_route handed it [REL R-13] at 02:15Z and CONC-BUDGET at 03:49Z - 3 claims,
        # 0 notes. Once agent_ctl reads it awake (the doctor's hourly heal) it is routable again.
        if isinstance(a, dict) and a.get('health') in ('limited', 'dormant', 'deaf') and a.get('running') is not False and str(a.get('name') or ''):
            out[str(a['name'])] = None
            continue
        if not isinstance(a, dict) or bool(a.get('waiter')) or a.get('running') is False:
            continue
        try:
            age = float(a.get('log_age_s'))
        except (TypeError, ValueError):
            continue                                     # no log record: nothing to say about how long it has been
        if age > PARKED_LOG_AGE_S:
            n = str(a.get('name') or '')
            if n:
                out[n] = round(age / 86400.0, 1)
    return out


# QUEUE-IDLE-RULES (engine 11-30 10:5x AM local, measured): three wakes running the queue printed IDLE for gemini_paid and
# deneb ("give it a row now"), and engine hand-routed six free-lane cards to them - against the router's own rules in
# route_exclude.json: deneb is on its "never" list (SEAT-STOP, the admin 11-17: the laptop Hermes seats take no new rows) and
# gemini_paid on "no_free" (PAID-NOT-FREE, the admin 11-22: "why spend paid agents of the free fleet?"). agent_table route
# skipped all 11 such seats on 397 of 570 open rows, rightly. The queue now reads the same file: a "never" seat is not IDLE
# (the admin's hold, not idle time), and an idle "no_free" seat is asked for a BUILD row outside the free lane.
EXCLUDE_FILE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'route_exclude.json')


def route_rules(path=None):
    """{'never': set, 'no_free': set} from the router's route_exclude.json; empty sets when it is missing or odd"""
    try:
        with open(path or EXCLUDE_FILE, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return {'never': set(), 'no_free': set()}
    d = d if isinstance(d, dict) else {}
    return {k: {x for x in (d.get(k) or []) if isinstance(x, str)} for k in ('never', 'no_free')}


def from_idle(agents, tasks, now=None, parked=None, rules=None, gate=None):
    """[('IDLE'|'THIN'|'PARKED', name, words, the ask)] for the live agents under the lead (pure). `agents`: the hub's
    presence rows ({name, last_seen}); `tasks`: the open board rows (assignee, claim.by, status); `parked`: the seats
    parked_seats() found - live processes that take no row, so they are never IDLE and get one folded line at the end;
    `rules`: route_rules() (QUEUE-IDLE-RULES), none = no exclusions; `gate`: starved_map() (STUCK-SEAT-TRUTH), none = no
    gate history, so every STUCK line stands as it did."""
    import calendar
    now = time.time() if now is None else now
    rules = rules or {}
    never, no_free = set(rules.get('never') or ()), set(rules.get('no_free') or ())
    parked = {str(k): v for k, v in (parked or {}).items()}
    depth = {}
    open_rows, done_at = {}, {}                       # STUCK-SEATS: the seat's own rows and when it last finished one
    for t in tasks or []:
        st_ = str(t.get('status') or '')
        who = {t.get('assignee'), (t.get('claim') or {}).get('by')} - {None, ''}
        if st_ in ('todo', 'claimed', 'running', 'blocked'):
            for w in who:
                depth[w] = depth.get(w, 0) + 1
                open_rows.setdefault(w, []).append(t)
        elif st_ == 'done':
            ts = _epoch(t.get('done_at') or t.get('updated_at'))
            if ts is not None:
                for w in who:
                    done_at[w] = max(done_at.get(w, 0), ts)
    out = []
    held = []
    for a in agents or []:
        n = str(a.get('name') or '')
        if not n or n in NOT_UNDER or n.startswith('phone_'):
            continue
        d = depth.get(n, 0) + (depth.get(ALIAS[n], 0) if n in ALIAS else 0)
        # QUEUE-PARKED: a seat the admin parked holds no queue slot, whatever its presence says - it takes no row, and a
        # row it still holds is named with it (a stalled row, not a row to queue behind)
        if n in parked:
            held.append((n, parked[n], d))
            continue
        # measured 07:1xZ: dormant seats (capella, orion, nous1) carry a fresh last_seen from the registry sync; the hub's
        # own status says offline. Only an 'active' presence is a running agent.
        status = a.get('status')
        if status is None or str(status) != 'active' or str(a.get('work_status') or '') == 'offline':
            continue
        try:
            age = now - calendar.timegm(time.strptime(str(a.get('last_seen'))[:19], '%Y-%m-%dT%H:%M:%S'))
        except ValueError:
            continue
        if age > LIVE_S:
            continue
        # STUCK-SEATS: every open row it holds is blocked or claimed-expired, the YOUNGEST of those stalls is over STUCK_S
        # old, and it has finished nothing for DONE_S - a dead seat, not a busy one. It is never also THIN.
        mine = list(open_rows.get(n, [])) + (list(open_rows.get(ALIAS[n], [])) if n in ALIAS else [])
        last = done_at.get(n) if n not in ALIAS else max(done_at.get(n, 0), done_at.get(ALIAS[n], 0))
        last = last or None                           # an alias seat with no done row reads 'never', not '20870 days ago'
        no_done = last is None or now - last > DONE_S  # both STUCK shapes need this half
        stalls = [_stall_s(t, now) for t in mine]
        gh = (gate or {}).get(n) or ((gate or {}).get(ALIAS.get(n, '')) if n in ALIAS else None)
        if mine and None not in stalls and min(stalls) > STUCK_S and no_done:
            if gh:
                out.append(('STARVED', n, starved_words(gh, '%d rows blocked/expired' % len(mine)),
                            'not a reseat: its runs give up busy in the gate, so its rows are starved, not '
                            'abandoned (route nothing)'))
            else:
                out.append(('STUCK', n, '%d rows blocked/expired, last done %s' % (
                    len(mine), 'never' if last is None else _ago(now - last)),
                    'its rows cannot move: unblock one, or give it a row it can finish (route_row.py)'))
            continue
        # STUCK-2: the seat STUCK-SEATS cannot see by construction - its leases are alive, so nothing is stalled. Every
        # open row was taken by the seat itself (a claim it holds, or one it claimed and released) and it has finished
        # nothing for DONE_S: alive enough to claim, dead enough to finish nothing. `None in stalls` keeps shape 1's
        # 2-hour grace its own: when every row is already stalled, shape 1's clock decides and this line stays silent
        # (the brief says CHANGE ONLY: blocked-or-expired - this must not quietly widen it).
        if no_done and None in stalls and len(mine) >= CLAIM_MIN \
                and all(_self_held(t, n) or _self_held(t, ALIAS.get(n, '')) for t in mine):
            if gh:
                out.append(('STARVED', n, starved_words(gh, '%d claimed' % len(mine)),
                            'not a reseat: its runs give up busy in the gate, so it has not abandoned its rows '
                            '(route nothing)'))
            else:
                out.append(('STUCK', n, '%d claimed, last done %s' % (
                    len(mine), 'never' if last is None else _ago(now - last)),
                    'keeps claiming, finishes nothing: reseat its rows to a seat that lands them (route_row.py)'))
            continue
        if d == 0:
            if n in never:
                continue                                 # QUEUE-IDLE-RULES: held by the admin's route_exclude never
            if n in no_free:
                out.append(('IDLE', n, 'live %d min ago, holds no open row (a paid seat: no_free)' % (age // 60),
                            'give it a BUILD row outside the free lane, never a free card (PAID-NOT-FREE; route_row.py)'))
                continue
            out.append(('IDLE', n, 'live %d min ago, holds no open row' % (age // 60), 'give it a row now (route_row.py)'))
        elif d == 1:
            out.append(('THIN', n, 'holds 1 open row', 'queue its next row before this one ends'))
    out_of_quota = sorted(h for h in held if h[1] is None)    # SEAT-HELD: parked_seats gives these no log age
    held = sorted(h for h in held if h[1] is not None)
    if held:
        days = [float(h[1]) for h in held]
        out.append(('PARKED', 'parked',
                    '%d parked seats: %s' % (len(held), ', '.join(n + (' holds %d' % h) if h else n
                                                                  for n, _d, h in held)),
                    'no DM waiter and no log for %.1f-%.1f days: they take no row (the admin SEAT-STOP until THE-FIBER)'
                    % (min(days), max(days)) if min(days) != max(days) else
                    'no DM waiter and no log for %.1f days: they take no row (the admin SEAT-STOP until THE-FIBER)'
                    % min(days)))
    if out_of_quota:
        out.append(('PARKED', 'out-of-quota',
                    '%d seat(s) out of quota: %s' % (len(out_of_quota), ', '.join(n + (' holds %d' % h) if h else n
                                                                                  for n, _d, h in out_of_quota)),
                    'out of quota (their waker holds every DM), paused (dormant) or deaf (no DM waiter, wake failed): they take '
                    'no row until agent_ctl reads them awake (SEAT-HELD, ROUTE-DORMANT, ROUTE-DEAF)'))
    return out


def newest_note(t):
    # ROUTER-NOTES (engine 11-22): the router's and the follow job's lines never state a row's own state (lead_hold too)
    notes = [n for n in (t.get('notes') or []) if isinstance(n, dict)
             and not str(n.get('note') or '').lstrip().startswith(('ROUTED ', 'ROW-FOLLOW'))]
    return max(notes, key=lambda n: str(n.get('at') or ''), default={})


OTHER_LEADS = ('bot', 'site', 'site2')   # BRIEFLESS-LANES (engine 11-22 11:1xZ): a row a job of mine filed in
# another lead's lane is that lead's to brief or block (bot 82618: the sizing re-pin row is blocked on the admin's word)
BRIEF_MIN = 300          # a note this long is a brief; routing and follow-up lines are shorter
BRIEF_GRACE_S = 1200     # a row gets its brief seconds after its create; 20 minutes without one is a lost brief


def briefless(t, now=None):
    """BRIEFLESS (engine 11-22 10:3xZ, measured): BEAT-FUTILITY's brief never landed (its update call was refused) and the
    row bounced among engine, atlas and engine_helper for 4.4 h with a title only - the 'weak task' fault by a lost call.
    True for an open row with no brief file and no note of BRIEF_MIN characters, BRIEF_GRACE_S after its first note."""
    import calendar
    import time as _t
    if t.get('brief_rel'):
        return False
    notes = [n for n in (t.get('notes') or []) if isinstance(n, dict)]
    # STUDY-FED (engine 12-01 ~7:0x AM local, measured): the queue listed 4 STUDY rows grown by STUDY-GROW as 'nobody can
    # take it; write the brief'. Nobody takes an LM-AIM study row: the phones take its question's cards, and the row's
    # question IS its brief. A STUDY row with the machine's WAITS note is fed, not briefless.
    if str(t.get('title') or '').startswith('STUDY ') and any(
            str(n.get('note') or '').startswith('WAITS (machine') for n in notes):
        return False
    if any(len(str(n.get('note') or '')) >= BRIEF_MIN for n in notes):
        return False
    # QUEUE-BUILT-NOT-BRIEFLESS (engine 12-06, measured): 7 of engine's own built rows, each with a READY line and every
    # note under BRIEF_MIN, were listed at every wake as 'nobody can take it'. A READY line means the row is built.
    if any(re.match(r'\s*READY\s+\S+\s+[0-9a-f]{7,40}\b', str(n.get('note') or '')) for n in notes):
        return False
    first = min((str(n.get('at') or '') for n in notes if n.get('at')), default='') or str(t.get('created_at') or '')
    try:
        age = (now or _t.time()) - calendar.timegm(_t.strptime(first[:19], '%Y-%m-%dT%H:%M:%S'))
    except ValueError:
        return False
    return age >= BRIEF_GRACE_S


# QUEUE-HUB-BUDGET (engine 11-24 9:0x AM local, measured): with the internet past the router at 30 % loss and ~630 ms
# (the router itself at 0 % / 2 ms), one row read took ~20 s, and this step reads every briefless row of mine in turn -
# lead_queue ran past 580 s twice and the wake got no queue. The reads now take one try with a short timeout inside one
# budget; a row past it is '(unread)' this run, which is never called briefless (the same rule as an unread row before).
FULL_NOTES_BUDGET_S = 60.0
BOARD_BUDGET_S = 90             # QUEUE-OFFLINE: the board read and the harness each get this long on a sick link


def capped(fn, seconds):
    """fn() in a daemon thread, its result within `seconds`, else TimeoutError; the thread never holds the exit"""
    import threading
    box = {}

    def run():
        try:
            box['v'] = fn()
        except BaseException as e:                       # noqa: BLE001 - handed back to the caller
            box['e'] = e
    th = threading.Thread(target=run, daemon=True)
    th.start()
    th.join(seconds)
    if th.is_alive():
        raise TimeoutError('')
    if 'e' in box:
        raise box['e']
    return box.get('v')
FULL_NOTES_TIMEOUT_S = 15
# CODEX-ON-LAND (engine 11-29 2:0x AM local, measured: ROW-WAITS d2ffdc0a landed 40 s after a CODEX-VERIFY FAIL engine
# never read, and the finding was a real unsafe-direction bug fixed in ROW-WAITS-2): the verifier's own record plus the
# row's notes name each landed row whose NEWEST FAIL nobody answered. The record is local (fail_signal writes it); the
# notes are read only for the rows it names.
CODEX_RECORDS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'records', 'codex_verify.jsonl')
LANDED_S = 24 * 3600
# ANSWERED-CACHE (engine 11-30 ~2:3x AM local, measured: 31 of 68 MINE lines read 'row notes unread this run' - the 60 s notes
# budget ran out on a slow hub, so FAILs the lead had already answered with DECIDED notes came back on every run, and each run
# re-read every row's notes). A (row, FAIL time) judged answered is remembered here and never read again; a NEWER FAIL on the
# same row has a new key, so it is read as before.
ANSWERED_CACHE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'state', 'codex_answered.json')


def _answered_load(path=None):
    try:
        d = json.load(open(path or ANSWERED_CACHE, encoding='utf-8'))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _answered_save(d, path=None):
    p = path or ANSWERED_CACHE
    try:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        tmp = p + '.tmp'
        json.dump(d, open(tmp, 'w', encoding='utf-8'))
        _safe_replace(tmp, p)
    except (OSError, TypeError):
        pass                                            # a cache that cannot be written costs one re-read, never a line


SNAP_MAX_S = 1800


def board_rows(read_hub, snap=None, max_age_s=SNAP_MAX_S):
    """QUEUE-SNAPSHOT (engine 11-26 1:4x PM local, measured: two wakes printed 'the board is UNREAD (no answer in 90 s)'
    while one-row hub reads answered in ~1 s - lead_clock.read_hub pages the whole board, 72,688 rows, and that read alone
    ran past 280 s): the rows come from the laptop's board snapshot (tools/board_snapshot.py, every row, refreshed every
    few minutes) when it is at most max_age_s old; only an old or missing snapshot pages the hub as before. The notes the
    queue needs still come live (with_full_notes).
    RSI-CARD-SHORT (engine 11-28): the copy keeps a closed RSI card a day, and a laptop seat's newest done row is often one
    (2,925 of the 39,167 cards past a day were engine's, 155 atlas's), so the STUCK line's 'last done ...' reads the copy's
    tally too (stand-in rows: assignee, status and close hour). Only from_idle reads done rows; the rest read open rows."""
    if snap is None:
        try:
            import board_snapshot as BS
            snap = lambda: BS.rows(statuses=None, lane=None, max_age_s=max_age_s, fallback=lambda: None, tally=True)
        except Exception:                                  # noqa: BLE001 - no snapshot module: the hub read, as before
            snap = lambda: None
    try:
        rows = snap()
    except Exception:                                      # noqa: BLE001 - an unreadable snapshot: the hub read
        rows = None
    return rows if rows is not None else read_hub()[0]


def with_full_notes(tasks, lead=LEAD, get=None, budget_s=FULL_NOTES_BUDGET_S, clock=None, goals=()):
    """the board's list read carries no full notes, so a row of mine with no brief file gets its own read (a few rows),
    within budget_s in all (QUEUE-HUB-BUDGET)"""
    import time as _tm
    clock = clock or _tm.time
    if get is None:
        sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
        import cc
        hub = cc.Hub(lead)

        def get(tid):
            r = hub.call('/api/v2/tasks/%s' % tid, tries=1, timeout=FULL_NOTES_TIMEOUT_S) or {}
            return r.get('task', r)
    end = clock() + budget_s
    out = []
    for t in tasks or []:
        briefless_mine = (t.get('created_by') == lead and not t.get('brief_rel') and t.get('status') in ('todo', 'blocked')
                          and 'RSI-CARD' not in str(t.get('title') or ''))
        # DECIDE-WIDE: a blocked row the lead decides is read too, so its HELP DECIDE is seen
        blocked_mine = (t.get('status') == 'blocked' and _decides(t, lead, goals) and 'RSI-CARD' not in str(t.get('title') or ''))
        if briefless_mine or blocked_mine:
            if clock() >= end:                             # QUEUE-HUB-BUDGET: past the budget, unread this run
                out.append(dict(t, brief_rel='(unread)'))
                continue
            try:
                full = get(t['id']) or {}
                notes = [{'at': e.get('at'), 'note': str((e.get('data') or {}).get('note') or '')}   # the row's notes are its
                         for e in (full.get('events') or []) if isinstance(e.get('data'), dict)          # events' data.note
                         and (e.get('data') or {}).get('note')]
                t = dict(t, notes=notes or full.get('notes') or t.get('notes') or [])
            except Exception:                                  # noqa: BLE001 - an unread row is never called briefless
                t = dict(t, brief_rel=t.get('brief_rel') or '(unread)')
        out.append(t)
    return out


def codex_records(path=None):
    """[dict] of the verifier's own records (records/codex_verify.jsonl: at, row, sha, verdict, model, n_findings,
    seconds), a torn line skipped; [] when the file cannot be read - no records is no invented line"""
    out = []
    try:
        with open(path or CODEX_RECORDS, encoding='utf-8', errors='replace') as f:
            for ln in f:
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    d = json.loads(ln)
                except (ValueError, RecursionError):
                    continue
                if isinstance(d, dict):
                    out.append(d)
    except OSError:
        return []
    return out


def _task_notes(full):
    """[{at, note}] of a hub task answer (its events' data.note, or its notes), the shape the queue reads"""
    if not isinstance(full, dict):
        return []
    notes = [{'at': e.get('at'), 'note': str((e.get('data') or {}).get('note') or '')}
             for e in full.get('events') or []
             if isinstance(e.get('data'), dict) and 'note' in e.get('data', {})]
    return notes or full.get('notes') or []


def _affirmed_at(s, start, end=None, after=True):
    """True when the clause around the word at start..end carries no 'not'/'never' before it and no 'not'/'never'/
    'wrong'/'invalid'/'incorrect' right after it. A clause also ends at a contrast ('but', 'however', 'yet'), so
    'not fixed before, but fixed now' affirms the second fix and 'PASS was not valid, but PASS is valid now' the second
    PASS (pure)"""
    end = start + 1 if end is None else end
    cuts = [s.rfind(ch, 0, start) for ch in '.!?;\n']
    cuts += [m.end() for m in re.finditer(r'\b(?:but|however|yet|although|though)\b', s[:start], re.I)]
    left = max(cuts) if cuts else -1
    pre = s[left + 1:start]
    if re.search(r'(?i)\b(?:not|never)\b', pre):
        return False
    tail = pre[pre.rfind(',') + 1:]          # 'no' applies to its own comma-free clause: 'no changes were applied'
    if re.search(r'(?i)\bno\b', tail):
        return False
    if not after:
        return True
    nxt = re.search(r'[.!?;\n]|\b(?:but|however|yet|although|though)\b', s[end:], re.I)
    after = s[end:end + nxt.start()] if nxt else s[end:]
    return re.search(r'(?i)\b(?:not|never|wrong|invalid|incorrect)\b', after) is None


def _affirmed(text, word, ignore_case=True):
    """True when `word` appears at least once in a clause with no denial around it (pure)"""
    s = str(text or '')
    flags = re.I if ignore_case else 0
    return any(_affirmed_at(s, m.start(), m.end()) for m in re.finditer(r'\b' + re.escape(word) + r'\b', s, flags))


UNRELATED_DONE = re.compile(r'(?i)\b(?:tests?|work|review|checks?|build|runs?|paperwork|cleanup|housekeeping)\s+(?:\w+\s+){0,2}$')


def _investigation_open(s):
    """True when ANY investigation mention in the decision is not completed: 'investigate issue A; investigation of
    issue B complete' is open (A), 'investigate; done with tests' is open ('done with' is no completion), while
    'investigation into the issue is complete; fix applied' is complete (pure)"""
    s = str(s or '')
    for m in re.finditer(r'(?i)\binvestigat\w*', s):
        after = s[m.end():m.end() + 80]
        cut = re.search(r'[;\n]|\.(?:\s|$)', after)
        seg = after[:cut.start()] if cut else after
        if not re.search(r'(?i)\b(?:is|was|has\s+been)?\s*'
                         r'(?:complete|completed|done|finished|concluded)\b(?!\s+(?:with|for|by|in)\b)', seg):
            return True
    return False


def _fix_says_done(s):
    """True when a DONE about the FIX is affirmed; 'tests done' is a test result, not the fix (pure)"""
    for m in re.finditer(r'(?i)\bDONE\b', s):
        if UNRELATED_DONE.search(s[:m.start()]):
            continue
        if _affirmed_at(s, m.start(), m.end()):
            return True
    return False


def _resolution_denied(up):
    """True when the LAST resolution word in the note is denied: a later 'fixed now' or valid PASS wins over an earlier
    denial, and a later 'not applied' wins over an earlier resolution. READY and a bare 'fix' are not resolutions ('ready
    for investigation', 'needs a fix'); a 'tests done' is not the fix (pure)"""
    s = str(up or '')
    last = None
    for m in re.finditer(r'(?i)\b(?:FIXED|APPLIED|IMPLEMENTED|MADE|DONE|LANDED|MERGED|RESOLVED|CLOSED|PASS|DISMISSED|'
                         r'ANSWERED)\b', s):
        if m.group(0).upper() == 'DONE' and UNRELATED_DONE.search(s[:m.start()]):
            continue
        last = m
    nofix = None
    for m in re.finditer(r'(?i)\bno\s+fix\b', s):
        if re.match(r'(?i)\s+(?:is|was|were)\s+(?:needed|required|necessary)\b', s[m.end():]):
            continue
        nofix = m
    if last is None:
        return nofix is not None
    if nofix is not None and nofix.start() > last.start():
        return True
    return not _affirmed_at(s, last.start(), last.end())


def _answer_after(notes, at):
    """True when a note AFTER the verifier's `at` answers its FAIL: a FIX round ('FIX ...'), an affirmed DECIDED
    marker ('DECIDED: ...' at a line start or mid-line after a sentence), a later CODEX-VERIFY PASS or DISMISSED, and the
    fleet's other answer forms ('ANSWER to CODEX-VERIFY ...', 'SEEN: codex FAIL ... answered ...') - never their negated
    forms ('not DISMISSED', 'not fixed yet', 'FAIL; previous PASS'); the newest FAIL otherwise stands (pure)"""
    answered = False
    for n in notes or []:
        if str(n.get('at') or '') <= str(at or ''):
            continue
        text = str(n.get('note') or '').lstrip()
        up = text.upper()
        head = up.splitlines()[0] if up else ''
        fail_text = re.sub(r'(?i)\bno\s+fail\b|\bFAIL\s+(?:was|is|has\s+been)?\s*not\s+'
                           r'(?:found|detected|observed|present|there)\b'
                           r'|\bFAIL\s+has\s+not\s+been\s+(?:found|detected|observed|present)\b', ' ', up)
        fail_verdict = re.search(r'(?im)^\s*FAIL\b|[:;]\s*FAIL\b|\bFAIL\s*:\s*(?:regression|found|detected|remains?|stands?|persists?|still|again)\b|(?<!\bTHE )\bCODEX-VERIFY\s+FAIL\b(?!\s+(?:of|above)\b)'
                                 r'|\b(?:but|however|yet|although|though)\s+FAIL\b'
                                 r'|[.!?]\s*FAIL\s*(?:$|[.;!?])'
                                 r'|\bFAIL\s+(?:was\s+|is\s+|has\s+been\s+)?'
                                 r'(?:found|detected|remains?|stands?|persists?|still|again|regression)\b', fail_text)
        if fail_verdict:                            # a later FAIL re-assertion: the newest FAIL stands
            answered = False
            continue
        if (up.startswith('FIX ') and not fail_verdict and not _resolution_denied(up)
                and (any(_affirmed(up, w) for w in ('FIXED', 'APPLIED', 'IMPLEMENTED', 'MADE', 'LANDED',
                                                    'MERGED', 'RESOLVED', 'CLOSED'))
                     or _fix_says_done(up)
                     or (_affirmed(up, 'READY') and not re.search(r'(?i)\bREADY\s+(?:FOR|TO)\b', up)))):
            answered = True
        decided = list(re.finditer(r'(?m)(?:^[ \t]*DECIDED\b|\bDECIDED:)', text))
        if (decided and any(_affirmed_at(text, m.start(), m.end(), after=False) for m in decided)
                and not _resolution_denied(re.sub(r'(?i)\bnot\s+(?:change|alter|touch)\b', ' ', text))
                and not fail_verdict
                and not _investigation_open(text[decided[-1].end():] if decided else '')):
            answered = True
        if head.startswith('CODEX-VERIFY') and not fail_verdict and not _resolution_denied(up):
            if _affirmed(head, 'PASS') or _affirmed(head, 'DISMISSED'):
                answered = True
        if (head.startswith('ANSWER') and 'CODEX-VERIFY' in head and not fail_verdict and not _resolution_denied(up)
                and any(_affirmed(head, w) for w in ('FIXED', 'LANDED', 'RESOLVED', 'DISMISSED', 'ANSWERED',
                                                     'DONE', 'CLOSED', 'IMPLEMENTED'))):
            answered = True
        if (head.startswith('SEEN:') and 'CODEX' in head and not fail_verdict and _affirmed(head, 'ANSWERED')
                and not _resolution_denied(up)):
            answered = True
    return answered


def from_landed(tasks, records=None, lead=LEAD, now=None, get=None, budget_s=FULL_NOTES_BUDGET_S, clock=None,
                cache_path=None):
    """CODEX-ON-LAND (engine 11-29 2:0x AM local, measured: ROW-WAITS d2ffdc0a landed 40 s after a CODEX-VERIFY FAIL
    engine never read, and the finding was a real unsafe-direction bug fixed in ROW-WAITS-2): one MINE line for each row
    landed in the last LANDED_S whose NEWEST PASS/FAIL verifier record is FAIL and that carries no answer after it (a FIX round, a
    DECIDED, or a later PASS); the sender is named. [] when the record cannot be read: never an invented line. `get` (a
    task read) fetches the notes when the board copy carries none; a row past the budget is listed as unread, never
    called answered."""
    import time as _t
    now = now or _t.time()
    clock = clock or _t.time
    recs = codex_records() if records is None else records
    per = {}
    for r in recs or []:
        if not isinstance(r, dict):
            continue
        if str(r.get('verdict') or '').upper() not in ('PASS', 'FAIL'):
            continue                                    # ERROR/SKIPPED are not verdicts: never replace a FAIL
        rid = str(r.get('row') or '')
        if not rid:
            continue
        if rid not in per or str(r.get('at') or '') > str(per[rid].get('at') or ''):
            per[rid] = r
    by = {str(t.get('id')): t for t in tasks or [] if isinstance(t, dict)}
    if get is None and any(t.get('notes') is None for t in by.values()):
        sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
        import cc
        hub = cc.Hub(lead)

        def get(tid):
            r = hub.call('/api/v2/tasks/%s' % tid, tries=1, timeout=FULL_NOTES_TIMEOUT_S) or {}
            return r.get('task', r)
    end = clock() + budget_s
    out = []
    answered = _answered_load(cache_path) if cache_path else {}   # ANSWERED-CACHE: pairs already judged answered (live run)
    grew = False
    for rid, r in sorted(per.items()):
        if str(r.get('verdict') or '').upper() != 'FAIL':
            continue
        t = by.get(rid)
        if not t or str(t.get('status') or '') != 'done':
            continue
        done = _epoch(t.get('done_at') or t.get('updated_at'))
        if done is None:
            continue
        # the verifier runs after the landing: its record's clock is the FAIL's freshness (a row closed 25 h ago
        # whose FAIL landed an hour ago is still unanswered), the task's close only when the record has no time
        rec_at = _epoch(r.get('at'))
        if now - (rec_at if rec_at is not None else done) > LANDED_S:
            continue
        key = '%s|%s' % (rid, r.get('at') or '')
        if key in answered:
            continue
        notes, unread = t.get('notes'), False
        if notes is None and get is not None:
            if clock() >= end:
                notes, unread = [], True
            else:
                try:
                    notes = _task_notes(get(rid))
                except Exception:                       # noqa: BLE001 - an unread row is listed, never called answered
                    notes, unread = [], True
        if notes and (_answer_after(notes, r.get('at')) or wider_answer(notes, r, rid, tasks)):
            answered[key] = _t.strftime('%Y-%m-%dT%H:%M:%SZ', _t.gmtime(now))
            grew = True
            continue
        who = str(t.get('assignee') or t.get('created_by') or '?')
        why = 'CODEX-VERIFY %s FAIL %s on %s (%s finding(s))%s; sender %s; landed %s' % (
            str(r.get('model') or 'verifier')[:20], str(r.get('at') or '')[:19], str(r.get('sha') or '')[:12],
            r.get('n_findings') if r.get('n_findings') is not None else '?',
            ' - row notes unread this run' if unread else ' has no answer after it', who, _ago(now - done))
        out.append(('MINE', rid, str(t.get('title') or '')[:90], why))
    if grew and cache_path:
        _answered_save(answered, cache_path)
    return out


def wider_answer(notes, rec, rid, tasks):
    """QUEUE-ANSWER-RULES (engine 11-29 3:5x AM local, measured): CODEX-ON-LAND listed 6 MINE rows of 11-28 that the
    CODEX-ANSWER job (tools/codex_answer_rows.py) reads as answered - its own builder measured this queue over-listing by
    44 %: a new READY of another sha, an ANSWER note, a fix row filed, a reply naming the verdict, or a CODEX-ANSWER row made
    for it. The queue now asks that same rule, so one answer means one thing on both. A fault in it lists the row (never
    called answered) - '' or the reason"""
    try:
        import codex_answer_rows as CAR
        ns = [{'at': str(n.get('at') or ''), 'note': str(n.get('note') or ''), 'by': str(n.get('by') or '')} for n in notes or []]
        why = CAR.answer_after(ns, str(rec.get('at') or ''), str(rec.get('sha') or ''), rid, tasks)
    except Exception:                                    # noqa: BLE001 - an unreadable rule never answers a FAIL
        return ''
    # only its STRUCTURAL answers count here (a new READY of another sha, a fix row filed, an answer row made): its text
    # forms ('an ANSWER note', 'a reply that names the verdict') would take 'ANSWER to CODEX-VERIFY: not fixed yet' or 'not
    # DISMISSED; needs a fix' as answers - this queue's own negation rules (polaris's CODEX-ON-LAND-VERDICTS) read text
    if str(why).startswith(('a new READY', 'a fix row was filed', 'answered by the row')):
        return why
    # QUEUE-PROSE-ANSWERS (engine 11-29 5:2x AM local, measured): 8 of 9 MINE lines were rows the job had judged answered
    # by a prose reply ('THE TWO CODEX-VERIFY FINDINGS ... ARE FIXED', 'VERIFIED (independent workflow verifier ...)',
    # 'DECIDED (engine, answer to CODEX-VERIFY ...)'). Such a reply counts here only when this queue's own rules pass it:
    # no FAIL verdict in it, its last resolution word not denied, and one resolution word affirmed - so 'not DISMISSED;
    # needs a fix' and 'not fixed yet' stay listed
    return prose_answer(ns, str(rec.get('at') or ''), str(rec.get('sha') or ''))


PROSE_WORDS = ('FIXED', 'DISMISSED', 'ANSWERED', 'VERIFIED', 'RESOLVED', 'LANDED', 'DECIDED', 'KEPT', 'DONE')


SHA_RX = re.compile(r'(?i)\b[0-9a-f]{7,40}\b')   # CODEX-ANSWER 11-29 (:613): a sha may be ALL letters ('deadbeef') or
                                                  # ALL digits; the old both-a-digit-and-a-letter lookahead skipped them, so a
                                                  # reply about another landing looked sha-less and cleared the failure


def prose_answer(notes, at, sha=''):
    """'' or why: a note after `at` that names CODEX-VERIFY and affirms a resolution this queue's negation rules pass;
    when `sha` (the failed record's) is given, a reply that names only other shas answers nothing"""
    for n in notes or []:
        if str(n.get('at') or '') <= str(at or ''):
            continue
        text = str(n.get('note') or '').strip()
        up = text.upper()
        if 'CODEX-VERIFY' not in up or re.match(r'(?i)CODEX-VERIFY\s+\S+\s+(?:PASS|FAIL|ERROR|SKIPPED)\b', text):
            continue                                     # a verifier record itself is not a reply to one
        # the reply's verdict is its first sentence, its parentheses and quoted spans left out: the denial rule read
        # 'NO THIRD ROUND: LANDED AS IS' and a quoted finding '(... NOT DECODED): DISMISSED' as denials (measured 11-29).
        # PROSE-ANSWERS-2 (CODEX-VERIFY of faeeaf25 :592): the quoted spans go BEFORE the sentence split, so a quoted
        # finding 'It fails. Still broken' never cuts the sentence short
        bare = re.sub(r'\([^()]*\)|`[^`]*`|"[^"]*"|(?<![A-Za-z0-9])\'[^\']*\'(?![A-Za-z0-9])', ' ', text)
        head = re.split(r'(?<=[.!?])\s', bare, 1)[0]      # a sentence, not a line: 'fixed' + newline + 'not applied'
        # PROSE-ANSWERS-2 (:588): a reply that names a sha names its subject; when none of its shas is the failed one it
        # is about another landing ('CODEX-VERIFY findings on 1a2b3c4d are FIXED' on a row whose FAIL was on faeeaf25)
        named = [h.lower() for h in SHA_RX.findall(re.sub(r'\([^()]*\)', ' ', text))]   # CODEX-ANSWER 11-29 (:630): the
        # reply's SUBJECT is read from the note with its quotes and backticks kept (a `sha` in backticks is still the
        # subject) and only its parenthesised asides removed - the bare pass above strips the quotes for the denial rule
        if sha and named and not any(h.startswith(sha.lower()) or sha.lower().startswith(h) for h in named):
            continue                                     # CODEX-ANSWER 11-29 (:635): a true prefix only - a reply about
            # faeeaf2abcde must never clear the failure on faeeaf2577c9 just because the first seven characters match
        head = head.upper()
        # PROSE-ANSWERS-2 (:594): any FAIL word in the verdict sentence keeps the row listed ('FIXED, verdict FAIL'),
        # except the negated forms 'no fail' and 'FAIL not found'
        quiet = re.sub(r'\bNO\s+FAIL\w*\b|\bFAIL\w*\s+(?:WAS\s+|IS\s+|HAS\s+BEEN\s+)?NOT\s+(?:FOUND|DETECTED|OBSERVED|PRESENT)\b',
                       ' ', head)
        if re.search(r'\bFAIL(?:S|ED|ING|URE|URES)?\b', quiet):
            continue
        if _resolution_denied(head):
            continue
        hit = next((w for w in PROSE_WORDS if _affirmed(head, w)), None)
        if hit:
            return 'a reply that affirms %s, by %s: %s' % (hit, n.get('by') or '?', text[:70])
    return ''


# DECIDE-WIDE (engine 12-09 04:5xZ, measured): capella's HELP DECIDE on [REL R-15] (00:20Z) waited 4.5 h unseen. Three
# reasons, each read: the board's list rows carry NO notes (only rows the full read below fetches have any, so DECIDE fired
# for engine-created briefless rows alone); the row was created by engine_helper2 though it sits in engine's own goal
# g_release_1209; and engine's own later note was the newest, so 'the newest note starts HELP DECIDE' was false. Now a
# blocked row of a goal engine owns (or one engine created) gets its notes read, and a HELP DECIDE counts until a later
# note answers it (DECIDED / ANSWER), whoever wrote the notes in between.
DECIDE_ANSWERS = ('DECIDED', 'ANSWER')


def help_decide_open(t):
    """the newest HELP DECIDE note on the row that no later DECIDED or ANSWER note answers, else {} (pure)"""
    notes = sorted((n for n in (t.get('notes') or []) if isinstance(n, dict)), key=lambda n: str(n.get('at') or ''))
    ask = None
    for n in notes:
        s = str(n.get('note') or '').lstrip()
        if s.startswith('HELP DECIDE'):
            ask = n
        elif ask is not None and (s.startswith(DECIDE_ANSWERS) or 'DECIDED:' in s):
            ask = None
    return ask or {}


def lead_goals(goals, lead=LEAD):
    """the ids of the active goals the lead owns, from the hub's /api/goals answer (pure)"""
    rows = goals.get('goals') if isinstance(goals, dict) else goals
    return {str(g.get('id')) for g in (rows or []) if isinstance(g, dict) and g.get('owner') == lead
            and str(g.get('status') or 'active') == 'active' and g.get('id')}


def _decides(t, lead, goals):
    """True when the lead answers this row's HELP DECIDE: it created the row or owns the row's goal"""
    return t.get('created_by') == lead or (bool(goals) and str(t.get('goal_id') or '') in goals)


def from_board(tasks, lead=LEAD, now=None, goals=()):
    out = []
    for t in tasks or []:
        st, title = t.get('status'), str(t.get('title') or '')
        if st not in ('todo', 'claimed', 'running', 'blocked'):
            continue
        last = str(newest_note(t).get('note') or '')
        if (t.get('created_by') == lead and 'RSI-CARD' not in title and st in ('todo', 'blocked')
                and str(t.get('lane') or '') not in OTHER_LEADS and briefless(t, now)):
            out.append(('BRIEF', t['id'], title[:90], 'no brief file and no brief note: nobody can take it; write the brief'))
        elif _decides(t, lead, goals) and help_decide_open(t):
            ask = str(help_decide_open(t).get('note') or '')
            out.append(('DECIDE', t['id'], title[:90], ask[:120]))
        elif t.get('assignee') == lead and 'RSI-CARD' not in title and last.startswith('FIX '):
            out.append(('FIX', t['id'], title[:90], last[:120]))
        elif t.get('assignee') == lead and 'RSI-CARD' not in title:
            out.append(('MINE', t['id'], title[:90], ('%s, waits on the lander' % st) if last.startswith('READY ') else st))
        elif t.get('created_by') == lead and t.get('kind') == 'study' and last.startswith('READY'):
            out.append(('READ', t['id'], title[:90], last[:120]))
        elif t.get('lane') == lead and not t.get('assignee') and st == 'todo' and 'RSI-CARD' not in title:
            out.append(('LANE', t['id'], title[:90], 'open in the engine lane, nobody holds it'))
    return out


def _link_wait(i):
    """a job whose newest result is the runner's 'waited: no network' or 'waited: sick link' - the uplink, not the job"""
    return i.get('section') == 'jobs' and re.search(r'waited: (no network|sick link)', str(i.get('value') or '') + ' '
                                                     + str(i.get('why') or '')) is not None


# QUEUE-LINK-FAIL (engine 11-27 5:4x AM local, row t_26112710441230d6ee): on the sick link the queue's top line was RED
# jobs/agent_table_route 'last exit 1: cc.Down: gaierror: [Errno 11001]' - the job STARTED and died on a DNS blip, and
# bull4life.com answered a minute later. Until now only the runner's own 'waited:' results were folded (QUEUE-LINK-FOLD);
# a job that started and died on the network stayed its own RED and sent engine to a fault that was not the job's.
NET_TEXT = re.compile(r'cc\.Down|gaierror|getaddrinfo|Errno 11001|URLError|timed out|Connection\s*(Reset|Refused|Aborted)'
                      r'|TimeoutExpired', re.I)


def _net_text(txt):
    return NET_TEXT.search(str(txt or '')) is not None


def _link_fail(i):
    """a job that started and then died on the LINK: its newest result is a network-class failure (not the runner's own
    'waited:', which _link_wait reads, and not a failure of the job's own code)"""
    return (i.get('section') == 'jobs' and not _link_wait(i)
            and _net_text(str(i.get('value') or '') + ' ' + str(i.get('why') or '')))


def _job_own_fault(name, status=None, i=None):
    """QUEUE-LINK-FAIL's exception: the link failure IS this job's own - it cannot ever reach its host - so it keeps its
    RED. Read from the job's own history: the status row's runs/fails (at least 3 runs and every one failed), or, when a
    producer carries them, an item's last_runs that died this way in each of its last 3 with no ok run in 24 h. With no
    history at all this answers False: the item is folded and NAMED in the link line (the row's brief)."""
    row = (status or {}).get(name) or {}
    try:
        runs, fails = int(row.get('runs') or 0), int(row.get('fails') or 0)
    except (TypeError, ValueError):
        runs = fails = 0
    if runs >= 3 and fails >= runs:                        # every run it ever made died: not the link
        return True
    last, ok_age = (i or {}).get('last_runs'), (i or {}).get('last_ok_age_s')
    if isinstance(last, list) and len(last) >= 3:
        if ok_age is None:
            return all(_net_text(x) for x in last[-3:])
        return all(_net_text(x) for x in last[-3:]) and ok_age > 24 * 3600
    return False


def from_harness(items, status=None):
    def _folded(i):
        if i.get('state') not in ('red', 'amber'):
            return False
        if _link_wait(i):
            return True
        return _link_fail(i) and not _job_own_fault(i.get('name'), status, i)
    rows = [(('RED' if i.get('state') == 'red' else 'AMBER'), '%s/%s' % (i.get('section'), i.get('name')),
             str(i.get('value'))[:90], str(i.get('why') or '')[:120])
            for i in items or [] if i.get('state') in ('red', 'amber') and not _folded(i)
            and i.get('section') != 'vitals']       # HARNESS-VITALS: vitals come in once, through from_vitals + its live recheck
    # QUEUE-LINK-FOLD (engine 11-25 12:2xZ: on the bad uplink 13 of 30 queue lines were jobs that only 'waited: no network'):
    # every link-waited job is one LINK line - the work is the uplink, and the jobs' own reds stay one glance apart
    waited = sorted(str(i.get('name')) for i in items or [] if i.get('state') in ('red', 'amber') and _link_wait(i))
    # QUEUE-LINK-FAIL (engine 11-27 5:4x AM local, row t_26112710441230d6ee): a job that STARTED and then died on the link
    # (cc.Down / gaierror / a DNS blip, measured: 'last exit 1: cc.Down: gaierror: [Errno 11001]', bull4life.com answering a
    # minute later) is the same line - the work is the uplink, not the job. It is named here so nothing is hidden, and it
    # keeps its own RED only when its history says it cannot ever reach its host (_job_own_fault).
    failed = sorted(str(i.get('name')) for i in items or [] if i.get('state') in ('red', 'amber') and _link_fail(i)
                    and not _job_own_fault(i.get('name'), status, i))
    if waited or failed:
        n = len(waited) + len(failed)
        what = ('%d jobs waited on or failed on the link' % n) if failed else ('%d jobs waited on the link' % n)
        why = 'the runner skipped them as no network or a sick link: %s' % ', '.join(waited) if waited else ''
        if failed:                                  # started, then died on the link: said, never hidden
            why = (why + '; ' if why else '') + 'started and failed on the link, not the job: %s' % ', '.join(failed)
        # QUEUE-NAMES (PROBLEM t_261128220127d2b0f5, codex findings 87a04ac15b38 :229 and a9624aaa :355): NO [:300] cut
        # here - a cut line said "8 jobs" and showed four, so the one line that promises not to hide them hid the rest.
        # Every folded job is named; the count on the line is the number of names on it, and no budget is claimed.
        rows.append(('AMBER', 'link/uplink', what, why))
    return rows


def from_vitals(reading, now=None, max_age_s=3 * 3600):
    """VITALS (SuperLeader phase 1, engine 11-21): each RED meter of the newest recorded reading is RED work - the system
    is not turning its resources into gains there. A reading older than max_age_s is itself the red (the eyes are shut)."""
    import calendar
    if not reading:
        return [('AMBER', 'vitals/none', 'no vitals reading on record', 'the job vitals writes ~/B4L/agents/engine/vitals.jsonl')]
    now = time.time() if now is None else now
    try:
        age = now - calendar.timegm(time.strptime(str(reading.get('at')), '%Y-%m-%dT%H:%M:%SZ'))
    except ValueError:
        age = None
    if age is None or age > max_age_s:
        return [('RED', 'vitals/stale', 'the newest vitals reading is %s old' % ('?' if age is None else '%.1f h' % (age / 3600.0)),
                 'the eyes are shut: run python -X utf8 -B tools/vitals.py --record')]
    return [('RED', 'vitals/%s' % m.get('name'), str(m.get('value'))[:90], str(m.get('why') or '')[:120])
            for m in reading.get('meters') or [] if m.get('state') == 'RED']


# FLEET-FIRE (PROBLEM correction:selfblock t_261129014353671a4a; the admin 11-28 11:55 AM local: "somthing spaming you or
# other agents and you dont fix it? ... if you allow your agents place gurds/caps that you are not awere of"). Measured in
# the seats' own DM records (DM-KEEP-LOG, ~/.b4l/dm_rewake/<seat>.dms.jsonl): the stream guard's ALARM STREAM-AGAINST-STOP
# reached engine at 14:44Z, 15:45Z and 16:51Z (seqs 87362, 87423, 87470). engine fixed the guard after the second
# (STREAM-FROZEN 8a916626), read the third as "expected ... the last of those false alarms" and wrote "these alarms come
# from the guard job ... so I won't reply to it"; nothing engine reads counted that the source still sent. And guard_watch
# (dbe14c04) writes every guard's refusals per day to guard_watch.json each hour, which nothing read (its AMBER on 11-29:
# guard_destructive.py refused engine 106 times on 11-28). Both are queue lines now, from records, never from a belief:
# an ask head that reached one seat REPEAT_MIN+ times in a day stays RED until its source has been quiet for twice its
# own gap (a fix is proven by the alarm stopping), and a guard that fired is the guard reading's own line.
DM_RECORDS = os.path.join(os.path.expanduser('~'), '.b4l', 'dm_rewake')
GUARD_READING = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'guard_watch.json')
REPEAT_WORDS = ('ALARM', 'STOP', 'FIX', 'HELP', 'MERGE')     # Rule 2.9's ask words; an ANSWER sent twice is a reply
REPEAT_WINDOW_S = 24 * 3600
REPEAT_MIN = 2
QUIET_MIN_S = 3600
GUARD_MAX_S = 3 * 3600                    # guard_watch runs hourly: a reading 3 h old means its eyes are shut
# AIM-DRY (engine 11-29 12:4x AM local; the admin: "the phones? didnt you improved the RSI loop so they could help you and stay
# busy?"): LM-AIM posted 0 cards for hours because every one of its 15 questions sat at its 6-cards-a-day cap or its daily
# search, and nothing said so - the phones went dry in silence. A fresh LM-AIM pass that posted nothing while every question
# is held (no question open and no search still wanted) is a RED line at the top: add STUDY rows from open needs.
AIM_STATUS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'lm_aim_status.json')
AIM_MAX_S = 30 * 60                       # lead_mastery_apply runs every 120 s: an older status says nothing about now
AIM_HELD = ('held', 'met', 'declared pause')
AIM_CAP = 6                               # lead_mastery's cards a question gets in 24 h (its 'held: 6 card(s) in 24 h')
_DM_FROM = re.compile(r'^\s*[a-z0-9_]+\s*->\s*[a-z0-9_, ]+?\s*[:,]\s*', re.I)    # 'forge -> engine: ' / 'site -> engine, '
_DM_TAG = re.compile(r'^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+:?$')                       # STREAM-AGAINST-STOP, PHONE-KEEP


# LEAD-LIMIT (engine 12-10, row t_2612100618125c261b; the admin 06:0xZ: "you let bot agent die for 3 days"): bot's lead session
# sat 3 days on its weekly usage limit and no line here named it. tools/lead_limit_watch.py (a job_host_engine step, every 600 s)
# writes each Claude seat's health; a seat paused on its limit ('limited:<model>:<reset>') is RED here until it answers again.
# The move is a lead's decision - never a weaker model for a lead (the admin's correction, 06:1xZ).
LIMITS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'state', 'lead_limits.json')
LIMITS_MAX_S = 45 * 60                    # the watch runs every 10 min: an older reading means its eyes are shut


def limit_reading(path=None):
    try:
        with open(path or LIMITS, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else None
    except (OSError, ValueError):
        return None


def from_limits(reading, now=None, max_age_s=LIMITS_MAX_S):
    """lead_limit_watch's reading -> a RED line per seat paused on a usage limit; AMBER when the reading is stale (pure)"""
    import calendar
    if not reading:
        return []
    now = time.time() if now is None else now
    try:
        age = now - calendar.timegm(time.strptime(str(reading.get('at')), '%Y-%m-%dT%H:%M:%SZ'))
    except ValueError:
        age = None
    if age is None or age > max_age_s:
        return [('AMBER', 'limits/stale', 'the lead limit watch read %s' % ('?' if age is None else _ago(age)),
                 'its step runs in job_host_engine every 600 s: is the host up?')]
    out = []
    for name, s in sorted((reading.get('seats') or {}).items()):
        h = str((s or {}).get('health') or '')
        if h.startswith('limited:'):
            since = s.get('since')
            since = time.strftime('%m-%d %H:%MZ', time.gmtime(since)) if isinstance(since, (int, float)) else (since or '?')
            out.append(('RED', 'limited/%s' % name, '%s%s %s - paused on its usage limit since %s'
                        % (name, ' (lead)' if s.get('lead') else '', h, since),
                        'never a weaker model for a lead: move it to an account with room or wait the reset (lead_limit_watch)'))
    return out


def alarm_key(text):
    """(word, subject) of a DM's first line when it opens with a capitalised ask word, else None (pure).
    'ALARM STREAM-AGAINST-STOP: phone_honor ...' -> ('ALARM', 'STREAM-AGAINST-STOP'); with no dashed tag the subject is
    the next five words with every digit as '#', so the clocks and counts inside one alarm never split it in two"""
    lines = str(text or '').strip().splitlines()
    words = _DM_FROM.sub('', lines[0], count=1).split() if lines else []
    if not words or words[0].rstrip(':,') not in REPEAT_WORDS:
        return None
    rest = _DM_FROM.sub('', ' '.join(words[1:]), count=1).split()     # 'FIX site -> engine: BACKLOG-PRUNE: ...' too
    if rest and _DM_TAG.match(rest[0]):
        return words[0].rstrip(':,'), rest[0].rstrip(':')
    return words[0].rstrip(':,'), re.sub(r'\d', '#', ' '.join(rest[:5]))


def dm_records(path=None):
    """{seat: [{seq, from, at, text}, ...]} from every seat's DM record (dm_rewake.py keeps each seat's last 50 delivered
    DMs); a record or a line that cannot be read is left out, never a crash"""
    import glob
    out = {}
    for f in glob.glob(os.path.join(path or DM_RECORDS, '*.dms.jsonl')):
        rows = []
        try:
            # FLEET-FIRE-2 (CODEX-VERIFY FAIL on 550fc5aa): one bad byte raised UnicodeDecodeError (not OSError) and ended
            # the whole fire reading, hiding every seat's alarms; a bad byte is now one unreadable line, left out
            with open(f, 'rb') as fh:
                for ln in fh:
                    try:
                        text = ln.decode('utf-8')
                    except UnicodeDecodeError:
                        continue
                    try:
                        r = json.loads(text)
                    except ValueError:
                        continue
                    if isinstance(r, dict):
                        rows.append(r)
        except OSError:
            continue
        out[os.path.basename(f)[:-len('.dms.jsonl')]] = rows
    return out


LOOP_STUCK_S = 40 * 60      # LOOP-STUCK: a loop seat's longest real run on 12-01 was 1,025 s; past this one run hangs
LOOP_QUIET_S = 15 * 60      # LOOP-STUCK-2: ... and only when its transcript has also been quiet this long


def from_loops(snap, now=None, stuck_s=LOOP_STUCK_S):
    """LOOP-STUCK (engine 12-01 ~2:1x PM local, measured): free_engine's loop stalled 3 h 43 min - one run on a model Claude
    Code called unrecognized hung (13,344 s, 145 s of CPU) while run.py waited with no timeout. The hub marked the seat
    offline, so from_idle skipped it, and no line named it; agent_ctl's process view still read it running. A loop seat
    whose process is alive and whose last run ended over `stuck_s` ago is STUCK (pure on agent_ctl_list.json)"""
    import calendar
    now = time.time() if now is None else now
    doc = (snap or {}).get('doc') if isinstance(snap, dict) and 'doc' in snap else snap
    rows = (doc or {}).get('agents') if isinstance(doc, dict) else doc
    out = []
    for a in rows or []:
        lp = (a or {}).get('loop') if isinstance(a, dict) else None
        if not isinstance(lp, dict) or not lp.get('pid_alive'):
            continue
        try:
            ended = calendar.timegm(time.strptime(str(lp.get('at'))[:19], '%Y-%m-%dT%H:%M:%S'))
        except ValueError:
            continue
        # LOOP-STUCK-2 (engine 12-01 ~2:5x PM local, measured): free_engine's run at 2:07 PM was 40 min long and WORKING (8
        # assistant turns in its last 10 min, its transcript written 58 s ago) - a long run is not a hung one. A run whose
        # transcript also went quiet for LOOP_QUIET_S is the hang; no transcript reading keeps the old rule. The boundary
        # is inside, as LIVE_S's: exactly LOOP_QUIET_S old is still fresh (AUDIT-FIX 12-06, finding 19)
        quiet = lp.get('transcript_age_s')
        if quiet is not None and float(quiet) <= LOOP_QUIET_S:
            continue
        if now - ended > stuck_s:
            out.append(('STUCK', str(a.get('name') or a.get('id')), 'loop alive, its last run ended %d min ago (%s, exit %s)'
                        % ((now - ended) // 60, lp.get('model'), lp.get('rc')),
                        'a run hangs: stop the run (its loop starts the next) and fix what hung (the model, a run timeout)'))
    return out


def from_waits(arrived=None):
    """WAITS-ARRIVED (engine 12-01): one AMBER line per plan line whose waits all arrived (lead_hold.waits_arrived) - close it
    or move it to its next event"""
    if arrived is None:
        import lead_hold as LH
        arrived = LH.waits_arrived()
    return [('AMBER', 'plan/%s' % (head.split(' ', 1)[0][:40]), f, 'its wait arrived (every row it names is closed or '
             'its landing is on master): close it, or move it to its next event') for f, head in arrived]


def from_repeats(records, now=None, window_s=REPEAT_WINDOW_S):
    """one RED line per alarm that keeps arriving: the same ask head from the same sender delivered to one seat
    REPEAT_MIN or more times in the window, while its newest is younger than twice its own median gap (QUIET_MIN_S at
    least). The same alarm sent once to each of two seats is one alarm, not a repeat."""
    import calendar
    now = time.time() if now is None else now
    groups = {}
    for seat, rows in (records or {}).items():
        seen = set()
        for r in rows or []:
            key = alarm_key(r.get('text'))
            try:
                at = calendar.timegm(time.strptime(str(r.get('at')), '%Y-%m-%dT%H:%M:%SZ'))
            except ValueError:
                continue
            ident = r.get('seq') if r.get('seq') is not None else (r.get('at'), str(r.get('text'))[:200])
            # FLEET-FIRE-2 (CODEX-VERIFY FAIL on 550fc5aa): a pair 23 h apart lost its first delivery at the 24 h edge and
            # the line went quiet while its newest was 1 h old; deliveries are read over twice the window, the newest
            # must still fall inside it, and the quiet rule below decides when a repeat ends
            if key is None or not now - 2 * window_s <= at <= now + 60 or ident in seen:
                continue
            seen.add(ident)
            groups.setdefault((str(r.get('from') or '?'),) + key, {}).setdefault(seat, []).append(at)
    out = []
    for (sender, word, subject), seats in sorted(groups.items()):
        # FLEET-FIRE-3 (CODEX-VERIFY FAIL on a8077009 :668, measured shape: deliveries at 00:00 11-28 and 23:00 11-29 made a
        # 'keeps arriving' line): the window is anchored on the NEWEST delivery, not on now - a pair 23 h apart still counts
        # an hour after its second (FLEET-FIRE-2), a pair 47 h apart is two single alarms
        newest = max(max(v) for v in seats.values())
        seats = {s: [a for a in v if a >= newest - window_s] for s, v in seats.items()}
        ats = sorted(max(seats.values(), key=len))
        if len(ats) < REPEAT_MIN:
            continue
        gaps = sorted(b - a for a, b in zip(ats, ats[1:]))
        quiet = max(QUIET_MIN_S, 2 * gaps[len(gaps) // 2])
        if now - newest >= quiet or now - newest > window_s:
            continue                                  # its source went quiet for twice its gap (or a whole window): the fix held
        to = ', '.join('%s %d' % (s, len(v)) for s, v in sorted(seats.items(), key=lambda kv: (-len(kv[1]), kv[0])))
        out.append(('RED', 'dm/%s %s' % (word, subject[:40]),
                    '%d times in %.1f h from %s (to %s), newest %s' % (len(ats), (ats[-1] - ats[0]) / 3600.0, sender, to,
                                                                       time.strftime('%H:%MZ', time.gmtime(newest))),
                    'it keeps arriving: fix what makes it fire (its sender, or the fault it reports; git grep -n -F '
                    '"%s" -- tools names the sender); the line leaves once it is quiet for %.1f h'
                    % (subject[:40], quiet / 3600.0)))
    return out


def guard_reading(path=None):
    """guard_watch's newest reading (~/B4L/agents/engine/guard_watch.json), or None when there is none"""
    try:
        with open(path or GUARD_READING, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else None
    except (OSError, ValueError):
        return None


def from_guards(reading, now=None, max_age_s=GUARD_MAX_S):
    """the guard reading as a queue line: its guard_new meter when AMBER or RED (which guard file refused whom, how often),
    or one AMBER 'stale' line when the hourly reading is older than max_age_s; GREEN or no reading at all says nothing"""
    import calendar
    if not reading:
        return []
    now = time.time() if now is None else now
    try:
        age = now - calendar.timegm(time.strptime(str(reading.get('at')), '%Y-%m-%dT%H:%M:%SZ'))
    except ValueError:
        age = None
    if age is None or age > max_age_s:
        return [('AMBER', 'guards/stale', 'the guard reading is %s old' % ('?' if age is None else '%.1f h' % (age / 3600.0)),
                 'the job guard_watch writes it hourly: run python -X utf8 -B tools/guard_watch.py')]
    g = reading.get('guard_new') if isinstance(reading.get('guard_new'), dict) else {}
    state = str(g.get('state') or '').upper()
    if state not in ('AMBER', 'RED'):
        return []
    return [(state, 'guards/guard_new', '%s guard-day(s) with refusals on record (target %s)' % (g.get('value'), g.get('target')),
             str(g.get('why') or '')[:160])]


def aim_status(path=None):
    """LM-AIM's newest pass (lead_mastery's lm_aim_status.json), or None"""
    try:
        with open(path or AIM_STATUS, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else None
    except (OSError, ValueError):
        return None


def phone_supply(tasks):
    """(cards phone seats hold, free-lane cards waiting unclaimed) from the board rows (pure) - AIM-DRY-HONEST"""
    held = waiting = 0
    for t in tasks or []:
        if not isinstance(t, dict):
            continue
        st, by = str(t.get('status') or ''), str((t.get('claim') or {}).get('by') or '')
        if by.startswith('phone_') and st in ('claimed', 'running'):
            held += 1
        elif st == 'todo' and not by and str(t.get('lane') or '') == 'free':
            waiting += 1
    return held, waiting


def from_aim(status, now=None, max_age_s=AIM_MAX_S, supply=None):
    """AIM-DRY: one RED line when a fresh LM-AIM pass posted no card and EVERY question is held (capped, searched today, met or
    paused) - the phones' card supply is dry; an open or wanting question, a posted card, an old or missing status says nothing.
    AIM-DRY-HONEST (engine 11-30 ~2:5x AM local, measured): the line read 'the phones get no card' while phone seats held 15
    claimed RSI cards and ~515 free-lane cards waited - LM-AIM's 40 study questions rest by design (each search once a day),
    and the loop's own cards feed the phones. `supply` = phone_supply(tasks): phones holding or cards waiting say nothing"""
    import math
    if not status:
        return []
    if supply and (supply[0] > 0 or supply[1] > 0):
        return []
    now = time.time() if now is None else now
    try:
        age = now - float(status.get('at_epoch'))
    except (TypeError, ValueError):
        return []
    qs = status.get('questions') or []
    # AIM-DRY-2 (the verifier of 0205ea8e): a status with no `posted` field was read as 0 posted (a false RED), a future or
    # NaN at_epoch passed as fresh, and any 'N card(s) in 24 h' counted as the 6-a-day cap. Now: `posted` must read 0, the
    # status must be from the last max_age_s (never the future, never NaN), and a cap is a count at or over the cap
    if not math.isfinite(age) or age < -60 or age > max_age_s or not qs:
        return []
    if not isinstance(status.get('posted'), int) or isinstance(status.get('posted'), bool) or status.get('posted') != 0:
        return []
    if not all(str(q.get('state') or '').startswith(AIM_HELD) for q in qs):
        return []
    caps = sum(1 for q in qs for m in [re.search(r'\bheld: (\d+) card\(s\) in 24 h', str(q.get('state') or ''))]
               if m and int(m.group(1)) >= AIM_CAP)
    return [('RED', 'aim/dry', 'LM-AIM posted 0 cards: all %d questions held (%d at the 6-a-day cap)' % (len(qs), caps),
             'the phones get no card: file STUDY rows from open needs (STUDY <slug>: <question>, kind research)')]


def queue(tasks, items, lead=LEAD, vitals=None, agents=None, now=None, board_read=True, parked=None, status=None,
          landed=None, fire=None, rules=None, gate=None, goals=()):
    # QUEUE-IDLE-UNREAD: IDLE means 'holds no open row', which only a READ board can say. QUEUE-IDLE-RULES: `rules` is the
    # router's route_exclude reading; the live run passes route_rules(), a selftest its own (none = no exclusions)
    idle = from_idle(agents, tasks, now, parked, rules=rules, gate=gate) if board_read else []
    q = from_harness(items, status) + (vitals or []) + (fire or []) + from_board(tasks, lead, goals=goals) + (landed or []) + idle
    return sorted(q, key=lambda r: (RANK[r[0]], r[1]))


def render(q):
    if not q:
        return 'LEAD QUEUE: empty - nothing engine owns is open; take the next row by rating (list_tasks fits=engine)'
    lines = ['LEAD QUEUE: %d to take, top first' % len(q)]
    lines += ['  %-6s %-28s %s%s' % (k, i, what, (' | ' + why) if why else '') for k, i, what, why in q]
    return '\n'.join(lines)


def _selftest_capped(t):
    import time as _t
    s = _t.time()
    try:
        capped(lambda: _t.sleep(5), 0.3)
        hung = False
    except TimeoutError:
        hung = True
    t(hung and _t.time() - s < 2 and capped(lambda: 7, 1) == 7,
      'QUEUE-OFFLINE: a hung board read is cut at its cap (the daemon thread never holds the exit); a quick one answers')


def selftest():
    tasks = [
        {'id': 't1', 'status': 'blocked', 'created_by': 'engine', 'title': 'K8',
         'notes': [{'at': '2026-11-21T15:36Z', 'note': 'HELP DECIDE K8: pick a or b'}]},
        {'id': 't2', 'status': 'todo', 'assignee': 'engine', 'title': '[D2] LIVE-AGES: a fix'},
        {'id': 't3', 'status': 'todo', 'assignee': 'engine', 'title': '[D3] RSI-CARD SC1 Screen LZ1'},
        {'id': 't4', 'status': 'claimed', 'created_by': 'engine', 'kind': 'study', 'title': 'SL-RESEARCH',
         'notes': [{'at': '2026-11-21T14:00Z', 'note': 'claimed'}, {'at': '2026-11-21T14:46Z', 'note': 'READY forge/x.md'}]},
        {'id': 't5', 'status': 'done', 'assignee': 'engine', 'title': 'closed'},
        {'id': 't6', 'status': 'todo', 'created_by': 'site', 'title': 'other lead',
         'notes': [{'at': '2026-11-21T15:00Z', 'note': 'HELP DECIDE for site'}]},
        {'id': 't7', 'status': 'todo', 'lane': 'engine', 'title': '[D1] AUDIT-M3: a fix nobody holds'},
        {'id': 't8', 'status': 'todo', 'created_by': 'engine', 'lane': 'engine', 'title': '[D3] BEAT-FUTILITY: a title only',
         'notes': [{'at': '2026-11-22T05:41:17Z', 'note': 'ROUTED engine: keep: lane engine'}]},
        {'id': 't10', 'status': 'blocked', 'created_by': 'engine', 'lane': 'bot', 'title': 'HEALTH H13:bot: a bot service',
         'notes': [{'at': '2026-11-22T00:35:52Z', 'note': 'blocked: waits on the admin'}]},
        {'id': 't11', 'status': 'claimed', 'assignee': 'engine', 'title': '[D1] COPIES-SWEEP',
         'notes': [{'at': '2026-11-23T04:02Z', 'note': 'READY engine/x e187'}, {'at': '2026-11-23T04:20Z', 'note': 'FIX engine/x e187: red at pytest'}]},
        {'id': 't12', 'status': 'claimed', 'assignee': 'engine', 'title': '[D2] WAITS-LAND',
         'notes': [{'at': '2026-11-23T05:33Z', 'note': 'READY engine/y 970d'}]},
        {'id': 't9', 'status': 'todo', 'created_by': 'engine', 'lane': 'engine', 'title': '[D3] BRIEFED: a long note',
         'notes': [{'at': '2026-11-22T05:41:17Z', 'note': 'For x. Intent: ' + 'y' * 300}]},
    ]
    items = [{'state': 'red', 'section': 'bot', 'name': 'bot login', 'value': 'NOT LOGGED IN', 'why': 'admin /login'},
             {'state': 'amber', 'section': 'lead', 'name': 'last ship', 'value': '11-15', 'why': 'no ship in 6 days'},
             {'state': 'ok', 'section': 'jobs', 'name': 'x', 'value': 'fine'}]
    q = queue(tasks, items)
    kinds = [r[0] for r in q]
    _study_row = {'id': 'ts', 'status': 'blocked', 'created_by': 'engine', 'lane': 'engine',
                  'title': 'STUDY entropy-threshold: which threshold cuts retries?',
                  'notes': [{'at': '2026-12-01T08:25:02Z', 'note': 'WAITS (machine: the phones read sources for this study) - '
                                                                   'GROWN (STUDY-GROW) from study t_x by grow card t_y.'}]}
    checks = [
        ('the order is RED, FIX, DECIDE, BRIEF, MINE, READ, AMBER, LANE',
         kinds == ['RED', 'FIX', 'DECIDE', 'BRIEF', 'MINE', 'MINE', 'READ', 'AMBER', 'LANE', 'LANE']),
        ("FIX-FIRST: the lander's FIX on my row is FIX work, a READY waiting to land says so",
         any(r[0] == 'FIX' and r[1] == 't11' for r in q) and any(r[1] == 't12' and 'waits on the lander' in r[3] for r in q)),
        ('BRIEFLESS: a row of mine with a title and routing lines only is a BRIEF item (11-22 BEAT-FUTILITY, 4.4 h)',
         any(r[0] == 'BRIEF' and r[1] == 't8' for r in q) and not any(r[0] == 'BRIEF' and r[1] == 't9' for r in q)),
        ("BRIEFLESS-LANES: a row in another lead's lane is that lead's (bot's blocked re-pin row)", not any(r[1] == 't10' for r in q)),
        ('STUDY-FED (12-01): an LM-AIM STUDY row the machine feeds (a WAITS (machine: ...) note) is no BRIEF item; the same '
         'short note on a build row still is',
         briefless(_study_row, now=1796124060.0) is False
         and briefless(dict(_study_row, title='[D3] BUILD-X: a title only'), now=1796124060.0) is True),
        ('the screen_runner RSI-CARD queue and closed rows are not mine', not any(r[1] in ('t3', 't5') for r in q)),
        ("another lead's HELP DECIDE is not engine's to decide", not any(r[1] == 't6' for r in q)),
        ('a study READY is the newest note that counts', any(r[0] == 'READ' and r[1] == 't4' for r in q)),
        ('ok harness lines are not work', not any('jobs/x' == r[1] for r in q)),
        ('an empty queue says where the next work is', 'list_tasks fits=engine' in render([])),
        # VITALS: a recorded RED meter is RED work; a reading over 3 h old means the eyes are shut (itself RED)
        ('a vitals RED meter is RED work, a GREEN one is not',
         [r[1] for r in from_vitals({'at': '2026-11-21T22:50:48Z', 'meters': [{'name': 'ships', 'state': 'RED', 'value': 148.7,
          'why': 'the last ship 148.7 h ago'}, {'name': 'gpu_duty', 'state': 'GREEN', 'value': 50.0, 'why': 'ok'}]},
          now=1795301448)] == ['vitals/ships']),
        ('a stale vitals reading is RED, a missing one AMBER',
         from_vitals({'at': '2026-11-21T10:00:00Z', 'meters': []}, now=1795301448)[0][:2] == ('RED', 'vitals/stale')
         and from_vitals(None)[0][0] == 'AMBER'),
    ]
    # QUEUE-IDLE: a live agent under the lead with no open row is IDLE (right after RED), with one row THIN; old
    # presences, the leads and the phones never count
    t0 = 1795493000
    iso = lambda s: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0 - s))   # noqa: E731
    agents = [{'name': 'engine_helper2', 'last_seen': iso(60), 'status': 'active'}, {'name': 'rigel', 'last_seen': iso(120), 'status': 'active'},
              {'name': 'atlas', 'last_seen': iso(30), 'status': 'active'}, {'name': 'nous1', 'last_seen': iso(90000), 'status': 'active'},
              {'name': 'capella', 'last_seen': iso(20), 'status': 'offline'},
              {'name': 'site', 'last_seen': iso(10), 'status': 'active'}, {'name': 'phone_s23', 'last_seen': iso(10), 'status': 'active'}]
    rows = [{'status': 'claimed', 'assignee': 'router1', 'claim': {'by': 'router1'}},
            {'status': 'todo', 'assignee': 'atlas'}, {'status': 'claimed', 'assignee': 'atlas', 'claim': {'by': 'atlas'}},
            {'status': 'done', 'assignee': 'engine_helper2'}]
    idle = from_idle(agents, rows, now=t0)
    checks.append(('QUEUE-IDLE: engine_helper2 (live, only a done row) is IDLE, rigel (1 row under its hub name router1) '
                   'THIN, atlas (2) neither; an old presence, an offline seat (capella), a lead and a phone never count; '
                   'IDLE sorts right after RED',
                   [(k, n) for k, n, _w, _a in idle] == [('IDLE', 'engine_helper2'), ('THIN', 'rigel')]
                   and [r[0] for r in queue([], [{'state': 'red', 'section': 's', 'name': 'n', 'value': 'v', 'why': 'w'}],
                                            agents=agents[:1], now=t0)][:2] == ['RED', 'IDLE']))
    # QUEUE-PARKED (engine 11-27, measured): the queue printed IDLE for the admin's parked desktop seats (capella, antares,
    # orion, lyra, vega - running on the desktop, no DM waiter, no log for 6.8-10 days) and engine routed a row to one of
    # them on that line. A parked seat is never IDLE, and its line costs one, below LANE.
    _psnap = {'t': t0 - 60, 'doc': {'agents': [
        {'name': 'capella', 'running': True, 'waiter': False, 'log_age_s': 600000},
        {'name': 'orion', 'running': True, 'waiter': False, 'log_age_s': 862216},
        {'name': 'rigel', 'running': True, 'waiter': True, 'log_age_s': 90000},        # a waiter: live work, not parked
        {'name': 'deneb', 'running': True, 'waiter': False, 'log_age_s': 30},          # no waiter yet, logs fresh: live
        {'name': 'engine_helper2', 'running': False, 'waiter': False, 'log_age_s': 143931},   # stopped: drop_stopped's
        {'name': 'altair', 'running': None, 'waiter': False, 'log_age_s': None}]}}      # no log record: nothing said
    _pk = parked_seats(_psnap)
    _pagents = [{'name': n, 'last_seen': iso(20), 'status': 'active'} for n in ('capella', 'orion', 'rigel', 'deneb')]
    _pidle = from_idle(_pagents, [], now=t0, parked=_pk)
    _pline = [r for r in _pidle if r[0] == 'PARKED']
    checks.append(('QUEUE-PARKED: a desktop seat with no DM waiter and no log for over a day (capella, orion) is parked, '
                   'never IDLE; a seat with a waiter, or with no waiter but fresh logs, is live work; a stopped seat and one '
                   'with no log record are not parked',
                   _pk == {'capella': 6.9, 'orion': 10.0}
                   and sorted((k, n) for k, n, _w, _a in _pidle) == [('IDLE', 'deneb'), ('IDLE', 'rigel'), ('PARKED', 'parked')]))
    checks.append(('QUEUE-PARKED: the parked seats are one line naming them, with the days, never a line each - and a row '
                   'a parked seat still holds is named with it, not queued behind',
                   len(_pline) == 1 and _pline[0][2] == '2 parked seats: capella, orion'
                   and '6.9-10.0 days' in _pline[0][3]
                   and [r[2] for r in from_idle(_pagents, [{'id': 't9', 'status': 'todo', 'assignee': 'capella'}], now=t0,
                                                parked=_pk) if r[0] == 'PARKED'] == ['2 parked seats: capella holds 1, orion']))
    _lsnap = {'t': t0 - 60, 'doc': {'agents': [
        {'name': 'polaris', 'running': True, 'waiter': False, 'log_age_s': None, 'health': 'limited'},      # out of quota: held DMs
        {'name': 'antares', 'running': True, 'waiter': False, 'log_age_s': 30, 'health': 'awake'},
        {'name': 'capella', 'running': False, 'health': 'limited'}]}}                                       # stopped: not parked
    _lk = parked_seats(_lsnap)
    _lidle = from_idle([{'name': n, 'last_seen': iso(20), 'status': 'active'} for n in ('polaris', 'antares', 'capella')], [], now=t0,
                       parked=dict(_lk))
    checks.append(('SEAT-HELD: a running seat whose plan is out of quota (health limited) is parked with no log age, never IDLE, '
                   'and is named on its own line, not in the parked days; a stopped one is not parked',
                   _lk == {'polaris': None}
                   and [(k, n) for k, n, _w, _a in _lidle] == [('IDLE', 'antares'), ('IDLE', 'capella'), ('PARKED', 'out-of-quota')]
                   and [w for k, n, w, _a in _lidle if k == 'PARKED'] == ['1 seat(s) out of quota: polaris']))
    checks.append(('QUEUE-PARKED: that line sorts below LANE, so a parked seat never stands where work does',
                   [r[0] for r in queue([{'id': 't7', 'status': 'todo', 'lane': 'engine', 'title': '[D1] X'}], [],
                                        agents=_pagents, now=t0, parked=_pk)] == ['IDLE', 'IDLE', 'LANE', 'PARKED']))
    # STUCK-SEATS (engine 11-27 5:5x AM local, row t_261127110800f22b84): a live seat that holds rows and finishes nothing
    # read exactly like a busy one ("THIN rigel holds 1 open row") for 32 h. Every open row blocked or claim-expired, the
    # YOUNGEST stall over 2 h, nothing done in 12 h -> STUCK, ranked with RED, never THIN.
    _sag = [{'name': 'seated', 'last_seen': iso(60), 'status': 'active'}, {'name': 'busy', 'last_seen': iso(60), 'status': 'active'},
            {'name': 'fresh', 'last_seen': iso(60), 'status': 'active'}, {'name': 'recent', 'last_seen': iso(60), 'status': 'active'},
            {'name': 'young', 'last_seen': iso(60), 'status': 'active'}]

    def _exp(ago):
        return {'status': 'claimed', 'assignee': 'seated', 'claim': {'by': 'seated', 'until': iso(ago)}}

    def _blk(ago, who):
        return {'status': 'blocked', 'assignee': who, 'updated_at': iso(ago)}
    _srows = [_exp(3 * 3600), _exp(5 * 3600),                                    # seated: 2 expired claims, youngest 3 h
              {'status': 'claimed', 'assignee': 'fresh', 'claim': {'by': 'fresh', 'until': iso(-3600)}},
              _blk(20 * 60, 'young'), _blk(3 * 3600, 'recent'),
              {'status': 'done', 'assignee': 'recent', 'done_at': iso(3600)}]
    _sidle = [(k, n, w) for k, n, w, _a in from_idle(_sag, _srows, now=t0) if k in ('STUCK', 'THIN', 'IDLE')]
    _by = {n: (k, w) for k, n, w in _sidle}
    checks.append(('STUCK-SEATS: a live seat whose every open row is blocked or claim-expired (youngest stall 3 h) and no '
                   'done row in 12 h reads STUCK, with its count and the last done',
                   _by.get('seated', ('', ''))[0] == 'STUCK'
                   and '2 rows blocked/expired' in _by['seated'][1] and 'last done never' in _by['seated'][1]))
    checks.append(('STUCK-SEATS: it is never ALSO THIN, and it ranks with RED',
                   'seated' not in [n for k, n, _w in _sidle if k == 'THIN']
                   and RANK['STUCK'] == RANK['RED']
                   and [r[0] for r in queue(_srows, [], agents=_sag, now=t0)][0] == 'STUCK'))
    checks.append(('STUCK-SEATS: a fresh claim is not a stall - that seat stays THIN',
                   _by.get('fresh', ('', ''))[0] == 'THIN'))
    checks.append(('STUCK-SEATS: a seat that finished a row an hour ago is not stuck, whatever its blocked row says',
                   _by.get('recent', ('', ''))[0] != 'STUCK'))
    checks.append(('STUCK-SEATS: one blocked row 20 min old is not stuck yet (the youngest stall must pass 2 h)',
                   _by.get('young', ('', ''))[0] != 'STUCK' and _by.get('young', ('', ''))[0] == 'THIN'))
    # the same seat with an old done row and no done at all: "last done X ago" and "never"
    _sidle2 = {n: (k, w) for k, n, w, _a in from_idle(
        [{'name': 'seated', 'last_seen': iso(60), 'status': 'active'}],
        [_exp(3 * 3600), {'status': 'done', 'assignee': 'seated', 'done_at': iso(30 * 3600)}], now=t0)
        if k == 'STUCK'}
    checks.append(('STUCK-SEATS: names how long since the last row it finished',
                   'last done 1.2 days ago' in _sidle2.get('seated', ('', ''))[1]))
    # STUCK-2 (row t_261127131342c84f8d, measured 13:43Z): the seat STUCK-SEATS cannot see at all - its leases are ALIVE,
    # so `_stall_s` answers None and no row looks stalled. altair (4 rows, last done 74 h), sirius (5, 246 h) and deneb
    # (3, 43 h) held only self-claims and printed nothing; rigel (1 self-claim, last done 4.2 h) is the healthy seat.
    # Every row taken by the seat itself + nothing finished for DONE_S -> STUCK, ranked with RED.
    def _live(who, hold=1800):
        return {'status': 'claimed', 'assignee': who, 'claim': {'by': who, 'until': iso(-hold)}}

    def _done(who, ago):
        return {'status': 'done', 'assignee': who, 'done_at': iso(ago)}

    def _expired(who, ago):
        return {'status': 'claimed', 'assignee': who, 'claim': {'by': who, 'until': iso(ago)}}
    _crows = [_live('claimer'), _live('claimer', 3600), _done('claimer', 3 * 86400),
              _live('healthy'), _done('healthy', 3600),
              _live('pair'), _live('pair', 3600), _done('pair', 3600),
              _live('single'), _done('single', 3 * 86400),
              {'status': 'todo', 'assignee': 'routed'}, {'status': 'todo', 'assignee': 'routed'}, _done('routed', 3 * 86400),
              {'status': 'todo', 'assignee': 'released', 'claimed_at': iso(3 * 3600)}, _live('released'),
              _done('released', 2 * 86400),
              _expired('mixed', 3 * 3600), _live('mixed'), _done('mixed', 3 * 86400),
              _expired('grace', 3600), _expired('grace', 1800), _done('grace', 3 * 86400)]
    _cag = [{'name': n, 'last_seen': iso(60), 'status': 'active'} for n in ('claimer', 'healthy', 'pair', 'single', 'routed', 'released',
                                                        'mixed', 'grace')]
    _cst = {n: (k, w) for k, n, w, _a in from_idle(_cag, _crows, now=t0) if k == 'STUCK'}
    _cny = {n: k for k, n, _w, _a in from_idle(_cag, _crows, now=t0)}
    checks.append(('STUCK-2: a live seat holding 2 rows it claimed itself, leases still in the future, nothing done in '
                   '12 h reads STUCK with its count and the last done (STUCK-SEATS cannot see it: a fresh claim is no stall)',
                   _cst.get('claimer', ('', ''))[0] == 'STUCK' and '2 claimed' in _cst['claimer'][1]
                   and 'last done 3.0 days ago' in _cst['claimer'][1]))
    checks.append(('STUCK-2: the healthy seat - claiming now with a done row an hour old - still reads THIN, never STUCK',
                   _cny.get('healthy') == 'THIN' and 'healthy' not in _cst))
    checks.append(('STUCK-2: 2 live self-claims are still not stuck when it finished a row an hour ago (the rate guard)',
                   'pair' not in _cst and _cny.get('pair') is None))
    checks.append(('STUCK-2: one self-claim alone is THIN\'s business, not STUCK\'s (CLAIM_MIN)',
                   _cny.get('single') == 'THIN' and 'single' not in _cst))
    checks.append(('STUCK-2: rows merely ROUTED to it and never claimed are the lead\'s, not the seat claiming: no STUCK',
                   'routed' not in _cst and 'routed' not in _cny))
    checks.append(('STUCK-2: a claim it took and handed back (claimed_at kept, status todo) counts as its own, like '
                   'altair\'s released row',
                   _cst.get('released', ('', ''))[0] == 'STUCK' and '2 claimed' in _cst['released'][1]))
    checks.append(('STUCK-2: mixed stalls and live leases (deneb) read STUCK through this shape, and a seat whose rows '
                   'are ALL expired keeps shape 1\'s words',
                   _cst.get('mixed', ('', ''))[0] == 'STUCK' and '2 claimed' in _cst['mixed'][1]
                   and _by.get('seated', ('', ''))[1].startswith('2 rows blocked/expired')))
    checks.append(('STUCK-2: it ranks with RED like shape 1, and is never also THIN or IDLE',
                   _cny.get('claimer') == 'STUCK'
                   and [r[0] for r in queue(_crows, [], agents=_cag, now=t0)][0] == 'STUCK'))
    checks.append(('STUCK-2: shape 1\'s 2-hour grace is not eaten - 2 self-claims that expired 30 and 60 min ago are '
                   'not STUCK yet (that clock belongs to blocked/expired alone)',
                   'grace' not in _cst and _cny.get('grace') is None))
    # STUCK-SEAT-TRUTH (row t_261204014612a5c8cc, measured 01:37Z): the queue printed "STUCK sirius: 4 claimed, last done
    # 18.2 h ago | reseat its rows" while sirius was noting rows at 00:24-00:55Z and its cpu runs had given up BUSY (exit
    # 75) in a run gate jammed until 01:26Z. STUCK counts done rows only, so a starved seat read as a dead one. Before a
    # STUCK line, the seat's own gate ends in the last 6 h with exit 75 are counted: one or more says STARVED, and the line
    # names the starvation instead of asking for a reseat.
    _gag = [{'name': n, 'last_seen': iso(60), 'status': 'active'} for n in ('busy', 'quiet', 'spent', 'fresh')]
    _grows = [_live('busy'), _live('busy', 3600),                            # 2 live self-claims, nothing done (STUCK-2)
              _expired('quiet', 3 * 3600), _expired('quiet', 5 * 3600),      # 2 expired claims (STUCK-SEATS)
              _live('spent'), _live('spent', 3600),
              _live('fresh'), _live('fresh', 3600), _done('fresh', 3600)]    # busy in the gate, but finished an hour ago
    _gq = {n: (k, w, a) for k, n, w, a in from_idle(_gag, _grows, now=t0,
                                                    gate={'busy': (2, t0 - 600), 'fresh': (3, t0 - 60)})
           if k in ('STUCK', 'STARVED')}
    _last = time.strftime('%H:%MZ', time.gmtime(t0 - 600))
    checks.append(('STUCK-SEAT-TRUTH: a seat with nothing done whose gate runs gave up busy reads STARVED - it names the '
                   'count and the hour of the last one, keeps the row count the seat holds, and says it is not a reseat',
                   _gq.get('busy', ('', ''))[0] == 'STARVED'
                   and '2 run(s) gave up busy in the run gate (last %s)' % _last in _gq['busy'][1]
                   and '2 claimed' in _gq['busy'][1] and 'not a reseat' in _gq['busy'][2]))
    checks.append(('STUCK-SEAT-TRUTH: with no gate run recorded the same seats keep the STUCK words exactly, both shapes '
                   '(a quiet gate reads like it always did)',
                   _gq.get('quiet', ('', ''))[0] == 'STUCK' and '2 rows blocked/expired' in _gq['quiet'][1]
                   and _gq.get('spent', ('', ''))[0] == 'STUCK' and '2 claimed' in _gq['spent'][1]))
    checks.append(('STUCK-SEAT-TRUTH: a seat starved in the gate that finished a row an hour ago is no STUCK and no '
                   'STARVED - the done clock still decides first',
                   'fresh' not in _gq))
    import tempfile as _tf
    import shutil as _sh
    _gd = _tf.mkdtemp(prefix='lqgate')
    try:
        _gp = os.path.join(_gd, 'runs.jsonl')

        def _gr(agent, exit_, ago, ev='end'):
            return json.dumps({'id': 'r', 'agent': agent, 'ev': ev, 'exit': exit_, 'waited': 1800.0,
                               'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0 - ago))})

        def _gb(agent, ago):
            return json.dumps({'id': 'r', 'agent': agent, 'ev': 'busy', 'waited': 1800.0, 'why': 'the slot holders',
                               'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0 - ago))})
        _grows2 = [_gb('other', 9 * 3600), _gr('older', 75, 8 * 3600),             # the oldest line is the first one
                   _gb('starved', 7 * 3600), _gr('starved', 75, 5 * 3600, 'start'),
                   _gb('starved', 4 * 3600), _gr('starved', 75, 3 * 3600),
                   _gr('starved', 0, 300), _gr('starved', 124, 200)]
        with open(_gp, 'w', encoding='utf-8') as f:
            f.write('\n'.join(_grows2) + '\n')
        _gp2 = os.path.join(_gd, 'odd.jsonl')
        with open(_gp2, 'w', encoding='utf-8') as f:
            f.write('\n'.join(['"busy"', '[1, 2]', '7',
                                '{"ev": "busy", "agent": "starved", "at": "%s"}'
                                % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0 - 60))]) + '\n')
        _sm = starved_map(now=t0, path=_gp)
        checks.append(('STUCK-SEAT-TRUTH: the gate ledger counts a give-up inside the 6 h window only, in both shapes it '
                       'is written (a `busy` record, and an end line with exit 75) - a start line, an exit 0, an exit 124 '
                       'and a 7-hour-old give-up are no starvation',
                       _sm.get('starved') == (2, t0 - 3 * 3600) and 'older' not in _sm and 'other' not in _sm))
        checks.append(('STUCK-SEAT-TRUTH: the ledger is read from its end in chunks (10 MB, one land writes 150 lines) - '
                       'a line cut by a chunk edge is neither lost nor counted twice, on a 200-byte and a 7-byte chunk',
                       starved_map(now=t0, path=_gp, chunk=200) == {'starved': (2, t0 - 3 * 3600)}
                       and starved_map(now=t0, path=_gp, chunk=7) == {'starved': (2, t0 - 3 * 3600)}))
        _deep = os.path.join(_gd, 'deep.jsonl')
        with open(_deep, 'w', encoding='utf-8') as f:
            f.write('\n'.join(['["busy", ' + '[' * 5000 + ']' * 5000 + ']',
                                '{"ev": "busy", "agent": "starved", "at": "%s"}'
                                % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0 - 60))]) + '\n')
        checks.append(('STARVED-ROBUST: a ledger line of 5000 nested brackets is over the JSON parser\'s own recursion '
                       'limit (RecursionError, measured on Python 3.12) and costs that line only',
                       starved_map(now=t0, path=_deep) == {'starved': (1, t0 - 60)}))
        _no = os.path.join(_gd, 'missing.jsonl')
        checks.append(('STUCK-SEAT-TRUTH: a missing or unreadable gate ledger is no history and never a crash (a path that '
                       'is not there, and a present path this process may not open) - and a line that is valid JSON but no '
                       'record is skipped while the real ones still count',
                       starved_map(now=t0, path=_no) == {} and gate_ends(path=_no, now=t0) == []
                       and starved_map(now=t0, path=_gd) == {}
                       and starved_map(now=t0, path=_gp2) == {'starved': (1, t0 - 60)}))
    finally:
        _sh.rmtree(_gd, ignore_errors=True)
    checks.append(('STUCK-SEAT-TRUTH: queue() carries the gate reading to the seat line, and STARVED ranks below STUCK '
                   '(an informational line: it asks for a wait, never a reseat)',
                   [r[0] for r in queue(_grows, [], agents=_gag, now=t0, gate={'busy': (2, t0 - 600)})
                    if r[1] == 'busy'] == ['STARVED'] and RANK['STARVED'] > RANK['STUCK']))
    # QUEUE-IDLE-UNREAD (engine 11-26 00:5xZ, measured): the board read timed out (90 s, the slow uplink) and every live seat
    # printed IDLE 'holds no open row' - engine_helper2 among them, 15 min after a row was routed to it
    _hub_calls = []
    _hub = lambda: (_hub_calls.append(1), ([{'id': 'h1'}], {}))[1]
    checks.append(('QUEUE-SNAPSHOT: a fresh snapshot gives the rows with no hub page; no or an empty snapshot pages the hub',
                   board_rows(_hub, snap=lambda: [{'id': 's1'}]) == [{'id': 's1'}] and not _hub_calls
                   and board_rows(_hub, snap=lambda: None) == [{'id': 'h1'}] and len(_hub_calls) == 1
                   and board_rows(_hub, snap=lambda: (_ for _ in ()).throw(OSError('x'))) == [{'id': 'h1'}]))
    checks.append(('QUEUE-IDLE-UNREAD: an unread board gives no IDLE or THIN line (no rows read is not no rows held)',
                   not [r for r in queue([], [], agents=agents, now=t0, board_read=False) if r[0] in ('IDLE', 'THIN')]))
    snap = {'t': t0 - 60, 'doc': {'agents': [{'name': 'capella', 'running': False}, {'name': 'rigel', 'running': False},
                                             {'name': 'atlas', 'running': True}, {'name': 'bot', 'running': None}]}}
    live = [{'name': 'capella'}, {'name': 'router1'}, {'name': 'atlas'}, {'name': 'bot'}, {'name': 'deneb'}]
    checks.append(('QUEUE-STOPPED: a presence agent_ctl lists as not running (capella; rigel under its hub name router1) '
                   'is dropped; running or unknown stays; an old snapshot drops nothing (11-24: 5 dormant seats read IDLE)',
                   [a['name'] for a in drop_stopped(live, snap, now=t0)] == ['atlas', 'bot', 'deneb']
                   and len(drop_stopped(live, dict(snap, t=t0 - 4000), now=t0)) == 5
                   and len(drop_stopped(live, dict(snap, t=t0 + 86400), now=t0)) == 5
                   and len(drop_stopped(live, {'t': t0, 'doc': {'agents': [None, {'name': 'atlas', 'running': False}]}}, now=t0)) == 4))
    _clk = [0.0]

    def _slow_get(tid):
        _clk[0] += 25.0
        return {'notes': [{'at': '2026-11-24T10:00:00Z', 'note': 'x'}]}
    _rows = [{'id': 'r%d' % i, 'created_by': LEAD, 'status': 'todo', 'title': 'X %d' % i} for i in range(5)]
    _out = with_full_notes(_rows, get=_slow_get, budget_s=60.0, clock=lambda: _clk[0])
    checks.append(('QUEUE-HUB-BUDGET: rows past the read budget are unread this run, never briefless (3 read, 2 unread)',
                   sum(1 for r in _out if r.get('brief_rel') == '(unread)') == 2 and len(_out) == 5))
    _selftest_capped(lambda ok, w: checks.append((w, ok)))
    _hi = [{'section': 'jobs', 'name': 'a', 'state': 'red', 'value': 'last waited: no network (cc.Down)'},
           {'section': 'jobs', 'name': 'b', 'state': 'red', 'value': 'last waited: sick link (1.4 s)'},
           {'section': 'jobs', 'name': 'c', 'state': 'red', 'value': 'last FAILED: Traceback'}]
    _fh = from_harness(_hi)
    checks.append(('QUEUE-LINK-FOLD: jobs that only waited on the link are one LINK line; a job that failed on its own stays',
                   [r[1] for r in _fh] == ['jobs/c', 'link/uplink'] and _fh[1][2] == '2 jobs waited on the link'))
    checks.append(('QUEUE-LINK-FOLD: names the jobs that waited',
                   len(_fh) == 2 and _fh[1][3].endswith(': a, b')))
    checks.append(('QUEUE-LINK-FOLD: the folded line is AMBER',
                   len(_fh) == 2 and _fh[1][:2] == ('AMBER', 'link/uplink')))
    # QUEUE-LINK-FAIL (engine 11-27 5:4x AM local, row t_26112710441230d6ee): a job that STARTED and then died on the
    # network is the link's, not the job's - measured: 'last exit 1: cc.Down: gaierror: [Errno 11001]', 18 fails of 298.
    _hf = [{'section': 'jobs', 'name': 'agent_table_route', 'state': 'red', 'value': 'last exit 1 3.2 min ago, fails 18',
            'why': 'last result: exit 1: cc.Down: gaierror: [Errno 11001]'},
           {'section': 'jobs', 'name': 'own', 'state': 'red', 'value': 'last Traceback 1.1 min ago, fails 3',
            'why': 'last result: Traceback (most recent call last)'},
           {'section': 'jobs', 'name': 'ssh', 'state': 'red', 'value': 'last exit 1 9 min ago, fails 4',
            'why': 'last result: TimeoutExpired: ssh box timed out'}]
    _fl = from_harness(_hf, {'agent_table_route': {'runs': 298, 'fails': 18}, 'ssh': {'runs': 40, 'fails': 4}})
    checks.append(('QUEUE-LINK-FAIL: a job that failed on the network after starting folds into ONE link line, named; a job '
                   'that failed on its own keeps its RED',
                   [r[1] for r in _fl] == ['jobs/own', 'link/uplink']
                   and _fl[1][2] == '2 jobs waited on or failed on the link'
                   and 'agent_table_route' in _fl[1][3] and 'ssh' in _fl[1][3]
                   and 'started and failed on the link' in _fl[1][3]))
    checks.append(('QUEUE-LINK-FAIL: the folded link line is AMBER, never RED',
                   _fl[1][:2] == ('AMBER', 'link/uplink')))
    # the exception: a job that fails that way in EVERY run it makes cannot ever reach its host - its own RED, not the link
    _fo = from_harness([_hf[0]], {'agent_table_route': {'runs': 3, 'fails': 3}})
    checks.append(('QUEUE-LINK-FAIL: a job whose every run died on the network (3 of 3) keeps its own RED',
                   [r[1] for r in _fo] == ['jobs/agent_table_route'] and _fo[0][0] == 'RED'))
    _fo2 = from_harness([_hf[0]], {'agent_table_route': {'runs': 3, 'fails': 2}})
    checks.append(('QUEUE-LINK-FAIL: one ok run in its history is enough to fold it (2 of 3 died on the network)',
                   [r[1] for r in _fo2] == ['link/uplink']))
    _fo3 = from_harness([_hf[0]])                       # no history at all: folded and named (the row's brief)
    checks.append(('QUEUE-LINK-FAIL: with no history it folds and names the job, never hides it',
                   [r[1] for r in _fo3] == ['link/uplink'] and 'agent_table_route' in _fo3[0][3]))
    _fo4 = from_harness([{'section': 'agents', 'name': 'seats', 'state': 'red', 'value': 'x',
                          'why': 'the read timed out'}])
    checks.append(('QUEUE-LINK-FAIL: only a jobs item folds - an agents/vitals read that timed out is not the link line',
                   [r[1] for r in _fo4] == ['agents/seats']))
    # PLANTS (row t_261126162933db821a, from the FREE-MUTATE run forge/current/report/mutate-tools-lead-queue.md): five
    # mutants survived that run and each one is killed here - a hand-written input and its expected value, never computed
    # the way the code computes it. Re-measured on master 271f4638 first: all five still read 44 of 44, so each plant below
    # is the ONLY thing that stops the line it guards from changing silently.
    # #1 (line 26) the IDLE rank: IDLE sits at 1.2, right behind RED. No fixture held an idle seat beside a DECIDE row, so
    # pushing IDLE behind DECIDE (1.2 -> 3.6) passed every check.
    _q_rank = queue([{'id': 'd1', 'status': 'todo', 'created_by': 'engine', 'title': 'K 1',
                      'notes': [{'at': '2026-11-21T15:36Z', 'note': 'HELP DECIDE K: a or b'}]}],
                    [], agents=[{'name': 'engine_helper2', 'last_seen': iso(60), 'status': 'active'}], now=t0)
    checks.append(('QUEUE-IDLE-RANK: an idle seat comes before DECIDE - LEARNED: IDLE 1.2 sits right behind RED, second only '
                   'to it (the mutant put it behind DECIDE and nothing noticed)',
                   [r[0] for r in _q_rank][:2] == ['IDLE', 'DECIDE']))
    # #5 (line 198) the live boundary: a presence exactly LIVE_S old counts as live today; the mutant (`>` -> `>=`) drops it.
    checks.append(('QUEUE-IDLE-LIVE-S: a presence exactly LIVE_S old is live and one second older is not - the boundary is '
                   'inside, not outside',
                   [k for k, *_ in from_idle([{'name': 'engine_helper2', 'last_seen': iso(LIVE_S), 'status': 'active'}], [], now=t0)] == ['IDLE']
                   and [k for k, *_ in from_idle([{'name': 'engine_helper2', 'last_seen': iso(LIVE_S + 1), 'status': 'active'}], [], now=t0)] == []))
    # #8 (line 341) the budget boundary: a read that lands exactly ON the budget is past it, so the row stays unread.
    _bc = [0.0]

    def _bg(tid):
        _bc[0] += 60.0
        return {'notes': []}
    _bt = [{'id': 'b1', 'created_by': LEAD, 'status': 'todo', 'title': 'X 1'},
           {'id': 'b2', 'created_by': LEAD, 'status': 'todo', 'title': 'X 2'}]
    checks.append(('QUEUE-HUB-BUDGET: a read that lands exactly ON the budget is past it - the second row stays `(unread)`, '
                   'never one more read',
                   with_full_notes(_bt, get=_bg, budget_s=60.0, clock=lambda: _bc[0])[1].get('brief_rel') == '(unread)'))
    # #9 (line 432) the vitals filter: a vitals line comes in ONCE, through from_vitals; dropping the filter lists every RED
    # meter twice.
    checks.append(('HARNESS-VITALS: a vitals line never comes twice - from_harness drops the section, from_vitals brings it',
                   from_harness([{'state': 'red', 'section': 'vitals', 'name': 'ships', 'value': 'v', 'why': 'w'}]) == []))
    # #10 (line 464) the stale-vitals words: nothing asserted the line's text, so %.1f -> %.2f changed the page silently.
    _st = from_vitals({'at': '2026-11-21T10:00:00Z', 'meters': []}, now=1795301448)[0]
    checks.append(('VITALS-STALE-WORDS: a stale reading names its age in hours with ONE decimal and says what to run',
                   _st[2].startswith('the newest vitals reading is 12.8 h old')
                   and _st[3] == 'the eyes are shut: run python -X utf8 -B tools/vitals.py --record'))
    # #11 CODEX-ON-LAND (engine 11-29 2:0x AM local, measured: ROW-WAITS d2ffdc0a landed 40 s after a CODEX-VERIFY FAIL
    # engine never read): a landed row whose newest verifier record is FAIL and has no answer after it is one MINE line
    # naming its sender; a FIX round after the FAIL answers it. Red on master: no from_landed, so neither row lists.
    _lt0 = time.time()
    _liso = lambda s: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_lt0 - s))
    _lrec = [{'at': _liso(3600), 'row': 't_lu', 'verdict': 'FAIL', 'sha': 'a' * 12, 'model': 'm', 'n_findings': 2},
             {'at': _liso(3600), 'row': 't_la', 'verdict': 'FAIL', 'sha': 'b' * 12, 'model': 'm', 'n_findings': 1},
             {'at': _liso(3500), 'row': 't_lp', 'verdict': 'PASS', 'sha': 'c' * 12, 'model': 'm', 'n_findings': 0}]
    _ltasks = [{'id': 't_lu', 'status': 'done', 'done_at': _liso(60), 'assignee': 'polaris', 'title': 'unanswered',
                'notes': [{'at': _liso(3000), 'note': 'LANDED x as y'}]},
               {'id': 't_la', 'status': 'done', 'done_at': _liso(60), 'assignee': 'engine', 'title': 'answered',
                'notes': [{'at': _liso(3000), 'note': 'LANDED x as y'},
                          {'at': _liso(1800), 'note': 'FIX engine/x: merge and re-READY'}]},
               {'id': 't_lp', 'status': 'done', 'done_at': _liso(60), 'assignee': 'engine', 'title': 'passed',
                'notes': []}]
    _ll = from_landed(_ltasks, records=_lrec, now=_lt0)
    checks.append(('CODEX-ON-LAND: a landed row whose newest verifier record is FAIL and has no answer after it is one '
                   'MINE line naming its sender; a FIX round after the FAIL answers it (0)',
                   [x[1] for x in _ll] == ['t_lu'] and _ll[0][0] == 'MINE' and 'polaris' in _ll[0][3]))
    # #11b CODEX-ON-LAND-VERDICTS (REVIEW-FIX polaris t_26112905103939eea4): ERROR/SKIPPED are not verdicts and never
    # replace a FAIL; the fleet's ANSWER/DISMISSED forms count, a lowercase 'decided' in a sentence does not.
    _lrec2 = [{'at': _liso(3600), 'row': 't_le', 'verdict': 'FAIL', 'sha': 'd' * 12, 'model': 'm', 'n_findings': 1},
              {'at': _liso(600), 'row': 't_le', 'verdict': 'ERROR', 'sha': 'e' * 12, 'model': 'm', 'n_findings': 0},
              {'at': _liso(300), 'row': 't_le', 'verdict': 'SKIPPED', 'sha': 'f' * 12, 'model': 'm', 'n_findings': 0},
              {'at': _liso(3600), 'row': 't_la2', 'verdict': 'FAIL', 'sha': '1' * 12, 'model': 'm', 'n_findings': 1},
              {'at': _liso(3600), 'row': 't_ld', 'verdict': 'FAIL', 'sha': '2' * 12, 'model': 'm', 'n_findings': 1},
              {'at': _liso(3600), 'row': 't_ll', 'verdict': 'FAIL', 'sha': '3' * 12, 'model': 'm', 'n_findings': 1},
              {'at': _liso(3600), 'row': 't_lnd', 'verdict': 'FAIL', 'sha': '4' * 12, 'model': 'm', 'n_findings': 1},
              {'at': _liso(3600), 'row': 't_lns', 'verdict': 'FAIL', 'sha': '5' * 12, 'model': 'm', 'n_findings': 1}]
    _ltasks2 = [{'id': 't_le', 'status': 'done', 'done_at': _liso(60), 'assignee': 'polaris', 'title': 'error hides fail',
                 'notes': []},
                {'id': 't_la2', 'status': 'done', 'done_at': _liso(60), 'assignee': 'engine', 'title': 'answered',
                 'notes': [{'at': _liso(1800), 'note': 'ANSWER to CODEX-VERIFY 1 on a: fixed by ROW-WAITS-3, landed'}]},
                {'id': 't_ld', 'status': 'done', 'done_at': _liso(60), 'assignee': 'engine', 'title': 'dismissed',
                 'notes': [{'at': _liso(1800), 'note': 'CODEX-VERIFY on b: DISMISSED with a reason. ...'}]},
                {'id': 't_ll', 'status': 'done', 'done_at': _liso(60), 'assignee': 'engine', 'title': 'loose decided',
                 'notes': [{'at': _liso(1800), 'note': 'the row was decided by name'}]},
                {'id': 't_lnd', 'status': 'done', 'done_at': _liso(60), 'assignee': 'engine', 'title': 'not dismissed',
                 'notes': [{'at': _liso(1800), 'note': 'CODEX-VERIFY on abc: not DISMISSED; needs a fix'}]},
                {'id': 't_lns', 'status': 'done', 'done_at': _liso(60), 'assignee': 'engine', 'title': 'not answered',
                 'notes': [{'at': _liso(1800), 'note': 'SEEN: codex FAIL has not been answered'}]}]
    checks.append(('CODEX-ON-LAND-VERDICTS: an ERROR or SKIPPED record never hides the newest FAIL; ANSWER/DISMISSED count '
                   'as answers, while a lowercase decided and the negated forms do not',
                   [x[1] for x in from_landed(_ltasks2, records=_lrec2, now=_lt0)] == ['t_le', 't_ll', 't_lnd', 't_lns']
                   and all(not _answer_after([{'at': _liso(1800), 'note': n}], _liso(3600)) for n in (
                       'CODEX-VERIFY: not actually, despite earlier reports, DISMISSED',
                       'The issue is not DECIDED: investigation continues',
                       'CODEX-VERIFY: FAIL; previous PASS was incorrect',
                       'CODEX-VERIFY: previous PASS was incorrect; FAIL',
                       'CODEX-VERIFY: FAIL. DECIDED: investigate further',
                       'CODEX-VERIFY: PASS' + chr(10) + 'FAIL: regression found',
                       'not DECIDED: investigation continues. Nothing was DECIDED',
                       'FIX engine/x: not applied, the finding stands',
                       'FIX engine/x: not applied; tests done',
                       'FIX engine/x: not applied; tests are done',
                       'CODEX-VERIFY: PASS. FAIL',
                       'CODEX-VERIFY: PASS. FAIL!',
                       'DECIDED: investigate the issue',
                       'DECIDED: investigation complete; investigate the unresolved issue',
                       'DECIDED: investigate issue A; investigation of issue B complete',
                       'DECIDED: investigate; done with tests',
                       'FIX engine/x:' + chr(10) + 'not applied, the finding stands',
                       'CODEX-VERIFY: PASS but not fixed',
                       'DECIDED: fix accepted' + chr(10) + 'not applied',
                       'ANSWER to CODEX-VERIFY: fixed' + chr(10) + 'not applied',
                       'CODEX-VERIFY: PASS but not actually applied because the required patch was ever fixed',
                       'CODEX-VERIFY: PASS was not valid',
                       'CODEX-VERIFY: PASS; not fixed, but ready for investigation',
                       'FIX engine/x: patch not implemented, finding stands',
                       'ANSWER to CODEX-VERIFY: no fix was applied',
                       'FIX engine/x: no changes were applied',
                       'CODEX-VERIFY: PASS, but FAIL: regression found',
                       'CODEX-VERIFY FAIL; previous PASS',
                       'FIX engine/x: no fix was made; finding stands',
                       'CODEX-VERIFY: PASS, but FAIL regression found',
                       'FIX engine/x: no fix available; investigation continues',
                       'FIX engine/x: previously fixed; no fix available; investigation continues',
                       'CODEX-VERIFY: PASS, although FAIL regression found',
                       'DECIDED: no fix was applied',
                       'FIX engine/x: investigation continues',
                       'FIX engine/x: not ready; investigation continues',
                       'CODEX-VERIFY: PASS; regression FAIL found',
                       'DECIDED: the patch was not actually applied',
                       'CODEX-VERIFY: PASS; regression FAIL was found',
                       'FIX engine/x: ready for investigation',
                       'CODEX-VERIFY: PASS; regression FAIL detected',
                       'ANSWER to CODEX-VERIFY: fixed; FAIL detected',
                       'FIX engine/x: fixed; FAIL detected. DECIDED: investigate',
                       'DECIDED: investigate further',
                       'ANSWER to CODEX-VERIFY: not fixed yet'))
                   and all(_answer_after([{'at': _liso(1800), 'note': n}], _liso(3600)) for n in (
                       'Investigation is not complete' + chr(10) + 'DECIDED: accept the finding',
                       'CODEX-VERIFY: not reproducible. PASS; fixed',
                       'CODEX-VERIFY: not fixed previously. PASS; fixed now',
                       'CODEX-VERIFY: PASS; not fixed before, but fixed now',
                       'CODEX-VERIFY: PASS was not valid, but PASS is valid now',
                       'CODEX-VERIFY: not fixed before, but PASS is valid now',
                       'CODEX-VERIFY: PASS; previous FAIL is resolved',
                       'CODEX-VERIFY: no failures, PASS',
                       'DECIDED: do not change the code',
                       'DECIDED: do not change what was implemented',
                       'DECIDED: investigation complete; fix applied',
                       'DECIDED: fix accepted; investigation completed',
                       'DECIDED: investigation into the issue is complete; fix applied',
                       'DECIDED: no fix is needed',
                       'CODEX-VERIFY: PASS; no fix is needed',
                       'FIX engine/x: no fix is needed; ready',
                       'DECIDED: not applied before, but applied now',
                       'CODEX-VERIFY: PASS; no FAIL was found',
                       'CODEX-VERIFY: PASS; FAIL was not found',
                       'CODEX-VERIFY: PASS; FAIL has not been found',
                       'CODEX-VERIFY: PASS; no fix was needed',
                       'CODEX-VERIFY: PASS; FAIL was not detected',
                       'CODEX-VERIFY: PASS; FAIL has not been detected',
                       'SEEN: codex FAIL: answered by ROW-WAITS-3',
                       'CODEX-VERIFY: PASS; no failures found'))))
    # #12 FLEET-FIRE (PROBLEM correction:selfblock, the admin 11-28 11:55 AM local): the real shape of engine's DM record
    # that day - the stream guard's ALARM three times in 2.1 h. Red on master: no reading, so nothing is listed.
    import calendar as _cal
    _fz = lambda s: _cal.timegm(time.strptime(s, '%Y-%m-%dT%H:%M:%SZ'))
    _sa = 'ALARM STREAM-AGAINST-STOP: phone_honor is streaming (1m 30s, app 1.86) while the hub command is stop since %s.'
    _rec = {'engine': [{'seq': 87362, 'from': 'engine_helper', 'at': '2026-11-28T14:44:06Z', 'text': _sa % '14:4'},
                       {'seq': 87364, 'from': 'engine', 'at': '2026-11-28T14:46:05Z', 'text': 'engine -> x: ANSWER 87362'},
                       {'seq': 87423, 'from': 'engine_helper', 'at': '2026-11-28T15:45:28Z', 'text': _sa % '15:29'},
                       {'seq': 87423, 'from': 'engine_helper', 'at': '2026-11-28T15:45:28Z', 'text': _sa % '15:29'},
                       {'seq': 86851, 'from': 'forge', 'at': '2026-11-28T15:50:00Z',
                        'text': 'forge -> engine: ALARM pass-on (free_flow.jsonl, newest line - the writer, yours)'},
                       {'seq': 87470, 'from': 'engine_helper', 'at': '2026-11-28T16:51:03Z', 'text': _sa % '16:39'}],
            'site': [{'seq': 87471, 'from': 'engine_helper', 'at': '2026-11-28T16:51:04Z', 'text': _sa % '16:39'}]}
    _fr = from_repeats(_rec, now=_fz('2026-11-28T16:53:36Z'))
    checks.append(('FLEET-FIRE: an alarm that reached a seat 3 times in 2.1 h is ONE RED line naming its head, count, '
                   'sender and every seat it reached (a duplicate seq counts once; a single alarm and an ANSWER do not)',
                   [x[:2] for x in _fr] == [('RED', 'dm/ALARM STREAM-AGAINST-STOP')]
                   and _fr[0][2].startswith('3 times in 2.1 h from engine_helper (to engine 3, site 1)')))
    checks.append(('FLEET-FIRE-QUIET: the line leaves once the source is quiet for twice its gap (2.2 h), never before',
                   from_repeats(_rec, now=_fz('2026-11-28T19:00:00Z')) != []
                   and from_repeats(_rec, now=_fz('2026-11-28T19:10:00Z')) == []))
    _gr = {'at': '2026-11-29T01:40:02Z', 'guard_new': {'name': 'guard_new', 'value': 7, 'target': '0 new guards',
           'state': 'AMBER', 'why': 'guard_destructive.py refused 106 time(s) for engine (file guard_destructive.py)'}}
    _gn = _fz('2026-11-29T02:00:00Z')
    checks.append(('FLEET-FIRE-GUARDS: a firing guard is guard_watch\'s own AMBER line; GREEN says nothing; a reading 3 h '
                   'old is one stale line',
                   [x[:2] for x in from_guards(_gr, now=_gn)] == [('AMBER', 'guards/guard_new')]
                   and 'refused 106' in from_guards(_gr, now=_gn)[0][3]
                   and from_guards(dict(_gr, guard_new={'state': 'GREEN'}), now=_gn) == []
                   and [x[1] for x in from_guards(_gr, now=_gn + 4 * 3600)] == ['guards/stale']
                   and from_guards(None) == []))
    # AIM-DRY: the 11-29 05:46Z shape - 15 questions, every one held, 0 posted - is RED; a posted card or one open question is not
    _dry = {'posted': 0, 'at_epoch': _gn - 60, 'questions': [
        {'id': 'criterion:corrections', 'state': 'held: 6 card(s) in 24 h'},
        {'id': 'problem:t_x', 'state': 'held: no unread source (each search of this question ran in the last 24 h)'},
        {'id': 'criterion:broke_corrections', 'state': 'met: last 24 h 0'},
        {'id': 'problem:t_y', 'state': 'declared pause: the admin strategy freeze'}]}
    checks.append(('AIM-DRY: LM-AIM posting 0 cards with every question held is one RED line naming the caps; a posted card, an '
                   'open or wanting question, an old status or none says nothing',
                   [x[:2] for x in from_aim(_dry, now=_gn)] == [('RED', 'aim/dry')]
                   and '1 at the 6-a-day cap' in from_aim(_dry, now=_gn)[0][2]
                   and from_aim(dict(_dry, posted=8), now=_gn) == []
                   and from_aim(dict(_dry, questions=_dry['questions'] + [{'id': 'study:t_z', 'state': 'open: posted t_c'}]),
                                now=_gn) == []
                   and from_aim(dict(_dry, questions=[{'id': 'study:t_z', 'state': 'wants: NET the pass ran out of time'}]),
                                now=_gn) == []
                   and from_aim(_dry, now=_gn + 3600) == [] and from_aim(None) == []))
    for w, ok in checks:
        print(('ok   ' if ok else 'FAIL ') + w)
    bad = [w for w, ok in checks if not ok]
    print('LEAD QUEUE SELFTEST: %d of %d' % (len(checks) - len(bad), len(checks)))
    return 1 if bad else 0


def my_goals(lead=LEAD):
    """DECIDE-WIDE: the active goal ids the lead owns, read from the hub; an empty set when the read fails (the queue then
    lists what it did before: rows the lead created)"""
    try:
        sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
        import cc
        return lead_goals(cc.Hub(lead).call('/api/goals', tries=1, timeout=FULL_NOTES_TIMEOUT_S) or {}, lead)
    except Exception:                                     # noqa: BLE001 - no goals read: the old scope, never a crash
        return set()


def main(argv):
    if '--selftest' in argv:
        return selftest()
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    import harness as H
    import lead_clock as LC
    # QUEUE-OFFLINE (engine 11-25 09:5xZ, measured: the house uplink at 570 ms with 40 % loss, the board read died on a TLS
    # handshake timeout and the wake's first step printed a traceback): with no board the queue still shows what is read
    # locally (vitals, the harness), and says the board is unread - never a crash, never a silent empty queue
    board_down = None
    board_read = True
    goals = set()
    try:                                                  # QUEUE-OFFLINE: the board read retries for minutes on a dead link;
        goals = my_goals()                                # DECIDE-WIDE: the goals whose rows' HELP DECIDE engine answers
        tasks = capped(lambda: with_full_notes(board_rows(LC.read_hub), goals=goals), BOARD_BUDGET_S)    # capped here
    except Exception as e:                                # noqa: BLE001 - cc.Down, its timeouts, or the cap
        tasks, board_down = [], '%s: %s' % (type(e).__name__, str(e)[:120] or 'no answer in %d s' % BOARD_BUDGET_S)
        board_read = False
    import vitals as V                                    # VITALS: the SuperLeader's eyes, the newest recorded reading
    rd = V.last_reading()
    vit = from_vitals(rd)
    try:                                                  # LIVE-RECHECK (as lead_hold): an hour-old red is read again live
        import lead_hold as LH
        keep = {n for n, _w in LH.still_red([(r[1][len('vitals/'):], r[3]) for r in vit if r[1].startswith('vitals/')
                                             and r[1] != 'vitals/stale'], rd, time.time(), LH.live_state)}
        vit = [r for r in vit if not r[1].startswith('vitals/') or r[1] == 'vitals/stale'
               or r[1][len('vitals/'):] in keep]
    except Exception:                                     # noqa: BLE001 - the recorded reds stand when the recheck cannot run
        pass
    agents = None
    parked = {}
    loops_stuck = []
    try:                                                  # QUEUE-IDLE: the hub's presence rows (one read)
        cc_dir = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
        if cc_dir not in sys.path:
            sys.path.insert(0, cc_dir)
        import cc
        r = cc.Hub(LEAD).call('/api/agents', tries=1, timeout=20)
        agents = r.get('agents', r) if isinstance(r, dict) else r
        try:                                              # QUEUE-STOPPED: agent_ctl's process read is the second instrument
            with open(os.path.join(cc_dir, 'agent_ctl_list.json'), encoding='utf-8') as f:
                snap = json.load(f)
            parked = parked_seats(snap)                   # QUEUE-PARKED: a parked desktop seat takes no row, so never IDLE
            agents = drop_stopped(agents, snap)
            loops_stuck = from_loops(snap)                # LOOP-STUCK: the process view's loop seats
        except (OSError, ValueError):
            pass
    except Exception:                                     # noqa: BLE001 - no presence read: no IDLE lines, never a crash
        agents = None
    try:                                                  # QUEUE-OFFLINE: the harness reads the box too (ssh); capped the same
        items = capped(lambda: H.status()['items'], BOARD_BUDGET_S)
    except Exception as e:                                # noqa: BLE001
        items = []
        board_down = (board_down + '; ' if board_down else '') + 'harness unread (%s)' % type(e).__name__
    job_status = {}
    try:                                                  # QUEUE-LINK-FAIL: a job's own runs/fails, to tell "it never can
        job_status = capped(lambda: H.read_jobs()['status'], BOARD_BUDGET_S)   # reach its host" from a link blip (local file)
    except Exception:                                     # noqa: BLE001 - no history: every link failure folds, as before
        job_status = {}
    landed = []
    try:                                                  # CODEX-ON-LAND: landed rows whose newest verifier FAIL has no answer
        landed = from_landed(tasks, cache_path=ANSWERED_CACHE)   # ANSWERED-CACHE on the live run only
    except Exception:                                     # noqa: BLE001 - the queue still lists the rest
        pass
    fire = []
    try:                                                  # FLEET-FIRE: repeated alarms and firing guards (local records)
        fire = from_repeats(dm_records()) + from_guards(guard_reading()) + from_aim(aim_status(), supply=phone_supply(tasks))
    except Exception:                                     # noqa: BLE001 - the queue still lists the rest
        pass
    try:                                                  # LEAD-LIMIT: a Claude seat paused on its usage limit (local file)
        fire += from_limits(limit_reading())
    except Exception:                                     # noqa: BLE001 - the queue still lists the rest
        pass
    try:                                                  # WAITS-ARRIVED: every plan line whose waits all arrived, at once
        fire += from_waits()
        fire += loops_stuck
    except Exception:                                     # noqa: BLE001 - the queue still lists the rest
        pass
    gate = {}
    try:                                                  # STUCK-SEAT-TRUTH: the gate's busy give-ups (a local log, end-first)
        gate = starved_map()
    except Exception:                                     # noqa: BLE001 - no gate history: the STUCK lines stand as they did
        gate = {}
    q = queue(tasks, items, vitals=vit, agents=agents, board_read=board_read, parked=parked, status=job_status,
              landed=landed, fire=fire, rules=route_rules(), gate=gate, goals=goals)
    if board_down:
        print('LEAD QUEUE: the board is UNREAD (%s) - rows and IDLE seats are missing below; vitals and the harness are local'
              % board_down)
    print(json.dumps(q) if '--json' in argv else render(q))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
