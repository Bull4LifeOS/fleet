#!/usr/bin/env python3
"""live_panels - every panel of the live page names its ONE source and that source's own age (LIVE-AGES step 1 FEED-PANELS,
row t_261119144312ed2ff8, brief engine/current/plan/live-ages-1119.md; engine's goal item 1).

The admin, 11-16 (REDO-AGES): "i have no idea what is real or fake or old and not updated". 11-15 (LIVE-INPUTS): every tab of
the live page shows old or incorrect info. So each panel says where its value comes from and how old THAT is - never the
feed's own run time - and a source older than its limit reads AMBER with its owner, which tools/stale_doctor.py DMs.

Pure data plus one function, so the 6,800-line feed changes by a few lines and the Doctor imports the same limits:
    SOURCES {sid: {name, kind, path|field|ref, writer, owner, limit_s, why}}
    PANELS  {pid: {source, host, label}}
    marks(data, reads, prev=None, now=None, mtime=os.path.getmtime, registry=None) -> {'schema': 'b4l.panels/1', 'sources', 'list'}

Kinds and what `at` is (never time.time(), fed.at, written, wf.at, compute.at or sections.*.inputs_at):
    self    the feed's own file: the flush time (it is the file's own write time)
    file    the file's mtime; unreadable -> the last good `at` carried from prev, with why
    stamp   the time the writer put INSIDE the file (rsi.at, usage.written, fleet_hour.at, live_workflows_*.t)
    jsonl   the newest line's ts (free_flow.jsonl)
    read    this round's read (READS[ref]) only when ok; a failed read carries prev's at with the read's why. git = the newest
            commit, engine = data.engine.last, bot = the registry heartbeat, devices = the phones' own last post
    event   a file written when its event happens: AMBER past the loop's own stall rule ("no ship in 36 h")
    off     suspended or retired by decision 11-14: grey, never AMBER, never a DM (GitHub: never route around it)
    gone    the writer is gone: always AMBER, "writer gone since D: remove or re-source", one DM ever
    static  no source (a glossary, a fixed note): state none
    derived the oldest of the named panels; its state the worst of theirs

    python -X utf8 -B tools/live_panels.py [--json]     read the live data.js and print every panel's line
"""
import calendar
import json
import math
import os
import re
import sys
import time

HOME = os.path.expanduser('~')
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENG = os.path.join(HOME, 'B4L', 'agents', 'engine')
RH = os.path.join(ENG, 'router_home')
LANES = os.path.join(HOME, 'B4L_Lanes_shared')
DATA_JS = os.path.join(LANES, 'LIVE_LOOP.data.js')
SCHEMA = 'b4l.panels/1'
LEADS = ('engine', 'bot')               # a lead is never DMed by the Doctor (B4L_RULES 2.9, the admin 11-17 00:2xZ); AUDIT-M31:
#                                         the bot agent too - its heartbeat's ALARM goes to forge, which escalates what needs it
LEAD_INBOX = {'engine': 'forge', 'engine_helper': 'forge'}   # row_follow.LEAD_INBOX, and the Doctor's own voice goes to forge


def _s(name, kind, writer, owner, limit_s=None, why='', **k):
    return dict(k, name=name, kind=kind, writer=writer, owner=owner, limit_s=limit_s, why=why)


