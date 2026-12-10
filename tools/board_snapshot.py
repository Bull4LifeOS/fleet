"""BOARD-SNAPSHOT (engine 11-19, SYSTEM-OPT phase 3; row t_261119075859dda4f7): ONE laptop copy of the board, so the
laptop's readers stop paging the hub on their own.

Measured 11-19 08:5xZ: the board is 15,070 rows (the free lane 12,197 of them: 1,931 todo, 7,924 done, 2,315 void) = 15 pages,
17 MB, 9 s a full read, and round.py, free_flow, research_feed e1000, agent_table, screen_runner and phone_dispatch each read it on their
own cadence. The hub lists rows newest-updated first (checked: updated_at never rises down a page), so a refresh needs only
the rows changed since the last one: one small page a minute, plus a full rebuild every FULL_EVERY_S that also drops
rows the hub no longer has.

    python tools/board_snapshot.py refresh [--full]   one refresh (E15: the job `board_snapshot` runs tools/board_pass.py,
                                                      which refreshes and then runs its steps on the doc in memory)
    python tools/board_snapshot.py status             age, rows, last full read

BOARD-SMALL (engine 11-28): the copy holds the open rows and the rows closed in the last KEEP_CLOSED_S (7 days, or back to
the start of a round open longer: keep_closed_s), never the whole board; a reader's hub fallback reads the same window
(hub_window), never every closed row. A reader that needs older closed rows keeps its own record (see KEEP_CLOSED_S).

RSI-CARD-SHORT (engine 11-28): a closed RSI-CARD study card leaves the copy RSI_KEEP_S (a day) after it closed - they were
89 % of it. The cards that left stay counted in the copy's per-hour tally; a reader that counts them past a day asks
`rows(..., tally=True)` and gets one stand-in row per card (see RSI_KEEP_S).

A reader calls `rows(statuses=..., fallback=<its old hub read>)`: a snapshot younger than max_age_s answers with ZERO hub
calls; a missing or older one runs the reader's own old hub read, so a dead refresher never blinds a job. The snapshot is
for READS only: a write (claim, note, update) still goes to the hub, and a claim decision re-reads the row from the hub.
The rows returned are shared with the next caller of the same process: treat them as read-only.
"""
import calendar
import json
import os
import re
import sys
import tempfile
import time

