#!/usr/bin/env python3
"""vitals.py - the SuperLeader's EYES: how well the system turns its resources into gains, measured (engine, 11-21).

The admin, 11-21 23:0xZ: the goal is engine seeing and controlling all, not waiting to be told. Measured that night: the
admin saw the phones idle twice before engine did, and every fault engine fixed was found by hand - the card stalled 4 h
on a cold compile, the GPU busy 28 % of a 50 % cap, 70 % of confirm runs spent on twins of losers, a round that could not
end, a study supply sized for 9 of 15 seats, half the hunt turns feeding a closed gate, a study->hunt bridge dead since
11-13, study answers that were numerology. None was a crash: each was an EFFICIENCY fault no liveness check sees.

Each meter is a measured value, a target, a state (GREEN / AMBER / RED), why, and its source. A meter that cannot read
its source says so (AMBER, 'unreadable: ...'); one blind meter never blinds the rest. Reads only (the history file aside).

    python -X utf8 -B tools/vitals.py                  the reading, reds first
    python -X utf8 -B tools/vitals.py --json
    python -X utf8 -B tools/vitals.py --record         also append the reading to ~/B4L/agents/engine/vitals.jsonl (the job)
    python -X utf8 -B tools/vitals.py --fast           skip the slow meters (the GPU sample, the agent table)
    python -X utf8 -B tools/vitals.py --selftest       every meter's rule on planted readings: tonight's faults go RED
"""
import calendar
import collections
import glob
import json
import math
import os
import re
import subprocess
import sys
import time
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HOME = os.path.expanduser('~')
HISTORY = os.path.join(HOME, 'B4L', 'agents', 'engine', 'vitals.jsonl')
CPU_LEDGER = os.path.join(HOME, 'B4L', 'gate', 'cpu_off_refusals.jsonl')
SHIP_LOG = os.path.join(ROOT, 'studies', 'out', 'ship_log.jsonl')
CC = os.path.join(HOME, 'B4L_CommandCenter')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}

GREEN, AMBER, RED = 'GREEN', 'AMBER', 'RED'
ORDER = {RED: 0, AMBER: 1, GREEN: 2}

# targets (each with the measured fault it would have caught)
DUTY_CAP = 25.0          # the LAPTOP card's cap: the admin 12-01 ~5:3x PM local "lower the gpu usage on the laptop to 25%" (was 50)
DUTY_LOW = 17.5          # under this with card work waiting: the card is underused (was 35 under a 50 % cap)
DUTY_SLACK = 1.0         # DUTY-CAP-TIGHT: points over the cap an hour may read before it is AMBER (the stream's precision)
STALL_MIN = 45.0         # no card line this long with runs waiting (a hunt box is 30 min): stalled (4 h on 11-21)
TRUNK_AMBER_H, TRUNK_RED_H = 48.0, 96.0
SHIP_AMBER_H, SHIP_RED_H = 36.0, 72.0
CONFIRM_RED_H = 24.0     # the oldest running confirm (b1794922118 waited 4.4 days)
TWIN_RED = 0.5           # share of waiting confirm runs that are null twins (70 % before TWINS-ON-DEMAND)
SEATS_RED = 0.5          # share of phone seats at work
# METER-AGREE (engine 11-23 05:4xZ, measured: vitals said AMBER under 8 GB and RED never, harness AMBER under 6 and RED
# under 3, the card hot at 83 C here and 82 C there - two meters, two states for one machine): the limits are harness's
# own (each carries its reason there), read from one place so they can never drift apart again.
try:
    from harness import RAM_AMBER_GB, RAM_RED_GB, CARD_TEMP_RED as _CARD_TEMP_RED, LANE_QUIET_S
except Exception:                                                   # noqa: BLE001 - a broken harness never blinds vitals
    RAM_AMBER_GB, RAM_RED_GB, _CARD_TEMP_RED, LANE_QUIET_S = 3.0, 2.0, 82.0, 6 * 3600   # RAM-FLOOR-3: the admin's 3 GB floor
NUMEROLOGY_RED = 0.5     # share of recent study titles that set a knob from a source number (6/6 on 11-21)
KNOB_IN_TITLE = re.compile(r'(?i)\b(?:WT[_ ]?N\d|WT[_ ]SIG|WT[_ ]CIK|CFG[_ ]SCALE|TP[_ ]LEVEL|TP[_ ]SCALE|TPL)\b')
SEATS_RE = re.compile(r'(\d+) of (\d+) seat\(s\) (answering|waiting)')


def meter(name, value, target, state, why, source, **facts):
    m = {'name': name, 'value': value, 'target': target, 'state': state, 'why': why, 'source': source}
    if facts:
        m['facts'] = facts                                          # HANDS: the numbers an action decides on
    return m


def blind(name, source, e):
    return meter(name, None, '', AMBER, 'unreadable: %s' % (str(e)[:120] or type(e).__name__), source)


# SHAPE-TRUST (engine_helper2 11-29, row t_26112823435952477f - PROBLEM tools/vitals.py, 12 failures in 7 d): five of the eleven
# landings CODEX-VERIFY failed on this file (PAUSED-NOT-RED, DEAD-LINKS-NET, LINK-HELD, ONE-PLACE, PHONE-SEATS-STALE) read a JSON file
# and called .get on it, so a file holding [], 1 or null crashed the meter - and a meter that raises takes the whole hourly reading
# with it, since reading() builds all of them in one expression. Every meter already counts OSError and ValueError as 'unreadable';
# a root that is no object is the same thing. Read a file you will .get on through this.
def load_object(path):
    """the JSON object in `path`; OSError if it cannot be read, ValueError (counted as unreadable by every reader here) when the
    file holds anything but an object"""
    with open(path, encoding='utf-8') as f:
        d = json.load(f)
    if not isinstance(d, dict):
        raise ValueError('not a JSON object (%s)' % type(d).__name__)
    return d


# PAUSED-NOT-RED (ENGINE-RSI 11-24): the admin paused the free fleet's loops for six hours (14 jobs, enabled false with a
# PAUSED why). The card then idles and stage 2 stops ON PURPOSE, yet gpu_duty, card_moves and stage2_days read RED - the
# vitals told engine to fix what the admin had stopped. A meter whose feeding jobs are ALL disabled reads AMBER, says
# PAUSED with the job's own why, and keeps its old reason; it turns red again the moment a feeder is enabled.
JOBS_FILE = os.path.join(HOME, 'B4L', 'jobs', 'jobs.json')
PAUSE_FED = {'gpu_duty': ('forge_gpu_coin_loop', 'loop_v2_tick'), 'card_moves': ('forge_gpu_coin_loop', 'loop_v2_tick'),
             # PAUSE-FED-LIVE (engine 11-30): the tick runs stage 2 inline too (loop_v2_stage2 is off as its duplicate)
             'stage2_days': ('loop_v2_stage2', 'loop_v2_tick'),
             # SUPPLY-GATE: the free lane's own feeders - both are the jobs that post free cards (engine's 1000 feed and
             # forge's half); while they are off, a seat with nothing to take is the admin's pause, not a red to fix
             'seat_wait': ('engine_1000_feed', 'forge_feed'),
             # 11-25 03:3xZ: phone_seats read RED 1 of 15 during the admin's pause - the same two feeders post the cards
             # the phone seats take, so with both off an idle phone is the pause, not a fault
             # PAUSE-FED-LIVE (engine 11-30): the study path (lead_mastery_apply) feeds the phones now; with it on, idle
             # phones are a supply fault to fix, not a pause (both old feeds are off as measured junk since 11-29)
             'phone_seats': ('engine_1000_feed', 'forge_feed', 'lead_mastery_apply'),
             # PAUSE-AMBER (11-25 06:1xZ): 'no research posting line in 2 h' is the loop tick the admin paused (23:21Z)
             'research_posting': ('loop_v2_tick',),
             # TRUNK-PAUSED (engine 11-28 4:5x PM local): the trunk moves only through the loop's confirms; with the loop
             # tick off on the admin's FREE-FLEET-FREEZE, 'the trunk last moved 48 h ago' is the freeze, and the hold
             # offered it as work
             'trunk_moves': ('loop_v2_tick',)}
# TRUNK-CARD-PAUSED (engine_helper2 12-04, row t_261204061527bd4459): PAUSE_FED reads a meter PAUSED only when ALL its feeders are
# off. The trunk's feeders are a CHAIN, not alternatives: the tick picks the arms and a confirm runs on the card, so ONE of them
# off stops it. Measured 12-04 12:2xZ: forge_gpu_coin_loop off (engine's RECENT-HUNT stop 12-03, the card serves the hunt), the
# tick on and logging 'the card cannot serve them' every ten minutes, no loop batch started after 12-03 03:30Z, and the trunk
# 106 h old - RED, and a lead was told to fix a hunt engine had started.
PAUSE_ANY = {'trunk_moves': ('loop_v2_tick', 'forge_gpu_coin_loop')}
# PAUSE-AMBER: an AMBER of these, fed only by paused jobs, reads PAUSED too (the hold offered research_posting as work).
# Not seat_wait: a seat idle beside open cards it could take is a fault the pause does not explain.
PAUSE_AMBER = {'gpu_duty', 'card_moves', 'stage2_days', 'phone_seats', 'research_posting', 'trunk_moves'}


def _why_paused(job):
    """AUDIT-FIX (12-03, t_26120317373663cdde): the job's OWN reason - why_paused whenever the writer SET the field
    (even to ''), else why. An `or` chain read a deliberate empty why_paused as missing and printed the job's old why
    line, so the meter named a pause nobody had written."""
    for key in ('why_paused', 'why'):
        if job.get(key) is not None:
            return str(job.get(key))
    return ''


def paused_jobs(path=JOBS_FILE):
    """{job name: its why} for every disabled job in the runner's file; {} when it cannot be read"""
    try:
        jobs = json.load(open(path, encoding='utf-8')).get('jobs') or []
        return {str(j.get('name')): _why_paused(j) for j in jobs
                if isinstance(j, dict) and str(j.get('enabled', True)).lower() in ('false', '0', 'none')}
    except (OSError, ValueError, AttributeError, TypeError):       # CODEX-VERIFY: {"jobs": 1} is unreadable, not a crash
        return {}


def _short_why(text, n=90):
    """a why cut to n chars for the one-line meter: a long one keeps its head AND tail, so two distinct reasons that
    share their first 90 chars still read apart (AUDIT-FIX 12-03, t_26120317373663cdde)"""
    if len(text) <= n:
        return text
    tail = min(20, n // 4)
    return text[:n - tail - 3] + '...' + text[-tail:]


def paused_view(ms, paused):
    """the meters, a RED fed only by paused jobs turned AMBER 'PAUSED' (pure)"""
    for m in ms:
        feed = PAUSE_FED.get(m.get('name'))
        off = list(feed) if feed and all(j in paused for j in feed) else []
        off += [j for j in PAUSE_ANY.get(m.get('name'), ()) if j in paused and j not in off]      # engine 17:24Z: both lists name feeders, never one or the other
        hit = m.get('state') == RED or (m.get('state') == AMBER and m.get('name') in PAUSE_AMBER and not m.get('paused'))
        if off and hit:
            m['state'] = AMBER
            m['paused'] = True
            # AUDIT-FIX 12-03: dedupe on the WHOLE reason and shorten after - `dict.fromkeys(reason[:90])` collapsed two
            # feeders whose lines shared their first 90 chars into one why, hiding that a second feeder was off
            whys = [_short_why(w) for w in dict.fromkeys(str(paused[j]) for j in off)]
            m['why'] = 'PAUSED (%s off: %s) - while on it read: %s' % (', '.join(off), ' | '.join(whys), m.get('why') or '')
    return ms


def layers_held(path=None):
    """PHONE-HELD (forge 12-01, row t_2612010608110e1651): the reason a WRITTEN hold freezes the phone card sources, or ''
    - loop_v2's own file and its own reader (loop_v2.layers_off), never a second copy of the rule. loop_v2.tick_due says
    the same thing in words ('no phone card source exists while it holds', loop_v2.py:7692), so the meter and the tick
    cannot disagree about what the hold means."""
    try:
        _tools()
        import loop_v2
        return str(loop_v2.layers_off(path) or '')
    except Exception:                                               # noqa: BLE001 - no reader: no hold claimed, the old why
        return ''


# AIM-DRY-BY-DESIGN (engine 12-01 ~1:5x AM local, row t_261201062539309d8e; the meter change decided off forge's measurement
# of 06:07-06:22Z on t_2612010608110e1651): LM-AIM draws its questions from the open PROBLEM rows and the open SuperLeader
# criteria, each searched once a day, so when every live question is held there is nothing to post and 14 waiting seats are
# the design, not a fault. lead_hold acts on RED, so that red cost a lead turn an hour. The pass's own status is already
# written every 150 s (lead_mastery.AIM_STATUS) and read by two tools (phone_idle_alarm.no_judged_work, lead_queue.from_aim);
# vitals now reads it too, with the same clauses, so the three cannot drift apart on one file.
AIM_STATUS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'lm_aim_status.json')
AIM_DRY_AGE_S = 1800        # the decision: older than 30 min is a feeder that is down, never a designed dry hour
# PHONE-FILL (engine 12-03, row t_2612031345525a339a): the audit loop's own status, written each run by tools/judge_audit_cards.py
AUDIT_STATUS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine_helper', 'state', 'judge_audit_status.json')
AUDIT_AGE_S = 1800          # older than 30 min: the loop is not running, its last hour is no reading


def audit_yield(path=None, now=None):
    """PHONE-FILL: the phone audit loop's last hour as its own STATUS says it ('' when the file is missing, broken, future or
    older than AUDIT_AGE_S) - the phone meter shows what the phones' answers YIELD, not only how many seats are busy"""
    now = time.time() if now is None else now
    try:
        d = load_object(path or AUDIT_STATUS)
        at, hr = float(d.get('at_epoch') or 0), d.get('hour') or {}
        # AUDIT-FIX 12-03: a status stamped in the FUTURE is not a reading (its docstring always said so); the 60 s
        # grace read a clock-skewed or forwarded stamp as fresh for a minute. Same machine, same clock: no grace.
        if not (0 < at <= now) or now - at > AUDIT_AGE_S:
            return ''
        return ('audit loop last hour: %d cards, %d judged, %d credited, %d survived, %d fix row(s), %d landed'
                % tuple(int(hr.get(k) or 0) for k in ('cards', 'judged', 'credited', 'survived', 'fix_rows', 'landed')))
    except (OSError, ValueError, TypeError, AttributeError):
        return ''


def aim_dry(path=None, now=None):
    """the reason the phones' supply is dry BY DESIGN ('' when it is not a reading at all): a FRESH LM-AIM pass whose
    judged_work is 0 - every live question held (its index asleep, its search done today, capped or met) - with the guide
    reading off, so nothing gain-tied waits (a grown study or a stranded question counts in judged_work). A pass with
    questions wanting a card (judged_work > 0) is a feeder fault and says nothing; so do a missing, broken, future or
    over-30-min status. Mirrors phone_idle_alarm.no_judged_work, which reads the same file for the idle-seat alarm."""
    now = time.time() if now is None else now
    try:
        with open(path or AIM_STATUS, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError):
        return ''
    if not isinstance(d, dict):
        return ''
    try:
        at = float(d.get('at_epoch') or 0)
        work = int(d.get('judged_work'))
    except (TypeError, ValueError):
        return ''
    # AUDIT-FIX 12-03: a pass stamped in the FUTURE is not a reading (the docstring says so); the old 60 s grace read a
    # stamp up to a minute ahead as a fresh dry hour. The writer and this reader share one clock.
    if not (0 < at <= now) or now - at > AIM_DRY_AGE_S or work != 0 or d.get('legacy_on') is not False:
        return ''
    why = str(d.get('why') or '').strip()
    return 'LM-AIM %d min ago: %s' % (int(max(0.0, now - at) // 60),
                                      why if why.startswith('no judged work') else 'no judged work: ' + (why or 'no question left to ask'))


def _ts(s):
    """AUDIT-FIX 12-03 (row t_26120317373663cdde): the WHOLE string must be the stamp. The old `str(s)[:20]` cut read
    '2026-12-03T22:00:00Zjunk' as a real time; now only the writer's forms read (and a fractional second, which the cut
    used to fail, keeps its clock second)."""
    t = str(s or '').strip()
    base = re.sub(r'\.\d+(?=Z?$)', '', t)
    for fmt in ('%Y-%m-%dT%H:%M:%SZ', '%Y-%m-%dT%H:%MZ', '%Y-%m-%dT%H:%M:%S'):
        try:
            return calendar.timegm(time.strptime(base, fmt))
        except ValueError:
            continue
    return None


def _tools():
    if HERE not in sys.path:
        sys.path.insert(0, HERE)


# â”€â”€ the rules: pure, so the selftest plants tonight's faults into them â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def rule_duty(mean, waiting):
    if mean is None or not math.isfinite(mean):     # AUDIT-FIX 12-03: NaN compares False with every bar and fell to GREEN
        return AMBER, 'no GPU sample'
    # DUTY-CAP-TIGHT (engine 12-01 ~9 PM local): RED was cap + 15 - sized for the old 50 % cap - so 28.8 % read GREEN against
    # the admin's 25 %. With DUTY-STREAM's 60 samples a minute the hour is precise to about a point: over the cap by more
    # than DUTY_SLACK points is AMBER, over it by a fifth (30 % of 25) is RED
    if mean > DUTY_CAP * 1.2:
        return RED, 'over the admin\'s %d %% cap' % DUTY_CAP
    if mean > DUTY_CAP + DUTY_SLACK:
        return AMBER, 'over the admin\'s %d %% cap by %.1f points' % (DUTY_CAP, mean - DUTY_CAP)
    if waiting and mean < DUTY_LOW:
        return RED, 'the card is underused: %d run(s) wait while the GPU works %.0f %% of a %d %% cap' % (waiting, mean, DUTY_CAP)
    return GREEN, 'at the cap or nothing waits'


def rule_stall(minutes, waiting):
    # AUDIT-FIX 12-03: STALL_MIN means 'no card line this long is stalled', so the limit itself has stalled
    if waiting and minutes is not None and minutes >= STALL_MIN:
        return RED, '%d run(s) wait and the card wrote no line for %.0f min' % (waiting, minutes)
    return GREEN, 'the card moves'


def rule_age(hours, amber, red, what):
    if hours is None:
        return AMBER, 'no %s on record' % what
    if hours >= red:                                # AUDIT-FIX 12-03: the why says 'limit', so the limit itself is RED
        return RED, '%s %.1f h ago (limit %d h)' % (what, hours, red)
    if hours > amber:
        return AMBER, '%s %.1f h ago (watch at %d h)' % (what, hours, amber)
    return GREEN, '%s %.1f h ago' % (what, hours)


def rule_share(share, red, what):
    if share is None:
        return GREEN, 'nothing to share out'
    return (RED if share >= red else GREEN), '%s %.0f %%' % (what, 100 * share)   # AUDIT-FIX 12-03: the bar itself is RED


def rule_seats(busy, total, open_cards, held='', dry='', fresh=0):
    """PHONE-HELD (forge 12-01, row t_2612010608110e1651): `held` is the reason a written hold freezes the phone card
    sources (layers_held()). It changes the WHY only, never the state: PAUSE-FED-LIVE (engine 11-30) keeps an idle phone
    beside a live study feed a supply fault to fix, and an empty queue that says 'supply or round' while every source is
    held on purpose sent this red's owner looking for a broken feeder that does not exist.
    PHONE-DRY-BY-DESIGN (row t_261201062539309d8e, engine's decision 12-01): `dry` is aim_dry()'s clause - a FRESH pass
    with no judged question left. Under the bar with NO card waiting that is the design, but IDLE-IS-RED (the admin
    12-01 ~7:5x AM local) retired the old AMBER read: it stays RED and its words name the LEADER as the one who refills
    it (tools/test_vitals_phone_dry.py keeps the state). A card nobody
    takes, a pass that wants cards, or a status too old to be a reading all keep it RED, and SEATS_RED stays the bar."""
    if not total:
        return AMBER, 'no phone seat reported'
    share = busy / float(total)
    # AUDIT-FIX 12-03: one hold clause for BOTH paths - the dry branch used to return before it was appended, so a
    # written hold vanished from the why whenever the supply was dry too.
    hold = ''
    if held and not open_cards:                      # a hold explains an EMPTY queue only, never cards nobody takes
        hold = ('; every phone card source is held (%s): the loop posts no research round, layer card or screen/judge '
                'row while it holds' % str(held)[:110])
    if share < SEATS_RED:
        # IDLE-IS-RED (engine 12-01 ~7:5x AM local, the admin: "how it is possible you see 0/15 phones active and you allow
        # yourself to ignore it"): the AMBER 'supply by design' this returned hid a night of idle phones from their leader.
        # A dry supply stays RED and says it is the LEADER's to refill.
        if dry and not open_cards:
            return RED, ('%d of %d phone seats at work: the study supply ran dry - every live question is held (%s): '
                         'the LEADER refills it (more pages, more questions, more gain-tied sources)' % (busy, total, str(dry)[:200])
                         + hold)
        if open_cards:
            hint = '%d phone cards open but not taken' % open_cards
        elif fresh:
            # PHONE-OPEN-GRACE (engine_helper 12-02, row t_2612022129475563fe): 1579 phone cards claimed 18:00-21:30Z were taken a
            # median 17 s (p99 67 s) after posting; the 21:08Z 'not taken' was one card 13 s old. A card younger than
            # PHONE_OPEN_GRACE_S is in flight, so it is no skipped card; the state is untouched.
            hint = '%d phone card(s) just posted (under %d s old, phones take a card in about 17 s)' % (fresh, PHONE_OPEN_GRACE_S)
        else:
            hint = 'no phone card is open (supply or round)'
        why = '%d of %d phone seats at work: %s' % (busy, total, hint)
        why += hold
        return RED, why
    return GREEN, '%d of %d phone seats at work' % (busy, total)


def parse_seats(lines):
    """[(phone, busy, total)] from the agent table's 'last' lines ('5 of 5 seat(s) answering ...' / '... waiting ...')"""
    out = []
    for name, last in lines:
        m = SEATS_RE.search(str(last or ''))
        if not m:
            continue
        n, total, word = int(m.group(1)), int(m.group(2)), m.group(3)
        out.append((name, n if word == 'answering' else total - n, total))
    return out


# PHONE-MISSING (engine 11-24 01:5xZ, measured): the Honor went silent at 00:16Z and left agent_ctl's list, and its 5 seats
# left the meter's total with it: phone_seats read GREEN '10/10' while 5 of the 15 seats were gone. A phone any reading of
# the last PHONE_KNOWN_DAYS named is now counted when it is absent, at 0 of its seats and by name, and holds the meter at
# AMBER at least. A missing phone is written 'missing: <name> (0 of N seats)', a form PHONE_SEEN does not match, so a
# retired phone stops counting PHONE_KNOWN_DAYS after it was last present.
PHONE_KNOWN_DAYS = 7
PHONE_SEEN = re.compile(r'\b(phone_[a-z0-9]+) (\d+)/(\d+)')


def known_phones(path=None, now=None, days=PHONE_KNOWN_DAYS, tail=400):
    """{phone: seats} of every phone a phone_seats reading of the last `days` named as present (its why lists them)"""
    now = time.time() if now is None else now
    out = {}
    try:
        with open(path or HISTORY, encoding='utf-8') as f:
            lines = f.read().splitlines()[-tail:]
    except OSError:
        return out
    for ln in lines:
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        t = _ts(d.get('at'))
        if t is None or now - t > days * 86400:
            continue
        for m in d.get('meters') or []:
            if m.get('name') == 'phone_seats':
                for name, _busy, tot in PHONE_SEEN.findall(str(m.get('why') or '')):
                    out[name] = max(out.get(name, 0), int(tot))
    return out


def _phone_key(n):
    """a phone name as a hashable identity: NaN is never equal to itself, so a present phone named NaN was not found in
    `have` and was appended again as missing (AUDIT-FIX 12-03)"""
    return ('nan',) if isinstance(n, float) and n != n else n


def with_missing(seats, known):
    """the present phones' seats plus every known phone now absent, at 0 of its seats -> (seats, [missing names])"""
    have = {_phone_key(s[0]) for s in seats}
    missing = sorted((n for n in known if _phone_key(n) not in have), key=str)
    return list(seats) + [(n, 0, known[n]) for n in missing], missing


# â”€â”€ the meters â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def card_waiting():
    _tools()
    import gpu_coin_loop as G
    w = G.rsi_wait_rows_runnable()       # FAIL-BACK: a run every lane refuses is not work for the card (row t_261123051654211a69)
    conf = G.confirm_runs()
    return w, conf, G


GPU_LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'gpu_duty.jsonl')
DUTY_WINDOW_S = 3600
DUTY_MIN_COVER = 0.5          # the hour must be at least half covered by minutes on record, else the live sample


def _smi_util():
    r = subprocess.run(['nvidia-smi', '--query-gpu=utilization.gpu', '--format=csv,noheader,nounits'],
                       capture_output=True, text=True, timeout=20, **NOWIN)
    return float((r.stdout or '').strip().splitlines()[0])


# GPU-TEMP (engine 11-23 03:3xZ): the admin's 50 % cap is about heat ("you can use 50% of the gpu so you will not coock
# it"), but the record held only the busy share: 55.8 % over the hour to 03:2xZ, in whole minutes of 100 % and 0 %, and
# no temperature anywhere. Each minute now keeps the card's highest temperature, and the meter says the hour's peak; a
# peak at TEMP_HOT_C or more is RED whatever the duty reads.
TEMP_HOT_C = _CARD_TEMP_RED                     # METER-AGREE: harness.CARD_TEMP_RED


def _smi_temp():
    # AUDIT-FIX 12-03: an nvidia-smi that answered nothing (a driver reset, a stopped service) is NO reading - the old
    # splitlines()[0] raised IndexError on '' inside the sampler. None is the same answer a missed sample takes.
    # A missing executable raises FileNotFoundError: treat it as no reading, never a crash.
    try:
        r = subprocess.run(['nvidia-smi', '--query-gpu=temperature.gpu', '--format=csv,noheader,nounits'],
                           capture_output=True, text=True, timeout=20, **NOWIN)
    except OSError:
        return None
    lines = (r.stdout or '').strip().splitlines()
    try:
        return float(lines[0]) if lines else None
    except ValueError:                            # 'N/A' (a driver that reports no temperature) is no reading either
        return None


CARD_KINDS = (   # CARD-KINDS (engine 11-22): which kind of work a process on the card does, from its command line
    ('stage2', ('serve-run', 'multistart_survival', 'stage2_ab')),      # loop_v2's layer / weekly arms: the indicator path
    ('screen', ('layer_screen',)),                                       # a layer's screen on the card: the indicator path too
    # AUDIT-FIX 12-03: 'sweep_round.py fresh' is one key now - the old 'sweep_round.py" fresh' variant existed only to
    # make a raw-substring match see through a quoted path, which the token match below does by itself
    ('gate', ('sweep_round.py fresh', 'coin_hunt', 'gpu_gate')),
    ('hunt', ('app_hunter', 'gpu_eval_server', 'gpu_hunt', 'sweep_runner', 'gpu_optimizer')),
)


KIND_BUSY_MIN = 20.0   # KINDS-BUSY: a minute at or over this duty % is work, the same bar card_held uses for a busy card


def _cmd_names(cmdline):
    """the words of a command line, each as the names it can be called by: the bare word, its path basename, that
    basename without .py/.exe, and its last dotted part (module style, `-m tools.gpu_hunt`) (pure)"""
    out = []
    for w in str(cmdline or '').replace('"', ' ').replace("'", ' ').split():
        w = w.strip(',;')
        base = w.replace('/', '\\').rsplit('\\', 1)[-1]
        names = {w, base}
        for suf in ('.py', '.exe'):
            if base.lower().endswith(suf):
                names.add(base[:-len(suf)])
        names.add(base.rsplit('.', 1)[-1])
        out.append(names)
    return out


def card_kind(cmdline):
    """the kind of card work a command line does: stage2 | gate | hunt | other (pure)"""
    words = _cmd_names(cmdline)
    for kind, keys in CARD_KINDS:
        for key in keys:
            parts = key.split()
            for i in range(len(words) - len(parts) + 1):
                if all(p in words[i + j] for j, p in enumerate(parts)):
                    return kind
    return 'other'


def _smi_procs():
    """[(pid, cmdline, total CPU seconds)] of the processes holding a context on the card"""
    r = subprocess.run(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader'],
                       capture_output=True, text=True, timeout=20, **NOWIN)
    pids = [int(x) for x in (r.stdout or '').split() if x.strip().isdigit()]
    out = []
    import psutil
    for p in pids:
        try:
            pr = psutil.Process(p)
            ct = pr.cpu_times()
            out.append((p, ' '.join(pr.cmdline()), float(ct.user + ct.system)))
        except Exception:                                           # noqa: BLE001 - a process gone between the calls
            continue
    return out


def kinds_tracker(read=None, cpu_s_min=0.5):
    """CARD-KINDS-IDLE: a callable for the minute logger -> the sorted kinds that WORKED since its last call: a process
    counts when it is new (no earlier reading: unknown is counted) or used >= cpu_s_min CPU seconds since the last call
    (a minute; ~1 % of a core). A 0.3-s sample missed a serve-run inside a long kernel (07:0xZ, host idle in the sync);
    over a minute its prep and launches add up, while an idle warm scorer stays near 0."""
    read = read or _smi_procs
    prev = {}

    def call(busy=False):
        procs = read()
        kinds = {card_kind(cmd) for pid, cmd, cs in procs if pid not in prev or cs - prev[pid] >= cpu_s_min}
        # KINDS-BUSY (engine 11-30 ~4:3x AM local, measured): a DOGE 3m sweep's warm scorer held the card at ~50 % duty for an
        # hour on ~0.4 CPU s a minute (its work is the kernels), so no process passed the CPU bar, every minute line read
        # kinds [], card_held saw no busy card and card_moves read RED 'the card wrote no line for 56 min' though the card
        # was working. A busy minute (the logger's duty >= KIND_BUSY_MIN) names every process kind, so a kernel-bound scorer
        # is not lost beside another kind that passed the CPU bar; an idle minute still names only processes that passed it.
        if busy:
            kinds |= {card_kind(cmd) for pid, cmd, cs in procs}  # a kernel-bound kind counts beside a CPU-busy one
        prev.clear()
        prev.update({pid: cs for pid, cmd, cs in procs})
        return sorted(kinds)
    return call


def _smi_kinds():
    """the kinds of the processes on the card now (presence only; the minute logger uses kinds_tracker)"""
    return sorted({card_kind(cmd) for _p, cmd, _c in _smi_procs()})


def card_share(rows, since=0):
    """CARD-KINDS: each kind's share of the card's busy time since `since`, from the minute lines that carry 'kinds' ->
    ({kind: percent of busy}, minutes read). A minute's busy is split evenly between the kinds on the card (pure)."""
    busy, mins = collections.Counter(), 0
    for r in rows or []:
        if r.get('t', 0) < since or 'kinds' not in r:
            continue
        mins += 1
        ks = r.get('kinds') or ['idle']
        for k in ks:
            busy[k] += float(r.get('mean') or 0) / len(ks)
    tot = sum(busy.values())
    return ({k: round(100.0 * v / tot, 1) for k, v in busy.most_common()} if tot else {}), mins


class SmiStream:
    """DUTY-STREAM (engine 12-01 ~9 PM local, measured): the hour's duty came from 2 samples a minute (every 30 s, two
    nvidia-smi starts each), so a minute read 0, 50 or 100 and the hour's mean carried about +-4 points of sampling noise
    against the admin's 25 % laptop cap (28.8 % read at 8:56 PM local). ONE nvidia-smi child streams utilization and
    temperature every `every_s` for the whole run: 60 samples a minute and no process start per sample."""

    def __init__(self, every_s=1.0, popen=None):
        self.t = None
        self.p = (popen or subprocess.Popen)(
            ['nvidia-smi', '--query-gpu=utilization.gpu,temperature.gpu', '--format=csv,noheader,nounits',
             '-lms', str(int(every_s * 1000))], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, **NOWIN)

    def util(self):
        ln = self.p.stdout.readline()
        if not ln:
            raise EOFError('the nvidia-smi stream ended')
        u, t = [x.strip() for x in ln.split(',')[:2]]
        self.t = float(t)
        return float(u)

    def temp(self):
        if self.t is None:
            raise ValueError('no temperature read yet')
        return self.t

    def stop(self):
        try:
            self.p.kill()
        except Exception:                                           # noqa: BLE001
            pass


def gpu_log_loop(minutes=30, every=30.0, path=None, util=None, clock=time.time, sleep=time.sleep, kinds=None, temp=None,
                 stream=None):
    """DUTY-HOUR (engine 11-21): the card's duty sampled all the time, one line per minute (the mean of its samples).
    Why: the card arm and the hunts PACE to the 50 % cap by working, then resting (a hunt at 80 % rests 60 % of its busy
    time). A 30 s reading lands in one phase: at 22:56Z it read 5 % during a rest and called the card underused. The
    meter must judge the hour, which only a record can give. DUTY-STREAM (12-01): with no util/temp given, one streaming
    nvidia-smi child (SmiStream, every second) paces the loop; if it ends, the loop goes back to the 30 s calls."""
    s = None
    if util is None and temp is None:
        try:
            s = stream() if stream is not None else SmiStream(1.0)
            util, temp, sleep_s = s.util, s.temp, sleep
            sleep = lambda _x: None                                 # noqa: E731 - the stream's own pace is the loop's
        except Exception:                                           # noqa: BLE001 - no stream: the 30 s calls as before
            s = None
    util, path, kinds = util or _smi_util, path or GPU_LOG, kinds or kinds_tracker()
    temp = temp or _smi_temp
    end = clock() + 60.0 * minutes
    temps = []

    def line(bucket):
        d = {'t': int(clock()), 'mean': round(sum(bucket) / len(bucket), 1), 'n': len(bucket)}
        if temps:
            d['temp_max'] = max(temps)                              # GPU-TEMP: the minute's hottest reading
        try:
            try:                                                    # KINDS-BUSY: a busy minute names who holds the card
                d['kinds'] = kinds(busy=d['mean'] >= KIND_BUSY_MIN)
            except TypeError:                                       # a kinds() that takes no flag (an older caller)
                d['kinds'] = kinds()                                # CARD-KINDS: the kinds of work on the card this minute
        except Exception:                                           # noqa: BLE001 - the duty line stands without it
            pass
        return json.dumps(d) + '\n'
    bucket, t0 = [], clock()
    while clock() < end:
        try:
            bucket.append(util())
        except EOFError:                                            # DUTY-STREAM: the child ended - the 30 s calls from here
            if s is not None:
                s.stop()
                s, util, temp, sleep = None, _smi_util, _smi_temp, sleep_s
            continue
        except Exception:                                           # noqa: BLE001 - a missed sample, not a crash
            pass
        try:
            temps.append(float(temp()))
        except Exception:                                           # noqa: BLE001 - a missed temperature, not a crash
            pass
        if clock() - t0 >= 60.0 and bucket:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            ln = line(bucket)
            with open(path, 'a', encoding='utf-8') as f:
                f.write(ln)
            # DUTY-HEARTBEAT (engine 11-23 19:5xZ): the job printed nothing for its whole run, so the runner read a run
            # that overshot its limit by seconds as 'no progress for 1790 s (no output, no CPU)'; one line a minute shows it
            print('duty %s' % ln.strip(), flush=True)
            bucket, t0, temps = [], clock(), []
        sleep(every)
    if s is not None:
        s.stop()
    if bucket:                                                      # the last part-minute is a minute too, never dropped
        with open(path, 'a', encoding='utf-8') as f:
            f.write(line(bucket))
    return 0


def hour_duty(path=None, now=None, window=DUTY_WINDOW_S):
    """(mean %, minutes on record) over the last window from the duty record; (None, 0) when there is none"""
    now = time.time() if now is None else now
    path = path or GPU_LOG
    vals = []
    try:
        with open(path, encoding='utf-8') as f:
            lines = f.read().splitlines()[-200:]
    except OSError:
        return None, 0
    for ln in lines:
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        # AUDIT-FIX 12-03: a future-dated minute (a clock jump, a hand-edited record) is not the last window
        if isinstance(d, dict) and 0 <= now - float(d.get('t') or 0) <= window:
            vals.append(float(d.get('mean') or 0))
    return (round(sum(vals) / len(vals), 1) if vals else None), len(vals)


def hour_temp(path=None, now=None, window=DUTY_WINDOW_S):
    """GPU-TEMP: the hottest minute's temperature over the last window, or None when no minute recorded one"""
    now = time.time() if now is None else now
    best = None
    try:
        with open(path or GPU_LOG, encoding='utf-8') as f:
            lines = f.read().splitlines()[-200:]
    except OSError:
        return None
    for ln in lines:
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        # AUDIT-FIX 12-03: `max(best or 0.0, ...)` clamped a recorded peak BELOW 0 C to 0.0 (a real outdoor card reads
        # -5 C). None is "no reading"; 0.0 is a temperature. And a future-dated minute is not this window.
        if (isinstance(d, dict) and 0 <= now - float(d.get('t') or 0) <= window
                and d.get('temp_max') is not None):
            v = float(d['temp_max'])
            best = v if best is None else max(best, v)
    return best


def m_gpu_duty(samples=20, every=1.5, waiting=0, now=None):
    mean, minutes = hour_duty(now=now)
    peak = hour_temp(now=now)                              # a recorded hot card decides even when duty coverage is sparse
    if mean is not None and minutes >= DUTY_MIN_COVER * DUTY_WINDOW_S / 60.0:
        st, why = rule_duty(mean, waiting)
        if peak is not None and peak >= TEMP_HOT_C:
            st, why = RED, 'the card reached %.0f C (hot at %.0f C) - %s' % (peak, TEMP_HOT_C, why)
        return meter('gpu_duty', mean, '%d %% cap' % DUTY_CAP, st, '%s (the last hour: %d minutes on record%s)' % (
            why, minutes, (', peak %.0f C' % peak) if peak is not None else ''),
                     'gpu_duty.jsonl (job gpu_duty_log)', minutes=minutes)
    vals = []
    for i in range(samples):
        try:
            vals.append(_smi_util())
        except (ValueError, IndexError, OSError, subprocess.SubprocessError):
            pass
        if i + 1 < samples:
            time.sleep(every)
    mean = sum(vals) / len(vals) if vals else None
    st, why = rule_duty(mean, waiting)
    if peak is not None and peak >= TEMP_HOT_C:
        st, why = RED, 'the card reached %.0f C (hot at %.0f C) - %s' % (peak, TEMP_HOT_C, why)
    elif st == RED:
        st, why = AMBER, why + ' - a 30 s sample only (no hour on record), and the card paces by resting'
    return meter('gpu_duty', None if mean is None or not math.isfinite(mean) else round(mean, 1), '%d %% cap' % DUTY_CAP, st,
                 '%s (%d samples, busy in %d)' % (why, len(vals), sum(1 for v in vals if v > 0)),
                 'nvidia-smi + gpu_duty.jsonl')


PREWARM_REFUSED_S = 1800      # KERNEL-PREWARM: a refusal older than this is history; the loop names a fresh one every turn


def prewarm_refusal(now=None, state=None, holders=None):
    """KERNEL-PREWARM (forge 11-23, row t_2611231619248756ff): the line when the card's kernel needs a cold compile and the
    loop's warm is being REFUSED (a RAM shortage or the quiet gate) - the state gpu_coin_loop writes as 'rsi_prewarm'. It
    names the free GB and the two biggest memory holders, so the lead can free memory at once instead of reading an AMBER.
    None when there is no fresh refusal. Measured 15:5xZ: 40 min at 17-32 % duty with 111 runs waiting and only AMBER."""
    st = state
    if st is None:
        try:
            _tools()
            import gpu_coin_loop as G
            st = json.load(open(G.STATE, encoding='utf-8'))
        except (OSError, ValueError, ImportError):
            return None
    pre = (st or {}).get('rsi_prewarm') or {}
    if not pre.get('why'):
        return None
    now = time.time() if now is None else float(now)
    at = pre.get('at')
    try:
        at = float(at)
    except (TypeError, ValueError):
        return None                                  # AUDIT-FIX 12-03: no readable stamp -> cannot say WHEN, so not current
    if not (at == at and 0 < at <= now) or now - at > PREWARM_REFUSED_S:   # a NaN or future stamp is no reading either
        return None
    who = holders if holders is not None else top_holders(2)
    free = pre.get('free_gb')
    return 'the card cannot compile its kernel: %s%s%s' % (
        str(pre.get('why'))[:200],
        '' if not who else ' | biggest: %s' % ', '.join('%s %.1f GB' % x for x in who),
        '' if free is None else ' (%.1f GB free when the loop last looked)' % float(free))


def top_holders(n=2):
    """[(name, GB)] the n biggest processes by resident memory: psutil when it is importable, else [] (a meter never fails
    for a missing reading)"""
    try:
        import psutil
    except ImportError:
        return []
    rows = []
    for p in psutil.process_iter(['name', 'memory_info']):
        try:
            mi = p.info.get('memory_info') or p.memory_info()
            rss = float(mi.rss) if mi else 0.0
        except Exception:                                        # noqa: BLE001 - a process that died mid-read is skipped
            continue
        rows.append((str(p.info.get('name') or '?'), rss / 2 ** 30))
    rows.sort(key=lambda x: -x[1])
    return rows[:int(n)]


def m_card(now):
    out = []
    try:
        w, conf, G = card_waiting()
        logs = [G.RSI_LOG, os.path.join(CC, 'site_jobs_logs', 'forge_gpu_coin_loop.log')]
        last = max(os.path.getmtime(p) for p in logs if os.path.exists(p))
        minutes = (now - last) / 60.0
        st, why = rule_stall(minutes, len(w))
        held = card_held(now)
        if st == RED and held:                       # CARD-MOVES-KINDS: the card is busy with other work, not stuck
            st, why = AMBER, '%s; the card is busy with %s (%s), so the runs wait for the turn, it is not stuck' % (
                why, held[0], 'mean %.0f %% over %d min' % (held[1], held[2]))
        out.append(meter('card_moves', round(minutes, 1), '< %d min with work waiting' % STALL_MIN, st, why,
                         'gpu_coin_loop logs + studies/out/fleet + gpu_duty kinds'))
        od = _on_demand_twin_runs()                        # TWIN-METER-DEMAND: a winner's twin gate is not waste
        conf_w = [r for r in w if str(r[1]) in conf and str(r[1]) not in od]
        twins = [r for r in conf_w if _is_twin_run(r[1])]
        n_conf = len(conf_w)
        share = (len(twins) / float(n_conf)) if n_conf else None
        st2, why2 = rule_share(share, TWIN_RED, 'of %d waiting confirm runs are null twins:' % n_conf)
        n_od = sum(1 for r in w if r[1] in conf and str(r[1]) in od)
        if n_od:
            why2 += '; %d more are a winner\'s on-demand twin gate (not counted)' % n_od
        out.append(meter('confirm_twin_share', None if share is None else round(share, 2), '< %d %%' % (100 * TWIN_RED),
                         st2, why2, 'loop_v2 state + run JOB.json'))
        import gpu_score_arm as GSA
        stale = GSA.kernel_cache_stale()
        ref = prewarm_refusal(now=now)                  # KERNEL-PREWARM: a warm the RAM gate refused is a RED, not an AMBER
        if ref:
            out.append(meter('kernel_cache', 'refused', 'current', RED, ref, 'gpu_coin_loop state (rsi_prewarm) + RAM'))
        else:
            out.append(meter('kernel_cache', 'stale' if stale else 'current', 'current',
                             AMBER if stale else GREEN, 'the next card warm compiles cold' if stale else 'cached',
                             'numba __pycache__ vs b4l_wt_gpu.py'))
        out.append(('waiting', len(w)))
    except Exception as e:                                          # noqa: BLE001
        out.append(blind('card_moves', 'gpu_coin_loop', e))
    return out


def card_held(now, path=None, window=900, rows=None):
    """CARD-MOVES-KINDS (engine 11-22 05:0xZ): (kind, mean %, minutes) when the card's last `window` seconds were busy
    (mean duty >= 20 %) with some kind of work on it, else None. Measured: at 05:01Z card_moves read RED '27 runs wait and
    the card wrote no line for 65 min' while a WaveTrend hunt's night box held the card at 45.6 % - the stage-2 log is
    quiet because the card works on something else, which is a turn to wait for, not a stall."""
    if rows is None:
        try:
            with open(path or GPU_LOG, encoding='utf-8') as f:
                rows = [json.loads(x) for x in f.read().splitlines()[-60:] if x.strip()]
        except (OSError, ValueError):
            return None
    recent = [r for r in rows if r.get('t', 0) > now - window and r.get('kinds')]
    if len(recent) < 5:
        return None
    mean = sum(float(r.get('mean') or 0) for r in recent) / len(recent)
    if mean < 20:
        return None
    kinds = collections.Counter(k for r in recent for k in r['kinds'])
    return kinds.most_common(1)[0][0], round(mean, 1), len(recent)


def _on_demand_twin_runs(path=None):
    """TWIN-METER-DEMAND (engine 11-22 21:1xZ, measured): the run ids of running loop2 batches made ONLY of null twins.
    Since TWINS-ON-DEMAND (11-21) such a batch is sent only after an arm beat the trunk and its gates - the twin gate of a
    winner, the one send that can move the trunk - never the up-front waste this meter was written for: b1795380891's
    12 twin runs for garman_inventory_spread_9c399c_lo read RED 100 % at 20:5xZ. -> set of run id strings"""
    try:
        st = json.load(open(path or os.path.join(HOME, 'engine_loop', 'loop2', 'state.json'), encoding='utf-8'))
    except (OSError, ValueError):
        return set()
    out = set()
    for b in (st.get('batches') or {}).values():
        if not isinstance(b, dict) or b.get('state') != 'running':
            continue
        arms = b.get('arms') or {}
        if arms and all(str(k).startswith('NT~') for k in arms):
            out |= {str(v).rsplit('@', 1)[-1] for v in (b.get('runs') or {}).values()}
    return out


def _is_twin_run(rid):
    try:
        with open(os.path.join(ROOT, 'studies', 'out', 'fleet', str(rid), 'JOB.json'), encoding='utf-8') as f:
            job = json.load(f)
        args = job.get('args') or []
        arms = json.loads(args[args.index('--arms') + 1]) if '--arms' in args else {}
        return bool(arms) and all(str(k).startswith('NT~') for k in arms)
    except (OSError, ValueError, IndexError, TypeError):
        return False


def trunk_state(hours, held):
    """TRUNK-HELD (engine 12-04, row t_2612041504083caf70): the trunk's age as a colour. While LAYERS_OFF.json holds the
    layers (engine's OWN switch of 11-26, never the admin's: the admin 12-07 "i have no hold on anything"; LAYERS-READ
    judged 12-04: 0 of 45 survive the luck check, ledger l_261204150300c52ca9; they come back on the runners, RL7b)
    loop_v2's trunk cannot move, so a trunk past the RED limit is the hold working: AMBER with the hold named. The RED
    sat on the hold's list every stop for a question already decided. Without the hold the old rule stands."""
    s, why = rule_age(hours, TRUNK_AMBER_H, TRUNK_RED_H, 'the trunk last moved')
    if held and s == RED and hours is not None:     # an unknown age stays RED: no history is a fault, never the hold
        return AMBER, why + "; layers OFF by engine's own switch (LAYERS_OFF.json, 11-26; LAYERS-READ 12-04: 0 of 45 survive; back on the runners: RL7b)"
    return s, why


def m_gain(now):
    out = []
    try:
        _tools()
        import gpu_coin_loop as G
        st = json.load(open(G.LOOP2_STATE, encoding='utf-8'))
        hist = st.get('history') or []
        t = _ts(hist[-1].get('at')) if hist else None
        s, why = trunk_state(None if t is None else (now - t) / 3600.0, os.path.exists(LAYERS_OFF_FILE))
        out.append(meter('trunk_moves', None if t is None else round((now - t) / 3600.0, 1), '< %d h' % TRUNK_AMBER_H, s, why,
                         'loop_v2 state history'))
        ages = [(now - (_ts(b.get('at')) or now)) / 3600.0 for b in (st.get('batches') or {}).values()
                if isinstance(b, dict) and b.get('weekly') and b.get('state') == 'running']
        oldest = max(ages) if ages else None
        s2 = RED if (oldest or 0) > CONFIRM_RED_H else GREEN
        out.append(meter('confirm_oldest', None if oldest is None else round(oldest, 1), '< %d h' % CONFIRM_RED_H, s2,
                         '%d running confirm(s), the oldest %.1f h' % (len(ages), oldest or 0), 'loop_v2 state batches'))
    except Exception as e:                                          # noqa: BLE001
        out.append(blind('trunk_moves', 'loop_v2 state', e))
    try:
        last = None
        with open(SHIP_LOG, encoding='utf-8') as f:
            for ln in f:
                try:
                    t = _ts(json.loads(ln).get('ts'))
                except ValueError:
                    continue
                if t and (last is None or t > last):
                    last = t
        s, why = rule_age(None if last is None else (now - last) / 3600.0, SHIP_AMBER_H, SHIP_RED_H, 'the last ship')
        out.append(meter('ships', None if last is None else round((now - last) / 3600.0, 1), '< %d h' % SHIP_AMBER_H, s, why,
                         'studies/out/ship_log.jsonl'))
    except Exception as e:                                          # noqa: BLE001
        out.append(blind('ships', 'ship_log', e))
    return out


PHONE_OPEN_GRACE_S = 120      # PHONE-OPEN-GRACE: a phone card younger than this is being taken, not skipped (measured below)
PHONE_BEAT_S = 600            # tools/uptime.py's PHONE_SILENT_S: a hub beat older than 10 min is silent

# SEAT-PLAN-WHY (row t_2611270507279829f8, the admin 11-27 ~12:0xZ on the S7: 'it can have more'). The hub's seat plan is
# the one place a phone's seat count is decided from the laptop (phone_runner/current/data/seat-plan.json, written by
# ~/B4L_Android/b4l-seat/tools/publish_seat_plan.py). My own PHONE-SEATS-FROM-HUB test left 2 seats on the S7 on 11-26
# with no reason beside the number, and nobody lifted it for a day. The plan now carries a `whys` map and a `memory` map
# (GB per phone) next to the numbers. The app is NOT changed: SeatPlan.kt reads the plan's top-level numbers only and
# never looks at these maps - which is exactly why the laptop has to ask the question the file could not answer.
SEAT_PLAN_REL = 'phone_runner/current/data/seat-plan.json'
SEAT_PLAN_SCHEMA = 'b4l.seat_plan/1'
SEAT_MEM_TABLE = ((3.0, 2), (6.0, 3))     # SeatPlan.kt memoryDefault(): under 3 GB runs 2 seats, under 6 GB runs 3
SEAT_MEM_DEFAULT = 5                      # 6 GB and up, or nobody sized it: the app's own DEFAULT_SEATS


def memory_default(ram_gb):
    """the seats a phone picks for itself from its RAM - the app's table (SeatPlan.kt:57-61), one copy per side."""
    try:
        gb = float(ram_gb)
    except (TypeError, ValueError):
        return SEAT_MEM_DEFAULT
    if not gb > 0:
        return SEAT_MEM_DEFAULT
    for cap, seats in SEAT_MEM_TABLE:
        if gb < cap:
            return seats
    return SEAT_MEM_DEFAULT


def seat_plan(read=None, rel=SEAT_PLAN_REL):
    """the hub's seat plan -> {phone: {'seats', 'why', 'by', 'at', 'memory_gb'}}; `read` is the seam (None asks the hub).

    Anything that is not a plan - nothing published, a hub that will not answer, a file that is not JSON, another
    schema - is {}: a context read never blinds a meter and never makes a second one (PHONE-SEATS-BLIND's lesson).
    """
    try:
        if read is None:
            sys.path.insert(0, CC)
            import cc
            body = (cc.Hub('engine').call('/api/artifacts/read?rel=' + rel) or {}).get('body')
        else:
            body = read()
        got = json.loads(body) if isinstance(body, str) else body
    except Exception:                                            # noqa: BLE001 - see the docstring
        return {}
    if not isinstance(got, dict) or got.get('schema') != SEAT_PLAN_SCHEMA:
        return {}
    whys = got.get('whys') if isinstance(got.get('whys'), dict) else {}
    mem = got.get('memory') if isinstance(got.get('memory'), dict) else {}
    out = {}
    for name, val in got.items():
        if name in ('schema', 'set_at', 'set_by', 'whys', 'memory', 'note'):
            continue
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            continue                                             # the app reads whole numbers; so do we
        if isinstance(val, float) and not val.is_integer():
            continue                                             # a hand-typed 2.5 seats is not a plan, it is a typo
        w = whys.get(name)
        w = {'why': w} if isinstance(w, str) else (w if isinstance(w, dict) else {})
        gb = mem.get(name)
        out[name] = {'seats': int(val),
                     'why': str(w.get('why') or '').strip(),
                     'by': str(w.get('by') or '').strip(),
                     'at': str(w.get('at') or '').strip(),
                     'memory_gb': float(gb) if isinstance(gb, (int, float)) and not isinstance(gb, bool) and gb > 0
                     else None}
    return out


def plan_unexplained(plan):
    """the plan's lines that answer nothing: 'phone_s7 planned 2 under its 4 GB default 3 with no why'. A phone with a
    why - any why - is a decision somebody made; a phone nobody sized is not guessed at."""
    lines = []
    for name in sorted(plan or {}):
        e = plan[name] or {}
        seats, gb, why = e.get('seats'), e.get('memory_gb'), (e.get('why') or '').strip()
        if seats is None or gb is None or why:
            continue
        dflt = memory_default(gb)
        if seats < dflt:
            lines.append('%s planned %d under its %g GB default %d with no why' % (name, seats, gb, dflt))
    return lines


# SEATS-PRODUCE (engine 11-30 12:0x PM local, the admin: "it tell you the phones are working but they arent.. they sit in error..
# they producing nothing"): this meter read 13/15 at work from the phones' own status lines while the hub door answered them
# 10 of 164 calls in an hour (16:50Z: honor 33 calls 0 answered, s23 53/0, s7 56/1). A phone that asked the door at least
# PRODUCE_MIN_CALLS times in door-tries.json's by_who window and got NO answer counts 0 of its seats, named; an unreadable
# by_who changes nothing (a context read never blinds a meter).
DOOR_TRIES_REL = 'site/current/data/door-tries.json'
PRODUCE_MIN_CALLS = 5


def door_produced(read=None, rel=DOOR_TRIES_REL):
    """{caller: {'calls', 'answered', 'last_answer_at'}} from door-tries.json's by_who; {} when it cannot be read"""
    try:
        if read is None:
            sys.path.insert(0, CC)
            import cc
            body = (cc.Hub('engine').call('/api/artifacts/read?rel=' + rel) or {}).get('body')
        else:
            body = read()
        got = json.loads(body) if isinstance(body, str) else body
        callers = ((got or {}).get('by_who') or {}).get('callers') or {}
        return {str(k): v for k, v in callers.items() if isinstance(v, dict)}
    except Exception:                                            # noqa: BLE001 - see the docstring
        return {}


def phone_seats_meter(rows_a, open_n=0, known=None, plan=None, produced=None, held='', dry='', fresh=0, audit=''):
    """PHONE-DRY-BY-DESIGN: `dry` (aim_dry()'s clause) gives an empty queue under the bar the 'the study supply ran
    dry - the LEADER refills it' words; IDLE-IS-RED (the admin 12-01) keeps the STATE RED (it once read AMBER - retired,
    tools/test_vitals_phone_dry.py guards both).
    PHONE-HELD: `held` (layers_held(), '' = no hold) is named in a RED whose queue is empty, and is in no other way
    able to change the meter. The phone_seats meter from agent_ctl's rows (`known` is known_phones(); None reads it). PHONE-MISSING keeps a phone
    any recent reading named, at 0 of its seats and by name. PHONE-SEATS-STALE: a present phone whose own hub beat
    (agent_ctl's log_age_s = the /api/agents presence age) is over 10 min old counts 0 of its seats and is named; a phone
    whose beat WAS read but carries no time keeps its line and names it, and the meter never reads GREEN on it; a row
    that carries no beat field at all is the old meter - its line is kept, nothing is named, GREEN is allowed (every
    live agent_ctl row writes the key, agent_ctl.py:645/737/784 - the keyless shape is pre-agent_ctl data). SEAT-PLAN-WHY: `plan` is
    seat_plan()'s read of the hub's plan (None = not read, the meter is exactly as before); an entry under the phone's
    memory default with no why names the phone
    and holds at least AMBER - a deliberate low number with a reason on it names nothing."""
    known = known_phones() if known is None else known
    phone_rows = [x for x in rows_a if str(x.get('name', '')).startswith('phone_')]
    if not phone_rows and known:
        # PHONE-SEATS-BLIND (t_2611260424109fd0c3, measured 04:2xZ): the list carried no phone line at all, so its phone
        # read died over the lossy link - the phones' own lines are read by a subprocess that goes through the farm. With
        # no line to count, with_missing names every known phone at 0 seats and the meter read 0/15 RED while the phones
        # answered (hub 03:58Z: phone_honor and phone_s23 active; live read 9/15; three lines at 04:2xZ). A blind reading
        # is AMBER and says so; a REAL silence is the uptime meter's job (the hub's last_seen beats), never this count.
        return blind('phone_seats', 'agent_ctl list (the phones\' own lines)',
                     OSError('the agent_ctl list carried no phone line (its phone read failed); uptime watches the '
                             'phones\' own beats'))
    present = parse_seats([(x.get('name'), x.get('last')) for x in phone_rows])
    # PHONE-SEATS-STALE-FIX (t_261127084423ecc38b, atlas 11-27): `log_age_s` ABSENT means the caller's rows carry no beat
    # field at all - the meter stays exactly what it was (SEAT-PLAN-WHY's plants pass such rows). PRESENT and not a time
    # means the beat WAS read and cannot be timed: tools/uptime.py:146 counts that same case a MISS ('no beat time'). The
    # seats are still kept (PHONE-SEATS-BLIND: no invented silence) but the meter may not claim GREEN over them.
    beat, has_field = {}, set()
    for x in phone_rows:
        nm = str(x.get('name'))
        if 'log_age_s' not in x:
            beat[nm] = None
            continue
        has_field.add(nm)
        try:
            v = None if x.get('log_age_s') is None else float(x.get('log_age_s'))
        except (TypeError, ValueError):
            v = None
        # PHONE-SEATS-NAN (t_261128132301a38c7d, antares' review Low): json can carry NaN and float('nan') is never
        # > PHONE_BEAT_S - a comparison-based test lets a junk beat read FRESH. math.isfinite is the honest one:
        # nan/inf is not a time, so the phone joins the no_beat naming instead of hiding in the fresh row.
        beat[nm] = v if v is None or math.isfinite(v) else None
    adj, silent_hit, no_beat = [], {}, []
    no_ans = {}                                             # SEATS-PRODUCE: {phone: door calls with no answer}
    for name, row in (produced or {}).items():
        try:
            calls, answered = int(row.get('calls') or 0), int(row.get('answered') or 0)
        except (TypeError, ValueError, AttributeError):
            continue
        if calls >= PRODUCE_MIN_CALLS and answered == 0:
            no_ans[name] = calls
    for name, busy, total in present:
        age = beat.get(name)
        if name in no_ans:
            adj.append((name, 0, total))
            continue
        if age is None:
            adj.append((name, busy, total))
            if name in has_field:
                no_beat.append(name)
        elif age > PHONE_BEAT_S:
            adj.append((name, 0, total))
            silent_hit[name] = age // 60
        else:
            adj.append((name, busy, total))
    seats, missing = with_missing(adj, known)              # PHONE-MISSING: an absent phone still counts
    busy, total = sum(s[1] for s in seats), sum(s[2] for s in seats)
    st, why = rule_seats(busy, total, open_n, held, dry, fresh)
    # PHONE-UP (the admin 12-09 ~7:2x PM local: "why it read 0/23 on the phones? all phones are working"): with an empty card
    # queue every seat reads 'waiting for a card' and the meter went RED over live phones. UP = the phone is present, its beat
    # is not silent and the door answers; ON A CARD = busy. RED only when the phones are DOWN (up < SEATS_RED of the seats),
    # the state stays RED when up but starved (IDLE-IS-RED, 12-01) - only the words change (tools/test_phone_up.py).
    down = set(silent_hit) | set(no_ans) | set(missing)
    up_n = sum(t_ for n_, b_, t_ in adj if n_ not in down)
    # IDLE-IS-RED stays (the admin 12-01: "how it is possible you see 0/15 phones active and you allow yourself to ignore it"):
    # an up phone with no card is a SUPPLY fault the leader fixes, so the state is never lowered here; the line only tells
    # UP from ON A CARD so it never reads as dead phones (engine 12-09 00:4xZ, keeps 85b79cf91).
    if st == RED and up_n >= SEATS_RED * total and not open_n and not fresh:
        why += ' - the phones are up and waiting: the card queue is empty, the leader refills it'
    why = why.replace('%d of %d phone seats at work' % (busy, total), '%d up \u00b7 %d on a card of %d' % (up_n, busy, total), 1)
    under = plan_unexplained(plan)                          # SEAT-PLAN-WHY: a planned number nobody explained
    # PHONE-SEATS-STALE-FIX (t_261127084423ecc38b, atlas 11-27): a beat with NO time is not verified work. uptime.py:146
    # calls the same field a MISS ('phone_honor (no beat time)'); the seat count keeps the line (PHONE-SEATS-BLIND: never
    # invent a silence out of a reading that cannot be timed) but it may not claim GREEN over it. Measured before this
    # line existed: one phone with log_age_s None read '15/15 GREEN', two of three read '15/15 GREEN'.
    if (missing or silent_hit or under or no_beat or no_ans) and st == GREEN:   # never a stale GREEN (PHONE-MISSING's rule)
        st = AMBER
    gone = dict((s[0], s[2]) for s in seats)
    shown = ['%s %d/%d%s' % (n, b, t_, (' (silent %d min (hub))' % silent_hit[n]) if n in silent_hit else
                             (' (0 answers of %d door calls in 1 h)' % no_ans[n]) if n in no_ans else '')
             for n, b, t_ in adj]
    why2 = why + ' (%s)' % ', '.join(shown + ['missing: %s (0 of %d seats)' % (n, gone[n]) for n in missing])
    if no_beat:
        why2 += '; hub: no beat time for %s; the line is kept' % ', '.join(no_beat)
    if under:
        why2 += '; plan under its memory default: %s' % '; '.join(under)
    if audit:                                               # PHONE-FILL: what the answers yield (words only, never the state)
        why2 += '; ' + str(audit)[:200]
    facts = {'audit_yield': str(audit)[:200]} if audit else {}
    return meter('phone_seats', '%d/%d' % (busy, total), '>= %d %% at work' % (100 * SEATS_RED), st,
                 why2, 'agent_ctl list (the phones\' own lines)', busy=busy, total=total, open_phone=open_n,
                 missing=missing, silent=sorted(silent_hit), plan_no_why=len(under), no_answers=sorted(no_ans),
                 held=str(held)[:110], dry=str(dry)[:200], **facts)


NO_ACT_H = 6.0
NO_ACT_SKIP = ('phone', 'server', 'desktop')
PROOF_STAMPS = ('done_at', 'claimed_at')         # what a copy row may prove with: the close and the claim are the
                                                 # seat's own acts, updated_at is not - every note on a row bumps it, and
                                                 # the autolander writes LANDED / CODEX-VERIFY notes all day (round 3)
PROOF_CLOSED = ('done', 'void')                  # a copy row proves a seat acted only when the seat CLOSED it: an open
                                                 # row's ownership can move on after the copy was taken (CODEX 12-03)     # phones have phone_seats; the bot and the desktop-app seats act elsewhere


def no_act_seats(rows_a):
    """{seat name: {its names and hub id}} for every RUNNING seat SEAT-NO-ACT watches (not a phone, the bot or a desktop
    app). Pure; board_rows_all reads exactly these ids, so the meter and its read never disagree on who is watched."""
    seats = {}
    for a in rows_a or []:
        if not isinstance(a, dict) or not a.get('running') or str(a.get('harness') or '') in NO_ACT_SKIP:
            continue
        if str(a.get('health') or '') == 'limited':       # SEAT-HELD: out of quota is a named cause, not a silence (below)
            continue
        name = str(a.get('name') or a.get('id') or '')
        if name:
            ids = {name}                                   # every id the board may key this seat by: name, id and hub id alike
            for key in ('hub_id', 'id'):
                if a.get(key):
                    ids.add(str(a[key]))
            seats[name] = ids
    return seats


def limited_seats(rows_a):
    """SEAT-HELD (engine_helper 12-04, row t_2612041143205b2478): the running seats agent_ctl calls 'limited' (their plan is out
    of quota, so their waker holds every DM): sorted names. A restart cannot fix them and more usage is the admin's money call,
    so seat_no_act names them instead of counting their silence."""
    return sorted(str(a.get('name') or a.get('id')) for a in rows_a or []
                  if isinstance(a, dict) and a.get('running') and str(a.get('harness') or '') not in NO_ACT_SKIP
                  and str(a.get('health') or '') == 'limited' and (a.get('name') or a.get('id')))


def seat_no_act_meter(rows_a, rows, now, hours=NO_ACT_H):
    """SEAT-NO-ACT (site 92732, measured 12-02): gemini_paid was DEAD 38 h (12-01 01:58Z - 12-02 15:24Z) - the Google plan
    dropped its model and every turn ended before it began - while every list said 'awake', and no meter saw it. A RUNNING
    seat (agent_ctl list: running true, not a phone, the bot or a desktop app) whose rows on the board show no act of its
    own - a claim, a close, an update while it held the row - in `hours` is RED, named with its hours. Pure.
    rows_a: agent_ctl's agent rows; rows: board rows of every lane (claimed, done, blocked)."""
    seats = no_act_seats(rows_a)
    last = {}
    for r in rows or []:
        who = {str(r.get('assignee') or ''), str((r.get('claim') or {}).get('by') or '')} - {''}
        # a CLOSED row proves the seat's act by its claim/close stamps only: its updated_at is the lander's
        # notes after the close (SEAT-NO-ACT-NOTE, the hub-read twin of SNAPSHOT-NOTE round 3)
        stamps = [_ts(r.get(k)) for k in (('claimed_at', 'done_at') if str(r.get('status') or '') in PROOF_CLOSED
                                          else ('claimed_at', 'done_at', 'updated_at'))]
        t = max([x for x in stamps if x] or [0])
        for name, ids in seats.items():
            if who & ids and t > last.get(name, 0):
                last[name] = t
    quiet = sorted(((name, (now - last[name]) / 3600.0 if name in last else None) for name in seats
                    if now - last.get(name, 0) >= hours * 3600), key=lambda x: -(x[1] or 1e9))
    if not seats:
        return blind('seat_no_act', 'agent_ctl list', ValueError('no running seat in the list'))
    lim = limited_seats(rows_a)
    lim_words = ('; %d seat(s) out of quota, not counted: %s (their waker holds the DMs until the plan resets)' % (
        len(lim), ', '.join(lim))) if lim else ''
    if not quiet:
        return meter('seat_no_act', 0, '0 running seats idle %d h' % hours, GREEN,
                     'every one of %d running seats acted on a row in the last %d h%s' % (len(seats), hours, lim_words),
                     'agent_ctl list + board rows')
    names = ', '.join('%s (%s)' % (n, ('%.0f h' % h) if h is not None else 'no row on record') for n, h in quiet[:6])
    return meter('seat_no_act', len(quiet), '0 running seats idle %d h' % hours, RED,
                 '%d running seat(s) with no act on a row in %d h: %s - read its model and its waker first%s' % (
                     len(quiet), hours, names, lim_words), 'agent_ctl list + board rows', quiet=[n for n, _h in quiet])


HELD_H = 1.0                                     # a pause younger than this is a step (a restart, a RAM park), not a hold
HELD_OK_BY = ('admin', 'night')                  # the admin's own press, and the night window's schedule (his dated word)
HELD_SKIP = ('phone', 'server', 'loop')          # phones have phone_seats; the bot acts on its server; a loop seat is closed
MODES_PATH = os.path.join(CC, 'agent_modes.json')
NIGHT_OPEN_H = 14                                # the night window opens 14:00Z (agent_ctl NIGHT_UTC); a night rest still
NIGHT_LIFT_GRACE_S = 1800                        # standing 30 min after that was never lifted (12-08: NIGHT-LIFT-FIRST)


def seat_held_meter(rows_a, modes, open_n, now, hours=HELD_H):
    """SEAT-HELD-BY-AGENT (engine 12-09; the admin 11:10Z: "master say full power so everyone help you and you freeze the agents
    and not only the tasks"; 11:11Z: "what reason super leader have to make himself or his agents weak?"). Measured that hour:
    rigel, deneb, altair and sirius sat paused on the desktop by engine's own stop and gemini_paid by site's (23.8 h) while 55
    open rows had no holder - and no meter named them, because seat_no_act watches RUNNING seats only. A seat agent_ctl reads
    'dormant' (a pause) is held when an AGENT made the pause (not the admin's own press, not the night window's schedule) and
    the pause is older than `hours`; RED while open rows wait. A night-window rest still standing 30 min after the window
    opened is held too: the schedule failed to lift it (12-08: atlas missed its whole window, NIGHT-LIFT-FIRST 9995d5214).
    Pure. rows_a: agent_ctl list rows; modes: agent_modes.json ({name: {mode, by, at, why}}); open_n: rows nobody holds."""
    modes = modes if isinstance(modes, dict) else {}
    gm = time.gmtime(now)
    night_open = calendar.timegm((gm.tm_year, gm.tm_mon, gm.tm_mday, NIGHT_OPEN_H, 0, 0))
    window_late = gm.tm_hour >= NIGHT_OPEN_H and now - night_open >= NIGHT_LIFT_GRACE_S
    held = []
    for a in rows_a or []:
        if not isinstance(a, dict) or str(a.get('health') or '') != 'dormant':
            continue
        if str(a.get('harness') or '') in HELD_SKIP:
            continue
        name = str(a.get('name') or a.get('id') or '')
        if not name:
            continue
        mm = modes.get(name)
        if not isinstance(mm, dict):
            mm = modes.get(str(a.get('id') or ''))
        mm = mm if isinstance(mm, dict) else {}
        by = str(mm.get('by') or '')
        if by == 'night' and window_late:
            held.append((name, 'night (the window opened %.1f h ago and did not lift it)' % ((now - night_open) / 3600.0), None))
            continue
        if by in HELD_OK_BY:
            continue
        t = _ts(mm.get('at'))
        age = (now - t) / 3600.0 if t else None
        if age is not None and age < hours:
            continue
        held.append((name, by or 'unknown: its door holds the why', age))
    src = 'agent_ctl list + agent_modes.json + board rows nobody holds'
    if not held:
        return meter('seat_held', 0, '0 seats held by an agent', GREEN,
                     'no seat sits paused by an agent (the admin\'s own pauses and the night schedule excepted)', src)
    names = ', '.join('%s (by %s%s)' % (n, b, (', %.1f h' % h) if h is not None else '') for n, b, h in held[:8])
    if not open_n:
        return meter('seat_held', len(held), '0 seats held by an agent', AMBER,
                     '%d seat(s) paused by an agent, but no open row waits: %s' % (len(held), names), src,
                     held=[n for n, _b, _h in held])
    return meter('seat_held', len(held), '0 seats held by an agent', RED,
                 '%d seat(s) paused by an agent while %d open row(s) have no holder: %s - a freeze holds ROWS, never seats: '
                 'resume them (agent_ctl.py start; a desktop seat: desk_seat.py resume <id>)' % (len(held), open_n, names), src,
                 held=[n for n, _b, _h in held])


def read_modes_file(path=None):
    """agent_modes.json as a dict; any other shape or a missing file reads {} (SHAPE-TRUST)"""
    try:
        with open(path or MODES_PATH, encoding='utf-8') as fh:
            d = json.load(fh)
    except (OSError, ValueError):
        return {}
    return d if isinstance(d, dict) else {}


def open_unheld_n(call=None):
    """how many todo rows nobody holds (no assignee) - the work a held seat could take"""
    if call is None:
        sys.path.insert(0, CC)
        import cc as _cc
        call = _cc.Hub('engine').call
    r = call('/api/v2/tasks?status=todo&limit=2000') or {}
    rows = r.get('tasks') or r.get('rows') or [] if isinstance(r, dict) else []
    return sum(1 for x in rows if isinstance(x, dict) and not x.get('assignee'))


NO_ACT_PER_SEAT = 10                    # a seat's newest rows (any status, newest first): its last act is the first


def board_rows_all(ids=None, call=None):
    """claimed and blocked rows of every lane, plus each watched seat's NEWEST rows by assignee (None ids: the old
    done page). SEAT-NO-ACT-PAGED (engine 12-02 ~11:3x AM local, measured): the hub caps a page at 1,000 rows and the
    phones close ~620 an hour, so `status=done&limit=2000` reached back 1.7 h, not 6 - at 16:09Z vega read 'no row on
    record' while it had closed a row at 14:47Z and claimed two at 16:23Z. `assignee=<id>` is filtered and sorted newest
    first by the hub (0.4 s a call); the calls run 8 at a time. `call` is the hub's call (a plant passes its own)."""
    if call is None:
        sys.path.insert(0, CC)
        import cc as _cc
        call = _cc.Hub('engine').call
    out, seen = [], set()

    def add(rows):
        for r in rows or []:
            if not isinstance(r, dict):
                continue
            k = r.get('id')
            if k:
                if k in seen:
                    continue
                seen.add(k)
            out.append(r)

    def page(q):
        r = call(q) or {}
        return r.get('tasks') or r.get('rows') or []

    for st in ('claimed', 'blocked') + (() if ids else ('done',)):
        add(page('/api/v2/tasks?status=%s&limit=2000' % st))
    if ids:
        import urllib.parse
        from concurrent.futures import ThreadPoolExecutor
        qs = ['/api/v2/tasks?assignee=%s&limit=%d' % (urllib.parse.quote(str(i)), NO_ACT_PER_SEAT) for i in sorted(ids)]
        with ThreadPoolExecutor(max_workers=8) as ex:
            for rows in ex.map(page, qs):
                add(rows)
    return out


def no_act_proof(rows_a, now, snap_rows=None, hours=NO_ACT_H):
    """SNAPSHOT-FIRST (site 12-03, the hub's load: engine[vitals.py] was the hub's top task-list reader, 1,005 GET
    /api/v2/tasks 15:00-17:18Z - every reading paid 2 status pages + one assignee read per watched id, ~27 calls, and the
    hourly job, vitals_reds_live's 5-min --only run and the hold's live recheck each run the whole reading).
    -> (proof rows, {seat: ids} still to read). board_snapshot's copy (every lane and fleet, at most MAX_AGE_S old) holds
    older versions of hub rows, and the hub lists a seat's rows newest-updated first, so a seat the copy shows acting
    within `hours` reads as acting from the hub too: its proof row stands in for its assignee reads. Every other seat is
    read exactly as before, and a stale or missing copy proves nothing (every seat is read). Only a CLOSED row proves it
    (PROOF_CLOSED): an open row the copy shows the seat holding may have been claimed or reassigned by another seat since
    the copy was taken, and then the hub counts it for nobody - so the seat is read as before (CODEX-VERIFY 12-03). The
    stamp it proves with is PROOF_STAMPS (the close, the claim): updated_at is bumped by any agent's NOTE, so a row closed
    7 h ago and touched 1 h ago by the lander would keep a dead seat GREEN (CODEX-VERIFY 12-03 round 3). Pure when
    snap_rows is given."""
    seats = no_act_seats(rows_a)
    if snap_rows is None:
        try:
            _tools()
            import board_snapshot
            snap_rows = board_snapshot.rows(lane=None, fallback=lambda: [])    # older than MAX_AGE_S: [], every seat is read
        except Exception:                                                    # noqa: BLE001 - no copy: the old reads
            snap_rows = []
    watched = set().union(*seats.values()) if seats else set()
    cut, proof, done = now - hours * 3600, [], set()
    for r in snap_rows or []:
        if not isinstance(r, dict):
            continue
        who = {str(r.get('assignee') or ''), str((r.get('claim') or {}).get('by') or '')} & watched
        if not who or str(r.get('status') or '') not in PROOF_CLOSED:
            continue
        t = max([x for x in (_ts(r.get(k)) for k in PROOF_STAMPS) if x] or [0])
        if t >= cut:                                         # the meter's own rule: quiet is now - last > hours
            proof.append(r)
            done.update(n for n, ids in seats.items() if who & ids)
    return proof, {n: ids for n, ids in seats.items() if n not in done}


def seat_twice_meter(rows_a):
    """TWICE-METER (row t_2611300121286c4ea0): a seat that runs on the desktop AND on the laptop answers the same DMs and claims the
    same rows twice (lyra and vega ran 20-22 h on both, 11-29, 1.6 GB of laptop RAM, and nothing showed it). agent_ctl's desktop_row
    marks such a row `twice: true` (false on every seat a fresh desktop reading compared); this is RED while any seat carries true and
    names them with the laptop pid its why holds. GREEN only when some seat row says it looked (a bool), AMBER when none does. Nothing is stopped here: the lead decides which copy stays."""
    seats = [r for r in rows_a if isinstance(r, dict)] if isinstance(rows_a, list) else []
    if not seats:
        return blind('seat_twice', 'agent_ctl list', ValueError('the agent_ctl list carried no seat row'))
    twice = [r for r in seats if r.get('twice') is True]
    looked = [r for r in seats if isinstance(r.get('twice'), bool)]
    names = sorted(str(r.get('name') or '?')[:30] for r in twice)
    if not twice and not looked:                 # no row says it LOOKED: an older agent_ctl, or no fresh desktop reading at all
        return meter('seat_twice', None, '0 seats running twice', AMBER,
                     'unreadable: no seat row carries a twice value (%d seat rows read) - agent_ctl without TWICE-METER, or no fresh '
                     'desktop reading to compare the laptop with' % len(seats), 'agent_ctl list (twice)')
    why = ('%d seat(s) run on the desktop and on the laptop at once: %s (agent_ctl stop <name> --by <lead> on the copy the lead '
           'does not keep; agent_ctl list --json carries each why_desktop with the laptop pid)' % (len(twice), ', '.join(names))
           if twice else 'no seat runs on both machines (%d of %d seat rows compared with a fresh desktop reading)' % (len(looked), len(seats)))
    return meter('seat_twice', len(twice), '0 seats running twice', RED if twice else GREEN, why, 'agent_ctl list (twice)', seats=names)


def phone_cards_open(open_all, now_s):
    """(open_n, fresh_n, oldest_fresh_age_s): the phone cards nobody took past the grace, the ones still inside it, and the age of the
    oldest of those (None when none). PHONE-OPEN-GRACE's split, one place for the first read and the re-read."""
    ages = [now_s - (_ts(r.get('created_at')) or 0) for r in open_all]
    old = [a for a in ages if a > PHONE_OPEN_GRACE_S]
    fresh = [a for a in ages if a <= PHONE_OPEN_GRACE_S]
    return len(old), len(fresh), (max(fresh) if fresh else None)


def phone_seats_resample(first, open_n, fresh_n, oldest_age, dry, again, sleep=time.sleep):
    """PHONE-SEATS-RESAMPLE (engine_helper 12-03, row t_261203231911e78029): the 23:09Z reading took the seconds between two
    rounds - 16 cards just posted, the seats not yet on them - and read RED '1 of 16'; the live meter read 15/16 five minutes
    later and LEAD-HOLD stopped engine on the red. A RED that rests only on fresh cards (none past the grace, no dry supply)
    is read ONCE more after the oldest fresh card is PHONE_OPEN_GRACE_S old (at most that long a wait); the second reading is
    the one written, 're-read after N s' in its why. Real idleness stays RED (IDLE-IS-RED, the admin 12-01): it is still
    under the bar on the second reading. `again()` re-reads the agent list and the board and answers a meter."""
    if first.get('state') != RED or open_n or not fresh_n or dry:
        return first
    f = first.get('facts') or {}
    if not f.get('total') or f.get('busy', 0) / float(f['total']) >= SEATS_RED:
        return first
    wait = max(0.0, min(float(PHONE_OPEN_GRACE_S), PHONE_OPEN_GRACE_S - (oldest_age or 0.0)))
    sleep(wait)
    try:
        second = again()
    except Exception as e:                                      # noqa: BLE001 - a re-read that fails leaves the first, said so
        first = dict(first)
        first['why'] = '%s [the re-read after %d s failed: %s]' % (first.get('why'), wait, str(e)[:60] or type(e).__name__)
        return first
    second = dict(second)
    second['why'] = '%s [re-read after %d s; the first reading was %s: %s]' % (second.get('why'), wait, first.get('value'), str(first.get('why'))[:90])
    return second


def m_fleet(slow=True, list_fn=None, plan_fn=None, held='', dry='', audit='', sleep_fn=time.sleep):
    """the fleet's meters. `list_fn` is the agent_ctl list seam (None runs the real subprocess); it answers the decoded
    JSON the subprocess prints. `plan_fn` is the seat-plan seam (None reads the hub's artifact - SEAT-PLAN-WHY), so a
    test can hold the phone's context still without a network."""
    out = []
    rows = None
    _oldest = None                       # PHONE-SEATS-RESAMPLE: the age of the oldest card still inside the grace
    try:
        _tools()
        import round as RD
        import loop_v2
        rows = free_rows_retry(RD)                       # ROUND-BLIND: one retry past a hub restart
        st = RD.read()
        if rows is None:
            raise OSError('the board snapshot and the hub read both failed')
        open_all = [r for r in rows if str(r.get('status')) == 'todo' and str(r.get('status')) != 'void'
                    and not r.get('assignee')
                    and loop_v2.is_phone_card(r.get('title')) and not RD.answered(r)]
        now_s = time.time()           # PHONE-OPEN-GRACE: only a card open longer than the grace is 'not taken'
        _open_n, _fresh_n, _oldest = phone_cards_open(open_all, now_s)
        out.append(('open_phone', _open_n))
        out.append(('fresh_phone', _fresh_n))
        age = (time.time() - (_ts(st.get('started')) or time.time())) / 3600.0
        room = RD.room('engine', rows, st)
        out.append(meter('round', st.get('state'), 'open with room', GREEN if st.get('state') in ('open', 'grill') else AMBER,
                         'round %s %s for %.1f h, room engine %d' % (st.get('round'), st.get('state'), age, room), 'round.py',
                         round_state=st.get('state'), room=room, round=st.get('round')))
        done = sorted([r for r in rows if str(r.get('status')) == 'done' and ' Branch ' in str(r.get('title'))
                       and 'STUDY SUPPLY' not in str(r.get('title'))], key=lambda r: str(r.get('updated_at')), reverse=True)[:50]
        share = (sum(1 for r in done if KNOB_IN_TITLE.search(str(r.get('title')))) / float(len(done))) if done else None
        s, why = rule_share(share, NUMEROLOGY_RED, 'of the last %d answered study cards name a knob to set:' % len(done))
        out.append(meter('study_quality', None if share is None else round(share, 2), '< %d %%' % (100 * NUMEROLOGY_RED), s,
                         why, 'board rows (study titles)'))
    except Exception as e:                                          # noqa: BLE001
        out.append(blind('round', 'round.py / the board', e))
    if slow:
        # SEAT-LIST-ERR (engine 12-09 03:4xZ, measured): agent_ctl list failed once (phone_seats: "Command ... timed out") and
        # seat_twice + seat_no_act read 'cannot access local variable rows_a' - the list's own failure, named by nobody.
        rows_a, list_err = None, None
        try:
            if list_fn is None:
                r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(CC, 'agent_ctl.py'), 'list', '--json'],
                                   capture_output=True, text=True, timeout=150, cwd=CC, **NOWIN)
                d = json.loads(r.stdout or '{}')
            else:
                d = list_fn()
            rows_a = d.get('agents', d) if isinstance(d, dict) else d
            tup = dict(o for o in out if isinstance(o, tuple))
            open_n, fresh_n, oldest_n = tup.get('open_phone', 0), tup.get('fresh_phone', 0), _oldest
            _plan = (plan_fn or seat_plan)()
            _prod = door_produced() if plan_fn is None else None
            first_m = phone_seats_meter(rows_a, open_n, plan=_plan, produced=_prod, held=held, dry=dry, fresh=fresh_n, audit=audit)

            def _again():
                # the second reading re-reads BOTH sides: the seats' lines and the board's open cards
                import round as RD2
                import loop_v2 as LV2
                rows2 = free_rows_retry(RD2)
                if rows2 is None:
                    raise OSError('the board read failed')
                open2 = [x for x in rows2 if str(x.get('status')) == 'todo' and not x.get('assignee')
                         and LV2.is_phone_card(x.get('title')) and not RD2.answered(x)]
                o2, f2, _ = phone_cards_open(open2, time.time())
                if list_fn is None:
                    r2 = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(CC, 'agent_ctl.py'), 'list', '--json'],
                                        capture_output=True, text=True, timeout=150, cwd=CC, **NOWIN)
                    d2 = json.loads(r2.stdout or '{}')
                else:
                    d2 = list_fn()
                ra2 = d2.get('agents', d2) if isinstance(d2, dict) else d2
                return phone_seats_meter(ra2, o2, plan=_plan, produced=_prod, held=held, dry=dry, fresh=f2, audit=audit)
            out.append(phone_seats_resample(first_m, open_n, fresh_n, oldest_n, dry, _again, sleep=sleep_fn))
        except Exception as e:                                      # noqa: BLE001
            list_err = e if rows_a is None else None
            out.append(blind('phone_seats', 'agent_ctl list', e))
        try:
            if rows_a is None:                                      # SEAT-LIST-ERR: the list's own failure, not a name error
                raise list_err or ValueError('agent_ctl list gave no rows')
            out.append(seat_twice_meter(rows_a))
        except Exception as e:                                      # noqa: BLE001 - one meter never takes the other down
            out.append(blind('seat_twice', 'agent_ctl list', e))
        try:
            if rows_a is None:
                raise list_err or ValueError('agent_ctl list gave no rows')
            _na_now = time.time()
            _proof, _left = no_act_proof(rows_a, _na_now)         # SNAPSHOT-FIRST: the copy answers each seat it shows acting
            _ids = set().union(*_left.values()) if _left else set()
            out.append(seat_no_act_meter(rows_a, _proof + (board_rows_all(_ids) if _ids else []), _na_now))
        except Exception as e:                                      # noqa: BLE001 - SEAT-NO-ACT never takes the others down
            out.append(blind('seat_no_act', 'agent_ctl list + board rows', e))
        try:
            if rows_a is None:
                raise list_err or ValueError('agent_ctl list gave no rows')
            out.append(seat_held_meter(rows_a, read_modes_file(), open_unheld_n(), time.time()))
        except Exception as e:                                      # noqa: BLE001 - SEAT-HELD never takes the others down
            out.append(blind('seat_held', 'agent_ctl list + agent_modes.json + board rows nobody holds', e))
    return out


# STRAY-WINDOWS (engine 12-01, row t_261201211329b544aa RUN-GATE; the admin ~4:1x PM local with a screenshot of stacked
# console windows titled with the GPU venv's python.exe path: "agents causing a mess on our machines spawning stuff that looks
# like error with no one make sure the system is healthy"). A console a program opened for itself carries the program's own
# path as its title; a window we keep on purpose is named "B4L <WHAT> (<agent>)" (Rule 8). Any visible window titled with a
# program path is a stray: RED, naming the program and what started it.
# STRAY-ELEVATED (forge 12-01, capella's review of 8063be0d named it, row t_2612012327051c3e31): Windows prefixes the
# title of a window raised through UAC with "Administrator: " (sometimes two spaces), so the anchor below skipped exactly
# the console a careful agent is most likely to leave standing - GREEN with an elevated cmd on the admin's screen.
STRAY_RX = re.compile(r'^(?:Administrator: +)?(?:[A-Za-z]:[\\/]|\\\\\?\\).*[\\/](?:python[w0-9.]*|node|cmd|powershell|pwsh|bash|sh|git|nvidia-smi|'
                      r'conhost|opencode|ssh|uv|npm|npx)(?:\.exe)?\b', re.I)

# TERMINAL-OWNED (forge 12-03, row t_2612030109184ec86d): the admin's own Windows Terminal owns the window of the shell
# inside it and titles that window with the shell's path, so STRAY_RX matched HIS terminal and this meter read RED 1 for
# days (measured 12-03 05:5xZ: pid 14956 = "WindowsTerminal.exe -Embedding", created 11-24, titled
# C:\windows\SYSTEM32\cmd.exe). A window the terminal application owns is the admin's own (Rule 2.7: a window on his
# screen is never ours to close), not a spawn of ours without a hidden console. A console a program opens for ITSELF is
# owned by conhost.exe and still reads RED, so the check keeps its teeth. The limit, named: an agent that opened a TAB in
# his terminal is exempt here too - tools/flash_watch.py's window_flashes and RUN-GATE still see that spawn.
TERMINAL_HOSTS = frozenset(['windowsterminal.exe', 'openconsole.exe'])


def terminal_owned(pid):
    """True when the process that owns the window IS the terminal application (psutil image name; False when unreadable)"""
    try:
        import psutil
        return (psutil.Process(int(pid)).name() or '').strip().lower() in TERMINAL_HOSTS
    except Exception:                                           # noqa: BLE001 - an unreadable owner is not an exemption
        return False


def _scan_windows():
    """(the visible [(pid, title)], how many top-level windows were enumerated at all, this process's session id, the active
    console session id). The last two are None when Windows will not answer, and all four are None/[] off a Windows host.

    STRAY-BLIND (forge 12-01, fix of antares' review of 2e4a52d8, row t_261201225532a563ab): the count and the session are
    what tell "no stray console on the admin's screen" from "this process cannot see a screen". agent_ctl starts the fleet's
    hidden jobs CREATE_NO_WINDOW in the agent's own session - session 0 on this laptop - and EnumWindows there still walks
    the top-level windows but reports every one of them invisible (measured 12-01: 0 visible, 9 enumerated, session 0 while
    the admin's screen is session 1), so a bare list of visible windows cannot tell the two apart. An empty desktop is not
    an exception either: nothing in a try/except can catch it."""
    if os.name != 'nt':
        return [], None, None, None
    import ctypes
    from ctypes import wintypes
    user32, kernel32 = ctypes.windll.user32, ctypes.windll.kernel32
    out, seen = [], [0]

    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def each(h, _l):
        seen[0] += 1
        if user32.IsWindowVisible(h):
            n = user32.GetWindowTextLengthW(h)
            if n:
                buf = ctypes.create_unicode_buffer(n + 1)
                user32.GetWindowTextW(h, buf, n + 1)
                pid = wintypes.DWORD()
                user32.GetWindowThreadProcessId(h, ctypes.byref(pid))
                out.append((int(pid.value), buf.value))
        return True
    user32.EnumWindows(each, 0)
    mine = console = None
    try:
        sid = wintypes.DWORD()
        if kernel32.ProcessIdToSessionId(kernel32.GetCurrentProcessId(), ctypes.byref(sid)):
            mine = int(sid.value)
        c = int(kernel32.WTSGetActiveConsoleSessionId())
        console = None if c in (-1, 0xFFFFFFFF) else c      # 0xFFFFFFFF: no console session at all, nothing to compare
    except Exception:                                       # noqa: BLE001 - a session read that fails never blinds on its own
        mine = console = None
    return out, seen[0], mine, console


def visible_windows():
    """[(pid, title)] of every visible top-level window with a title on this desktop (Windows; [] elsewhere)"""
    return _scan_windows()[0]


def stray_windows(wins, who=None, owner=None):
    """the meter of the stray console windows (pure but for who: pid -> 'what started it', and owner: pid -> True when the
    window belongs to the terminal application itself: TERMINAL-OWNED)"""
    owner = owner or (lambda pid: False)
    stray, term = [], []
    for pid, title in wins or []:
        if STRAY_RX.match(str(title).strip()):
            (term if owner(pid) else stray).append((pid, title))
    prog = lambda t: re.split(r'[\\/]', str(t).strip())[-1][:40]
    names = ['%s pid %s%s' % (prog(t), p, (' (%s)' % who(p)) if who else '') for p, t in stray[:5]]
    src = 'EnumWindows (visible, titled with a program path)'
    kept = '; '.join('%s pid %s' % (prog(t), p) for p, t in term[:3])
    if stray:
        why = ('%d console window(s) on the admin\'s screen titled with a program path - a spawn without a hidden console: %s'
               % (len(stray), '; '.join(names)))
        if term:
            why += (' (%d window(s) more are the admin\'s own Windows Terminal, left out: %s)' % (len(term), kept))
        return meter('stray_windows', len(stray), '0', RED, why, src, pids=[p for p, _t in stray])
    if term:
        return meter('stray_windows', 0, '0', GREEN,
                     'no stray console window on the screen (%d window(s) on it are the admin\'s own Windows Terminal: %s)'
                     % (len(term), kept), src, pids=[])
    return meter('stray_windows', 0, '0', GREEN, 'no stray console window on the screen', src, pids=[])


def _started_by(pid):
    """'<its command> <- <its parent's command>', short (psutil), for a stray window's owner"""
    try:
        import psutil
        p = psutil.Process(pid)
        own = ' '.join(p.cmdline())[-80:]
        try:
            par = ' '.join(p.parent().cmdline())[-60:] if p.parent() else 'parent gone'
        except Exception:                                       # noqa: BLE001
            par = 'parent unreadable'
        return '%s <- %s' % (own, par)
    except Exception:                                           # noqa: BLE001
        return 'gone'


PHONE_ANSWERS_REL = 'phone_runner/current/data/phone-answers.json'
MODEL_ROWS_WINDOW_S = 3600


def model_short(model):
    """the name the phones print and model-scores.json keys: the last path part, lower case, ':free' and '-free' dropped
    ('golaptop/beam-free' -> 'beam', 'thinkingmachines/inkling-2-small' -> 'inkling-2-small')"""
    s = str(model or '').strip().lower().rsplit('/', 1)[-1]
    s = s.split(':', 1)[0]
    return re.sub(r'-free$', '', s)


def model_rows_meter(answers, scored, now, window_s=MODEL_ROWS_WINDOW_S):
    """MODEL-ROWS (the admin 12-03 via site 94664: "score null should be impossible"; row t_2612032129006596b2): a model that answered
    on a phone in the last hour and has no row in data/model_value.json (so no bench score on the phone app) is RED. `answers` = the
    phone answer index entries ({model, at}); `scored` = the short names the phones' table holds (live_loop_feed.model_scores_body).
    -> (state, value, why, facts); value = how many answering models have no row"""
    scored = {str(k) for k in (scored or ())}
    seen, missing, newest = {}, {}, ''
    for a in answers or ():
        if not isinstance(a, dict):
            continue
        t = _ts(a.get('at'))
        if t is None or now - t > window_s or t > now + 300:
            continue
        name = model_short(a.get('model'))
        if not name:
            continue
        seen[name] = seen.get(name, 0) + 1
        newest = max(newest, str(a.get('at') or ''))
        if name not in scored:
            missing[name] = missing.get(name, 0) + 1
    if not seen:
        return GREEN, 0, 'no phone answer in the last hour', {'answering': {}, 'missing': {}}
    if missing:
        return RED, len(missing), 'answered on a phone with no row in model_value.json: %s' % ', '.join(
            '%s (%d)' % kv for kv in sorted(missing.items())), {'answering': seen, 'missing': missing, 'newest': newest}
    return GREEN, 0, '%d model(s) answered on the phones in the last hour, all with a row' % len(seen), {'answering': seen, 'missing': {}, 'newest': newest}


def m_model_rows(now):
    """the reader for model_rows_meter: the phone answer index off the hub, the table from live_loop_feed; unreadable is AMBER"""
    try:
        sys.path.insert(0, CC)
        import cc
        body = (cc.Hub('engine').call('/api/artifacts/read?rel=' + PHONE_ANSWERS_REL) or {}).get('body')
        got = json.loads(body) if isinstance(body, str) else body
        got = got if isinstance(got, dict) else {}
        import live_loop_feed as L
        scored = (L.model_scores_body().get('models') or {}).keys()
        state, value, why, facts = model_rows_meter(got.get('index') or [], scored, now)
        idx_at = str(got.get('at') or '')
        t = _ts(idx_at)
        if state == GREEN and (t is None or now - t > 6 * 3600):
            state, why = AMBER, 'the phone answer index is %s old (written %s): a model that answered since is not seen' % (
                'unknown' if t is None else '%.0f h' % ((now - t) / 3600), idx_at or 'never')
        return [meter('model_rows', value, '0 answering models without a row', {'RED': RED, 'AMBER': AMBER}.get(state, GREEN), why,
                      PHONE_ANSWERS_REL + ' + data/model_value.json', **facts)]
    except Exception as e:                                      # noqa: BLE001 - one meter never takes the others down
        return [blind('model_rows', PHONE_ANSWERS_REL, e)]


def m_run_gate(now):
    """RUN-GATE (the admin 12-01 Q5): a task queued over 30 min RED, a gated run ended by its timeout AMBER (b4l_run.gate_meter)"""
    try:
        import b4l_run as RG
        try:
            holders = RG.status()['running']                    # who HOLDS the slots, named in a RED reading (12-03 VITALS-RED row)
        except Exception:                                       # noqa: BLE001 - the reading never depends on it
            holders = None
        state, value, why, facts = RG.gate_meter(RG.runs(), RG.queued_now(), now, holders=holders)
        return [meter('run_gate', value, '0 waiting over 30 min', {'RED': RED, 'AMBER': AMBER}.get(state, GREEN), why,
                      '~/B4L/run_gate/runs.jsonl + pueue status', **facts)]
    except Exception as e:                                      # noqa: BLE001 - one meter never takes the others down
        return [blind('run_gate', 'b4l_run', e)]


def repo_identity_of(name, expect='engine'):
    """REPO-IDENTITY (engine 12-02 retro): the engine repo's own commit name (pure). It read 'vega' from ~11-16 to 12-02 - a
    seat's `git config user.name vega` in a worktree wrote the SHARED .git/config - so 184 of 452 'vega' commits in 48 h
    were engine's, every seat count and fail_signal blame was off, and no meter said so for 16 days."""
    name = (name or '').strip()
    if name == expect:
        return meter('repo_identity', name, expect, GREEN, "the engine repo's commits sign as %r" % expect,
                     'git config user.name in the engine checkout')
    return meter('repo_identity', name or None, expect, RED,
                 'the engine repo signs every unconfigured commit as %r, not %r: seat counts and fail_signal blame go to '
                 'the wrong agent - `git config user.name %s` in the engine checkout (a seat sets its own name per '
                 'worktree or by env)' % (name or 'nothing', expect, expect),
                 'git config user.name in the engine checkout')


def m_repo_identity():
    try:
        r = subprocess.run(['git', '-C', ROOT, 'config', 'user.name'], capture_output=True, text=True, timeout=20,
                           check=True, **NOWIN)
        return [repo_identity_of(r.stdout)]
    except Exception as e:                                      # noqa: BLE001 - one meter never takes the others down
        return [blind('repo_identity', 'git config', e)]


def m_window_flashes(now):
    """WINDOW-FLASHES (engine 12-02, the admin ~8:3x AM local: "those flashing cmds/powershells that keep spaming master
    screen"): stray_windows LOOKS once an hour and read GREEN 0 while windows flashed; tools/flash_watch.py hooks every
    window shown, so this meter counts the console windows that flashed in the last hour and names the worst culprit"""
    try:
        import flash_watch as FW
        value, state, why = FW.flash_meter(FW.read_log(since=now - 3600), now, FW.eye_alive())
        return [meter('window_flashes', value, '0 in an hour', {'RED': RED, 'AMBER': AMBER}.get(state, GREEN), why,
                      '~/B4L/agents/engine/state/window_flash.jsonl (tools/flash_watch.py report)')]
    except Exception as e:                                      # noqa: BLE001 - one meter never takes the others down
        return [blind('window_flashes', 'flash_watch', e)]


def _windows_meter(wins, seen, mine, console, owner=terminal_owned):
    """the stray-windows reading from one scan (pure): BLIND when the eye is not in the admin's own session or saw no window
    at all, the stray count otherwise. A real desktop with nothing visible is still GREEN 0 - that is the honest zero, and
    telling it apart from a blind eye is the whole point of STRAY-BLIND."""
    if seen is not None and mine is not None and console is not None and mine != console:
        return blind('stray_windows', 'EnumWindows',
                     OSError("this process is in session %d, the admin's screen is session %d, so it cannot see it"
                             % (mine, console)))
    if seen == 0:
        return blind('stray_windows', 'EnumWindows', OSError('EnumWindows enumerated no window at all: no desktop here'))
    return stray_windows(wins, who=_started_by, owner=owner)


# LOOP-ERRORS (engine 12-01 ~5:5x PM local; the admin: "why he stuck in errors for hours and no one fix him or even aware he is
# in error? do we have many process that are in error mode and no one fix them?"). free_engine ran 81 times on 12-01 and
# failed 50, with no good run from 15:20Z for 7.5 h ('Prompt is too long' 21x: its loop ran code from the day before, and the
# recovery it had written at 10:19 AM never loaded). Nothing read its runs: it was busy, so no 'stuck' reader fired. A loop
# that keeps running and never succeeds is RED here, naming its newest errors.
LOOP_RUNS = {'free_engine': os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'free_engine', 'logs', 'runs.jsonl')}
LOOP_NO_GOOD_S = 2 * 3600
# CAPPED-WORK (engine 12-01 ~8:5x PM local, measured): free_engine's run cap (RUN_CAP_S 30 min) ends a working run with rc 124,
# empty stdout and 'turns null, error true', so the meter read 'none good' while the 01:18-01:48Z ernie run made 286 assistant
# messages and 128 tool calls. A capped run counts as good when its own session file shows LOOP_CAPPED_MIN_MSGS assistant
# messages inside the run's window (the loop's session folder, LOOP_SESSIONS).
LOOP_SESSIONS = {'free_engine': os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'free_engine', 'claude_cfg', 'projects')}
LOOP_CAPPED_MIN_MSGS = 5


def capped(r):
    """a run its loop's cap ended (pure on the record)"""
    return r.get('rc') == 124 and 'run cap' in str(r.get('tail') or '')


def run_good(r, work=None, name=None):
    """a good run (pure with `work`): no error and rc 0/None, or a capped run whose session shows work"""
    if not r.get('error') and r.get('rc') in (0, None):
        return True
    return bool(work) and capped(r) and (work(name, r) or 0) >= LOOP_CAPPED_MIN_MSGS


def session_work(name, r, roots=None):
    """assistant messages the loop's session files hold inside the run's window [at - secs, at] -> int"""
    root = (roots or LOOP_SESSIONS).get(name)
    end = _ts(r.get('at'))
    if not root or not end:
        return 0
    start = end - float(r.get('secs') or 0) - 60
    t0 = time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(start))
    t1 = time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(end + 60))
    n = 0
    for f in glob.glob(os.path.join(root, '*', '*.jsonl')):
        try:
            if os.path.getmtime(f) < start:
                continue
            with open(f, encoding='utf-8', errors='replace') as fh:
                for ln in fh:
                    if '"assistant"' not in ln:
                        continue
                    m = re.search(r'"timestamp"\s*:\s*"([0-9T:-]{19})', ln)
                    if m and t0 <= m.group(1) <= t1 and '"type":"assistant"' in ln.replace(' ', ''):
                        n += 1
        except OSError:
            continue
    return n


def loop_errors(runs_by_loop, now, work=None):
    """(state, value, why) of the loops' run records (pure with `work`): RED when a loop ran in the last 2 h and none of those
    runs was good. `work(name, record)`: the session's messages of a capped run (CAPPED-WORK), None: a capped run is bad"""
    bad, unknown = [], []
    for name, rs in sorted(runs_by_loop.items()):
        if not rs:
            unknown.append(name)                         # no records is unknown, never evidence of a good run
            continue
        recent = [r for r in rs if (_ts(r.get('at')) or 0) > now - LOOP_NO_GOOD_S]
        good = [r for r in recent if run_good(r, work, name)]
        if recent and not good:
            last_good = next((r.get('at') for r in reversed(rs) if run_good(r, work, name)), None)
            tails = collections.Counter(str(r.get('tail') or '')[:40] for r in recent)
            bad.append('%s: %d runs in 2 h, none good (newest good %s); most: %s' % (
                name, len(recent), last_good or 'never', '; '.join('%s x%d' % kv for kv in tails.most_common(2))))
    if bad:
        return RED, len(bad), '; '.join(bad)
    if unknown:
        return AMBER, None, 'no run records for %s (missing, unreadable or empty runs.jsonl)' % ', '.join(unknown)
    return GREEN, 0, 'every loop had a good run in the last 2 h'


def m_loops(now):
    try:
        runs = {}
        for name, path in LOOP_RUNS.items():
            try:
                with open(path, encoding='utf-8', errors='replace') as f:
                    rows = []
                    for ln in f.read().splitlines()[-400:]:
                        try:
                            d = json.loads(ln)
                        except ValueError:
                            continue
                        if isinstance(d, dict):
                            rows.append(d)
                    runs[name] = rows
            except OSError as e:
                return [blind('loop_errors', path, e)]   # a missing runs file is not an empty history of good runs
        st, val, why = loop_errors(runs, now, work=session_work)
        return [meter('loop_errors', val, '0 loops failing every run', st, why, 'the loops\' runs.jsonl (a capped run: its session file)')]
    except Exception as e:                                      # noqa: BLE001
        return [blind('loop_errors', 'runs.jsonl', e)]


def m_windows():
    """the stray-windows meter. BLIND, never GREEN, when this process cannot see the admin's screen (STRAY-BLIND). Off a
    Windows host there is no such screen and the reading is the one it always was (GREEN 0: the meter speaks about the
    laptop's desktop, and a host without one must not turn the whole reading AMBER)."""
    if sys.platform != "win32":
        return [meter('stray_windows', 0, '0', GREEN, 'no desktop screen on this host', 'EnumWindows')]
    try:
        return [_windows_meter(*_scan_windows())]
    except Exception as e:                                      # noqa: BLE001 - one meter never takes the others down
        return [blind('stray_windows', 'EnumWindows', e)]


# DESKTOP-READING (site's DM 91637 12-01, RUN-GATE C): every machine reports its own reading to ONE file per machine; the
# desktop's is written by tools/desktop_reading.py there (its task "B4L Run Gate Reading", every 2 min) and copied to this
# laptop by desktop_node.py watch (the ssh reader that already watches that machine). The numbers are the gate's own
# (psutil free RAM against b4l_run's 3 GB floor and 90 % ceiling), so a red here means runs there would be refused.
DESKTOP_READING = os.path.join(HOME, 'B4L', 'run_gate', 'machines', 'desktop.json')
DESKTOP_STALE_MIN = 10.0
DESKTOP_RAM_FLOOR_GB = 3.0
DESKTOP_CPU_CEILING_PCT = 90.0


def m_desktop_reading(now, path=None):
    """the desktop's own reading: RED when it is not fresh (the machine or its job is down), when the desktop could not
    read itself, or for a stray console window on its screen (the admin's 12-01 screenshot); AMBER under the gate's 3 GB
    free-RAM floor or over its 90 % CPU ceiling. Orphans are counted in the why, never a state alone: every seat's shell
    outlives the launcher that opened it at boot, so a steady handful is the healthy state (13 measured 12-01)."""
    path = path or DESKTOP_READING
    try:
        rec = load_object(path)
    except (OSError, ValueError) as e:
        return [blind('desktop_reading', path, e)]
    at = _ts(rec.get('at'))
    age_min = (now - at) / 60.0 if at else None
    strays = [s for s in rec.get('stray_windows') or [] if isinstance(s, dict)]
    procs = [p for p in rec.get('procs') or [] if isinstance(p, dict)]
    orph = [o for o in rec.get('orphans') or [] if isinstance(o, dict)]
    ram, cpu = rec.get('ram_free_gb'), rec.get('cpu_pct')
    src = '%s (tools/desktop_reading.py, copied by desktop_node watch)' % path
    facts = {'ram_free_gb': ram, 'cpu_pct': cpu, 'procs': len(procs), 'orphans': len(orph),
             'stray_pids': [s.get('pid') for s in strays]}
    target = '>= %.0f GB free, fresh under %.0f min' % (DESKTOP_RAM_FLOOR_GB, DESKTOP_STALE_MIN)
    if age_min is None or age_min > DESKTOP_STALE_MIN:
        return [meter('desktop_reading', ram, target, RED,
                      'the desktop\'s reading is %s old (its 2-min task or the laptop\'s watch is down): %s' % (
                          '%.0f min' % age_min if age_min is not None else 'of no readable clock',
                          str(rec.get('error') or 'no error line')[:140]), src, **facts)]
    if rec.get('ok') is not True:
        return [meter('desktop_reading', ram, target, RED,
                      'the desktop could not read itself: %s' % str(rec.get('error') or 'ok:false with no words')[:200],
                      src, **facts)]
    if ram is None:
        return [blind('desktop_reading', src, 'the reading has no ram_free_gb')]
    why = '%.1f GB free, %s %% cpu, %d procs, %d orphan(s), %.1f min old' % (ram, cpu, len(procs), len(orph), age_min)
    if strays:
        return [meter('desktop_reading', ram, target, RED,
                      '%d stray console window(s) on the desktop\'s screen: %s' % (len(strays), '; '.join(
                          '%s pid %s%s' % (str(s.get('title'))[-40:], s.get('pid'),
                                           ' (%s)' % s['starter'] if s.get('starter') else '') for s in strays[:4])),
                      src, **facts)]
    if ram < DESKTOP_RAM_FLOOR_GB:
        return [meter('desktop_reading', ram, target, AMBER,
                      why + ' - under the gate\'s %.0f GB floor: a run there is refused' % DESKTOP_RAM_FLOOR_GB,
                      src, **facts)]
    if (cpu or 0) > DESKTOP_CPU_CEILING_PCT:
        return [meter('desktop_reading', ram, target, AMBER,
                      why + ' - over the gate\'s %.0f %% ceiling' % DESKTOP_CPU_CEILING_PCT, src, **facts)]
    return [meter('desktop_reading', ram, target, GREEN, why, src, **facts)]


MASTER_REDS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'state', 'master_reds.json')
MASTER_REDS_STALE_H = 26.0     # the nightly job's cadence: one run a night, so a day without one is a dead job


def m_master_reds(now, path=None):
    """MASTER-REDS-NIGHTLY (row t_26120201460042b531): the nightly master test run's file. The rule lives once, in
    tools/master_reds.py's meter_state (pure); this meter reads it and adds the one thing the file cannot say by itself -
    whether the nightly run happened at all (a stale file is not a clean one)."""
    path = path or MASTER_REDS
    try:
        rec = load_object(path)
    except (OSError, ValueError) as e:
        return [blind('master_reds', path, e)]
    src = '%s (job master_reds_nightly)' % path
    try:
        import master_reds as MR
        st, why, facts = MR.meter_state(rec, now)
    except Exception as e:                                        # noqa: BLE001 - one meter never takes the others down
        return [blind('master_reds', 'master_reds.meter_state', e)]
    state = {'GREEN': GREEN, 'AMBER': AMBER, 'RED': RED}.get(st, AMBER)
    at = _ts(rec.get('at'))
    age_h = (now - at) / 3600.0 if at else None
    red = int(facts.get('red') or 0)
    facts = {'red': red, 'tested': rec.get('tested'), 'sha': str(rec.get('sha') or '')[:12],
             'age_h': None if age_h is None else round(age_h, 1), 'old_unfiled': facts.get('old_unfiled') or []}
    if state == RED:
        return [meter('master_reds', red, '0 red', RED, why, src, **facts)]
    if age_h is None or age_h > MASTER_REDS_STALE_H:
        return [meter('master_reds', red, '0 red', AMBER,
                      'the nightly master run is %s old (job master_reds_nightly): %s' % (
                          ('%.0f h' % age_h) if age_h is not None else 'of no readable clock', why), src, **facts)]
    return [meter('master_reds', red, '0 red', state, '%s (run %.1f h old, sha %s)' % (
        why, age_h, facts['sha'] or '?'), src, **facts)]


def m_lanes(now, held=None):
    # HELD-LANE-2 (engine 12-01 ~3:2x PM local, the vitals half of harness HELD-LANE a9ca4786): closed_lanes read AMBER on
    # 'layer_screen 1' while LAYERS_OFF.json holds the layers (the admin 11-26) - that refusal is the hold working. A layer
    # program refused while the layers are held is left out; AMBER again the day they run
    if held is None:
        try:
            import harness as _H
            held = _H.layers_held()
        except Exception:                                           # noqa: BLE001 - no reading: every lane counts
            held = ''
    try:
        c = collections.Counter()
        with open(CPU_LEDGER, encoding='utf-8', errors='replace') as f:
            for ln in f.read().splitlines()[-3000:]:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                # METER-AGREE: a lane is closed while its newest refusal is under harness.LANE_QUIET_S old (6 h), the
                # harness's own LANE-QUIET window; vitals used 1 h, so a lane refused 3 h ago read GREEN here, AMBER there
                if isinstance(d, dict) and (_ts(d.get('at')) or 0) > now - LANE_QUIET_S:
                    if held and str(d.get('prog')).startswith('layer'):
                        continue                                    # HELD-LANE-2: the layers are held
                    c[str(d.get('prog'))] += 1
        win = '%d h' % round(LANE_QUIET_S / 3600.0)
        return [meter('closed_lanes', dict(c), 'none', AMBER if c else GREEN,
                      ('refused by the CPU switch in the last %s: %s' % (win, ', '.join('%s %d' % kv for kv in c.most_common())))
                      if c else 'no refusal in the last %s' % win, 'cpu_off_refusals.jsonl')]
    except Exception as e:                                          # noqa: BLE001
        return [blind('closed_lanes', 'cpu_off_refusals.jsonl', e)]


BRIDGES = (   # (file, max age h, what reads it) - a producer whose consumer would read stale data
    (os.path.join(HOME, 'B4L', 'agents', 'engine', 'lead_score.json'), 2.0, 'the live page\'s lead score'),
    (os.path.join(HOME, 'B4L_Lanes_shared', 'LIVE_LOOP.data.js'), 0.5, 'the live page'),
    (os.path.join(HOME, 'B4L', 'agents', 'engine', 'plans', 'CORRECTIONS_TODAY.md'), 2.0, 'engine after a reset'),
)


def m_bridges(now):
    stale = []
    for p, h, who in BRIDGES:
        try:
            age = (now - os.path.getmtime(p)) / 3600.0
        except OSError:
            stale.append('%s missing (%s)' % (os.path.basename(p), who))
            continue
        if age > h:
            stale.append('%s %.1f h old > %.1f h (%s)' % (os.path.basename(p), age, h, who))
    return [meter('bridges', len(stale), 0, RED if stale else GREEN, '; '.join(stale) or 'every watched file is fresh',
                  'file ages')]


# SHORTCUT-TRUTH (engine 11-25 retro; the admin 12:3x PM local: "this is our command center app.. the old old old app ..
# this entire time you were working on the wrong app?"): the desktop's 'B4L Suite' icon pointed at %LOCALAPPDATA%\B4L Suite,
# a folder the installer had moved to 'B4L Suite App', so the only B4L icon that opened anything was the retired Kingdom OS
# (launch_cc.vbs). Nothing read the icons. This meter does: every B4L / Bull4Life icon on the desktop and the Start menu -
# RED when its target is missing, AMBER when it opens a retired app.
SHORTCUT_DIRS = [os.path.join(HOME, 'Desktop'), os.path.join(os.environ.get('APPDATA', ''), 'Microsoft', 'Windows',
                                                               'Start Menu', 'Programs')]
SHORTCUT_NAME = re.compile(r'b4l|bull4life|kingdom', re.I)
RETIRED_LAUNCHERS = ('launch_cc.vbs', 'engine_app.vbs', 'launch_engine_app.vbs')


def read_shortcuts(dirs=None):
    """[(shortcut path, target, arguments)] of the B4L icons (top level of each folder; Windows resolves the .lnk)"""
    dirs = SHORTCUT_DIRS if dirs is None else dirs
    # the folders go INTO the script: `powershell -Command <text> <more>` appends <more> to the text, it never fills $args
    # (the first live read 11-25 read no folder and said '0 icons' GREEN)
    folders = ', '.join("'%s'" % d.replace("'", "''") for d in dirs if os.path.isdir(d))
    if not folders:
        return None
    ps = ("$sh = New-Object -ComObject WScript.Shell; foreach ($d in @(%s)) { Get-ChildItem -LiteralPath $d -Filter *.lnk "
          "-ErrorAction SilentlyContinue | ForEach-Object { $s = $sh.CreateShortcut($_.FullName); "
          "'{0}|{1}|{2}' -f $_.FullName, $s.TargetPath, $s.Arguments } }" % folders)
    try:
        p = subprocess.run(['powershell', '-NoProfile', '-Command', ps],
                           capture_output=True, text=True, timeout=60, creationflags=0x08000000)
    except (OSError, subprocess.SubprocessError):
        return None
    rows = []
    for ln in (p.stdout or '').splitlines():
        parts = ln.split('|', 2)
        if len(parts) == 3 and SHORTCUT_NAME.search(os.path.basename(parts[0])):
            rows.append(tuple(parts))
    return rows


def judge_shortcuts(rows, exists=os.path.exists):
    """(state, why) for the B4L icons: RED a target missing, AMBER a retired app's launcher, GREEN otherwise"""
    if rows is None:
        return 'AMBER', 'the icons could not be read (PowerShell)'
    broken = [os.path.basename(s) for s, t, _ in rows if t and not exists(t)]
    retired = [os.path.basename(s) for s, t, a in rows
               if any(r in (str(t) + ' ' + str(a)).lower() for r in RETIRED_LAUNCHERS)]
    if broken:
        return 'RED', 'icon(s) pointing at nothing: %s' % ', '.join(broken)
    if retired:
        return 'AMBER', 'icon(s) opening a retired app: %s' % ', '.join(retired)
    return 'GREEN', '%d B4L icon(s), each opens a live target' % len(rows)


def m_shortcuts(rows=None):
    rows = read_shortcuts() if rows is None else rows
    state, why = judge_shortcuts(rows)
    return [meter('shortcuts', 0 if state == 'GREEN' else 1, 0, state, why, 'the desktop and Start-menu icons')]


# SUPPLY-GATE item 2 (engine 11-25, row t_261125015844e2f109): a seat STALL is the one fault the admin reported by hand
# four or five times in a day - "the free fleet work why they dont have tasks?" - and no meter read it, because every
# supply meter counted CARDS and none counted SEATS. The read is free_flow's own METER line: its pass is the only place
# that holds an awake seat's turn age and the lane's open cards at once, so it writes seat_wait ({seat: minutes waited})
# and this meter only colours it: one seat waiting while cards are open is AMBER, three are RED. PAUSE_FED, so a feed
# that is off on purpose reads PAUSED and not RED - the same rule gpu_duty already follows.
FREE_FLOW_METER = os.path.join(HOME, 'B4L', 'agents', 'engine', 'free_flow.jsonl')
SEAT_WAIT_MIN, SEAT_WAIT_RED, SEAT_WAIT_STALE_MIN = 5.0, 3, 60.0


def m_seat_wait(now, path=None):
    """{seat: minutes waited} from the newest free_flow METER line: AMBER at one seat, RED at three, GREEN at none. A line
    older than SEAT_WAIT_STALE_MIN is AMBER 'unreadable' - a dead feed is not a green supply, and it is not a stall
    reading either. A file with no seat_wait field at all (an old pass) reads the same way, never as GREEN."""
    p = path or FREE_FLOW_METER
    try:
        with open(p, encoding='utf-8', errors='replace') as f:
            lines = f.read().splitlines()[-400:]
    except OSError as e:
        return [blind('seat_wait', 'free_flow.jsonl', e)]
    last = None
    for ln in reversed(lines):
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if isinstance(d, dict) and 'seat_wait' in d:
            last = d
            break
    tgt = '<= %d seat%s waiting' % (SEAT_WAIT_RED - 1, '' if SEAT_WAIT_RED == 2 else 's')
    if last is None:
        # RED, not blind: the file IS there and its passes say nothing about a seat wait (every line predates the field),
        # which is a measurement fault PAUSE_FED can explain as PAUSED while the feeders are off.
        return [meter('seat_wait', None, tgt, RED, 'no METER line with seat_wait yet: the pass in free_flow.jsonl pre-dates '
                      'SUPPLY-GATE, so no seat wait is measured', 'free_flow.jsonl')]
    age = (now - (_ts(last.get('at')) or 0)) / 60.0
    if age > SEAT_WAIT_STALE_MIN:
        return [meter('seat_wait', None, tgt, AMBER, 'the METER line is %.0f min old (a pass every 15 min): the feed is off '
                      'or dead, so no seat wait is measured; the last reading had %d waiting'
                      % (age, len(last.get('seat_wait') or {})), 'free_flow.jsonl')]
    w = {str(k): v for k, v in (last.get('seat_wait') or {}).items()}
    n = len(w)
    st = RED if n >= SEAT_WAIT_RED else (AMBER if n else GREEN)
    if n:
        why = ('%d awake seat(s) waited over %d min while %s open free card(s) were on the board: %s'
               % (n, SEAT_WAIT_MIN, last.get('open_free'), ', '.join('%s %.0f min' % (k, v) for k, v in sorted(w.items()))))
    else:
        why = ('no awake seat waited over %d min with cards open (%s open free, %s awake)'
               % (SEAT_WAIT_MIN, last.get('open_free'), last.get('awake_free')))
    return [meter('seat_wait', n, tgt, st, why, 'free_flow.jsonl (its METER line)', seats=w,
                  open_free=last.get('open_free'), at=last.get('at'))]


AREA_MIX_RED = 4        # AREA-ROUTE: open rows assigned across an area line; 0 GREEN, 1-3 AMBER, above 3 RED


AREA_MIX_LEADS = ('engine', 'site', 'bot')


def _route_explained(notes):
    """AREA-MIX-EXPLAINED (engine 12-10): True when a ROUTED note says AREA-SPILL (idle_route's own spill) or was written by a lead
    (route_row by engine/site/bot): that cross-area hold is on purpose, not a fault."""
    for n in notes or []:
        if isinstance(n, dict) and str(n.get('note') or '').startswith('ROUTED') and (
                'AREA-SPILL' in str(n.get('note')) or str(n.get('by') or '') in AREA_MIX_LEADS):
            return True
    return False


def m_area_mix(now, rows=None, areas_path=None, notes_fn=None):
    """AREA-ROUTE (engine 12-08): open rows whose assignee is outside the row owner's area (site's row on an engine seat or
    the reverse; tools/areas.py decides). GREEN 0, AMBER 1-3, RED above 3; the why names up to 3 rows. A board read that
    fails is AMBER 'unreadable', never GREEN."""
    tgt = '0 mixed assignments'
    try:
        try:
            import areas as _ar
        except ImportError:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import areas as _ar
        amap = _ar.load(areas_path)
        if amap is None:      # no map anywhere (local + hub): unreadable, never a false GREEN 0
            return [blind('area_mix', 'board + areas.json',
                          ValueError('no areas map: local file missing and hub artifact unreachable'))]
        if rows is None:
            sys.path.insert(0, CC)
            import cc as _cc                                         # open rows only: the done page is skipped
            hub = _cc.Hub('engine').call
            if notes_fn is None:                                     # board rows carry no notes: read a flagged row's own detail
                notes_fn = lambda rid: ((hub('/api/v2/tasks/' + rid) or {}).get('task') or {}).get('notes') or []   # noqa: E731
            rows = board_rows_all(call=lambda q: {'rows': []} if 'status=done' in q else hub(q))
    except Exception as e:                                          # noqa: BLE001 - a dead board never blinds the reading
        return [blind('area_mix', 'board + areas.json', e)]
    bad, old = [], []
    since = _ar.updated(areas_path)
    for r in rows or []:
        if not isinstance(r, dict) or r.get('status') not in ('todo', 'claimed', 'in_progress', 'running', 'blocked') or not r.get('assignee'):
            continue
        ok, why = _ar.allowed(r, str(r['assignee']), amap)
        if not ok:
            try:
                if notes_fn is not None and _route_explained(notes_fn(str(r.get('id')))):
                    continue                                          # a spill or a lead's route: on purpose
            except Exception:                                         # noqa: BLE001 - an unreadable row stays counted
                pass
            began = str(r.get('claimed_at') or '') if r.get('status') != 'todo' else ''
            # AREA-GRANDFATHER (engine 12-08): a row its seat began before the map existed is finished where it is (the
            # agent that starts a row finishes it); only a todo row or one begun after the map is new mixing
            (old if began and since and began[:16] < since[:16] else bad).append((str(r.get('id')), str(r['assignee']), why))
    n = len(bad)
    st = RED if n >= AREA_MIX_RED else (AMBER if n else GREEN)
    why = ('no open row sits on a seat outside its owner area' if not n else
           '%d open row(s) assigned outside the owner area: %s' % (n, '; '.join('%s on %s (%s)' % b for b in bad[:3])))
    if old:
        why += '; %d begun before the map (%s) finish where they are' % (len(old), since[:16])
    return [meter('area_mix', n, tgt, st, why, 'board rows + areas.json', rows=[b[0] for b in bad[:3]],
                  grandfathered=[b[0] for b in old])]


RETRO_RED_H = 30          # SKILL-AUDIT: a retro a day (the retro skill); over 30 h is RED, so LEAD-HOLD holds for it
RETRO_DUE_UTC_H = 16      # RETRO-UTC-DAY: a UTC day with no retro of its own is RED from this hour (11 AM local)
UNUSED_AMBER = 5


def m_self(now, audit_path=None, retro_path=None):
    """SuperLeader phase 3 (engine 11-21): engine's own RSI. retro_age - hours since the last retro (retro.jsonl, the retro
    skill writes it): RED over 30 h or never. skills_unused - engine skills that loaded 0 times in 14 days
    (skill_use.json, the job skill_use): AMBER over 5, an input to the next retro, never a hold."""
    out = []
    try:
        import skill_use as SA
        age = SA.retro_age_h(retro_path or SA.RETRO_LOG, now)
        # RETRO-UTC-DAY (engine 11-23 06:0xZ, measured): superleader's retro_daily wants a retro on EVERY UTC day
        # (superleader.c_retro), and 30 h of age lets one pass: a retro at 23:30Z goes RED only at 05:30Z two days on,
        # with the day between empty. So a day with no retro of its own is RED from RETRO_DUE_UTC_H (16:00Z, 11 AM local).
        today = time.strftime('%Y-%m-%d', time.gmtime(now))
        newest_day = None if age is None else time.strftime('%Y-%m-%d', time.gmtime(now - age * 3600.0))
        due = time.gmtime(now).tm_hour >= RETRO_DUE_UTC_H and newest_day != today
        st = RED if age is None or age > RETRO_RED_H or due else GREEN
        out.append(meter('retro_age', age, '< %d h, and one each UTC day by %02d:00Z' % (RETRO_RED_H, RETRO_DUE_UTC_H), st,
                         ('no retro on record: run the retro skill (it turns the day\'s faults into checks, hooks and tools)'
                          if age is None else 'the last retro %.1f h ago%s' % (
                              age, ('; none yet on %s UTC (superleader retro_daily needs one a day)' % today) if due else '')),
                         'retro.jsonl (the retro skill)'))
        with open(audit_path or SA.OUT, encoding='utf-8') as f:
            a = json.load(f)
        un = a.get('unused') or []
        out.append(meter('skills_unused', len(un), '<= %d' % UNUSED_AMBER, AMBER if len(un) > UNUSED_AMBER else GREEN,
                         '%d of %d skills loaded 0 times in %s days (%s); %d descriptions are summaries, not triggers'
                         % (len(un), len(a.get('skills') or []), a.get('days'), ', '.join(un[:4]), len(a.get('not_trigger') or [])),
                         'skill_use.json (job skill_use)'))
    except Exception as e:                                          # noqa: BLE001
        out.append(blind('skills_unused', 'skill_use', e))
    return out


# GUIDES-FRESH (engine 11-27 retro; the admin 2:22 AM local: "your rsi loop with the free fleet isnt producing good results
# that help you"): the study's answers help only once a synthesis pass is merged into the nine leader guides. On 11-27 the
# guides had not changed in 2 days while 4,933 answers piled up - synth-10 sat unmerged 14 h - and no meter turned. The
# study's LAST step is now a meter: hours since a guide file changed, read against the study state's open or merged pass.
GUIDE_DIR = os.path.join(HOME, '.claude-engine', 'skills', 'leader-guides', 'guides')
LM_STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'lead_mastery_state.json')
GUIDES_OPEN_AMBER_H, GUIDES_OPEN_RED_H = 24, 36   # a pass filed and not merged into the guides for this long
GUIDES_UNFILED_RED = 480                         # answers past a merged pass with no new pass filed (2 x SYNTH_EVERY 240)
# GUIDES-FROZEN (engine 11-28, the RSI study wf_c0c098f0-345): the nine guides are frozen on purpose - no agent read a guide
# body since 11-24, PLAYBOOK.md is the memory that is read, and SYNTH-14 was closed unmerged. While this file exists (its
# text is the why), an open pass is the freeze, not a fault: the meter reads GREEN with that why instead of AMBER forever.
GUIDES_FROZEN = os.path.join(HOME, 'B4L', 'agents', 'engine', 'guides_frozen.txt')


def guides_frozen_why(path=None):
    """the freeze's why (the file's first line), or '' when the guides are not frozen"""
    try:
        with open(path or GUIDES_FROZEN, encoding='utf-8') as f:
            return f.readline().strip() or 'frozen'
    except OSError:
        return ''


def guides_fresh(study, mtimes, now, filed_at=None, frozen=''):
    """(state, hours or None, why) for the study's last step (pure). `study`: lead_mastery_state.json ({harvested, synth:
    {k, at_n, merge_row, row}}); `mtimes`: the guide files' modification times; `filed_at`: when the open pass's SYNTH row
    was filed (the board's created_at), so an open pass is judged by how long IT has waited - a pass filed after a quiet
    spell is not RED at birth, and an unrelated guide edit cannot hide one left open for days (CODEX-VERIFY on b7a9cbd6).
    The state is decided on the unrounded hours; only the shown value is rounded."""
    if not mtimes:
        return RED, None, 'no guide file found in %s' % GUIDE_DIR
    age_s = now - max(mtimes)
    syn = study.get('synth') or {}
    k, at_n, merged = syn.get('k'), int(syn.get('at_n') or 0), str(syn.get('merge_row') or '') == 'merged'
    since = len(study.get('harvested') or []) - at_n
    if frozen:
        return GREEN, round(age_s / 3600.0, 1), ('the guides are frozen on purpose (%s); pass %s stays unmerged; the guides '
                                                 'last changed %.1f h ago' % (frozen, k, age_s / 3600.0))
    if not merged and k:
        open_s, basis = ((now - filed_at), 'filed') if filed_at else (age_s, 'guides')   # no filing time: the guides' age
        st = RED if open_s > GUIDES_OPEN_RED_H * 3600 else AMBER if open_s > GUIDES_OPEN_AMBER_H * 3600 else GREEN
        why = 'pass %s (answers to %d) is open, not merged yet: %s %.1f h ago; the guides last changed %.1f h ago' % (
            k, at_n, 'filed' if basis == 'filed' else 'filing time unknown, the guides changed', open_s / 3600.0, age_s / 3600.0)
        return st, round(open_s / 3600.0, 1), why
    if since > GUIDES_UNFILED_RED:
        st, why = RED, ('%d answers since merged pass %s and no new pass filed (the loop files one every 240); the guides last '
                        'changed %.1f h ago' % (since, k, age_s / 3600.0))
    else:
        st, why = GREEN, 'pass %s merged; %d answers since it; the guides last changed %.1f h ago' % (k, max(since, 0), age_s / 3600.0)
    return st, round(age_s / 3600.0, 1), why


def _filed_at(row_id):
    """when the board says the open pass's SYNTH row was made (epoch), from the board snapshot; None when unread"""
    if not row_id:
        return None
    try:
        import board_snapshot
        for r in (board_snapshot.load() or {}).get('rows') or []:
            if r.get('id') == row_id and r.get('created_at'):
                return calendar.timegm(time.strptime(str(r['created_at'])[:19], '%Y-%m-%dT%H:%M:%S'))
    except Exception:                                               # noqa: BLE001 - unread: the guides' age stands in
        return None
    return None


def m_guides(now, state_path=None, guide_dir=None):
    """GUIDES-FRESH: the RSI study's last step as a meter"""
    try:
        gd = guide_dir or GUIDE_DIR
        mt = [os.path.getmtime(os.path.join(gd, f)) for f in os.listdir(gd) if f.endswith('.md')]
        with open(state_path or LM_STATE, encoding='utf-8') as f:
            study = json.load(f)
        syn = study.get('synth') or {}
        filed = _filed_at(syn.get('row')) if str(syn.get('merge_row') or '') != 'merged' else None
        st, hours, why = guides_fresh(study, mt, now, filed_at=filed, frozen=guides_frozen_why())
        return [meter('guides_fresh', hours, 'a filed pass merged within %d h' % GUIDES_OPEN_RED_H, st, why,
                      "lead_mastery_state.json + the board's SYNTH row + the leader guides' file times")]
    except Exception as e:                                          # noqa: BLE001
        return [blind('guides_fresh', 'lead_mastery_state.json', e)]


LOOP2_LEDGER = os.path.join(HOME, 'engine_loop', 'loop2', 'ledger.tsv')
STAGE2_AMBER_D, STAGE2_RED_D = 3.0, 14.0


def stage2_days(queue_n, monthly_ats, now, days=7, active_ats=None):
    """FUNNEL-BALANCE (engine 11-22, the admin: weak tasks waste the fleet): how many days the stage-2 arm queue holds at
    the pace stage 2 has judged arms over the last `days` -> (days or None, judged per day) (pure). Measured 11-22 03:4xZ:
    2,498 arms wait, 36 layer arms judged on 11-21 - about 70 days - while the phones add hundreds of carrying layers a
    day, so nearly every new layer card waits unread."""
    n = sum(1 for a in monthly_ats if a and now - days * 86400 <= a <= now)
    on = days
    if active_ats is not None:
        # STAGE2-ACTIVE-DAYS (engine 11-23 03:0xZ, measured): 11-17..11-20 the card was off (the machine-health freeze),
        # 0 stage-2 rows of any kind, and the 7-day pace counted them as days judged nothing: 14.4 a day and 176 days,
        # while the days the card ran judged 28, 59 and 14 in 3 h. A 24 h slice with no stage-2 row at all (layer, knob
        # or control) measures the machine being off - gpu_duty's and the freeze's meters - not stage 2's pace; the
        # funnel brake reads this figure, so an inflated one starved the phones' supply. The words name the off slices.
        on = stage2_active_days(active_ats, now, days) or days
    per_day = n / float(on)
    if queue_n <= 0:
        # S2-EMPTY (engine 12-03 17:1xZ, measured): with the layer path held, 0 arms waited and 0 were judged, and the
        # None this returned read RED ('nothing judged in 7 days'). No arm waiting is no queue: 0 days, whatever the pace.
        return 0.0, round(per_day, 1)
    return (round(queue_n / per_day, 1) if per_day > 0 else None), round(per_day, 1)


# STAGE2-DAY-FRACTION (engine 11-24 04:2xZ, measured): a 24 h slice with ONE stage-2 row counted as a whole day stage 2
# ran. At 04:02Z the slice 3-4 days back took 6 rows (the freeze's last hours) and the pace fell from 122.5 a day on 4 of
# 7 days to 98.0 on 5 of 7 - stage2_days jumped 19.8 -> 25.1 with the queue up only 39 arms; the slice 6 days back counted
# as a day too with 12 rows and 0 arms judged. A slice now counts as the share of a running day its rows show, up to
# ACTIVE_ROWS_DAY rows (one an hour) for a whole day: 953, 419 and 284 rows count 1 each, 6 rows 0.25, 12 rows 0.5.
ACTIVE_ROWS_DAY = 24


def stage2_active_days(active_ats, now, days=7):
    """the days of the window stage 2 ran, each 24 h slice counted as min(1, its stage-2 rows / ACTIVE_ROWS_DAY) (pure)"""
    if days <= 0:
        return 0.0
    live = [a for a in active_ats or () if a and now - days * 86400 <= a <= now]
    counts = [0] * days                                   # slices partition the window: an exact 24 h boundary counts once, in the older slice
    for a in live:
        counts[min(int((now - a) // 86400), days - 1)] += 1
    return sum(min(1.0, c / float(ACTIVE_ROWS_DAY)) for c in counts)


# WEEKLY-YIELD (engine 11-24 02:4xZ, YIELD-BY-KIND, measured on the loop2 ledger): over 14 days the layer arms gave 73
# monthly passes and 0 weekly pass/keep, the knob sweeps 14 monthly passes and 5 weekly pass/keep while using 56 % of the
# monthly starts - queue days alone (stage2_days) never showed it. This meter reads, per kind of arm, the weekly survivors
# (a monthly pass whose newest weekly read is pass or keep) per 1,000 monthly starts over YIELD_DAYS. Information, never a
# hold: AMBER when the layer path has YIELD_LAYER_MIN monthly passes and not one weekly survivor.
YIELD_DAYS = 14
YIELD_LAYER_MIN = 20
YIELD_KEEP = ('pass', 'keep')


def arm_kind(arm, layer):
    """control (null layers, null twins, LIVE), knob (an arm with no layer: a knob sweep) or layer (pure)"""
    arm = str(arm or '')
    if arm.startswith(('nullz', 'nz', 'NT~', 'LIVE')):
        return 'control'
    return 'knob' if not str(layer or '').strip() else 'layer'


def weekly_yield(rows, now, days=YIELD_DAYS):
    """{kind: {'starts', 'monthly_pass', 'weekly_survive', 'per_1000'}} from ledger rows (dicts) (pure)"""
    out, passes, weekly = {}, {}, {}
    for r in rows:
        t = _ts(r.get('at'))
        if not t or t < now - days * 86400 or t > now:
            continue
        kind = arm_kind(r.get('arm'), r.get('layer'))
        k = out.setdefault(kind, {'starts': 0, 'monthly_pass': 0, 'weekly_survive': 0, 'per_1000': None})
        if r.get('stage') == 'monthly':
            try:
                k['starts'] += int(r.get('n') or 0)
            except ValueError:
                pass
            if r.get('status') == 'pass':
                passes[r.get('arm')] = kind
        elif r.get('stage') == 'weekly':
            weekly[r.get('arm')] = r.get('status')                   # rows run oldest first: the newest read wins
    for arm, kind in passes.items():
        out[kind]['monthly_pass'] += 1
        if weekly.get(arm) in YIELD_KEEP:
            out[kind]['weekly_survive'] += 1
    for k in out.values():
        k['per_1000'] = round(1000.0 * k['weekly_survive'] / k['starts'], 2) if k['starts'] else None
    return out


LAYERS_OFF_FILE = os.path.join(HOME, 'engine_loop', 'loop2', 'LAYERS_OFF.json')


def yield_state(y, layers_held):
    """the yield meter's colour (pure): AMBER when layers pass monthly and none holds weekly - unless the layers are already
    held by a decision (LAYERS-OFF, the admin 11-26: 'sound like junk to me'), when the alarm has been answered and would only
    make work for a question already decided"""
    lay = y.get('layer') or {}
    if (lay.get('monthly_pass') or 0) >= YIELD_LAYER_MIN and not lay.get('weekly_survive') and not layers_held:
        return AMBER
    return GREEN


def m_weekly_yield(now, path=None, held_path=None):
    try:
        import csv
        with open(path or LOOP2_LEDGER, encoding='utf-8') as f:
            y = weekly_yield(list(csv.DictReader(f, delimiter='\t')), now)
        tot_s = sum(k['starts'] for n, k in y.items() if n != 'control')
        tot_w = sum(k['weekly_survive'] for n, k in y.items() if n != 'control')
        held = os.path.exists(held_path or LAYERS_OFF_FILE)
        st = yield_state(y, held)
        parts = ', '.join('%s %d of %d monthly passes held weekly on %d starts (%s per 1,000)'
                          % (n, k['weekly_survive'], k['monthly_pass'], k['starts'], k['per_1000'])
                          for n, k in sorted(y.items()) if n != 'control')
        return [meter('weekly_yield', round(1000.0 * tot_w / tot_s, 2) if tot_s else None,
                      'weekly survivors per 1,000 monthly starts', st,
                      'over %d days: %s%s' % (YIELD_DAYS, parts or 'no stage-2 row',
                                              '; layers OFF by engine\'s own switch (LAYERS_OFF.json, 11-26)' if held else ''),
                      'loop2 ledger.tsv (monthly + weekly rows)', by_kind=y)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('weekly_yield', 'loop2 ledger.tsv', e)]


def m_card_share(now, path=None):
    """CARD-KINDS: the card's busy time by kind of work over 24 h - the indicator path (stage2: loop_v2's layer and
    weekly arms) against config work (hunt, gate). Information for the lead's split, never a gate."""
    try:
        rows = []
        with open(path or GPU_LOG, encoding='utf-8') as f:
            for ln in f.read().splitlines()[-2000:]:
                try:
                    rows.append(json.loads(ln))
                except ValueError:
                    continue
        sh, mins = card_share(rows, since=now - 86400)
        return [meter('card_share', sh, 'stage2 first', GREEN,
                      ('the card\'s busy time over %d minutes: %s' % (mins, ', '.join('%s %.0f %%' % kv for kv in sh.items())))
                      if sh else 'no minute with kinds on record yet', 'gpu_duty.jsonl kinds (nvidia-smi compute apps)')]
    except Exception as e:                                          # noqa: BLE001
        return [blind('card_share', 'gpu_duty.jsonl', e)]


# LEAD-SHARE (engine 11-26, row t_261126014438348578): the admin asked whether engine leads a team or builds everything
# with site. Measured in the lander's own record: engine sent 200 of 341 LANDED lines since 11-23 and 7 of 7 today. A lead
# that lands half the code is not leading, so the share sits in front of engine at every wake as a meter, not in a plan
# file. The day is the ADMIN's day (America/New_York local midnight, UTC-5 in winter and UTC-4 in DST), so "today"
# means the same civil day to the meter and to the person reading it; a fixed 86400-second step cannot cross DST correctly.
LAND_EVENTS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'records', 'land_events.jsonl')
LEAD_NAME = 'engine'
LEAD_SHARE_GREEN, LEAD_SHARE_AMBER, LEAD_SHARE_MIN_N = 30.0, 45.0, 10
# LEAD-SHARE-DAY (forge 11-30, row t_261130065310145466): the landings are strongly diurnal (11-29 read 41 of 84 = 48.8 %
# at 07:07 local and the same 41 built over that day's 414 landings is 9.9 %), so TODAY carries the colour only once its
# landings reach this share of the last full day's - before that it is a partial-day ratio, shown but not judged.
LEAD_SHARE_TODAY_FRAC = 0.5
LOCAL_DAY_OFFSET_H = -5
# LEAD-SHARE-HONEST (atlas 11-26, row t_2611260532438b6b06): the record's 'agent' is who SIGNED THE READY, not who
# built the code. Measured: engine's d139d8b2 carried engine_helper2's bf836d59 (no LANDED line of its own) under
# engine's READY, and 44 of the record's lines repeat a sha. So a landing counts for its sender as BUILT unless the
# commits it brought into the trunk were authored by another named agent - then it is CARRIED and the ratio does not
# credit it. Authorship of the landing HEAD cannot tell this (engine's own commits are authored router1, a shared seat
# identity, and the lander writes 'B4L Suite'), and `git branch -a --contains` cannot either: an ancestor commit is
# contained in every branch that grew after it (bf836d59 sits in six) and helper branches are deleted once landed.
# The rule therefore reads the trunk's first-parent chain: for each landing, the commits between its head and the
# nearest other landing head. The row assignee is NOT used: land_events.jsonl holds no row id, and a hub call per
# landing would sit inside a live-page meter. When the trunk cannot be read the sender count stands and the why says
# the carry read is unavailable - a reading never changes its own rule quietly.
LEAD_REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARRY_WALK = 1500
CARRY_STOP = 60
SEAT_AUTHORS = ('router1', 'B4L Suite', 'Master')     # a seat or the lander: these name no authoring agent


def _trunk_walk(repo=None, walk=None):
    """{full sha: (author name, [parents])} for the last `walk` trunk commits, or None if git cannot answer.
    One call: measured 0.087 s for 1,500 commits, so a live meter can afford it."""
    try:
        r = subprocess.run(['git', '-C', repo or LEAD_REPO, 'log', '--first-parent', '--format=%H\x1f%an\x1f%P',
                            '-n', str(walk or CARRY_WALK)], capture_output=True, text=True, timeout=25)
        if r.returncode != 0:
            return None
        out = {}
        for ln in (r.stdout or '').splitlines():
            parts = ln.split('\x1f')
            if len(parts) == 3:
                out[parts[0]] = (parts[1], parts[2].split())
        return out or None
    except Exception:                                   # noqa: BLE001 - unreadable trunk, never a crash in a meter
        return None


def carry_states(rows, info=None, repo=None, walk=None, name=LEAD_NAME):
    """{sha as the record writes it: 'built' | 'carried'} for the record's LANDED lines, in record order.
    'carried' = the commits that landing brought in hold a commit authored by a named agent other than the sender
    (a carry is only a carry against who signed the READY, so an honest helper is never demoted). A sha that repeats
    keeps its FIRST state. Returns None when nothing in the record resolves against the trunk (no read, no rule).
    `info` lets a test feed a chain in and stay pure."""
    landed = [r for r in rows if isinstance(r, dict) and r.get('kind') == 'LANDED']
    info = _trunk_walk(repo, walk) if info is None else info
    if not info:
        return None
    by_pre = {}
    for h in info:
        for k in (h[:12], h[:8]):
            by_pre.setdefault(k, []).append(h)

    def full(sh):
        if sh in info:
            return sh
        hits = set(by_pre.get(sh, []))
        return hits.pop() if len(hits) == 1 else None

    heads = {full(str(r.get('sha') or '')) for r in landed}
    heads.discard(None)
    out, seen = {}, set()
    for r in landed:
        sh = str(r.get('sha') or '')
        if not sh or sh in seen:
            continue
        seen.add(sh)
        h = full(sh)
        if h is None:
            continue
        sender = str(r.get('agent') or '?')
        cur, steps, authors = h, 0, set()
        stack, walked = [h], {h}                        # LEAD-SHARE-HONEST FIX (row t_26112707485640604a): a landing that
        while stack and steps < CARRY_STOP:           # MERGED another agent's branch brings that agent's commits into the
            cur = stack.pop()                          # range - every parent is part of the landing, the second one included
            if cur not in info:
                continue
            if cur != h and cur in heads:
                continue                                # another landing owns this commit and everything before it
                                                      # (a merge's second parent is the side this landing brought in)
            authors.add(info[cur][0])
            steps += 1
            ps = info[cur][1]
            if ps:
                for p in reversed(ps):
                    if p not in walked:
                        walked.add(p)
                        stack.append(p)
        others = {a for a in authors if a and a not in SEAT_AUTHORS and a != sender}
        out[sh] = 'carried' if others else 'built'
    return out or None



def local_day_start(now, offset_h=LOCAL_DAY_OFFSET_H):
    """the unix time of the ADMIN's midnight at or before now, across 23/25-hour DST days."""
    import datetime as _dt
    if offset_h == LOCAL_DAY_OFFSET_H:
        try:
            from zoneinfo import ZoneInfo
            loc = _dt.datetime.fromtimestamp(now, ZoneInfo('America/New_York'))
            return loc.replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
        except (ImportError, KeyError):
            pass                                            # a Python without tzdata keeps the fixed-offset fallback
    loc = _dt.datetime.fromtimestamp(now + offset_h * 3600, _dt.timezone.utc)
    mid = _dt.datetime(loc.year, loc.month, loc.day, tzinfo=_dt.timezone.utc)
    return mid.timestamp() - offset_h * 3600


def _local_date(ts, offset_h=LOCAL_DAY_OFFSET_H):
    if offset_h == LOCAL_DAY_OFFSET_H:
        try:
            import datetime as _dt
            from zoneinfo import ZoneInfo
            return _dt.datetime.fromtimestamp(ts, ZoneInfo('America/New_York')).strftime('%Y-%m-%d')
        except (ImportError, KeyError):
            pass
    return time.strftime('%Y-%m-%d', time.gmtime(ts + offset_h * 3600))


def _local_day_add(start, days, offset_h=LOCAL_DAY_OFFSET_H):
    """move whole CIVIL days from a local midnight, never assume every day is 86400 seconds"""
    import datetime as _dt
    if offset_h == LOCAL_DAY_OFFSET_H:
        try:
            from zoneinfo import ZoneInfo
            loc = _dt.datetime.fromtimestamp(start, ZoneInfo('America/New_York'))
            return (loc + _dt.timedelta(days=days)).replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
        except (ImportError, KeyError):
            pass
    return start + days * 86400.0


def share_state(w):
    """one window's colour: GREEN at or under 30 %, AMBER at or under 45 %, RED above, and a day with under
    LEAD_SHARE_MIN_N landings is AMBER 'too few to judge' - never GREEN, because a day nothing landed on says nothing
    about who is leading (the plant that pins it: engine 0 of 9 reads AMBER, not a perfect 0 %).

    The colour comes off the EXACT ratio (CODEX-VERIFY 11-26): 600 of 1,999 is 30.015 % over target, and reading it off
    the rounded display value dressed that day up as a perfect 30.0 % GREEN."""
    if w['total'] < LEAD_SHARE_MIN_N:
        return AMBER
    exact = w.get('exact')
    if exact is None:
        return AMBER
    return GREEN if exact <= LEAD_SHARE_GREEN else (AMBER if exact <= LEAD_SHARE_AMBER else RED)


def _landed(rows, now):
    """[(unix ts, agent, sha, is_dupe)] of the record's LANDED lines up to the read - the one line rule the meter and
    the criterion share, so they can never disagree about what counts (a FIX is not a landing; the shape is land.py's
    own: at/kind/branch/sha/agent). LEAD-SHARE-HONEST: a sha the lander wrote twice is flagged, not counted - 44 of
    the live record's 356 LANDED lines repeat a sha, and left in they inflate every sender's day."""
    out, seen = [], set()
    for r in rows:
        if not isinstance(r, dict) or r.get('kind') != 'LANDED':
            continue
        t = _ts(r.get('at'))
        if t is None or t > now:
            continue
        sh = str(r.get('sha') or '')
        dupe = bool(sh) and sh in seen
        if sh:
            seen.add(sh)
        out.append((t, str(r.get('agent') or '?'), sh, dupe))
    return out


def _share_of(counter, total, name, carried=0, dupes=0):
    lead = counter.get(name, 0)
    # 'share' is what a person reads (one decimal, the meter's value); 'exact' is what decides (CODEX-VERIFY 11-26:
    # rounding first let a 30.015 % day through as 30.0 GREEN). Both are in facts, so the two never have to agree.
    # LEAD-SHARE-HONEST: the deciding figure is what the lead BUILT; 'lead' stays the sender truth (who signed the
    # READY) so the top-senders line and the ratio can be told apart by the reader.
    built = lead - carried
    exact = (100.0 * built / total) if total else None
    return {'total': total, 'lead': lead, 'built': built, 'carried': carried, 'dupes': dupes, 'exact': exact,
            'share': (round(exact, 1) if exact is not None else None)}


def land_share_days(rows, now, days=7, name=LEAD_NAME, carry=None, repo=None):
    """[{day,total,lead,built,carried,share}] for the last `days` FULL local days, oldest first - the window
    superleader's lead_share criterion counts. A day the record never reached reads total 0, which is no share and
    never a pass. `carry` is the built/carried map (None = read it from the trunk once; {} = pure, everything built)."""
    import bisect
    carry = carry_states(rows, repo=repo) if carry is None else carry
    today0 = local_day_start(now)
    starts = [_local_day_add(today0, k - days) for k in range(days)] + [today0]
    slot = [collections.Counter() for _ in range(days)]
    car = [collections.Counter() for _ in range(days)]
    dups = [0] * days
    tot = [0] * days
    for t, who, sh, dupe in _landed(rows, now):
        if t >= today0:
            continue                                        # today so far is not a full day
        k = bisect.bisect_right(starts, t) - 1
        if k < 0:
            continue
        if dupe:
            dups[k] += 1
            continue
        slot[k][who] += 1
        tot[k] += 1
        if who == name and carry is not None and carry.get(sh) == 'carried':
            car[k][who] += 1
    return [dict(_share_of(slot[k], tot[k], name, car[k].get(name, 0), dups[k]), day=_local_date(starts[k]))
            for k in range(days)]


def land_share_windows(rows, now, name=LEAD_NAME, carry=None, repo=None):
    """({last_full_day, today}, the last full day's sender counts) - the same day cut the criterion reads, so the two
    can never disagree. The trunk IS read for the built/carried split unless the caller passes a map ({} = pure,
    every landing built; None = the one git walk). A kind LANDED line counts in exactly one window, a line later than
    the read counts nowhere, a FIX line is not a landing, and a repeated sha is flagged as a dupe, not counted."""
    carry = carry_states(rows, repo=repo) if carry is None else carry
    today0 = local_day_start(now)
    full0 = _local_day_add(today0, -1)
    cnt = {'last_full_day': collections.Counter(), 'today': collections.Counter()}
    car = {'last_full_day': collections.Counter(), 'today': collections.Counter()}
    dups = {'last_full_day': 0, 'today': 0}
    tot = {'last_full_day': 0, 'today': 0}
    for t, who, sh, dupe in _landed(rows, now):
        key = 'today' if t >= today0 else ('last_full_day' if t >= full0 else None)
        if key is None:
            continue
        if dupe:
            dups[key] += 1
            continue
        cnt[key][who] += 1
        tot[key] += 1
        if who == name and carry is not None and carry.get(sh) == 'carried':
            car[key][who] += 1
    out = {}
    for key, start in (('last_full_day', full0), ('today', today0)):
        out[key] = dict(_share_of(cnt[key], tot[key], name, car[key].get(name, 0), dups[key]),
                        day=_local_date(start))
    return out, cnt['last_full_day']


def m_lead_share(now, path=None, carry=..., repo=None):
    """engine's share of the day's landings from the lander's record (read-only). The WORSE of the last full local day
    and today so far decides the colour, so a lead cannot rest on yesterday's delegation; the why names the top 4
    senders of the last full day with their counts, because the fix is to hand that work to one of them.
    LEAD-SHARE-HONEST: the share is what engine BUILT; a landing that carried another agent's commits is named as
    carried (`4 built + 2 carried of 10`) and the top-senders line keeps the sender truth. `carry` = the map to use
    (... = read the trunk once; {} = pure, every landing built); `repo` = which trunk to read."""
    try:
        with open(path or LAND_EVENTS, encoding='utf-8', errors='replace') as f:
            rows = []
            for ln in f.read().splitlines():
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                if isinstance(d, dict):
                    rows.append(d)
    except OSError as e:
        return [blind('lead_share', 'records/land_events.jsonl', e)]
    if carry is ...:                                        # the default: read the trunk once, in this process
        carry = carry_states(rows, repo=repo)
    win, senders = land_share_windows(rows, now, carry=carry)
    tgt = '<= %d %% of a day\'s landings' % int(LEAD_SHARE_GREEN)
    # most severe first; on an equal colour the bigger exact share speaks, and today wins a full tie (the live number)
    order = sorted(('last_full_day', 'today'),
                   key=lambda k: (ORDER[share_state(win[k])], -(win[k]['exact'] or 0.0), 0 if k == 'today' else 1))
    # LEAD-SHARE-DAY: a share over a PARTIAL day is not the statistic this threshold is set for - the morning burst is
    # engine's own READYs and the free fleet's volume arrives later, so today turns the colour RED and back GREEN with
    # the clock and mints a PROBLEM row that no fix can answer (two settled ledger rows say exactly that). Today keeps
    # its live number in the why; it decides only once it has half the last full day's landings (and the sample floor).
    # Yesterday loses no tooth: it still decides whenever today is too thin to compare.
    today_speaks = win['today']['total'] >= max(LEAD_SHARE_MIN_N,
                                                LEAD_SHARE_TODAY_FRAC * win['last_full_day']['total'])
    if not today_speaks:
        order = [k for k in order if k != 'today'] + ['today']
    worst = order[0]
    st, w = share_state(win[worst]), win[worst]

    def _say(k):
        x = win[k]
        if x['total'] < LEAD_SHARE_MIN_N:
            return '%s %s: %d landing(s) - too few to judge' % ('today' if k == 'today' else 'the day before', x['day'], x['total'])
        if x['carried']:
            return ('%s %s: %d built + %d carried of %d = %.1f %%'
                    % ('today' if k == 'today' else 'the day before', x['day'], x['built'], x['carried'],
                       x['total'], x['share']))
        return '%s %s: %d of %d = %.1f %%' % ('today' if k == 'today' else 'the day before', x['day'],
                                              x['built'], x['total'], x['share'])
    top = ', '.join('%s %d' % (who, n) for who, n in senders.most_common(4))
    # CODEX-VERIFY 11-26: the emptiness test must look at the RECORD, not only at the worse window - a quiet yesterday
    # beside a busy today used to print 'no LANDED line on record for the last two days' while today held ten of them.
    two_days = ('%s; %s' % (_say(worst), _say(order[1]))
                if (win['last_full_day']['total'] or win['today']['total'] or top) else
                'no LANDED line on record for the last two days: the lander record is empty or not written')
    why = two_days + ('. who landed the last full day: %s' % top if top else '')
    if not today_speaks:
        why += ('. today carries the colour once it has half the last full day\'s landings: %d of %d so far'
                % (win['today']['total'], win['last_full_day']['total']))
    if carry is None:
        why += '. the carry read is unavailable (no trunk to walk): every landing counts for its READY sender'
    dups = win[worst]['dupes']
    if dups:
        why += '. %d duplicate line(s) the lander wrote twice, counted once' % dups
    # LEAD-BY-SCORE (the admin 11-30 ~4:5x PM local: "i never said you should not build.. agents take tasks by scores..
    # and because leader scores are high you take the biggest tasks"): the 30 % line was engine's own draft (11-26) and
    # failed the leader for taking the top-score work. The meter stays to show who built what, as information: it is
    # GREEN, and the colour the old line would give is kept in facts.share_state, so no PROBLEM row is filed from it.
    tgt = 'information only: tasks go by score, the leader takes the biggest (the admin 11-30); old draft line ' + tgt
    return [meter('lead_share', w['share'], tgt, GREEN, why, 'records/land_events.jsonl (engine_autoland LAND-EVENTS)',
                  share_state=st, last_full_day=win['last_full_day'], today=win['today'], lead=LEAD_NAME,
                  senders=[list(kv) for kv in senders.most_common()],
                  carry_read=carry is not None)]


FUNNEL_OFF = os.path.join(HOME, 'B4L', 'agents', 'engine', 'funnel_brake_off.txt')


def funnel_brake(stage2_days_value, floor=None, off_path=None):
    """FUNNEL-RELEASE (engine 11-22 05:5xZ, measured): the brake held every door the meter's doc named, the phones' own
    study writer and research rounds among them, and all 15 phone seats sat 'waiting for a card' from 05:2xZ. A lead's
    release file (FUNNEL_OFF, its text the why) opens every door until the door-specific fix lands; absent, the rule
    below is unchanged."""
    off = off_path or FUNNEL_OFF
    if os.path.exists(off):
        try:
            why = open(off, encoding='utf-8').read().strip()[:160]
        except OSError:
            why = ''
        return False, 'released by the lead (%s): supply runs' % (why or os.path.basename(off))
    return _funnel_rule(stage2_days_value, floor)


def _funnel_rule(stage2_days_value, floor=None):
    """(braked, why): FUNNEL-BALANCE's one action, and its only reader is this meter - stage 2 holds more than `floor` days of
    queue (RED, STAGE2_RED_D) so no NEW layer card or research round is made until it drains (pure). The number is a
    reading, never a constant a caller keeps: research_feed's writer and loop_v2's rounds call this with the value
    stage2_now returns. FAIL-OPEN: a meter that cannot be read (None, a blind row, a string) never stops the supply, since
    a blind meter is the meter's fault and a silent feed is the admin's."""
    if stage2_days_value is None:
        return False, 'no meter reading: supply runs'
    if isinstance(stage2_days_value, str):
        return False, 'the meter reading is not a number (%r): supply runs' % (stage2_days_value,)
    try:
        d = float(stage2_days_value)
    except (TypeError, ValueError):
        return False, 'the meter reading is not a number (%r): supply runs' % (stage2_days_value,)
    if d != d:                                   # AUDIT-FIX t_261206063311372043: a NaN reading is unreadable, never "at or below"
        return False, 'the meter reading is not a number (%r): supply runs' % (stage2_days_value,)
    floor = STAGE2_RED_D if floor is None else float(floor)
    if d > floor:
        return True, 'braked: stage 2 holds %.1f days of queue (above %.0f): no new layer card or round' % (d, floor)
    return False, 'released: stage 2 holds %.1f days of queue (at or below %.0f)' % (d, floor)


def stage2_now(now=None):
    """the live stage-2 queue in days, from this module's own meter, or None when the meter is blind (one reading per call:
    research_feed reads it once a run, loop_v2 once a cycle, and neither keeps the number)"""
    for m in m_funnel(time.time() if now is None else now):
        if m.get('name') == 'stage2_days':
            return m.get('value')
    return None


def funnel_row(r):
    """True for a ledger row that drains the arm queue: a monthly read of a NAMED layer arm (pure). FUNNEL-PACE-NAMED (forge
    11:41Z, measured): 232 of the 288 monthly rows of the 7-day window were ONE knob sweep in the hour 11-22 00Z (batch
    b1794885731, 228 rows, an EMPTY layer), so the pace read 41.1 a day where the named-layer pace was 8.0 (331 days of
    queue, not 64). Knob sweeps, nulls, twins, cross-coin, ship and retro reads never take an arm off the queue."""
    if r.get('stage') != 'monthly':
        return False
    arm, layer = str(r.get('arm') or ''), str(r.get('layer') or '').strip().lower()
    if arm.startswith(('GSP', 'NT~', 'XC~', 'RH~', 'SHIP_')) or not layer or layer.startswith(('nullz', 'nz0')):
        return False
    return True


def duty_days(now, days=7, path=None):
    """STAGE2-WORDS: (days of the window the card's own duty record covers at all, of those the days with a stage-2
    minute). Read-only; it gates nothing - it says which days the duty evidence can speak for, so a day with no stage-2
    row is not printed as a day the machine was off."""
    out = {}
    try:
        with open(path or GPU_LOG, encoding='utf-8') as f:
            for ln in f:
                try:
                    r = json.loads(ln)
                except ValueError:
                    continue
                t = r.get('t')
                if not t or t < now - days * 86400 or t > now:
                    continue
                d = int((now - t) // 86400)
                out[d] = out.get(d, False) or ('stage2' in [str(k) for k in (r.get('kinds') or [])])
    except OSError:
        return (0, 0)
    return (len(out), sum(1 for v in out.values() if v))


def funnel_queue(arm_queue, layers_held):
    """LAYERS-OFF (the admin 11-26): while loop_v2 holds the layer arms (LAYERS_OFF.json) they are not waiting for the card -
    the queue the card must clear is the arms the loop will send (pure)"""
    if not layers_held:
        return len(arm_queue)
    items = arm_queue.values() if isinstance(arm_queue, dict) else arm_queue
    return sum(1 for v in items
               if not (isinstance(v, dict) and any(str(k).startswith('B4L_LOOP_LAYER') and x for k, x in v.items())))


def m_funnel(now):
    try:
        import csv
        st = json.load(open(os.path.join(HOME, 'engine_loop', 'loop2', 'state.json'), encoding='utf-8'))
        q = funnel_queue(st.get('arm_queue') or {}, os.path.exists(os.path.join(HOME, 'engine_loop', 'loop2', 'LAYERS_OFF.json')))
        dup = len(st.get('dup_shelf') or {})                        # QUEUE-DEDUPE: shelved duplicates left the queue - a cut, not a fault
        ats, act = [], []
        with open(LOOP2_LEDGER, encoding='utf-8') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                act.append(_ts(r.get('at')))                         # STAGE2-ACTIVE-DAYS: any stage-2 row is a day stage 2 ran
                if not funnel_row(r):
                    continue
                ats.append(_ts(r.get('at')))
        d, per = stage2_days(q, ats, now, active_ats=act)
        live = [a for a in act if a and now - 7 * 86400 <= a <= now]
        off = 7 - sum(1 for k in range(7) if any(now - (k + 1) * 86400 < a <= now - k * 86400 for a in live))
        ran = stage2_active_days(act, now)                         # STAGE2-DAY-FRACTION: the days the pace divides by
        # STAGE2-WORDS (forge 11-23, row t_261123221301ab1f17): engine read "3 off" as "the card was off 3 of 7 days" and
        # handed me the attendance half as a job. Measured instead: the card finished shards EVERY day of the window
        # (the fleet's own results carry scorer: gpu - 57 on 11-17, 17 on 11-18, 69 on 11-19, 100 % of 11-21..11-23), so a
        # day with no stage-2 row is a day stage 2 ran nothing on, not a day the machine was off. The divisor stays the
        # same (it is the stage-2 pace); the words, and the evidence printed beside them, say what was measured.
        covered, with_stage2 = duty_days(now)
        state = GREEN if d is not None and d <= STAGE2_AMBER_D else AMBER if d is not None and d <= STAGE2_RED_D else RED
        return [meter('stage2_days', d, '<= %g days' % STAGE2_AMBER_D, state,
                      '%d arms wait for stage 2%s, which judged %.1f a day on the %.1f of 7 days it ran%s; the card\'s duty '
                      'record covers %d of 7 days (%d of them with stage-2 minutes): %s' % (
                          q, (' (%d shelved as duplicates)' % dup) if dup else '', per, ran if ran else 7,
                          (' (%d with no stage-2 row)' % off) if 0 < off < 7 else '', covered, with_stage2,
                          ('%.0f days of queue' % d) if d is not None else 'nothing judged in 7 days'),
                      'loop2/state.json arm_queue + loop2/ledger.tsv monthly rows of named layers (sweeps, nulls, twins left out); '
                      'gpu_duty.jsonl says which days the duty record can speak for')]
    except Exception as e:                                          # noqa: BLE001
        return [blind('stage2_days', 'loop2 state + ledger', e)]


# RESEARCH-POSTING (engine 11-22 15:4xZ, measured): from 12:56Z every tick minted research cards and posted none ('0 of
# 7 research cards queued' five ticks running) because each reused an id the board had; phone_seats showed only the
# effect, 0 of 15 seats, and no meter named the cause. This reads the loop's own posting lines.
LOOP2_LOG = os.path.join(HOME, 'engine_loop', 'loop2', 'loop2.log')
POSTING_RE = re.compile(r'^(\S+Z) (\d+) of (\d+) research cards queued')
# POSTING-HELD (engine 11-24 6:0x AM local, measured): the meter read RED 'an id collision or a gate refusal' while every
# card was 'held at a full class' - the phone class at its 1,000-card cap because all three phones were down (phone_seats
# RED). A held card is the phones' backlog, named by phone_seats; the meter says so and reads AMBER, not a second RED.
HELD_RE = re.compile(r'(\d+) held at a full class; open before phone (\d+)/(\d+)')
HELD_LINE_RE = re.compile(r'^(\S+Z) .*LAYERS-OFF-(?:RESEARCH|MINT)')   # RESEARCH-HELD: the tick's own layer-hold line
POSTING_TICKS = 3


# EMPTY-SHARDS (engine 11-23 06:4xZ, measured by hand that night): runs that can never give a verdict went unseen for
# days - every forward read since 11-17 (44 of 44 shards 'survives 0 of 0 starts': a start after the candle day and a
# 12-month floor) and every layer arm after the trunk took B4L_REENTRY (36 shards, the kernel refused each start). No
# meter counted the shards that come back with no final. This one does, per sender, over the last day.
FLEET_RUNS = os.path.join(ROOT, 'studies', 'out', 'fleet')
EMPTY_WINDOW_S = 24 * 3600
EMPTY_MIN_N = 10                # a sender with fewer shards in the day is read, not judged
EMPTY_AMBER, EMPTY_RED = 0.05, 0.20


def shard_sender(args):
    """which sender made a run, from its JOB.json args: 'forward' (BEFORE/AFTER arms), 'loop_v2 layer' (an arm with
    B4L_LOOP_LAYER), 'loop_v2 knob' (--arm-plan, no layer) or 'direct'"""
    a = [str(x) for x in (args or [])]
    arms = a[a.index('--arms') + 1] if '--arms' in a[:-1] else ''
    try:
        keys = set(json.loads(arms)) if arms.startswith('{') else set(arms.split(','))
    except ValueError:
        keys = set()
    if keys & {'BEFORE', 'AFTER'}:
        return 'forward'
    if 'B4L_LOOP_LAYER' in arms:
        return 'loop_v2 layer'
    return 'loop_v2 knob' if '--arm-plan' in a else 'direct'


# SHIP-STALL (engine 11-23 15:1xZ, the admin: "none of the tasks you gave yourself are improving you or the system"):
# DOGE3mSWP, NEAR1mSWP and NEAR6mSWP went live at the bot's 06:30Z restart and sat unmarked for 8 h (a list form the
# matcher missed, a cursor past the report, a sweep copy from before the load); only engine's hand found it. A restart
# queue entry whose load slot passed SHIP_STALL_H ago while its autoship row is not shipped is a stall: RED, by tag.
RESTART_QUEUE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'daily_restart_queue.json')
AUTOSHIP_STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'autoship_state.json')
SHIPPED_FILE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'shipped.json')   # a hand mark lives here (engine-ship step 9)
SCOREBOARD_FILE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'scoreboard.json')  # the scoreboard row's `live` is THE mark
SHIP_STALL_H = 2.0
BOT_RESTART_HM = (6, 30)


def load_slot(at):
    """the first bot restart (06:30Z) after a queue entry's `at` -> unix seconds, or None (autoship.restart_slot's rule)"""
    try:
        t = calendar.timegm(time.strptime(str(at)[:19], '%Y-%m-%dT%H:%M:%S'))
    except ValueError:
        return None
    day = t - t % 86400
    slot = day + BOT_RESTART_HM[0] * 3600 + BOT_RESTART_HM[1] * 60
    return slot if slot > t else slot + 86400


def _row_state(rows, e):
    """SHIP-STALL's row lookup (QUEUE-CLOSE-REPORT, row t_2611300939039dd74a): autoship keys its state '<tag>|<row>', and
    the queue names a bundle entry the same way but a T_C entry bare ('auto: gpu-NEAR3mW_C-73edcd2d'). On 11-30 the
    meter therefore wrote '(no row)' for NEAR3mW_C while its stage WAS queued_restart, so a stall 3+ h old read as an
    unknown instead of a stall. The entry's own key wins when the queue names it exactly; otherwise the row part after the
    first '|' is matched, preferring the key whose coin prefix is the entry's tag."""
    row = str(e.get('row') or '')
    tag = str(e.get('tag') or '')
    if row and isinstance(rows.get(row), dict):
        return rows[row]                                # the queue names this state key exactly: that is the answer
    if not row:
        return None
    # the state key's prefix is the COIN, not the tag ('NEAR|auto: gpu-NEAR3mW_C-73edcd2d'), so the row part is the same
    # on both sides and a tail match finds it when the entry's own form is not a key. Two coins can hold a row of the
    # same name: the key whose prefix is the entry's tag (or a prefix of it) wins over the first one in the file.
    tail = row.split('|', 1)[-1]
    hits = [k for k in rows if isinstance(rows.get(k), dict) and str(k).split('|', 1)[-1] == tail]
    for k in sorted(hits, key=lambda k: str(k).split('|', 1)[0] != tag):   # AUDIT-FIX t_261206063311372043: the exact tag first, then file order
        pre = str(k).split('|', 1)[0] if '|' in str(k) else ''
        if pre and tag and (tag == pre or tag.startswith(pre)):
            return rows[k]
    return rows[hits[0]] if hits else None


def m_ship_stall(now, queue_path=None, state_path=None, shipped_path=None, board_path=None):
    try:
        q = json.load(open(queue_path or RESTART_QUEUE, encoding='utf-8'))
        ents = q if isinstance(q, list) else (q.get('entries') or [])
        st = json.load(open(state_path or AUTOSHIP_STATE, encoding='utf-8'))
        rows = st.get('rows') if isinstance(st.get('rows'), dict) else st
        try:
            shipped = json.load(open(shipped_path or SHIPPED_FILE, encoding='utf-8'))
        except (OSError, ValueError):
            shipped = {}
        try:
            board = json.load(open(board_path or SCOREBOARD_FILE, encoding='utf-8'))
            live_rows = {str(r.get('candidate')) for r in board if isinstance(r, dict) and r.get('live')}
        except (OSError, ValueError, TypeError):
            live_rows = set()
        late = []
        for e in ents:
            slot = load_slot(e.get('at'))
            if slot is None or now - slot < SHIP_STALL_H * 3600 or e.get('dropped'):
                continue
            stage = str((_row_state(rows, e) or {}).get('stage') or 'no row')
            marked = (isinstance(shipped.get(str(e.get('tag'))), dict) and shipped[str(e.get('tag'))].get('mark')) or (
                str(e.get('row') or '').split('|', 1)[-1] in live_rows)   # DOGE1mT_C: its row named without 'TAG|'
            if stage != 'shipped' and not marked:          # a hand mark (shipped.json) is a mark too: NEAR3mSWPW 11-22
                late.append((str(e.get('tag')), round((now - slot) / 3600.0, 1), stage))
        st_ = RED if late else GREEN
        return [meter('ship_stall', len(late), '0 entries unmarked %.0f h after the bot\'s load' % SHIP_STALL_H, st_,
                      ('queued ships not marked after the bot\'s load: %s' % ', '.join('%s %.1f h late (%s)' % x for x in late))
                      if late else 'every queued ship past its load slot is marked', 'daily_restart_queue.json + autoship_state.json')]
    except Exception as e:                                          # noqa: BLE001
        return [blind('ship_stall', 'daily_restart_queue.json', e)]


# HLEV-SWAP-CHECK (engine 11-23 16:1xZ, found by asking the bot): the 11-18 renewal hlev_all5_20261118 sat 5 days unloaded
# while the bot ran the 11-12 models, and 4 of 5 coins failed closed every bar; no meter saw it. The bot loads its models
# file through its restart drop-in; this reads only that file NAME (read-only, one grep) and compares it with the newest
# renewal engine handed off (compute/hlev_models_valid.json). A different file after HLEV_SWAP_AMBER_H is AMBER (the bot
# may be holding it on purpose, as on 11-23: fill-path fixes first); after HLEV_SWAP_RED_H it is RED.
HLEV_VALID = os.path.join(ROOT, 'compute', 'hlev_models_valid.json')
HLEV_DROPIN = '~/.config/systemd/user/b4l-omnibot-v2.service.d/restart-package.conf'
HLEV_FILE_RE = re.compile(r'hlev_models_\d{8}_all5\.json')
HLEV_SWAP_AMBER_H, HLEV_SWAP_RED_H = 2.0, 48.0


def _hlev_loaded_name():
    r = subprocess.run(['ssh', '-o', 'ConnectTimeout=15', '-o', 'BatchMode=yes', 'vultr',
                        'grep -o "hlev_models_[0-9]*_all5\\.json" %s | head -1' % HLEV_DROPIN],
                       capture_output=True, text=True, timeout=40)
    return (r.stdout or '').strip() or None


LIVE_DATA = os.path.join(HOME, 'B4L_Lanes_shared', 'LIVE_LOOP.data.js')
LIVE_STALE_RED = 3
LIVE_DEAD_RUNS = 3                 # DEAD-STREAK: rounds in a row a live-page section must miss before it counts dead


# JOB-LOAD (engine 11-24 08:1xZ, APP-CC-STUDY t_261124063409a2da30, the admin 1:2x AM local: the app and its systems,
# not only the strategy): the jobs' cost to the laptop as one number - the job processes alive on average, each
# enabled job's last run seconds over its interval, capped at 1 (11.4 on 11-24 06:4xZ). A job whose run outlasts its
# interval is always alive (loop_v2_tick 1,839 s every 180 s, text_layer_land 671 s every 300 s, measured): those are
# named, the largest first, so a cut shows up here as the number falling.
JOB_STATUS = os.path.join(CC, 'site_jobs_status.json')
JOB_LOAD_AMBER = 15.0      # JOB-LOAD-BARS (engine 11-24 5:5x AM local): 10 sat on the measured normal (10.6-13.9 with four
                           # long-by-design jobs: desk, forge_gpu_coin_loop, screen_runner, text_layer_land); AMBER is growth
LIMIT_SLACK = 1.05         # a run counts past its own limit only beyond 5 % of it (watchdog 1750.8 s of a 1750 s limit is its design)


def job_load(status):
    """(load, always, past_limit) (pure): always = [(name, seconds, every)] of the jobs whose run outlasts its interval,
    longest ratio first; past_limit = the names whose last run outlasted their own limit (a fault, not a design: desk
    and screen_runner are long by design, loop_v2_tick at 1,839 s against 900 is not).
    JOB-LOAD-DAEMONS: a daemon job ("daemon": true) is not an interval overrun. A job whose limit is > 10x its interval
    is judged against its limit, not its interval.
    JOB-LOAD-TRUTH (engine_helper 12-04, row t_2612040101076d4d00): so is a self-timed loop, whose limit is its interval plus at most
    10 % (phone_keep: every 1800, limit 1900, argv --every 60 --minutes 30, 1804 s a run): it is designed to fill its interval, and
    the limit is the bar. 10 %, not 2x: of the 167 enabled jobs only phone_keep sits in 1.0-1.1 x with a limit above its interval,
    16 sit in 1-2 x (strategies_publish 300/600, ff_build 600/900 ...) and a long run there is a real overrun. A limit under the
    interval is no loop (phone_fill: 242 s of every 120 with a limit of 90 stays named)."""
    load, over, past = 0.0, [], []
    for name, x in (status or {}).items():
        if not isinstance(x, dict) or str(x.get('enabled', True)).lower() in ('false', '0', 'none'):
            continue
        try:
            sec, every = float(x.get('seconds') or 0), float(x.get('every_s') or 0)
        except (TypeError, ValueError):
            continue
        if every <= 0:
            continue
        load += min(1.0, sec / every)
        try:
            lim = float(x.get('limit_s') or 0)
        except (TypeError, ValueError):
            lim = 0.0
        is_daemon = str(x.get('daemon', False)).lower() in ('true', '1')
        if not is_daemon:
            if lim > 10 * every or every <= lim <= 1.1 * every:
                if sec > lim:
                    over.append((name, sec, lim))
            elif sec > every:
                over.append((name, sec, every))
        if lim and sec > lim * LIMIT_SLACK:
            past.append(name)
    over.sort(key=lambda o: -o[1] / o[2])
    return round(load, 1), over, sorted(past)


# ROSTER-POLICY (engine 11-24 08:3xZ; the admin 11-24 1:2x AM local: "rank the agents and know when you turn each and
# when you close ... and tell me what agent you think should always stay alive"; the ranking engine sent at 1:33 AM):
# always - on day and night; work - on while it holds work (lead_queue's IDLE reads that); ram - free laptop seats,
# started and parked by seat_stop on free RAM (start 4 GB, park 3 GB), the lead's rows first; off - stays off until a
# lead or the admin starts it for a named row. The meter is the drift: an 'always' agent not running, an 'off' agent
# running, read from agent_ctl's own list snapshot. Safe start and stop: agent_ctl start/stop <name> --by <lead>, at a
# task boundary (the agent writes its handoff on its row first); a window on the admin's screen is never stopped.
# ROSTER-DESKTOP (engine 11-26 04:0xZ): the five free OpenCode seats run on the always-on desktop since 11-25 (the admin's
# desktop setup; tools/desktop_node.py keeps them alive at boot and every 5 min), so they are no laptop 'ram' seat and
# capella/antares are no longer 'off'; mira (the paid review seat, rows since 11-25) joins 'work'.
ROSTER_POLICY = {
    'always': ('engine', 'site', 'bot', 'phone_s23', 'phone_s7', 'phone_honor'),
    'work': ('forge', 'atlas', 'polaris', 'engine_helper', 'engine_helper2', 'gemini_paid', 'mira'),
    'ram': ('rigel', 'deneb', 'altair', 'sirius', 'nous1'),
    'desktop': ('orion', 'lyra', 'vega', 'capella', 'antares'),
    # ROSTER-CRON (engine 11-30): free_engine is a Hermes profile woken by its cron (free_superleader_wake, every 30 min,
    # FREE-ENGINE t_261129154959602fe9); between wakes it is not running, by design - so no 'always' drift, no 'off' drift
    'cron': ('free_engine',),
    'off': ('site2', 'engine_standin'),
}
ROSTER_LIST = os.path.join(CC, 'agent_ctl_list.json')
ROSTER_STALE_S = 3600


def roster_drift(agents, policy=None):
    """[(name, 'down'|'on', class)] (pure): an 'always' agent whose running is False, an 'off' agent whose running is
    True; running None (the bot on its server, read far) is no verdict"""
    policy = policy or ROSTER_POLICY
    out = []
    for a in agents or []:
        name, run = a.get('name'), a.get('running')
        if name in policy['always'] and run is False:
            out.append((name, 'down', 'always'))
        elif name in policy['off'] and run is True:
            out.append((name, 'on', 'off'))
    return out


def m_roster(now, path=None):
    try:
        with open(path or ROSTER_LIST, encoding='utf-8') as f:
            d = json.load(f)
        age = now - float(d.get('t') or 0)
        agents = (d.get('doc') or {}).get('agents') or []
        drift = roster_drift(agents)
        known = set(n for c in ROSTER_POLICY.values() for n in c)
        new = sorted(a.get('name') for a in agents if a.get('name') not in known and a.get('name') != 'phone')
        st = AMBER if (drift or new or age > ROSTER_STALE_S) else GREEN
        why = ('; '.join('%s %s (policy: %s)' % d_ for d_ in drift) or 'every agent where the policy puts it')
        if new:
            why += '; not in the policy yet: %s' % ', '.join(new)
        if age > ROSTER_STALE_S:
            why += '; the list snapshot is %.0f min old' % (age / 60)
        return [meter('roster', len(drift), '0 agents off their class', st, why,
                      'agent_ctl_list.json + vitals.ROSTER_POLICY', drift=[list(x) for x in drift], unlisted=new)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('roster', 'agent_ctl_list.json', e)]


# DM-ASK-AGE (engine 12-04, row t_2612041346270e537d): bot asked engine for three rulings on the live fan layer at 04:57-05:54Z and
# got the answer at 13:39Z, 8 h 40 min later, while the fan stayed frozen. Only five seats DM engine, and only for a decision, so each
# of their DMs is an ask; tools/dm_ask_age.py reads the local ledger the DM paths append to and names the oldest one nobody answered.
# A ledger that cannot be read is AMBER (unknown), never GREEN: the feeders may be off.
def m_dm_ask_age(now, path=None):
    try:
        _tools()
        import dm_ask_age
        rows, readable = dm_ask_age.read_ledger(path)
        if not readable:
            return [meter('dm_ask_age', None, 'every ask answered within 60 min', AMBER,
                          'no readable DM ledger (%s): unknown, not green - the feeders are off or not landed' % (path or dm_ask_age.LEDGER),
                          'dm_ledger.jsonl')]
        asks = dm_ask_age.open_asks(rows, now)
        st, why = dm_ask_age.state(asks)
        return [meter('dm_ask_age', asks[0]['age_s'] // 60 if asks else 0, 'every ask answered within 60 min', st, why, 'dm_ledger.jsonl',
                      open_asks=[dict(a) for a in asks[:5]])]
    except Exception as e:                                          # noqa: BLE001
        return [blind('dm_ask_age', 'dm_ledger.jsonl', e)]


# TEXT-LANDER (engine 11-24 5:1x AM local, measured): from ~08:12Z to ~10:10Z every text_layer_land pass spent its budget
# in the run-gate prefetch and judged 0 rows ('pass took 930 s for 0 judged', 1,654 rows waiting) - the phones' answers
# landed nothing for 2 h and no meter said so (the live page's rsi section died, read hours later by hand). The meter reads
# the job's own log: RED when the last TEXT_STALL_N passes all judged 0 while rows waited (the PASS-BUDGET line).
TEXT_LOG = os.path.join(CC, 'site_jobs_logs', 'text_layer_land.log')
TEXT_STALL_N = 3
_TEXT_PASS = re.compile(r'pass took ([\d.]+) s for (\d+) judged')
_TEXT_WAIT = re.compile(r'PASS-BUDGET .* spent: (\d+) rows wait')


def text_lander(lines):
    """(judged per pass, newest last; rows waiting at the newest budget line or 0) from the lander's log lines (pure)"""
    judged, wait = [], 0
    for ln in lines or []:
        m = _TEXT_PASS.search(ln)
        if m:
            judged.append(int(m.group(2)))
        w = _TEXT_WAIT.search(ln)
        if w:
            wait = int(w.group(1))
    return judged, wait


def m_text_lander(now, path=None):
    try:
        import glob as _g
        files = sorted(_g.glob((path or TEXT_LOG) + '*'), key=os.path.getmtime)   # the log and its 4 rotations, one pass each
        lines = []
        for f in files:
            with open(f, encoding='utf-8', errors='replace') as fh:
                lines += fh.read().splitlines()
        judged, wait = text_lander(lines)
        last = judged[-TEXT_STALL_N:]
        stalled = len(last) == TEXT_STALL_N and not any(last) and wait > 0
        why = (('the last %d passes judged %s rows while %d waited - the phones\' answers are not landing'
                % (len(last), '/'.join(map(str, last)), wait)) if stalled else
               'judged per pass, newest last: %s' % ('/'.join(map(str, judged[-6:])) or 'no pass on record'))
        return [meter('text_lander', sum(last), '> 0 rows judged over the last %d passes' % TEXT_STALL_N,
                      RED if stalled else GREEN, why, 'site_jobs_logs/text_layer_land.log (pass took ... for N judged)',
                      judged=judged[-6:], waiting=wait)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('text_lander', 'text_layer_land.log', e)]


# LIVE-TREE-LAG (engine 12-07, row t_261206110952a98a19): the main checkout (~/Desktop/bull4life_engine_v9) is the LIVE tree: the
# jobs, the orchestrator and the lander run from it. 12-06 it sat 128 commits behind origin/master for hours and nothing said
# so: every landed fix was "done" on master and absent where it runs. The lag is timed from when origin/master FIRST held a
# commit the live tree lacks (the remote ref's reflog: each fetch writes the tip and its clock), never from a commit's own
# date (a branch commit made yesterday and landed a minute ago is a minute late, not a day). RED past LIVE_TREE_LAG_S.
LIVE_TREE_LAG_S = 3600


def _git_lines(args, repo):
    r = subprocess.run(['git', '-C', repo] + list(args), capture_output=True, text=True, timeout=30,
                       encoding='utf-8', errors='replace')
    if r.returncode != 0:
        raise RuntimeError('git %s: rc %d %s' % (args[0], r.returncode, (r.stderr or '').strip()[:80]))
    return [ln for ln in r.stdout.splitlines() if ln.strip()]


def live_tree_lag(missing, reflog, now):
    """(seconds the live tree has lacked origin/master's commits, the clock it began) from the missing shas (HEAD..origin/master)
    and origin/master's reflog [(sha, unix)] newest first: the oldest unbroken run of reflog tips the live tree lacks. A tip
    the tree holds ends the run. None when nothing is missing; (None, None) when the reflog names no missing tip (expired)."""
    if not missing:
        return None
    start = None
    for sha, at in reflog:
        if sha not in missing:
            break
        start = at
    if start is None:
        return None, None
    return max(0, now - start), start


def m_live_tree(now, repo=None, run=None):
    try:
        repo = repo or ROOT
        run = run or _git_lines
        missing = set(run(['rev-list', 'HEAD..origin/master'], repo))
        reflog = []
        for ln in run(['reflog', 'show', '--date=unix', '--format=%H %gd', '-n', '200', 'refs/remotes/origin/master'], repo):
            sha, _, sel = ln.partition(' ')
            m = re.search(r'@\{(\d+)\}', sel)
            if m:
                reflog.append((sha, int(m.group(1))))
        n = len(missing)
        lag, start = live_tree_lag(missing, reflog, now) if n else (None, None)
        if not n:
            s, why = GREEN, 'the live tree holds every commit of origin/master'
        elif lag is None:
            s, why = AMBER, ('%d commit(s) behind origin/master; the remote reflog does not say since when' % n)
        else:
            mins = int(lag // 60)
            s = RED if lag > LIVE_TREE_LAG_S else AMBER
            why = ('%d commit(s) behind origin/master for %d min (since %s)%s' % (
                n, mins, time.strftime('%H:%MZ', time.gmtime(start)),
                ': landed fixes are not where the jobs run - fast-forward the main checkout' if s == RED else ''))
        return [meter('live_tree', n, '0 behind, or behind under %d min' % (LIVE_TREE_LAG_S // 60), s, why,
                      'git rev-list HEAD..origin/master + reflog refs/remotes/origin/master in the main checkout',
                      behind=n, lag_min=None if lag is None else int(lag // 60))]
    except Exception as e:                                          # noqa: BLE001
        return [blind('live_tree', 'git in the main checkout', e)]


def m_job_load(now, path=None):
    try:
        with open(path or JOB_STATUS, encoding='utf-8') as f:
            st = json.load(f)
        load, over, past = job_load(st.get('jobs', st) if isinstance(st, dict) else {})
        top = ', '.join('%s %d s every %d s' % (n, s_, e) for n, s_, e in over[:4])
        return [meter('job_load', load, '<= %g job processes alive on average' % JOB_LOAD_AMBER,
                      AMBER if load > JOB_LOAD_AMBER else GREEN,
                      'job processes alive on average (each job: last run s / interval, at most 1); %d run longer than '
                      'their interval%s; past their own limit: %s' % (len(over), (': ' + top) if top else '',
                                                                       ', '.join(past) or 'none'), 'site_jobs_status.json',
                      over=[[n, int(s_), int(e)] for n, s_, e in over[:8]], past_limit=past)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('job_load', 'site_jobs_status.json', e)]


UPTIME_STATE = os.path.join(os.path.expanduser('~'), 'B4L', 'jobs', 'uptime.json')


def m_uptime(now, path=None):
    """UPTIME-OWNER (engine's ENGINE-RSI P3, row t_2611242345039ff356): every public row of tools/uptime.py with its owner.
    RED when a row has missed two checks in a row (its owner is alarmed by DM once), AMBER at one miss, GREEN when every
    checked row is ok; an unchecked row is named in the reason and never counted as ok or as a miss."""
    try:
        with open(path or UPTIME_STATE, encoding='utf-8') as f:
            doc = json.load(f)
        rows = doc.get('rows') or {}
        bad2 = [r for r in rows.values() if int(r.get('misses') or 0) >= 2]
        bad1 = [r for r in rows.values() if int(r.get('misses') or 0) == 1]
        unk = sorted(n for n, r in rows.items() if r.get('state') == 'unchecked')
        state = RED if bad2 else AMBER if bad1 else GREEN
        why = ('%d row(s) missed twice: %s' % (len(bad2), ', '.join(r['name'] + ' (' + r['why'] + ')' for r in bad2))) if bad2 else               ('%d row(s) missed once: %s' % (len(bad1), ', '.join(r['name'] for r in bad1))) if bad1 else               'every checked row ok'
        if unk:
            why += '; unchecked: %s' % ', '.join(unk)
        off = sorted(n for n, r in rows.items() if r.get('state') == 'off')     # STREAM-OFF: stopped on purpose, named
        if off:
            why += '; off on purpose: %s' % ', '.join(off)
        return [meter('uptime', len(bad2) + len(bad1), '0 rows missing', state, why, 'uptime.json (tools/uptime.py)')]
    except Exception as e:                                          # noqa: BLE001
        return [blind('uptime', 'uptime.json', e)]


def map_writers(path):
    """{source: writer script} for every map.json dead link the map marked for its WRITER (in no enabled job or host step,
    retired, disabled); {} when the map cannot be read"""
    try:
        fe = next((e for e in load_object(path).get('entries') or [] if isinstance(e, dict) and e.get('kind') == 'feeds'), {})
        return {str(x.get('source')): str(x.get('writer')).replace('\\', '/') for x in fe.get('dead_links') or []
                if isinstance(x, dict) and x.get('writer') and 'writer' in str(x.get('reason') or '')}
    except (OSError, ValueError, AttributeError, TypeError):
        return {}


def m_live_stale(now, path=None, jobs=None, map_path=None):
    """LIVE-STALE (retro 11-23 19:0xZ; the admin 11:49 AM local: "what more stale on the page that you abandoned and not
    updating right?"): the live feed already marks each section alive or not from its inputs' cadences (sections[name]
    .alive, .inputs[].ok/.why), and nothing read it - seven sections had shown GitHub runner tables dead since 11-14 and the
    admin found the stale parts before engine. One meter names every section that is not alive and why: AMBER at one,
    RED at LIVE_STALE_RED or more. Fix path: re-source the section or take it off the page (engine owns the feed's data).

    SHED-PAUSED (engine 11-29 03:05Z, measured): load_shed.py paused forge_gpu_coin_loop for CPU (why_paused 'load_shed.py:
    CPU >= 85 % for 3 min') and six sections read dead on 'writer not in any enabled job or host step (tools/gpu_coin_loop.py)'.
    A section whose every stale input's writer (the map's dead-link writer) is a job paused ON PURPOSE (held_writers: a
    why_paused, or until the admin) is that decision: PAUSED, AMBER at most, its why named, never counted dead. A job just
    off (no why_paused) or RETIRED stays dead. A test path reads no live jobs or map unless they are given: the fixture decides."""
    try:
        s = open(path or LIVE_DATA, encoding='utf-8').read()
        d = json.loads(s[s.index('{'):s.rindex('}') + 1])
        secs = d.get('sections') or {}
        none = os.devnull + '.none' if path else None
        # a RETIRED writer is no pause: its section needs re-sourcing, so it stays dead
        held_map = held_writers(jobs) if jobs or not path else {}   # an explicit fixture path reads no live jobs file
        held = {k: v for k, v in held_map.items() if not v.upper().startswith('RETIRED')}
        mw = map_writers(map_path or none or MAP_FILE)
        dead, shed, flick = [], [], []
        for name, sec in sorted(secs.items()):
            # DEAD-STREAK (engine 12-02, row t_2612021710138d7136): one slow round (a hub read past 25 s inside a heavy test
            # run) is a flicker, not a dead section - the page keeps that section's last good data; dead means
            # LIVE_DEAD_RUNS rounds in a row (~6 min at the feed's 2 min). A feed without the count reads as before.
            if (isinstance(sec, dict) and sec.get('alive') is False and not sec.get('paused')
                    and isinstance(sec.get('dead_runs'), int) and sec['dead_runs'] < LIVE_DEAD_RUNS):
                flick.append('%s (%d round%s: %s)' % (name, sec['dead_runs'], '' if sec['dead_runs'] == 1 else 's',
                                                      str(sec.get('why') or 'not alive')[:60]))
                continue
            # LIVE-PAUSED (11-25): a section the feed marks paused (every stale input written only by jobs paused on
            # purpose) is the owner's decision, not a dead section to fix
            if isinstance(sec, dict) and sec.get('alive') is False and not sec.get('paused'):
                bad = [i for i in sec.get('inputs') or [] if isinstance(i, dict) and not i.get('ok')]
                # STALE-WHY (engine 11-30): a section dead on its own error (a block skipped past the round's 90 s, a
                # read that raised) has no bad input; 9 of 14 read only '(not alive)' at 12:07Z. Its own why is the cause.
                why = '; '.join(str(i.get('why') or '')[:70] for i in bad) or str(sec.get('why') or '')[:90]
                hw = [next((v for k, v in held.items() if w and (k == w or k.endswith('/' + w) or w.endswith('/' + k))), None)
                      for w in (mw.get(str(i.get('name'))) for i in bad)]
                # a section error (the feed puts it before the inputs' whys) is its own fault, never a pause
                own = '; '.join('%s: %s' % (i.get('name'), i.get('why')) for i in bad)
                if bad and all(hw) and str(sec.get('why') or own) == own:
                    shed.append('%s (%s)' % (name, ' / '.join(dict.fromkeys(
                        ('paused by load_shed: ' if h.startswith('load_shed') else 'paused on purpose: ') + h[:90] for h in hw))))
                else:
                    dead.append('%s (%s)' % (name, why or 'not alive'))
        n = len(dead)
        state = RED if n >= LIVE_STALE_RED else AMBER if n or shed or flick else GREEN
        m = meter('live_stale', n, '0 sections not alive', state,
                  (('%d of %d live-page sections not alive: %s' % (n, len(secs), ', '.join(dead)[:400])) if n
                   else ('PAUSED: no live-page section of %d dead' % len(secs)) if shed
                   else ('FLICKER: no live-page section of %d dead' % len(secs)) if flick
                   else 'every one of %d live-page sections alive' % len(secs))
                  + (' - %d paused, not dead: %s' % (len(shed), ', '.join(shed)[:400]) if shed else '')
                  + (' - %d missed fewer than %d rounds in a row (last good data shown): %s'
                     % (len(flick), LIVE_DEAD_RUNS, ', '.join(flick)[:300]) if flick else ''),
                  'LIVE_LOOP.data.js sections (tools/live_loop_feed.py)')
        if shed and not n:
            m['paused'] = True                  # lead_hold offers no paused meter as work (PAUSED-NOT-RED's mark)
        return [m]
    except Exception as e:                                          # noqa: BLE001
        return [blind('live_stale', 'LIVE_LOOP.data.js', e)]


WIFI_STATE = os.path.join(HOME, 'B4L', 'jobs', 'wifi_state.json')   # site's wifi_keep.py: the outages of today
NET_GRACE_S = 1800


def recent_outage(now, path=None):
    """'<start>-<end or now> UTC, <why>' for a network outage that is still on or ended under NET_GRACE_S ago, else None"""
    try:
        d = load_object(path or WIFI_STATE)
    except (OSError, ValueError):
        return None
    if str(d.get('state') or 'up') != 'up':
        return 'down now since %s: %s' % (str(d.get('since') or '?')[11:16], str(d.get('why') or '')[:60])
    today = d.get('today')
    for inc in sorted([x for x in (today if isinstance(today, list) else []) if isinstance(x, dict)],
                      key=lambda x: str(x.get('start') or ''), reverse=True):
        end = _ts(inc.get('end'))
        if end is not None and now - end < NET_GRACE_S:
            return '%s-%s UTC: %s' % (str(inc.get('start'))[11:16], str(inc.get('end'))[11:16], str(inc.get('why') or '')[:60])
        break
    return None


def recheck_dead(dead, now, inputs=None, mtime=None, map_at=None):
    """DEAD-LINKS-LIVE (engine 11-26): (still dead, alive now) - the map is built every 6 h (job map), so its dead list is a
    snapshot; a listed link whose file is inside its own cadence NOW (live_loop_feed.section_inputs' path and cadence, the
    same definition the map judged it by) is alive, whatever the map said then. Only a positive fresh read clears a link:
    no definition, no cadence or an unreadable file keeps it dead (never a made-up green).

    DEAD-LINKS-AGREE (forge 11-27, row t_26112702034944c796, the review of a6ad4312): the freshness test is
    live_loop_feed.input_fresh_now - the predicate the live page's section_marks calls - not a second copy of the rule.
    The two readers of this one map list disagreed on a list path (world's seat measure), on a glob list (rsi's gate
    readings) and on a mtime in the future; with one predicate they cannot."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import live_loop_feed as F
        if inputs is None:
            inputs = {i['name']: i for sec in F.section_inputs().values() for i in (sec if isinstance(sec, list) else [])
                      if isinstance(i, dict) and i.get('kind') == 'job' and i.get('name')}
        mtime = mtime or F._newest_mtime
    except Exception:                                               # noqa: BLE001 - no definitions: the map's list stands
        return list(dead), []
    still, alive = [], []
    for d_item in dead:
        inp = (inputs or {}).get(d_item.get('source', ''))
        fresh = bool(inp) and F.input_fresh_now(inp, now, mtime)
        if fresh and 'writer' in str(d_item.get('reason', '')):
            # DEAD-LINKS-WRITER (Codex on 9062ccb8): a writer the map found disabled or retired leaves its file fresh for one
            # cadence; only a write AFTER the map was built shows a writer still runs (the gate readings: the GPU loop's child)
            try:
                m = F._newest_mtime(inp.get('path'), mtime)
            except Exception:                                       # noqa: BLE001
                m = None
            # QUIET-NOT-WRITER (FREE-FIX seat B, row t_2611291857537c779e, PROBLEM dead_links 11-29 18:07): that 'fresh for one
            # cadence' premise needs a file ACTUALLY inside its cadence. A link input_fresh_now cleared only by QUIET-BY-DESIGN
            # (no work waiting, the file stale - gpu_coin_loop_rsi.log read dead nightly) is not a writer that still runs, so the
            # map's writer mark must not keep it dead forever. With work waiting input_fresh_now is False and it stays dead.
            within = m is not None and 0 <= now - m <= float(inp.get('cadence_s') or 0)
            if within:
                fresh = map_at is not None and m is not None and m > map_at
        if fresh:
            alive.append(d_item.get('source', ''))
        else:
            still.append(d_item)
    return still, alive


def held_writers(path=None):
    """LINK-HELD (engine 11-26 4:2x PM local, measured: dead_links RED on 'text_layer_land.json (the phones answers landed as
    layers)' - its writer's job text_layer_land is paused until the admin's word by FREE-FLEET-FREEZE, the admin's 11-26
    order that layers are junk): {writer script: why} for every job the runner holds off ON PURPOSE (disabled with a written
    why_paused, or until 'admin'). An unreadable jobs file raises: no paused-writer reading is not a clean reading."""
    with open(path or JOBS_FILE, encoding='utf-8') as f:
        jobs = json.load(f).get('jobs') or []
    out = {}
    for j in jobs:
        if not isinstance(j, dict) or str(j.get('enabled', True)).lower() not in ('false', '0', 'none'):
            continue
        why = str(j.get('why_paused') or '')
        if not why and str(j.get('until') or '') != 'admin':
            continue
        for a in j.get('argv') or []:
            a = str(a).replace('\\', '/')
            if a.endswith('.py'):
                out[a[a.find('tools/'):] if 'tools/' in a else a] = why or 'until the admin'
    return out


def split_held(dead, held):
    """(still dead, held by a decision): a dead link whose writer's job is paused on purpose is a decision, not a fault"""
    keep, hold = [], []
    for d_item in dead or []:
        w = str((d_item or {}).get('writer') or '').replace('\\', '/')
        (hold if w and w in held else keep).append(d_item)
    return keep, hold


def split_paused(dead, inputs=None, jobs_path=None):
    """(still dead, held by a decision): PAUSED-LIVE-WRITERS (engine_helper2 12-04, row t_26120405151965aab9, measured:
    dead_links RED on 'gate readings (coin_hunt *.fresh.json, *.hold.json)', 24.5 h old against 12 h, while the live page read
    the same link PAUSED). The map names a link's writer by the FILE that writes it ('coin_hunt.py'), and split_held matches
    only the script in a paused job's argv, so a link written by a child of a paused job (the GPU loop's gate child) stayed
    RED. The page's own rule decides here too: a dead link whose live input definition (live_loop_feed.section_inputs)
    lists writers that are ALL jobs paused on purpose (live_loop_feed.paused_writers, a RETIRED one is no pause) is the
    owner's decision. No definition, no writers or one enabled writer keeps it dead; a feed that cannot be read keeps the
    map's list as it was."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import live_loop_feed as F
        if inputs is None:
            inputs = {i['name']: i for sec in F.section_inputs().values() for i in (sec if isinstance(sec, list) else [])
                      if isinstance(i, dict) and i.get('kind') == 'job' and i.get('name')}
        paused = {k: v for k, v in F.paused_writers(jobs_path).items() if not str(v).upper().startswith('RETIRED')}
    except Exception:                                               # noqa: BLE001 - no definitions: the map's list stands
        return list(dead or []), []
    keep, hold = [], []
    for d_item in dead or []:
        ws = (inputs.get(str((d_item or {}).get('source') or '')) or {}).get('writers') or []
        (hold if ws and all(w in paused for w in ws) else keep).append(d_item)
    return keep, hold


MAP_FILE = os.path.join('C:', os.sep, 'B4L', 'map.json') if os.name == 'nt' else os.path.join(HOME, 'B4L', 'map.json')


def m_dead_links(now, path=None, wifi_path=None, inputs=None, mtime=None, *, recheck=None):
    """DEAD-LINKS (engine 11-24 LINK-MAP): data-flow edges from b4l_map.py in map.json.
    Any page input whose writer is retired, disabled, or older than cadence is RED with its names. DEAD-LINKS-LIVE: each
    listed link is re-read against live inputs by default. An explicit map path rechecks only with supplied inputs
    unless the caller overrides recheck."""
    if recheck is None:
        recheck = inputs is not None or not path
    try:
        mp = path or MAP_FILE
        d = json.load(open(mp, encoding='utf-8'))
        feed_entry = next((e for e in d.get('entries', []) if e.get('kind') == 'feeds'), None)
        if not feed_entry:
            return [meter('dead_links', None, '0 dead data-flow links', AMBER, 'no feeds entry in map.json', 'map.json')]
        st = str(feed_entry.get('status') or '')
        # DEAD-LINKS-BROKEN (engine 11-29 6:4x AM local, measured): b4l_map.py writes 'broken' exactly when its read found
        # dead links (`"broken" if dead_links else "flowing"`, line ~1096), not for a partial read; reading it as one held
        # the meter AMBER 'read only part of the live page' for hours while its two links were one held by a decision
        # (text_layer_land, FREE-FLEET-FREEZE) and one alive now (gpu_coin_loop_rsi.log). router1's FREE-FIX c2f080fe made
        # 'broken' AMBER against a stale list; the live recheck below answers that worry, so only 'unread' stops here
        if st == 'unread':               # LINK-MAP-LAND (11-25): no usable reading is no reading, never GREEN
            if st == 'unread':
                why = 'the map read no live-page sections: %s' % (feed_entry.get('note') or 'unread')
            else:
                why = 'the map read only part of the live page: %s' % (feed_entry.get('note') or 'broken')
            return [meter('dead_links', None, '0 dead data-flow links', AMBER, why, 'map.json')]
        dead = feed_entry.get('dead_links') or []
        dead, held = split_held(dead, held_writers(None) if not path else {})   # LINK-HELD; a fixture path reads no live jobs
        alive = []
        if dead and recheck:
            dead, alive = recheck_dead(dead, now, inputs=inputs, mtime=mtime, map_at=os.path.getmtime(mp))
            dead, held_live = split_paused(dead, inputs, os.devnull + '.none' if path else JOBS_FILE)   # PAUSED-LIVE-WRITERS
            held = held + held_live
        n = len(dead)
        state = RED if n else GREEN
        names = [d_item.get('source', '') for d_item in dead]
        why = ('%d data-flow link(s) dead: %s' % (n, ', '.join(names)[:400])) if n else 'every data-flow link healthy'
        if held:
            why += ' - %d held by a decision (its writer paused on purpose): %s' % (
                len(held), ', '.join(str(h.get('source') or '')[:80] for h in held))
        if alive:
            why += ' - the map (built every 6 h) named %d more that are alive now: %s' % (len(alive), ', '.join(alive)[:300])
        # a map path given (a test) reads no live Wi-Fi state unless one is given too: the fixture decides, never the laptop
        outage = recent_outage(now, wifi_path or (os.devnull + '.none' if path else None)) if n else None
        if outage:
            # DEAD-LINKS-NET (engine 11-25 4:1x PM local, measured): the 3:54 PM read named fleet_hour.json dead one minute
            # after the hotspot dropped (20 outages today on the 4G); its writer refreshed it at 4:02 PM. A link that went stale
            # inside a measured outage waited on the network: AMBER with the outage named, RED again once the link is back 30 min
            state = AMBER
            why += ' - waited on the network (%s)' % outage
        return [meter('dead_links', n, '0 dead data-flow links', state, why,
                      'map.json feeds entry (tools/b4l_map.py)', dead_links=dead)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('dead_links', 'map.json', e)]


def m_hlev_swap(now, valid_path=None, loaded=None):
    try:
        v = json.load(open(valid_path or HLEV_VALID, encoding='utf-8'))
        m = HLEV_FILE_RE.search(str(v.get('handoff') or ''))
        newest = m.group(0) if m else None
        fitted = _ts(v.get('fitted'))
        have = loaded() if callable(loaded) else (loaded if loaded is not None else _hlev_loaded_name())
        if not newest or not have:
            return [meter('hlev_swap', None, 'the bot loads the newest renewal', AMBER,
                          'unread: newest renewal %s, the bot loads %s' % (newest, have), 'hlev_models_valid.json + the bot drop-in')]
        age = (now - fitted) / 3600.0 if fitted else 0.0
        same = have == newest
        st = GREEN if same or age < HLEV_SWAP_AMBER_H else (RED if age >= HLEV_SWAP_RED_H else AMBER)
        return [meter('hlev_swap', round(age, 1) if not same else 0, 'the bot loads the newest renewal', st,
                      ('the bot loads the newest HLEV renewal %s' % newest) if same else
                      ('the bot loads %s; the newest renewal %s was handed off %.1f h ago' % (have, newest, age)),
                      'hlev_models_valid.json + the bot drop-in (file name only)')]
    except Exception as e:                                          # noqa: BLE001
        return [blind('hlev_swap', 'hlev_models_valid.json', e)]


APPROVED_TIMEOUT_S = 180


def _approved_doc():
    """the list a new user may run, built now by its own tool (read only on every source)"""
    out = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(HERE, 'approved_set.py'), '--json'], cwd=ROOT,
                         capture_output=True, text=True, timeout=APPROVED_TIMEOUT_S)
    if out.returncode != 0:                                         # say the tool's own last line, never a JSON parse error
        raise RuntimeError('approved_set.py exit %d: %s' % (out.returncode, (out.stderr.strip().splitlines() or ['?'])[-1][:100]))
    return json.loads(out.stdout)


RELEASED_PIN = os.path.join(ROOT, 'compute', 'app_engine_pin.json')
RELEASED_LIST = os.path.join(ROOT, 'compute', 'app_engine_approved.json')


def _released_list(pin_path=None, list_path=None):
    """RELEASED-LIST: (how many tested winners the RELEASED program carries, its pin) - the list committed beside the pin,
    held to the pin's sha256; (None, why) when there is no pin, no list, or the list is not the pinned one"""
    import hashlib
    try:
        pin = load_object(pin_path or RELEASED_PIN)                 # a root that is not an object is unreadable (ValueError)
        with open(list_path or RELEASED_LIST, 'rb') as f:
            raw = f.read()
    except (OSError, ValueError) as e:
        return None, 'no released list (%s)' % type(e).__name__
    raw = raw.replace(b'\r\n', b'\n')                                # a checkout with core.autocrlf writes CRLF; the pin hashed LF
    if not pin.get('approved_sha256') or hashlib.sha256(raw).hexdigest() != pin['approved_sha256']:
        return None, 'the committed list is not the pinned one (sha256)'
    try:
        doc = json.loads(raw.decode('utf-8'))
    except ValueError:
        return None, 'the released list does not read'
    approved = doc.get('approved') if isinstance(doc, dict) else None
    if not isinstance(approved, list):
        return None, 'the released list holds no approved list'
    return len(approved), pin


def _book_dir_said():
    """NO-BATCH (engine 12-07): the Book batch folder approved_set reads, the home folder written as ~ ('?' when unreadable)"""
    try:
        import approved_set as AS
        return AS.batch_said()
    except Exception:                                               # noqa: BLE001
        return '?'


def m_approved_list(now, run=None, released=None):
    """APPROVED-LIST (engine 12-06 retro, release row R3.5a): what a NEW USER could run of ours today. Measured 12-06 00:30Z:
    tools/approved_set.py listed 0 of 162 Book rows (the Book's batch was made with door arguments, its rule 4) and no meter
    said so - the release goal (a new user runs our tested winners) would have shipped an empty list. RED at 0 listed while
    the Book has rows; GREEN at 1 or more. Its why names the first not-listed reasons, so the fix has its owner's words.
    RELEASED-LIST (engine 12-06, R3.5): a new user runs the RELEASED program, so its committed list (beside the pin, held to
    the pin's sha256) is the reading first; the Book's batch, built now, is said beside it (it lags until its next rule-clean
    batch, and was RED at 0 of 162 for hours after the 19-winner release of 13:50Z)."""
    # a caller that hands in its own Book reader (the selftest, the tests) reads no released list unless it hands one in too
    n_rel, pin = released() if released else (_released_list() if run is None else (None, 'a reader was handed in'))
    if n_rel:
        try:
            d = (run or _approved_doc)()
            c = d.get('counts') or {}
            now_s = '; the Book batch built now lists %d of %d' % (int(c.get('listed') or 0), int(c.get('book_rows') or 0))
        except Exception as e:                                      # noqa: BLE001 - the released list stands alone
            now_s = '; the Book batch did not read (%s)' % type(e).__name__
        return [meter('approved_list', n_rel, '>= 1 tested winner a new user may run', GREEN,
                      '%d tested winners in the released program (pin %s, sha256 %s)%s' % (
                          n_rel, pin.get('at') or pin.get('day') or '?', str(pin.get('sha256') or '?')[:8], now_s),
                      'compute/app_engine_approved.json held to compute/app_engine_pin.json; tools/approved_set.py --json',
                      listed=n_rel, released=n_rel)]
    try:
        d = (run or _approved_doc)()
        c = d.get('counts') or {}
        listed, rows = int(c.get('listed') or 0), int(c.get('book_rows') or 0)
        why_not = collections.Counter()
        for x in (d.get('not_listed') or []):
            if isinstance(x, dict):                                  # the tool answers {reason, n}: n rows per reason
                why_not[str(x.get('why') or x.get('reason') or '?')[:60]] += int(x.get('n') or 1)
        top = '; '.join('%s x%d' % kv for kv in why_not.most_common(3))
        win = d.get('window') if isinstance(d.get('window'), str) else ''
        if win.startswith('no Book batch'):                   # NO-BATCH: the published word names no path; this local line does
            win = '%s (%s)' % (win, _book_dir_said())
        st = GREEN if listed > 0 else (RED if rows > 0 else AMBER)
        why = ('%d of %d Book rows listed for a new user' % (listed, rows)
               + (' - %s' % win if listed == 0 and win else '') + ('; not listed: %s' % top if top else ''))
        return [meter('approved_list', listed, '>= 1 tested winner a new user may run', st, why,
                      'tools/approved_set.py --json (counts, window, not_listed)', listed=listed, book_rows=rows)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('approved_list', 'tools/approved_set.py --json', e)]


STALE_CANDLE_DAYS = 7          # a shard's last candle this far before what it should have read is stale


def m_candle_stamps(now, path=None):
    """STAMP-METER (forge 12-02, row t_261202231708303ac6): one rewrite of six 3m one files (taker_columns f6634acc,
    5:08-5:23 PM local) broke 96 of 937 dated stamps, so 63 card runs died on 'candle xrp_3m_..._2026-11-22.csv is not in
    candles' in one log, and nothing said so for an hour: every reader of the store (the card's gate, the optimizer, the
    phone) rebuilds its history from those stamps. The writer now refuses a write that breaks one (taker_columns
    stamps_broken_by); this meter reads how many stamps no longer rebuild, from the report a light daily job writes
    (tools/candle_files.py check --report: 35-76 s on the laptop, too slow for this reading). AMBER above 0 with the
    first five names, and AMBER when the reading is older than a day: a guard that stopped running is not a guard that
    passed."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import candle_files as CF
        where = path or CF.CANDLE_STAMPS_REPORT
        rep = CF.read_report(where)
        if rep is None:
            return [meter('candle_stamps', None, 'a stamp reading newer than a day', AMBER,
                          'no stamp report at %s: the daily check has not run, so nothing knows whether the dated stamps '
                          'of the candle store still rebuild' % where,
                          'tools/candle_files.py check --report')]
        m = CF.meter_of_report(rep, now)
        return [meter('candle_stamps', m['value'], '0 dated stamps that stopped rebuilding',
                      GREEN if m['state'] == 'GREEN' else AMBER, m['detail'],
                      'candles/_stamps.json, rebuilt by tools/candle_files.py check',
                      stamps=rep.get('stamps'), fails=rep.get('fails'), names=m['names'], age_h=m['age_h'],
                      read_at=rep.get('at'), dir=rep.get('dir'))]
    except Exception as e:                                          # noqa: BLE001
        return [blind('candle_stamps', 'tools/candle_files.py check report', e)]


def _release_end():

    """the last day the current candle release holds (stage2_ab.CANDLE_DAY minus one day), or None unread"""
    try:
        import importlib.util
        import datetime as _dt
        spec = importlib.util.spec_from_file_location('_s2ab_rel', os.path.join(ROOT, 'studies', 'stage2_ab.py'))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return (_dt.datetime.strptime(mod.CANDLE_DAY, '%Y-%m-%d') - _dt.timedelta(days=1)).strftime('%Y-%m-%d')
    except Exception:                                               # noqa: BLE001
        return None


def stale_verdict(candle_last, end, release, days=STALE_CANDLE_DAYS):
    """True when a shard's last candle sits more than `days` before what it should have read: its own --end when it has one
    (the loop's 2025-11-02 cut), else the release's last day (pure). None when it cannot be judged."""
    import datetime as _dt
    want = end or release
    try:
        last = _dt.datetime.strptime(str(candle_last)[:10], '%Y-%m-%d')
        want_d = _dt.datetime.strptime(str(want)[:10], '%Y-%m-%d')
    except (TypeError, ValueError):
        return None
    if end and release:
        try:
            want_d = min(want_d, _dt.datetime.strptime(str(release)[:10], '%Y-%m-%d'))
        except ValueError:
            pass
    return (want_d - last).days > days


def m_stale_candles(now, root=None, release=None):
    """STALE-CANDLES (engine 11-23, found by hand twice in one day): a run that trades candles months older than it means
    is silent - NEAR 9m and ADA 26m forward reads loaded data ending 2026-05-06 (every optimizer module defaults
    end_date to 2026-05-07 and the exact May file is on disk), 24 empty shards a day, caught only by reading shard files.
    Each shard of the last 24 h is judged on its own candle_last against its --end (or the release's last day); RED when
    any sender's shards are stale, named by tag."""
    try:
        root = root or FLEET_RUNS
        release = release or _release_end()
        n, stale, tags = collections.Counter(), collections.Counter(), collections.defaultdict(collections.Counter)
        for e in os.scandir(root):
            if not (e.is_dir() and e.name.isdigit()) or now - e.stat().st_mtime > EMPTY_WINDOW_S:
                continue
            try:
                job = json.load(open(os.path.join(e.path, 'JOB.json'), encoding='utf-8'))
            except (OSError, ValueError):
                continue
            args = [str(x) for x in (job.get('args') if isinstance(job.get('args'), list) else [])]
            who = shard_sender(args)
            end = args[args.index('--end') + 1] if '--end' in args[:-1] else None
            for f in glob.glob(os.path.join(e.path, '*', 'files', 'multistart_*.json')):
                try:
                    d = json.load(open(f, encoding='utf-8'))
                except (OSError, ValueError):
                    continue
                v = stale_verdict(d.get('candle_last'), end, release)
                if v is None:
                    continue
                n[who] += 1
                if v:
                    stale[who] += 1
                    tags[who]['%s to %s' % (os.path.basename(f)[len('multistart_'):-5], str(d.get('candle_last'))[:10])] += 1
        total = sum(stale.values())
        st = RED if total else GREEN
        parts = ', '.join('%s %d/%d' % (k, stale[k], n[k]) for k in sorted(n))
        top = '; '.join('%s: %s' % (w, ', '.join(t for t, _c in tags[w].most_common(3))) for w in sorted(tags))
        return [meter('stale_candles', total, '0 shards on candles older than they meant', st,
                      ('shards whose last candle is > %d days before their --end or the release (%s) in 24 h: %s'
                       % (STALE_CANDLE_DAYS, release or '?', parts or 'none ran')) + ((' - ' + top) if top else ''),
                      'studies/out/fleet/<run>/<shard>/files/multistart_*.json candle_last', by_sender={k: [stale[k], n[k]] for k in n})]
    except Exception as e:                                          # noqa: BLE001
        return [blind('stale_candles', 'studies/out/fleet', e)]


# ONE-PLACE (engine 11-27; the admin: "Yes Full Go" on organizing our systems, "dont delay you self from fixing it"): the
# catalog of every system (tools/b4l_catalog.py, job b4l_catalog every 30 min, C:/B4L/catalog.json) stays fresh, and no
# checkout on the disk sits behind its system's main line - a stale checkout is where an agent reads old code and breaks
# things (16 of them on 11-27, ~/B4L_apps/b4l-suite 43 days on a side branch). The drift gate the research named.
CATALOG = 'C:/B4L/catalog.json' if os.path.isdir('C:/B4L') else os.path.join(HOME, 'B4L', 'catalog.json')
CATALOG_RED_S = 2 * 3600


# MEMORY-BANKS step 3 (engine_helper2 11-29, row t_261129022528028d4c; the admin 11-28 9:2x PM: real memory for every agent, and
# 'healthy memories only'): two meters from local files, no hub call.
#   memory_use    the seats that CLAIM rows (3 or more in 7 d, the board snapshot) and never recall (the recall log, 7 d): named,
#                 most claims first. AMBER while the log is under 7 days old or over MEMORY_USE_AMBER of the seats never recall.
#   memory_health the vault's own health: the BACKLOG, the notes older than a day the nightly curate has not filed (AMBER over 150,
#                 RED over 400 means the curation is not running; the notes of today are left for tomorrow by design, so they never
#                 count: 60-140 a day were retained 11-17..11-28), duplicate lines, the contradictions hygiene finds, and the
#                 share of curated notes no recall returned in 7 d (said, never a state: most notes are not asked for in a week).
MEMORY_MIN_CLAIMS = 3
MEMORY_USE_AMBER = 35                  # percent of the claiming seats that never recall
MEMORY_UNCURATED_AMBER, MEMORY_UNCURATED_RED = 150, 400
MEMORY_CONFLICT_AMBER = 25
MEMORY_DUP_AMBER = 2.0                 # percent of the fact lines
MEMORY_WEEK = 7 * 86400


def memory_use_meter(claims, recalls, log_first, now, alias=None):
    """memory_use from {seat: claims in 7 d}, {seat: recalls in 7 d}, the log's first time (ISO or None) and {old id: star name}"""
    alias = alias or {}
    canon = lambda a: alias.get(a, a)                                      # noqa: E731
    cl, rc = {}, set()
    for a, n in (claims or {}).items():
        cl[canon(a)] = cl.get(canon(a), 0) + int(n)
    for a in (recalls or {}):
        rc.add(canon(a))
    phones = {a: n for a, n in cl.items() if a.startswith('phone_') and n >= MEMORY_MIN_CLAIMS}      # a phone answers a card that carries its own source
    seats = {a: n for a, n in cl.items() if n >= MEMORY_MIN_CLAIMS and a not in phones}
    never = sorted((a for a in seats if a not in rc), key=lambda a: -seats[a])
    share = int(round(100.0 * len(never) / len(seats))) if seats else 0
    src = 'records/memory_recall.jsonl + the board snapshot'
    tgt = 'under %d %% of the claiming seats never recall' % MEMORY_USE_AMBER
    if not log_first:
        return meter('memory_use', None, tgt, AMBER, 'no recall log yet: every recall is logged from the day step 3 lands', src)
    began = _ts(log_first)
    days = (now - began) / 86400.0 if began is not None else 0.0
    named = ', '.join('%s (%d claims)' % (a, seats[a]) for a in never[:6]) + (' ...' if len(never) > 6 else '')
    why = '%d of %d claiming seats recalled in 7 d' % (len(seats) - len(never), len(seats))
    if never:
        why += '; never: ' + named
    if phones:                                                        # said, never hidden: the phones hold most of the week's claims
        why += '; %d phone(s) not counted, their cards carry their own source (%d claims)' % (len(phones), sum(phones.values()))
    if days < 7:
        return meter('memory_use', share, tgt, AMBER, 'the recall log began %.0f d ago (7 d needed): %s' % (days, why), src)
    return meter('memory_use', share, tgt, AMBER if share > MEMORY_USE_AMBER else GREEN, why, src)


def memory_health_meter(st, now):
    """memory_health from the vault's numbers: {uncurated (all), backlog (older than a day), curated, lines, dup_lines, conflicts,
    never_recalled (None without a log), recall_days}"""
    unc, cur, lines = int(st.get('uncurated') or 0), int(st.get('curated') or 0), int(st.get('lines') or 0)
    bl = int(st['backlog']) if st.get('backlog') is not None else unc
    dups, conf = int(st.get('dup_lines') or 0), int(st.get('conflicts') or 0)
    dshare = 100.0 * dups / lines if lines else 0.0
    nr, rd = st.get('never_recalled'), st.get('recall_days')
    if nr is None or not cur:
        seen = 'no recall log yet, so the never-recalled share is unknown'
    else:
        seen = 'never recalled in %.0f d: %d of %d curated notes (%d %%)' % (min(7.0, rd or 0), nr, cur, int(round(100.0 * nr / cur)))
    why = '%d notes older than a day wait for the nightly curate (%d uncurated in all), %d duplicate lines (%.1f %%), %d contradictions, %s' % (
        bl, unc, dups, dshare, conf, seen)
    if bl > MEMORY_UNCURATED_RED:
        state, why = RED, why + ': the nightly curate is not running (python tools/vault.py curate)'
    elif bl > MEMORY_UNCURATED_AMBER or conf > MEMORY_CONFLICT_AMBER or dshare > MEMORY_DUP_AMBER:
        state = AMBER
    else:
        state = GREEN
    return meter('memory_health', bl, 'under %d notes older than a day waiting for the curate, no contradiction pile, no duplicates'
                 % MEMORY_UNCURATED_AMBER, state, why, 'the vault (tools/vault.py)', uncurated=unc, backlog=bl, curated=cur,
                 dup_lines=dups, conflicts=conf)


# ES8 (engine 12-09, row t_2612091148494cd3dc): EXPERT-SKILLS gave every agent the lane skills of its areas (tools/skill_lanes.json). A skill
# costs only its description until loaded, so the proof the agents became experts is that a seat which worked rows of an area LOADED a skill
# of that area's lane. A board row's 'area' is coarse (code, research, visual, review, ops), so a code or research row goes to quant or gpu by
# its title's words, and a visual row or a site-lane row to suite.
EXPERT_AREA_WORDS = (('gpu', re.compile(r'(?i)\bgpu\b|\bcuda\b|\bkernel\b')),
                     ('quant', re.compile(r'(?i)strateg|indicator|\bstud(?:y|ies)\b|\bhunt|backtest|walk-forward|\bpbo\b|\bsweep|a/b\b|\bgrid\b|\bhlev\b|confirm')))
EXPERT_WEEK = 7 * 86400


def expert_areas(rows):
    """{seat: {area: rows}} from board rows (assignee, area, lane, title) a seat worked: area quant, gpu or suite"""
    out = {}
    for r in rows or []:
        seat = str(r.get('assignee') or '')
        if not seat:
            continue
        title, area, lane = str(r.get('title') or ''), str(r.get('area') or ''), str(r.get('lane') or '')
        hit = None
        if area == 'visual' or lane in ('site', 'b4l_suite'):
            hit = 'suite'
        elif area in ('code', 'research'):
            hit = next((a for a, rx in EXPERT_AREA_WORDS if rx.search(title)), None)
        if hit:
            out.setdefault(seat, {})
            out[seat][hit] = out[seat].get(hit, 0) + 1
    return out


def expert_skills_meter(worked, loads, lanes):
    """expert_skills from {seat: {area: rows in 7 d}}, {seat: {skills loaded}} (None or {} = no records) and {area: {lane skills}};
    quant rows count a load from the quant or the stats lane"""
    src = 'the board snapshot + skill_use (transcripts) + skill_lanes.json'
    tgt = 'every seat that worked rows of an area loaded a skill of its lane'
    if not loads:
        return meter('expert_skills', None, tgt, AMBER, 'no load records: nothing read the seats\' skill loads, so no seat is judged', src)
    bad, ok, blind_n = [], 0, 0
    for seat, areas in sorted((worked or {}).items()):
        if seat not in loads:
            blind_n += 1                                           # a seat with no record is unknown, never blamed
            continue
        for area, n in sorted(areas.items()):
            want = set(lanes.get(area) or ()) | (set(lanes.get('stats') or ()) if area == 'quant' else set())
            if not want:
                continue
            if set(loads[seat]) & want:
                ok += 1
            else:
                bad.append((seat, area, n))
    why = '%d seat-areas loaded a lane skill, %d did not' % (ok, len(bad))
    if bad:
        why += '; none loaded: ' + ', '.join('%s %s (%d rows)' % b for b in bad[:6]) + (' ...' if len(bad) > 6 else '')
    if blind_n:
        why += '; %d working seat(s) have no load records' % blind_n
    return meter('expert_skills', len(bad), tgt, AMBER if bad or blind_n else GREEN, why, src)


def m_expert_skills(now, rows=None, loads=None, lanes_path=None):
    """[expert_skills] from the board snapshot (rows claimed in 7 d), the skill loads and the lanes; unreadable is a blind AMBER"""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        if rows is None:
            import board_snapshot
            rows = board_snapshot.rows(fleet='engine', lane=None, max_age_s=2 * 3600, fallback=lambda: (_ for _ in ()).throw(OSError('the board snapshot is missing or older than 2 h')))
        cut = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - EXPERT_WEEK))
        rows = [r for r in rows or [] if str(r.get('claimed_at') or '') >= cut]
        lanes = load_object(lanes_path or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'skill_lanes.json')).get('lanes') or {}
        if loads is None:
            import skill_use as SA
            loads = {}
            c, n = SA.loads(days=7, now=now)
            if n:
                loads['engine'] = set(c)                           # engine's own transcripts: the only seat the reader covers
            try:
                for seat, names in load_object(os.path.join(HOME, 'B4L_CommandCenter', 'site_fleet', 'skill_loads.json')).items():
                    loads.setdefault(seat, set()).update(names or [])
            except (OSError, ValueError, AttributeError):
                pass
        return [expert_skills_meter(expert_areas(rows), loads, {k: set(v) for k, v in lanes.items()})]
    except Exception as e:                                          # noqa: BLE001
        return [blind('expert_skills', 'the board snapshot / skill_use', e)]


def m_memory(now, vault_root=None, log_path=None, rows=None, roster_path=None, today_s=None):
    """[memory_use, memory_health]; any unreadable input is a blind AMBER for that meter, never a crash of the reading"""
    out = []
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import vault as VT
        since = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - MEMORY_WEEK))
        log_rows, first = VT.read_recall_log(log_path, since=since)
    except Exception as e:                                                  # noqa: BLE001
        return [blind('memory_use', 'records/memory_recall.jsonl', e), blind('memory_health', 'the vault', e)]
    try:
        if rows is None:
            import board_snapshot

            def no_board():                                                 # a board nobody could read is not a board with no claims
                raise OSError('the board snapshot is missing or older than 2 h')
            rows = board_snapshot.rows(fleet='engine', lane=None, max_age_s=2 * 3600, fallback=no_board)   # every lane: the leaders claim in theirs
            if not rows:                                                    # a board with no row at all is no board: not 0 of 0 seats, GREEN
                raise OSError('the board snapshot holds no row of the engine fleet')
        cut = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - MEMORY_WEEK))
        claims = collections.Counter(str(r.get('assignee') or '') for r in rows or []
                                     if r.get('assignee') and str(r.get('claimed_at') or '') >= cut)
        alias = {}
        try:
            rp = roster_path or os.path.join(HOME, 'B4L_CommandCenter', 'seat_roster.json')
            for s in (load_object(rp).get('seats') or []):
                for old in [s.get('id')] + list(s.get('was') or []):
                    if old and s.get('name'):
                        alias[str(old)] = str(s['name'])
        except (OSError, ValueError, AttributeError):
            pass
        recalls = collections.Counter(str(r.get('agent') or '') for r in log_rows
                                      if r.get('agent') and r.get('via') != 'push' and r.get('op', 'recall') == 'recall')      # a pushed recall is not the seat asking
        out.append(memory_use_meter(claims, recalls, first, now, alias))
    except Exception as e:                                                  # noqa: BLE001
        out.append(blind('memory_use', 'the board snapshot', e))
    try:
        root = vault_root or VT.vault_dir()
        if not os.path.isdir(root):
            raise OSError('the vault is not at %s' % root)
        cur, unc = VT.load_notes(root), VT.load_notes(root, inbox=True)
        keys, lines = collections.Counter(), 0
        for n in cur:
            for ln in n['body']:
                if ln.strip().startswith('- '):
                    lines += 1
                    keys[tuple(VT.fact_words(ln.strip()[2:]))] += 1            # curate's own test: the same words in the same order
        dups = sum(c - 1 for k, c in keys.items() if c > 1 and len(set(k)) >= 4)
        asked = {p for r in log_rows if r.get('op', 'recall') == 'recall' for p in (r.get('paths') or [])}
        days = ((now - _ts(first)) / 86400.0) if first and _ts(first) is not None else None
        day = (today_s or VT.today())[:10]
        st = {'uncurated': len(unc), 'backlog': sum(1 for n in unc if VT.note_day(n) < day), 'curated': len(cur), 'lines': lines,
              'dup_lines': dups,
              'conflicts': len(VT.conflict_pairs(cur)), 'recall_days': days,
              'never_recalled': (len([n for n in cur if n['path'] not in asked]) if first else None)}
        out.append(memory_health_meter(st, now))
    except Exception as e:                                                  # noqa: BLE001
        out.append(blind('memory_health', 'the vault', e))
    return out


FREE_OUT_RED, FREE_OUT_AMBER = 0.40, 0.60      # FREE-OUTPUT: the last 3 h against the 21 h before
FREE_OUT_MIN_BASE = 10.0                       # rows an hour: under this there is no baseline to fall from
FREE_WAIT_MIN_S = 1800                         # a free row waiting this long untaken is a seat fault; younger, the router's pass


def m_free_output(now, snap_path=None, roster_path=None):
    """FREE-OUTPUT (engine 12-01, the admin 11-30: "the free fleet running super weak ... as super leader why you allow your
    self to go idle ... you can even verify non is working"): rows the free fleet (roster free-* seats, free_engine, the
    phones) closed an hour in the last 3 h, against the 21 h before - the board snapshot keeps ~24 h of free rows. Measured
    11-30: 534-583 an hour 8 h earlier, 88-129 in the last 3 h, and no meter read it."""
    import calendar
    try:
        if snap_path:
            rows = (json.load(open(snap_path, encoding='utf-8')) or {}).get('rows') or []
        else:
            import board_snapshot
            rows = (board_snapshot.load() or {}).get('rows') or []
        rp = roster_path or os.path.join(HOME, 'B4L_CommandCenter', 'seat_roster.json')
        try:
            roster = json.load(open(rp, encoding='utf-8'))
            roster = roster.get('seats', roster) if isinstance(roster, dict) else {}
            free = {k for k, v in (roster or {}).items() if str((v or {}).get('role') or '').startswith('free')}
        except (OSError, ValueError, AttributeError):
            free = set()
        free.add('free_engine')
        hours = [0] * 24
        for r in rows:
            who = str(r.get('assignee') or '')
            if r.get('status') != 'done' or not (who in free or who.startswith('phone_')):
                continue
            try:
                t = calendar.timegm(time.strptime(str(r.get('done_at'))[:19], '%Y-%m-%dT%H:%M:%S'))
            except ValueError:
                continue
            h = int((now - t) // 3600)
            if 0 <= h < 24:
                hours[h] += 1
        last, base = sum(hours[:3]) / 3.0, sum(hours[3:]) / 21.0
        src = 'board snapshot: rows done by free seats, free_engine and the phones'
        if base < FREE_OUT_MIN_BASE:
            return [meter('free_output', round(last, 1), '>= %d %% of the 21 h before' % round(100 * FREE_OUT_AMBER), GREEN,
                          'no baseline: %.1f rows an hour in the 21 h before (under %d)' % (base, FREE_OUT_MIN_BASE), src)]
        ratio = last / base
        st = RED if ratio < FREE_OUT_RED else AMBER if ratio < FREE_OUT_AMBER else GREEN
        why = 'free fleet: %.0f rows an hour in the last 3 h against %.0f an hour in the 21 h before (%d %%)' % (
            last, base, round(100 * ratio))
        # SUPPLY-LIMITED (engine 12-01 ~5:3x AM local, the same rule PHONE-DRY gave phone_seats): a fall while the free lane
        # holds NO untaken row is the leader's SUPPLY - gain-tied work ran out (volume feeds are measured junk) - not seats
        # that fail to take work. It reads AMBER and says so; a fall while free rows wait untaken stays RED (a seat fault).
        # FREE-WAIT-AGE (engine 12-01 ~5:4x AM local, measured: 7 FREE-REVIEW rows read 'a seat fault' 2 minutes after the
        # review job posted them, before the router's pass): a row is UNTAKEN only after FREE_WAIT_MIN_S in the lane
        def _age_ok(r):
            try:
                return now - calendar.timegm(time.strptime(str(r.get('created_at'))[:19], '%Y-%m-%dT%H:%M:%S')) >= FREE_WAIT_MIN_S
            except ValueError:
                return True
        waiting = sum(1 for r in rows if str(r.get('status')) == 'todo' and not r.get('assignee')
                      and str(r.get('lane')) == 'free' and _age_ok(r))
        # IDLE-IS-RED (engine 12-01 ~7:5x AM local; the admin woke to the free fleet thinning all night: "how it is possible
        # you see 0/15 phones active and you allow yourself to ignore it"): the AMBER above hid the night from its owner. A
        # supply fall is the LEADER's red, never a calmer colour - it stays RED and names whose it is.
        if st == RED and not waiting:
            why += ('; supply-limited: no free row waits untaken - the LEADER\'s gain-tied supply ran out (a lead fault, '
                    'not a seat fault): feed studies, reviews or A/Bs that trace to a gain signal, never volume')
        elif st == RED:
            why += '; %d free row(s) wait untaken - a seat fault' % waiting
        return [meter('free_output', round(last, 1), '>= %d %% of the 21 h before' % round(100 * FREE_OUT_AMBER), st, why, src)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('free_output', 'board snapshot', e)]


def m_one_place(now, path=None):
    """RED: the catalog is missing or over 2 h old (its job died: agents read an old map); AMBER: checkouts behind their
    main line, the oldest named with its owner; GREEN: the catalog is fresh and no checkout is stale"""
    p = path or CATALOG
    try:
        age = now - os.path.getmtime(p)
        cat = load_object(p)
    except (OSError, ValueError) as e:
        return [meter('one_place', None, 'a catalog under 2 h old, 0 stale checkouts', RED,
                      'no catalog to read (%s): run python tools/b4l_catalog.py --write' % (str(e)[:80] or type(e).__name__),
                      'C:/B4L/catalog.json')]
    raw = cat.get('stale_checkouts')              # the catalog always writes the list, empty when none: its absence is no 'all clear'
    entries = [c for c in raw if isinstance(c, dict) and c.get('path')] if isinstance(raw, list) else []
    bad = (len(raw) - len(entries)) if isinstance(raw, list) else 0

    def lag_key(c):                              # invalid lags sort after every finite value
        try:
            lag = float(c.get('lags_days'))
        except (TypeError, ValueError, OverflowError):
            return math.inf
        return -lag if math.isfinite(lag) else math.inf

    stale = sorted(entries, key=lag_key)
    loose = len(cat.get('loose') or []) if isinstance(cat.get('loose'), list) else 0
    if age > CATALOG_RED_S:                      # the old catalog is the first fact, whatever else is wrong with the file
        st, why = RED, 'the catalog is %d min old (its job b4l_catalog runs every 30 min)' % (age // 60)
    elif not isinstance(raw, list):
        st, why = AMBER, ('the catalog holds no stale_checkouts list, so no checkout was judged: '
                          'run python tools/b4l_catalog.py --write')
    elif stale or bad:
        st, why = AMBER, '; '.join(x for x in (
            ('%d checkout(s) behind their main line: %s' % (len(stale), '; '.join(
                '%s %s (%s d, %s)' % (c.get('system'), c.get('path'), c.get('lags_days'), c.get('owner') or 'no owner')
                for c in stale[:3]))) if stale else '',
            ('%d malformed checkout entr%s in the catalog, not judged' % (bad, 'y' if bad == 1 else 'ies')) if bad else '') if x)
    else:
        st, why = GREEN, 'the catalog is %d min old and every checkout is on its main line' % (age // 60)
    return [meter('one_place', len(stale), 'a catalog under 2 h old, 0 stale checkouts', st,
                  why + ('; %d loose places (in no system)' % loose if loose else ''), 'C:/B4L/catalog.json',
                  stale=len(stale), loose=loose, age_min=int(age // 60))]


def m_empty_shards(now, root=None):
    try:
        root = root or FLEET_RUNS
        n, empty, why = collections.Counter(), collections.Counter(), collections.defaultdict(collections.Counter)
        seen = collections.defaultdict(list)            # SHARDS-RECOVERED: (shard file time, has a final) per sender
        for e in os.scandir(root):
            if not (e.is_dir() and e.name.isdigit()):
                continue
            try:
                job = json.load(open(os.path.join(e.path, 'JOB.json'), encoding='utf-8'))
            except (OSError, ValueError):
                continue
            who = shard_sender(job.get('args') if isinstance(job.get('args'), list) else [])
            for f in glob.glob(os.path.join(e.path, '*', 'files', 'multistart_*.json')):
                try:
                    ft = os.path.getmtime(f)                 # the 24 h window belongs to each result, not its run directory
                    if now - ft > EMPTY_WINDOW_S:
                        continue
                    d = json.load(open(f, encoding='utf-8'))
                except (OSError, ValueError):
                    continue
                skipped = d.get('skipped_starts') or {}
                for rows in (d.get('arms') or {}).values():
                    n[who] += 1
                    rows = [r for r in rows or [] if isinstance(r, dict)]
                    seen[who].append((ft, any('final' in r for r in rows)))
                    if not any('final' in r for r in rows):
                        empty[who] += 1
                        err = next((str(r.get('error')) for r in rows if r.get('error')), None)
                        why[who][(err or ('skipped: %s' % next(iter(skipped.values()))) if (err or skipped)
                                  else 'no rows')[:90]] += 1
        # SHARDS-RECOVERED (engine 11-27, measured 9:5x PM local): forward's 64 empty shards were all 1:28-2:33 PM local,
        # before FILL-STAMP landed, and the 70 after them all had a final - yet the 24 h window held the meter RED 17 h more
        # and LEAD-HOLD kept handing a fixed fault back. A sender whose newest EMPTY_MIN_N+ shards since its last empty all
        # have a final is recovered: named, not judged.
        recovered = {}
        for k, rows_ in seen.items():
            bad_t = [t for t, ok in rows_ if not ok]
            if bad_t:
                since = [ok for t, ok in rows_ if t > max(bad_t)]
                if len(since) >= EMPTY_MIN_N and all(since):
                    recovered[k] = (len(since), max(bad_t))
        judged = {k: empty[k] / float(n[k]) for k in n if n[k] >= EMPTY_MIN_N and k not in recovered}
        worst = max(judged, key=judged.get) if judged else None
        share = judged.get(worst, 0.0) if worst else 0.0
        st = RED if share > EMPTY_RED else AMBER if share > EMPTY_AMBER else GREEN
        parts = ', '.join('%s %d/%d' % (k, empty[k], n[k])
                          + (' (recovered: %d clean since %s)' % (recovered[k][0], time.strftime('%H:%MZ', time.gmtime(recovered[k][1])))
                             if k in recovered else '') for k in sorted(n))
        top = why[worst].most_common(1)[0][0] if worst and why[worst] else ''
        return [meter('empty_shards', round(100 * share, 1), '<= %d %% of a sender\'s shards' % round(100 * EMPTY_AMBER), st,
                      ('arm shards with no final in 24 h: %s' % (parts or 'none ran'))
                      + (('; worst %s, mostly: %s' % (worst, top)) if st != GREEN and top else ''),
                      'studies/out/fleet/<run>/<shard>/files/multistart_*.json', by_sender={k: [empty[k], n[k]] for k in n})]
    except Exception as e:                                          # noqa: BLE001
        return [blind('empty_shards', 'studies/out/fleet', e)]


def m_research(now, path=None):
    try:
        with open(path or LOOP2_LOG, 'rb') as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 600000))
            lines = f.read().decode('utf-8', 'replace').splitlines()
        got, held = [], []
        def recent(stamp):
            t = _ts(stamp)
            return t is not None and 0 <= now - t <= 2 * 3600   # a future clock is not a fresh tick
        for ln in lines:
            m = POSTING_RE.match(ln)
            if m and recent(m.group(1)):
                got.append((m.group(1), int(m.group(2)), int(m.group(3))))
                h = HELD_RE.search(ln)
                held.append((int(h.group(1)), int(h.group(2)), int(h.group(3))) if h else None)
        src = 'loop2.log "N of M research cards queued"'
        if not got:
            # RESEARCH-HELD (engine 12-01): LAYERS-OFF-RESEARCH (fdbb8ab0) posts no research card while LAYERS_OFF.json
            # holds the layers, and the tick says so in its own line each pass - a tick that runs, held on purpose
            held_at = [m.group(1) for m in (HELD_LINE_RE.match(ln) for ln in lines)
                       if m and recent(m.group(1))]
            if held_at:
                return [meter('research_posting', 0, 'cards posted each tick', GREEN,
                              'held: LAYERS_OFF.json holds the research rounds (LAYERS-OFF-RESEARCH fdbb8ab0); the tick runs '
                              '(newest %s)' % held_at[-1], src)]
            return [meter('research_posting', None, 'cards posted each tick', AMBER,
                          'no research posting line in 2 h: the loop tick may be down', src)]
        last = got[-POSTING_TICKS:]
        dry = len(last) == POSTING_TICKS and all(n == 0 and m > 0 for _t, n, m in last)
        t, n, m = got[-1]
        hl = held[-POSTING_TICKS:]
        full = dry and all(x is not None and x[0] >= m_ for x, (_t, _n, m_) in zip(hl, last))
        if full:
            why = ('the last %d ticks minted %s research cards, all held at a full class: the phone class is at %d/%d open '
                   'cards because the phones are not taking them (see phone_seats)'
                   % (POSTING_TICKS, '/'.join(str(x[2]) for x in last), hl[-1][1], hl[-1][2]))
        elif dry:
            why = ('the last %d ticks minted %s research cards and posted 0 (newest %s): an id collision or a gate refusal'
                   % (POSTING_TICKS, '/'.join(str(x[2]) for x in last), t))
        else:
            why = 'posted %d of %d at %s' % (n, m, t)
        return [meter('research_posting', n, '> 0 of the cards minted', AMBER if full else RED if dry else GREEN, why, src)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('research_posting', 'loop2.log', e)]


# PHONE-JUDGE (FLEET-DEPTH step 2, engine 11-22; forge's grill Q4/Q8): the phones judge layers in pairs and one card in ten
# carries a planted fault. Agreement is not evidence (one model family); ACCURACY on the plants is. loop_v2's
# read_pj_answers keeps st['pj_meter']: answers, the share that gave a call (call_share; a card fixed once and then answered counts as a call, forge 82911), plants answered and caught.
PJ_MIN_PLANTS = 10          # under this many answered plants the accuracy is not read
PJ_RED_ACC = 0.5            # phones that catch under half the plants are calling, not judging
PJ_AMBER_ACC = 0.7
PJ_RED_J = 0.3             # PJ-YOUDEN: Youden J under this is a judge no better than guessing much
PJ_AMBER_J = 0.5
PJ_MIN_CALL_SHARE = 0.7     # under this share of answers with a call, the cards are the bug (grill Q7)


SHARD_LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'gpu_coin_loop_rsi.log')
SHARD_RX = re.compile(r'^shard \S+ on the card in ([\d.]+) s \(card busy (?:([\d.]+) s|\?: (.*))\)\s*$')
SHARD_MIN = 8               # SHARD-METER-HEALTH: fewer shard lines than this read nothing
SHARD_RED_DEAD = 0.10       # over this share of shards with a dead NVML meter is RED


def shard_health(lines):
    """(shards read, dead-meter share, median busy/wall) from the newest shard lines (pure)"""
    got = [m for m in (SHARD_RX.match(str(ln).strip()) for ln in lines) if m]
    if not got:
        return 0, None, None
    dead = sum(1 for m in got if m.group(2) is None)
    live = sorted(float(m.group(2)) / float(m.group(1)) for m in got if m.group(2) is not None and float(m.group(1)) > 0)
    return len(got), dead / float(len(got)), (live[len(live) // 2] if live else None)


def m_shard_meter(path=None, tail=40):
    """SHARD-METER-HEALTH (engine 11-23, IMPROVE_QUEUE): the GPU pacer rests by the card's own NVML busy seconds; a
    serve-run whose meter failed its start rests by the old, longer rule. Found by hand 11-23: 8 of 12 shards ran with a
    dead meter (~71 s against ~62-65 s) until METER-RETRY. This reads the newest shard lines' 'card busy' suffix."""
    src = 'gpu_coin_loop_rsi.log shard lines (SHARD-BUSY)'
    try:
        with open(path or SHARD_LOG, 'rb') as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 400000))
            lines = [ln for ln in f.read().decode('utf-8', 'replace').splitlines() if ln.startswith('shard ')][-tail:]
        n, dead, ratio = shard_health(lines)
        if n < SHARD_MIN or dead is None:
            return [meter('shard_meter', n, '>= %d shard lines' % SHARD_MIN, GREEN,
                          '%d shard lines carry the card busy reading: too few to read' % n, src)]
        state = RED if dead > SHARD_RED_DEAD else AMBER if dead > 0 else GREEN
        why = '%d of the last %d shards ran with a dead NVML meter (%.0f %%)%s' % (
            round(dead * n), n, 100 * dead, '; card busy %.0f %% of the shard wall' % (100 * ratio) if ratio is not None else '')
        return [meter('shard_meter', round(dead, 3), '0 shards with a dead meter', state, why, src)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('shard_meter', 'gpu_coin_loop_rsi.log', e)]


def m_phone_judge(now, path=None):
    src = 'loop2 state.json pj_meter (read_pj_answers)'
    try:
        st = json.load(open(path or os.path.join(HOME, 'engine_loop', 'loop2', 'state.json'), encoding='utf-8'))
        pm = st.get('pj_meter') or {}
        ans, pa, pc = int(pm.get('answered') or 0), int(pm.get('plants_answered') or 0), int(pm.get('plants_caught') or 0)
        share = pm.get('call_share', pm.get('no_fix_share'))   # the field's true name (forge 82911); the old name in older state
        if pa < PJ_MIN_PLANTS:
            why = '%d phone judge answers, %d of %d plants caught: too few plants to read accuracy (%d needed)' % (
                ans, pc, pa, PJ_MIN_PLANTS)
            return [meter('phone_judge', pa, '>= %d plants answered' % PJ_MIN_PLANTS, GREEN, why, src)]
        acc = pc / pa
        state = RED if acc < PJ_RED_ACC else AMBER if acc < PJ_AMBER_ACC else GREEN
        why = 'plants caught %d of %d (%.0f %%); %d answers, %s with a call; pairs %s agree / %s disagree' % (
            pc, pa, 100 * acc, ans, '-' if share is None else '%.0f %%' % (100 * share),
            pm.get('pairs_agree', '-'), pm.get('pairs_disagree', '-'))
        ca, cp = int(pm.get('clean_answered') or 0), int(pm.get('clean_passed') or 0)
        if ca >= PJ_MIN_PLANTS:
            # PJ-YOUDEN (engine 11-22): with known-clean controls answered, the judge is read on BOTH errors - a phone that
            # flags every card catches every plant and fails every clean control (J = TPR + TNR - 1, prevalence-free)
            j = acc + cp / float(ca) - 1.0
            state = RED if j < PJ_RED_J else AMBER if j < PJ_AMBER_J else GREEN
            why += '; clean controls passed %d of %d (%.0f %%): Youden J %.2f' % (cp, ca, 100.0 * cp / ca, j)
        if state == GREEN and share is not None and ans >= 20 and share < PJ_MIN_CALL_SHARE:
            state, why = AMBER, why + ': the phones cannot answer too many cards (a card bug, grill Q7)'
        return [meter('phone_judge', round(acc, 3), '>= %.0f %% of plants caught' % (100 * PJ_AMBER_ACC), state, why, src)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('phone_judge', 'loop2 state.json', e)]


# BROADCAST (engine 11-22 18:2xZ, the admin found it: "our youtube broadcast went down 3 days ago and never got resumed
# while the phone is working and alive"): the S23 reported 'streaming 18h25m', the hub's door spooled every segment and
# YouTube answered 202 to every upload - and the channel was NOT LIVE, because the phone's frame stamps bunched and the
# remux cut one 3-minute segment every 3 minutes. Every inside number was green; only the outside view can say. This
# asks YouTube itself (tools/yt_live_check.py, 100 quota units a call, so cached BROADCAST_TTL_S).
BROADCAST_CACHE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'yt_live.json')
BROADCAST_TTL_S = 15 * 60
AGENT_LIST = os.path.join(HOME, 'B4L_CommandCenter', 'agent_ctl_list.json')


def phone_streaming(path=None):
    """the phones whose own line says they are streaming (agent_ctl's list), [] when none or unreadable"""
    try:
        doc = load_object(path or AGENT_LIST).get('doc')
        agents = doc.get('agents') if isinstance(doc, dict) else None
        return [a.get('name') for a in (agents if isinstance(agents, list) else []) if isinstance(a, dict)
                and str(a.get('name') or '').startswith('phone') and 'streaming' in str(a.get('last') or '')]
    except (OSError, ValueError):
        return []


def m_broadcast(now, cache=None, check=None, streaming=None):
    try:
        p = cache or BROADCAST_CACHE
        rec = {}
        try:
            rec = json.load(open(p, encoding='utf-8'))
        except (OSError, ValueError):
            pass
        if not rec or now - float(rec.get('t') or 0) > BROADCAST_TTL_S:
            if check is None:
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
                import yt_live_check as Y
                check = Y.check
            state, detail = check()
            rec = {'t': now, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)), 'state': state, 'detail': detail}
            try:
                with open(p + '.tmp', 'w', encoding='utf-8') as f:
                    json.dump(rec, f)
                _safe_replace(p + '.tmp', p)
            except OSError:
                pass
        on = phone_streaming() if streaming is None else streaming
        st = rec.get('state')
        if st == 'LIVE':
            state, why = GREEN, 'YouTube shows the channel LIVE (%s)' % rec.get('at')
        elif st == 'NOT LIVE' and on:
            state, why = RED, ('%s streams but YouTube shows no live broadcast (%s): the inside reads green, the outside '
                               'does not' % (', '.join(on), rec.get('at')))
        elif st == 'NOT LIVE':
            state, why = AMBER, 'no phone streams and the channel is not live (%s)' % rec.get('at')
        else:
            state, why = AMBER, 'the live check could not answer: %s' % str(rec.get('detail') or '')[:90]
        return [meter('broadcast', st, 'LIVE', state, why, 'YouTube Data API search (tools/yt_live_check.py), cached 15 min')]
    except Exception as e:                                          # noqa: BLE001
        return [blind('broadcast', 'yt_live_check', e)]


# IDLE-RAM-HOLDERS (engine 11-22 21:2xZ; the admin: "maybe the old app command center draining the machine in the
# background"): measured, the Alienware Command Center's performance agent held 2.9 GB and OCControl 0.5 GB, and engine's
# own Gradle + Kotlin build daemons 1.8 GB after the day's app builds - none of it work, and ram_free named only the two
# biggest processes. Build daemons are engine's to stop (gradlew --stop; Kotlin's idle limit since app 2ca44f6); a
# vendor agent is the admin's machine, said and never touched.
BUILD_DAEMON_RE = re.compile(r'GradleDaemon|KotlinCompileDaemon|kotlin-daemon|org\.jetbrains\.kotlin\.daemon', re.I)
VENDOR_AGENTS = ('AWPerformance.SCSubAgent.exe', 'OCControl.Service.exe', 'AWCC.exe', 'SupportAssistAgent.exe')
IDLE_DAEMON_AMBER_MB = 1000
# DAEMON-AGE (engine 11-28 5:0x PM local): the meter named a Gradle and a Kotlin daemon started 3 and 5 min before as idle
# - an app build in progress; the hold offered 'gradlew --stop' as work. A build daemon younger than this is a build.
IDLE_DAEMON_MIN_AGE_S = 1800


def idle_holders(procs):
    """{'build': MB, 'vendor': MB, 'names': [..]} from [(name, cmdline, rss MB[, age s])] (pure): a build daemon younger
    than IDLE_DAEMON_MIN_AGE_S, or whose age is unknown, is a possible running build, never proven idle"""
    out = {'build': 0, 'vendor': 0, 'names': []}
    for row in procs:
        name, cmd, mb = row[0], row[1], row[2]
        age = row[3] if len(row) > 3 else None
        if str(name).lower() == 'java.exe' and BUILD_DAEMON_RE.search(str(cmd or '')):
            if age is None or age < IDLE_DAEMON_MIN_AGE_S:   # unknown age can be a young running build, never proven idle
                continue
            out['build'] += int(mb)
            out['names'].append('%s %d MB' % ('Kotlin daemon' if 'kotlin' in str(cmd).lower() else 'Gradle daemon', mb))
        elif str(name) in VENDOR_AGENTS:
            out['vendor'] += int(mb)
            out['names'].append('%s %d MB' % (name, mb))
    return out


def m_idle_ram():
    try:
        import psutil
        procs = []
        now_s = time.time()
        for p in psutil.process_iter(['name', 'cmdline', 'memory_info', 'create_time']):
            try:
                ct = p.info.get('create_time')
                procs.append((p.info.get('name') or '', ' '.join(p.info.get('cmdline') or []),
                              (p.info['memory_info'].rss if p.info.get('memory_info') else 0) / 2.0 ** 20,
                              (now_s - ct) if ct else None))
            except Exception:                                       # noqa: BLE001 - a process that left
                continue
        h = idle_holders(procs)
        st = AMBER if h['build'] > IDLE_DAEMON_AMBER_MB else GREEN
        why = 'build daemons %d MB (engine: gradlew --stop), vendor agents %d MB (the admin\'s machine)%s' % (
            h['build'], h['vendor'], ': ' + ', '.join(h['names'][:4]) if h['names'] else '')
        return [meter('idle_ram', h['build'] + h['vendor'], 'build daemons <= %d MB' % IDLE_DAEMON_AMBER_MB, st, why,
                      'psutil')]
    except Exception as e:                                          # noqa: BLE001
        return [blind('idle_ram', 'psutil', e)]


def ram_hogs(procs_iter=None):
    """Format top 3 process families by resident memory (rss) and the single biggest process:
    'claude x3 3.3 GB, python x56 2.6 GB, chrome x19 2.3 GB | biggest: claude.exe 1.6 GB'
    RAM-TRUTH (engine 11-27, row t_26112710012354cf20): ranks by resident memory (rss/working set),
    not commit/private, grouped by process family."""
    import collections
    families = collections.defaultdict(lambda: [0, 0.0])
    single_max = (None, 0.0)
    try:
        if procs_iter is None:
            import psutil
            procs_iter = psutil.process_iter(['name', 'memory_info'])
        for p in procs_iter:
            try:
                minfo = p.info.get('memory_info') if hasattr(p, 'info') and isinstance(p.info, dict) else (getattr(p, 'memory_info')() if hasattr(p, 'memory_info') else None)
                if not minfo:
                    continue
                rss = float(getattr(minfo, 'rss', 0.0) or 0.0)
                name = (p.info.get('name') if hasattr(p, 'info') and isinstance(p.info, dict) else (getattr(p, 'name')() if hasattr(p, 'name') else '?')) or '?'
            except Exception:
                continue
            base = name.lower()
            if base.endswith('.exe'):
                base = base[:-4]
            f = families[base]
            f[0] += 1
            f[1] += rss
            if rss > single_max[1]:
                single_max = (name, rss)
    except Exception:
        pass

    if not families:
        return ''

    top_fam = sorted(families.items(), key=lambda x: -x[1][1])[:3]
    fam_strs = ['%s x%d %.1f GB' % (k, v[0], v[1] / 2.0 ** 30) for k, v in top_fam]
    res = ', '.join(fam_strs)
    if single_max[0]:
        res += ' | biggest: %s %.1f GB' % (single_max[0], single_max[1] / 2.0 ** 30)
    return res


def m_ram(procs_iter=None):
    try:
        import ctypes

        class _M(ctypes.Structure):
            _fields_ = [('l', ctypes.c_ulong), ('load', ctypes.c_ulong), ('tot', ctypes.c_ulonglong),
                        ('av', ctypes.c_ulonglong), ('a', ctypes.c_ulonglong * 5)]
        m = _M()
        m.l = ctypes.sizeof(_M)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        free = m.av / 2.0 ** 30
        top = ram_hogs(procs_iter)
        return [meter('ram_free', round(free, 1), '>= %d GB' % RAM_AMBER_GB, RED if free < RAM_RED_GB else AMBER if free < RAM_AMBER_GB else GREEN,
                      '%.1f GB free; biggest: %s' % (free, top or '?'), 'GlobalMemoryStatusEx + psutil')]
    except Exception as e:                                          # noqa: BLE001
        return [blind('ram_free', 'GlobalMemoryStatusEx', e)]


# â”€â”€ PHASE 2, THE HANDS (engine 11-21): each red meter names its fix path; the safe ones act by themselves â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# PHONE-METER-W2 (atlas 12-01, row t_261201173429db7be5): the two by-design supply wordings (a deliberate dry pool,
# a written hold). IDLE-IS-RED (the admin 12-01) keeps the STATE RED; these words only say WHO owns the row - the lead
# refills supply, a helper attributes. test_vitals_phone_dry.py keeps the state; the plants below keep the clause.
BY_DESIGN_SUPPLY = re.compile(r'the LEADER refills it|every phone card source is held')
FIX_PATH = {   # what fixed this on 11-21, or where to look first - the knowledge a red carries with it
    'workflow_yield': 'read why that workflow\'s rows land nothing (its card, its lander); its owner pauses or fixes it, never the meter',
    'dm_ask_age': 'answer the ask the meter names with send_dm to its sender (an ask is open until engine sends that sender any DM); '
                  'python tools/dm_ask_age.py lists every open one (DM-ASK-AGE 12-04)',
    'seat_twice': 'agent_ctl list --json: the seat with twice true and its why_desktop (the laptop pid); the lead stops the copy it does '
                  'not keep with agent_ctl stop <name> --by <lead> - nothing stops it by itself (TWICE-METER 11-30)',
    'one_place': 'the job b4l_catalog (site_jobs_status.json): it runs tools/b4l_catalog.py --refresh --write every 30 min; '
                 'a stale checkout goes to its owner: remove it (tools/wt_links.py remove) or fast-forward it',
    'text_lander': 'AHEAD-CAP (11-24): the run-gate prefetch ate the pass budget; read the log for started ahead vs judged',
    'job_load': 'the jobs named in its words run longer than their interval: LOOP-TICK-COST, TEXT-GATE-COST (11-24)',
    'phone_judge': 'read loop2 state.json pj_rows: the Q1 lines of the missed plants (st pj_plants holds each key); phones that call without auditing need a sharper Q1, not more cards (forge grill t_2611221731302bbdc5)',
    'broadcast': 'walk the chain from the outside in: the box hls_remux.log (one upload every 2-6 s is healthy; one every '
                 '3 min means the phone\'s frame stamps bunched - ffprobe a stream_out segment for its duration and key '
                 'frames), the hub stream_door.log (spooled or code=), then the phone\'s own line (dropped segments)',
    'research_posting': 'read the tick lines after it in loop2.log: "N not posted (already on the board)" is an id '
                        'collision (the counter fell behind the board: loop_v2.rs_floor, RS-FLOOR 095033fd); "held at a full '
                        'class" is a cap; a gate refusal names its rule',
    'stage2_days': 'supply outruns stage 2: brake the layer cards by this meter (FUNNEL-BALANCE) and give the phones '
                   'cards something consumes; raise the card share of layer batches (CARD-MULTI-RUN, GPU-EVAL-PACE)',
    'gpu_duty': 'the card arm paces by NVML busy time (gpu_score_arm.paced, DUTY-NVML); under the cap with work waiting: '
                'a serve rests on host time, or the card turn waits on another user (gpu.owner)',
    'card_moves': 'a cold compile held by the RAM / quiet gate (gpu_score_arm.ram_wait, kernel_compile_cost.json), a card '
                  'turn held (gpu.owner), or the loop job down (forge_gpu_coin_loop)',
    'confirm_twin_share': 'confirms must send twins on demand (loop_v2 send_batch twins="demand"); an old batch: '
                          'tmp/twins_migrate.py',
    'kernel_cache': 'a kernel change landed; the next warm compiles (about 10 min at 2.2 GB since E2)',
    'trunk_moves': 'the confirms: their pace (card share, twins), their verdicts in loop2.log; nothing standing means the '
                   'screens feed no winner - read the funnel',
    'confirm_oldest': 'the oldest confirm waits for card time: its runs in the card queue (CONFIRM-FIRST)',
    'ships': 'the gate lanes (closed_lanes), the restart queue (daily_restart_queue.json) and autoship_state.json',
    'round': 'tools/round.py; a round that cannot end holds the feeds at room 0',
    'study_quality': 'the study writer prompt and the harvest check (STUDY-METHODS)',
    'phone_seats': 'no phone card open: the round (room 0) or the study supply (WRITERS_OPEN); cards open but not taken: '
                   'the app (phone_takeable vs loop_v2.is_phone_card); a why that says every source is HELD: LAYERS_OFF.json '
                   '(~/engine_loop/loop2) freezes the loop\'s research rounds, layer cards and screen/judge rows - the fix '
                   'there is a supply decision (forge 12-01), not a broken feeder; the dry why (IDLE-IS-RED, the admin '
                   '12-01: the study supply ran dry, the LEADER refills it) is nothing a helper fixes: the LM-AIM pass '
                   'found no judged question (lm_aim_status.json, judged_work 0) and no card waits, so the idle seats '
                   'are the decision (row t_261201062539309d8e) and the refill is the leader\'s; only a why naming cards '
                   'nobody takes, a status older than 30 min, or a silent/no-beat phone (the HONOR-DROPS path) calls a '
                   'feeder or phone fault; a seat count that never moves is the agent_ctl tombstone read (systems/agent-ctl.md)',
    'closed_lanes': 'a refused program needs its GPU port (CPU-OFF): its owner row',
    'run_gate': 'tools/b4l_run.py status: who holds the cpu/gpu slots and what waits; free RAM and CPU against the 3 GB / 90 % floor (the admin 12-01); a timeout names its agent',
    'master_reds': 'the job master_reds_nightly (tools/master_reds.py --run): one row per newly red file is filed for its '
                    'last committer; a RED here means a master red older than 24 h has no open row - the file is in '
                    'master_reds.json with the row it filed',
    'desktop_reading': 'tools/desktop_reading.py on the desktop (task "B4L Run Gate Reading", every 2 min) into '
                       '~/B4L/run_gate/machines/desktop.json, copied by desktop_node watch: the desktop task or that ssh '
                       'watch is down, or a spawn on it opened a visible console',
    'loop_errors': 'the loop named in the line: read its runs.jsonl tail; a loop that runs old code is restarted between runs '
                   '(its harness must load the fix); a model that fails every run leaves its chain',
    'stray_windows': 'the spawn named in the line (its command <- its parent): start it with a hidden console '
                     '(CREATE_NO_WINDOW, never DETACHED_PROCESS) or through tools/b4l_run.py (RUN-GATE)',
    'hlev_swap': "the bot (her restart drop-in loads the models file); engine's hlev_renew hands off the newest",
    'ship_stall': "autoship's step for the named tag (autoship_step.log): the bot's report, the DM cursor, the sweep copy's age; then the bot",
    'empty_shards': "the sender named in the line: its runs cannot give a verdict (a start past the candle day, a month "
                    "floor, a refused setting); fix the sender, never the reader",
    'bridges': 'the producer job of the stale file: its last result in site_jobs_status.json',
    'ram_free': 'the biggest grower (a leak: Dell AWPerformance on 11-21); ram_deal for Chrome',
    'vultr_health': 'tools/vultr_health.py --write on the laptop (its job is forge_vultr_health); a census that cannot reach '
                    'the server: check the ssh key and the link (the census writes its own error into the feed); a foreign '
                    'hog: name it on the row for the bot agent - NEVER stop a process on that server, the live bot runs there',
}


def act(r, dry=True, run=None, now=None):
    """the safe automatic fixes; -> [line]. Only actions whose undo is trivial and whose trigger is measured:
    PHONES-STARVED: every phone seat waits, no phone card is open and engine's feed has no room in an open round - the
    round cannot feed them (round 22 on 11-21, opened by hand twice) - so the next round opens, with the reading as why."""
    run = run or (lambda argv: subprocess.run(argv, capture_output=True, text=True, timeout=120, cwd=ROOT, **NOWIN))
    by = {m['name']: m for m in r.get('meters') or []}
    out = []
    ps, rd = by.get('phone_seats') or {}, by.get('round') or {}
    pf, rf = ps.get('facts') or {}, rd.get('facts') or {}
    if (ps.get('state') == RED and pf.get('total') and int(pf.get('busy') or 0) == 0 and int(pf.get('open_phone') or 0) == 0
            and rf.get('round_state') == 'open' and int(rf.get('room') or 0) == 0):
        why = ('VITALS-HANDS %s: 0 of %d phone seats at work, no phone card open, engine room 0 in round %s - the round '
               'could not feed them' % (r.get('at'), int(pf['total']), rf.get('round')))
        if dry:
            out.append('WOULD OPEN the next round (%s)' % why)
        else:
            res = run([sys.executable, '-X', 'utf8', '-B', os.path.join(HERE, 'round.py'), 'next', '--why', why])
            out.append('OPENED the next round: %s' % ((getattr(res, 'stdout', '') or '').strip().splitlines() or ['?'])[-1][:160])
    return out


def persistent_reds(history, n=2):
    """the meter names RED in each of the last n recorded readings (a red that holds, not a blink)"""
    last = [set(h.get('red') or []) for h in history[-n:]]
    return sorted(set.intersection(*last)) if len(last) == n else []


RED_ROW = re.compile(r'^\[D\d\] VITALS-RED (\w+):')


def close_green_rows(hist, hub, dry=True):
    """RED-ROW-LIFE (engine 11-23, measured): a VITALS-RED row closed only by hand, and the lander closed one on the first
    landing while its meter was still red (gpu_duty t_2611231703254fa7b5, 17:41Z), so the red lost its owner. A tracking
    row now closes HERE, when its meter read GREEN in the last two readings, with the readings as its evidence; the
    lander leaves such a row open (engine_autoland METER-ROWS). -> [line]"""
    last = [h for h in (hist or [])[-2:]]
    if len(last) < 2:
        return []
    states = [{m.get('name'): m.get('state') for m in h.get('meters') or []} for h in last]
    try:
        rows = []
        for st in ('todo', 'claimed', 'blocked'):
            rows += (hub.call('/api/v2/tasks?status=%s&lane=engine&limit=500' % st) or {}).get('tasks') or []
    except Exception as e:                                          # noqa: BLE001
        return ['ROWS: the board is not readable (%s); no row closed' % str(e)[:80]]
    out = []
    for t in rows:
        m = RED_ROW.match(str(t.get('title') or ''))
        if not m or not all(s.get(m.group(1)) == GREEN for s in states):
            continue
        line = 'vitals %s GREEN in the readings of %s and %s: the meter this row tracks is healthy' % (
            m.group(1), last[0].get('at'), last[1].get('at'))
        if dry:
            out.append('WOULD CLOSE %s (%s)' % (t.get('id'), line))
            continue
        try:
            hub.call('/api/v2/tasks/%s/update' % t.get('id'), {'status': 'done', 'note': line,
                                                                 'evidence': [{'type': 'run', 'ref': 'vitals %s' % last[1].get('at'),
                                                                               'note': line}]})
            out.append('CLOSED %s (%s)' % (t.get('id'), line))
        except Exception as e:                                      # noqa: BLE001
            out.append('ROW %s not closed (%s)' % (t.get('id'), str(e)[:80]))
    return out


def file_rows(names, r, hub, dry=True, snapshot=None):
    """one tracking row per persistent red, never twice while one is open (titled 'VITALS-RED <name>'); -> [line]"""
    out = []
    try:
        rows = []
        rows += (hub.call('/api/v2/tasks?status=todo&lane=engine&limit=500') or {}).get('tasks') or []
        rows += (hub.call('/api/v2/tasks?status=claimed&lane=engine&limit=500') or {}).get('tasks') or []
        # VITALS-DEDUP (engine 11-22 00:1xZ, measured): a row set BLOCKED on its machine event (ships: the DOGE restart)
        # is still the red's row; counting only todo and claimed, the hands filed the same two reds again at 00:02Z
        rows += (hub.call('/api/v2/tasks?status=blocked&lane=engine&limit=500') or {}).get('tasks') or []
        open_titles = {str(t.get('title') or '') for t in rows}
    except Exception as e:                                          # noqa: BLE001 - no board: no row this time, said
        return ['ROWS: the board is not readable (%s); no tracking row this time' % str(e)[:80]]
    # VITALS-HANDED-DEDUP (engine 12:2xZ, measured: vitals filed t_2611241154519315ea for phone_seats at 11:54Z while
    # engine_helper's t_261124032541a585e8 held that red since 10:31Z): a red an open row of another agent holds is
    # not filed again; lead_hold.handed_reds reads the same rows (imported here: lead_hold does not import vitals at load)
    try:
        import lead_hold as _LH
        handed = _LH.handed_reds_all(rows, snapshot=snapshot)   # VITALS-HANDED-ANY-LANE: a helper's row in its own lane
    except Exception as e:                                          # noqa: BLE001 - no reader: the title rule alone, said
        handed = set()
        out.append('HANDED: the other agents rows could not be read (%s); only the title rule ran' % str(e)[:80])
    by = {m['name']: m for m in r.get('meters') or []}
    for name in names:
        title = '[D2] VITALS-RED %s: %s' % (name, str((by.get(name) or {}).get('why') or '')[:90])
        if any(t.startswith('[D2] VITALS-RED %s:' % name) for t in open_titles) or name in handed:
            continue
        if dry:
            out.append('WOULD FILE %s' % title)
            continue
        try:
            row = hub.call('/api/v2/tasks', {'title': title[:120], 'lane': 'engine', 'fleet': 'engine', 'kind': 'build',
                                             'difficulty': 2, 'goal_id': 'g_engine'})   # ROWS-GOAL: the roadmap places it
            rid = (row or {}).get('id') or ((row or {}).get('task') or {}).get('id')   # the board answers {'ok', 'task': {...}} (11-22: the fix-path note was never posted)
            if rid:
                m = by.get(name) or {}
                # PHONE-METER-W2: the by-design supply red says who owns it (the lead refills; a helper attributes).
                byd = (' BY-DESIGN SUPPLY (t_261201062539309d8e): this red names its own written hold or dry pool - the '
                       "LEADER refills supply (IDLE-IS-RED, the admin 12-01); the holder's job is attribution, not "
                       'rule_seats edits; close = the meter GREEN twice or the refill decision.'
                       if name == 'phone_seats' and BY_DESIGN_SUPPLY.search(str(m.get('why') or '')) else '')
                # VITALS-ROW-BRIEF (engine 11-22 12:3xZ, measured): the note was one line, so lead_queue's BRIEFLESS named
                # every auto row 'nobody can take it'; the row now carries its reading, its source, its fix path and its end
                hub.call('/api/v2/tasks/%s/update' % rid, {'note': (
                    'VITALS %s: the meter %s has read RED in the last readings. Reading: %s (%s). Source: %s. Fix path: %s. '
                    'This row tracks the meter; the rows that do the work are named on it as they are filed. Close it when '
                    'the meter reads GREEN (tools/vitals.py; the job vitals reads hourly).'
                    % (r.get('at'), name, m.get('value'), str(m.get('why') or '')[:220], str(m.get('source') or m.get('src') or 'tools/vitals.py')[:160],
                       FIX_PATH.get(name, 'read the meter source'))) + byd})
            out.append('FILED %s %s' % (rid, title))
        except Exception as e:                                      # noqa: BLE001
            out.append('ROW for %s not filed (%s)' % (name, str(e)[:80]))
    return out


# VULTR-HEALTH (RUN-GATE D, forge 12-01, row t_26120121345703973a): the live bot runs on the Vultr server, so this meter
# and its reader only ever read: tools/vultr_health.py makes ONE ssh census every 10 min (proc, free, df, ps - nothing is
# written, no unit is touched, the bot's own process is identified by its cwd) into ~/B4L/run_gate/machines/vultr.json (the
# shape site's Suite machine page reads; site 12-01, DM 91636), and this meter decides from that file. RED on low RAM, a
# nearly full disk, a foreign hog (not the bot's own tree, over 1 GB RSS or 50% CPU, alive over a minute), a census that
# failed, or one older than 25 min (the 10-min reader stopped); AMBER on a soft crossing (disk 85-89%, RAM under 15%), a
# census 15-25 min old, or a process left behind on init.
VULTR_FEED = os.path.join(HOME, 'B4L', 'run_gate', 'machines', 'vultr.json')
VULTR_RAM_FLOOR_MB, VULTR_RAM_FLOOR_FRAC, VULTR_RAM_AMBER_FRAC = 500, 0.10, 0.15
VULTR_DISK_RED_PCT, VULTR_DISK_AMBER_PCT = 90, 85
VULTR_STALE_RED_MIN, VULTR_STALE_AMBER_MIN = 25, 15


def _num(v):
    """a feed number, or None: a junk field (a string, null, a list) is a blind number, never a crash in the reading"""
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _epoch_iso(s):
    """'2026-12-01T21:52:45Z' -> epoch seconds, or None (the machine file carries its time as that ISO string)"""
    try:
        return calendar.timegm(time.strptime(str(s).strip(), '%Y-%m-%dT%H:%M:%SZ'))
    except (TypeError, ValueError):
        return None


def m_vultr(now, path=None):
    """the Vultr server's health from the 10-min read-only census (never ssh from here, never touch the bot)"""
    path = VULTR_FEED if path is None else path
    src = 'tools/vultr_health.py (one read-only ssh census every 10 min) -> ~/B4L/run_gate/machines/vultr.json'
    try:
        d = load_object(path)                                   # SHAPE-TRUST: a feed holding [], 1 or null is unreadable
    except FileNotFoundError:
        return [meter('vultr_health', None, 'a census every 10 min', AMBER,
                      'no census of the Vultr server has been written yet: the 10-min reader has not run', src)]
    except (OSError, ValueError) as e:
        return [blind('vultr_health', src, e)]
    at = _epoch_iso(d.get('at'))
    age_min = max(0.0, (now - at) / 60.0) if at else None
    free_gb, total_gb = _num(d.get('ram_free_gb')), _num(d.get('ram_total_gb'))
    avail = free_gb * 1024.0 if free_gb is not None else None
    total = total_gb * 1024.0 if total_gb else None
    floor = max(VULTR_RAM_FLOOR_MB, VULTR_RAM_FLOOR_FRAC * total) if total else VULTR_RAM_FLOOR_MB
    pct = _num(d.get('disk_pct'))
    if pct is None:                                             # the page reads disk_pct; a file without it still has the GB
        free_disk, total_disk = _num(d.get('disk_free_gb')), _num(d.get('disk_total_gb'))
        if free_disk is not None and total_disk:
            pct = round(100.0 * (1.0 - free_disk / total_disk), 0)
    hogs = [h for h in (d.get('hogs') or []) if isinstance(h, dict)]
    orphans = [o for o in (d.get('orphans') or []) if isinstance(o, dict)]
    reds, ambers = [], []
    if d.get('ok') is False:
        reds.append('the census could not read the server (%s)%s'
                    % (str(d.get('error') or 'no reason given')[:120],
                       '; the numbers here are from %s' % d.get('last_ok_at') if d.get('last_ok_at') else ''))
    elif not d.get('ok'):
        ambers.append('the file is not a census (it says nothing about a reading)')
    if age_min is None:
        ambers.append('the census carries no time')
    elif age_min > VULTR_STALE_RED_MIN:
        reds.append('the newest census is %.0f min old: the 10-min reader has stopped' % age_min)
    elif age_min > VULTR_STALE_AMBER_MIN:
        ambers.append('the newest census is %.0f min old' % age_min)
    if avail is not None and total:
        if avail < floor:
            reds.append('only %d MB RAM available of %d MB (the floor is %d MB)'
                        % (avail, total, int(round(floor))))
        elif avail < VULTR_RAM_AMBER_FRAC * total:
            ambers.append('RAM available is %d MB of %d MB' % (avail, total))
    if pct is not None:
        if pct >= VULTR_DISK_RED_PCT:
            reds.append('the disk is %g%% full (%s GB free)' % (pct, d.get('disk_free_gb')))
        elif pct >= VULTR_DISK_AMBER_PCT:
            ambers.append('the disk is %g%% full' % pct)
    if hogs:
        reds.append('%d process(es) that are not the bot\'s hold over %d MB RAM or %d%% CPU: %s'
                    % (len(hogs), 1024, 50,
                       '; '.join('%s pid %s (%s MB, %s%% CPU)' % (h.get('name'), h.get('pid'), h.get('mem_mb'),
                                                                  h.get('cpu_pct')) for h in hogs[:3])))
    heavy = [h for h in (d.get('infra_heavy') or []) if isinstance(h, dict)]
    if heavy:                                                   # our own service (the CC hub: site's lane), never a foreign hog
        ambers.append('%d of our own service(s) over %d MB RAM or %d%% CPU past 30 min: %s'
                      % (len(heavy), 1024, 50, '; '.join('%s pid %s (%s, %s MB, %s%% CPU)' % (
                          h.get('name'), h.get('pid'), h.get('unit'), h.get('mem_mb'), h.get('cpu_pct')) for h in heavy[:3])))
    hot = [h for h in (d.get('hot_once') or []) if isinstance(h, dict)]
    if hot:                                                     # hot over the census's window once: a hog if the next read agrees
        ambers.append('%d process(es) hot over the last read only (RED if the next census agrees): %s'
                      % (len(hot), '; '.join('%s pid %s (%s%% of a core now, %s%% over its life)' % (
                          h.get('name'), h.get('pid'), h.get('cpu_now'), h.get('cpu_pct')) for h in hot[:3])))
    if orphans:
        ambers.append('%d process(es) left behind on init: %s'
                      % (len(orphans), '; '.join('%s pid %s' % (o.get('name'), o.get('pid')) for o in orphans[:3])))
    state = RED if reds else (AMBER if ambers else GREEN)
    have = ('RAM %s of %s GB, disk %s%%, %d hog(s)'
            % (round(free_gb, 1) if free_gb is not None else '?', round(total_gb, 1) if total_gb else '?',
               ('%g' % pct) if pct is not None else '?', len(hogs)))
    bot_s = ''
    secs = _num(d.get('bot_uptime_s'))
    if secs:
        secs = int(secs)
        bot_s = '; the bot pid %s up %dd %02d:%02d:%02d' % (d.get('bot_pid'), secs // 86400, secs % 86400 // 3600,
                                                            secs % 3600 // 60, secs % 60)
    why = ['the Vultr server: ' + have + bot_s]
    why += reds or ambers or ['nothing over its floor']
    return [meter('vultr_health', have, 'disk under %d%%, RAM over the floor, 0 foreign hogs' % VULTR_DISK_RED_PCT,
                  state, '; '.join(why)[:400], src,
                  ram_avail_mb=avail, ram_total_mb=total, disk_pct=pct,
                  disk_avail_gb=d.get('disk_free_gb'), hogs=[h.get('pid') for h in hogs],
                  bot_pid=d.get('bot_pid'), bot_uptime_s=d.get('bot_uptime_s'),
                  census_age_min=round(age_min, 1) if age_min is not None else None,
                  cpu_pct=d.get('cpu_pct'))]


# WORKFLOW-YIELD (engine 12-05, row t_261205081911455134; FLEET-AIM step 6): what each row generator LANDED per row it made
# in 7 days. 954 of the newest 1000 rows on 12-05 were RSI audit cards, and no reading said what any generator landed.
WF_DAYS, WF_MIN_ROWS = 7, 20
WF_TAG = re.compile(r'^\s*(?:\[[^\]]*\]\s*)*([A-Z]{2}[A-Z0-9]*(?:-[A-Z0-9]+)*)(?![A-Za-z0-9])')


def workflow_key(row):
    """a row's generator: its title's tag after the [Dn] marks, and who created it"""
    m = WF_TAG.match(str(row.get('title') or ''))
    return '%s/%s' % (m.group(1) if m else 'untagged', row.get('created_by') or '?')


WF_AUDIT_KEY = 'RSI-CARD/engine'   # the phone audit cards judge_audit_cards turns into fix rows are filed so


def audit_fed(landed, path=None):
    """{audit card id: money} for the cards whose finding is in a fix row that landed (judge_audit_cards' 'fixrows'); {}
    when that record cannot be read"""
    try:
        if path is None:
            import judge_audit_cards
            path = judge_audit_cards.STATE
        rows = load_object(path).get('fixrows') or {}
    except Exception:                                               # noqa: BLE001 - no record: no card is credited
        return {}
    got = {}
    for rid, r in rows.items():
        if rid in landed:
            for f in (r or {}).get('finds') or []:
                got[f[0]] = got.get(f[0], False) or landed[rid]
    return got


def workflow_yield(rows, landed, now, days=WF_DAYS, fed=None):
    """pure: {workflow: {rows, done, landed_shas, money_shas, per_100}} over the rows MADE in the last `days`. `landed` is
    {row id on origin/master: its landing touched the money path}; a landed part counts for its parent too, and `fed`
    (audit_fed) credits the cards a landed fix row came from."""
    credit = dict(landed)
    held = {r.get('id') for r in rows}
    left = {}                                  # fed cards no longer in the board copy: only their id is known
    for cid, paid in (fed or {}).items():
        if cid in held:
            credit[cid] = credit.get(cid, False) or paid
        else:
            left[cid] = paid
    for r in rows:
        if r.get('parent') and r.get('id') in landed:
            credit[r['parent']] = credit.get(r['parent'], False) or landed[r['id']]
    out = {}
    for r in rows:
        made = _ts(r.get('created_at'))
        if made is None or made < now - days * 86400:
            continue
        w = out.setdefault(workflow_key(r), {'rows': 0, 'done': 0, 'landed_shas': 0, 'money_shas': 0})
        w['rows'] += 1
        w['done'] += r.get('status') == 'done'
        if r.get('id') in credit:
            w['landed_shas'] += 1
            w['money_shas'] += bool(credit[r['id']])
    for cid, paid in left.items():
        m = re.match(r't_(\d{12})', str(cid))             # a row id starts with when it was made
        try:
            made = _ts(time.strftime('%Y-%m-%dT%H:%M:%S', time.strptime(m.group(1), '%y%m%d%H%M%S'))) if m else None
        except ValueError:                                 # a test/opaque id with twelve digits is not necessarily a date
            made = None
        if WF_AUDIT_KEY in out and made is not None and made >= now - days * 86400:
            out[WF_AUDIT_KEY]['landed_shas'] += 1
            out[WF_AUDIT_KEY]['money_shas'] += bool(paid)
    for w in out.values():
        w['per_100'] = round(100.0 * w['landed_shas'] / w['rows'], 1)
    return out


def landed_rows(rows, root=ROOT, days=WF_DAYS, money=None):
    """{row id: its landing touched the money path} of the rows landed on origin/master: a commit subject naming the row,
    the lander's 'landed ...' commit evidence on the row, or the site lander's ('site_land merged ...', a landing in the
    site's own repo, never the money path). Raises when git cannot be read."""
    if money is None:
        import judge_audit_cards
        money = judge_audit_cards.TRADE_SOURCES                   # TRADE-CARDS' list of the money path

    def git(*args, paths=()):
        r = subprocess.run(['git', '-C', root, 'log', 'origin/master', '--since=%d days ago' % (days + 1)] + list(args)
                           + (['--'] + list(paths) if paths else []), capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=120, **NOWIN)
        if r.returncode:
            raise OSError('git log: %s' % r.stderr.strip()[:80])
        return r.stdout.split('\n')
    commits = dict(ln.split('\t', 1) for ln in git('--format=%H%x09%s') if '\t' in ln)
    # the second read is the landing merges: what each brought onto master, against its first parent
    touched = set(git('--format=%H', paths=money)) | set(git('--first-parent', '-m', '--format=%H', paths=money))
    got = {}
    for sha, subject in commits.items():
        for rid in re.findall(r't_[0-9a-f]{16,}', subject):
            got[rid] = got.get(rid, False) or sha in touched
    for r in rows:
        for e in r.get('evidence') or []:
            if not (isinstance(e, dict) and e.get('type') == 'commit'):
                continue
            note = str(e.get('note') or '')
            if note.startswith('site_land merged '):
                got.setdefault(r['id'], False)               # the site repo is never this money path, even with an empty ref
            elif note.startswith('landed ') and str(e.get('ref')) in commits:
                got[r['id']] = got.get(r['id'], False) or str(e.get('ref')) in touched
    return got


def m_workflow_yield(now, rows=None, landed=None, prev=None, history=None, fed=None):
    """WORKFLOW-YIELD: AMBER when a workflow made WF_MIN_ROWS rows in 7 days and landed none; RED once it has read so for
    7 days running, so the red's row asks the generator's owner to pause it. This meter never pauses anything."""
    src = 'board_snapshot (every lane, with the card tally) + git log origin/master + judge_audit_cards fix rows'
    try:
        if rows is None:
            import board_snapshot
            rows = board_snapshot.rows(lane=None, max_age_s=3600, tally=True, fallback=lambda: None)
            if not rows:
                raise ValueError('no board snapshot younger than 1 h')
            landed = landed_rows(rows)
            fed = audit_fed(landed)
        if prev is None:                      # when each workflow was first read at zero: the newest recorded reading's
            try:
                with open(history or HISTORY, encoding='utf-8') as f:
                    tail = f.read().splitlines()[-48:]
            except OSError:
                tail = []
            for ln in reversed(tail):
                try:
                    was = [m for m in json.loads(ln).get('meters') or [] if m.get('name') == 'workflow_yield']
                    prev = was[0]['facts']['zero']
                    break
                except (ValueError, KeyError, IndexError, TypeError, AttributeError):
                    continue                  # an older or unreadable reading: look further back
        wf = workflow_yield(rows, landed, now, fed=fed)
        big = [k for k, w in wf.items() if w['rows'] >= WF_MIN_ROWS]
        zero = sorted((k for k in big if not wf[k]['landed_shas']), key=lambda k: -wf[k]['rows'])
        stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))
        since = {k: (prev or {}).get(k) or stamp for k in zero}
        due = [k for k in zero if now - (_ts(since[k]) or now) >= WF_DAYS * 86400]
        named = ', '.join('%s %d rows (%d done)' % (k, wf[k]['rows'], wf[k]['done']) for k in zero)
        if due:
            why = '0 landed for %d days running - ask the owner to pause it (%s); all at 0: %s' % (
                WF_DAYS, ', '.join('%s: %s' % tuple(reversed(k.rsplit('/', 1))) for k in due), named)
        elif zero:
            why = '%d workflow(s) made %d+ rows in %d d and landed none: %s' % (len(zero), WF_MIN_ROWS, WF_DAYS, named)
        else:
            best = sorted(big, key=lambda k: -wf[k]['per_100'])[:3]
            why = 'every workflow with %d+ rows landed something; best per 100 rows: %s' % (WF_MIN_ROWS, ', '.join(
                '%s %g (%d of %d, money %d)' % (k, wf[k]['per_100'], wf[k]['landed_shas'], wf[k]['rows'], wf[k]['money_shas'])
                for k in best) or 'none that large')
        return [meter('workflow_yield', len(zero), '0 workflows with %d+ rows and 0 landed' % WF_MIN_ROWS,
                      RED if due else AMBER if zero else GREEN, why[:400], src, zero=since,
                      top={k: wf[k] for k in sorted(wf, key=lambda k: -wf[k]['rows'])[:12]})]
    except Exception as e:                                          # noqa: BLE001
        return [blind('workflow_yield', src, e)]


# RUNNER-LANE (RL6, row t_261207165955bfd382; plan engine/current/plan/runner-lane.md): the study queue
# (tools/study_queue.py) turns laptop CPU work into runner bursts, and the admin's 12-06 reason for it was waste and a
# drain: "healthy use (demand-driven bursts: the 12-06 drain got the old accounts suspended)". This meter is the lane's
# one read: the runner-minutes a day buys, shards ok/failed, the turnaround, live and idle slots, and the dispatch
# switch's own state. tools/runner_lane.py holds the numbers and the switch; this only decides the colour and the why.
RUNNER_LANE_STALE_MIN = 45.0     # the tick is a 120 s resident job (RL2): a queue fetched this long ago is a tick that is
                                 # not running - RED only when shards are owed (nobody is left to take them)
RUNNER_FAIL_RED = 0.5            # share of the window's shards that failed: half is a broken lane
RUNNER_FAIL_AMBER = 0.2
RUNNER_MIN_SHARDS = 5            # fewer shards in the window read nothing (a 4-shard test is not a failure rate)


def m_runner_lane(now, state=None, out_root=None, refs=None, show=None):
    """RL6: RED when the dispatch switch is latched on a drain, when shards are owed and the tick has not fetched the
    queue in RUNNER_LANE_STALE_MIN, or when half the window's shards failed; AMBER when the 24 h runner-minute budget is
    spent (by design: dispatch resumes as those minutes age out), when STUDY_ON is off by hand, when live slots idle with
    nothing owed, or when the failed share is over RUNNER_FAIL_AMBER; GREEN with the numbers when the lane is quiet and
    fresh. A number nobody stamps (queue wait, idle slot-minutes, tick and test-step CPU-minutes) is None and named in
    facts['unmeasured'] - never 0, which would read as measured health."""
    try:
        import runner_lane
        s = runner_lane.summarize(now, state=state, out_root=out_root, refs=refs, show=show)
    except Exception as e:                                          # noqa: BLE001 - a meter never takes the reading down
        return [blind('runner_lane', 'tools/runner_lane.py: the study queue state', e)]
    src = 'tools/runner_lane.py: %s + %s (tools/study_queue.py writes them)' % (
        state or runner_lane.STATE, out_root or runner_lane.OUT_ROOT)
    target = '<= %.0f runner-min/day, failed <= %.0f %%' % (runner_lane.RUNNER_MIN_DAY,
                                                            RUNNER_FAIL_AMBER * 100)
    facts = {'dispatch': s['dispatch'], 'job_min_day': round(s['minutes_today'], 1),
             'budget_min': runner_lane.RUNNER_MIN_DAY, 'ok24': s['ok24'], 'failed24': s['failed24'],
             'wait_p50_min': s['wait_p50_min'], 'wait_p95_min': s['wait_p95_min'],
             'turnaround_p50_min': s['turnaround_p50_min'], 'turnaround_p95_min': s['turnaround_p95_min'],
             'idle_slot_min': s['idle_slot_min'], 'tick_cpu_min': s['tick_cpu_min'],
             'test_step_cpu_min': s['test_step_cpu_min'], 'live_slots': s['live_slots'], 'live_idle': s['live_idle'],
             'runs': s['runs'], 'owed': s['owed'], 'study_on': s['on'] or '?',
             'beat_done': s['beat_done'], 'beat_failed': s['beat_failed'],
             'queue_seen_min': round(s['queue_seen_s'] / 60.0, 1) if s['queue_seen_s'] is not None else None,
             'unmeasured': '; '.join(s['unmeasured'])}
    value = '%.0f of %.0f min' % (s['minutes_today'], runner_lane.RUNNER_MIN_DAY)
    if s['queue_seen_s'] is None:
        return [meter('runner_lane', value, target, AMBER,
                      'no queue on this laptop: %s has no clone and no dispatch row, so nothing is read'
                      % (state or runner_lane.STATE), src, **facts)]
    if not s['dispatch']:
        why = str(s['dispatch_why'])
        if s['off'] and 'drain' in why.lower():
            return [meter('runner_lane', value, target, RED,
                          'dispatch OFF on a drain: %s - clear it with `python tools/runner_lane.py on` once the cause is fixed'
                          % why[:200], src, **facts)]
        return [meter('runner_lane', value, target, AMBER, 'dispatch off: %s (by design, not a fault)' % why[:200],
                      src, **facts)]
    age_min = s['queue_seen_s'] / 60.0
    if s['on'] != '0' and s['owed'] and age_min > RUNNER_LANE_STALE_MIN:
        return [meter('runner_lane', value, target, RED,
                      'the queue was last fetched %.0f min ago with %d shard(s) owed: the tick is not running'
                      % (age_min, s['owed']), src, **facts)]
    if s['on'] == '0':
        return [meter('runner_lane', value, target, AMBER,
                      'STUDY_ON=0: the queue is off by hand, %d shard(s) owed wait for it' % s['owed'], src, **facts)]
    n = s['ok24'] + s['failed24']
    if n >= RUNNER_MIN_SHARDS and s['failed24'] / float(n) >= RUNNER_FAIL_RED:
        return [meter('runner_lane', value, target, RED,
                      '%d of %d shard(s) failed in 24 h: the lane is broken, not slow' % (s['failed24'], n),
                      src, **facts)]
    if n >= RUNNER_MIN_SHARDS and s['failed24'] / float(n) >= RUNNER_FAIL_AMBER:
        return [meter('runner_lane', value, target, AMBER,
                      '%d of %d shard(s) failed in 24 h (%s)' % (s['failed24'], n,
                                                                 s['turnaround_why'] or 'see the shard exits'),
                      src, **facts)]
    if s['live_idle'] and not s['owed']:
        return [meter('runner_lane', value, target, AMBER,
                      '%d live slot(s) idle with nothing owed: runner-minutes are burning with no shard to run'
                      % s['live_idle'], src, **facts)]
    return [meter('runner_lane', value, target, GREEN,
                  '%.0f of %.0f runner-minutes in 24 h, %d shard(s) ok in 24 h, %d live slot(s), %d owed, dispatch on'
                  % (s['minutes_today'], runner_lane.RUNNER_MIN_DAY, s['ok24'], s['live_slots'], s['owed']),
                  src, **facts)]


_PART_NAMES = None


def part_names():
    """VITALS-ONLY-FAST (engine 12-07): {part function: (the meter names its source and the helpers it calls name, True when
    it hands gpu_duty its 'waiting' count)}, read once from this file. Measured 19:1xZ: '--only phone_seats,gpu_duty'
    (the job vitals_reds_live, every 300 s) took 240-330 s at up to 964 MB, because reading() ran all ~46 parts - m_fleet
    alone waits up to 150 s on agent_ctl list - and kept two meters. An over-wide map only runs more; a name it misses
    reads everything (parts_for), and a wanted meter absent after the short run re-reads everything (reading)."""
    global _PART_NAMES
    if _PART_NAMES is None:
        import ast
        with open(os.path.abspath(__file__), encoding='utf-8') as f:
            src = f.read()
        tree = ast.parse(src)
        funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        pat = re.compile(r"(?:meter|blind)\(\s*'([a-z0-9_]+)'")

        def names(fn, seen):
            if fn in seen or fn not in funcs:
                return set(), False
            seen.add(fn)
            seg = ast.get_source_segment(src, funcs[fn]) or ''
            out, wait = set(pat.findall(seg)), "('waiting'" in seg
            for c in ast.walk(funcs[fn]):
                if isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id in funcs:
                    n2, w2 = names(c.func.id, seen)
                    out |= n2
                    wait = wait or w2
            return out, wait
        _PART_NAMES = {f: names(f, set()) for f in funcs if f.startswith('m_')}
    return _PART_NAMES


def parts_for(only, part_fns):
    """VITALS-ONLY-FAST: the part functions that make the 'only' meters (gpu_duty adds the part that counts its waiting
    arms), or None = run every part (no 'only', or a name no part's source names)"""
    if not only:
        return None
    try:
        pn = part_names()
    except (OSError, SyntaxError, ValueError):
        return None
    want = set()
    for name in set(only) - {'gpu_duty'}:
        owners = [f for f in part_fns if name in pn.get(f, (set(), False))[0]]
        if not owners:
            return None
        want.update(owners)
    if 'gpu_duty' in only:
        want.update(f for f in part_fns if pn.get(f, (set(), False))[1])
    return want


# BLOCKED-ORPHANS (engine 12-10, row t_261210064319aba766; the admin 06:4xZ: "38 of the 78 blocked rows have no owner ... you
# letting errors accumulate and no one knows after a few hours if they need to be done or they will break the work"). Nothing
# measured it: the admin counted them by hand. A blocked row is a promise that someone unblocks it - with no owner nobody does,
# and with no word for a day nobody knows if it still matters. RED: a blocked row with no assignee (and no claim); AMBER: a
# blocked row with no update (a note or a status) in BLOCKED_QUIET_H; the first ids are named, oldest first.
BLOCKED_QUIET_H = 24.0
BLOCKED_NAMED = 8                  # ids a why names; the facts keep them all


def blocked_orphans(rows, now, quiet_h=BLOCKED_QUIET_H):
    """(orphans, quiet, blocked count) over the board's rows (pure): only status blocked is read; orphans have no assignee
    and no claim, quiet ones had no update in quiet_h hours - each a list of ids, oldest first"""
    blocked = [r for r in rows or [] if isinstance(r, dict) and str(r.get('status') or '') == 'blocked']
    def owner(r):
        claim = r.get('claim') if isinstance(r.get('claim'), dict) else {}
        return str(r.get('assignee') or claim.get('by') or '').strip()
    by_age = sorted(blocked, key=lambda r: str(r.get('updated_at') or r.get('created_at') or ''))
    orphans = [str(r.get('id')) for r in sorted(blocked, key=lambda r: str(r.get('created_at') or '')) if not owner(r)]
    quiet = [str(r.get('id')) for r in by_age
             if now - (_ts(r.get('updated_at') or r.get('created_at')) or now) >= quiet_h * 3600]
    return orphans, quiet, len(blocked)


def m_blocked_orphans(now, rows=None):
    """BLOCKED-ORPHANS: RED when a blocked row has no owner, AMBER when one had no word in BLOCKED_QUIET_H hours"""
    src = 'board_snapshot (blocked rows, every lane), else the hub list'
    try:
        if rows is None:
            import board_snapshot

            def hub_read():
                sys.path.insert(0, CC)
                import cc
                return cc.Hub('engine').all_tasks(status='blocked')
            rows = board_snapshot.rows(statuses=('blocked',), lane=None, max_age_s=3600, fallback=hub_read)
        orphans, quiet, n = blocked_orphans(rows, now)
        if orphans:
            state, why = RED, '%d of %d blocked rows have no owner (no assignee, no claim): %s' % (
                len(orphans), n, ', '.join(orphans[:BLOCKED_NAMED]))
        elif quiet:
            state, why = AMBER, '%d of %d blocked rows had no word in %d h, oldest first: %s' % (
                len(quiet), n, BLOCKED_QUIET_H, ', '.join(quiet[:BLOCKED_NAMED]))
        else:
            state, why = GREEN, 'all %d blocked rows have an owner and a word within %d h' % (n, BLOCKED_QUIET_H)
        return [meter('blocked_orphans', len(orphans), '0 blocked rows with no owner; a word on each within %d h'
                      % BLOCKED_QUIET_H, state, why[:400], src, orphans=orphans, quiet=quiet, blocked=n)]
    except Exception as e:                                          # noqa: BLE001
        return [blind('blocked_orphans', src, e)]


# RELEASE-SHARE (row t_261209012438c180af, RELEASE-1209): engine paused 24 side rows on the paid seats by hand because
# the routers refilled them every pass, and nobody could say from a reading how much of the paid fleet was on the release.
# While plans/release_focus.json is ACTIVE this meter is the share of the rows the PAID seats hold that carry the
# release's tag. AMBER under the focus's own floor (0.6), RED under half of it; no active focus (or none in the file) is
# GREEN with "no release focus" - an ended release is not a fault to fix. A board nobody holds rows on is AMBER and says
# so: the share of an empty set is not 0 %, it is unread.
RELEASE_PAID = ('gemini_paid', 'polaris', 'capella', 'antares')


def release_share_of(rows, focus, paid=RELEASE_PAID):
    """(share or None, rows of the release the paid seats hold, rows the paid seats hold) - pure, so a plant hands it a board"""
    if not focus:
        return None, 0, 0
    tag = str(focus.get('tag') or '')
    paid = {str(p) for p in paid or ()}
    held = []
    for r in rows or []:
        who = str(((r or {}).get('claim') or {}).get('by') or (r or {}).get('assignee') or '')
        if who in paid and str((r or {}).get('status') or '') in ('claimed', 'running'):
            held.append(r)
    if not tag:
        return None, 0, len(held)                         # an active focus without its tag is unread, never 100 % relevant
    n_rel = sum(1 for r in held if str((r or {}).get('title') or '').startswith(tag))
    return ((n_rel / float(len(held))) if held else None), n_rel, len(held)


def m_release_share(now=None, rows=None, focus=None, open_rows=None):
    """the release's share of the paid seats' work, from the board (or from the rows a plant hands it).

    `focus=None` reads the live plans/release_focus.json, `focus={}` says there is none, a dict is the file's own shape.
    `open_rows`: the board's open (todo) rows; the live read fetches them. FOCUS-EMPTY (engine 12-10): when none of them carries
    the tag and the paid seats hold none either, the focus is drained - it binds no seat (idle_route.focus_open), so the meter
    reads GREEN, never a RED that asks for rows that do not exist (01:02Z: RED 0.0 with 0 open '[REL ' rows)."""
    try:
        import idle_route as _IR
        f = _IR.release_focus() if focus is None else (focus or None)
    except Exception as e:                                  # noqa: BLE001
        return [blind('release_share', 'plans/release_focus.json', e)]
    src = 'plans/release_focus.json + the board (claimed, running rows of the paid seats)'
    if not f:
        return [meter('release_share', None, 'no release focus', GREEN,
                      'no active release focus: the paid seats take any row, so there is no share to hold them to', src)]
    if rows is None:
        try:
            import cc as _cc                               # the hub, imported here: a meter that cannot reach it is blind
            rows, hub = [], _cc.Hub('engine').call
            for st in ('claimed', 'running'):
                rows += (hub('/api/v2/tasks?status=%s&limit=500' % st) or {}).get('tasks') or []
            if open_rows is None:
                open_rows = (hub('/api/v2/tasks?status=todo&limit=2000') or {}).get('tasks') or []
        except Exception as e:                              # noqa: BLE001
            return [blind('release_share', src, e)]
    try:
        floor = float(f.get('floor') or 0.6)
    except (TypeError, ValueError):
        floor = 0.6
    share, n_rel, n_all = release_share_of(rows, f)
    tgt = '>= %d %%' % round(100 * floor)
    tag = str(f.get('tag') or '')
    if not tag:
        return [meter('release_share', None, tgt, AMBER,
                      'the active release focus has no tag: its share is unread', src)]
    # RELEASE-SHARE-ROUTABLE (engine 12-10, row t_261210023919f44ba2): the focus is tested on the rows a paid seat could be GIVEN -
    # idle_route's own routable_rows, the set its pass tests (idle_route.py run) - never on every todo row. 02:37Z: RED 14.3 while the
    # only open '[REL ' rows were R-28 (assigned to site) and R-27 (assigned to engine, waiting on blocked R-26): no seat could raise it.
    takeable = None
    if open_rows is not None:
        tagged = [r for r in open_rows if isinstance(r, dict) and str(r.get('title') or '').startswith(tag)]
        try:
            takeable = _IR.routable_rows(tagged, paused={}, live_states={})
        except Exception:                                   # noqa: BLE001 - an unreadable routing test keeps the plain reading
            takeable = tagged
    if takeable is not None and _IR.focus_open(f, takeable) is None:
        if not n_rel:
            return [meter('release_share', None, 'focus drained', GREEN,
                          'the focus %r has no open row left and the paid seats hold none: it binds no seat, they take any row '
                          '(FOCUS-EMPTY)' % tag, src, goal=f.get('goal') or '', until=f.get('until') or '')]
        return [meter('release_share', round(100.0 * share, 1), tgt, GREEN,
                      '%d of %d row(s) the paid seats hold carry %r = %.0f %%, and no %r row is left to give (every open one is '
                      'held, assigned or waiting): the paid seats take any row (RELEASE-SHARE-ROUTABLE)' % (
                          n_rel, n_all, tag, 100.0 * share, tag), src, goal=f.get('goal') or '', until=f.get('until') or '')]
    if not n_all:
        return [meter('release_share', None, tgt, AMBER,
                      'no row is held by a paid seat right now, so the release share is unread (nothing to divide)', src)]
    if n_rel == 0:
        why = 'NOTHING on the release: none of the %d row(s) the paid seats hold carries %r (floor %d %%)' % (
            n_all, tag, round(100 * floor))
    else:
        why = '%d of %d row(s) the paid seats hold carry %r = %.0f %% (floor %d %%, RED under %d %%)' % (
            n_rel, n_all, tag, 100.0 * share, round(100 * floor), round(50 * floor))
    st = RED if share < floor / 2.0 else (AMBER if share < floor else GREEN)
    return [meter('release_share', round(100.0 * share, 1), tgt, st, why, src, goal=f.get('goal') or '',
                  until=f.get('until') or '')]


# CONTEXT-METER (engine 12-09, row t_261209164632eeff98): every Claude seat's context load, one line per seat, read from its own transcripts by
# tools/context_load.py. RED: a median context over 450K, a sub-agent compacting 3 times within 10 calls, or a numeric autoCompactWindow in the seat's
# settings.json; AMBER: a median over 300K or a sub-agent that compacted under 100K. A seat that cannot be read is AMBER, never GREEN.
CONTEXT_LOAD_FIX = ('~/.claude-<seat>/settings.json modelSettings.*.autoCompactWindow must be "auto": a number is a hard cap (100000 killed builders at 59-68K, '
                    '1000000 let site run all day at a 569K median); a median over 450K: hand off and start a fresh session at a task boundary; '
                    'python tools/context_load.py --seat <seat> prints the numbers (CONTEXT-METER 12-09)')
for _s in ('engine', 'site', 'engine_helper', 'engine_helper2'):
    FIX_PATH['context_load_' + _s] = CONTEXT_LOAD_FIX


def m_context_load(now, readings=None):
    """one meter per Claude seat from tools/context_load.py (readings: injectable, a list of its seat dicts)"""
    try:
        if readings is None:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import context_load as _cl
            readings = _cl.all_seats()
    except Exception as e:                                          # noqa: BLE001 - a transcript folder that cannot be read never blinds the reading
        return [blind('context_load', 'seat transcripts', e)]
    tgt = 'median under 450K, no numeric autoCompactWindow, no sub-agent compacting 3 times in 10 calls'
    out = []
    for r in readings:
        name, src = 'context_load_' + str(r.get('seat')), 'transcripts under ~/.claude-<seat>/projects'
        if r.get('error'):
            out.append(blind(name, src, r['error']))
            continue
        med = r.get('median')
        out.append(meter(name, ('%.0fK median' % (med / 1000.0)) if med is not None else 'no calls', tgt, r.get('state') or GREEN, r.get('why') or '', src,
                         calls=r.get('calls'), compactions=r.get('compactions'), median=med, max=r.get('max'), start_load=r.get('start_load'),
                         sub_files=r.get('sub_files'), sub_compactions=r.get('sub_compactions'), sub_low=len(r.get('sub_low') or []),
                         sub_loop=len(r.get('sub_loop') or []), caps=len(r.get('caps') or [])))
    return out


def reading(fast=False, now=None, only=None):
    """every meter (only: a set of meter names -> just the parts that make them, VITALS-ONLY-FAST)"""
    now = time.time() if now is None else now
    ms, extra = [], {}
    parts = (                                  # VITALS-ONLY-FAST: each part a name and a call, run only when wanted
        ('m_card', lambda: m_card(now)),
        ('m_gain', lambda: m_gain(now)),
        ('m_fleet', lambda: m_fleet(slow=not fast, held=layers_held(), dry=aim_dry(), audit=audit_yield())),
        ('m_lanes', lambda: m_lanes(now)),
        ('m_bridges', lambda: m_bridges(now)),
        ('m_seat_wait', lambda: m_seat_wait(now)),
        ('m_area_mix', lambda: m_area_mix(now)),
        ('m_context_load', lambda: [] if fast else m_context_load(now)),   # CONTEXT-METER: transcripts of 4 seats, so not in the fast reading
        ('m_ram', lambda: m_ram()),
        ('m_windows', lambda: m_windows()),
        ('m_window_flashes', lambda: m_window_flashes(now)),
        ('m_repo_identity', lambda: m_repo_identity()),
        ('m_run_gate', lambda: m_run_gate(now)),
        ('m_model_rows', lambda: m_model_rows(now)),
        ('m_desktop_reading', lambda: m_desktop_reading(now)),
        ('m_loops', lambda: m_loops(now)),
        ('m_shortcuts', lambda: m_shortcuts()),
        ('m_self', lambda: m_self(now)),
        ('m_guides', lambda: m_guides(now)),
        ('m_master_reds', lambda: m_master_reds(now)),
        ('m_funnel', lambda: m_funnel(now)),
        ('m_card_share', lambda: m_card_share(now)),
        ('m_research', lambda: m_research(now)),
        ('m_broadcast', lambda: m_broadcast(now)),
        ('m_phone_judge', lambda: m_phone_judge(now)),
        ('m_idle_ram', lambda: m_idle_ram()),
        ('m_shard_meter', lambda: m_shard_meter()),
        ('m_empty_shards', lambda: m_empty_shards(now)),
        ('m_stale_candles', lambda: m_stale_candles(now)),
        ('m_candle_stamps', lambda: m_candle_stamps(now)),
        ('m_ship_stall', lambda: m_ship_stall(now)),
        ('m_hlev_swap', lambda: m_hlev_swap(now)),
        ('m_vultr', lambda: m_vultr(now)),
        ('m_live_stale', lambda: m_live_stale(now)),
        ('m_dead_links', lambda: m_dead_links(now)),
        ('m_weekly_yield', lambda: m_weekly_yield(now)),
        ('m_job_load', lambda: m_job_load(now)),
        ('m_text_lander', lambda: m_text_lander(now)),
        ('m_workflow_yield', lambda: [] if fast else m_workflow_yield(now)),
        ('m_approved_list', lambda: [] if fast else m_approved_list(now)),
        ('m_roster', lambda: m_roster(now)),
        ('m_uptime', lambda: m_uptime(now)),
        ('m_lead_share', lambda: m_lead_share(now)),
        ('m_one_place', lambda: m_one_place(now)),
        ('m_memory', lambda: m_memory(now)),
        ('m_expert_skills', lambda: m_expert_skills(now)),
        ('m_free_output', lambda: m_free_output(now)),
        ('m_dm_ask_age', lambda: m_dm_ask_age(now)),
        ('m_live_tree', lambda: m_live_tree(now)),
        ('m_release_share', lambda: m_release_share(now)),
        ('m_blocked_orphans', lambda: m_blocked_orphans(now)),      # BLOCKED-ORPHANS: every blocked row has an owner
        ('m_runner_lane', lambda: [] if fast else m_runner_lane(now)),   # RL6: the study lane's numbers and its switch
    )
    want = parts_for(only, [n for n, _ in parts])
    for _name, _fn in parts:
        if want is not None and _name not in want:
            continue
        part = _fn()
        for x in part:
            if isinstance(x, tuple):
                extra[x[0]] = x[1]
            else:
                ms.append(x)
    if want is not None and not (set(only) - {'gpu_duty'}) <= {m.get('name') for m in ms}:
        return reading(fast=fast, now=now)           # a wanted meter the static map missed: the whole reading
    if not fast and (only is None or 'gpu_duty' in only):
        try:
            ms.insert(0, m_gpu_duty(waiting=int(extra.get('waiting') or 0)))
        except Exception as e:                                      # noqa: BLE001
            ms.insert(0, blind('gpu_duty', 'nvidia-smi', e))
    ms = paused_view(ms, paused_jobs())                             # PAUSED-NOT-RED
    ms.sort(key=lambda m: ORDER.get(m['state'], 3))
    return {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)), 'meters': ms,
            'red': [m['name'] for m in ms if m['state'] == RED]}


def last_reading(path=HISTORY):
    """the newest recorded reading, or None (mine.py and lead_queue read this, never a fresh slow run). AUDIT-FIX: a blank
    last line or a write caught half way is skipped - the newest line that READS wins, not None over a good history"""
    try:
        with open(path, encoding='utf-8') as f:
            lines = f.read().splitlines()
    except OSError:
        return None
    for ln in reversed(lines):
        if not ln.strip():
            continue
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if isinstance(d, dict):
            return d
    return None


def text(r):
    L = ['VITALS %s: %d red - %s' % (r['at'], len(r['red']), ', '.join(r['red']) or 'none')]
    for m in r['meters']:
        L.append('  %-5s %-18s %-14s %s' % (m['state'], m['name'], str(m['value'])[:14], m['why'][:150]))
        if m['state'] == RED and m['name'] in FIX_PATH:
            L.append('        fix: %s' % FIX_PATH[m['name']][:170])          # HANDS: the path a red carries
    return '\n'.join(L)


def types_ns(**kw):
    import types
    return types.SimpleNamespace(**kw)


# ROUND-BLIND (engine 11-24 8:1x AM local, measured): the 12:54Z reading read round, open_phone, study_quality and
# phone_seats' no-card branch 'unreadable: the board snapshot and the hub read both failed'. site's hub deploy (09e1f32,
# live 12:55Z) made three snapshot steps in a row (07:51:35-07:53:31 local) write nothing, so the snapshot passed its 2-min
# limit, and the fallback hub read failed in the same window. Honest, but this job reads hourly, so one deploy blinded four
# meters for an hour. A blind read is tried once more after the snapshot's next refresh (it runs every 60 s).
BLIND_RETRY_S = 75


def free_rows_retry(RD, sleep=time.sleep, wait_s=BLIND_RETRY_S):
    """round.free_rows, read again once after wait_s when the snapshot is stale AND the hub read failed (None)"""
    rows = RD.free_rows(None, {})
    if rows is None:
        sleep(wait_s)
        rows = RD.free_rows(None, {})
    return rows


def selftest():
    # ONE-ROOM (site 12-02): each run left 17 folders in %TEMP% (about 21,000 there by 12-02).
    # Now every temp folder of a run lands in one, and that one goes when the run ends.
    import atexit, sweep as _one_sw, tempfile as _one_tf
    _one_tf.tempdir = _one_tf.mkdtemp(prefix='vitals_st_')
    atexit.register(_one_sw.remove, _one_tf.tempdir)
    ok, n = 0, 0

    def t(cond, what):
        nonlocal ok, n
        n += 1
        ok += 1 if cond else 0
        print(('ok   ' if cond else 'FAIL ') + what)
    # DEAD-LINKS-NET (11-25): the 20:54Z read came one minute after the hotspot's 20:52-20:53Z outage
    import tempfile as _tf
    _wd = _tf.mkdtemp(prefix='wifi_')
    _wp = os.path.join(_wd, 'wifi_state.json')
    with open(_wp, 'w', encoding='utf-8') as _f:
        json.dump({'state': 'up', 'today': [{'start': '2026-11-25T20:38:29Z', 'end': '2026-11-25T20:39:15Z', 'why': 'a'},
                                           {'start': '2026-11-25T20:52:28Z', 'end': '2026-11-25T20:53:40Z',
                                            'why': 'HONOR X7b is not available'}]}, _f)
    _at = calendar.timegm(time.strptime('2026-11-25T20:54:58Z', '%Y-%m-%dT%H:%M:%SZ'))
    t(recent_outage(_at, _wp) == '20:52-20:53 UTC: HONOR X7b is not available' and recent_outage(_at + 3600, _wp) is None,
      'DEAD-LINKS-NET: an outage that ended a minute before the read is named; an hour later the link is the writer\'s again')
    with open(_wp, 'w', encoding='utf-8') as _f:
        json.dump({'state': 'down', 'since': '2026-11-25T21:00:00Z', 'why': 'nothing past the router answers'}, _f)
    t(str(recent_outage(_at, _wp)).startswith('down now since 21:00') and recent_outage(_at, _wp + '.missing') is None,
      'DEAD-LINKS-NET: a network that is down now is named; no Wi-Fi state file reads as no outage (never a guess)')
    os.remove(_wp)
    os.rmdir(_wd)
    # SHORTCUT-TRUTH (11-25): the measured fault - the Suite icon at a moved folder, the old Command Center icon live
    _sc = [(r'C:\D\B4L Suite.lnk', r'C:\L\B4L Suite\B4L Suite.exe', ''),
           (r'C:\D\Bull4Life Command Center.lnk', r'C:\Windows\System32\wscript.exe', r'"C:\U\B4L_CommandCenter\launch_cc.vbs"')]
    _live = {r'C:\L\B4L Suite App\B4L Suite.exe', r'C:\Windows\System32\wscript.exe'}
    t(judge_shortcuts(_sc, exists=lambda p: p in _live)[0] == 'RED'
      and 'B4L Suite.lnk' in judge_shortcuts(_sc, exists=lambda p: p in _live)[1],
      'SHORTCUT-TRUTH: an icon whose target is gone reads RED and is named (11-25: the Suite icon at the moved folder)')
    t(judge_shortcuts(_sc[1:], exists=lambda p: p in _live)[0] == 'AMBER',
      'SHORTCUT-TRUTH: an icon that opens the retired Kingdom OS (launch_cc.vbs) reads AMBER')
    t(judge_shortcuts([(r'C:\D\B4L Suite.lnk', r'C:\L\B4L Suite App\B4L Suite.exe', '')], exists=lambda p: p in _live)[0]
      == 'GREEN' and judge_shortcuts(None)[0] == 'AMBER', 'SHORTCUT-TRUTH: a live Suite icon is GREEN; an unread list is AMBER')
    # JOB-LOAD: the jobs' load is the sum of run s / interval (at most 1 each); jobs over their interval are named
    _, _, past_w = job_load({'watchdog': {'seconds': 1750.8, 'every_s': 1800, 'limit_s': 1750}})
    t(past_w == [], 'JOB-LOAD-BARS: a run 0.8 s past its 1750 s limit is its design, not past the limit')
    jl, over, past = job_load({'loop_v2_tick': {'seconds': 1839.4, 'every_s': 180, 'limit_s': 900, 'enabled': True},
                         'text_layer_land': {'seconds': '671.3', 'every_s': '300', 'limit_s': '900', 'enabled': 'True'},
                         'board_snapshot': {'seconds': 4.0, 'every_s': 60}, 'off_job': {'seconds': 900, 'every_s': 60,
                                                                                       'enabled': 'False'},
                         'no_every': {'seconds': 5}})
    t(jl == round(1 + 1 + 4 / 60.0, 1) and [o[0] for o in over] == ['loop_v2_tick', 'text_layer_land']
      and past == ['loop_v2_tick'],
      'JOB-LOAD: 1,839 s every 180 s and 671 s every 300 s count 1 each and are named longest first; only the one past '
      'its own limit (900 s) is named a fault; a disabled job and one with no interval count nothing')
    # JOB-LOAD-DAEMONS: daemon jobs (daemon: true) and jobs whose limit is > 10x their interval are not named as interval overruns
    _, over_d, past_d = job_load({
        'job_host_engine': {'seconds': 20000.0, 'every_s': 60, 'limit_s': 21600, 'daemon': True},
        'forge_gpu_coin_loop': {'seconds': 3000.0, 'every_s': 60, 'limit_s': 7200},
        'lead_mastery_apply': {'seconds': 355.0, 'every_s': 120, 'limit_s': 900},
        'overrun_loop': {'seconds': 8000.0, 'every_s': 60, 'limit_s': 7200},
    })
    t([o[0] for o in over_d] == ['lead_mastery_apply', 'overrun_loop'] and past_d == ['overrun_loop'],
      'JOB-LOAD-DAEMONS: a daemon job alive 20,000 s with every 60 is not listed; a job with limit 7200 / every 60 alive 3,000 s is not listed; a job with every 120 / limit 900 alive 355 s is listed')
    # ROSTER-POLICY: an always-on agent down and an off agent running are drift; running None (far) is no verdict
    rd_ = roster_drift([{'name': 'site', 'running': False}, {'name': 'bot', 'running': None},
                        {'name': 'site2', 'running': True}, {'name': 'rigel', 'running': False},
                        {'name': 'engine', 'running': True}, {'name': 'engine_standin', 'running': False},
                        {'name': 'capella', 'running': True}])
    t(rd_ == [('site', 'down', 'always'), ('site2', 'on', 'off')] and not set(ROSTER_POLICY['always']) & set(ROSTER_POLICY['off']),
      'ROSTER-POLICY: site down and site2 on are drift; the far bot, a parked RAM seat, a stopped off seat and a desktop '
      'seat running (ROSTER-DESKTOP, capella) are not')
    # TEXT-LANDER: three passes in a row that judge 0 while rows wait is RED; one judged pass, or nothing waiting, is not
    stall = ['text-layer: PASS-BUDGET 600 s spent: 1654 rows wait for the next pass',
             'text-layer: pass took 930 s for 0 judged (930.0 s a row), 1282 run gates in parallel x3'] * 3
    j, w = text_lander(stall)
    j2, _ = text_lander(stall + ['text-layer: pass took 410 s for 12 judged (34.2 s a row)'])
    t(j == [0, 0, 0] and w == 1654 and j2[-1] == 12 and text_lander([]) == ([], 0),
      "TEXT-LANDER: the judged count per pass and the rows waiting come from the lander's own lines (11-24: 0 judged 2 h)")
    # ROUND-BLIND: a blind board read is tried once more after the snapshot's next refresh; a good read is not repeated
    class _RD:
        def __init__(self, seq):
            self.seq, self.calls = list(seq), 0

        def free_rows(self, hub, stats):
            self.calls += 1
            return self.seq.pop(0)
    _slept = []
    _b, _g = _RD([None, [{'id': 'r'}]]), _RD([[{'id': 'r'}]])
    t(free_rows_retry(_b, sleep=_slept.append) == [{'id': 'r'}] and _b.calls == 2 and _slept == [BLIND_RETRY_S]
      and free_rows_retry(_g, sleep=_slept.append) == [{'id': 'r'}] and _g.calls == 1 and len(_slept) == 1,
      'ROUND-BLIND: a blind board read (snapshot stale, hub read failed) is read once more after the next refresh')
    # POSTING-HELD: cards held at a full phone class are the phones' backlog (AMBER, named); a dry tick with no hold is RED
    import tempfile as _tf
    _d = _tf.mkdtemp()
    _lp = os.path.join(_d, 'loop2.log')
    _ts0 = time.time() - 600
    _st = lambda k: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_ts0 + k))
    with open(_lp, 'w', encoding='utf-8') as _f:
        for k in range(3):
            _f.write('%s 0 of 10 research cards queued (0 of 10 card(s) posted, 10 held at a full class; open before phone '
                     '1000/1000, SC 172/180)\n' % _st(k))
    mh = m_research(time.time(), path=_lp)[0]
    with open(_lp, 'w', encoding='utf-8') as _f:
        for k in range(3):
            _f.write('%s 0 of 10 research cards queued (0 of 10 card(s) posted)\n' % _st(k))
    md = m_research(time.time(), path=_lp)[0]
    t(mh['state'] == AMBER and 'phone class is at 1000/1000' in mh['why'] and md['state'] == RED,
      'POSTING-HELD: cards held at a full phone class read AMBER and name it; a dry tick with no hold stays RED')
    # SYSTEM-TAB (site 11-24 seq 83744: 11 meters showed their code word): every meter this file makes has a plain name
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import work_tree as _wt
        with open(os.path.abspath(__file__), encoding='utf-8') as _f:
            names = set(re.findall(r"meter\('([a-z0-9_]+)'", _f.read()))
        missing = sorted(names - set(_wt.METER_PLAIN))
    except Exception as e:                                          # noqa: BLE001
        missing = ['unreadable: %s' % e]
    t(not missing, 'SYSTEM-TAB: every meter has a plain name in work_tree.METER_PLAIN (missing: %s)' % missing)
    # each plant is one of 11-21's measured faults
    # LAPTOP-GPU-25 (the admin 12-01: the laptop card at 25 %): the 11-21 DUTY-NVML fault on the new scale
    t(rule_duty(14.0, 133)[0] == RED, 'the GPU at 14 % of the 25 % cap with 133 runs waiting is RED (DUTY-NVML)')
    t(rule_duty(24.0, 133)[0] == GREEN and rule_duty(10.0, 0)[0] == GREEN and rule_duty(45.0, 0)[0] == RED,
      'at the cap, or nothing waiting, is GREEN; 45 %% is over the 25 %% cap')
    t(rule_duty(80.0, 5)[0] == RED, 'over the cap is RED')
        # MASTER-REDS-NIGHTLY: the meter reads the nightly file, and a stale run is not a clean one
    import tempfile as _tf
    _nowv = time.time()
    _stamp = lambda k: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_nowv - k))
    _mr = os.path.join(_tf.mkdtemp(), 'master_reds.json')
    with open(_mr, 'w', encoding='utf-8') as _f:
        json.dump({'at': _stamp(3600), 'sha': 'abc123', 'files': {}}, _f)
    _m = m_master_reds(_nowv, path=_mr)[0]
    t(_m['state'] == GREEN and _m['value'] == 0, 'MASTER-REDS: no red file is GREEN, and the run age is said')
    with open(_mr, 'w', encoding='utf-8') as _f:
        json.dump({'at': _stamp(3600), 'sha': 'abc123',
                   'files': {'tools/test_x.py': {'tests': ['t'], 'first_seen': _nowv - 30 * 3600, 'row_open': False}}}, _f)
    _m = m_master_reds(_nowv, path=_mr)[0]
    t(_m['state'] == RED and 'tools/test_x.py' in _m['why'], 'MASTER-REDS: a red older than 24 h with no open row is RED')
    with open(_mr, 'w', encoding='utf-8') as _f:
        json.dump({'at': _stamp(40 * 3600), 'sha': 'abc123', 'files': {}}, _f)
    _m = m_master_reds(_nowv, path=_mr)[0]
    t(_m['state'] == AMBER and 'nightly master run is' in _m['why'], 'MASTER-REDS: a run older than 26 h is AMBER, never GREEN')
    t(rule_stall(240.0, 144)[0] == RED, 'the card silent 4 h with 144 runs waiting is RED (the 15:48-19:40Z stall)')
    t(rule_stall(30.0, 144)[0] == GREEN and rule_stall(500.0, 0)[0] == GREEN, 'a hunt box (30 min), or no work, is GREEN')
    t(rule_age(105.0, TRUNK_AMBER_H, TRUNK_RED_H, 'x')[0] == RED, 'a trunk unmoved 105 h is RED (11-17 to 11-21)')
    t(rule_age(150.0, SHIP_AMBER_H, SHIP_RED_H, 'x')[0] == RED and rule_age(20.0, SHIP_AMBER_H, SHIP_RED_H, 'x')[0] == GREEN,
      'no ship in 150 h is RED; 20 h is GREEN')
    t(rule_share(48 / 68.0, TWIN_RED, 'x')[0] == RED, '48 of 68 confirm runs being twins is RED (before TWINS-ON-DEMAND)')
    t(rule_share(6 / 6.0, NUMEROLOGY_RED, 'x')[0] == RED, '6 of 6 study titles setting a knob is RED (STUDY-METHODS)')
    t(rule_seats(0, 15, 0)[0] == RED and 'no phone card is open' in rule_seats(0, 15, 0)[1],
      '0 of 15 seats at work with no phone card open is RED and names the supply (round 22, 11-21)')
    t(rule_seats(15, 15, 40)[0] == GREEN, 'all 15 seats at work is GREEN')
    seats = parse_seats([('phone_honor', '5 of 5 seat(s) answering [D3] RSI-CARD ...'), ('phone_s23', '5 of 5 seat(s) waiting for a card'),
                         ('phone_s7', '4 of 5 seat(s) answering x'), ('phone_x', 'no seat line')])
    t(seats == [('phone_honor', 5, 5), ('phone_s23', 0, 5), ('phone_s7', 4, 5)], 'the phones\' own lines parse: answering and waiting')
    # PHONE-MISSING: a phone a recent reading named counts when it leaves the list; one gone past the window does not
    import tempfile as _tfp
    hp = os.path.join(_tfp.mkdtemp(), 'v.jsonl')
    with open(hp, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'at': '2026-11-23T23:02:00Z', 'meters': [{'name': 'phone_seats', 'why': '15 of 15 phone seats at '
                            'work (phone_s23 5/5, phone_honor 5/5, phone_s7 5/5)'}]}) + '\n')
        f.write(json.dumps({'at': '2026-11-10T00:00:00Z', 'meters': [{'name': 'phone_seats', 'why': 'x (phone_old 3/3)'}]}) + '\n')
        f.write(json.dumps({'at': '2026-11-24T01:02:00Z', 'meters': [{'name': 'phone_seats', 'why': '10 of 15 (phone_s23 5/5, '
                            'phone_s7 5/5, missing: phone_honor (0 of 5 seats))'}]}) + '\n')
    kp = known_phones(hp, now=_ts('2026-11-24T01:30:00Z'))
    sm, miss = with_missing([('phone_s23', 5, 5), ('phone_s7', 5, 5)], kp)
    t(kp == {'phone_s23': 5, 'phone_honor': 5, 'phone_s7': 5} and miss == ['phone_honor']
      and sum(s[2] for s in sm) == 15 and sum(s[1] for s in sm) == 10
      and known_phones(hp, now=_ts('2026-12-02T01:30:00Z')) == {},
      'PHONE-MISSING: the Honor out of the list counts 0 of its 5 seats (10/15, not 10/10); a phone not present for 7 days '
      'and a missing-line alone no longer count')
    # WEEKLY-YIELD: a monthly pass counts as a survivor only when its newest weekly read holds; controls stay apart
    t0y = _ts('2026-11-24T02:00:00Z')
    yr = [{'at': '2026-11-20T00:00:00Z', 'stage': 'monthly', 'arm': 'CS_A', 'layer': '', 'n': '16', 'status': 'pass'},
          {'at': '2026-11-20T00:00:00Z', 'stage': 'monthly', 'arm': 'CS_B', 'layer': '', 'n': '16', 'status': 'discard'},
          {'at': '2026-11-21T00:00:00Z', 'stage': 'weekly', 'arm': 'CS_A', 'layer': '', 'n': '65', 'status': 'keep'},
          {'at': '2026-11-20T00:00:00Z', 'stage': 'monthly', 'arm': 'rs1_lo', 'layer': 'rs1_lo', 'n': '16', 'status': 'pass'},
          {'at': '2026-11-21T00:00:00Z', 'stage': 'weekly', 'arm': 'rs1_lo', 'layer': 'rs1_lo', 'n': '65', 'status': 'pass'},
          {'at': '2026-11-22T00:00:00Z', 'stage': 'weekly', 'arm': 'rs1_lo', 'layer': 'rs1_lo', 'n': '65', 'status': 'discard'},
          {'at': '2026-11-20T00:00:00Z', 'stage': 'monthly', 'arm': 'nullz1_hi', 'layer': 'nullz1_hi', 'n': '16', 'status': 'pass'},
          {'at': '2026-11-01T00:00:00Z', 'stage': 'monthly', 'arm': 'CS_OLD', 'layer': '', 'n': '16', 'status': 'pass'}]
    wy = weekly_yield(yr, t0y)
    t(wy['knob'] == {'starts': 32, 'monthly_pass': 1, 'weekly_survive': 1, 'per_1000': 31.25}
      and wy['layer']['monthly_pass'] == 1 and wy['layer']['weekly_survive'] == 0 and wy['control']['monthly_pass'] == 1
      and arm_kind('NT~x', 'l') == 'control',
      'WEEKLY-YIELD: survivors per 1,000 monthly starts by kind; the newest weekly read wins; controls and rows past 14 '
      'days are apart')
    t(KNOB_IN_TITLE.search('RAZE: WT N1 FROM BUILT-IN SMOOTHING PERIOD') and not KNOB_IN_TITLE.search('Hurst exponent over 480 bars'),
      'a study title that names a knob is numerology; a method title is not')
    t(blind('x', 's', ValueError('boom'))['state'] == AMBER, 'an unreadable source is AMBER with its why, never a crash')
    # HANDS: the one safe automatic action, and the rows a red that holds becomes
    starved = {'at': '2026-11-21T21:20:00Z', 'meters': [
        meter('phone_seats', '0/15', '', RED, 'x', 's', busy=0, total=15, open_phone=0),
        meter('round', 'open', '', GREEN, 'x', 's', round_state='open', room=0, round=22)]}
    t(act(starved, dry=True) and act(starved, dry=True)[0].startswith('WOULD OPEN the next round'),
      'HANDS: 0 of 15 seats, no phone card, room 0 in an open round -> the next round opens (round 22, 11-21)')
    busy = {'at': 'x', 'meters': [meter('phone_seats', '9/15', '', GREEN, 'x', 's', busy=9, total=15, open_phone=40),
                                  meter('round', 'open', '', GREEN, 'x', 's', round_state='open', room=0, round=22)]}
    room = {'at': 'x', 'meters': [meter('phone_seats', '0/15', '', RED, 'x', 's', busy=0, total=15, open_phone=0),
                                  meter('round', 'open', '', GREEN, 'x', 's', round_state='open', room=300, round=23)]}
    t(act(busy, dry=True) == [] and act(room, dry=True) == [],
      'HANDS: busy seats, or a round with room (the feed fills it), take no action')
    ran = []
    act(starved, dry=False, run=lambda argv: ran.append(argv) or types_ns(stdout='round 23 open'))
    t(ran and ran[0][-3:-1] == ['next', '--why'], 'HANDS: the live action is round.py next with the reading as its why')
    # PAUSED-NOT-RED (11-24): the card idle while the admin's pause holds its loops is AMBER PAUSED; one feeder on: RED
    pz = {'forge_gpu_coin_loop': 'PAUSED 2026-11-24T23:21:26Z by engine (the admin: stop the loops)', 'loop_v2_tick': 'PAUSED'}
    pv = paused_view([meter('gpu_duty', 1.1, '50 % cap', RED, 'the card is underused', 'nvml'),
                      meter('ships', 42.0, '36 h', RED, 'no ship', 'log')], pz)
    t(pv[0]['state'] == AMBER and pv[0]['why'].startswith('PAUSED') and pv[1]['state'] == RED
      and 'the admin: stop the loops' in pv[0]['why'] and ' | PAUSED)' in pv[0]['why'],
      'PAUSED-NOT-RED: a meter fed only by paused jobs reads AMBER PAUSED with each feeder\'s why; others keep their red')
    with _tf.TemporaryDirectory() as _jobs_tmp:
        _jp = os.path.join(_jobs_tmp, 'jobs.json')
        with open(_jp, 'w', encoding='utf-8') as f:
            json.dump({'jobs': 1}, f)
        t(paused_jobs(_jp) == {}, 'PAUSED-NOT-RED: a jobs file of the wrong shape reads as none paused, never a crash')
        with open(_jp, 'w', encoding='utf-8') as f:
            json.dump({'jobs': [{'name': 'loop_v2_tick', 'enabled': False,
                                 'why': 'RESUMED old note', 'why_paused': 'FREE-FLEET-FREEZE'}]}, f)
        _pj = paused_jobs(_jp)
        _pv = paused_view([{'name': 'research_posting', 'state': AMBER, 'why': 'stale'}], _pj)
        t(_pj.get('loop_v2_tick') == 'FREE-FLEET-FREEZE'
          and 'FREE-FLEET-FREEZE' in _pv[0]['why'] and 'RESUMED' not in _pv[0]['why'],
          'VITALS-PAUSED-WHY: paused_jobs prefers why_paused over an old why description; paused meter contains why_paused and not RESUMED')
        with open(_jp, 'w', encoding='utf-8') as f:
            json.dump({'jobs': [{'name': 'legacy_job', 'enabled': False, 'why': 'legacy reason'}]}, f)
        t(paused_jobs(_jp).get('legacy_job') == 'legacy reason',
          'VITALS-PAUSED-WHY: a disabled job with no why_paused still gives its why')
    t(paused_view([meter('phone_seats', 1, '15 seats', RED, '1 of 15 at work', 'hub')],
                  {'engine_1000_feed': 'PAUSED x', 'forge_feed': 'PAUSED x', 'lead_mastery_apply': 'PAUSED x'})[0]['state'] == AMBER
      and paused_view([meter('phone_seats', 1, '15 seats', RED, '1 of 15', 'hub')], {'engine_1000_feed': 'PAUSED x'})[0]['state'] == RED
      and paused_view([meter('phone_seats', 1, '15 seats', RED, '1 of 15', 'hub')],
                      {'engine_1000_feed': 'PAUSED x', 'forge_feed': 'PAUSED x'})[0]['state'] == RED,
      'PAUSED-NOT-RED: idle phones while EVERY card feed (the study path too, PAUSE-FED-LIVE 11-30) is paused read PAUSED; '
      'one feed on, the red stays (11-25 03:3xZ)')
    t(paused_view([meter('card_moves', 63.0, '<30', RED, 'stalled', 'log')], {'loop_v2_tick': 'PAUSED'})[0]['state'] == RED,
      'PAUSED-NOT-RED: with one feeder still enabled the red stays red')
    t(persistent_reds([{'red': ['ships', 'gpu_duty']}, {'red': ['ships', 'trunk_moves']}]) == ['ships']
      and persistent_reds([{'red': ['ships']}]) == [], 'a red in 2 readings in a row persists; one reading is a blink')

    class _Hub(object):
        def __init__(self, titles):
            self.titles, self.posts = titles, []

        def call(self, path, body=None):
            if body is None:
                return {'tasks': [{'title': x} for x in self.titles]}
            self.posts.append((path, body))
            return {'id': 't_new'}
    h1 = _Hub(['[D2] VITALS-RED ships: old'])
    t(file_rows(['ships'], {'at': 'x', 'meters': []}, h1, dry=False) == [] and h1.posts == [],
      'ROWS: a persistent red with an open VITALS-RED row files nothing (never twice)')

    class _BlockedHub(_Hub):
        def call(self, path, body=None):
            if body is None:
                return {'tasks': [{'title': x} for x in self.titles] if 'status=blocked' in path else []}
            return _Hub.call(self, path, body)
    hb = _BlockedHub(['[D2] VITALS-RED ships: waits on the 06:30Z restart'])
    t(file_rows(['ships'], {'at': 'x', 'meters': []}, hb, dry=False) == [] and hb.posts == [],
      'VITALS-DEDUP: a red whose row is BLOCKED on its machine event files nothing (00:02Z filed it twice)')
    class _RowsHub:
        def __init__(self, rows):
            self.rows, self.posts = rows, []

        def call(self, path, body=None):
            if body is None:
                return {'tasks': [x for x in self.rows if 'status=%s' % x['status'] in path]}
            self.posts.append((path, body))
            return {'ok': True}
    gh = _RowsHub([{'id': 't_g', 'status': 'todo', 'title': '[D2] VITALS-RED gpu_duty: the card is underused'},
                   {'id': 't_s', 'status': 'blocked', 'title': '[D2] VITALS-RED ships: no ship'},
                   {'id': 't_o', 'status': 'todo', 'title': '[D3] GPU-DUTY pass 2 (vitals gpu_duty)'}])
    hist2 = [{'at': 'a1', 'meters': [{'name': 'gpu_duty', 'state': GREEN}, {'name': 'ships', 'state': RED}]},
             {'at': 'a2', 'meters': [{'name': 'gpu_duty', 'state': GREEN}, {'name': 'ships', 'state': GREEN}]}]
    cl = close_green_rows(hist2, gh, dry=False)
    t(len(cl) == 1 and cl[0].startswith('CLOSED t_g') and gh.posts[0][1]['status'] == 'done' and gh.posts[0][1]['evidence'],
      'RED-ROW-LIFE: a VITALS-RED row closes when its meter read GREEN twice in a row, with evidence; a meter green once '
      'and a row of another title stay open')
    t(close_green_rows(hist2[-1:], _RowsHub([]), dry=False) == [], 'RED-ROW-LIFE: one reading closes nothing')
    h2 = _Hub([])
    out2 = file_rows(['ships'], {'at': 'x', 'meters': [meter('ships', 148.7, '', RED, 'no ship 148.7 h', 's')]}, h2, dry=False)
    t(out2 and out2[0].startswith('FILED t_new') and h2.posts[0][1]['lane'] == 'engine' and 'Fix path' in h2.posts[1][1]['note'],
      'ROWS: a new persistent red files one engine row with its fix path')
    note2 = h2.posts[1][1]['note']
    t(len(note2) >= 300 and 'Reading: 148.7 (no ship 148.7 h)' in note2 and 'Source: s' in note2 and 'Close it when' in note2,
      'VITALS-ROW-BRIEF: the row carries its reading, source, fix path and end (300+ characters: lead_queue BRIEFLESS reads it '
      'as briefed)')
    # PHONE-METER-W2 (atlas 12-01, row t_261201173429db7be5): the by-design supply red must SAY who owns it.
    # RED on master: no such clause, no phone_seats FIX_PATH entry (forge's 06:2xZ report claimed the entry; it is not there).
    dh = _Hub([])
    file_rows(['phone_seats'], {'at': 'x', 'meters': [meter('phone_seats', '2/15', '>= 50 %', RED,
               '2 of 15 phone seats at work: the study supply ran dry - every live question is held (aim): '
               'the LEADER refills it (more pages)', 'agent_ctl list')]}, dh, dry=False)
    t(dh.posts and 'BY-DESIGN SUPPLY' in dh.posts[1][1]['note'],
      'PHONE-METER-W2: a dry-supply phone_seats row carries the by-design clause (helper: attribution, not rule edits; '
      'close = GREEN x2 or the refill decision)')
    th = _Hub([])
    file_rows(['phone_seats'], {'at': 'x', 'meters': [meter('phone_seats', '0/15', '>= 50 %', RED,
               '0 of 15 phone seats at work: no phone card is open (supply or round); every phone card source is held '
               '(the admin 11-26): the loop posts nothing while it holds', 'agent_ctl list')]}, th, dry=False)
    t(th.posts and 'BY-DESIGN SUPPLY' in th.posts[1][1]['note'], 'PHONE-METER-W2: the held-source red carries it too')
    sh = _Hub([])
    file_rows(['phone_seats'], {'at': 'x', 'meters': [meter('phone_seats', '3/15', '>= 50 %', RED,
               '3 of 15 phone seats at work: phone_honor is SILENT 40 min (no heartbeat)', 'agent_ctl list')]}, sh, dry=False)
    t(sh.posts and 'BY-DESIGN SUPPLY' not in sh.posts[1][1]['note'],
      'PHONE-METER-W2: a silent-phone red never claims by-design (engine PHONE-REVIEW 07:04Z: no masking of real faults)')
    # LOOP-ERRORS: free_engine 12-01 - 7.5 h of runs, none good - is RED; one good run in the window is GREEN
    _lnow = 1_800_000_000.0
    _lbad = [{'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_lnow - 600 * k)), 'rc': 1, 'error': True,
              'tail': 'Prompt is too long'} for k in range(5)]
    _lst = loop_errors({'free_engine': _lbad}, _lnow)
    _lok = loop_errors({'free_engine': _lbad + [{'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_lnow - 60)),
                                                 'rc': 0, 'error': False}]}, _lnow)
    t(_lst[0] == RED and 'Prompt is too long x5' in _lst[2] and _lok[0] == GREEN and loop_errors({'x': []}, _lnow)[0] == AMBER
      and 'loop_errors' in FIX_PATH, 'LOOP-ERRORS: failures are RED, one good run clears it, and no records are unknown')
    # CAPPED-WORK: the cap ended a run that worked (286 messages, 01:18-01:48Z) - GREEN with its session's work, RED without
    _lcap = [{'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_lnow - 60)), 'rc': 124, 'error': True, 'turns': None,
              'secs': 1800, 'tail': 'run cap 1800 s'}]
    t(loop_errors({'free_engine': _lbad + _lcap}, _lnow, work=lambda n, r: 286)[0] == GREEN
      and loop_errors({'free_engine': _lbad + _lcap}, _lnow, work=lambda n, r: 0)[0] == RED
      and loop_errors({'free_engine': _lbad + _lcap}, _lnow)[0] == RED
      and loop_errors({'free_engine': _lbad + [dict(_lcap[0], tail='Prompt is too long')]}, _lnow, work=lambda n, r: 286)[0] == RED,
      'CAPPED-WORK: a capped run with work in its session is good; no work, no reader, or a non-cap error stays RED')
    import tempfile as _tfc
    with _tfc.TemporaryDirectory() as _sd:                      # the session reader on a real file shape
        os.makedirs(os.path.join(_sd, 'p'))
        _sf = os.path.join(_sd, 'p', 's.jsonl')
        with open(_sf, 'w', encoding='utf-8') as _fh:
            for k in range(7):
                _fh.write(json.dumps({'type': 'assistant', 'timestamp': time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(_lnow - 600 + 60 * k)),
                                      'message': {'content': [{'type': 'text', 'text': 'x'}]}}) + '\n')
            _fh.write(json.dumps({'type': 'assistant', 'timestamp': '2020-01-01T00:00:00.000Z'}) + '\n')
        os.utime(_sf, (_lnow, _lnow))
        _n = session_work('free_engine', _lcap[0], roots={'free_engine': _sd})
    t(_n == 7, 'CAPPED-WORK: session_work counts the assistant messages inside the run window only (%d of 7)' % _n)
    t('phone_seats' in FIX_PATH and 'LEADER refills' in FIX_PATH['phone_seats'],
      'PHONE-METER-W2: FIX_PATH names the supply decision for the phones red')
    # STRAY-WINDOWS: the admin's 12-01 screenshot - consoles titled with the GPU venv's python path; named B4L windows stay
    _sw = stray_windows([(42480, 'D:\\home\\x\\b4l_gpu_venv\\Scripts\\python.exe'), (14100, 'C:/x/Python312/python.exe'),
                         (7, 'B4L engine (CLI)'), (8, 'B4L site jobs (site)'), (9, 'Bull4Life - Google Chrome'),
                         (10, 'C:\\Windows\\System32\\cmd.exe'), (11, 'Python 3.12 docs')], who=lambda pid: 'job %d' % pid)
    t(_sw['state'] == RED and _sw['value'] == 3 and _sw['facts']['pids'] == [42480, 14100, 10]
      and 'python.exe pid 42480 (job 42480)' in _sw['why'] and 'stray_windows' in FIX_PATH,
      'STRAY-WINDOWS: a console titled with a program path is RED with its pid and starter; named B4L windows and apps are not')
    t(stray_windows([(7, 'B4L engine (CLI)')])['state'] == GREEN and stray_windows([])['state'] == GREEN,
      'STRAY-WINDOWS: no stray console reads GREEN')
    # ONE stray is the case the commit's own live reading had (RED 1, python.exe pid 14100) and the review's M3 mutant
    # ("RED if len(stray) > 1") survived without it
    _one = stray_windows([(14100, 'C:/x/Python312/python.exe')], who=lambda pid: 'job')
    t(_one['state'] == RED and _one['value'] == 1 and 'python.exe pid 14100' in _one['why'],
      'STRAY-WINDOWS: ONE stray console is RED with its pid - a lone stray is not a clean screen')
    # TERMINAL-OWNED (forge 12-03, row t_2612030109184ec86d): the admin's Windows Terminal owns the window of the shell it
    # runs and titles it with that shell's path, so this meter read RED 1 on HIS terminal for days (measured 12-03 05:5xZ:
    # pid 14956 = "WindowsTerminal.exe -Embedding", created 11-24, title C:\windows\SYSTEM32\cmd.exe). The owner decides.
    _wt = [(14956, 'C:\\windows\\SYSTEM32\\cmd.exe')]
    _app = lambda pid: pid == 14956                       # the terminal application owns that window
    _host = lambda pid: False                             # conhost.exe owns it: a program's own console
    _tw = stray_windows(_wt, owner=_app)
    t(_tw['state'] == GREEN and _tw['value'] == 0 and 'Windows Terminal' in _tw['why'],
      "TERMINAL-OWNED: the admin's own Windows Terminal is no stray, and the reading NAMES it instead of hiding it")
    t(stray_windows(_wt, owner=_host)['state'] == RED and stray_windows(_wt)['state'] == RED,
      'TERMINAL-OWNED: the same window is a stray when conhost.exe owns it, and with no owner reader at all')
    t('windowsterminal.exe' in TERMINAL_HOSTS and 'conhost.exe' not in TERMINAL_HOSTS,
      'TERMINAL-OWNED: the terminal application is exempt, the console host is not')
    # STRAY-ELEVATED (forge 12-01, row t_2612012327051c3e31): the prefix Windows adds to an elevated window's title, both
    # the one-space and the two-space form, is a stray like any other - and the prefix alone is not enough to be one
    _el = stray_windows([(14100, 'Administrator:  C:\\Windows\\System32\\cmd.exe'),
                         (14101, 'Administrator: C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe')],
                        who=lambda pid: 'job')
    t(_el['state'] == RED and _el['value'] == 2 and _el['facts']['pids'] == [14100, 14101],
      'STRAY-ELEVATED: an elevated console reads RED - "Administrator: <path>" is a stray too')
    t(all(not STRAY_RX.match(x) for x in ('Administrator:  Task Manager', 'Administrator: ', 'Administrator:C:\\Windows\\System32\\cmd.exe',  # no space: not the form Windows
                                          'Untitled - Notepad',
                                          'C:\\Users\\x\\notes.txt')),
      'STRAY-ELEVATED: the prefix alone is not a stray - a title that is no program path stays clean')
    # STRAY-BLIND: a hidden job is in session 0 while the admin's screen is session 1 - it must say BLIND, not GREEN 0
    _now = 1796220000.0
    _iso = lambda h: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_now - h * 3600))
    _ra = [{'name': 'gemini_paid', 'id': 'gemini_paid', 'harness': 'agy', 'running': True},
           {'name': 'rigel', 'id': 'router1', 'harness': 'opencode', 'running': True},
           {'name': 'phone_s7', 'harness': 'phone', 'running': True}, {'name': 'nous1', 'harness': 'hermes', 'running': False}]
    _rows = [{'assignee': 'rigel', 'status': 'done', 'done_at': _iso(1), 'updated_at': _iso(1)},
             {'assignee': 'gemini_paid', 'status': 'claimed', 'claimed_at': _iso(38), 'updated_at': _iso(38)}]
    # SEAT-NO-ACT-PAGED: a done page the hub capped (only the phones' newest closes) misses vega's close 2 h ago; the per-seat
    # newest-rows read finds it. Red before: board_rows_all() took no ids and read only the capped page.
    _pnow = _now

    def _pcall(q):
        if 'status=done' in q:
            return {'tasks': [{'id': 'p%d' % i, 'assignee': 'phone_s23', 'status': 'done',
                               'updated_at': _iso(0.01 * i)} for i in range(2)], 'more': True}
        if 'assignee=vega' in q:
            return {'tasks': [{'id': 'v1', 'assignee': 'vega', 'status': 'done', 'done_at': _iso(2),
                               'updated_at': _iso(2)}]}
        return {'tasks': []}
    _pra = [{'name': 'vega', 'id': 'vega', 'running': True, 'harness': 'opencode'}]
    _pids = set().union(*no_act_seats(_pra).values())
    t(seat_no_act_meter(_pra, board_rows_all(None, _pcall), _pnow)['state'] == RED
      and seat_no_act_meter(_pra, board_rows_all(_pids, _pcall), _pnow)['state'] == GREEN,
      'SEAT-NO-ACT-PAGED: a seat whose last close fell off the capped done page is read by assignee (GREEN), not RED')
    # CODEX-ANSWER finding 1: board_rows_all must keep a row without an id - a recent activity row
    # with no id must not be dropped, else seat_no_act reads a false RED.
    def _pcall2(q):
        return {'tasks': [{'assignee': 'vega', 'status': 'done', 'done_at': _iso(1)}], 'more': False}
    t('vega' in [r.get('assignee') for r in board_rows_all(_pids, _pcall2)],
      'CODEX-ANSWER: a done row without an id is kept by board_rows_all (not dropped)')
    t(seat_no_act_meter(_pra, board_rows_all(_pids, _pcall2), _pnow)['state'] == GREEN,
      'CODEX-ANSWER: a watched seat whose only recent row has no id is GREEN, not a false RED')
    # CODEX-ANSWER: non-dict rows (e.g. null) must still be dropped - consumers call r.get() on them.
    t(not any(not isinstance(r, dict) for r in board_rows_all(_pids,
            lambda q: {'tasks': [None, {'assignee': 'vega', 'status': 'done'}]})),
      'CODEX-ANSWER: non-dict rows are still dropped by board_rows_all')
    _sna = seat_no_act_meter(_ra, _rows, _now)
    t(_sna['state'] == RED and _sna['value'] == 1 and 'gemini_paid (38 h)' in _sna['why'] and 'rigel' not in _sna['why'],
      "SEAT-NO-ACT: a running seat whose last row act is 38 h old (gemini_paid 12-01..12-02) is RED and named; a seat that "
      "closed a row 1 h ago, a phone and a seat that is not running are not")
    _lim = _ra + [{'name': 'polaris', 'id': 'polaris', 'running': True, 'harness': 'opencode', 'health': 'limited'}]
    _sl = seat_no_act_meter(_lim, _rows, _now)
    t(_sl['value'] == 1 and _sl['facts']['quiet'] == ['gemini_paid'] and 'out of quota, not counted: polaris' in _sl['why']
      and sorted(no_act_seats(_lim)) == sorted(no_act_seats(_ra)),
      'SEAT-HELD: a running seat whose plan is out of quota (health limited) is named as such and never counted as silent')
    _rows.append({'claim': {'by': 'router1'}, 'status': 'claimed', 'claimed_at': _iso(0.5), 'updated_at': _iso(0.5),
                  'assignee': ''})
    _rows[1]['updated_at'] = _iso(2)
    t(seat_no_act_meter(_ra, _rows, _now)['state'] == GREEN,
      'SEAT-NO-ACT: a seat that acted in 6 h is GREEN, matched by its hub id (router1 = rigel) as well as its name')
    # SNAPSHOT-FIRST: a seat the board copy shows acting in 6 h is not read from the hub; one it does not show is read as before
    _sra = [{'name': 'vega', 'id': 'vega', 'running': True, 'harness': 'opencode'},
            {'name': 'rigel', 'id': 'router1', 'running': True, 'harness': 'opencode'}]
    _snp = [{'assignee': 'vega', 'status': 'done', 'done_at': _iso(1), 'updated_at': _iso(1)},
            {'assignee': 'rigel', 'status': 'done', 'done_at': _iso(7), 'updated_at': _iso(7)},
            {'assignee': 'phone_s7', 'status': 'done', 'done_at': _iso(0.1), 'updated_at': _iso(0.1)}]
    _asked = []

    def _scall(q):
        _asked.append(q)
        return {'tasks': [{'id': 'r7', 'assignee': 'rigel', 'status': 'done', 'done_at': _iso(7), 'updated_at': _iso(7)}]
                if 'assignee=rigel' in q else []}
    _pf, _lf = no_act_proof(_sra, _now, _snp)
    _snm = seat_no_act_meter(_sra, _pf + board_rows_all(set().union(*_lf.values()), _scall), _now)
    t(sorted(_lf) == ['rigel'] and len(_pf) == 1 and len(_asked) == 4 and not [q for q in _asked if 'vega' in q]
      and _snm['state'] == RED and _snm['value'] == 1 and 'rigel (7 h)' in _snm['why'] and 'vega' not in _snm['why'],
      'SNAPSHOT-FIRST: a seat the board copy shows acting in 6 h needs no assignee read; a quiet one is read as before '
      '(2 status pages + its name and hub id) and named with its hours')
    t(no_act_proof(_sra, _now, [])[1] == no_act_seats(_sra) and no_act_proof([], _now, _snp) == ([], {}),
      'SNAPSHOT-FIRST: a stale or missing copy proves nothing (every seat is read, as before); no running seat, no read')
    _open = [{'id': 'r9', 'assignee': 'vega', 'status': 'claimed', 'claimed_at': _iso(1), 'updated_at': _iso(1),
              'claim': {'by': 'vega'}}]
    _of, _ol = no_act_proof(_sra, _now, _open)
    t(_of == [] and _ol == no_act_seats(_sra),
      'SNAPSHOT-FIRST: an OPEN row the copy shows a seat holding proves nothing - another seat can claim or be given it '
      'after the copy was taken, and the hub then counts it for nobody, so the seat is read as before (CODEX-VERIFY 12-03)')
    # round 3: a NOTE is not the seat's act - the autolander writes LANDED / CODEX-VERIFY notes on rows all day, and a
    # note bumps updated_at, so a row CLOSED 7 h ago but touched 1 h ago must prove nothing (the seat is read)
    _noted = [{'assignee': 'vega', 'status': 'done', 'done_at': _iso(7), 'updated_at': _iso(1)}]
    t(no_act_proof(_sra, _now, _noted) == ([], no_act_seats(_sra)),
      'SNAPSHOT-NOTE: a closed copy row whose only fresh stamp is a note proves no act - the seat is read as before, so '
      'a seat dead 7 h is not kept GREEN by the lander touching its row (CODEX-VERIFY 12-03 round 3)')
    _claimed2 = [{'assignee': 'vega', 'status': 'done', 'claimed_at': _iso(1), 'updated_at': _iso(1)}]
    t(len(no_act_proof(_sra, _now, _claimed2)[0]) == 1,
      'SNAPSHOT-NOTE: and a claim 1 h ago still proves the act, so the cheaper read survives')
    # SEAT-NO-ACT-NOTE (PROBLEM t_261210063316b10484): the hub-read twin of round 3 - the meter itself counted
    # updated_at on CLOSED rows, so a seat dead 7 h whose closed row the lander touched 1 h ago read GREEN on the
    # hub path even though the snapshot path proved nothing. A closed row proves its seat's act by claim/close
    # stamps only; an OPEN row's fresh update still counts (the seat working a row it holds).
    _dead = [{'assignee': 'vega', 'status': 'done', 'claimed_at': _iso(9), 'done_at': _iso(7), 'updated_at': _iso(1)}]
    t(seat_no_act_meter(_sra[:1], _dead, _now)['state'] == RED
      and 'vega (7 h)' in seat_no_act_meter(_sra[:1], _dead, _now)['why'],
      'SEAT-NO-ACT-NOTE: a closed row touched 1 h ago by a lander note does not credit its seat - done 7 h ago is RED end-to-end')
    t(repo_identity_of('engine\n')['state'] == GREEN and repo_identity_of('vega')['state'] == RED
      and 'vega' in repo_identity_of('vega')['why'] and repo_identity_of('')['state'] == RED,
      "REPO-IDENTITY: the engine repo signing as 'vega' (11-16..12-02) is RED and named; 'engine' is GREEN")
    _bm = _windows_meter([(7, 'B4L engine (CLI)')], 9, 0, 1)
    t(_bm['state'] == AMBER and _bm['value'] is None and 'session 0' in _bm['why'],
      "STRAY-BLIND: a process outside the admin's session reads BLIND, never a clean screen")
    t(_windows_meter([], 0, 1, 1)['state'] == AMBER,
      'STRAY-BLIND: nothing enumerated at all is BLIND (an empty desktop is not an exception)')
    t(_windows_meter([(7, 'B4L engine (CLI)')], 9, 1, 1)['state'] == GREEN,
      "STRAY-BLIND: the admin's own session with nothing visible is still the honest GREEN 0")
    # DESKTOP-READING (site's DM 91637 12-01, RUN-GATE C): the desktop's own reading on the laptop's one path per machine
    _dd = _tf.mkdtemp(prefix='desk_reading_')
    _dp = os.path.join(_dd, 'desktop.json')
    _dnow = _ts('2026-12-01T22:10:00Z')
    _drec = {'machine': 'desktop', 'at': '2026-12-01T22:09:00Z', 'ok': True, 'error': None, 'ram_free_gb': 20.4,
             'ram_total_gb': 34.2, 'cpu_pct': 25.0, 'procs': [{'pid': 1}], 'orphans': [{'pid': 2}],
             'stray_windows': [], 'gate': None}

    def _dread(**kw):
        with open(_dp, 'w', encoding='utf-8') as f:
            json.dump(dict(_drec, **kw), f)
        return m_desktop_reading(_dnow, path=_dp)[0]

    _d1 = _dread()
    t(_d1['state'] == GREEN and _d1['value'] == 20.4 and '1 orphan(s)' in _d1['why'],
      'DESKTOP-READING: a fresh reading is GREEN with its free RAM and its orphans counted (13 on a healthy desktop 12-01)')
    t(_dread(stray_windows=[{'pid': 42480, 'title': r'D:\x\b4l_gpu_venv\Scripts\python.exe', 'starter': 'engine'}])['state'] == RED,
      'DESKTOP-READING plant 1: a stray console on the desktop\'s screen is RED (the admin\'s own screenshot)')
    t(_dread(ok=False, error='the process list did not read (exit 1)')['state'] == RED
      and 'process list did not read' in _dread(ok=False, error='the process list did not read (exit 1)')['why'],
      'DESKTOP-READING plant 2: the desktop could not read itself -> RED with its words, never last numbers as green')
    _d4 = _dread(at='2026-12-01T21:30:00Z')
    t(_d4['state'] == RED and '40 min old' in _d4['why'],
      'DESKTOP-READING plant 3: a reading older than 10 min is RED (the desktop\'s task or this ssh watch is down)')
    t(_dread(ram_free_gb=1.2)['state'] == AMBER and _dread(cpu_pct=95.0)['state'] == AMBER,
      'DESKTOP-READING: under the gate\'s 3 GB floor or over its 90 % ceiling is AMBER (a run there is refused)')
    # RUN-GATE-PLANTS (antares on 9ea83efa, third Medium): the floor is a NUMBER, and 2.0 GB - the fixture the review asks
    # for - must be AMBER under it. The mutant that drops the comparison to 'ram < 0' calls that very reading GREEN.
    _d5 = _dread(ram_free_gb=2.0)
    t(_d5['state'] == AMBER and '3 GB floor' in _d5['why'] and DESKTOP_RAM_FLOOR_GB == 3.0,
      'DESKTOP-READING plant 4: 2.0 GB free is AMBER under the gate\'s 3 GB floor, and the words carry the floor')
    t(m_desktop_reading(_dnow, path=os.path.join(_dd, 'never.json'))[0]['state'] == AMBER,
      'DESKTOP-READING: no reading yet is AMBER unreadable, never a green all-clear')
    os.remove(_dp)
    os.rmdir(_dd)
    # DUTY-HOUR: the meter judges the hour on record, never one phase of the card's work-then-rest pacing
    import tempfile
    tmpd = tempfile.mkdtemp()
    lp = os.path.join(tmpd, 'gpu_duty.jsonl')
    clk = [1000.0]
    seq = ([80.0] * 2 + [80.0] * 2 + [0.0] * 2) * 10            # 2 busy minutes, 1 resting, over 30 minutes

    def u():
        return seq.pop(0) if seq else 0.0
    kseq = [['stage2'], ['hunt', 'stage2'], []] * 20

    def ks():
        return kseq.pop(0) if kseq else []
    tseq = [55.0, 71.0] * 29 + [55.0, 80.0]                        # GPU-TEMP: the warmest reading in the last minute

    def tp():
        return tseq.pop(0) if tseq else 50.0
    gpu_log_loop(minutes=30, every=30.0, path=lp, util=u, clock=lambda: clk[0], sleep=lambda s: clk.__setitem__(0, clk[0] + s),
                 kinds=ks, temp=tp)
    lines = [json.loads(x) for x in open(lp, encoding='utf-8').read().splitlines() if x.strip()]
    t(all(x.get('temp_max') in (71.0, 80.0) for x in lines) and hour_temp(lp, now=clk[0]) == 80.0
      and hour_temp(lp, now=clk[0] + 7200) is None,
      'GPU-TEMP: each minute keeps its hottest reading; the hour\'s peak is read (80 C), an old hour has none')
    # DUTY-STREAM: with no util/temp given, one streaming child paces the loop (a sample a second, 60 a minute); when it ends,
    # the loop goes back to the calls and their sleep - never a spin
    class _FakeStream:
        def __init__(self, n):
            self.n, self.stopped, self.t = n, False, None

        def util(self):
            if self.n <= 0:
                raise EOFError('ended')
            self.n -= 1
            clk[0] += 1.0                                           # the stream's own pace: one line a second
            self.t = 61.0
            return 25.0

        def temp(self):
            return self.t

        def stop(self):
            self.stopped = True
    _fs = _FakeStream(120)
    lp2 = os.path.join(tmpd, 'gpu_duty_stream.jsonl')
    _calls = []
    _old_u, _old_t = globals()['_smi_util'], globals()['_smi_temp']
    globals()['_smi_util'] = lambda: _calls.append(1) or 0.0
    globals()['_smi_temp'] = lambda: 50.0
    try:
        gpu_log_loop(minutes=3, every=30.0, path=lp2, clock=lambda: clk[0], sleep=lambda s: clk.__setitem__(0, clk[0] + s),
                     kinds=lambda **k: [], stream=lambda: _fs)
    finally:
        globals()['_smi_util'], globals()['_smi_temp'] = _old_u, _old_t
    l2 = [json.loads(x) for x in open(lp2, encoding='utf-8').read().splitlines() if x.strip()]
    t(l2 and l2[0]['n'] >= 59 and l2[0]['mean'] == 25.0 and l2[0].get('temp_max') == 61.0 and _fs.stopped and _calls,
      'DUTY-STREAM: a streamed minute holds ~60 samples (n %s), keeps its temperature, and an ended stream falls back to the '
      'calls (%d calls)' % (l2[0]['n'] if l2 else None, len(_calls)))
    sh, sm = card_share(lines)
    t(all('kinds' in x for x in lines) and sm == 30 and sh.get('stage2', 0) > sh.get('hunt', 0) > 0,
      'CARD-KINDS: each minute line names the kinds on the card; a minute shared by two kinds splits its busy time')
    t(card_kind('python tools/gpu_score_arm.py serve-run --run 1') == 'stage2' and card_kind('python sweep_round.py fresh --tag X') == 'gate'
      and card_kind('python tools/app_hunter.py start --search wt-hunt') == 'hunt' and card_kind('python x.py') == 'other',
      'CARD-KINDS: a serve-run is stage 2, a sweep fresh read a gate, an app_hunter a hunt')
    mean, mins = hour_duty(lp, now=clk[0])
    t(mins == 30 and mean is not None and 50 <= mean <= 56, 'DUTY-HOUR: 30 minutes on record, work-then-rest averages ~53 %% (got %s over %s)' % (mean, mins))
    with open(lp, 'a', encoding='utf-8') as f:
        f.write(json.dumps({'t': int(clk[0]) - 7200, 'mean': 0.0, 'n': 2}) + '\n')
    t(hour_duty(lp, now=clk[0])[1] == 30, 'DUTY-HOUR: a minute older than the hour is out of the window')
    g = globals()
    old = (g['GPU_LOG'], g['_smi_util'])
    try:
        g['GPU_LOG'], g['_smi_util'] = os.path.join(tmpd, 'none.jsonl'), (lambda: 5.0)
        fb = m_gpu_duty(samples=2, every=0.0, waiting=33)
        g['GPU_LOG'] = lp
        rec = m_gpu_duty(samples=2, every=0.0, waiting=33, now=clk[0])
    finally:
        g['GPU_LOG'], g['_smi_util'] = old
    t(fb['state'] == AMBER and 'paces by resting' in fb['why'], 'DUTY-HOUR: no record - a 5 % sample is AMBER, never RED (the 22:56Z false red)')
    # LAPTOP-GPU-25 (antares on c9bbbea4): comparing the meter with rule_duty(rec['value'], 33) - the very call that made it -
    # is a tautology: it used to pin GREEN and cannot fail. What the hour says now: the fixture's ~53 % mean is OVER the 25 % cap.
    t(rec['state'] == RED and 'over the' in rec['why'] and rec.get('facts', {}).get('minutes') == 30,
      'DUTY-HOUR: a ~53 %% hour is RED over the laptop\'s 25 %% cap, with the words (got %s: %s)' % (rec['state'], rec['why']))
    with open(lp, 'a', encoding='utf-8') as fh:                      # GPU-TEMP: one minute at 90 C in the same hour
        fh.write(json.dumps({'t': int(clk[0]), 'mean': 50.0, 'n': 2, 'temp_max': 90.0}) + '\n')
    try:
        g['GPU_LOG'] = lp
        hot = m_gpu_duty(samples=2, every=0.0, waiting=33, now=clk[0])
    finally:
        g['GPU_LOG'], g['_smi_util'] = old
    t(hot['state'] == RED and 'reached 90 C' in hot['why'] and 'peak 90 C' in hot['why'],
      'GPU-TEMP: a minute at 90 C makes the hour RED whatever the duty reads, and the words say the peak')
    # SKILL-AUDIT: an overdue retro is RED (LEAD-HOLD holds for it); unused skills are AMBER, never a hold
    sd = tempfile.mkdtemp()
    ap, rp = os.path.join(sd, 'a.json'), os.path.join(sd, 'r.jsonl')
    with open(ap, 'w', encoding='utf-8') as f:
        json.dump({'days': 14, 'skills': [{}] * 25, 'unused': ['a', 'b', 'c', 'd', 'e', 'f'], 'not_trigger': ['x']}, f)
    nowt = 1795301448
    ms0 = {m['name']: m for m in m_self(nowt, ap, rp)}
    with open(rp, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'t': nowt - 3 * 3600}) + chr(10))
    ms1 = {m['name']: m for m in m_self(nowt, ap, rp)}
    t(ms0['retro_age']['state'] == RED and ms1['retro_age']['state'] == GREEN,
      'SKILL-AUDIT: no retro on record is RED; a retro 3 h ago is GREEN')
    # RETRO-UTC-DAY: a retro at 23:30Z, read at 17:00Z the next UTC day (17.5 h old) is RED - that day has none yet
    late = calendar.timegm((2026, 11, 23, 17, 0, 0, 0, 0, 0))
    with open(rp, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'t': late - int(17.5 * 3600)}) + chr(10))
    ms2 = {m['name']: m for m in m_self(late, ap, rp)}
    ms3 = {m['name']: m for m in m_self(late - 2 * 3600, ap, rp)}       # 15:00Z: not due yet
    t(ms2['retro_age']['state'] == RED and 'none yet on 2026-11-23' in ms2['retro_age']['why']
      and ms3['retro_age']['state'] == GREEN,
      'RETRO-UTC-DAY: a UTC day with no retro of its own is RED from 16:00Z, though the last retro is under 30 h old')
    t(ms1['skills_unused']['state'] == AMBER and ms1['skills_unused']['value'] == 6, 'SKILL-AUDIT: 6 unused skills of 25 are AMBER')
    # GUIDES-FRESH: 11-27's stall (pass 10 open, guides 48 h old) is RED; an open pass 3 h after a merge is GREEN; a merged
    # pass with 600 answers past it and no pass filed is RED; a merged pass with few new answers and old guides is GREEN
    _g1 = guides_fresh({'harvested': [0] * 4933, 'synth': {'k': 10, 'at_n': 2550, 'merge_row': ''}}, [nowt - 48 * 3600], nowt)
    _g2 = guides_fresh({'harvested': [0] * 4933, 'synth': {'k': 11, 'at_n': 4933, 'merge_row': ''}}, [nowt - 3 * 3600], nowt)
    _g3 = guides_fresh({'harvested': [0] * 3664, 'synth': {'k': 10, 'at_n': 3064, 'merge_row': 'merged'}}, [nowt - 5 * 3600], nowt)
    _g4 = guides_fresh({'harvested': [0] * 3100, 'synth': {'k': 10, 'at_n': 3064, 'merge_row': 'merged'}}, [nowt - 90 * 3600], nowt)
    _g5 = guides_fresh({'harvested': [0] * 4933, 'synth': {'k': 11, 'at_n': 4933, 'merge_row': ''}}, [nowt - 30 * 3600], nowt)
    t(_g1[0] == RED and _g1[1] == 48.0 and 'pass 10' in _g1[2] and _g2[0] == GREEN and _g3[0] == RED and '600 answers' in _g3[2]
      and _g4[0] == GREEN and _g5[0] == AMBER and guides_fresh({}, [], nowt)[0] == RED,
      'GUIDES-FRESH: an open pass with 48 h old guides is RED, 30 h AMBER, 3 h GREEN; 600 answers past a merged pass with no '
      "new pass is RED; a merged pass with 36 new answers is GREEN whatever the guides' age; no guide file is RED")
    # GUIDES-FRESH v2 (CODEX-VERIFY on b7a9cbd6, 3 findings): an open pass is judged by its OWN filing time - one filed an
    # hour ago is GREEN though the guides are 48 h old; one filed 48 h ago is RED though a guide was edited 3 h ago; and
    # 36 h 1 min is RED, not rounded down to AMBER
    _open = {'harvested': [0] * 4933, 'synth': {'k': 11, 'at_n': 4933, 'merge_row': ''}}
    _h1 = guides_fresh(_open, [nowt - 48 * 3600], nowt, filed_at=nowt - 3600)
    _h2 = guides_fresh(_open, [nowt - 3 * 3600], nowt, filed_at=nowt - 48 * 3600)
    _h3 = guides_fresh(_open, [nowt - 40 * 3600], nowt, filed_at=nowt - (36 * 3600 + 60))
    t(_h1[0] == GREEN and 'filed 1.0 h ago' in _h1[2] and _h2[0] == RED and _h2[1] == 48.0 and _h3[0] == RED,
      'GUIDES-FRESH v2: a pass filed 1 h ago is GREEN with 48 h old guides; a pass filed 48 h ago is RED with a guide edited '
      '3 h ago; 36 h 1 min is RED (the state is decided before rounding)')
    # GUIDES-FROZEN (engine 11-28): with the freeze's why, the same open pass filed 48 h ago reads GREEN and names the freeze;
    # with no freeze file the why is '' and the RED stands
    _gz = guides_fresh(_open, [nowt - 48 * 3600], nowt, filed_at=nowt - 48 * 3600, frozen='RSI-REAL 11-28')
    _gzd = tempfile.mkdtemp(prefix='vitals_gz_')
    _gzf = os.path.join(_gzd, 'guides_frozen.txt')
    with open(_gzf, 'w', encoding='utf-8') as _f:
        _f.write('RSI-REAL 11-28: no guide read since 11-24\nsecond line\n')
    _gz_why, _gz_none = guides_frozen_why(_gzf), guides_frozen_why(os.path.join(_gzd, 'absent.txt'))
    os.remove(_gzf)
    os.rmdir(_gzd)
    t(_gz[0] == GREEN and 'frozen on purpose (RSI-REAL 11-28)' in _gz[2] and _gz_why == 'RSI-REAL 11-28: no guide read since 11-24'
      and _gz_none == '' and _h2[0] == RED,
      'GUIDES-FROZEN: a frozen open pass reads GREEN with the freeze named; the why is the file\'s first line; no file, no freeze')
    # CARD-KINDS-IDLE: over a minute, an idle warm scorer (no CPU) is not counted; a working serve is; a new one counts
    seq_reads = [[(1, 'python tools/gpu_eval_server.py --listen 18765', 10.0), (2, 'python tools/gpu_score_arm.py serve-run --runs 1', 50.0)],
                 [(1, 'python tools/gpu_eval_server.py --listen 18765', 10.1), (2, 'python tools/gpu_score_arm.py serve-run --runs 1', 58.0)]]
    kt = kinds_tracker(read=lambda: seq_reads.pop(0))
    t(kt() == ['hunt', 'stage2'] and kt() == ['stage2'],
      'CARD-KINDS-IDLE: the first minute counts every process (unknown); then an idle warm scorer (0.1 CPU s) drops out')
    # FUNNEL-RELEASE: the lead's release file opens the brake; absent, a 59-day queue brakes as before
    import tempfile as _tfr
    _rel = os.path.join(_tfr.mkdtemp(), 'off.txt')
    t(funnel_brake(59.3, off_path=_rel)[0] is True, 'FUNNEL-RELEASE: no release file: the brake holds as before')
    with open(_rel, 'w', encoding='utf-8') as _f:
        _f.write('phones idle')
    t(funnel_brake(59.3, off_path=_rel) == (False, 'released by the lead (phones idle): supply runs'),
      'FUNNEL-RELEASE: the release file opens every door and says why')
    # CARD-MOVES-KINDS: a busy card on other work is a wait, not a stall; an idle card with work waiting stays RED
    hr = [{'t': 10000 - 60 * i, 'mean': 50.0, 'kinds': ['hunt']} for i in range(10)]
    t(card_held(10000, rows=hr) == ('hunt', 50.0, 10), 'CARD-MOVES-KINDS: a card held by a hunt at 50 % is named as held')
    t(card_held(10000, rows=[dict(r, mean=2.0) for r in hr]) is None and card_held(10000, rows=hr[:3]) is None,
      'CARD-MOVES-KINDS: an idle card (2 %) or too few minutes on record is not "held": the stall stays RED')
    # FUNNEL-BALANCE: the queue in days at the judged pace (11-22: 2,498 arms, 36 judged on 11-21 -> about 70 days)
    t0 = 1795310000
    d, per = stage2_days(2498, [t0 - 3600 * h for h in range(36)] + [t0 - 9 * 86400], t0)
    t(per == round(36 / 7.0, 1) and d == round(2498 / (36 / 7.0), 1), 'the queue in days at the 7-day judged pace; a row older than 7 days does not count')
    t(stage2_days(10, [], t0) == (None, 0.0), 'nothing judged in 7 days: no days figure (the meter says so in words)')
    t(stage2_days(0, [], t0) == (0.0, 0.0) and stage2_days(0, [t0 - 3600], t0)[0] == 0.0,
      'S2-EMPTY: no arm waits -> 0 days of queue (GREEN), never the None that reads RED')
    run_days = [t0 - 3600 * h for h in range(36)]                  # the card ran the last 36 h only (2 slices)
    d2, per2 = stage2_days(2498, run_days, t0, active_ats=run_days + [t0 - 3600 * 40])
    run_on = 1 + 13 / 24.0                                         # STAGE2-DAY-FRACTION: 24 rows = 1 day, 13 rows = 13/24
    t(per2 == round(36 / run_on, 1) and d2 == round(2498 / (36 / run_on), 1),
      'STAGE2-ACTIVE-DAYS: a 24 h slice with no stage-2 row at all (the card off) is not a day that judged nothing')
    # STAGE2-DAY-FRACTION: the 11-24 04:02Z reading - 953, 419, 284, 6, 0, 0 and 12 rows in the seven slices
    slices = [953, 419, 284, 6, 0, 0, 12]
    acts = [t0 - k * 86400 - 60 - i for k, n in enumerate(slices) for i in range(n)]
    t(abs(stage2_active_days(acts, t0) - (3 + 6 / 24.0 + 12 / 24.0)) < 1e-9
      and abs(stage2_active_days(acts + [t0 - 3 * 86400 - 999], t0) - stage2_active_days(acts, t0) - 1 / 24.0) < 1e-9,
      'STAGE2-DAY-FRACTION: a slice counts the share of a running day its rows show (6 rows 0.25, 12 rows 0.5), so one more '
      'row moves the pace by 1/24 of a day, never a whole one (19.8 -> 25.1 days on 11-24)')
    t(stage2_days(2498, run_days, t0, active_ats=[])[1] == round(36 / 7.0, 1),
      'STAGE2-ACTIVE-DAYS: no activity record at all falls back to the 7-day pace, never a division by zero')
    sweep = [{'stage': 'monthly', 'arm': 'CS_X%d' % i, 'layer': ''} for i in range(228)]
    named = [{'stage': 'monthly', 'arm': 'boll_w_%d_hi' % i, 'layer': 'boll_w_%d_hi' % i} for i in range(56)]
    other = [{'stage': 'monthly', 'arm': a, 'layer': 'x_hi'} for a in ('NT~a~1', 'XC~DOGE3mW_C~TRUNK_1', 'RH~FDW2', 'SHIP_TRUNK_1')] \
        + [{'stage': 'weekly', 'arm': 'y_hi', 'layer': 'y_hi'}, {'stage': 'monthly', 'arm': 'n1', 'layer': 'nullz01_hi'}]
    t(sum(1 for r in sweep + named + other if funnel_row(r)) == 56,
      'FUNNEL-PACE-NAMED: a knob sweep (empty layer), twins, cross, retro, ship and weekly rows never count as the queue\'s pace '
      '(11-22: 232 of 288 rows were one sweep; 56 named rows = 8.0 a day)')
    # FUNNEL-BRAKE: the meter's one action - while stage 2 holds more than RED (14) days, no NEW layer card or round
    t(funnel_brake(59.0)[0] is True and 'no new layer card' in funnel_brake(59.0)[1],
      'BRAKE: 59 days of queue holds new layer cards (the measured 59) and says what it holds')
    t(funnel_brake(STAGE2_RED_D)[0] is False, 'BRAKE: exactly 14 days still supplies (strictly above RED holds)')
    t(funnel_brake(2.0)[0] is False and 'released' in funnel_brake(2.0)[1], 'BRAKE: 2 days releases: the cards go')
    t(funnel_brake(None) == (False, 'no meter reading: supply runs') and funnel_brake('x')[0] is False,
      'BRAKE: a blind or unreadable meter never stops the supply (fail-open)')
    # RESEARCH-POSTING: three ticks that minted research cards and posted none read RED (the 11-22 12:56Z-15:28Z shape)
    import tempfile
    td = tempfile.mkdtemp()
    lp = os.path.join(td, 'loop2.log')
    base = 1795359600                                               # 2026-11-22T12:20:00Z
    with open(lp, 'w', encoding='utf-8') as f:
        for i, (a, b) in enumerate([(4, 7), (0, 10), (0, 7), (0, 7)]):
            f.write('%s %d of %d research cards queued (0 of 0 card(s) posted)\n'
                    % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(base + 1800 * i)), a, b))
    r = m_research(base + 1800 * 3 + 60, lp)[0]
    t(r['state'] == RED and '10/7/7' in r['why'], 'RESEARCH-POSTING: 3 ticks that minted cards and posted none read RED')
    with open(lp, 'a', encoding='utf-8') as f:
        f.write('%s 15 of 15 research cards queued\n' % time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(base + 1800 * 4)))
    t(m_research(base + 1800 * 4 + 60, lp)[0]['state'] == GREEN, 'RESEARCH-POSTING: one tick that posts reads GREEN')
    t(m_research(base + 1800 * 4 + 3 * 3600, lp)[0]['state'] == AMBER, 'RESEARCH-POSTING: no line in 2 h reads AMBER')
    # BROADCAST: the outside view decides; a phone that streams to a channel that is not live is RED; the cache spares quota
    import tempfile as _tf
    bc = os.path.join(_tf.mkdtemp(), 'yt.json')
    calls = []
    r = m_broadcast(1000.0, bc, check=lambda: calls.append(1) or ('NOT LIVE', 'no live broadcast'), streaming=['phone_s23'])[0]
    t(r['state'] == RED and 'phone_s23 streams' in r['why'], 'BROADCAST: a phone streaming to a channel that is not live reads RED')
    m_broadcast(1000.0 + 60, bc, check=lambda: calls.append(1) or ('LIVE', ''), streaming=['phone_s23'])
    t(len(calls) == 1, 'BROADCAST: a reading inside 15 min reuses the cache (100 quota units a call)')
    t(m_broadcast(1000.0 + 901, bc, check=lambda: ('LIVE', 'x'), streaming=[])[0]['state'] == GREEN
      and m_broadcast(5000.0, bc, check=lambda: ('UNKNOWN', 'no key'), streaming=['p'])[0]['state'] == AMBER,
      'BROADCAST: LIVE is green; UNKNOWN is amber, never a dead stream')
    pj = os.path.join(tempfile.mkdtemp(), 'pj_state.json')

    def pj_state(**m):
        with open(pj, 'w', encoding='utf-8') as f:
            json.dump({'pj_meter': m}, f)
        return m_phone_judge(0, pj)[0]
    t(pj_state(answered=40, plants_answered=3, plants_caught=0)['state'] == GREEN
      and pj_state(answered=60, plants_answered=12, plants_caught=4, call_share=0.9)['state'] == RED
      and pj_state(answered=60, plants_answered=12, plants_caught=7, call_share=0.9)['state'] == AMBER
      and pj_state(answered=60, plants_answered=12, plants_caught=11, call_share=0.9)['state'] == GREEN
      and pj_state(answered=60, plants_answered=12, plants_caught=11, call_share=0.5)['state'] == AMBER,
      'PHONE-JUDGE: under 10 plants is not read; under half caught is RED; a low call share is a card bug (AMBER)')
    t(pj_state(answered=60, plants_answered=12, plants_caught=12, call_share=0.9, clean_answered=12,
               clean_passed=0)['state'] == RED
      and pj_state(answered=60, plants_answered=12, plants_caught=11, call_share=0.9, clean_answered=12,
                   clean_passed=11)['state'] == GREEN,
      'PJ-YOUDEN: a phone that flags every card (all plants caught, no clean passed) is RED; both kinds right is GREEN')
    _sl = ['shard 0 on the card in 62.0 s (card busy 25.0 s)'] * 4 + \
          ['shard 0 on the card in 71.0 s (card busy ?: the NVML meter is not ok in this process)'] * 8 + ['noise']
    _n, _dead, _r = shard_health(_sl)
    _tmp = os.path.join(tempfile.mkdtemp(), 'rsi.log')
    with open(_tmp, 'w', encoding='utf-8') as _f:
        _f.write('\n'.join(_sl) + '\n')
    _m = m_shard_meter(path=_tmp)[0]
    with open(_tmp, 'w', encoding='utf-8') as _f:
        _f.write('\n'.join(['shard 1 on the card in 64.0 s (card busy 25.5 s)'] * 10) + '\n')
    _g = m_shard_meter(path=_tmp)[0]
    t(_n == 12 and abs(_dead - 8 / 12.0) < 1e-9 and abs(_r - 25.0 / 62.0) < 1e-9 and _m['state'] == RED and _g['state'] == GREEN,
      'SHARD-METER-HEALTH: 8 of 12 shards with a dead NVML meter (11-23) is RED; all live is GREEN')
    tdm = os.path.join(tempfile.mkdtemp(), 'loop2_state.json')
    with open(tdm, 'w', encoding='utf-8') as f:
        json.dump({'batches': {
            'b_od': {'state': 'running', 'arms': {'NT~g_lo~1': {}, 'NT~g_lo~2': {}}, 'runs': {'NT~g_lo~1': '96795380887'}},
            'b_mix': {'state': 'running', 'arms': {'g_lo': {}, 'NT~g_lo~1': {}}, 'runs': {'NT~g_lo~1': '96795300001'}},
            'b_done': {'state': 'read', 'arms': {'NT~x~1': {}}, 'runs': {'NT~x~1': '96795300002'}}}}, f)
    t(_on_demand_twin_runs(tdm) == {'96795380887'},
      'TWIN-METER-DEMAND: a running twins-only batch is a winner\'s gate (not waste); a mixed or read batch is not')
    ih = idle_holders([('java.exe', 'java -cp x org.gradle.launcher.daemon.bootstrap.GradleDaemon 8.7', 1178, 4000),
                       ('java.exe', 'java -cp x org.jetbrains.kotlin.daemon.KotlinCompileDaemon --daemon', 662, 4000),
                       ('java.exe', 'java -jar some_tool.jar', 900), ('AWPerformance.SCSubAgent.exe', '', 2952),
                       ('python.exe', 'gpu_score_arm.py serve-run', 798)])
    t(ih['build'] == 1840 and ih['vendor'] == 2952 and len(ih['names']) == 3,
      'IDLE-RAM-HOLDERS: Gradle and Kotlin daemons count as build, the Alienware agent as vendor; other java and work do not')
    _ia = idle_holders([('java.exe', 'java org.gradle.launcher.daemon.bootstrap.GradleDaemon 8.7', 414, 180),
                        ('java.exe', 'java org.jetbrains.kotlin.daemon.KotlinCompileDaemon', 454, 300),
                        ('java.exe', 'java org.gradle.launcher.daemon.bootstrap.GradleDaemon 8.7', 600, 4000)])
    t(_ia['build'] == 600 and len(_ia['names']) == 1,
      'DAEMON-AGE: build daemons 3 and 5 min old are a running build, not idle; one over 30 min idle counts')
    # EMPTY-SHARDS: the 11-23 forward shape (BEFORE/AFTER, every start skipped) is RED by sender; a layer run with finals is not
    fr = tempfile.mkdtemp()
    for rid, args, arms, skipped in (
            ('96795411417', ['--arms', '{"BEFORE": {}, "AFTER": {}}', '--min-months', '12'],
             {'BEFORE': [], 'AFTER': []}, {'2026-11-09': 'window under 12.0 months'}),
            ('96795413316', ['--arms', '{"x_lo": {"B4L_LOOP_LAYER": "a.csv"}}', '--arm-plan', '{}'],
             {'x_lo': [{'start': '2023-08-01', 'final': 2313.5}]}, {})):
        for shard in range(6):
            os.makedirs(os.path.join(fr, rid, str(shard), 'files'))
            with open(os.path.join(fr, rid, str(shard), 'files', 'multistart_XRP3mW_C.json'), 'w', encoding='utf-8') as f:
                json.dump({'arms': arms, 'skipped_starts': skipped}, f)
        with open(os.path.join(fr, rid, 'JOB.json'), 'w', encoding='utf-8') as f:
            json.dump({'args': args}, f)
    # STALE-CANDLES: the planted forward shards carry no candle_last (not judged); a forward shard on the May file is RED,
    # a layer shard cut at its own --end 2025-11-02 is not
    t(stale_verdict('2026-05-06', None, '2026-11-21') is True and stale_verdict('2025-11-02', '2025-11-02', '2026-11-21') is False
      and stale_verdict('2026-11-21', None, '2026-11-21') is False and stale_verdict(None, None, '2026-11-21') is None,
      'STALE-CANDLES: May candles for a run that meant the 11-21 release are stale; a run cut at its own --end is not')
    os.makedirs(os.path.join(fr, '96795469048', '0', 'files'))
    with open(os.path.join(fr, '96795469048', 'JOB.json'), 'w', encoding='utf-8') as f:
        json.dump({'args': ['--arms', '{"BEFORE": {}}', '--starts', '2026-11-09']}, f)
    with open(os.path.join(fr, '96795469048', '0', 'files', 'multistart_NEAR9mT_C.json'), 'w', encoding='utf-8') as f:
        json.dump({'arms': {'BEFORE': []}, 'candle_last': '2026-05-06 23:51:00+00:00'}, f)
    sc = m_stale_candles(time.time(), root=fr, release='2026-11-21')[0]
    t(sc['state'] == RED and sc['value'] == 1 and 'NEAR9mT_C to 2026-05-06' in sc['why'],
      'STALE-CANDLES: the 11-23 NEAR 9m forward shard on May candles is RED and named by tag (red on master: no meter)')
    __import__('shutil').rmtree(os.path.join(fr, '96795469048'), ignore_errors=True)
    es = m_empty_shards(time.time(), root=fr)[0]
    t(es['state'] == RED and es['facts']['by_sender'] == {'forward': [12, 12], 'loop_v2 layer': [0, 6]}
      and 'worst forward' in es['why'] and 'window under 12.0 months' in es['why'],
      'EMPTY-SHARDS: 12 of 12 forward shards with no final is RED and names the skip; 6 layer shards with finals are clean')
    # ONE-PLACE: a fresh catalog with no stale checkout is GREEN; stale ones are AMBER and named oldest first; an old catalog
    # (its job died) or none at all is RED
    cdir = tempfile.mkdtemp()
    cp = os.path.join(cdir, 'catalog.json')
    json.dump({'stale_checkouts': [], 'loose': [{'path': '~/x'}]}, open(cp, 'w', encoding='utf-8'))
    g1 = m_one_place(time.time(), cp)[0]
    json.dump({'stale_checkouts': [{'system': 'app', 'path': '~/a', 'lags_days': 3.0, 'owner': 'site'},
                                   {'system': 'app', 'path': '~/b', 'lags_days': 43.0, 'owner': None}], 'loose': []}, open(cp, 'w', encoding='utf-8'))
    a1 = m_one_place(time.time(), cp)[0]
    os.utime(cp, (time.time() - 3 * 3600, time.time() - 3 * 3600))
    r1 = m_one_place(time.time(), cp)[0]
    r2 = m_one_place(time.time(), os.path.join(cdir, 'none.json'))[0]
    t(g1['state'] == GREEN and '1 loose' in g1['why'] and a1['state'] == AMBER and a1['value'] == 2
      and a1['why'].index('~/b') < a1['why'].index('~/a') and r1['state'] == RED and r2['state'] == RED,
      'ONE-PLACE: a fresh catalog with no stale checkout is GREEN; stale checkouts AMBER, oldest first; an old or missing catalog RED')
    __import__('shutil').rmtree(cdir, ignore_errors=True)
    # SHARDS-RECOVERED: the 11-26 shape - the same sender's later shards (10, after the empty ones) all have a final:
    # recovered, named with its count, not judged; 9 clean after is not enough and stays RED
    old_t = time.time() - 3600
    for root_, dirs_, files_ in os.walk(fr):
        for fn in files_:
            if fn.startswith('multistart_'):
                os.utime(os.path.join(root_, fn), (old_t, old_t))
    rid = '96795999999'
    with open(os.path.join(fr, rid + '.job'), 'w', encoding='utf-8'):
        pass
    os.makedirs(os.path.join(fr, rid))
    with open(os.path.join(fr, rid, 'JOB.json'), 'w', encoding='utf-8') as f:
        json.dump({'args': ['--arms', '{"BEFORE": {}, "AFTER": {}}', '--min-months', '12']}, f)
    for shard in range(5):
        os.makedirs(os.path.join(fr, rid, str(shard), 'files'))
        with open(os.path.join(fr, rid, str(shard), 'files', 'multistart_XRP3mW_C.json'), 'w', encoding='utf-8') as f:
            json.dump({'arms': {'BEFORE': [{'start': '2026-11-09', 'final': 500.0}]}}, f)
    es9 = m_empty_shards(time.time(), root=fr)[0]
    with open(os.path.join(fr, rid, '0', 'files', 'multistart_XRP3mW_C.json'), 'w', encoding='utf-8') as f:
        json.dump({'arms': {'BEFORE': [{'start': '2026-11-09', 'final': 500.0}], 'AFTER': [{'start': '2026-11-09', 'final': 501.0}]}}, f)
    for shard in range(1, 5):
        with open(os.path.join(fr, rid, str(shard), 'files', 'multistart_XRP3mW_C.json'), 'w', encoding='utf-8') as f:
            json.dump({'arms': {'BEFORE': [{'start': '2026-11-09', 'final': 500.0}], 'AFTER': [{'start': '2026-11-09', 'final': 501.0}]}}, f)
    es10 = m_empty_shards(time.time(), root=fr)[0]
    t(es9['state'] == RED and es10['state'] == GREEN and 'forward 12/22 (recovered: 10 clean since' in es10['why'],
      'SHARDS-RECOVERED: 10 clean shards after the last empty one make a sender recovered and named; 5 are not enough')
    __import__('shutil').rmtree(fr, ignore_errors=True)
    # SHIP-STALL: an entry loaded at 06:30Z and unshipped at 14:00Z is RED by tag; a shipped one and one not yet loaded are not
    sd2 = tempfile.mkdtemp()
    qp, sp = os.path.join(sd2, 'q.json'), os.path.join(sd2, 's.json')
    json.dump({'entries': [{'tag': 'NEAR1mSWP', 'at': '2026-11-22T15:24:52Z', 'row': 'NEAR1mSWP|a'},
                           {'tag': 'DOGE3mSWP', 'at': '2026-11-22T15:24:53Z', 'row': 'DOGE3mSWP|b'},
                           {'tag': 'ADA3mSWP', 'at': '2026-11-23T09:00:00Z', 'row': 'ADA3mSWP|c'}]}, open(qp, 'w', encoding='utf-8'))
    json.dump({'NEAR1mSWP|a': {'stage': 'queued_restart'}, 'DOGE3mSWP|b': {'stage': 'shipped'}}, open(sp, 'w', encoding='utf-8'))
    t14 = calendar.timegm((2026, 11, 23, 14, 0, 0, 0, 0, 0))
    hp = os.path.join(sd2, 'h.json')
    json.dump({'OTHER': {'mark': 'x'}}, open(hp, 'w', encoding='utf-8'))
    bp0 = os.path.join(sd2, 'b0.json')
    json.dump([], open(bp0, 'w', encoding='utf-8'))
    ss = m_ship_stall(t14, qp, sp, hp, bp0)[0]
    ss2 = m_ship_stall(calendar.timegm((2026, 11, 23, 8, 0, 0, 0, 0, 0)), qp, sp, hp, bp0)[0]
    json.dump({'NEAR1mSWP': {'mark': 'queue:2026-11-22T15:24:52Z'}}, open(hp, 'w', encoding='utf-8'))
    bp = os.path.join(sd2, 'b.json')
    json.dump([{'candidate': 'x'}], open(bp, 'w', encoding='utf-8'))
    t(m_ship_stall(t14, qp, sp, hp, bp)[0]['state'] == GREEN, 'SHIP-STALL: a hand mark in shipped.json counts as marked')
    json.dump({}, open(hp, 'w', encoding='utf-8'))
    json.dump([{'candidate': 'a', 'live': 'queue:2026-11-22T15:24:52Z'}], open(bp, 'w', encoding='utf-8'))
    t(m_ship_stall(t14, qp, sp, hp, bp)[0]['state'] == GREEN, 'SHIP-STALL: the scoreboard row live mark counts as marked')
    t(ss['state'] == RED and ss['value'] == 1 and 'NEAR1mSWP 7.5 h late (queued_restart)' in ss['why'] and ss2['state'] == GREEN,
      'SHIP-STALL: a queued ship unmarked 7.5 h after the 06:30Z load is RED by tag; shipped, not-yet-loaded and 1.5 h late are not')
    # SHIP-STALL-ROW-FORM (QUEUE-CLOSE-REPORT, row t_2611300939039dd74a): the queue names a T_C row bare ('auto: gpu-...')
    # while autoship's state keys it '<tag>|auto: ...'; on 11-30 the meter wrote '(no row)' for NEAR3mW_C although its
    # stage WAS queued_restart. Either form finds the stage, and the why line names it.
    json.dump({'entries': [{'tag': 'NEAR3mW_C', 'at': '2026-11-29T18:58:02Z', 'row': 'auto: gpu-NEAR3mW_C-73edcd2d'}]},
              open(qp, 'w', encoding='utf-8'))
    json.dump({'NEAR|auto: gpu-NEAR3mW_C-73edcd2d': {'stage': 'queued_restart'}}, open(sp, 'w', encoding='utf-8'))
    json.dump({}, open(hp, 'w', encoding='utf-8'))
    fx = m_ship_stall(calendar.timegm((2026, 11, 30, 14, 0, 0, 0, 0, 0)), qp, sp, hp, bp0)[0]
    t(fx['state'] == RED and 'NEAR3mW_C' in fx['why'] and 'queued_restart' in fx['why'] and 'no row' not in fx['why'],
      'SHIP-STALL: the tag-prefixed state key finds the stage (the bare queue row read "(no row)" on 11-30)')
    # two coins can key the same row name: the key whose prefix is the entry's tag wins, even when the other coin's came
    # first in the state file - a stall reported against the wrong coin's stage is a wrong reading
    json.dump({'entries': [{'tag': 'NEAR3mW_C', 'at': '2026-11-29T18:58:02Z', 'row': 'auto: gpu-NEAR3mW_C-73edcd2d'}]},
              open(qp, 'w', encoding='utf-8'))
    json.dump({'DOGE|auto: gpu-NEAR3mW_C-73edcd2d': {'stage': 'shipped'},
               'NEAR|auto: gpu-NEAR3mW_C-73edcd2d': {'stage': 'queued_restart'}}, open(sp, 'w', encoding='utf-8'))
    fx = m_ship_stall(calendar.timegm((2026, 11, 30, 14, 0, 0, 0, 0, 0)), qp, sp, hp, bp0)[0]
    t(fx['state'] == RED and 'queued_restart' in fx['why'] and 'shipped' not in fx['why'],
      'SHIP-STALL: the state key matching the entry\'s own tag beats another coin\'s key of the same row')
    # the exact key the queue names is the answer even when a shorter coin prefix ('NEAR' for 'NEAR3mW_C') also matches
    json.dump({'entries': [{'tag': 'NEAR3mW_C', 'at': '2026-11-29T18:58:02Z',
                            'row': 'NEAR3mW_C|auto: gpu-NEAR3mW_C-73edcd2d'}]}, open(qp, 'w', encoding='utf-8'))
    json.dump({'NEAR|auto: gpu-NEAR3mW_C-73edcd2d': {'stage': 'shipped'},
               'NEAR3mW_C|auto: gpu-NEAR3mW_C-73edcd2d': {'stage': 'queued_restart'}}, open(sp, 'w', encoding='utf-8'))
    fx = m_ship_stall(calendar.timegm((2026, 11, 30, 14, 0, 0, 0, 0, 0)), qp, sp, hp, bp0)[0]
    t(fx['state'] == RED and 'queued_restart' in fx['why'] and 'shipped' not in fx['why'],
      'SHIP-STALL: the exact state key the queue names beats a shorter coin prefix of the same row')
    qp2 = os.path.join(sd2, 'q2.json')
    json.dump({'entries': [{'tag': 'XRP3hT', 'at': '2026-11-23T02:00:00Z', 'row': 'XRP3hT|x'}]}, open(qp2, 'w', encoding='utf-8'))
    t(m_ship_stall(calendar.timegm((2026, 11, 23, 9, 30, 0, 0, 0, 0)), qp2, sp, {}, bp0)[0]['state'] == RED,
      'SHIP-STALL-EDGE: an unmarked ship 3 h past the 06:30Z load is late (the line is 2 h, not 4 - the 7.5 h case alone cannot see it)')
    # HLEV-SWAP-CHECK: the same file is GREEN; a different one 5 days after the renewal is RED, 3 h after it AMBER
    vp = os.path.join(tempfile.mkdtemp(), 'v.json')
    json.dump({'handoff': '~/handoffs/engine/hlev_all5_20261118/hlev_models_20261118_all5.json on the box', 'fitted': '2026-11-18T22:28:02Z'},
              open(vp, 'w', encoding='utf-8'))
    t5 = calendar.timegm((2026, 11, 23, 22, 0, 0, 0, 0, 0))
    hs = m_hlev_swap(t5, vp, 'hlev_models_20261112_all5.json')[0]
    t(hs['state'] == RED and 'hlev_models_20261112_all5.json' in hs['why']
      and m_hlev_swap(t5, vp, 'hlev_models_20261118_all5.json')[0]['state'] == GREEN
      and m_hlev_swap(calendar.timegm((2026, 11, 19, 1, 30, 0, 0, 0, 0)), vp, 'hlev_models_20261112_all5.json')[0]['state'] == AMBER,
      'HLEV-SWAP-CHECK: the bot on an old models file 5 days after the renewal is RED, 3 h after AMBER, the newest file GREEN')
    _empty = {'counts': {'book_rows': 162, 'listed': 0}, 'window': 'the batch was made with door arguments',
              'not_listed': [{'why': 'retired'}, {'why': 'not tested yet'}, {'why': 'not tested yet'}]}
    _ap0 = m_approved_list(t5, lambda: _empty)[0]
    _ap1 = m_approved_list(t5, lambda: {'counts': {'book_rows': 162, 'listed': 4}, 'not_listed': []})[0]
    _apm = m_approved_list(t5, lambda: {'counts': {'book_rows': 162, 'listed': 0}, 'window': 'no Book batch: its folder holds no index.json', 'not_listed': []})[0]
    t(_apm['state'] == RED and 'no Book batch: its folder holds no index.json (' in _apm['why'] and 'door arguments' not in _apm['why'],
      'APPROVED-LIST: a missing Book batch is RED and its why names the folder (red: the false door-arguments reason)')

    def _boom():
        raise ValueError('no json')
    t(_ap0['state'] == RED and '0 of 162' in _ap0['why'] and 'door arguments' in _ap0['why'] and 'not tested yet x2' in _ap0['why']
      and _ap1['state'] == GREEN and _ap1['value'] == 4
      and m_approved_list(t5, _boom)[0]['state'] == AMBER
      and m_approved_list(t5, lambda: {'counts': {'book_rows': 0, 'listed': 0}})[0]['state'] == AMBER,
      'APPROVED-LIST: 0 of 162 Book rows listed for a new user is RED with the reasons, 4 listed GREEN, an unreadable list AMBER')
    # LIVE-TREE-LAG plant: timed from the reflog tip the tree first lacked, not from a commit's own date
    _lt_run = lambda tips: (lambda args, repo: (['b2', 'b1'] if args[0] == 'rev-list' else tips))
    _ltr = m_live_tree(10000, '.', _lt_run(['b2 origin/master@{9900}', 'b1 origin/master@{6000}', 'a0 origin/master@{5000}']))[0]
    _lta = m_live_tree(10000, '.', _lt_run(['b2 origin/master@{9900}', 'a0 origin/master@{5000}']))[0]
    _ltg = m_live_tree(10000, '.', lambda args, repo: [] if args[0] == 'rev-list' else ['a0 origin/master@{5000}'])[0]
    t(_ltr['state'] == RED and _ltr['value'] == 2 and '66 min' in _ltr['why'] and _lta['state'] == AMBER and _ltg['state'] == GREEN,
      'LIVE-TREE-LAG: 2 behind since a tip 66 min old is RED, a tip 1 min old AMBER, nothing behind GREEN')
    import tempfile as _tf
    _ld = os.path.join(_tf.mkdtemp(), 'LIVE_LOOP.data.js')

    def _live(secs):
        with open(_ld, 'w', encoding='utf-8') as f:
            f.write('window.B4L_LIVE = ' + json.dumps({'sections': secs}) + ';')
        return m_live_stale(t5, _ld)[0]
    gh = {'ok': False, 'why': 'GitHub is off since 11-14 (gh_down.gh_off): the runner rooms are retired'}
    ls_red = _live({'gain': {'alive': False, 'inputs': [gh]}, 'sizing': {'alive': False, 'inputs': [gh]},
                    'key_table': {'alive': False, 'inputs': [gh]}, 'ships': {'alive': True, 'inputs': []}})
    ls_amb = _live({'rsi': {'alive': False, 'inputs': [{'ok': False, 'why': 'not written in 1.8 h (its cadence 60 min)'}]},
                    'ships': {'alive': True}})
    t(ls_red['state'] == RED and ls_red['value'] == 3 and 'GitHub is off' in ls_red['why'] and 'ships' not in ls_red['why']
      and ls_amb['state'] == AMBER and 'not written in 1.8 h' in ls_amb['why'] and _live({'a': {'alive': True}})['state'] == GREEN,
      'LIVE-STALE: three dead live-page sections are RED with their reasons, one is AMBER, all alive GREEN (the 11-23 audit)')
    _slow = {'alive': False, 'why': 'world agents not readable: agents: not readable (no answer in 25 s)'}
    ls_fl = _live({'agents': dict(_slow, dead_runs=1), 'chain': dict(_slow, dead_runs=2), 'flow': dict(_slow, dead_runs=1),
                   'ships': {'alive': True, 'dead_runs': 0}})
    ls_dd = _live({'agents': dict(_slow, dead_runs=3), 'chain': dict(_slow, dead_runs=4), 'flow': dict(_slow, dead_runs=9)})
    t(ls_fl['state'] == AMBER and ls_fl['value'] == 0 and 'FLICKER' in ls_fl['why'] and 'agents (1 round' in ls_fl['why']
      and ls_dd['state'] == RED and ls_dd['value'] == 3,
      'DEAD-STREAK: three sections that missed 1-2 rounds (a slow hub read in a test run) are an AMBER flicker, not RED; '
      'the same three missing 3+ rounds in a row are RED dead (red before: one slow round read RED 6 at 12:08 PM local)')
    # SHED-PAUSED (engine 11-29 03:05Z): three sections fed only by gpu_coin_loop.py, its job paused by load_shed -> AMBER
    # PAUSED, 0 dead; the job just off -> RED 3; a section error, or one input whose writer still runs, keeps a section dead
    _sd = _tf.mkdtemp()
    _sj, _sm = os.path.join(_sd, 'jobs.json'), os.path.join(_sd, 'map.json')
    _sr = 'writer not in any enabled job or host step (tools/gpu_coin_loop.py)'
    with open(_sm, 'w', encoding='utf-8') as f:
        json.dump({'entries': [{'kind': 'feeds', 'dead_links': [
            {'source': 'st', 'reason': _sr, 'writer': 'tools/gpu_coin_loop.py'},
            {'source': 'old', 'reason': 'source older than cadence', 'writer': 'tools/gpu_coin_loop.py'}]}]}, f)
    _si = {'name': 'st', 'ok': False, 'why': 'dead link: ' + _sr}
    _ss = {s: {'alive': False, 'inputs': [_si], 'why': 'st: dead link: ' + _sr} for s in ('chain', 'gpu_loop', 'world')}

    def _shed(why_paused, secs):
        with open(_sj, 'w', encoding='utf-8') as f:
            json.dump({'jobs': [{'name': 'forge_gpu_coin_loop', 'enabled': False, 'why_paused': why_paused,
                                 'argv': ['{PY}', '-u', 'tools/gpu_coin_loop.py', '--once']}]}, f)
        _live(secs)
        return m_live_stale(t5, _ld, jobs=_sj, map_path=_sm)[0]
    sh_p, sh_d = _shed('load_shed.py: CPU >= 85 % for 3 min', _ss), _shed(None, _ss)
    sh_r = _shed('RETIRED (engine 11-20): burn-era job, replaced', _ss)
    sh_e = _shed('load_shed.py: CPU >= 85 % for 3 min', dict(_ss, chain={'alive': False, 'inputs': [_si],
                                                                          'why': 'chain skipped: past 90 s; st: dead link'}))
    sh_m = _shed('load_shed.py: CPU >= 85 % for 3 min', dict(_ss, world={'alive': False, 'inputs': [
        _si, {'name': 'old', 'ok': False, 'why': 'not written in 3 h'}]}))
    t(sh_p['state'] == AMBER and sh_p['value'] == 0 and sh_p.get('paused') is True
      and 'paused by load_shed: load_shed.py: CPU >= 85 % for 3 min' in sh_p['why']
      and sh_d['state'] == RED and sh_d['value'] == 3 and not sh_d.get('paused')
      and sh_r['state'] == RED and sh_r['value'] == 3
      and sh_e['value'] == 1 and sh_e['why'].startswith('1 of 3') and 'chain' in sh_e['why'].split(' - ')[0]
      and sh_m['value'] == 1 and 'world' in sh_m['why'].split(' - ')[0],
      'SHED-PAUSED: a section whose only writer load_shed paused is AMBER PAUSED with the why, never RED; the job just off '
      'or RETIRED reads dead; a section error or a writer the map did not mark for its writer keeps the section dead')
    for _p in (_sj, _sm):
        os.remove(_p)
    os.rmdir(_sd)
    _mp = os.path.join(_tf.mkdtemp(), 'map.json')
    with open(_mp, 'w', encoding='utf-8') as f:
        json.dump({'entries': [{'kind': 'feeds', 'dead_links': [{'source': 'old_file', 'reason': 'writer retired'}]}]}, f)
    dl_red = m_dead_links(t5, _mp)[0]
    with open(_mp, 'w', encoding='utf-8') as f:
        json.dump({'entries': [{'kind': 'feeds', 'dead_links': []}]}, f)
    dl_grn = m_dead_links(t5, _mp)[0]
    t(dl_red['state'] == RED and dl_red['value'] == 1 and 'old_file' in dl_red['why']
      and dl_grn['state'] == GREEN and dl_grn['value'] == 0,
      'DEAD-LINKS: dead data-flow links from map.json are RED with names, 0 dead is GREEN')
    with open(_mp, 'w', encoding='utf-8') as f:
        json.dump({'entries': [{'kind': 'feeds', 'status': 'unread', 'note': 'feeds pass failed: ImportError', 'dead_links': []}]}, f)
    t(m_dead_links(t5, _mp)[0]['state'] == AMBER, 'LINK-MAP-LAND: a feeds pass that read no sections is AMBER, never GREEN')
    # DEAD-LINKS-LIVE (engine 11-26 00:4xZ, measured): the map is built every 6 h, so its 5:17 PM list kept the stage-2 log
    # (written 7:27 PM) and the gate readings (written 7:10 PM by the GPU loop's coin_hunt child) RED at 7:30 PM
    with open(_mp, 'w', encoding='utf-8') as f:
        json.dump({'entries': [{'kind': 'feeds', 'dead_links': [
            {'source': 'fresh_now', 'reason': 'source older than cadence (22.5 h > 1.5 h)'},
            {'source': 'still_old', 'reason': 'source older than cadence'},
            {'source': 'unreadable', 'reason': 'writer not in any enabled job'}]}]}, f)
    _ins = {'fresh_now': {'kind': 'job', 'path': 'a', 'cadence_s': 5400}, 'still_old': {'kind': 'job', 'path': 'b', 'cadence_s': 3600},
            'unreadable': {'kind': 'job', 'path': 'c', 'cadence_s': 3600}}
    _mt = {'a': t5 - 300, 'b': t5 - 7200, 'c': None}
    dl_live = m_dead_links(t5, _mp, inputs=_ins, mtime=lambda p: _mt.get(p))[0]
    t(dl_live['state'] == RED and dl_live['value'] == 2 and 'fresh_now' not in dl_live['why'].split(' - ')[0]
      and 'still_old' in dl_live['why'] and 'unreadable' in dl_live['why'] and 'alive now: fresh_now' in dl_live['why'],
      'DEAD-LINKS-LIVE: a link the map named dead whose file is inside its cadence NOW is alive; a still-old or unreadable one stays dead')
    with open(_mp, 'w', encoding='utf-8') as f:
        json.dump({'entries': [{'kind': 'feeds', 'dead_links': [{'source': 'fresh_now', 'reason': 'older than cadence'}]}]}, f)
    t(m_dead_links(t5, _mp, inputs=_ins, mtime=lambda p: _mt.get(p))[0]['state'] == GREEN,
      'DEAD-LINKS-LIVE: every listed link fresh now is GREEN, with the re-check named')
    # Exercise the same feed lookup as the scheduled meter, with file ages pinned for both outcomes.
    from unittest.mock import Mock, call, patch
    feed = types_ns(section_inputs=lambda: {'feed': [dict(_ins['fresh_now'], name='fresh_now')]},
                    _newest_mtime=Mock(return_value=_mt['a']))
    # DEAD-LINKS-AGREE (forge 11-27): recheck_dead asks the module's ONE predicate now; this fake pins the file reader, so
    # the predicate is wired to the pinned reader here. Its real rule (list paths, a missing file, a future mtime) is
    # proved against the real modules in tools/test_vitals.py's cross-reader test and in the feed's own selftest.
    feed.input_fresh_now = lambda spec, now, mtime=None: (
        bool(spec.get('path') and spec.get('cadence_s'))
        and (lambda at: at is not None and 0 <= now - at <= float(spec['cadence_s']))(
            (mtime or feed._newest_mtime)(spec['path'])))
    with patch.dict(sys.modules, live_loop_feed=feed), patch.object(sys, 'path', sys.path[:]):
        with patch.multiple(sys.modules[__name__], MAP_FILE=_mp, held_writers=lambda path: {}):
            dl_fresh = m_dead_links(t5)[0]
        t(dl_fresh['state'] == GREEN and dl_fresh['value'] == 0 and 'alive now: fresh_now' in dl_fresh['why'],
          'DEAD-LINKS-LIVE: the default meter rechecks and clears a fresh file using the live feed definition')

        feed._newest_mtime.reset_mock()
        feed._newest_mtime.return_value = _mt['b']
        dl_stale = m_dead_links(t5, _mp, recheck=True)[0]
        t(dl_stale['state'] == RED and dl_stale['value'] == 1 and feed._newest_mtime.call_args_list == [call('a')],
          'DEAD-LINKS-LIVE: an explicit recheck reads the feed file timestamp and keeps a stale link dead')
    # DEAD-LINKS-WRITER (Codex on 9062ccb8): a link the map marked for its WRITER (disabled, retired, in no enabled job) is
    # cleared only by a write AFTER the map was built - a writer disabled a minute ago leaves a file fresh for a cadence
    _wr = [{'source': 'w_since', 'reason': 'writer not in any enabled job or host step (coin_hunt.py)'},
           {'source': 'w_before', 'reason': 'writer disabled in jobs.json'}]
    _wi = {'w_since': {'kind': 'job', 'path': 'ws', 'cadence_s': 43200}, 'w_before': {'kind': 'job', 'path': 'wb', 'cadence_s': 43200}}
    _wm = {'ws': t5 - 1200, 'wb': t5 - 9000}                  # the map built 2 h ago: ws written after it, wb before it
    still_w, alive_w = recheck_dead(_wr, t5, inputs=_wi, mtime=lambda p: _wm.get(p), map_at=t5 - 7200)
    t(alive_w == ['w_since'] and [d['source'] for d in still_w] == ['w_before'],
      'DEAD-LINKS-WRITER: a writer-marked link clears only on a write after the map was built; one written before stays dead')
    # SUPPLY-GATE item 2 (forge 11-25, row t_261125015844e2f109): the seat meter. Red-first: each plant is the boundary
    # its rule decides - one waiting seat is AMBER, three are RED, a stale line is not a green supply, and a feed turned
    # off by the admin's own pause reads PAUSED (never RED to fix).
    _sw = os.path.join(_tf.mkdtemp(), 'free_flow.jsonl')

    def _ff(seats, at=None, extra=None):
        with open(_sw, 'w', encoding='utf-8') as f:
            f.write(json.dumps(dict({'at': at or time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                                     'awake_free': 3, 'open_free': 12, 'seat_wait': seats},
                                    **(extra or {}))) + '\n')
        return m_seat_wait(t5, _sw)[0]
    sw_grn, sw_amb, sw_red = _ff({}), _ff({'orion': 6.0}), _ff({'orion': 6.0, 'lyra': 9.0, 'vega': 11.0})
    sw_stale = _ff({'orion': 6.0}, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t5 - 2 * 3600)))
    sw_nofield = None
    with open(_sw, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t5)), 'open_free': 3}) + '\n')
    sw_nofield = m_seat_wait(t5, _sw)[0]
    sw_paused = paused_view([dict(sw_red)], {'engine_1000_feed': 'the admin paused the free fleet',
                                             'forge_feed': 'the admin paused the free fleet'})[0]
    t(sw_grn['state'] == GREEN and sw_grn['value'] == 0
      and sw_amb['state'] == AMBER and sw_amb['value'] == 1 and 'orion' in sw_amb['why']
      and sw_red['state'] == RED and sw_red['value'] == 3
      and sw_stale['state'] == AMBER and 'old' in sw_stale['why']
      and sw_nofield['state'] == RED and 'pre-dates' in sw_nofield['why']
      and sw_paused['state'] == AMBER and sw_paused.get('paused') is True and 'engine_1000_feed' in sw_paused['why']
      and 'seat_wait' in PAUSE_FED,
      'SUPPLY-GATE: seat_wait is GREEN at 0 waiting, AMBER at 1, RED at 3, a stale METER line is AMBER unreadable '
      '(never a green supply), a line without seat_wait is RED, and a paused feeder reads PAUSED')
    _pz = {'loop_v2_tick': 'PAUSED by engine (the admin)'}
    _rp = paused_view([{'name': 'research_posting', 'state': AMBER, 'why': 'no research posting line in 2 h'},
                       {'name': 'seat_wait', 'state': AMBER, 'why': 'polaris 23 min'}], dict(_pz, engine_1000_feed='x', forge_feed='x'))
    t(_rp[0].get('paused') is True and _rp[0]['why'].startswith('PAUSED (loop_v2_tick')
      and not _rp[1].get('paused') and _rp[1]['why'] == 'polaris 23 min'
      and not paused_view([{'name': 'research_posting', 'state': AMBER, 'why': 'w'}], {})[0].get('paused'),
      'PAUSE-AMBER: an AMBER fed only by a paused job reads PAUSED; seat_wait beside open cards stays a fault; no pause, no label')
    _tz = paused_view([{'name': 'trunk_moves', 'state': AMBER, 'why': 'the trunk last moved 48.3 h ago (watch at 48 h)'}], _pz)[0]
    t(_tz.get('paused') is True and _tz['why'].startswith('PAUSED (loop_v2_tick') and '48.3 h' in _tz['why']
      and not paused_view([{'name': 'trunk_moves', 'state': AMBER, 'why': 'w'}], {})[0].get('paused'),
      "TRUNK-PAUSED: the trunk's age reads PAUSED while the loop tick is off on the freeze, and keeps its reading; no pause, no label")
    # PLANTS (forge 11-24, row t_2611230659439144df): the six survivors of atlas's vitals mutate set
    # (atlas/current/audit/free-mutate-tools-vitals.md) are all one disease - the five rule_* meters were only ever driven
    # DEEP inside their bands, never at the boundary a `>` vs `>=` decides. Each plant below is that boundary, with a
    # hand-written input and its expected colour, and each was proven to go red the moment its mutant is applied.
    t(rule_duty(DUTY_CAP * 1.2, 1)[0] != RED and rule_duty(DUTY_CAP * 1.2 + 0.1, 1)[0] == RED
      and rule_duty(DUTY_CAP + DUTY_SLACK, 1)[0] == GREEN and rule_duty(DUTY_CAP + DUTY_SLACK + 0.1, 1)[0] == AMBER,
      'DUTY-CAP-EDGE (kills mutant M1; DUTY-CAP-TIGHT 12-01): a fifth over the cap exactly is not RED yet, a hair past it '
      'is; the cap plus its slack is GREEN, a hair past it AMBER')
    t(rule_duty(DUTY_LOW, 1)[0] == GREEN and rule_duty(DUTY_LOW - 0.1, 1)[0] == RED,
      'DUTY-LOW-EDGE (kills mutant M2): DUTY_LOW exactly is being used while runs wait, a hair under it the card is idle')
    t(rule_stall(STALL_MIN - 0.1, 1)[0] == GREEN and rule_stall(STALL_MIN, 1)[0] == RED,
      'STALL-EDGE (kills mutant M3): a hair under STALL_MIN has not stalled; the limit itself has (AUDIT-FIX 12-03: the '
      'old `>` read the limit itself GREEN)')
    t(rule_age(7.9, 4.0, 8.0, 'trunk')[0] == AMBER and rule_age(8.0, 4.0, 8.0, 'trunk')[0] == RED,
      'AGE-RED-EDGE (kills mutant M4): a hair under the red limit is AMBER; the limit itself is RED (AUDIT-FIX 12-03: the '
      'old `>` said AMBER "watch at the amber" at the red limit)')
    t(rule_share(0.59, 0.6, 'twins')[0] == GREEN and rule_share(0.6, 0.6, 'twins')[0] == RED,
      'SHARE-EDGE (kills mutant M5): a hair under the limit is GREEN; the limit itself is RED (AUDIT-FIX 12-03: the old '
      '`>` let an equal share read GREEN)')
    t(rule_seats(3, 6, 0)[0] == GREEN and rule_seats(2, 6, 0)[0] == RED,
      'SEATS-EDGE (kills mutant M6): half the seats at work meets SEATS_RED, under it is RED')
    # LEAD-SHARE (engine 11-26, row t_261126014438348578): the admin asked whether engine leads a team or builds
    # everything itself; the lander's own record says 52-64 % of every day's landings. The meter counts LANDED lines by
    # the ADMIN's day (local midnight, UTC-5), so the day boundary is part of the rule and is pinned here. The plants are
    # the four numbers the brief names (30 %, 31 %, 46 %, a 9-landing day) plus the traps: a thin day must never read
    # GREEN, the worse window decides the colour, a future line is not today's work, and only the top 4 senders are named.
    _lsd = _tf.mkdtemp()
    _ls = os.path.join(_lsd, 'land_events.jsonl')
    _lnow = calendar.timegm((2026, 11, 25, 20, 0, 0, 0, 0, 0))     # 20:00Z = 3 PM the admin's 11-25

    def _lands(full, today, extra=()):
        """[(agent, n)] for the last full local day (11-24) and for today so far (11-25), in the record's own line shape"""
        rows = []
        for day, groups in (('2026-11-24', full), ('2026-11-25', today)):
            for who, n in groups:
                for i in range(n):
                    rows.append({'at': '%sT13:%02d:%02dZ' % (day, i // 6, i % 6), 'kind': 'LANDED',
                                 'branch': '%s/work-%d' % (who, i), 'sha': '%012x' % len(rows), 'agent': who})
        rows.extend(extra)
        with open(_ls, 'w', encoding='utf-8') as f:
            for r in rows:
                f.write(json.dumps(r) + '\n')
        return m_lead_share(_lnow, _ls)[0]
    ls_30 = _lands([('engine', 3), ('forge', 4), ('atlas', 2), ('mira', 1)],
                   [('engine', 2), ('forge', 5), ('atlas', 2), ('mira', 1)])
    t(ls_30['facts']['share_state'] == GREEN and ls_30['value'] == 30.0,
      'LEAD-SHARE-EDGE: exactly 30 % of a day\'s landings is at the target, not over it (kills a > vs >= slip)')
    ls_31 = _lands([('engine', 31), ('forge', 40), ('atlas', 20), ('mira', 9)],
                   [('engine', 2), ('forge', 5), ('atlas', 2), ('mira', 1)])
    t(ls_31['facts']['share_state'] == AMBER and ls_31['value'] == 31.0,
      'LEAD-SHARE-31: one landing past the target (31 of 100) is AMBER, not GREEN')
    ls_46 = _lands([('engine', 46), ('forge', 30), ('atlas', 15), ('mira', 9)],
                   [('engine', 2), ('forge', 5), ('atlas', 2), ('mira', 1)])
    t(ls_46['facts']['share_state'] == RED and ls_46['value'] == 46.0,
      'LEAD-SHARE-46: past the amber bound (46 of 100) the meter is RED - a lead that lands half the code is not leading')
    ls_thin = _lands([('forge', 5), ('atlas', 4)], [('engine', 2), ('forge', 5), ('atlas', 2), ('mira', 1)])
    t(ls_thin['facts']['share_state'] == AMBER and 'too few to judge' in ls_thin['why'],
      'LEAD-SHARE-THIN: a day of 9 landings where engine landed NONE reads AMBER, never GREEN (an empty record is not leadership)')
    ls_worse = _lands([('engine', 1), ('forge', 9)], [('engine', 5), ('forge', 5)])
    t(ls_worse['facts']['share_state'] == RED and ls_worse['value'] == 50.0,
      'LEAD-SHARE-WORSE: a green last day (10 %) beside a red today (50 %) reads RED on today\'s number - the worse window decides')
    t(ls_46['state'] == GREEN and ls_46['facts']['share_state'] == RED and 'information only' in ls_46['target'],
      'LEAD-BY-SCORE: a day the leader built 46 % is information, never a fault - the meter is GREEN (no PROBLEM row), '
      'the old colour stays readable in facts.share_state (the admin 11-30: tasks go by score)')
    ls_day = _lands([], [('engine', 3), ('forge', 7)], extra=[
        {'at': '2026-11-25T04:59:59Z', 'kind': 'LANDED', 'branch': 'x/last-minute', 'sha': 'a1', 'agent': 'engine'},
        {'at': '2026-11-25T05:00:00Z', 'kind': 'LANDED', 'branch': 'x/first-minute', 'sha': 'a2', 'agent': 'forge'},
        {'at': '2026-11-25T21:00:00Z', 'kind': 'LANDED', 'branch': 'x/future', 'sha': 'a3', 'agent': 'engine'},
        {'at': '2026-11-24T13:00:00Z', 'kind': 'FIX', 'branch': 'x/fix', 'sha': 'a4', 'agent': 'engine'}])
    # the last full day (11-24 local) holds exactly one LANDED line (04:59:59Z is 11-24 23:59:59 the admin's time) and
    # today holds 11 (05:00:00Z onward is 11-25 local; the 21:00Z line is after the read, so it is not today's work)
    t(ls_day['facts']['last_full_day']['total'] == 1 and ls_day['facts']['last_full_day']['lead'] == 1
      and ls_day['facts']['today']['total'] == 11 and ls_day['facts']['today']['lead'] == 3,
      'LEAD-SHARE-DAY: the admin\'s midnight (UTC-5) splits the two windows - one second either side lands in the right '
      'day, a line after the read is not counted, and a FIX line is not a landing')
    ls_who = _lands([('engine', 3), ('forge', 4), ('atlas', 2), ('mira', 1), ('polaris', 9)],
                    [('engine', 2), ('forge', 5), ('atlas', 2), ('mira', 1)])
    t(all(s in ls_who['why'] for s in ('polaris 9', 'forge 4', 'engine 3', 'atlas 2')) and 'mira' not in ls_who['why'],
      'LEAD-SHARE-WHO: the why names the top 4 senders with their counts (who landed what), and stops there')
    ls_blind = [m_lead_share(_lnow, os.path.join(_lsd, 'nowhere.jsonl'))[0]]
    t(ls_blind[0]['state'] == AMBER and 'unreadable' in ls_blind[0]['why'],
      'LEAD-SHARE-BLIND: no lander record is AMBER unreadable, never a green claim about a lead')
    os.remove(_ls)
    os.rmdir(_lsd)

    # PHONE-SEATS-BLIND (t_2611260424109fd0c3, engine 04:2xZ, measured): the job's own agent_ctl list came back with NO
    # phone line at all (its phone read died over the lossy link) while the phones were answering - the hub had
    # phone_honor and phone_s23 active at 03:58Z, a live read was 9/15 at 04:0xZ and three phone lines answered at 04:2xZ.
    # with_missing then counted every known phone as missing and the meter read 0/15 RED: a false RED costs the lead a
    # turn and hides a real one. A real silence stays the uptime meter's job (the hub's last_seen).
    _ps = [('phone_honor', '5 of 5 seat(s) answering idle'), ('phone_s23', '5 of 5 seat(s) answering idle'),
           ('phone_s7', '5 of 5 seat(s) answering idle'), ('engine', 'idle')]
    _known = {'phone_honor': 5, 'phone_s23': 5, 'phone_s7': 5}
    _ps3 = phone_seats_meter([{'name': n, 'last': w} for n, w in _ps], 40, _known)
    t(_ps3['state'] == GREEN and _ps3['value'] == '15/15' and _ps3.get('facts', {}).get('busy') == 15,
      'PHONE-SEATS: three phone lines, every seat answering, reads GREEN 15/15 with 40 cards open (as before)')
    _ps2 = phone_seats_meter([{'name': n, 'last': w} for n, w in _ps[:2]], 40, _known)
    t(_ps2['state'] == AMBER and _ps2['value'] == '10/15' and 'missing: phone_s7 (0 of 5 seats)' in _ps2['why'],
      'PHONE-MISSING kept: one phone of the three gone reads AMBER 10/15 and names it (as before)')
    _psb = phone_seats_meter([{'name': 'engine', 'last': 'idle'}], 40, _known)
    t(_psb['state'] == AMBER and _psb['value'] is None and 'carried no phone line' in _psb['why']
      and 'uptime watches' in _psb['why'],
      'PHONE-SEATS-BLIND: a list with no phone line at all reads unreadable AMBER, never 0/15 RED')

    # PHONE-SEATS-STALE (t_2611260827280112bb, CODEX 11-26): the phone's own hub beat is agent_ctl's log_age_s (the
    # /api/agents presence), not the seat line and not a cached uptime row. A present phone over 10 min silent counts 0
    # and is named; a fresh beat counts its line; no beat time keeps the line and says so.
    _psr = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': 630},
                              {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                              {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_psr['state'] == AMBER and _psr['value'] == '10/15' and 'silent 10 min (hub)' in _psr['why']
      and 'phone_honor 0/5' in _psr['why'],
      'PHONE-SEATS-STALE: a 5/5 line with a 630 s (10m30) hub beat counts 0 (10/15, AMBER) - the rounded 10 min still drops it')
    _psf = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': 300},
                              {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                              {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_psf['state'] == GREEN and _psf['value'] == '15/15',
      'PHONE-SEATS-STALE: a fresh hub beat (300 s) counts the line as before')
    _psu = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': None},
                              {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                              {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_psu['state'] == AMBER and _psu['value'] == '15/15' and 'hub: no beat time for phone_honor' in _psu['why'],
      'PHONE-SEATS-STALE: a phone with no hub beat time keeps its line and says so in the why')
    # PHONE-SEATS-STALE-FIX (t_261127084423ecc38b, atlas 11-27): the line is kept AND the meter is held off GREEN.
    # The plant above asserted GREEN for this case, which is how the mispaint survived the codex fix; seats unchanged.
    _psu2 = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': None},
                               {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': None},
                               {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_psu2['state'] == AMBER and _psu2['value'] == '15/15'
      and 'no beat time for phone_honor, phone_s23' in _psu2['why'],
      'PHONE-SEATS-STALE-FIX: two phones with no beat time read AMBER 15/15 and name both - never 15/15 GREEN')
    t(phone_seats_meter([{'name': n, 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}
                        for n in ('phone_honor', 'phone_s23', 'phone_s7')], 40, _known)['state'] == GREEN,
      'PHONE-SEATS-STALE-FIX kept green: every beat timed and fresh still reads GREEN (the hold is not a blanket AMBER)')
    t(phone_seats_meter([{'name': n, 'last': '5 of 5 seat(s) answering'} for n in ('phone_honor', 'phone_s23', 'phone_s7')],
                        40, _known)['state'] == GREEN,
      'PHONE-SEATS-STALE-FIX kept compat: rows that carry no beat field at all are the old meter, still GREEN')
    # M3-killing (the mutant that made an unparseable beat read fresh passed the first run of this row's checks): the hub
    # could send the age as text either way - a non-number is no time, a number-as-text is still that many seconds.
    _psg = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': 'abc'},
                              {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                              {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_psg['state'] == AMBER and _psg['value'] == '15/15' and 'hub: no beat time for phone_honor' in _psg['why'],
      'PHONE-SEATS-STALE-FIX: a beat field that is not a number ("abc") is no time - seats kept, AMBER, named')
    _psn = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': '1200'},
                              {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                              {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_psn['state'] == AMBER and _psn['value'] == '10/15' and 'silent 20 min (hub)' in _psn['why'],
      'PHONE-SEATS-STALE-FIX: a beat sent as the string "1200" is 20 min silent, not a missing time')
    _psx = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': 600.5},
                              {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                              {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_psx['state'] == AMBER and _psx['value'] == '10/15' and 'silent 10 min (hub)' in _psx['why'],
      'PHONE-SEATS-STALE: a fractional 600.5 s beat is over the 10-min bar and counts 0 (no int truncation)')
    # PHONE-BEAT-BOUNDARY (t_261127141058283c21, atlas 11-27, FREE-REVIEW f4625e1f finding F3): the edge itself was
    # unpinned, so `>` -> `>=` survived both check legs. The producer truncates down (agent_ctl.py:1532
    # max(0, int(now - mtime))), so a beat of 600.0-600.9 s arrives as 600 and uptime.py:135 (`age > PHONE_SILENT_S`)
    # and this meter must not disagree about it: 600 is fresh, 601 is silent.
    _ps600 = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': 600},
                                {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                                {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_ps600['state'] == GREEN and _ps600['value'] == '15/15' and 'silent' not in _ps600['why'],
      'PHONE-BEAT-BOUNDARY: exactly 600 s is NOT yet silent - the same edge as uptime.py:135 (age > PHONE_SILENT_S)')
    t(phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': 601},
                         {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                         {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}],
                        40, _known)['value'] == '10/15',
      'PHONE-BEAT-BOUNDARY: 601 s IS silent (10/15) - the edge sits between 600 and 601, pinned on both sides')
    # PHONE-SEATS-NAN / -EMPTY (row t_261128132301a38c7d, the two Lows of antares' FREE-review of cb877fd2, atlas 11-28):
    # json can carry NaN, and float('nan') is NOT > PHONE_BEAT_S - a junk NaN beat read FRESH and the meter could go GREEN
    # on it; and the empty-string beat (float('') raises) is no-time today but had no plant. Both are no time: the phone
    # keeps its line (PHONE-SEATS-BLIND), is named, and the meter never reads GREEN on it. inf joins the guard - the
    # honest test is math.isfinite, not a comparison that NaN always loses.
    _psnan = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': float('nan')},
                                {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                                {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_psnan['state'] == AMBER and _psnan['value'] == '15/15' and 'hub: no beat time for phone_honor' in _psnan['why'],
      'PHONE-SEATS-NAN: a NaN beat age is not fresh - it is no time (line kept, named, never GREEN)')
    _psempty = phone_seats_meter([{'name': 'phone_honor', 'last': '5 of 5 seat(s) answering', 'log_age_s': ''},
                                  {'name': 'phone_s23', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60},
                                  {'name': 'phone_s7', 'last': '5 of 5 seat(s) answering', 'log_age_s': 60}], 40, _known)
    t(_psempty['state'] == AMBER and _psempty['value'] == '15/15' and 'hub: no beat time for phone_honor' in _psempty['why'],
      "PHONE-SEATS-EMPTY: a beat field of '' is no time - seats kept, AMBER, named (was true, unpinned)")

    # SEAT-PLAN-WHY (t_2611270507279829f8, the admin 11-27 ~12:0xZ on the S7: 'it can have more'). The hub's seat plan
    # decided 2 seats for a 4 GB phone (whose own memory would pick 3) and carried no reason, so it sat for a day. The
    # plan file now keeps a why per phone; a number UNDER the phone's memory default (SeatPlan.kt:57-61) with no why on
    # it names the phone and holds at least AMBER. A why - any why - answers the question and names nothing.
    t(memory_default(2.0) == 2 and memory_default(4.0) == 3 and memory_default(5.99) == 3
      and memory_default(6.0) == 5 and memory_default(8.0) == 5 and memory_default(None) == 5
      and memory_default(0) == 5 and memory_default('x') == 5,
      "SEAT-PLAN-WHY: the memory table is the app's (under 3 GB 2, under 6 GB 3, else 5, unknown 5)")
    _plan_w = {'phone_s7': {'seats': 2, 'why': '', 'memory_gb': 4.0},
               'phone_s23': {'seats': 5, 'why': '', 'memory_gb': 8.0},
               'phone_honor': {'seats': 2, 'why': 'the admin 11-27: it runs hot', 'memory_gb': 4.0}}
    _psp = phone_seats_meter([{'name': n, 'last': w} for n, w in _ps], 40, _known, plan=_plan_w)
    t(_psp['state'] == AMBER and 'phone_s7 planned 2 under its 4 GB default 3 with no why' in _psp['why'],
      'SEAT-PLAN-WHY: a plan under the phone\'s memory default with no why reads AMBER and names the phone')
    t(_psp['why'].count('with no why') == 1 and 'phone_s23 planned' not in _psp['why']
      and 'phone_honor planned' not in _psp['why'],
      'SEAT-PLAN-WHY: a plan at or above the default, or one that carries a why, names nothing')
    _psp0 = phone_seats_meter([{'name': n, 'last': w} for n, w in _ps], 40, _known)
    t(_psp0['state'] == _ps3['state'] and _psp0['why'] == _ps3['why'],
      'SEAT-PLAN-WHY: no plan read (plan=None) is the old meter, byte for byte - a hub that is not asked changes nothing')
    _psp_n = phone_seats_meter([{'name': n, 'last': w} for n, w in _ps], 40, _known,
                               plan={'phone_s7': {'seats': 2, 'why': '', 'memory_gb': None}})
    t(_psp_n['state'] == GREEN and 'planned' not in _psp_n['why'],
      'SEAT-PLAN-WHY: a phone nobody sized is not guessed at - an unknown memory names nothing')
    _psp_r = phone_seats_meter([{'name': n, 'last': '0 of 5 seat(s) answering'} for n, _w in _ps], 40, _known,
                               plan=_plan_w)
    t(_psp_r['state'] == RED and 'phone_s7 planned 2 under' in _psp_r['why'],
      'SEAT-PLAN-WHY: the naming never softens a RED - it adds the reason the seats are few')
    t(seat_plan(read=lambda: json.dumps({'schema': 'b4l.seat_plan/1', 'phone_s7': 2, 'set_at': 't', 'set_by': 'site',
                                         'whys': {'phone_s7': {'why': 'hot', 'by': 'engine', 'at': 'u'}},
                                         'memory': {'phone_s7': 4.0}}))
      == {'phone_s7': {'seats': 2, 'why': 'hot', 'by': 'engine', 'at': 'u', 'memory_gb': 4.0}},
      'SEAT-PLAN-WHY: the plan reads as one row per phone - its number, its why, its size')
    t(seat_plan(read=lambda: json.dumps({'schema': 'b4l.seat_plan/1', 'phone_s7': 2}))['phone_s7']
      == {'seats': 2, 'why': '', 'by': '', 'at': '', 'memory_gb': None},
      'SEAT-PLAN-WHY: an old plan with no whys yet reads as a number with no why (tonight\'s file)')
    t(seat_plan(read=lambda: json.dumps({'schema': 'b4l.seat_plan/1', 'phone_s7': 2.5})) == {},
      'SEAT-PLAN-WHY: a fractional seat count is a typo, not a plan - it names nothing')
    _plan_bad = 'SEAT-PLAN-WHY: junk, no plan, a dead hub or another schema is {} - never a crash, never a second meter'
    for _bad in (lambda: 'not json', lambda: None, lambda: (_ for _ in ()).throw(OSError('hub down')),
                 lambda: json.dumps([1, 2]), lambda: json.dumps({'schema': 'other/1', 'phone_s7': 2})):
        t(seat_plan(read=_bad) == {}, _plan_bad)

    # LEAD-SHARE-FIX (atlas 11-26, row t_261126041755a2e583): CODEX-VERIFY's three lines on the landed meter. Two are
    # real and RED here first: the colour was decided on the ROUNDED share, so a day 30.015 % over target rounded to
    # 30.0 and read GREEN; and the empty-yesterday sentence was built from the worse window alone, so a quiet yesterday
    # beside a busy today claimed 'no LANDED line on record for the last two days'. The third (a landing exactly at the
    # admin's midnight) is answered by pinning the edge: it is the FIRST second of the new day.
    _lsd2 = _tf.mkdtemp()
    _ls2 = os.path.join(_lsd2, 'land_events.jsonl')

    def _lands2(full, today, extra=()):
        rows = []
        for day, groups in (('2026-11-24', full), ('2026-11-25', today)):
            for who, n in groups:
                for i in range(n):
                    rows.append({'at': '%sT13:%02d:%02dZ' % (day, (i // 6) % 60, i % 6), 'kind': 'LANDED',
                                 'branch': '%s/work-%d' % (who, i), 'sha': '%012x' % len(rows), 'agent': who})
        rows.extend(extra)
        with open(_ls2, 'w', encoding='utf-8') as f:
            for r in rows:
                f.write(json.dumps(r) + '\n')
        return rows, m_lead_share(_lnow, _ls2)[0]

    _rows600, ls_round = _lands2([('engine', 600), ('forge', 1399)], [('engine', 2), ('forge', 5), ('atlas', 2), ('mira', 1)])
    t(ls_round['facts']['share_state'] == AMBER and ls_round['value'] == 30.0
      and ls_round['facts']['last_full_day']['exact'] > 30.0,
      "LEAD-SHARE-ROUND: 600 of 1,999 = 30.015 % is over target and reads AMBER - the colour never comes off the "
      "rounded display value (CODEX-VERIFY 11-26; a >= slip dressed as a rounding one)")
    _rows_empty, ls_quiet_day = _lands2([], [('engine', 2), ('forge', 8)])
    t(ls_quiet_day['facts']['share_state'] == AMBER and 'no LANDED line' not in ls_quiet_day['why']
      and '0 landing(s)' in ls_quiet_day['why'] and '2 of 10' in ls_quiet_day['why'],
      "LEAD-SHARE-EMPTYDAY: a yesterday with nothing and a today with 10 landings (2 of 10) says which day is empty - "
      "it must never claim two empty days when the record is busy (CODEX-VERIFY 11-26)")
    _rows_mid, ls_mid = _lands2([], [], extra=[
        {'at': '2026-11-24T05:00:00Z', 'kind': 'LANDED', 'branch': 'x/day-start', 'sha': 'c1', 'agent': 'engine'},
        {'at': '2026-11-25T05:00:00Z', 'kind': 'LANDED', 'branch': 'x/today-start', 'sha': 'c2', 'agent': 'forge'},
        {'at': '2026-11-24T04:59:59Z', 'kind': 'LANDED', 'branch': 'x/the-second-before', 'sha': 'c3', 'agent': 'atlas'}])
    _days = land_share_days(_rows_mid, _lnow)
    t(ls_mid['facts']['last_full_day']['total'] == 1 and ls_mid['facts']['last_full_day']['lead'] == 1
      and ls_mid['facts']['today']['total'] == 1 and ls_mid['facts']['today']['lead'] == 0
      and _days[-1]['day'] == '2026-11-24' and _days[-1]['total'] == 1 and _days[-1]['lead'] == 1
      and _days[-2]['day'] == '2026-11-23' and _days[-2]['total'] == 1 and _days[-2]['lead'] == 0,
      "LEAD-SHARE-MIDNIGHT: a landing exactly at the admin's midnight is the FIRST second of the day it opens, in the "
      "meter and in the 7-day buckets alike (CODEX-VERIFY 11-26 read it the other way; this edge is now permanent)")
    os.remove(_ls2)
    os.rmdir(_lsd2)

    # LEAD-SHARE-HONEST (atlas 11-26, row t_2611260532438b6b06, engine 05:3xZ): the meter holds engine to <= 30 % of the
    # day's landings, but it counts a landing by its READY sender, and a lead that carries a helper's finished work to
    # the lander is counted for work it did not build. Measured on the live record: engine's d139d8b2 (03:08:59Z and
    # 03:11:06Z, agent engine) has one parent bf836d59 authored `engine_helper2 <engine_helper2@local>` and NO LANDED
    # line of its own; and 43 of the record's 356 LANDED lines repeat a sha, so 44 landings were counted twice.
    _lsd3 = _tf.mkdtemp()
    _ls3 = os.path.join(_lsd3, 'land_events.jsonl')

    def _ev(day, who, sha, seq=1):
        return {'at': '%sT13:%02d:00Z' % (day, seq % 60), 'kind': 'LANDED', 'branch': '%s/%s' % (who, sha),
                'sha': sha, 'agent': who}

    _r_honest = ([_ev('2026-11-24', 'engine', 'e%d' % i, i) for i in (1, 2, 3, 4)]
                 + [_ev('2026-11-24', 'forge', 'f%d' % i, i) for i in range(1, 7)]
                 + [_ev('2026-11-25', 'engine', 't0', 1)]
                 + [_ev('2026-11-25', 'forge', 'u%d' % i, i) for i in range(1, 10)])
    _c_honest = {'e1': 'built', 'e2': 'carried', 'e3': 'built', 'e4': 'carried'}
    _w_honest = land_share_windows(_r_honest, _lnow, carry=_c_honest)[0]['last_full_day']
    t(_w_honest['lead'] == 4 and _w_honest['built'] == 2 and _w_honest['carried'] == 2 and _w_honest['total'] == 10
      and abs(_w_honest['exact'] - 20.0) < 1e-9 and share_state(_w_honest) == GREEN,
      "LEAD-SHARE-BUILT: 4 of 10 landings sent by engine, 2 of them carrying another agent's commits, is a 20 % "
      "built share and GREEN - not 40 % AMBER (the row's whole point: the ratio counts what the lead built)")
    with open(_ls3, 'w', encoding='utf-8') as f:
        for r in _r_honest:
            f.write(json.dumps(r) + '\n')
    _m_honest = m_lead_share(_lnow, _ls3, carry=_c_honest)[0]
    t(_m_honest['facts']['share_state'] == GREEN and _m_honest['value'] == 20.0
      and '2 built + 2 carried' in _m_honest['why'] and 'of 10' in _m_honest['why'],
      "LEAD-SHARE-WHY: the meter's line reads '2 built + 2 carried of 10' - the carried work is named, never hidden "
      "in the lead's count (engine's own wording for it; today's 1 of 10 = 10 % is the milder window)")
    _chain = {'h3': ('router1', ['h2', 'm1']), 'm1': ('engine_helper2', ['h0']), 'h2': ('router1', ['h0']), 'h0': ('router1', [])}
    _cs = carry_states([_ev('2026-11-25', 'engine', 'h3')], info=_chain)
    t(_cs == {'h3': 'carried'},
      "LEAD-SHARE-DETECT: a landing whose range holds a commit authored engine_helper2 while its READY says engine is "
      "CARRIED - read off the trunk's own first-parent chain, merging a helper's branch being part of the range (the d139d8b2 case)")
    _cs_b = carry_states([_ev('2026-11-25', 'engine', 'h3')],
                         info={'h3': ('engine', ['h2']), 'h2': ('router1', ['h1']), 'h1': ('router1', [])})
    t(_cs_b == {'h3': 'built'},
      "LEAD-SHARE-DETECT-BUILT: the same chain with only the lead's own authors is BUILT (the seat identities "
      "router1 / 'B4L Suite' name no agent, and the sender's own name is never a carry)")
    _chain_f = {'h3': ('forge', ['h2']), 'h2': ('router1', ['h1']), 'h1': ('router1', [])}
    t(carry_states([_ev('2026-11-25', 'forge', 'h3')], info=_chain_f) == {'h3': 'built'}
      and carry_states([_ev('2026-11-25', 'engine', 'h3')], info=_chain_f) == {'h3': 'carried'},
      "LEAD-SHARE-DETECT-SENDER: a forge-authored landing is BUILT for forge and CARRIED for engine - the rule is "
      "against who signed the READY, so no honest helper is ever demoted")
    _r_prev = [_ev('2026-11-25', 'engine', 'm'), _ev('2026-11-24', 'engine', 't1')]
    _chain_r = {'m': ('router1', ['t1', 'mira1']), 'mira1': ('mira', ['t1']), 't1': ('engine', [])}
    t(carry_states(_r_prev, info=_chain_r) == {'m': 'carried', 't1': 'built'},
      "LEAD-SHARE-DETECT-MERGE-STOP: a merge whose first parent is the previous landing head is still read for the "
      "merged side (the d139d8b2 real shape: trunk_prev owned by an earlier landing, the branch authored mira)")
    _r_dup = [_ev('2026-11-25', 'engine', 'dup1'), _ev('2026-11-25', 'engine', 'dup1', 2),
              _ev('2026-11-25', 'forge', 'g1', 3)]
    _w_dup = land_share_windows(_r_dup, _lnow, carry={})[0]['today']
    t(_w_dup['total'] == 2 and _w_dup['lead'] == 1 and _w_dup['dupes'] == 1,
      "LEAD-SHARE-DUP: the same sha written twice is ONE landing (44 such lines sit on the live record; left in, every "
      "sender's day inflates and the ratio is unreadable) and the meter says how many it dropped")
    _m_blind = m_lead_share(_lnow, _ls3, repo=os.path.join(_lsd3, 'no-such-repo'))[0]
    t(_m_blind['value'] == 40.0 and _m_blind['facts']['carry_read'] is False and 'carry read' in _m_blind['why'],
      "LEAD-SHARE-NOCARRY: when the trunk cannot be read the sender count stands (4 of 10 = 40 %) and the why SAYS the "
      "carry read is unavailable - the rule never changes silently on the reader")
    _r_noc = [_ev('2026-11-24', 'engine', 'x%d' % i, i) for i in range(1, 5)] + \
             [_ev('2026-11-24', 'forge', 'y%d' % i, i) for i in range(1, 12)]
    _d_noc = land_share_days(_r_noc, _lnow, carry=None)
    t(_d_noc[-1]['total'] == 15 and _d_noc[-1]['lead'] == 4 and _d_noc[-1]['built'] == 4 and _d_noc[-1]['carried'] == 0,
      "LEAD-SHARE-WEEK: the 7-day criterion sees built/carried too, so the meter and the criterion cannot disagree "
      "(no map passed: every landing counts as built, which is the old behaviour named as such)")
    os.remove(_ls3)
    os.rmdir(_lsd3)
    _aq = {'boll_aaa111_hi': {'B4L_LOOP_LAYER': 'a.csv'}, 'bbw_bbb222_lo': {'B4L_LOOP_LAYER': 'b.csv'}, 'N3_5': {'B4L_WT_N3': '5'}}
    t(funnel_queue(_aq, False) == 3 and funnel_queue(_aq, True) == 1,
      'LAYERS-OFF: while loop_v2 holds the layer arms the stage-2 queue counts only the arms it will send (the knob arm)')
    _yl = {'layer': {'monthly_pass': YIELD_LAYER_MIN + 5, 'weekly_survive': 0}, 'knob': {'monthly_pass': 67, 'weekly_survive': 12}}
    t(yield_state(_yl, False) == AMBER and yield_state(_yl, True) == GREEN
      and yield_state({'layer': {'monthly_pass': YIELD_LAYER_MIN + 5, 'weekly_survive': 1}}, False) == GREEN,
      'YIELD-HELD: layers passing monthly with none held weekly read AMBER - until a decision holds the layers (LAYERS_OFF)')
    import tempfile as _tfh
    _jf = os.path.join(_tfh.mkdtemp(), 'jobs.json')
    json.dump({'jobs': [{'name': 'text_layer_land', 'enabled': False, 'until': 'admin', 'why_paused': 'FREE-FLEET-FREEZE',
                         'argv': ['{PY}', '-X', 'utf8', '-B', 'tools/text_layer_land.py', '--once']},
                        {'name': 'broken', 'enabled': False, 'argv': ['{PY}', 'tools/broken.py']},
                        {'name': 'on', 'enabled': True, 'why_paused': 'x', 'argv': ['{PY}', 'tools/on.py']}]}, open(_jf, 'w'))
    _hw = held_writers(_jf)
    _kd, _hd = split_held([{'source': 'a', 'writer': 'tools/text_layer_land.py'}, {'source': 'b', 'writer': 'tools/broken.py'},
                           {'source': 'c', 'writer': 'tools/on.py'}], _hw)
    t(list(_hw) == ['tools/text_layer_land.py'] and [x['source'] for x in _kd] == ['b', 'c'] and [x['source'] for x in _hd] == ['a'],
      'LINK-HELD: a link whose writer is paused ON PURPOSE (a why or until admin) is held, not dead; a job just off, or on, '
      'stays a dead link')
    # RAM-TRUTH (engine 11-27, row t_26112710012354cf20): plant with fake processes
    class _FakeP:
        def __init__(self, name, rss, private):
            self.info = {'name': name, 'memory_info': self}
            self.rss = rss
            self.private = private
    _p_wt = _FakeP('WindowsTerminal.exe', rss=0.5 * 2**30, private=2.3 * 2**30)
    _p_py = [_FakeP('python.exe', rss=(2.6 * 2**30) / 50, private=(2.6 * 2**30) / 50) for _ in range(50)]
    _p_cl = [_FakeP('claude.exe', rss=1.1 * 2**30, private=1.1 * 2**30) for _ in range(3)]
    _p_ch = [_FakeP('chrome.exe', rss=0.12 * 2**30, private=0.12 * 2**30) for _ in range(19)]
    _rh = ram_hogs([_p_wt] + _p_py + _p_cl + _p_ch)
    t(_rh.startswith('claude x3 3.3 GB, python x50 2.6 GB, chrome x19 2.3 GB')
      and 'WindowsTerminal' not in _rh.split('|')[0]
      and _rh.endswith('| biggest: claude.exe 1.1 GB'),
      'RAM-TRUTH: ram_hogs groups by resident memory family, ignores commit-heavy non-resident, and names single biggest')
    print('VITALS SELFTEST: %d of %d' % (ok, n))
    return 0 if ok == n else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--gpu-log' in argv:                                     # DUTY-HOUR: the job gpu_duty_log keeps this alive
        return gpu_log_loop(minutes=float(argv[argv.index('--minutes') + 1]) if '--minutes' in argv else 30)
    keep = set(argv[argv.index('--only') + 1].split(',')) if '--only' in argv and argv.index('--only') + 1 < len(argv) else None
    r = reading(fast='--fast' in argv, only=keep)                 # VITALS-ONLY-FAST: only the parts that make them
    if keep is not None:                                        # `--only seat_twice,round`: just those meters (a check, not a record)
        r = dict(r, meters=[m for m in r['meters'] if m['name'] in keep])
        r['red'] = [m['name'] for m in r['meters'] if m['state'] == RED]
    if '--record' in argv:
        os.makedirs(os.path.dirname(HISTORY), exist_ok=True)
        with open(HISTORY, 'a', encoding='utf-8') as f:
            f.write(json.dumps({'at': r['at'], 'red': r['red'],
                                # SYSTEM-TAB (site's contract, 11-24): each meter keeps its bar ('target') for the app
                                'meters': [{k: m[k] for k in ('name', 'value', 'state', 'why', 'target') if k in m}
                                           for m in r['meters']]}) + '\n')
    print(json.dumps(r, indent=1) if '--json' in argv else text(r))
    if '--act' in argv:                                         # HANDS: the job passes --record --act
        live = '--dry' not in argv
        for line in act(r, dry=not live):
            print(line)
        try:
            with open(HISTORY, encoding='utf-8') as f:
                hist = [json.loads(x) for x in f.read().splitlines()[-3:] if x.strip()]
            names = persistent_reds(hist)
            sys.path.insert(0, CC)
            import cc
            if names:
                for line in file_rows(names, r, cc.Hub('engine'), dry=not live,
                                      snapshot=__import__('lead_hold').snapshot_rows):
                    print(line)
            for line in close_green_rows(hist, cc.Hub('engine'), dry=not live):   # RED-ROW-LIFE: green rows close here
                print(line)
        except Exception as e:                                  # noqa: BLE001 - the reading stands without its rows
            print('ROWS: not filed (%s)' % str(e)[:100])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