SOURCES = {
    'feed': _s('LIVE_LOOP.data.js', 'self', 'job live_loop_feed (engine, every 120 s)', 'engine', 400,
               'gap median 123 s, p90 166 s, max 366 s', path=DATA_JS),
    'box': _s('the box read (live_workflows_box.json t)', 'stamp', "the feed's ssh read, cached 600 s", 'engine', 1800,
              'measured gap 668 s', path=os.path.join(ENG, 'live_workflows_box.json'), field='t'),
    'ctl': _s('process read (world_cache.json)', 'file', "the feed's --warm-ctl child", 'engine', 1800, 'measured 642-823 s',
              path=os.path.join(LANES, 'world_cache.json')),
    'gpuring': _s('gpu_samples.json', 'file', 'the feed, each round', 'engine', 400, 'one sample a round',
                  path=os.path.join(RH, 'gpu_samples.json')),
    'gpuloop': _s('gpu_coin_loop_state.json', 'file', 'job forge_gpu_coin_loop', 'forge', 5400, 'gap p90 1878 s, max 3729 s',
                  path=os.path.join(ENG, 'gpu_coin_loop_state.json')),
    'rsi': _s('rsi_meter.json at', 'stamp', "the feed's --rsi child", 'engine', 1080, 'measured 300-420 s',
              path=os.path.join(ENG, 'rsi_meter.json'), field='at'),
    'calls': _s('agent_calls.json', 'file', 'job agent_calls_write (site, every 120 s)', 'site', 540, 'max gap 417 s',
                path=os.path.join(ENG, 'agent_calls.json')),
    'board': _s('the hub board (/api/v2/tasks)', 'read', "every agent through site's hub", 'site', 400, 'read each round',
                ref=('board', 'board_more', 'running')),
    # GIT-SOURCE-LIMIT (engine 11-25, engine_helper's brief on forge's three measured alarms at 61, 65 and 63 min - each with
    # the lander up, no worktree on master and the cadence normal): a quiet evening runs 65 min with nothing to land, so the
    # limit is 2 h; and the fix names what shows a stuck land - the READY queue and the lander - not land_runs.jsonl, which
    # mostly records 'elsewhere' runs (no entry 15:00Z-20:2xZ while master moved six times)
    'git': _s('engine master (newest commit)', 'read', 'the landers: 420 commits / 24 h', 'engine', 7200,
              'quiet evenings run 65 min with nothing to land (11-25); when this alarms, read the READY queue '
              '(board_pass) and the lander process (engine_autoland), not land_runs.jsonl', ref=('git',)),
    'engine': _s("engine's own session (its session log, its last turn or its hub heartbeat)", 'read', 'engine itself',
                 'engine', 1800, 'the newest of its session log, its last turn and its hub heartbeat', ref=('engine',),
                 session=os.path.join(LANES, 'world_cache.json')),
    'bot': _s('the bot heartbeat (hub registry)', 'read', 'the bot agent itself', 'bot', 300, 'heartbeat_age_s',
              ref=('registry',)),
    # DEVICES-IDLE-LIMIT (forge 11-25 84362, measured): the app posts every ~60 s while it works and skips beats while
    # idle between cards, so the 300 s limit flagged a working phone (6 min at 01:24:57Z; both fresh, 5 of 5 seats, at
    # 01:26:12Z) and cost the Doctor a DM, forge a measurement and a DM to engine. 25 min holds an idle phone; the app's
    # idle heartbeat (1.80) will let it come down again.
    'devices': _s("the phones' presence (hub devices last_seen)", 'read', 'the phone app, about 60 s', 'engine', 1500,
                  "the phones' own post; idle between cards it skips beats (DEVICES-IDLE-LIMIT)", ref=('devices',), device=True),
    'usage': _s('usage.json written', 'stamp', 'a detached build', 'engine', 2000, 'measured 667 s',
                path=os.path.join(RH, 'usage', 'usage.json'), field='written'),
    'census': _s('census.json', 'file', 'job router_build', 'engine', 10800, 'measured 3599 s',
                 path=os.path.join(RH, 'census', 'census.json')),
    'router': _s('router.json', 'file', 'job router_build', 'engine', 10800, 'measured 3599 s',
                 path=os.path.join(RH, 'census', 'router.json')),
    'catalog': _s("engine_helper's catalog.json", 'file', 'job agents_table (daily)', 'engine_helper', 259200, 'daily',
                  path=os.path.join(HOME, 'B4L', 'agents', 'engine_helper', 'quality', 'catalog.json')),
    'fh': _s('fleet_hour.json at', 'stamp', 'a detached build', 'engine', 1800, 'measured 666 s',
             path=os.path.join(RH, 'fleet_hour.json'), field='at'),
    'flow': _s('free_flow.jsonl (newest line)', 'jsonl', 'cc-sched free-flow', 'engine', 2700, 'median 902 s, p90 1376 s',
               path=os.path.join(ENG, 'free_flow.jsonl')),
    'autoship': _s('autoship_state.json', 'file', 'job autoship_step, 1800 s', 'engine', 5400, 'every 30 min',
                   path=os.path.join(ENG, 'autoship_state.json')),
    # FEEDSTATE-RETIRE (engine 11-23 01:0xZ, forge's measured FIX 83057): research_feed_state.json is free_flow's ledger
    # of POSTS, written only when the free lane falls under its 1,000-row backlog (last post 11-22 21:57Z with 1,102 rows
    # open), so its 3 h clock painted a healthy, full lane AMBER in engine's name. free_flow's own liveness is 'flow'
    # (free_flow.jsonl, every pass); a post event is no health signal, so it is off the board, as FUNNEL-RETIRE did.
    'leader': _s('leader_deck.json', 'file', 'a detached publish', 'engine', 1200, 'measured 6.6 min',
                 path=os.path.join(RH, 'leader_deck.json')),
    # SHIPLOG-LIMIT, the twin (forge 11-25 84540): VERSIONS.md records the same ship event as ship_log.jsonl, so it gets the
    # same 4 days; left at 36 h it tripped before every daily ship slot while the chain's own source already had 4 days
    'vers': _s('VERSIONS.md', 'event', 'ship_route.py on a ship', 'engine', 345600, 'no ship in 4 days (SHIPLOG-LIMIT, as ship_log)',
               path=os.path.join(REPO, 'master_builds', 'VERSIONS.md')),
    # SHIPLOG-LIMIT (forge 11-25 84413, measured): the log's own rhythm is sparser than 36 h - 81 lines 10-02..11-23,
    # gaps of 2-4 days common (none 11-08, 11-10, 11-14; 7 days 11-16..11-21) - so the 36 h AMBER fired after every quiet
    # day while the writer (autoship_step) was alive; the 11-24 06:30Z bot-restart slot had nothing queued (an XRP
    # candidate is still in its live-fan check). 4 days: AMBER now means shipping has stopped.
    'shiplog': _s('ship_log.jsonl', 'event', 'ship_route.py on a ship', 'engine', 345600, 'no ship in 4 days (SHIPLOG-LIMIT; was 36 h)',
                  path=os.path.join(REPO, 'studies', 'out', 'ship_log.jsonl')),
    # HUNT-PASS-LIMIT (forge 11-26 23:2xZ, measured; the twin of SHIPLOG-LIMIT above): the 6 h clock was STALL_H, the hunt
    # box's own stall rule, but this source moves on a PASS, not on a hunt. The gate log holds 4 passes in 11 days - gaps of
    # 48 h, 48 h and 8.5 days - so at 6 h the page read AMBER in forge's name after 14.7 quiet hours while the loop was
    # alive (its state file 0.4 min old, RSI turns at 23:09Z, a gate verdict at 21:19Z) and nothing had passed since 08:31Z.
    # 10 days keeps the longest measured gap green; the loop's own liveness is 'gpuloop' (a 60 s source), so this clock only
    # has to catch a hunter that stopped producing.
    'sb': _s('scoreboard.json', 'event', 'GPU-loop finalists and ship marks', 'forge', 864000,
             'no hunt pass in 10 days (measured pass gaps 48 h, 48 h, 8.5 d; was 6 h)',
             path=os.path.join(ENG, 'scoreboard.json')),
    # OPT-FROM-LANDINGS (row t_26112617284243d9fe, engine's DM 85773): this panel read OPTIMIZATIONS.jsonl, a hand-fed ledger
    # whose machine writers (fleet_doctor 11-13, fleet_orchestrator 11-14) stopped, so it read AMBER for "no optimization in 3
    # days" while the fleet landed work all day. It now reads what actually LANDED: engine_autoland's land_events lines, one per
    # land, with a 7-day limit. The old file stays as history and is read by nothing here.
    'ledger': _s('the landed work (land_events.jsonl)', 'event', 'engine_autoland (a LANDED line per branch)', 'engine', 604800,
                 'no landing in 7 days', path=os.path.join(ENG, 'records', 'land_events.jsonl')),
    'doctor': _s("the Doctor's last check (stale_doctor.json)", 'file', 'cc-sched stale-doctor, every 5 min', 'engine', 900,
                 'it runs every 5 min', path=os.path.join(ENG, 'state', 'stale_doctor.json')),
    # off: suspended or retired by decision 11-14 - grey, no DM
    # gone: the writer died; the panel must leave the page or be re-sourced
    'invent': _s('invent/index.json', 'off', 'none (no job writes it)', 'engine', why='retired 11-14: no invent job (OFF-DEAD-PANELS)',
                 path=os.path.join(ENG, 'invent', 'index.json')),
    'meter': _s('request_meter.jsonl', 'off', 'the runner rooms (retired 11-14)', 'engine', why='retired 11-14: runner rooms retired (OFF-DEAD-PANELS)',
                path=os.path.join(RH, 'request_meter.jsonl')),
    'pace': _s('pace_day.json', 'off', 'seat_keeper (retired 11-01)', 'engine', why='retired 11-01: seat_keeper retired (OFF-DEAD-PANELS)'),
    'proof': _s('the proof table', 'off', 'none', 'engine', why='retired 11-14: proof runs left the feed (OFF-DEAD-PANELS)'),
    'landcache': _s('the model pass land cache', 'off', 'none', 'engine', why='retired 11-14: land cache retired (OFF-DEAD-PANELS)'),
    'deckrows': _s("leader_deck runners and seats", 'off', 'none (hard-coded [])', 'engine', why='writer gone: the rows are hard-coded empty (DECKROWS-RETIRE 11-25: off, not gone - the Doctor skips it)'),
    'seatflag': _s('the flagged seats', 'off', 'none (flagged=[] by code)', 'engine', why='retired 11-19: flagged=[] by code (OFF-DEAD-PANELS)'),
}


