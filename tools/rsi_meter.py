#!/usr/bin/env python3
"""rsi_meter.py - THE RSI LOOP AS ONE METER: ideas -> hunts -> fresh reads -> ships, and who waits (fable, 2026-11-12).

The admin, 11-12: "our RSI endless loop ... research/study/improvement/implant ... in healthy way that we could live this
loop in automated mode". Every stage already leaves a record; nothing joined them, so a stage that stopped was found by a
person reading five files (11-12: three fresh-confirmed candidates sat parked 9 hours on a git refusal nobody saw).

Read-only on every source, stdlib only, no ssh, no hub and no model call. A pure core (meter()) and a thin main.

  explore   orchestrator.log 'supply:' lines: study cards queued to the fleet (research_feed) and what the harvest made of
            the answers (ARM = a hunt arm, CARDS = new study cards, METHOD = a source note); arms waiting for a hunt round;
            the phones' layers count as output. The lead study's posted cards do NOT count (RSI-SCORE, 11-28): a card
            written is not a gain, and counting it turned a paused loop GREEN while nothing was read.
  hunt      autopilot_state.json 'recorded': hunt rounds the box finished
  gate      scoreboard.json: rows whose hunt passed its holdout, and their fresh-account reads (CONFIRMED or not)
  implant   ship_ledger rows: live ships (V<n>) with their time, and ships queued for the bot's daily restart (RSI-STALL)
  waiting   fresh-CONFIRMED rows that are not live and not failed, with the autoship stage they stand at and for how long.
            A row that never started and whose store key was shipped after its fresh read is history
            (autoship_adapters.stale_reason) and is left out; a row that started stays until it is live or failed, so a
            ship the bot never confirmed stays in sight. A row queued for the bot's restart waits until 2 h past its load
            slot (RSI-STALL). This is the list a healthy loop keeps short.
  stalls    a stage with no output for longer than its limit (STALL_H), and any waiting row older than WAIT_H

    python tools/rsi_meter.py                 the meter as plain lines
    python tools/rsi_meter.py --json          the same as JSON (for the live page)
    python tools/rsi_meter.py --hours 6       another window (default 24)
    python tools/rsi_meter.py --selftest
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time

HOME = os.path.expanduser('~')
ENGINE = os.path.join(HOME, 'B4L', 'agents', 'engine')
# hours a stage may show no output before the meter calls it stalled. Set from the loop's own pace of 11-12 (cards answered
# every cycle, a hunt round every 1-2 h, 6 fresh reads and 5 ships in the day); loosen one only with a measured reason.
STALL_H = {'explore': 3, 'hunt': 6, 'gate': 12, 'implant': 36}
WAIT_H = 6            # a fresh-confirmed row older than this with no ship is named as a stall (a live-fan check is exempt while it runs)
FAN_RUN_H = 24        # the weekly live-fan check takes 12-20 h on the box
LABEL = re.compile(r'^([A-Z]+?)(\d+m)?(SWPW|SWP|T|W)?$')
WIDTH = {'T': 'tight', 'W': 'wide', 'SWP': 'sweep', 'SWPW': 'sweep wide'}
# RSI-LOOP-OUTPUT (engine 11-15): off GitHub (gh_down.gh_off, 11-14) the orchestrator, the box autopilot and its fresh reads
# stopped; the loop that still runs is tools/loop_v2.py on this laptop, and it writes only its own loop2.log. The meter read
# none of it, so it said 'explore: no output for 55.4 h' while the loop had written 14 ideas and posted 11 cards in
# the last 24 h. Its lines count here: cards written and posted (explore), stage-2 batches judged (hunt), holdout reads (gate).
LOOP2 = os.environ.get('B4L_LOOP2_HOME') or os.path.join(HOME, 'engine_loop', 'loop2')
L2_POSTED = re.compile(r'\d+ of \d+ (?:layer|research) cards queued.*?\((\d+) of \d+ card\(s\) posted')
# RSI-METER-NOW (engine 11-16, row t_261116142542e83da1): the orchestrator log stopped on 11-14 when GitHub went off, so
# 'explore 0 study cards queued' and 'seats 13 of 81' were two-day-old numbers read as today's. A reading older than this
# is stale: explore then reads the board's open RSI-CARD rows and the stage-2 loop's output, and seats read agent_table.json.
STALE_H = 6
TABLE = os.path.join(ENGINE, 'agent_table.json')
CARD_MARK = 'RSI-CARD'
L2_IDEA = re.compile(r'research branch .+: round \d+ card RS\d+|research RS\d+: (\d+) methods -> layer cards')
L2_JUDGED = re.compile(r'stage 2 (b\d+) \S+: (?:BEATS|no) \(better \d+ / worse \d+')
# HOLDOUT-DRY-8D (engine 12-10, row t_261210154710b8518d): since RECENT-GATE, loop_v2.hold_read writes the holdout verdict
# as 'RECENT <bid> <arm>: ... new deaths N: RECENT PASS|RECENT FAIL' (a LAYERS-READ pass adds ' - LAYERS-READ'); the old
# words alone counted 0 reads and 0 passes while 6 RECENT reads ran 12-08..12-10 (1 PASS joined the trunk 12-08 18:47Z).
# The send line ('its RECENT read ... decides') and 'the arm's run gave no rows' are not reads.
L2_HOLD = re.compile(r'(holdout held for|HOLDOUT FAILED:) |new deaths \d+: RECENT (PASS|FAIL)\b')
# EXPLORE-LEAD-STUDY RETIRED (RSI-SCORE, 11-28, row t_261128191254f5ec30; the rsi-real-loop brief section 5). The lead
# study's posted cards were added here as explore output on 11-28 (RSI-STALL) because the trading card feed is paused:
# a card written counted as progress. The RSI study measured what that does - 6,651 cards posted since 11-25, none of the
# answers read, and the meter showed GREEN while the newest layer was 38 h old. The evaluator counts a read answer or a
# landed fix, never a card; so the lead study is no longer an explore source here at all.
# IMPLANT-QUEUED + QUEUED-RESTART-WAIT: autoship ends a sweep at queued_restart and the bot loads it at its daily 06:30Z
# restart (autoship.restart_slot). The meter counted only live ships, so V79/V80/V81, queued 21:59Z, 23:30Z and 02:06Z,
# read 'Ships: no output for 119.4 h' plus two 'waiting ... at queued_restart' stalls until the 06:30Z load, where all
# three went live. A queued ship is implant output; a queued row waits, never stalls, until RESTART_LATE_H past its slot
# (vitals SHIP_STALL_H: a load 2 h late is a stall), and then the stall names the restart it missed.
RESTART_LATE_H = 2.0
QUEUED = 'queued_restart'   # autoship.QUEUED_STAGE (pinned in the selftest)


_TS_RE = re.compile(r'(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)(?::(\d\d)(?:\.\d+)?)?(?:Z|([+-])(\d{2}):?(\d{2}))?')


def ts(s):
    """a UTC time from the forms our records use ('2026-11-12T17:23Z', '...T17:23:05Z', '...T17:23:05+02:00', unix seconds), else None.
    The whole string must match: a stamp with trailing garbage is not a stamp we wrote, so it answers None like any other
    unreadable line (never a prefix parse that reads the wrong hour)."""
    if isinstance(s, bool):
        return None
    if isinstance(s, (int, float)):
        try:
            return dt.datetime.fromtimestamp(s, dt.timezone.utc)
        except (OverflowError, ValueError, OSError):   # NaN/inf/a huge epoch is no time at all (AUDIT-FIX 23, vega 12-09)
            return None
    m = _TS_RE.fullmatch(str(s or '').strip())
    if not m:
        return None
    try:
        base = dt.datetime(*[int(x or 0) for x in m.groups()[:6]], tzinfo=dt.timezone.utc)
    except ValueError:      # the digits fit but the calendar does not (2026-02-30, 25:61): no time at all, never a raise
        return None
    sign, oh, om = m.group(7), m.group(8), m.group(9)
    if sign:                # an explicit offset is honoured: 20:00+02:00 is 18:00Z, never 20:00Z
        delta = dt.timedelta(hours=int(oh), minutes=int(om))
        base = base - delta if sign == '+' else base + delta
    return base


def _line_ts(ln):
    """the line's own time: the first whitespace token that parses as a stamp ('<iso> ...' in every log we write);
    None when the line carries no readable stamp. A leading marker token ('SUPPLY 2026-...') no longer hides the stamp."""
    toks = str(ln).split()
    for tok in toks[:2]:
        t = ts(tok)
        if t is not None:
            return t
    return None


def newest_line_at(lines):
    """the newest time the log itself carries, or None: the log's own words say when it last spoke (RSI-METER-NOW)"""
    best = None
    for ln in lines or []:
        t = _line_ts(ln)
        if t and (best is None or t > best):
            best = t
    return best


def gh_off():
    """GitHub is off (gh_down.gh_off, since 11-14): the same switch live_loop_feed._rsi_gh_off reads (RSI-METER-NOW)"""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import gh_down
        return bool(gh_down.gh_off())
    except Exception:                                   # noqa: BLE001 - no switch readable: judge on the log's age alone
        return False


def task_pages(hub, q, stop=None, flags=None, **kw):
    """BOARD-PAGES-SWEEP (atlas 11-18, row t_261118211514f8c956): the hub answers at most 1,000 rows a call whatever
    the limit - follow the 'next' cursor until 'more' is false (engine's todo_rows way, f03656c9); flags['complete']
    says whether the walk saw every page. Same helper as tools/agent_table.py."""
    rows, seen, base = [], set(), q        # the hub reads only the FIRST after=: rebuild from the base, never pile
    while True:
        d = hub.call('/api/v2/tasks?' + q, **kw)
        if not isinstance(d, dict) or ('tasks' not in d and 'more' not in d):
            # AUDIT-FIX 25 (vega 12-09): a missing response is not a complete empty page - a real final
            # page still carries its (empty) tasks list, only an unread one has nothing to say
            if flags is not None:
                flags['complete'] = False
            break
        page = d.get('tasks') or []
        rows += page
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
        q = base + '&after=%s' % nxt
    if flags is not None and 'complete' not in flags:
        flags['complete'] = True
    return rows


def _utc(now):
    """AUDIT-FIX 10: an aware `now` in another zone is the same moment in UTC (a page stamp ends in a literal Z); a naive one is
    stamped as UTC already, as every caller of this file passes it - aware either way, so the result compares and
    subtracts safely everywhere (AUDIT-FIX 1/11, vega 12-09: naive stayed naive, a mislabeled comparison waiting)"""
    if now is None:
        return None
    if now.tzinfo is None:
        return now.replace(tzinfo=dt.timezone.utc)
    return now.astimezone(dt.timezone.utc)


def board_cards(hub=None, now=None):
    """{'queued', 'at'}: the open RSI-CARD rows on the hub's board (todo + claimed), or None when the hub cannot be read.
    Since RSI-METER-NOW this is explore's live supply once the orchestrator log is stale, so the page never shows 0 while
    the board holds cards. The read is SHORT (tries=1, timeout=6): this runs inside the live page's 25 s RSI stage, so a
    slow hub must cost two bounds, never the 90 s cc.Hub's default three tries x 15 s would."""
    try:
        if hub is None:
            sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
            import cc
            hub = cc.Hub('engine')
        n = 0
        flags = {}
        for status in ('todo', 'claimed'):
            for t in task_pages(hub, 'status=%s&limit=500' % status, flags=flags, tries=1, timeout=6):   # BOARD-PAGES-SWEEP: every page
                n += 1 if CARD_MARK in str(t.get('title') or '') else 0
        if not flags.get('complete'):
            # AUDIT-FIX 24 (vega 12-09): a walk the hub cut short is not a count - the log reading stands instead
            print('rsi_meter: the board walk was incomplete: the queued count keeps its log reading', file=sys.stderr)
            return None
        at = (_utc(now) or dt.datetime.now(dt.timezone.utc)).strftime('%Y-%m-%dT%H:%MZ')
        return {'queued': n, 'at': at}
    except Exception as e:                              # noqa: BLE001 - the meter stands without the board, and says why
        print('rsi_meter: the board could not be read (%s): the queued count keeps its log reading' % str(e)[:120], file=sys.stderr)
        return None


def board_delivery(hub=None, now=None, hours=1.0):
    """SEATS-BY-DELIVERY (row t_261122134745b91235, atlas 11-22): how many SEATS landed an answer in the last hour,
    and how many cards are left open - the fleet's OUTPUT, because round 32 read 'seats 4 of 8 working' with the
    phone lane delivering nothing for three days.

    -> {'delivered': int, 'answers': int, 'open': int, 'seats': [...], 'at': iso} or None when the hub cannot be
    read: an unreadable board is 'unknown' on the page, never a 0 that calls a live fleet dead (ask 3).

    The hub's row LIST carries no evidence array (only get_task does), so from a list read an answer is a row that
    reached `done` inside the window, counted by its assignee: 3 answers by 2 seats is delivered 2. The open count
    is the same RSI-CARD rows board_cards counts, so the two numbers on the line come from one board read each.
    The windowed `done` walk stops at the first page entirely older than the window (the hub answers newest first);
    if the pages ever come unsorted the number is a lower bound, and flags['complete'] is kept in the dict."""
    try:
        if hub is None:
            sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
            import cc
            hub = cc.Hub('engine')
        now = _utc(now) or dt.datetime.now(dt.timezone.utc)
        cut = now.timestamp() - 3600.0 * float(hours)
        flags = {}

        def past_window(page):
            times = [ts(str(r.get('updated_at') or '')) for r in page]
            times = [t.timestamp() for t in times if t]
            return bool(times) and max(times) < cut

        seats, answers = set(), 0
        for r in task_pages(hub, 'status=done&limit=500', stop=past_window, flags=flags, tries=1, timeout=6):
            t = ts(str(r.get('updated_at') or ''))
            if not t or t.timestamp() < cut:
                continue
            answers += 1
            who = str(r.get('assignee') or '').strip().lower()
            if who:
                seats.add(who)
        open_ = 0
        for status in ('todo', 'claimed'):
            for r in task_pages(hub, 'status=%s&limit=500' % status, flags=flags, tries=1, timeout=6):
                open_ += 1 if CARD_MARK in str(r.get('title') or '') else 0
        return {'delivered': len(seats), 'answers': answers, 'open': open_, 'seats': sorted(seats),
                'complete': bool(flags.get('complete')), 'at': now.strftime('%Y-%m-%dT%H:%MZ')}
    except Exception as e:                              # noqa: BLE001 - the meter stands without the board, and says why
        print('rsi_meter: the delivery read could not be made (%s): the seats line says unknown, not zero'
              % str(e)[:120], file=sys.stderr)
        return None


