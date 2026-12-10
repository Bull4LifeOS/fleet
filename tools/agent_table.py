"""agent_table.py - THE AGENT TABLE (engine 11-15, row t_2611150221319abe9c; the admin: "did you order the tasks per scores
and what the agents are speaiseal in ... make a table ... so you and the other leader before sending tasks to agents could
now by score of the agents and the skills he have what he should take automatically").

One row per agent, rebuilt every 10 min, that the leads read before handing out a row and that `route` uses:
  name, harness, model, machine   agent_ctl list --json (cached: it costs ~11 s)
  alive                           an open app session first, then the hub's work_status, then agent_ctl
  up                              route's gate: not paused (agent_ctl dormant), and a process or a claim/DM in 30 min
  rating 1-10                     the hub (v2_agent_ratings, through GET /api/v2/agents/<agent>/rating - the orchestrator owns it)
  record over 7 days              board rows + the lander log: done n, held n/m (LANDED first try), fix n, typo n, unpushed n
  fail_rate, trend, cost_per_landed_row   (each with its _from line; None and why where unread) SEAT-SCORECARD, 12-04: FIX / (FIX + LANDED)
                                  of the lander's record land_events.jsonl over 7 days; improved/degraded/same against the 7 days before (z 1.96);
                                  tokens per landed row from burn_per_row's daily state (the fields tools/agent_scorecard.py and seat_scorecard.py kept)
  specialty                       the top 3 ROW FAMILIES by held
  skills                          names its profile loads; "missing <skill>" for a row kind it would take
  thread now                      families it held or landed in the last 48 h
  row now, depth                  the board

ROW FAMILY = the first CAPS-DASH word of the title after [Dn], or "kill G2 <file>".

    python -X utf8 tools/agent_table.py --json          one build to stdout (also writes the agent table file)
    python -X utf8 tools/agent_table.py suggest <id>    the ranking for one row, one reason per agent
    python -X utf8 tools/agent_table.py route --dry     what it would assign, over today's open rows
    python -X utf8 tools/agent_table.py route --apply   assign + DM (a job, only after engine reads 24 h of --dry)
    python -X utf8 tools/agent_table.py --selftest
"""
import argparse
import calendar
import collections
import json
import math
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HOME = os.path.expanduser('~')
SCHEMA = 'b4l.agent_table/1'
OUT = os.path.join(HOME, 'B4L', 'agents', 'engine', 'agent_table.json')
LANDER_DIR = os.path.join(HOME, 'B4L_CommandCenter', 'site_jobs_logs')
CTL = os.path.join(HOME, 'B4L_CommandCenter', 'agent_ctl.py')
HUB = 'https://bull4life.com/cc'
SKILL_DIRS = (os.path.join(HOME, '.claude', 'skills'), os.path.join(HOME, '.claude-engine', 'skills'))
LOCALAPPDATA = os.environ.get('LOCALAPPDATA') or os.path.join(HOME, 'AppData', 'Local')
NEED_SKILLS = ('unlazy', 'ponytail', 'open-code-review', 'fleet-comms')
SEEN = os.path.join(HOME, 'B4L_work', 'engine_autoland_seen.json')   # the engine lander's whole history (branch@sha)
BRANCH_AGENT = {'siteb': 'site'}                                     # a branch prefix that is not its agent's name
# CONTEXT-ROUTE (2): the Suite/site repo where the site_land job lands (the laptop map's "the Suite / site repo", 11-21).
SUITE_REPO = os.path.join(HOME, 'Desktop', 'Bull4Life platform')
OPENCODE = ('opencode1', 'opencode2', 'opencode3', 'orion', 'lyra', 'vega')
HERMES = ('atlas', 'nous1', 'router1', 'router2', 'router3', 'router4')
VISUAL_ONLY = ('site', 'site2')
# SCREEN-THROUGHPUT (atlas 11-17): the screen-card title shape, the same one tools/screen_runner.py takes its queue by.
SC_TITLE_RE = re.compile(r'RSI-CARD\s+SC\d+\s+Screen\s+LZ\d+')
# JG-NOT-FREE (engine 89780, row t_261130094841a34545): a judge card ('RSI-CARD JGnnn Judge LZnnn') is forge's lane - 15 done in
# 24 h, all by forge - and a free seat never claims it, so each one routed to orion or lyra minted a false silence strike
JG_TITLE_RE = re.compile(r'RSI-CARD\s+JG\d+\s+Judge\s+LZ\d+')
# ROUTE-JUDGE-AUDIT (forge 12-05, row t_2612050604347717bd): a JUDGE-AUDIT / HELP-verify row needs a VERIFIED line from a
# LEAD (engine, site, forge, bot) - only a lead can write it, so only a lead may take the row. When no lead is free, the
# row stays unassigned instead of going to a seat whose verdict can never count.
# JA-OWN-TAG (engine 12-05, row t_2612051048596c5696; site 97274): the row's OWN tag, after at most one [Dn] (board_snapshot's
# HELP verify rule): a title that QUOTES one is not one. 'VERIFY-FIX [D3] ROUTER: a JUDGE-AUDIT row may go ...' matched
# anywhere and routed a plain code fix to site as a judge audit.
JUDGE_AUDIT_RE = re.compile(r'^\s*(?:\[D\d\]\s*)?JUDGE-AUDIT\b')
HELP_VERIFY_RE = re.compile(r'^\s*(?:\[D\d\]\s*)?HELP\s+verify\b')
LEADS = {"engine", "site", "forge", "bot"}                    # who may write a bare VERIFIED line
HEALTH_SEAT_RE = re.compile(r'^HEALTH\s+H\d+:([A-Za-z0-9_]+)')

# W43 (cost-aware routing): the price class per agent, cheapest first - the roster's own economics (B4L_RULES §4).
#   0 = the free fleet: free models, the laptop/phone seats, the free Gemini card slots (no key cost)
#   1 = the paid helpers on a FLAT plan (Alibaba Token Plan, DeepSeek's own keys, the OpenCode Go plan, Antigravity)
#   2 = the Claude leaders' paid accounts (site, engine, bot, engine_helper*)
#   3 = fable (the lead's own account; D8+ only - rank's gate, not this map)
PRICE_PER_AGENT = {
    'nous1': 0, 'groq': 0, 'groq2': 0,
    'orion': 0, 'lyra': 0, 'vega': 0,
    'router1': 0, 'router2': 0, 'router3': 0, 'router4': 0,
    'phone': 0, 'phone1': 0, 'phone2': 0, 'phone3': 0, 'phone4': 0,
    'atlas': 1, 'forge': 1, 'opencode1': 1, 'opencode2': 1, 'opencode3': 1, 'gemini_paid': 1,
    'site': 2, 'site2': 2, 'engine': 2, 'bot': 2,
    'engine_helper': 2, 'engine_helper2': 2, 'engine_helper3': 2, 'engine_helper4': 2,
    'fable': 3,
}
FABLE = 'fable'
FABLE_MIN_DIFF = 8


def price_of(name):
    """W43: the agent's cost class (0 free .. 3 fable). A seat the map does not name reads as a flat-plan helper (1)
    until the lead edits the map; 'fable only D8+' is rank's gate, not this map."""
    n = str(name)
    if n in PRICE_PER_AGENT:
        return PRICE_PER_AGENT[n]
    role = roster_role(n)              # SEAT-ROSTER (11-16): a star-named seat prices by its role, never as an unknown 1
    return {'free-oc': 0, 'free-hermes': 0, 'helper-oc': 1}.get(role, 1)


def roster_role(name):
    """the Command Center's seat_roster.json role of a seat (orion, rigel, polaris ... and their old names), or None"""
    try:
        cc = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        import seat_roster as SR
        return SR.role(name)
    except Exception:                       # noqa: BLE001 - no roster: the map stands
        return None

FAMILY_RE = re.compile(r'\[D\d+\]\s*([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*)')
KILL_RE = re.compile(r'kill G2\s+(\S+)')
READY_RE = re.compile(r'(\d\d:\d\d:\d\dZ) READY (\S+) (\S+) from (\S+) \(row (\S+)\)')
LANDED_RE = re.compile(r'(\d\d:\d\d:\d\dZ) LANDED (\S+) (\S+) as (\S+)')
FIX_RE = re.compile(r'(\d\d:\d\d:\d\dZ) FIX (\S+) (\S+):')
SITE_TRY_RE = re.compile(r'^site_land: trying (\S+) ([0-9a-f]+) \(row (\S+)\)')
SITE_FIX_RE = re.compile(r'^FIX  (\S+) ([0-9a-f]*):')
SITE_LANDED_RE = re.compile(r'^LANDED (\d+) on \S+: (.+)$')
VISUAL_WORDS = ('page', 'look', 'chart', '3d')
# ROUTE-WHOLE-WORDS (site2 11-16): the words match whole (a plural too), never inside another word: '3d' inside the sha of
# "[D3] FREE-REVIEW lead-check-live-t: an independent review of d0e3d468" routed a lane-free review to site/site2 only
# (it read r'\b(?:%s)s?\b' until CODE-NOT-VISUAL below)
# CODE-NOT-VISUAL (ROUTE-COVERAGE, site 11-28 08:05Z on t_261128080332da339c, measured): '\b' is a word boundary at a hyphen,
# so "FIX turn-check-store-the (3b9c3ec9): pin F1 ..., F3 pages-walked" (lane tools, area code: forge's turn_check.py fix)
# read as a look ('pages' in 'pages-walked') and was routed to site as a 'visual row'; she gave it back. route_row.is_visual's
# BRIEF-HEADING rule (engine 11-25: 'the phone, door and live-page checks') already reads a look word only as its own word:
# never joined by a hyphen, never inside a path or a file name. The router now reads the same boundaries (plurals kept).
VISUAL_RE = re.compile(r'(?<![-\w./])(?:%s)s?(?![-\w]|\.\w)' % '|'.join(map(re.escape, VISUAL_WORDS)))


def family(title):
    """the row's tag: 'kill G2 <file>' for the kill rows, else the first CAPS-DASH word after [Dn]"""
    t = str(title or '')
    m = KILL_RE.search(t)
    if m:
        return 'kill G2 ' + m.group(1)
    m = FAMILY_RE.search(t)
    return m.group(1) if m else ''


# ---- sources (each one guarded by build; every one injectable for the selftest) ------------------------------------
def src_ctl(cache=None):
    """agent_ctl list --json, cached for 10 min in the same file live_loop_feed uses (the call costs ~11 s)"""
    path = cache or os.path.join(HOME, 'B4L_Lanes_shared', 'agent_ctl_cache.json')
    stale = []
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        stale = d.get('ctl') or []
        if time.time() - float(d.get('at') or 0) < 600 and d.get('ctl'):
            return d['ctl']
    except (OSError, ValueError, AttributeError):
        pass
    # CTL-TIMEOUT-CACHE (engine 11-17 14:5xZ, forge's report): under load `agent_ctl list --json` passed its 30 s limit
    # once in 47 runs (it takes ~4 s at rest) and the TimeoutExpired failed the whole agent_table_route job. A slow or
    # unreadable answer now falls back to the last list the cache holds, whatever its age.
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', CTL, 'list', '--json'],
                           capture_output=True, text=True, timeout=30, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        got = (json.loads(r.stdout or '{}') or {}).get('agents') or []
    except (subprocess.TimeoutExpired, ValueError, OSError):
        return stale
    if not got:
        return stale
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({'at': time.time(), 'ctl': got}, f)
    except OSError:
        pass
    return got


def _hub():
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    from cc import Hub
    return Hub('engine')


def task_pages(hub, q, stop=None, flags=None, keep=None, say=None, **kw):
    """BOARD-PAGES-SWEEP (atlas 11-18, row t_261118211514f8c956): the hub answers at most 1,000 rows a call whatever
    the limit (measured: 'limit=4000' saw 40 of 240 open cards) - follow the 'next' cursor until 'more' is false,
    engine's todo_rows way (f03656c9). stop(page): a windowed reader of newest-first rows may stop once the page
    passed its window; flags['complete'] tells whether the walk saw every page (a repeated cursor stops it: the rows
    read are the truth, the flags say what is missing). LIVE-TRUE-HEADLINE (engine 11-19): the hub reads only the FIRST
    after=, so each subsequent request replaces any cursor in the initial query, and a row comes once.
    keep(row): the form a row is kept in (EXPERTISE-30D's seed keeps a few fields of ~70 pages of rows, not every brief).
    say(page, rows): called after every page (BOARD-PROGRESS), so a long walk shows progress in the job's log."""
    rows, seen, ids = [], set(), set()
    pages = 0
    base = [part for part in q.split('&') if part and not part.startswith('after=')]
    while True:
        d = hub.call('/api/v2/tasks?' + q, **kw) or {}
        page = d.get('tasks') or []
        pages += 1
        for t in page:
            k = t.get('id') if isinstance(t, dict) else None
            if k is None or k not in ids:
                ids.add(k)
                rows.append(keep(t) if keep and isinstance(t, dict) else t)
        if say:
            say(pages, len(rows))
        nxt = d.get('next') or ''
        if stop and page and stop(page):
            break                                     # a windowed read that passed its window is a finished read
        if not d.get('more'):
            break
        if not nxt or nxt in seen:                    # the fault to disclose: more is promised but no new cursor
            if flags is not None:
                flags['complete'] = False
            break
        seen.add(nxt)
        q = '&'.join([*base, 'after=%s' % nxt])
    if flags is not None and 'complete' not in flags:
        flags['complete'] = True
    return rows


def src_registry():
    return (_hub().call('/api/v2/registry') or {}).get('agents') or []


DEVICES_URL = 'https://bull4life.com/cc/api/v2/devices'


def src_devices(timeout=12):
    """PHONE-PRESENCE (SEAT-TRUTH, site 96341): {phone name: last_seen epoch} from the hub's public devices route, the one read
    the live page and agent_calls use for the phones. The registry holds no phone_* row, so the registry heartbeat read 'no
    presence' for phone_honor and phone_s23 while they claimed 9 cards in 2 min. {} when the route answers nothing."""
    import http.client
    import urllib.request
    try:
        with urllib.request.urlopen(DEVICES_URL, timeout=timeout) as r:  # noqa: S310 (our own https hub)
            payload = json.load(r)
    except (OSError, ValueError, http.client.HTTPException):
        return {}
    devs = payload.get('devices') if isinstance(payload, dict) else None
    if not isinstance(devs, list):
        return {}
    return {str(d['name']): seen for d in devs
            if isinstance(d, dict) and d.get('name') and (seen := iso_s(d.get('last_seen')))}


def phone_presence_s(name, devices, reg_row, now):
    """seconds since the phone was last seen: the devices route first, the registry heartbeat when that has none, else None"""
    seen = (devices or {}).get(name)
    if isinstance(seen, (int, float)) and seen > 0:
        return max(0, int(now - seen))
    return (reg_row or {}).get('heartbeat_age_s')


BOARD_STATUSES = ('todo', 'claimed', 'running', 'blocked', 'done')
# BOARD-SMALL (engine 11-28, measured on the hub at 07:4xZ: 68,811 done rows, 138 pages of 500): a done read with no window
# of its own asks for the rows done in the last BOARD_DONE_S (the hub's `since`, and the page walk stops past it) - the
# widest window this table reads is board_record's 7 days - never every done row the board ever held
BOARD_DONE_S = 7 * 86400 + 3600


def done_window_stop(since):
    """a task_pages stop for the done read, whose pages come newest first by updated_at (checked 11-24 on two pages): stop
    once a page holds a row updated before `since` (unix). A page with no readable time never stops the read (pure)."""
    def stop(page):
        ts = [_utc_s(t.get('updated_at')) for t in page if isinstance(t, dict)]
        ts = [t for t in ts if t]
        return bool(ts) and min(ts) < since
    return stop


def src_board(fresh=False, done_since=None):
    """the board's rows, every lane, five statuses. BOARD-SNAPSHOT (engine 11-19, row t_261119075859dda4f7): the table build
    reads the laptop snapshot (zero hub calls when it is under 2 min old; this was ~30 hub pages every 10 min), the old
    hub read when it is older. `fresh=True` is the hub read: `route` and `suggest` act on a row that may be seconds old (a
    create-side hook routes the row just made), so they never read a snapshot.
    ROUTE-DONE-WINDOW (engine 11-24 02:5xZ, measured): the job agent_table_route was KILLED 18 runs in a row ('no progress
    for 300 s, no output, no CPU'): its fresh read walked all 50,445 done rows, 102 hub calls, 59 s with the hub fast and
    past 300 s while it was slow, every 15 min. `route` needs from the done rows only the phones' newest answers
    (phones_live), so with `done_since` the done read stops at the first page that reaches back past it; every other
    status, and every other caller, reads in full as before."""
    def hub_read():
        h = _hub()
        out = []
        cut = done_since or (time.time() - BOARD_DONE_S)             # BOARD-SMALL: every done read has a window
        for status in BOARD_STATUSES:
            stop, q = None, 'status=%s&limit=500' % status
            if status == 'done':
                stop = done_window_stop(cut)                         # BOARD-SMALL: every done read has a window
                q += '&since=' + time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(cut))
            t0 = time.time()

            def say(page, rows, _s=status, _t0=t0):                  # BOARD-PROGRESS: one line a page, flushed (the job's log
                print('board %s: page %d, %d rows, %.0f s' % (_s, page, rows, time.time() - _t0), flush=True)
                # is block-buffered, so an unflushed line would never reach the job host while the pass runs)

            out += task_pages(h, q, stop=stop, tries=2, timeout=60, say=say)  # ROUTE-BIGREAD: a 500-row read passed the 15 s default (cc.Down 11:1xZ); BOARD-PAGES-SWEEP: every page, not the first
        return out
    if fresh:
        return hub_read()
    try:
        import board_snapshot
    except ImportError:
        return hub_read()
    # RSI-CARD-SHORT (engine 11-28): the copy keeps a closed RSI card a day; board_record's done_7d and board_areas'
    # EXPERTISE count the phones' cards over 7 and 30 days, so the build reads the copy's tally of the older ones too -
    # one stand-in row per card with the status, assignee, area, kind, difficulty and close hour they count by
    return board_snapshot.rows(statuses=BOARD_STATUSES, lane=None, fallback=hub_read, tally=True)


def src_route_state():
    """the router's own state (route_state.json): st[row]=last seat, st['_at'][row]=when it was routed.
    DEPTH-WORK-IN-HAND reads only '_at'; a missing or unreadable state means 'no fresh clocks', not 'deep'."""
    return load_route_state() or {}


RAT_CACHE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'agent_table_ratings.json')
RAT_TTL = 600
RAT_WARM_S = 300   # RATINGS-ONE: a refresh started this recently still runs (or died): no second one


def ratings_now(names, workers=1):
    # RATINGS-SERIAL (engine 11-15 13:3xZ, site's measure): 8 parallel fits= reads queued on the hub's GIL, 3-7 s each, for
    # about a minute every 30 min; this runs in a detached child (src_ratings), so one at a time costs nothing that waits.
    """the hub's 1-10 per agent, from its one-row door GET /api/v2/agents/<name>/rating (the number the claim door reads).
    HUB-RECORD-STALL (site 12-05): this read was ?fits=<name>&limit=1, a whole pull list per seat - scores, the seat's record
    over every claim, the routed marks - to take one number from it; at 20:44-20:47Z the phones' lists took 91-134 s each and
    stalled every other read and upload on the hub. Still cached and refreshed in a detached child - see src_ratings."""
    from concurrent.futures import ThreadPoolExecutor
    h = _hub()

    def one(name):
        try:
            return name, (h.call('/api/v2/agents/%s/rating' % name) or {}).get('rating')
        except Exception:                                # noqa: BLE001
            return name, None
    with ThreadPoolExecutor(max_workers=workers) as ex:
        return {n: r for n, r in ex.map(one, names)}


def _spawn_warm(names):
    """the detached ratings refresh (main --warm-ratings)"""
    try:
        subprocess.Popen([sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), '--warm-ratings'] + list(names),
                         creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0),
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        pass


def src_ratings(names, now=None, cache=None, spawn=None):
    """ratings from the cache when it is warm; a STALE cache is served as it is while a detached child refreshes it, so the
    table never waits 24 s on the hub. A cold cache (first run) pays once. cache/spawn: a test's own file and spawner."""
    path = cache or RAT_CACHE
    now = time.time() if now is None else now
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        d = {}
    fresh = (d or {}).get('ratings') or {}
    if fresh and now - float((d or {}).get('at') or 0) < RAT_TTL:
        absent = [n for n in names if n not in fresh]   # a seat the cache never knew is not "unrated": fetch it (a present None is)
        if absent:
            fresh = write_ratings(path, ratings_now(absent))
        return {n: fresh.get(n) for n in names}
    if fresh:
        # RATINGS-ONE (site2 11-15): one refresh at a time. In the 12:42Z hub stall every table and route run found the cache
        # stale and started one more refresh while the last still waited on the slow hub: 30 fits reads, about 7 times over,
        # 6 of 7 given up by their caller. The mark says a refresh is on its way; the refresh's own write clears it.
        if now - float(d.get('warming') or 0) >= RAT_WARM_S:
            try:
                with open(path + '.tmp', 'w', encoding='utf-8') as f:
                    json.dump(dict(d, warming=now), f)
                _safe_replace(path + '.tmp', path)
            except OSError:
                pass                                   # a mark that cannot be written costs a second refresh, never the table
            (spawn or _spawn_warm)(list(names))
        return {n: fresh.get(n) for n in names}
    got = ratings_now(list(names))
    write_ratings(path, got)
    return got


def write_ratings(path, got, now=None):
    """RATINGS-MERGE (engine 11-16 23:4xZ): the cache file is MERGED, never replaced. Measured 23:3xZ: the live cache
    held only {'nova7': None} - the selftest's ONE-STATE build ran with no 'ratings' source, so it read the real cache and
    its refresh child wrote one planted name over 29 real ratings. With every rating None, rank()'s gate
    (rating is None -> pass) sent D5 study rows to rating-4 seats, the hub refused their claims, and the rows sat
    UNCLAIMED (LEAD-S2: lyra 403 'rating 4 < difficulty 5'). A None answer keeps the known rating."""
    try:
        with open(path, encoding='utf-8') as f:
            old = (json.load(f) or {}).get('ratings') or {}
    except (OSError, ValueError, AttributeError):
        old = {}
    merged = dict(old)
    merged.update({k: v for k, v in (got or {}).items() if v is not None or k not in old})
    try:
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump({'at': time.time() if now is None else now, 'ratings': merged}, f)
        _safe_replace(path + '.tmp', path)
    except OSError:
        pass
    return merged


def src_apps():
    """the agents with an OPEN app session, from tools/app_sessions.py"""
    sys.path.insert(0, HERE)
    import app_sessions as A
    try:
        return {n for n, r in A.alive().items() if r.get('state') != 'stopped'}   # LIVE-TRUE-HEADLINE: a closed app holds no seat
    except Exception:                                    # noqa: BLE001
        return set()


def src_lander():
    """the lander's own lines: READY / LANDED / FIX per branch and sha (the record 'held' is measured from)"""
    lines, files = [], (sorted(f for f in os.listdir(LANDER_DIR) if f.startswith('engine_autoland')) if LANDER_DIR is not None and os.path.isdir(LANDER_DIR) else [])
    for name in files:
        try:
            with open(os.path.join(LANDER_DIR, name), encoding='utf-8', errors='replace') as f:
                lines += f.read().splitlines()
        except OSError:
            pass
    return lines


# SEAT-SCORECARD (MODEL-SCORES part e, engine 12-04, row t_261204135639d7d705): the fail rate, the improved/degraded trend and the
# cost per landed row that tools/agent_scorecard.py and tools/seat_scorecard.py kept, read from the records that are current.
# Those two read files that stopped: studies/out/*.jsonl on 10-09 (the old lane agents), and one seat-scorecard.json on 11-26 for
# four Claude seats whose board read failed. The lander's own record names every LANDED and FIX per seat with its time (11-23 on);
# tools/burn_per_row.py writes each seat's tokens per landed row daily. A field that cannot be read is None and says why.
LAND_EVENTS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'records', 'land_events.jsonl')
BURN_PER_ROW = os.path.join(HOME, 'B4L', 'jobs', 'burn-per-row.json')
BURN_STALE_S = 36 * 3600            # burn_per_row's state is written daily: older than this its figure is not today's
TREND_Z = 1.96                      # the z agent_score's Wilson bound uses: improved or degraded only when luck is unlikely


def src_land_events(path=None):
    """[(epoch, 'LANDED' | 'FIX', agent)] from the lander's own record (a bad line, another kind, a line with no agent: skipped)"""
    out = []
    try:
        with open(path or LAND_EVENTS, encoding='utf-8', errors='replace') as f:
            for ln in f:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                if not isinstance(d, dict) or d.get('kind') not in ('LANDED', 'FIX'):
                    continue
                who, t = d.get('agent'), _utc_s(d.get('at'))
                if isinstance(who, str) and who and t:
                    out.append((t, d['kind'], who))
    except OSError:
        return []
    return out


def src_burn_per_row(path=None):
    """burn_per_row's daily state: {} when unread or not an object"""
    try:
        with open(path or BURN_PER_ROW, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return {}
    return d if isinstance(d, dict) else {}


def _fix_land(events, seat, lo, hi):
    """(fix, landed) lines of one seat in (lo, hi]"""
    f = n = 0
    for t, kind, who in events:
        if who == seat and lo < t <= hi:
            if kind == 'FIX':
                f += 1
            else:
                n += 1
    return f, n


def _burn_cost(seat, burn, now):
    """(tokens per landed row or None, its basis in words) from burn_per_row's state"""
    seats = burn.get('seats') if isinstance(burn, dict) else None
    if not isinstance(seats, list):
        return None, 'burn-per-row.json not read'
    at = _utc_s(burn.get('at'))
    if not at or now - at > BURN_STALE_S:
        return None, 'burn-per-row.json is %s old, not today\'s figure' % ('more than %d h' % (BURN_STALE_S // 3600) if at else 'of no readable age')
    row = next((r for r in seats if isinstance(r, dict) and r.get('seat') == seat), None)
    if row is None:
        return None, 'no row for this seat in burn-per-row.json'
    v = row.get('tokens_per_landed')
    if v is None:
        return None, str(row.get('note') or 'burn-per-row.json has no figure for this seat')[:160]
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 < v < float('inf'):
        return None, 'burn-per-row.json gives an unusable figure for this seat'
    return int(round(v)), '%d tokens per landed row (%s landed in 7 d; %s)' % (round(v), row.get('landed', '?'), str(row.get('note') or 'burn-per-row.json')[:100])


def seat_scorecard(seat, events, burn, now, days=None):
    """{fail_rate, fail_from, trend, trend_from, cost_per_landed_row, cost_from} of one seat (pure).
    fail_rate: FIX / (FIX + LANDED) of the seat's lines in the last `days` days; None under SCORE_MIN_N judged rows (a guess is
    worse than none). trend: that rate against the `days` before it by a two-proportion z (TREND_Z): 'improved' when it fell,
    'degraded' when it rose, 'same' inside chance; None while either window is under SCORE_MIN_N rows. cost: burn_per_row's tokens
    per landed row for the seat, None with its word where the seat has no usage log."""
    days = SCORE_DAYS if days is None else days  # defined below this block: read at call time
    span = days * 86400
    f1, l1 = _fix_land(events, seat, now - span, now)
    f0, l0 = _fix_land(events, seat, now - 2 * span, now - span)
    n1, n0 = f1 + l1, f0 + l0
    out = {}
    if not n1:
        out['fail_rate'], out['fail_from'] = None, 'no landing or FIX of this seat in the lander record (%d d)' % days
    elif n1 < SCORE_MIN_N:
        out['fail_rate'] = None
        out['fail_from'] = '%d of %d rows the lander judged came back as FIX (%d d) - under %d, no rate yet' % (f1, n1, days, SCORE_MIN_N)
    else:
        out['fail_rate'] = round(f1 / n1, 3)
        out['fail_from'] = '%d of %d rows the lander judged came back as FIX (%d d)' % (f1, n1, days)
    if n1 < SCORE_MIN_N or n0 < SCORE_MIN_N:
        out['trend'] = None
        out['trend_from'] = ('this week has %d judged rows' % n1 if n1 < SCORE_MIN_N else 'the week before has %d judged rows' % n0) + \
                            ' (under %d): no trend yet' % SCORE_MIN_N
    else:
        p1, p0, p = f1 / n1, f0 / n0, (f1 + f0) / (n1 + n0)
        se = (p * (1 - p) * (1.0 / n1 + 1.0 / n0)) ** 0.5
        z = (p1 - p0) / se if se else 0.0
        out['trend'] = 'degraded' if z >= TREND_Z else 'improved' if z <= -TREND_Z else 'same'
        out['trend_from'] = 'FIX rate %d%% (%d of %d) in the last %d d vs %d%% (%d of %d) in the %d d before: z %+.1f' % (
            round(100 * p1), f1, n1, days, round(100 * p0), f0, n0, days, z)
    out['cost_per_landed_row'], out['cost_from'] = _burn_cost(seat, burn, now)
    return out


def branch_agent(branch):
    pre = str(branch or '').split('/')[0]
    return BRANCH_AGENT.get(pre, pre)


def seen_lines(seen):
    """the engine lander's seen map {branch@sha: merge sha | 'FIX: why' | other} as READY/LANDED/FIX lines (the logs
    keep 5 runs only; this map keeps every branch the lander took). Elsewhere / superseded / unfetchable: skipped."""
    out = []
    for k, v in ((seen or {}).get('landed') or {}).items():
        if '@' not in k:
            continue
        br, sha = k.rsplit('@', 1)
        v = str(v)
        if re.fullmatch(r'[0-9a-f]{8,40}', v):
            out += ['00:00:00Z READY %s %s from %s (row -)' % (br, sha, branch_agent(br)),
                    '00:00:00Z LANDED %s %s as %s' % (br, sha, v)]
        elif v.startswith('FIX'):
            out += ['00:00:00Z READY %s %s from %s (row -)' % (br, sha, branch_agent(br)),
                    '00:00:00Z FIX %s %s: %s' % (br, sha, v[4:].strip()[:80])]
    return out


def site_lines(raw, rows_by_id=None):
    """site_land.py's log ('site_land: trying B S (row R)', 'FIX  R S: why', 'LANDED n on base: B1, B2') as the same
    READY/LANDED/FIX lines. The sender is the row's assignee, else the branch prefix (siteb -> site)."""
    rows_by_id = rows_by_id or {}
    tried, by_row, out = {}, {}, []
    for ln in raw or []:
        m = SITE_TRY_RE.search(ln)
        if m:
            br, sha, rid = m.groups()
            who = (rows_by_id.get(rid) or {}).get('assignee') or branch_agent(br)
            tried[br], by_row[rid] = sha, (br, sha)
            out.append('00:00:00Z READY %s %s from %s (row %s)' % (br, sha, who, rid))
            continue
        m = SITE_FIX_RE.search(ln)
        if m and m.group(1) in by_row:
            br, sha = by_row[m.group(1)]
            out.append('00:00:00Z FIX %s %s: site_land' % (br, sha))
            continue
        m = SITE_LANDED_RE.search(ln)
        if m:
            for br in [b.strip() for b in m.group(2).split(',')]:
                if br in tried:
                    out.append('00:00:00Z LANDED %s %s as site' % (br, tried[br]))
    return out


def src_site_lander():
    lines = []
    files = sorted(f for f in os.listdir(LANDER_DIR) if f.startswith('site_land.log')) if os.path.isdir(LANDER_DIR) else []
    for name in files:
        try:
            with open(os.path.join(LANDER_DIR, name), encoding='utf-8', errors='replace') as f:
                lines += f.read().splitlines()
        except OSError:
            pass
    return lines


def src_seen():
    with open(SEEN, encoding='utf-8') as f:
        return json.load(f)


def skill_dirs(name, harness=''):
    """the folders the agent's harness really loads (site 11-15 B1: all 30 agents showed the same 42 skills).
    SEAT-ROLES: a seat is asked of seat_roster (its role) as well as by the old tuples, so a star-named seat whose
    agent_ctl line carries no harness yet - an app session - still finds its skills; the tuples stay as the fallback
    when no roster can be loaded.
    HARNESS-KIT-2 (site 12-05 review, A8): a Claude Code seat reads its profile's skills AND its project's .claude/skills
    (engine_helper2's profile is ~/.claude-helper2, A2); a desktop-app seat (site2, engine_standin) ~/.claude; forge (dsh) its
    preset's ~/.dsh/forge-skills (~/.dsh/.agent-presets/forge/agent.cordis.yml skill-filesystem customSkillDirs, no default
    roots); free_engine (loop) its own Claude config folder (run.py: CLAUDE_CONFIG_DIR = claude_cfg, cwd workspace)."""
    n, h = str(name or ''), str(harness or '')
    proj = [os.path.join(HOME, *CLAUDE_PROJECTS[n], '.claude', 'skills')] if n in CLAUDE_PROJECTS else []
    if h == 'desktop' or n in DESKTOP_SEATS:
        return [os.path.join(HOME, '.claude', 'skills')] + proj
    if n in CLAUDE_PROFILES:
        return [os.path.join(HOME, CLAUDE_PROFILES[n], 'skills')] + proj
    if n in ('engine_helper3', 'engine_helper4', 'fable'):
        return [os.path.join(HOME, 'B4L', 'agents', n, '.claude', 'skills')]
    if h == 'codex':                                    # HARNESS-KIT (site 12-05): Codex reads its own skills folder
        return [os.path.join(os.environ.get('CODEX_HOME') or os.path.join(HOME, '.codex'), 'skills')]
    if h == 'dsh' or n == 'forge':
        return [os.path.join(HOME, '.dsh', 'forge-skills')]
    if h == 'loop' or n == 'free_engine':
        if not n:                                       # no name: both folders are per-seat, a collapsed agents/ path is no seat's
            return []
        return [os.path.join(HOME, 'B4L', 'agents', n, 'claude_cfg', 'skills'),
                os.path.join(HOME, 'B4L', 'agents', n, 'workspace', '.claude', 'skills')]
    r = roster_role(n)                                  # SEAT-ROSTER: orion is free-oc though no tuple names it
    if r in ('free-oc', 'helper-oc') or n in OPENCODE or h == 'opencode':
        return [os.path.join(HOME, '.claude', 'skills'), os.path.join(HOME, '.agents', 'skills')]
    if r == 'free-hermes' or n in HERMES or h == 'hermes':
        dirs = [os.path.join(HOME, '.hermes', 'skills')]
        if n:                                           # the per-profile folder needs a profile name
            dirs.append(os.path.join(LOCALAPPDATA, 'hermes', 'profiles', n, 'skills'))
        return dirs
    return []


def skills_of(name, harness=''):
    return skills_of_dirs(skill_dirs(name, harness))


def skills_of_dirs(dirs):
    """names in the agent's own folders; a dead symlink (isdir is False through it) counts as missing"""
    names = set()
    for d in dirs:
        if os.path.isdir(d):
            names |= {x for x in os.listdir(d) if not x.startswith('.') and os.path.isdir(os.path.join(d, x))}
    return sorted(names)


def src_skills():
    """names only: the shared skill folders (the old one list; build reads skills_of per agent)"""
    names = set()
    for d in SKILL_DIRS:
        if os.path.isdir(d):
            names |= {n for n in os.listdir(d) if os.path.isdir(os.path.join(d, n))}
    return sorted(names)


# ---- the record -------------------------------------------------------------------------------------------------
def lander_record(lines, rows_by_id=None, days=7):
    """{agent: {ready, held, fix, families: {family: [held, ready]}}} from the lander's own lines. A FIX on the same
    branch+sha is NOT held: the agent's push was refused for something it had to fix (engine 11-15, the plant)."""
    rows_by_id = rows_by_id or {}
    ready, landed, fixed = {}, {}, set()
    for ln in lines or []:
        m = READY_RE.search(ln)                          # sha[:8]: the seen map keeps some shas at 8
        if m:
            k = (m.group(2), m.group(3)[:8])            # ROUTE-PASS-SLOW 12-09: the row id is read HERE, once,
            if k not in ready:                          # not by re-scanning every line below for each ready row
                ready[k] = (m.group(4), '' if '(row -)' in ln else m.group(5))
            elif not ready[k][1] and '(row -)' not in ln:      # a later line may carry the id the first one lacked
                ready[k] = (ready[k][0], m.group(5))
            continue
        m = LANDED_RE.search(ln)
        if m:
            landed[(m.group(2), m.group(3)[:8])] = True
            continue
        m = FIX_RE.search(ln)
        if m:
            fixed.add((m.group(2), m.group(3)[:8]))
    out = {}
    for (branch, sha), (agent, rid) in ready.items():
        o = out.setdefault(agent, {'ready': 0, 'held': 0, 'fix': 0, 'families': {}})
        fam = family((rows_by_id.get(rid) or {}).get('title') or '')
        rw = rows_by_id.get(rid) or {}
        area = str(rw.get('area') or rw.get('kind') or '-')       # EXPERTISE: the row's area (research, visual, ...)
        o['ready'] += 1
        f = o['families'].setdefault(fam or '-', [0, 0])
        f[1] += 1
        ar = o.setdefault('areas', {}).setdefault(area, [0, 0])
        ar[1] += 1
        if (branch, sha) in fixed:
            o['fix'] += 1
        elif (branch, sha) in landed:
            o['held'] += 1
            f[0] += 1
            ar[0] += 1
    return out


# EXPERTISE (engine 11-23; the admin: "you need to start our own scoring system ... or expened the tool we use right now
# that will know how to rate those agents on experty as well"). The table knew each agent's top row FAMILIES (a title
# word, too narrow to carry to a new kind of row); expertise is per AREA (the board's own field: research, visual,
# plumbing, review, ...), scored by the Wilson lower bound of its landed-first-try share there, so 1 of 1 never outranks
# 9 of 10. An area needs EXPERT_MIN pushes to count.
EXPERT_MIN = 3


def wilson_low(k, n, z=1.96):
    """the Wilson score interval's lower bound of k successes in n (0 when n is 0)"""
    if n <= 0:
        return 0.0
    p = k / float(n)
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * ((p * (1 - p) + z * z / (4 * n)) / n) ** 0.5
    return max(0.0, (c - r) / d)


SCORE_MIN_N = 5                 # AGENT-SCORE: outcomes under this give no score yet (a guess is worse than none)
SCORE_DAYS = 7
JUDGED_LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'lm_aim_judged.jsonl')


NOTHING_WHY = 'the answer says the source has nothing on the question'     # lead_mastery.aim_judge's words (a test pins them)


def answer_record(judged, by_id, now, days=SCORE_DAYS):
    """{seat: (credited, judged)} of the study answers the quote judge read in `days`, each joined to the seat that answered
    its card through the board (pure): the phones' own record, since a phone pushes no code. An answer of 'nothing here' is
    left out (engine 12-08, row t_261208050149efac68): the card invites it, so it is neither a win nor a loss."""
    import calendar
    k, n = {}, {}
    for d in judged or []:
        try:
            t = calendar.timegm(time.strptime(str(d.get('at'))[:19], '%Y-%m-%dT%H:%M:%S'))
        except ValueError:
            continue
        if now - t > days * 86400:
            continue
        who = str((by_id.get(d.get('card')) or {}).get('assignee') or '')
        if not who:
            continue
        counts = NOTHING_WHY not in (d.get('why') or [])
        n[who] = n.get(who, 0) + int(counts)
        k[who] = k.get(who, 0) + int(counts and bool(d.get('credited')))
    return {w: (k.get(w, 0), n[w]) for w in n}


def agent_score(name, held, pushed, answers):
    """AGENT-SCORE (engine 12-01, the admin 11-30: "the phones show the info of the agents but missing there score ... in live
    on team i dont see you count the phones agents score"): the team table's Score showed the hub's ROUTING TIER (rating: the
    highest D a seat may take - 4 for every free seat), never a measured score. A measured one: 10 x the Wilson lower bound of
    the agent's own success rate - a phone's study answers credited by the quote judge, a coder's pushed rows held. -> (score
    or None, its basis in words)"""
    if name in (answers or {}):
        k, n = answers[name]
        basis = '%d of %d study answers credited by the quote judge (%d d; NONE not counted)' % (k, n, SCORE_DAYS)
    else:
        k, n = int(held or 0), int(pushed or 0)
        basis = '%d of %d pushed rows held' % (k, n)
    if n < SCORE_MIN_N:
        return None, basis + ' - under %d, no score yet' % SCORE_MIN_N
    return round(10 * wilson_low(k, n), 1), basis


def src_judged(path=None):
    """the quote judge's newest lines (lm_aim_judged.jsonl), parsed; [] unread"""
    out = []
    try:
        with open(path or JUDGED_LOG, encoding='utf-8') as f:
            for ln in f.read().split('\n')[-20000:]:
                try:
                    out.append(json.loads(ln))
                except ValueError:
                    continue
    except OSError:
        return []
    return out


def retried(rows):
    """the ids of the rows a later row of `rows` retried (retry_of): pushed, not held"""
    by_id = {t.get('id') for t in rows or []}
    return {t['retry_of'] for t in rows or [] if t.get('retry_of') and t.get('retry_of') in by_id}


def board_areas(rows, now=None, days=30, since=None, until=None, failed=None, extra_days=None):
    """EXPERTISE-FROM-BOARD (engine 11-23 03:4xZ, measured): the lander's lines carry a row id on 8 of 2,244 READY lines,
    so a per-area record from them was blind (and the family specialty with it). The board holds every finished row with
    its area, difficulty and doer. {agent: {area: [held, pushed, hardest]}} over `days`: a done row is held by its doer;
    a row its doer had CLAIMED that ended void, or that a later row retried (retry_of), is pushed and not held.
    EXPERTISE-30D: since/until (unix) count the rows closed in [since, until) instead (one frozen day, or the live part
    after the frozen days); `failed` is the retried set when the caller already holds it (retried(rows)); a row closed on
    one of `extra_days` (UTC day numbers: the record's missing days, counted from what the board read holds) counts too."""
    cut = since
    if cut is None:
        if not math.isfinite(days) or days < 0:
            raise ValueError('days must be finite and non-negative')
        cut = (now or time.time()) - days * 86400
    if failed is None:
        failed = retried(rows)
    out = {}
    for t in rows or []:
        st = t.get('status')
        if st not in ('done', 'void'):
            continue
        when = iso_s(t.get('done_at') or t.get('updated_at'))
        if not isinstance(when, (int, float)) or not when:
            continue
        if (when < cut or (until is not None and when >= until)) and not (extra_days and day_of(when) in extra_days):
            continue
        claim = t.get('claim') or {}
        # VOID-CHARGE (engine 11-29, the FREE-FIX yield study): the hub clears `claim` when a row closes (the board copy of
        # 11-29 03:49Z: 374 of 374 void rows carry none, 62 keep their last claimer as assignee with its claimed_at), so a
        # claimed void was never charged and every seat's code expertise read 'held N of N'. 34 of 42 FREE-FIX routes went
        # to the three seats with the most done rows; they held 27 cards 22 h and posted no READY. A void row's claimer
        # is its assignee when it carries a claimed_at; a void nobody claimed still counts for nobody. A void whose row
        # carries the seat's own READY (ready.ok) is the lead's or the lander's call after the seat delivered, never the
        # seat's failure: it counts for nobody (the verifier of 48b6c7bf). A brief-fault void (engine's "mis-keyed" voids)
        # is still charged: no row field tells it apart.
        rdy = t.get('ready') if isinstance(t.get('ready'), dict) else {}
        who = claim.get('by') or (t.get('assignee') if st == 'done' or t.get('claimed_at') else None)
        # VOID-READY-OWNER (the verifier of 198f24db): the READY exemption was skipped when the hub kept claim.by, and any
        # seat's READY exempted the claimer. A void is the seat's own delivered work - counted for nobody - only when the
        # READY is ITS branch ('<seat>/...'); a READY with no branch keeps the old reading (the seat's)
        if st != 'done' and who and rdy.get('ok'):
            rb = str(rdy.get('branch') or '')
            if rb and rb.split('/', 1)[0] == who:
                who = None
        if not who:
            continue
        area = str(t.get('area') or t.get('kind') or '-')
        a = out.setdefault(str(who), {}).setdefault(area, [0, 0, 0])
        a[1] += 1
        if st == 'done' and t.get('id') not in failed:
            a[0] += 1
            try:
                a[2] = max(a[2], int(t.get('difficulty') or 0))
            except (TypeError, ValueError):
                pass
    return out


def expertise(areas, top=5):
    """[{area, held, pushed, score[, hardest]}] best first, areas with at least EXPERT_MIN pushes"""
    out = [dict({'area': a, 'held': v[0], 'pushed': v[1], 'score': round(wilson_low(v[0], v[1]), 3)},
                **({'hardest': v[2]} if len(v) > 2 else {}))
           for a, v in (areas or {}).items() if a != '-' and v[1] >= EXPERT_MIN]
    out.sort(key=lambda x: (-wilson_low(x['held'], x['pushed']), -x['pushed'], x['area']))
    return out[:top]


# EXPERTISE-30D (engine 11-28; the review of BOARD-SMALL ae257a22, reproduced by a skeptic): board_areas reads 30 days, but
# the board copy keeps a closed row only 7 days after its done_at (board_snapshot.KEEP_CLOSED_S) and the hub fallback reads
# the done rows of the last BOARD_DONE_S, so every row done 7-30 days ago fell out of the record: a seat with 4 'code' rows
# done 8-20 days ago lost its code expertise, and with it the router's EXPERTISE tier and the Map's numbers. The table now
# keeps its own per-day record (AREAS_PATH), the way quick_triage keeps its landed ledger:
# - a UTC day whose START is more than AREAS_LIVE_DAYS old is frozen ONCE - board_areas over the rows closed that day -
#   while the board copy still holds it whole (its start inside AREAS_COVER_S, and the read holds a closed row older than
#   it). Waiting 6 days lets a day's rows settle first; a retry filed after its day froze is not seen (retries come within
#   hours). A day already in the file is never frozen again;
# - a day older than AREAS_DAYS leaves the file;
# - the record = the frozen days summed (held and pushed added, hardest the max) + board_areas over the rows closed after
#   the newest frozen-eligible day (the live part, 5-6 days) and on any day not frozen yet, so no row is counted twice, no
#   hour is missed, and the record never holds less than the board read alone (measured on the live copy 11-28: the
#   7-day read 41,735 pushed; frozen + live without the missing days 38,432, the copy's far-end 11-21 left out);
# - a day no build froze (the record's first run, or the laptop off past a day's 23-h window) is filled by ONE detached
#   seed from the hub (seed_areas: the done rows back to the oldest missing day, a few fields each), at most every
#   SEED_WARM_S. Measured 11-28 on the hub: 70,797 rows, the whole board 72 pages in 49.9 s - one read the size of the old
#   whole-board copy's rebuild, once, instead of 24 days of a blind record while it fills day by day.
#   The fix round (the adversarial verifier on the real hub, 11-28): site's hub change of that day lists a done row only
#   while its done_at is under 7 days old (archived=1 the archive, archived=all both), so the seed got 7 days and froze 23
#   days EMPTY and the 24th with a third of its rows, while areas_record said missing=0. The seed reads archived=all, and a
#   day freezes only when the read reached back past its start (seed_reach); every other day stays missing, by name.
#   Measured on the real hub into a scratch record (11-28 15:53Z): archived=all from 10-28, 70 pages, 68,723 rows in 514 s
#   (the default list 42,173 done rows, archived=1 27,691), reached 10-28T00:01:58Z: 25 days frozen, 0 missing, and its
#   11-22 equals the board copy's count of that day cell for cell (9,360 pushed). The try before it lost the hub's DNS at
#   page 15 (195 s): it froze nothing and seed_error named the failure.
AREAS_PATH = os.path.join(HOME, 'B4L', 'agents', 'engine', 'agent_table_areas.json')
AREAS_SCHEMA = 1
AREAS_DAYS = 30                     # board_areas' 30 days: a day older than this leaves the record
AREAS_LIVE_DAYS = 6                 # a day whose start is older than this is frozen; the rows after it are read live
AREAS_COVER_S = 7 * 86400 - 3600    # a day is frozen from the board read only when its start is inside this: within
#                                     board_snapshot.KEEP_CLOSED_S (7 d) and BOARD_DONE_S (7 d 1 h), so it is whole there
SEED_WARM_S = 6 * 3600              # a seed started this recently still runs (or failed): no second one
SEED_MAX_S = 1800                   # a seed's hub walk stops here and freezes nothing (a partial read proves no day whole)
SEED_REACH_S = 86400                # the seed reads from this long before its oldest missing day, so the read can reach
#                                     past that day's start and prove it whole (measured 11-28: 57 done rows on 10-28)


def areas_file():
    """the record's file; B4L_AGENT_TABLE_AREAS names another (a test's temp path) or 'off' (the old 30-day board read)"""
    p = os.environ.get('B4L_AGENT_TABLE_AREAS') or AREAS_PATH
    return None if p == 'off' else p


def day_of(ts):
    return int(ts // 86400)


def day_key(d):
    return time.strftime('%Y-%m-%d', time.gmtime(d * 86400))


def key_day(k):
    try:
        return calendar.timegm(time.strptime(str(k), '%Y-%m-%d')) // 86400
    except (TypeError, ValueError):
        return None


def areas_window(now):
    """(lo, edge), UTC day numbers: the record holds the frozen days lo..edge-1 and reads the board live from day edge"""
    return day_of(now - AREAS_DAYS * 86400), day_of(now - AREAS_LIVE_DAYS * 86400) + 1


def read_areas(path):
    """the record's document: {} when the file is missing, corrupt or of another schema (it is rebuilt); an OSError when
    the file is there but cannot be read now (a writer's replace on Windows): the caller must not write over it"""
    if not os.path.exists(path):
        return {}
    with open(path, encoding='utf-8') as f:
        raw = f.read()
    try:
        doc = json.loads(raw)
    except ValueError:
        return {}
    if not isinstance(doc, dict) or doc.get('schema') != AREAS_SCHEMA or not isinstance(doc.get('days'), dict):
        return {}
    return doc


def load_areas(path):
    """read_areas for a reader that only looks: {} when it cannot be read"""
    try:
        return read_areas(path)
    except OSError:
        return {}


def save_areas(path, new_days, now, **marks):
    """merge into the file as it is NOW (a build or the seed may have written since this one read it): a day it holds is
    never replaced (frozen once), a day older than AREAS_DAYS leaves, `marks` are set; an atomic write -> the doc written.
    A file that is there but cannot be read raises OSError and is not written over."""
    doc = read_areas(path) or {'schema': AREAS_SCHEMA, 'days': {}}
    days = dict(doc['days'])
    for k, v in (new_days or {}).items():
        days.setdefault(k, v)
    lo = areas_window(now)[0]
    doc['days'] = {k: v for k, v in days.items() if key_day(k) is not None and key_day(k) >= lo}
    doc.update(marks)
    doc['schema'] = AREAS_SCHEMA
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = '%s.%d.tmp' % (path, os.getpid())             # the table job and the route job may write in the same second
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(doc, f, sort_keys=True)
    _safe_replace(tmp, path)
    return doc


def add_areas(into, part):
    """into += part, both {agent: {area: [held, pushed, hardest]}}: held and pushed added, hardest the max -> into"""
    for who, areas in (part or {}).items():
        for area, v in (areas or {}).items():
            if not isinstance(v, (list, tuple)) or len(v) < 2:
                continue
            a = into.setdefault(str(who), {}).setdefault(str(area), [0, 0, 0])
            a[0] += int(v[0] or 0)
            a[1] += int(v[1] or 0)
            if len(v) > 2:
                a[2] = max(a[2], int(v[2] or 0))
    return into


def areas_freezable(rows, now, frozen):
    """the days this board read may freeze now: not in `frozen`, older than the live part, their start inside
    AREAS_COVER_S, and the read reached back past their start: a closed row UPDATED before it (seed_reach's proof; a row
    with no updated_at, a planted one, by its done_at). A read that came back without its closed rows, or cut short with a
    long-closed row touched today on its first page, proves no day whole."""
    lo, edge = areas_window(now)
    first = max(lo, -(-int(now - AREAS_COVER_S) // 86400))          # the first day whose start is inside the cover
    cand = [d for d in range(first, edge) if day_key(d) not in frozen]
    if not cand:
        return []
    starts = [_utc_s(t.get('updated_at')) or iso_s(t.get('done_at')) for t in rows or []
              if t.get('status') in ('done', 'void')]
    oldest = min([s for s in starts if s], default=0)
    return [d for d in cand if 0 < oldest < d * 86400]


def areas_record(rows, now=None, path=None, spawn=None, board_ok=True):
    """EXPERTISE-30D: (record, info). record = {agent: {area: [held, pushed, hardest]}} over AREAS_DAYS: the frozen days of
    the file at `path` plus board_areas over the rows closed from the live edge on; this read freezes the days it may
    (areas_freezable) unless the board read failed (board_ok False). spawn(path) starts the seed when a day is missing and
    no seed started within SEED_WARM_S. info: frozen / missing day counts, the days this read froze, the live edge."""
    now = time.time() if now is None else now
    lo, edge = areas_window(now)
    try:
        doc = read_areas(path) if path else {}
    except OSError as e:                                 # the file is there and locked now: the old read for this build
        return board_areas(rows, now), {'error': 'the record could not be read (%s): the board read alone'
                                        % (str(e)[:80] or e.__class__.__name__)}
    days = dict(doc.get('days') or {})
    froze = {}
    if path and board_ok and rows:
        cand = areas_freezable(rows, now, days)
        if cand:
            failed = retried(rows)
            for d in cand:
                froze[day_key(d)] = board_areas(rows, now, since=d * 86400, until=(d + 1) * 86400, failed=failed)
    pruned = any(key_day(k) is None or key_day(k) < lo for k in days)
    days.update(froze)
    miss = [d for d in range(lo, edge) if day_key(d) not in days]
    warm = now - float(doc.get('seeding') or 0) < SEED_WARM_S
    marks = {'seeding': now} if (path and spawn and miss and board_ok and not warm) else {}
    werr = ''
    if path and (froze or pruned or marks):
        try:
            days = save_areas(path, froze, now, **marks)['days']
        except OSError as e:           # a record that cannot be written costs a freeze again next build, never the table
            werr = 'the record could not be written (%s): this build counts its days unsaved' % (str(e)[:80] or e.__class__.__name__)
        miss = [d for d in range(lo, edge) if day_key(d) not in days]
    if marks:
        spawn(path)
    out = {}
    for k, v in days.items():
        d = key_day(k)
        if d is not None and lo <= d < edge:
            add_areas(out, v)
    # the live part, and a missing day counted from whatever the board read holds of it (part of a day at the copy's far
    # end, or nothing), so the record never holds less than the board read alone while a seed is owed
    add_areas(out, board_areas(rows, now, since=edge * 86400, extra_days=set(miss)))
    held = sorted(d for d in (key_day(k) for k in days) if d is not None and lo <= d < edge)
    info = {'frozen': len(held), 'proven_from': day_key(held[0]) if held else '',
            'missing': len(miss), 'oldest_missing': day_key(miss[0]) if miss else '', 'froze': sorted(froze),
            'live_from': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(edge * 86400)),
            'seeding': bool(miss) and (bool(marks) or warm)}
    if doc.get('seed_error'):
        info['seed_error'] = doc['seed_error']
    if werr:
        info['error'] = werr
    return out, info


def _slim(t):
    """the fields board_areas reads, nothing else (a seed holds ~70 pages of rows)"""
    s = {k: t[k] for k in ('id', 'status', 'done_at', 'updated_at', 'assignee', 'area', 'kind', 'difficulty',
                           'retry_of') if k in t}
    by = (t.get('claim') or {}).get('by') if isinstance(t.get('claim'), dict) else None
    if by:
        s['claim'] = {'by': by}
    return s


def seed_reach(rows):
    """the time a newest-first done read reached back to: its oldest updated_at (unix; None for a read with no readable
    time). The hub lists done rows newest first by updated_at and its `since` is on updated_at (measured 11-28: a row done
    11-16 and updated 11-25 is in since=11-20), and a row's updated_at is never before its done_at, so a complete read
    that reached back to R holds every row closed at or after R. Its oldest done_at proves nothing: a row done 16 days
    ago and touched yesterday comes in the first page (pure)."""
    ts = [_utc_s(t.get('updated_at')) for t in rows or [] if isinstance(t, dict)]
    return min([s for s in ts if s], default=None)


def seed_areas(path, now=None, hub=None, max_s=SEED_MAX_S):
    """EXPERTISE-30D's seed (main --seed-areas <path>, a detached child of the build): the hub's done rows - the archive
    with them (archived=all) - from a day before the oldest day the record is missing (the hub's `since`, newest first,
    stopped past it). A day is frozen only when the read proves it whole: the read reached back past the day's start
    (seed_reach strictly older), so a day with no row inside that window is a real empty day and a day outside it - the
    days a hub that dropped its archived rows never sent, or the first day whose rows begin mid-day - stays MISSING, with
    seed_error naming the reach. A walk that did not see every page, or ran past max_s, freezes nothing and notes why.
    -> {'seeded': days frozen, 'missing': days still missing, ...}"""
    now = time.time() if now is None else now
    lo, edge = areas_window(now)
    try:
        have = read_areas(path).get('days') or {}
    except OSError as e:
        return {'seeded': 0, 'error': 'the record could not be read: %s' % (str(e)[:80] or e.__class__.__name__)}
    miss = [d for d in range(lo, edge) if day_key(d) not in have]
    if not miss:
        return {'seeded': 0, 'missing': 0}
    since = miss[0] * 86400 - SEED_REACH_S              # read past the oldest missing day's start, to prove it whole
    t0, late, fl, err, rows = time.time(), [], {}, '', []
    in_window = done_window_stop(since)

    def stop(page):
        if time.time() - t0 > max_s:
            late.append(1)
            return True
        return in_window(page)
    try:
        rows = task_pages(hub or _hub(), 'status=done&archived=all&limit=1000&since='
                          + time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(since)),
                          stop=stop, flags=fl, keep=_slim, tries=2, timeout=60)
    except Exception as e:                               # noqa: BLE001
        err = 'hub read failed: %s' % (str(e)[:120] or e.__class__.__name__)
    if not err and late:
        err = 'the walk passed %d s at %d rows' % (max_s, len(rows))
    elif not err and not fl.get('complete'):
        err = 'the hub promised more pages and gave no cursor at %d rows' % len(rows)
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))
    if err:
        try:
            save_areas(path, {}, now, seed_error='%s %s' % (stamp, err))
        except OSError:
            pass
        return {'seeded': 0, 'missing': len(miss), 'error': err}
    reach = seed_reach(rows)
    proven = [d for d in miss if reach is not None and reach < d * 86400]
    short = [d for d in miss if d not in proven]
    failed, want, by_day = retried(rows), set(proven), {}
    for t in rows:
        w = iso_s(t.get('done_at') or t.get('updated_at'))
        if w and day_of(w) in want:
            by_day.setdefault(day_of(w), []).append(t)
    new = {day_key(d): board_areas(by_day.get(d) or [], now, since=d * 86400, until=(d + 1) * 86400, failed=failed)
           for d in proven}
    rtxt = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(reach)) if reach else 'no row'
    serr = ('%s the read reached back to %s only (%d rows, archived=all): %d days not proven, %s..%s, left missing'
            % (stamp, rtxt, len(rows), len(short), day_key(short[0]), day_key(short[-1]))) if short else ''
    out = {'seeded': len(new), 'missing': len(short), 'rows': len(rows), 'reach': rtxt,
           'proven_from': day_key(proven[0]) if proven else ''}
    try:
        save_areas(path, new, now, seed_error=serr,
                   seeded={'at': stamp, 'days': len(new), 'rows': len(rows), 's': round(time.time() - t0, 1),
                           'reach': rtxt, 'missing': len(short)})
    except OSError as e:                                 # the next build's spawn (after SEED_WARM_S) tries again
        return {'seeded': 0, 'missing': len(miss), 'error': 'the record could not be written: %s' % str(e)[:80]}
    if serr:
        out['seed_error'] = serr
    return out


def _spawn_seed(path):
    """the detached seed (main --seed-areas <path>), idle priority, no window (Rule 2.8)"""
    try:
        subprocess.Popen([sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), '--seed-areas', path],
                         creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0) | getattr(subprocess, 'IDLE_PRIORITY_CLASS', 0),
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        pass


HERMES_PROFILES = os.path.join(os.path.expanduser('~'), 'AppData', 'Local', 'hermes', 'profiles')
OPENCODE_HOMES = os.path.join(os.path.expanduser('~'), 'B4L_OpenCode')


SETUP_FILES = {'hermes': ('hermes',), 'opencode': ('opencode',), '': ('hermes', 'opencode')}
# SEAT-SETUP-5 (row t_261204230800db3c35, site 96521 12-04): the other harnesses' own config files - names only, never a key
_H = os.path.expanduser('~')
# HARNESS-KIT-2 (site 12-05 review, A2): each Claude Code CLI seat's own profile folder - ONE table for the kit, the skills and
# other_setup. engine_helper2's is its own login folder ~/.claude-helper2 (agent_ctl.py HELPER-LOGINS :155-160, CLAUDE_HOME :1354);
# site2 is a desktop-app seat (~/.claude, agent_ctl.py :217), never a profile of site's
CLAUDE_PROFILES = {'engine': '.claude-engine', 'engine_helper': '.claude-helper', 'engine_helper2': '.claude-helper2', 'site': '.claude-site'}
# A1/A3: the folder each Claude seat works in (agent_ctl.CLAUDE_CWD :1356; the desktop seats' profile lines :213, :217) - Claude Code
# applies that folder's .claude.json project entry, its .mcp.json and its .claude/settings.json + .claude/settings.local.json
CLAUDE_PROJECTS = {'site': ('Desktop', 'Bull4Life platform'), 'engine': ('Desktop', 'bull4life_engine_v9'),
                   'engine_helper': ('B4L_Lanes_shared',), 'engine_helper2': ('B4L', 'agents', 'engine_helper2'),
                   'site2': ('Desktop', 'Bull4Life platform'), 'engine_standin': ('Desktop', 'B4L-standins', 'engine-standin')}
DESKTOP_SEATS = ('site2', 'engine_standin')          # the Claude desktop app's Code tab: ~/.claude and ~/.claude.json
OTHER_SETUP_FILES = {
    'dsh': (os.path.join(_H, '.dsh', 'settings.yaml'), os.path.join(_H, '.dsh', 'profiles', 'b4l', 'cordis.patch.yml')),
    'agy': os.path.join(_H, 'B4L_CommandCenter', 'agy_agents.py'),
    'codex': os.path.join(os.environ.get('CODEX_HOME') or os.path.join(_H, '.codex'), 'config.toml'),
    'desktop': os.path.join(_H, '.claude', 'settings.json'),
    # AGENT-COLUMNS-SOURCE (site 12-05): each Claude Code seat's own profile folder (its settings.json's modelSettings)
    'claude': {n: os.path.join(_H, d) for n, d in CLAUDE_PROFILES.items()},
}
AGY_EFFORTS = ('low', 'medium', 'high')        # Antigravity's model id carries the thinking level: gemini-4-hydrogen-low


def other_setup(name, harness, files=None, model=''):
    """SEAT-SETUP-5: {model, effort, ...} of a dsh, agy, codex or desktop-app seat from its own config, {} when the file
    is not here (pure but for the files). dsh: settings.yaml's agent-default-model, and the b4l profile's agent preset
    (its 'forge' preset is the standard agent WITHOUT sub-agents, cordis.patch.yml's own words). agy: the seat's model in
    agy_agents.AGENTS (read as text, never imported). codex: config.toml's model and model_reasoning_effort. desktop:
    ~/.claude/settings.json - modelSettings[<the seat's model>].effortLevel, else effortLevel, else the app's default.
    claude (AGENT-COLUMNS-SOURCE): the same words from the seat's own profile; {} for a seat with no profile here."""
    f = files or OTHER_SETUP_FILES
    try:
        if harness == 'dsh':
            import yaml
            s = yaml.safe_load(open(f['dsh'][0], encoding='utf-8')) or {}
            out = {'model': (s.get('agent-default-model') or {}).get('model'), 'effort': 'default'}
            try:
                for blk in yaml.safe_load(open(f['dsh'][1], encoding='utf-8')) or []:
                    if isinstance(blk, dict) and blk.get('id') == 'agent-presets':
                        out['preset'] = str((blk.get('config') or {}).get('default') or '')
                        if out['preset'] == 'forge':
                            out['subagents'] = False
            except OSError:
                pass
            return out if out.get('model') else {}
        if harness == 'agy':
            m = re.search(r'["\']%s["\']\s*:\s*\(\s*["\']([^"\']+)["\']' % re.escape(name), open(f['agy'], encoding='utf-8').read())
            if not m:
                return {}
            mid = m.group(1)
            base, _, tail = mid.rpartition('-')
            return {'model': base, 'effort': tail} if base and tail in AGY_EFFORTS else {'model': mid, 'effort': 'default'}
        if harness == 'codex':
            import tomllib
            c = tomllib.load(open(f['codex'], 'rb'))
            return {'model': c.get('model'), 'effort': c.get('model_reasoning_effort') or 'default'} if c.get('model') else {}
        if harness in ('desktop', 'claude'):
            prof = (f.get('claude') or {}).get(name) if harness == 'claude' else None
            if harness == 'claude' and not prof:
                return {}
            c = json.load(open(os.path.join(prof, 'settings.json') if prof else f['desktop'], encoding='utf-8'))
            # SEAT-SETUP-5b (FIXES ca91d30f): a desktop session declares its own effort in its model line
            # ('claude-opus-5-5, effort max', site2 23:22Z); the app's per-session choice is not in settings.json
            said = re.match(r'\s*([^,]+?)\s*,\s*effort\s+(\w+)', str(model or ''))
            model = said.group(1) if said else model
            ms = (c.get('modelSettings') or {}).get(model or c.get('model')) or {}   # no session model: the settings' own model decides its effort
            return {'model': model or c.get('model') or None,
                    'effort': (said.group(2) if said else '') or ms.get('effortLevel') or c.get('effortLevel') or 'default'}
    except OSError:
        return {}
    except Exception:                                    # noqa: BLE001 - a broken file reads as such, never a crash
        return {'config': 'unreadable'}
    return {}


def seat_setup(name, harness='', hermes=HERMES_PROFILES, opencode=OPENCODE_HOMES, files=None, model=''):
    """SEAT-SETUP (engine 11-23): what the seat really runs, from its own config - model, effort, sub-agents - so the
    table shows the setup the admin asked about ('what agent and on what effort level'); {} for a seat with no config
    file here (Claude seats, phones). Names only: a key_cmd or key is never read into the table.
    SEAT-HARNESS (row t_261204185304244138, site's find 12-04): the seat's harness (agent_ctl) picks the file - a seat
    that moved from Hermes to OpenCode (router1-3) or runs as a loop (free_engine) kept its old Hermes profile, and the
    first-found read showed that dead setup. Any other named harness has no such file; an unknown harness keeps the old
    order."""
    order = SETUP_FILES.get(str(harness or ''), ())
    p = os.path.join(hermes, name, 'config.yaml')
    if 'hermes' in order and os.path.isfile(p):
        try:
            import yaml
            c = yaml.safe_load(open(p, encoding='utf-8')) or {}
        except Exception:                                    # noqa: BLE001
            return {'config': 'unreadable'}
        m = c.get('model') or {}
        ag = c.get('agent') or {}
        _del = c.get('delegation')
        return {'model': m.get('default'), 'effort': ag.get('reasoning_effort') or 'default',
                # AUDIT-FIX (phone review, t_261204173948d50600): a truthy NON-mapping delegation (true, a string)
                # crashed on .get; it reads as on, as the old bool() did; a mapping still honors enabled
                'subagents': bool(_del.get('enabled', True)) if isinstance(_del, dict) else bool(_del),
                'max_turns': ag.get('max_turns'), 'fallbacks': len(c.get('fallback_model') or [])}
    p = os.path.join(opencode, name, 'opencode.json')
    if 'opencode' in order and os.path.isfile(p):
        try:
            c = json.load(open(p, encoding='utf-8'))
        except Exception:                                    # noqa: BLE001
            return {'config': 'unreadable'}
        model = str(c.get('model') or '')
        return {'model': model.split('#')[0], 'effort': model.split('#')[1] if '#' in model else 'default',
                'subagents': (c.get('permission') or {}).get('task') == 'allow' and bool(c.get('agent')),
                'subagents_allowed': (c.get('permission') or {}).get('task') == 'allow'}
    if str(harness or '') in OTHER_SETUP_FILES:          # SEAT-SETUP-5
        return other_setup(name, str(harness), files, model)
    return {}


# HARNESS-KIT (site 12-05, the admin 15:1xZ: "the tables missing what agents can run - what skills, tools, plugins and what effort
# levels, those that agent/harness allow sub agents"; engine 97505: names only): what each seat's harness gives it, read from the
# harness's own config. NAMES ONLY - a tool, a denied tool, an MCP server, a plugin. Never an env, a header, an apiKey, a token, a
# url or a command's arguments: those files hold key values (.claude.json, Hermes config.yaml, opencode.json, Codex config.toml).
EFFORT_LEVELS = {'claude': ('low', 'medium', 'high', 'xhigh', 'max'), 'desktop': ('low', 'medium', 'high', 'xhigh', 'max'),
                 # A9 (site 12-05 review): Codex 0.153's effort strings run on to max and ultra; Hermes allows its
                 # hermes_constants.VALID_REASONING_EFFORTS (:1077)
                 'codex': ('minimal', 'low', 'medium', 'high', 'xhigh', 'max', 'ultra'),
                 'hermes': ('minimal', 'low', 'medium', 'high', 'xhigh', 'max', 'ultra'),
                 'opencode': ('low', 'medium', 'high', 'max'), 'agy': AGY_EFFORTS}
NO_SKILL_HARNESS = ('phone', 'agy', 'server')      # A8: these harnesses read no skill folder ('missing' says nothing there)
# NAMES-ONLY (site 12-05 review, A4 + the Suite review): a kit name is a FULLMATCH of a plain name - never a ':' (so never a url with a
# login, a git+https token, a postgres:// or file:/// address), one '/' only in an npm '@scope/pkg' - that does not look like a key
KIT_NAME_RE = re.compile(r'[A-Za-z0-9@][A-Za-z0-9_.@+-]{0,63}')
KIT_SCOPED_RE = re.compile(r'@[A-Za-z0-9][A-Za-z0-9_.+-]{0,62}/[A-Za-z0-9][A-Za-z0-9_.@+-]{0,62}')
KIT_KEYISH = re.compile(r'(?:^|[^A-Za-z0-9])(?:(?:sk|pk|rk)[-_]|gh[pos]_|glpat-|xox[abp][-_]|AKIA|AIza)'    # a known key prefix
                        r'|(?i:bearer)'
                        r'|[A-Za-z0-9_-]{6,}(?:\.[A-Za-z0-9_-]{6,}){2,}')                                  # a dot-split token (a JWT)
KIT_RUN = re.compile(r'[A-Za-z0-9+/=_-]{20,}')
KIT_WORD = re.compile(r'[A-Z]?[a-z0-9]*|[A-Z0-9]*')    # a word of a plain name: lower case, Capitalised or ALL CAPS
CLAUDE_ALL_MODES = ('bypassPermissions', 'auto')     # A7: Claude Code asks about no tool in these modes - every tool runs


def kit_keyish(s):
    """A4: a key's shape - a known key prefix (sk-, pk-, rk-, ghp_, gho_, ghs_, glpat-, xoxa-, xoxb-, xoxp-, AKIA, AIza), a dot-split
    token (3+ base64url segments of 6+), or a run of 20+ holding digits AND upper AND lower case that is not made of words
    (mcp__Spline__3d_generate_image is words). A plain long name (mcp__chrome-devtools__close_page) is no key."""
    if KIT_KEYISH.search(s):
        return True
    for run in KIT_RUN.findall(s):
        if (re.search('[0-9]', run) and re.search('[A-Z]', run) and re.search('[a-z]', run)
                and not all(KIT_WORD.fullmatch(w) for w in re.split('[_-]', run))):
            return True
    return False


def kit_names(xs):
    """names only, sorted, once: 'Bash(git:*)' is Bash, './plugins/x.js' is x.js; anything key-like or not a plain name is left out
    (NAMES-ONLY); one name given as a string is that name, never its letters"""
    out = set()
    for x in [xs] if isinstance(xs, str) else xs or []:
        s = str(x).strip().split('(')[0].strip()
        if ('/' in s or '\\' in s) and (s.startswith(('.', '/', '\\')) or ':' in s[:3]):
            s = s.replace('\\', '/').rsplit('/', 1)[-1]          # a plugin file path: its file name
        if (KIT_NAME_RE.fullmatch(s) or KIT_SCOPED_RE.fullmatch(s)) and not kit_keyish(s):
            out.add(s)
    return sorted(out)


def _keys(d):
    return list(d.keys()) if isinstance(d, dict) else []


def _str_list(v):
    """A3: a config list of names, or one written as a string ("['memory']", as 'hermes config set' saves it - Hermes's
    parse_config_string_list); a bare string is one name"""
    if isinstance(v, str):
        if not v.strip():
            return []                                   # a present-but-cleared "" is no names, not one blank name
        if v.strip().startswith('['):
            try:
                import ast
                p = ast.literal_eval(v.strip())
            except Exception:                            # noqa: BLE001 - not a list: one name, as Hermes reads it
                p = None
            if isinstance(p, list):
                return [str(x) for x in p]
        return [v]
    return [str(x) for x in v] if isinstance(v, (list, tuple, set)) else []


def _on(cfg):
    """A5: a server or plugin is on unless its 'enabled' says off - false or 0, or 'false', 'no', 'off', '0' (Hermes's
    mcp_server_enabled: absent, null or unreadable is on); OpenCode and Codex write a plain false"""
    v = cfg.get('enabled', True) if isinstance(cfg, dict) else True
    if v is None:
        return True
    if isinstance(v, (bool, int, float)):
        return bool(v)
    return str(v).strip().lower() not in ('false', '0', 'no', 'off')


def _mcp_on(block):
    """A5: the servers an MCP block turns on. OpenCode's nested 'servers' block (opencode_agents.py writes one for the browser and
    Context7 seats) gives its own servers - never a server called 'servers'"""
    out = []
    for k, v in block.items() if isinstance(block, dict) else []:
        if k == 'servers' and isinstance(v, dict) and not {'type', 'command', 'url'} & set(v):
            out += _mcp_on(v)
        elif _on(v):
            out.append(k)
    return out


def _json_file(p):
    """a JSON object from a file; {} when there is none (a broken one, or one that is no object, raises: the kit reads 'unreadable')"""
    if not p or not os.path.isfile(p):
        return {}
    with open(p, encoding='utf-8') as f:
        d = json.load(f)
    if d is not None and not isinstance(d, dict):
        raise ValueError('not a JSON object')
    return d or {}


def _claude_settings(paths):
    """A3: Claude Code's merge of its settings files, in order - the profile's settings.json, then the working folder's
    .claude/settings.json and .claude/settings.local.json: allow, deny and disabledMcpjsonServers add up, and the later file's
    defaultMode and enabledPlugins word wins"""
    out = {'allow': [], 'deny': [], 'mode': None, 'plugins': {}, 'mcpjson_off': []}
    for p in paths:
        s = _json_file(p)
        perm = s.get('permissions') if isinstance(s.get('permissions'), dict) else {}
        out['allow'] += _str_list(perm.get('allow'))
        out['deny'] += _str_list(perm.get('deny'))
        out['mode'] = perm.get('defaultMode') or out['mode']
        out['plugins'].update(s.get('enabledPlugins') if isinstance(s.get('enabledPlugins'), dict) else {})
        out['mcpjson_off'] += _str_list(s.get('disabledMcpjsonServers'))
    return out


def _claude_project(projects, folder):
    """A1: the .claude.json entry of the seat's own folder. Claude Code keys it by the folder with forward slashes; an older
    backslash key of the same folder is read only when that one is missing"""
    if not isinstance(projects, dict) or not folder:
        return {}
    want = os.path.normcase(os.path.normpath(folder))
    hits = sorted((k for k in projects if isinstance(k, str) and os.path.normcase(os.path.normpath(k)) == want),
                  key=lambda k: ('\\' in k, k))
    e = projects.get(hits[0]) if hits else None
    return e if isinstance(e, dict) else {}


def harness_kit(name, harness, home=None, hermes=HERMES_PROFILES, opencode=OPENCODE_HOMES, codex=None):
    """HARNESS-KIT: {'tools', 'tools_mode', 'denied', 'mcp', 'plugins'} - names - of the seat (its internal id) from its harness's
    own config, {'read': False} when there is no config here (agy, dsh, a phone, a seat on another machine). Pure but for the files.
    HARNESS-KIT-2 (site 12-05 review): a Claude seat's servers are the ones that apply in ITS folder (A1) and its settings are Claude
    Code's merge of the profile's and that folder's (A3); a server switched off is no server (A5); Codex plugins (A6).
    tools_mode (A7): 'all' = every tool the harness has but the denied ones (Claude in bypassPermissions or auto, where an allow
    list grants nothing more; Hermes with no platform_toolsets; OpenCode with no '*' switched off), 'list' = only the tools named
    (a Claude allow list in a mode that asks; Hermes platform_toolsets; OpenCode '*': false), 'unknown' otherwise (Codex: its
    config names only its extra tools)."""
    h = str(harness or '')
    home = home or _H
    try:
        if h in ('claude', 'desktop'):
            prof = os.path.join(home, '.claude') if h == 'desktop' else (
                os.path.join(home, CLAUDE_PROFILES[name]) if name in CLAUDE_PROFILES else None)
            if not prof or not os.path.isdir(prof):
                return {'read': False}
            proj = os.path.join(home, *CLAUDE_PROJECTS[name]) if name in CLAUDE_PROJECTS else None
            s = _claude_settings([os.path.join(prof, 'settings.json')] + ([os.path.join(proj, '.claude', 'settings.json'),
                                                                           os.path.join(proj, '.claude', 'settings.local.json')]
                                                                          if proj else []))
            c = _json_file(os.path.join(prof, '.claude.json') if h == 'claude' else os.path.join(home, '.claude.json'))
            pe = _claude_project(c.get('projects'), proj)
            off = set(_str_list(pe.get('disabledMcpServers')))                # A1: switched off in the seat's folder
            json_off = off | set(_str_list(pe.get('disabledMcpjsonServers'))) | set(s['mcpjson_off'])
            mj = _json_file(os.path.join(proj, '.mcp.json')) if proj else {}
            mcp = ([k for k in _keys(c.get('mcpServers')) + _keys(pe.get('mcpServers')) if k not in off]
                   + [k for k in _keys(mj.get('mcpServers')) if k not in json_off])
            tools = kit_names(s['allow'])
            return {'read': True, 'tools': tools,
                    'tools_mode': 'all' if s['mode'] in CLAUDE_ALL_MODES else ('list' if tools else 'unknown'),
                    'denied': kit_names(s['deny']), 'mcp': kit_names(mcp),
                    'plugins': kit_names([k for k, v in s['plugins'].items() if v])}
        if h == 'hermes':
            p = os.path.join(hermes, name, 'config.yaml')
            if not os.path.isfile(p):
                return {'read': False}
            import yaml
            with open(p, encoding='utf-8') as f:
                c = yaml.safe_load(f) or {}
            plug = c.get('plugins')
            pts = c.get('platform_toolsets')
            pt = pts if pts is not None else c.get('toolsets')
            tools = [x for v in pt.values() if isinstance(v, list) for x in v] if isinstance(pt, dict) else (pt if isinstance(pt, list) else [])
            ag = c.get('agent') if isinstance(c.get('agent'), dict) else {}
            ms = c.get('mcp_servers') if isinstance(c.get('mcp_servers'), dict) else {}
            return {'read': True, 'tools': kit_names(tools), 'tools_mode': 'list' if pt else 'all',
                    'denied': kit_names(_str_list(ag.get('disabled_toolsets'))),     # A3: Hermes suppresses agent.disabled_toolsets
                    'mcp': kit_names([k for k, v in ms.items() if _on(v)]),
                    'plugins': kit_names((plug.get('enabled') or []) if isinstance(plug, dict) else plug)}
        if h == 'opencode':
            p = os.path.join(opencode, name, 'opencode.json')
            if not os.path.isfile(p):
                return {'read': False}
            c = _json_file(p)
            tools = c.get('tools') if isinstance(c.get('tools'), dict) else {}
            perm = c.get('permission') if isinstance(c.get('permission'), dict) else {}
            plug = c.get('plugin') if isinstance(c.get('plugin'), list) else []
            return {'read': True, 'tools': kit_names([k for k, v in tools.items() if v is not False]),
                    'tools_mode': 'list' if tools.get('*') is False or perm.get('*') == 'deny' else 'all',
                    'denied': kit_names([k for k, v in tools.items() if v is False] + [k for k, v in perm.items() if v == 'deny']),
                    'mcp': kit_names(_mcp_on(c.get('mcp'))), 'plugins': kit_names(plug)}
        if h == 'codex':
            p = codex or OTHER_SETUP_FILES['codex']
            if not os.path.isfile(p):
                return {'read': False}
            import tomllib
            with open(p, 'rb') as f:
                c = tomllib.load(f)
            tools = c.get('tools') if isinstance(c.get('tools'), dict) else {}
            ms = c.get('mcp_servers') if isinstance(c.get('mcp_servers'), dict) else {}
            plug = c.get('plugins') if isinstance(c.get('plugins'), dict) else {}
            return {'read': True, 'tools': kit_names([k for k, v in tools.items() if v]), 'tools_mode': 'unknown',
                    'denied': kit_names([k for k, v in tools.items() if v is False]),
                    'mcp': kit_names([k for k, v in ms.items() if _on(v)]),
                    # A6: [plugins."name@marketplace"] enabled = true - the names of the enabled ones
                    'plugins': kit_names([k for k, v in plug.items() if _on(v if isinstance(v, dict) else {'enabled': v})])}
    except Exception:                                     # noqa: BLE001 - a broken file reads as such, never a crash
        return {'read': False, 'config': 'unreadable'}
    return {'read': False}


# AGENT-COLUMNS-SOURCE (site 12-05, row t_2612050108254e8b47): what the tables and charts say of a seat beside its score. The live page's
# publisher worked these out for itself (ADMIN-COLUMNS 12-04) and the app had none; they stand here once.
FREE_HARNESS = ('phone', 'loop')
LEAD_SEATS = ('site', 'engine')
MODE_FILE = os.path.join(_H, 'B4L_rules', 'mode.json')


def fleet_side(harness, price):
    """'free' for the free fleet (a seat on free models, price 0; the phones; the free loop), 'paid' for every other seat"""
    return 'free' if (price or 0) == 0 or str(harness or '') in FREE_HARNESS else 'paid'


def src_mode(path=MODE_FILE):
    """the fleet's mode word (normal or burn), or '' when the file cannot be read as one"""
    try:
        with open(path, encoding='utf-8') as f:
            return str(json.load(f).get('mode') or '')[:12]
    except (OSError, ValueError, AttributeError):
        return ''


def subagents_rule(name, harness, setup, price, mode):
    """{'may': True / False / None (not read), 'rule': words}: who may run sub-agents now, by the admin's rule of 12-04 - a lead by
    engine's rules, a paid Claude helper only in burn mode, a free seat all day, a phone never, any other seat by its setup"""
    st, burn = setup if isinstance(setup, dict) else {}, mode == 'burn'
    if harness == 'claude':
        if name in LEAD_SEATS:
            return {'may': burn, 'rule': 'a lead: Haiku or Sonnet by engine\'s rules (Opus for some tasks), a strong helper agent first'
                    + ('' if burn else '; held in normal mode')}
        return {'may': burn, 'rule': 'a paid helper: only in burn mode, on its own Claude account' + ('' if burn else '; held now')}
    if harness == 'phone':
        return {'may': False, 'rule': 'no: a phone seat answers each card with one model call'}
    if 'subagents' in st or 'subagents_allowed' in st:
        if not st.get('subagents_allowed', st.get('subagents')):
            return {'may': False, 'rule': 'no, by its setup'}
        free = fleet_side(harness, price) == 'free'
        return {'may': True, 'rule': 'yes: the free fleet runs in burn mode around the clock' if free else 'yes, by its setup'}
    return {'may': None, 'rule': 'not read from its setup'}


def done_by_hour(rows, now=None, hours=24):
    """(the first hour as ISO, {agent: rows it finished in each of the last `hours` UTC hours, oldest first}); the last hour is the
    one still running. Only done rows count, each by its done_at (else updated_at), as last_output reads it."""
    first = max(0, int(now or time.time()) // 3600 - (hours - 1)) * 3600       # a planted clock near 0 stays a real date
    out = {}
    for t in rows or []:
        who = t.get('assignee')
        if not who or t.get('status') != 'done':
            continue
        k = (iso_s(t.get('done_at') or t.get('updated_at')) - first) // 3600
        if 0 <= k < hours:
            out.setdefault(who, [0] * hours)[int(k)] += 1
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(first)), out


def board_record(rows, now=None, days=7):
    """{agent: {done, typo, unpushed}} from the board's own rows (done rows with an answer, and the notes that name it)"""
    since = (now or time.time()) - days * 86400
    out = {}
    for t in rows or []:
        who = t.get('assignee')
        if not who:
            continue
        if t.get('status') == 'done':
            o = out.setdefault(who, {'done': 0, 'typo': 0, 'unpushed': 0})
            o['done'] += 1
            note = str(t.get('note') or '').lower()
            if 'typo' in note:
                o['typo'] += 1
            if 'unpushed' in note:
                o['unpushed'] += 1
    return out


def roster_names(ctl, apps):
    """ROSTER-ONLY's names: the seats agent_ctl lists and the agents with an open app session. SEAT-SETUP-5 (site 96521):
    agent_ctl's old Termux row 'phone' is the same phone as the enrolled phone_* rows (its presses stay in agent_ctl, for
    phone_keep), so the table drops it when an enrolled phone_* row is listed - it showed as an extra free-fleet card."""
    names = {str(c.get('name')) for c in ctl or []} | {str(n) for n in apps or ()}
    if any(n.startswith('phone_') for n in names):
        names.discard('phone')
    return names


ALIVE_MAP = {'working': 'working', 'waiting': 'waiting', 'paused': 'paused'}


def alive_state(name, reg, ctl, apps):
    """app session FIRST (an open app session is alive), then the hub's work_status, then agent_ctl (the plant)"""
    ws = str((reg or {}).get('work_status') or '').lower()
    if name in (apps or set()):
        return 'working' if ws in ('', 'working') else 'waiting'
    if ws in ('offline', 'stopped', 'dead', 'deaf'):
        # LIVE-MODELS-JUDGES item 2 (engine 11-16 22:1xZ: altair, lyra, rigel, sirius, vega and deneb read 'stopped' while
        # they ran): the hub's word is older than agent_ctl's process read, so it never makes an up seat (a process, an
        # awake/working health, or a log written in UP_FRESH_S) 'stopped'; up and not known at work reads 'waiting'
        c = ctl or {}
        age = c.get('log_age_s')
        up = (c.get('running') is True or str(c.get('health') or '').lower() in ('working', 'awake')
              or (isinstance(age, (int, float)) and not isinstance(age, bool) and 0 <= age < UP_FRESH_S))
        return 'waiting' if up else 'stopped'
    if ws in ALIVE_MAP:
        return ALIVE_MAP[ws]
    if (ctl or {}).get('running'):
        return 'working'
    if (ctl or {}).get('waiter'):
        return 'waiting'
    return 'stopped'


UP_FRESH_S = 1800
# OUTPUT-TRUTH (engine 11-19 05:3xZ, the admin: "maybe you logic and tools still broken that they provide you false
# info and that allow you to go idle while everything broken"): after the 04:46Z restart this table said phone_s23 and
# phone_honor 'working' for 45 min while they took 1 card between them. Its state came from the live page (ONE-STATE)
# and the page's from this table: a loop where neither looked at the work. The board is the work of a phone or a free
# seat: 'working' needs a card claimed or closed by it within OUTPUT_S, else it reads 'waiting' and says why.
OUTPUT_S = 1800
BOARD_WORKERS = ('phone',)                   # name prefixes whose whole work is board cards


def last_output(rows, name):
    """the newest epoch at which `name` claimed or closed a board row, or None"""
    best = None
    for t in rows or []:
        c = t.get('claim') or {}
        when = []
        if str(c.get('by')) == name:
            when.append(_utc_s(c.get('at')))
        if str(t.get('status')) == 'done' and str(t.get('assignee')) == name:
            when.append(_utc_s(t.get('done_at') or t.get('updated_at')))
        for w in when:
            if w is not None and (best is None or w > best):
                best = w
    return best


# CENSUS-OUTPUT (engine 12-10, row t_261210110953eed78c): the 12-10 burst read '50 working' for 11 h while no git seat had
# claimed, noted or pushed anything - the census counted GitHub jobs, not work. 'working' needs output this fresh too.
CENSUS_OUTPUT_S = 3600
OUTPUT_READS = 200                                # the most rows one build reads for their writers
OUTPUT_PATH = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'state', 'census_output.json')
OUTPUT_KINDS = ('claimed', 'done')                # events that are work themselves; any other counts only with a note
GH_PER_RUNNER = 10                                # burst/supervisor.py PER_RUNNER: runner R holds git(10(R-1)+1)..git(10R)


def seat_output(rows, now, events_of=None, path=OUTPUT_PATH, reads=OUTPUT_READS):
    """{name: epoch} of every name that produced something in the last CENSUS_OUTPUT_S: a claim, a closed row or a note
    (a READY and its branch are a note). A phone's cards count by claim and close alone; any other row someone holds that
    moved in the hour is read once for its writers and kept in `path` until it moves again. Making a row is no output: the
    card jobs make hundreds an hour under a lead's name."""
    since, made, todo, kept, keep = now - CENSUS_OUTPUT_S, {}, [], {}, {}

    def saw(who, at):
        if who and at is not None and since <= at <= now + 300 and at > made.get(who, 0):
            made[who] = at
    try:
        with open(path, encoding='utf-8') as f:
            kept = json.load(f)
    except (OSError, ValueError):
        kept = {}
    for t in rows or []:
        c = t.get('claim') or {}
        saw(str(c.get('by') or ''), _utc_s(c.get('at')))
        if t.get('status') == 'done':
            saw(str(t.get('assignee') or ''), _utc_s(t.get('done_at')))
        moved = _utc_s(t.get('updated_at'))
        held = str(t.get('assignee') or c.get('by') or '')
        if t.get('id') and moved is not None and moved >= since and held and not held.startswith(BOARD_WORKERS):
            todo.append((moved, t['id'], str(t.get('updated_at'))))
    fresh = 0
    for _moved, rid, stamp in sorted(todo, reverse=True):
        got = kept.get(rid)
        if not got or got[0] != stamp:
            if events_of is None or fresh >= reads:
                continue
            fresh += 1
            try:
                evs = events_of(rid)
            except Exception:                             # noqa: BLE001 - a row the hub would not read is read next time
                continue
            got = [stamp, [[str(e.get('by') or ''), _utc_s(e.get('at'))] for e in evs
                           if e.get('kind') in OUTPUT_KINDS or (e.get('data') or {}).get('note')]]
        keep[rid] = got
        for who, at in got[1]:
            saw(who, at)
    if keep != kept:
        try:
            import state_io
            state_io.write_json(path, keep)
        except OSError:
            pass
    return made


def output_name(w):
    """the board name a worker writes as: a phone seat is its phone, the runner slot gh_r<R>_a<A> is git<10(R-1)+A>"""
    if w['class'] == 'phone_seat':
        return w['device']
    m = re.fullmatch(r'gh_r(\d+)_a(\d+)', str(w['id']))
    return 'git%d' % ((int(m.group(1)) - 1) * GH_PER_RUNNER + int(m.group(2))) if m else w['id']


def mark_output(workers, made):
    """each worker's 'output': it produced something in the last hour. made None = not judged, the rows stay as they were"""
    if made is not None:
        for w in workers:
            w['output'] = output_name(w) in made
    return workers
LIVE_DATA = os.path.join(os.path.expanduser('~'), 'B4L_Lanes_shared', 'LIVE_LOOP.data.js')
LIVE_FRESH_S = 900
LIVE_STALE_S = 3600     # LIVE-MODELS-JUDGES item 2: a feed up to 1 h old still beats the table's fallback; older, the fallback


def _feed_agents(path=None, now=None, max_s=None):
    """(world.agents of the live feed, its age in s) while the file is 0..max_s (LIVE_FRESH_S) old; else ([], None).
    A file from the future (mtime past now) or one that cannot be read gives ([], None)."""
    path, now = path or LIVE_DATA, time.time() if now is None else now   # now=0 is a test clock, never the real one
    try:
        age = now - os.path.getmtime(path)
        if not 0 <= age <= (LIVE_FRESH_S if max_s is None else max_s):   # a test's own clock never reads the real file
            return [], None
        t = open(path, encoding='utf-8').read()
        d = json.loads(t[t.index('{'):t.rstrip().rstrip(';').rindex('}') + 1])
    except (OSError, ValueError):
        return [], None
    return (d.get('world') or {}).get('agents') or [], age


def live_states(path=None, now=None):
    """{agent: state} from the live feed's world.agents while the file is under LIVE_FRESH_S old, else {}"""
    return {a['name']: a['state'] for a in _feed_agents(path, now)[0] if a.get('name') and a.get('state')}


def live_states_stale(path=None, now=None):
    """LIVE-MODELS-JUDGES item 2: ({agent: state}, age s) from a feed that overran its round (LIVE_FRESH_S < age <=
    LIVE_STALE_S): the last good states, which the table keeps, marked with their age, instead of its fallback; else ({}, None)"""
    ags, age = _feed_agents(path, now, LIVE_STALE_S)
    if age is None or age <= LIVE_FRESH_S:
        return {}, None
    return {a['name']: a['state'] for a in ags if a.get('name') and a.get('state')}, age


def live_rows(path=None, now=None):
    """{agent: the board row it holds now (title) or ''} from the live feed's world.agents - the claim on the board, never
    a presence word (ROW-NOW-LIVE)"""
    return {a['name']: str(a.get('row_title') or '') for a in _feed_agents(path, now)[0] if a.get('name')}


def live_models(path=None, now=None):
    """{agent: model} from the live feed's world.agents (its model comes from the open session or the newest pick), same
    freshness rule as live_states"""
    return {a['name']: a['model'] for a in _feed_agents(path, now)[0] if a.get('name') and a.get('model')}


def truth_model(name):
    """MODEL-TRUTH-2: (model, source) for one seat from the ONE reader (tools/last_model.py: the seat's own store - a
    Hermes profile's newest session, an OpenCode db's newest answer, a phone's self-reported model). None when the
    reader is missing or knows nothing, so the table keeps whatever it had (a ('', '') tuple is truthy and cleared it)."""
    try:
        cc = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import last_model as LM                                        # noqa: N812
        rec = LM.last_model(name)
        if rec.get('model'):
            route = (' (%s)' % rec['route']) if rec.get('route') else ''
            return rec['model'] + route, 'its own store (%s)' % rec.get('source', '')
    except Exception:                                                  # noqa: BLE001 (no reader: no model from here)
        pass
    return None


def iso_s(at):
    return _utc_s(at) or 0


DEAF_S = 1800                  # ROUTE-SKIP-DEAF: the hub's own deaf mark window, as engine_wake.idle_seats reads it
DM_OWED_S = 600                # ROUTE-SKIP-DM-OWED (engine 11-16): a seat that owes a DM for over 10 min gets no new rows


def deaf_now(reg):
    """ROUTE-SKIP-DEAF (engine 11-15 16:3xZ): RSI-WHAT was routed to router1 (one 6-h turn, 6 DMs unread) because its process
    ran. A seat the hub calls deaf, or with any DM unanswered for over DM_OWED_S, does not take a new row, process or not.
    FORGE 11-17: the third arm here was `unread >= DEAF_DM and old > DEAF_S` (3 DMs for 30 min), and it could never decide
    anything: every reg it accepts is also accepted by the DM-owed line below (3 >= 1, 1800 > 600), so vega's M2/M7 mutants
    (>= to >, 3 to 4) changed no answer on any input - measured on this module over a 1012-cell grid, 0 differences.
    READ-CURSOR-DEAF (ROUTE-COVERAGE, engine 11-28 08:3xZ, measured): the hub's 'deaf' word and its 'unanswered' count are
    DMs since the seat last SENT one, and the rules forbid a helper or a free seat to DM engine, so for them the count only
    grows: at 08:1xZ the hub said 'deaf' for atlas, mira, polaris, rigel, deneb, altair and sirius, each with 0 unread DMs.
    When the hub gives its read cursor (unread_dm, oldest_unread_s: what the seat has NOT read - agent_ctl.owed's reading,
    WAITER F2), the cursor alone decides: a DM unread past DM_OWED_S is deaf, all read is not. Without it, the old rule."""
    reg = reg or {}
    if reg.get('unread_dm') is not None:
        if int(reg.get('unread_dm') or 0) < 1:
            return False                              # all read: the cursor is complete with no oldest-unread to name
        old = reg.get('oldest_unread_s')
        if isinstance(old, (int, float)):
            return old > DM_OWED_S                    # a COMPLETE cursor decides alone; a partial one falls through
    if str(reg.get('work_status') or '').lower() == 'deaf':
        return True
    old = reg.get('oldest_unanswered_s')
    unread = reg.get('unanswered_dm') or 0
    # ROUTE-SKIP-DM-OWED: any unanswered DM owed > 10 min means the seat is not taking new work
    return unread >= 1 and isinstance(old, (int, float)) and old > DM_OWED_S


# DESKTOP-SEAT-RECORD (ROUTE-COVERAGE, engine 11-28 08:3xZ, measured): DEAF-BY-RECORD's escape reads the seat's log ON THIS
# LAPTOP, and a seat the desktop runs (agent_ctl's DESKTOP-SEATS-TRUE: where 'desktop', running from desktop_health.jsonl)
# keeps no log here that is its own. At 08:3xZ the laptop's orion log had moved 5 min before while no orion process ran on
# the laptop and the desktop had no internet (desktop_health 08:34Z: 'no internet there, 4 failed passes'), so orion read
# up with 6 DMs unread for 93 min and kept 3 FREE-PLANTS rows routed to it (14 routes in 12 h); lyra's laptop log (86 min),
# vega's and antares' (11 d) and capella's (7.8 d) said nothing about them either way. A desktop seat's own record of a
# turn is the desktop's turn age (agent_ctl's turn_age_s, when the node writes one).
# DESKTOP-NET (ROUTE-COVERAGE, engine 11-28 09:1xZ, measured): with no turn age (the node writes none yet) the DM cursor is
# no record of a desktop seat either - its runner wakes it, not a DM: orion closed t_261128001533c3180e at 07:39Z and lyra
# a row in the 07Z hour while each had a DM unread since 06:37Z, inside the desktop's online window (desktop_health 'ok'
# 05:30-08:14Z). What decides is the desktop's own newest reading (desktop_health.jsonl, every 5 min): online (fresh, not
# red, no 'no internet there') - its running seats are reading; offline (08:19Z on: 'no internet there', 12 failed passes
# by 09:14Z) - they cannot call a model, so none is up, whatever its process, its cursor or a claim says.
DESKTOP_HEALTH = os.environ.get('B4L_DESKTOP_HEALTH') or os.path.join(HOME, 'B4L', 'agents', 'engine', 'records',
                                                                      'desktop_health.jsonl')
DESKTOP_NET_S = 15 * 60        # agent_ctl.DESKTOP_FRESH_S: an older desktop reading is no news


def src_desktop_net(path=None, now=None):
    """DESKTOP-NET: True when the desktop's newest reading is under DESKTOP_NET_S old and says it is online (not red, no
    'no internet'); False when it is older, red or offline; None when no reading can be read (the old rules stand)"""
    now = time.time() if now is None else now
    try:
        with open(path or DESKTOP_HEALTH, encoding='utf-8') as f:
            f.seek(0, 2)
            cut = max(0, f.tell() - 16384)
            f.seek(cut)
            tail = f.read().splitlines()[1 if cut else 0:]       # a cut start is a partial line
    except OSError:
        return None
    for ln in reversed(tail):
        try:
            d = json.loads(ln)
            at = calendar.timegm(time.strptime(str(d.get('at') or ''), '%Y-%m-%dT%H:%M:%SZ'))
        except (ValueError, TypeError, AttributeError):
            continue
        state, why = str(d.get('state') or '').lower(), str(d.get('why') or '').lower()
        return bool(0 <= now - at <= DESKTOP_NET_S and state not in ('red', 'offline') and 'no internet' not in why)
    return None


def reading_record(ctl, net=None):
    """DEAF-BY-RECORD's escape: the seat's own turn record moved inside DEAF_S - this laptop's log for a laptop seat, the
    desktop's turn age for a seat the desktop runs (DESKTOP-SEAT-RECORD), else the desktop being online (DESKTOP-NET)"""
    c = ctl or {}
    if str(c.get('where') or '').lower() == 'desktop':
        age = c.get('turn_age_s')
        if isinstance(age, (int, float)) and not isinstance(age, bool):
            return 0 <= age < DEAF_S
        return net is True
    age = c.get('log_age_s')
    return isinstance(age, (int, float)) and not isinstance(age, bool) and 0 <= age < DEAF_S


def up_state(name, ctl, apps, fresh, reg=None, net=None):
    """route's gate (engine 11-15): agent_ctl's dormant (paused, or off on the admin's word) wins over everything; then
    up on a process (agent_ctl running, or an open app session) or on a claim or DM of its own in the last 30 min (fable:
    a new session with no agent_ctl line yet). The hub's work_status alone never makes an agent up (router3 said working
    while paused)."""
    if (ctl or {}).get('health') == 'dormant':
        return False
    # SEAT-HELD (engine_helper 12-04, row t_2612041143205b2478, measured): a seat whose plan is out of quota (agent_ctl health
    # 'limited': its waker refuses every DM and holds it) cannot take a row, process or not. polaris and capella read up for 5-16 h
    # with a held DM each, and the router kept sending rows into the held waker (WAVELET-DENOISE: 4.3 h unclaimed).
    if (ctl or {}).get('health') == 'limited':
        return False
    if str((ctl or {}).get('where') or '').lower() == 'desktop' and net is False:
        return False                                           # DESKTOP-NET: the desktop is offline - no seat there can work
    # DEAF-BY-RECORD (engine 11-16): the hub's unread count holds the lander's LANDED notices, which ask no answer: orion had
    # 26 and lyra 45 unread at 02:2xZ while their wakers delivered a turn every few minutes, so both were 'deaf' and got no
    # row, and 30 free rows sat. A seat whose own log moved inside DEAF_S is reading, whatever the count says.
    reading = reading_record(ctl, net)                         # DESKTOP-SEAT-RECORD / DESKTOP-NET: a desktop seat's own record
    if deaf_now(reg) and name not in (apps or set()) and not reading:
        return False
    return bool((ctl or {}).get('running')) or name in (apps or set()) or name in (fresh or set())


RECORD_NAMES = ('engine', 'site', 'engine_helper', 'engine_helper2', 'forge', 'atlas', 'polaris', 'bot', 'phone_honor', 'phone_s23')
# AUDIT-M28 (forge 11-21, row t_261120155926c83b6b): the two leads were missing here and in agent_records.RECORDS, so the page drew
# engine and site - both working in a Claude Code CLI - as 'waiting'. The two tuples are kept equal by
# test_agent_records.test_the_table_and_the_feed_name_the_same_eight.


def _record_state(*a, **k):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import agent_records
    return agent_records.record_state(*a, **k)


# AGENT-TABLE-TRUTH (row t_261207185426692539, 12-07): 'working' came from the DM waiter's heartbeat and the model from the
# registry's setting, wrong on 10 seats. The seat's own turns are the last word on both (tools/seat_steps.py reads them).
DESKTOP_READING = os.path.join(HOME, 'B4L', 'jobs', 'desktop.json')   # desktop_node watch: the desktop's health, per seat steps
STEP_S = 900
STEP_KEYS = ('steps_15m', 'models_1h', 'step_at')


def desktop_steps(now, path=None):
    """{seat: {steps_15m, models_1h, step_at}} from the desktop's own newest health; {} when that is over DESKTOP_NET_S old"""
    with open(path or DESKTOP_READING, encoding='utf-8') as f:
        health = (json.load(f) or {}).get('health') or {}
    if not -120 <= now - iso_s(health.get('at')) <= DESKTOP_NET_S:
        return {}
    return {s['name']: {k: s[k] for k in STEP_KEYS} for s in health.get('seats') or []
            if isinstance(s, dict) and s.get('name') and all(k in s for k in STEP_KEYS)}


def seat_activity(a, desk, now):
    """one seat's {steps_15m, models_1h, step_at}, or None when its record cannot be read from this computer"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import seat_steps
    if a.get('machine') == 'desktop':
        return desk.get(a['name'])
    # a phone (and the bot's server seat) has no turn record readable from here: the devices route's model_at moves with
    # every heartbeat (measured 12-07: equal to last_seen on all three phones), so it is no step
    found = seat_steps.seat_steps(a['name'], a.get('harness') or '', now - seat_steps.HOUR_S)
    return None if found is None else seat_steps.summary(found, now)


def apply_steps(a, x, now):
    """a step in the last 15 min is 'working' and nothing else is; the model shown is what answered in the last
    hour. A record that cannot be read (x None) leaves the earlier reading and says so with steps_15m None."""
    if x is None:
        a['steps_15m'] = None
        return
    a['steps_15m'], a['models_1h'], a['step_at'] = x['steps_15m'], x['models_1h'], x['step_at']
    if a['models_1h']:
        a['model'], a['model_from'] = next(iter(a['models_1h'])), 'its own turns, last hour'
    if a['step_at'] and 0 <= now - iso_s(a['step_at']) <= STEP_S:   # a future step (clock skew) is no step at all
        word, why = 'working', 'a model step %d min ago' % (max(0, now - iso_s(a['step_at'])) // 60)
    elif a.get('alive') == 'working':
        word, why = 'waiting', 'no model step in 15 min (newest: %s)' % (a['step_at'] or 'none this hour')
    else:
        return
    a['alive'], a['alive_from'] = word, 'its own turns: ' + why
    if a.get('rec'):                                          # the record reading says the same word
        a['rec'] = dict(a['rec'], state=word, why=why)


# GH-AGENTS-IN-TABLES (row t_2612081447032bd19e, the admin 12-08): the GitHub runner agents (burst seats git1..git50) work
# for us and were in no table. Each one with an open row, or a landing today, is a row of the table in every agent's shape.
GH_RUNNER = 'github-runner'
GIT_SEAT_RE = re.compile(r'git(?:50|[1-4]\d|[1-9])')
RUN_MODEL_RE = re.compile(r'\bmodel ([^\s()]+)\)')       # the runner's own SEEN note: '(agent 304 s, model <id>)'
BURST_STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'state', 'burst_lander.json')
FEEDER_STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'state', 'burst_feeder.json')
GIT_MODELS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'state', 'agent_table_git_models.json')
CENSUS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'router_home', 'census', 'census.json')
BURST_LIVE_S = 1800
GIT_NOTE_READS = 60     # rows read from the hub for their model in one build; the rest in the next (the file keeps them)


def stealth_ids(path=CENSUS):
    """the model ids the census classes 'stealth'"""
    with open(path, encoding='utf-8') as f:
        return {str(m.get('model')).lower() for m in json.load(f).get('models') or [] if m.get('class') == 'stealth'}


def is_stealth(model, ids=()):
    """a stealth model: its id says so, it is big-pickle (model_census's own rule), or the census classes its name stealth
    (a seat's model is words, 'tinsel-alpha (OpenRouter)', so the names are compared without their maker's prefix)"""
    m = str(model or '').split(' (')[0].split(' · ')[0].strip().lower()
    name = m.rsplit('/', 1)[-1]
    return bool(m) and ('stealth' in m or name == 'big-pickle' or name in {i.rsplit('/', 1)[-1] for i in ids})


PROVIDER_WORD = {'openrouter': 'OpenRouter', 'nous': 'Nous', 'nvidia': 'NVIDIA', 'opencode-go': 'Go plan',
                 'opencode': 'OpenCode Zen', 'vercel': 'Vercel', 'orca': 'Orca'}


def model_words(raw):
    """a runner's model id ('x-openrouter/stealth/tinsel-alpha') in the table's own words, 'tinsel-alpha (OpenRouter)', so it
    joins the census row of the same model; an id of no known provider stays as it is"""
    parts = str(raw or '').split('/')
    prov = PROVIDER_WORD.get(parts[0][2:] if parts[0].startswith('x-') else parts[0])
    return '%s (%s)' % (parts[-1], prov) if prov and len(parts) > 1 else str(raw or '')


def src_burst():
    """the burst lander's lists, with the feeder's word on whether a run is going"""
    with open(BURST_STATE, encoding='utf-8') as f:
        out = json.load(f)
    with open(FEEDER_STATE, encoding='utf-8') as f:
        feed = json.load(f)
    return dict(out, active_run=feed.get('active_run'), last_active_at=feed.get('last_active_at'))


def _row_events(rid):
    return ((_hub().call('/api/v2/tasks/' + rid) or {}).get('task') or {}).get('events') or []     # a note is an event's data


def git_models(by_seat, events_of=_row_events, path=GIT_MODELS, reads=GIT_NOTE_READS):
    """{seat: the model of its newest run} from the note the runner wrote on its row. A row's answer is kept in `path` until
    the row moves, so a build reads the hub only for rows that changed."""
    try:
        with open(path, encoding='utf-8') as f:
            kept = json.load(f)
    except (OSError, ValueError):
        kept = {}
    out, keep = {}, {}
    for seat, rows in sorted(by_seat.items()):
        for t in sorted(rows, key=lambda t: str(t.get('updated_at') or ''), reverse=True)[:3]:
            rid, at = str(t.get('id')), str(t.get('updated_at') or '')
            had = kept.get(rid)
            if not (isinstance(had, list) and had[:1] == [at]):
                if reads <= 0:
                    continue
                reads -= 1
                try:
                    words = (str((e.get('data') or {}).get('note') or '') for e in events_of(rid))
                    found = [m.group(1) for m in map(RUN_MODEL_RE.search, words) if m]
                except Exception:                    # noqa: BLE001 - one unread row never costs the table; asked again next build
                    continue
                had = [at, found[-1] if found else '']
            keep[rid] = had
            if had[1]:
                out[seat] = had[1]
                break
    try:
        import state_io
        state_io.write_json(path, keep)
    except OSError:
        pass
    return out


def git_row_state(t, burst):
    i = t.get('id')
    for key, word in (('blocked', 'blocked'), ('sent_back', 'sent back to fix'), ('candidates', 'ready, waiting for the burst lander')):
        if i in (burst.get(key) or ()):
            return word
    return 'working' if t.get('status') in ('claimed', 'running') else 'queued'


def runner_outcomes(ts, burst, now, days=SCORE_DAYS):
    """RUNNER-SCORES (row t_2612091619274c06f5): (landed, pushed) of one runner seat from its board rows (pure): landed = rows
    done in the last `days`; pushed = landed + its rows the burst lander now has sent back or blocked. Same unit as agent_score's
    'held of pushed', so the house formula scores a runner like any coder."""
    import calendar
    landed = 0
    for t in ts:
        if t.get('status') != 'done':
            continue
        try:
            at = calendar.timegm(time.strptime(str(t.get('done_at'))[:19], '%Y-%m-%dT%H:%M:%S'))
        except ValueError:
            continue
        landed += int(0 <= now - at <= days * 86400)
    bad = set(burst.get('sent_back') or ()) | set(burst.get('blocked') or ())
    return landed, landed + sum(1 for t in ts if t.get('id') in bad and t.get('status') != 'done')


def git_agents(rows, now, burst, models_of, by_hour, done):
    """one table row per runner agent that has an open row or landed one today (UTC)"""
    mine = {}
    for t in rows:
        n = str(t.get('assignee') or '')
        if GIT_SEAT_RE.fullmatch(n) and t.get('status') != 'void':
            mine.setdefault(n, []).append(t)
    today = time.strftime('%Y-%m-%d', time.gmtime(now))
    landed = {n: sum(1 for t in ts if t.get('status') == 'done' and str(t.get('done_at') or '').startswith(today))
              for n, ts in mine.items()}
    outcomes = {n: runner_outcomes(ts, burst, now) for n, ts in mine.items()}
    mine = {n: ts for n, ts in mine.items() if landed[n] or any(t.get('status') != 'done' for t in ts)}
    models = models_of(mine) if mine else {}
    last = burst.get('last_active_at')
    live = bool(burst.get('active_run')) and isinstance(last, (int, float)) and now - last < BURST_LIVE_S
    out = []
    for name in sorted(mine, key=lambda n: int(n[3:])):
        open_ = sorted((t for t in mine[name] if t.get('status') != 'done'),
                       key=lambda t: str(t.get('updated_at') or ''), reverse=True)
        states = [(git_row_state(t, burst), t) for t in open_]
        todo = ('working', 'sent back to fix', 'queued')          # a row it can still work on comes before one that waits
        state, cur = next((x for x in states if x[0] in todo), states[0] if states else ('', None))
        alive = 'working' if live and state in todo else ('waiting' if open_ or live else 'stopped')
        held, pushed = outcomes[name]
        score, score_from = agent_score(name, held, pushed, {})
        out.append({
            'name': name, 'harness': GH_RUNNER, 'model': model_words(models.get(name)), 'machine': 'github', 'alive': alive,
            'model_id': models.get(name) or '', 'stealth': is_stealth(models.get(name)),
            'alive_from': ('the burst: run %s is going' % burst.get('active_run') if live else 'the burst: no run is going'),
            'up': live, 'rating': None, 'score': score, 'score_from': score_from.replace('pushed rows held', 'runner rows landed') + ' (%d d)' % SCORE_DAYS, 'price': 0,
            'fleet': 'free', 'subagents': {'may': False, 'rule': 'no: one agent on a runner'},
            'done_by_hour': by_hour.get(name) or [0] * 24, 'done_7d': (done.get(name) or {}).get('done', 0),
            'held': held, 'pushed': pushed, 'held_text': '%d/%d' % (held, pushed), 'fix': 0, 'typo': 0, 'unpushed': 0, 'specialty': [], 'expertise': [],
            'setup': {}, 'skills': [], 'kit': {'read': False}, 'efforts': [], 'thread': [],
            'row_now': str((cur or {}).get('title') or '')[:120], 'row_state': state, 'landed_today': landed[name],
            'depth': len(open_), **seat_scorecard(name, [], {}, now), 'missing': [],
        })
    return out


def build(now=None, src=None):
    """the table. Every source is guarded: one that cannot be read says so in its own place and the rest still builds."""
    src = src or {}
    now = now or time.time()
    errs = {}

    def got(name, fn, *a):
        try:
            return fn(*a)
        except Exception as e:                           # noqa: BLE001
            errs[name] = '%s: not readable (%s)' % (name, str(e)[:100] or e.__class__.__name__)
            return None

    rows = got('board', src.get('board') or src_board) or []
    rst = got('route_state', src.get('route_state') or src_route_state) or {}
    at_map = rst.get('_at') if isinstance(rst.get('_at'), dict) else {}
    reg = got('registry', src.get('registry') or src_registry) or []
    ctl = got('agent_ctl', src.get('ctl') or src_ctl) or []
    devices = src['devices'] if 'devices' in src else ({} if 'board' in src else (got('devices', src_devices) or {}))
    apps = got('app_sessions', src.get('apps') or src_apps) or set()
    lines = list(got('lander', src.get('lander') or src_lander) or [])
    lines += seen_lines(got('lander_seen', src.get('seen') or src_seen) or {})
    # ROSTER-ONLY (t_261116211440ed3e40, the admin 11-16 21:1xZ: "QROQ ALL OF THE GROUQ ARE NOT PART OF THE FREE FLEET AND
    # NOT OUR CURRECT AGENT LIST SO WHY I SEE IT? ... WHY PHONE 1-4 ARE STILL LISTING?"): the table lists ONLY the roster -
    # the seats agent_ctl lists (read from agent_ctl, never a copy) and the agents with an open app session (engine_helper2).
    # A name only the hub registry still holds (groq, groq2, phone1-4, cc_app, fable) is no agent of ours. With no agent_ctl
    # answer the roster is unknown: the registry's names stand and errors['agent_ctl'] says why.
    roster = roster_names(ctl, apps)
    names = sorted(roster if ctl else roster | {str(a.get('id')) for a in reg})
    ratings = got('ratings', src.get('ratings') or src_ratings, names) or {}
    skills_all = got('skills', src.get('skills') or src_skills) or []
    by_id = {t.get('id'): t for t in rows}
    lines += site_lines(got('site_lander', src.get('site_lander') or src_site_lander) or [], by_id)
    skills_fn = src.get('skills_of') or skills_of
    rec = lander_record(lines, by_id)
    # EXPERTISE-FROM-BOARD over 30 days: EXPERTISE-30D's record (the frozen days + the live board), because the board read
    # holds 7 days. A planted board (a test, the selftest) writes no record unless it names one ('areas_path') and starts a
    # seed only through its own 'spawn_seed'.
    apath = src['areas_path'] if 'areas_path' in src else (None if 'board' in src else areas_file())
    ainfo = {}
    if apath:
        spawn = src['spawn_seed'] if 'spawn_seed' in src else (None if 'board' in src else _spawn_seed)
        ar = got('board_areas', areas_record, rows, now, apath, spawn, 'board' not in errs)
        barea, ainfo = ar if ar else (got('board_areas_7d', board_areas, rows, now) or {}, {})
    else:
        barea = got('board_areas', board_areas, rows, now) or {}
    done = board_record(rows, now)
    hours_from, by_hour = done_by_hour(rows, now)                                  # AGENT-COLUMNS-SOURCE
    mode = (got('mode', src['mode']) if 'mode' in src else ('' if 'board' in src else src_mode())) or ''
    lm = src['live_models'] if 'live_models' in src else live_models(now=now)      # the model each seat runs now: its effort is that model's
    # SEAT-SCORECARD: a planted table (src names a board) reads no real record unless it names one
    events = src['land_events'] if 'land_events' in src else ([] if 'board' in src else (got('land_events', src_land_events) or []))
    burn = src['burn_per_row'] if 'burn_per_row' in src else ({} if 'board' in src else (got('burn_per_row', src_burn_per_row) or {}))
    answers = answer_record(got('judged', src.get('judged') or src_judged) or [], by_id, now)   # AGENT-SCORE: the phones' record
    _ph = [answers[w] for w in answers if w.startswith('phone_')]
    if _ph:                                                     # the aggregate 'phone' row: every phone seat's answers
        answers['phone'] = (sum(k for k, _n in _ph), sum(n for _k, n in _ph))
    by_ctl = {str(c.get('name')): c for c in ctl}
    fresh = {str(a.get('id')) for a in reg if isinstance(a.get('last_msg_age_s'), (int, float)) and a['last_msg_age_s'] < UP_FRESH_S}
    fresh |= {str(c['by']) for c in (t.get('claim') or {} for t in rows) if c.get('by') and now - iso_s(c.get('at')) < UP_FRESH_S}
    open_rows = {}
    for t in rows:
        # DEPTH-WORK-IN-HAND (ROUTE-STARVED t_2611181931370cd54f, atlas 11-18, polaris's diagnosis): claimed/
        # running is work in hand and counts always. A todo row still wearing an assignee is a ROUTE the seat has
        # not taken; it counts only inside the ROUTE-STICKY clock (route_state's '_at' for the row, else the row's
        # own updated_at). Past 45 min hold_routed already re-ranks it and expired_routes already skips that seat
        # for it, so counting it forever capped every seat at DEPTH_MAX at once: measured 11-18 19:2xZ the route
        # ranked 0 of 366 open rows (engine depth 61, phone_s23 63) and free RSI rows starved 11 h.
        # DEPTH-NOT-BLOCKED (engine 11-17): a blocked row is not work in hand.
        # DEPTH-LAPSED (ROUTE-COVERAGE, engine 11-28 11:2xZ, measured): 'counts always' counted a claim whose lease had
        # ended hours before - phone_s23 was full on 3 RSI cards whose 30-min leases ended 04:29-06:21Z (5-7 h), deneb on 2
        # reviews whose leases ended 11-27 19:18Z (16 h), phone_s7 on 2, rigel on 1. The hub calls such a lease claimable
        # by anyone; it is work in hand only inside the ROUTE-STICKY clock from its end or the row's last move.
        if t.get('status') in ('claimed', 'running'):
            lap = claim_lapse_s(t, now)
            if lap is None or lap < STICKY_S:
                open_rows.setdefault(t.get('assignee'), []).append(t)
        elif t.get('status') == 'todo' and t.get('assignee'):
            since = at_map.get(t.get('id'))
            if not isinstance(since, (int, float)):
                since = iso_s(t.get('updated_at'))
            # DEPTH-OWED (ROUTE-LOAD, engine DECIDED 11-29 23:2xZ, row t_26112923180893375e): a row the ROUTER'S OWN route still
            # names this seat for is owed by it at any age, until a re-rank moves it to another seat (the route then names
            # that seat). 11-29 22:3x-23:2xZ: eight rows sat 90-105 min on vega (code expertise 0.96): each fell out of its
            # depth after STICKY_S, so it read under DEPTH_MAX and the router gave it the next. A row with no route of its
            # own (an orphan) keeps the clock above; a seat whose owed rows reach DEPTH_MAX is barred from the next, and
            # the aged ones are ranked again past it ('holds DEPTH_MAX rows').
            owed = rst.get(t.get('id')) == t.get('assignee')
            if (isinstance(since, (int, float)) and now - since < STICKY_S) or owed:
                open_rows.setdefault(t.get('assignee'), []).append(t)
    # DESKTOP-NET: the desktop's own newest reading decides for the seats it runs (a planted table injects 'desktop_net')
    desk_net = src['desktop_net'] if 'desktop_net' in src else got('desktop_net', src_desktop_net, None, now)
    agents = []
    for name in names:
        r = next((a for a in reg if str(a.get('id')) == name), {}) or {}
        c = by_ctl.get(name) or {}
        lr = rec.get(name) or {'ready': 0, 'held': 0, 'fix': 0, 'families': {}}
        br = done.get(name) or {'done': 0, 'typo': 0, 'unpushed': 0}
        fams = lr.get('families') or {}
        top = sorted(((f, v[0], v[1]) for f, v in fams.items() if f != '-'), key=lambda x: (-x[1], -x[2], x[0]))[:3]
        thread = sorted(((f, v[0] + v[1]) for f, v in fams.items() if f != '-'), key=lambda x: -x[1])[:3]
        setup = got('setup_' + name, src.get('setup_of') or (lambda i, h, _m=str(lm.get(name) or r.get('model') or ''): seat_setup(i, h, model=_m)),
                    str(c.get('id') or name), c.get('harness') or '') or {}         # SEAT-SETUP (+ the seat's model: SEAT-SETUP-5)
        agents.append({
            'name': name,
            'harness': c.get('harness') or '', 'model': r.get('model') or '',
            'machine': str(c.get('where') or r.get('runs_on') or 'laptop').lower(),
            'alive': alive_state(name, r, c, apps),
            'up': up_state(name, c, apps, fresh, r, net=desk_net),
            'rating': ratings.get(name),
            'score': agent_score(name, lr.get('held', 0), lr.get('ready', 0), answers)[0],     # AGENT-SCORE: measured
            'score_from': agent_score(name, lr.get('held', 0), lr.get('ready', 0), answers)[1],
            'price': price_of(name),
            'fleet': fleet_side(c.get('harness'), price_of(name)),              # AGENT-COLUMNS-SOURCE
            'subagents': subagents_rule(name, c.get('harness') or '', setup, price_of(name), mode),
            'done_by_hour': by_hour.get(name) or [0] * 24,
            'done_7d': br.get('done', 0),
            'held': lr.get('held', 0), 'pushed': lr.get('ready', 0),
            'held_text': '%d/%d' % (lr.get('held', 0), lr.get('ready', 0)),
            'fix': lr.get('fix', 0), 'typo': br.get('typo', 0), 'unpushed': br.get('unpushed', 0),
            'specialty': [f for f, _, _ in top],
            'expertise': expertise(barea.get(name) or barea.get(str(c.get('id') or '')) or lr.get('areas')),   # EXPERTISE
            'setup': setup,
            # HARNESS-KIT (site 12-05): the seat's skills, tools, plugins and effort levels, read by its INTERNAL id - sirius is the
            # Hermes profile router4, and reading profiles/sirius showed 0 skills where router4 holds 27
            'skills': got('skills_' + name, skills_fn, str(c.get('id') or name), c.get('harness') or '') or [],
            'kit': got('kit_' + name, src.get('kit_of') or harness_kit, str(c.get('id') or name), c.get('harness') or '') or {'read': False},
            'efforts': list(EFFORT_LEVELS.get(c.get('harness') or '', ())),
            'thread': [f for f, _ in thread],
            'row_now': str(r.get('task') or '')[:120],
            'depth': len(open_rows.get(name) or []),
            **seat_scorecard(name, events, burn, now),                 # SEAT-SCORECARD: fail rate, trend, cost per landed row
        })
        agents[-1]['missing'] = ([] if (c.get('harness') or '') in NO_SKILL_HARNESS
                                 else [k for k in NEED_SKILLS if k not in agents[-1]['skills']])
    # ONE-STATE (engine 11-16 15:2xZ): the table said antares, capella, deneb, rigel and vega 'stopped' (all up and at work)
    # and engine_helper 'working' (idle 38 h) while the live page, from the agents' own records, said the opposite. The
    # live feed's state is the one truth (RECORD-FIRST); this table takes it while that file is under 15 min old.
    ls = src['live_states'] if 'live_states' in src else live_states(now=now)
    # LIVE-MODELS-JUDGES item 2 (engine 11-16 22:1xZ): when the feed overran its round, live_states is {} and the table's own
    # fallback drew 6 running seats 'stopped' (and the router ranked on it). The feed's last states, with their age, win
    # over that fallback - except a stale 'stopped' never beats a seat the fallback now reads up.
    st, st_age = (src['live_stale'] if 'live_stale' in src else live_states_stale(now=now)) if not ls else ({}, None)
    lr = src['live_rows'] if 'live_rows' in src else live_rows(now=now)
    for a in agents:
        # TABLE-ROOT (engine 11-19 05:3xZ, agreed with site 05:35Z): the live page draws its agent states FROM this table
        # since 05:11Z (site c5fc030), so reading the page's states back (ONE-STATE) made a loop in which neither side
        # looked at the work. The table keeps its own reading: the agents' records (alive_state) and the board
        # (OUTPUT-TRUTH). The page still lends the model and the row in hand below.
        if lm.get(a['name']):                            # MODEL-FROM-SESSION: the model the agent runs now, not a registry word
            a['model'] = lm[a['name']]
        elif not a.get('model'):
            # MODEL-TRUTH-2 (site's row t_26111704250187dc8c): when the feed has no model for this seat, the table asks the
            # ONE reader itself (tools/last_model.py: the seat's own store) instead of leaving a blank or a registry word -
            # so a seat says the same model here and on the page.
            tr = truth_model(a['name'])
            if tr and tr[0]:
                a['model'], a['model_from'] = tr
        if a['name'] in lr:
            # ROW-NOW-LIVE (engine 11-16 15:5xZ, read through the app's MCP): row_now showed presence words hours old ('waker
            # holds a DM 152 min', engine 'working KNOCK-TTL' from yesterday); it is the board row the agent holds now, or none
            a['row_now'] = lr[a['name']]
    # LIVE-AGES step 3 (row t_261119144312ed2ff8; the admin 11-19 06:1xZ SELF-IDLE "it show bot agent working and i am not sure
    # she is"): the eight agents the goal names take 'alive' from their OWN record (tools/agent_records.py, the same function the
    # live feed uses), so this table and the page say one thing. OUTPUT-TRUTH, FRESH-ROW-WORKING and SELF-IDLE below skip them.
    rs = src['records'] if 'records' in src else (None if src else _record_state)
    if rs is not None:
        by_reg = {str(x.get('id')): x for x in reg if isinstance(x, dict)}
        for a in agents:
            if a['name'] not in RECORD_NAMES:
                continue
            r, c = by_reg.get(a['name']) or {}, by_ctl.get(a['name']) or {}
            try:
                x = rs(a['name'], now=now, proc_up=c.get('running') if c.get('running') in (True, False) else None,
                       reg=r or None, presence_s=phone_presence_s(a['name'], devices, r, now) if a['name'].startswith('phone_') else None, board_rows=rows)
            except Exception as e:                       # noqa: BLE001 (an unreadable record keeps the table's own reading)
                errs['records_' + a['name']] = 'record not readable: %s' % (str(e)[:80] or e.__class__.__name__)
                continue
            a['rec'] = x
            a['alive'] = {'working': 'working', 'waiting': 'waiting', 'down': 'stopped'}[x['state']]
            a['alive_from'] = 'its own record (%s): %s' % (x.get('record'), x.get('why'))
    for a in agents:                                    # OUTPUT-TRUTH: the last word, from the board itself
        if a.get('rec'):
            continue                                    # LIVE-AGES: an agent judged by its own record keeps that reading
        # FRESH-ROW-WORKING (engine 11-19 06:1xZ, the admin: "it still dont show me ... helpers rockets"): engine_helper
        # held a review row updated 4 min ago and read 'waiting' (a CLI seat has no app session and its hub word lags), so
        # the page drew no rocket. Any seat whose claimed or running row moved within OUTPUT_S is at work.
        if a.get('alive') in ('waiting', 'stopped', None) and a.get('up', True):
            mine = [t for t in rows if str(t.get('status')) in ('claimed', 'running')
                    and (str((t.get('claim') or {}).get('by')) == a['name'] or str(t.get('assignee')) == a['name'])]
            fresh = [iso_s(t.get('updated_at')) for t in mine if isinstance(iso_s(t.get('updated_at')), (int, float))]
            if fresh and now - max(fresh) <= OUTPUT_S:
                a['alive'] = 'working'
                a['alive_from'] = 'the board: holds %d row(s), the newest moved %d min ago' % (len(mine), int((now - max(fresh)) // 60))
        # SELF-IDLE (engine 11-19 06:1xZ, the admin: "it show bot agent working and i am not sure she is"): bot's hub word
        # said working while its own presence line said 'BOT-UPGRADE: idle on DMs'. The agent's own words win.
        if a.get('alive') == 'working' and re.search(r'\bidle\b', str(a.get('row_now') or ''), re.I) and not any(
                str(t.get('status')) in ('claimed', 'running') and str((t.get('claim') or {}).get('by')) == a['name'] for t in rows):
            a['alive'], a['alive_from'] = 'waiting', 'its own presence: %s' % str(a.get('row_now'))[:80]
        if a.get('alive') == 'working' and str(a['name']).startswith(BOARD_WORKERS):
            last = last_output(rows, a['name'])
            if last is None or now - last > OUTPUT_S:
                a['alive'] = 'waiting'
                a['alive_from'] = ('the board: no card taken or closed in %d min' % (OUTPUT_S // 60) if last is None
                                   else 'the board: last card taken or closed %d min ago' % int((now - last) // 60))
    # AGENT-TABLE-TRUTH: the last word. A planted table (tests, the selftest) reads no real record unless it names one.
    steps_of = src.get('steps_of')
    if not src:
        desk = got('desktop_steps', desktop_steps, now) or {}
        steps_of = lambda a, t: seat_activity(a, desk, t)                      # noqa: E731
    if steps_of:
        for a in agents:
            apply_steps(a, got('steps_' + a['name'], steps_of, a, now), now)
    out = {'schema': SCHEMA, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)), 'hours_from': hours_from, 'agents': agents}
    # CONTEXT-ROUTE (1): {file: (seat, epoch)} for rank()'s file context; an injectable source like every other, so
    # the selftest never runs git (src['file_ctx']) and a real build guards the scan (errs['file_ctx']).
    out['file_ctx'] = (src['file_ctx'] if 'file_ctx' in src
                       else got('file_ctx', src_file_ctx, [a['name'] for a in agents])) or {}
    # CONTEXT-ROUTE (2): {project: {seat: epoch}} for rank()'s project context - injectable like file_ctx, and the
    # same two lander logs, no new reader. CONTEXT-ROUTE (3): '_failed' is read from route_state right below; both
    # default to {} so an unreadable source keeps today's order byte-identical.
    out['proj_ctx'] = (src['proj_ctx'] if 'proj_ctx' in src
                       else got('proj_ctx', src_proj_ctx, [a['name'] for a in agents])) or {}
    out['failed'] = rst.get('_failed') if isinstance(rst.get('_failed'), dict) else {}
    # GH-AGENTS-IN-TABLES: the runner agents join the table, and every row says whether its model is a stealth one. A planted
    # table (a test, the selftest) reads no real burst record, census or hub unless it names its own.
    planted = 'board' in src
    burst = src['burst'] if 'burst' in src else ({} if planted else (got('burst', src_burst) or {}))
    events_of = src.get('git_events') if planted else _row_events
    mpath = src.get('git_models_path') if planted else GIT_MODELS
    models_of = lambda by: git_models(by, events_of, mpath) if events_of and mpath else {}        # noqa: E731
    agents += got('git_agents', git_agents, rows, now, burst, models_of, by_hour, done) or []
    # CENSUS-OUTPUT: who produced something in the last hour (a planted table judges it only when it names it)
    made = src.get('output') if planted else got('output', seat_output, rows, now, _row_events)
    if made is not None:
        for a in agents:
            if a.get('harness') == GH_RUNNER and a.get('alive') == 'working' and a['name'] not in made:
                a['alive'], a['alive_from'] = 'waiting', 'the burst runs, but this seat wrote nothing in %d min' % (CENSUS_OUTPUT_S // 60)
    sids = src['stealth_ids'] if 'stealth_ids' in src else (set() if planted else (got('census', stealth_ids) or set()))
    for a in agents:
        a['stealth'] = bool(a.get('stealth')) or is_stealth(a.get('model'), sids)
    if ainfo:
        out['areas_record'] = ainfo     # EXPERTISE-30D: how many of the 30 days the expertise holds, and since when live
    w, cen = workers_block(agents, ctl, now, src, got, made) or ([], {})
    out['workers'], out['census'] = w, cen          # ONE-TABLE: the one list of workers and its census
    if errs:
        out['errors'] = errs
    return out


# ---- ONE-TABLE: the workers list and the census (admin 12-08: 11 free agents on the Overview, 23 phone seats, ~50 GitHub agents) ----
# Added beside the 'agents' list, which routing and the Suite keep reading unchanged. Classes: lead, paid_seat, free_seat
# (the agents rows), phone_seat (one per seat of each enrolled phone), github_agent (one per slot of the burst workflow).
GH_REPO = 'Bull4LifeOS/fleet'
GH_YML_URL = 'https://raw.githubusercontent.com/%s/main/.github/workflows/superleader_burst.yml' % GH_REPO
GH_RUNS_URL = 'https://api.github.com/repos/%s/actions/runs?status=in_progress&per_page=50' % GH_REPO
GH_CACHE = os.path.join(os.path.dirname(OUT), 'agent_table_gh_cache.json')
GH_TTL_S = 600
ROUTER_FILE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'router_home', 'census', 'router.json')
WORKER_CLASSES = ('lead', 'paid_seat', 'free_seat', 'phone_seat', 'github_agent')
FREE_WORKER_CLASSES = ('free_seat', 'phone_seat', 'github_agent')
RUN_NAME_RE = re.compile(r'Burst\s+(\d+)\s*x\s*(\d+)\s*\((.*)\)')


def _curl(url):
    r = subprocess.run(['curl', '-sS', '-L', '-m', '20', url], capture_output=True, text=True, timeout=30,
                       creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    if r.returncode != 0:
        raise OSError('curl %d: %s' % (r.returncode, (r.stderr or '').strip()[:80]))
    return r.stdout


def gh_capacity(yml):
    """(runners, agents_max, default_model) from the workflow file's own text: its runner jobs and its '(1-N)' input"""
    runners = sorted({int(x) for x in re.findall(r'--runner\s+(\d+)', yml or '')})
    m = re.search(r'agents per runner \(1-(\d+)\)', yml or '')
    dm = re.search(r'\n {6}model:\n(?: {8}.*\n)*? {8}default:\s*(\S+)', yml or '')
    return runners, (int(m.group(1)) if m else 0), (dm.group(1).strip('\'"') if dm else '')


def gh_slots(fetch=None, cache=None, now=None):
    """{rows, source}: one github_agent row per slot (runner x agent) of the burst workflow; 'working' when a running run
    covers it. The read is anonymous and cached 10 min; a network fault keeps the last cached rows and says so."""
    fetch = fetch or _curl
    cache = cache or GH_CACHE
    now = time.time() if now is None else now
    held = {}
    try:
        with open(cache, encoding='utf-8') as f:
            held = json.load(f) or {}
    except (OSError, ValueError):
        held = {}
    note = ''
    if held.get('yml') and 0 <= now - float(held.get('at') or 0) < GH_TTL_S:
        yml, run_list, note = held['yml'], held.get('runs') or [], 'github (cache %d s old)' % int(now - float(held['at']))
    else:
        try:
            yml = fetch(GH_YML_URL)
            run_list = (json.loads(fetch(GH_RUNS_URL) or '{}') or {}).get('workflow_runs') or []
            if not gh_capacity(yml)[0]:
                raise ValueError('the workflow file names no runner')
            try:
                with open(cache, 'w', encoding='utf-8') as f:
                    json.dump({'at': now, 'yml': yml, 'runs': [{'name': r.get('name'), 'id': r.get('id')} for r in run_list]}, f)
            except OSError:
                pass
            note = 'github (read now, anonymous)'
        except (OSError, ValueError, subprocess.SubprocessError) as e:
            if not held.get('yml'):
                return {'rows': [], 'source': 'github: no read (fault: %s)' % str(e)[:80]}
            yml, run_list = held['yml'], held.get('runs') or []
            note = 'github: cached rows, %d min old (network fault: %s)' % (int((now - float(held.get('at') or 0)) // 60), str(e)[:60])
    runners, amax, dmodel = gh_capacity(yml)
    live = []
    for r in run_list:
        m = RUN_NAME_RE.search(str(r.get('name') or ''))
        if m:
            live.append((int(m.group(1)), int(m.group(2)), m.group(3).strip()))
    rows = []
    for rn in runners:
        for ag in range(1, amax + 1):
            run = next((x for x in live if rn <= x[0] and ag <= x[1]), None)
            rows.append({'id': 'gh_r%d_a%d' % (rn, ag), 'class': 'github_agent', 'device': 'github_r%d' % rn, 'harness': 'opencode',
                         'provider': (run[2] if run else dmodel).split('/')[0], 'model': run[2] if run else dmodel,
                         'model_called': None, 'model_called_from': 'not read', 'state': 'working' if run else 'idle', 'source': note})
    return {'rows': rows, 'source': note}


PHONE_UP_S = 120                                  # a phone's beat younger than this = its seats are UP


def phone_rows(ctl):
    """one phone_seat row per seat of each enrolled phone (an agent_ctl row that names its seat count); the seat count
    answering comes from the row's own 'N of M seat(s) answering' line, as the vitals phone_seats meter reads it"""
    rows = []
    for c in ctl or []:
        n = c.get('seats')
        if not isinstance(n, int) or n <= 0:
            continue                                   # the Termux runner row names no seats: not an enrolled phone
        m = re.search(r'(\d+) of (\d+) seat\(s\) (answering|waiting)', str(c.get('last') or ''))
        up = (int(m.group(1)) if m.group(3) == 'answering' else int(m.group(2)) - int(m.group(1))) if m else 0
        # PHONE-UP (admin 12-09 ~7:2x PM local: "why it read 0/23 on the phones? all phones are working"): a seat on a card is
        # 'working'; a phone whose own hub beat (log_age_s) is under PHONE_UP_S old has every seat UP, card or not.
        try:
            fresh = c.get('log_age_s') is not None and 0 <= float(c.get('log_age_s')) < PHONE_UP_S
        except (TypeError, ValueError):
            fresh = False
        for i in range(1, n + 1):
            rows.append({'id': '%s_s%d' % (c['name'], i), 'class': 'phone_seat', 'device': c['name'], 'harness': 'phone',
                         'provider': '', 'model': '', 'model_called': None, 'model_called_from': 'not read',
                         'state': 'working' if i <= up else 'idle', 'up': bool(fresh or i <= up),
                         'source': 'agent_ctl seats (%s)' % c['name']})
    return rows


def _prov_of(model):
    parts = [p.strip() for p in str(model or '').split(' · ')]
    return parts[1] if len(parts) > 1 else (str(model).split('/')[0] if '/' in str(model) else '')


GH_SLOT_ROW = re.compile(r'^git\d+$')
# GIT-ONCE (engine 12-09, site's FIX 103342; the admin 10:36Z: "we dont have 143 agent ... we cant even count"): the hub's agents
# list holds git1..git50, the names tools/burst_feeder.py gives the GitHub runner slots it feeds rows to (FEED-DEEP 12-09 09:16Z),
# and gh_slots() counts the SAME 50 slots as github_agent (gh_r1_a1..gh_r5_a10). Read as free seats they were counted twice
# (free_seat 56 = 9 real seats + git1..git47; total 143 where 96 exist). An agents row named git<N> is a GitHub slot: never a seat.


def is_gh_slot_row(name):
    """True for an agents row that is a GitHub runner slot's feed name (git<N>), counted once, as github_agent (pure)"""
    return bool(GH_SLOT_ROW.match(str(name or '')))


def build_workers(agents, ctl, gh_rows, called=None, phone_models=None):
    """every worker, one row: the agents rows (lead / paid_seat / free_seat), each enrolled phone's seats, each GitHub slot"""
    called = called or {}
    out = []
    for a in agents or []:
        if a.get('harness') == 'phone':
            continue                                   # a phone is its seats (phone_rows), never one row
        if is_gh_slot_row(a.get('name')):
            continue                                   # GIT-ONCE: a GitHub slot is one of gh_rows, never also a free seat
        cls = 'lead' if a['name'] in ('engine', 'site', 'bot') else ('paid_seat' if a.get('fleet') == 'paid' else 'free_seat')
        got_m = called.get(a['name'])
        out.append({'id': a['name'], 'class': cls, 'device': a.get('machine') or '', 'harness': a.get('harness') or '',
                    'provider': _prov_of(a.get('model')), 'model': a.get('model') or '', 'model_called': got_m or None,
                    'model_called_from': 'tools/last_model.py' if got_m else 'not read',
                    'state': 'working' if a.get('alive') == 'working' else 'idle', 'source': 'agents'})
    for p in phone_rows(ctl):
        pm = (phone_models or {}).get(p['device']) or ''
        if pm:
            p['model'], p['model_called'], p['model_called_from'] = pm, pm, 'the hub devices route'
            p['provider'] = _prov_of(pm)
        out.append(p)
    out.extend(gh_rows or [])
    return out


def census_of(workers, now=None, sources=None):
    """per class {n, working, source, read_at} plus total, computed from workers. CENSUS-OUTPUT: on workers mark_output
    marked, 'working' also needs output in the last hour, and 'up_no_output' counts those up (or at work) without it"""
    now = time.time() if now is None else now
    at = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))
    srcs = {'lead': 'agents', 'paid_seat': 'agents', 'free_seat': 'agents', 'phone_seat': 'agent_ctl seats'}
    srcs.update(sources or {})
    c = {}

    def count(ws, source):
        got = {'n': len(ws), 'working': sum(1 for w in ws if w['state'] == 'working' and w.get('output', True)),
               'source': source, 'read_at': at}
        if any('output' in w for w in ws):
            got['up_no_output'] = sum(1 for w in ws if (w['state'] == 'working' or w.get('up')) and not w.get('output', True))
        return got
    for k in WORKER_CLASSES:
        c[k] = count([w for w in workers if w['class'] == k], srcs.get(k, ''))
    ps = c.get('phone_seat')
    if ps is not None:                                 # PHONE-UP: seats up (beat < 2 min) beside seats on a card ('working')
        ps['up'] = sum(1 for w in workers if w['class'] == 'phone_seat' and w.get('up'))
        if ps['up'] and not ps['working']:
            ps['note'] = 'waiting for cards (the queue is empty)'
    c['total'] = count(workers, 'workers')
    return c


def census_check(workers, agents, ctl, yml):
    """each class's table count against its own live source: phone seats from the seats the phones report, github agents
    from the workflow file's own jobs, seats from the agent_ctl / agents rows. -> (lines, all_agree)"""
    have = {k: sum(1 for w in workers if w['class'] == k) for k in WORKER_CLASSES}
    runners, amax, _dm = gh_capacity(yml)
    names = {c.get('name') for c in ctl or [] if c.get('harness') != 'phone'}
    seat_rows = [a for a in agents or [] if a.get('harness') != 'phone' and not is_gh_slot_row(a.get('name'))
                 and (not names or a['name'] in names)]   # a ctl read naming laptop seats is the live roster (a stale row absent from it drops out);
    # a phone-only ctl says nothing about them, so the cached agents stand
    src = {'phone_seat': sum(c['seats'] for c in ctl or [] if isinstance(c.get('seats'), int)),
           'github_agent': len(runners) * amax,
           'lead': sum(1 for a in seat_rows if a['name'] in ('engine', 'site', 'bot')),
           'paid_seat': sum(1 for a in seat_rows if a['name'] not in ('engine', 'site', 'bot') and a.get('fleet') == 'paid'),
           'free_seat': sum(1 for a in seat_rows if a['name'] not in ('engine', 'site', 'bot') and a.get('fleet') != 'paid')}
    lines, ok = [], True
    for k in WORKER_CLASSES:
        agree = have[k] == src[k]
        ok = ok and agree
        lines.append('%s table %d source %d%s' % (k, have[k], src[k], '' if agree else ' DIFFERS'))
        if not agree:
            lines.append('CENSUS MISMATCH %s table %d source %d' % (k, have[k], src[k]))
    lines.append('CENSUS MATCH' if ok else 'CENSUS MISMATCH')
    return lines, ok


def _norm_model(m):
    s = str(m or '').split(' · ')[0].strip().lower()
    return s.split('/')[-1].replace(':free', '')


def best_free(router, harness):
    """(model, score) the strongest free route for a harness: free models of the harness's reach (http for phone/hermes/loop,
    opencode-cli for opencode) scored by the best route entry that names them"""
    reach, classes = (('opencode-cli', ('free', 'go-free')) if harness == 'opencode' else ('http', ('free',)))
    free = {(m.get('provider'), m.get('model')) for m in (router or {}).get('models') or []
            if isinstance(m, dict) and m.get('reach') == reach and m.get('class') in classes}
    best = (None, -1.0)
    for entries in ((router or {}).get('routes') or {}).values():
        for e in entries or []:
            if not isinstance(e, dict):
                continue
            sc = e.get('score')
            if (e.get('provider'), e.get('model')) in free and isinstance(sc, (int, float)) and sc > best[1]:
                best = (e.get('model'), float(sc))
    return best


def _score_of(router, model):
    n = _norm_model(model)
    sc = -1.0
    for entries in ((router or {}).get('routes') or {}).values():
        for e in entries or []:
            if isinstance(e, dict) and _norm_model(e.get('model')) == n and isinstance(e.get('score'), (int, float)):
                sc = max(sc, float(e['score']))
    return sc


def model_gap(workers, router):
    """'GAP <id> uses X, best Y' for each free worker below the strongest free route of its harness, then 'MODEL GAP <n>'"""
    lines, best = [], {}
    for w in workers:
        if w['class'] not in FREE_WORKER_CLASSES:
            continue
        h = w.get('harness') or ''
        if h not in best:
            best[h] = best_free(router, h)
        bm, bs = best[h]
        cur = w.get('model_called') or w.get('model') or ''
        if bm and _norm_model(cur) != _norm_model(bm) and _score_of(router, cur) < bs:
            lines.append('GAP %s uses %s, best %s' % (w['id'], cur or 'unknown', bm))
    lines.append('MODEL GAP %d' % len(lines))
    return lines


def src_called(names, now=None):
    """{name: model} the model actually called in the last hour, from tools/last_model.py (a phone: the hub devices route)"""
    now = time.time() if now is None else now
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import last_model as LM                                            # noqa: N812
    out = {}
    for n in names:
        rec = LM.last_model(n) or {}
        at_s = _utc_s(rec.get('at') or '')              # offset-aware: +02:00 is not UTC (a naive stamp reads as UTC)
        if at_s is None:
            continue
        age = now - at_s
        if rec.get('model') and 0 <= age <= 3600:
            out[n] = rec['model']
    return out


def src_router():
    with open(ROUTER_FILE, encoding='utf-8') as f:
        return json.load(f)


def workers_block(agents, ctl, now, src, got, made=None):
    """-> (workers, census): injectable like every source (src['gh'], src['called'], src['phone_models']); a planted table reads no network"""
    planted = 'board' in src                        # build()'s own definition: any other src keys alone plant nothing
    gh = src['gh'] if 'gh' in src else (got('github', gh_slots) if not planted else {'rows': [], 'source': 'github: not read'})
    gh = gh or {'rows': [], 'source': 'github: no read'}
    if 'called' in src:
        called = src['called']
    elif planted:
        called = {}
    else:
        called = got('last_model', src_called, [a['name'] for a in agents if a.get('harness') != 'phone']) or {}
    pmodels = src['phone_models'] if 'phone_models' in src else \
        ({} if planted else (got('phone_models', src_called, [c['name'] for c in ctl or [] if isinstance(c.get('seats'), int)]) or {}))
    w = build_workers(agents, ctl, gh['rows'], called, pmodels)
    return mark_output(w, made), census_of(w, now, {'github_agent': gh['source']})


# ---- routing ----------------------------------------------------------------------------------------------------
FILE_IN_TEXT = re.compile(r'\b(?:tools|studies|portfolio_sim)/[A-Za-z0-9_./-]+\.(?:py|mjs|js)\b')
LANDED_LINE = re.compile(r'LANDED\s+([A-Za-z0-9_.-]+)/(\S+)\s+[0-9a-f]{7,40}\s+as\s+([0-9a-f]{7,40})')


def brief_files(row, cap=6):
    """CONTEXT-ROUTE (1): the repo code files a row's brief names (first-seen order, capped). No brief, unreadable
    brief, or no path-shaped word -> [] (rank() then routes exactly as before). Absolute brief_rel is accepted (selftest)."""
    rel = str(row.get('brief_rel') or '')
    if not rel:
        return []
    path = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
    try:
        text = open(path, encoding='utf-8').read()[:40000]
    except OSError:
        return []
    out = []
    for m in FILE_IN_TEXT.findall(text):
        if m not in out:
            out.append(m)
        if len(out) >= cap:
            break
    return out


def src_file_ctx(seat_names, days=7, now=None, lander_lines=None, repo=None, cap=60):
    """CONTEXT-ROUTE (1): {file: (seat, landed epoch)} from the ENGINE REPO LANDER'S OWN LINES, never from git author
    names (measured 11-17 09:3xZ: every seat commits under one machine identity - atlas's own commit reads
    'router1 <router1@bull4life.local>' - so author cannot say who; 'B4L Work' merge subjects carry no branch either).
    Each 'LANDED <seat>/<branch> <sha> as <merge>' line DOES: the branch prefix through branch_agent() (the siteb
    alias already mapped) is the seat, and the merge commit's first-parent diff lists the files it landed. Only seats
    in the table keep a file (a stranger prefix gets nothing); newest land wins. The last `cap` distinct logged merges
    are considered, and only commits dated inside `days` contribute. Read-only; a missing git or sha gives no context."""
    import subprocess
    if cap <= 0:
        return {}
    now = time.time() if now is None else now
    repo = repo or ROOT
    seats = {str(s) for s in seat_names or []}
    lines = list(lander_lines) if lander_lines is not None else src_lander()
    want = {}                                  # merge prefix -> seat, newest log order kept
    merges = set()
    for ln in reversed(lines):
        m = LANDED_LINE.search(str(ln))
        if not m or m.group(3) in merges:
            continue
        merge = m.group(3)
        merges.add(merge)
        seat = branch_agent(m.group(1))
        if seat in seats:
            want[merge] = seat
        if len(merges) >= cap:
            break
    ctx = {}
    for pre, seat in want.items():
        try:
            p = subprocess.run(['git', '-C', repo, 'show', '--name-only', '--format=%ct', '-m', '--first-parent', pre],
                               capture_output=True, text=True, timeout=20)
            out = (p.stdout or '').splitlines()
            ct = float(out[0]) if out and str(out[0]).strip().isdigit() else 0.0
            files = []
            for f in out[1:]:
                f = f.strip()
                if f.isdigit():                # the second parent's header: the first-parent diff is done
                    break
                if f.endswith(('.py', '.mjs', '.js')):
                    files.append(f)
        except Exception:                      # noqa: BLE001
            continue
        if not ct or now - ct > days * 86400.0:
            continue
        for f in files:
            prev = ctx.get(f)
            if prev is None or ct > prev[1]:
                ctx[f] = (seat, ct)
    return ctx


PROJ_DAYS = 1.0                          # CONTEXT-ROUTE (2): the 24 h a landed row keeps its seat's project context
PROJ_TITLE_RE = re.compile(r'^\[D\d+\]\s*')


def project(row):
    """CONTEXT-ROUTE (2): the project a row belongs to - ONLY tagged from lane, title shape and brief_rel prefix,
    never guessed (an untagged row reads 'none' and ranks exactly as before).
    -> 'engine' | 'suite' | 'bot' | 'none'"""
    lane = str(row.get('lane') or '').strip().lower()
    title = str(row.get('title') or '')
    rel = str(row.get('brief_rel') or '')
    if lane in ('site', 'cc') or title.startswith('CC-'):
        return 'suite'                                   # lane site/cc rows and CC-* titles are the Suite repo's
    if lane == 'bot':
        return 'bot'
    m = HEALTH_SEAT_RE.match(title)
    if m:                                                # a HEALTH row names its owner: bot/vultr, site, engine
        return {'bot': 'bot', 'site': 'suite', 'engine': 'engine'}.get(m.group(1), 'none')
    base = PROJ_TITLE_RE.sub('', title)
    if base.startswith('FREE-'):
        return 'engine'                                  # FREE-* rows are the engine repo's fleet work
    if lane == 'engine' or rel.startswith('engine/'):
        return 'engine'
    if base.startswith('CC-') or lane == 'cc' or rel.startswith('site/') or rel.startswith('cc/'):
        return 'suite'
    return 'none'


def src_proj_ctx(seat_names, days=PROJ_DAYS, now=None, lander_lines=None, site_raw=None, repo=None, site_repo=None, cap=40):
    """CONTEXT-ROUTE (2): {project: {seat: newest landed epoch}} from the two lander logs the table ALREADY reads -
    the engine lander's 'LANDED <seat>/<branch> <sha> as <merge>' lines give 'engine', and site_land's
    'site_land: trying <br> <sha> (row -)' paired with its 'LANDED n on base: <br>, ...' lines give 'suite'.
    The freshness is measured, not assumed: the engine merge sha and the suite READY sha each get their commit
    date from their own repo (an unresolvable sha is no context, never an error - the src_file_ctx rule). Only
    seats in the table keep a project; the newest land per seat wins. Read-only and injectable: the selftest hands
    its own lines and a dead repo path, so it never runs git."""
    import subprocess
    now = time.time() if now is None else now
    repo = repo or ROOT
    site_repo = site_repo or SUITE_REPO
    seats = {str(s) for s in seat_names or []}

    def ct_of(pre, r):
        try:
            p = subprocess.run(['git', '-C', r, 'show', '-s', '--format=%ct', pre],
                               capture_output=True, text=True, timeout=20)
            s = (p.stdout or '').strip()
            return float(s) if s.isdigit() else 0.0
        except Exception:                                # noqa: BLE001 - no git there: no context
            return 0.0

    ctx = {}
    lines = list(lander_lines) if lander_lines is not None else src_lander()
    want = {}                                            # merge prefix -> seat, newest log order kept
    for ln in reversed(lines):
        m = LANDED_LINE.search(str(ln))
        if not m:
            continue
        seat = branch_agent(m.group(1))
        if seat in seats and m.group(3) not in want:
            want[m.group(3)] = seat
        if len(want) >= cap:
            break
    for pre, seat in want.items():
        ct = ct_of(pre, repo)
        if ct and now - ct <= days * 86400.0:
            e = ctx.setdefault('engine', {})
            if ct > (e.get(seat) or 0.0):
                e[seat] = ct
    raw = list(site_raw) if site_raw is not None else src_site_lander()
    tried = {}
    for ln in raw:
        m = SITE_TRY_RE.search(ln)
        if m:
            tried[m.group(1)] = m.group(2)
    for ln in raw:
        m = SITE_LANDED_RE.search(ln)
        if not m:
            continue
        for br in [b.strip() for b in m.group(1).split(',')]:
            sha, seat = tried.get(br), branch_agent(br.split('/')[0])
            if not sha or seat not in seats:
                continue
            ct = ct_of(sha, site_repo)
            if ct and now - ct <= days * 86400.0:
                s = ctx.setdefault('suite', {})
                if ct > (s.get(seat) or 0.0):
                    s[seat] = ct
    return ctx


GH_ID_RE = re.compile(r'\bGH-\d+\b')
LOOK_PATH_RE = re.compile(r'\.svelte\b|\.css\b|apps/ui/src/routes/|(?<![\w-])web/', re.I)


def is_visual(row):
    lane = str(row.get('lane') or '')
    if lane == 'site':
        # GH-LOOK-ONLY (site + engine 12-08): a lane-site GH row (SUITE GH-029: hub tests, GH-054: retire tools) is a look
        # only when its title has a look word or its title/brief_rel names a look path; the rest go to the fleet's builders.
        # A lane-site row with no GH id stays visual as before (site's own Suite rows).
        title = str(row.get('title') or '')
        if GH_ID_RE.search(title):
            return (VISUAL_RE.search(title.lower()) is not None
                    or LOOK_PATH_RE.search(title + ' ' + str(row.get('brief_rel') or '')) is not None)
        return True
    if lane == 'free':
        # FREE-NOT-VISUAL (engine 11-17 04:32Z, "build it"): a row in the free lane is a free seat's, never site/site2 only.
        # Tonight's title words sent four free rows to the leads, each read and declined: OFF-METERS ("page"), RSI-CARD
        # RS900013 ("no-look-ahead"), RS900008 ("LIGHTWEIGHT CHARTS"). The words route only rows with no lane or another lane.
        return False
    return VISUAL_RE.search(str(row.get('title') or '').lower()) is not None


EXCLUDE_FILE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'route_exclude.json')


def never_route(path=None):
    """ROUTE-EXCLUDE (the admin 11-15 06:3xZ: "you are not allowed to use engine helper 3 and 4 or fable"): agents the router
    never picks, read from a JSON list the lead edits ({"never": [...], "why": ...}), so an order needs no code change.
    FIX-1117 (M1 twin, t_2611172316531fa7e7): a hand-mis-edited row (a nested list, a scalar) raised TypeError through set()
    - unhashable - which NO caller caught; read only the string rows and fail open, the same rule dm_keep.parked follows."""
    try:
        d = json.load(open(path or EXCLUDE_FILE, encoding='utf-8'))
        never = d.get('never') if isinstance(d, dict) else d
        return {x for x in never if isinstance(x, str)} if isinstance(never, (list, tuple)) else set()
    except (OSError, ValueError):
        return set()


def seats_away(hub=None, doc=None):
    """SEAT-AWAY (site 12-06, live since the hub's 15:36Z restart, DM 99315): the hub answers 409 to a row given, assigned or
    ROUTED to a seat that is away or asleep - GET /api/v2/seat_away: {away: [{seat, until, why}], asleep: [{seat, why}]} - so
    the router leaves those seats out of every pick (and ROUTE-STICKY lets their held routes go elsewhere). A read that fails
    is no list (an empty set, fail open as never_route): a hub hiccup never stops routing, and the hub's own 409 still guards
    the write."""
    try:
        d = doc if doc is not None else (hub or _hub()).call('/api/v2/seat_away', tries=1)
    except Exception:                                               # noqa: BLE001 - fail open
        return set()
    if not isinstance(d, dict):
        return set()
    out = set()
    for k in ('away', 'asleep'):
        for x in d.get(k) or ():
            if isinstance(x, dict) and isinstance(x.get('seat'), str) and x['seat'].strip():
                out.add(x['seat'].strip())
    return out


def never_route_free(path=None):
    """ROUTE-NO-FREE (engine_helper 11-19, row t_2611191514520b0c5f; engine's DM 80547: "the free-lane judge cards stay
    with the phones"): seats named in route_exclude.json's "no_free" list are never routed a lane-free row. They still get
    every other row. Measured 11-19 14:1x-15:1xZ: four ROUTED DMs put 9 free-lane cards on engine_helper, each one woke the
    seat only to decline it. Same file, same fail-open reading as never_route."""
    try:
        d = json.load(open(path or EXCLUDE_FILE, encoding='utf-8'))
        nf = d.get('no_free') if isinstance(d, dict) else None
        return {x for x in nf if isinstance(x, str)} if isinstance(nf, (list, tuple)) else set()
    except (OSError, ValueError):
        return set()


# TEXT-TO-PHONES (engine 11-20): the phones exist to take the free lane's text cards. A laptop seat that takes one
# competes with the phones and loads the laptop (11-19: the laptop froze for hours under seat and test load). While the
# phones produce output - a phone seat claimed or answered a row in the last round.STALL_MIN minutes, read the way
# round.phones_stalled reads it - a phone card goes to no laptop seat: never_for names every non-phone seat for it, so
# rank offers it to phone seats only and hold_routed lets go of one routed to a laptop seat earlier. When the phones go
# quiet the old routing stands, so a dead phone never strands the lane.
PHONE_CARD_MARK = '[D3] RSI-CARD'
PHONES_LIVE_MIN = 15           # round.STALL_MIN, when round.py cannot be read


def phone_card(row):
    """True for a free-lane card the phones take: '[D3] RSI-CARD ... [TEXT] ... as a layer ...', or any card
    round.fleet_takeable calls phone work (the marks tools/phone_dispatch.py really takes). fleet_takeable counts EVERY
    row when phone_dispatch cannot be read; that would keep all free work off the laptop, so then only the TEXT rule
    decides. The TEXT rule needs BOTH phrases, as fleet_takeable, free_flow.phone_takeable and text_layer_land read a
    layer card: a '[TEXT]' title with no ' as a layer' is no phone's card, and barring the laptop from it strands it.
    A row another (non-phone) seat is assigned is no phone card either: phone_dispatch's text_rows and judge_rows leave
    another seat's row alone, so barring the laptop from it would leave it to nobody (a ROUTE-ORPHANS row)."""
    if str((row or {}).get('lane') or '') != 'free':
        return False                                # phone_dispatch reads the free lane only: another lane is no phone's
    who = str(row.get('assignee') or '')
    if who and not who.startswith(PHONE_PREFIX):
        return False
    t = str(row.get('title') or '')
    if t.startswith(PHONE_CARD_MARK) and '[TEXT]' in t and ' as a layer' in t:
        return True
    try:
        import phone_dispatch  # noqa: F401
        import round as RD
        return bool(RD.fleet_takeable(row))
    except Exception:                               # noqa: BLE001 - no phone marks to read: the TEXT rule alone
        return False


def _utc_s(at):
    if not isinstance(at, str) or len(at) < 19 or at[10] != 'T':
        return None
    try:
        stamp = datetime.fromisoformat(at.replace('Z', '+00:00'))
    except ValueError:
        return None
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=timezone.utc)
    seconds = stamp.timestamp()
    return int(seconds) if seconds.is_integer() else seconds


def live_min():
    """the phones' live window in minutes: round.STALL_MIN, PHONES_LIVE_MIN when round.py cannot be read"""
    try:
        import round as RD
        return float(RD.STALL_MIN)
    except Exception:                               # noqa: BLE001
        return float(PHONES_LIVE_MIN)


def phones_live(rows, now=None):
    """True when a phone seat claimed or answered a row in the last round.STALL_MIN minutes: the newest claimed_at or
    updated_at of a row whose assignee starts with 'phone', the read round.phones_stalled makes of the phones' output.
    No phone row at all is not live (round's 'dead phone' case): the laptop seats keep the cards then."""
    last = [t for r in rows or () if str(r.get('assignee') or '').startswith(PHONE_PREFIX)
            for t in (_utc_s(r.get('claimed_at')), _utc_s(r.get('updated_at'))) if t]
    now = time.time() if now is None else now
    return bool(last) and now - max(last) < live_min() * 60


# PHONE-LANES-LIVE (ROUTE-COVERAGE, engine 11-28 08:1xZ, measured): TEXT-TO-PHONES barred every laptop and desktop seat
# from EVERY phone card while ANY phone lane was live. phone_card follows phone_dispatch.py's three lanes (review, text,
# judge), but the phones that run now are the b4l-seat app, whose Cards.isPhoneCard takes research, [TEXT]-layer and judge
# cards and never a FREE-REVIEW (APP-ROUTE-TRUTH item 4: the review needs the repo), and phone_dispatch.py, the review
# lane's one consumer, ran on no machine. Measured on the board at 08:0xZ: the phones closed 883 RSI-CARD cards in 12 h and
# 0 FREE-REVIEW cards in 36 h, while route --dry ranked 0 of 64 open rows - 57 of them FREE-REVIEW cards 0.2-24.7 h old,
# each barred from every seat by the text lane's liveness (the backlog voids them at 24 h). A lane is the phones' only
# while a phone seat claimed or answered a card OF THAT LANE in the live window; a lane the phones do not take routes as
# it did before TEXT-TO-PHONES. A caller whose table has no 'phone_lanes' keeps the old reading.
PHONE_LANES = ('review', 'text', 'judge')


def phone_lane(row):
    """the phone lane a card is in - 'review', 'text' or 'judge', phone_dispatch.phone_lane_title's three, in its order - or
    None. The '[TEXT] ... as a layer' card is 'text' (round.fleet_takeable's one clause of its own)."""
    t = str((row or {}).get('title') or '')
    if '[TEXT]' in t and ' as a layer' in t:
        return 'text'
    try:
        import phone_dispatch as PD
        if PD.lane_review(t):
            return 'review'
        if PD.lane_text(t):
            return 'text'
        if PD.lane_judge(t):
            return 'judge'
    except Exception:                               # noqa: BLE001 - no phone marks to read: no lane (phone_held keeps the bar)
        return None
    return None


def phone_lanes_live(rows, now=None):
    """PHONE-LANES-LIVE: the lanes a phone seat claimed or answered a card of in the last round.STALL_MIN minutes - the
    phones_live read, split by the card's lane"""
    now = time.time() if now is None else now
    out = set()
    for r in rows or ():
        if not str(r.get('assignee') or '').startswith(PHONE_PREFIX):
            continue
        last = [t for t in (_utc_s(r.get('claimed_at')), _utc_s(r.get('updated_at'))) if t]
        if last and now - max(last) < live_min() * 60:
            ln = phone_lane(r)
            if ln:
                out.add(ln)
    return out


def phone_held(row, table):
    """TEXT-TO-PHONES: True when `row` is a phone card the phones are taking now - the phones are live and, when the table
    carries 'phone_lanes' (PHONE-LANES-LIVE), a phone took a card of this row's lane in the live window. A card of no known
    lane keeps the bar (the old reading)."""
    if not table.get('phones_live') or not phone_card(row):
        return False
    lanes = table.get('phone_lanes')
    if lanes is None:
        return True
    ln = phone_lane(row)
    return ln is None or ln in lanes


def phone_barred(name, row, table):
    """TEXT-TO-PHONES: True when `name` is a laptop (non-phone) seat and `row` is a phone card while the phones are live.
    never_for bars the seats from rank and hold_routed; idle_pull and the silence strike's wake read this, so neither
    DMs a laptop seat (or its lead) to claim a phone card routed to it before the phones went live."""
    return bool(name) and not str(name).startswith(PHONE_PREFIX) and phone_held(row, table)


def never_for(row, table):
    """the agents this row may not go to: the never list, plus the no_free list when the row is lane-free, plus every
    laptop (non-phone) seat for a phone card while the phones are live (TEXT-TO-PHONES), plus the seats that already
    FAILED this row (CONTEXT-ROUTE (3): the route_state's '_failed', read into the table's 'failed' - rank() skips a
    failed seat exactly like a never-listed one, hermetically: the state file, never a hub read)"""
    never = set()
    for _, part in never_parts(row, table):
        never |= part
    return never


def _area_refused(row, table):
    """AREA-ROUTE: [(seat, 'outside area <x>')] - the seats whose lead area is not the row owner's (tools/areas.py).
    table['areas'] (a test or a caller) wins over the file; a missing module or map fails open: nobody is refused."""
    try:
        import areas as _areas
    except Exception:
        return []
    names = [a.get('name') for a in table.get('agents') or [] if a.get('name')]
    return _areas.refused(row, names, table.get('areas'))


def area_parts(row, table):
    """the AREA-ROUTE bar, one part per owner area so BAR_ORDER can name it"""
    by = {}
    for name, why in _area_refused(row, table):
        by.setdefault(why, set()).add(name)
    return list(by.items())


def suggest_skipped(table, row):
    """AREA-ROUTE: [(seat, 'outside area <x>')] for the CLI suggest - rank() lists only the seats that passed"""
    return _area_refused(row, table)


def never_parts(row, table):
    """never_for, part by part, in the order ROUTE-WHY names a bar: [(why, the seats it bars)]. route_rows hands a row's
    declined/expired/cooled seats in the table's 'gave' (ROUTE-WHY: named apart from the never list)."""
    parts = [('route_exclude never', set(table.get('never') or ())), ('declined, expired or cooled here', set(table.get('gave') or ()))]
    if str(row.get('lane') or '') == 'free':
        parts.append(('lane free: a paid seat (no_free)', set(table.get('no_free') or ())))
        # FREE-NOT-LEADS (site 11-23 03:27Z, FIX 83147): engine's new EXPERTISE tier sent two lane-free rows (a FREE-MUTATE
        # card, a phone judge card) to site by her code score. Free work stays on the free seats and the phones: the leads
        # and the live bot (NO_FILLER) never take a lane-free row, whatever a config list says.
        parts.append(('lane free: a lead or the bot', set(NO_FILLER)))
    if phone_held(row, table):                      # PHONE-LANES-LIVE: only a lane the phones are taking now
        parts.append(('the phones take this lane now', {a.get('name') for a in table.get('agents') or []
                                                        if a.get('name') and not str(a.get('name')).startswith(PHONE_PREFIX)}))
    parts.extend(area_parts(row, table))
    fl = (table.get('failed') or {}).get(row.get('id'))
    parts.append(('failed this row before', {x for x in fl if isinstance(x, str)} if isinstance(fl, (list, tuple)) else set()))
    return parts


DEPTH_MAX = 3
# FAMILY-TAKERS (engine 11-20 17:4xZ, engine_helper2's FIX): a family whose acceptance runs through a door only some seats
# hold is offered only to them. RSI-SEED's acceptance is two full-history screens through the one-at-a-time CPU screen
# door that atlas runs in sequence (atlas holds 112 of 125); when atlas sat at DEPTH_MAX the row fell through to
# engine_helper2, which cannot take it, and waited 3 h for ROUTED-SILENCE-STRIKE (7 rows on 11-20, e.g. t_26112012201610f967
# routed 13:00Z, re-routed to atlas 16:15Z). Now such a row waits for a taker instead of going to a seat that declines it.
FAMILY_TAKERS = {'RSI-SEED': ('atlas',)}
# FREE-ONLY (engine 11-21, the admin 1:5x AM local: "you killing atlas again, we didn't learn? ... any gain in it or a
# useless task that burns him?"): atlas spent 312 model calls and 80.9M input tokens (03:44-06:50Z) on a machine-minted
# 'FREE-REVIEW cap-audit-cut-remove' card - an independent review of a 4-day-old landed selftest change - the same shape as
# 11-19's FREE-MUTATE spin. These families are minted by the free_flow feed for the FREE fleet; a paid seat or a Claude
# helper is never offered one. With no free seat up they wait, and the backlog rule voids them at 24 h.
FREE_ONLY_FAMILIES = ('FREE-REVIEW', 'FREE-MUTATE', 'QUALITY-REVIEW', 'QUALITY-MUTATE')
NOT_FOR_FREE_CARDS = ('atlas', 'forge', 'polaris', 'capella', 'antares', 'gemini_paid', 'opencode1', 'opencode2', 'opencode3',
                      'engine_helper', 'engine_helper2', 'fable')
NO_FILLER = ('engine', 'site', 'site2', 'bot', 'engine_standin')   # ROUTE-DEPTH-CAP: the leads and the live bot are never the filler
# PHONE-STUDY (engine 11-17 10:0xZ, polaris's measure): the app phones closed commit reviews 'VERDICT: OK' in 12 s with no
# repo - 30+ such rows today - so no family is ROUTED to an app phone; the app pulls unassigned study cards itself.
# A phone CODE seat (a name ending in _code: phone_s23_code, Hermes in Termux with its own clone) takes rows like any seat.
PHONE_FAMILIES = ()

# NO-SELF-REVIEW (engine 11-16, measured): a FREE-REVIEW row names the commit it reviews, and the router offered
# 'FREE-REVIEW rsi-meter-laptop-the: an independent review of e7a37fec' to another seat while the SAME rule offered
# 'FREE-REVIEW free-kill-live-workflows: an independent review of 90089b54' to capella, who wrote 90089b54 - a self-review
# wearing the label of an independent one, worth less than no review because it closes the row. The commit's OWN author is
# never offered its review row, on the route (rank, hold_routed) or in the knock (free_flow.wake).
REPO = os.path.expanduser(os.environ.get('B4L_ENGINE_REPO') or '~/Desktop/bull4life_engine_v9')
REVIEW_OF = re.compile(r'FREE-REVIEW\b.*: an independent review of ([0-9a-f]{7,40})\b')
# the hub's seat names against the git names our commits carry (the 11-16 star rename: opencode1-3 are polaris/capella/antares)
ALIAS = {'opencode1': 'polaris', 'opencode2': 'capella', 'opencode3': 'antares',
         'orion': 'orion', 'lyra': 'lyra', 'vega': 'vega',
         'router1': 'rigel', 'router2': 'deneb', 'router3': 'altair', 'router4': 'sirius'}


def _who(s):
    """a name as one token: 'opencode2@b4l', 'Opencode2', 'open-code 2' all read the same"""
    return re.sub(r'[^a-z0-9]', '', str(s or '').lower())


JUDGE_OF = re.compile(r'\bJUDGE\s+([A-Za-z][A-Za-z0-9_]*)\b')


LANDER_IDENTITIES = ('rigel', 'router1', 'router2', 'router3', 'router4', 'b4lsuite', 'b4l', 'engine', '')
# LAYER-AUTHOR-BY-GIT (forge's FIX for atlas's 17:20Z report): a landed layer's ADD commit is sometimes the LAND commit,
# authored by the landing machinery (measured: ff101ef6, "s2_wick_reject_amp: ... (row t_2611170501544d8d90)", was
# committed by router1/rigel although the seat that wrote it was atlas). Git then names the lander, not the author, so a
# lander identity is treated as "no author": nobody is excluded, and the row is routed as before - never a false
# exclusion of the lander. The seat is on the board (its authoring row's READY note), which is where the row's creator
# has to carry it; this function answers only what git can prove.


_GIT_AUTHOR = {}                 # (repo, args) -> the answer: a repeated read of the same sha costs nothing


def _git_author(repo, args):
    """the normalized author the git arguments name, or '' (git refused, or the answer is empty)"""
    key = (repo, tuple(args))
    if key in _GIT_AUTHOR:
        return _GIT_AUTHOR[key]
    try:
        r = subprocess.run(['git', '-C', repo, 'log', '-1', '--format=%an%x00%ae'] + list(args),
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=30)
    except (OSError, subprocess.SubprocessError):
        return ''
    if r.returncode != 0 or not (r.stdout or '').strip():
        return ''
    name, _, email = (r.stdout or '').strip().partition('\x00')
    who = _who(name) or _who(str(email).split('@')[0])     # the commit's name first, then its email's own part
    who = ALIAS.get(who, who)
    who = '' if who in LANDER_IDENTITIES else who
    if len(_GIT_AUTHOR) < 20000:
        _GIT_AUTHOR[key] = who
    return who


# ADDED-INDEX (forge's FIX for the route job's 300 s timeout, row t_261120184959e11655): the router asks who WROTE a layer
# once per routed and once per free row, and the first shape of that answer (the file's ADD commit) was read with its own
# `git log` per path - measured 8 to 10 subprocesses a row, ~50 ms each on the laptop's history, so a pass over ~500 rows
# could not finish inside the job's 300 s limit and NO row has been routed since 19:18Z. One pass answers the whole run
# instead: `git log --diff-filter=A --name-only` over the two trees the answer can come from (7 s, 0.2 MB, 238 records),
# and a path that is not in its answer was never tracked there - which is the answer, not a lost read.
ADDED_TREES = ('studies/layers/', 'studies/out/layer_screens/')
_ADDED_INDEX = {}                # repo -> {path: (author, row id)}: built once per process per repo
_LAYER_RECORDS = {}              # repo -> {layer: [record paths]}: ONE scan of the folder, never one per row
_LAYER_AUTHOR = {}               # (repo, layer) -> the seat that wrote it (only a positive answer is kept)


def _added_index(repo):
    """{path: (the normalized author of the latest commit that added it, its '(row t_...)' token or '')} for tracked paths
    under ADDED_TREES, from ONE git call. An author on the LANDER list is kept as '' (the lander wrote it on a seat's
    behalf, so git cannot name the author) and the row token answers instead. A failed read caches nothing."""
    if repo in _ADDED_INDEX:
        return _ADDED_INDEX[repo]
    idx = {}
    try:
        r = subprocess.run(['git', '-C', repo, 'log', '--diff-filter=A', '--name-only',
                            '--format=%x01%an%x00%ae%x00%B%x02', '--'] + list(ADDED_TREES),
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
    except (OSError, subprocess.SubprocessError):
        return idx
    if r.returncode != 0:
        return idx
    for chunk in (r.stdout or '').split('\x01')[1:]:
        name, _, rest = chunk.partition('\x00')
        email, _, rest = rest.partition('\x00')
        body, _, files = rest.partition('\x02')
        who = _who(name) or _who(str(email).split('@')[0])
        who = ALIAS.get(who, who)
        if who in LANDER_IDENTITIES:
            who = ''
        m = ROW_TOKEN.search(body or '')
        rid = m.group(1) if m else ''
        for line in files.splitlines():
            p = line.strip()
            if p:
                idx.setdefault(p, (who, rid))             # git log walks the additions newest first
    _ADDED_INDEX[repo] = idx
    return idx


def _author_of_path(repo, path, idx=None):
    """the seat that wrote a path: the author of its ADD commit, else - when a LANDER committed it - the seat the commit's
    '(row t_...)' token names on the board. '' when it names nobody: nobody is excluded and the lane never blocks."""
    e = (idx if idx is not None else _added_index(repo)).get(path)
    if not e:
        return ''
    who, rid = e
    if who:
        return who
    if not rid:
        return ''
    seat = _who(_board_seat(rid))
    seat = ALIAS.get(seat, seat)
    return '' if seat in LANDER_IDENTITIES else seat


def _who_of_path(repo, path):
    """the author of the commit that ADDED a file, answered from the one-pass index (the ADD commit, never the merge that
    landed it: a landed layer's newest commit is the LANDER's, and reading that would exclude the wrong seat)."""
    return _author_of_path(repo, path)


def _records_of_layer(repo, layer):
    """the screen records that name `layer` in their own `layer` field - the file name may carry the card id instead
    (LZ809001_3m.json names rs905373_method3_range). ONE scan of the folder per process: the router used to list and read
    into it for every JUDGE row of every pass."""
    if repo not in _LAYER_RECORDS:
        got, root = {}, os.path.join(repo, 'studies', 'out', 'layer_screens')
        try:
            names = sorted(os.listdir(root))
        except OSError:
            names = []
        for n in names:
            if not n.endswith('.json'):
                continue
            try:
                with open(os.path.join(root, n), encoding='utf-8') as fh:
                    head = fh.read(4000)                       # the layer field sits at the top of these records
            except OSError:
                continue
            m = re.search(r'"layer"\s*:\s*"([^"]+)"', head)
            if m:
                got.setdefault(m.group(1), []).append('studies/out/layer_screens/' + n)
        _LAYER_RECORDS[repo] = got
    return _LAYER_RECORDS[repo].get(layer) or []


ROW_TOKEN = re.compile(r'\(row (t_[0-9a-f]{6,})\)')
_ROW_SEAT = {}                       # row id -> the seat it names, built once per process from the board the router reads
_ROW_SEAT_AT = [0.0]
_ROW_SEAT_HUB = {}                   # BOARD-SMALL: row id -> the seat the hub named for a row the board read does not hold
_ROW_SEAT_DOWN = [0.0]               # when the last one-row hub read failed: no more of them for that ttl

# PHONE-LANDED LAYERS (row t_261120151714e3c974): studies/layers/fleet/ is git-excluded (.git/info/exclude) and the phone
# lander writes ~2,100 layers a day into it - measured 19,018 files, 29 MB, 56 tracked - so the git ADD commit above answers
# NOTHING for almost every layer the fleet actually screens, and a JUDGE row for one of them could go to the seat that wrote
# it (the hole NO-SELF-REVIEW exists to close). The lander keeps its own record of what it landed (row -> path, 11,946
# entries) and the board names the row's seat: that is the same land-path rule, sourced from the lander instead of a commit.
TEXT_LAND_STATE = os.environ.get('B4L_TEXT_LAND_STATE') or os.path.expanduser(
    '~/B4L/agents/engine/text_layer_land.json')
_FLEET_ROWS = {}                     # repo -> {layer path: the row that landed it}
_FLEET_AT = [0.0]
_FLEET_TTL = 900.0


def _fleet_landed(repo, ttl=None):
    """{layer path: the row that landed it} from the phone lander's own state, re-read at most once per ttl (the file is
    1.4 MB and the lander rewrites it every 300 s). A missing or unreadable state answers {}: nobody is excluded and the
    lane never blocks."""
    ttl = _FLEET_TTL if ttl is None else ttl
    if not _FLEET_ROWS or (time.time() - _FLEET_AT[0]) > ttl:
        got = {}
        try:
            with open(TEXT_LAND_STATE, encoding='utf-8') as fh:
                st = json.load(fh)
        except (OSError, ValueError):
            st = {}
        handled = (st or {}).get('handled') if isinstance(st, dict) else None
        for rid, path in (handled or {}).items():
            p = str(path or '').replace('\\', '/').strip('/')
            if rid.startswith('t_') and p:
                got[p] = rid
        _FLEET_ROWS.clear()
        _FLEET_ROWS.update(got)
        _FLEET_AT[0] = time.time()
    return _FLEET_ROWS


def _fleet_row_of(repo, layer):
    """the row that landed `layer` in studies/layers/fleet/, or '' - the lander names the file <layer>_<sha6>.py"""
    path = 'studies/layers/fleet/%s.py' % layer
    got = _fleet_landed(repo)
    if path in got:
        return got[path]
    pre = 'studies/layers/fleet/%s_' % layer
    for p in sorted(got):
        if p.startswith(pre) and p.endswith('.py'):
            return got[p]
    return ''


def _seat_of_row(rid):
    """the seat a board row names, through the lander guard: a lander identity is 'no author', never an exclusion."""
    if not rid:
        return ''
    who = _who(_board_seat(rid))
    who = ALIAS.get(who, who)
    return '' if who in LANDER_IDENTITIES else who



def _board_seat(rid, ttl=600.0):
    """the seat a board row names: its assignee, else the holder of its claim. Read from THE BOARD (one read, cached for
    ttl), because the board is the only place a seat is named reliably - the land commits are authored by the landing
    machinery, and atlas measured that every commit's message carries its '(row t_...)' token, so the row (not the git
    author) is what says who wrote a layer. An unreadable board answers '' and nobody is excluded.

    BOARD-SEAT-WIRED (forge, row t_261120151714e3c974): this used to call `hub_read()`, a name that exists only INSIDE
    src_board() - so every read raised NameError, the guard below swallowed it, and the land-path half of NO-SELF-REVIEW
    answered '' for ever while its plants passed (they monkeypatched this very function). It now reads src_board(), whose
    snapshot carries all five statuses including 'done': a layer landed by a phone row is named by a CLOSED row, which the
    hub's open-row paging never had (measured: t_2611191851042f9c50 is phone_honor's, and the board read answered '')."""
    rid = str(rid or '')
    if not rid:
        return ''
    if not _ROW_SEAT or (time.time() - _ROW_SEAT_AT[0]) > ttl:
        try:
            rows = src_board()
        except Exception:                                # noqa: BLE001 - a lost board read never blocks the lane
            rows = []
        _ROW_SEAT.clear()
        for r in rows or []:
            k = str((r or {}).get('id') or '')
            if k and not (r or {}).get('tallied'):           # RSI-CARD-SHORT: a tally stand-in names no hub row
                _ROW_SEAT[k] = _row_seat(r)
        for k, v in _ROW_SEAT_HUB.items():               # a closed row's seat does not change: one hub read a process
            _ROW_SEAT.setdefault(k, v)
        _ROW_SEAT_AT[0] = time.time()
    if rid not in _ROW_SEAT:
        # BOARD-SMALL (the review of 8bfbd2a8): the board read holds the open rows and the rows closed in 7 days, and the row
        # that landed a layer may have closed weeks before its JUDGE row came: that one row is read from the hub, and the
        # answer, a seat or '', is cached - so NO-SELF-REVIEW still names the author of an old layer
        _ROW_SEAT[rid] = _hub_row_seat(rid, ttl)
    return _ROW_SEAT.get(rid, '')


def _row_seat(r):
    """the seat a row dict names: its assignee, else the holder of its claim"""
    return str((r or {}).get('assignee') or ((r or {}).get('claim') or {}).get('by') or '').strip()


def _hub_row_seat(rid, ttl=600.0):
    """BOARD-SMALL: the seat of ONE row read from the hub (/api/v2/tasks/<rid>). A hub answer - the row, or a refusal (no
    such row) - is kept for the process in _ROW_SEAT_HUB; a failed read answers '' and stops these reads for ttl, so a dead
    hub costs one timeout a pass, never one a row (the route job's 300 s limit). '' excludes nobody: the lane never blocks."""
    if time.time() - _ROW_SEAT_DOWN[0] < ttl:
        return ''
    try:
        d = _hub().call('/api/v2/tasks/%s' % rid, tries=1, timeout=15) or {}
    except (Exception, SystemExit) as e:                 # noqa: BLE001 - a lost read never blocks the lane (cc.die: no token)
        if type(e).__name__ != 'Refused':                # cc.Refused: the hub answered (a 4xx: no such row)
            _ROW_SEAT_DOWN[0] = time.time()
            return ''
        d = {}
    r = d.get('task', d) if isinstance(d, dict) else {}
    seat = _row_seat(r if isinstance(r, dict) and str(r.get('id') or rid) == rid else {})
    _ROW_SEAT_HUB[rid] = seat
    return seat


def _seat_by_commit_row(repo, path):
    """the seat named by the '(row t_...)' token of the commit that ADDED a path - the land-path half of NO-SELF-REVIEW.
    Measured (atlas 17:3xZ): ff101ef6's git author is router1/rigel although the seat that wrote the layer was atlas, and
    the row id sits in that commit's own message, from which the board names the seat. '' when there is no row token or no
    board answer: nobody is excluded and the lane never blocks. Answered from the ADDED-INDEX's one git pass."""
    e = _added_index(repo).get(path)
    if not e or not e[1]:
        return ''
    return _seat_of_row(e[1])


def _layer_author(layer, repo=None):
    """NO-SELF-REVIEW for a JUDGE row (atlas's FIX 17:20Z 11-20, forge's row): a JUDGE row asks whether a layer's values()
    computes what its card claims, and the layer's own author cannot give that reading - the same rule this file already
    honours for a FREE-REVIEW row. The author is read from git: the layer file in studies/layers/ or studies/layers/fleet/
    (that folder is git-excluded, so a layer that never landed has no author here, and then nobody is excluded - exactly
    like an unreadable sha, a lost read never blocks the lane), then the layer's screen record, which may be filed under
    the card id (LZ809001_3m.json names layer rs905373_method3_range) rather than under the layer's name.

    Every read here is one lookup in the ADDED-INDEX (ONE git call per process) or in the folder's own layer map (ONE scan
    per process): a pass over hundreds of JUDGE rows used to spend ~8 `git log`s a row on this and could not finish inside
    the job's 300 s limit, so it routed nothing at all (row t_261120184959e11655)."""
    repo = repo or REPO
    key = (repo, layer)
    if key in _LAYER_AUTHOR:
        return _LAYER_AUTHOR[key]
    idx = _added_index(repo)
    base = 'studies/layers/fleet/%s' % layer
    paths = ['studies/layers/%s.py' % layer, base + '.py']
    for path in paths:                                   # the layer's own file: its author, else its land commit's row
        who = _author_of_path(repo, path, idx)
        if who:
            _LAYER_AUTHOR[key] = who
            return who
    records = ['studies/out/layer_screens/%s.json' % layer] + _records_of_layer(repo, layer)
    for path in records:                                 # its screen record, under its own name or under a card id
        who = _author_of_path(repo, path, idx)
        if who:
            _LAYER_AUTHOR[key] = who
            return who
    for path in sorted(idx):                             # last: any record or hashed fleet sibling that names it
        if (path.startswith('studies/out/layer_screens/%s' % layer) and path.endswith('.json')) \
                or path.startswith(base + '_'):
            who = _author_of_path(repo, path, idx)
            if who:
                _LAYER_AUTHOR[key] = who
                return who
    who = _seat_of_row(_fleet_row_of(repo, layer))       # PHONE-LANDED: the lander's record of the row that wrote it
    if who:
        _LAYER_AUTHOR[key] = who
    return who


def review_author(title, repo=None):
    """the hub seat that WROTE the code a review row judges, as one name; '' when the row is no review row, the sha or the
    layer cannot be read, or nobody can be named (then nothing is excluded: a lost git read never blocks the lane).

    Two shapes are read, because both are a stranger's reading and neither belongs to the author:
      FREE-REVIEW ...: an independent review of <sha>    - the commit's own author
      JUDGE <layer>: ...                                  - the layer file's author (or of its screen record)"""
    m = JUDGE_OF.search(str(title or ''))
    if m:
        return _layer_author(m.group(1), repo)
    m = REVIEW_OF.search(str(title or ''))
    if not m:
        return ''
    return _git_author(repo or REPO, [m.group(1)])


# ROUTE-PASS-SLOW (12-09): the pass used to read the same things once per row - the lander's log per ready branch, origin/
# master's first-parent line per reviewed sha, the board copy per row and a ledger row's blob per needle. Each is read once
# and kept here: _FIRST_PARENT per repository, _LANDED_BY per sha, _BLOB per ledger row id, _SNAP_ROWS per board-copy file
# (keyed on its mtime, and never when B4L_BOARD_SNAPSHOT=off, so a plant always reads its own board). 149.9 s -> 21.6 s at 199
# open rows, 29.8 s at 357, same routing decisions (the t_... -> seat lines diff in 0 lines against master's pass).

_LANDED_BY = {}


_FIRST_PARENT = {}


def _first_parent_line(repo):
    """"origin/master's first-parent line, read ONCE per repository (a full walk per reviewed sha was 44 walks a pass)."""
    key = repo or REPO                                              # never abspath: a relative REPO resolved against the caller's CWD, which is the very bug phone_dispatch guards
    if key not in _FIRST_PARENT:
        r = subprocess.run(['git', '-C', key, 'rev-list', '--first-parent', 'origin/master'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
        _FIRST_PARENT[key] = set((r.stdout or '').split()) if r.returncode == 0 else set()
    return _FIRST_PARENT[key]


def _landing_merge(repo, sha):
    """the master commit that brought `sha` in: of the commits descending from it, the first on origin/master's
    first-parent line (the lander's merge), or ''. --first-parent and --ancestry-path together answer nothing for a
    commit that came in through a merge's second parent (measured on ab05f7b5), so the two lists are read apart"""
    def rl(*args):
        r = subprocess.run(['git', '-C', repo, 'rev-list'] + list(args), capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=30)
        return (r.stdout or '').split() if r.returncode == 0 else []
    try:
        # NO-SELF-REVIEW-2 (CODEX-VERIFY of 1e1a3bb9 :2115): a sha that is ITSELF on the first-parent line (a fast-forward
        # landing, or master's tip) is its own landing commit - '<sha>^..' keeps it in both lists
        full = (rl('-1', sha) or [''])[0]
        # ROOT-COMMIT (CODEX-VERIFY finding on bfece0b1, :2118): the range was written `<sha>^..origin/master`, and a ROOT
        # commit has no `<sha>^` - git refused the argument, `rl` answered nothing, and the repository's initial commit read
        # as "no landing merge" even when it sits on master's own first-parent line. The range was only a way to SHORTEN the
        # list; the full first-parent line of origin/master answers for every commit, the root included. Read once per
        # reviewed sha (this function is cached per sha by landed_by).
        line = _first_parent_line(repo)                                  # ROUTE-PASS-SLOW 12-09: one walk per repo, not per sha
        if full and full in line:
            return full
        return next((c for c in rl('--ancestry-path', '--reverse', '%s..origin/master' % sha) if c in line), '')
    except (OSError, subprocess.SubprocessError):
        return ''


_SNAP_ROWS = None
_SNAP_KEY = None


def _snapshot_rows():
    global _SNAP_ROWS, _SNAP_KEY
    off = os.environ.get('B4L_BOARD_SNAPSHOT') == 'off'              # a plant's own board: always read live
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        import board_snapshot as _bs
        key = [_bs._path()]
        try:
            key.append(os.stat(key[0]).st_mtime_ns)                   # a new board copy is a new read
        except OSError:
            key.append(None)
    except Exception:
        key = None
    if _SNAP_ROWS is not None and not off and key is not None and key == _SNAP_KEY:
        return _SNAP_ROWS                                             # ROUTE-PASS-SLOW: one hub read a pass, not one a row
    try:
        import board_snapshot as BS
        rows = BS.rows(statuses=None, lane=None, max_age_s=3600, fallback=lambda: None) or []
        if not off and key is not None:
            _SNAP_ROWS, _SNAP_KEY = rows, key
        return rows
    except Exception:                                               # noqa: BLE001 - no board copy: nothing more is excluded
        return []


def landed_by(sha, repo=None, merge=None, rows=None):
    """NO-SELF-REVIEW-SENDER (forge's brief 11-29, measured on t_2611291212277ab6a5): the seats that SENT the landing that
    brought `sha` to master - the row whose lander evidence ('landed <branch> <sha>', ref = that master commit) names it:
    its assignee and its branch's first part. ab05f7b5's git author is vega (the laptop's shared git name) while polaris
    wrote it and sent its READY (t_261129114946f34bc9), so the author rule alone offered polaris its own review. A read that
    fails names nobody (fail-open, as the author rule): this only ever ADDS an exclusion. Cached per sha."""
    key = (os.path.abspath(repo or REPO), str(sha or '')[:12])     # NO-SELF-REVIEW-2 (:2138): one cache per repository
    if not key[1]:
        return set()
    if key in _LANDED_BY:
        return _LANDED_BY[key]
    m = (merge or _landing_merge)(repo or REPO, key[1])
    out = set()
    if m:
        for r in (rows if rows is not None else _snapshot_rows()):
            for e in r.get('evidence') or []:
                ref, note = str((e or {}).get('ref') or ''), str((e or {}).get('note') or '')
                # NO-SELF-REVIEW-2 (:2146): a ref shorter than 7 hex names no commit, so it matches none
                if not (len(ref) >= 7 and (ref.startswith(m[:12]) or m.startswith(ref[:12])) and note.startswith('landed ')):
                    continue
                for s in (r.get('assignee'), (note.split() + ['', ''])[1].split('/')[0]):
                    s = _who(s or '')
                    if s:
                        out.add(ALIAS.get(s, s))
    if len(_LANDED_BY) < 5000:
        _LANDED_BY[key] = out
    return out


def is_author(name, title, repo=None):
    """True when `name` wrote the commit this FREE-REVIEW row reviews - its git author, or a seat that sent the landing
    that brought it (landed_by) - so it is offered that row never"""
    who = review_author(title, repo)
    me = ALIAS.get(_who(name), _who(name))
    if who and who == me:
        return True
    m = REVIEW_OF.search(str(title or ''))
    return bool(m) and bool(me) and me in landed_by(m.group(1), repo)


def lane_seat(row, table=None):
    """ROUTE-LANE-KEEPS (antares 11-16, engine's brief 19:4xZ): the seat a row is NAMED for - its lane when that lane is an
    agent's name, else the owner in a 'HEALTH H<n>:<owner>:' title. None for a team lane ('free', 'build', 'public')."""
    lane = str(row.get('lane') or '').strip()
    names = set(PRICE_PER_AGENT) | set(OPENCODE) | set(HERMES) | {'phone'}
    names |= {a.get('name') for a in (table or {}).get('agents') or []}
    if lane and lane in names and lane not in VISUAL_ONLY:      # site/site2 are team lanes: they keep the up-gated pin below
        return lane
    m = HEALTH_SEAT_RE.match(str(row.get('title') or ''))
    return m.group(1) if m else None


# ROUTE-WHY (ROUTE-COVERAGE, engine 11-28 08:0xZ: "route: 87 open row(s), 4 ranked", and nothing said why): rank's seat
# filters are one function, seat_bar, so the route can count every unranked row by the bar that stopped it and name the
# idle seats' bars - the same code that decides, never a copy of it. Every bar is a plain AND, so their order changes
# no answer; BAR_ORDER puts the bars of WHICH seats may ever take the row first and the bars of the seat's state NOW
# (down, declined, its own commit, full) last, and a row that ranks nobody is named by the furthest bar any seat reached:
# the seat that came closest (11-28: the free reviews read 'holds DEPTH_MAX rows' - mira, the one free seat up, was full).
BAR_ORDER = ('an app phone (no routed rows)', 'route_exclude never', 'outside area engine', 'outside area site',
             'outside area bot', 'outside area game', 'lane free: a lead or the bot',
             'lane free: a paid seat (no_free)', 'a free card: not a free seat', 'not a taker of its family',
             'a visual row: not site/site2', "rated under the row's D", 'fable: D8+ only', 'the phones take this lane now',
             'down', 'failed this row before', 'declined, expired or cooled here', 'its own commit', 'holds DEPTH_MAX rows')


def seat_bar(a, row, table, parts=None, repo=None):
    """None when seat `a` may be offered `row`, else the first bar it fails, in BAR_ORDER (a visual row skips the rating
    and fable bars, as rank always did). Own commit is a git read, so only a seat that passed every other bar but the
    depth one pays it - never more reads than rank made before."""
    name = a.get('name')
    fam = family(row.get('title'))
    never = dict(never_parts(row, table) if parts is None else parts)
    # ROUTE-JUDGE-AUDIT / HELP-verify (row t_2612050604347717bd): a JUDGE-AUDIT / HELP verify row needs a lead; leads are the
    # only seats that may take it, so the free-seat bar that keeps leads off lane-free rows does not apply to them.
    is_ja = bool(JUDGE_AUDIT_RE.search(str(row.get('title') or '')) or HELP_VERIFY_RE.search(str(row.get('title') or '')))

    def barred(why):
        return name in (never.get(why) or ())
    if a.get('harness') == GH_RUNNER:                       # GH-AGENTS-IN-TABLES: shown, never routed to
        return 'a runner agent: it takes only the rows the burst feeder files for it'
    if str(name).startswith('phone') and not str(name).endswith('_code') and fam not in PHONE_FAMILIES:
        return 'an app phone (no routed rows)'
    for why in ('route_exclude never', 'outside area engine', 'outside area site', 'outside area bot', 'outside area game',
                'lane free: a lead or the bot', 'lane free: a paid seat (no_free)'):
        if why == 'lane free: a lead or the bot' and is_ja:
            continue  # a lead may take a judge audit / help-verify row; no free-seat bar
        if barred(why):
            return why
    if fam in FREE_ONLY_FAMILIES and name in NOT_FOR_FREE_CARDS:
        return 'a free card: not a free seat'
    if fam in FAMILY_TAKERS and name not in FAMILY_TAKERS[fam]:
        return 'not a taker of its family'
    if is_visual(row):
        if name not in VISUAL_ONLY:
            return 'a visual row: not site/site2'
    elif is_ja:
        if name not in LEADS:
            return 'a judge audit / help-verify row: only a lead may take it'
        if name == 'bot' and project(row) != 'bot':
            return 'a judge audit / help-verify row: bot verifies only bot-repo rows'   # JA-BOT-REPO: its box holds no other repo
    else:
        diff = int(row.get('difficulty') or 0)
        if not (a.get('rating') is None or diff == 0 or a['rating'] >= diff):
            return "rated under the row's D"
        if name == FABLE and diff < FABLE_MIN_DIFF:
            return 'fable: D8+ only'
    if barred('the phones take this lane now'):
        return 'the phones take this lane now'
    if not a.get('up', a.get('alive') != 'stopped'):
        return 'down'
    for why in ('failed this row before', 'declined, expired or cooled here'):
        if barred(why):
            return why
    if is_author(name, row.get('title'), repo):
        return 'its own commit'
    if a.get('depth', 0) >= DEPTH_MAX:
        return 'holds DEPTH_MAX rows'
    return None


# EFFORT-PREFER (row t_26112921241816e545, site's scope on 89611; the other half of fact 155): a seat's reasoning effort
# is fixed at start-up (its model ref or config - opencode_agents.config, a Hermes agent.reasoning_effort), and nothing
# picks a model per turn, so a per-task effort is honoured by ROUTING: among the seats that MAY take the row, prefer the
# one whose configured effort is closest to what the row's class needs. Only the FILLER tier is reordered - a lane keep, a
# visual row, THREAD, file/project context, SPECIALTY and EXPERTISE keep their seats exactly as before, because each of
# those is the lead's own rule or the admin's. No class, no readable effort, or every candidate at one rung: today's
# order, byte-identical (the OFF arm).
EFFORT_CLASS_RUNG = {'routine': 'low', 'reasoning': 'high'}


def effort_class(row):
    """'reasoning' | 'routine' for a row, from orion's landed classifier (agent_invocation_controller.classify), or None
    when the classifier cannot answer - then nothing is preferred. Only the row's own demand signals are handed over
    (title, kind, area): a brief path or a note can carry any word, and a class read from those would move rows for the
    wrong reason."""
    try:
        import agent_invocation_controller as AIC
        r = row if isinstance(row, dict) else {}
        task = {'title': r.get('title') or '', 'kind': r.get('kind') or '', 'area': r.get('area') or ''}
        return 'reasoning' if AIC.classify(task).get('escalate') else 'routine'
    except Exception:                       # noqa: BLE001 - a preference never stops the router
        return None


def _seat_effort(a):
    """the seat's configured effort as the rung it really runs (its model's provider cap applied), or None when the table
    carries no readable effort for it (a Claude seat, a phone, an unread config)."""
    setup = a.get('setup') if isinstance(a, dict) else None
    if not isinstance(setup, dict):
        return None
    e = str(setup.get('effort') or '').strip().lower()
    try:
        import effort_map as EM
        if e not in EM.LADDER:
            return None
        return EM.map_effort(str(setup.get('model') or ''), e)
    except (ImportError, ValueError):
        return None


def effort_order(row, candidates):
    """the candidates reordered so the closest configured effort to the row's class comes first; stable otherwise.

    `candidates` is [(agent, held, multiplier)] in today's order. A seat whose effort is unreadable keeps its place after
    every readable one at the same distance. One candidate, nothing readable, or no class: the list is returned as it is."""
    if not candidates or len(candidates) < 2:
        return candidates
    want = EFFORT_CLASS_RUNG.get(effort_class(row) or '')
    if want is None:
        return candidates
    try:
        import effort_map as EM
    except ImportError:
        return candidates
    want_i = EM.LADDER.index(want)
    scored = []
    for i, x in enumerate(candidates):
        e = _seat_effort(x[0])
        scored.append(((abs(EM.LADDER.index(e) - want_i) if e is not None else None), i, x))
    if all(s[0] is None for s in scored):
        return candidates
    scored.sort(key=lambda s: (s[0] is None, s[0] if s[0] is not None else 0, s[1]))
    return [s[2] for s in scored]


def rank(row, table, repo=None, why=None):
    """[(agent, reason)] best first: THREAD (the agent that held the family's last row, when it holds >= 2/3), then
    SPECIALTY (highest held in the family), then the least depth. A visual row goes to site/site2 only - never a seat;
    a non-visual row reaches site/site2 only by THREAD or SPECIALTY, never as the least-depth filler.
    why: a dict ROUTE-WHY fills - 'seats': {seat: its bar}, and 'row': why nobody ranks (only when nobody does)."""
    # SCREEN-THROUGHPUT (row t_261117185614851714, atlas 11-17): a layer-screen card ('RSI-CARD SCnnn Screen LZnnn') is
    # screen_runner.py's work, not a seat's: the phones have no repo (free_flow.phone_takeable refuses the run) and the
    # laptop seats are parked, yet every tick the cheapest seat got a ROUTED note it could only read and decline.
    # Ranking an SC row names nobody; the runner takes it from the todo list under the shard RAM rule.
    if SC_TITLE_RE.search(str(row.get('title') or '')):
        if why is not None:
            why.update(row='a screen card: screen_runner takes it', seats={})
        return []
    if JG_TITLE_RE.search(str(row.get('title') or '')):
        if why is not None:
            why.update(row='a judge card: forge takes it', seats={})
        return []
    # ROUTER-FROZEN (row t_261209143358751ae3, engine's DECIDED rule 12-09 14:30:56Z): a row under a written freeze is
    # nobody's paid work until the freeze lifts - the reason says 'frozen' instead of a score, so ROUTE-WHY counts it as
    # that bar and the row is ranked again the moment a newer hand note replaces the freeze line.
    fro, fro_line = frozen_row(row)
    if fro:
        if why is not None:
            why.update(row='frozen', seats={}, frozen=fro_line[:120])
        return []
    picked = _idle_flat_first(row, _rank(row, table, repo, why), table)
    if why is not None and not picked:
        bars = [b for b in (why.get('seats') or {}).values() if b in BAR_ORDER]
        why['row'] = (max(bars, key=BAR_ORDER.index) if bars and not why.get('ok')
                      else 'only site/site2 or a lead left, and neither is a filler' if why.get('ok')
                      else 'no seat on the roster')
        # ROUTE-WHY-SEATS: the seats that reached that bar ('holds DEPTH_MAX rows' named no seat, and 11-28 it was one: mira)
        why['row_seats'] = sorted(n for n, b in (why.get('seats') or {}).items() if b == why['row']) \
            if why['row'] in BAR_ORDER else sorted(why.get('ok') or ())
    return picked


IDLE_FLAT_HARNESS = ('opencode', 'hermes', 'agy')   # seats on a flat plan that run a model of their own (not a loop, a phone, a lead)


def idle_flat(a):
    """IDLE-FLAT (SEAT-TRUTH, engine 12-04 21:04Z): a seat that costs nothing per call (price 0 free, 1 flat plan: opencode-go,
    antigravity, deepseek keys), is up, and holds NO row. A price 2/3 seat (a lead's account, fable) is billed per call and never is."""
    price = a.get('price', price_of(a.get('name')))
    return (a.get('up', True) and a.get('alive') != 'stopped' and (a.get('depth') or 0) == 0
            and price in (0, 1) and a.get('harness') in IDLE_FLAT_HARNESS and a.get('name') not in NO_FILLER
            and a.get('name') not in VISUAL_ONLY)


def _idle_flat_first(row, picked, table):
    """IDLE-FLAT-FIRST (SEAT-TRUTH, engine 12-04 21:04Z, measured: capella, flat plan, ranked 2nd-4th on 60 of 60 open rows
    behind the thread / project-context / expertise tiers, which favour a busy seat, so it sat 19 h with 20 fitting rows).
    When the first pick already holds work and a flat-plan seat that holds none is also fit to take the row (it is in
    `picked`: it passed every bar), the idle one goes first. Only a seat with NO row is promoted, so after one row it is no
    longer idle and the context tiers rule again; a lane-named seat ('keep:'), a visual row, or a judge audit / help-verify
    row (only a lead may take it, so no flat-plan filler) never moves."""
    title = str(row.get('title') or '')
    if (len(picked) < 2 or str(picked[0][1]).startswith('keep') or is_visual(row)
            or JUDGE_AUDIT_RE.search(title) or HELP_VERIFY_RE.search(title)):
        return picked
    by = {a.get('name'): a for a in table.get('agents') or []}
    if (by.get(picked[0][0]) or {}).get('depth', 0) < 1:
        return picked
    for i, (name, _w) in enumerate(picked[1:], 1):
        if idle_flat(by.get(name) or {}):
            return [(name, 'idle flat-plan seat: it holds no row (%s)' % _w)] + picked[:i] + picked[i + 1:]
    return picked


def _rank(row, table, repo=None, why=None):
    fam = family(row.get('title'))
    diff = int(row.get('difficulty') or 0)
    # ROUTE-JUDGE-AUDIT / HELP-verify (row t_2612050604347717bd): offered to every lead that passes seat_bar, in name order;
    # no filler seat may take it, and when no lead is up the row stays unassigned.
    is_ja_row = bool(JUDGE_AUDIT_RE.search(str(row.get('title') or '')) or HELP_VERIFY_RE.search(str(row.get('title') or '')))
    parts = never_parts(row, table)
    never = set()
    for _, part in parts:
        never |= part                        # the CLI fills never and no_free from route_exclude.json; a test hands its own
    # ROUTE-LANE-SEAT (engine 11-15): a lane that NAMES a seat is the lead's pick; no ranking moves it (RSI-CARD-FEED,
    # lane engine_helper2, was routed to bot by least price). A seat on the never list still gets nothing; 'site' and
    # 'site2' are team lanes (the leads share them), so they route as before.
    # ROUTE-LANE-KEEPS (antares 11-16, engine's brief 19:4xZ; supersedes ROUTE-PIN-UP for a lane that names a seat): a row
    # NAMED for a seat - its lane is the seat's name, or its title is 'HEALTH H<n>:<owner>:' - is offered only to that seat,
    # up or down. t_26111619430314ee13 (HEALTH H13:bot) went bot 15:14Z -> lyra 15:30Z -> bot 16:30Z -> atlas 18:03Z ->
    # engine_helper2 19:00Z, and no laptop seat can fix a vultr unit. When the named seat is down the row waits for it.
    keep = lane_seat(row, table)
    if keep and keep not in never and any(
            a.get('name') == keep and not is_author(keep, row.get('title'), repo) for a in table.get('agents') or []):
        return [(keep, 'keep: lane %s' % keep)]
    # The seat filters, one per bar, in seat_bar (ROUTE-WHY):
    # ROUTE-DEPTH-CAP (engine 11-16): the 02:2xZ dry run put every review on vega (thread) and every other row on the phone
    # (cheapest, 11 deep) while opencode1-3 and router1-4 got none. A seat holding DEPTH_MAX open rows takes no more; the
    # phone's dispatcher takes only FREE-REVIEW rows (phone_dispatch.py), so it is offered no other family.
    # FAMILY-TAKERS: only the seats that hold the family's door. FREE-ONLY: machine-minted review/mutate cards, free seats
    # only. A visual row: site/site2 only. Then the rating gate, and W43: fable only D8+.
    ok, bars = [], {}
    for a in table.get('agents') or []:
        b = seat_bar(a, row, table, parts, repo)
        if b is None:
            ok.append(a)
        else:
            bars[a.get('name')] = b
    if why is not None:
        why.update(seats=bars, ok=[a.get('name') for a in ok])
    if is_ja_row:
        return [(a['name'], 'judge audit / help-verify row: only a lead may take it')
                for a in sorted(ok, key=lambda a: a['name'])]
    if is_visual(row):
        vis = sorted(ok, key=lambda a: (a.get('depth', 0), a['name']))
        return [(a['name'], 'visual row: site/site2 only (%d open)' % a.get('depth', 0)) for a in vis]
    out = []
    for a in ok:
        f = (a.get('specialty') or [])
        h, m = 0, 0
        if fam and fam in f:
            h, m = a.get('held', 0), max(1, a.get('pushed', 0))
        out.append((a, h, m))
    # THREAD first: the agent with the most held rows of this family and at least 2/3
    th = [x for x in out if fam and fam in (x[0].get('specialty') or []) and x[1] >= 2 and x[1] * 3 >= 2 * x[2]]
    th.sort(key=lambda x: (-x[1], x[0].get('depth', 0), x[0]['name']))
    picked = []
    for a in th:
        picked.append((a[0]['name'], 'thread: it holds %s (%d of %d held)' % (fam, a[1], a[2])))
    # CONTEXT-ROUTE (1) FILE CONTEXT (admin 11-17 06:4xZ, engine spec): right after THREAD, the seats whose RECENT
    # LANDED work touched a file the row's brief names. Git author names are not seat identities on this machine
    # (measured 09:3xZ: an atlas commit reads 'router1 <router1@bull4life.local>'), so the map comes from the
    # lander's LANDED lines (src_file_ctx). No ctx, no named file, or a seat already picked leaves the old order
    # exactly as it was; the rating gate above still bounds who may be picked.
    fctx = table.get('file_ctx') or {}
    if fctx:
        names = brief_files(row)
        hit = []
        for x in out:
            a = x[0]['name']
            if a in [p[0] for p in picked]:
                continue
            for f in names:
                own = fctx.get(f)
                if own and own[0] == a:
                    hit.append((a, f))
                    break
        for a, f in sorted(hit):
            picked.append((a, 'file context: it landed %s in the last 7 d' % f))
    # CONTEXT-ROUTE (2) PROJECT CONTEXT (admin 11-17 06:4xZ, engine spec; the rest of atlas/context-route): right
    # after file context, the seats that landed a row of THIS row's project in the last 24 h (proj_ctx from the two
    # lander logs, project(row) tagged only from lane/title/brief). An untagged row, no ctx or a seat already
    # picked leaves the old order exactly; the rating gate above still bounds who may be picked.
    pctx = table.get('proj_ctx') or {}
    proj = project(row)
    if pctx and proj != 'none' and pctx.get(proj):
        keep_p = [p[0] for p in picked]
        hitp = sorted({x[0]['name'] for x in out
                       if x[0]['name'] not in keep_p and x[0]['name'] in (pctx.get(proj) or {})})
        for a in hitp:
            picked.append((a, 'project context: landed %s in the last 24 h' % proj))
    # SPECIALTY: the highest held in the family, then the least depth
    rest = [x for x in out if x[0]['name'] not in [p[0] for p in picked]]
    sp = [x for x in rest if fam and fam in (x[0].get('specialty') or [])]
    sp.sort(key=lambda x: (-x[1], x[0].get('depth', 0), x[0]['name']))
    for a in sp:
        picked.append((a[0]['name'], 'specialty: %s held %d of %d' % (fam, a[1], a[2])))
    # EXPERTISE (engine 11-23): after the family tiers, the seats proven in this row's AREA, the best Wilson score first
    # (an area needs EXPERT_MIN pushes); a row with no area, or no seat proven there, leaves the old order exactly
    area = str(row.get('area') or '')
    if area:
        keep_e = [p[0] for p in picked]
        ex = []
        for x in out:
            # like the filler tier: a non-visual row reaches site/site2 and the leads by THREAD or SPECIALTY only, never
            # by an area score (site 11-23: two free rows went to site by her 'code' expertise)
            if x[0]['name'] in keep_e or x[0]['name'] in VISUAL_ONLY or x[0]['name'] in NO_FILLER:
                continue
            e = next((y for y in (x[0].get('expertise') or []) if y.get('area') == area), None)
            if e and e.get('score', 0) >= 0.5:
                ex.append((x[0]['name'], e, x[0].get('depth', 0)))
        ex.sort(key=lambda z: (-z[1]['score'], z[2], z[0]))
        for n, e, _ in ex:
            picked.append((n, 'expertise: %s held %d of %d (score %.2f)' % (area, e['held'], e['pushed'], e['score'])))
    # the rest: the CHEAPEST first (W43), then the least depth - never site/site2 (ROUTE-NO-FILLER, 11-15: their empty
    # queue made site2 the filler for study cards and another agent's health row, 4 wakes for nothing); a family they
    # hold still reaches them above
    deepest = sorted([x for x in rest if x[0]['name'] not in [p[0] for p in picked] and x[0]['name'] not in VISUAL_ONLY
                      and x[0]['name'] not in NO_FILLER],
                     # IDLE-FIRST (the admin 11-17: "both engine helpers are idle and no one forwarding task to them"): a
                     # seat with NO row comes before a busier cheaper one; a flat-plan helper costs nothing more for
                     # working, and an idle seat is the waste. Among the idle, and among the busy, the cheapest first.
                     # RATING-LAST (FIX-1118 F1, row t_261117133517b6f8b4, from the review of f0553aec): a sink term
                     # leads the key - an EXPLICIT rating None (the shape table():643 and RATINGS-MERGE carry for a
                     # name the hub could not rate) ranks behind every seat with a known rating, so an unrated cheap
                     # seat is never the first offer a hub will 403 (LEAD-S2: rows sat UNCLAIMED on claims refused at
                     # the hub). Demoted, never dropped: when every candidate is None the sink is constant and the old
                     # order stands (THE UP PLANT, ROUTE-DECLINE); a seat dict with no rating key keeps its place too.
                     key=lambda x: (1 if ('rating' in x[0] and x[0]['rating'] is None) else 0,
                                    min(x[0].get('depth', 0), 1) if x[0].get('price', price_of(x[0]['name'])) < 3 else 1,
                                    x[0].get('price', price_of(x[0]['name'])),
                                    x[0].get('depth', 0), x[0]['name']))
    # EFFORT-PREFER (row t_26112921241816e545): among the filler seats, the one whose configured effort is closest to the
    # row's class comes first. No class or no readable effort: `deepest` is returned unchanged, so the OFF arm is identical.
    deepest = effort_order(row, deepest)
    for a in deepest:
        picked.append((a[0]['name'], 'cheapest (price %s, %d open)' % (a[0].get('price', price_of(a[0]['name'])), a[0].get('depth', 0))))
    return picked


ROUTE_STATE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'route_state.json')
SILENCE_WAKE_S = 90 * 60       # ROUTED-SILENCE-STRIKE (S8 FIX-1): wake the family's lead once a routed row sits unclaimed this long
SILENCE_REROUTE_S = 3 * 3600   # and re-route it out of the dead families at 3 h


# DM-INBOX-ALIAS (DEAF-SEAT 11-16, row t_261116204047284c9d): ALIAS maps the hub's seat name to the git name our commits
# carry, so the way back is the inbox a waker reads. Both names arrive here (engine says 'lyra', the hub's seat is lyra),
# and the old raw fallback DMed an inbox no waker listens on.
REV = {v: k for k, v in ALIAS.items()}


def _inbox_of(name):
    """DM-INTERNAL (engine 11-16): the seat's waker reads its internal id's inbox (seat_roster 'id'); see
    free_flow.inbox_of. A git/star name maps back to the hub seat first (DM-INBOX-ALIAS)."""
    seat = REV.get(_who(name), str(name or ''))
    try:
        ccx = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
        if ccx not in sys.path:
            sys.path.append(ccx)
        import seat_roster as SR
        return SR.internal(seat) or seat
    except Exception:                       # noqa: BLE001
        return seat


def _say_cc(name, body, run=None):
    """one DM through the fleet's one client (cc.py say), as engine. -> True when the hub TOOK it: its exit code used to be
    dropped, so a refused, muted or misaddressed DM was invisible and no line said so (DM-REFUSED, DEAF-SEAT)."""
    import subprocess, tempfile
    f = os.path.join(tempfile.gettempdir(), 'route_dm_%s.txt' % name)
    open(f, 'w', encoding='utf-8').write(body + chr(10))
    r = (run or subprocess.run)([sys.executable, '-X', 'utf8', os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter',
                                                                           'cc.py'), 'say', '--as', 'engine', '--to', name,
                                 '--file', f], capture_output=True, text=True, timeout=60)
    return getattr(r, 'returncode', 0) == 0


ORPHAN_S = 1800       # ROUTE-ORPHANS: a free row left with an assignee and no live claim waits this long for that agent
#                       SEAT-START (engine 11-29, row t_261129195839759fce): 30 min, not an hour - seat_start.py tells the seat at 10 min, and a row
#                       it leaves another 30 min goes back to the ranking (the hub has no assign action: this window is the 'return')
STICKY_S = 45 * 60    # ROUTE-STICKY: a routed row stays with its agent this long while that agent can still take it.
#                       STICKY-45 (engine 11-16 14:2xZ): 6 h kept 8 rows on engine_helper (awake, idle 30 min, taking none) while
#                       orion and vega sat with 0-1 rows and 14 free rows went unrouted; 45 min is three router runs to claim it
COOLDOWN_S = 4 * 3600  # ROUTE-COOLDOWN (engine 11-16 23:2xZ, S8 FIX-4): a seat ROUTED this row inside this window
MEASURE_EV_CAP = 12    # CONTEXT-ROUTE (4): route events kept per row in the durable '_route_ev' log (a junk bound)
#                       that did not claim is skipped for it, so the router stops re-passing the same seats every 45 min


def load_route_state(path=None):
    try:
        st = json.load(open(path or ROUTE_STATE, encoding='utf-8'))
    except (OSError, ValueError):
        st = {}
    return st if isinstance(st, dict) else {}


# ROUTE-SKIP-ADMIN (engine 11-16 06:3xZ, measured): LAB-NOTES-WEEK (lane public, an ASK ADMIN to publish) was routed to altair
# at 05:29Z - a public post is the admin's word, no seat's work. A row in these lanes is never routed.
ADMIN_LANES = ('public',)
# ROUTE-OWN-CARD (engine 11-16 22:5xZ, polaris's DM 78132, measured on the 22:44:59Z run): a phone seat claims its own
# cards (phone_dispatch.py) and never needs the router, so an assignee whose name starts with this is that seat's work.
PHONE_PREFIX = 'phone'
# ROUTE-SKIP-DELIVERED (row t_26112203360691f986, forge 11-22): SL-COST (t_261121145359c771a1) was delivered as a READY
# artifact at 11-21 15:2xZ and came back to forge's pull list three times - engine's queue note 18:59:52Z, forge's own reset
# to todo at 00:29:03Z to drop an 8 h-expired lease, engine's DM 03:21:42Z - and each hand-back cost a seat's turn and a
# lead's turn. The row was right all along; only the ranking disagreed. `ready` (ROUTE-SKIP-READY, 11-16) covers a row
# delivered through ready_post.py; a row delivered BY HAND carries the line on its newest NOTE only, and the board pages
# this file reads carry no notes at all. So the rule reads both: the fields every page has (`ready`, `site_ready`), and the
# newest note when the read carries one (a full /api/v2/tasks/<id> row, a snapshot, or a caller that hands its own).
DELIVERED_PREFIXES = ('READY ', 'SITE-READY ', 'APP-READY ', 'LANDED ')
# ROUTE-UNDELIVERED (site's DM 11-22 05:03:08Z, the HUB-FITS row t_26112204403387d339; engine's ANSWER 03:33:09Z): the hub
# fills a row's `ready` field from its newest READY note and keeps it there when a lander's FIX comes after - so a row sent
# back was still 'delivered' to this router and could never be routed again, it sat in no seat's pull list and nobody's
# claim. The rule is the hub's own (HUB-FITS): the newest note that a hand did NOT write is what decides - READY, SITE-READY,
# APP-READY or LANDED delivers the row, any other human word (FIX, HELP, STOP, REJECT, a lead's question) un-delivers it -
# and the `ready` field counts only when this read carries no such note at all (a board page carries none). These marks are
# the machinery's own notes: the router's ROUTED, the Doctor's ROW-FOLLOW, the health rows, a digest, the backlog pruner's
# void, a sweep. They describe a row, they never decide whether its work is finished.
AUTO_NOTE_PREFIXES = ('ROUTED', 'ROW-FOLLOW', 'HEALTH-ROWS', 'DIGEST', 'BACKLOG-PRUNE', 'AUTO-CLOSE', 'SWEEP',
                      'ROUTE-COOLDOWN')


def _is_auto_note(text):
    """True for a note the machinery wrote about the row (never a verdict on its delivery)"""
    t = str(text or '').lstrip()
    return any(t.startswith(p) for p in AUTO_NOTE_PREFIXES)


LEAD_PICK_RE = re.compile(r'^\s*ROUTED\s+([A-Za-z0-9_]+)\s*:\s*lead pick\b', re.I)


def lead_pick(r):
    """ROUTE-LEAD-PICK (engine 11-22 17:1xZ, measured): a lead handed three engine-lane build rows to forge and
    engine_helper with 'ROUTED <seat>: lead pick ...' (the hub keeps `agent` only on part rows), and this router's next
    run wrote 'ROUTED engine: keep: lane engine' over them 8 minutes later - the seats never saw them as theirs and the
    lead's hold named them as engine's work. The seat of the newest lead-pick note, read from the row's notes or its
    events' data.note (a row record carries no notes), or ''."""
    notes = [n for n in (r.get('notes') or []) if isinstance(n, dict)]
    notes += [{'at': e.get('at'), 'note': (e.get('data') or {}).get('note')} for e in (r.get('events') or [])
              if isinstance(e, dict) and isinstance(e.get('data'), dict) and (e.get('data') or {}).get('note')]
    best, at = '', ''
    for n in notes:
        m = LEAD_PICK_RE.match(str(n.get('note') or n.get('text') or ''))
        if m and str(n.get('at') or '') >= at:
            best, at = m.group(1), str(n.get('at') or '')
    return best


def decisive_note(r):
    """the newest note a hand wrote on the row, or '' when this read carries none (or only the machinery's notes) -
    the row's own last word, which is what says whether it is still delivered."""
    ns = r.get('notes')
    if not isinstance(ns, list):
        return ''
    best, best_at = '', None
    for n in ns:
        if not isinstance(n, dict):
            continue
        text = str(n.get('note') or n.get('text') or '').strip()
        if not text or _is_auto_note(text):
            continue
        at = str(n.get('at') or '')
        if best_at is None or at >= best_at:
            best, best_at = text, at
    return best


# ROUTE-NO-BURY (engine 11-24 22:4xZ): install_ready acts only on a row whose NEWEST note is its INSTALL line, and this
# router wrote 'ROUTED engine: keep: lane engine' on t_261124221042ac0f85 80 s after engine's INSTALL - the line was buried
# and the old gate backstop sat uninstalled 30 min while the admin waited. A row whose newest hand note is an INSTALL line waits
# for the installer, and a row its own routee already claimed needs no route: neither gets a ROUTED note.
INSTALL_RE = re.compile(r'^INSTALL(-NEW)?\s+\S+\s+[0-9a-fA-F]{64}$')


def awaiting_install(r):
    """(True, the INSTALL line) when the row's newest hand note is an INSTALL line the installer has yet to take"""
    line = decisive_note(r)
    return (True, line) if INSTALL_RE.match(line) else (False, '')


def claimed_by(r, name):
    """True when the row is already claimed by the agent the router would route it to"""
    c = r.get('claim') if isinstance(r.get('claim'), dict) else {}
    return bool(name) and c.get('by') == name


# ROUTER-FROZEN (row t_261209143358751ae3; engine DECIDED 12-09 14:30:56Z on forge's ask): while KIT-FREEZE 1209 holds,
# every paid seat builds the SuperLeader kit, and the freeze is written on a row as a note ('FROZEN KIT-1209: <state>;
# next: <x>'). The router ranked such rows anyway - measured 12-09: t_261208152315842efd drew a ROUTED note to antares at
# 10:41Z and again at 11:09Z while the kit exam was red, each one a DM that woke a seat which could only decline it. A row
# whose newest hand note starts FROZEN KIT-1209 is not ranked: the reason says 'frozen', never a score, and the row is
# ranked again the moment a newer hand note replaces that line. The machinery's own notes (ROUTED) never hide it, because
# decisive_note reads the newest HAND note.
FROZEN_NOTE_RE = re.compile(r'^\W*FROZEN\s+KIT-\d{4}\b', re.I)


def frozen_row(r):
    """(True, the line) when the row's newest hand note starts FROZEN KIT-<nnnn> - the freeze a lead writes on a row"""
    line = decisive_note(r)
    return (True, line) if FROZEN_NOTE_RE.match(line) else (False, '')


def delivered(r):
    """(True, '<the delivered line>') when the row is delivered and only the lander, site_land or a lead may touch it.

    ROUTE-UNDELIVERED: the newest note a hand wrote decides first (a READY line delivers, anything else - a FIX above all -
    un-delivers, whatever the `ready` field still says); a read with no such note and a CLOSED row is delivered
    (ROUTE-SKIP-CLOSED); only then does it fall back to the fields."""
    line = decisive_note(r)
    if line:
        for p in DELIVERED_PREFIXES:
            if line.startswith(p):
                return True, line[:120]
        return False, ''
    # ROUTE-SKIP-CLOSED: `status` is the strongest delivery there is, and the fields below only know a hand's READY line or
    # a lander's stamp - so a row a lead closed (evidence 'commit', no READY note) read as open work and the router noted
    # it and paged a seat. Measured 11-22 12:2xZ: three routes to forge, three `done` rows, none of them forge's.
    stt = str(r.get('status') or '').strip().lower()
    if stt in ('done', 'void'):
        return True, 'status %s' % stt
    for f, word in (('ready', 'READY'), ('site_ready', 'SITE-READY'), ('app_ready', 'APP-READY')):
        d = r.get(f)
        hit = bool(d.get('ok') or d.get('sha') or d.get('branch')) if isinstance(d, dict) else bool(isinstance(d, str) and d.strip())
        if hit:                                    # the hub marks an undelivered row {'ok': False, 'line': '...'}
            if isinstance(d, dict) and d.get('ok') is False:
                continue
            sha = d.get('sha') if isinstance(d, dict) else d
            return True, '%s %s' % (word, str(sha or '').strip()[:80])
    return False, ''


def newest_note(r):
    """the row's newest note text, or '' - the board pages carry no `notes`; a full row's list may arrive in any order, so
    the note with the newest `at` wins (never the first or the last element)."""
    ns = r.get('notes')
    if not isinstance(ns, list):
        return ''
    best, best_at = '', None
    for n in ns:
        if not isinstance(n, dict):
            continue
        at = str(n.get('at') or '')
        if best_at is None or at >= best_at:
            best, best_at = str(n.get('note') or n.get('text') or ''), at
    return best.strip()


def claim_lapse_s(r, now=None):
    """LAPSED-CLAIM (ROUTE-COVERAGE): seconds since a row's lease ended AND the row last moved (the newest of the lease's
    end, its start, the row's claimed_at and updated_at), or None while the lease is live or the read gives no end time
    (a claim with no 'until' keeps the old reading: held)"""
    c = (r or {}).get('claim')
    if not isinstance(c, dict):
        return None
    now = time.time() if now is None else now
    until = _utc_s(c.get('until'))
    if until is None or (until > now and c.get('expired') is not True):
        return None
    last = max([until] + [x for x in (_utc_s(c.get('at')), _utc_s(r.get('claimed_at')), _utc_s(r.get('updated_at'))) if x])
    return max(0.0, now - last)


def lapsed(r, now=None):
    """LAPSED-CLAIM (ROUTE-COVERAGE, engine 11-28 11:2xZ, measured): a free-lane row still 'claimed' or 'running' whose lease
    ended, with no move on the row, ORPHAN_S ago or more. ROW-FOLLOW should have put it back to todo and did not: deneb held
    two FREE-REVIEW cards (t_261126175841eeb31a, t_261127171429acc6b3) whose leases ended 11-27 19:18Z, rigel a FREE-PLANTS
    card whose lease ended 08:40Z, and the router never saw them (status claimed = 'another seat has it'). The hub calls an
    ended lease claimable by anyone, so such a row is open work: it is routed like an orphan, its holder skipped
    (lapsed_holders). A phone's card stays the phones' (ROUTE-OWN-CARD), another lane's row its owner's."""
    if str(r.get('status') or '') not in ('claimed', 'running') or str(r.get('lane') or '') != 'free':
        return False
    if str(r.get('assignee') or '').startswith(PHONE_PREFIX) or str((r.get('claim') or {}).get('by') or '').startswith(PHONE_PREFIX):
        return False
    lap = claim_lapse_s(r, now)
    return lap is not None and lap >= ORPHAN_S


def lapsed_holders(rows, now=None):
    """LAPSED-CLAIM: {row id: [the seat whose lease lapsed]} - the holder is not given the row it let lapse (ROUTE-ORPHANS'
    rule; expired_routes and cooldown_skips skip any row with a claim, so neither names it)"""
    out = {}
    for r in rows or ():
        if r.get('id') and lapsed(r, now):
            who = [x for x in (str((r.get('claim') or {}).get('by') or ''), str(r.get('assignee') or '')) if x]
            if who:
                out[r['id']] = list(dict.fromkeys(who))
    return out


def routable(r, now=None):
    """ROUTE-ORPHANS (engine 11-16): a todo row the router may rank. ROW-FOLLOW puts a row whose lease ended back to todo but
    keeps its assignee, and the router took only rows with no assignee, so the row was nobody's: at 02:1xZ 8 free reviews
    sat on engine_helper (a busy paid seat) and W33 sat 20 h on router3, none claimed. A free-lane row with an assignee and
    no live claim is routable too; a row of another lane keeps the owner its maker named.

    ROUTE-OWN-CARD: a row is never routed while somebody holds it - status claimed/running/blocked/done is another seat's
    work, a live claim is its holder's whatever the assignee says, and a phone seat's card is claimed by the phones.

    ROUTE-SKIP-DELIVERED: nor is a delivered row (see `delivered`) - only its lander, site_land or a lead may act on it.

    LAPSED-CLAIM: a free-lane claimed/running row whose lease ended ORPHAN_S ago with no move is nobody's work (`lapsed`)."""
    gone = lapsed(r, now)
    if r.get('status') != 'todo' and not gone:     # claimed/running/blocked/done: another seat already has it
        return False
    if delivered(r)[0]:                            # ROUTE-SKIP-READY (11-16) + ROUTE-SKIP-DELIVERED (11-22)
        return False
    if r.get('lane') in ADMIN_LANES:               # ROUTE-SKIP-ADMIN (11-16 06:3xZ): a public post waits for the admin's pick
        return False
    if str(r.get('lane') or '').strip().lower() == 'bot':   # ROUTE-SKIP-BOT (site 84909, 11-25): bot's rows are bot's alone;
        return False                                         # the hub puts them in no other seat's list (BOT-LANE, a0d2a48)
    if r.get('claim') and not gone and claim_lapse_s(r, now) is None:   # ROUTE-OWN-CARD: a LIVE lease (an ended one holds nothing, on a todo row either)
        return False
    name = str(r.get('assignee') or '')
    if name.startswith(PHONE_PREFIX):              # ROUTE-OWN-CARD: the phones claim their own cards (phone_dispatch.py)
        return False
    return not name or r.get('lane') == 'free'



def orphans(rows, st):
    """ROUTE-ORPHANS: {row id: its assignee} for the routable rows the router has no route of its own for"""
    return {r['id']: r['assignee'] for r in rows if r.get('assignee') and r.get('id') and not isinstance(st.get(r['id']), str)}


def hold_routed(rows, table, st, now=None):
    """ROUTE-STICKY (site2 11-15, 74751): the router re-ranked every row each 15-min run and moved an unclaimed row to
    whoever was least deep NOW (W34 went orion, router4, orion, router3, router2, router3, opencode1, router4, site2 in
    2 h 26 min), and each move woke a seat for nothing. A row routed less than STICKY_S ago to an agent that is still up
    and not on the never list stays with it: it is not ranked again, and it counts in that agent's depth, so the next
    row sees it. -> (held rows, rows to rank)"""
    now = time.time() if now is None else now
    at = st.get('_at') if isinstance(st.get('_at'), dict) else {}
    no = st.get('_no') if isinstance(st.get('_no'), dict) else {}
    never = table.get('never') or set()
    up = {a['name']: a for a in table.get('agents') or [] if a.get('up', a.get('alive') != 'stopped') and a['name'] not in never}
    held, free = [], []
    orph = orphans(rows, st)
    for r in rows:
        prev = st.get(r.get('id'))
        since = at.get(r.get('id'))
        since = since if isinstance(since, (int, float)) else None     # no time yet (or an unreadable one): the clock starts now
        keep = lane_seat(r, table)                                     # ROUTE-LANE-KEEPS: a named row never expires off its seat
        if keep:
            if prev == keep:
                held.append(r)
                if keep in up:
                    up[keep]['depth'] = up[keep].get('depth', 0) + 1
            else:
                free.append(r)                                         # never routed, or routed elsewhere before this rule: rank pins it in one note
            continue
        if r.get('id') in orph:                                        # ROUTE-ORPHANS: its own clock, from the row's last move
            u = iso_s(r.get('updated_at'))
            if orph[r['id']] in up and u and now - u < ORPHAN_S and orph[r['id']] not in never_for(r, table):
                held.append(r)
                up[orph[r['id']]]['depth'] = up[orph[r['id']]].get('depth', 0) + 1
            else:
                free.append(r)
            continue
        if prev in (no.get(r.get('id')) or ()):                        # ROUTE-DECLINE: its agent gave it back
            free.append(r)
        elif prev in never_for(r, table):                              # ROUTE-NO-FREE / TEXT-TO-PHONES: a seat this row may not go to does not keep it
            free.append(r)
        elif isinstance(prev, str) and prev in up and not is_author(prev, r.get('title')) \
                and (since is None or now - since < STICKY_S):
            held.append(r)
            up[prev]['depth'] = up[prev].get('depth', 0) + 1
        else:
            free.append(r)
    return held, free


def decline(rid, agent, path=None):
    """ROUTE-DECLINE (site2 11-15): with ROUTE-STICKY a routed row stays 6 h with its agent, so an agent that cannot take
    it (a free-lane study card routed to a paid lead, a row of another owner) would hold it from every other seat. The
    agent gives it back: `agent_table.py decline <row id> --as <agent>`. The route is dropped, and the next run ranks the
    row again without that agent. -> the agents that declined the row"""
    path = path or ROUTE_STATE
    st = load_route_state(path)
    if not isinstance(st.get('_no'), dict):
        st['_no'] = {}
    got = st['_no'].setdefault(rid, [])
    if agent not in got:
        got.append(agent)
    if st.get(rid) == agent:
        st.pop(rid, None)
        if isinstance(st.get('_at'), dict):
            st['_at'].pop(rid, None)
    tmp = path + '.tmp'
    json.dump(st, open(tmp, 'w', encoding='utf-8'))
    _safe_replace(tmp, path)
    return list(got)


def _task_of(answer):
    """the task object of a hub detail answer, {} when the answer is empty or malformed (pure)"""
    t = answer.get('task') if isinstance(answer, dict) else None
    return t if isinstance(t, dict) else {}


def apply_routes(out, hub, state_path=None, say=None, now=None, refresh=None):
    """ROUTE-APPLY (engine 11-15): the hub has no assign action and drops an assignee on update, so a route is a note on the
    row ("ROUTED <agent>: <why>") plus ONE DM per agent per run naming its new rows. A row already routed to the same agent
    (route_state.json) is not noted again, so a 15-min job never spams. Each route keeps its time in the state's '_at' map
    (ROUTE-STICKY); a route from before that map starts its clock at this run. -> (rows noted, agents told)

    ROUTE-SKIP-DELIVERED (11-22): `refresh(rid)` reads the row's OWN record (~1 GET, only for the few rows this run would
    note, never the whole pool) and a delivered one is skipped, because the board pages carry no notes: that is how a row
    delivered BY HAND (the READY line on its newest note only) stopped being routed. No refresh, no change."""
    path = state_path or ROUTE_STATE
    now = time.time() if now is None else now
    st = load_route_state(path)
    if not isinstance(st.get('_at'), dict):
        st['_at'] = {}
    at = st['_at']
    if not isinstance(st.get('_route_hist'), dict):
        st['_route_hist'] = {}
    if not isinstance(st.get('_silence_wake'), dict):
        st['_silence_wake'] = {}
    if not isinstance(st.get('_silence_reroute'), dict):
        st['_silence_reroute'] = {}
    for rid, name in list(st.items()):
        if not rid.startswith('_') and isinstance(name, str) and rid not in at:
            at[rid] = now
    per = {}
    # ROUTE-TOLERANT (engine 11-15): one hub timeout on one note (cc.Down at 08:14Z) ended the whole run red, and the state
    # was written only at the end, so the rows noted before it were noted again next run. A failed note is skipped (it is
    # tried again next run, being unrecorded), the others go on, and the state is written whatever happens.
    failed = []
    pri = _priors(st, now)
    try:
        for r, (name, why) in out:
            rid = r.get('id')
            if st.get(rid) == name or name in [p[0] for p in (pri.get(rid) or [])]:
                continue
            if refresh is not None:                  # ROUTE-SKIP-DELIVERED: the row's own record, one GET, only when it would be noted
                try:
                    full = _task_of(refresh(rid))
                except Exception as e:               # noqa: BLE001 - a failed read is no proof of delivery: route as before
                    full = {}
                    print('route: could not re-read %s (%s); routing it as the page showed it' % (rid, type(e).__name__))
                isdel, line = delivered(full) if full else (False, '')
                if isdel:
                    print('skip: %s is delivered (%s) - no route noted' % (rid, line[:60]))
                    continue
                pick = lead_pick(full) if full else ''
                if pick and pick != name:               # ROUTE-LEAD-PICK: a lead's own hand-off stands
                    print('skip: %s stays with %s (a lead pick) - no route noted' % (rid, pick))
                    continue
                waits, line = awaiting_install(full) if full else (False, '')
                if waits:                               # ROUTE-NO-BURY: the INSTALL line stays the newest note
                    print('skip: %s waits for its install (%s) - no route noted' % (rid, line[:60]))
                    continue
                froz, fline = frozen_row(full) if full else (False, '')
                if froz:                                # ROUTER-FROZEN: a freeze the board pages cannot show
                    print('skip: %s is frozen (%s) - no route noted' % (rid, fline[:60]))
                    continue
                if full and claimed_by(full, name):     # ROUTE-NO-BURY: its routee already holds it
                    print('skip: %s is already claimed by %s - no route noted' % (rid, name))
                    continue
                if full and full.get('status') and not routable(full, now):    # ROUTE-LIVE-CLAIM: a claim taken during the pass
                    print('skip: %s is no longer routable (%s) - no route noted' % (rid, str(full.get('status') or '')))
                    continue
            _note = 'ROUTED %s: %s (agent_table route --apply; claim it if it is yours)' % (name, why)
            if pri.get(rid):
                _note += '; prior: ' + ', '.join('%s@%s' % (p[0], _hhmmz(p[1])) for p in pri[rid])
            try:
                hub.call('/api/v2/tasks/%s/update' % rid, {'note': _note}, tries=1)
            except Exception as e:           # noqa: BLE001 - cc.Down / cc.Refused / a transport error: this row only
                failed.append('%s %s' % (rid, type(e).__name__))
                continue
            st[rid] = name
            at[rid] = now
            pri.setdefault(rid, []).append([name, now])
            # CONTEXT-ROUTE (4): the DURABLE per-row route event log. '_prior' above is pruned to COOLDOWN_S and the
            # state file is rewritten from that pruned view every apply (measured on the live state 11-17 09:2xZ:
            # 54 rows, 4 with more than one entry, all hours old), so the week's seat changes could not be counted
            # from it. This log is append-only per route, capped MEASURE_EV_CAP events per row (a bound on JUNK,
            # not a history window), and is what route_measure() reads. ROUTED-SILENCE-STRIKE keeps using '_route_hist'.
            ev = st.get('_route_ev') if isinstance(st.get('_route_ev'), dict) else {}
            st['_route_ev'] = ev
            ee = [p for p in (ev.get(rid) or []) if isinstance(p, list) and len(p) == 2]
            ee.append([str(name), round(float(now), 1)])
            ev[rid] = ee[-MEASURE_EV_CAP:]
            # CONTEXT-ROUTE (3) BUMP ONLY ON NEED: per-row failure memory in the state file (hermetic - rank() never
            # reads the hub). A seat that DECLINED this row and then watched it get noted a SECOND time refused the
            # route twice over: it goes into '_failed[rid]', and never_for() drops it for this row like the never
            # list, so the pricier seat wins by the ordering that already exists. A first note marks nothing: only a
            # decline followed by a re-note does (the decline half already worked through '_no'; this is the FIX-
            # side memory the lander's second note proves, kept past any cooldown or hand edit of '_no').
            decl = [d for d in ((st['_no'] if isinstance(st.get('_no'), dict) else {}).get(rid) or [])
                    if isinstance(d, str)]
            if decl and len(ee) > 1:
                fl = st['_failed'] if isinstance(st.get('_failed'), dict) else {}
                st['_failed'] = fl
                fl[rid] = list(dict.fromkeys(list(fl.get(rid) or []) + decl))
            # ROUTED-SILENCE-STRIKE: keep every agent routed to this row (dead families at 3 h)
            rh = st.get('_route_hist') if isinstance(st.get('_route_hist'), dict) else {}
            st['_route_hist'] = rh
            hv = rh.get(rid) if isinstance(rh.get(rid), list) else []
            if name not in hv:
                hv.append(name)
            rh[rid] = hv
            st.setdefault('_silence_wake', {}).pop(rid, None)
            st.setdefault('_silence_reroute', {}).pop(rid, None)
            per.setdefault(name, []).append('%s %s' % (rid, str(r.get('title') or '')[:70]))
        claimed_ids = set()
        if refresh is not None and per:
            try:
                _got = hub.call('/api/v2/tasks?limit=400&status=claimed', tries=1) or {}
                claimed_ids = {str(t.get('id')) for t in (_got.get('tasks') or []) if isinstance(t, dict)}
            except Exception:                        # noqa: BLE001 - an unread claim list is no proof: as before
                claimed_ids = set()
        for name, rows in per.items():
            live = []
            for item in rows:
                rid = str(item).split(' ', 1)[0]
                if rid in claimed_ids:                    # ROUTE-LIVE-CLAIM: the claimed list read at DM time
                    continue
                if refresh is not None:
                    try:
                        full = _task_of(refresh(rid))
                    except Exception as e:               # noqa: BLE001 - an unread row is not a claim: tell it as noted
                        print('dm: could not re-read %s (%s); naming it as noted' % (rid, type(e).__name__))
                        full = None
                    if full and full.get('status') and not routable(full, now):  # ROUTE-LIVE-CLAIM: the claim arrived after the note
                        print('dm skip: %s is no longer routable - not named in the DM' % rid)
                        continue
                live.append(item)
            if not live:
                continue
            body = 'engine router: %d new row(s) routed to you by score, thread and depth; claim the first you can finish: ' % len(live) + ' | '.join(live[:6])
            try:
                took = (say or _say_cc)(_inbox_of(name), body)   # DM-INTERNAL: the inbox the seat's waker reads
                if took is False:
                    failed.append('dm %s refused by the hub' % name)   # DM-REFUSED: a silent refusal is a deaf seat
            except Exception as e:           # noqa: BLE001
                failed.append('dm %s %s' % (name, type(e).__name__))
    finally:
        # ROUTE-DECLINE: a decline written while this run noted its rows (from this run's older read) is kept, not overwritten
        fresh = load_route_state(path).get('_no')
        if isinstance(fresh, dict) and fresh:
            if not isinstance(st.get('_no'), dict):
                st['_no'] = {}
            for k, v in fresh.items():
                st['_no'][k] = list(dict.fromkeys(list(st['_no'].get(k) or []) + list(v or [])))
        if pri or '_prior' in st:
            st['_prior'] = pri
        tmp = path + '.tmp'
        json.dump(st, open(tmp, 'w', encoding='utf-8'))
        _safe_replace(tmp, path)
    if failed:
        print('route: %d not sent, tried again next run: %s' % (len(failed), '; '.join(failed[:5])))
    return sum(len(v) for v in per.values()), len(per)


def suggest(table, row):
    """ROUTE-SKIP-DELIVERED: a delivered row suggests nobody - only its lander, site_land or a lead may act on it (the CLI
    prints why). Every other row ranks exactly as before."""
    if delivered(row)[0]:
        return []
    return [(name, why) for name, why in rank(row, table)]


# SUGGEST-CALIBRATION (fact 77, arXiv 2611.34112, row t_261129210919a26344): a point score hides how little the board
# can tell two seats apart. suggest() keeps its order; this wrapper appends ONE line to the top seat's reason when the
# top seat's 95 % interval does not sit above every other supported seat's (or when the board has too few pushes to
# judge), naming an independent verifier. It never changes the pick, so every routing test above still holds.
def suggest_calibrated(table, row, ranked=None):
    """suggest(), plus the calibration line (tools/route_calibration.py) on the top seat when the route is not
    separated. `ranked` lets a caller (or the selftest) hand a pre-ranked list; the pick is never changed."""
    ranked = suggest(table, row) if ranked is None else list(ranked)
    if not ranked:
        return ranked
    area = str(row.get('area') or row.get('kind') or '-')
    by = {a.get('name'): a for a in table.get('agents') or []}
    counts, names = [], []
    for name, _why in ranked:
        held = pushed = 0
        for e in (by.get(name) or {}).get('expertise') or []:
            if str(e.get('area')) == area:
                held, pushed = int(e.get('held') or 0), int(e.get('pushed') or 0)
                break
        names.append(name)
        counts.append((held, pushed))
    import route_calibration as RC
    line = RC.decorate(counts, names, pick=ranked[0][0])
    if not line:
        return ranked
    return [(ranked[0][0], ranked[0][1] + line)] + list(ranked[1:])


def route_measure(path=None, days=7.0, now=None):
    """CONTEXT-ROUTE (4): the durable routing numbers from the '_route_ev' log apply_routes appends. Read-only, never
    writes the state. -> {'rows': rows with >=1 route event inside the window, 'multi_seat': rows that saw 2+ seats
    (changed seat - what the admin's 06:4xZ words cost), 'extra_routes': routes beyond each row's first (the claims a
    bounce spends), 'share_pct': multi_seat/rows, 'since': window start epoch}. A state written before this log exists
    reports rows 0 - the truth, not a guess from the cooldown-pruned '_prior'."""
    st = load_route_state(path or ROUTE_STATE) or {}
    now = time.time() if now is None else now
    ev = st.get('_route_ev') if isinstance(st.get('_route_ev'), dict) else {}
    rows = multi = extra = 0
    for hist in ev.values():
        seen = [p for p in (hist or []) if isinstance(p, list) and len(p) == 2
                and isinstance(p[1], (int, float)) and 0.0 <= now - float(p[1]) <= days * 86400.0]
        if not seen:
            continue
        rows += 1
        extra += len(seen) - 1
        if len({str(p[0]) for p in seen}) > 1:
            multi += 1
    return {'rows': rows, 'multi_seat': multi, 'extra_routes': extra,
            'share_pct': round(100.0 * multi / rows, 2) if rows else 0.0,
            'since': now - days * 86400.0}



def seat_family(agent):
    """ROUTED-SILENCE-STRIKE (S8 FIX-1): the seat's family (S8 seat families) for dead-family exclusion."""
    a = str(agent or '')
    if a in ('site', 'engine', 'bot', 'engine_helper', 'site2'):
        return 'leaders'
    if a in ('orion', 'lyra', 'vega'):
        return 'free-oc'
    if a in ('router1', 'router2', 'router3', 'router4', 'rigel', 'deneb', 'altair', 'sirius'):
        return 'router'
    if a == 'nous1':
        return 'nous'
    if a.startswith('phone'):
        return 'phone'
    if a in ('opencode1', 'opencode2', 'opencode3', 'polaris', 'capella', 'antares'):
        return 'opencode-go'
    if a == 'atlas':
        return 'paid-qwen'
    if a == 'forge':
        return 'paid-deepseek'
    if a == 'gemini_paid':
        return 'paid-gemini'
    return 'other'


def seat_family_lead(agent):
    """ROUTED-SILENCE-STRIKE (S8 FIX-1): the lead of the routed seat's family, who gets the 90-min wake DM."""
    fam = seat_family(agent)
    if fam == 'leaders':
        return 'site' if str(agent) in VISUAL_ONLY else 'engine'
    if fam in ('free-oc', 'router', 'nous', 'phone'):
        return 'engine_helper'
    # paid helpers -> engine
    return 'engine'


def route_history(st, rid):
    h = st.get('_route_hist')
    if not isinstance(h, dict):
        h = {}
        st['_route_hist'] = h
    v = h.get(rid)
    if not isinstance(v, list):
        v = []
        h[rid] = v
    return v


IDLE_PULL_S = 15 * 60     # IDLE-PULL: a waiting seat is told its own waiting rows at most this often


def idle_pull(rows, st, table, say=None, now=None, refresh=None):
    """IDLE-PULL (engine 11-17, the admin: "it could work flow .. flow .. work flow"): a free seat whose own records say
    'waiting' while rows routed to it sit unclaimed gets ONE DM naming them, at most every IDLE_PULL_S. Measured 11-17
    06:3xZ: orion held 4 routed rows (depth 4) but had no delivery since 04:51 - the rows were routed while it was paused,
    so its waker never heard of them; its depth made the router send every new row elsewhere, and it starved for 96 min
    beside 300 rows it could take. Returns the names told."""
    now = time.time() if now is None else now
    say = say or _say_cc
    last = st.setdefault('_idle_pull', {})
    told = []
    for a in table.get('agents') or []:
        name = a.get('name')
        if not name or not a.get('up') or a.get('alive') != 'waiting' or (a.get('price') or 0) not in (0, 1):
            continue                                     # SEAT-TRUTH: price 1 is a flat plan (opencode-go, agy), as free as 0
        if a.get('harness') not in IDLE_FLAT_HARNESS:
            continue
        mine = [r for r in rows if st.get(r.get('id')) == name and r.get('status') == 'todo'
                and not phone_barred(name, r, table)]   # TEXT-TO-PHONES: a phone card is no laptop seat's to pull
        if refresh is not None and mine:                 # ROUTE-LIVE-CLAIM: a claim taken during the pass
            live = []
            for r in mine:
                try:
                    full = _task_of(refresh(r.get('id')))
                except Exception:                        # noqa: BLE001 - an unread row is not a claim
                    full = {}
                status = full.get('status')
                if status and (status != 'todo' or not routable(full, now)):
                    continue
                live.append(r)
            mine = live
        if not mine or now - float(last.get(name) or 0) < IDLE_PULL_S:
            continue
        body = ('engine router: you are waiting and %d row(s) routed to you are unclaimed; claim the first you can '
                'finish: ' % len(mine)) + ' | '.join('%s %s' % (r.get('id'), str(r.get('title') or '')[:70]) for r in mine[:6])
        if say(_inbox_of(name), body) is not False:
            last[name] = now
            told.append(name)
    return told


def limit_rows(rows, only_id):
    """ROUTE-ON-CREATE (S8 FIX-2, t_2611162252491377cb, the admin's flow via engine 11:5xZ): the row list a
    route pass may touch - the whole open board, or EXACTLY ONE fresh row by id when a creator calls
    `agent_table.py route <id> --apply` right after minting (check: one row per call, never a sweep).
    A wrong or uncreated id gives [], never the whole board."""
    if not only_id:
        return rows
    return [r for r in rows if r.get('id') == only_id]


STRIKE_ALIVE_S = 900          # ROUTE-ON-CREATE row part (b) (engine 11:5xZ, after the polaris fact at forge
                              # 11:05Z: 'dead: polaris' was stamped while its log_age was 103 s): a seat whose
                              # own log or turn moved inside 15 min is ALIVE and silence must never strike it.


def strike_alive(byc, name):
    """(b) the liveness read a silence-strike must make about an owner before calling it dead: running, or a
    health of working/awake, or log_age_s/turn_age_s under STRIKE_ALIVE_S. 'dormant' (paused, the admin's word)
    stays dead whatever a fresh log says - a stopped process with a young log file was stopped, it did not go
    quiet on the work."""
    c = byc.get(name) or {}
    if str(c.get('health') or '').lower() == 'dormant':
        return False
    if c.get('running') is True or str(c.get('health') or '').lower() in ('working', 'awake'):
        return True
    for key in ('log_age_s', 'turn_age_s'):
        age = c.get(key)
        if isinstance(age, (int, float)) and 0 <= age < STRIKE_ALIVE_S:
            return True
    return False


def seat_at_work(byc, board, name, now):
    """SILENCE-BUSY (row t_261208221152340d4c): the routed seat is alive and a row it holds moved inside the wake window,
    so a wake DM gives its lead nothing to do (12-08: strikes named awake lyra and orion, 3-4 claims each, moved < 20 min)."""
    return strike_alive(byc, name) and any(
        str(r.get('status') or '') in ('claimed', 'running') and (r.get('claim') or {}).get('by') == name
        and now - iso_s(r.get('updated_at')) < SILENCE_WAKE_S for r in board or ())


def silence_strike(rows, st, table, hub, say=None, now=None, ctl=None, board=None):
    """ROUTED-SILENCE-STRIKE (S8 FIX-1): 90 min unclaimed after latest ROUTED -> one wake DM to the seat family's lead
    (none while that seat is at work on another row, seat_at_work);
    3 h unclaimed -> re-route out of the dead families (every agent routed to this row) with a ROUTED note saying why.
    -> (wakes, reroutes) and mutates st."""
    now = time.time() if now is None else now
    at = st.get('_at') if isinstance(st.get('_at'), dict) else {}
    woke = st.get('_silence_wake') if isinstance(st.get('_silence_wake'), dict) else {}
    struck = st.get('_silence_reroute') if isinstance(st.get('_silence_reroute'), dict) else {}
    st['_silence_wake'], st['_silence_reroute'] = woke, struck
    # STRIKE-CTL-SAFE (forge's review of 8a8db4f9, M3): the liveness read is the strike's precondition. A ctl timeout or a
    # stray stdout line used to abort the whole pass before ROUTE_STATE was written, and an empty read switched the
    # protection off (every seat read dead). Unreadable or empty: no wake and no strike this pass, one log line.
    try:
        ctl_rows = ctl if ctl is not None else src_ctl()
    except Exception as ex:                                          # noqa: BLE001
        print('silence-strike: liveness not read (%s): no wake or strike this pass' % type(ex).__name__)
        return 0, 0
    byc = {c.get('name'): c for c in ctl_rows or [] if isinstance(c, dict)}
    if ctl is None and not byc:
        print('silence-strike: liveness read empty: no wake or strike this pass')
        return 0, 0
    by_id = {r.get('id'): r for r in rows if r.get('id')}
    wakes = 0
    reroute_n = 0
    names = [a.get('name') for a in table.get('agents') or []]
    for rid, prev in list(st.items()):
        if rid.startswith('_') or not isinstance(prev, str):
            continue
        since = at.get(rid)
        if not isinstance(since, (int, float)):
            continue
        r = by_id.get(rid)
        if not r or r.get('claim') or str(r.get('status') or '') != 'todo':
            continue
        age = now - since
        hist = route_history(st, rid)
        if prev not in hist:
            hist.append(prev)
        # STRIKE-SILENT (forge's review of 8a8db4f9, M1): an ALIVE owner that never claims the row used to skip both the
        # wake and the re-route for ever (t_261117121302d92317 sat routed to an awake atlas 11-17 12:16 -> 11-19 04:54).
        # Alive still means never stamped dead; but at 3 h the row moves on with 'silent: <seat>', and the 90-min wake
        # still goes out.
        # 3 h: re-route out of dead families (all previously routed agents), once per route epoch
        if age >= SILENCE_REROUTE_S and struck.get(rid) != since:
            uniq = list(dict.fromkeys(hist))
            dead = [x for x in uniq if not strike_alive(byc, x)]
            silent = [prev] if prev not in dead else []          # the holder that ignored it; an alive seat that only
                                                                 # saw the row before stays eligible (_st4 below)
            dead_fams = {seat_family(x) for x in dead}
            no = set(dead) | set(silent) | {n for n in names if seat_family(n) in dead_fams}
            g = rank(r, dict(table, never=set(table.get('never') or ()) | no))
            if g:
                new_agent, base_why = g[0]
                why = '%s (ROUTED-SILENCE-STRIKE 3h, dead: %s%s)' % (base_why, ','.join(dead) or 'none',
                                                                     ('; silent: ' + ','.join(silent)) if silent else '')
                try:
                    _full = _task_of(hub.call('/api/v2/tasks/%s' % rid, tries=1))
                except Exception:                        # noqa: BLE001 - an unread row is not a claim: reroute as before
                    _full = {}
                if _full and _full.get('status') and not routable(_full, now):    # ROUTE-LIVE-CLAIM: claimed since the pass start
                    continue
                try:
                    hub.call('/api/v2/tasks/%s/update' % rid, {'note': 'ROUTED %s: %s (agent_table route --apply; claim it if it is yours)' % (new_agent, why)}, tries=1)
                except Exception:
                    continue
                st[rid] = new_agent
                at[rid] = now
                route_history(st, rid).append(new_agent)
                try:
                    _again = _task_of(hub.call('/api/v2/tasks/%s' % rid, tries=1))
                except Exception:                        # noqa: BLE001 - unread: no proof it is still free
                    _again = {}
                if not _again or not _again.get('status') or not routable(_again, now):
                    # ROUTE-LIVE-CLAIM: a claim or an unread row at the DM moment - skip the DM AND undo the route and
                    # history, so the next pass retries it instead of recording a route nobody was told about
                    st[rid] = prev
                    at[rid] = since
                    _h = route_history(st, rid)
                    if _h and _h[-1] == new_agent:
                        _h.pop()
                    print('silence-strike: %s unread or claimed at the DM - route undone, no DM' % rid)
                    continue
                body = 'engine router: 1 new row(s) routed to you by score, thread and depth; claim the first you can finish: %s %s' % (rid, str(r.get('title') or '')[:70])
                try:
                    (say or _say_cc)(_inbox_of(new_agent), body)
                except Exception:
                    pass
                struck[rid] = since
                # STRIKE-WAKE-EPOCH (forge, row t_261119095739110c61): this line used to be `woke[rid] = now`, and `now`
                # is exactly the new epoch's start (`at[rid] = now` one line up): the wake guard compares `woke.get(rid)`
                # with `since = at[rid]`, so two copies of one number made it false for ever and a holder installed by a
                # silence re-route was never woken at 90 min - the row just waited 3 h per seat. The new epoch starts
                # with no wake stamp; `struck[rid]` still stops the same epoch from re-routing twice.
                woke.pop(rid, None)
                reroute_n += 1
                print('silence-strike: re-route %s %s -> %s (dead %s, %.0f min)' % (rid, prev, new_agent, ','.join(dead), age / 60))
            continue
        # 90 min: one wake DM to seat family's lead
        if age >= SILENCE_WAKE_S and woke.get(rid) != since and struck.get(rid) != since \
                and not phone_barred(prev, r, table) \
                and not seat_at_work(byc, board, prev, now):          # SILENCE-BUSY: unstamped, so a later quiet wakes
            lead = seat_family_lead(prev)
            msg = 'ROUTED-SILENCE-STRIKE: %s routed to %s unclaimed %.0f min; wake/claim or re-route' % (rid, prev, age / 60)
            try:
                (say or _say_cc)(lead, msg)
                woke[rid] = since
                wakes += 1
                print('silence-strike: wake %s for %s (%s, %.0f min)' % (lead, rid, prev, age / 60))
            except Exception:
                pass
    return wakes, reroute_n


def expired_routes(rows, st, now=None):
    """ROUTE-EXPIRED-SKIP (engine 11-16 15:4xZ): {row id: agent} for todo rows whose route to that agent is older than
    STICKY_S and still unclaimed. The router gave such a row back to the same cheapest seat every 45 min (RSI-METER-NOW
    sat 75 min on altair, PHONE-SSHD-HEAL 2 h on polaris, neither taken); the agent that let a route expire is skipped for
    that row on the next ranking, like one that let a claim lapse (ROUTE-ORPHANS)."""
    now = time.time() if now is None else now
    at = st.get('_at') if isinstance(st.get('_at'), dict) else {}
    out = {}
    for r in rows:
        prev, since = st.get(r.get('id')), at.get(r.get('id'))
        if isinstance(prev, str) and isinstance(since, (int, float)) and now - since >= STICKY_S and not r.get('claim'):
            out[r['id']] = prev
    return out


def _hhmmz(t):
    """ROUTE-COOLDOWN: a route time as it appears in a ROUTED note ('site2@2026-11-16T22:45Z')"""
    try:
        return time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime(float(t)))
    except (TypeError, ValueError, OSError):
        return str(t)


def _priors(st, now=None):
    """ROUTE-COOLDOWN: the live part of the route state's '_prior' map, {row id: [[seat, epoch], ...]}, pruned to
    COOLDOWN_S. A state written before this rule has no map, and an entry with a missing or stale time is dropped
    rather than trusted - a bad entry must never hide a seat from a row."""
    now = time.time() if now is None else now
    src = st.get('_prior') if isinstance(st.get('_prior'), dict) else {}
    out = {}
    for rid, hist in src.items():
        live = []
        for p in (hist or []):
            if not (isinstance(p, list) and len(p) == 2 and isinstance(p[1], (int, float))):
                continue
            if now - float(p[1]) < COOLDOWN_S:
                live.append([str(p[0]), float(p[1])])
        if live:
            out[rid] = live
    return out


def cooldown_skips(rows, st, now=None):
    """ROUTE-COOLDOWN (engine 11-16 23:2xZ, S8 FIX-4): {row id: [seats]} - every seat this row was ROUTED to inside
    COOLDOWN_S that never claimed it. ROUTE-EXPIRED-SKIP reads '_at', which holds ONE time per row, so it skips only the
    seat routed last: a row whose two seats each let the 45-min stick lapse bounced between them forever (L4 - 187 rows
    re-routed 2+ times, an H17 row drew 8 ROUTED notes). -> the seats to leave out for that row"""
    pri = _priors(st, now)
    out = {}
    for r in rows:
        if r.get('claim'):                       # a seat that claimed it is not a skip
            continue
        got = [p[0] for p in (pri.get(r.get('id')) or [])]
        if got:
            out[r['id']] = got
    return out


# a routing phrase naming a seat: 'hand this to router4', 'the row goes to forge'. A bare mention ('~/agents/forge/tmp')
# is a path, not a request, so it never matches - the name must follow the verb across whitespace.
_ASK_RE = re.compile(r'\b(?:to|for|with|give|gives|given|hand|handed|go|goes|went|move|moves|moved|route|routes|routed|'
                     r'ask|asks|asked|want|wants)\s+(?:(?:it|the|this|that|over|back|to|and)\s+)*([a-z0-9_]+)')


def ledger_rows(hub=None, limit=500):
    """the do-not-repeat ledger, newest first, in ONE call - a per-row search would pay the hub's 3-7 s serialize per
    row, and the router ranks twenty. The caller matches it locally (ROUTE-SKIP-REFUTED)."""
    try:
        rows = ((hub or _hub()).call('/api/v2/ledger/search?q=&limit=%d' % limit,
                                     tries=2, timeout=90) or {}).get('rows') or []
    except Exception:                                    # noqa: BLE001 (no ledger, no skip: routing goes on)
        return []
    return rows


_BLOB = {}


def _ledger_blob(r):
    k = r.get('id')                                                 # ROUTE-PASS-SLOW 12-09: one blob per ledger row, not one
    if isinstance(k, str) and k:                                    # per (ledger row, needle) - it was built 540,114 times
        hit = _BLOB.get(k)
        if hit is not None:
            return hit
    ev = r.get('evidence') or []
    refs = ' '.join(str(e.get('ref') or '') for e in ev if isinstance(e, dict))
    out = ' '.join([str(r.get('idea') or ''), str(r.get('why') or ''), refs,
                    ' '.join(str(t) for t in (r.get('tags') or []))]).lower()
    if isinstance(k, str) and k and len(_BLOB) < 20000:             # no id: never keyed by id(r) - a freed row's address is reused
        _BLOB[k] = out
    return out


def _needles(row):
    """what a ledger row names the row by: its id, plus the card/result ids in its title - a 6+ char token carrying a
    digit ('gpu-XRP6mSWPW-f033593d' -> xrp6mswpw, f033593d). Common words never carry a digit, so they cannot match."""
    out = [str(row.get('id') or '').lower()]
    for w in re.split(r'[^0-9a-z]+', str(row.get('title') or '').lower()):
        if len(w) >= 6 and any(c.isdigit() for c in w):
            out.append(w)
    return [w for w in out if w]


def handed_back(rows, ledger=None, hub=None, names=()):
    """ROUTE-SKIP-REFUTED (engine 11-16 19:1xZ): {row id: (ledger id, asked seat or None)} for routable rows whose
    newest refuted / HELP-NEED ledger row naming them is newer than the row's last move.

    Cause (antares + opencode3 DM 19:04Z): t_26111613083785f59b was routed to 5 seats in 5 h and re-sent 4 times
    after its ledger already held a refuted hand-back (l_261116190435e3b775, 19:04:35Z); each seat spent its whole
    turn finding the same blocker. A row routes again once a newer note lands on it (the lead's answer): that move
    is newer than the ledger row, so the skip lifts. A hand-back that names a seat still reaches that seat."""
    ledger = ledger_rows(hub) if ledger is None else ledger
    names = [str(n) for n in names or ()]
    out = {}
    for r in rows:
        needles = _needles(r)
        hits = [l for l in ledger if needles and any(n in _ledger_blob(l) for n in needles)
                and (l.get('verdict') == 'refuted' or 'help need' in _ledger_blob(l))]
        if not hits:
            continue
        newest = max(hits, key=lambda l: str(l.get('at') or ''))
        if str(newest.get('at') or '') <= str(r.get('updated_at') or ''):
            continue                                 # a newer note landed on the row: the lead answered
        blob = _ledger_blob(newest)
        # the asked seat: only a routing phrase ('hand this to router4') names one - a PATH ('~/agents/forge/tmp')
        # is an artifact, not a seat, and routing a handed-back row to a random seat is the bug being fixed
        asked = next((n for n in names if n not in NO_FILLER and n.lower() in _ASK_RE.findall(blob)), None)
        out[r['id']] = (str(newest.get('id') or ''), asked)
    return out


# ROUTE-REFUTED-LOOKUP (engine 12-03, row t_261203065905f4f588; CHECK-CERT-P1 measured it): ROUTE-SKIP-REFUTED above skips a row only
# when a refuted ledger row NAMES it, so a study that REPEATS a refuted idea in other words was routed anyway. DENSE-RECALL
# (t_261203060010931bf9) went to polaris by IDLE-ROUTE 17 min after it was filed, although l_26120223071446dbec had refuted the same
# idea the night before; polaris lost ~40 min before it found the prior study. The ledger already had it: the gap is the READ side.
# The matcher is deliberately narrow (a wrong hold costs a lead a turn): the row's TITLE plus its brief file NAME (never the brief:
# ROUTER-NO-FETCH) against each REFUTED row's IDEA and TAGS (not its why: a why states the next step, so a follow-up row reads high on
# it - GPU-SWEEP-STOP, filed 31 s after its refutation, scored 0.81 with the why). A term in more than REFUTED_COMMON of the refuted
# rows names no idea and is dropped. A hold needs REFUTED_MIN_SHARED terms shared, REFUTED_MIN_RARE of them rare (in at most
# REFUTED_RARE_DF refuted rows) AND REFUTED_MIN_COVER of the row's own terms. The rare-term rule keeps the hold steady as the ledger
# grows: coverage alone read DENSE-RECALL at 4 of 8 terms and flipped to 4 of 9 when one common word crossed the cut (measured by
# moving the cut from 7.8 to 9 on the real ledger).
# Cards (RSI-CARD) are never looked up - their factories keep their own refuted-name lists - and neither are repair rows (FIX,
# CODEX-ANSWER ...): they follow a refuted or failed thing by design, and on 7 days of the board they were 3 of the 4 false flags.
# A hold writes ONE note ("ALREADY-REFUTED? ...") and routes nothing; a later hand note by a lead (site, engine) releases the row for good.
REFUTED_HOLD = os.path.join(os.path.dirname(ROUTE_STATE), 'refuted_hold.json')
REFUTED_MIN_SHARED = 4
REFUTED_MIN_COVER = 0.4
REFUTED_MIN_RARE = 3
REFUTED_RARE_DF = 3
REFUTED_COMMON = 0.02
REFUTED_LEADS = ('site', 'engine', 'admin')
REFUTED_KEEP_S = 14 * 86400
REFUTED_SKIP_RX = re.compile(r'^\W*(\[D\d\]\s*)?(FIX|CODEX-ANSWER|VERIFY-FIX|VITALS-RED|HEALTH|PROBLEM|FREE-REVIEW|QUALITY-REVIEW|'
                             r'FREE-FIX|FREE-MUTATE|FREE-PLANTS|HELP)\b', re.I)
_RF_STOP = frozenset((
    'study this that with from have row rows tools tool test tests build check plan brief card cards judge review free engine '
    'fleet agent agents layer layers branch result results hunt lane note notes done fix fixed added make makes made when what '
    'then than into onto over under more less only both each same such also been were will would could should about after before '
    'again being between during through using used uses their there these those they them your the and for are but not you all can '
    'had was one our out has how its may new now old see two get let put say too use real data row file files').split())


def _rf_terms(text):
    ws = re.findall(r'[a-z0-9]+', str(text or '').lower())
    return {w[:6] for w in ws if (len(w) >= 4 or (len(w) >= 3 and any(c.isdigit() for c in w))) and w not in _RF_STOP}


def refuted_index(ledger):
    """(refuted ledger rows with their terms, term -> how many rows carry it, the common-term cut) - built once per pass"""
    lt = [(l, _rf_terms('%s %s' % (l.get('idea') or '', ' '.join(str(t) for t in (l.get('tags') or [])))))
          for l in ledger or [] if isinstance(l, dict) and l.get('verdict') == 'refuted']
    df = collections.Counter()
    for _l, ts in lt:
        df.update(ts)
    return lt, df, max(3.0, REFUTED_COMMON * len(lt))


def refuted_match(row, index):
    """(ledger row, shared terms) when the row repeats a refuted idea the ledger already holds, else None"""
    title = str(row.get('title') or '')
    if 'RSI-CARD' in title or REFUTED_SKIP_RX.match(title):
        return None
    lt, df, cut = index
    slug = str(row.get('brief_rel') or '').replace('\\', '/').rsplit('/', 1)[-1].rsplit('.', 1)[0].replace('-', ' ').replace('_', ' ')
    rt = {w for w in _rf_terms('%s %s' % (title, slug)) if df.get(w, 0) <= cut}
    made, best = str(row.get('created_at') or ''), None
    for l, ts in lt:
        if made and str(l.get('at') or '') >= made:
            continue                                     # written after the row was filed: the row's own result, not a prior
        sh = {w for w in ts if w in rt and df[w] <= cut}
        rare = sum(1 for w in sh if df[w] <= REFUTED_RARE_DF)
        if len(sh) >= REFUTED_MIN_SHARED and rare >= REFUTED_MIN_RARE and len(sh) / len(rt) >= REFUTED_MIN_COVER:
            sc = (rare, len(sh) / len(rt), len(sh))
            if best is None or sc > best[0]:
                best = (sc, l, sh)
    return (best[1], best[2]) if best else None


def _lead_noted_since(full, since):
    """True when a lead (site, engine) wrote a hand note on the row after 'since': the router's own notes and the machinery's do not count"""
    notes = [n for n in (full.get('notes') or []) if isinstance(n, dict)]
    notes += [{'at': e.get('at'), 'by': e.get('by'), 'note': (e.get('data') or {}).get('note')} for e in (full.get('events') or [])
              if isinstance(e, dict) and e.get('kind') in ('note', 'status') and isinstance(e.get('data'), dict)]
    for n in notes:
        text = str(n.get('note') or n.get('text') or '').strip()
        if (text and str(n.get('by') or '') in REFUTED_LEADS and str(n.get('at') or '') > str(since or '')
                and not _is_auto_note(text) and not text.startswith('ALREADY-REFUTED')):
            return True
    return False


def refuted_pass(rows, ledger, hub, dry=False, state_path=None, now=None):
    """ROUTE-REFUTED-LOOKUP: {row id: ledger id} of the rows this pass must NOT route. The ledger comes in (ONE read per pass, made by the
    caller); matching is local. A new hold writes ONE note and is remembered in refuted_hold.json (written beside route_state.json: the
    router and IDLE-ROUTE both read and write it). A held row costs no hub call until its record moves (updated_at past the one saved
    after our note); then ONE read of that row decides: a lead's hand note releases it for good, anything else keeps it held."""
    now = time.time() if now is None else now
    path = state_path or REFUTED_HOLD
    st = {}
    if path != os.devnull:
        st = load_route_state(path)
    held, dirty, idx = {}, False, None

    def read(rid):
        try:
            return _task_of(hub.call('/api/v2/tasks/%s' % rid, tries=1))
        except Exception:                            # noqa: BLE001 - a failed read releases nothing
            return None
    for r in rows or []:
        rid = str(r.get('id') or '')
        if not rid:
            continue
        h = st.get(rid)
        if isinstance(h, dict):
            if h.get('released'):
                continue
            if str(r.get('updated_at') or '') > str(h.get('upd') or ''):
                full = read(rid)
                if full and _lead_noted_since(full, h.get('upd')):
                    h['released'] = round(now, 1)
                    dirty = True
                    print('route: %s released from ALREADY-REFUTED? (a lead noted it)' % rid)
                    continue
                if full:
                    h['upd'] = str(r.get('updated_at') or h.get('upd'))
                    dirty = True
            held[rid] = str(h.get('lid') or '')
            continue
        if idx is None:
            idx = refuted_index(ledger)
        m = refuted_match(r, idx)
        if not m:
            continue
        l, shared = m
        lid = str(l.get('id') or '')
        held[rid] = lid
        print('skip: ALREADY-REFUTED? %s ~ %s (%s)' % (rid, lid, ','.join(sorted(shared))))
        if dry:
            continue
        why = ' '.join(str(l.get('why') or l.get('idea') or '').split())[:200]
        note = ('ALREADY-REFUTED? %s (%s, %s): %s - a lead routes it if it is new (the router holds it; a note by site or engine '
                'after this one lets it go)' % (lid, str(l.get('at') or '')[:10], l.get('by') or '?', why))
        try:
            hub.call('/api/v2/tasks/%s/update' % rid, {'note': note}, tries=1)
        except Exception as e:                       # noqa: BLE001 - held this pass, noted again next pass (nothing recorded)
            print('route: could not note %s (%s); held, tried again next pass' % (rid, type(e).__name__))
            continue
        full = read(rid) or {}
        st[rid] = {'lid': lid, 'at': round(now, 1), 'upd': str(full.get('updated_at') or r.get('updated_at') or '')}
        dirty = True
    for rid in [k for k, v in st.items() if isinstance(v, dict) and not v.get('released')   # a released hold is for good: never pruned back into a re-hold
                and now - float(v.get('at') or 0) > REFUTED_KEEP_S]:
        del st[rid]
        dirty = True
    if dirty and not dry and path != os.devnull:
        _tmp = path + '.tmp'
        with open(_tmp, 'w', encoding='utf-8') as _f:
            json.dump(st, _f)
        _safe_replace(_tmp, path)
    return held


# BRIEF-GATE-ROUTER (mira's adversarial review 11-24, t_2611242339295c2bee: "the agent_table router routes without the
# check"): route_row.py refused an engine hand-off whose brief lacked EXISTING / KEEP / CHANGE ONLY / DONE WHEN (and
# BEFORE for a look), but `agent_table route --apply` sent the same row to a seat anyway. An engine-created build row
# made since BRIEF_GATE_FROM is now read in full (its brief file or notes, the live task shape) and stays unrouted until
# its brief has those lines; the route prints why. Other creators' rows route as before; an unreadable row routes as
# before (a hub hiccup never stalls the board).
BRIEF_GATE_FROM = '2026-11-25T01:30:00Z'


def brief_hold(rows, hub, detail=None):
    """(rows to route, [(row, missing lines)])"""
    try:
        sys.path.insert(0, HERE)
        import route_row as RR
    except ImportError:
        return list(rows), []
    detail = detail or (lambda rid: _task_of(hub.call('/api/v2/tasks/%s' % rid, tries=1)))
    keep, held = [], []
    for r in rows:
        if (str(r.get('created_by') or '') != 'engine' or str(r.get('created_at') or '') < BRIEF_GATE_FROM
                or not RR.needs_existing(r)):
            keep.append(r)
            continue
        try:
            task = detail(r.get('id')) or r
            miss = RR.brief_missing(RR.brief_text(task, hub), RR.is_visual(task))
        except Exception:                                  # noqa: BLE001 - unreadable routes as before
            keep.append(r)
            continue
        (held if miss else keep).append((r, miss) if miss else r)
    return keep, held


# TRADE-FIRST (engine 12-05, row t_261205010228cfac90): the route pass takes the rows our own generators file (told by the
# kind their title starts with) after every other row, so a row a lead filed by hand gets the free seats first. Measured
# 01:00Z by engine: 2 of 192 open free-lane rows were trading work, and rows were ranked in board order.
GENERATOR_KINDS = ('RSI-CARD', 'AUDIT-FIX', 'STUDY-SYNTH', 'FREE-REVIEW', 'CTX-EVAL', 'SOURCE-HUNT', 'EXPLORE')
GENERATOR_RX = re.compile(r'\s*(?:\[D\d+\]\s*)?(?:%s)(?![\w-])' % '|'.join(GENERATOR_KINDS))


def trade_first(rows):
    """rows with the GENERATOR_KINDS moved behind all others; the order inside each group stays (a stable sort)"""
    return sorted(rows, key=lambda r: bool(GENERATOR_RX.match(r.get('title') or '')))


def _focus_now():
    """the LIVE release focus - idle_route's own reader, so both routers answer from one file and one rule - or None"""
    try:
        import idle_route as IR
        return IR.release_focus()
    except Exception:                                    # noqa: BLE001 - fail open: no reader, no filter, never a broken route
        return None


def focus_refuses(row, seat, focus):
    """ROUTE-FOCUS: True when the active focus says this seat may not take this row (a PAID seat off the release's tag).

    One rule, two doors: idle_route's focus_allows decides, so `idle_route` and `agent_table route` can never disagree
    about which rows a paid seat may be given while the release is on."""
    if not focus or not seat:
        return False
    try:
        import idle_route as IR
        return not IR.focus_allows(seat, (row or {}).get('title'), focus)
    except Exception:                                    # noqa: BLE001 - fail open
        return False


def lead_hold(row, seat, goal=None):
    """LEAD-HOLD (row t_261209012438c180af part 4, engine 12-09 02:1xZ from site 102796): a lane's OWN page row is
    not offered to that lane's seat while its account reads over 95 % of the week - the row waits unrouted instead of
    being parked blocked by a strike. The rule is idle_route.lead_holds, so both doors say the same; no reader, no hold."""
    try:
        import idle_route as IR
        return bool(IR.lead_holds(seat, row, goal))
    except Exception:                                    # noqa: BLE001 - a gate that cannot read must not withhold work
        return False

def route_rows(rows, table, no=None, why=None, focus=None):
    """[(row, (agent, why))] for each row that ranks; each pick raises that agent's depth, so the next row sees it.
    no: {row id: [agents that declined it]} (ROUTE-DECLINE) - those agents are left out for that row only (the table's
    'gave', which never_for adds to the never list and ROUTE-WHY names apart).
    why: a dict ROUTE-WHY fills with {row id: rank's why} for every row, ranked or not (see route_why).
    ROUTE-FOCUS (row t_261209012438c180af, RELEASE-1209): while plans/release_focus.json is active a PAID seat may take
    only the release's own rows. A pick the focus refuses is ranked again with that seat declined - the same 'gave' rule
    every other refusal uses - so the row goes to the next seat that may take it (a free seat, or nobody), never
    silently to the paid one. `focus=None` reads the live file ONCE for the whole run; a test passes its own dict or {}."""
    table = {'agents': [dict(a) for a in table.get('agents') or []], 'never': table.get('never'), 'no_free': table.get('no_free'),
             'phones_live': table.get('phones_live'), 'phone_lanes': table.get('phone_lanes'), 'failed': table.get('failed'),
             'file_ctx': table.get('file_ctx'), 'proj_ctx': table.get('proj_ctx'), 'areas': table.get('areas')}
    by_name = {a['name']: a for a in table['agents']}
    _f = _focus_now() if focus is None else focus      # one read per run: every row answers from the same focus
    _goal, _goal_read = None, False                    # LEAD-HOLD: one goal.json read a pass, and only if a pick needs it
    out = []
    for r in rows:
        gave = set((no or {}).get(r.get('id')) or ())
        w = {} if why is not None else None
        g = None
        for _ in range(len(by_name) + 1):
            g = rank(r, dict(table, gave=gave) if gave else table, why=w)
            if not _goal_read:                             # LEAD-HOLD: read the power block at most once a pass
                _goal_read = True
                try:
                    import idle_route as _IRg
                    _goal = _IRg.power_goal() if not _f else None
                except Exception:                      # noqa: BLE001 - fail open
                    _goal = None
            if not g or not focus_refuses(r, g[0][0], _f) and not lead_hold(r, g[0][0], _goal):
                break
            gave.add(g[0][0])                          # ROUTE-FOCUS: this seat may not take this row; the next one ranks
        if why is not None:
            why[r.get('id')] = w
        if g:
            out.append((r, g[0]))
            by_name[g[0][0]]['depth'] = by_name[g[0][0]].get('depth', 0) + 1
    return out


def route_why(why, out, table):
    """ROUTE-WHY: (unranked rows by their bar - [(bar, count)], most first; the idle seats - [(seat, its commonest bar, on
    how many rows, of how many)]) from route_rows' why. An idle seat is up, not an app phone, not a lead or site/site2 (no
    filler: NO_FILLER, VISUAL_ONLY), under DEPTH_MAX after the run and given no row this run: the seat a reader asks
    about ('why does polaris sit with no row?')."""
    rows = collections.Counter(w.get('row') for w in (why or {}).values() if isinstance(w, dict) and w.get('row'))
    given = {g[0] for _, g in out or ()}
    n = len(why or {})
    idle = []
    for a in table.get('agents') or []:
        name = a.get('name')
        if (name in given or name in NO_FILLER or name in VISUAL_ONLY
                or not a.get('up', a.get('alive') != 'stopped') or a.get('depth', 0) >= DEPTH_MAX
                or (str(name).startswith(PHONE_PREFIX) and not str(name).endswith('_code'))):
            continue
        bars = collections.Counter((w.get('seats') or {}).get(name) for w in (why or {}).values() if isinstance(w, dict))
        bars.pop(None, None)
        if bars:
            b, k = bars.most_common(1)[0]
            idle.append((name, b, k, n))
    return rows.most_common(), idle


def route_why_seats(why):
    """ROUTE-WHY-SEATS: {bar: the seats that reached it on the rows it stopped, most rows first} from route_rows' why - the
    names the unranked-by-bar line prints beside each count"""
    by = {}
    for w in (why or {}).values():
        if isinstance(w, dict) and w.get('row'):
            by.setdefault(w['row'], collections.Counter()).update(w.get('row_seats') or ())
    return {b: [n for n, _ in c.most_common()] for b, c in by.items()}


# ---- selftest ---------------------------------------------------------------------------------------------------
def selftest():
    # ONE-ROOM (site 12-02): each run left 28 folders in %TEMP%.
    # Now every temp folder of a run lands in one, and that one goes when the run ends.
    import atexit, sweep as _one_sw, tempfile as _one_tf
    _one_tf.tempdir = _one_tf.mkdtemp(prefix='at_st_')
    atexit.register(_one_sw.remove, _one_tf.tempdir)
    os.environ['B4L_BOARD_SNAPSHOT'] = 'off'      # the selftest's planted boards only, never the machine's snapshot
    global RAT_CACHE, _spawn_warm, DESKTOP_HEALTH, AREAS_PATH, _spawn_seed, src_seen
    import tempfile as _tf
    _live_cache, _live_spawn, _live_desk = RAT_CACHE, _spawn_warm, DESKTOP_HEALTH
    _live_areas, _live_seed = AREAS_PATH, _spawn_seed
    live_seen = src_seen
    RAT_CACHE = os.path.join(_tf.mkdtemp(prefix='at_rat_'), 'ratings.json')   # RATINGS-MERGE: never the live file
    _spawn_warm = lambda names: None                                         # and never a real refresh child
    DESKTOP_HEALTH = os.path.join(os.path.dirname(RAT_CACHE), 'no_desktop_health.jsonl')   # DESKTOP-NET: never the live reading
    AREAS_PATH = os.path.join(os.path.dirname(RAT_CACHE), 'agent_table_areas.json')   # EXPERTISE-30D: never the live record
    _spawn_seed = lambda path: None                                          # and never a real seed child
    src_seen = lambda: {}                                                    # the plants supply their own lander history
    _focus_env = os.environ.get('B4L_RELEASE_FOCUS')
    os.environ['B4L_RELEASE_FOCUS'] = os.devnull   # ROUTE-FOCUS: the LIVE release file never decides a plant (tmp path below)
    _power_env = os.environ.get('B4L_POWER_GOAL')
    os.environ['B4L_POWER_GOAL'] = 'off'           # LEAD-HOLD: nor does the live accounts' weekly burn (no hub read in a plant)
    try:
        return _selftest()
    finally:
        if _focus_env is None:
            os.environ.pop('B4L_RELEASE_FOCUS', None)
        else:
            os.environ['B4L_RELEASE_FOCUS'] = _focus_env
        if _power_env is None:
            os.environ.pop('B4L_POWER_GOAL', None)
        else:
            os.environ['B4L_POWER_GOAL'] = _power_env
        RAT_CACHE, _spawn_warm, DESKTOP_HEALTH = _live_cache, _live_spawn, _live_desk
        AREAS_PATH, _spawn_seed = _live_areas, _live_seed
        src_seen = live_seen


def drop_paused(out, hub=None, fetch=None):
    """PAUSE-ROW (row t_261209012438c180af, RELEASE-1209): drop any pick whose row's NEWEST note is the hold mark
    ('PAUSED (engine ...', idle_route's own rule). A row the lead paused BY HAND is not work, and this door used to hand
    it straight out again on the next pass.

    One detail read per pick (cached by row id; `fetch` swaps it out for a plant), and a read that fails leaves the row IN:
    a router that cannot read a note is not a router that withholds work."""
    if not out:
        return out
    try:
        import idle_route as IR
    except Exception:                                    # noqa: BLE001 - no reader, no filter, never a broken route
        return out
    cache, keep = {}, []
    for row, g in out:
        rid = str((row or {}).get('id') or '')
        if rid not in cache:
            try:
                if fetch is not None:
                    cache[rid] = fetch(rid) or {}
                else:
                    cache[rid] = ((hub or _hub()).call('/api/v2/tasks/' + rid, tries=1, timeout=20) or {}).get('task') or {}
            except Exception:                            # noqa: BLE001 - fail open
                cache[rid] = {}
        if IR.last_note_paused(cache[rid]):
            print('skip: %s is held by its newest note (%s)' % (rid, (IR.last_note(cache[rid]) or '')[:60]))
        else:
            keep.append((row, g))
    return keep


def route_gate_apply(out, rows, table, whys=None, env=None):
    """SEAT-CONFIDENCE-ROUTE (row t_2612030342276229ff, tools/route_gate.py): with B4L_ROUTE_GATE=1/on a free pick
    below its measured bar moves to a paid helper (review) or the lane's lead (escalate) before the row ships.
    Unset or off returns the SAME list object (byte-identical route, the WIRE-UP rule: read the env at call time,
    never bind it at def time); a gate that cannot read its history is a no-gate run, never a stopped router."""
    if ((os.environ.get('B4L_ROUTE_GATE', '') if env is None else env) not in ('1', 'on')) or not out:
        return out
    try:
        import route_gate as _RG
        out, moved = _RG.apply_hook(out, {str(r.get('id')): r for r in rows}, _RG.load_history(), table)
        for rid, frm, to, act, sc, _w in moved:
            if whys is not None:
                whys[rid] = 'ROUTE-GATE %s: %s -> %s (P(pass)=%.3f)' % (act, frm, to, sc or 0.0)
        return out
    except Exception as _e:                              # noqa: BLE001 - routing never stops for the gate
        print('route-gate: skipped (%s)' % _e)
        return out


def _selftest():
    n = [0, 0]

    def t(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))

    def row(**kw):
        d = {'id': 't_x', 'title': '[D3] THREAD-FAM: a follow-up', 'lane': 'build', 'difficulty': 3, 'status': 'todo'}
        d.update(kw)
        return d

    _ex = {'agents': [{'name': 'fable', 'up': True, 'depth': 0, 'rating': 8}, {'name': 'orion', 'up': True, 'depth': 2, 'rating': 6}],
           'never': {'fable'}}
    t([n for n, _ in rank(row(title='[D3] X-ROW: y', lane='engine_helper2'), {'agents': [{'name': 'engine_helper2', 'up': True, 'depth': 9, 'rating': 6},
                                                         {'name': 'orion', 'up': True, 'depth': 0, 'rating': 9}]})] == ['engine_helper2'],
      'ROUTE-LANE-SEAT: a lane naming a seat keeps the row on that seat (red: the cheaper, less deep orion took it)')
    t([n for n, _ in rank(row(title='[D3] X-ROW: y', lane='fable'), _ex)] == ['orion'],
      'ROUTE-LANE-SEAT: a lane naming a never-listed seat routes as before')
    t([n for n, _ in rank(row(title='[D3] X-ROW: y'), _ex)] == ['orion'],
      'ROUTE-EXCLUDE: an agent on the never list gets no row even at the least depth (red without the list)')
    _ft = {'agents': [{'name': 'atlas', 'up': True, 'depth': 3, 'rating': 7}, {'name': 'engine_helper2', 'up': True, 'depth': 0, 'rating': 7}]}
    t(rank(row(title='[D3] RSI-SEED rs000261_gru_small: the GRU'), _ft) == []
      and [n for n, _ in rank(row(title='[D3] RSI-SEED x: y'), dict(_ft, agents=[dict(_ft['agents'][0], depth=1), _ft['agents'][1]]))] == ['atlas'],
      'FAMILY-TAKERS: an RSI-SEED row waits while atlas is full and goes to atlas when it has room, never to engine_helper2')
    t(never_route(os.path.join(os.path.expanduser('~'), 'no_such_file_route_exclude.json')) == set(),
      'ROUTE-EXCLUDE: no list file routes as before')
    import tempfile as _tf117                                              # FIX-1117 plants (the file's own local-import style)
    _mx = os.path.join(_tf117.mkdtemp(), 'route_exclude.json')
    with open(_mx, 'w', encoding='utf-8') as _f:                      # FIX-1117 M1 plant: the mis-edit crash shapes
        json.dump({'never': [['x']], 'why': 'a mis-edit'}, _f)
    t(never_route(_mx) == set(), 'ROUTE-EXCLUDE-MALFORMED: a nested-list row is skipped, no TypeError (red: the reader crashes)')
    with open(_mx, 'w', encoding='utf-8') as _f:
        _f.write('{never:')
    t(never_route(_mx) == set(), 'ROUTE-EXCLUDE-CORRUPT: a corrupt list file routes as before (fail open)')
    # ROUTE-LANE-KEEPS (antares 11-16): a row NAMED for a seat keeps it even while that seat is down, and a route that
    # expired (STICKY_S) or landed on another seat comes back to it in one note - never to the cheapest seat.
    _kt = {'agents': [{'name': 'bot', 'alive': 'stopped', 'depth': 0, 'rating': 6},
                      {'name': 'orion', 'up': True, 'depth': 0, 'rating': 9, 'price': 0}], 'never': set()}
    _kwn = 100000.0
    t([n for n, _ in rank(row(title='[D3] X-ROW: y', lane='bot'), _kt)] == ['bot']
      and [w for _, w in rank(row(title='[D3] X-ROW: y', lane='bot'), _kt)] == ['keep: lane bot'],
      'ROUTE-LANE-KEEPS: a lane-named row keeps its seat while that seat is DOWN (red: the cheapest, less deep orion took it after ROUTE-PIN-UP)')
    t([n for n, _ in rank(row(title='HEALTH H13:bot: failing scheduled entries: vultr:x', lane='build'), _kt)] == ['bot'],
      'ROUTE-LANE-KEEPS: a HEALTH H<n>:<owner>: title keeps its owner the same way (red: routed off bot to orion)')
    t(lane_seat({'lane': 'free', 'title': '[D3] X-ROW: y'}, _kt) is None and lane_seat({'lane': 'build'}, _kt) is None
      and lane_seat({'lane': 'public'}, _kt) is None,
      'ROUTE-LANE-KEEPS: a team lane (free/build/public) names no seat and ranks as before')
    _krows = [{'id': 't_keep', 'title': '[D3] X-ROW: y', 'lane': 'bot'},
              {'id': 't_wait', 'title': 'HEALTH H13:bot: failing scheduled entries: vultr:x', 'lane': 'build'},
              {'id': 't_free', 'title': '[D3] F-ROW: y', 'lane': 'free'}]
    _kst = {'t_keep': 'lyra', 't_wait': 'bot', 't_free': 'orion',
            '_at': {'t_keep': _kwn - STICKY_S - 60, 't_wait': _kwn - 3 * STICKY_S, 't_free': _kwn - 60}}
    _kheld, _kfree = hold_routed(_krows, {'agents': [dict(x) for x in _kt['agents']], 'never': set()}, _kst, now=_kwn)
    t([r['id'] for r in _kheld] == ['t_wait', 't_free'] and [r['id'] for r in _kfree] == ['t_keep'],
      'ROUTE-LANE-KEEPS: a 3-h-old route from a DOWN seat still holds its named row; an expired route from another seat is '
      'freed for one re-pin; a fresh free-lane route stays sticky as before (%s / %s)'
      % ([r['id'] for r in _kheld], [r['id'] for r in _kfree]))
    _krr = route_rows([_krows[0]], {'agents': [dict(x) for x in _kt['agents']], 'never': set()})
    t([g[0] for _, g in _krr] == ['bot'],
      'ROUTE-LANE-KEEPS: the whole path (hold_routed -> route_rows) puts the expired lane row back on its own seat (red: orion)')
    import tempfile as _tf
    class _FH:
        def __init__(self): self.calls = []
        def call(self, path, payload=None, tries=3): self.calls.append((path, payload)); return {}
    _fh, _sp, _told = _FH(), os.path.join(_tf.mkdtemp(), 'rs.json'), []
    _out = [({'id': 't_a', 'title': 'A'}, ('orion', 'least depth')), ({'id': 't_b', 'title': 'B'}, ('orion', 'least depth'))]
    _r1 = apply_routes(_out, _fh, _sp, say=lambda n, b: _told.append(n))
    _r2 = apply_routes(_out, _fh, _sp, say=lambda n, b: _told.append(n))
    t(_r1 == (2, 1) and _r2 == (0, 0) and _told == ['orion'] and all('/update' in c[0] and 'ROUTED orion' in c[1]['note'] for c in _fh.calls),
      'ROUTE-APPLY: a route is a note on the row plus one DM per agent; the next run notes nothing again (red: assign action, or repeats)')
    # ROUTE-SKIP-DELIVERED (11-22): the same path with the row's own record in hand - a delivered row is not noted at all,
    # and one whose re-read fails is noted as the page showed it (fail open, never a silent skip).
    _sp8, _fh8 = os.path.join(_tf.mkdtemp(), 'rs8.json'), _FH()
    _full = {'t_dn': {'task': {'id': 't_dn', 'notes': [{'at': '2026-11-21T18:59:52Z', 'note': 'READY forge/sl-cost 5cd3575234'}]}},
             't_live': {'task': {'id': 't_live', 'notes': [{'at': '2026-11-21T18:59:52Z', 'note': 'ROUTED orion: x'}]}}}

    def _rd8(rid):
        if rid == 't_err':
            raise RuntimeError('cc.Down')
        return _full[rid]
    _r8 = apply_routes([({'id': 't_dn', 'title': 'D'}, ('orion', 'x')), ({'id': 't_live', 'title': 'L'}, ('orion', 'x')),
                        ({'id': 't_err', 'title': 'E'}, ('orion', 'x'))], _fh8, _sp8, say=lambda n, b: None, refresh=_rd8)
    _upd8 = [c[0] for c in _fh8.calls if c[0].endswith('/update')]
    t(_r8 == (2, 1) and sorted(_upd8) == ['/api/v2/tasks/t_err/update', '/api/v2/tasks/t_live/update']
      and any('status=claimed' in c[0] for c in _fh8.calls),
      "ROUTE-SKIP-DELIVERED: a row whose own record says READY is never noted (red: SL-COST noted a second and third time); a "
      "work row is, and a failed re-read routes as before (%s)" % ([c[0] for c in _fh8.calls],))
    # ROUTE-SKIP-CLOSED (forge 11-22 12:2xZ, row t_261122122508eb8d51): delivered() read a READY note and the `ready`
    # fields, never the row's STATUS - and ROUTE-SKIP-DELIVERED already pays the row's own record one GET right here, so
    # the status comes free and a row that closes between the pool read and the note is still routed and paged. Measured
    # today on the three routes that reached forge: t_261121145936b71c82 was genuinely `todo` when routed (06:26Z) and
    # landed ten minutes later (06:36:54Z) - so the routes were honest and the cost was a 6-h-late DM (the waker's
    # backlog, named on that row, not this file); but the row was CLOSED by the time any seat read the route, and this
    # guard is what makes that impossible to page twice.
    t(delivered({'id': 'x', 'status': 'done', 'notes': []})[0] is True
      and delivered({'id': 'x', 'status': 'void', 'notes': []})[0] is True
      and delivered({'id': 'x', 'status': 'todo', 'notes': []})[0] is False
      and delivered({'id': 'x', 'status': 'claimed', 'notes': []})[0] is False,
      'ROUTE-SKIP-CLOSED: a done or void row is delivered, a todo or claimed row is not (red: the refreshed record said done and delivered() still called it work)')
    t(delivered({'id': 'x', 'status': 'done',
                 'notes': [{'at': '2026-11-22T12:00:00Z', 'note': 'FIX it again: the fix broke the re-read'}]})[0] is False,
      'ROUTE-SKIP-CLOSED: a FIX noted after the close still un-delivers it (ROUTE-UNDELIVERED keeps the note first)')
    _spc, _fhc = os.path.join(_tf.mkdtemp(), 'rsc.json'), _FH()
    _rc = apply_routes([({'id': 't_closed', 'title': 'C'}, ('orion', 'x'))], _fhc, _spc, say=lambda n, b: None,
                       refresh=lambda rid: {'task': {'id': rid, 'status': 'done', 'notes': []}})
    t(_rc == (0, 0) and not _fhc.calls,
      'ROUTE-SKIP-CLOSED: a row closed after the pool read costs no note and no DM (red: it was noted anyway - the row above '
      'landed 10 min after its route and any seat reading that route found it closed)')
    # CONTEXT-ROUTE (4) plants: red before the durable '_route_ev' log existed (no such key, no route_measure)
    _sp2, _fh2 = os.path.join(_tf.mkdtemp(), 'rs2.json'), _FH()
    _e1 = apply_routes([({'id': 't_ev', 'title': 'E'}, ('orion', 'x'))], _fh2, _sp2, say=lambda n, b: None, now=5000.0)
    _e2 = apply_routes([({'id': 't_ev', 'title': 'E'}, ('lyra', 'x'))], _fh2, _sp2, say=lambda n, b: None, now=6000.0)
    _e3 = apply_routes([({'id': 't_ev', 'title': 'E'}, ('lyra', 'x'))], _fh2, _sp2, say=lambda n, b: None, now=7000.0)
    _evl = load_route_state(_sp2).get('_route_ev', {}).get('t_ev')
    t(_e1 == (1, 1) and _e2 == (1, 1) and _e3 == (0, 0) and _evl == [['orion', 5000.0], ['lyra', 6000.0]],
      "CONTEXT-ROUTE(4): a re-route to a NEW seat appends a stamped event, the same seat appends nothing "
      "(red: no '_route_ev' log - before this build the week's bounces were uncountable)")
    _m1 = route_measure(_sp2, days=7.0, now=6000.0 + 86400.0)
    _m0 = route_measure(_sp2, days=7.0, now=5000.0 + 300 * 86400.0)
    t(_m1['rows'] == 1 and _m1['multi_seat'] == 1 and _m1['extra_routes'] == 1 and _m1['share_pct'] == 100.0
      and _m0 == {'rows': 0, 'multi_seat': 0, 'extra_routes': 0, 'share_pct': 0.0, 'since': _m0['since']},
      'CONTEXT-ROUTE(4): route_measure reads 1-of-1 seat-changed inside the window, 0 rows a window later (red: no --measure)')
    _sp3 = os.path.join(_tf.mkdtemp(), 'rs3.json')
    for _q in range(15):
        apply_routes([({'id': 't_cap', 'title': 'C'}, ('seat%02d' % _q, 'x'))], _FH(), _sp3, say=lambda n, b: None, now=10000.0 + _q)
    _cap = load_route_state(_sp3).get('_route_ev', {}).get('t_cap') or []
    t(len(_cap) == MEASURE_EV_CAP and _cap[-1][0] == 'seat14' and _cap[0][0] == 'seat03',
      'CONTEXT-ROUTE(4): the log is bounded at %d events per row, newest kept (red: unbounded growth in the state file)' % MEASURE_EV_CAP)
    # CONTEXT-ROUTE (1) plants: red without the file-context block (the owner of the brief's file must rank first)
    _bf = os.path.join(_tf.mkdtemp(), 'brief.md')
    open(_bf, 'w', encoding='utf-8').write('Read tools/zeta.py first; see tools/gamma.py too.\n')
    _ft = {'agents': [{'name': 'orion', 'up': True, 'depth': 0, 'rating': 9, 'price': 0},
                      {'name': 'router1', 'up': True, 'depth': 2, 'rating': 9, 'price': 5}], 'never': set(),
           'file_ctx': {'tools/zeta.py': ('router1', 1.0)}}
    _fr = rank(row(title='[D3] FILE-CTX: y', brief_rel=_bf), _ft)
    t([n for n, _ in _fr] == ['router1', 'orion'] and 'file context' in _fr[0][1],
      'CONTEXT-ROUTE(1): the seat that landed the file the brief names ranks first (red: the cheap idle orion took it)')
    _fr0 = rank(row(title='[D3] FILE-CTX: y', brief_rel=_bf), {k: v for k, v in _ft.items() if k != 'file_ctx'})
    _frn = rank(row(title='[D3] FILE-CTX: y'), _ft)
    t([n for n, _ in _fr0] == ['orion', 'router1'] and [n for n, _ in _frn] == ['orion', 'router1'],
      'CONTEXT-ROUTE(1): no ctx, or a row whose brief names no file, keeps the old cheapest-first order exactly')
    t(brief_files({'brief_rel': _bf}) == ['tools/zeta.py', 'tools/gamma.py']
      and brief_files({'brief_rel': os.path.join(_tf.mkdtemp(), 'no_such.md')}) == [],
      'CONTEXT-ROUTE(1): brief_files lists the named paths in first-seen order, [] on an unreadable brief')
    _fcx = src_file_ctx(['engine'], lander_lines=['09:29:43Z LANDED engine/x 1111111 as 2222222: green'],
                        now=time.time(), repo=os.path.join(_tf.mkdtemp(), 'nigit'))
    t(_fcx == {}, 'CONTEXT-ROUTE(1): an unresolvable merge sha is no context, never a crash (empty map)')
    # CONTEXT-ROUTE (2) plants: red without the project-context block (the seat that landed the project must rank
    # above the cheaper stranger) and red without project() (an untagged row would get context from a guess).
    t(project({'lane': 'site', 'title': 'x'}) == 'suite' and project({'title': 'CC-53: sign it'}) == 'suite'
      and project({'title': '[D2] FREE-REVIEW x: y'}) == 'engine'
      and project({'title': '[D3] RSI-CARD JG1: y', 'lane': 'free', 'brief_rel': 'engine/current/brief/x.md'}) == 'engine'
      and project({'lane': 'engine', 'title': 'x'}) == 'engine' and project({'lane': 'bot', 'title': 'x'}) == 'bot'
      and project({'title': 'HEALTH H13:bot: failing scheduled entries: vultr:x'}) == 'bot'
      and project({'title': '[D3] SOME-OTHER: y', 'brief_rel': 'forge/current/brief/x.md'}) == 'none',
      'CONTEXT-ROUTE(2): project() tags only from lane/title/brief_rel and reads none for the rest (red: no tag function)')
    _pjt = {'agents': [{'name': 'orion', 'up': True, 'depth': 0, 'rating': 9, 'price': 0},
                       {'name': 'router1', 'up': True, 'depth': 2, 'rating': 9, 'price': 5}], 'never': set(),
            'proj_ctx': {'engine': {'router1': 1.0}}}
    _pjr = rank(row(title='[D3] PROJ-CTX: y', brief_rel='engine/current/brief/x.md'), _pjt)
    t([n for n, _ in _pjr] == ['router1', 'orion'] and 'project context' in _pjr[0][1],
      'CONTEXT-ROUTE(2): a seat that landed the row\'s project in 24 h beats the cheaper idle stranger (red: orion took it)')
    _pj0 = rank(row(title='[D3] PROJ-CTX: y', brief_rel='engine/current/brief/x.md'),
                {k: v for k, v in _pjt.items() if k != 'proj_ctx'})
    _pjn = rank(row(title='[D3] PROJ-CTX: y', brief_rel='forge/current/x.md'), _pjt)
    t([n for n, _ in _pj0] == ['orion', 'router1'] and [n for n, _ in _pjn] == ['orion', 'router1'],
      'CONTEXT-ROUTE(2): no proj_ctx, an untagged row or a project nobody landed keeps the old cheapest-first order exactly')
    _pjf = rank(row(title='[D3] PROJ-CTX: y', brief_rel='engine/current/brief/x.md', lane='free'),
                dict(_pjt, agents=[dict(_pjt['agents'][0], depth=0), dict(_pjt['agents'][1], depth=DEPTH_MAX)]))
    t([n for n, _ in _pjf] == ['orion'],
      'CONTEXT-ROUTE(2): the depth cap still bounds project context - a full ctx seat is not offered (red: depth was bypassed)')
    _pcx = src_proj_ctx(['orion'], lander_lines=['09:29:43Z LANDED orion/x 1111111 as 2222222: green'],
                        site_raw=['site_land: trying orion/y 3333333 (row t_s)', 'LANDED 1 on base: orion/y'],
                        now=time.time(), repo=os.path.join(_tf.mkdtemp(), 'nigit2'), site_repo=os.path.join(_tf.mkdtemp(), 'nigit3'))
    t(_pcx == {}, 'CONTEXT-ROUTE(2): unresolvable shas in either lander are no context, never a crash (empty map)')
    # CONTEXT-ROUTE (3) plants: red without '_failed' (a row that bounced back would go to the seat that already refused it)
    _sp5, _fh5 = os.path.join(_tf.mkdtemp(), 'rs5.json'), _FH()
    apply_routes([({'id': 't_b', 'title': 'B'}, ('orion', 'x'))], _fh5, _sp5, say=lambda n, b: None, now=5000.0)
    _d5 = decline('t_b', 'orion', _sp5)
    apply_routes([({'id': 't_b', 'title': 'B'}, ('engine_helper', 'x'))], _fh5, _sp5, say=lambda n, b: None, now=6000.0)
    _st5 = load_route_state(_sp5)
    t(_d5 == ['orion'] and _st5.get('_failed') == {'t_b': ['orion']} and _st5.get('t_b') == 'engine_helper',
      "CONTEXT-ROUTE(3): a second note after a decline marks the seat failed for THIS row in '_failed' (red: no failure memory)")
    _btt = {'agents': [{'name': 'orion', 'up': True, 'depth': 0, 'rating': 9, 'price': 0},
                       {'name': 'engine_helper', 'up': True, 'depth': 1, 'rating': 7, 'price': 2}], 'never': set(),
            'failed': {'t_b': ['orion']}}
    _btr = rank(row(id='t_b', title='[D3] BUMP-ROW: y'), _btt)
    t([n for n, _ in _btr] == ['engine_helper'],
      'CONTEXT-ROUTE(3): rank() drops the seat that failed the row and the pricier seat wins (red: orion first again)')
    _bt0 = rank(row(id='t_b', title='[D3] BUMP-ROW: y'), {k: v for k, v in _btt.items() if k != 'failed'})
    _bt1 = rank(row(id='t_other', title='[D3] BUMP-ROW: y'), _btt)
    t([n for n, _ in _bt0] == ['orion', 'engine_helper'] and [n for n, _ in _bt1] == ['orion', 'engine_helper'],
      'CONTEXT-ROUTE(3): no failure memory, or one for another row, keeps the old order exactly')
    _btrr = route_rows([row(id='t_b', title='[D3] BUMP-ROW: y')], _btt)
    t([g[0] for _, g in _btrr] == ['engine_helper'],
      'CONTEXT-ROUTE(3): the live path - route_rows carries failed (and file_ctx/proj_ctx) into rank(), so a real '
      'route run also drops the seat that failed the row (red: the table copy stripped the keys, as it stripped file_ctx before)')
    apply_routes([({'id': 't_c', 'title': 'C'}, ('orion', 'x'))], _fh5, _sp5, say=lambda n, b: None, now=6100.0)
    t(load_route_state(_sp5).get('_failed') == {'t_b': ['orion']},
      'CONTEXT-ROUTE(3): a first note marks nothing failed - only a decline followed by a re-note does')
    decline('t_b', 'engine_helper', _sp5)
    apply_routes([({'id': 't_b', 'title': 'B'}, ('atlas', 'x'))], _fh5, _sp5, say=lambda n, b: None, now=7000.0)
    t(load_route_state(_sp5).get('_failed') == {'t_b': ['orion', 'engine_helper']},
      'CONTEXT-ROUTE(3): the ladder appends - every seat that declined and saw a re-note joins _failed (red: overwrite)')
    _sp6 = os.path.join(_tf.mkdtemp(), 'rs6.json')
    json.dump({'t_b': 'atlas', '_no': [['mis-edit']]}, open(_sp6, 'w', encoding='utf-8'))
    _r6 = apply_routes([({'id': 't_d', 'title': 'D'}, ('orion', 'x'))], _FH(), _sp6, say=lambda n, b: None, now=8000.0)
    t(_r6 == (1, 1) and load_route_state(_sp6).get('t_d') == 'orion',
      'CONTEXT-ROUTE(3): a hand-mis-edited _no (a list, FIX-1117 shape) notes on, never crashes the run (red: AttributeError)')
    _ipt = {'agents': [{'name': 'orion', 'up': True, 'alive': 'waiting', 'price': 0, 'harness': 'opencode'},
                       {'name': 'lyra', 'up': True, 'alive': 'working', 'price': 0, 'harness': 'opencode'},
                       {'name': 'site', 'up': True, 'alive': 'waiting', 'price': 3, 'harness': 'claude'}]}
    _ipr = [{'id': 't_o1', 'title': 'O1', 'status': 'todo'}, {'id': 't_o2', 'title': 'O2', 'status': 'claimed'},
            {'id': 't_l1', 'title': 'L1', 'status': 'todo'}, {'id': 't_s1', 'title': 'S1', 'status': 'todo'}]
    _ips, _ipsaid = {'t_o1': 'orion', 't_o2': 'orion', 't_l1': 'lyra', 't_s1': 'site'}, []
    _ip1 = idle_pull(_ipr, _ips, _ipt, say=lambda n, b: _ipsaid.append((n, b)), now=10000.0)
    _ip2 = idle_pull(_ipr, _ips, _ipt, say=lambda n, b: _ipsaid.append((n, b)), now=10000.0 + 60)
    _ip3 = idle_pull(_ipr, _ips, _ipt, say=lambda n, b: _ipsaid.append((n, b)), now=10000.0 + IDLE_PULL_S + 1)
    t(_ip1 == ['orion'] and _ip2 == [] and _ip3 == ['orion'] and len(_ipsaid) == 2 and _ipsaid[0][0] == 'orion'
      and 't_o1' in _ipsaid[0][1] and 't_o2' not in _ipsaid[0][1],
      'IDLE-PULL: only a WAITING free seat with its own unclaimed rows is told, at its inbox, once per window '
      '(red without idle_pull: orion starved 96 min on 4 routed rows)')
    _if = {'agents': [{'name': 'orion', 'up': True, 'depth': 2, 'rating': 4, 'price': 0},
                      {'name': 'engine_helper', 'up': True, 'depth': 0, 'rating': 7, 'price': 2},
                      {'name': 'lyra', 'up': True, 'depth': 0, 'rating': 4, 'price': 0}], 'never': set()}
    t([n for n, _ in rank(row(title='[D3] IDLE-ROW: y'), _if)][:3] == ['lyra', 'engine_helper', 'orion'],
      'IDLE-FIRST: an idle helper comes before a busy free seat; among idle seats the cheapest first (red: orion before engine_helper)')
    t(_inbox_of('lyra') == 'lyra' and _inbox_of('lyra') == 'lyra' and _inbox_of('orion') == 'orion',
      'DM-INBOX-ALIAS: a star name goes to the hub seat whose waker reads it, a hub name stays (red on master: the raw name)')
    class _Refused(object):
        returncode = 3
    class _Taken(object):
        returncode = 0
    t(_say_cc('lyra', 'x', run=lambda *a, **k: _Refused()) is False
      and _say_cc('lyra', 'x', run=lambda *a, **k: _Taken()) is True,
      'DM-REFUSED: a cc.py say the hub refused is False, a taken one is True (red on master: the code was dropped)')
    class _FH2:
        def __init__(self): self.calls = []
        def call(self, path, payload=None, tries=3):
            if 't_x' in path:
                raise OSError('read timed out')
            self.calls.append(path); return {}
    _fh2, _sp2 = _FH2(), os.path.join(_tf.mkdtemp(), 'rs2.json')
    _out2 = [({'id': 't_x', 'title': 'X'}, ('lyra', 'd')), ({'id': 't_y', 'title': 'Y'}, ('lyra', 'd'))]
    _r3 = apply_routes(_out2, _fh2, _sp2, say=lambda n, b: None)
    _st2 = json.load(open(_sp2, encoding='utf-8'))
    t(_r3 == (1, 1) and {k: v for k, v in _st2.items() if not k.startswith('_')} == {'t_y': 'lyra'} and 't_x' not in _st2.get('_at', {})
      and _fh2.calls == ['/api/v2/tasks/t_y/update'],
      'ROUTE-TOLERANT: a hub timeout on one note skips that row only; the rest go out and the state is written (red: the run dies)')
    # ROUTE-STICKY (site2 11-15): a fresh route stays with its agent even when another is less deep now; an old one, a
    # stopped agent or a never-listed one frees the row; a state from before the '_at' map starts its clock and still holds
    _now = 100000.0
    _vt = {'agents': [{'name': 'site', 'up': True, 'depth': 0}, {'name': 'site2', 'up': True, 'depth': 3},
                      {'name': 'orion', 'up': True, 'depth': 0}, {'name': 'lyra', 'alive': 'stopped', 'depth': 0}],
           'never': {'fable'}}
    _rows = [{'id': 't_v', 'title': 'HEALTH H2: x', 'lane': 'site', 'difficulty': 2}, {'id': 't_old', 'title': '[D2] Y-ROW: y'},
             {'id': 't_gone', 'title': '[D2] Z-ROW: z'}, {'id': 't_nev', 'title': '[D2] W-ROW: w'}, {'id': 't_new', 'title': '[D2] N-ROW: n'}]
    _st = {'t_v': 'site2', 't_old': 'orion', 't_gone': 'lyra', 't_nev': 'fable',
           '_at': {'t_v': _now - 1800, 't_old': _now - STICKY_S - 60, 't_gone': _now - 60, 't_nev': _now - 60}}
    _tab = {'agents': [dict(x) for x in _vt['agents']], 'never': _vt['never']}
    _held, _free = hold_routed(_rows, _tab, _st, now=_now)
    t([r['id'] for r in _held] == ['t_v'] and [r['id'] for r in _free] == ['t_old', 't_gone', 't_nev', 't_new']
      and [a['depth'] for a in _tab['agents'] if a['name'] == 'site2'] == [4],
      'ROUTE-STICKY: a 30-min-old route stays with site2 (and counts in its depth); a route older than STICKY_S, to a stopped '
      'agent or to a never-listed one is ranked again (%s / %s)' % ([r['id'] for r in _held], [r['id'] for r in _free]))
    _h2, _f2 = hold_routed([{'id': 't_hr', 'title': '[D3] FREE-REVIEW x', 'lane': 'free'}],
                           {'agents': [{'name': 'engine_helper', 'up': True, 'depth': 0}], 'never': set()},
                           {'t_hr': 'engine_helper', '_at': {'t_hr': _now - 3600}}, now=_now)
    _ex = expired_routes([{'id': 't_hr', 'title': 'x'}, {'id': 't_new', 'title': 'y'}, {'id': 't_cl', 'title': 'z', 'claim': {'by': 'a'}}],
                         {'t_hr': 'altair', 't_new': 'vega', 't_cl': 'lyra',
                          '_at': {'t_hr': _now - 3600, 't_new': _now - 60, 't_cl': _now - 3600}}, now=_now)
    t(_ex == {'t_hr': 'altair'}, 'ROUTE-EXPIRED-SKIP: an hour-old unclaimed route names its agent to skip; a fresh or claimed one does not (%r)' % _ex)
    _rr = route_rows([{'id': 't_hr', 'title': '[D3] X-ROW: x'}], {'agents': [{'name': 'altair', 'up': True, 'depth': 0, 'price': 0},
                                                                            {'name': 'capella', 'up': True, 'depth': 1, 'price': 1}]},
                     no={'t_hr': ['altair']})
    t([g[0] for _, g in _rr] == ['capella'], 'ROUTE-EXPIRED-SKIP: the row goes to another seat, not back to altair (%r)' % _rr)
    # ROUTE-COOLDOWN (engine 11-16 23:2xZ, S8 FIX-4): '_at' holds ONE time per row, so ROUTE-EXPIRED-SKIP alone let a
    # row bounce between two seats every 45 min. A seat routed inside 4 h that did not claim is left out, and every
    # ROUTED note names its priors, so a seat that skipped knows it skipped.
    _cd_rows = [{'id': 't_cd', 'title': '[D3] X-ROW: x'}, {'id': 't_old', 'title': '[D2] Y-ROW: y'},
                {'id': 't_cl', 'title': '[D2] Z-ROW: z', 'claim': {'by': 'lyra'}}]
    _cd_st = {'_prior': {'t_cd': [['lyra', _now - 600]], 't_old': [['lyra', _now - COOLDOWN_S - 60]],
                         't_cl': [['lyra', _now - 600]]}}
    _cd_tab = {'agents': [{'name': 'lyra', 'up': True, 'depth': 0, 'price': 0},
                          {'name': 'orion', 'up': True, 'depth': 1, 'price': 1}], 'never': set()}
    _cds = cooldown_skips(_cd_rows, _cd_st, now=_now)
    t(_cds == {'t_cd': ['lyra']},
      'ROUTE-COOLDOWN: a seat routed 10 min ago and unclaimed is skipped; one older than 4 h, or a claimed row, is not (%r)' % _cds)
    t([(r['id'], g[0]) for r, g in route_rows(_cd_rows[:1], _cd_tab, no=_cds)] == [('t_cd', 'orion')],
      'ROUTE-COOLDOWN: the row goes to the other seat, not back to the one that had it 10 min ago')
    t([g[0] for _, g in route_rows(_cd_rows[:1], _cd_tab)] == ['lyra'],
      'ROUTE-COOLDOWN: the plant is real - with no prior recorded the least-deep lyra takes it again')
    _trf = [{'id': 't_a%d' % i, 'title': '[D3] AUDIT-FIX tools/x%d.py' % i} for i in range(3)] + [{'id': 't_hand', 'title': '[D3] GAIN-ROW: x'}]
    _trf_tab = {'agents': [{'name': 'orion', 'up': True, 'depth': DEPTH_MAX - 1, 'price': 0}], 'never': set()}
    t([r['id'] for r, _ in route_rows(trade_first(_trf), _trf_tab)] == ['t_hand'],
      'TRADE-FIRST: a hand-filed row listed after 3 AUDIT-FIX rows gets the one free seat first')
    t([r['id'] for r, _ in route_rows(_trf, _trf_tab)] == ['t_a0'], 'TRADE-FIRST: the plant is real - board order gives it to the first AUDIT-FIX')
    _sp6 = os.path.join(_tf.mkdtemp(), 'rs6.json')
    json.dump({'_prior': {'t_cd': [['lyra', _now - 600]]}}, open(_sp6, 'w', encoding='utf-8'))
    _fh6 = _FH()
    apply_routes([({'id': 't_cd', 'title': 'C'}, ('orion', 'least depth'))], _fh6, _sp6, say=lambda n, b: None, now=_now)
    _n1 = [c[1]['note'] for c in _fh6.calls if '/update' in c[0]]
    t(len(_n1) == 1 and _n1[0].startswith('ROUTED orion:') and 'prior: lyra@%s' % _hhmmz(_now - 600) in _n1[0],
      'ROUTE-COOLDOWN: the second note names both seats - ROUTED orion plus prior lyra@<time> (%r)' % _n1)
    t(load_route_state(_sp6).get('_prior') == {'t_cd': [['lyra', _now - 600], ['orion', _now]]},
      'ROUTE-COOLDOWN: the seat just noted is recorded as a prior of its own row')
    apply_routes([({'id': 't_cd', 'title': 'C'}, ('lyra', 'least depth'))], _fh6, _sp6, say=lambda n, b: None, now=_now)
    t(len(_fh6.calls) == 1,
      'ROUTE-COOLDOWN: a third touch of lyra inside 4 h sends nothing (red: the row bounces between its seats again)')
    _sp7 = os.path.join(_tf.mkdtemp(), 'rs7.json')
    json.dump({'_prior': {'t_cd': [['lyra', _now - COOLDOWN_S - 60]]}}, open(_sp7, 'w', encoding='utf-8'))
    _fh7 = _FH()
    apply_routes([({'id': 't_cd', 'title': 'C'}, ('lyra', 'least depth'))], _fh7, _sp7, say=lambda n, b: None, now=_now)
    t(len(_fh7.calls) == 1 and 'prior:' not in _fh7.calls[0][1]['note'],
      'ROUTE-COOLDOWN: a prior older than 4 h is pruned, so the note names no stale seat')
    # ROUTE-SKIP-REFUTED (engine 11-16 19:1xZ): a row whose ledger holds a refuted hand-back naming it is not routed
    # again until a newer note lands on it; a hand-back that names a seat still reaches that seat; the row's own id
    # names it too (the brief's rule), and a ledger row that is not refuted never skips
    _led = [{'id': 'l_1', 'idea': 'Answer the W4 hunt-audit card for XRP auto: gpu-XRP6mSWPW-f033593d',
             'why': 'handed back: the seat lacks the box; the only record is ~/b4l/agents/forge/tmp/gpufinds/f033593d/x.json',
             'verdict': 'refuted', 'at': '2026-11-16T19:04:35Z',
             'tags': [], 'evidence': [{'type': 'artifact', 'ref': 'C:/Users/xxxxx/B4L/agents/forge/tmp/gpufinds/f033593d/x.json'}]},
            {'id': 'l_old', 'idea': 'gpu-XRP6mSWPW-f033593d', 'why': 'tried it', 'verdict': 'refuted',
             'at': '2026-11-15T10:00:00Z', 'tags': [], 'evidence': []},
            {'id': 'l_keep', 'idea': 'gpu-XRP6mSWPW-f033593d', 'why': 'kept: it worked', 'verdict': 'kept',
             'at': '2026-11-16T19:04:35Z', 'tags': [], 'evidence': []}]
    _hb_rows = [{'id': 't_hb', 'title': '[D3] goal W4 hunt audit: XRP auto: gpu-XRP6mSWPW-f033593d on a slice',
                 'updated_at': '2026-11-16T19:04:23Z'},
                {'id': 't_hb2', 'title': '[D3] goal W4 hunt audit: XRP auto: gpu-XRP6mSWPW-f033593d on a slice',
                 'updated_at': '2026-11-16T19:07:38Z'}]
    _names = ['orion', 'router4', 'engine', 'forge']
    _hb = handed_back(_hb_rows, ledger=_led, names=_names)
    t(list(_hb) == ['t_hb'] and _hb['t_hb'] == ('l_1', None),
      'ROUTE-SKIP-REFUTED: a refuted ledger row naming the card skips the row; a newer note on it routes again (%r)' % _hb)
    _hb_id = handed_back([{'id': 't_hb9', 'title': 'a row', 'updated_at': '2026-11-16T19:04:23Z'}],
                         ledger=[{'id': 'l_9', 'idea': 't_hb9 is blocked on the box', 'why': '', 'verdict': 'refuted',
                                  'at': '2026-11-16T19:04:35Z', 'tags': [], 'evidence': []}], names=_names)
    t(list(_hb_id) == ['t_hb9'], 'ROUTE-SKIP-REFUTED: a ledger row naming the t_ id skips the row too (%r)' % _hb_id)
    _hb3 = handed_back([{'id': 't_hb3', 'title': 'gpu-XRP6mSWPW-f033593d', 'updated_at': '2026-11-16T19:04:23Z'}],
                       ledger=[{'id': 'l_2', 'idea': 'gpu-XRP6mSWPW-f033593d: hand this to router4', 'why': '', 'verdict': 'refuted',
                                'at': '2026-11-16T19:04:35Z', 'tags': [], 'evidence': []}], names=_names)
    t(list(_hb3) == ['t_hb3'] and _hb3['t_hb3'][1] == 'router4',
      'ROUTE-SKIP-REFUTED: a hand-back that names a seat asks for that seat (%r)' % _hb3)
    # ROUTE-SKIP-JUDGES: digit guard pins _needles - a digit-free title must NOT match a refuted row mentioning common words like 'engine'
    _hb_nodig = handed_back([{'id': 't_nodig', 'title': 'FREE-REVIEW engine row on the ledger', 'updated_at': '2026-11-16T19:04:23Z'}],
                            ledger=[{'id': 'l_eng', 'idea': 'engine row failed', 'why': 'handed back: broken', 'verdict': 'refuted',
                                     'at': '2026-11-16T19:04:35Z', 'tags': [], 'evidence': []}], names=_names)
    t(_hb_nodig == {},
      'ROUTE-SKIP-JUDGES: digit-free title of 6+ letters is not skipped by a refuted ledger row mentioning common words (%r)' % _hb_nodig)
    _rr2 = route_rows(_hb_rows[:1], {'agents': [{'name': 'orion', 'up': True, 'depth': 0, 'price': 0}]},
                      no={'t_hb': ['orion']})
    t(_rr2 == [], 'ROUTE-SKIP-REFUTED: the skip reaches route_rows as an exclusion, so nothing is sent (%r)' % _rr2)
    t(not _h2 and [r['id'] for r in _f2] == ['t_hr'],
      'STICKY-45: a row routed 1 h ago and not claimed is ranked again (red with the 6 h hold: engine_helper kept 8)')
    t(is_visual(_rows[0]) and [n for n, _ in rank(_rows[0], _vt)][:1] == ['site'],
      'ROUTE-STICKY: the plant is real - ranked afresh, the visual row would move from site2 to the less deep site')
    _held3, _ = hold_routed(_rows[:1], {'agents': [dict(x) for x in _vt['agents']]}, {'t_v': 'site2'}, now=_now)
    _sp3, _fh3 = os.path.join(_tf.mkdtemp(), 'rs3.json'), _FH()
    json.dump({'t_v': 'site2'}, open(_sp3, 'w', encoding='utf-8'))
    apply_routes([({'id': 't_n2', 'title': 'N'}, ('orion', 'least depth'))], _fh3, _sp3, say=lambda n, b: None, now=_now)
    _st3 = load_route_state(_sp3)
    t([r['id'] for r in _held3] == ['t_v'] and _st3.get('_at') == {'t_v': _now, 't_n2': _now} and _st3.get('t_n2') == 'orion',
      'ROUTE-STICKY: a state from before the clock holds its row, and the next apply stamps every route with its time')
    # ROUTE-DECLINE (site2 11-15): an agent gives a held row back; the next run frees it and ranks it WITHOUT that agent,
    # even when that agent is the least deep (a seat: site/site2 are never the least-depth filler since ROUTE-NO-FILLER);
    # other rows and other routes are untouched; a second decline changes nothing
    _sp4 = os.path.join(_tf.mkdtemp(), 'rs4.json')
    json.dump({'t_c': 'lyra', 't_k': 'orion', '_at': {'t_c': _now - 60, 't_k': _now - 60}}, open(_sp4, 'w', encoding='utf-8'))
    _gave = decline('t_c', 'lyra', _sp4)
    _gave2 = decline('t_c', 'lyra', _sp4)
    _st4 = load_route_state(_sp4)
    _dt = {'agents': [{'name': 'lyra', 'up': True, 'depth': 0}, {'name': 'orion', 'up': True, 'depth': 5},
                      {'name': 'vega', 'up': True, 'depth': 2}], 'never': set()}
    _rc = [{'id': 't_c', 'title': '[D3] RSI-CARD x: y', 'difficulty': 3}, {'id': 't_k', 'title': '[D2] K-ROW: k'}]
    _h4, _f4 = hold_routed(_rc, {'agents': [dict(x) for x in _dt['agents']]}, _st4, now=_now)
    _o4 = route_rows(_f4, _dt, no=_st4.get('_no'))
    t(_gave == ['lyra'] and _gave2 == ['lyra'] and 't_c' not in _st4 and 't_c' not in _st4['_at'] and _st4.get('t_k') == 'orion'
      and [r['id'] for r in _h4] == ['t_k'] and [(r['id'], g[0]) for r, g in _o4] == [('t_c', 'vega')],
      'ROUTE-DECLINE: a declined row is freed and goes to the next agent (vega), never back to the less deep lyra; the other '
      'route stays (%s)' % ([(r['id'], g[0]) for r, g in _o4],))
    t([g[0] for _, g in route_rows(_f4, _dt)] == ['lyra'],
      'ROUTE-DECLINE: the plant is real - without the declined list the row goes straight back to lyra')
    _sp5 = os.path.join(_tf.mkdtemp(), 'rs5.json')
    json.dump({'t_m': 'site2'}, open(_sp5, 'w', encoding='utf-8'))

    class _FH5:                                  # the hub call of this run is when another agent declines (a mid-run write)
        def call(self, path, payload=None, tries=3):
            decline('t_m', 'site2', _sp5)
            return {}
    apply_routes([({'id': 't_z', 'title': 'Z'}, ('orion', 'least depth'))], _FH5(), _sp5, say=lambda n, b: None, now=_now)
    _st5 = load_route_state(_sp5)
    t(_st5.get('_no') == {'t_m': ['site2']} and _st5.get('t_z') == 'orion',
      'ROUTE-DECLINE: a decline written while a route run is going is kept by that run\'s own write (red: the run\'s older read wins)')
    t(family('[D4] LIVE-NOW feed: x') == 'LIVE-NOW' and family('kill G2 portfolio_sim/multi_replay.py lines 975-989')
      == 'kill G2 portfolio_sim/multi_replay.py' and family('no tag here') == '',
      'a row family is the CAPS-DASH word after [Dn], and the kill rows say "kill G2 <file>"')

    # PLANT 1: THREAD FIRST - the agent that held the family's last row takes the follow-up, even beside a less deep one
    table = {'agents': [
        {'name': 'opencode2', 'alive': 'working', 'rating': 6, 'specialty': ['THREAD-FAM'], 'held': 3, 'pushed': 3, 'depth': 2},
        {'name': 'site', 'alive': 'working', 'rating': 8, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 1},
        {'name': 'orion', 'alive': 'waiting', 'rating': 6, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0}]}
    got = rank(row(), table)
    t(got and got[0][0] == 'opencode2' and 'thread' in got[0][1],
      'THE THREAD PLANT: the row of family F goes to the agent that held F last, not to the least deep (%s)' % (got[:1],))
    # PLANT 2: a visual row never goes to a seat
    vis = row(title='[D3] LIVE-NOW look: the live page', lane='site')
    gotv = rank(vis, table)
    t(gotv and all(name in VISUAL_ONLY for name, _ in gotv) and not any(name == 'opencode2' for name, _ in gotv),
      'THE VISUAL PLANT: a look/page row goes to site or site2 only, never a seat (%s)' % ([x[0] for x in gotv],))
    # RATINGS-ONE (site2 11-15): a stale ratings cache starts ONE refresh; a second table run while it runs starts none; a
    # refresh that died (its mark older than RAT_WARM_S) does not block the next. Red without the guard: two spawns at step 2
    _rc6 = os.path.join(_tf.mkdtemp(), 'rat.json')
    json.dump({'at': _now - 700, 'ratings': {'a': 5}}, open(_rc6, 'w', encoding='utf-8'))
    _sp6 = []
    _r6a = src_ratings(['a'], now=_now, cache=_rc6, spawn=_sp6.append)
    _r6b = src_ratings(['a'], now=_now + 10, cache=_rc6, spawn=_sp6.append)
    _n6b = len(_sp6)
    src_ratings(['a'], now=_now + RAT_WARM_S + 1, cache=_rc6, spawn=_sp6.append)
    json.dump({'at': _now, 'ratings': {'a': 6}}, open(_rc6, 'w', encoding='utf-8'))
    _r6d = src_ratings(['a'], now=_now + 5, cache=_rc6, spawn=_sp6.append)
    t(_r6a == {'a': 5} and _r6b == {'a': 5} and _n6b == 1 and len(_sp6) == 2 and _r6d == {'a': 6},
      'RATINGS-ONE: one refresh at a time - a stale cache spawns once, a second run while it runs spawns none, a dead '
      'refresh (older than RAT_WARM_S) lets the next one go, a fresh cache spawns none (spawns %d then %d)' % (_n6b, len(_sp6)))
    # RATINGS-MERGE (engine 11-16): a refresh of ONE name keeps the other ratings, and a None answer keeps a known one.
    # Red on the old code: the cache became {'nova7': None} and every seat ranked as unrated.
    _rc7 = os.path.join(_tf.mkdtemp(), 'rat.json')
    json.dump({'at': _now - 700, 'ratings': {'lyra': 4, 'atlas': 7}}, open(_rc7, 'w', encoding='utf-8'))
    _m7 = write_ratings(_rc7, {'nova7': None, 'atlas': None, 'lyra': 5}, now=_now)
    _d7 = json.load(open(_rc7, encoding='utf-8'))
    t(_m7 == {'lyra': 5, 'atlas': 7, 'nova7': None} and _d7['ratings'] == _m7 and _d7['at'] == _now,
      'RATINGS-MERGE: a refresh of a few names merges into the cache - atlas 7 kept through a None answer, lyra 4 -> 5, '
      'nova7 added (got %s)' % (_m7,))
    # RATINGS-MERGE: the selftest itself never reaches the live cache file or spawns a real refresh
    t(RAT_CACHE != os.path.join(HOME, 'B4L', 'agents', 'engine', 'agent_table_ratings.json') and
      _spawn_warm(['x']) is None,
      'RATINGS-MERGE: the selftest runs on a temp ratings file and a no-op refresh spawner, never the live cache')
    # a D5 row is offered only to a seat rated 5 or more once ratings are known (LEAD-S2: lyra 4 was refused by the hub)
    _g5 = rank(row(title='[D5] LEAD-SX: a study', difficulty=5), {'agents': [
        {'name': 'lyra', 'up': True, 'depth': 0, 'rating': 4, 'price': 0},
        {'name': 'antares', 'up': True, 'depth': 1, 'rating': 6, 'price': 1}]})
    t([x[0] for x in _g5][:1] == ['antares'] and 'lyra' not in [x[0] for x in _g5],
      'RATINGS-MERGE: with ratings known, a D5 row skips a rating-4 seat (got %s)' % ([x[0] for x in _g5],))
    # RATING-LAST (FIX-1118 F1, row t_261117133517b6f8b4, from the review of f0553aec): the OTHER half of LEAD-S2.
    # The gate reads an EXPLICIT rating None as UNLIMITED, and table()/RATINGS-MERGE carry exactly that shape for a name
    # the hub could not rate; cheapest-first then handed the D5 to the unrated seat and the hub 403s such claims (the
    # review's measured repro put nova7 FIRST). The sink in the deepest key demotes it behind every rated candidate -
    # never dropped (a cold table of all-None still routes, THE UP PLANT). Plant: drop the sink term and nova7 (price 0)
    # returns to position 0 over antares (price 5), red.
    _rg = {'agents': [{'name': 'nova7', 'up': True, 'depth': 0, 'rating': None, 'price': 0},
                      {'name': 'lyra', 'up': True, 'depth': 0, 'rating': 4, 'price': 0},
                      {'name': 'antares', 'up': True, 'depth': 0, 'rating': 6, 'price': 5}]}
    _d5 = [x[0] for x in rank(row(title='[D5] LEAD-SX: a study', difficulty=5), _rg)]
    t(_d5[:1] == ['antares'] and 'lyra' not in _d5 and _d5[1:] == ['nova7'],
      'RATING-LAST: the unrated cheap seat is demoted behind the rated one, not dropped (got %s)' % (_d5,))
    _solo = [x[0] for x in rank(row(title='[D8] LEAD-SX: b study', difficulty=8),
                                {'agents': [{'name': 'nous9', 'up': True, 'depth': 0, 'rating': None}]})]
    t(_solo == ['nous9'], 'RATING-LAST: demoted, never dropped - an only unrated seat still takes the D8 (got %s)' % (_solo,))
    # RATINGS-ATOMIC (FIX-1118 F2, same row): the merge depends on tmp+replace, and the review's mutant M5 - writing
    # straight onto the live file - survived 82/82 and 8 passed. A half-written cache makes every rating None until the
    # next refresh answers (Finding 1's fault, fleet-wide). Plant: the spy records the replace; revert M5 and the
    # recording is empty. The blocked-dir arm pins the other half: a temp write that cannot land leaves NO live file.
    _rp, _real_replace = [], os.replace

    def _spy_replace(src, dst, *a):
        _rp.append((src, dst))
        return _real_replace(src, dst, *a)

    os.replace = _spy_replace
    try:
        write_ratings(os.path.join(_tf.mkdtemp(prefix='at_rat_w_'), 'ratings.json'), {'zz1': 5}, now=1.0)
    finally:
        os.replace = _real_replace
    t(bool(_rp) and _rp[-1][1].endswith('ratings.json') and _rp[-1][0] == _rp[-1][1] + '.tmp',
      'RATINGS-ATOMIC: the cache lands only through os.replace(<path>.tmp, <path>) (red: a direct write, M5)')
    _blk = os.path.join(_tf.mkdtemp(prefix='at_rat_b_'), 'notdir')
    with open(_blk, 'w', encoding='utf-8') as _f:
        _f.write('x')
    _bf = os.path.join(_blk, 'ratings.json')
    t(write_ratings(_bf, {'zz2': 6}) == {'zz2': 6} and not os.path.exists(_bf),
      'RATINGS-ATOMIC: a temp write that cannot land leaves no live file and costs the caller nothing (fail open)')
    # PLANT 2b: an empty queue does not make site/site2 the filler for a non-visual row; a family they hold still comes
    fill = {'agents': [
        {'name': 'site2', 'alive': 'waiting', 'rating': 8, 'specialty': ['ROUTE-STICKY'], 'held': 2, 'pushed': 2, 'depth': 0},
        {'name': 'orion', 'alive': 'working', 'rating': 6, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 2}]}
    gotf = rank(row(title='[D3] RSI-CARD RS000666 Branch WAVES AND CYCLES: cycle math'), fill)
    goth = rank(row(title='[D3] ROUTE-STICKY: a follow-up'), fill)
    t([x[0] for x in gotf] == ['orion'] and goth and goth[0][0] == 'site2' and 'least depth' not in goth[0][1],
      'THE NO-FILLER PLANT: a study card goes to orion, not to site2 with 0 open; a family site2 holds still goes to it '
      '(%s / %s)' % ([x[0] for x in gotf], goth[:1]))
    # PLANT 3: an open app session is alive even when agent_ctl says stopped (the hub silent: only the session says so)
    st = alive_state('opencode2', {}, {'health': 'stopped', 'running': False}, {'opencode2'})
    t(up_state('router1', {'running': True}, set(), set(), {'work_status': 'deaf', 'unanswered_dm': 6}) is False,
      'ROUTE-SKIP-DEAF: a running seat the hub calls deaf takes no new row')
    t(up_state('orion', {'running': True}, set(), set(), {'work_status': 'working', 'unanswered_dm': 4, 'oldest_unanswered_s': 2400}) is False,
      'ROUTE-SKIP-DEAF: 4 DMs unread for 40 min is deaf too')
    t(up_state('vega', {'running': True}, set(), set(), {'work_status': 'working', 'unanswered_dm': 2, 'oldest_unanswered_s': 600}) is True,
      'ROUTE-SKIP-DEAF: a working seat with 2 fresh DMs is still up')
    t(up_state('polaris', {'running': True, 'health': 'limited', 'where': 'desktop', 'turn_age_s': 60}, set(), set(), {}, net=True) is False
      and up_state('polaris', {'running': True, 'health': 'awake', 'where': 'desktop', 'turn_age_s': 60}, set(), set(), {}, net=True) is True,
      'SEAT-HELD: a seat out of quota (agent_ctl health limited: its waker holds every DM) is not up, however fresh its turn age')
    st2 = alive_state('opencode2', {'work_status': 'working'}, {'health': 'stopped', 'running': False}, {'opencode2'})
    t(st != 'stopped' and st2 == 'working',
      'THE APP-SESSION PLANT: an open app session reads alive, agent_ctl\'s stopped does not win (%s / %s)' % (st, st2))
    # PLANT 4: a FIX on the agent's own sha counts against its held
    lines = ['03:00:00Z READY b/x 111111111111 from orion (row t_a)',
             '03:01:00Z FIX b/x 111111111111: red at tools/x.py --selftest',
             '03:02:00Z READY b/y 222222222222 from orion (row t_b)',
             '03:03:00Z LANDED b/y 222222222222 as abcdef123456: green']
    rec = lander_record(lines, {'t_a': {'title': '[D3] THREAD-FAM: a'}, 't_b': {'title': '[D3] THREAD-FAM: b'}})
    z = rec.get('orion') or {}
    t(z.get('ready') == 2 and z.get('held') == 1 and z.get('fix') == 1,
      'THE FIX PLANT: a FIX on the agent\'s own sha is not held (held %s of %s, fix %s)' % (z.get('held'), z.get('ready'), z.get('fix')))
    # EXPERTISE: areas counted like families; Wilson keeps 1 of 1 below 9 of 10; the tier ranks the proven seat first
    rec_a = lander_record(lines, {'t_a': {'title': '[D3] A-FAM: a', 'area': 'research'},
                                  't_b': {'title': '[D3] B-FAM: b', 'area': 'research'}})
    t((rec_a.get('orion') or {}).get('areas') == {'research': [1, 2]}, 'EXPERTISE: the lander record counts held/pushed per area')
    t(wilson_low(9, 10) > wilson_low(1, 1) and wilson_low(0, 0) == 0.0 and expertise({'x': [2, 2], 'y': [9, 10], '-': [9, 9]})
      == [{'area': 'y', 'held': 9, 'pushed': 10, 'score': round(wilson_low(9, 10), 3)}],
      'EXPERTISE: 9 of 10 outranks 1 of 1, an area under 3 pushes does not count, a row with no area is not an area')
    ex_t = {'agents': [{'name': 'orion', 'alive': 'working', 'rating': 6, 'specialty': [], 'held': 0, 'pushed': 0,
                        'depth': 0, 'expertise': []},
                       {'name': 'lyra', 'alive': 'working', 'rating': 6, 'specialty': [], 'held': 0, 'pushed': 0,
                        'depth': 2, 'expertise': [{'area': 'research', 'held': 9, 'pushed': 10, 'score': 0.6}]}]}
    rk = rank(row(id='t_e', title='[D3] NEW-FAM: x', area='research'), ex_t)
    t(rk and rk[0][0] == 'lyra' and 'expertise: research' in rk[0][1],
      'EXPERTISE: the seat proven in the row\'s area ranks first, ahead of a less busy unproven one (%s)' % (rk[:2],))
    t(rank(row(id='t_f', title='[D3] NEW-FAM: y'), ex_t)[0][0] == 'orion',
      'EXPERTISE: a row with no area keeps the old order (the least busy first)')
    lead_t = {'agents': [{'name': 'site', 'alive': 'working', 'rating': 9, 'specialty': [], 'held': 0, 'pushed': 0,
                          'depth': 0, 'expertise': [{'area': 'code', 'held': 43, 'pushed': 43, 'score': 0.92}]},
                         {'name': 'orion', 'alive': 'working', 'rating': 6, 'specialty': [], 'held': 0, 'pushed': 0,
                          'depth': 2, 'expertise': []}]}
    rf = rank(row(id='t_fm', title='[D3] FREE-MUTATE x: 10 mutants', area='code', lane='free'), lead_t)
    rc = rank(row(id='t_cd', title='[D3] NEW-FAM: y', area='code'), lead_t)
    t([n for n, _ in rf] == ['orion'] and 'site' not in [n for n, _ in rc],
      'FREE-NOT-LEADS: a lane-free row never goes to a lead, and no lead is picked by an area score (site\'s FIX 83147: %s / %s)'
      % (rf, rc))
    _n = time.time()
    _iso_n = lambda h: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_n - h * 3600))
    brows = [{'id': 'b%d' % i, 'status': 'done', 'area': 'research', 'assignee': 'orion', 'difficulty': 3 + i,
              'done_at': _iso_n(i + 1)} for i in range(4)]
    brows += [{'id': 'bv', 'status': 'void', 'area': 'research', 'claim': {'by': 'orion'}, 'updated_at': _iso_n(2)},
              {'id': 'bu', 'status': 'void', 'area': 'research', 'assignee': 'orion', 'updated_at': _iso_n(2)},
              # VOID-CHARGE: the hub's own shape of a claimed void - claim cleared, the claimer in assignee + claimed_at
              {'id': 'bh', 'status': 'void', 'area': 'research', 'assignee': 'orion', 'claim': None,
               'claimed_at': _iso_n(3), 'updated_at': _iso_n(2)},
              {'id': 'br', 'status': 'done', 'area': 'research', 'assignee': 'lyra', 'retry_of': 'b0', 'done_at': _iso_n(1)},
              {'id': 'bo', 'status': 'done', 'area': 'research', 'assignee': 'orion', 'done_at': _iso_n(24 * 40)}]
    ba = board_areas(brows, _n)
    t(ba.get('orion', {}).get('research') == [3, 6, 6] and ba.get('lyra', {}).get('research') == [1, 1, 0],
      'EXPERTISE-FROM-BOARD: done is held; a CLAIMED void (by claim, or in the hub\'s shape: assignee + claimed_at) and a '
      'retried row are pushed, not held; an unclaimed void and a row older than 30 days do not count; hardest = the '
      'highest difficulty held (%s)' % (ba,))
    # EXPERTISE-30D: the board copy holds 7 days; the per-day record keeps the 30. A seat with 4 code rows done 8-20 days
    # ago, the table job every 6 h seeing only the copy of its own time: the record still holds them, equals one straight
    # 30-day count of the whole board, and drops a day 31 days old. Red on master: no record (expertise from 7 days only).
    _ad = __import__('tempfile').mkdtemp(prefix='at_areas_')
    _ap = os.path.join(_ad, 'agent_table_areas.json')
    _N0 = 1800000000.0
    _iso0 = lambda s: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(s))
    _full = [{'id': 'f%d' % i, 'status': 'done', 'area': 'ops', 'assignee': 'filler', 'difficulty': 2,
              'done_at': _iso0(_N0 - i * 10800 - 600)} for i in range(40 * 8)]
    _full += [{'id': 'c%d' % d, 'status': 'done', 'area': 'code', 'assignee': 'orion', 'difficulty': 4,
               'done_at': _iso0(_N0 - d * 86400)} for d in (8, 12, 16, 20)]
    _copy = lambda at: [r for r in _full if at - 7 * 86400 <= iso_s(r['done_at']) <= at]
    for _k in range(33 * 4):
        areas_record(_copy(_N0 - 33 * 86400 + _k * 21600), _N0 - 33 * 86400 + _k * 21600, path=_ap)
    _rec, _inf = areas_record(_copy(_N0), _N0, path=_ap)
    _lo = areas_window(_N0)[0]
    t((_rec.get('orion') or {}).get('code') == [4, 4, 4] and not (board_areas(_copy(_N0), _N0).get('orion') or {}).get('code')
      and _rec == board_areas(_full, _N0, since=_lo * 86400) and _inf.get('missing') == 0
      and min(load_areas(_ap)['days']) >= day_key(_lo),
      'EXPERTISE-30D: 4 code rows done 8-20 days ago stay in the record past the 7-day copy (the copy alone: none), the '
      'record equals one 30-day count (a day frozen once, none missed) and a day past 30 leaves (%s, %s)'
      % ((_rec.get('orion') or {}).get('code'), _inf))
    __import__('shutil').rmtree(_ad, ignore_errors=True)
    td_s = __import__('tempfile').mkdtemp(prefix='at_setup_')
    os.makedirs(os.path.join(td_s, 'router9'))
    open(os.path.join(td_s, 'router9', 'config.yaml'), 'w', encoding='utf-8').write(
        'model:\n  default: m1\nagent:\n  reasoning_effort: max\n  max_turns: 200\ndelegation:\n  max_iterations: 200\n')
    t(seat_setup('router9', hermes=td_s, opencode=td_s) == {'model': 'm1', 'effort': 'max', 'subagents': True,
                                                           'max_turns': 200, 'fallbacks': 0}
      and seat_setup('nobody', hermes=td_s, opencode=td_s) == {},
      'SEAT-SETUP: a seat\'s model, effort and sub-agents come from its own config; no config, no setup')
    open(os.path.join(td_s, 'router9', 'config.yaml'), 'w', encoding='utf-8').write('model:\n  default: m1\ndelegation: true\n')
    _bare = seat_setup('router9', hermes=td_s, opencode=td_s).get('subagents')
    open(os.path.join(td_s, 'router9', 'config.yaml'), 'w', encoding='utf-8').write('model:\n  default: m1\ndelegation:\n  enabled: false\n')
    t(_bare is True and seat_setup('router9', hermes=td_s, opencode=td_s).get('subagents') is False,
      'SEAT-SETUP-DELEGATION: a truthy non-mapping delegation reads as on, never a crash; a mapping honors enabled')
    # PLANT 5: route raises the picked agent's depth after each pick, so 3 rows over 2 equal agents split 2/1, not 3/0
    eq = {'agents': [{'name': n, 'alive': 'working', 'rating': 6, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0}
                     for n in ('orion', 'lyra')]}
    split = [g[0] for _, g in route_rows([row(id='t_%d' % i, title='[D3] OTHER-FAM: r%d' % i)
                                          for i in range(3)], eq)]
    t(sorted(split.count(n) for n in ('orion', 'lyra')) == [1, 2] and eq['agents'][0]['depth'] == 0,
      'THE DEPTH PLANT: 3 rows over 2 equal agents split 2/1, the caller\'s table untouched (%s)' % (split,))
    # PLANT 6: the visual branch takes the least deep too, so site and site2 share the visual rows 1/1, not 2/0
    eqv = {'agents': [{'name': n, 'alive': 'working', 'rating': 8, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0}
                      for n in ('site', 'site2')]}
    vsplit = [g[0] for _, g in route_rows([row(id='t_v%d' % i, title='[D3] LOOK-FAM: page %d' % i, lane='site')
                                           for i in range(2)], eqv)]
    t(sorted(vsplit) == ['site', 'site2'],
      'THE VISUAL DEPTH PLANT: 2 visual rows over site and site2 go 1/1 (%s)' % (vsplit,))
    # PLANT 7: a paused or stopped agent gets no route, even when the hub still says working; an agent with no agent_ctl
    # line is up on its own fresh DM (fable 11-15) or fresh claim (the last 30 min)
    T0 = 1700000000
    iso = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(T0 - 300))
    todo = [row(id='t_r%d' % i, title='[D8] OTHER-FAM: r%d' % i, difficulty=8) for i in range(4)]
    tblu = build(now=T0, src={
        'board': lambda: todo + [row(id='t_c', assignee='nous9', status='claimed', claim={'by': 'nous9', 'at': iso})],
        'registry': lambda: [{'id': 'orion', 'work_status': 'working', 'last_msg_age_s': 60},
                             {'id': 'lyra', 'work_status': 'working', 'last_msg_age_s': 9999},
                             {'id': 'fable', 'work_status': '', 'last_msg_age_s': 600},
                             {'id': 'nous9', 'work_status': '', 'last_msg_age_s': None},
                             {'id': 'oldie', 'work_status': 'working', 'last_msg_age_s': 7200}],
        'ctl': lambda: [{'name': 'orion', 'health': 'dormant', 'running': False},
                        {'name': 'lyra', 'health': 'stopped', 'running': False},
                        {'name': 'opencode1', 'health': 'awake', 'running': True},
                        # ROSTER-ONLY: roster seats with no process read of their own (an app session not open yet)
                        {'name': 'fable'}, {'name': 'nous9'}, {'name': 'oldie'}],
        'apps': lambda: set(), 'lander': lambda: [], 'ratings': lambda names: {}, 'skills': lambda: []})
    up = {a['name']: a.get('up') for a in tblu.get('agents') or []}
    usplit = [g[0] for _, g in route_rows(todo, tblu)]
    t(up == {'fable': True, 'nous9': True, 'oldie': False, 'opencode1': True, 'orion': False, 'lyra': False}
      and set(usplit) == {'nous9', 'opencode1'},
      'THE UP PLANT: paused orion and stopped lyra get no route, fable (fresh DM) and nous9 (fresh claim) are up; the D8 rows '
      'then go to the two cheaper seats, fable eligible but priced out (%s -> %s)'
      % (up, usplit))
    # DEAF-OWED (forge 11-17): the DM-owed line is the WHOLE unread rule. One DM owed for over 10 min is deaf, exactly 10 min
    # is not yet; 3 unread for 30 min is deaf (the redundant `unread >= 3 and old > 1800` arm that used to sit above this line
    # decided nothing - see deaf_now's docstring); and the hub's own deaf mark is deaf with no DM at all.
    t(deaf_now({'unanswered_dm': 1, 'oldest_unanswered_s': 601}) is True
      and deaf_now({'unanswered_dm': 1, 'oldest_unanswered_s': 600}) is False
      and deaf_now({'unanswered_dm': 3, 'oldest_unanswered_s': 1801}) is True
      and deaf_now({'unanswered_dm': 6, 'oldest_unanswered_s': 601}) is True
      and deaf_now({'work_status': 'deaf', 'unanswered_dm': 0}) is True
      and deaf_now({'work_status': 'working', 'unanswered_dm': 0}) is False,
      'DEAF-OWED: one DM owed over 10 min is deaf (exactly 10 min is not), 3 unread for 30 min is deaf, and the hub\'s deaf '
      'mark alone is deaf')
    # ROSTER-ONLY PLANT (t_261116211440ed3e40): the hub registry still holds retired names (groq working on an old word,
    # phone2, cc_app); the roster is agent_ctl's seats plus the open app sessions. Red on the old union of registry and ctl.
    _ro = build(now=T0, src={
        'board': lambda: [], 'registry': lambda: [{'id': 'groq', 'work_status': 'working', 'last_msg_age_s': 30},
                                                  {'id': 'phone2', 'work_status': 'offline'}, {'id': 'cc_app'},
                                                  {'id': 'orion', 'work_status': 'working'}],
        'ctl': lambda: [{'name': 'orion', 'running': True}, {'name': 'phone', 'running': None}],
        'apps': lambda: {'engine_helper2'}, 'lander': lambda: [], 'ratings': lambda names: {}, 'skills': lambda: []})
    _rn = [a['name'] for a in _ro.get('agents') or []]
    t(_rn == ['engine_helper2', 'orion', 'phone'],
      'ROSTER-ONLY: only agent_ctl seats and open app sessions are listed; groq, phone2, cc_app never (%s)' % _rn)
    _db = build(now=T0, src={
        'board': lambda: [{'id': 't_b%d' % i, 'assignee': 'orion', 'status': 'blocked', 'title': 'B'} for i in range(4)]
        + [{'id': 't_c1', 'assignee': 'orion', 'status': 'claimed', 'title': 'C'}],
        'registry': lambda: [{'id': 'orion', 'work_status': 'idle'}], 'ctl': lambda: [{'name': 'orion', 'running': True}],
        'apps': lambda: set(), 'lander': lambda: [], 'ratings': lambda names: {}, 'skills': lambda: []})
    t([a.get('depth') for a in _db.get('agents') or [] if a['name'] == 'orion'] == [1],
      'DEPTH-NOT-BLOCKED: 4 blocked rows and 1 claimed give depth 1, not 5 (red: orion starved 96 min at depth 4)')
    _rf = build(now=T0, src={'board': lambda: [], 'registry': lambda: [{'id': 'orion'}, {'id': 'lyra'}],
                             'ctl': lambda: (_ for _ in ()).throw(RuntimeError('agent_ctl timed out')),
                             'apps': lambda: set(), 'lander': lambda: [], 'ratings': lambda names: {}, 'skills': lambda: []})
    t([a['name'] for a in _rf.get('agents') or []] == ['lyra', 'orion'] and 'agent_ctl' in (_rf.get('errors') or {}),
      'ROSTER-ONLY: no agent_ctl answer = roster unknown: the registry names stand and the error says so (%s)'
      % [a['name'] for a in _rf.get('agents') or []])
    # LIVE-MODELS-JUDGES (t_26111619503494f53d, atlas's M5 on 62aab6cd): direct checks of the feed readers' window - a feed
    # 899 and 900 s old is read, 901 s is not, a future mtime is not, no file gives {}; for live_states, live_rows and
    # live_models alike. The window mutants (< for <=, no lower bound, a wider limit) are each red on one of these.
    import tempfile
    _fd = tempfile.mkdtemp(prefix='at-feed-')
    _fp = os.path.join(_fd, 'LIVE_LOOP.data.js')
    try:
        with open(_fp, 'w', encoding='utf-8') as _f:
            _f.write('window.LIVE = %s;' % json.dumps({'world': {'agents': [
                {'name': 'rigel', 'state': 'working', 'model': 'm1', 'row_title': 'R1'}]}}))
        _mt = 1800000000
        os.utime(_fp, (_mt, _mt))
        for _fn, _want in ((live_states, {'rigel': 'working'}), (live_rows, {'rigel': 'R1'}), (live_models, {'rigel': 'm1'})):
            _got = [_fn(_fp, _mt + 899), _fn(_fp, _mt + 900), _fn(_fp, _mt + 901), _fn(_fp, _mt - 1),
                    _fn(os.path.join(_fd, 'none.js'), _mt)]
            t(_got == [_want, _want, {}, {}, {}],
              'LIVE-MODELS-JUDGES: %s reads a feed 899/900 s old, never 901 s, never a future one, {} with no file (%s)'
              % (_fn.__name__, _got))
        _sg = [live_states_stale(_fp, _mt + 900), live_states_stale(_fp, _mt + 1200), live_states_stale(_fp, _mt + 3601),
               live_states_stale(_fp, _mt - 1)]
        t(_sg == [({}, None), ({'rigel': 'working'}, 1200), ({}, None), ({}, None)],
          'LIVE-MODELS-JUDGES: the stale states come only from a feed 15-60 min old (%s)' % (_sg,))
    finally:
        for _q in (_fp, _fd):
            try:
                (os.remove if _q == _fp else os.rmdir)(_q)
            except OSError:
                pass
    # LIVE-MODELS-JUDGES item 2 PLANT (engine 11-16 22:1xZ): the feed overran its round (live_states {}); its last states,
    # 20 min old, say rigel working and vega stopped. The hub says rigel offline and vega deaf; agent_ctl says both run.
    # Old code: rigel and vega 'stopped' (red). Now: rigel takes the stale feed's 'working' with its age, vega is up now so
    # a stale 'stopped' never wins ('waiting'), lyra with no process stays 'stopped'.
    _sf = build(now=T0, src={
        'board': lambda: [], 'registry': lambda: [{'id': 'rigel', 'work_status': 'offline'}, {'id': 'vega', 'work_status': 'deaf'},
                                                  {'id': 'lyra', 'work_status': 'offline'}],
        'ctl': lambda: [{'name': 'rigel', 'running': True}, {'name': 'vega', 'running': True}, {'name': 'lyra', 'running': False}],
        'apps': lambda: set(), 'lander': lambda: [], 'ratings': lambda names: {}, 'skills': lambda: [],
        'live_states': {}, 'live_stale': ({'rigel': 'working', 'vega': 'stopped'}, 1200)})
    _sa = {a['name']: (a['alive'], a.get('alive_from', '')) for a in _sf.get('agents') or []}
    t((_sa.get('rigel') or ('',))[0] == 'waiting' and (_sa.get('vega') or ('',))[0] == 'waiting'
      and (_sa.get('lyra') or ('',))[0] == 'stopped',
      "TABLE-ROOT: no live-page state is read back; a running seat is never 'stopped', one with no process is (%s)" % (_sa,))
    # the whole table from fake sources, and a source that cannot be read says so without blanking the rest
    tbl = build(now=1000, src={
        'board': lambda: [row(id='t_1', assignee='orion', status='todo')],
        'registry': lambda: [{'id': 'orion', 'work_status': 'working', 'model': 'm', 'task': 'a row'}],
        'ctl': lambda: [{'name': 'orion', 'harness': 'opencode', 'where': 'laptop'}],
        'apps': lambda: {'orion'}, 'lander': lambda: [], 'ratings': lambda names: {'orion': 4},
        'skills': lambda: ['unlazy', 'ponytail']})
    a0 = (tbl.get('agents') or [{}])[0]
    t(tbl.get('schema') == SCHEMA and a0.get('rating') == 4 and a0.get('alive') == 'working' and a0.get('depth') == 1,
      'the table carries rating, alive and depth from its sources (%s)' % ({k: a0.get(k) for k in ('rating', 'alive', 'depth')},))
    tbl2 = build(now=1000, src={'board': lambda: [], 'registry': lambda: (_ for _ in ()).throw(RuntimeError('401')),
                                'ctl': lambda: [], 'apps': lambda: set(), 'lander': lambda: [],
                                'ratings': lambda names: {}, 'skills': lambda: []})
    t('errors' in tbl2 and 'registry' in tbl2['errors'] and tbl2.get('agents') == [],
      'a source that cannot be read says so in its own place and the build still returns (%s)' % (tbl2.get('errors'),))
    # PLANT B1: skills from the agent's own folder; a dead symlink is missing
    import tempfile
    tmp = tempfile.mkdtemp()
    for x in ('unlazy', 'ponytail'):
        os.makedirs(os.path.join(tmp, x))
    try:
        os.symlink(os.path.join(tmp, 'gone'), os.path.join(tmp, 'fleet-comms'), target_is_directory=True)
    except OSError:
        pass
    tb = build(now=1000, src={'board': lambda: [], 'registry': lambda: [{'id': 'a1'}, {'id': 'a2'}], 'ctl': lambda: [],
                              'apps': lambda: set(), 'lander': lambda: [], 'seen': lambda: {}, 'site_lander': lambda: [],
                              'ratings': lambda names: {},
                              'skills_of': lambda name, h='': skills_of_dirs([tmp] if name == 'a1' else [])})
    sa = {a['name']: a for a in tb.get('agents') or []}
    t(sa.get('a1', {}).get('skills') == ['ponytail', 'unlazy'] and sa.get('a2', {}).get('skills') == []
      and sa['a1'].get('missing') == ['open-code-review', 'fleet-comms'],
      'THE SKILLS PLANT: each agent carries its own folder\'s skills, a dead link is missing (%s / %s, missing %s)'
      % (sa.get('a1', {}).get('skills'), sa.get('a2', {}).get('skills'), sa.get('a1', {}).get('missing')))
    t(skill_dirs('site2')[0] == os.path.join(HOME, '.claude', 'skills')                   # A8: site2 is a desktop-app seat
      and skill_dirs('hermes_plant', 'hermes')[1].endswith(os.path.join('profiles', 'hermes_plant', 'skills'))
      and skill_dirs('engine_helper3')[0].endswith(os.path.join('engine_helper3', '.claude', 'skills')),
      'the harness folders: site2 ~/.claude (the desktop app, A8), a Hermes seat its hermes profile, engine_helper3 its own .claude')
    # NAMES-ONLY (site 12-05 review, A4): a kit name is a plain name - a url with a login, a git+https token, a key's prefix or a
    # mixed-case run is never one, and a long plain MCP tool name is one
    t(kit_names(['https://admin:planted-pw@h.example/sse', 'git+https://oauth2:glpat-PLANTEDFAKE0001@gitlab.com/o/r',
                 'postgres://u:planted@db.example/x', 'file:///C:/planted.txt', 'sk-PLANTEDFAKE0002', 'PLANTEDfake0003KeyValue9Xy',
                 'mcp__chrome-devtools__close_page', 'mcp__playwright__browser_navigate', '@scope/pkg', 'hookify@claude-plugins-official'])
      == ['@scope/pkg', 'hookify@claude-plugins-official', 'mcp__chrome-devtools__close_page', 'mcp__playwright__browser_navigate'],
      'NAMES-ONLY: a url with a login, a token and a key shape are no kit names; a long plain MCP tool name is one (A4)')
    # SEAT-ROLES PLANT (t_261116052924cdda26): the admin's star-named seats. A seat named orion is free-oc in the roster
    # but in none of the old tuples, and an app session has no agent_ctl line to say its harness: before this plant
    # skill_dirs('orion') was [], so the renamed seat loaded no skills at all. RED on master, GREEN here.
    class _SR:                                              # a fake seat_roster: orion is free-oc, nova is unknown
        @staticmethod
        def role(name):
            return {'orion': 'free-oc', 'rigel': 'free-hermes'}.get(str(name))
    had = sys.modules.get('seat_roster')
    sys.modules['seat_roster'] = _SR
    try:
        od, rd = skill_dirs('orion'), skill_dirs('rigel')
        t(od == [os.path.join(HOME, '.claude', 'skills'), os.path.join(HOME, '.agents', 'skills')]
          and rd[0].endswith(os.path.join('.hermes', 'skills')),
          'SEAT-ROLES: a star-named seat finds its skills by its roster role, with no harness on its line (%s / %s)'
          % (od, rd))
        t(skill_dirs('nova') == [], 'SEAT-ROLES: a name the roster does not know still gets no folder, never a guess')
    finally:
        if had is None:
            sys.modules.pop('seat_roster', None)
        else:
            sys.modules['seat_roster'] = had
    # W43 COST-AWARE ROUTING: the cheapest agent whose rating covers the row diff takes it; fable only D8+
    cost = {'agents': [{'name': 'fable', 'alive': 'working', 'rating': 8, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0, 'price': 3},
                       {'name': 'forge', 'alive': 'working', 'rating': 7, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0, 'price': 1}]}
    gotc = rank(row(title='[D3] COST-ROW: a'), cost)
    t(gotc and gotc[0][0] == 'forge',
      'THE COST PLANT: a D3 row with fable and a DeepSeek seat both free goes to DeepSeek, never fable (%s)' % (gotc[:1],))
    gotc2 = rank(row(title='[D8] COST-ROW: b', difficulty=8), cost)
    t(gotc2 and gotc2[0][0] == 'fable',
      'THE COST-D8 PLANT: a D8 row goes to fable when no cheaper agent is rated 8 (forge is 7) (%s)' % (gotc2[:1],))
    cost2 = {'agents': [{'name': 'fable', 'alive': 'working', 'rating': 8, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0, 'price': 3},
                        {'name': 'opencode1', 'alive': 'working', 'rating': 8, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0, 'price': 1}]}
    gotc3 = rank(row(title='[D8] COST-ROW: c', difficulty=8), cost2)
    t(gotc3 and gotc3[0][0] == 'opencode1',
      'THE COST-D8 CHEAPER PLANT: a D8 row goes to fable only when no cheaper agent is rated 8 (%s)' % (gotc3[:1],))
    fableonly = {'agents': [{'name': 'fable', 'alive': 'working', 'rating': 8, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0, 'price': 3}]}
    t(rank(row(title='[D3] COST-ROW: d'), fableonly) == [],
      'THE COST-FABLE PLANT: with only fable free a D3 row goes to nobody (red when fable takes it)')
    nofable = [g[0] for _, g in route_rows([row(title='[D3] COST-ROW: e')],
                  {'agents': [{'name': 'fable', 'alive': 'working', 'rating': 8, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0},
                              {'name': 'orion', 'alive': 'working', 'rating': 4, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0}]})]
    t(nofable == ['orion'],
      'THE COST TABLE PLANT: a table row without a price still ranks cheapest first (price_of fills it) (%s)' % (nofable,))
    # PLANT B2: held from BOTH landers (engine seen map + site_land log)
    seen = {'landed': {'lyra/a@aaaaaaaa': 'bbbbbbbbbbbb', 'lyra/b@cccccccc': 'FIX: red', 'lyra/c@dddddddd': 'ELSEWHERE: x'}}
    site_raw = ['site_land: trying siteb/p 111111111111 (row t_s1)', 'LANDED 1 on site/s14-gate: siteb/p',
                'site_land: trying siteb/q 222222222222 (row t_s2)', 'FIX  t_s2 222222222222: tsc failed']
    # ONE-STATE plant: the live page's state wins over the hub word (red before: 'working' from the registry word)
    _t1 = build(now=1000, src={'board': lambda: [], 'registry': lambda: [{'id': 'nova7', 'work_status': 'working'}],
                               'ctl': lambda: [], 'live_states': {'nova7': 'waiting'}, 'live_models': {'nova7': 'claude-sonnet-5-5'},
                               'live_rows': {'nova7': ''}, 'ratings': lambda names: {}})
    t([a['row_now'] for a in _t1['agents'] if a['name'] == 'nova7'] == [''],
      'ROW-NOW-LIVE: an agent holding no board row shows none, never an old presence word')
    t([a['model'] for a in _t1['agents'] if a['name'] == 'nova7'] == ['claude-sonnet-5-5'],
      'MODEL-FROM-SESSION: the table takes the live page model (red before: the registry word)')
    t([a['alive'] for a in _t1['agents'] if a['name'] == 'nova7'] == ['working'],
      'TABLE-ROOT: the table keeps its own reading (the hub word), never the live page state it feeds (%r)'
      % [(a['name'], a['alive']) for a in _t1['agents']])
    # THE MODEL-GUARD PLANT (row t_26112103160542949d, from atlas's review of 9b8b2121): the elif-not-model guard
    # beside MODEL-FROM-SESSION was UNTESTED - replacing it with `elif True:` kept all 252 checks green, and under
    # that mutant a seat carrying a registry word with no feed model gets it erased by the ONE reader's always-
    # truthy ('', '') return. This plant is the red that mutant must trip: the word survives, no model_from added.
    _tg = build(now=1000, src={'board': lambda: [], 'registry': lambda: [{'id': 'nova8', 'work_status': 'working',
                                                                         'model': 'gpt-5.5'}],
                               'ctl': lambda: [], 'live_models': {}, 'live_rows': {}, 'ratings': lambda names: {}})
    _z8 = [a for a in _tg['agents'] if a['name'] == 'nova8'][0]
    t(_z8.get('model') == 'gpt-5.5' and 'model_from' not in _z8,
      'THE MODEL-GUARD PLANT: a registry-word model with no feed model is kept, the reader never asked '
      '(red if the elif not a.get(model) guard is mutated away: the empty truth read would erase the word)')
    tb2 = build(now=1000, src={'board': lambda: [], 'registry': lambda: [{'id': 'lyra'}, {'id': 'site'}], 'ctl': lambda: [],
                               'apps': lambda: set(), 'lander': lambda: [], 'seen': lambda: seen,
                               'site_lander': lambda: site_raw, 'ratings': lambda names: {},
                               'skills_of': lambda name, h='': []})
    hb = {a['name']: a.get('held_text') for a in tb2.get('agents') or []}
    t(hb == {'lyra': '1/2', 'site': '1/2'},
      'THE HELD PLANT: held n/m from the engine lander\'s seen map AND site_land\'s log (%s)' % (hb,))
    # PLANT ROUTE-DEPTH: 3 rows, 2 equal agents -> 2/1, not 3/0
    eq = {'agents': [{'name': 'e1', 'alive': 'working', 'rating': 6, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0},
                     {'name': 'e2', 'alive': 'working', 'rating': 6, 'specialty': [], 'held': 0, 'pushed': 0, 'depth': 0}]}
    picks = [g[0] for _, g in route_rows([row(id='r%d' % i, title='[D3] OTHER-FAM: %d' % i) for i in range(3)], eq)]
    t(sorted(picks.count(x) for x in ('e1', 'e2')) == [1, 2],
      'THE ROUTE-DEPTH PLANT: 3 rows over 2 equal agents split 2/1, each pick raises depth (%s)' % (picks,))
    # PLANT DEAF-BOUNDARY: exactly 3 DMs for 40 min is deaf (kills the >= -> > and 3 -> 4 mutants)
    t(up_state('novax', {'running': True}, set(), set(),
               {'work_status': 'working', 'unanswered_dm': 3, 'oldest_unanswered_s': 2400}) is False,
      'THE DEAF-BOUNDARY PLANT: exactly 3 DMs for 40 min is deaf (M2/M7)')
    # PLANT FABLE-MIN: with only fable free a D7 row goes to nobody (kills the 8 -> 7 mutant)
    fableonly7 = {'agents': [{'name': 'fable', 'alive': 'working', 'rating': 8, 'specialty': [], 'held': 0,
                              'pushed': 0, 'depth': 0, 'price': 3}]}
    t(rank(row(title='[D7] COST-ROW: f', difficulty=7), fableonly7) == [],
      'THE FABLE-MIN PLANT: with only fable free a D7 row goes to nobody (red when fable takes it)')
    # ROUTE-ORPHANS (engine 11-16): the 02:1xZ board - a free review left on engine_helper by ROW-FOLLOW, W33 on router3 20 h
    _on = 1794800000.0
    _iso = lambda x: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(x))
    _lap = {'id': 't_lap', 'title': '[D3] FREE-REVIEW x: a review', 'lane': 'free', 'status': 'todo', 'difficulty': 3,
            'assignee': 'engine_helper', 'claim': None, 'updated_at': _iso(_on - 2 * 3600)}
    _w33 = dict(_lap, id='t_w33', title='[D4] W33: incremental', assignee='router3', updated_at=_iso(_on - 20 * 3600))
    _fresh = dict(_lap, id='t_fr', assignee='orion', updated_at=_iso(_on - 600))
    _held_c = dict(_lap, id='t_cl', assignee='lyra', claim={'by': 'lyra'})
    _own = dict(_lap, id='t_own', lane='forge', assignee='forge')
    _pt = {'agents': [{'name': 'atlas', 'up': False, 'depth': 0, 'rating': 7}, {'name': 'opencode1', 'up': True, 'depth': 0, 'rating': 7, 'price': 1}]}
    # ROUTE-LANE-KEEPS (antares 11-16, engine's brief 19:4xZ) SUPERSEDES ROUTE-PIN-UP for a lane that NAMES a seat: a
    # paused seat no longer loses its own row to the cheaper open seat, and the row says why in one line.
    t([n_ for n_, _ in rank(row(title='[D4] VAULT-HUB-SWITCH: x', lane='atlas', difficulty=4), _pt)] == ['atlas']
      and [w for _, w in rank(row(title='[D4] VAULT-HUB-SWITCH: x', lane='atlas', difficulty=4), _pt)] == ['keep: lane atlas'],
      'ROUTE-LANE-KEEPS: a lane naming a PAUSED seat keeps it (atlas), never the cheaper opencode1')
    t([n_ for n_, _ in rank(row(title='[D4] VAULT-HUB-SWITCH: x', lane='atlas', difficulty=4),
                            {'agents': [dict(_pt['agents'][0], up=True), _pt['agents'][1]]})] == ['atlas'],
      'ROUTE-LANE-KEEPS: and the same seat up keeps the same pin')
    # ROUTE-PIN-UP's team lanes keep their old path: site/site2 are never a 'keep' pin, so a site-lane row ranks exactly as
    # it did before this rule (the leads share those lanes).
    _pv = {'agents': [{'name': 'site', 'up': False, 'depth': 0}, {'name': 'site2', 'up': True, 'depth': 3},
                      {'name': 'orion', 'up': True, 'depth': 0}]}
    t(lane_seat({'lane': 'site', 'title': '[D2] X-ROW: y'}, _pv) is None
      and lane_seat({'lane': 'site2'}, _pv) is None
      and all(n_ not in VISUAL_ONLY for n_, _ in rank(row(title='[D2] X-ROW: y', lane='site'), _pv)),
      'ROUTE-LANE-KEEPS: the team lanes site/site2 are never a keep pin - they rank as before')
    # ROUTE-PIN-UP-STRICT (vega): a table without 'up' means no pin (never guess from 'alive'); capella's MUT3
    # (`!= 'paused'`) must go red. Under ROUTE-LANE-KEEPS a lane-named row no longer reads 'up' at all, so the plants now
    # pin in every one of those shapes - that is the rule engine asked for, and they still go red for any ranking
    # mutation that moves the row off its named seat.
    _pt2 = {'agents': [{'name': 'atlas', 'alive': 'paused', 'depth': 0, 'rating': 7},
                       {'name': 'opencode1', 'up': True, 'alive': 'stopped', 'depth': 0, 'rating': 7, 'price': 1}]}
    _r2 = rank(row(title='[D4] VAULT-HUB-SWITCH: x', lane='atlas', difficulty=4), _pt2)
    t(any(reason == 'keep: lane atlas' for _, reason in _r2),
      'ROUTE-LANE-KEEPS: a paused seat named by the lane is kept even with no up key (atlas) (%s)' % (_r2,))
    _pt3 = {'agents': [{'name': 'atlas', 'alive': 'stopped', 'depth': 0, 'rating': 7},
                       {'name': 'opencode1', 'up': True, 'alive': 'stopped', 'depth': 0, 'rating': 7, 'price': 1}]}
    _r3 = rank(row(title='[D4] VAULT-HUB-SWITCH: x', lane='atlas', difficulty=4), _pt3)
    t(any(reason == 'keep: lane atlas' for _, reason in _r3),
      'ROUTE-LANE-KEEPS: a stopped seat named by the lane is kept (atlas) (%s)' % (_r3,))
    # a seat with up=True keeps its pin even when alive='stopped'
    _pt4 = {'agents': [{'name': 'opencode1', 'up': True, 'alive': 'stopped', 'depth': 0, 'rating': 7, 'price': 1}]}
    _r4 = rank(row(title='[D4] VAULT-HUB-SWITCH: x', lane='opencode1', difficulty=4), _pt4)
    t(any(name == 'opencode1' and reason == 'keep: lane opencode1' for name, reason in _r4),
      'ROUTE-LANE-KEEPS: an up=True seat with alive=stopped keeps its pin (opencode1) (%s)' % (_r4,))
    t(not routable(dict(_lap, assignee=None, ready={'ok': True, 'branch': 'x/y', 'sha': 'a' * 40})) and routable(dict(_lap, assignee=None)),
      'ROUTE-SKIP-READY: a todo row whose READY waits to land is not routed (02:59Z: ONE-INDEX-INCREMENTAL routed to opencode2 while its READY waited)')
    # ROUTE-SKIP-DELIVERED (row t_26112203360691f986): the ready FIELD covers ready_post.py; SL-COST was delivered by hand,
    # so its line lives on the newest NOTE and the row came back three times. Both shapes skip now, and a note that is not
    # the newest one does not count (a row whose READY note is older than its newest work note is work again).
    _dn = [{'at': '2026-11-21T15:20:00Z', 'by': 'forge', 'note': 'READY forge/sl-cost 5cd3575234567890'}]
    t([r['id'] for r in (dict(_lap, id='t_dl', assignee=None, notes=_dn), dict(_lap, id='t_dl2', assignee=None)) if routable(r)] == ['t_dl2'],
      'ROUTE-SKIP-DELIVERED: a todo row whose NEWEST note is a READY line is not routed; the same row without it is (red: SL-COST came back 3 times)')
    t([r['id'] for r in (dict(_lap, id='t_sr', assignee=None, site_ready={'ok': True, 'branch': 'siteb/x', 'sha': 'b' * 40}),
                         dict(_lap, id='t_sr2', assignee=None, site_ready={})) if routable(r)] == ['t_sr2'],
      'ROUTE-SKIP-DELIVERED: a SITE-READY row (site_land lands it) is not routed, and an empty site_ready is no delivery (red: routed to a seat)')
    _n_ready = {'at': '2026-11-21T18:59:52Z', 'by': 'forge', 'note': 'READY forge/sl-cost 5cd3575234'}
    _n_work = {'at': '2026-11-21T15:20:00Z', 'by': 'engine', 'note': 'go on with SL-COST, due 22:00Z'}
    _later_work = dict(_n_work, at='2026-11-21T20:00:00Z')
    t(not routable(dict(_lap, id='t_a1', assignee=None, notes=[_n_work, _n_ready]))          # READY newest, oldest-first
      and not routable(dict(_lap, id='t_a2', assignee=None, notes=[_n_ready, _n_work]))      # READY newest, newest-first
      and routable(dict(_lap, id='t_b1', assignee=None, notes=[_n_ready, _later_work]))      # a later work note wins
      and routable(dict(_lap, id='t_b2', assignee=None, notes=[_later_work, _n_ready])),
      'ROUTE-SKIP-DELIVERED: the READY line counts only while it is the NEWEST note; a later work note makes the row work again, '
      'and the list order (oldest-first or newest-first) never decides it')
    t(not routable(dict(_lap, id='t_ld', assignee=None, notes=[{'at': '2026-11-22T04:28:14Z', 'note': 'LANDED forge/x c50ddfc5aa17'}],
                        lane='engine'))
      and not routable(dict(_lap, id='t_ar', assignee=None, notes=[{'at': '2026-11-22T04:28:14Z', 'note': 'APP-READY forge/x abc S23+Honor'}]))
      and routable(dict(_lap, id='t_clean', assignee=None, ready=None, site_ready=None, notes=None)),
      'ROUTE-SKIP-DELIVERED: LANDED and APP-READY skip too, and a null ready/site_ready/notes row routes as before (no crash)')
    t(not routable(dict(_lap, assignee=None, ready='c50ddfc5aa17')) and routable(dict(_lap, assignee=None, site_ready='  ')),
      'ROUTE-SKIP-DELIVERED: a ready that arrives as a plain SHA string reads as delivered (red: AttributeError on .get), and a '
      'blank site_ready is no delivery')
    _sg = {'agents': [{'name': 'orion', 'up': True, 'depth': 0, 'rating': 9, 'price': 1}]}
    t(suggest(_sg, dict(_lap, id='t_sg', assignee=None)) != [] and suggest(_sg, dict(_lap, id='t_sg2', assignee=None, ready={'ok': True, 'sha': 'c' * 40})) == [],
      'ROUTE-SKIP-DELIVERED: a lead\'s suggest names no seat for a delivered row (red: it offered the cheapest seat)')
    # SUGGEST-CALIBRATION (fact 77): the pick stays suggest()'s, and ONE line says when the board cannot tell the top two
    _cal = {'agents': [{'name': 'orion', 'expertise': [{'area': 'code', 'held': 12, 'pushed': 13}]},
                       {'name': 'lyra', 'expertise': [{'area': 'code', 'held': 10, 'pushed': 10}]}]}
    _ranked = [('orion', 'thread: x'), ('lyra', 'specialty: y')]
    _got = suggest_calibrated(_cal, {'area': 'code'}, ranked=_ranked)
    t(_got[0][0] == 'orion' and 'CALIBRATION' in _got[0][1] and _got[1][1] == 'specialty: y',
      'SUGGEST-CALIBRATION: the top seat keeps the pick and gains one verification line when the top two are not separated')
    _cal2 = {'agents': [{'name': 'orion', 'expertise': [{'area': 'code', 'held': 60, 'pushed': 60}]},
                        {'name': 'lyra', 'expertise': [{'area': 'code', 'held': 3, 'pushed': 10}]}]}
    t(suggest_calibrated(_cal2, {'area': 'code'}, ranked=_ranked) == _ranked,
      'SUGGEST-CALIBRATION: a separated route is byte-for-byte the old suggest()')
    t(not routable(dict(_lap, assignee=None, lane='public')) and routable(dict(_lap, assignee=None)),
      'ROUTE-SKIP-ADMIN: a public-lane row (an ASK ADMIN to publish) is never routed (05:29Z: LAB-NOTES-WEEK routed to altair)')
    t(not routable(dict(_lap, assignee=None, lane='bot')) and not routable(dict(_lap, assignee=None, lane=' Bot ')),
      'ROUTE-SKIP-BOT: a bot-lane row is never routed - it is in no pull list but bot\'s (site 84909: 11-21 the router sent '
      't_2611211425430e7b89 to atlas, then engine_helper, and its DM told each to claim a row it could not)')
    t([r['id'] for r in (_lap, _w33, _fresh, _held_c, _own) if routable(r)] == ['t_lap', 't_w33', 't_fr'],
      'ROUTE-ORPHANS: a free todo row with an assignee and no live claim is routable; a claimed one and a row of another lane are not')
    # ROUTE-OWN-CARD (engine 11-16 22:5xZ): the 22:44:59Z run routed t_2611162243341c7b47 (assignee phone_s23, claim null in
    # the read) and a row with a live claim to polaris. A row somebody holds is not routed to a second seat.
    _phone = dict(_lap, id='t_ph', title='[D3] RSI-CARD RS000735: x', assignee='phone_s23', claim=None, updated_at=_iso(_on - 60))
    _phone2 = dict(_phone, id='t_ph2', assignee='phone_honor')
    t([r['id'] for r in (_phone, _phone2) if routable(r)] == [],
      'ROUTE-OWN-CARD: a row a phone seat holds is not routed (red: polaris was woken for phone_s23\'s card at 22:44:59Z)')
    _cl = dict(_lap, id='t_clm', assignee=None, claim={'by': 'nous1', 'at': _iso(_on - 60)})
    t(not routable(_cl) and not routable(dict(_lap, id='t_run', status='running'))
      and not routable(dict(_lap, id='t_cla', status='claimed')),
      'ROUTE-OWN-CARD: a todo row with a live claim is its holder\'s even with no assignee, and a claimed/running row is never routed')
    t([r['id'] for r in (_lap, _cl, _phone) if routable(r)] == ['t_lap'],
      'ROUTE-OWN-CARD PLANT: the old filter routed the claimed and the phone card too (red if it still does)')

    _ot = {'agents': [{'name': n_, 'up': True, 'depth': 0, 'rating': 6} for n_ in ('engine_helper', 'router3', 'orion', 'vega')]}
    _h, _f = hold_routed([_lap, _w33, _fresh], _ot, {}, now=_on)
    t([r['id'] for r in _h] == ['t_fr'] and [r['id'] for r in _f] == ['t_lap', 't_w33'],
      'ROUTE-ORPHANS: an orphan moved 10 min ago stays with its agent; one idle past ORPHAN_S is ranked again (%s / %s)'
      % ([r['id'] for r in _h], [r['id'] for r in _f]))
    _h30, _f30 = hold_routed([dict(_fresh, id='t_o31', updated_at=_iso(_on - 31 * 60)), dict(_fresh, id='t_o29', updated_at=_iso(_on - 29 * 60))], _ot, {}, now=_on)
    t(ORPHAN_S == 1800 and [r['id'] for r in _f30] == ['t_o31'] and [r['id'] for r in _h30] == ['t_o29'],
      'SEAT-START: an assigned row with no move for 31 min is ranked again, one moved 29 min ago stays with its seat (red: the window was an hour; %s / %s)'
      % ([r['id'] for r in _h30], [r['id'] for r in _f30]))
    _no = {rid: [who] for rid, who in orphans([_lap, _w33], {}).items()}
    _picks = dict((r['id'], a) for r, (a, _) in route_rows([_lap, _w33], _ot, no=_no))
    t(_picks.get('t_lap') not in (None, 'engine_helper') and _picks.get('t_w33') not in (None, 'router3'),
      'ROUTE-ORPHANS: the agent that let the lease end is not given the row again (%s)' % _picks)
    _plant = [r for r in (_lap, _w33) if r.get('status') == 'todo' and not r.get('assignee')]
    t(_plant == [], 'ROUTE-ORPHANS PLANT: the old filter (no assignee only) routes none of the two orphans (red if it did)')
    # ROUTE-DEPTH-CAP: a seat at DEPTH_MAX open rows takes no more; the phone gets FREE-REVIEW rows only
    _dc = {'agents': [{'name': 'vega', 'up': True, 'depth': DEPTH_MAX, 'rating': 6, 'specialty': ['FREE-REVIEW'], 'held': 9, 'pushed': 9},
                      {'name': 'phone', 'up': True, 'depth': 0, 'rating': 6, 'price': 0},
                      {'name': 'opencode1', 'up': True, 'depth': 0, 'rating': 6, 'price': 1}]}
    _dcf = dict(_dc, agents=_dc['agents'] + [{'name': 'rigel', 'up': True, 'depth': 0, 'rating': 6, 'price': 0}])
    t([n_ for n_, _ in rank(row(title='[D3] FREE-REVIEW x: r', lane='free'), _dc)] == []
      and [n_ for n_, _ in rank(row(title='[D3] FREE-REVIEW x: r', lane='free'), _dcf)][:1] == ['rigel']
      and [n_ for n_, _ in rank(row(title='[D4] W33: code', lane='free'), _dc)] == ['opencode1'],
      'ROUTE-DEPTH-CAP + PHONE-STUDY + FREE-ONLY: vega at the cap gets no review, no app phone and no paid seat does (it waits; '
      'free rigel takes it); a code row skips the phone and goes to opencode1')
    _pc = {'agents': [{'name': 'phone_s23_code', 'up': True, 'depth': 0, 'rating': 6, 'price': 0},
                      {'name': 'phone_honor', 'up': True, 'depth': 0, 'rating': 6, 'price': 0}]}
    t([n_ for n_, _ in rank(row(title='[D3] RSI-CARD LZ1 Build RS1 method 1 as a layer: x', lane='free'), _pc)] == ['phone_s23_code'],
      'PHONE-STUDY: the S23 code seat takes a layer build like any repo seat; an app phone is never routed one (red: the code seat got nothing)')
    _nf = {'agents': [{'name': 'bot', 'up': True, 'depth': 0, 'rating': 10, 'price': 2},
                      {'name': 'engine', 'up': True, 'depth': 0, 'rating': 10, 'price': 2}]}
    t(rank(row(title='[D3] RSI-CARD x: y', lane='free'), _nf) == [], 'ROUTE-DEPTH-CAP: the bot and a lead are never the cheapest filler')
    _vw = [is_visual(row(title=x, lane='')) for x in (
        '[D3] FREE-REVIEW lead-check-live-t: an independent review of d0e3d468', '[D2] LOOKUP: a cache', '[D4] PAGER-DUTY: x',
        '[D3] the fan page: x', '[D3] a 3D tower look', '[D2] two charts: x', '[D2] Looks: y')]
    t(_vw == [False, False, False, True, True, True, True],
      'ROUTE-WHOLE-WORDS: 3d inside a sha, lookup, pager are not visual; page, 3D, charts, Looks are (%s)' % _vw)
    # FREE-NOT-VISUAL plant (engine 11-17 04:32Z): tonight's free-lane titles go to a free seat, never site/site2 only (red
    # before: each ranked site/site2 first as a 'visual row'); with no lane the same words still route to site/site2
    _fnv = ('[D2] OFF-METERS: prove free RAM over 6 GB, CPU under 70 % outside the GPU loop, phone cards on the page',
            '[D3] RSI-CARD RS900013 Branch RUIN AND INVENTORY (round 2): BINANCE QUANT ENGINE: no-look-ahead defaults',
            '[D3] RSI-CARD RS900008 Branch COMPLEXITY (round 2): LIGHTWEIGHT CHARTS DRAWING: 86 drawing tools')
    _ft = {'agents': [{'name': 'site', 'up': True, 'depth': 0, 'rating': 10, 'price': 2},
                      {'name': 'site2', 'up': True, 'depth': 0, 'rating': 10, 'price': 2},
                      {'name': 'orion', 'up': True, 'depth': 0, 'rating': 6, 'price': 0}]}
    _fr = [[n_ for n_, _ in rank(row(title=x, lane='free', difficulty=3), _ft)][:1] for x in _fnv]
    t(_fr == [['orion']] * 3 and not any(is_visual(row(title=x, lane='free')) for x in _fnv)
      and [is_visual(row(title=x, lane='')) for x in _fnv] == [True, False, True],
      'FREE-NOT-VISUAL: OFF-METERS "page", RS900013 "no-look-ahead", RS900008 "CHARTS" in lane free go to a free seat (%s); '
      'with no lane the words still mark "page" and "CHARTS" visual, and "no-look-ahead" is no look word (CODE-NOT-VISUAL)'
      % (_fr,))
    _rg = {'unanswered_dm': 26, 'oldest_unanswered_s': 7200}
    t(up_state('orion', {'running': True, 'log_age_s': 120}, set(), set(), _rg) and not up_state('orion', {'running': True, 'log_age_s': 4000}, set(), set(), _rg),
      'DEAF-BY-RECORD: 26 unread with a log moved 2 min ago is up; the same with a 67-min-old log is deaf')
    # NO-SELF-REVIEW (engine 11-16, measured): a FREE-REVIEW row names the commit it reviews, and the same rule that
    # offered 'review of e7a37fec' to another seat offered 'review of 90089b54' to capella, who wrote 90089b54.
    _rev = '[D3] FREE-REVIEW free-kill-live-workflows: an independent review of 90089b54'
    _rt = {'agents': [{'name': 'rigel', 'up': True, 'depth': 0, 'rating': 8, 'price': 1,
                       'specialty': ['FREE-REVIEW'], 'held': 9, 'pushed': 9},
                      {'name': 'orion', 'up': True, 'depth': 1, 'rating': 6}]}
    _real_ra = globals()['review_author']
    globals()['review_author'] = lambda t_, repo=None: 'rigel' if t_ == _rev else ''
    try:
        t([n_ for n_, _ in rank(row(title=_rev, lane='free'), _rt)][:1] == ['orion'],
          'NO-SELF-REVIEW: the commit\'s own author is never offered its review row (red: rigel takes it by specialty)')
        t([n_ for n_, _ in rank(row(title=_rev, lane='rigel', difficulty=3), _rt)][:1] == ['orion'],
          'NO-SELF-REVIEW: the lane pin does not hand a review to its own author either (red: the pin wins)')
        t([n_ for n_, _ in rank(row(title='[D3] FREE-REVIEW x: a review'), _rt)] == ['rigel', 'orion'] and
          [n_ for n_, _ in rank(row(title='[D3] FREE-MUTATE y: 10 mutants'), _rt)] == ['rigel', 'orion'],   # IDLE-FIRST: idle rigel before busy orion
          'NO-SELF-REVIEW: no other family and no unnamed review row loses a seat (red: the rule leaks past its pattern)')
    finally:
        globals()['review_author'] = _real_ra
    # the author is read from the COMMIT itself (a temp repo, so the check needs no checkout and no network): an author
    # named opencode2 is the hub's capella (the 11-16 star rename), and the row's sha8 is what is looked up
    import tempfile as _tf2
    import shutil as _sh2
    _gd, _env2 = _tf2.mkdtemp(prefix='nsr_'), dict(os.environ, GIT_AUTHOR_NAME='opencode2', GIT_AUTHOR_EMAIL='opencode2@b4l',
                                                   GIT_COMMITTER_NAME='opencode2', GIT_COMMITTER_EMAIL='opencode2@b4l')

    def _g2(*a):
        return subprocess.run(['git', '-C', _gd] + list(a), capture_output=True, text=True, env=_env2)
    try:
        _g2('init', '-q')
        open(os.path.join(_gd, 'f.txt'), 'w', encoding='utf-8').write('x\n')
        _g2('add', 'f.txt')
        _g2('-c', 'user.name=opencode2', '-c', 'user.email=opencode2@b4l', 'commit', '-q', '-m', 'x')
        _sha8 = _g2('rev-parse', '--short=8', 'HEAD').stdout.strip()
        _row2 = '[D3] FREE-REVIEW x: an independent review of %s' % _sha8
        t(review_author(_row2, repo=_gd) == 'capella' and is_author('capella', _row2, repo=_gd)
          and not is_author('orion', _row2, repo=_gd),
          'NO-SELF-REVIEW: the author is read from the commit (an author named opencode2 IS the hub\'s capella)')
        t(review_author('[D3] FREE-REVIEW x: an independent review of deadbeef', repo=_gd) == ''
          and not is_author('capella', '[D3] FREE-REVIEW x: an independent review of deadbeef', repo=_gd),
          'NO-SELF-REVIEW: an unreadable sha excludes nobody, so a lost read never blocks the lane')
    finally:
        _sh2.rmtree(_gd, ignore_errors=True)
    # ROUTED-SILENCE-STRIKE (S8 FIX-1): 91-min unclaimed -> one wake DM to family lead; 3-h -> one re-route out of dead families
    import io, contextlib as _cl
    _now = 1_000_000.0
    _rows = [{'id': 't_w', 'title': '[D3] X-ROW: w', 'status': 'todo'},
             {'id': 't_r', 'title': '[D3] X-ROW: r', 'status': 'todo'}]
    _st = {'t_w': 'orion', 't_r': 'nous1',
           '_at': {'t_w': _now - 91*60, 't_r': _now - 3*3600 - 60},
           '_route_hist': {'t_w': ['orion'], 't_r': ['nous1']},
           '_silence_wake': {}, '_silence_reroute': {}, '_no': {}}
    _tab = {'agents': [{'name': 'orion', 'up': True, 'depth': 0, 'price': 0},
                       {'name': 'nous1', 'up': True, 'depth': 0, 'price': 0},
                       {'name': 'engine', 'up': True, 'depth': 0, 'price': 9}],
            'never': set()}
    _calls = {'notes': [], 'dms': []}
    class _H:
        def call(self, path, body=None, **kw):
            _calls['notes'].append((path, (body or {}).get('note', '')))
            if path.count('/api/v2/tasks/') == 1 and not path.endswith('/update'):
                return {'task': {'id': path.rsplit('/', 1)[-1], 'status': 'todo'}}
            return {}
    def _say(to, body):
        _calls['dms'].append((to, body))
        return True
    _buf = io.StringIO()
    with _cl.redirect_stdout(_buf):
        _w, _rr = silence_strike(_rows, _st, _tab, _H(), say=_say, now=_now, ctl=[])
    _log = _buf.getvalue()
    t(_w == 1 and _rr == 1, 'ROUTED-SILENCE-STRIKE: 91-min planted wakes once, 3-h planted re-routes once (got w=%s r=%s)' % (_w, _rr))
    t(sum(1 for _ in _calls['dms'] if _[0] == 'engine_helper' and 't_w' in _[1]) == 1,
      'ROUTED-SILENCE-STRIKE: wake DM to family lead (engine_helper) for 91-min row')
    t(sum(1 for n in _calls['notes'] if 't_r' in n[0] and 'ROUTED orion' in n[1] and 'ROUTED-SILENCE-STRIKE 3h' in n[1] and 'dead: nous1' in n[1]) == 1,
      'ROUTED-SILENCE-STRIKE: 3-h row re-routed out of dead families with ROUTED note saying why')
    t('silence-strike: wake' in _log and 'silence-strike: re-route' in _log,
      'ROUTED-SILENCE-STRIKE: router log records wake and re-route')
    # idempotent on same epoch
    _buf2 = io.StringIO()
    with _cl.redirect_stdout(_buf2):
        _w2, _rr2 = silence_strike(_rows, _st, _tab, _H(), say=_say, now=_now, ctl=[])
    t(_w2 == 0 and _rr2 == 0, 'ROUTED-SILENCE-STRIKE: same epoch produces no second wake or re-route')

    # ROUTE-ON-CREATE (S8 FIX-2, t_2611162252491377cb; engine 11:5xZ + forge's polaris fact 11:05Z):
    # (a) the single-row pass a creator calls right after minting; (b) a silence-strike reads the seat's OWN liveness.
    _b = [{'id': 'x1', 'status': 'todo'}, {'id': 'x2', 'status': 'todo'}]
    t(limit_rows(_b, 'x2') == [_b[1]] and limit_rows(_b, 'nope') == [] and limit_rows(_b, '') == _b,
      'ROUTE-ON-CREATE (a): route <id> touches exactly that row, a wrong id routes NOTHING, no id keeps the sweep')
    _needle = 'limit_rows(' + 'rows, a.row)'          # assembled so THIS line cannot count itself (v1 pinned 2 and
    t(open(os.path.abspath(__file__), encoding='utf-8').read().count(_needle) == 1,   # was green on master - self-defeating)
      'ROUTE-ON-CREATE (a): the route command actually CALLS the limit (a helper nobody calls is the whole defect again)')
    t(strike_alive({'p': {'log_age_s': 103}}, 'p') and strike_alive({'q': {'turn_age_s': 481}}, 'q')
      and strike_alive({'r': {'running': True}}, 'r') and strike_alive({'s': {'health': 'awake'}}, 's'),
      'ROUTE-ON-CREATE (b): the polaris fact itself - log_age 103 s / turn_age 481 s / running / awake are ALIVE')
    t(not strike_alive({'d': {'log_age_s': 4000, 'turn_age_s': 5200}}, 'd')
      and not strike_alive({'z': {'health': 'dormant', 'log_age_s': 5}}, 'z') and not strike_alive({}, 'ghost'),
      'ROUTE-ON-CREATE (b): old logs, a DORMANT seat (admin-stopped beats its fresh log) and a seat with no '
      'ctl line are all strikable')
    _st3 = {'t_r': 'nous1', '_at': {'t_r': _now - 3 * 3600 - 60}, '_route_hist': {'t_r': ['nous1']},
             '_silence_wake': {}, '_silence_reroute': {}, '_no': {}}
    _calls3 = {'notes': []}
    class _H3:
        def call(self, path, body=None, **kw):
            _calls3['notes'].append((path, (body or {}).get('note', '')))
            if path.count('/api/v2/tasks/') == 1 and not path.endswith('/update'):
                return {'task': {'id': path.rsplit('/', 1)[-1], 'status': 'todo'}}
            return {}
    _buf3 = io.StringIO()
    with _cl.redirect_stdout(_buf3):
        _w3, _rr3 = silence_strike([{'id': 't_r', 'title': '[D3] X-ROW: r', 'status': 'todo'}], _st3, _tab, _H3(),
                                   say=lambda a, b: True, now=_now, ctl=[{'name': 'nous1', 'log_age_s': 103}])
    _n3 = ' '.join(x[1] for x in _calls3['notes'])
    t(_rr3 == 1 and 'silent: nous1' in _n3 and 'dead: nous1' not in _n3 and _st3['t_r'] != 'nous1',
      'STRIKE-SILENT (forge review of 8a8db4f9, M1): a 3-h unclaimed row whose routed seat is ALIVE moves on with '
      '"silent: nous1", never "dead: nous1" (red on master: an alive holder kept the row for ever, no wake, no re-route)')
    # STRIKE-WAKE-EPOCH (forge, row t_261119095739110c61): the re-route must not stamp the NEW epoch's wake marker with
    # that epoch's own start - the wake guard then compares a number with itself and the holder installed by the re-route
    # is never woken at 90 min. Plant: put `woke[rid] = now` back and the 90-min wake below is 0 instead of 1.
    _st7 = {'t_r': 'nous1', '_at': {'t_r': _now - 3 * 3600 - 60}, '_route_hist': {'t_r': ['nous1']},
            '_silence_wake': {}, '_silence_reroute': {}}
    _dms7 = []
    _ctl7 = [{'name': _n, 'log_age_s': 60} for _n in ('nous1', 'orion', 'lyra', 'engine')]
    _rows7 = [{'id': 't_r', 'title': '[D3] X-ROW: r', 'status': 'todo'}]

    def _say7(a, b):
        _dms7.append((a, b))
        return True

    with _cl.redirect_stdout(io.StringIO()):
        _w7a, _rr7a = silence_strike(_rows7, _st7, _tab, _H3(), say=_say7, now=_now, ctl=_ctl7)
        _w7b, _rr7b = silence_strike(_rows7, _st7, _tab, _H3(), say=_say7, now=_now + 91 * 60, ctl=_ctl7)
        _w7c, _rr7c = silence_strike(_rows7, _st7, _tab, _H3(), say=_say7, now=_now + 3 * 3600 + 120, ctl=_ctl7)
    t(_rr7a == 1 and _w7b == 1 and _rr7b == 0 and _rr7c == 1
      and sum(1 for _d in _dms7 if 'ROUTED-SILENCE-STRIKE' in _d[1] and 't_r' in _d[1]) == 1,
      'STRIKE-WAKE-EPOCH (forge, row t_261119095739110c61): the holder a 3-h silence re-route installed IS woken at '
      '90 min (exactly one wake, not one per pass) and the next epoch re-routes again - the row keeps moving '
      '(plant: `woke[rid] = now` back and this wake is 0)')
    t(not strike_alive({'f': {'log_age_s': -30}}, 'f'),
      'STRIKE-SILENT (M2): a negative log age (clock skew, a copied mtime) is not ALIVE (plant: drop the 0 <= guard)')
    class _Boom:
        def call(self, *a, **k):
            raise AssertionError('no hub write may happen without a liveness read')
    _old_ctl = globals()['src_ctl']
    try:
        def _bad():
            raise ValueError('stray stdout line')
        globals()['src_ctl'] = _bad
        with _cl.redirect_stdout(io.StringIO()):
            _w5 = silence_strike([{'id': 't_r', 'title': '[D3] X-ROW: r', 'status': 'todo'}], dict(_st3, t_r='nous1'),
                                 _tab, _Boom(), say=lambda a, b: True, now=_now)
            globals()['src_ctl'] = lambda: []
            _w6 = silence_strike([{'id': 't_r', 'title': '[D3] X-ROW: r', 'status': 'todo'}], dict(_st3, t_r='nous1'),
                                 _tab, _Boom(), say=lambda a, b: True, now=_now)
    finally:
        globals()['src_ctl'] = _old_ctl
    t(_w5 == (0, 0) and _w6 == (0, 0),
      'STRIKE-CTL-SAFE (M3): a ctl read that raises or comes back empty means no wake and no strike this pass, never a '
      'crash before ROUTE_STATE is written and never every seat read dead')
    # the OTHER half: a strike that legitimately fires (prev IS dead) must not sweep an ALIVE family sibling
    # into the dead stamp - the polaris class, one seat further: it was merely routed to this row before.
    _st4 = {'t_q': 'nous1', '_at': {'t_q': _now - 3 * 3600 - 60}, '_route_hist': {'t_q': ['nous1', 'orion']},
             '_silence_wake': {}, '_silence_reroute': {}, '_no': {}}
    _calls4 = {'notes': []}
    class _H4:
        def call(self, path, body=None, **kw):
            _calls4['notes'].append((path, (body or {}).get('note', '')))
            if path.count('/api/v2/tasks/') == 1 and not path.endswith('/update'):
                return {'task': {'id': path.rsplit('/', 1)[-1], 'status': 'todo'}}
            return {}
    _buf4 = io.StringIO()
    with _cl.redirect_stdout(_buf4):
        _w4, _rr4 = silence_strike([{'id': 't_q', 'title': '[D3] X-ROW: q', 'status': 'todo'}], _st4, _tab, _H4(),
                                   say=lambda a, b: True, now=_now,
                                   ctl=[{'name': 'nous1', 'log_age_s': 5000}, {'name': 'orion', 'log_age_s': 60}])
    _n4 = ' '.join(x[1] for x in _calls4['notes'])
    t(_rr4 == 1 and 'dead: nous1' in _n4 and 'orion' not in _n4.split('dead: ')[-1],
      'ROUTE-ON-CREATE (b): the strike re-routes for the DEAD prev holder and stamps ONLY it dead - an alive '
      'seat that merely saw this row before stays eligible, never named dead (red on master: dead lists orion too)')

    # BRIEF-GATE-ROUTER (mira 11-24): the router no longer sends an engine row whose brief lacks the lines
    _bg_new = '2026-11-25T02:00:00Z'
    _dash = {'id': 't_dash', 'title': '[D3] PHONE-DASH: make the main screen a dashboard', 'kind': 'build',
             'created_by': 'engine', 'created_at': _bg_new,
             'events': [{'data': {'note': 'EXISTING: the Seats screen\n## Done when\nthe dashboard shows'}}]}
    _full = dict(_dash, id='t_full', title='[D3] CENSUS-KEYS: read every key', events=[{'data': {'note':
             'EXISTING: model_census PROVIDERS\nKEEP: every route as it is\nCHANGE ONLY: the key list read\nDONE WHEN: census.json lists 7 providers'}}])
    _other = dict(_dash, id='t_atlas', created_by='atlas')
    _old = dict(_dash, id='t_old', created_at='2026-11-24T10:00:00Z')
    _kp, _hd = brief_hold([_dash, _full, _other, _old], None, detail=lambda rid: None)
    t([r['id'] for r in _kp] == ['t_full', 't_atlas', 't_old'] and [(r['id'], m) for r, m in _hd] == [
        ('t_dash', ['KEEP', 'CHANGE ONLY', 'BEFORE', 'STYLE', 'SIZE'])],
      'BRIEF-GATE-ROUTER: brief_hold still NAMES the thin Dash brief (KEEP, CHANGE ONLY, BEFORE, STYLE, SIZE) - the router no longer acts on it '
      '(BRIEF-WARN + ROUTER-NO-FETCH: it routes such a row and route_row warns the seat); a full brief, another creator\'s row '
      'and a row from before the gate are not named (got %r / %r)' % ([r['id'] for r in _kp], _hd))
    import inspect as _insp
    _src = _insp.getsource(main)
    t('brief_hold(' not in _src and 'hold_routed(' in _src,
      'GATES-ADVISORY-FIX (forge M3): the route command does not call brief_hold - a thin brief is routed (route_row warns the seat) and no row '
      'is filtered or fetched for its brief (red: restoring the old hold in main() fails this)')
    # ROUTE-COVERAGE plants (engine 11-28 08:1xZ: route --dry ranked 0 of 64 open rows, see PHONE-LANES-LIVE and
    # DESKTOP-SEAT-RECORD). PHONE-LANES-LIVE: the phones take the text lane only; a FREE-REVIEW card is the laptop's.
    _pl_now = 1764316800.0
    _pl_iso = lambda s: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_pl_now - s))   # noqa: E731
    _pl_rev = {'id': 't_plr', 'lane': 'free', 'status': 'todo', 'difficulty': 3, 'title': '[D3] FREE-REVIEW pl-x: a review'}
    _pl_txt = {'id': 't_plt', 'lane': 'free', 'status': 'todo', 'difficulty': 3,
               'title': '[D3] RSI-CARD RS999232 Branch LEAD-MASTERY: a research card'}
    _pl_tab = {'agents': [{'name': 'orion', 'up': True, 'depth': 0, 'rating': 4, 'price': 0},
                          {'name': 'phone_s23', 'up': True, 'depth': 0, 'rating': 4, 'price': 1}],
               'never': set(), 'no_free': set(), 'phones_live': True, 'phone_lanes': {'text'}}
    _pl_ph = [dict(_pl_txt, id='t_plp', assignee='phone_s23', status='claimed', claimed_at=_pl_iso(60), updated_at=_pl_iso(60))]
    t(phone_lanes_live(_pl_ph, now=_pl_now) == {'text'}
      and phone_lanes_live([dict(_pl_ph[0], title=_pl_rev['title'])], now=_pl_now) == {'review'}
      and phone_lanes_live([dict(_pl_ph[0], claimed_at=_pl_iso(3600), updated_at=_pl_iso(3600))], now=_pl_now) == set()
      and phone_lane(_pl_rev) == 'review' and phone_lane(_pl_txt) == 'text' and phone_lane({'title': '[D3] X-ROW: y'}) is None,
      'PHONE-LANES-LIVE: the phones\' live lanes are read per card lane from their own rows (text now; a review a phone took; '
      'none once quiet past the window) - red: no such reader')
    t([n for n, _ in rank(_pl_rev, _pl_tab)] == ['orion']
      and [g[0] for _, g in route_rows([_pl_rev], _pl_tab)] == ['orion']
      and not phone_barred('orion', _pl_rev, _pl_tab),
      'PHONE-LANES-LIVE: while the phones take only text cards a FREE-REVIEW card ranks to the free laptop seat, through '
      'route_rows and the idle-pull/wake gate too (red: TEXT-TO-PHONES barred every seat from it - 57 of 64 rows unranked 11-28)')
    t(rank(_pl_txt, _pl_tab) == [] and phone_barred('orion', _pl_txt, _pl_tab)
      and rank(_pl_rev, dict(_pl_tab, phone_lanes={'review', 'text'})) == []
      and rank(_pl_rev, {k: v for k, v in _pl_tab.items() if k != 'phone_lanes'}) == [],
      'PHONE-LANES-LIVE keeps the right bar: a text card stays the phones\' while they take text, a review stays theirs while '
      'a phone took one in the window, and a table with no phone_lanes reads as before (every phone card barred)')
    # READ-CURSOR-DEAF: the hub's read cursor decides deafness when the hub gives it (the 08:1xZ registry shapes)
    _rc_reads = {'id': 'rigel', 'work_status': 'deaf', 'unanswered_dm': 26, 'unread_dm': 0, 'oldest_unread_s': None}
    t(deaf_now(_rc_reads) is False
      and deaf_now({'unanswered_dm': 0, 'unread_dm': 3, 'oldest_unread_s': 700}) is True
      and deaf_now({'work_status': 'deaf', 'unread_dm': 6, 'oldest_unread_s': 5581.7}) is True
      and deaf_now({'unread_dm': 1, 'oldest_unread_s': 600}) is False,
      'READ-CURSOR-DEAF: a seat that read every DM is not deaf whatever the hub\'s unanswered-based word (red: rigel, mira, '
      'atlas, polaris read deaf with 0 unread); a DM unread past 10 min is deaf even with 0 unanswered')
    # DESKTOP-SEAT-RECORD: a seat the desktop runs is judged by its own records, never this laptop's log
    _dk_ctl = {'name': 'orion', 'where': 'desktop', 'running': True, 'health': 'awake', 'log_age_s': 300, 'turn_age_s': None}
    _dk_deaf = {'id': 'orion', 'work_status': 'deaf', 'unanswered_dm': 52, 'unread_dm': 6, 'oldest_unread_s': 5581.7}
    _dk_read = {'id': 'capella', 'work_status': 'deaf', 'unanswered_dm': 9, 'unread_dm': 0, 'oldest_unread_s': None}
    t(up_state('orion', _dk_ctl, set(), set(), _dk_deaf) is False,
      'DESKTOP-SEAT-RECORD: a desktop seat with 6 DMs unread for 93 min is down although an orphan laptop server moved its '
      'laptop log 5 min ago (red: orion read up and kept rows it could not read while the desktop had no internet)')
    t(up_state('capella', dict(_dk_ctl, name='capella', log_age_s=672545), set(), set(), _dk_read) is True
      and up_state('orion', dict(_dk_ctl, turn_age_s=60), set(), set(), _dk_deaf) is True
      and up_state('orion', dict(_dk_ctl, where='laptop'), set(), set(), _dk_deaf) is True
      and up_state('orion', dict(_dk_ctl, health='dormant'), set(), set(), _dk_read) is False,
      'DESKTOP-SEAT-RECORD keeps the right reads: a desktop seat that read its DMs is up with a 7.8-d-old laptop log, the '
      'desktop\'s own turn age still lets a deaf-marked seat through, a laptop seat\'s own log still does, and a pause wins')
    _dk_tab = build(now=_pl_now, src={
        'board': lambda: [], 'route_state': lambda: {}, 'apps': lambda: set(), 'lander': lambda: [],
        'seen': lambda: {}, 'site_lander': lambda: [], 'ratings': lambda names: {}, 'skills': lambda: [],
        'skills_of': lambda n, h: [], 'setup_of': lambda n, h='': {}, 'live_states': {}, 'live_stale': ({}, None),
        'live_models': {}, 'live_rows': {}, 'file_ctx': {}, 'proj_ctx': {},
        'registry': lambda: [_dk_deaf, _dk_read],
        'ctl': lambda: [_dk_ctl, dict(_dk_ctl, name='capella', log_age_s=672545)]})
    t({a['name']: a.get('up') for a in _dk_tab.get('agents') or []} == {'orion': False, 'capella': True},
      'DESKTOP-SEAT-RECORD + READ-CURSOR-DEAF through build(): orion (DMs unread 93 min) is down, capella (all read) is up '
      '(red: orion up on the laptop log, capella down on the hub word)')
    # DESKTOP-NET: the desktop's own newest reading decides for its seats (11-28: orion and lyra closed rows with DMs unread
    # while the desktop was online; from 08:19Z the desktop had no internet)
    import tempfile as _tfn
    _dn_dir = _tfn.mkdtemp(prefix='at_dn_')
    _dn_iso = lambda s: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_pl_now - s))   # noqa: E731

    def _dn(*recs):
        p = os.path.join(_dn_dir, 'h%d.jsonl' % len(os.listdir(_dn_dir)))
        with open(p, 'w', encoding='utf-8') as f:
            for ago, state, why in recs:
                f.write(json.dumps({'at': _dn_iso(ago), 'state': state, 'why': why, 'seats': [['orion', 'running']]}) + '\n')
        return src_desktop_net(p, now=_pl_now)
    t(_dn((900, 'amber', 'no internet there (1 failed passes)'), (60, 'ok', 'up 37.2h, 5 seats running')) is True
      and _dn((900, 'ok', 'up 37.2h, 5 seats running'), (60, 'amber', 'no internet there (12 failed passes, Wi-Fi x)')) is False
      and _dn((60, 'red', 'the desktop does not answer ssh (cable or Wi-Fi)')) is False
      and _dn((60, 'amber', 'seat orion is restarting')) is True
      and _dn((1000, 'ok', 'up 37.2h, 5 seats running')) is False
      and src_desktop_net(os.path.join(_dn_dir, 'none.jsonl'), now=_pl_now) is None,
      'DESKTOP-NET: the newest desktop reading says online (fresh ok, or a seat-level amber) or not (no internet, red, past '
      '15 min); no file is no reading (red: no such reader)')
    _dn_ctl = dict(_dk_ctl, log_age_s=300)
    _dn_read = {'id': 'orion', 'work_status': 'deaf', 'unanswered_dm': 52, 'unread_dm': 0, 'oldest_unread_s': None}
    t(up_state('orion', _dn_ctl, set(), set(), _dn_read, net=False) is False
      and up_state('orion', _dn_ctl, set(), {'orion'}, _dn_read, net=False) is False
      and up_state('orion', dict(_dn_ctl, where='laptop'), set(), set(), _dn_read, net=False) is True,
      'DESKTOP-NET: with the desktop offline its seat is down although it read every DM, its laptop log moved and it '
      'holds a fresh claim (red: orion up and routed rows it cannot work, 08:19Z on); a laptop seat is not touched')
    t(up_state('orion', _dk_ctl, set(), set(), _dk_deaf, net=True) is True
      and up_state('orion', dict(_dk_ctl, turn_age_s=4000), set(), set(), _dk_deaf, net=True) is False
      and up_state('orion', dict(_dk_ctl, health='dormant'), set(), set(), _dn_read, net=True) is False
      and up_state('orion', _dk_ctl, set(), set(), _dk_deaf) is False,
      'DESKTOP-NET: with the desktop online a running desktop seat is up although DMs sit unread (its runner wakes it: '
      'orion closed a row 07:39Z with a DM unread since 06:37Z - red: down on the cursor); a stale desktop turn age, a '
      'pause, or no desktop reading at all keep it down')
    _dn_src = {
        'board': lambda: [], 'route_state': lambda: {}, 'apps': lambda: set(), 'lander': lambda: [],
        'seen': lambda: {}, 'site_lander': lambda: [], 'ratings': lambda names: {}, 'skills': lambda: [],
        'skills_of': lambda n, h: [], 'setup_of': lambda n, h='': {}, 'live_states': {}, 'live_stale': ({}, None),
        'live_models': {}, 'live_rows': {}, 'file_ctx': {}, 'proj_ctx': {},
        'registry': lambda: [_dk_deaf, _dk_read],
        'ctl': lambda: [_dk_ctl, dict(_dk_ctl, name='capella', log_age_s=672545)]}
    t({a['name']: a.get('up') for a in build(now=_pl_now, src=dict(_dn_src, desktop_net=True)).get('agents') or []}
      == {'orion': True, 'capella': True}
      and {a['name']: a.get('up') for a in build(now=_pl_now, src=dict(_dn_src, desktop_net=False)).get('agents') or []}
      == {'orion': False, 'capella': False},
      'DESKTOP-NET through build(): the desktop online puts both desktop seats up, offline puts both down (red: build '
      'reads no desktop reading)')
    # ROUTE-WHY: every unranked row is counted by the bar that stopped it, and the idle seats are named with theirs
    _rw_ag = [{'name': 'mira', 'up': True, 'depth': 3, 'rating': 5, 'price': 1},
              {'name': 'polaris', 'up': True, 'depth': 0, 'rating': 7, 'price': 1},
              {'name': 'orion', 'up': False, 'depth': 0, 'rating': 4, 'price': 0},
              {'name': 'sirius', 'up': True, 'depth': 0, 'rating': 4, 'price': 0},
              {'name': 'site', 'up': True, 'depth': 0, 'rating': 10, 'price': 2},
              {'name': 'phone_s23', 'up': True, 'depth': 0, 'rating': 4, 'price': 1}]
    _rw_tab = {'agents': _rw_ag, 'never': {'sirius'}, 'no_free': {'polaris'}, 'phones_live': False}
    _rw_rows = [dict(_pl_rev, id='t_rw%d' % i) for i in range(3)] + [
        {'id': 't_rwb', 'lane': 'build', 'status': 'todo', 'difficulty': 9, 'title': '[D9] X-ROW: a hard build row'}]
    _rw_why = {}
    _rw_out = route_rows(_rw_rows, _rw_tab, why=_rw_why)
    _rw_unr, _rw_idle = route_why(_rw_why, _rw_out, _rw_tab)
    t(_rw_out == [] and dict(_rw_unr) == {'holds DEPTH_MAX rows': 3, 'only site/site2 or a lead left, and neither is a filler': 1}
      and _rw_why['t_rw0']['seats'] == {'mira': 'holds DEPTH_MAX rows', 'polaris': 'lane free: a paid seat (no_free)',
                                        'orion': 'down', 'sirius': 'route_exclude never', 'site': 'lane free: a lead or the bot',
                                        'phone_s23': 'an app phone (no routed rows)'}
      and _rw_why['t_rwb']['seats'].get('polaris') == "rated under the row's D"
      and _rw_idle == [('polaris', 'lane free: a paid seat (no_free)', 3, 4), ('sirius', 'route_exclude never', 4, 4)],
      'ROUTE-WHY: 3 free reviews read "holds DEPTH_MAX rows" (the only free seat up, mira, is full), the D9 build row has '
      'only site left (no filler), each seat carries its own bar, and polaris (no_free) and sirius (never) are named idle '
      'with theirs (red: no such count)')
    _rw_why2 = {}
    _rw_out2 = route_rows(_rw_rows[:1], dict(_rw_tab, agents=[dict(a, depth=0) for a in _rw_ag]), no={'t_rw0': ['mira']},
                          why=_rw_why2)
    _rw_why3 = {}
    t(_rw_out2 == [] and _rw_why2['t_rw0']['seats'].get('mira') == 'declined, expired or cooled here'
      and _rw_why2['t_rw0']['row'] == 'declined, expired or cooled here'
      and [g[0] for _, g in route_rows(_rw_rows[:1], dict(_rw_tab, agents=[dict(a, depth=0) for a in _rw_ag]),
                                        why=_rw_why3)] == ['mira'] and 'row' not in _rw_why3['t_rw0'],
      'ROUTE-WHY keeps ROUTE-DECLINE: a seat that gave a row back is barred from it and named so; with no hand-back the '
      'row ranks to it and carries no unranked reason')
    t(rank(dict(_pl_rev, title='[D3] RSI-CARD SC001 Screen LZ001: x'), _rw_tab, why={}) == []
      and (lambda w: (rank({'id': 't_v', 'lane': 'build', 'status': 'todo', 'difficulty': 3,
                            'title': '[D3] X-ROW: a build row'}, dict(_rw_tab, agents=[]), why=w), w.get('row'))[1])({})
      == 'no seat on the roster',
      'ROUTE-WHY names the rows no seat filter decides: a screen card, and a roster with no seat')
    t(rank(dict(_pl_rev, title='[D3] RSI-CARD JG001 Judge LZ001: x'), _rw_tab, why={}) == []
      and (lambda w: (rank(dict(_pl_rev, title='[D3] RSI-CARD JG001 Judge LZ001: x'), _rw_tab, why=w), w.get('row'))[1])({})
      == 'a judge card: forge takes it'
      and rank(dict(_pl_rev, title='[D3] RSI-CARD SC001 Screen LZ001: x'), _rw_tab, why={}) == []
      and rank(dict(_pl_rev, title='[D3] RSI-CARD JGX Judge: not a judge card'), _rw_tab, why={}) == rank(_pl_rev, _rw_tab, why={}),
      'JG-NOT-FREE: a judge card ranks no free seat and says forge takes it, a screen card is still excluded, and a title that '
      'only looks like one routes as before')
    t(route_why_seats(_rw_why) == {'holds DEPTH_MAX rows': ['mira'],
                                   'only site/site2 or a lead left, and neither is a filler': ['site']},
      'ROUTE-WHY-SEATS: each unranked bar names the seats that reached it - the 3 reviews stop at mira (full), the D9 row at '
      'site (red: the line said "holds DEPTH_MAX rows 46" and named no seat)')
    # CODE-NOT-VISUAL (site 11-28 08:05Z): forge's turn_check fix row read as a look on 'pages-walked' and went to site
    _cv = {'id': 't_261128080332da339c', 'lane': 'tools', 'area': 'code', 'status': 'todo', 'difficulty': None,
           'title': 'FIX turn-check-store-the (3b9c3ec9): pin F1 401-reason branch, F2 read-error exit, F3 pages-walked'}
    _cv_old = re.compile(r'\b(?:%s)s?\b' % '|'.join(map(re.escape, VISUAL_WORDS)))
    _cv_tab = {'agents': [{'name': 'site', 'up': True, 'depth': 1, 'rating': 10, 'price': 2},
                          {'name': 'orion', 'up': True, 'depth': 0, 'rating': 6, 'price': 0}]}
    t(_cv_old.search(_cv['title'].lower()) is not None and not is_visual(_cv)
      and [n_ for n_, _ in rank(_cv, _cv_tab)][:1] == ['orion'],
      'CODE-NOT-VISUAL: the code row "F3 pages-walked" (lane tools, area code) is no look and ranks to a code seat, not '
      'site/site2 only (red: the old \\b boundary read "pages" in "pages-walked" and routed it to site)')
    _cvk = [is_visual({'title': x, 'lane': ''}) for x in (
        '[D3] the fan page: x', '[D2] two charts: x', '[D2] Looks: y', '[D3] a 3D tower look', '[D3] fix web/page.tsx',
        '[D3] Update page.kt', '[D3] the live-page checks', '[D3] a lookup cache')]
    t(_cvk == [True, True, True, True, False, False, False, False],
      'CODE-NOT-VISUAL keeps the look words: page, charts, Looks, 3D on their own are a look; a path, a file name, a '
      'hyphen compound and a longer word are not (%s)' % _cvk)
    # DEPTH-LAPSED: a lease that ended hours ago is no work in hand (11-28: phone_s23 full on 3 cards ended 5-7 h before)
    _dl_ago = lambda s: _pl_iso(s)   # noqa: E731
    _dl_row = lambda rid, who, until_ago, moved_ago, **kw: dict({   # noqa: E731
        'id': rid, 'lane': 'free', 'status': 'claimed', 'difficulty': 3, 'assignee': who,
        'title': '[D3] FREE-REVIEW x-%s: an independent review of ffff0000' % rid,
        'claim': {'by': who, 'at': _dl_ago(until_ago + 3600), 'until': _dl_ago(until_ago), 'expired': until_ago > 0},
        'claimed_at': _dl_ago(until_ago + 3600), 'updated_at': _dl_ago(moved_ago)}, **kw)
    _dl_board = [_dl_row('t_d1', 'deneb', 16 * 3600, 17 * 3600), _dl_row('t_d2', 'deneb', 16 * 3600, 17 * 3600),
                 _dl_row('t_d3', 'deneb', 5 * 3600, 5 * 3600),
                 _dl_row('t_r1', 'rigel', -3600, 600),                           # a live lease
                 _dl_row('t_s1', 'sirius', 1200, 600),                           # ended 20 min ago, moved 10 min ago
                 dict(_dl_row('t_a1', 'altair', 0, 7200), claim={'by': 'altair'})]   # no end time: the old reading
    _dl_ctl = [{'name': x, 'where': 'laptop', 'running': True, 'health': 'awake', 'log_age_s': 60}
               for x in ('deneb', 'rigel', 'sirius', 'altair')]
    _dl_src = dict(_dn_src, board=lambda: _dl_board, registry=lambda: [{'id': x} for x in ('deneb', 'rigel', 'sirius', 'altair')],
                   ctl=lambda: _dl_ctl, desktop_net=None)
    _dl_dep = {a['name']: a.get('depth') for a in build(now=_pl_now, src=_dl_src).get('agents') or []}
    t(_dl_dep == {'deneb': 0, 'rigel': 1, 'sirius': 1, 'altair': 1},
      'DEPTH-LAPSED: 3 leases that ended 5-16 h ago leave deneb at depth 0; a live lease, a lease that ended 20 min ago on '
      'a row moved 10 min ago, and a claim with no end time still count (%s; red: deneb read 3 = DEPTH_MAX, full)' % _dl_dep)
    # DEPTH-OWED: four routed rows aged 2 h still count for the seat the route names; a row re-routed elsewhere, one with
    # no route of its own and a row routed 10 min ago behave as before (11-29: 8 rows sat 90-105 min on vega)
    _do_row = lambda rid, who, moved_ago: {   # noqa: E731
        'id': rid, 'lane': 'free', 'status': 'todo', 'difficulty': 3, 'assignee': who, 'claim': None,
        'title': '[D3] FREE-REVIEW x-%s: an independent review of ffff0000' % rid, 'updated_at': _pl_iso(moved_ago)}
    _do_board = [_do_row('t_o%d' % i, 'vega', 7200) for i in range(1, 5)] + [
        _do_row('t_o5', 'orion', 7200),       # aged, but the route names lyra now: not orion's
        _do_row('t_o6', 'lyra', 7200),        # aged, no route of its own: the old clock, not owed
        _do_row('t_o7', 'lyra', 600)]         # routed 10 min ago: inside the sticky clock
    _do_rs = {'t_o1': 'vega', 't_o2': 'vega', 't_o3': 'vega', 't_o4': 'vega', 't_o5': 'lyra', 't_o7': 'lyra',
              '_at': {'t_o1': _pl_now - 7200, 't_o2': _pl_now - 7200, 't_o3': _pl_now - 7200, 't_o4': _pl_now - 7200,
                      't_o5': _pl_now - 7200, 't_o7': _pl_now - 600}}
    _do_names = ('vega', 'orion', 'lyra', 'polaris')
    _do_src = dict(_dn_src, board=lambda: _do_board, route_state=lambda: _do_rs, desktop_net=None,
                   registry=lambda: [{'id': x} for x in _do_names],
                   ctl=lambda: [{'name': x, 'where': 'laptop', 'running': True, 'health': 'awake', 'log_age_s': 60}
                                for x in _do_names])
    _do_tab = build(now=_pl_now, src=_do_src)
    _do_dep = {a['name']: a.get('depth') for a in _do_tab.get('agents') or []}
    t(_do_dep.get('vega') == 4 and _do_dep.get('orion') == 0 and _do_dep.get('lyra') == 1,
      'DEPTH-OWED: vega with 4 routed rows aged 2 h reads depth 4 (orion 0: its row is routed to lyra now; lyra 1: the '
      'route-less aged row does not count, the fresh route does) (%s; red on master: vega read 0)' % _do_dep)
    _do_new = rank({'id': 't_new', 'lane': 'free', 'status': 'todo', 'difficulty': 3, 'area': 'code',
                    'title': '[D3] NEW-FAM: a fifth row'}, _do_tab)
    t(_do_new and 'vega' not in [n for n, _ in _do_new],
      'DEPTH-OWED: vega at 4 owed rows gets no fifth (%s)' % (_do_new[:3],))
    # LAPSED-CLAIM: a free row whose lease lapsed long ago is open work, routed past its holder
    _lc = _dl_row('t_lc', 'deneb', 16 * 3600, 17 * 3600)
    _lc_tab = {'agents': [{'name': 'deneb', 'up': True, 'depth': 0, 'rating': 4, 'price': 0},
                          {'name': 'sirius', 'up': True, 'depth': 1, 'rating': 4, 'price': 0}], 'never': set(), 'no_free': set()}
    t(routable(_lc, now=_pl_now) and lapsed_holders([_lc], now=_pl_now) == {'t_lc': ['deneb']}
      and [g[0] for _, g in route_rows([_lc], _lc_tab, no=lapsed_holders([_lc], now=_pl_now))] == ['sirius'],
      'LAPSED-CLAIM: a free review whose lease ended 16 h ago is routable and ranks past its holder deneb to sirius (red: '
      'status claimed hid it from the router - deneb\'s two reviews sat 16 h)')
    t(not routable(dict(_lc, claim=dict(_lc['claim'], until=_dl_ago(-600), expired=False)), now=_pl_now)
      and not routable(dict(_lc, updated_at=_dl_ago(600)), now=_pl_now)
      and not routable(dict(_lc, claim=dict(_lc['claim'], until=_dl_ago(1200))), now=_pl_now)
      and not routable(dict(_lc, lane='engine'), now=_pl_now)
      and not routable(dict(_lc, assignee='phone_s23', claim=dict(_lc['claim'], by='phone_s23')), now=_pl_now)
      and not routable(dict(_lc, status='blocked'), now=_pl_now)
      and not routable(dict(_lc, claim={'by': 'deneb'}), now=_pl_now)
      and lapsed_holders([dict(_lc, updated_at=_dl_ago(600))], now=_pl_now) == {},
      'LAPSED-CLAIM keeps ROUTE-OWN-CARD: a live lease, a row moved 10 min ago, a lease ended under ORPHAN_S, another '
      'lane\'s row, a phone\'s card, a blocked row and a claim with no end time stay their holder\'s')
    import types as _RG_types                                    # SEAT-CONFIDENCE-ROUTE: the hook's own contract,
    _rg_out = [({'id': 't_rg', 'kind': 'build'}, ('lyra', 'ranked first'))]   # a fake gate module so no live file
    _rg_rows = [{'id': 't_rg', 'kind': 'build', 'fleet': 'engine'}]           # and no hub call is touched
    _rg_tab = {'agents': [{'name': 'forge', 'up': True, 'depth': 0}], 'depth_max': 4}
    _rg_prev_env, _rg_prev_mod = os.environ.pop('B4L_ROUTE_GATE', None), sys.modules.get('route_gate')
    try:
        t(route_gate_apply(_rg_out, _rg_rows, _rg_tab) is _rg_out,
          'ROUTE-GATE-OFF: B4L_ROUTE_GATE unset, route hands on the SAME list it ranked - the router is today\'s')
        _rg_fake = _RG_types.ModuleType('route_gate')
        _rg_fake.load_history = lambda **k: []
        _rg_fake.apply_hook = lambda o, r, h, tb: ([(x[0], ('forge', 'gated')) for x in o],
                                                   [('t_rg', 'lyra', 'forge', 'review', 0.55, 'below bar')])
        sys.modules['route_gate'] = _rg_fake
        _rg_whys = {}
        os.environ['B4L_ROUTE_GATE'] = '1'
        _rg_new = route_gate_apply(_rg_out, _rg_rows, _rg_tab, _rg_whys)
        t(_rg_new[0][1][0] == 'forge' and 'ROUTE-GATE review' in _rg_whys.get('t_rg', ''),
          'ROUTE-GATE-ON: with B4L_ROUTE_GATE=1 the below-bar pick is swapped and ROUTE-WHY names the move')
        t(route_gate_apply(_rg_out, _rg_rows, _rg_tab, env='on') is not _rg_out,
          'ROUTE-GATE reads the env at CALL time: env=on swaps on the same import')
        _rg_fake.apply_hook = lambda *a, **k: (_ for _ in ()).throw(RuntimeError('no history'))
        t(route_gate_apply(_rg_out, _rg_rows, _rg_tab) is _rg_out,
          'ROUTE-GATE-FAIL-OPEN: a raising gate hands on the untouched route - routing never stops for it')
    finally:
        if _rg_prev_env is None:
            os.environ.pop('B4L_ROUTE_GATE', None)
        else:
            os.environ['B4L_ROUTE_GATE'] = _rg_prev_env
        if _rg_prev_mod is None:
            sys.modules.pop('route_gate', None)
        else:
            sys.modules['route_gate'] = _rg_prev_mod
    # JUDGE-AUDIT / HELP-verify route to LEADS only (row t_2612050604347717bd)
    _ja_table = {'agents': [
        {'name': 'vega', 'up': True, 'depth': 0, 'rating': 8},
        {'name': 'engine', 'up': True, 'depth': 0, 'rating': 8},
        {'name': 'site', 'up': True, 'depth': 0, 'rating': 8},
        {'name': 'forge', 'up': True, 'depth': 0, 'rating': 8},
        {'name': 'bot', 'up': True, 'depth': 0, 'rating': 8}], 'never': set(), 'no_free': set()}
    _ja_row = {'id': 't_ja', 'lane': 'free', 'status': 'todo', 'difficulty': 3,
               'title': '[D2] JUDGE-AUDIT: verify a lead verdict on row x'}
    _hv_row = dict(_ja_row, id='t_hv', title='[D2] HELP verify engine/t_abc: a finished row needs a lead')
    _ja_bar = {a['name']: seat_bar(a, _ja_row, _ja_table) for a in _ja_table['agents']}
    _hv_bar = {a['name']: seat_bar(a, _hv_row, _ja_table) for a in _ja_table['agents']}
    t(_ja_bar['vega'] == 'a judge audit / help-verify row: only a lead may take it'
      and _hv_bar['vega'] == 'a judge audit / help-verify row: only a lead may take it'
      and all(_ja_bar[x] is None for x in ('engine', 'site', 'forge'))
      and all(_hv_bar[x] is None for x in ('engine', 'site', 'forge')),
      'JUDGE-AUDIT / HELP-verify seat_bar: vega barred, the repo leads pass (%s / %s)' % (_ja_bar, _hv_bar))
    _not_bot = sorted(LEADS - {'bot'})
    t([g for g, _ in rank(_ja_row, _ja_table)] == _not_bot
      and [g for g, _ in rank(_hv_row, _ja_table)] == _not_bot,
      'JUDGE-AUDIT / HELP-verify rank: only the leads of the row\'s repo are offered (%s / %s)'
      % ([g for g, _ in rank(_ja_row, _ja_table)], [g for g, _ in rank(_hv_row, _ja_table)]))
    # JA-BOT-REPO (engine 12-05, row t_261205170209bfef3c; bot 97583): t_26120513352301442d, a HELP verify of tools/work_tree.py
    # in forge's lane, went to bot at 16:50Z after forge's silence strike - the leads sort by name, so bot came first - and
    # bot's box has no engine repo. bot verifies only bot-repo rows; an engine or Suite row goes to engine, forge or site.
    _forge_hv = dict(_hv_row, id='t_fh', lane='forge',
                     title='[D2] HELP verify t_2612040524199fdf25: [D3] RSI-CARD RS413558 Branch REFUTE: tools/work_tree.py:in_')
    _bot_hv = dict(_hv_row, id='t_bh', lane='bot', title='[D2] HELP verify t_b: a bot unit fix needs a lead')
    _bot_a = [a for a in _ja_table['agents'] if a['name'] == 'bot'][0]
    t(seat_bar(_bot_a, _forge_hv, _ja_table) == 'a judge audit / help-verify row: bot verifies only bot-repo rows'
      and seat_bar(_bot_a, _hv_row, _ja_table) == 'a judge audit / help-verify row: bot verifies only bot-repo rows'
      and seat_bar(_bot_a, _bot_hv, _ja_table) is None
      and [g for g, _ in rank(_forge_hv, _ja_table)][:1] != ['bot'],
      'JA-BOT-REPO: an engine-repo HELP verify never goes to bot; a bot-lane one may (%s)' % [g for g, _ in rank(_forge_hv, _ja_table)])
    _q_row = dict(_ja_row, id='t_q', title='VERIFY-FIX [D3] ROUTER: a JUDGE-AUDIT row may go only to a verdict-capable name')
    t(seat_bar(_ja_table['agents'][0], _q_row, _ja_table) != 'a judge audit / help-verify row: only a lead may take it',
      'a title that QUOTES JUDGE-AUDIT is not a judge audit row (JA-OWN-TAG)')
    # _idle_flat_first never promotes a flat-plan filler for JUDGE-AUDIT / HELP-verify rows
    _if_table = {'agents': [
        {'name': 'engine', 'up': True, 'depth': 1, 'rating': 8},
        {'name': 'capella', 'up': True, 'depth': 0, 'rating': 8}], 'never': set(), 'no_free': set()}
    _if_picked = [('engine', 'ranked first'), ('capella', 'idle flat-plan seat: it holds no row')]
    _if_ja = _idle_flat_first(dict(_ja_row), _if_picked, _if_table)
    _if_hv = _idle_flat_first(dict(_hv_row), _if_picked, _if_table)
    t(_if_ja == _if_picked and _if_hv == _if_picked,
      'IDLE-FLAT-FIRST: a judge audit / help-verify row stays with its ranked lead (capella not promoted)')
    # ROUTE-FOCUS (row t_261209012438c180af, RELEASE-1209): while plans/release_focus.json is active a PAID seat may take
    # only the release's own rows. Both directions are measured here: the active focus moves the side row off the paid seat
    # (to the free seat ranked next, or to nobody), and no focus file leaves the old answer exactly as it was.
    _fo_table = {'agents': [{'name': 'polaris', 'up': True, 'depth': 0, 'rating': 9},
                            {'name': 'orion', 'up': True, 'depth': 0, 'rating': 3}],
                 'never': set(), 'no_free': set()}
    _fo_side = {'id': 't_fo_side', 'title': '[D2] ROUTE-FOCUS: a side row', 'status': 'todo'}
    _fo_rel = {'id': 't_fo_rel', 'title': '[REL R-12] ROUTE-FOCUS: the first full walk', 'status': 'todo'}
    _fo_focus = {'goal': 'g_release_1209', 'tag': '[REL ', 'until': '2099-01-01T00:00Z', 'floor': 0.6}
    t(focus_refuses(_fo_side, 'polaris', _fo_focus) and not focus_refuses(_fo_rel, 'polaris', _fo_focus)
      and not focus_refuses(_fo_side, 'orion', _fo_focus) and not focus_refuses(_fo_side, 'polaris', None),
      'ROUTE-FOCUS: the focus refuses a paid seat a side row, and refuses nobody anything else')
    _fo_off = [g[0] for _r, g in route_rows([_fo_side], _fo_table, focus={})]
    t(_fo_off and _fo_off[0] in ('polaris', 'orion'),
      'ROUTE-FOCUS: with no focus the side row still routes, as before (%s)' % _fo_off)
    _fo_on = route_rows([_fo_side], _fo_table, focus=_fo_focus)
    t(all(not g[0] in ('gemini_paid', 'polaris', 'capella', 'antares') for _r, g in _fo_on),
      'ROUTE-FOCUS: with the focus active no PAID seat gets the side row (%s)' % [g[0] for _r, g in _fo_on])
    _fo_relpick = [g[0] for _r, g in route_rows([_fo_rel], _fo_table, focus=_fo_focus)]
    _fo_reloff = [g[0] for _r, g in route_rows([_fo_rel], _fo_table, focus={})]
    t(_fo_relpick and _fo_relpick == _fo_reloff,
      'ROUTE-FOCUS: the release row routes exactly as it did without the focus, seat and all (%s / %s)'
      % (_fo_relpick, _fo_reloff))
    import tempfile as _fo_tf
    _fo_file = os.path.join(_fo_tf.mkdtemp(prefix='at_fo_'), 'release_focus_plant.json')
    with open(_fo_file, 'w', encoding='utf-8') as _fof:
        json.dump(_fo_focus, _fof)
    _fo_env = os.environ.get('B4L_RELEASE_FOCUS')
    os.environ['B4L_RELEASE_FOCUS'] = _fo_file
    _fo_live = route_rows([_fo_side], _fo_table)
    if _fo_env is None:
        os.environ.pop('B4L_RELEASE_FOCUS', None)
    else:
        os.environ['B4L_RELEASE_FOCUS'] = _fo_env
    t(all(g[0] not in ('gemini_paid', 'polaris', 'capella', 'antares') for _r, g in _fo_live),
      'ROUTE-FOCUS: focus=None reads the LIVE file, so the door itself obeys it with no caller help (%s)' % [g[0] for _r, g in _fo_live])
    # PAUSE-ROW (row t_261209012438c180af, RELEASE-1209): the route door never hands out a row whose NEWEST note is the hold
    # mark, and one note after it releases the row again. `fetch` stands in for the hub detail read.
    import idle_route as _pr
    _pr_when = '2026-12-08T12:00:00Z'
    _pr_hold = {'notes': [{'at': _pr_when, 'by': 'engine', 'note': _pr.PAUSE_NOTE + ' 12-08): held for RELEASE-1209'}]}
    _pr_off = {'notes': [{'at': _pr_when, 'by': 'engine', 'note': _pr.PAUSE_NOTE + ' 12-08): held'},
                         {'at': _pr_when, 'by': 'engine', 'note': 'NOTE: hold off, hunt it again'}]}
    _pr_out = [({'id': 't_pr_hold', 'title': 'ROUTER: a held row'}, ('orion', 'least depth')),
               ({'id': 't_pr_off', 'title': 'ROUTER: a released row'}, ('orion', 'least depth'))]
    _pr_kept = drop_paused(_pr_out, fetch=lambda rid: _pr_hold if rid == 't_pr_hold' else _pr_off)
    t([r.get('id') for r, _g in _pr_kept] == ['t_pr_off'],
      'PAUSE-ROW: the route door drops the held row and keeps the one a later note released (%s)' % [r.get('id') for r, _g in _pr_kept])
    t([r.get('id') for r, _g in drop_paused(_pr_out, fetch=lambda rid: {})] == ['t_pr_hold', 't_pr_off'],
      'PAUSE-ROW: a detail read that answers nothing (no notes) withholds nothing')
    # LEAD-HOLD (row t_261209012438c180af part 4): a lane's own page row waits while that seat's account reads over 95 %
    _lh_goal = {'power': {'accounts': {'list': [{'seats': ['site'], 'used_pct': 97.5},
                                              {'seats': ['orion'], 'used_pct': 20.0}]}}}
    t(lead_hold({'lane': 'site', 'title': '[D2] a SUITE page row'}, 'site', _lh_goal) is True
      and lead_hold({'lane': 'site', 'title': 'x'}, 'site', None) is False
      and lead_hold({'lane': 'engine', 'title': 'x'}, 'site', _lh_goal) is False,
      'LEAD-HOLD: the route door holds a lane-site page row at 97.5 % used, and holds nothing without a reading')
    print('AGENT_TABLE SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[1] == n[0] else 1


def normal_disk_priority():
    """AGENT-TABLE-TRUTH (12-07): the job runner starts from Task Scheduler, which gives its whole tree LOW disk and memory
    priority; the build is file reads and took 321 s that way against 168 s at normal, over its job's 300 s. CPU class is
    not touched. -> True when Windows took both."""
    if os.name != 'nt':
        return False
    try:
        import ctypes
        k32, nt = ctypes.WinDLL('kernel32'), ctypes.WinDLL('ntdll')
        k32.GetCurrentProcess.restype = ctypes.c_void_p
        nt.NtSetInformationProcess.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_uint32]
        took = True
        for what, level in ((33, 2), (39, 5)):          # ProcessIoPriority, ProcessPagePriority: both normal
            if what == 39:                              # PROCESS_PAGE_PRIORITY{ULONG Flags; UCHAR PagePriority}: 8 bytes, not a lone ULONG
                class _PagePriority(ctypes.Structure):
                    _fields_ = [('Flags', ctypes.c_uint32), ('PagePriority', ctypes.c_ubyte)]
                value = _PagePriority(0, level)
            else:                                       # ProcessIoPriority takes the IO_PRIORITY_HINT enum itself
                value = ctypes.c_uint32(level)
            took = nt.NtSetInformationProcess(k32.GetCurrentProcess(), what, ctypes.byref(value),
                                              ctypes.sizeof(value)) == 0 and took
        return took
    except Exception:                                   # noqa: BLE001 - a build Windows refuses still runs, only slower
        return False


def main(argv):
    if '--census' in argv or '--model-gap' in argv:       # ONE-TABLE: rebuild workers, no publish
        t = build()
        if '--model-gap' in argv:
            try:
                router = src_router()
            except (OSError, ValueError) as e:
                print('MODEL GAP not read (router file: %s)' % e)
                return 0
            for ln in model_gap(t.get('workers') or [], router):
                print(ln)
            return 0
        try:
            yml = _curl(GH_YML_URL)                          # the workflow file itself, read apart from the table's cache
        except (OSError, subprocess.SubprocessError):
            yml = ''
            try:
                with open(GH_CACHE, encoding='utf-8') as f:
                    yml = json.load(f).get('yml') or ''
            except (OSError, ValueError):
                pass
        ctl = src_ctl() if callable(src_ctl) else []
        lines, ok = census_check(t.get('workers') or [], t.get('agents') or [], ctl, yml)
        for k in WORKER_CLASSES:
            c = (t.get('census') or {}).get(k) or {}
            print('%-13s n %3d working %3d%s  (%s)' % (k, c.get('n', 0), c.get('working', 0),
                  (' up %3d' % c['up']) if 'up' in c else '', (c.get('note') + '; ' if c.get('note') else '') + c.get('source', '')))
        for ln in lines:
            print(ln)
        return 0 if ok else 1
    if '--warm-ratings' in argv:                          # the detached ratings refresh
        names = [x for x in argv[argv.index('--warm-ratings') + 1:] if not x.startswith('-')]
        got = ratings_now(names)
        write_ratings(RAT_CACHE, got)
        print('ratings refreshed: %d' % len(got))
        return 0
    if '--seed-areas' in argv:                            # EXPERTISE-30D: the detached seed of the per-day area record
        i = argv.index('--seed-areas')
        path = argv[i + 1] if len(argv) > i + 1 and not argv[i + 1].startswith('-') else areas_file()
        if not path:
            print('seed-areas: the record is off (B4L_AGENT_TABLE_AREAS=off)')
            return 0
        print(json.dumps(seed_areas(path), sort_keys=True))
        return 0
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', nargs='?', default='build', choices=['build', 'suggest', 'route', 'decline', 'measure'])
    ap.add_argument('--days', default='7')      # CONTEXT-ROUTE (4): measure window in days
    ap.add_argument('row', nargs='?', default='')
    ap.add_argument('--as', dest='who', default='')   # decline <row> --as <agent>: ROUTE-DECLINE
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--publish', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.cmd == 'decline':
        if not a.row.startswith('t_') or not a.who:
            print('usage: agent_table.py decline <row id> --as <agent>')
            return 2
        gave = decline(a.row, a.who)
        print('declined: %s gives %s back; the next route run ranks it without %s' % (a.who, a.row, ', '.join(gave)))
        return 0
    if a.cmd == 'measure':
        print(json.dumps(route_measure(days=float(a.days)), sort_keys=True))
        return 0
    normal_disk_priority()
    t0 = time.time()
    table = build()
    built_s = time.time() - t0
    if a.cmd == 'suggest':
        rows = src_board(fresh=True)
        r = next((x for x in rows if x.get('id') == a.row), None)
        if not r:
            print('no row %s' % a.row)
            return 2
        if delivered(r)[0]:
            print('%s is delivered (%s): nobody takes it - only its lander, site_land or a lead may act on it'
                  % (a.row, delivered(r)[1]))
            return 0
        for name, why in suggest_calibrated(table, r):
            print('%-14s %s' % (name, why))
        for name, why in suggest_skipped(table, r):
            print('skip %-9s %s' % (name, why))     # AREA-ROUTE: the reason a seat was left out
        return 0
    if a.cmd == 'route':
        # ROUTE-DONE-WINDOW: of the done rows only the phones' live window (+10 min) is read; open rows are read in full
        board = src_board(fresh=True, done_since=time.time() - live_min() * 60 - 600)
        rows = [r for r in board if routable(r)]    # ROUTE-ORPHANS: a free row whose holder let its lease end too
        rows = limit_rows(rows, a.row)                    # ROUTE-ON-CREATE (a): `route <id> --apply` touches exactly
        if a.row and not rows:                            # that one fresh row - a create-side hook, never a sweep;
            print('route %s: not an open routable row now' % a.row)   # a wrong id routes NOTHING (the plant pins it)
            return 0
        _away = seats_away()                                                    # SEAT-AWAY: the hub 409s these seats
        if _away:
            print('route: away or asleep on the hub (it answers 409 to them), left out: %s' % ', '.join(sorted(_away)))
        table = dict(table, never=never_route() | _away, no_free=never_route_free(),   # ROUTE-EXCLUDE (+ ROUTE-NO-FREE)
                     phones_live=phones_live(board),                            # TEXT-TO-PHONES: the whole board's phone rows
                     phone_lanes=phone_lanes_live(board))                       # PHONE-LANES-LIVE: and the lanes they take
        if table['phones_live']:
            print('route: the phones are live (a phone seat claimed or answered a row in the last %d min) on lane(s) %s: '
                  'those phone cards go to no laptop seat (TEXT-TO-PHONES); the other lanes route (PHONE-LANES-LIVE)'
                  % (live_min(), ', '.join(sorted(table['phone_lanes'])) or 'none'))
        table = dict(table, agents=[dict(x) for x in table.get('agents') or []])
        st0 = load_route_state()
        if a.apply:
            # ROUTED-SILENCE-STRIKE (S8 FIX-1): wake at 90 min unclaimed, re-route out of dead families at 3 h
            sw, sr = silence_strike(rows, st0, table, _hub(), say=_say_cc, board=board)
            if sw or sr:
                print('silence-strike: %d wake(s), %d re-route(s)' % (sw, sr))
                # persist flags/history/any strike re-route updates
                _sp = ROUTE_STATE
                _tmp = _sp + '.tmp'
                json.dump(st0, open(_tmp, 'w', encoding='utf-8'))
                _safe_replace(_tmp, _sp)
                st0 = load_route_state()
        if a.apply:
            _pulled = idle_pull(rows, st0, table, refresh=lambda rid: _hub().call('/api/v2/tasks/%s' % rid, tries=1))   # IDLE-PULL: a waiting seat hears of its own unclaimed rows
            if _pulled:
                print('idle-pull: told %s' % ', '.join(_pulled))
                _tmp = ROUTE_STATE + '.tmp'
                json.dump(st0, open(_tmp, 'w', encoding='utf-8'))
                _safe_replace(_tmp, ROUTE_STATE)
                st0 = load_route_state()
        held, rows = hold_routed(rows, table, st0)   # ROUTE-STICKY: a fresh route stays where it went
        if held:
            print('route: %d row(s) stay with the agent they were routed to (ROUTE-STICKY, %d min)' % (len(held), STICKY_S // 60))
        no = dict(st0.get('_no')) if isinstance(st0.get('_no'), dict) else {}
        for rid, who in orphans(rows, st0).items():   # ROUTE-ORPHANS: the agent that let it lapse is not given it again
            no[rid] = list(no.get(rid) or []) + [who]
        for rid, who in expired_routes(rows, st0).items():   # ROUTE-EXPIRED-SKIP: nor the one that let its route expire
            no[rid] = list(no.get(rid) or []) + [who]
        for rid, who in cooldown_skips(rows, st0).items():   # ROUTE-COOLDOWN: nor any seat it was ROUTED to inside 4 h
            no[rid] = list(dict.fromkeys(list(no.get(rid) or []) + list(who)))
        for rid, who in lapsed_holders(rows).items():        # LAPSED-CLAIM: nor the seat whose lease on it lapsed
            no[rid] = list(dict.fromkeys(list(no.get(rid) or []) + list(who)))
        _names = [a.get('name') for a in table.get('agents') or []]
        _led = ledger_rows(_hub())                    # the ONE ledger read of this pass: both checks below match it locally
        _hb = handed_back(rows, ledger=_led, names=_names)
        for rid, (lid, asked) in _hb.items():
            # ROUTE-SKIP-REFUTED: a handed-back row goes to no seat but the one the hand-back asks for (or to none)
            no[rid] = [n for n in _names if n != asked] if asked else list(_names)
            print('skip: handed back %s' % lid)
        for rid in refuted_pass([r for r in rows if r.get('id') not in _hb], _led, _hub(), dry=not a.apply):
            no[rid] = list(_names)                        # ROUTE-REFUTED-LOOKUP: a row that repeats a refuted idea goes to no seat
        # ROUTER-NO-FETCH (engine 11-25 05:3xZ, measured): brief_hold read every engine-made build row in full, one hub call
        # each; on the 4G hotspot the router then sat 7 min with 0.36 s of CPU and the job was KILLED for no progress 11
        # times. Since BRIEF-WARN the router holds nothing for a thin brief, so it no longer fetches briefs at all;
        # route_row.py still warns a seat when engine routes a row by hand.
        whys = {}
        out = route_rows(trade_first(rows), table, no=no, why=whys)   # ROUTE-DECLINE (+ ROUTE-WHY, TRADE-FIRST)
        out = route_gate_apply(out, rows, table, whys)   # SEAT-CONFIDENCE-ROUTE: off unless B4L_ROUTE_GATE=1/on
        out = drop_paused(out)                           # PAUSE-ROW: a row whose newest note is the hold mark is not handed out
        for r, (name, why) in out:
            print('%s -> %-14s %s' % (r.get('id'), name, why))
        _unr, _idle = route_why(whys, out, table)   # ROUTE-WHY: why the rest ranks nobody, and the idle seats' bars
        if _unr:
            _ws = route_why_seats(whys)                # ROUTE-WHY-SEATS: who reached each bar
            print('route: unranked by bar: %s' % '; '.join(
                '%s %d%s' % (b, k, ' (%s)' % ', '.join(_ws[b][:6]) if _ws.get(b) else '') for b, k in _unr))
        if _idle:
            print('route: up seats with room and no row: %s' % '; '.join('%s (%s on %d of %d rows)' % x for x in _idle))
        if a.apply:
            sent = apply_routes(out, _hub(), refresh=lambda rid: _hub().call('/api/v2/tasks/%s' % rid, tries=1))
            print('route --apply: %d new routes noted, %d agents told' % (sent[0], sent[1]))
        _lap_n = sum(1 for r in rows if lapsed(r))
        print('route: %d open row(s)%s, %d ranked, %.1f s' % (
            len(rows), ' (%d of them a lapsed claim, LAPSED-CLAIM)' % _lap_n if _lap_n else '', len(out), time.time() - t0))
        return 0
    if '--publish' in argv:                               # engine/current/data/agent-table.json, the leads' one read
        try:
            sys.path.insert(0, HERE)
            import model_census as MC
            tok = MC.hub_token()
            if tok:
                MC.publish_one('agent-table', 'data', 'json', json.dumps(table, ensure_ascii=False), tok,
                               'The agent table: score, specialty, skills and thread per agent')
            else:
                print('publish: no hub token here')
        except Exception as e:                           # noqa: BLE001 (the file on disk still stands)
            print('publish failed: %s' % str(e)[:120])
    text = json.dumps(table, indent=1)
    try:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, 'w', encoding='utf-8') as f:
            f.write(text)
    except OSError:
        pass
    if a.json:
        print(text)
    else:
        print('agent table: %d agents, built in %.1f s -> %s' % (len(table.get('agents') or []), built_s, OUT))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