HOME = os.path.expanduser('~')
SNAP_PATH = os.path.join(HOME, 'B4L', 'agents', 'engine', 'board_snapshot.json')
LANE = 'free'
OPEN_STATUSES = ('todo', 'claimed', 'running', 'blocked')
# FULL-6H (engine 11-26 4:5x PM local, measured on the laptop's link: one 1,000-row page is 74,908 bytes gzipped and took
# 10.1 s at 7.2 KB/s; the board is 72,525 rows, so a full rebuild is ~73 pages, ~5.5 MB and 12+ min of the downlink - every
# 30 min, about 40 % of it, re-reading rows the minute deltas already hold). The deltas keep the copy current; the full
# read only catches a row the hub deleted (rare: a closed row is a status change, which the delta carries).
FULL_EVERY_S = 6 * 3600    # a full rebuild: catches a row the hub deleted and any delta that missed one
OVERLAP_S = 180            # the delta starts this far before the newest updated_at it holds
DELTA_PAGE = 200
DELTA_MAX_PAGES = 15       # a delta that needs more pages than this is a full read in disguise: do the full read
MAX_AGE_S = 120
# BOARD-SNAPSHOT-HANG (engine 12-08): a copy older than MAX_AGE_S but younger than this is served with a small delta
# (rows_since: a page or two) instead of a full-board hub read. 30 min: the delta reads rows updated since the copy's
# newest row (less OVERLAP_S) and DELTA_MAX_PAGES (15 x 200 = 3,000 rows) covers about that long of board traffic; past
# it the delta overflows to None anyway and the old fallback runs.
HARD_AGE_S = 1800
MAX_FUTURE_S = 5           # a stamp this far ahead is clock jitter between the writer and the reader, not a future-dated copy
SCHEMA = 2                 # 2: the board (every lane), the lane filter is applied at read
# BOARD-SMALL (engine 11-28 2:4x AM local; the admin: "our systems should be AI native and not make agents die on 12000
# rows"). Measured 11-28 07:4xZ on the hub: 70,797 rows, of them 96 open (58 todo, 18 claimed, 20 blocked) and 70,701
# closed (2,896 closed under a day ago, 40,460 1-7 days, 27,345 older); the whole board is 72 pages, 77.6 MB, 49.9 s;
# the open rows alone 4 calls, 101 rows, 1.8 s; the rows updated in 7 days 43,545, 33.6 s. This copy was the whole board
# (71,472 rows, 72.4 MB, parsed by every reader each minute) and grew ~6,500 rows a day. It now holds the open rows and
# the rows closed in the last KEEP_CLOSED_S, by done_at (44,170 rows / 43 MB on 11-28), and no longer grows with the
# board's age. A full rebuild reads exactly that (hub_window: the open rows one status a call, plus the hub's own `since`
# filter), never the whole board. The readers of closed rows, and how each one is covered (the review of 8bfbd2a8 named
# the last three):
# - inside the window: agent_table's 7-day record (its own hub read is done since 7 d 1 h), lead_clock 24 h, lead_queue
#   12 h, free_flow's judge 6 h, fleet_waste 2 h 10 min;
# - round.py counts every row made, and every row closed, since its round started, and a round can stay open past 7 days
#   (round 53 had been open 4 days on 11-28): keep_closed_s reaches back to the round's start (round.json 'started', the
#   file beside this copy) whenever the round is older than KEEP_CLOSED_S, and round.py's own hub read asks since
#   min(started, now - 7 d);
# - quick_triage reads every landed layer that has no screen yet, landed at any age: it keeps its own landed ledger
#   ('landed' in quick_triage.json, merged each pass, an entry dropped once read or given up), seeded once from the last
#   whole-board copy, so a landing row that leaves this copy stays in its queue;
# - agent_table._board_seat (NO-SELF-REVIEW's land-path half) names the seat of the row that landed a layer, which may
#   have closed weeks ago: a row this copy does not hold is read from the hub alone (/api/v2/tasks/<rid>) and cached;
# - agent_table's 30-day expertise (board_areas, EXPERTISE-FROM-BOARD: the router's EXPERTISE tier and the Map's per-area
#   numbers) keeps its own per-day record (EXPERTISE-30D, agent_table_areas.json beside this copy): a day is frozen once
#   while this copy still holds it whole (its start 6-7 days back, inside KEEP_CLOSED_S), days past 30 leave, and a day
#   no build froze is filled by one detached seed from the hub (agent_table.py --seed-areas);
# A new reader of closed rows older than 7 days covers itself one of these ways; it never widens KEEP_CLOSED_S.
KEEP_CLOSED_S = 7 * 86400
# RSI-CARD-SHORT (engine 11-28 9:5x AM local; the admin: "what 12000 rows? spam that agents read? our systems should be AI
# native and not make agents die on 120000 rows"). Measured on the live copy at 14:4xZ, read-only: 44,285 rows, 43.4 MB;
# 41,950 were closed '[D3] RSI-CARD' study cards (the phones' cards: of the 2,840 rows made in the 24 h before, 2,676 were
# such cards, one every ~32 s, and 2,731 of the 2,840 were done already), and 39,343 of them had closed over a day ago - 89 %
# of the copy. A closed RSI card now leaves the copy RSI_KEEP_S after it closed (is_rsi_card: its title starts with RSI-CARD
# after at most one [Dn] tag; a row that quotes one, '[D2] HELP verify t_...: [D3] RSI-CARD ...', is not one); every other
# row keeps the KEEP_CLOSED_S rule, and an open card stays at any age. Every reader of this copy was read for it:
# - inside a day: live_loop_feed's gain hours (the last 24 UTC hours: all younger than 24 h), live_workflows' and
#   system_graph's 'made / done in 24 h', row_follow (1 h), fleet_waste (2 h 10 min), free_flow's judge (6 h), meter (1 h)
#   and seat medians (24 h; its title belts dedupe non-RSI titles through their own key ledger), live_loop_feed's done-in-24-h
#   per agent, seat_stop and funnel_live (open rows), loop_v2 and system_map_feed (open rows), vitals' SYNTH row (not a card)
#   and study_quality (the newest 50 answered study cards: ~27 min of them at 11-28's pace; after a whole day with none
#   it reads 'nothing to share out');
# - longer: agent_table's done_7d and EXPERTISE areas, round.py's counts and room (a round can stay open for days: round 53
#   had been open 4 days on 11-28), research_feed's round_cut room, the Workflows page's study-card stage colour (RED past
#   24 h; with the cards gone it read GREY, 'never moved'), the harness's newest phone answer and lead_queue's STUCK
#   'last done ...' (its decision reads DONE_S, 12 h). They count the cards that left: the copy carries a per-hour
#   TALLY of them (doc 'rsi_tally': ~2,700 entries, ~300 KB for the 39,000 cards of 11-28), and tally_rows() turns it back
#   into one stand-in row per card with every field those readers count by - status, lane, fleet, assignee, created_by,
#   area, kind, difficulty, and the hours it was made and closed (a time inside the round's first hour reads as the
#   round's start, so round.py's `>= started` stays exact). A closed card has no claim and no retry_of on the live copy (0
#   of 41,950), so the stand-in carries none. rows(..., tally=True) adds them: that reader reads what it read before.
# Readers that need a card's own id, title or evidence past a day keep their own ledger: quick_triage (st['owed']: a done
# LZ card whose layer file lands later - 55 of 11,751 did, up to 42 h after the card closed) and research_feed's e1000
# planners (e1000_keep: an answered card's artifact, LZ -> RS -> branch; e1000_status_of: an id missing from the read is
# closed once older than the read).
# A new reader that counts closed RSI cards past a day opts into the tally; one that needs a card's own id, title or
# evidence after a day keeps its own ledger (quick_triage's landed ledger is the pattern) - it never widens RSI_KEEP_S.
RSI_KEEP_S = 86400
RSI_TITLE = re.compile(r'^\s*(?:\[D\d+\]\s*)?RSI-CARD\b')
TALLY_FIELDS = ('closed', 'created', 'status', 'lane', 'fleet', 'assignee', 'created_by', 'area', 'kind', 'difficulty')
TALLY_TITLE = '[D3] RSI-CARD (tallied: closed over a day ago - board_snapshot.tally_rows)'
CLOSED_STATUSES = ('done', 'void')
ROUND_FILE = 'round.json'  # round.py's STATE, beside SNAP_PATH (~/B4L/agents/engine/): its 'started' widens the window
_CACHE = {}                # path -> (mtime_ns, size, doc): one parse per file version in a process