def table_seats(table):
    """(working, of) from agent_table.json: alive 'working', and every seat that is up (RSI-METER-NOW: the orchestrator
    state file stopped 11-14, the table is rewritten every few minutes by the routing job)"""
    ags = [a for a in (table.get('agents') or []) if isinstance(a, dict)]
    return sum(1 for a in ags if a.get('alive') == 'working'), sum(1 for a in ags if a.get('up') is True)


def clip(s, n):
    """s at most n characters, cut at a word and ended with '…' (11-13: a hard cut showed 'blind: every ar)' on the page)"""
    s = str(s or '')
    return s if len(s) <= n else s[:n - 1].rsplit(' ', 1)[0].rstrip(' ,;:(') + '…'


def plain(coin):
    """'ADA9mT' -> 'ADA 9m tight' (the admin reads the page: a coin, its window and what it is, never a bare tag)"""
    m = LABEL.match(str(coin or ''))
    if not m:
        return str(coin)
    return ' '.join(x for x in (m.group(1), m.group(2), WIDTH.get(m.group(3))) if x)


def knob_words(knobs):
    out = []
    for k, v in sorted((knobs or {}).items()):
        k = k.replace('B4L_', '').lower()
        if k == 'cfg_scale':
            try:
                out += ['%s x%s' % (a, b) for a, b in sorted(json.loads(v).items())]
                continue
            except (ValueError, AttributeError):
                pass
        out.append('%s %s' % (k, v))
    return ', '.join(out)


def supply(log_lines, since):
    """(cards queued, {harvest kind: count}, last time the harvest made an ARM or CARDS) from the orchestrator log"""
    queued, kinds, last = 0, {}, None
    for ln in log_lines:
        if ' supply: research_' not in ln:
            continue
        t = _line_ts(ln)
        if not t:
            continue
        if 'research_feed:' in ln:
            m = re.search(r'research_feed: (\d+) queued', ln)
            if m and t >= since:
                queued += int(m.group(1))
            continue
        m = re.search(r'research_harvest: ([A-Z]+)\b', ln)
        if not m:
            continue
        kind = m.group(1)
        if kind == 'CARDS':
            k = re.search(r': (\d+) kept', ln)
            n = int(k.group(1)) if k else 0
            if not n:
                continue
        else:
            n = 1
        if kind in ('ARM', 'CARDS') and (last is None or t > last):
            last = t
        if t >= since:
            kinds[kind] = kinds.get(kind, 0) + n
    return queued, kinds, last


def loop2(log_lines, since):
    """RSI-LOOP-OUTPUT: the stage-2 loop's own record. {'ideas', 'posted', 'rounds', 'held', 'holdout_reads', 'last': {stage: t}}
    ideas = research cards written + research answers turned into layer cards; posted = cards put on the board; rounds = batches
    judged (one per batch id); a holdout read is a gate read, 'holdout held' a pass"""
    out = {'ideas': 0, 'posted': 0, 'rounds': 0, 'held': 0, 'holdout_reads': 0, 'last': {}}
    bids = set()

    def seen(k, t):
        prev = out['last'].get(k)          # a stored stamp of 0 (epoch) is kept, never treated as missing
        out['last'][k] = t if prev is None or t > prev else prev

    for ln in log_lines:
        t = _line_ts(ln)
        if not t:
            continue
        m = L2_POSTED.search(ln)
        if m:
            if int(m.group(1)):
                seen('explore', t)
                out['posted'] += int(m.group(1)) if t >= since else 0
            continue
        if L2_IDEA.search(ln):
            seen('explore', t)
            out['ideas'] += 1 if t >= since else 0
            continue
        m = L2_JUDGED.search(ln)
        if m:
            seen('hunt', t)
            if t >= since:
                bids.add(m.group(1))
            continue
        m = L2_HOLD.search(ln)
        if m:
            seen('gate', t)
            if t >= since:
                out['holdout_reads'] += 1
                out['held'] += m.group(1) == 'holdout held for' or m.group(2) == 'PASS'
    out['rounds'] = len(bids)
    return out


def latest(*xs):
    return max([x for x in xs if x], default=None)


# GPU-LOOP-OUTPUT (fable 11-15, row W42): the hunts now run on the laptop's card (tools/gpu_coin_loop.py) and their finds
# are judged by its own gate. The meter read neither: 'hunt' counted only the box autopilot's rounds and the stage-2 loop's
# batches, so a card that hunted all day read as 'hunt: no output'. A hunt is a tag's turn that left finds in the hall
# (one per tag and time); a gate read is a reading the gate's tools wrote (coin_hunt's home: <TAG>.hold.json, <TAG>.fresh.json).
GPU_HALL = os.path.join(ENGINE, 'gpu_coin_loop_hall.json')
GPU_STATE = os.path.join(ENGINE, 'gpu_coin_loop_state.json')   # RSI-METER-LAPTOP: its last_hunt_at is set only by a real hunt


def _last_hunt(path):
    """HUNT-HEARTBEAT (capella's review H1): the GPU loop's last REAL hunt (state['last_hunt_at'], set only when the card
    hunted or a timeboxed hunt saved its work), never the state file's mtime, which every turn writes - a failed or
    CPU-lane turn included. None when the key is missing."""
    v = load(path, {}).get('last_hunt_at')
    if isinstance(v, bool):                  # a JSON true is not a unix time (bool is an int subclass)
        return None
    if not isinstance(v, (int, float)):
        return None
    try:
        f = float(v)
    except (OverflowError, ValueError):       # a huge integer stamp is no hunt time either (AUDIT-FIX 7, vega 12-09)
        return None
    return f if ts(f) is not None else None   # AUDIT-FIX 28: ts applies the consumer's own datetime bound


def _mtime(path):
    try:
        return os.path.getmtime(path)
    except OSError:
        return None
GATE_HOME = os.path.expanduser(os.environ.get('B4L_COIN_HUNT_HOME', '~/engine_loop/coin_hunt'))


def gpu_loop(hall, readings, since, alive=None):
    import datetime as _dt
    """{'hunts', 'reads', 'last': {'hunt', 'gate'}} from the hall ({tag: [{'at'}]}) and the gate readings' times.
    RSI-METER-LAPTOP (engine 11-16 10:1xZ, measured): a hunt adds to the hall only when it beats the tag's top 20, so the
    laptop's card hunted all morning (timeboxed ENA1mT_C 09:06Z) while the live page said 'Hunts: no output for 7.0 h'.
    `alive` is the GPU loop's state file time, written at every turn: the loop's last turn is the hunt stage's last sign."""
    turns = {(tag, r.get('at')) for tag, rows in (hall or {}).items() if isinstance(rows, list)
             for r in rows if isinstance(r, dict) and ts(r.get('at'))}
    ht = [ts(at) for _tag, at in turns]
    rt = [t for t in (ts(x) for x in readings or []) if t]
    return {'hunts': sum(1 for t in ht if t >= since), 'reads': sum(1 for t in rt if t >= since),
            'last': {'hunt': max(ht + ([_dt.datetime.fromtimestamp(alive, _dt.timezone.utc)] if alive is not None else []), default=None), 'gate': max(rt, default=None)}}


def gate_readings(home=None):
    """the times (unix seconds) of the gate's reading files that hold a reading; a send still out is not a read.
    RSI-METER-LAPTOP: the laptop's GPU gate writes its readings into the engine folder (ADA1mSWP.fresh.json 07:09Z), not the
    box's coin_hunt home, so the page said 'Fresh reads: no output for 16.1 h'; with no home given both folders are read."""
    out = []
    for h in ([home] if home is not None else [GATE_HOME, ENGINE]):
        try:
            names = os.listdir(h)
        except OSError:
            continue
        for n in names:
            field = 'holdout' if n.endswith('.hold.json') else 'fresh' if n.endswith('.fresh.json') else None
            p = os.path.join(h, n)
            if field and (load(p, {}).get(field) or {}).get('n') is not None:
                mt = _mtime(p)               # AUDIT-FIX 19 (vega 12-09): the gate writes concurrently; a file that vanished since listdir is skipped, never a crash
                if mt is not None:
                    out.append(mt)
    return out


def gate_fresh(home=None):
    """the gate's fresh READINGS as verdicts: [{'coin': tag, 'at': datetime, 'confirmed': bool}] from each <TAG>.fresh.json
    a read wrote (pass or not). LIVE-TRUTH-4: the fresh count read only the scoreboard, which is written on a PASS, so a day
    of reads that did not pass (10 confirmed of 40 on 11-16) showed 'Fresh reads 0 of 0 confirmed'."""
    out = []
    for h in ([home] if home is not None else [GATE_HOME, ENGINE]):
        try:
            names = os.listdir(h)
        except OSError:
            continue
        for n in names:
            if not n.endswith('.fresh.json'):
                continue
            p = os.path.join(h, n)
            f = load(p, {}).get('fresh') or {}
            if f.get('n') is None:
                continue
            mt = _mtime(p)
            if mt is not None and (mt != mt or mt < 0 or mt > 4102444800):   # NaN, negative, or past 2100: unusable as a stamp
                mt = None
            t = ts(f.get('at'))
            if t is None and mt is not None:
                t = dt.datetime.fromtimestamp(mt, dt.timezone.utc)
            if t is None:
                continue                        # no stamp readable at all: not a reading, never a 1970 timestamp
            out.append({'coin': n[:-len('.fresh.json')], 'at': t,
                        'confirmed': str(f.get('verdict') or '').upper().startswith('CONFIRMED')})
    return out


def shipped_keys(ledger_rows):
    """{(coin, knobs as sorted json)} and {coin: newest ship time} from the ship ledger"""
    keys, newest = set(), {}
    for r in ledger_rows:
        t = ts(r.get('ts'))
        keys.add((r.get('coin'), json.dumps(r.get('knobs') or {}, sort_keys=True)))
        if t and (r.get('coin') not in newest or t > newest[r['coin']]):
            newest[r['coin']] = t
    return keys, newest


def is_live(row, keys, shipped):
    if row.get('live') or str(row.get('sent') or '').startswith('V') or str(row.get('bot') or '').startswith('LIVE'):
        return True
    if (row.get('coin'), json.dumps(row.get('knobs') or {}, sort_keys=True)) in keys:
        return True
    return row.get('knobs') is not None and (shipped.get(row.get('coin')) or {}).get('knobs') == row.get('knobs')


def confirmed_better(row):
    f = row.get('fresh')
    if not isinstance(f, dict):              # AUDIT-FIX 4 (vega 12-09): a truthy non-mapping fresh is not a verdict dict
        return False
    try:
        return f.get('verdict') == 'CONFIRMED' and f['better'] > f['worse'] and f['median'][-1] > f['median'][0]
    except (KeyError, TypeError, IndexError):
        return False