def _p(source, label, host='engine', **k):
    return dict(k, source=source, label=label, host=host)


PANELS = {
    # hero
    'feed.live': _p('feed', 'the live dot, the tabs and the foot (#ldot, #ltext, #tabslive, #foot)'),
    'feed.box': _p('box', 'the stale box line (#stale)'),
    'feed.doctor': _p('doctor', "the Doctor's word beside the tabs' clock (#doctorw)"),
    'hud.title': _p('ctl', 'the title'),
    'hud.goalline': _p('shiplog', 'the goal line'),        # LIVE-AGES (11-21): it draws the SHIPS goal (last_ship_goal)
    'hud.rsi': _p('rsi', 'the RSI meter (#rsi, #rsil)'),
    'hud.calls': _p('calls', 'the calls counter (#nums 1)'),
    # LIVE-SOURCE-LINES (engine 11-21): the gold tile's number is days since the newest ship (live_loop_feed.last_ship_goal
    # reads ship_log.jsonl since GOAL-HONEST), so its source is the ship log, not GATES.md (35 h old, AMBER for the wrong reason)
    'hud.goal': _p('shiplog', 'the goal number (#nums .gold)'),
    'hud.running': _p('gpuloop', 'the running number (#nums .teal)'),
    'hud.goals': _p('board', 'the goals (#goals)'),
    'hud.atwork': _p('ctl', 'At work (#atw)'),
    'hud.tick': _p('git', 'the ticker'),
    'flows.rsi': _p('rsi', 'the RSI flow'),
    'flows.money': _p('git', 'the money flow'),
    'flows.team': _p('board', 'the team flow'),
    'top.gpu': _p('gpuring', 'the GPU line (#v2top)', host='site'),
    'top.ship': _p('vers', 'the ship line (#v2top)', host='site'),
    'top.waiting': _p('rsi', 'the waiting line (#v2top)', host='site'),
    'scene.planets': _p('calls', 'the planets (tint)'),
    'scene.stations': _p('board', 'the stations (tint)'),
    'scene.rockets': _p('board', 'the rockets (tint)'),
    'scene.testing': _p('rsi', 'the testing station (tint)'),
    'scene.crown': _p('shiplog', 'the crown (tint)'),      # LIVE-AGES (11-21): days since a ship, from the ship log
    # gain
    'gain.landed': _p('git', 'Tests landed, Land commits'),
    'gain.shipped': _p('shiplog', 'Shipped'),
    'gain.cards_made': _p('board', 'Cards made'),
    'gain.cards_closed': _p('flow', 'Card answers closed, Open cards'),
    'gain.seats': _p('fh', 'Seats (#ghnow)'),
    'gain.totals': _p('derived', 'the totals (#ghnote)', of=('gain.landed', 'gain.shipped', 'gain.cards_made', 'gain.cards_closed', 'gain.seats')),
    'gain.sources': _p('static', 'the sources line (#ghsrc)'),
    'gain.running': _p('board', 'Running now (#runtbl)'),
    'gain.hunter': _p('sb', 'the hunter (#gn)'),
    'gain.invent': _p('invent', 'the invent screen'),
    'gain.builder': _p('meter', 'the builder'),
    # providers
    'prov.limits': _p('calls', 'Limits (#plcards)'),
    'prov.sizing': _p('calls', 'Sizing (#sz)'),
    'prov.requests': _p('calls', 'Requests (#rq)'),
    'prov.usage': _p('usage', 'Usage (#usage)'),
    'prov.pace': _p('pace', 'the Go pace (#gp)'),
    # versions
    'versions': _p('vers', 'Versions (#versions)'),
    # more
    'more.proof': _p('proof', 'the proof tables (#pftbl, #pfab, #pfop, #pfst, #pfplan)'),
    'more.deck': _p('deckrows', "the leader's runners and seats (#ldrun, #ldseat)"),
    'more.decknote': _p('leader', "the leader's note (#ldnote)"),
    'more.ledger': _p('ledger', 'the optimizations (#ldopt)'),
    'more.mpass': _p('landcache', 'the model pass (#mp)'),
    'more.best': _p('router', 'the best per provider (#bp)'),
    'more.bestmv': _p('seatflag', 'the seats to move (#bpmv)'),
    'more.models': _p('census', 'the models (#mt)'),
    'more.glossary': _p('static', 'the glossary'),
    # hidden tabs (site hides them; their panels still get a line)
}