def _hub():
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    from cc import Hub
    return Hub('engine')


def _iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))


def _epoch(iso):
    try:
        return calendar.timegm(time.strptime(str(iso), '%Y-%m-%dT%H:%M:%SZ'))
    except (TypeError, ValueError):
        return None


def load(path=None):
    """the snapshot document, or None when the file is missing, unreadable or of another schema. B4L_BOARD_SNAPSHOT=off
    turns the snapshot off for a process (a selftest that runs on the machine's real home); another value is a path."""
    path = path or os.environ.get('B4L_BOARD_SNAPSHOT') or SNAP_PATH
    if path == 'off':
        return None
    try:
        st = os.stat(path)
        key = (st.st_mtime_ns, st.st_size)
        hit = _CACHE.get(path)
        if hit and hit[0] == key:
            return hit[1]
        # REPLACE-SOFT (engine 11-19 15:1xZ): read the bytes and CLOSE before parsing - a 17 MB parse held the handle about a
        # second per reader, and on Windows the writer's os.replace is refused while any handle is open
        with open(path, encoding='utf-8') as f:
            raw = f.read()
        doc = json.loads(raw)
    except (OSError, ValueError):
        return None
    if not isinstance(doc, dict) or doc.get('schema') != SCHEMA or not isinstance(doc.get('rows'), list):
        return None
    _CACHE[path] = (key, doc)
    return doc


# REPLACE-RETRY (engine 11-19 13:3xZ, forge's alarm 80558): on Windows os.replace fails with WinError 5 while a reader holds
# board_snapshot.json open (agent_table, free_flow, research_feed and round read it every minute), and the refresh raised.
# The replace is retried for up to about 2 s; a reader's open lasts milliseconds.
REPLACE_TRIES = 12           # REPLACE-SOFT: about 6.5 s in all (8 tries = 2.5 s still lost to a parse or an AV scan at 15:07Z)


def _replace(tmp, path, tries=None, sleep=None):
    n = tries or REPLACE_TRIES
    for i in range(n):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            if i == n - 1:
                raise
            (sleep or time.sleep)(0.05 * (2 ** i) if i < 5 else 0.5)