def meter(src, now, hours=24):
    """src: log (lines), autopilot (dict), scoreboard (rows), autoship (dict), box (dict), ledger (rows), shipped (dict),
    arms / pending ({asset: {arm: ..}}), orch (dict). Returns the meter as a dict; nothing is read or written here."""
    since = now - dt.timedelta(hours=hours)
    age = lambda t: None if t is None else round((now - t).total_seconds() / 3600, 1)
    l2 = loop2(src.get('loop2') or [], since)
    queued, kinds, last_idea = supply(src.get('log') or [], since)
    # RSI-METER-NOW: the orchestrator log is the source of explore and seats only while it is speaking; off GitHub it
    # stopped on 11-14. Stale (or gh_off) -> explore counts the board's open cards and the stage-2 loop's output, seats the
    # agent table. Both carry the source and its age, so a two-day-old reading can never look like today's.
    log_at = newest_line_at(src.get('log') or [])
    board = src.get('board') or {}
    table = src.get('table') or {}
    stale = bool(src.get('gh_off')) or log_at is None or (age(log_at) or 0) > STALE_H
    explore_src = {'from': 'orchestrator log', 'at': log_at, 'hours': age(log_at)}
    harvest_src = {'from': 'harvest', 'at': last_idea, 'hours': age(last_idea)}
    if stale:
        if board.get('queued') is not None:
            queued = int(board['queued'])
            explore_src = {'from': 'board', 'at': ts(board.get('at')), 'hours': age(ts(board.get('at')))}
        kinds = {'IDEAS': l2['ideas'], 'CARDS': l2['posted']}
        harvest_src = {'from': 'stage-2 loop', 'at': l2['last'].get('explore'), 'hours': age(l2['last'].get('explore'))}
    # METER-ISO (engine 11-16 16:2xZ): the sources' 'at' were datetime objects, and the live feed's json.dumps failed on
    # them ('Object of type datetime is not JSON serializable'): the page stopped at 16:10Z. The meter's output is JSON.
    for _s in (explore_src, harvest_src):
        if isinstance(_s.get('at'), (dt.datetime, dt.date)):
            _s['at'] = _s['at'].strftime('%Y-%m-%dT%H:%M:%SZ')
    rec = [(h, ts(t)) for h, t in (src.get('autopilot') or {}).get('recorded', {}).items()]
    rec = [(h, t) for h, t in rec if t]
    hunts = [h for h, t in rec if t >= since]
    rec_at = dict(rec)
    rows = src.get('scoreboard') or []
    keys, newest_ship = shipped_keys(src.get('ledger') or [])
    holdout = [r for r in rows if rec_at.get(str(r.get('candidate') or '').replace('auto: ', ''), since - dt.timedelta(1)) >= since]
    fresh = [r for r in rows if (ts((r.get('fresh') or {}).get('at')) or since - dt.timedelta(1)) >= since]
    # LIVE-TRUTH-4: the gate's own fresh reading files count beside the scoreboard (a read that did not pass is never a
    # scoreboard row). One read is one: a scoreboard row and a gate file of the same tag and time are the same read.
    seen_fresh = {(str(r.get('coin') or ''), ts((r.get('fresh') or {}).get('at'))) for r in fresh}
    gate_fr = [g for g in (src.get('gpu') or {}).get('fresh') or []
               if isinstance(g.get('at'), dt.datetime) and g['at'] >= since
               and (str(g.get('coin') or ''), g['at']) not in seen_fresh]
    fresh_reads = len(fresh) + len(gate_fr)
    fresh_confirmed = sum(1 for r in fresh if confirmed_better(r)) + sum(1 for g in gate_fr if g.get('confirmed'))
    ships = [r for r in (src.get('ledger') or []) if (ts(r.get('ts')) or since - dt.timedelta(1)) >= since]
    waiting = []
    for r in rows:
        k = '%s|%s' % (r.get('coin'), r.get('candidate'))
        st = (src.get('autoship') or {}).get(k) or {}
        at = ts((r.get('fresh') or {}).get('at'))
        if not confirmed_better(r) or r.get('failed') or st.get('stage') in ('failed', 'shipped') or is_live(r, keys, src.get('shipped') or {}):
            continue
        started = st.get('stage') in ('prereg', 'fan_started', 'read', 'mark', 'leader')
        if not started and (r.get('stale') or (at and newest_ship.get(r.get('coin')) and newest_ship[r['coin']] > at)):
            continue                                       # a later ship of this coin's store key overtook the read: the row is history
        f = r['fresh']
        b = (src.get('box') or {}).get(k) or {}
        fan_h = age(ts(b.get('started'))) if b.get('state') == 'running' else None
        stage = st.get('stage') or 'not started'
        w = {'row': k, 'what': plain(r.get('coin')),
             'fresh': '%s -> %s (%s better / %s worse)' % (f['median'][0], f['median'][1], f['better'], f['worse']),
             'hours': age(at), 'stage': stage, 'why': clip(' '.join(str(st.get('why') or '').split()), 140)}
        # UNSEEN-CANDLE-WAIT: a read that can only wait for new candle days is a wait, never a stall (it is named as one)
        candle_wait = stage == 'unseen_sent' and 'waits for new candle days' in w['why']
        # QUEUED-RESTART-WAIT: a ship queued for the bot's daily restart waits for its load slot; 2 h past it, unloaded, stalls
        slot = restart_slot(st.get('queued')) if stage == QUEUED else None
        restart_wait = slot is not None and now <= slot + dt.timedelta(hours=RESTART_LATE_H)
        if slot is not None:
            w['why'] = (('loads at the bot\'s %s restart' if restart_wait else 'not loaded at the bot\'s %s restart')
                        % slot.strftime('%m-%d %H:%MZ')) + ('; ' + w['why'] if w['why'] else '')
        w['stall'] = bool(w['hours'] is not None and w['hours'] > WAIT_H and not candle_wait and not restart_wait
                          and not (stage == 'fan_started' and fan_h is not None and fan_h <= FAN_RUN_H))
        waiting.append(w)
    waiting.sort(key=lambda w: -(w['hours'] or 0))
    gp = gpu_loop((src.get('gpu') or {}).get('hall'), (src.get('gpu') or {}).get('readings'), since, (src.get('gpu') or {}).get('alive'))
    # EXPLORE-FROM-PHONES (engine 11-20, the admin read 'Study cards: no output 10.2 h' while the phones closed 221 cards):
    # the laptop loop v2 is off (no CPU research on the laptop); explore's output is the newest layer the text lander
    # landed from the phones' answers (layers_at), beside the older sources
    layers_at = ts(src.get('layers_at')) if src.get('layers_at') is not None else None
    _h_at = harvest_src.get('at')
    _h_at = _h_at if isinstance(_h_at, dt.datetime) else ts(_h_at)
    if layers_at and (_h_at is None or layers_at > _h_at):
        harvest_src = {'from': 'the text lander (the phones answers landed as layers)',
                       'at': layers_at.strftime('%Y-%m-%dT%H:%M:%SZ'), 'hours': age(layers_at)}
    # RSI-SCORE: the lead study is no longer an explore source (a card written is not a read answer); the harvest source
    # keeps naming the trading path (the harvest, the stage-2 loop or the text lander) that the page dates its stage by.
    # IMPLANT-QUEUED: the ships autoship queued for the bot's daily restart, oldest first, with the slot each loads at
    in_queue = sorted(({'row': k, 'what': plain(k.split('|')[0]), 'queued': ts(st.get('queued')), 'loads': restart_slot(st.get('queued'))}
                     for k, st in (src.get('autoship') or {}).items()
                     if isinstance(st, dict) and st.get('stage') == QUEUED and ts(st.get('queued'))), key=lambda q: q['queued'])
    last = {'explore': latest(last_idea, l2['last'].get('explore'), layers_at),
            'hunt': latest(max([t for _, t in rec], default=None), l2['last'].get('hunt'), gp['last']['hunt']),
            'gate': latest(max([t for t in (ts((r.get('fresh') or {}).get('at')) for r in rows) if t], default=None), l2['last'].get('gate'),
                           gp['last']['gate']),
            'implant': latest(max(newest_ship.values(), default=None), max([q['queued'] for q in in_queue], default=None))}
    # RESEARCH-FUNNEL (opencode1, 11-13; engine 71866): the research writer YIELDS while arms wait for a hunt round - that
    # is the funnel working, not a stall. writer_yield in research_feed_state.json says it: {asked, at, day, kept, share},
    # kept 0 and share 0.0. Measured 11-13 08:4xZ: the meter printed 'explore: no output for 11.7 h (limit 3 h)' while the
    # harvest had made 86 cards in 24 h and 168 arms waited - a braked writer read as a broken one.
    # EXPLORE-UNBRAKE (engine 11-13, row t_261113194432ca4e1b): a share alone is not a brake. The SAME rule the feed's
    # writer decision uses decides here (research_feed.yield_brake): the yield holds only while the arms queue is at or above
    # the level it was written at and the record is younger than one round cycle. Measured 11-13 19:00Z: a yield written
    # 01:44Z at 168 arms still hid a 22.1 h explore stall at 1 arm waiting - a stale brake read as working.
    feed = src.get('feed') or {}
    wy = feed.get('writer_yield') or {}
    arms_waiting = sum(len(v) for v in (src.get('pending') or {}).values())
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        import research_feed as RF
        still, brake_why = RF.yield_brake(feed, arms_waiting, now.timestamp())
    except Exception as e:                       # noqa: BLE001 - the meter's own read never dies on the feed's module
        still, brake_why = False, 'the yield rule could not be read (%s)' % type(e).__name__
    try:
        yielded = bool(wy) and int(wy.get('kept') or 0) == 0 and float(wy.get('share') or 0) <= 0
    except (TypeError, ValueError):
        yielded = False
    braked = yielded and still
    stalls = ['%s: no output for %s h (limit %s h)' % (s, age(t) if t else 'ever', STALL_H[s])
              for s, t in last.items() if (t is None or age(t) > STALL_H[s]) and not (s == 'explore' and braked)]
    stalls += ['waiting %s h at %s: %s%s' % (w['hours'], w['stage'], w['what'], (' (%s)' % clip(w['why'], 70)) if w['why'] else '')
               for w in waiting if w['stall']]
    orch = src.get('orch') or {}
    orch_at = ts(orch.get('at'))
    if (table.get('agents') and (stale or orch_at is None or (age(orch_at) or 0) > STALE_H)):
        working, seats = table_seats(table)
        seats_at, seats_from = table.get('at'), 'agent table'
    else:
        working = sum(int(v or 0) for v in (orch.get('working') or {}).values())
        seats = sum(int(v or 0) for v in (orch.get('seats') or {}).values())
        seats_at, seats_from = orch.get('at'), 'orchestrator'
    return {'at': now.strftime('%Y-%m-%dT%H:%MZ'), 'hours': hours,
            'explore': {'cards_queued': queued, 'harvest': kinds,
                        'source': explore_src, 'harvest_source': harvest_src,
                        'arms_waiting': arms_waiting,
                        'arms_next_round': sum(len(v) for v in (src.get('arms') or {}).values()),
                        'braked': ({'at': str(wy.get('at') or ''), 'arms': arms_waiting,
                                    'share': wy.get('share'), 'kept': wy.get('kept'), 'why': brake_why} if braked else None),
                        'yield': (dict(wy, why=brake_why, retired=True) if wy else {'retired': True, 'why': 'writer retired 11-14 (research_harvest); stage 2 yield in loop ledger'}),
                        'loop2': {'ideas': l2['ideas'], 'posted': l2['posted']}},
            'hunt': {'finished': len(hunts) + l2['rounds'] + gp['hunts'], 'loop2_rounds': l2['rounds'], 'gpu_hunts': gp['hunts']},
            'gate': {'holdout_passed': len(holdout) + l2['held'], 'loop2_holdout_reads': l2['holdout_reads'], 'fresh_reads': fresh_reads, 'fresh_confirmed': fresh_confirmed,
                     'gpu_gate_reads': gp['reads']},
            'implant': {'ships': len(ships), 'what': ['%s %s' % (r.get('vn'), plain(r.get('coin'))) for r in ships],
                        'queued': [{'what': q['what'], 'queued': _iso(q['queued']), 'loads': _iso(q['loads'])} for q in in_queue]},
            'waiting': waiting, 'last_h': {s: age(t) for s, t in last.items()}, 'stalls': stalls,
            'seats': {'working': working, 'of': seats, 'at': seats_at, 'from': seats_from, 'hours': age(ts(seats_at)),
                      # SEATS-BY-DELIVERY: output beside the state word; None read stays 'unknown', never 0
                      'delivered_1h': (src.get('delivery') or {}).get('delivered'),
                      'answers_1h': (src.get('delivery') or {}).get('answers'),
                      'cards_left_open': (src.get('delivery') or {}).get('open'),
                      'delivery_seats': (src.get('delivery') or {}).get('seats') or [],
                      'delivery_unknown': not src.get('delivery'),
                      'delivery_at': (src.get('delivery') or {}).get('at')},
            'funnel': src.get('funnel'), 'forward': src.get('forward')}


def _iso(t):
    """METER-ISO: a datetime as the meter's JSON writes it, None as None"""
    return t.strftime('%Y-%m-%dT%H:%M:%SZ') if isinstance(t, dt.datetime) else t


def _old(hours):
    """', X h old' for a reading past STALE_H: a stale number is never printed as today's (RSI-METER-NOW)"""
    return '' if hours is None or hours <= STALE_H else ', %s h old' % hours


def _load_slot(v):
    """one 'MM-DD HH:MMZ' restart slot for a queued ship; a missing or unreadable load prints '?', never 'Z'"""
    if isinstance(v, dt.datetime):
        return v.strftime('%m-%d %H:%MZ')
    if isinstance(v, bool) or isinstance(v, (int, float)):   # negatives/NaN/a bare epoch are not slots either
        return '?'
    t = ts(v)                                # AUDIT-FIX 12/22 (vega 12-09): ''/garbage are no slot, not a bare 'Z'
    return t.strftime('%m-%d %H:%MZ') if t else '?'


def lines(m):
    e, g = m['explore'], m['gate']
    h = ', '.join('%s %s' % (v, k) for k, v in sorted(e['harvest'].items())) or 'nothing'
    es, hs = e.get('source') or {}, e.get('harvest_source') or {}
    # RSI-SCORE: the harvest source's own words (the harvest, the stage-2 loop or the text lander) name what made the cards;
    # the lead study's posted cards are never named as progress (a card written is not a read answer)
    made = 'the %s made %s' % (re.sub(r'^the ', '', hs.get('from') or 'harvest'), h)
    q = (m['implant'].get('queued') or [])
    slots = sorted({_load_slot(x.get('loads')) for x in q})
    out = ['RSI METER %s, last %s h' % (m['at'], m['hours']),
           'explore  %d study cards queued%s; %s; %d arms wait for a hunt round (%d in the next rounds)'
           % (e['cards_queued'], ' on the board' if es.get('from') == 'board' else '',
              made, e['arms_waiting'], e['arms_next_round'])
           + ('; the stage-2 loop wrote %d ideas and posted %d cards' % (e['loop2']['ideas'], e['loop2']['posted']) if 'loop2' in e else '')
           + _old(es.get('hours')),
           'hunt     %d hunt rounds finished%s%s' % (m['hunt']['finished'], ' (%d stage-2 batches judged on this laptop)'
                                                      % m['hunt']['loop2_rounds'] if m['hunt'].get('loop2_rounds') else '',
                                                      ' (%d hunts with finds on the card)' % m['hunt']['gpu_hunts'] if m['hunt'].get('gpu_hunts') else ''),
           'gate     %d passed the holdout; %d fresh-account reads, %d confirmed%s%s' % (
               g['holdout_passed'], g['fresh_reads'], g['fresh_confirmed'],
               '; %d readings of the card\'s finalists' % g['gpu_gate_reads'] if g.get('gpu_gate_reads') else '',
               # HOLDOUT-DRY-8D: the stage-2 holdout reads beside the passes, so '0 passed' never reads as 'no gate ran'
               '; %d stage-2 holdout reads' % g['loop2_holdout_reads'] if g.get('loop2_holdout_reads') else ''),
           'implant  %d ships%s%s' % (m['implant']['ships'], (': ' + '; '.join(m['implant']['what'])) if m['implant']['what'] else '',
                                      # IMPLANT-QUEUED: the ships waiting for the bot's daily restart, with their load slot
                                      ("; %d queued for the bot's restart (loads %s): %s" % (len(q), ', '.join(slots),
                                                                                           ', '.join(x['what'] for x in q)))
                                      if q else ''),
           'seats    %s of %s working (%s %s), %s%s%s' % (m['seats']['working'], m['seats']['of'],
                                                          m['seats'].get('from') or 'orchestrator', m['seats']['at'],
                                                          ('unknown whether any seat delivered a card in the last hour'
                                                           if m['seats'].get('delivery_unknown')
                                                           else '%d delivered a card in the last hour'
                                                                % (m['seats'].get('delivered_1h') or 0)),
                                                          ('' if m['seats'].get('delivery_unknown')
                                                           else ' (%s left open)' % (m['seats'].get('cards_left_open') or 0)),
                                                          _old(m['seats'].get('hours'))),
           'forward  %s' % ((m.get('forward') or {}).get('line') or 'ships holding forward: not read'),
           'funnel   %s%s' % ((m.get('funnel') or {}).get('line') or 'research funnel: not read',
                              (' · RED: ' + ', '.join((m.get('funnel') or {}).get('stale') or []))
                              if (m.get('funnel') or {}).get('stale') else ''),
           # FUNNEL-LIVE (forge 11-21): the path's own line, prefixed 'funnel' so round.py's round_facts picks it up
           # with the day line and round_<n>_end.md prints both without a change to round.py
           'funnel-path %s' % ((m.get('funnel') or {}).get('path') or 'the path: not read'),
           'waiting  %d fresh-confirmed, not live:' % len(m['waiting'])]
    if e.get('braked'):
        # RESEARCH-FUNNEL (engine 71866): a writer that yields while arms wait is named as such, never as a stall
        share, last_idea = e['braked'].get('share'), m['last_h'].get('explore')
        out.insert(2, 'explore  braked: %d arms wait (the writer yielded at %s, share %s); last idea %s h ago'
                      % (e['braked']['arms'], e['braked']['at'] or '-', '-' if share is None else share,
                         '-' if last_idea is None else last_idea))
    out += ['  %5s h  %-12s %s; fresh %s%s' % (w['hours'], w['stage'], w['what'], w['fresh'], ('; ' + clip(w['why'], 90)) if w['why'] else '')
            for w in m['waiting']]
    out.append('stalls   %d' % len(m['stalls']))
    out += ['  ! ' + s for s in m['stalls']]
    return out


