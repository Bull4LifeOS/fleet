#!/usr/bin/env python3
"""idle_route.py - an IDLE paid seat gets the hardest unheld PROBLEM row, automatically (engine's IDLE-ROUTE).

Measured 11-29 00:2xZ/00:5xZ: lead_queue printed "IDLE gemini_paid, holds no open row" twice while eleven PROBLEM rows
read "LANE ... nobody holds it", and engine routed them by hand. This is the plumbing that ends that step.

    python -X utf8 -B tools/idle_route.py [--apply] [--dry] [--selftest]

The rule for who is idle is NOT re-implemented here: it is lead_queue's own from_idle(), over the same two instruments
lead_queue uses - the hub's presence rows (/api/agents) and agent_ctl's process snapshot (agent_ctl_list.json, whose
parked_seats() keeps a parked seat out). The hand-off is route_row.route(), which writes the ROUTED note AND the FIX DM,
so a routed row cannot stop at a note. So this tool adds exactly one thing: which row goes to which idle seat, and when.

KEPT, and each one is a test below:
- a DECLARED PAUSE or a parked seat is never a target: it is not IDLE in lead_queue's reading, and this uses that reading;
- a FREE-FIX row is never handed out: those are free seats' cards, not paid work;
- a row another seat CLAIMED or already holds is never taken. Only a row nobody holds is offered.
One row per idle seat per pass: a seat given two rows holds two, and pulling a second row at once is how a queue fills
with claimed rows nobody started.

Exit 0 on a good pass, 1 when the pass itself broke (a board read that failed is named, never read as "no rows").
"""
import argparse
import datetime
import json
import os
import re
import sys
import time
from fail_signal import PROBLEM_RX
from route_row import lease_over as _lease_over   # a claim is re-assignable once its lease expires (k-TP release)

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
HOME = os.path.expanduser('~')
# Fallback to standard user folder if HOME is an agent profile directory
_REAL_HOME = os.environ.get('HOMEDRIVE', '') + os.environ.get('HOMEPATH', '')
if not _REAL_HOME:
    _REAL_HOME = HOME
CC_DIR = os.path.join(_REAL_HOME if os.path.exists(os.path.join(_REAL_HOME, 'B4L_CommandCenter')) else HOME, 'B4L_CommandCenter')

PAID_SEATS = ('gemini_paid', 'polaris', 'capella', 'antares')     # the brief's four: the seats that cost money

# MERGE 12-09 (forge): origin/master's AREA-ROUTE rewrote around this block and does not carry FOCUS_SEATS at all, so the
# LEAD-HOLD block stays whole - the merge kept it and took master's area gate, which lives outside this hunk. In vitals.py the
# same merge kept BOTH meters at the one tuple: m_release_share (this branch) and m_runner_lane (master, RL6).

# LEAD-HOLD part (3), engine 12-09 02:1xZ: the focus binds a LEAD too, or the release's own page work goes to nobody while
# site and bot keep taking side rows off the board.
LEADS = ('site', 'bot')
FOCUS_SEATS = PAID_SEATS + LEADS
# LEAD-HOLD part (4), engine 12-09 02:1xZ from site 102796: the SUITE GH page rows (GH-013 00:53Z, GH-012 01:55Z, GH-011
# 02:07Z) were routed to site and each parked blocked, because her account was past 95 % of the week. Outside the focus a
# lane's own page row now waits unrouted rather than striking. The reading is goal.json's power.accounts (one artifact read
# a pass); a reading that says nothing holds nothing.
GOAL_REL = 'engine/current/data/goal.json'
LEAD_HOLD_PCT = 95.0
# RL-FOCUS (row t_261209012438c180af, RELEASE-1209, the admin 12-08 ~7:4x PM local): while the release runs, a PAID seat
# is offered only rows of the release's own tag, so the router cannot refill a paid seat with side work. The file is
# plans/release_focus.json {goal, tag, until, floor}; missing, unreadable or expired = no focus at all, which changes
# nothing (a release that ends must never leave the paid fleet with nothing to take). Free seats and phones are untouched.
FOCUS_REL = os.path.join('plans', 'release_focus.json')
FOCUS_TAG_DEFAULT = '[REL '


def focus_path(root=None):
    """where the focus file is: $B4L_RELEASE_FOCUS, else plans/release_focus.json beside the tools/ folder"""
    return os.environ.get('B4L_RELEASE_FOCUS') or os.path.join(root or os.path.dirname(HERE), FOCUS_REL)


def _ts(text):
    """a UTC stamp as seconds, or None when it is not one ('2026-12-11T23:00Z' and the +00:00 form both read)"""
    s = str(text or '').strip()
    if not s:
        return None
    if s.endswith('Z'):
        s = s[:-1] + '+00:00'
    try:
        d = datetime.datetime.fromisoformat(s)
    except ValueError:
        return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=datetime.timezone.utc)
    return d.timestamp()


def power_goal(path=None, fetch=None):
    """goal.json's power block for the LEAD-HOLD gate, or None. $B4L_POWER_GOAL may name a file (tests, a saved copy) or
    be 'off' to read nothing; otherwise one artifact read a pass. A read that fails, or a body that is not JSON, is None:
    a gate that cannot read a meter must never be the reason nobody gets the row."""
    env = os.environ.get('B4L_POWER_GOAL')
    if env and str(env).strip().lower() == 'off':
        return None
    p = path or (env if env else None)
    if p:
        try:
            with open(p, encoding='utf-8') as f:
                d = json.load(f)
            return d if isinstance(d, dict) else None
        except (OSError, ValueError):
            return None
    if fetch is not None:
        try:
            d = fetch()
            return d if isinstance(d, dict) else None
        except Exception:                                    # noqa: BLE001 - fail open
            return None
    try:
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        import fleet_lanes as F
        r = F.api('/api/artifacts/read?rel=' + GOAL_REL) or {}
        d = json.loads(r.get('body') or '{}')
        return d if isinstance(d, dict) else None
    except Exception:                                        # noqa: BLE001 - fail open
        return None


def account_over(seat, goal, pct=LEAD_HOLD_PCT):
    """(True, used) when the seat's own account reads over pct of the week; (False, used or None) otherwise. The account is
    found by the seat's name in power.accounts.list[].seats, so a seat nobody's meter names is never held."""
    block = ((goal or {}).get('power') or {}).get('accounts') or {}
    rows = (block.get('list') if isinstance(block, dict) else None) or []
    for a in rows:
        if not isinstance(a, dict):
            continue
        if str(seat) in [str(x) for x in (a.get('seats') or [])]:
            try:
                used = float(a.get('used_pct'))
            except (TypeError, ValueError):
                return False, None
            return used > float(pct), used
    return False, None


def lead_holds(seat, row, goal=None, pct=LEAD_HOLD_PCT, focus=None):
    """LEAD-HOLD (part 4): a lane's OWN page row waits unrouted while that seat's account is over pct of the week, so the
    row stops being parked blocked by a strike. Inside the focus the tag rule already decides who takes what."""
    if focus:
        return False
    lane = str((row or {}).get('lane') or '')
    if not lane or lane != str(seat):
        return False
    over, _used = account_over(seat, goal, pct)
    return over