def _write(doc, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.board_snapshot_', suffix='.tmp', dir=os.path.dirname(path))
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(doc, f, separators=(',', ':'))
        _replace(tmp, path)                                      # atomic: a reader sees the old file or the new one
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def closed_iso(r):
    """when a row closed, as the hub writes it ('YYYY-MM-DDTHH:MM:SSZ'): its done_at, else its updated_at (a void row often
    has no done_at: 1,603 closed rows on 11-28), else its created_at; '' when none is set"""
    return str(r.get('done_at') or r.get('updated_at') or r.get('created_at') or '')


def is_rsi_card(r):
    """RSI-CARD-SHORT: a study card - its title starts with RSI-CARD after at most one [Dn] tag"""
    return bool(RSI_TITLE.match(str(r.get('title') or '')))


def in_window(r, now, keep_s=KEEP_CLOSED_S, cut=None, rsi_keep_s=RSI_KEEP_S, rsi_cut=None):
    """BOARD-SMALL: True for every row that is not closed (an unknown status is kept, never guessed closed) and for a
    closed row that closed within keep_s of now - within rsi_keep_s for an RSI card (RSI-CARD-SHORT; None: the keep_s
    rule for every row). A closed row with no readable time stays: it is never guessed old.
    The times compare as ISO text (the hub's one format; 25x cheaper than parsing 44,000 rows a minute); `cut` is
    _iso(now - keep_s) and `rsi_cut` _iso(now - rsi_keep_s), passed in by a caller that tests many rows."""
    if str(r.get('status')) not in CLOSED_STATUSES:
        return True
    t = closed_iso(r)
    if len(t) < 19 or t[4] != '-' or t[10] != 'T':
        return True
    if t[:19] < (cut or _iso(now - keep_s))[:19]:
        return False
    if rsi_keep_s is None or rsi_keep_s >= keep_s or not is_rsi_card(r):
        return True
    return t[:19] >= (rsi_cut or _iso(now - rsi_keep_s))[:19]


def keep_window(rows, now, keep_s=KEEP_CLOSED_S, rsi_keep_s=RSI_KEEP_S):
    """the rows in_window keeps, the cuts computed once"""
    cut = _iso(now - keep_s)
    rsi_cut = None if rsi_keep_s is None else _iso(now - rsi_keep_s)
    return [r for r in rows if in_window(r, now, keep_s, cut, rsi_keep_s, rsi_cut)]


def _path(path=None):
    return path or os.environ.get('B4L_BOARD_SNAPSHOT') or SNAP_PATH


def round_start(path=None):
    """the unix time the current round started (round.json 'started', read from the folder that holds the copy at `path`,
    or B4L_ROUND_STATE), or None: no round file (a test's temp copy), an unreadable one, or the snapshot turned off"""
    path = _path(path)
    rp = os.environ.get('B4L_ROUND_STATE') or ('' if path == 'off' else
                                               os.path.join(os.path.dirname(os.path.abspath(path)), ROUND_FILE))
    try:
        with open(rp, encoding='utf-8') as f:
            st = json.load(f)
    except (OSError, ValueError):
        return None
    return _epoch(st.get('started')) if isinstance(st, dict) else None


def keep_closed_s(now, path=None):
    """BOARD-SMALL: how far back the copy at `path` keeps a closed row - KEEP_CLOSED_S, or back to the current round's start
    when that round is older (round.py counts every row made and closed since its round started)"""
    t = round_start(path)
    return KEEP_CLOSED_S if t is None else max(KEEP_CLOSED_S, now - t)


def _scalar(v):
    return v if v is None or isinstance(v, (str, int, float, bool)) else str(v)


def _utc(t):
    """an ISO time as UTC '...T..:..:..Z': a trailing Z or an explicit offset (+05:00, -03:30) is applied, a fraction of
    a second is dropped, and a naive time reads as UTC; '' when unreadable"""
    s = str(t or '').strip()
    if len(s) < 19 or s[4] != '-' or s[10] != 'T':
        return ''
    try:
        e = calendar.timegm(time.strptime(s[:19], '%Y-%m-%dT%H:%M:%S'))
    except ValueError:
        return ''
    off = re.sub(r'^[.,]\d+', '', s[19:].strip())
    if off and off != 'Z':
        m = re.match(r'^([+-])(\d\d):?(\d\d)$', off)
        if not m:
            return ''
        d = int(m.group(2)) * 3600 + int(m.group(3)) * 60
        e -= d if m.group(1) == '+' else -d
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(e))