def load(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def newest_layer_at(folder=None):
    """EXPLORE-FROM-PHONES: when the newest layer under studies/layers/fleet was written (ISO), or None"""
    folder = folder or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'studies', 'layers', 'fleet')
    try:
        m = max((e.stat().st_mtime for e in os.scandir(folder) if e.name.endswith('.py')), default=None)
    except OSError:
        return None
    return dt.datetime.fromtimestamp(m, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ') if m is not None else None


def restart_slot(at):
    """QUEUED-RESTART-WAIT: the bot's first daily restart after a queue time, as a datetime, or None. The rule is
    autoship.restart_slot's (one copy: the time the ship log gives the load); this only parses the forms our records use."""
    t = ts(at)
    if t is None:
        return None
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:                        # called per queued row: the path is never grown by a call
            sys.path.insert(0, here)
        import autoship
        return ts(autoship.restart_slot(t.strftime('%Y-%m-%dT%H:%M:%SZ')))
    except Exception:                                   # noqa: BLE001 - no slot readable: the row is judged as before
        return None


def _guarded(label, fn, default):
    """one read of a live source never takes the meter down: run it, and on any failure say so on stderr and answer the default"""
    try:
        return fn()
    except Exception as e:                          # noqa: BLE001 - the meter stands without any one source
        print('rsi_meter: %s could not be read (%s)' % (label, str(e)[:120]), file=sys.stderr)
        return default


# LOOP2-TAIL (HOLDOUT-DRY-8D, engine 12-10, measured): loop2.log wrote 11,014 lines (1.73 MB) in the 24 h to 15:59Z, so a
# 6,000-line tail reached back only to 02:09Z (13.8 h) and every loop2 count of the 'last 24 h' meter (ideas, cards, judged
# batches, holdout reads) was cut by ~45 %. The stage-2 log is read by its byte cap alone (8 MB, ~4.6 days at that rate).
L2_TAIL_LINES = None


def _read_tail(path, limit=6000, _bytes=8 * 1024 * 1024):
    """the last `limit` lines of a log, reading only its tail bytes (AUDIT-FIX 21, vega 12-09): an append-only
    log grows without bound, and the meter needs its newest lines, not its whole memory"""
    with open(path, 'rb') as f:
        f.seek(0, os.SEEK_END)
        size = f.tell()
        f.seek(max(0, size - _bytes))
        raw = f.read()
    out = raw.decode('utf-8', 'replace').splitlines(keepends=True)
    if size > _bytes and out:
        out = out[1:]                        # the seek cut the first line mid-way: it is not a line
    return out[-limit:] if limit else out


def real_sources():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    funnel = funnel_start()                                  # FUNNEL-BOUND: it reads while the rest is read
    try:
        import ship_ledger
        ledger_rows = list(ship_ledger.load())
    except Exception as e:                                    # the meter still stands without the ledger: it says so
        ledger_rows = []
        print('rsi_meter: the ship ledger could not be read (%s): ships and overtaken rows are not counted' % str(e)[:120], file=sys.stderr)
    try:
        log = _read_tail(os.path.join(ENGINE, 'orchestrator.log'))
    except OSError:
        log = []
    j = lambda name, d: load(os.path.join(ENGINE, name), d)
    rows = j('scoreboard.json', [])
    try:
        import autoship_adapters
        rows = [dict(r, stale=autoship_adapters.stale_reason(r)) for r in rows]
    except Exception as e:
        print('rsi_meter: the stale check could not run (%s): old rows may show as waiting' % str(e)[:120], file=sys.stderr)
    try:
        l2 = _read_tail(os.path.join(LOOP2, 'loop2.log'), limit=L2_TAIL_LINES)
    except OSError:
        l2 = []
    return {'log': log, 'loop2': l2, 'layers_at': newest_layer_at(),
            'autopilot': j('autopilot_state.json', {}), 'scoreboard': rows,
            'autoship': j('autoship_state.json', {}), 'box': j('autoship_box.json', {}), 'ledger': ledger_rows,
            'shipped': j('shipped.json', {}), 'arms': j('research_arms.json', {}), 'pending': j('research_arms_pending.json', {}),
            'feed': j('research_feed_state.json', {}),          # RESEARCH-FUNNEL: writer_yield (the brake) is read here
            'gpu': {'hall': load(GPU_HALL, {}), 'readings': gate_readings(), 'fresh': gate_fresh(), 'alive': _last_hunt(GPU_STATE)},
            # RSI-METER-NOW: gh_off and the orchestrator log's age decide whether explore/seats read the live sources; the
            # board and the agent table are those sources. Each is guarded: one failing read never takes the meter down.
            'gh_off': _guarded('gh_off', gh_off, False), 'board': _guarded('board', board_cards, None),
            'delivery': _guarded('delivery', board_delivery, None), 'table': _guarded('agent table', lambda: load(TABLE, {}), {}),
            'orch': j('orchestrator_state.json', {}), 'forward': _forward(now=None), 'funnel': funnel_wait(*funnel)}


# FUNNEL-AGE (forge 11-21, row t_261121021722c5f826, from engine's RSI grill): a stage's number is a measurement only
# while its source is fresh. Measured 11-14..11-21: the line read "cards 0" for a week because the GitHub pipeline that
# wrote the cards' source died on 11-14 - a dead source and an empty stage printed the same "0", so the round's own
# number could not say which had happened. So every stage now carries the age of the file it was read from, and a stage
# whose source is older than its limit prints STALE(<age>) instead of a number, and the meter exits non-zero.
# PASS-LIMITS (engine 11-22 18:1xZ, measured on the scoreboard's fresh reads over 7 days: 22 reads, gap median 0.1 h,
# p90 15.5 h, max 67.9 h): a pass is a burst event, so a 1-h limit read STALE nearly all day; 16 h (the p90) marks a stall.
FUNNEL_LIMIT_S = {'cards': 3600, 'ideas': 3600, 'arms': 3600, 'hunt': 16 * 3600, 'fresh': 16 * 3600,
                  'shipped': 168 * 3600}   # SHIPS-SOURCE: a ship is not hourly; superleader's ships_weekly limit
# which file each stage is read from (research_funnel's own constants; arms is two files, so the older one governs)
FUNNEL_SOURCE = {'cards': 'STATE', 'ideas': 'STATE', 'arms': 'ARMS+PENDING', 'hunt': 'SCORE', 'fresh': 'SCORE',
                 'shipped': 'SHIPS'}


def _dur(seconds):
    """an age in the meter's own words: 41 s, 12 min, 3.0 h, 4.2 d"""
    if seconds is None:
        return 'no source'
    if seconds < 120:
        return '%d s' % seconds
    if seconds < 7200:
        return '%d min' % (seconds / 60.0)
    if seconds < 172800:
        return '%.1f h' % (seconds / 3600.0)
    return '%.1f d' % (seconds / 86400.0)


def funnel_stages(d, ages, now=None):
    """FUNNEL-AGE: one row per stage - {stage, value, age_s, limit_s, red}. Pure: `ages` is the age in seconds of the
    file the stage was read from (None = the file is missing). No age at all is red: a stage nobody wrote has not been
    measured, and must never print as a 0."""
    out = []
    # FUNNEL-RETIRE (engine 11-22 18:0xZ, measured): cards, ideas kept and arms are read from research_harvest_state.json
    # (8.4 d old) and research_arms*.json (9.1 d old), written only by the GitHub-era research path that died 11-14; they
    # printed STALE every round, forever, on the line every seat reads. The live path line (FUNNEL-LIVE: board, screens,
    # stage 2, judged, reads) carries those stages from live sources; the dead ones are no longer printed.
    for stage, value, key in (('hunt passes', d.get('hunt_passes'), 'hunt'),
                              ('fresh passes', d.get('fresh_passes'), 'fresh'),
                              ('shipped', d.get('shipped'), 'shipped')):
        age = (ages or {}).get(key)
        limit = FUNNEL_LIMIT_S.get(key, 3600)
        out.append({'stage': stage, 'value': value, 'age_s': age, 'limit_s': limit,
                    'red': age is None or age > limit})
    return out


def _funnel(now=None, ages=None):
    """RESEARCH-FUNNEL (11-13) + FUNNEL-AGE (11-21): today's one line from tools/research_funnel.py, read-only, with the
    age of each stage's source. A tool it cannot load says so."""
    import contextlib
    import datetime as _dt
    import io as _io
    now = now or _dt.datetime.now(_dt.timezone.utc)
    try:
        import research_funnel as RF
        buf = _io.StringIO()
        with contextlib.redirect_stdout(buf):
            d = RF.line_for(now.strftime('%Y-%m-%d'), as_json=True)
    except Exception as e:       # noqa: BLE001 - the meter never fails on one of its lines
        # AUDIT-FIX 14/18/20 (vega 12-09): keep the success shape (line/path/stages/stale) and read stale -
        # a dead funnel pipeline is a RED exit, never a healthy zero beside a missing path cell
        return {'line': 'not readable (%s: %s)' % (type(e).__name__, str(e)[:80]),
                'path': 'not readable (%s: %s)' % (type(e).__name__, str(e)[:80]),
                'stages': [], 'stale': ['funnel']}
    if ages is None:             # the real ages: every stage from the file research_funnel itself reads
        ages = {}
        paths = {k: getattr(RF, v, None) for k, v in FUNNEL_SOURCE.items() if '+' not in v}
        for k, p in paths.items():
            try:
                ages[k] = max(0.0, now.timestamp() - os.path.getmtime(p))
            except (OSError, TypeError):
                ages[k] = None
        arms_age = None          # arms is research_arms.json + research_arms_pending.json: the older one governs
        try:
            arms_age = max(0.0, now.timestamp() - os.path.getmtime(RF.ARMS))
        except (OSError, TypeError, AttributeError):
            arms_age = None
        try:
            pending_age = max(0.0, now.timestamp() - os.path.getmtime(RF.PENDING))
        except (OSError, TypeError, AttributeError):
            pending_age = None
        if arms_age is None:
            ages['arms'] = pending_age
        elif pending_age is None:
            ages['arms'] = arms_age          # the arms file was read; an unreadable pending file must not void it
        else:
            ages['arms'] = max(arms_age, pending_age)
    stages = funnel_stages(d, ages, now)
    stale = [s['stage'] for s in stages if s['red']]
    # FUNNEL-LIVE (forge 11-21, row t_261121033809cec7ec): the path the fleet actually walks - the board, the quick
    # triage, the 5-coin screens, loop2's queue, its judged-arms ledger and the reads - appended to the SAME line, so the
    # meter and round_<n>_end.md (round.py takes every line starting with 'funnel') cannot disagree. A read failure is
    # one cell saying so; it never fails the meter.
    try:
        import funnel_live as FL
        path_stages = FL.stages(FL.default_src())
        path_cells = FL.path_line(path_stages, _dur)
    except Exception as e:                                   # noqa: BLE001 - one line never takes the meter down
        path_stages, path_cells = [], 'not readable (%s: %s)' % (type(e).__name__, str(e)[:80])
    return {'line': funnel_line(d, stages, judge()['line']), 'path': path_cells,
            'stages': list(stages) + list(path_stages),
            'stale': stale + [s['stage'] for s in path_stages if s['red']]}


# FUNNEL-BOUND (RSI-STALL, engine 11-28, measured): the live page builds this meter in a detached child capped at 90 s
# (live_loop_feed.rsi_run), and a build past the cap writes nothing, so the page keeps the last good file. The funnel line
# reads ~10,000 screen files (funnel_live._screens) and stats ~43,000 layer files (research_funnel.layer_path): 4.3 s on a
# warm disk, 38.1 s in a detached probe at 07:55Z while the page round ran, and past the cap in the page's own children
# (07:42:01Z and 07:51:25Z each died at ~90 s with 2 s of CPU and no write). Between 05:54Z and 07:45Z one build landed
# in 1.85 h, so the HUD kept 05:54Z's 'Ships: no output for 119.4 h' and two queued_restart stalls after the 06:30Z
# restart put V79/V80/V81 live. The funnel now reads in its own process, started first and joined last, at most
# FUNNEL_BOUND_S from its start; past it the process is stopped and the line says it was not read in time. The rest of
# the meter (the stages, the waits and the stalls) always lands.
FUNNEL_BOUND_S = 60


def funnel_start(argv=None):
    """FUNNEL-BOUND: start the funnel line in its own process -> (Popen or None, its start time, the reason it did not
    start). `argv` is a test's stand-in for the funnel child."""
    t = time.time()
    try:
        p = subprocess.Popen(argv if argv is not None else [sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), '--funnel-json'],
                             stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                             creationflags=0x08000000 if os.name == 'nt' else 0)      # no console window
        return p, t, ''
    except Exception as e:                                   # noqa: BLE001 - the meter stands without its funnel line
        return None, t, '%s: %s' % (type(e).__name__, str(e)[:80])