RANK = {'gone': 4, 'amber': 3, 'ok': 1, 'off': 0, 'none': 0}


def dm_to(owner):
    """who the Doctor tells: the owner, a lead's inbox for a lead (engine -> forge), never engine and never the admin"""
    to = LEAD_INBOX.get(owner, owner)
    return 'forge' if to in LEADS or to in ('admin', '') or to is None else to     # AUDIT-FIX T9: a missing owner routes to forge, never to nobody


def _iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t)) if t is not None else None


def _epoch(v):
    """an ISO time ('2026-11-19T14:03:04Z', '...T14:03Z', '+00:00'), an epoch number, or None"""
    if v is None or v == '':
        return None
    if isinstance(v, (int, float)):
        return float(v) if v > 1e9 else None
    s = str(v).strip()
    off = 0.0
    m = re.search(r'([+-])(\d{2}):?(\d{2})$', s) if 'T' in s else None        # AUDIT-FIX T42: a non-UTC offset is not UTC
    if m:
        off = (1 if m.group(1) == '+' else -1) * (int(m.group(2)) * 3600 + int(m.group(3)) * 60)
        s = s[:m.start()]
    s = s.replace('+00:00', 'Z')
    for f in ('%Y-%m-%dT%H:%M:%SZ', '%Y-%m-%dT%H:%MZ', '%Y-%m-%d %H:%M:%SZ', '%Y-%m-%dT%H:%M:%S'):
        try:
            return float(calendar.timegm(time.strptime(s[:len(time.strftime(f, time.gmtime(0)))], f))) - off
        except ValueError:
            continue
    try:
        return float(s) if float(s) > 1e9 else None
    except ValueError:
        return None


def _stamp(path, field):
    with open(path, encoding='utf-8') as f:
        return _epoch((json.load(f) or {}).get(field))