def _bucket(t, rs=''):
    """RSI-CARD-SHORT: the tally's time for an ISO time - its UTC hour ('...T07:00:00Z'), the offset applied first,
    except a time at or after the round's start `rs` inside that start's own hour, which reads as the start itself,
    so a reader's `>= started` is exact; '' when the time is unreadable"""
    t = _utc(t)
    if not t:
        return ''
    h = t[:13] + ':00:00Z'
    rs = _utc(rs)
    if rs and t[:19] >= rs[:19] and h[:19] < rs[:19]:
        return rs[:19] + 'Z'
    return h


def tally_key(r, rs=''):
    """the tally entry a closed RSI card counts in (TALLY_FIELDS): when it closed and was made (_bucket), and the fields
    the counting readers group by"""
    return ((_bucket(closed_iso(r), rs), _bucket(r.get('created_at'), rs))
            + tuple(_scalar(r.get(k)) for k in TALLY_FIELDS[2:]))


def tally_of(rows, rs='', into=None):
    """{tally_key: cards} of `rows`, added to `into` when given"""
    out = {} if into is None else into
    for r in rows or []:
        k = tally_key(r, rs)
        out[k] = out.get(k, 0) + 1
    return out


def _tally_read(doc):
    """{tally_key: cards} from a copy's 'rsi_tally'; {} for a copy written before RSI-CARD-SHORT; a bad entry is skipped"""
    out = {}
    for e in (doc or {}).get('rsi_tally') or []:
        if isinstance(e, list) and len(e) == len(TALLY_FIELDS) + 1 and isinstance(e[-1], int) and e[-1] > 0:
            k = tuple(_scalar(v) for v in e[:-1])
            out[k] = out.get(k, 0) + e[-1]
    return out


def tally_rows(doc, statuses=None, fleet=None, lane=None):
    """RSI-CARD-SHORT: one stand-in row per closed RSI card the copy `doc` tallies (the cards that left it a day after they
    closed), filtered like rows(). A stand-in carries the fields a counting reader reads - status, lane, fleet, assignee,
    created_by, area, kind, difficulty, created_at (the hour it was made), updated_at and, when done, done_at (the hour it
    closed); no claim and no retry_of (a closed card on the live copy has neither); 'tallied': True; an id
    'rsi-tally-<entry>-<n>' that names no hub row, and TALLY_TITLE, which names no LZ, RS or SC card. [] for no tally."""
    want = set(statuses) if statuses else None
    out = []
    for i, e in enumerate((doc or {}).get('rsi_tally') or []):
        if not (isinstance(e, list) and len(e) == len(TALLY_FIELDS) + 1 and isinstance(e[-1], int)):
            continue
        f = dict(zip(TALLY_FIELDS, e[:-1]))
        if ((want and str(f['status']) not in want) or (fleet and str(f['fleet']) != fleet)
                or (lane and str(f['lane']) != lane)):
            continue
        base = {'title': TALLY_TITLE, 'status': f['status'], 'lane': f['lane'], 'fleet': f['fleet'],
                'assignee': f['assignee'], 'created_by': f['created_by'], 'area': f['area'], 'kind': f['kind'],
                'difficulty': f['difficulty'], 'created_at': f['created'] or None, 'claimed_at': None,
                'updated_at': f['closed'], 'done_at': f['closed'] if f['status'] == 'done' else None,
                'claim': None, 'retry_of': None, 'tallied': True}
        for j in range(e[-1]):
            out.append(dict(base, id='rsi-tally-%d-%d' % (i, j)))
    return out