# FUNNEL-ORPHAN (engine 12-08 01:0xZ, measured): the parent that would stop this child at FUNNEL_BOUND_S is itself killed at
# its own 90 s cap (live_loop_feed.rsi_run) when the laptop is loaded, and a killed parent never reaches funnel_wait's kill:
# 10 funnel children were found running with no parent, 5 to 55 min old, each stat'ing ~43,000 layer files - disk load that
# helped stall the laptop's hooks for 8 min. The child now bounds itself: it exits FUNNEL_SELF_EXIT_S after its own start,
# whoever its parent is (a daemon timer, so a child that finishes first exits normally).
FUNNEL_SELF_EXIT_S = FUNNEL_BOUND_S + 15


def funnel_self_bound(timer=None, exit_fn=None):
    """FUNNEL-ORPHAN: arm the child's own exit at FUNNEL_SELF_EXIT_S -> the armed timer (a test passes its stand-ins)"""
    import threading
    t = (timer or threading.Timer)(FUNNEL_SELF_EXIT_S, exit_fn or (lambda: os._exit(3)))
    t.daemon = True
    t.start()
    return t


def funnel_wait(p, started, why='', bound=None):
    """FUNNEL-BOUND: the funnel child's answer (its last stdout line, the JSON of _funnel()), waited for at most `bound`
    seconds from its start; past it the child is stopped (by its own handle) and the line says so. Never raises."""
    bound = FUNNEL_BOUND_S if bound is None else bound
    unread = lambda w: {'line': 'not read (%s)' % w, 'path': 'not read (%s)' % w, 'stages': [], 'stale': []}
    if p is None:
        return unread('the funnel did not start: %s' % why)
    try:
        out, _ = p.communicate(timeout=max(0.0, bound - (time.time() - started)))
    except subprocess.TimeoutExpired:
        p.kill()
        late, _ = p.communicate()
        # AUDIT-FIX 7: a child that had already printed its whole answer before the bound is not thrown away with it
        try:
            return json.loads(late.decode('utf-8', 'replace').strip().splitlines()[-1])
        except (ValueError, IndexError, AttributeError):
            return unread('no answer in %d s' % bound)
    except Exception as e:                                   # noqa: BLE001
        return unread('%s: %s' % (type(e).__name__, str(e)[:80]))
    try:
        return json.loads(out.decode('utf-8', 'replace').strip().splitlines()[-1])
    except (ValueError, IndexError):
        return unread('the funnel child gave no answer (exit %s)' % p.returncode)


def funnel_line(d, stages, judge_line):
    """FUNNEL-AGE: the one line the rounds print, with a stage whose source is past its limit marked STALE(<age>) — it
    never contributes a number. Pure, so the plants can drive it without a disk."""
    mark = {s['stage']: s for s in stages}

    def num(v):
        return '?' if v is None else v

    def one(stage, text):
        s = mark.get(stage)
        if s is None:
            return text                                       # this stage has no age record: not RED by absence
        return '%s STALE(%s)' % (stage, _dur(s['age_s'])) if s['red'] else text

    return ('%s, %s, %s · %s'                         # FUNNEL-RETIRE: cards / ideas / arms read the live path line
            % (one('hunt passes', 'hunt passes %s' % num(d.get('hunt_passes'))),
               one('fresh passes', 'fresh passes %s' % num(d.get('fresh_passes'))),
               one('shipped', 'shipped %s' % num(d.get('shipped'))), judge_line))


# METER-JUDGE (forge 11-20, round 10's grill, row t_261120080230fd649f): the card funnel's own JUDGE in the same line as the
# count. Measured at round 10's end (07:09:49Z): the funnel read "cards 0" for hours while 600+ written answers waited to be
# judged, because the [TEXT] lander was paused by its owner AND CPU-OFF-gated - an empty funnel and a dead judge printed the
# same line, so the round's own number could not say which had happened. Read-only, and every failure says so.
JUDGE_JOB = 'text_layer_land'
JOBS_STATUS = os.path.join(HOME, 'B4L_CommandCenter', 'site_jobs_status.json')
JOBS_LOG = os.path.join(HOME, 'B4L_CommandCenter', 'site_jobs_logs', JUDGE_JOB + '.log')


def judge(status_path=None, log_path=None, now=None):
    """The card judge's liveness as one word and one reason: {'state': ok|work|off|dark|stale|?, 'line': 'judge: ...'}.

    `dark` is the shape that cost round 10: the job is enabled and its last pass exited ok, yet every pass is a no-op
    because the CPU-OFF switch is on, and only the job's own last log line tells that apart from real work.
    """
    now = now or dt.datetime.now(dt.timezone.utc)
    status_path = status_path or JOBS_STATUS
    log_path = log_path or JOBS_LOG
    try:
        st = (json.load(open(status_path, encoding='utf-8')).get('jobs') or {}).get(JUDGE_JOB) or {}
    except Exception as e:                                   # noqa: BLE001 - no status file is its own answer
        return {'state': '?', 'line': 'judge: not readable (%s)' % type(e).__name__}
    try:
        lines = [l for l in open(log_path, encoding='utf-8', errors='replace').read().strip().splitlines() if l.strip()]
        last = lines[-1] if lines else ''
    except Exception:                                        # noqa: BLE001 - a missing log is not a failed read
        last = ''
    if st.get('enabled') is False:      # AUDIT-FIX 5/16/17 (vega 12-09): paused reads off whatever its stuck last line says; dark is for an enabled job
        return {'state': 'off', 'line': 'judge: paused by its owner%s'
                % (' (%s)' % str(st['why_paused'])[:60] if st.get('why_paused') else '')}
    if 'CPU-OFF' in last:
        return {'state': 'dark', 'line': 'judge: DARK, every pass is a no-op (CPU-OFF: %s)' % last.split('CPU-OFF')[-1].strip()[:60]}
    if st.get('running'):
        return {'state': 'work', 'line': 'judge: working (a pass started %s)' % (st.get('last_start') or '?')}
    at = st.get('last_end') or st.get('last_start')
    ago = None
    if at:
        try:
            ago = (now - dt.datetime.strptime(at, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=dt.timezone.utc)).total_seconds()
        except Exception:                                    # noqa: BLE001 - an unreadable stamp only loses the age
            ago = None
    every = st.get('every_s') or 300
    if ago is not None and ago <= max(2 * every, 600):
        return {'state': 'ok', 'line': 'judge: ok, last pass %d s ago (%s)' % (round(ago), st.get('last_result') or '?')}
    return {'state': 'stale', 'line': 'judge: STALE, last pass %s'
            % ('%d min ago (%s)' % (round(ago / 60.0), st.get('last_result') or '?') if ago is not None else 'never recorded')}


def _forward(now=None):
    """the forward read's own meter (FORWARD-WEEKLY, RSI-H3b): 'ships holding forward: k of n (m too young, s skipped)'.
    Read only: forward_week.meter is pure and the journal is ship_forward's own file. A failure here never fails the
    meter: the line simply says it could not be read."""
    if now is None:
        now = dt.datetime.now(dt.timezone.utc)
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import forward_week
        return forward_week.meter(forward_week.SF.load_specs(), forward_week._journal(), now)
    except Exception as e:                                    # noqa: BLE001 - the meter stands without it, and says why
        return {'n': 0, 'k': 0, 'too_young': 0, 'skipped': 0, 'decayed': 0,
                'line': 'ships holding forward: not read (%s)' % str(e)[:80]}