def _jsonl_ts(path, tail=65536):
    """the newest line's own time (ts / at / t) of a jsonl file, read from its tail"""
    with open(path, 'rb') as f:
        f.seek(0, 2)
        f.seek(max(0, f.tell() - tail))
        lines = f.read().decode('utf-8', 'replace').splitlines()
    for ln in reversed(lines):
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        for k in ('ts', 'at', 't', 'time'):
            t = _epoch(d.get(k)) if isinstance(d, dict) else None
            if t:
                return t
    return None


def session_at(name, path):
    """LIVE-PANEL: the epoch an agent's own session log was last written, from agent_ctl's cached list (world_cache.json
    {'at': the read's epoch, 'ctl': [{name, log_age_s}]}): at - log_age_s. None when the file, the row or the age cannot be
    read - the caller keeps its other clock."""
    if not path:
        return None
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        at = float(d.get('at'))
        row = next((r for r in d.get('ctl') or [] if isinstance(r, dict) and r.get('name') == name), None)
        age = row.get('log_age_s') if row else None
        return at - float(age) if isinstance(age, (int, float)) and not isinstance(age, bool) and age >= 0 else None   # AUDIT-FIX T22: bool is an int, not an age
    except (OSError, ValueError, TypeError, AttributeError):
        return None


def _refs(s):
    """a source's read refs as a tuple: a single string ref is ONE ref, never its characters (AUDIT-FIX T22)"""
    r = s.get('ref') or ()
    return (r,) if isinstance(r, str) else tuple(r)


def _source_at(sid, s, data, reads, now, mtime, registry):
    """-> (at epoch or None, why) for one source, from its own record"""
    k = s['kind']
    if k == 'self':
        return now, ''
    if k in ('file', 'event', 'gone'):
        if not s.get('path'):
            return None, 'no file to read'
        try:
            return float(mtime(s['path'])), ''
        except OSError:
            return None, 'not readable: %s' % os.path.basename(s['path'])
    if k == 'stamp':
        try:
            t = _stamp(s['path'], s['field'])
        except (OSError, ValueError) as e:
            return None, 'not readable: %s (%s)' % (os.path.basename(s['path']), type(e).__name__)
        return t, '' if t else 'no %s stamp in %s' % (s['field'], os.path.basename(s['path']))
    if k == 'jsonl':
        try:
            t = _jsonl_ts(s['path'])
        except (OSError, ValueError):       # AUDIT-FIX T9: an unparseable timestamp is not-readable, not a crash
            return None, 'not readable: %s' % os.path.basename(s['path'])
        return t, '' if t else 'no line with a time'
    if k == 'read':
        if sid == 'engine':
            # LIVE-PANEL (engine_helper 11-21, row t_26112101333589bec2, forge's brief): data.engine.last moves only on a
            # turn BOUNDARY, so one long turn read as a dead session - AMBER at 01:29:54Z, 34 min, while engine posted 104
            # hub events and its session log was 43 s old. The session's own write is the answer the name promises: the
            # newer of the last turn and the session log (agent_ctl's cached list: its read time minus log_age_s).
            t = _epoch(((data or {}).get('engine') or {}).get('last'))
            ts = session_at('engine', s.get('session'))
            # ENGINE-HEARTBEAT (engine 11-21, forge's ALARM 82047): a session WAITING between turns writes no log, so engine
            # read AMBER (32 min) at 16:20Z with its DM waiter armed and its hub heartbeat 60 s old. The hub heartbeat is
            # the bot's own source (below); it moves while the waiter listens and on every hub call inside a turn.
            hb = None
            row = next((r for r in (registry or []) if isinstance(r, dict) and r.get('id') == 'engine' or
                        isinstance(r, dict) and r.get('name') == 'engine'), None)   # AUDIT-FIX T24: id-or-name, not whichever is set first
            if row is not None and row.get('heartbeat_age_s') is not None:
                rd = (reads or {}).get('registry') or {}
                hb = float(rd.get('at') or now) - float(row['heartbeat_age_s'])   # AUDIT-FIX T6: a failed read carries its last good at
            got = [x for x in (t, ts, hb) if x is not None]
            if got:
                return max(got), ''
            return None, 'data.engine.last is not set, no session log was read and no hub heartbeat'
        if sid == 'bot':
            row = next((r for r in (registry or []) if isinstance(r, dict) and r.get('id') == 'bot' or
                        isinstance(r, dict) and r.get('name') == 'bot'), None)   # AUDIT-FIX T24: a bot row with a t_ id and name 'bot' is the bot
            if row is None or row.get('heartbeat_age_s') is None:
                return None, 'no bot heartbeat in the hub registry read'
            rd = (reads or {}).get('registry') or {}
            base = rd.get('at') or now        # AUDIT-FIX T6: a failed read carries its last good at - measure from it, not from now
            return float(base) - float(row['heartbeat_age_s']), ''
        if sid == 'devices':
            ts = [_epoch(m.get('seen_at')) for m in (((data or {}).get('world') or {}).get('machines') or [])
                  if str(m.get('id') or '').startswith('phone_')]
            ts = [t for t in ts if t]
            return (min(ts), '') if ts else (None, "no phone's presence in this round's world")   # AUDIT-FIX T22: presence is as fresh as the stalest phone
        ats, whys = [], []
        for ref in _refs(s):
            r = (reads or {}).get(ref)
            if r and r.get('ok') and r.get('at'):
                ats.append(float(r['at']))
            elif r is not None:
                whys.append('%s: %s' % (ref, r.get('why') or 'failed'))
            else:                                        # AUDIT-FIX T61: a ref this round never reached fails the source, not skipped
                whys.append('%s: not read this round' % ref)
        if whys:                                         # one failed part is a failed read: its last good time is carried
            return None, '; '.join(whys)
        return (max(ats), '') if ats else (None, 'not read this round')   # AUDIT-FIX T2: complete only when the latest part landed
    return None, ''