def hub_window(hub, now=None, keep_s=KEEP_CLOSED_S, rsi_keep_s=RSI_KEEP_S, **filters):
    """BOARD-SMALL: the board as this copy holds it, read from the hub with the hub's own filters and never whole: the
    rows updated in the last keep_s (`since`, the hub's updated_at filter; done_at is never after updated_at, so it holds
    every row that closed in the window) and every open row, one status a call (an open row untouched for keep_s still
    counts). A closed row the window read carries but that closed earlier (touched since) is dropped, and so is a closed
    RSI card past rsi_keep_s (None keeps it: the whole keep_s window, which the copy's tally stands for). `filters` go to
    each read as they are (fleet, lane); a `status` filters the result (the reads themselves need every open status). One
    dict per id: an open row read twice is one row."""
    now = time.time() if now is None else now
    f = {k: v for k, v in filters.items() if v not in (None, '')}
    st = f.pop('status', None)           # the status is read here (every open one), so it is never passed twice to a read
    byid = {}
    for r in hub.all_tasks(since=_iso(now - keep_s), **f) or []:
        byid[str(r.get('id'))] = r
    for s in OPEN_STATUSES:
        for r in hub.all_tasks(status=s, **f) or []:
            byid[str(r.get('id'))] = r
    out = keep_window(byid.values(), now, keep_s, rsi_keep_s)
    return [r for r in out if st is None or str(r.get('status')) == st]


def rows_since(hub, fleet=None, lane=LANE, now=None, path=None, keep_s=None, rsi_keep_s=RSI_KEEP_S):
    """BOARD-PAGER (forge 12-03, row t_2612031546504c7207; the hub was at ~57 % of a core in site's py-spy): the copy plus
    the rows changed since it, for a reader whose copy is a little stale - a page or two, not hub_window's 7-day read
    (45,897 rows on the free lane, 46 pages at the hub's 1,000 a page). The copy already holds the window, and `_delta`
    reads every row the hub touched after the copy's newest updated_at (less OVERLAP_S), so no row the window read would
    carry goes missing. None when there is no copy, no row in it, or the delta needs more than DELTA_MAX_PAGES pages (the
    caller then does the window read). The rows are filtered like rows(): fleet, lane, and the copy's own window
    (keep_closed_s, RSI_KEEP_S)."""
    path = _path(path)
    doc = load(path)
    if not doc or not doc.get('rows'):
        return None
    now = time.time() if now is None else now
    since = max((str(r.get('updated_at') or '') for r in doc['rows']), default='')
    if not since:
        return None
    got = _delta(hub, _iso((_epoch(since) or 0) - OVERLAP_S))
    if got is None:
        return None
    byid = {str(r.get('id')): r for r in doc['rows']}
    for r in got:
        byid[str(r.get('id'))] = r
    keep_s = keep_closed_s(now, path) if keep_s is None else keep_s
    now_iso = _iso(now)
    out = [_expire(r, now_iso) for r in keep_window(byid.values(), now, keep_s, rsi_keep_s)]   # a copy row's claim may have lapsed since it was written
    if fleet:
        out = [r for r in out if str(r.get('fleet')) == fleet]
    if lane:
        out = [r for r in out if str(r.get('lane')) == lane]
    return out


def _delta(hub, since_iso):
    """the rows updated at or after since_iso, newest first; None when that takes more than DELTA_MAX_PAGES pages."""
    out, q, seen = [], 'limit=%d' % DELTA_PAGE, set()
    for _ in range(DELTA_MAX_PAGES):
        d = hub.call('/api/v2/tasks?' + q) or {}
        page = d.get('tasks') or []
        out += [r for r in page if str(r.get('updated_at') or '') >= since_iso]
        if not page or str(page[-1].get('updated_at') or '') < since_iso or not d.get('more'):
            return out
        nxt = d.get('next') or ''
        if not nxt or nxt in seen:
            return None
        seen.add(nxt)
        q = 'limit=%d&after=%s' % (DELTA_PAGE, nxt)
    return None


def _expire(r, now_iso):
    """E15 (measured 11-19 13:5xZ): the hub computes claim.expired when it answers - True on a claimed or running row
    once claim.until has passed (25 live claims had none, the 1 past one had it, 9 blocked rows with a past until had
    none). A row that has not changed since it was read keeps the answer of that read, up to FULL_EVERY_S old, so each
    write recomputes it (seat_stop's busy() reads it). The row and its claim are new dicts: the rows are shared."""
    c = r.get('claim')
    if (r.get('status') in ('claimed', 'running') and isinstance(c, dict) and c.get('until') and not c.get('expired')
            and str(c['until']) < now_iso):
        return dict(r, claim=dict(c, expired=True))
    return r


def refresh(hub=None, path=None, now=None, full=False):
    """one refresh. -> a line saying what it did. A failed hub read leaves the old file as it was (readers fall back)."""
    return refresh_doc(hub, path, now, full)[0]


