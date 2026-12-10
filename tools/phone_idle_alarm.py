#!/usr/bin/env python3
"""phone_idle_alarm.py - one ALARM, a note on one open engine-lane row, when every phone seat has waited for a card for 10 minutes (engine 11-22).

Measured 11-22: the phones idled twice in one night - 04:20-04:22Z between rounds and 05:2x-05:57Z under the funnel brake
- and the second was found by engine reading a record 30+ minutes late (vitals reads hourly). This reads the phones' own
presence lines (agent_ctl list, about 4 s), and when EVERY phone seat says 'waiting for a card' on two reads at least
IDLE_S apart, it sends ONE alarm per episode: 'ALARM phones idle: ...' with the round's state, to the free phone leader while it
works (LEADER-ALARM at to_leader), else onto engine's alarm row. A read with any seat
answering ends the episode. A seat count of 0 (no phone listed) is no alarm: that is the phone guard's matter.

    python -X utf8 -B tools/phone_idle_alarm.py            one check (the job phone_idle_alarm, every 300 s)
    python -X utf8 -B tools/phone_idle_alarm.py --selftest

SUPPLY (11-22 09:3xZ, forge's row t_2611220810578ef9a6): the alarm used to name the round and three doors to check, and
none of them was the one fact that decides the matter - whether the seats COULD have had a card at that moment. MEASURED
08:04-09:22Z on this laptop, during an episode this alarm raised at 07:5xZ: 197 cards were takeable
(phone_dispatch.py --list), the queue artifact and its runner mirror carried all 197 (floor 18, published 08:05:53Z), and
agent_ctl still said '5 of 5 seat(s) waiting for a card' on all three phones for 1 h 40 m - while the dispatcher's own
last pass was 07:06:21Z and the `phone_runner` row reported NO last line at all. The lead read that episode as an empty
study catalog and asked for more writer cards; the cards were there and nobody read them. So every alarm now carries the
count, the runner's own line, and which of the two faults it is. It is read ON THE ALARM only (one board read, ~15 s),
never on a quiet tick, and a read that fails never holds the alarm back.

CARD-INSTRUMENT (engine 11-22 09:2xZ, a FIX on this row): that first count read the WRONG instrument. `phone_dispatch.py
--list` counts the laptop queue, and the app stopped reading that queue at B8: it reads the BOARD and takes only a row with
a phone title (RSI-CARD RS###### Branch, or RSI-CARD LZ###### with [TEXT]), status todo, no evidence, a brief, and a brief
the phone can read (b4l-seat Cards.kt isPhoneCard/isRepoReview, TEXT_MAX 12,000). MEASURED 09:1xZ by engine: 2,286 open
free-lane rows, 11 with a phone title, 10 of those already answered, 1 takeable (the daily scout, whose 82 KB brief read
as a repo review - fixed by SCOUT-FIT b19a6fe8), while --list said 197. So that episode was a SUPPLY fault and the old
count would have called it a READER fault. The count is now the app's rule (research_feed.phone_blind for the brief,
research_feed.phone_shaped for the title), so the alarm speaks in the reader's own terms.

MINT-CYCLE (forge 11-22 12:0xZ, row t_261122120820631654): the trigger was still a CORRELATE. 'Every seat waits for a
card' is the phones' NORMAL state between batches, because the cards are minted in batches about 30 min apart - measured
today, every creation minute on the board: 03:57 8 | 07:25 5 | 07:55 11 + 07:56 29 | 08:55 16 + 08:56 20 | 09:26 32 |
09:55 17 | 10:26 29 | 10:55 29 | 11:25 20 | 11:55 18 (~50 cards/h), and one answer makes eight cards, so a batch is 3-4
answers in one tick. At 12:06Z the phone class held 0 open branch cards and 1 open layer card: the seats had nothing for
most of the cycle, by design, and a 10-minute all-waiting window fires on that healthy gap. The one fact that separates a
cadence gap from a stall is WHEN THE LAST CARD WAS MINTED, so a card minted after an episode began now restarts the
episode (exactly as an answering seat ends it), and the board read that finds it is paid only when the alarm is about to
speak. An episode past LONG_S still alarms with a fresh mint: an hour of waiting is a stall whatever the cadence.

UNTAKEN (engine 11-28, measured 9:51-10:13 PM local = 02:51-03:13Z 11-29, read back off the board): the phones claimed
their last card at 02:51:06Z and the next at 03:10:05Z, while REVIEW-CARD cards ('[D3] RSI-CARD RS6000xx Branch', free
lane, todo, no evidence) minted from 02:20Z on sat open - the app refused their briefs (Cards.kt isRepoReview) - and all
15 seats read 'waiting for a card'. No alarm fired, and the admin found it. The idle rule above could not see it: every
mint restarted its episode (MINT-CYCLE), its takeable count read 0 because the laptop copy of the app's rule refuses the
same briefs, and a 0 count with LM-AIM 'no judged work' is quieted as idle by design (NO-JUDGED-WORK). So a second rule
reads the cards that are OPEN, not the ones the rule would take: when every seat has waited IDLE_S (10 min) on the
presence lines, the oldest open phone card is UNTAKEN_S (20 min) old and no phone seat has claimed any card (claimed_at)
for IDLE_S, it raises ONE alarm on the same row, naming the oldest card id and its age. Its own episode: no mint restart,
no cooldown, no NO-JUDGED-WORK quiet; a claim (or a seat at work, or no open card) ends it, and a later stall speaks
again. Its board read shares the mint read's page and is paid only after the seats have waited the window.

CLAIM-WINDOW (DECIDED engine 11-28, on the verifier's FAIL of b1fd1206): the brief said 20 min for all three windows, and
with the seats' wait and the no-claim window at 20 min the rule could never fire on the episode it was built for - the
real claim gap was 1139 s (02:51:06 to 03:10:05Z), so a 20-min window closes after the next claim in every tick phase
(the replay of that board, every 300 s at 20 phases: 0 alarms). The seats' wait and the no-claim window are IDLE_S
(10 min, the idle rule's own window); only the oldest card's age stays UNTAKEN_S (20 min), far past the phones' healthy
pace (on that board they claimed every card they could read 2-41 s after its mint). On the same replay it alarms
exactly once in every phase, between 03:01 and 03:06Z, before the 03:10:05 claim. After an alarm the next read is IDLE_S
later, so a claim made after the alarm is still inside the window at that read and ends the episode; a send that fails
clears 'next' with 'sent', so the alarm goes out again on the very next tick.
"""
import json
import os
import re
import subprocess
import sys
import time
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

HOME = os.path.expanduser('~')
CC = os.path.join(HOME, 'B4L_CommandCenter')
STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'phone_idle_alarm.json')
SEATS_RE = re.compile(r'(\d+) of (\d+) seat\(s\) (answering|waiting)')
IDLE_S = 600
COOLDOWN_S = 7200       # ALARM-COOLDOWN: at most one alarm in 2 h ...
LONG_S = 3600           # ... unless an episode passes an hour
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}