def release_focus(now=None, path=None):
    """the ACTIVE focus as {goal, tag, until, floor}, or None - a missing, broken or expired file changes nothing.

    Read once per pass, never per row: the pass makes one decision about the focus and every paid seat answers from it."""
    p = path or focus_path()
    try:
        with open(p, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return None
    if not isinstance(d, dict):
        return None
    tag = str(d.get('tag') or '')
    end = _ts(d.get('until'))
    if not tag.strip() or end is None:
        return None
    # the tag's own trailing space is part of it ('[REL ' must not match a '[RELEASE' title), so it is kept verbatim
    if float(now if now is not None else time.time()) >= end:
        return None
    try:
        floor = float(d.get('floor'))
    except (TypeError, ValueError):
        floor = 0.6
    return {'goal': str(d.get('goal') or ''), 'tag': tag, 'until': str(d.get('until') or ''), 'floor': floor,
            'path': p}


def focus_open(focus, rows, log=None):
    """the focus while an open row still carries its tag, else None - a drained focus binds no seat.

    FOCUS-EMPTY (engine 12-10, row t_261210014157ab1f38): measured 01:41Z, plans/release_focus.json held '[REL ' until 12-11 23:00Z
    with 0 open '[REL ' rows on the board, so polaris, capella and antares sat awake with nothing while 8 paid-lane GAIN rows and the
    stage-2 test row waited. A focus with nothing left to take is an ended release, and RL-FOCUS's own rule says an ended release must
    never leave the paid fleet with nothing to take. `rows` are routable_rows' tuples (score, id, title, cls) or board dicts."""
    if not focus or not focus.get('tag'):
        return focus
    tag = str(focus.get('tag'))
    for r in rows or ():
        t = r.get('title') if isinstance(r, dict) else (r[2] if len(r) > 2 else '')
        if str(t or '').startswith(tag):
            return focus
    if log:
        log('idle_route: the focus %r has no open row left: it binds no seat this pass (FOCUS-EMPTY)' % tag)
    return None


def focus_allows(seat, title, focus, paid=FOCUS_SEATS):
    """can this seat be offered this row under the focus? A paid seat OR a lead: only the release's tag (part 3). Anyone
    else - the free fleet and the phones - anything."""
    if not focus:
        return True
    if str(seat) not in paid:
        return True                                       # free seats and the phones are untouched by design
    return str(title or '').startswith(str(focus.get('tag') or FOCUS_TAG_DEFAULT))
# MERGE 12-09 (forge): the branch used to define PROBLEM_RX here, from CV-KEY-COLON, to keep a full 'correction:<class>' key.
# origin/master moved that regex into fail_signal and widened it to take a punctuated path whole ('tools/my a+b.py'), which
# the local copy shadowed - the import at the top now serves every use, and fail_signal's own plants pin the grammar.
VITALS_RED_RX = re.compile(r'VITALS-RED\s+(\w+):')       # vitals' own tracking row, one per meter
SCORE_RX = re.compile(r'score\s+([0-9]+(?:\.[0-9]+)?)')
OPEN_STATUSES = ('todo', 'claimed', 'running', 'blocked')
# IDLE-ROUTE-ALL (row t_261129191848d6f835, the admin 11-29: "the free fleet stuck in waiting mode most of the time"; measured
# 19:1xZ: sirius, capella, antares, orion and lyra "agent_ctl awake, 0 rows done in 2 h" while 67 free-lane rows were open, and this
# tool printed "nothing to hand out (idle paid seats 0, unheld PROBLEM rows 0)"). Two limits caused that, and both are gone here: the
# seat set was the four PAID seats, and the row set was PROBLEM titles only. A routing pass now covers every awake seat that holds
# nothing (paid AND free) and every unheld open row a seat can actually do.
LEADS = ('engine', 'site', 'bot')                  # a lead routes rows; it does not take cards
FLEET = 'engine'                                   # ROUTE-FLEET: this pass hands out rows of ITS OWN lane; another lane's row has an owner
# ROUTE-FLEET-2: a row that carries no fleet field may still name its lane in its own title - "HEALTH H13:bot: vultr:..." does. The lane
# must be the title's prefix (after an optional "HEALTH <id>:" head) and be followed by a colon, so a card that mentions "bot" later in
# its title is not misread as a bot row.
LANE_IN_TITLE = re.compile(r'^\s*(?:HEALTH\s+[A-Za-z]?\d+\s*:\s*)?(engine|site|bot)\s*:', re.I)
PHONE_HARNESS = ('phone',)                         # the phones take phone cards and nothing else
CODE_HARNESS = ('claude', 'opencode', 'hermes', 'dsh', 'codex', 'openai', 'qwen', 'gemini')
RSI_CARD_RX = re.compile(r'\[D3\]\s*RSI-CARD', re.I)      # the phones' card: NEVER routed to a seat
FREE_FIX_RX = re.compile(r'FREE-FIX', re.I)               # a free seat's card: never handed to a paid seat (the KEEP)
CODE_ANSWER_RX = re.compile(r'CODEX-ANSWER', re.I)        # a code seat's card
# ROUTE-HOLD (engine's review, finding c4eda4ef on :78, reproduced on a fake hub at origin/master): route_row.route()
# writes a ROUTED note and a FIX DM and sets NO assignee and NO claim (the hub has no assignment for a build row), so the
# very next 600 s pass saw the same row unheld and routed it again - a second note, a second FIX DM, and as soon as a
# second paid seat was IDLE and came first in /api/agents order, the SAME row went to a second seat and the first seat got
# a different one: duplicate paid work and a seat holding two DMs. agent_table keeps route_state.json for exactly this
# reason; this is that memory. A routed row is HELD for ROUTE_HOLD_S, and the seat it went to is busy for the same time.
ROUTE_HOLD_S = 3600
STATE_FILE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'idle_route_state.json')
_EVENTS = {'tried': False, 'ok': False, 'by': {}}


def score_of(title):
    """a PROBLEM row's score from its own title ("score 67154"), 0 when it carries none"""
    m = SCORE_RX.search(str(title or ''))
    return float(m.group(1)) if m else 0.0


def _claim_live(claim):
    """True when `claim` is a live hold: a seat reserved the row and its lease has not expired."""
    return bool(claim.get('by')) and not _lease_over(claim)


def _claim_dead(claim):
    """True when this claim is explicitly dead: the hub marked it expired (route_row.lease_over reads that flag
    first). A dead claim releases the row on the next tick even if an assignee is still printed on it - k-TP: the
    stalled seat's hold ends, another seat takes the row. A lease whose 'until' passed but that the hub has not
    marked expired still reads as not live (claim_live is False) and releases the row when no assignee holds it."""
    return bool(claim.get('by')) and bool(claim.get('expired'))


def declared_pauses():
    """{key: {'since','why','backers'}} - fail_signal.declared_pauses()' table, the one place a pause keeps its SINCE.
    declared_pause_keys() keeps only the words; idleroute needs the time to tell a cluster that stopped at the pause from
    one that kept failing through it. {} when fail_signal cannot be read: then nothing is a pause (said by the pass)."""
    try:
        import fail_signal as FS
        pauses, _stale = FS.declared_pauses()
        return dict(pauses or {})
    except Exception:                                     # noqa: BLE001 - unreadable means "no pause known"
        return {}


def events_for(key):
    """the events fail_signal published for `key` (fail_events.jsonl, its own output), or None when that file cannot be
    read. Read once per pass."""
    if not _EVENTS['tried']:
        _EVENTS['tried'] = True
        try:
            import fail_signal as FS
            for item in FS.read_jsonl(FS.EVENTS) or []:
                # AUDIT-FIX: read_jsonl answers [(line number, doc)], not the docs - the loop called .get on the tuple, so
                # every live read raised, _EVENTS['ok'] went False and events_for answered None for every key (the pause
                # straddle rule and the live-green skip never ran). A bare dict (a test seam) still reads.
                e = item[1] if isinstance(item, tuple) and len(item) == 2 else item
                if not isinstance(e, dict):
                    continue
                k = str(e.get('key') or '')
                if k:
                    _EVENTS['by'].setdefault(k, []).append(e)
            _EVENTS['ok'] = True
        except Exception:                                 # noqa: BLE001 - no history is not "no failures"
            _EVENTS['ok'] = False
    return _EVENTS['by'].get(str(key), []) if _EVENTS['ok'] else None


def live_vitals_states():
    """{meter: state} from fail_signal.live_states(), or {} when unreadable/stale (LIVE-GREEN)."""
    try:
        import fail_signal as FS
        return FS.live_states()
    except Exception:                                     # noqa: BLE001
        return {}


def live_green_hides(key, states, events_fn=None):
    """True when this key is a vitals meter the newest reading reports GREEN and all its events are vitals-sourced.
    IDLE-ROUTE-LIVE-GREEN (row t_261130005753cbe5ff): fail_signal drops green vitals meters before minting (7b4ee265),
    but an already-open PROBLEM row on the board would still be routed to an idle seat. A recovered vitals meter reporting
    GREEN is not real work and is skipped so idle seats take genuine faults."""
    if not states:
        return False
    st = str(states.get(str(key)) or '').upper()
    if st != 'GREEN':
        return False
    evs = (events_fn or events_for)(key)
    if not evs:
        return False
    try:
        sources = {str(e.get('source')) for e in evs if isinstance(e, dict)}
        return sources == {'vitals'}
    except Exception:                                      # noqa: BLE001
        return False


def meter_waits(title, states):
    """True when this is vitals' own tracking row of a meter the newest reading does not report RED.
    METER-NOT-RED (12-05, row t_261204061527bd4459): the trunk_moves row stays open until vitals reads GREEN twice, and while
    the meter read AMBER (the layers held) it was still "the hardest unheld plain row": three idle seats in 14 h were handed
    a row with nothing to do. RED again, it is handed out again; no reading (stale, unreadable) hides nothing."""
    m = VITALS_RED_RX.search(str(title or ''))
    return bool(m) and str((states or {}).get(m.group(1)) or '').upper() in ('AMBER', 'GREEN')


def pause_still_hides(key, pauses, events_fn=None):
    """True when a STANDING declared pause explains this key's WHOLE cluster, so the row stays unhanded.
    IDLE-ROUTE-PAUSE (engine's review, finding f1f3fa08 on :74, reproduced on the live table): this tool skipped every key
    on a pause whatever its events looked like, while fail_signal suppresses such a cluster only when ALL its events are
    inside the pause or ALL before it (fail_signal.pause_covers). Live at 04:34Z the uptime cluster (11 events, score
    27114) straddled its pause's 17:20Z - 10 before, 1 at 19:05:27Z - and fail_signal printed 'straddles its pause, so
    still minted', while idle_route dropped the row at :74: a live fault never handed to a paid seat, and the docstring's
    promise ('the skip cannot hide a fault that came back') was not kept. A pause is a lead's decision, so the skip STAYS
    when the evidence is missing: an unreadable event history, or a pause row that carries no since (the old {key: words}
    shape) keeps the row unhanded rather than spending a seat on a fault nobody proved."""
    pause = (pauses or {}).get(str(key))
    if pause is None:
        return False
    if not isinstance(pause, dict) or pause.get('since') is None:
        return True                                        # no since to test: the old rule, unchanged
    evs = (events_fn or events_for)(key)
    if evs is None:
        return True                                        # history unreadable: keep a lead's pause
    try:
        import fail_signal as FS
        return bool(FS.pause_covers(evs, pause))
    except Exception:                                      # noqa: BLE001 - no rule, no routing past a pause
        return True