def refresh_doc(hub=None, path=None, now=None, full=False):
    """refresh() -> (its line, the document it wrote). The file is written before this returns, so a caller that goes on
    to work on the doc (tools/board_pass.py) never holds the readers up; when the replace is refused (REPLACE-SOFT) the old
    file stays and the doc read is still returned. The doc's rows are shared: treat them as read-only."""
    path = _path(path)
    now = time.time() if now is None else now
    hub = hub or _hub()
    old = load(path)
    keep_s = keep_closed_s(now, path)                            # 7 d, or back to an older round's start
    need_full = (full or old is None or now - float(old.get('full_at_epoch') or 0) >= FULL_EVERY_S
                 or not old['rows'])
    kind, merged, full_at = 'full', None, now
    if not need_full:
        since = max((str(r.get('updated_at') or '') for r in old['rows']), default='')
        since = _iso((_epoch(since) or 0) - OVERLAP_S) if since else ''
        got = _delta(hub, since) if since else None
        if got is not None:
            byid = {str(r.get('id')): r for r in old['rows']}
            for r in got:
                byid[str(r.get('id'))] = r
            merged, kind, full_at = list(byid.values()), 'delta %d rows' % len(got), float(old['full_at_epoch'])
    if merged is None:
        # BOARD-SMALL: open rows + the window, never the whole board; RSI-CARD-SHORT: the old cards too, which the tally counts
        merged = hub_window(hub, now, keep_s, rsi_keep_s=None)
    now_iso = _iso(now)
    # BOARD-SMALL: a closed row leaves the copy keep_s after it closed (the first refresh on this code also trims a copy
    # written whole by the old one). RSI-CARD-SHORT: a closed RSI card leaves it RSI_KEEP_S after it closed, into the tally.
    merged = keep_window(merged, now, keep_s, rsi_keep_s=None)
    cut, rsi_cut = _iso(now - keep_s), _iso(now - RSI_KEEP_S)
    copy, gone = [], []
    for r in merged:
        (copy if in_window(r, now, keep_s, cut, RSI_KEEP_S, rsi_cut) else gone).append(r)
    rs_t = round_start(path)
    rs = _iso(rs_t) if rs_t is not None else ''
    if kind == 'full':
        tally = tally_of(gone, rs)                               # the full read holds every card of the window: counted anew
    else:
        tally = _tally_read(old)
        if 'rsi_tally' in old:                                   # a card that left on an earlier refresh is counted already;
            held = {str(r.get('id')) for r in old['rows']}       # a copy written before this code held every one of them
            gone = [r for r in gone if str(r.get('id')) in held]
        tally_of(gone, rs, tally)
    tally = {k: n for k, n in tally.items() if str(k[0])[:13] >= cut[:13]}   # an hour leaves once all of it is past keep_s
    merged = [_expire(r, now_iso) for r in copy]
    doc = {'schema': SCHEMA, 'at': _iso(now), 'at_epoch': now, 'full_at_epoch': full_at,
           'keep_closed_s': keep_s, 'rsi_keep_s': RSI_KEEP_S, 'rsi_round': rs, 'rsi_tallied': sum(tally.values()),
           'rsi_tally': [list(k) + [n] for k, n in sorted(tally.items(), key=lambda kv: (str(kv[0][0]), str(kv[0][1])))],
           'n': len(merged), 'rows': merged}
    try:
        _write(doc, path)
    except PermissionError as e:
        # REPLACE-SOFT (forge's alarm 80607, 15:07Z, after REPLACE-RETRY): the replace was refused for all its tries. The old
        # file stays (readers use it; it is at most one refresh older) and the next tick tries again - never a traceback.
        # E15: the doc is still returned - tools/board_pass.py's steps run on the board this refresh read.
        return 'board_snapshot: %s, %d rows NOT written (the replace was refused: %s); the old file stays' % (
            kind, len(merged), str(e)[:80]), doc
    return 'board_snapshot: %s, %d rows' % (kind, len(merged)), doc