def seats(lines):
    """(busy, total) over the phones' presence lines (pure)"""
    busy = total = 0
    for _name, last in lines:
        m = SEATS_RE.search(str(last or ''))
        if not m:
            continue
        n, t, word = int(m.group(1)), int(m.group(2)), m.group(3)
        total += t
        busy += n if word == 'answering' else t - n
    return busy, total


def decide(st, busy, total, now, minted=None):
    """-> (new state, the alarm text or None) (pure). An episode starts at the first all-waiting read; it alarms once,
    when a later read is still all-waiting IDLE_S after the start; any answering seat ends it. MINT-CYCLE: so does a card
    minted after the episode began - the cards arrive in batches ~30 min apart, so 'all seats waiting' is the normal state
    between batches and only a wait that outlives LONG_S is a stall even with a fresh mint. `minted` is the epoch of the
    newest phone card's creation, or None when it could not be read (which never holds an alarm back)."""
    st = dict(st or {})
    last = st.get('last_alarm')                          # ALARM-COOLDOWN: survives the end of an episode
    if total == 0 or busy > 0:
        return ({'last_alarm': last} if last else {}), None
    since = float(st.get('since') or now)
    # MINT-CYCLE: a mint after this episode began means the seats are between batches, not starved. The episode restarts
    # at the mint and `sent` clears, so the same stall can speak again later (the cooldown still holds it to one per 2 h).
    # A stamp in the future is not evidence: it is ignored rather than obeyed.
    if minted is not None and now >= float(minted) > since and now - since < LONG_S:
        since = min(float(minted), now)
        st.pop('sent', None)
    st['since'] = since
    # ALARM-COOLDOWN (engine 11-22 06:1xZ): with the feeds in 30-min ticks the phones can idle ~20 min a cycle while the
    # study catalog refills; one alarm per COOLDOWN_S then, unless an episode passes LONG_S (a real stall)
    cool = last is not None and now - float(last) < COOLDOWN_S and now - since < LONG_S
    if now - since >= IDLE_S and not st.get('sent') and not cool:
        st['sent'] = now
        st['last_alarm'] = now
        return st, 'ALARM phones idle: all %d phone seats have waited for a card since %s (%d min)' % (
            total, time.strftime('%H:%MZ', time.gmtime(since)), int((now - since) // 60))
    return st, None


def live_lines():
    # LIST-TIMEOUT (engine 12-06): agent_ctl list past 120 s on a busy laptop (25 of 288 ticks on 12-05/06) crashed the job
    # with TimeoutExpired and forge carried it as an S5 alarm. A list that does not answer is NO READ (None): the tick is
    # skipped and the idle clock is kept as it was - never "0 seats busy", which would start or feed a false alarm.
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(CC, 'agent_ctl.py'), 'list', '--json'],
                           capture_output=True, text=True, timeout=120, cwd=CC, **NOWIN)
    except (subprocess.TimeoutExpired, OSError):
        return None
    try:
        d = json.loads(r.stdout or '{}')
    except ValueError:
        d = {}
    # AUDIT-FIX 7: an object with no 'agents' (an error or status line) is no list of agents: [], never its keys
    rows = d.get('agents') if isinstance(d, dict) else d
    rows = rows if isinstance(rows, list) else []
    return [(x.get('name'), x.get('last')) for x in rows if isinstance(x, dict) and str(x.get('name', '')).startswith('phone_')]


def round_line():
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round.py'),
                            'status'], capture_output=True, text=True, timeout=120, **NOWIN)
        return (r.stdout or '').strip().splitlines()[-1][:220]
    except Exception as e:                                       # noqa: BLE001
        return 'round status not readable (%s)' % type(e).__name__


ALARM_TITLE = '[D1] PHONE-IDLE ALARM: every phone seat waits for a card'
# LEADER-ALARM (engine 12-10 09:49Z, row t_261210101833c224b7): the free phone leader's seat and its standing row
LEADER, LEADER_TITLE, LEADER_FRESH_S = 'phonelead', 'FREE-LEADER (phonelead)', 30 * 60
CARD_INSTRUMENT = "the board, read by the phone app's own rule (b4l-seat Cards.kt)"   # CARD-INSTRUMENT: not --list
HERE = os.path.dirname(os.path.abspath(__file__))


def _card_readers():
    """(rows_fn, brief_fn) - the live board and one artifact's text. Lazy: a quiet tick never pays for this import."""
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    if CC not in sys.path:                                  # cc lives in the Command Center, our readers beside us
        sys.path.insert(0, CC)
    import cc
    import phone_dispatch as PD
    hub = cc.Hub('engine')
    return (lambda: PD.board_rows(hub, statuses=('todo',)),
            lambda rel: PD.read_artifact_text(hub, rel))


PHONE_STALE_S = 7200       # a row a parked seat was given is open to any seat after 2 h: Cards.kt STALE_ASSIGN_MS