def load_state(path=None):
    """{key: {'at','seat','row'}} - the rows this tool has routed and has not seen claimed, from its own state file"""
    try:
        with open(path or STATE_FILE, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def save_state(state, path=None):
    """atomic write (temp + the fleet's own replace), so a reader never sees a half-written memory"""
    path = path or STATE_FILE
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = '%s.tmp%d' % (path, os.getpid())
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(state or {}, f, indent=1, sort_keys=True)
        try:
            from state_io import replace as _safe_replace
        except ImportError:
            _safe_replace = os.replace
        _safe_replace(tmp, path)
        return True
    except OSError:
        return False


def held_keys(state, now=None, hold_s=ROUTE_HOLD_S):
    """{key} of rows routed recently enough to still count as HELD (their seat has not claimed yet)"""
    now = now if now is not None else time.time()
    out = set()
    for k, v in (state or {}).items():
        at = (v or {}).get('at') if isinstance(v, dict) else None
        if isinstance(at, (int, float)) and now - at < hold_s:
            out.add(str(k))
    return out


def busy_seats(state, now=None, hold_s=ROUTE_HOLD_S):
    """{seat} holding a row this tool handed out recently: it is not IDLE, whatever the hub still reads"""
    now = now if now is not None else time.time()
    out = set()
    for v in (state or {}).values():
        if isinstance(v, dict) and isinstance(v.get('at'), (int, float)) and now - v['at'] < hold_s:
            if v.get('seat'):
                out.add(str(v['seat']))
    return out


def declared_pause_keys():
    """{key: why} for every key on a STANDING declared pause, read from fail_signal.declared_pauses() - the one place the
    fleet already records 'we chose this state'. A pause whose backer jobs resumed is dropped there, so this never hides a
    fault that came back. {} when fail_signal cannot be read: then no key is a pause and nothing is skipped silently."""
    try:
        import fail_signal as FS
        pauses, _stale = FS.declared_pauses()
        return {str(k): str((v or {}).get('why') or '') for k, v in (pauses or {}).items()}
    except Exception:                                     # noqa: BLE001 - unreadable means "no pause known", said by the pass
        return {}


def unheld_problem_rows(tasks, paused=None, held=(), events_fn=None, live_states=None):
    """[(score, row_id, title)] - PROBLEM rows nobody holds, hardest first.
    A row is held when it carries an assignee or a claim, or is not open; a FREE-FIX row is never a candidate: those are
    free seats' cards and handing one to a paid seat spends money on a card (KEEP).
    A row whose key is on a DECLARED PAUSE is never a candidate either: handing a paused state to a seat spends its turn on
    a fault nobody has, and the first live hand-off did exactly that (gpu_duty to gemini_paid, 01:27:57Z). `paused` is
    declared_pauses()' answer (key -> {'since','why'}) or declared_pause_keys()' (key -> words); None reads it here.
    `held` is held_keys()' answer (rows this tool routed and no one has claimed yet); they are not candidates either."""
    paused = declared_pauses() if paused is None else paused
    states = live_vitals_states() if live_states is None else live_states
    held = set(held or ())
    out = []
    for t in tasks or []:
        title = str(t.get('title') or '')
        m = PROBLEM_RX.match(title)
        if not m:
            continue
        key = str(m.group(1)).replace('\\', '/')
        if key in held:                                    # ROUTE-HOLD: this tool already handed it out
            continue
        if pause_still_hides(key, paused, events_fn):      # DECLARED PAUSE, and it still explains the whole cluster
            continue
        if live_green_hides(key, states, events_fn):       # LIVE-GREEN: recovered vitals meter reporting GREEN
            continue
        claim = (t.get('claim') or {}) or {}
        claim_by = str(claim.get('by') or '')
        claim_live = _claim_live(claim)
        claim_dead = _claim_dead(claim)
        assignee = str(t.get('assignee') or '').strip()
        # a live claim holds the row; an assignee holds it unless the only claim on it is that same seat's dead claim
        if claim_live or (bool(assignee) and not (claim_dead and claim_by == assignee)):
            continue   # a live hold stays with its seat; an explicitly dead claim by the holder releases it (k-TP)
        if str(t.get('status') or '') not in OPEN_STATUSES:
            continue
        out.append((score_of(title), str(t.get('id') or ''), title))
    return sorted(out, key=lambda x: (-x[0], x[1]))


def choose(idle_seats, rows):
    """[(seat, row_id, title)] - the hardest unheld row for each idle seat, exactly ONE row per seat.
    `rows` is unheld_problem_rows()' answer; nothing is re-sorted here, so the order a caller saw is the order it acts on.
    (A seat given two rows holds two, and pulling a second row at once is how a queue fills with claimed rows nobody
    started - so the loop stops at one row per seat and the next pass offers the rest.)"""
    picked, used = [], set()
    for seat in idle_seats or []:
        row = next((r for r in rows if r[1] not in used), None)
        if row is None:
            break
        used.add(row[1])
        picked.append((seat, row[1], row[2]))
    return picked


def idle_paid_seats(tasks, agents, snap=None, paid=PAID_SEATS, now=None):
    """[(seat, words)] - the paid seats lead_queue itself calls IDLE right now, with its own words.
    from_idle() is lead_queue's rule (live presence + holds no open row), and parked_seats() keeps a seat that takes no row
    out of it - so a parked or declared-paused seat can never be routed to from here."""
    try:
        import lead_queue as LQ
    except Exception:                                     # noqa: BLE001 - no rule, no routing: said, never guessed
        raise RuntimeError('lead_queue is not importable, so who is idle cannot be known')
    parked = LQ.parked_seats(snap or {})
    out = []
    for kind, name, words, _ask in LQ.from_idle(agents, tasks, now or time.time(), parked):
        if kind == 'IDLE' and str(name) in paid:
            out.append((str(name), str(words)))
    return out


def roster_rows(snap=None):
    """agent_ctl's list rows, wherever its file puts them: [{'name','harness','running',...}].

    MEASURED on the live file: agent_ctl_list.json is {'doc': {'agents': [...]}} - the rows are one level down, and a reader that
    only looks for a top-level 'agents' finds no seats at all (the live --dry printed 'idle seats 0' for exactly that reason). The
    three shapes accepted here are the ones this repo really writes: {'agents': [...]}, {'doc': {'agents': [...]}}, or a bare list."""
    snap = snapshot() if snap is None else snap
    if isinstance(snap, list):
        return [r for r in snap if isinstance(r, dict)]
    if not isinstance(snap, dict):
        return []
    for d in (snap, snap.get('doc')):
        if isinstance(d, dict) and isinstance(d.get('agents'), list):
            return [r for r in d['agents'] if isinstance(r, dict)]
    return []


def harness_by_seat(snap=None):
    """{seat: harness} from agent_ctl's own list (the roster). The harness decides what a seat can take, so it is READ, never
    guessed from the seat's name; a snapshot that cannot be read answers {} and the caller treats an unknown harness as 'takes
    nothing that needs a class'."""
    out = {}
    for r in roster_rows(snap):
        if r.get('name'):
            out[str(r['name'])] = str(r.get('harness') or '')
    return out


def running_by_seat(snap=None):
    """{seat: running} from the same roster: False means the seat is not awake, which no routing may assume away"""
    out = {}
    for r in roster_rows(snap):
        if r.get('name') and 'running' in r:
            out[str(r['name'])] = bool(r.get('running'))
    return out


def holds_seat(t):
    """does this row keep its seat busy? An open row does - except a BLOCKED one and a DELIVERED one (its newest hand-written
    word is READY / SITE-READY / APP-READY / LANDED with no FIX after it: agent_table.delivered, the router's own rule).

    FREE-AFTER-READY (engine 12-10, row t_261210014157ab1f38): the rules say a seat takes its next row AT ONCE after its READY
    (B4L_RULES 5.4) and takes next work after one line on a blocked row (2.2), but this pass counted both as held. Measured
    01:52Z: polaris, capella and antares each held only READY branches waiting on site_land or rows BLOCKED on KIT-FREEZE, so
    every pass read 'idle seats 0' with 224 rows routable - three paid seats awake for hours with nothing to do. A row the lander
    sends back carries a FIX after its READY, so it holds its seat again the same pass."""
    st = str((t or {}).get('status') or '')
    if st not in OPEN_STATUSES or st == 'blocked':
        return False
    try:
        import agent_table as _AT                         # here, not at the top: agent_table imports this module
        if _AT.delivered(t)[0]:
            return False
    except Exception:                                     # noqa: BLE001 - an unreadable row keeps its seat, as before
        pass
    return True


def all_idle_seats(tasks, agents, snap=None, now=None, exclude=LEADS):
    """[(seat, words, harness)]: every AWAKE seat that holds no open row - paid AND free.

    WHY NOT from_idle's IDLE VERDICT (the first version of this function used it, and the live --dry proved it wrong): at 19:27Z
    the pass handed out ONE row while the five seats the brief names sat awake with nothing, because from_idle calls a seat IDLE only
    under its own stricter conditions and answers THIN or PARKED otherwise - which is exactly the disagreement the brief names between
    it and fleet_waste. The acceptance is "every awake seat that holds nothing gets a row", so the predicate is that sentence and
    nothing more: the roster says the seat is running, the board says it holds no open row, and a lead, a phone or a parked seat is
    not a candidate. fleet_waste can read THIS function for its idle/capacity half and keep its own 2 h window as the waste measure."""
    import lead_queue as LQ
    parked = LQ.parked_seats(snap or {})
    harness = harness_by_seat(snap)
    running = running_by_seat(snap)
    held = set()                                          # the seats the board says hold an open row right now
    for t in tasks or []:
        if holds_seat(t):
            for w in ({t.get('assignee'), (t.get('claim') or {}).get('by')} - {None, ''}):
                held.add(str(w))
    out = []
    for seat in harness:
        if seat in exclude or seat in parked or seat in held:
            continue
        if harness.get(seat) in PHONE_HARNESS:
            continue
        if running.get(seat) is not True:
            # IDLE-ROUTE-ALL-2 (CODEX-VERIFY :305): FAIL CLOSED. A roster row with no `running` field is not evidence that the seat is
            # awake, and a row handed to a seat that may be gone is spent on nobody. Only an explicit True counts.
            continue
        out.append((seat, 'awake, holds no open row', harness.get(seat, '')))
    return out


def row_class(title):
    """'phone-card' | 'free-fix' | 'code-answer' | 'problem' | 'plain' - what it takes to do this row"""
    t = str(title or '')
    if RSI_CARD_RX.search(t):
        return 'phone-card'
    if FREE_FIX_RX.search(t):
        return 'free-fix'
    if CODE_ANSWER_RX.search(t):
        return 'code-answer'
    if PROBLEM_RX.match(t):
        return 'problem'
    return 'plain'


def seat_takes(cls, seat, harness, paid=PAID_SEATS, focus=None, title=''):
    """can this seat take a row of that class? - the one matching rule, so a hand-off cannot be wrong in kind

    RL-FOCUS threads through here rather than into the two matching passes, so _greedy and _repair can never disagree
    about a paid seat: while a focus is active a paid seat takes only a row of the release's tag (focus_allows)."""
    if cls == 'phone-card':
        return False                                  # the phones' card: no seat takes it
    if not focus_allows(seat, title, focus, paid):
        return False                                  # RL-FOCUS: a paid seat's row is the release's own
    if cls == 'free-fix':
        return str(seat) not in paid                   # a free seat's card; a paid seat spends money on it (the KEEP)
    if cls == 'code-answer':
        return str(harness or '').lower() in CODE_HARNESS
    return True


def lane_of(t):
    """the lane a row belongs to: its `fleet` field, else the lane its TITLE names, else '' (no lane said).

    ROUTE-FLEET-2 (CODEX-VERIFY :357 on 4d9f599d): the fleet field alone was not enough - the row that started all this,
    "HEALTH H13:bot: vultr:b4l-sizing-table-watch.service", carries no fleet field and names its lane in the title. The pattern is
    anchored: the lane must be the TITLE's own prefix (optionally after a "HEALTH <id>:" head) and be followed by a colon, so a card
    that merely mentions the word 'bot' further along is not read as a bot row."""
    fl = str((t or {}).get('fleet') or '').strip()
    if fl:
        return fl.lower()
    m = LANE_IN_TITLE.match(str((t or {}).get('title') or ''))
    return str(m.group(1)).lower() if m else ''


LIVE_ROW_H = 12.0          # ROUTE-LIVE-ROWS: an owner's row written to within this many hours is live work, whatever its lease says


def _row_fresh(t, now=None, hours=LIVE_ROW_H):
    """ROUTE-LIVE-ROWS (engine 12-10, row t_2612101522473112ca): True when the row has an OWNER (assignee or claim.by) and its last write
    (updated_at: a note, a READY, a FIX) is under `hours` old. 12-10 the pass offered rigel STUDY-QUALITY, engine's row mid-land, because its
    lease had lapsed while the land queue held it; a lapsed lease is not an abandoned row. No stamp reads as not fresh."""
    owner = str((t or {}).get('assignee') or '').strip() or str(((t or {}).get('claim') or {}).get('by') or '').strip()
    if not owner:
        return False
    at = _ts((t or {}).get('updated_at'))
    return at is not None and ((now if now is not None else time.time()) - at) < hours * 3600


def _row_silent(t, now=None, hours=LIVE_ROW_H):
    """True when the row carries an updated_at stamp and nothing was written to it for `hours` or more"""
    at = _ts((t or {}).get('updated_at'))
    return at is not None and ((now if now is not None else time.time()) - at) >= hours * 3600


def routable_rows(tasks, paused=None, held=(), events_fn=None, fleet=FLEET, live_states=None):
    """[(score, row_id, title, cls)] - every unheld open row this tool may hand out, hardest first.

    PROBLEM rows keep today's two rules (a declared pause that still explains the cluster hides the row, and a route-hold holds
    it); the phone card is never a candidate. Everything else open, unheld and not paused is, because an awake seat with nothing to
    do is the waste this row exists to stop.

    ROUTE-FLEET (forge 11-29, measured on this tool's own hand-off): a row whose LANE is another lane's is not ours to hand out. The
    pass routed me "HEALTH H13:bot: vultr:b4l-sizing-table-watch.service" - a scheduled service on the BOT's box - because it
    classified by title and never read the row's lane, and the rules say a row in another lane goes to its owner. The lane is the
    fleet field when the row has one and the title's own prefix when it does not (ROUTE-FLEET-2); a row that says no lane at all stays
    a candidate, since the board's older rows carry none."""
    paused = declared_pauses() if paused is None else paused
    states = live_vitals_states() if live_states is None else live_states
    held = set(held or ())
    out = []
    for t in tasks or []:
        title = str(t.get('title') or '')
        cls = row_class(title)
        if cls == 'phone-card':
            continue
        lane = lane_of(t)
        if fleet and lane and lane != str(fleet).strip().lower():
            continue                                     # another lane's row: its own owner's to take
        if str(t.get('status') or '') not in OPEN_STATUSES:
            continue
        # ROUTE-NOT-DELIVERED (engine 12-10, row t_26121002512655202d): a READY row waits on the lander, never on a seat. 02:19Z the
        # pass offered nous1's READY db773a90 (12-07) and forge's READY 2827ba47 (12-08) to other seats because their claims were
        # dead (k-TP); the spawn door refused both, and the pass still counted them as hand-offs.
        try:
            import agent_table as _AT                     # here, not at the top: agent_table imports this module
            if _AT.delivered(t)[0]:
                continue
        except Exception:                                 # noqa: BLE001 - an unreadable delivery test keeps the row a candidate
            pass
        claim = (t.get('claim') or {}) or {}
        claim_by = str(claim.get('by') or '')
        claim_live = _claim_live(claim)
        claim_dead = _claim_dead(claim)
        assignee = str(t.get('assignee') or '').strip()
        # a live claim holds the row; an assignee holds it unless the only claim on it is that same seat's dead claim
        # ROUTE-LIVE-ROWS: an owner's row written to in the last 12 h is live work whatever its lease says; an assignee silent 12 h+ on it
        # (with a stamp to prove it) no longer holds it
        if claim_live or _row_fresh(t) or (bool(assignee) and not (claim_dead and claim_by == assignee) and not _row_silent(t)):
            continue   # a live hold stays with its seat; an explicitly dead claim by the holder releases it (k-TP)
        rid = str(t.get('id') or '')
        if not rid or rid in held:
            continue
        if meter_waits(title, states):                     # METER-NOT-RED: nothing to do until the meter reads RED
            continue
        if cls == 'problem':
            m = PROBLEM_RX.match(title)
            key = str(m.group(1)).replace('\\', '/') if m else rid
            # IDLE-ROUTE-ALL-2 (CODEX-VERIFY :357): a ROUTE-HOLD is keyed by the PROBLEM CLUSTER ('tools/b.py'), not by the row id, so
            # `rid in held` above never held it and a PROBLEM row routed a minute ago could be routed again. Both keys are checked.
            if key in held:
                continue
            if pause_still_hides(key, paused, events_fn):      # DECLARED PAUSE, and it still explains the whole cluster
                continue
            if live_green_hides(key, states, events_fn):       # LIVE-GREEN: recovered vitals meter reporting GREEN
                continue
        out.append((score_of(title), rid, title, cls))
    return sorted(out, key=lambda x: (-x[0], x[1]))


def choose_matched(seats, rows, paid=PAID_SEATS, ban=frozenset(), focus=None):
    """[(seat, row_id, title, cls)] - ONE row per seat, and only a row that seat's class can take (seat_takes).

    `seats` is all_idle_seats()' answer (seat, words, harness) and `rows` routable_rows()' (score, id, title, cls).

    IDLE-ROUTE-ALL-3 (CODEX-VERIFY :386): the two-pass fix was still greedy WITHIN a pass, so a row order could strand a seat that a
    feasible assignment would have used - a code-answer row first took the only seat eligible for BOTH it and a following free-fix row,
    leaving the seat that could do only the code-answer row with nothing. Rows are now chosen by SCARCITY: at each step the row with the
    FEWEST free seats that can take it goes first (ties by score, then id), and its own first eligible free seat takes it. A row only one
    seat can do is therefore never blocked by a row that several seats could have done.

    IDLE-ROUTE-CONSTRAINED (CODEX-VERIFY :412): scarcity fixed the ORDER, but the SEAT was still the first eligible one and nothing
    repaired it, so a feasible assignment could still be left unused - this tool's own hand-off left a code-answer row unassigned while a
    free seat that could not code the row sat idle, though moving the free-fix row onto that seat covered all three rows. The answer is
    now a MAXIMUM matching: _repair walks an augmenting path for every leftover row, so the answer is only as small as the board makes it
    (property: for every small board, the size equals the brute-force maximum; tools/test_idle_route_matching.py).

    IDLE-ROUTE-ORDER (CODEX-VERIFY :525): _repair sorted its answer by SEAT index, so the scarcity order - the preference this function
    promises and the only part of it a reader can see - came back shuffled whenever the seat list was not listed in pick order: on seats
    [free-nocode, free-opencode, paid-nocode] with rows [code-answer, code-answer, free-fix] the free-fix row came FIRST although the
    code-answer row had one eligible seat and the free-fix row had another. The answer is now _greedy's pick order first, then the rows
    _repair fitted, in the order it fitted them.

    The three passes are the three that were measured, in this order: _greedy (scarcity), _repair (maximum), and the answer's ORDER
    (pick order, then fitted order)."""
    picked, remaining = _greedy(seats, rows, paid, ban, focus)
    return _repair(seats, picked, remaining, paid, ban, focus)


def _greedy(seats, rows, paid, ban=frozenset(), focus=None):
    """the scarcity pass: [(seat, row_id, title, cls)] in the order it commits them, plus the rows it could not place.

    At each step the row with the FEWEST free seats that can take it goes first (ties by score, then id) and takes its own first
    eligible free seat - so a row only one seat can do is never blocked by a row that several seats could have done."""
    picked, used = [], set()
    free = list(seats)

    def eligible(r):
        return [(i, s, h) for i, (s, _w, h) in enumerate(free) if seat_takes(r[3], s, h, paid, focus, r[2]) and (r[1], s) not in ban]

    remaining = [r for r in rows]
    while free and remaining:
        best, best_elig = None, None
        for r in remaining:
            el = eligible(r)
            if not el:
                continue
            key = (len(el), -r[0], r[1])
            if best is None or key < (len(best_elig), -best[0], best[1]):
                best, best_elig = r, el
        if best is None:
            break                                        # no remaining row fits any free seat
        i, seat, _h = best_elig[0]
        used.add(best[1])
        picked.append((seat, best[1], best[2], best[3]))
        free.pop(i)
        remaining = [r for r in remaining if r is not best]
    return picked, remaining


def _repair(seats, picked, remaining, paid, ban=frozenset(), focus=None):
    """the same pairs, with every unassigned row that a feasible reassignment could fit now fitted (IDLE-ROUTE-CONSTRAINED).

    The pass in _greedy fixes the ORDER of the rows but not the SEAT - each row still takes the first eligible free
    seat - so a feasible assignment could be left unused. The finding's case: seats A (free, opencode), B (free, harness not
    in CODE_HARNESS), C (paid, opencode); one higher-scored free-fix row and two code-answer rows. Scarcity ties (free-fix:
    A, B; code-answer: A, C), so the score decides, free-fix takes A, code-answer 1 takes C, and code-answer 2 is unassigned
    while B sits idle - though free-fix to B covers all three. Measured: 8 of the small boards the property test enumerates
    were below their maximum, this one 2 of 3.

    The fix is an augmenting path per leftover row (Kuhn): a row takes a free seat, or takes a seat whose row can move to
    another seat, and so on. A matching with no such path is a MAXIMUM matching, which is exactly the property - no feasible
    assignment is left unused. It cannot widen what a seat accepts (it walks the same seat_takes rule), it cannot hand a row
    or a seat out twice, it keeps the greedy answer whenever that answer was already full, and it is deterministic: leftover
    rows go by score then id, seats by their order in `seats`.

    The answer's ORDER is the pick order (IDLE-ROUTE-ORDER), then the fitted rows in fitting order: a matching is keyed by seat,
    but the order a reader sees must stay the preference, not the seat list."""
    pairs = [(seat, rid, title, cls) for seat, rid, title, cls in picked]
    if not remaining or not pairs or len(pairs) >= len(seats):
        return pairs
    seat_pos = {s: i for i, (s, _w, _h) in enumerate(seats)}
    harness = {i: h for i, (_s, _w, h) in enumerate(seats)}
    holder = {}                                          # seat position -> (row_id, title, cls)
    for seat, rid, title, cls in pairs:
        holder[seat_pos[seat]] = (rid, title, cls)

    def seats_for(cls, rid=None, title=''):
        return [i for i in range(len(seats)) if seat_takes(cls, seats[i][0], harness[i], paid, focus, title) and (rid, seats[i][0]) not in ban]

    def augment(row, seen):
        rid, title, cls = row
        for i in seats_for(cls, rid, title):
            if i in seen:
                continue
            seen.add(i)
            sitting = holder.get(i)
            if sitting is None or augment(sitting, seen):
                holder[i] = (rid, title, cls)
                return True
        return False

    fitted = []
    for row in sorted(remaining, key=lambda r: (-r[0], r[1])):
        if augment((row[1], row[2], row[3]), set()):
            fitted.append(row[1])
    by_rid = {rid: (seats[i][0], title, cls) for i, (rid, title, cls) in holder.items()}
    order = [rid for _seat, rid, _t, _c in pairs] + [rid for rid in fitted if rid not in {r for _s, r, _t, _c in pairs}]
    return [(by_rid[rid][0], rid, by_rid[rid][1], by_rid[rid][2]) for rid in order if rid in by_rid]


def _row_difficulty(row, title=''):
    """a row's difficulty 1-10: its field, else the title's [Dn] head; None when the row is not scored"""
    d = (row or {}).get('difficulty')
    if isinstance(d, (int, float)) and d > 0:
        return int(d)
    m = re.match(r'\s*(?:\[[^\]]*\]\s*)*\[D(\d+)\]', str(title or (row or {}).get('title') or ''))
    return int(m.group(1)) if m else None


def _rating_ban(tasks, idle, rows, rating_fn, paid=PAID_SEATS):
    """{(row id, seat)} IDLE-ROUTE-FREE (engine 12-10, row t_2612101434451b7712): a FREE seat is offered only rows at or under its hub
    rating, the rule list_tasks fits=<seat> applies when a seat pulls. A paid seat, an unscored row and a rating that cannot be read
    stay open (fail open: no reading, no ban). rating_fn(seat) -> int | None."""
    by_id = {str(t.get('id') or ''): t for t in tasks or []}
    ban = set()
    for seat in [s[0] for s in idle if s[0] not in paid]:
        try:
            rating = rating_fn(seat)
        except Exception:                                # noqa: BLE001 - a failed read bans nothing
            continue
        if not isinstance(rating, (int, float)):
            continue
        for r in rows:
            d = _row_difficulty(by_id.get(str(r[1])), r[2])
            if d is not None and d > rating:
                ban.add((r[1], seat))
    return ban


def _hub_rating(hub):
    """rating_fn over the hub's rating read, one call per seat per pass"""
    cache = {}

    def f(seat):
        if seat not in cache:
            cache[seat] = ((hub.call('/api/v2/agents/%s/rating' % seat, tries=1, timeout=20) or {}).get('rating'))
        return cache[seat]
    return f


def _area_spill(idle, rows, area_ban, other_ban=frozenset()):
    """(ban, spilled) AREA-SPILL (engine 12-10, row t_261210144943867a8d): measured 14:35Z, polaris sat idle with 0 of 116 rows because
    every one was banned by area, while engine-area rows waited. A seat for which EVERY routable row is banned (by area or by the other
    ban, the rating) has its AREA pairs lifted, so the matcher may hand it one row of another area; a seat that has any row of its
    own is never touched, so its own area still goes first. -> (ban without the lifted pairs, the lifted (row id, seat) pairs)"""
    area_ban, other_ban = set(area_ban), set(other_ban)
    lifted = set()
    for seat in [s[0] for s in idle]:
        if rows and all(((r[1], seat) in area_ban or (r[1], seat) in other_ban) for r in rows):
            lifted |= {p for p in area_ban if p[1] == seat and p not in other_ban}
    return (area_ban - lifted) | other_ban, lifted


def _area_ban(tasks, idle, rows):
    """{(row id, seat)} the area map refuses (areas.refused): fails open to an empty set"""
    try:
        import areas as _A
        by_id = {str(t.get('id') or ''): t for t in tasks}
        names = [s[0] for s in idle]
        ban = set()
        for r in rows:
            row = by_id.get(str(r[1]))
            if row:
                ban.update((r[1], n) for n, _why in _A.refused(row, names))
        return ban
    except Exception:                                    # fail open: no map, no ban
        return set()


# -- the live pass ---------------------------------------------------------------------------------------------------
def rel_first(rows, tag):
    """the release's own rows first, lowest R number first (RELEASE-1209's critical path runs R-02, R-03, R-12, R-26).

    PAUSE-ROW's neighbour, row t_261209012438c180af: the focus decides WHICH rows a paid seat may take; this decides the
    ORDER it is offered them, so the walk that unblocks the others is not behind a later one. Every other row keeps its
    own order, untouched, and a row whose title carries no R number sorts after the numbered ones (its title still decides
    the rest of its place)."""
    tag = str(tag or '')

    def _num(r):
        m = re.match(r'\[REL\s+(?:R-)?(\d+)', str(r[2] if len(r) > 2 else '').strip())
        return int(m.group(1)) if m else 10 ** 6
    rel = [r for r in rows if str(r[2] if len(r) > 2 else '').startswith(tag)]
    if not rel:
        return rows
    rest = [r for r in rows if not str(r[2] if len(r) > 2 else '').startswith(tag)]
    return sorted(rel, key=_num) + rest


PAUSE_NOTE = 'PAUSED (engine'          # the hold engine writes when it pauses a row BY HAND (RELEASE-1209, 12-08)


def last_note(task):
    """the NEWEST note of a task detail (empty when it carries none): the detail carries notes[].note and, since
    GATES-V2, the same words as events[].data.note - both shapes are read here, as route_row.brief reads them."""
    def _newer(cand, best):
        if best is None:
            return True
        if not cand[0] or not best[0]:
            return True                                  # no stamps to compare: the list is chronological, later wins
        return cand[0] >= best[0]
    best = None
    for n in (task or {}).get('notes') or []:
        if isinstance(n, dict) and n.get('note') is not None:
            cand = (str(n.get('at') or n.get('created_at') or ''), str(n.get('note')))
            if _newer(cand, best):
                best = cand
    for e in (task or {}).get('events') or []:
        if isinstance(e, dict) and isinstance(e.get('data'), dict) and e['data'].get('note') is not None:
            cand = (str(e.get('at') or e.get('ts') or ''), str(e['data']['note']))
            if _newer(cand, best):
                best = cand
    return best[1] if best else ''


def last_note_paused(task, mark=PAUSE_NOTE):
    """True when the row's NEWEST note is the hold mark: the admin's or the lead's pause, not work (pure).

    PAUSE-ROW (row t_261209012438c180af, RELEASE-1209): engine paused 24 side rows on the paid seats BY HAND while the
    release ran, and a pass that handed one of them out undid the pause within minutes. A row is held while its newest
    note starts with the mark; the next note from anyone releases it, exactly as the pause note itself says."""
    return last_note(task).lstrip().startswith(str(mark))


def board_tasks(hub, limit=400):
    """the board's open rows: the PROBLEM rows this tool hands out live in the OPEN statuses, and reading only those keeps
    the read small and stable while the board churns (the same lesson the fail_signal dedupe cost: a flat newest-N window
    scrolls a row out from under you in minutes)."""
    rows, seen = [], set()
    for st in OPEN_STATUSES:
        d = hub.call('/api/v2/tasks?limit=%d&status=%s' % (limit, st)) or {}
        for r in d.get('tasks') or []:
            i = str(r.get('id') or '')
            if i and i not in seen:
                seen.add(i)
                rows.append(r)
    return rows


def snapshot():
    """agent_ctl's own process read, the second instrument lead_queue uses; absent is {} (parks nobody), never an error"""
    try:
        with open(os.path.join(CC_DIR, 'agent_ctl_list.json'), encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def run(hub, dry=False, paid=PAID_SEATS, route_fn=None, log=print, now=None, state_path=None, seats=None, snap=None):
    """the pass: every idle seat gets ONE unheld open row it can do, through route_row. -> [(seat, row, note_ok)]
    ROUTE-HOLD: the rows this tool routed in the last ROUTE_HOLD_S are held (not offered again), and the seats they went
    to are busy (not IDLE), so a second pass cannot re-note a row, re-DM a seat or hand one row to two seats. The memory
    is STATE_FILE, pruned at 24 h.
    IDLE-ROUTE-ALL: the seat set is every awake seat that holds nothing (leads and phones excluded), and the row set is every
    unheld open row, matched by class through seat_takes - not the four paid seats and the PROBLEM titles only.
    `seats` restricts the pass to a named set (None = every seat). The selftest uses it, and a job may need it when one seat is
    known to be unhealthy; it is NOT a paid/free filter - `paid` only decides which cards a seat may take.
    `snap` is the roster snapshot all_idle_seats reads (None = the live agent_ctl list). SEAT-HELD made the live list decide
    who is parked, so the selftest passes its fixture here: a live polaris out of quota must never turn the plant red."""
    now = now if now is not None else time.time()
    focus = release_focus(now=now)
    tasks = board_tasks(hub)
    agents = (hub.call('/api/agents', tries=1, timeout=20) or {})
    agents = agents.get('agents', agents) if isinstance(agents, dict) else agents
    state = {str(k): v for k, v in load_state(state_path).items()
             if isinstance(v, dict) and isinstance(v.get('at'), (int, float)) and now - v['at'] < 86400}
    busy = busy_seats(state, now)
    try:
        idle = [s for s in all_idle_seats(tasks, agents, snap if snap is not None else snapshot(), now=now) if s[0] not in busy]
    except RuntimeError as e:                             # no rule, no routing: said, never guessed
        log('idle_route: %s' % e)
        return []
    if seats is not None:
        idle = [s for s in idle if s[0] in set(seats)]
    rows = routable_rows(tasks, held=held_keys(state, now))
    focus = focus_open(focus, rows, log)                      # FOCUS-EMPTY: a drained focus binds no seat
    if focus and focus.get('tag'):
        rows = rel_first(rows, focus['tag'])                  # RELEASE-FOCUS: the walk that unblocks the rest comes first
    # AREA-ROUTE (engine 12-08): a seat of another lead's area never gets a row of this one (tools/areas.py; the map is
    # state/areas.json, absent or broken = everything allowed). The ban is (row id, seat) pairs the matching skips.
    ban, spilled = _area_spill(idle, rows, _area_ban(tasks, idle, rows), _rating_ban(tasks, idle, rows, _hub_rating(hub), paid=paid))   # IDLE-ROUTE-FREE + AREA-SPILL
    picked = choose_matched(idle, rows, paid=paid, ban=ban, focus=focus)
    # ROUTE-NOT-RELEASER (engine 12-02, measured on t_261202144654cbf53c: deneb released it at 17:14:13Z and this pass
    # routed it back 63 s later - ~3 h 46 min lost): a seat that released or blocked a row in the last 24 h is not offered
    # it again. The rule is route_row.released_by, so this door and route()'s refusal can never disagree; the row is
    # dropped from THIS pass and the seat gets its next row instead of a refused call.
    import route_row as RR
    _task_of = {}

    def _released_for(rid, seat):
        if rid not in _task_of:
            _task_of[rid] = ((hub.call('/api/v2/tasks/' + rid, tries=1, timeout=20) or {}).get('task') or {})
        return bool(RR.released_by(_task_of[rid], seat, now=now))

    for _ in range(3):
        clash = {rid for seat, rid, _t, _c in picked if _released_for(rid, seat)}
        if not clash:
            break
        rows = [r for r in rows if r[1] not in clash]
        picked = choose_matched(idle, rows, paid=paid, ban=ban, focus=focus)
    # PAUSE-ROW (row t_261209012438c180af, RELEASE-1209): a row whose NEWEST note is the hold mark is not offered to any seat.
    # The detail read is one _released_for already pays for (same cache), so a pass adds no call for a row it looked at.
    def _detail(rid):
        if rid not in _task_of:
            _task_of[rid] = ((hub.call('/api/v2/tasks/' + rid, tries=1, timeout=20) or {}).get('task') or {})
        return _task_of[rid]

    for _ in range(3):
        paused = {rid for _s, rid, _t, _c in picked if last_note_paused(_detail(rid))}
        if not paused:
            break
        rows = [r for r in rows if r[1] not in paused]
        picked = choose_matched(idle, rows, paid=paid, ban=ban, focus=focus)
    # ROUTE-REFUTED-LOOKUP (engine 12-03, row t_261203065905f4f588): this door sent DENSE-RECALL to polaris 17 min after it was filed, and
    # l_26120223071446dbec had refuted the same idea the night before. A picked row that repeats a refuted ledger row is held (ONE
    # note, no hand-off; a lead's note releases it) and drops out of THIS pass, so the seat gets the next row it can do. The ledger is
    # read once, and only when a row is about to be sent; the match is local (agent_table.refuted_pass).
    if picked:
        import agent_table as AT
        _led = AT.ledger_rows(hub)
        _by_id = {str(t.get('id') or ''): t for t in tasks}
        _hold = (os.devnull if state_path == os.devnull else str(state_path) + '.refuted') if state_path else None
        for _ in range(3):
            refuted = AT.refuted_pass([_by_id[rid] for _s, rid, _t, _c in picked if rid in _by_id], _led, hub, dry=dry,
                                      state_path=_hold, now=now)
            if not refuted:
                break
            rows = [r for r in rows if r[1] not in refuted]
            picked = choose_matched(idle, rows, paid=paid, ban=ban, focus=focus)
    if route_fn is None:
        import route_row as RR
        route_fn = lambda rid, seat, why: RR.route(rid, seat, why, hub, dry=dry, log=log, spill=(rid, seat) in spilled)   # noqa: E731
    out = []
    for seat, rid, title, cls in picked:
        if (rid, seat) in spilled:
            log('AREA-SPILL: %s has no row in its own area; %s is another area\'s' % (seat, rid))
        why = ('IDLE-ROUTE%s: you are IDLE and this is the hardest unheld %s row (%s); the row carries the brief and '
               'the events' % (' AREA-SPILL' if (rid, seat) in spilled else '', cls, str(title)[:70]))
        if dry:
            log('would route %s -> %s (%s)' % (rid, seat, str(title)[:70]))
            out.append((seat, rid, 'dry'))
            continue
        try:
            note, dm = route_fn(rid, seat, why)
        except Exception as e:                            # noqa: BLE001 - ROUTE-REFUSAL: one seat's refusal skips that hand-off only
            log('idle_route: %s refused %s (%s: %s) - the pass goes on' % (seat, rid, type(e).__name__, str(e)[:120]))
            continue                                      # no ROUTE-HOLD: the row stays free for the next pass
        if not note and not dm:                           # ROUTE-NOT-DELIVERED: route_row wrote nothing (its spawn door refused)
            log('idle_route: %s was not handed %s (route_row wrote no note and sent no DM) - not counted, no hold' % (seat, rid))
            continue
        log('routed %s -> %s (note %s, DM %s)' % (rid, seat, bool(note), bool(dm)))
        out.append((seat, rid, bool(note)))
        m = PROBLEM_RX.match(str(title))
        state[str(m.group(1)).replace('\\', '/') if m else rid] = {'at': now, 'seat': seat, 'row': rid}   # ROUTE-HOLD: held from now on
    if picked and not dry:
        save_state(state, state_path)
    if not picked:
        log('idle_route: nothing to hand out (idle seats %d, routable rows %d)' % (len(idle), len(rows)))
    return out


def selftest():
    ok = 0
    # RL-FOCUS: the LIVE release calendar never decides a plant - the focus plants below point the file at their own tmp path
    _focus_env = os.environ.get('B4L_RELEASE_FOCUS')
    os.environ['B4L_RELEASE_FOCUS'] = os.devnull

    def check(what, cond, detail=''):
        nonlocal ok
        if not cond:
            raise AssertionError('FAILED %s -> %s' % (what, detail))
        ok += 1

    def row(i, title, assignee='', claim=None, status='todo'):
        d = {'id': i, 'title': title, 'status': status}
        if assignee:
            d['assignee'] = assignee
        if claim:
            d['claim'] = {'by': claim}
        return d

    # 1. the brief's own plant: ONE idle seat and TWO rows routes exactly one, and it is the harder one
    rows = unheld_problem_rows([row('t_a', 'PROBLEM tools/x.py: 3 failure(s) in 7 d, score 3000'),
                                row('t_b', 'PROBLEM tools/y.py: 9 failure(s) in 7 d, score 9000')])
    picked = choose(['polaris'], rows)
    check('PLANT (the row own words): 1 idle seat and 2 unheld PROBLEM rows routes exactly 1, the higher score',
          len(picked) == 1 and picked[0][1] == 't_b' and picked[0][0] == 'polaris', picked)
    # 2. two seats get two rows, one each; one row for two seats is handed to one seat only
    two = choose(['polaris', 'gemini_paid'], rows)
    check('one row per seat: two idle seats take the two rows, hardest first, and never the same row twice',
          [p[1] for p in two] == ['t_b', 't_a'] and len({p[1] for p in two}) == 2, two)
    lone = choose(['polaris', 'gemini_paid'], rows[:1])
    check('a single unheld row goes to ONE idle seat, not both', len(lone) == 1 and lone[0][0] == 'polaris', lone)
    # 2b. DECLARED PAUSE (engine's FIX 01:28Z, measured on the first live hand-off): a row whose key is on a standing
    #     pause is never a candidate, however high its score. gpu_duty was handed to gemini_paid at 01:27:57Z and claimed,
    #     on a fault nobody has (the admin's strategy freeze; zero reds since it began).
    pause_fix = [row('t_p1', 'PROBLEM gpu_duty: 16 failure(s) in 7 d, score 20054'),
                 row('t_p2', 'PROBLEM tools/real.py: 4 failure(s) in 7 d, score 9000')]
    with_pause = unheld_problem_rows(pause_fix, paused={'gpu_duty': 'the admin strategy freeze'}, live_states={})
    without = unheld_problem_rows(pause_fix, paused={}, live_states={})      # AUDIT-FIX: hermetic - the live reading names gpu_duty GREEN
    check('DECLARED PAUSE: a paused key is skipped even when it scores highest, and the real row is still taken - while '
          'with no pause declared the same fixture DOES offer it (which is the red half)',
          [r[1] for r in with_pause] == ['t_p2'] and [r[1] for r in without] == ['t_p1', 't_p2'],
          (with_pause, without))
    # 2c. LIVE-GREEN (gemini_paid FIX, row t_261130005753cbe5ff): a vitals meter reporting GREEN in the newest reading
    #     is not real work, even if historical 7-day vitals events gave it a high score.
    green_fix = [row('t_g1', 'PROBLEM live_stale: 16 failure(s) in 7 d, score 75888'),
                 row('t_g2', 'PROBLEM tools/real.py: 4 failure(s) in 7 d, score 9000')]
    with_green = unheld_problem_rows(green_fix, live_states={'live_stale': 'GREEN'},
                                     events_fn=lambda k: [{'source': 'vitals', 'key': k}] if k == 'live_stale' else [])
    check('LIVE-GREEN: a green vitals meter is skipped and the real problem row is taken',
          [r[1] for r in with_green] == ['t_g2'], with_green)
    # 3. a claimed row, a held row, a FREE-FIX card and a closed row are never candidates
    held = unheld_problem_rows([row('t_c', 'PROBLEM tools/z.py: 1 failure(s), score 9000', claim='lyra'),
                                row('t_d', 'PROBLEM tools/w.py: 1 failure(s), score 8000', assignee='engine'),
                                row('t_e', 'FREE-FIX tools/v.py: seat A of 2 for PROBLEM tools/v.py (t_x)'),
                                row('t_f', 'PROBLEM tools/u.py: 1 failure(s), score 7000', status='done')])
    check('KEEP: a claimed row, an assigned row, a FREE-FIX card and a closed row are all skipped',
          held == [], held)
    # 4. a PARKED seat is never idle, by lead_queue's own rule - so it can never be a target
    now = time.time()
    agents = [{'name': 'capella', 'last_seen': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)), 'status': 'active'},
              {'name': 'polaris', 'last_seen': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)), 'status': 'active'}]
    snap = {'doc': {'agents': [{'name': 'capella', 'running': True, 'waiter': False, 'log_age_s': 4 * 86400,
                                'log_age_h': 96.0},
                               # SEAT-HELD: run() plants pass this fixture as snap= - a LIVE polaris that is out of quota
                               # (health limited, parked by the rule) must not turn the plant red on the laptop that runs it.
                               {'name': 'polaris', 'running': True, 'waiter': True, 'log_age_s': 30, 'health': 'awake'}]}}
    tasks = [{'id': 't_p', 'title': 'PROBLEM tools/p.py: 1 failure(s), score 5000', 'status': 'todo'}]
    idle = idle_paid_seats(tasks, agents, snap, now=now)
    check('KEEP: a parked paid seat is not IDLE (lead_queue parked_seats decides), so only the live one is offered work',
          [s for s, _w in idle] == ['polaris'], idle)
    # 5. the whole pass wires them together, with route_row swapped for a recorder: the DM-shaped hand-off is called once
    calls = []

    class FakeHub:
        def call(self, path, payload=None, **kw):
            if 'status=todo' in path:
                return {'tasks': [row('t_1', 'PROBLEM tools/a.py: 2 failure(s), score 4000'),
                                  row('t_2', 'PROBLEM tools/b.py: 2 failure(s), score 8000')]}
            if path.startswith('/api/agents'):
                return {'agents': agents}
            return {'tasks': []}

    import tempfile
    _td = tempfile.mkdtemp(prefix='idle-route-selftest-')
    _sp = os.path.join(_td, 'idle_route_state.json')          # ROUTE-HOLD lives in a file: the plant never writes the live one
    got = run(FakeHub(), dry=False, paid=('polaris',), seats=('polaris',), snap=snap,
              route_fn=lambda rid, seat, why: (calls.append((rid, seat, why)) or ('note', 'dm')),
              log=lambda *a: None, now=now, state_path=_sp)
    check('the pass hands the hardest unheld PROBLEM row to the idle paid seat through route_row, once',
          len(got) == 1 and got[0][1] == 't_2' and calls and calls[0][1] == 'polaris' and 'IDLE-ROUTE' in calls[0][2], (got, calls))
    # 6. a dry pass names it and calls nothing
    calls.clear()
    got2 = run(FakeHub(), dry=True, paid=('polaris',), seats=('polaris',), snap=snap,
               route_fn=lambda rid, seat, why: calls.append(rid), log=lambda *a: None,
               now=now, state_path=os.path.join(_td, 'dry_state.json'))
    check('a dry pass names the row and calls nothing', not calls and got2 and got2[0][2] == 'dry', (calls, got2))
    # 7. ROUTE-HOLD: the pass remembered the row it routed, so the very next pass (the seat has not claimed yet) routes none
    st = load_state(_sp)
    check('ROUTE-HOLD: a routed row is written to the state with its seat, so it is held, and its seat is busy',
          st.get('tools/b.py', {}).get('seat') == 'polaris' and held_keys(st, now) == {'tools/b.py'}
          and busy_seats(st, now) == {'polaris'}, st)
    calls.clear()
    got3 = run(FakeHub(), dry=False, paid=('polaris',), seats=('polaris',), snap=snap,
               route_fn=lambda rid, seat, why: (calls.append(rid) or ('note', 'dm')),
               log=lambda *a: None, now=now + 600, state_path=_sp)
    check('ROUTE-HOLD: the next pass (10 min later, nobody claimed) re-routes NOTHING - no second note, no second FIX DM',
          got3 == [] and calls == [], (got3, calls))
    # ROUTE-NOT-RELEASER (row t_261202203046578d79): the seat that released the row is not offered it again - it gets its
    # NEXT row, never the released one; another idle seat still gets it.
    class ReleasedHub(FakeHub):
        def call(self, path, payload=None, **kw):
            if path.startswith('/api/v2/tasks/t_2'):
                return {'task': dict(row('t_2', 'PROBLEM tools/b.py: 2 failure(s), score 8000'), notes=[
                    {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 60)), 'by': 'polaris',
                     'kind': 'status', 'note': 'RELEASE - handed back, nothing missing'}])}
            return FakeHub.call(self, path, payload, **kw)

    calls.clear()
    got_rel = run(ReleasedHub(), dry=False, paid=('polaris',), seats=('polaris',), snap=snap,
                  route_fn=lambda rid, seat, why: (calls.append(rid) or ('note', 'dm')),
                  log=lambda *a: None, now=now, state_path=os.path.join(_td, 'released_state.json'))
    check('ROUTE-NOT-RELEASER: the row the seat released 1 min ago is skipped FOR IT, and it gets its next row instead',
          calls == ['t_1'] and got_rel and got_rel[0][1] == 't_1', (calls, got_rel))
    # RL-FOCUS (row t_261209012438c180af, RELEASE-1209): while the release's file is active a PAID seat takes only the release's
    # rows, and the file is a tmp one here so the LIVE calendar can never decide this plant. Both directions are measured: the
    # active focus hands polaris the REL row and not the side row, and no focus file leaves the old answer exactly as it was.
    _fp = os.path.join(_td, 'release_focus.json')
    with open(_fp, 'w', encoding='utf-8') as _f:
        json.dump({'goal': 'g_release_1209', 'tag': '[REL ', 'until': '2099-01-01T00:00Z', 'floor': 0.6}, _f)

    class FocusHub(FakeHub):
        def call(self, path, payload=None, **kw):
            if 'status=todo' in path:
                return {'tasks': [row('t_side', '[D2] a side row'), row('t_rel', '[REL R-12] the first full walk')]}
            if 'status=t_side' in path or '/api/v2/tasks/t_' in path:
                return {'task': row('t_side', '[D2] a side row'), 'tasks': []}
            return FakeHub.call(self, path, payload, **kw)

    os.environ['B4L_RELEASE_FOCUS'] = _fp
    got_f = run(FocusHub(), dry=True, paid=('polaris',), seats=('polaris',), snap=snap, log=lambda *a: None,
                now=now, state_path=os.devnull)
    check('RL-FOCUS: an ACTIVE focus gives the paid seat the release row, never the side row beside it',
          [r for _s, r, _c in got_f] == ['t_rel'], got_f)
    os.environ['B4L_RELEASE_FOCUS'] = os.devnull
    got_nf = run(FocusHub(), dry=True, paid=('polaris',), seats=('polaris',), snap=snap, log=lambda *a: None,
                 now=now, state_path=os.devnull)
    check('RL-FOCUS: with no focus file (missing or expired) the same board still hands the paid seat a row - nothing changes',
          len(got_nf) == 1 and got_nf[0][1] in ('t_side', 't_rel'), got_nf)
    check('RL-FOCUS: a FREE seat is untouched by the focus and a paid seat refuses the side row',
          seat_takes('plain', 'orion', 'opencode', PAID_SEATS, {'tag': '[REL '}) is True
          and seat_takes('plain', 'polaris', 'claude', PAID_SEATS, {'tag': '[REL '}) is False
          and seat_takes('plain', 'polaris', 'claude', PAID_SEATS, {'tag': '[REL '}, '[REL R-12] x') is True)
    # PAUSE-ROW (row t_261209012438c180af, RELEASE-1209): a row whose newest note is the hold mark is never handed out, and
    # the next note from anyone releases it again - both directions, on the same board.
    _when = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 60))

    class PausedHub(FakeHub):
        def call(self, path, payload=None, **kw):
            if path.startswith('/api/v2/tasks/t_2'):
                return {'task': dict(row('t_2', 'PROBLEM tools/b.py: 2 failure(s), score 8000'),
                                     notes=[{'at': _when, 'by': 'engine',
                                             'note': PAUSE_NOTE + ' 12-08): held by hand for RELEASE-1209'}])}
            return FakeHub.call(self, path, payload, **kw)

    _ph = run(PausedHub(), dry=True, paid=('polaris',), seats=('polaris',), snap=snap, log=lambda *a: None,
              now=now, state_path=os.devnull)
    check('PAUSE-ROW: a row whose newest note is the hold mark is not handed out (the next row goes instead)',
          last_note_paused({'notes': [{'at': _when, 'note': PAUSE_NOTE + ' 12-08): held'}]}) is True
          and [r for _s, r, _c in _ph] == ['t_1'], _ph)

    class UnpausedHub(FakeHub):
        def call(self, path, payload=None, **kw):
            if path.startswith('/api/v2/tasks/t_2'):
                return {'task': dict(row('t_2', 'PROBLEM tools/b.py: 2 failure(s), score 8000'),
                                     notes=[{'at': _when, 'by': 'engine', 'note': PAUSE_NOTE + ' 12-08): held'},
                                            {'at': _when, 'by': 'engine',
                                             'note': 'NOTE: the hold is off, hunt it again'}])}
            return FakeHub.call(self, path, payload, **kw)

    check('PAUSE-ROW: one note after the hold releases the row - the newest note is what decides',
          last_note_paused({'notes': [{'at': _when, 'note': PAUSE_NOTE + ' x'},
                                      {'at': _when, 'note': 'NOTE: off'}]}) is False
          and [r for _s, r, _c in run(UnpausedHub(), dry=True, paid=('polaris',), seats=('polaris',), snap=snap,
                                      log=lambda *a: None, now=now, state_path=os.devnull)] == ['t_2'])
    if _focus_env is None:
        os.environ.pop('B4L_RELEASE_FOCUS', None)
    else:
        os.environ['B4L_RELEASE_FOCUS'] = _focus_env
    check('RELEASE-FOCUS: the release rows go first, lowest R number first, and the rest keep their own order',
          [r[1] for r in rel_first([('c', 't_c', '[D2] a side row', 'plain'),
                                    ('b', 't_b', '[REL R-26] the second walk', 'plain'),
                                    ('a', 't_a', '[REL R-12] the first full walk', 'plain'),
                                    ('d', 't_d', '[REL the untagged rest', 'plain')], '[REL ')]
          == ['t_a', 't_b', 't_d', 't_c'])
    check('RELEASE-FOCUS: with no release row the order is exactly what it was (the same list object)',
          (_rl := [('c', 't_c', '[D2] a side row', 'plain'), ('a', 't_a', '[D2] another', 'plain')])
          is rel_first(_rl, '[REL '))
    check('LEAD-HOLD: while the focus is active a lead is offered only the release rows, too',
          (focus_allows('site', '[D2] a page row', {'tag': '[REL '}) is False
                             and focus_allows('site', '[REL R-12] the walk', {'tag': '[REL '}) is True
                             and focus_allows('bot', '[D2] a bot row', {'tag': '[REL '}) is False
                             and focus_allows('orion', '[D2] a page row', {'tag': '[REL '}) is True))
    _lh_goal = {'power': {'accounts': {'list': [{'name': 'account A', 'seats': ['engine', 'bot'], 'used_pct': 45.0},
                                               {'name': 'account B', 'seats': ['site'], 'used_pct': 97.5}]}}}
    check('LEAD-HOLD: outside the focus a lane-site page row waits while site\'s own account reads over 95 %, and only then',
          (lead_holds('site', {'lane': 'site', 'title': '[D2] a SUITE page row'}, _lh_goal) is True
           and lead_holds('site', {'lane': 'site', 'title': '[D2] a SUITE page row'}, _lh_goal, pct=98.0) is False
           and lead_holds('bot', {'lane': 'bot', 'title': 'a bot row'}, _lh_goal) is False
           and lead_holds('site', {'lane': 'engine', 'title': 'an engine row'}, _lh_goal) is False
           and lead_holds('site', {'lane': 'site', 'title': 'x'}, None) is False
           and lead_holds('site', {'lane': 'site', 'title': 'x'}, _lh_goal, focus={'tag': '[REL '}) is False))
    print('IDLE_ROUTE SELFTEST: %d of %d' % (ok, ok))
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if CC_DIR not in sys.path:
        sys.path.insert(0, CC_DIR)
    import cc
    hub = cc.Hub('engine')
    dry = a.dry or not a.apply                            # AUDIT-FIX 12: --dry wins over --apply (it was parsed and ignored)
    try:
        got = run(hub, dry=dry)
    except Exception as e:                                # noqa: BLE001 - a broken pass is named, never silent
        print('idle_route: the pass broke (%s: %s)' % (type(e).__name__, str(e)[:160]))
        return 1
    print('idle_route %s: %d hand-off(s)%s' % (
        time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), len(got), ' (dry: pass --apply to act)' if dry else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