def rows(statuses=None, fleet=None, lane=LANE, max_age_s=MAX_AGE_S, fallback=None, hub=None, path=None, now=None, stats=None,
         tally=False):
    """the board's rows from the snapshot, filtered by status (a tuple), fleet and lane (default the free lane; lane=None is
    every lane). A snapshot older than max_age_s (or none) runs `fallback()` (the reader's old hub read, whose rows are
    returned as they are), else a hub read filtered the same way. `stats` (a dict) gets 'source': 'snapshot' or 'hub'.
    tally=True (RSI-CARD-SHORT): a reader that counts closed RSI cards past a day also gets the tally's stand-in rows
    (tally_rows), and the no-fallback hub read keeps the old cards of the window."""
    now = time.time() if now is None else now
    doc = load(path)
    age = None if doc is None else now - float(doc.get('at_epoch') or 0)
    if age is not None and -MAX_FUTURE_S <= age <= max_age_s:   # a stamp far in the future is not fresh
        if stats is not None:
            stats['source'] = 'snapshot'
            stats['at_epoch'] = float(doc.get('at_epoch') or 0)     # PHONE-FILL: a reader adds what it posted after this
        out = doc['rows']
        if tally:
            out = out + tally_rows(doc, statuses, fleet, lane)
        if statuses:
            want = set(statuses)
            out = [r for r in out if str(r.get('status')) in want]
        if fleet:
            out = [r for r in out if str(r.get('fleet')) == fleet]
        if lane:
            out = [r for r in out if str(r.get('lane')) == lane]
        return out
    if doc is not None and max_age_s < age <= HARD_AGE_S and max_age_s >= MAX_AGE_S:
        try:                                                        # stale but young: the copy plus a delta, never a full read
            got = rows_since(hub or _hub(), fleet=fleet, lane=lane, now=now, path=path,
                             rsi_keep_s=None if tally else RSI_KEEP_S)
        except (Exception, SystemExit):                             # noqa: BLE001
            got = None
        if got is not None:
            if stats is not None:
                stats['source'] = 'snapshot+delta'
                stats['at_epoch'] = now                              # the delta is as of now
            if tally:
                got = got + tally_rows(doc, statuses, fleet, lane)
            if statuses:
                want = set(statuses)
                got = [r for r in got if str(r.get('status')) in want]
            return got
    if stats is not None:
        stats['source'] = 'hub'
    if fallback is not None:
        return fallback()
    hub = hub or _hub()
    # BOARD-SMALL: the hub read answers what the copy would - the open rows, and the closed ones of the copy's window
    # (keep_closed_s, the hub's `since`) - never every closed row the board ever held (68,811 done rows on 11-28)
    keep_s = keep_closed_s(now, path)
    rk = None if tally else RSI_KEEP_S
    if not statuses:
        return hub_window(hub, now, keep_s, rk, lane=lane, fleet=fleet)
    got = []
    for s in statuses:
        if s in CLOSED_STATUSES:
            got += keep_window(hub.all_tasks(lane=lane, status=s, fleet=fleet, since=_iso(now - keep_s)), now, keep_s, rk)
        else:
            got += hub.all_tasks(lane=lane, status=s, fleet=fleet)
    return got


def status_line(path=None, now=None):
    now = time.time() if now is None else now
    doc = load(path)
    if doc is None:
        return 'board_snapshot: none'
    keep = doc.get('keep_closed_s')
    rsi = ('; RSI cards closed in %g d, %d older ones tallied in %d entries' % (
        round(doc['rsi_keep_s'] / 86400.0, 1), int(doc.get('rsi_tallied') or 0), len(doc.get('rsi_tally') or []))
        if doc.get('rsi_keep_s') else '')
    try:                                                       # PHONE-GAIN-FEED: what the phones were given this hour
        import gain_cards
        gain, own = gain_cards.totals(now)
    except Exception:                                          # noqa: BLE001 - the tally line never breaks the status
        gain, own = 0, 0
    mix = '\nphone cards in the last hour: gain cards %d, self-check cards %d' % (gain, own) if gain or own else ''
    return 'board_snapshot: %d rows (%s%s), read %ds ago, last full read %dm ago' % (
        doc['n'], 'open + closed in %g d' % round(keep / 86400.0, 1) if keep else 'the whole board', rsi,
        now - doc['at_epoch'], (now - doc['full_at_epoch']) / 60) + mix


def main(argv):
    cmd = argv[0] if argv else 'status'
    if cmd == 'refresh':
        print(refresh(full='--full' in argv))
        return 0
    if cmd == 'status':
        print(status_line())
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