JOBS_JSON = os.path.join(os.path.expanduser('~'), 'B4L', 'jobs', 'jobs.json')
_JOB_RX = re.compile(r'^job (\S+?)[,\s]|^job (\S+)$')


def job_off(writer, jobs_path=None):
    """JOB-OFF (forge 11-20, engine's file): a source whose writer is `job <name>` and that job is DISABLED in jobs.json
    reads 'off' - the team stopped it on purpose (11-20: forge_gpu_coin_loop and autoship_step, paused for the CPU-OFF
    work, paged forge every 90 min). -> the why, or '' (the job runs, is not a job, or jobs.json does not read: then the
    old rules hold, so a job that is ON and silent still reads AMBER)."""
    m = _JOB_RX.match(str(writer or '').strip())
    if not m:
        return ''
    name = m.group(1) or m.group(2)
    try:
        with open(jobs_path or JOBS_JSON, encoding='utf-8') as f:
            jobs = json.load(f)
    except (OSError, ValueError):
        return ''
    jobs = jobs.get('jobs', jobs) if isinstance(jobs, dict) else jobs
    row = jobs.get(name) if isinstance(jobs, dict) else next((j for j in jobs or [] if isinstance(j, dict)
                                                               and j.get('name') == name), None)
    if not isinstance(row, dict) or row.get('enabled', True) is not False:
        return ''
    why = str(row.get('why_paused') or '').strip()
    return 'job %s is disabled%s' % (name, (': ' + why[:160]) if why else '')


def _entry(sid, s, at, why, now, jobs_path=None):
    k = s['kind']
    e = {'source': sid, 'name': s['name'], 'writer': s['writer'], 'at': _iso(at),
         'age_s': int(now - at) if at is not None else None, 'limit_s': s.get('limit_s'), 'owner': s['owner'],
         'dm_to': dm_to(s['owner']), 'why': why}
    off = job_off(s['writer'], jobs_path) if k not in ('off', 'gone') else ''
    if k == 'off':
        e.update(state='off', at=None, age_s=None, why=s['why'], dm_to='')
    elif off:                                            # JOB-OFF: the age stays on the page, the reason with it
        e.update(state='off', why=off, dm_to='')
    elif k == 'gone':
        e.update(state='gone', why=s['why'] + ': remove or re-source')
    elif at is None:
        e.update(state='amber', why=why or 'not readable')
    elif s.get('limit_s') and now - at > s['limit_s']:
        e.update(state='amber', why=why or (s['why'] if k == 'event' else 'older than its limit'))
    else:
        e.update(state='ok')
    # DEVICE-OFF (forge 11-20, row t_2611200617435cc869): a source whose writer is a DEVICE on the other end of the hub
    # cannot be AMBER for being quiet - nothing on this laptop writes its field. Measured 11-20 on the phones' presence:
    # `git grep -ln seen_at -- tools` finds readers only, so every phone sleep turned the panel AMBER, the Doctor
    # (stale_doctor.py:53) paged forge every 5 min, and its fix line ("its writer's last runs") named a job nobody can
    # run. Now such a source reads 'off' with its age and the reason, no DM - the JOB-OFF shape. Scoped by the flag, so a
    # LAPTOP-written source that goes quiet still reads AMBER and no dead job hides behind it.
    if s.get('device') and e['state'] == 'amber':
        mins = int((now - at) / 60) if at is not None else None
        e.update(state='off', dm_to='', why='the phone app has not posted in %d min; nothing on the laptop writes this'
                 % mins if mins is not None else 'the phone app has posted nothing yet; nothing on the laptop writes this')
    e['amber'] = e['state'] in ('amber', 'gone')
    return e


BOT_LIFE_S = 120      # a sign of life this young, read in the registry's own row, is presence
BOT_COPY_S = 600      # a registry copy older than this says nothing about the bot now