def _utc_s(stamp):
    """an ISO-8601 UTC stamp to epoch seconds, or None (pure; Cards.kt parseUtc)"""
    t = str(stamp or '').strip()
    if not t:
        return None
    try:
        import calendar
        return calendar.timegm(time.strptime(t[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, TypeError):
        return None


def phone_why(row, brief_fn, now=None):
    """'' when the phone app would take this row, else the reason it would not (pure). The app's rule, read off b4l-seat
    Cards.kt (untakenCard + the brief loop) and measured 11-22 09:1xZ (2,286 open free-lane rows -> 11 phone titles -> 10
    answered -> 1 takeable): a phone-shaped title, status todo, no evidence, a brief, a brief that reads (not empty, and
    research_feed.phone_blind: <= 12,000 chars, not a repo review), and not a fresh assignment to another seat - the app
    skips that unless the row has sat 2 h (STALE_ASSIGN_MS), which a phone's own name never counts as."""
    import research_feed as RF
    title = str(row.get('title') or '')
    if not RF.phone_shaped(title):
        return 'not a phone title'
    if str(row.get('status') or '') != 'todo':
        return 'not todo (%s)' % (str(row.get('status') or '?'),)
    if row.get('evidence'):
        return 'already answered (the row carries evidence)'
    holder = str(row.get('assignee') or '').strip()
    if holder and not holder.lower().startswith('phone'):
        sat = _utc_s(row.get('updated_at'))
        if sat is None or (now or time.time()) - sat < PHONE_STALE_S:
            return 'given to %s less than 2 h ago' % (holder,)
    rel = str(row.get('brief_rel') or '')
    if not rel:
        return 'no brief'
    body = str(brief_fn(rel) or '')
    if not body.strip():
        return 'its brief reads empty (or cannot be read)'
    return RF.phone_blind(title, body) or ''


def cards_takeable(rows_fn=None, brief_fn=None):
    """how many cards a phone seat could take at this moment BY THE APP'S OWN RULE, or None when the read fails. The count
    is the one fact that splits 'no supply' from 'no reader' (SUPPLY/CARD-INSTRUMENT, the docstring: --list said 203 while
    the app's rule found 7, then 0 as the phones took them). `rows_fn`/`brief_fn` are injected by the tests; the default
    pages the live board and reads ONE brief per phone-shaped row (~5-10 s)."""
    if rows_fn is None or brief_fn is None:
        rows_fn, brief_fn = _card_readers()
    def count():
        return len([r for r in (rows_fn() or []) if not phone_why(r, brief_fn)])
    try:
        return count()
    except Exception:                                            # noqa: BLE001 - an alarm is never held back by its own extra read
        pass
    # ONE RETRY, measured 11-22 09:5xZ: the first live read of the board failed (a hub read under load) and a single try
    # turned a 197-card episode into "the cause is NOT named". The alarm is rare; two tries cost nothing.
    try:
        time.sleep(2)
        return count()
    except Exception:                                            # noqa: BLE001 - and a second failure is reported as such
        return None


MINT_PAGE = '/api/v2/tasks?limit=1000'    # the hub page that carries the NEWEST rows (12:0xZ: 1,000 rows spanned 8 h)


def _newest_rows():
    """one board page, read for the mint age only. Lazy: a quiet tick never pays for this import."""
    if CC not in sys.path:
        sys.path.insert(0, CC)
    import cc
    return (cc.Hub('engine').call(MINT_PAGE) or {}).get('tasks') or []


def mint_age(now=None, rows_fn=None):
    """seconds since the newest PHONE-shaped card was CREATED on the board, or None when the read fails (pure with an
    injected `rows_fn`). MINT-CYCLE: the one fact this alarm was missing. It reads CREATION, not consumption: a card is
    answered within minutes of its mint and then carries evidence, so a queue count of open cards reads 0 for most of
    every cycle (measured 12:06Z: 0 open branch cards, 1 open layer card, while 240 layer cards had been made since
    03:57Z). None, never 0: 0 would read as 'a card was minted just now', which is the opposite of the truth."""
    now = time.time() if now is None else float(now)
    try:
        rows = (_newest_rows() if rows_fn is None else rows_fn()) or []
    except Exception:                                            # noqa: BLE001 - an alarm is never held back by its own extra read
        return None
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import research_feed as RF
    # AUDIT-FIX 8: a creation stamp more than a minute ahead of now (the hub's clock against this laptop's) is no evidence of
    # a mint 'just now': it is left out (decide() ignores a future stamp the same way), so the age is a real one or None
    stamps = [s for s in (_utc_s(r.get('created_at')) for r in rows
                          if RF.phone_shaped(str(r.get('title') or ''))) if s and s <= now + 60]
    if not stamps:
        return None
    return max(0.0, now - max(stamps))


def mint_note(age):
    """one clause on the alarm: when the newest phone card was minted (pure; None = unreadable)"""
    if age is None:
        return "the newest phone card's mint time could not be read"
    mins = int(max(0.0, float(age)) // 60)
    if mins:
        return 'the newest phone card was minted %d min ago' % mins
    return 'the newest phone card was minted under a minute ago'


def mint_for(busy, total, since, now, age_fn=None):
    """(the mint epoch for decide, the age for the note) or (None, None) - and NO board read at all unless the alarm is
    about to speak (pure with an injected `age_fn`). The read costs one board page (~15 s), so it is never paid on a
    quiet tick: measured, the phones are answering most of the time a batch is being eaten."""
    if not total or busy or now - float(since or now) < IDLE_S:
        return None, None
    age = (age_fn or mint_age)(now=now)
    return (None if age is None else now - age), age


def _once(fn):
    """fn, read at most once per tick: the mint read and the UNTAKEN read share one board page (~15 s); a failed read is
    remembered and raised again rather than paid twice"""
    box = {}

    def get():
        if 'v' not in box:
            try:
                box['v'] = (fn(), None)
            except Exception as e:                               # noqa: BLE001 - each reader handles its own failure
                box['v'] = (None, e)
        v, err = box['v']
        if err is not None:
            raise err
        return v
    return get


UNTAKEN_S = 1200        # UNTAKEN: the oldest open card 20 min old (the seats' wait and the no-claim window are IDLE_S)


def open_cards(rows, now):
    """the phone cards OPEN on the board, oldest first, as (created epoch, id, row) (pure). Open = a phone title, status
    todo, no evidence, and not freshly given to a non-phone holder (Cards.kt STALE_ASSIGN_MS, as phone_why). Deliberately
    NOT the brief rule (phone_blind): a card the app refuses to read is the very card this alarm is for (UNTAKEN)."""
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    import research_feed as RF
    out = []
    for r in rows or []:
        if not isinstance(r, dict) or not RF.phone_shaped(str(r.get('title') or '')):
            continue
        if str(r.get('status') or '') != 'todo' or r.get('evidence'):
            continue
        holder = str(r.get('assignee') or '').strip()
        if holder and not holder.lower().startswith('phone'):
            sat = _utc_s(r.get('updated_at'))
            if sat is None or now - sat < PHONE_STALE_S:
                continue
        made = _utc_s(r.get('created_at'))
        if made is not None:
            out.append((made, str(r.get('id') or '?'), r))
    out.sort(key=lambda x: (x[0], x[1]))
    return out


def last_phone_claim(rows, now):
    """the epoch of the newest claim a phone seat made on the page (claimed_at, whatever the row's status now), or None
    (pure). A stamp more than a minute in the future is not evidence: it is ignored, as the mint rule ignores one."""
    stamps = [_utc_s(r.get('claimed_at')) for r in rows or []
              if isinstance(r, dict) and str(r.get('assignee') or '').strip().lower().startswith('phone')]
    stamps = [s for s in stamps if s and s <= now + 60]
    return max(stamps) if stamps else None


def untaken(st, busy, total, now, rows_fn, why_fn=None):
    """-> (this rule's own state, the alarm text or None) (pure with injected readers). UNTAKEN (the docstring): every seat
    waiting for IDLE_S on the presence lines, the oldest open phone card UNTAKEN_S old, and no phone claim for IDLE_S
    (CLAIM-WINDOW) -> ONE alarm naming the oldest card. `st` holds 'wait' (the first all-waiting read), 'sent' and 'next';
    a seat at work, a fresh claim or an empty board ends the episode. The board (`rows_fn`) is read only once the seats
    have waited the window, and then not before 'next' - the earliest moment an alarm could be due (a new mint cannot make
    the oldest card older, and a new claim only pushes it later), so healthy all-waiting ticks pay ~one read per window,
    not one per tick. A read that fails names nothing (the next tick reads again). `why_fn(row)` adds the app's rule on
    the oldest card, read on the alarm only."""
    st = dict(st or {})
    if not total or busy:
        return {}, None                                          # a seat at work (or no phone listed) ends the episode
    wait = float(st.get('wait') or now)
    st['wait'] = wait
    if now - wait < IDLE_S or now < float(st.get('next') or 0):
        return st, None                                          # no board read before an alarm could be due
    try:
        rows = rows_fn() or []
    except Exception:                                            # noqa: BLE001 - an unreadable board is no news
        return st, None
    cards = open_cards(rows, now)
    claimed = last_phone_claim(rows, now)
    due = max((cards[0][0] if cards else now) + UNTAKEN_S, (claimed + IDLE_S) if claimed is not None else 0.0)
    if not cards or (claimed is not None and now - claimed < IDLE_S):
        st.pop('sent', None)                                     # quiet after a claim: a later stall speaks again
        st['next'] = due
        return st, None
    made, rid, row = cards[0]
    if now - made < UNTAKEN_S:
        st['next'] = due
        return st, None
    st['next'] = now + IDLE_S                    # a claim inside this span is still under IDLE_S old at the next read
    if st.get('sent'):
        return st, None
    st['sent'] = now
    text = ('ALARM phone cards untaken: %d phone card(s) open on the board (todo, no evidence), the oldest %s open %d min, '
            'and no phone seat has claimed a card %s while all %d seats wait for a card'
            % (len(cards), rid, int((now - made) // 60),
               ('for %d min' % int((now - claimed) // 60)) if claimed is not None
               else 'on the newest %d rows of the board' % len(rows), total))
    if why_fn is not None:
        text += '. ' + why_fn(row)
    return st, text + ". First checks: that card's brief against the app's rule (b4l-seat Cards.kt isRepoReview, TEXT_MAX), the phones' app"


def oldest_why(row, brief_fn=None):
    """one clause: what the laptop copy of the app's rule says of the oldest untaken card; a failing read says so.
    `brief_fn` is injected by the tests; the default reads that ONE brief off the hub (on the alarm only)."""
    try:
        if brief_fn is None:
            _rows, brief_fn = _card_readers()
        why = phone_why(row, brief_fn)
    except Exception as e:                                       # noqa: BLE001 - the alarm is never held back by this read
        return "its brief could not be read by the app's rule (%s: %s)" % (type(e).__name__, str(e)[:80])
    if why:
        return "the laptop copy of the app's rule says of it: " + why
    return "the laptop copy of the app's rule (research_feed) would take it, so the app and that copy disagree"


def reader_note(lines):
    """the runner's own presence line - the identity phone_keep.py publishes the queue FOR - or that it says nothing"""
    for name, last in lines or []:
        if str(name or '') == 'phone_runner':
            said = str(last or '').strip()
            return 'phone_runner says %s' % ('%r' % said[:80] if said else '(no last line)')
    return 'phone_runner is not listed'


def supply_note(cards, lines):
    """one clause on the alarm: the count, the runner's line, and WHICH fault this is (pure; `cards` None = unreadable)"""
    who = reader_note(lines)
    if cards is None:
        return 'AT THE ALARM: the cards the seats could take could not be read (' + CARD_INSTRUMENT + '), so the cause is ' \
               'NOT named here; ' + who
    if cards <= 0:
        return 'AT THE ALARM: 0 card(s) were takeable (' + CARD_INSTRUMENT + ') - THIS IS A SUPPLY FAULT; ' + who
    return ('AT THE ALARM: %d card(s) were takeable (%s) - THIS IS A READER FAULT, not a supply one; %s'
            % (cards, CARD_INSTRUMENT, who))


# NO-JUDGED-WORK (engine 11-28, LM-AIM, brief rsi-real-loop-brief.md section 6): the phones' study cards now trace to gain -
# one per open PROBLEM row, then the open SuperLeader criteria - and while the guides are frozen there is no other reading.
# When no judged question is left to ask, an idle phone is the design, not a fault. tools/lead_mastery.py writes each
# --apply pass's status (judged_work: the questions with a card out or wanting one; legacy_on: the guide reading is on);
# a FRESH status with judged_work 0 and the reading off, at an alarm where 0 cards were takeable, is the reason the seats
# wait. Cards that nobody takes stay a READER fault, questions that want cards stay a SUPPLY fault, and a stale or missing
# status names nothing - the alarm speaks as before.
AIM_STATUS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'lm_aim_status.json')
AIM_STATUS_AGE_S = 900          # lead_mastery_apply runs every 120 s: a status older than this is a stopped job, not a reading


def aim_status(path=None):
    """the last LM-AIM pass's status (lead_mastery.AIM_STATUS), or None"""
    try:
        with open(path or AIM_STATUS, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else None
    except (OSError, ValueError):
        return None


def no_judged_work(doc, cards, now):
    """the reason the phones idle by design ('no judged work: ...'), or '' when the idle is a fault to alarm (pure)"""
    if cards != 0 or not isinstance(doc, dict):
        return ''
    try:
        at = float(doc.get('at_epoch') or 0)
        work = int(doc.get('judged_work'))
    except (TypeError, ValueError):
        return ''
    if not at or now - at > AIM_STATUS_AGE_S or at > now + 60 or work != 0 or doc.get('legacy_on') is not False:
        return ''
    why = str(doc.get('why') or '').strip()
    return why if why.startswith('no judged work') else 'no judged work: ' + (why or 'LM-AIM has no judged question to ask')


def settle(st, alarm, cards, doc, now, prev_last=None):
    """-> (state, the quiet reason or ''). IDLE-IS-RED (engine 12-01 ~7:4x AM local; the admin woke to 0 of 15 phones working
    all night - this function had kept the alarm QUIET the whole time because LM-AIM had 'no judged work'): a dry supply is
    the LEADER's fault to fix, never a quiet reason, so an alarm is always sent; aim_note() carries the dry reason in its
    text. settle_quiet_dry() below keeps the old rule for reference and its plant (pure)"""
    return st, ''


def settle_quiet_dry(st, alarm, cards, doc, now, prev_last=None):
    """the pre-12-01 rule (NO-JUDGED-WORK): an alarm with no judged work is not sent; the episode restarts now and the
    cooldown keeps the last REAL alarm's time (pure). No live caller since IDLE-IS-RED."""
    why = no_judged_work(doc, cards, now) if alarm else ''
    if not why:
        return st, ''
    st = dict(st or {})
    st['since'] = now
    st.pop('sent', None)
    if prev_last is None:
        st.pop('last_alarm', None)
    else:
        st['last_alarm'] = prev_last
    st['quiet'] = why[:200]
    return st, why


def aim_note(doc, now):
    """one clause on an alarm: what the last LM-AIM pass said (pure)"""
    if not isinstance(doc, dict):
        return 'LM-AIM: no status (lead_mastery_apply has not written lm_aim_status.json)'
    age = int(max(0.0, now - float(doc.get('at_epoch') or 0)) // 60)
    return 'LM-AIM %d min ago: %s' % (age, str(doc.get('why') or '?')[:160])


def to_leader(hub, text, now=None):
    """LEADER-ALARM (engine 12-10 09:49Z): the phones-idle alarm goes to the phone leader, not engine, while that leader is
    working: it wrote a 'REPORT ' note on its standing row in the last LEADER_FRESH_S. A DM wakes it, the row keeps the note.
    Returns the row id; '' (no leader, a silent one, a read or a send that failed) leaves the alarm on engine's row."""
    now = time.time() if now is None else now
    try:
        rows = (hub.call('/api/v2/tasks?status=claimed&lane=engine&limit=300') or {}).get('tasks') or []
        rid = next((r['id'] for r in rows if str(r.get('title') or '').startswith(LEADER_TITLE)), '')
        if not rid:
            return ''
        got = hub.call('/api/v2/tasks/%s' % rid) or {}
        since = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - LEADER_FRESH_S))
        if not any(e.get('by') == LEADER and str(e.get('at') or '') >= since
                   and str((e.get('data') or {}).get('note') or '').lstrip(' `').startswith('REPORT ')
                   for e in (got.get('task') or got).get('events') or []):
            return ''
        if not (hub.call('/api/message', {'channel': 'dm:' + LEADER, 'body': text}) or {}).get('ok'):
            return ''
        hub.call('/api/v2/tasks/%s/update' % rid, {'note': text})
        return rid
    except Exception:                                                # noqa: BLE001 - the fallback below says it all
        return ''


def send(text, hub=None, title=ALARM_TITLE):
    """ALARM-ROW (engine 11-22 07:5xZ, measured): a DM from engine to engine never shows as unread (the test DM seq 82473
    and the 07:16Z alarm both read as an empty inbox), so the alarm went nowhere. It now notes ONE open engine-lane row
    (todo or claimed, by its title), or files it: the lead queue and the Stop hook both hold on an open engine-lane row.
    `title`: the alarm's own row (BURN-ESCALATE 11-28: burn_modes --escalate rides this path with its own title)."""
    if hub is None:
        sys.path.insert(0, CC)
        import cc
        hub = cc.Hub('engine')
    rid = to_leader(hub, text) if title == ALARM_TITLE else ''
    if rid:
        return rid
    open_rows = []
    for st in ('todo', 'claimed', 'blocked'):
        open_rows += [r for r in ((hub.call('/api/v2/tasks?status=%s&lane=engine&limit=300' % st) or {}).get('tasks') or [])
                      if str(r.get('title') or '').startswith(title)]
    if open_rows:
        rid = open_rows[0]['id']
    else:
        r = hub.call('/api/v2/tasks', {'title': title, 'lane': 'engine', 'fleet': 'engine', 'kind': 'build', 'difficulty': 1})
        rid = (r or {}).get('id') or ((r or {}).get('task') or {}).get('id')
        if not rid:
            raise RuntimeError('the board did not create the alarm row')
    hub.call('/api/v2/tasks/%s/update' % rid, {'note': text})
    return rid


def main(argv):
    if '--selftest' in argv:
        return selftest()
    try:
        st = json.load(open(STATE, encoding='utf-8'))
    except (OSError, ValueError):
        st = {}
    ust = st.pop('untaken', None) if isinstance(st, dict) else None   # UNTAKEN: its own episode, apart from the idle rule's
    ust = ust if isinstance(ust, dict) else {}
    first = live_lines()
    if first is None:                                           # LIST-TIMEOUT: no read, no verdict, state untouched
        print('phones: agent_ctl list did not answer in 120 s (the laptop is busy): this tick is skipped, the idle clock kept')
        return 0
    busy, total = seats(first)
    now = time.time()
    rows_once = _once(_newest_rows)                             # one board page per tick, shared by both rules
    minted, minted_age = mint_for(busy, total, st.get('since'), now,   # MINT-CYCLE: the board read only when about to speak
                                  lambda now=None: mint_age(now=now, rows_fn=rows_once))
    prev_last = st.get('last_alarm')
    st, alarm = decide(st, busy, total, now, minted)
    quiet = ''
    if alarm:
        lines = live_lines() or first                           # SUPPLY: the runner's own line travels with the alarm
        cards = cards_takeable()
        doc = aim_status()
        st, quiet = settle(st, alarm, cards, doc, now, prev_last)   # NO-JUDGED-WORK: idle by design is no alarm
    if quiet:
        print('phones: %d of %d seats at work - idle by design, not a fault: %s' % (busy, total, quiet))
    elif alarm:
        text = (alarm + '. ' + supply_note(cards, lines) + '. ' + aim_note(doc, now) + '. ' + mint_note(minted_age)
                + '. The round: ' + round_line() + '. First checks: the funnel brake (vitals.funnel_brake), the feeds\' rooms (round.py), the phones\' app.')
        try:
            send(text)
        except Exception as e:                                   # noqa: BLE001 - an unsent alarm is sent again next tick
            st.pop('sent', None)
            print('ALARM not sent (%s): %s' % (type(e).__name__, text))
        else:
            print(text)
    else:
        print('phones: %d of %d seats at work%s' % (busy, total, (' (all waiting since %s)' % time.strftime('%H:%MZ', time.gmtime(st['since']))) if st.get('since') else ''))
    ust, utext = untaken(ust, busy, total, now, rows_once, oldest_why)   # UNTAKEN: open cards nobody claims
    if utext:
        try:
            send(utext)
        except Exception as e:                                   # noqa: BLE001 - an unsent alarm is sent again next tick
            ust.pop('sent', None)
            ust.pop('next', None)                                # ... at the NEXT tick, not a window later
            print('ALARM not sent (%s): %s' % (type(e).__name__, utext))
        else:
            print(utext)
    if ust:
        st['untaken'] = ust
    if total:
        st['seats'] = [total, round(now)]                       # GOAL-CARDS: judge_audit_cards keeps one goal card open per seat
    tmp = STATE + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(st, f)
    _safe_replace(tmp, STATE)
    return 0


def selftest():
    ok, n = 0, 0

    def t(cond, what):
        nonlocal ok, n
        n += 1
        ok += 1 if cond else 0
        print(('ok   ' if cond else 'FAIL ') + what)
    idle = [('phone_honor', '5 of 5 seat(s) waiting for a card | x'), ('phone_s23', '5 of 5 seat(s) waiting for a card'),
            ('phone_s7', '5 of 5 seat(s) waiting for a card')]
    t(seats(idle) == (0, 15) and seats([('phone_s7', '4 of 5 seat(s) answering [D3] RSI-CARD x')]) == (4, 5),
      'the presence lines read as busy / total (the 11-22 05:4xZ lines: 0 of 15)')
    st, a = decide({}, 0, 15, 1000.0)
    t(a is None and st['since'] == 1000.0, 'the first all-waiting read starts an episode, no alarm yet')
    st, a = decide(st, 0, 15, 1000.0 + 300)
    t(a is None, 'five minutes in: no alarm yet')
    st, a = decide(st, 0, 15, 1000.0 + 660)
    t(a and a.startswith('ALARM phones idle: all 15') and '(11 min)' in a, 'ten minutes all waiting: one ALARM')
    st2, a2 = decide(st, 0, 15, 1000.0 + 1200)
    t(a2 is None, 'the same episode alarms once')
    st3, a3 = decide(st2, 3, 15, 1000.0 + 1300)
    t('since' not in st3 and 'sent' not in st3 and st3.get('last_alarm') == 1000.0 + 660 and a3 is None,
      'any answering seat ends the episode (the last alarm time stays, for the cooldown)')
    t(decide({}, 0, 0, 1000.0) == ({}, None), 'no phone listed is the guard\'s matter, not this alarm')
    s4, a4 = decide(st3, 0, 15, 1000.0 + 2000)
    s4, a4 = decide(s4, 0, 15, 1000.0 + 2700)
    t(a4 is None, 'ALARM-COOLDOWN: a second episode within 2 h of the alarm stays quiet')
    s5, a5 = decide(s4, 0, 15, 1000.0 + 2000 + 3700)
    t(bool(a5) and 'ALARM phones idle' in a5, 'ALARM-COOLDOWN: but an episode past an hour alarms anyway (a real stall)')
    # MINT-CYCLE (forge 11-22 12:0xZ, row t_261122120820631654): the phones' cards arrive in BATCHES about 30 min apart -
    # every creation minute on the board today: 03:57 8 | 07:25 5 | 07:55 11 + 07:56 29 | 08:55 16 + 08:56 20 | 09:26 32 |
    # 09:55 17 | 10:26 29 | 10:55 29 | 11:25 20 | 11:55 18 (~50 cards/h) - and one answer makes eight cards, so a batch is
    # 3-4 answers per tick. At 12:06Z the phone class was 0 open branch cards and 1 open layer card: 'all seats waiting' is
    # the NORMAL state between batches, and a rule that alarms on it reads a correlate, not the fault.
    s6, a6 = decide({}, 0, 15, 1000.0)
    s6, a6 = decide(s6, 0, 15, 1000.0 + 660, minted=1000.0 + 600)
    t(a6 is None and s6['since'] == 1000.0 + 600,
      'MINT-CYCLE: a card minted 10 min into the wait restarts the episode, no alarm (the batch cadence)')
    s7, a7 = decide(s6, 0, 15, 1000.0 + 660 + 400, minted=1000.0 + 600)
    t(a7 is None, 'MINT-CYCLE: 6 min after that mint the seats are still inside the feed\'s own cycle')
    s8, a8 = decide(s7, 0, 15, 1000.0 + 600 + 660, minted=1000.0 + 600)
    t(bool(a8) and 'ALARM phones idle' in a8,
      'MINT-CYCLE: 11 min after the mint with nothing new is a real gap - the alarm speaks again')
    s9, a9 = decide({}, 0, 15, 1000.0)
    s9, a9 = decide(s9, 0, 15, 1000.0 + 660, minted=1000.0 + 4000)
    t(bool(a9) and 'ALARM phones idle' in a9, 'MINT-CYCLE: a mint stamped in the future is ignored, not obeyed')
    hits = []

    def _age(now=None):
        hits.append(1)
        return 600.0
    t(mint_for(3, 15, 1000.0, 2000.0, _age) == (None, None) and not hits,
      'MINT-CYCLE: a quiet tick (a seat answering) pays no board read')
    t(mint_for(0, 15, 1000.0, 1300.0, _age) == (None, None) and not hits,
      'MINT-CYCLE: nor does an all-waiting read under IDLE_S')
    t(mint_for(0, 15, 1000.0, 1700.0, _age) == (1100.0, 600.0) and hits,
      'MINT-CYCLE: the board read is paid only when the alarm is about to speak')
    fresh = [{'title': 'RSI-CARD RS123456 Branch: x', 'created_at': '2026-11-22T11:55:49Z'},
             {'title': '[D3] FREE-REVIEW y: a review', 'created_at': '2026-11-22T12:30:00Z'}]
    t(mint_age(now=_utc_s('2026-11-22T12:05:49Z'), rows_fn=lambda: fresh) == 600,
      'MINT-CYCLE: the age is the newest PHONE card\'s creation, not the newest row (a FREE-REVIEW minted later does not count)')
    t(mint_age(now=1.0, rows_fn=lambda: []) is None and mint_age(now=1.0, rows_fn=lambda: 1 / 0) is None,
      'MINT-CYCLE: no phone card or a failing read is None, never 0 (which would read as a mint just now)')
    t('minted 6 min ago' in mint_note(360) and 'under a minute' in mint_note(5)
      and 'could not be read' in mint_note(None),
      'MINT-CYCLE: the alarm says when the newest card was minted')
    calls = []

    class _H:
        def __init__(self, existing):
            self.existing = existing

        def call(self, path, payload=None):
            calls.append((path, payload))
            if path.startswith('/api/v2/tasks?status=todo'):
                return {'tasks': self.existing}
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': []}
            if path == '/api/v2/tasks':
                return {'ok': True, 'task': {'id': 't_alarm_new'}}               # the board's real create shape
            return {'ok': True}
    t(send('ALARM x', hub=_H([])) == 't_alarm_new' and calls[-1] == ('/api/v2/tasks/t_alarm_new/update', {'note': 'ALARM x'}),
      'ALARM-ROW: no open alarm row: one is filed (the board\'s {ok, task} answer) and the alarm is its note')
    calls.clear()
    t(send('ALARM y', hub=_H([{'id': 't_open', 'title': ALARM_TITLE}])) == 't_open'
      and not any(p == '/api/v2/tasks' for p, _ in calls), 'ALARM-ROW: an open alarm row gets a note, no second row')

    class _HL:
        def __init__(self, age_s, by=LEADER, ok=True):
            self.at = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - age_s))
            self.by, self.ok = by, ok

        def call(self, path, payload=None):
            calls.append((path, payload))
            if path.startswith('/api/v2/tasks?status=claimed'):
                return {'tasks': [{'id': 't_lead', 'title': LEADER_TITLE + ': phone pool report notes'}]}
            if path == '/api/v2/tasks/t_lead':
                return {'task': {'id': 't_lead', 'events': [{'by': self.by, 'at': self.at,
                                                             'data': {'note': 'REPORT x | phones | 3 of 23'}}]}}
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': [{'id': 't_open', 'title': ALARM_TITLE}]}
            if path == '/api/v2/tasks':
                return {'ok': True, 'id': 't_new'}
            return {'ok': self.ok}

    def sent_to(hub, title=ALARM_TITLE):
        calls.clear()
        rid = send('ALARM z', hub=hub, title=title)
        return rid, [p['channel'] for p_, p in calls if p_ == '/api/message'], [p_ for p_, p in calls if p_.endswith('/update')]
    t(sent_to(_HL(120)) == ('t_lead', ['dm:phonelead'], ['/api/v2/tasks/t_lead/update']),
      'LEADER-ALARM: a leader that reported 2 min ago gets the DM and the note, engine\'s row gets nothing')
    t(sent_to(_HL(3600)) == ('t_open', [], ['/api/v2/tasks/t_open/update']),
      'LEADER-ALARM: a leader silent for an hour: the alarm stays on engine\'s row')
    t(sent_to(_HL(120, by='engine'))[0] == 't_open', 'LEADER-ALARM: another writer\'s REPORT note is not the leader')
    t(sent_to(_HL(120, ok=False)) == ('t_open', ['dm:phonelead'], ['/api/v2/tasks/t_open/update']),
      'LEADER-ALARM: a DM the hub refuses falls back to engine\'s row, never a lost alarm')
    t(sent_to(_HL(120), title='[D1] BURN ESCALATE')[1] == [], 'LEADER-ALARM: another alarm\'s title is not routed')
    # SUPPLY (forge 11-22, row t_2611220810578ef9a6): the count splits "no supply" from "no reader", and the 11-22
    # 08:5xZ episode was the second kind with 197 cards takeable.
    t(supply_note(197, idle).startswith('AT THE ALARM: 197 card(s) were takeable') and 'READER FAULT' in supply_note(197, idle),
      'SUPPLY: cards takeable while every seat waits is a READER fault (the 08:5xZ reading: 197 against 15 of 15)')
    t('SUPPLY FAULT' in supply_note(0, idle) and 'READER' not in supply_note(0, idle),
      'SUPPLY: no card takeable is the supply fault')
    t('could not be read' in supply_note(None, idle) and 'NOT named' in supply_note(None, idle),
      'SUPPLY: an unreadable count names no cause instead of guessing one')
    t(reader_note([('phone_runner', ''), ('phone_s7', '5 of 5 seat(s) waiting for a card')]) == 'phone_runner says (no last line)'
      and 'no last line' in supply_note(197, [('phone_runner', None)]),
      'SUPPLY: the runner that says nothing is named as saying nothing (the 09:14Z row: no last line)')
    t(reader_note([('phone_s7', '5 of 5 seat(s) waiting for a card')]) == 'phone_runner is not listed',
      'SUPPLY: an absent runner row is said out loud')
    def _row(title, brief_rel='b/x.md', **kw):
        return dict({'id': 't_x', 'title': title, 'status': 'todo', 'evidence': [], 'brief_rel': brief_rel}, **kw)
    RS = 'RSI-CARD RS123456 Branch: a card the app takes'
    takeable = [_row(RS), _row('RSI-CARD RS123456 Branch: another')]
    rows = takeable + [
        _row('[D3] FREE-REVIEW x: an independent review'),                     # CARD-INSTRUMENT: 197 of these were --list's count
        _row(RS, status='claimed'), _row(RS, evidence=[{'type': 'run'}]), _row(RS, brief_rel=''),
        _row('RSI-CARD RS123456 Branch: an 82 KB brief', brief_rel='b/module-spec.md')]
    briefs = {'b/x.md': 'a card, in the phone\'s own words', 'b/module-spec.md': 'x' * 13000 + ' selftest ocr mutant'}
    t(cards_takeable(lambda: rows, lambda rel: briefs.get(rel, '')) == 2,
      'CARD-INSTRUMENT: only the app\'s rule counts - 2 takeable of 8 rows; 197 FREE-REVIEW rows and 0 phone cards is a SUPPLY fault')
    t(cards_takeable(lambda: [_row('[D3] FREE-REVIEW x: an independent review')] * 197, lambda rel: 'y') == 0,
      'CARD-INSTRUMENT: a board of 197 FREE-REVIEW rows and no phone card reads as 0 cards (the 09:1xZ episode)')
    t(cards_takeable(lambda: [], lambda rel: '') == 0 and cards_takeable(lambda: 1 / 0, lambda rel: '') is None,
      'SUPPLY: an empty board is 0, and a failing read is None (never 0, which would blame the supply)')
    seen = []

    def _flaky():
        seen.append(1)
        if len(seen) == 1:
            raise OSError('the hub was busy')
        return takeable
    t(cards_takeable(_flaky, lambda rel: 'z') == 2 and len(seen) == 2,
      'SUPPLY: one flaky read is retried (measured 09:5xZ: the first live read failed and named no cause)')
    # FREE-PLANTS tools-phone-idle-alarm (row t_2611231755142299cf): the four PROVEN plants of
    # atlas/current/audit/atlas-current-audit-free-mutate-tools-phone-idle-alarm.md - each kills its own named mutant.
    t(mint_age(now=_utc_s('2026-11-22T12:05:49Z'), rows_fn=lambda: fresh + [{'title': 'RSI-CARD RS000007 Branch: older', 'created_at': '2026-11-22T11:45:49Z'}]) == 600,
      'MINT-AGE: the age reads the NEWEST phone card (max), not the oldest')
    t(mint_for(0, 15, 1000.0, 1600.0, _age) == (1000.0, 600.0),
      'MINT-READ: a wait of exactly IDLE_S pays the board read (< IDLE_S ends early, not <=)')
    class _HB:
        def __init__(self):
            self.seen = []
        def call(self, path, payload=None):
            self.seen.append(path)
            if path.startswith('/api/v2/tasks?status=blocked'):
                return {'tasks': [{'id': 't_b', 'title': ALARM_TITLE}]}
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': []}
            if path == '/api/v2/tasks':
                return {'ok': True, 'task': {'id': 't_wrong'}}
            return {'ok': True}
    t(send('ALARM b', hub=_HB()) == 't_b',
      'ALARM-ROW: a blocked alarm row is still an open one (PLANT-M9)')
    t(phone_why(_row(RS, assignee='forge', updated_at='2026-11-22T10:00:00Z'),
                  lambda rel: 'a card, in the phone\'s own words', now=_utc_s('2026-11-22T12:00:00Z')) == '',
      'HOLDER-2H: an assignment that sat EXACTLY 2 h is open to any seat again (< PHONE_STALE_S, not <=)')
    # NO-JUDGED-WORK (engine 11-28, LM-AIM; red before: the alarm called every such idle a SUPPLY FAULT)
    _aim = {'at_epoch': 5000.0, 'judged_work': 0, 'legacy_on': False, 'why': 'no judged work: 0 questions open'}
    t(no_judged_work(_aim, 0, 5100.0).startswith('no judged work') and no_judged_work(_aim, 2, 5100.0) == ''
      and no_judged_work(dict(_aim, judged_work=1), 0, 5100.0) == '' and no_judged_work(_aim, 0, 5000.0 + 3600) == ''
      and no_judged_work(dict(_aim, legacy_on=True), 0, 5100.0) == '' and no_judged_work(None, 0, 5100.0) == '',
      'NO-JUDGED-WORK: a fresh LM-AIM status with no judged question and 0 takeable cards is the reason; takeable cards, '
      'questions that want cards, a stale status or the guide reading on are not')
    _q, _w = settle_quiet_dry({'since': 4000.0, 'sent': 5100.0, 'last_alarm': 5100.0}, 'ALARM x', 0, _aim, 5100.0, 900.0)
    t(_w.startswith('no judged work') and _q['since'] == 5100.0 and 'sent' not in _q and _q['last_alarm'] == 900.0
      and settle_quiet_dry({'a': 1}, 'ALARM x', 3, _aim, 5100.0, 900.0) == ({'a': 1}, ''),
      'NO-JUDGED-WORK (the old rule, kept for reference): a quiet episode restarts now and keeps the last real alarm')
    t(settle({'since': 4000.0}, 'ALARM x', 0, _aim, 5100.0, 900.0) == ({'since': 4000.0}, ''),
      'IDLE-IS-RED (12-01): a dry supply never quiets the alarm - it is the leader\'s to refill (red on master: quiet)')
    # UNTAKEN (engine 11-28, the 02:51-03:13Z 11-29 episode): 12 REVIEW-CARD cards open, every seat waiting, no phone claim
    _now = _utc_s('2026-11-29T03:16:00Z')

    def _iso(x):
        return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(x))
    _cards = [{'id': 't_card%02d' % i, 'title': '[D3] RSI-CARD RS6%05d Branch REVIEW-CARD: t_x' % i, 'status': 'todo',
               'evidence': [], 'assignee': '', 'brief_rel': 'b/r.md', 'created_at': _iso(_now - 1500 + i)} for i in range(12)]

    def _claim(at, who='phone_s23'):
        return {'id': 't_done', 'title': '[D3] RSI-CARD RS600099 Branch REVIEW-CARD: t_y', 'status': 'done',
                'evidence': [{'type': 'run'}], 'assignee': who, 'created_at': _iso(at - 5), 'claimed_at': _iso(at)}
    _old = _cards + [_claim(_now - 1800)]
    u1, ua = untaken({'wait': _now - 1500}, 0, 15, _now, lambda: _old)
    t(bool(ua) and ua.startswith('ALARM phone cards untaken: 12 phone card(s)') and 't_card00 open 25 min' in ua
      and 'for 30 min' in ua and u1.get('sent') == _now,
      'UNTAKEN: 12 open cards 25 min old, the newest phone claim 30 min ago, every seat waiting 25 min: ONE alarm naming the oldest')
    u2, ub = untaken(u1, 0, 15, _now + 300, lambda: _old)
    t(ub is None and u2.get('sent') == _now, 'UNTAKEN: the same episode alarms once')
    u3, uc = untaken(u1, 0, 15, _now + 1200, lambda: _cards + [_claim(_now + 900)])
    t(uc is None and 'sent' not in u3 and u3.get('wait') == _now - 1500 and u3.get('next') == _now + 900 + IDLE_S,
      'UNTAKEN: at the next read a claim 5 min old is no alarm, and it ends the episode (quiet after a claim)')
    _seen = []

    def _counted():
        _seen.append(1)
        return _cards + [_claim(_now + 900)]
    t(untaken(u3, 0, 15, _now + 1440, _counted)[1] is None and not _seen
      and untaken(u3, 0, 15, _now + 1500, _counted)[1] and _seen == [1],
      'UNTAKEN: no board read before an alarm could be due (the claim + 10 min), then one read and the new stall speaks')
    _after = _cards + [_claim(_now + 100)]
    u4, ud = untaken(u1, 0, 15, _now + 600, lambda: _after)
    u5, ue = untaken(u4, 0, 15, _now + 900, lambda: _after)
    t(ud is None and 'sent' not in u4 and bool(ue) and 'for 13 min' in ue and u5.get('sent') == _now + 900,
      'UNTAKEN: the read after an alarm comes IDLE_S later, so a claim 100 s after it still ends the episode and the '
      'stall after that claim speaks (a read 20 min later finds the claim past the window and never ends the episode)')
    t(untaken({'wait': _now - 1500}, 0, 15, _now, lambda: _cards + [_claim(_now - 300)])[1] is None,
      'UNTAKEN: a claim 5 min ago with the same 12 cards: no alarm')
    t(untaken({'wait': _now - 1500}, 0, 15, _now, lambda: _cards + [_claim(_now - 300, who='vega')])[1],
      'UNTAKEN: only a PHONE seat\'s claim counts (vega took one card; the phones took none)')
    _read = []

    def _rows():
        _read.append(1)
        return _old
    t(untaken({'wait': _now - 1500}, 3, 15, _now, _rows) == ({}, None) and untaken({}, 0, 0, _now, _rows) == ({}, None)
      and untaken({'wait': _now - 599}, 0, 15, _now, _rows)[1] is None and not _read
      and untaken({'wait': _now - 600}, 0, 15, _now, _rows)[1] and _read == [1],
      'UNTAKEN: a seat at work ends it, no phone listed is no alarm, no board read before the seats waited 10 min '
      '(IDLE_S), and a wait of exactly IDLE_S pays the read')
    t(untaken({'wait': _now - 1500}, 0, 15, _now, lambda: [dict(c, created_at=_iso(_now - 600)) for c in _cards])[1] is None,
      'UNTAKEN: cards 10 min old are inside the window - no alarm')
    t(untaken({'wait': _now - 1500}, 0, 15, _now, lambda: 1 / 0) == ({'wait': _now - 1500}, None),
      'UNTAKEN: an unreadable board names nothing and keeps the episode')
    _shut = [dict(_cards[0], evidence=[{'type': 'run'}]), dict(_cards[1], status='claimed'),
             dict(_cards[2], assignee='forge', updated_at=_iso(_now - 60)), dict(_cards[3], title='[D3] FREE-REVIEW x: y'),
             dict(_cards[4], assignee='phone_s7')]
    t([c[1] for c in open_cards(_shut, _now)] == ['t_card04'],
      'UNTAKEN: open = a phone title, todo, no evidence, not freshly given to a non-phone holder (a phone holder stays open)')
    t('repo review' in oldest_why(_cards[0], lambda rel: 'a review of 7552911a: run the selftest, then ocr, then the mutant')
      and 'disagree' in oldest_why(_cards[0], lambda rel: 'the whole card, in plain words')
      and 'could not be read' in oldest_why(_cards[0], lambda rel: 1 / 0),
      'UNTAKEN: the oldest card\'s reason is the app\'s rule in one clause (a repo review), a disagreement, or a failed read')
    print('PHONE IDLE ALARM SELFTEST: %d of %d' % (ok, n))
    return 0 if ok == n else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