def selftest():
    now = dt.datetime(2026, 11, 12, 23, 0, tzinfo=dt.timezone.utc)
    fresh = lambda at, med=(500.0, 600.0), verdict='CONFIRMED', bw=(24, 0): {'at': at, 'median': list(med), 'better': bw[0], 'worse': bw[1], 'verdict': verdict}
    rows = [
        {'coin': 'ADA9mT', 'candidate': 'auto: ap_ADA9mT_RS1_11121306', 'knobs': {'B4L_WT_N1': '140'}, 'fresh': fresh('2026-11-12T14:26Z', (582.88, 647.43))},
        {'coin': 'ENA9mT', 'candidate': 'auto: ap_ENA9mT_RS2_11121357', 'knobs': {'B4L_WT_SRC': 'close'}, 'fresh': fresh('2026-11-12T15:13Z')},
        {'coin': 'XRP6mW', 'candidate': 'auto: ap_XRP6mW_TOP_11041511', 'knobs': {'B4L_TP_SCALE': '0.9'}, 'fresh': fresh('2026-11-04T20:50Z')},
        {'coin': 'ENA9mSWP', 'candidate': 'sweep: sp3_hi', 'knobs': {'B4L_CFG_SCALE': '{"sp3_hi": 1.25}'}, 'bot': 'fund tag, live', 'fresh': fresh('2026-11-11T15:06Z')},
        {'coin': 'DOGE1mSWPW', 'candidate': 'sweep: sp3', 'knobs': {'B4L_CFG_SCALE': '{"sp3_hi": 1.25}'}, 'fresh': fresh('2026-11-12T20:00Z', verdict='NOT CONFIRMED')},
        {'coin': 'NEAR1mW', 'candidate': 'auto: ap_NEAR1mW_RS3_11121042', 'knobs': {'B4L_TP_SCALE': '0.5'}, 'fresh': fresh('2026-11-12T17:23Z')},
        {'coin': 'NEAR9mT', 'candidate': 'auto: ap_NEAR9mT_OLD', 'knobs': {'B4L_WT_N1': '9'}, 'sent': 'V59 12:00Z 11-12', 'fresh': fresh('2026-11-12T06:15Z')},
        {'coin': 'XRP', 'candidate': 'auto: ap_XRP_OLD', 'knobs': {'B4L_WT_SIG': '8'}, 'stale': 'stale: wt_xrp_3m was shipped', 'fresh': fresh('2026-11-02T21:31Z')},
        {'coin': 'DOGE9mT', 'candidate': 'auto: ap_DOGE9mT_MARK', 'knobs': {'B4L_WT_N1': '30'}, 'stale': 'stale: its own ship', 'fresh': fresh('2026-11-12T18:00Z')},
    ]
    src = {
        'log': ['2026-11-12T20:00:00Z supply: research_feed: 3 queued, 0 used up (repeats)\n',
                '2026-11-12T20:10:00Z supply: research_harvest: CARDS SI1 -> master_builds/research_cards.json: 2 kept (a, b)\n',
                '2026-11-12T20:20:00Z supply: research_harvest: CARDS SI2 -> master_builds/research_cards.json: 0 kept (-); refused x: missing reader\n',
                '2026-11-12T21:00:00Z supply: research_harvest: METHOD SI3 -> master_builds/RESEARCH_SOURCES.md: - SI3\n',
                '2026-11-12T21:30:00Z supply: research_harvest: ARM SI4 -> RS_4_1\n',
                '2026-11-10T21:30:00Z supply: research_feed: 9 queued\n',                     # before the window
                '2026-11-12T22:00:00Z working {} of {}\n'],
        'autopilot': {'recorded': {'ap_ADA9mT_RS1_11121306': '2026-11-12T14:00Z', 'ap_ENA9mT_RS2_11121357': '2026-11-12T15:00Z',
                                   'ap_NEAR9mW_N_1': '2026-11-12T22:00Z', 'ap_XRP6mW_TOP_11041511': '2026-11-04T19:00Z'}},
        'scoreboard': rows,
        'autoship': {'ADA9mT|auto: ap_ADA9mT_RS1_11121306': {'stage': 'leader', 'why': 'this checkout cannot fast-forward'},
                     'ENA9mT|auto: ap_ENA9mT_RS2_11121357': {'stage': 'fan_started'},
                     'NEAR1mW|auto: ap_NEAR1mW_RS3_11121042': {'stage': 'failed'},
                     'DOGE9mT|auto: ap_DOGE9mT_MARK': {'stage': 'leader', 'why': 'mark stopped 25 times'}},
        'box': {'ENA9mT|auto: ap_ENA9mT_RS2_11121357': {'state': 'running', 'started': (now - dt.timedelta(hours=7)).timestamp()}},
        'ledger': [{'vn': 'V63', 'coin': 'ENA9mSWP', 'knobs': {'B4L_CFG_SCALE': '{"sp3_hi": 1.25}'}, 'ts': '2026-11-12T21:58Z'},
                   {'vn': 'V40', 'coin': 'XRP6mW', 'knobs': {'B4L_WT_N1': '3'}, 'ts': '2026-11-08T07:00Z'}],
        'shipped': {}, 'arms': {'xrp': {'a': {}, 'b': {}}}, 'pending': {'xrp': {'c': {}}, 'doge': {'d': {}, 'e': {}}},
        'orch': {'at': '2026-11-12T22:50:00Z', 'working': {'0': 1, '1': 2}, 'seats': {'0': 5, '1': 3}},
        'feed': {'writer_yield': {'asked': 312, 'at': '2026-11-12T22:50:00Z', 'kept': 0, 'share': 0.0, 'arms': 3}},
    }
    m = meter(src, now)
    w = {x['row'].split('|')[0]: x for x in m['waiting']}
    # UNSEEN-CANDLE-WAIT plant: the parked ADA row at unseen_sent waiting for candle days is a wait; with another why a stall
    _cw = dict(src, autoship=dict(src['autoship'], **{'ADA9mT|auto: ap_ADA9mT_RS1_11121306': {
        'stage': 'unseen_sent', 'why': 'UNSEEN x: waits for new candle days (NO READ: the BEFORE arm made 0 trades)'}}))
    _cn = dict(src, autoship=dict(src['autoship'], **{'ADA9mT|auto: ap_ADA9mT_RS1_11121306': {
        'stage': 'unseen_sent', 'why': 'UNSEEN x: no read on the laptop (x)'}}))
    _cwr = {x['row'].split('|')[0]: x for x in meter(_cw, now)['waiting']}
    _cnr = {x['row'].split('|')[0]: x for x in meter(_cn, now)['waiting']}
    candle_ok = (not _cwr['ADA9mT']['stall']) and _cnr['ADA9mT']['stall']
    checks = [
        ('explore counts the window only: 3 queued, 2 CARDS kept (a pass that kept 0 is not counted), 1 METHOD, 1 ARM (%s, %s)'
         % (m['explore']['cards_queued'], m['explore']['harvest']),
         m['explore']['cards_queued'] == 3 and m['explore']['harvest'] == {'CARDS': 2, 'METHOD': 1, 'ARM': 1}),
        ('arms: 3 wait, 2 in the next rounds', m['explore']['arms_waiting'] == 3 and m['explore']['arms_next_round'] == 2),
        ('3 hunt rounds finished in the window, 2 of them have a holdout-pass row (%s, %s)' % (m['hunt']['finished'], m['gate']['holdout_passed']),
         m['hunt']['finished'] == 3 and m['gate']['holdout_passed'] == 2),
        ('fresh reads in the window: 6, 5 confirmed (%s, %s)' % (m['gate']['fresh_reads'], m['gate']['fresh_confirmed']),
         m['gate']['fresh_reads'] == 6 and m['gate']['fresh_confirmed'] == 5),
        ('1 ship in the window, named in plain words (%s)' % m['implant']['what'],
         m['implant']['ships'] == 1 and m['implant']['what'] == ['V63 ENA 9m sweep']),
        ('waiting holds the parked row and the fan-checked row, in plain words (%s)' % sorted(w),
         sorted(w) == ['ADA9mT', 'DOGE9mT', 'ENA9mT'] and w['ADA9mT']['what'] == 'ADA 9m tight' and w['ADA9mT']['stage'] == 'leader'),
        ('plant: a row a later ship of its coin overtook (XRP6mW), a row whose knobs are in the ledger (ENA9mSWP), a failed row '
         '(NEAR1mW), a sent row (NEAR9mT) and a NOT CONFIRMED row never wait', not {'XRP6mW', 'ENA9mSWP', 'NEAR1mW', 'NEAR9mT', 'DOGE1mSWPW'} & set(w)),
        ('the parked row is a stall at 8.6 h; a live-fan check running 7 h is not (%s)' % [(k, v['stall']) for k, v in sorted(w.items())],
         w['ADA9mT']['stall'] and w['ADA9mT']['hours'] == 8.6 and not w['ENA9mT']['stall']),
        ('UNSEEN-CANDLE-WAIT: an unseen read waiting for candle days is a wait, never a stall; any other unseen wait past 6 h '
         'is a stall (red on master: both are stalls)', candle_ok),
        ('no stage is stalled here, so the only stall line is the parked row (%s)' % m['stalls'],
         len(m['stalls']) == 1 and m['stalls'][0].startswith('waiting 8.6 h at leader: ADA 9m tight')),
        # RESEARCH-FUNNEL (engine 71866): the writer yields while arms wait - the meter says so instead of a stall
        ('braked: the writer yielding is named, not a stall (%s; %s)' % (m['explore'].get('braked'),
                                                                         [l for l in lines(m) if 'braked' in l]),
         (m['explore'].get('braked') or {}).get('arms') == 3 and not any(s.startswith('explore') for s in m['stalls'])
         and any(l.startswith('explore  braked: 3 arms wait') for l in lines(m))),
        ('plant: a stale row that never started (XRP) is history; a stale row whose ship the bot never confirmed (DOGE9mT, '
         'leader at the mark) stays in sight', 'XRP' not in w and w['DOGE9mT']['stage'] == 'leader' and not w['DOGE9mT']['stall']),
        ('seats 3 of 8', m['seats']['working'] == 3 and m['seats']['of'] == 8),
        ('the forward meter line is drawn when the forward read is there (%s)'
         % [l for l in lines(dict(m, forward={'line': 'ships holding forward: 2 of 3 (1 too young, 0 skipped)'})) if l.startswith('forward')],
         any(l == 'forward  ships holding forward: 2 of 3 (1 too young, 0 skipped)'
             for l in lines(dict(m, forward={'line': 'ships holding forward: 2 of 3 (1 too young, 0 skipped)'})))),
        ('plant: with no forward read in the source the line says so, and the rest of the meter still draws',
         any(l == 'forward  ships holding forward: not read' for l in lines(m)) and len(lines(m)) > 6),
    ]
    late = meter(dict(src, autopilot={'recorded': {}}, ledger=[], feed={}), now + dt.timedelta(hours=30))
    checks.append(('plant: with no hunt, no ship and 30 h more on the clock every stage is named stalled (%s)' % [s.split(':')[0] for s in late['stalls']],
                   {'explore', 'hunt', 'gate', 'implant'} <= {s.split(':')[0] for s in late['stalls']}))
    checks.append(('plant: without the brake in the source the old explore stall still rises (a real stall is never hidden)',
                   late['explore'].get('braked') is None and any(s.startswith('explore: no output') for s in late['stalls'])))
    # EXPLORE-UNBRAKE (engine 11-13, row t_261113194432ca4e1b): a yield record is a brake only while the arms queue is at
    # the level it was written at, and only for one round cycle. The measured bug (11-13 19:00Z): a yield at 01:44Z with
    # 168 arms hid a 22.1 h explore stall at 1 arm waiting. Two plants: the measured case is a RELEASE (stall named), and a
    # fresh record with its queue drained is a release too - the meter may never call a stale brake 'working'.
    _stale = dict(src, pending={'xrp': {'c': {}}},
                  feed={'writer_yield': {'asked': 312, 'at': '2026-11-13T01:44:51Z', 'kept': 0, 'share': 0.0, 'arms': 168}})
    _mst = meter(_stale, now + dt.timedelta(hours=6))        # 6 h on: the 01:44Z yield is 27 h old and 1 arm waits
    checks.append(('plant: EXPLORE-UNBRAKE - a yield written at 168 arms with 1 waiting is a RELEASE, so the explore stall is named (%s)'
                   % ((_mst['explore'].get('braked') or _mst['explore'].get('yield') or {}).get('why')),
                   _mst['explore'].get('braked') is None and 168 == (_mst['explore'].get('yield') or {}).get('arms')
                   and any(s.startswith('explore: no output') for s in _mst['stalls'])))
    _many = {'xrp': {str(i): {} for i in range(168)}}         # the queue still AT the level the yield was written at
    _fresh_hi = dict(src, pending=_many,
                     feed={'writer_yield': {'asked': 312, 'at': '2026-11-12T22:55:00Z', 'kept': 0, 'share': 0.0, 'arms': 168}})
    _mfh = meter(_fresh_hi, now)
    checks.append(('plant: EXPLORE-UNBRAKE - a FRESH yield still at its 168 arms holds, and says so (the brake is kept honest) (%s)'
                   % ((_mfh['explore'].get('braked') or {}).get('why')),
                   (_mfh['explore'].get('braked') or {}).get('arms') == 168
                   and 'braked' in str((_mfh['explore'].get('braked') or {}).get('why'))))
    checks.append(('plant: 30 h later the fan check has run 37 h and is a stall too', any(x['row'].startswith('ENA9mT') and x['stall'] for x in late['waiting'])))
    checks.append(('the plain lines hold every stage', all(any(l.startswith(s) for l in lines(m)) for s in ('explore', 'hunt', 'gate', 'implant', 'seats', 'waiting', 'stalls'))))
    checks.append(('a long reason is cut at a word with an ellipsis, a short one is left whole',
                   clip('UNSEEN gate: no passing out-of-time read for this row (blind: every arm the same)', 70)
                   == 'UNSEEN gate: no passing out-of-time read for this row (blind: every…'
                   and clip('mark stopped 25 times', 70) == 'mark stopped 25 times' and clip(None, 9) == ''))
    checks.append(('times: both record forms and unix seconds parse; junk is None',
                   ts('2026-11-12T17:23Z') == ts('2026-11-12T17:23:00Z') and ts(0).year == 1970 and ts('never') is None))
    # RSI-LOOP-OUTPUT plant: off GitHub only the stage-2 loop writes (its loop2.log, the lines as tools/loop_v2.py logs them);
    # without reading it every stage reads stalled, with it explore, hunt and gate show their output
    l2 = ['2026-11-12T22:10:00Z research branch REGIMES: round 96 card RS000657\n',
          '2026-11-12T22:10:00Z research RS000650: 8 methods -> layer cards\n',
          '2026-11-12T22:11:00Z 8 of 40 layer cards queued (8 of 8 card(s) posted, 2 open before, cap 10)\n',
          '2026-11-12T22:12:00Z 0 of 7 research cards queued (7 again) (0 of 0 card(s) posted, 10 open before, cap 10)\n',
          '2026-11-12T22:20:00Z stage 2 b1794705593: the trunk run gave no rows (its run failed): not judged, its 6 arms wait again\n',
          '2026-11-12T22:30:00Z stage 2 b1794709040 cs_spread_bps_e7f38b_hi: BEATS (better 30 / worse 9, p 0.0010; median train 1 fresh 2; lowest equity p10 3)\n',
          '2026-11-12T22:30:00Z stage 2 b1794709040 thin_p0_6b53f0_hi: no (better 12 / worse 20, p 0.5000; median train 1 fresh 2; lowest equity p10 3)\n',
          '2026-11-12T22:40:00Z holdout held for cs_spread_bps_e7f38b_hi (better 20 / worse 4, median 5 on 24 accounts)\n',
          '2026-11-10T22:40:00Z stage 2 b1 old_arm_hi: BEATS (better 1 / worse 0, p 0.1; median train 1 fresh 2; lowest equity p10 3)\n']
    off = meter({'loop2': l2}, now)
    bare = meter({}, now)
    checks.append(('loop2: off GitHub the stage-2 loop is read: 2 ideas, 8 posted, 1 batch judged (the old one and the failed trunk not), 1 holdout held (%s, %s, %s)'
                   % (off['explore']['loop2'], off['hunt'], off['gate']['holdout_passed']),
                   off['explore']['loop2'] == {'ideas': 2, 'posted': 8} and off['hunt']['finished'] == 1 and off['gate']['holdout_passed'] == 1
                   and off['gate']['loop2_holdout_reads'] == 1))
    # HOLDOUT-DRY-8D plant (engine 12-10, row t_261210154710b8518d): since RECENT-GATE loop_v2.hold_read writes its holdout
    # verdict as 'RECENT <bid> <arm>: ... new deaths N: RECENT PASS|RECENT FAIL', never 'holdout held for' - the meter read
    # 0 stage-2 holdout reads and 0 passes while 6 reads (1 PASS, flat_ladder_exit_pnl_proxy 12-08 18:47Z) ran. The send
    # line ('its RECENT read ... decides') and a no-rows line are not reads.
    l2r = ['2026-11-12T22:45:00Z holdout b1794709999 for ofi_x_sphi: its RECENT read (Mondays 2025-05-05..2025-10-06, each to 2025-11-02) decides whether it joins the trunk\n',
           '2026-11-12T22:50:00Z RECENT b1794709999 ofi_x_sphi: better 15 / worse 5 of 23 accounts, p 0.0414; median trunk 578.66, arm 580.15; new deaths 0: RECENT PASS: it joins the trunk\n',
           "2026-11-12T22:55:00Z RECENT b1794709998 vpin_y_sphi: better 2 / worse 21 of 23 accounts, p 0.0001; median trunk 579.19, arm 575.94; new deaths 0: RECENT FAIL (sign: better 2 / worse 21, p 0.0001; median 575.94 < the trunk's 579.19): not adopted, never sent again on this trunk\n",
           "2026-11-12T22:56:00Z RECENT b1794709997 z_sphi: the arm's run gave no rows: not judged, it waits again\n",
           '2026-11-12T22:57:00Z RECENT b1794709996 lr_sphi: better 10 / worse 3 of 23 accounts, p 0.0461; median trunk 579.19, arm 579.77; new deaths 0: RECENT PASS - LAYERS-READ (read only): the trunk does not move; engine judges the allowed layers together at the window\'s end\n']
    rec = meter({'loop2': l2r}, now)
    import tempfile as _tf
    with _tf.TemporaryDirectory() as _td:
        _lp = os.path.join(_td, 'loop2.log')
        with open(_lp, 'w', encoding='utf-8') as _f:
            _f.writelines('2026-11-12T%02d:%02d:00Z stage 2 batch b%d sent: arm_%d_sphi (monthly)\n' % (10 + i // 600 % 12, i % 60, i, i)
                          for i in range(7000))
        _n_l2 = len(_read_tail(_lp, limit=L2_TAIL_LINES))
    checks.append(('plant LOOP2-TAIL: a day of loop2.log over 6,000 lines is read whole (7000 written, %d read; the 8 MB cap bounds it)' % _n_l2,
                   _n_l2 == 7000))
    checks.append(('plant HOLDOUT-DRY-8D: the stage-2 RECENT verdicts are holdout reads (3 reads, 2 passed, the send and no-rows lines not; '
                   'got %s reads, %s passed) and the gate stage is not stalled (%s)'
                   % (rec['gate']['loop2_holdout_reads'], rec['gate']['holdout_passed'], [s.split(':')[0] for s in rec['stalls']]),
                   rec['gate']['loop2_holdout_reads'] == 3 and rec['gate']['holdout_passed'] == 2
                   and 'gate' not in {s.split(':')[0] for s in rec['stalls']}
                   and any(l.startswith('gate') and '3 stage-2 holdout reads' in l for l in lines(rec))))
    checks.append(('plant: with only loop2.log no explore, hunt or gate stall (%s); without it all three are named (%s)'
                   % ([s.split(':')[0] for s in off['stalls']], [s.split(':')[0] for s in bare['stalls']]),
                   not {'explore', 'hunt', 'gate'} & {s.split(':')[0] for s in off['stalls']}
                   and {'explore', 'hunt', 'gate'} <= {s.split(':')[0] for s in bare['stalls']}
                   and any('stage-2 batches judged' in l for l in lines(off))))
    # GPU-LOOP-OUTPUT plant: the card's hunts and its gate's reads are output. Two finds of one turn are one hunt; a find
    # from before the window and a reading from before it are not counted, but still say when the stage last worked.
    hall = {'XRP6mSWP': [{'score': 2.0, 'at': '2026-11-12T21:00:00Z'}, {'score': 1.0, 'at': '2026-11-12T21:00:00Z'},
                         {'score': 0.5, 'at': '2026-11-10T09:00:00Z'}],
            'DOGE9mW_C': [{'score': 3.0, 'at': '2026-11-12T22:30:00Z'}], 'BAD': 'not a list'}
    reads = [dt.datetime(2026, 11, 12, 22, 45, tzinfo=dt.timezone.utc).timestamp(), dt.datetime(2026, 11, 9, 1, 0, tzinfo=dt.timezone.utc).timestamp()]
    card = meter({'gpu': {'hall': hall, 'readings': reads}}, now)
    checks.append(('gpu loop: 2 hunts with finds and 1 gate read in the window (%s, %s); last hunt %s h, last gate %s h ago'
                   % (card['hunt'], card['gate']['gpu_gate_reads'], card['last_h']['hunt'], card['last_h']['gate']),
                   card['hunt']['gpu_hunts'] == 2 and card['hunt']['finished'] == 2 and card['gate']['gpu_gate_reads'] == 1
                   and card['last_h']['hunt'] == 0.5 and card['last_h']['gate'] == 0.2))
    checks.append(('plant: with the card\'s hunts and reads there is no hunt or gate stall (%s); without them both are named'
                   % [x.split(':')[0] for x in card['stalls']],
                   not {'hunt', 'gate'} & {x.split(':')[0] for x in card['stalls']}
                   and {'hunt', 'gate'} <= {x.split(':')[0] for x in bare['stalls']}
                   and any('hunts with finds on the card' in ln for ln in lines(card))))
    # LIVE-TRUTH-4 plant: the gate's own fresh reading files are fresh reads beside the scoreboard (red on master: the fresh
    # count read only the scoreboard, which is written on a PASS, so 40 reads / 10 confirmed showed '0 of 0 confirmed').
    # A read present in both places counts once (tag and time are the read).
    _gr = [{'coin': 'ADA1mSWP', 'at': ts('2026-11-12T22:40Z'), 'confirmed': True},
           {'coin': 'DOGE6mSWP', 'at': ts('2026-11-12T21:10Z'), 'confirmed': False},
           {'coin': 'OLD1mSWP', 'at': ts('2026-11-10T21:10Z'), 'confirmed': True}]
    _both = dict(src, scoreboard=rows + [{'coin': 'ADA1mSWP', 'candidate': 'sweep: x',
                                          'fresh': fresh('2026-11-12T22:40Z')}])
    _g = meter({'gpu': {'fresh': _gr}}, now)
    _gb = meter(dict(_both, gpu={'fresh': _gr}), now)
    checks.append(('LIVE-TRUTH-4: a gate fresh read that never reached the scoreboard counts (0 of 0 -> %d of %d; red on '
                   'master: 0 of 0)' % (_g['gate']['fresh_confirmed'], _g['gate']['fresh_reads']),
                   (_g['gate']['fresh_reads'], _g['gate']['fresh_confirmed']) == (2, 1)))
    checks.append(('LIVE-TRUTH-4: one read in the scoreboard and the gate file counts once (%d of %d)'
                   % (_gb['gate']['fresh_confirmed'], _gb['gate']['fresh_reads']),
                   (_gb['gate']['fresh_reads'], _gb['gate']['fresh_confirmed']) == (8, 6)))
    # SEATS-BY-DELIVERY plants (row t_261122134745b91235, atlas 11-22): the seats line counts ANSWERS in the hour.
    # Red on master: master's seats line is the state word alone - round 32 read 'seats 4 of 8 working' while the
    # phone lane delivered nothing for three days with 154 cards open (forge's measurement).
    _s0 = meter(dict(src, delivery={'delivered': 0, 'answers': 0, 'open': 154, 'seats': [],
                                    'complete': True, 'at': '2026-11-12T23:00Z'}), now)
    _s3 = meter(dict(src, delivery={'delivered': 2, 'answers': 3, 'open': 40, 'seats': ['phone_honor', 'phone_s7'],
                                    'complete': True, 'at': '2026-11-12T23:00Z'}), now)
    _su = meter(dict(src, delivery=None), now)
    checks.append(('SEATS-BY-DELIVERY: 8 awake seats with 0 answers reads "0 delivered a card in the last hour '
                   '(154 left open)" (red on master: no delivery clause at all)',
                   _s0['seats']['delivered_1h'] == 0 and _s0['seats']['cards_left_open'] == 154
                   and any(l.startswith('seats') and '0 delivered a card in the last hour (154 left open)' in l
                           for l in lines(_s0))))
    checks.append(('SEATS-BY-DELIVERY: 3 answers by 2 seats reads delivered 2, and the seats dict holds every number',
                   (_s3['seats']['delivered_1h'], _s3['seats']['answers_1h'], _s3['seats']['cards_left_open'],
                    _s3['seats']['delivery_unknown']) == (2, 3, 40, False)))
    checks.append(('SEATS-BY-DELIVERY ask 3: an unreadable board says UNKNOWN on the line, never a 0 that calls '
                   'a live fleet dead', _su['seats']['delivery_unknown'] is True
                   and any(l.startswith('seats') and 'unknown whether any seat delivered' in l for l in lines(_su))))
    import tempfile
    gd = tempfile.mkdtemp(prefix='rsi_meter_gate_')
    for name, doc in (('A.fresh.json', {'fresh': {'n': 24}}), ('A.hold.json', {'holdout_sent': {'path': 'p'}}), ('B.hold.json', {'holdout': {'n': 25}}),
                      ('send_A_1.out', {}), ('A.json', {'knobs': {}})):
        with open(os.path.join(gd, name), 'w', encoding='utf-8') as f:
            json.dump(doc, f)
    # RSI-METER-LAPTOP plant: a hall with no new top find for 2 days and a loop turn 10 min ago is a hunt that works
    alive_card = meter({'gpu': {'hall': {'X': [{'score': 1.0, 'at': '2026-11-10T09:00:00Z'}]}, 'readings': reads,
                                'alive': now.timestamp() - 600}}, now)
    checks.append(('RSI-METER-LAPTOP: a GPU loop turn 10 min ago is the hunt stage alive (no hunt stall), though the hall is old '
                   '(red on master: hunt stall)', 'hunt' not in {x.split(':')[0] for x in alive_card['stalls']}))
    # HUNT-HEARTBEAT plants (capella's review of e7a37fec): H1 a state file written 1 min ago with no last_hunt_at is no hunt;
    # M2 the production read goes through _last_hunt; M1 gate_readings() with no home also reads the engine folder
    hd = tempfile.mkdtemp(prefix='rsi_meter_hb_')
    sp = os.path.join(hd, 'state.json')
    with open(sp, 'w', encoding='utf-8') as f:
        json.dump({'last_kind': 'rsi', 'turns': 157}, f)
    no_key = _last_hunt(sp)
    with open(sp, 'w', encoding='utf-8') as f:
        json.dump({'last_kind': 'bot', 'last_hunt_at': 1794800000.5}, f)
    checks.append(('HUNT-HEARTBEAT: a fresh state file with no last_hunt_at is no hunt; the key is the hunt time (red on e7a37fec: '
                   'the mtime made every turn a hunt)', no_key is None and _last_hunt(sp) == 1794800000.5))
    _real = dict(globals())
    eng = os.path.join(hd, 'engine')
    os.makedirs(eng)
    with open(os.path.join(eng, 'X.fresh.json'), 'w', encoding='utf-8') as f:
        json.dump({'fresh': {'n': 24}}, f)
    try:
        globals().update(ENGINE=eng, GATE_HOME=os.path.join(hd, 'no_home'))
        found = gate_readings()
    finally:
        globals().update(ENGINE=_real['ENGINE'], GATE_HOME=_real['GATE_HOME'])
    checks.append(('HUNT-HEARTBEAT M1: gate_readings() with no home reads the engine folder (the laptop gate writes there)',
                   len(found) == 1))
    import inspect
    checks.append(('HUNT-HEARTBEAT M2: real_sources reads the hunt from _last_hunt(GPU_STATE), never the file mtime',
                   "'alive': _last_hunt(GPU_STATE)" in inspect.getsource(real_sources)))
    checks.append(('gate readings: only files that hold a reading count (a send still out, a send file and a hunt state do not)',
                   len(gate_readings(gd)) == 2 and gate_readings(os.path.join(gd, 'none')) == []))
    # RSI-METER-NOW plants (engine 11-16, row t_261116142542e83da1): the orchestrator log stopped 11-14 when GitHub went off.
    # A two-day-old log with a fresh stage-2 file and the live board must give explore from THOSE, never 0; seats must come
    # from the agent table, never the dead log; and a stale reading that is still printed says its age.
    _now_log = ['2026-11-10T09:00:00Z supply: research_feed: 4 queued\n',
                '2026-11-10T09:10:00Z supply: research_harvest: CARDS SI1 -> x: 2 kept (a, b)\n']
    _fresh_l2 = ['2026-11-12T22:10:00Z research branch REGIMES: round 96 card RS000657\n',
                 '2026-11-12T22:11:00Z 24 of 40 layer cards queued (24 of 24 card(s) posted, 2 open before, cap 10)\n']
    _tbl = {'at': '2026-11-12T22:55:00Z',
            'agents': [{'name': 'a', 'alive': 'working', 'up': True}, {'name': 'b', 'alive': 'waiting', 'up': True},
                       {'name': 'c', 'alive': 'stopped', 'up': False}]}
    _live = meter({'log': _now_log, 'loop2': _fresh_l2, 'board': {'queued': 9, 'at': '2026-11-12T22:58:00Z'},
                   'table': _tbl, 'orch': {'at': '2026-11-10T09:00:00Z', 'working': {'0': 13}, 'seats': {'0': 81}}}, now)
    checks.append(('plant RSI-METER-NOW: a 2-day-old orchestrator log with a fresh stage-2 file and the board gives explore the '
                   'board count and the loop\'s output, never 0 (%s, %s)'
                   % (_live['explore']['cards_queued'], _live['explore']['harvest']),
                   _live['explore']['cards_queued'] == 9 and _live['explore']['harvest'] == {'IDEAS': 1, 'CARDS': 24}
                   and _live['explore']['source']['from'] == 'board'
                   and any(l.startswith('explore  9 study cards queued on the board; the stage-2 loop made') for l in lines(_live))))
    try:
        json.dumps(_live)
        _js = 'ok'
    except (TypeError, ValueError) as _e:
        _js = str(_e)[:80]
    checks.append(('plant METER-ISO: the meter output is JSON the live feed can write (%s)' % _js, _js == 'ok'))
    checks.append(('plant RSI-METER-NOW: seats come from the agent table, not the dead log (%s of %s, %s)'
                   % (_live['seats']['working'], _live['seats']['of'], _live['seats']['from']),
                   _live['seats']['working'] == 1 and _live['seats']['of'] == 2 and _live['seats']['from'] == 'agent table'
                   and any(l.startswith('seats    1 of 2 working (agent table 2026-11-12T22:55:00Z)') for l in lines(_live))))
    _old_only = meter({'log': _now_log}, now)             # no board, no table: the log is all there is, and it is 62 h old
    checks.append(('plant RSI-METER-NOW: a reading that IS printed says its age (%s)'
                   % [l for l in lines(_old_only) if l.startswith('explore')],
                   any(l.startswith('explore  0 study cards queued; the stage-2 loop made 0 CARDS, 0 IDEAS')
                       and l.endswith(', 61.8 h old') for l in lines(_old_only))
                   and _old(62.0) == ', 62.0 h old' and _old(1.0) == ''))
    # --- MUTANT PLANTS (capella's review of t_2611161127184ee089): 8 survivors, each with its plant ---
    # 01 :159 — latest() takes the newest, not the last
    checks.append(('plant: latest() takes the newest of its times, not the last',
                   latest(ts('2026-01-01T00:00Z'), ts('2026-01-02T00:00Z')) == ts('2026-01-02T00:00Z')))
    # 02 :197 — a hunt exactly 24 h old still counts (inclusive window)
    checks.append(('plant: a GPU hunt at exactly the window edge counts in the 24 h hunt number',
                   meter({'gpu': {'hall': {'X': [{'at': (now - dt.timedelta(hours=24)).timestamp()}]},
                                  'readings': []}}, now)['hunt']['gpu_hunts'] == 1))
    # 04 :258 — a fresh read at exactly the window edge counts in fresh_reads
    checks.append(('plant: a fresh read at exactly the window edge counts in fresh_reads',
                   meter({'scoreboard': [{'coin': 'ADA', 'candidate': 'c1',
                                           'fresh': {'at': (now - dt.timedelta(hours=24)).timestamp(),
                                                     'median': [1, 2], 'better': 3, 'worse': 1}}]},
                         now)['gate']['fresh_reads'] == 1))
    # 05 :313 — the stall limit is a >, not a >=
    checks.append(('plant: a stage exactly at its stall limit is not yet in a stall',
                   not [s for s in meter({'gpu': {'hall': {'X': [{'at': (now - dt.timedelta(hours=6)).timestamp()}]},
                                                  'readings': []}}, now)['stalls'] if s.startswith('hunt')]))
    # 06 :65 — clip() leaves a string of exactly n alone
    checks.append(('plant: clip() leaves a string of exactly n characters untouched', clip('a' * 40, 40) == 'a' * 40))
    # 08 :36 — the hunt limit is 6 h
    checks.append(('plant: a hunt 10 h old is a stall at the 6 h limit',
                   any(s.startswith('hunt') for s in meter({'gpu': {'hall': {'X': [
                       {'at': (now - dt.timedelta(hours=10)).timestamp()}]}, 'readings': []}}, now)['stalls'])))
    # 09 :179 — _mtime reads the file's mtime, not its creation time
    _pm = os.path.join(tempfile.mkdtemp(), 's.json')
    open(_pm, 'w', encoding='utf-8').write('{}')
    os.utime(_pm, (10 ** 9, 10 ** 9))
    checks.append(("plant: _mtime reads the file's mtime, not its creation time", _mtime(_pm) == 10 ** 9))
    # 10 :253 — the 24 h hunt list is inclusive at the edge too
    checks.append(("plant: a hunt at exactly the window edge counts in the meter's hunt list",
                   meter({'autopilot': {'recorded': {'h1': (now - dt.timedelta(hours=24)).timestamp()}}},
                         now)['hunt']['finished'] == 1))
    # the board read: open RSI-CARD rows only, a failing hub costs None with a SHORT budget (it runs in the page's 25 s stage)
    class _Hub:
        def __init__(self, rows=None, boom=False):
            self.rows, self.boom, self.kw = rows or {}, boom, []

        def call(self, path, **kw):
            self.kw.append(kw)
            if self.boom:
                raise RuntimeError('hub down')
            return {'tasks': self.rows.get(path.split('status=')[1].split('&')[0], [])}

    _h = _Hub({'todo': [{'title': '[D3] RSI-CARD a'}, {'title': 'K-ROW: k'}],
               'claimed': [{'title': '[D3] RSI-CARD b'}]})
    _bc = board_cards(_h, now)
    checks.append(('plant RSI-METER-NOW: the board read counts the open RSI-CARD rows only; a hub that fails is None, and the '
                   'read stays inside the page\'s budget (%s, %s)' % (_bc, _h.kw),
                   _bc == {'queued': 2, 'at': '2026-11-12T23:00Z'} and board_cards(_Hub(boom=True), now) is None
                   and _h.kw == [{'tries': 1, 'timeout': 6}] * 2))
    # FUNNEL-AGE plants (row t_261121021722c5f826): a stage whose source file is 3 h old is RED with its age and
    # contributes no number; the same stages at 2 min are green; a stage with no source file at all is RED, never a 0.
    _fa_d = {'cards_read': 0, 'ideas_kept': 0, 'arms_written': 2013, 'arms_pending': 5, 'hunt_passes': 93,
          'fresh_passes': 0, 'shipped': 0}
    _fa_old = dict({k: 120 for k in FUNNEL_LIMIT_S}, fresh=20 * 3600)     # FUNNEL-RETIRE: a live stage carries the plant
    _st_old, _st_new = funnel_stages(_fa_d, _fa_old, now), funnel_stages(_fa_d, {k: 120 for k in FUNNEL_LIMIT_S}, now)
    _line_old, _line_new = funnel_line(_fa_d, _st_old, 'judge x'), funnel_line(_fa_d, _st_new, 'judge x')
    checks.append(('plant FUNNEL-AGE: fresh passes 20 h old (past its 16 h limit) reads RED with its age and no number, the other stages keep '
                   'theirs; the same stages at 2 min are green (%s)' % _line_old,
                   [s['stage'] for s in _st_old if s['red']] == ['fresh passes']
                   and 'fresh passes STALE(20.0 h)' in _line_old and 'fresh passes 0' not in _line_old
                   and 'hunt passes 93' in _line_old and not [s for s in _st_new if s['red']]
                   and 'fresh passes 0' in _line_new and 'cards' not in _line_new))
    checks.append(('plant FUNNEL-AGE: a stage with no source file at all is RED, never a 0 (%s)'
                   % [s['stage'] for s in funnel_stages(_fa_d, None, now) if s['red']],
                   [s['stage'] for s in funnel_stages(_fa_d, None, now) if s['red']]
                   == ['hunt passes', 'fresh passes', 'shipped']))
    # --- RSI-STALL plants (engine 11-28): the measured page at 05:54Z, its four stalls, and the reading each should have had ---
    _t = lambda s: dt.datetime.strptime(s, '%Y-%m-%dT%H:%MZ').replace(tzinfo=dt.timezone.utc)
    _n28 = _t('2026-11-28T05:54Z')
    # EXPLORE-LEAD-STUDY RETIRED (RSI-SCORE, 11-28): a lead_study source key (the old shape) no longer counts as explore
    # output. With the newest layer 38 h old and lead-study posts 5 min old, explore still reads the 38 h stall, the meter
    # writes no lead_study field and the line never names it; a newer layer is still named as the text lander's.
    _lead_src = {'layers_at': '2026-11-26T15:56:27Z',
                 'lead_study': ['2026-11-28T05:49:00Z', '2026-11-28T05:20:00Z', '2026-11-26T05:00:00Z']}
    _ml = meter(_lead_src, _n28)
    _ml1 = meter(dict(_lead_src, layers_at='2026-11-28T05:52:00Z'), _n28)
    _lex = [l for l in lines(_ml) if l.startswith('explore')]
    _lex1 = [l for l in lines(_ml1) if l.startswith('explore')]
    checks.append(("plant RSI-SCORE: the lead study's posted cards are NOT explore output - with the newest layer 38 h old "
                   "and a lead-study post 5 min ago the 38 h stall stands, no lead_study field is written and no line names "
                   "it; a newer layer is still named as the text lander's (%s; %s; %s)"
                   % (_ml['stalls'], _ml['explore'], _lex),
                   any(s.startswith('explore: no output for 38.0 h') for s in _ml['stalls'])
                   and (_ml['last_h']['explore'] or 0) >= 37
                   and 'lead_study' not in _ml['explore']
                   and not any('lead study' in str(l) for l in _lex)
                   and _ml1['last_h']['explore'] == 0.0
                   and any('the text lander (the phones answers landed as layers) made' in l for l in _lex1)))
    # IMPLANT-QUEUED: the last live ship 119.4 h old, three ships queued for the bot's 06:30Z restart 8 h ago and since
    _q = lambda at: {'stage': 'queued_restart', 'by': 'bot-queue', 'queued': at}
    _qa = {'ENA6mSWPW|auto: gpu-ENA6mSWPW-b66b1dae': _q('2026-11-27T21:59:50Z'),
           'NEAR3mSWP|auto: gpu-NEAR3mSWP-2d51f3d3': _q('2026-11-27T23:30:03Z'),
           'NEAR26mSWP|auto: gpu-NEAR26mSWP-475cf4e1': _q('2026-11-28T02:06:00Z'),
           'XRP9mT|auto: old': {'stage': 'failed', 'queued': '2026-11-27T22:00:00Z'}}
    _qs = {'ledger': [{'vn': 'V76', 'coin': 'DOGE3mSWP', 'knobs': {}, 'ts': '2026-11-23T06:30Z'}], 'autoship': _qa}
    _mq, _mq0 = meter(_qs, _n28), meter(dict(_qs, autoship={}), _n28)
    _limp = [l for l in lines(_mq) if l.startswith('implant')]
    checks.append(('plant IMPLANT-QUEUED: ships queued for the bot\'s daily restart are implant output (last 3.8 h ago, the '
                   'newest queue time; a failed row\'s queue time is not), named with their load slot; with no queue the '
                   '119.4 h stall stands (%s; %s)' % (_mq['stalls'], _limp),
                   not any(s.startswith('implant') for s in _mq['stalls']) and _mq['last_h']['implant'] == 3.8
                   and [q['what'] for q in _mq['implant']['queued']] == ['ENA 6m sweep wide', 'NEAR 3m sweep', 'NEAR 26m sweep']
                   and any("3 queued for the bot's restart (loads 11-28 06:30Z)" in l for l in _limp)
                   and any(s.startswith('implant: no output for 119.4 h') for s in _mq0['stalls'])))
    # QUEUED-RESTART-WAIT: a fresh-confirmed row queued 21:59Z waits for the 06:30Z restart: at 05:54Z (8.5 h after its
    # fresh read) that is a wait, not a stall; at 08:31Z (the slot + 2 h passed, not loaded) it is a stall that says so
    _qrow = {'coin': 'ENA6mSWPW', 'candidate': 'auto: gpu-ENA6mSWPW-b66b1dae', 'knobs': {'B4L_CFG_SCALE': '{"x": 1}'},
             'fresh': fresh('2026-11-27T21:24Z')}
    _qw = {'scoreboard': [_qrow], 'autoship': {'ENA6mSWPW|auto: gpu-ENA6mSWPW-b66b1dae': _q('2026-11-27T21:59:50Z')}}
    _w1 = meter(_qw, _n28)['waiting']
    _late = meter(_qw, _t('2026-11-28T08:31Z'))
    _w2 = _late['waiting']
    checks.append(('plant QUEUED-RESTART-WAIT: a row at queued_restart before its load slot + %s h is a wait with its slot '
                   'named; past it, a stall that names the restart it missed (%s; %s)'
                   % (RESTART_LATE_H, [(w['hours'], w['stall'], w['why']) for w in _w1], _late['stalls']),
                   len(_w1) == 1 and _w1[0]['hours'] == 8.5 and not _w1[0]['stall'] and '06:30Z' in _w1[0]['why']
                   and len(_w2) == 1 and _w2[0]['stall']
                   and any(s.startswith('waiting 11.1 h at queued_restart: ENA 6m sweep wide') and 'not loaded' in s
                           for s in _late['stalls'])))
    _qn = dict(_qw, autoship={'ENA6mSWPW|auto: gpu-ENA6mSWPW-b66b1dae': {'stage': 'queued_restart'}})
    checks.append(('plant QUEUED-RESTART-WAIT: a queued row with no queue time cannot be placed against a restart, so past '
                   '6 h it stays a stall (a wait is never assumed)', meter(_qn, _n28)['waiting'][0]['stall']))
    checks.append(("plant QUEUED-RESTART-WAIT: the load slot is autoship.restart_slot's rule (06:30Z the same day before it, "
                   "the next day at or after it); an unreadable time is None (%s)"
                   % ([restart_slot('2026-11-27T21:59:50Z'), restart_slot('2026-11-28T06:30:00Z'), restart_slot('x')],),
                   restart_slot('2026-11-27T21:59:50Z') == _t('2026-11-28T06:30Z')
                   and restart_slot('2026-11-28T05:00Z') == _t('2026-11-28T06:30Z')
                   and restart_slot('2026-11-28T06:30:00Z') == _t('2026-11-29T06:30Z') and restart_slot('x') is None
                   and QUEUED == __import__('autoship').QUEUED_STAGE))
    # FUNNEL-BOUND: the funnel line can no longer take the meter past the page's 90 s cap. A child that hangs is stopped at
    # its bound and the line says so; one that answers (after other output) is read; one that cannot start or says nothing
    # is named; and real_sources starts the funnel before its other reads and joins it last (never inline again)
    _py = sys.executable
    _t0 = time.time()
    _fp = funnel_start([_py, '-c', 'import time; time.sleep(30)'])
    _hang = funnel_wait(*_fp, bound=2)
    _hang_s = time.time() - _t0
    _ok = funnel_wait(*funnel_start([_py, '-c', 'print("noise"); print(\'{"line": "hunt passes 3", "stages": [], "stale": []}\')']))
    _nostart = funnel_wait(*funnel_start([os.path.join(tempfile.mkdtemp(), 'no-such-python.exe')]))
    _silent = funnel_wait(*funnel_start([_py, '-c', 'import sys; sys.exit(3)']))
    import inspect
    _rs = inspect.getsource(real_sources)
    checks.append(('plant FUNNEL-BOUND: a funnel child that hangs is stopped at its bound (%.1f s for a 2 s bound) and the '
                   'line says so; an answer after other output is read; a child that cannot start or says nothing is named '
                   '(%s; %s; %s; %s)' % (_hang_s, _hang['line'], _ok.get('line'), _nostart['line'][:60], _silent['line']),
                   _hang['line'] == 'not read (no answer in 2 s)' and _hang_s < 8 and _fp[0].poll() is not None
                   and _ok == {'line': 'hunt passes 3', 'stages': [], 'stale': []}
                   and _nostart['line'].startswith('not read (the funnel did not start: ')
                   and _silent['line'] == 'not read (the funnel child gave no answer (exit 3))'))
    checks.append(('plant FUNNEL-BOUND: real_sources starts the funnel child before its other reads and joins it last, '
                   'within FUNNEL_BOUND_S (%s s), well inside the page\'s 90 s cap' % FUNNEL_BOUND_S,
                   _rs.index('funnel_start()') < _rs.index('ship_ledger') and "'funnel': funnel_wait(*funnel)" in _rs
                   and '_funnel()' not in _rs and FUNNEL_BOUND_S <= 60))
    # AUDIT-FIX t_261209011523156210 plants (findings 1/4/5/12/23): each red on the pre-fix code
    checks.append(('plant AUDIT-FIX: a naive now is stamped aware UTC, so stamps compare safely (%s)'
                    % _utc(dt.datetime(2026, 12, 6, 12, 0)),
                    _utc(dt.datetime(2026, 12, 6, 12, 0)) == dt.datetime(2026, 12, 6, 12, 0, tzinfo=dt.timezone.utc)))
    checks.append(('plant AUDIT-FIX: ts of NaN/inf/a huge epoch is None, never a raise',
                    ts(float('nan')) is None and ts(float('inf')) is None and ts(1e20) is None))
    checks.append(('plant AUDIT-FIX: a non-mapping fresh is never CONFIRMED and never crashes',
                    confirmed_better({'fresh': [1, 2, 3]}) is False))
    _jd = tempfile.mkdtemp(prefix='rsi_meter_judge_')
    _jsp, _jlp = os.path.join(_jd, 's.json'), os.path.join(_jd, 'j.log')
    json.dump({'jobs': {'text_layer_land': {'enabled': False, 'last_end': '2026-11-12T20:00:00Z'}}}, open(_jsp, 'w'))
    open(_jlp, 'w').write('2026-11-12T20:00:00Z pass done CPU-OFF switch on\n')
    checks.append(('plant AUDIT-FIX: a paused judge reads off even when its stuck last line says CPU-OFF',
                    judge(_jsp, _jlp, now=now)['state'] == 'off'))
    checks.append(("plant AUDIT-FIX: an unknown load prints '?', never a bare Z",
                    _load_slot('') == '?' and _load_slot(float('inf')) == '?'))
    ok = sum(1 for _, g in checks if g)
    for name, g in checks:
        print('%s %s' % ('ok  ' if g else 'FAIL', name))
    print('RSI METER SELFTEST: %d of %d' % (ok, len(checks)))
    return 0 if ok == len(checks) else 1


def exit_code(m):
    """FUNNEL-AGE + FUNNEL-LIVE: 1 when any stage of the funnel or of the path is RED, else 0. Pure, so the rule is
    pinned without a disk: a job that reads only the exit code can no longer read a dead source as a healthy zero."""
    f = m.get('funnel') or {}
    if f.get('stale'):
        return 1
    return 1 if any(isinstance(s, dict) and s.get('red') for s in (f.get('stages') or [])) else 0


# AUDIT-FIX 8 (vega 12-09): the clock is injectable (default: the real UTC now), so the thin wrapper tests at fixed stamps
def main(argv, now=None):
    if '--selftest' in argv:
        return selftest()
    if '--funnel-json' in argv:                     # FUNNEL-BOUND: the funnel child real_sources starts
        funnel_self_bound()
        d = _funnel(now=now)
        print(json.dumps(d))
        return 1 if d.get('stale') else 0
    hours = float(argv[argv.index('--hours') + 1]) if '--hours' in argv else 24
    m = meter(real_sources(), now or dt.datetime.now(dt.timezone.utc), hours)
    print(json.dumps(m, indent=1) if '--json' in argv else '\n'.join(lines(m)))
    # FUNNEL-AGE: a stage whose source is past its limit is a RED, so the meter's own exit code carries it: a job that
    # only checks the exit code can no longer read a dead pipeline as a healthy zero.
    return exit_code(m)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