def bot_busy(registry, reads, now):
    """BOT-BUSY (engine_helper2 11-29, row t_261129162107bbd03a, forge's three false ambers 05:45Z, 09:54Z, 16:20Z). The bot's
    beat age on the page is its beat at the registry's READ plus the age of that read, and the read is a copy up to REG_FRESH_S
    (240 s) old - or REG_STALE_S (1800 s) when the live call fails - so a bot beating every few seconds read 237 s old on the
    page with the cache 237 s old (measured 16:4xZ: beat 0.7 s at the read, work_status working), and a slow hub round
    carried it past the 300 s limit. Presence is read from the SAME row: work_status 'working' AND a sign of life at the read
    (the beat, its last message or its DM waiter, inside BOT_LIFE_S). Then a gap past the limit is BUSY, not amber, while the
    read is under BOT_COPY_S old. A stale beat AND no sign of life, a row that says nothing about work or an old copy stay
    amber (fail closed). Returns '' (not busy) or the words that coloured the row."""
    row = next((r for r in (registry or []) if isinstance(r, dict) and r.get('id') == 'bot' or
                isinstance(r, dict) and r.get('name') == 'bot'), None)   # AUDIT-FIX T24: name 'bot' with a t_ id is the bot's row
    rd = (reads or {}).get('registry') if isinstance(reads, dict) else None
    rd = rd if isinstance(rd, dict) else {}
    if row is None or str(row.get('work_status') or '') != 'working' or row.get('stopped'):
        return ''
    # a read that FAILED carries no time of its own: the copy behind it may be any age, so it says nothing (CODEX-VERIFY on
    # 64da1bd3: ok False with 'at' an hour old read as a fresh copy), and a time that is no number is no time
    if not rd.get('ok'):
        return ''
    try:
        base = float(rd.get('at'))
    except (TypeError, ValueError, OverflowError):
        return ''
    if not 0 <= now - base <= BOT_COPY_S:
        return ''
    read_age = now - base
    life = []
    waiter = row.get('waiter') if isinstance(row.get('waiter'), dict) else {}
    for which, get in (('beat', lambda: float(row['heartbeat_age_s'])),
                       ('last message', lambda: float(row['last_msg_age_s'])),
                       ('DM waiter', lambda: base - _epoch(waiter.get('at')))):
        try:                                             # each sign on its own: a bad one never discards a good one
            life.append((which, get()))
        except (TypeError, ValueError, KeyError, OverflowError):    # an integer too big for a float is no number either
            pass
    which, age = min((x for x in life if math.isfinite(x[1])), key=lambda x: x[1], default=('', None))   # AUDIT-FIX T22: a negative age (skew) is presence; NaN/inf is no evidence
    if age is None or age > BOT_LIFE_S:
        return ''
    return 'BUSY: presence working, its %s was %d s old when the registry was read %d min ago' % (which, round(age), round(read_age / 60.0))


FEED_OWNER = 'engine'     # the feed's own reads are engine's (live_loop_feed); dm_to sends engine's to its inbox, forge


def feed_read_failed(sid, s, reads, registry):
    """AUDIT-M31 (engine_helper 11-21, row t_2611201559296d6e56; LANDED_AUDIT_1120 M31): did THIS round's own read of a
    'read' source fail - the hub registry call (the bot's heartbeat) or a hub read a source names in ref (the board)? Then
    the source's age is the feed's fault, not its writer's: a failed read carries the last good 'at', it ages past the
    limit and the Doctor sent the writer's lead (the bot agent, site) an ALARM about a read the laptop dropped. A source
    whose file or stamp its writer stopped writing is unchanged: that one is its writer's."""
    if s.get('kind') != 'read' or s.get('device'):       # a device source has its own rule (DEVICE-OFF: off, no DM)
        return False
    if sid == 'bot':
        rd = (reads or {}).get('registry')
        if isinstance(rd, dict) and 'ok' in rd:      # AUDIT-FIX T24/T25: this round's read record decides when it exists
            return rd.get('ok') is False
        if registry is None:
            return True
        return isinstance(registry, dict) and registry.get('ok') is False
    for ref in _refs(s):
        r = (reads or {}).get(ref)
        if r is None or (isinstance(r, dict) and r.get('ok') is False):   # AUDIT-FIX T69: never reached is the feed's failure too
            return True
    return False


def feed_read_missed(sid, s, reads):
    """MISSED-READ-IS-THE-FEEDS (site 11-25 84695, measured 09:50 and 09:56Z: live_loop_feed on a starved link logged 'board:
    not readable' and 'skipped (past 90 s)' for running_rows, fleet_moves and key_table; those reads have NO entry in reads,
    so feed_read_failed saw no ok False, the carried age passed the limit and the Doctor ALARMed site for the board): a
    'read' source none of whose refs this round reached is the feed's too - its 'at' is the feed's own read time."""
    if s.get('kind') != 'read' or s.get('device') or sid == 'bot':
        return False
    refs = _refs(s)
    return bool(refs) and not any(ref in (reads or {}) for ref in refs)


def marks(data, reads, prev=None, now=None, mtime=os.path.getmtime, registry=None):
    """{'schema', 'at', 'sources': {sid: entry}, 'list': {pid: entry}} - each panel flattened with its source's fields"""
    if now is None:
        now = time.time()
    else:
        now = float(now)
        if not math.isfinite(now) or now < 0:       # AUDIT-FIX T25: a NaN/negative/inf clock is a caller bug, said at the door
            raise ValueError('now must be a finite, non-negative epoch, got %r' % (now,))
    prev_src = ((prev or {}).get('sources') or {}) if isinstance(prev, dict) else {}
    sources = {}
    for sid, s in SOURCES.items():
        try:
            at, why = _source_at(sid, s, data, reads, now, mtime, registry)
        except Exception as e:                           # noqa: BLE001 (one source never stops the rest)
            at, why = None, 'read failed: %s' % type(e).__name__
        missed = at is None
        if at is None and s['kind'] not in ('off', 'self'):
            last = _epoch((prev_src.get(sid) or {}).get('at'))
            if last:                                     # the last good time keeps aging; why says what failed
                at = last
                why = why or 'not read this round'
        sources[sid] = _entry(sid, s, at, why, now)
        if sid == 'bot' and sources[sid].get('state') == 'amber' and not missed:
            busy = bot_busy(registry, reads, now)
            if busy:                                     # BOT-BUSY: the beat is old on the page, the bot is working
                sources[sid].update(state='ok', amber=False, busy=True, why=busy)
        # MISSED-READ-IS-THE-FEEDS: a read never reached this round is the feed's once its carried age is past the limit
        # (only then: a round's early flushes, before every read ran, keep the writer's name and do not flicker)
        never_reached = (missed and feed_read_missed(sid, s, reads)
                         and sources[sid].get('state') in ('amber', 'red'))
        if missed and sources[sid].get('state') in ('amber', 'red') and (feed_read_failed(sid, s, reads, registry) or never_reached):   # AUDIT-FIX T69 gate: an early flush (age still fresh) keeps the writer's name
            # AUDIT-M31: the feed's own read failed this round - the page names the feed's owner, and the Doctor's ALARM
            # goes to the feed's inbox (forge), never to the writer's lead
            sources[sid].update(feed_read_failed=True, owner=FEED_OWNER,
                                dm_to=dm_to(FEED_OWNER),
                                why="the feed's own read failed this round (%s); %s's writer is not at fault"
                                    % (why or 'no answer', s['name']))
    out = {}
    for pid, p in PANELS.items():
        sid = p['source']
        if sid == 'static':
            e = {'source': 'static', 'name': 'fixed text', 'writer': '', 'at': None, 'age_s': None, 'limit_s': None,
                 'owner': '', 'dm_to': '', 'state': 'none', 'why': '', 'amber': False}
        elif sid == 'derived':
            parts = [out.get(x) or {} for x in p.get('of') or ()]
            ages = [x for x in parts if x.get('age_s') is not None]
            worst = max(parts, key=lambda x: RANK.get(x.get('state'), 0)) if parts else {}
            old = max(ages, key=lambda x: x['age_s']) if ages else {}
            e = {'source': 'derived', 'name': 'the oldest of %d panels' % len(parts), 'writer': '', 'at': old.get('at'),
                 'age_s': old.get('age_s'), 'limit_s': old.get('limit_s'), 'owner': worst.get('owner', ''),
                 'dm_to': worst.get('dm_to', ''), 'state': worst.get('state', 'none'), 'why': worst.get('why', ''),
                 'amber': bool(worst.get('amber')), 'of': list(p.get('of') or ())}
        else:
            e = dict(sources[sid])
        e.update(host=p['host'], label=p['label'])
        out[pid] = e
    return {'schema': SCHEMA, 'at': _iso(now), 'sources': sources, 'list': out}


def line(e):
    """the page's words for one entry: '<source> · 4 min old', AMBER '(limit 9 min) · site's to fix'"""
    def mins(s):
        return '%d min' % round(s / 60.0) if s < 5400 else '%.1f h' % (s / 3600.0)
    if e['state'] == 'off':
        return '%s · %s' % (e['name'], e['why'])
    if e['state'] == 'none':
        return e['name']
    if e['state'] == 'gone':
        bits = [str(e.get('name') or '?')]                       # AUDIT-FIX T22: no empty why segment, no KeyError on a thin entry
        if e.get('why'):
            bits.append(str(e['why']))
        bits.append("%s's to remove" % (e.get('owner') or '?'))
        return ' · '.join(bits)
    age = 'never read' if e.get('age_s') is None else '%s old' % mins(e['age_s'])
    if e['state'] == 'amber':
        return '%s · %s%s · %s\'s to fix' % (e['name'], age, ' (limit %s)' % mins(e['limit_s']) if e.get('limit_s') else '', e['owner'])
    if e.get('busy'):                                    # BOT-BUSY: the age and what coloured it, so a busy seat reads as one
        return '%s · %s · %s' % (e['name'], age, e['why'])
    return '%s · %s' % (e['name'], age)


def main(argv):
    s = open(DATA_JS, encoding='utf-8').read()
    data = json.loads(s[s.index('{'):s.rindex('}') + 1])
    m = data.get('panels') or marks(data, {}, now=os.path.getmtime(DATA_JS))
    if '--json' in argv:
        print(json.dumps(m, indent=1))
        return 0
    for pid, e in sorted(m['list'].items()):
        print('%-18s %-6s %s' % (pid, e['state'], line(e)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
