#!/usr/bin/env python3
"""fail_signal.py - the RSI loop's first part: our own failures, as one signal, blamed on the landing that caused them.

RSI-REAL row 1 (row t_261128191239244130, brief engine/current/plan/rsi-real-loop-brief.md section 1). The admin's
complaint (11-28): busy with no gain is useless; a real loop would run by itself. This tool is the loop's fitness signal -
it reads the failures we already record, joins each one to the landing that touched the same file within 6 h, clusters
them per key, ranks the clusters by cost x repeats over 7 days, and mints ONE `PROBLEM <key>` row per cluster above the
line. It never mints one row per event, never mints a row that is already open, and re-opens a cluster whose fix failed.

    python -X utf8 -B tools/fail_signal.py --dry              what it would do, mints nothing
    python -X utf8 -B tools/fail_signal.py                    the hourly run (one pass, mints PROBLEM rows)
    python -X utf8 -B tools/fail_signal.py --replay DATE      rank a past day from the local records alone (no hub)
    python -X utf8 -B tools/fail_signal.py --selftest

Written events: ~/B4L/agents/engine/fail_events.jsonl, one line each: {at, source, class, key, cost_min, ref, sha}.
Exit 0 on a healthy pass; 1 when the pass itself broke (a source that cannot be read is named, never counted as zero).
"""
import argparse
import atexit
import glob
import io
import json
import os
import re
import subprocess
import sys
import time
from state_io import replace as _safe_replace

HOME = os.path.expanduser('~')
ENG = os.path.join(HOME, 'B4L', 'agents', 'engine')
EVENTS = os.path.join(ENG, 'fail_events.jsonl')
VITALS = os.path.join(ENG, 'vitals.jsonl')
DESK_HEALTH = os.path.join(ENG, 'records', 'desktop_health.jsonl')
LANDS = os.path.join(ENG, 'records', 'land_events.jsonl')
CODEX = os.path.join(ENG, 'records', 'codex_verify.jsonl')
JUDGE = os.path.join(ENG, 'judge.jsonl')
LEDGER = os.path.join(ENG, 'records', 'ledger_engine.json')
REPO = os.path.join(HOME, 'Desktop', 'bull4life_engine_v9')

BLAME_WINDOW_S = 6 * 3600          # an event this close to a landing that touched the named file carries that landing
REPEATS_WINDOW_S = 7 * 86400       # ranks count repeats over a week
MIN_COST = 300.0                   # the brief calls this a knob; the line is set from the real distribution, see below
MIN_PERSIST_MINUTES = 90.0        # FALSE-ALARM BUDGET (math-1129 fact 188): persistence threshold for vitals red breaks;
                                   # <=60 min episodes self-clear alone (quiet log, stale map). 90 min cuts false alarms to 0
# CAPACITY-METERS (FREE-FIX run_gate, row t_261204141540bf36cd; the admin's Q5 keeps the vitals RED): run_gate is a
# queue/capacity reading - "tasks are waiting behind long runs" - not a code failure a landing caused. Its minutes are
# the queue's wait, not a lost outcome, and no landing is blamed; the RSI loop was minting a PROBLEM row and charging
# 926 min for it. The vitals page still shows the RED; this signal does not turn it into a fail event.
# stage2_days (PROBLEM t_26121004283427b464, measured 12-10): the same class - its minutes are the stage-2 queue's
# backlog age in days (queue_n / judged-per-day), charged 2147 min for one RED episode; the declared freeze pause
# no longer covers it (its 11-26 backer feed jobs retired 11-29, so declared_pauses stale-drops the entry), and the
# backlog structurally stays >14 d while it drains. Vitals RED, superleader indicator_flow and lead_hold are
# untouched; this signal just stops minting a code PROBLEM from the queue's wait.
CAPACITY_METERS = {'run_gate', 'stage2_days'}
# PHONE-HELD-EPISODES (PROBLEM phone_seats row t_2612060003488eb062, measured 12-06 on fail_events):
# 5 of that cluster's 8 events are episodes whose closing why carries vitals.rule_seats' written-hold
# clause ('; every phone card source is held (<reason>): ...') - the fleet's own admin hold froze
# every card source on purpose (PHONE-HELD row t_2612010608110e1651 refuted the broken-feeder read).
# The vitals RED stays and lead_hold still acts on the live reading; this signal does not mint a
# FAILURE event (or charge its minutes, or mint a PROBLEM row) for a deliberate hold. An episode
# whose closing why lacks the clause - dry-only, or cards open but not taken - still mints.
HELD_EPISODE_MARKERS = ('every phone card source is held (',)


def _deliberate_hold(name, ref):
    """True when meter `name`'s why names a written hold as its cause (pure). The clause is
    vitals.rule_seats' own words for phone_seats; restricting the marker to that meter keeps
    an unrelated meter's why from ever suppressing its own event (CODEX-VERIFY 12-06).
    The marker must BE the clause (a ';'-separated part of the why that starts with it), never
    any substring: a why that merely mentions the words ('not because every phone card source
    is held (...)') is not a written hold."""
    if str(name) != 'phone_seats':
        return False
    why = str(ref or '')
    return any(clause.strip().startswith(m) for m in HELD_EPISODE_MARKERS for clause in why.split(';'))
MAX_PER_RUN = 8                    # the row's own acceptance ranks "its top 8 clusters": the mint never posts more
# WHY 300 and 8 (measured 11-28 21:3xZ on the live board + records, after the re-key): the scores are bimodal - the noise
# floor sits at 30/60 (ONE codex verify fail, or two on one tool: one person's turn) and the real faults sit above 1000
# (live_stale 62,307, uptime 27,114, phone_seats 24,716, tools/lead_mastery.py 10,830). At the old line of 30 the job
# would post 90 rows on its first pass; at 300 it has 47 candidates and at 1000 32, most of them meters. The first run of
# a loop should not bury the fleet, so the line is the noise floor (300) AND the rate is capped at the brief's own top 8:
# a cluster below the top 8 waits for the next hour and climbs as its repeats grow. Raise --max once a week of runs shows
# the free seats keep up.
COST_SEAT_DEATH = 60.0             # one dead seat = an hour of a seat, until it comes back
COST_ALARM = 20.0                  # one ALARM/HEALTH row: the owner's turn it costs
COST_VERIFY_FAIL = 30.0
COST_METER_FAIL = 40.0
COST_REFUTED = 25.0
# CORRECTION-LOOP (engine 11-29, row t_26112900321743c0b9): the admin's corrections of the lead are the lead's own behavior
# faults and the biggest SuperLeader gap, yet they never entered this loop. A class the admin corrected CORR_MIN times or more
# in the last 24 h is one failure per correction under the key 'correction:<class>'; one correction alone is no pattern and
# writes no event. COST_CORRECTION puts the brief's rule on the line: two corrections score 2 x 200 = 400 (MIN_COST is 300),
# and a single one would score 100.
CORR_PREFIX = 'correction:'
CORR_MIN = 2
CORR_WINDOW_S = 86400
COST_CORRECTION = 100.0
CORR_REFS = 5
CORR_BURST_S = 3600     # BURST-DEDUP (FREE-FIX correction:claim, seat B): the admin naming the same fault twice inside
                        # an hour is ONE complaint episode, not two failures. Without this, from_corrections wrote one
                        # event per utterance, so a gripe heard several times inside one episode was counted as several
                        # failures. judge.py reads these events for fail:correction:claim over 7 days after the landing.
CORR_READ = {}          # what the newest from_corrections() read, {class: n in 24 h}: main prints it, the pass lists it
CORR_DIGEST = '~/B4L/agents/engine/plans/CORRECTIONS_TODAY.md'
# a seat state that IS a death, from desktop_node.seat_plan's own five (measured 11-28 21:2xZ over 890 samples):
#   running fine | paused someone paused it | start  inside the start limit, seconds old | waker  live server, only the
#   waker gone, which seat_plan explicitly calls NOT hung | flapping SEAT_STARTS_PER_HOUR starts in an hour | hung a pane
#   whose server port is closed. Counting every non-'running' sample as a death scored a PAUSED seat as an outage for
#   ever, and would have minted a PROBLEM row against whoever paused it on purpose.
SEAT_DOWN_STATES = ('flapping', 'hung')
SEAT_GAP_S = 1800       # SEAT-GAP (PROBLEM rigel, t_261203221625f9ad05, 12-03): a seat NOT LISTED for longer than this (6 samples at the 5 min
                        # cadence) is unknown, not down. rigel read 'flapping' on 11-25 19:22Z, was in no sample for 8 days (it was working) and read
                        # 'running' on 12-03 21:34Z: closing its episode at that return billed 11,652 min, 95 % of every seat-death minute on record
SEAT_UP_S = 1800        # SEAT-UP (PROBLEM sirius, t_2612091937326a26d1, 12-09): a single non-down sample does not close a seat-death episode.
                        # A crash-looping seat blips 'running'/'start' between restarts; closing on the blip minted one event per blip
                        # (sirius: closes at 18:51, 19:06, 19:26 - 12 events, 308 min, score = minutes x repeats). The episode closes only
                        # after the seat reads non-down CONTINUOUSLY for this long (the same 30 min the GAP rule uses), and is billed to
                        # the first non-down sample, exactly as before. A down sample inside the window cancels the pending close.


def _epoch(s):
    import datetime as dt
    t = str(s or '').strip()
    if not t:
        return None
    try:
        return dt.datetime.fromisoformat(t.replace('Z', '+00:00')).timestamp()
    except ValueError:
        return None


def _iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t)) if t else None


COVERAGE = os.path.join(ENG, 'fail_events.coverage.json')
COVERAGE_PATHS = None            # the plant swaps this for its fixtures: {source: path}


def write_events(events, path=EVENTS, replace_fn=None):
    """ATOMIC-EVENTS: write the whole list to a temp name and RENAME it into place, never truncating the live file in
    place. `open(path, 'w')` empties the file first, so a reader during the rewrite (rsi_score rebuilds 8 days from this
    file) could read a cut-off list - the fault engine's RSI-SCORE verifier reported 11-28 22:4xZ. replace_fn is the
    seam the plant swaps; a real run uses state_io.replace, the fleet's own atomic replace."""
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    tmp = '%s.tmp%d' % (path, os.getpid())
    with open(tmp, 'w', encoding='utf-8') as f:
        for e in events:
            f.write(json.dumps(e, sort_keys=True) + '\n')
    if replace_fn is None:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import state_io
        replace_fn = state_io.replace
    replace_fn(tmp, path)
    return path


def first_at(path):
    """the FIRST 'at' a source's own records carry - when its coverage begins. Not the first FAILURE: a source that
    recorded nothing bad for three days still covers those days."""
    first = None
    try:
        for _n, d in read_jsonl(path):
            t = _epoch(d.get('at'))
            if t is not None and (first is None or t < first):
                first = t
    except OSError:
        return None
    return _iso(first) if first else None


def coverage(paths=None):
    """{source: its first 'at' or None} - written beside fail_events so a consumer calls a day BEFORE a source began
    'unavailable' instead of 0 minutes (engine's FIX 3). A source that cannot be read, or holds no dated row, is None:
    unknown, never a made-up zero."""
    srcs = paths if paths is not None else (COVERAGE_PATHS or {
        'vitals': VITALS, 'desktop_health': DESK_HEALTH, 'land_events': LANDS, 'codex_verify': CODEX})
    return {str(k): first_at(v) for k, v in srcs.items()}


def write_coverage(cov, path=COVERAGE, replace_fn=None):
    """the coverage map, written the same atomic way as the events"""
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    tmp = '%s.tmp%d' % (path, os.getpid())
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(cov, f, indent=1, sort_keys=True)
    if replace_fn is None:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import state_io
        replace_fn = state_io.replace
    replace_fn(tmp, path)
    return path


def read_jsonl(path):
    """[(line number, doc)] - an unreadable file raises, so a missing source is never read as 'no failures'"""
    out = []
    with open(path, encoding='utf-8') as f:
        for i, ln in enumerate(f, 1):
            ln = ln.strip()
            if not ln:
                continue
            try:
                out.append((i, json.loads(ln)))
            except ValueError:
                continue                          # a torn line is skipped, never fatal
    return out


# -- the sources: each yields {at, source, class, key, cost_min, ref} ------------------------------------------------
def from_vitals(path=VITALS, now=None, min_persist_m=0.0):
    """ONE event per RED EPISODE, with the episode's own duration as its cost. A meter red for three days is ONE failure of
    three days (a week's repeats = how many such episodes happened), never one event per sample: summing per-sample durations
    scored a red meter at 17 million and buried every real fault.
    An episode still open at the end closes at the LAST SAMPLE THAT NAMED THE METER, never at the file's last line: a meter
    the record stopped reporting is not still red (measured 11-28 21:3xZ - a seat dropped from the health sample on 11-25
    read as three days down while it was working the whole time).
    FALSE-ALARM BUDGET (min_persist_m): an episode whose total duration is under min_persist_m is dropped as a transient
    spike that cleared alone (e.g. quiet log, stale map) rather than a persistent system fault.
    PHONE-HELD-EPISODES: persistence is judged on the episode's NON-HELD segment only - a phone_seats
    stretch whose why carries the written-hold clause neither mints nor counts toward the threshold,
    so held hours followed by a minute of untaken cards mint nothing, and a sustained fault after
    the hold lifts is charged from the lift, not from the hold (CODEX-VERIFY 12-06)."""
    evs, open_at, last_t, refs, seen, seg_at = [], {}, None, {}, {}, {}
    min_p = float(min_persist_m or 0.0)
    for _n, d in read_jsonl(path):
        t = _epoch(d.get('at'))
        if t is None:
            continue
        last_t = t
        red_now = {}
        reported = set()
        for m in d.get('meters') or []:
            name = str(m.get('name') or '?')
            if name in CAPACITY_METERS:                 # a queue/capacity alert is not a fail event (CAPACITY-METERS)
                continue
            seen[name] = t
            reported.add(name)
            if str(m.get('state') or '').upper() == 'RED':
                red_now[name] = str(m.get('why') or '')[:200]
        for name in red_now:
            open_at.setdefault(name, t)
            if _deliberate_hold(name, red_now[name]):
                seg_start = seg_at.get(name)
                if seg_start is not None:    # a fault segment ends as the hold begins: it persisted or it did not
                    dur = max(1.0, round((t - seg_start) / 60.0, 1))
                    if dur >= min_p:
                        evs.append({'at': _iso(t), 'source': 'vitals', 'class': 'vitals-red', 'key': name,
                                    'cost_min': dur, 'ref': refs.get(name, ''),
                                    'episode_start': _iso(seg_start)})
                seg_at[name] = None          # inside the written hold: no fault segment running
            elif seg_at.get(name) is None:
                seg_at[name] = t             # the (non-held) fault segment starts here
            refs[name] = red_now[name]
        for gone in [n for n in open_at if n not in reported]:
            # GAP: a meter the record stopped reporting is not still red (the same rule the end-of-file close uses).
            # Close its episode at its OWN last reading, so a meter that reappears hours later is never charged the
            # whole stretch it was absent.
            open_at.pop(gone)
            seg_start = seg_at.pop(gone, None)
            if seg_start is None:
                continue                     # the whole stretch was the written hold
            end = seen.get(gone) or seg_start
            dur = round((end - seg_start) / 60.0, 1)
            if dur >= min_p:
                evs.append({'at': _iso(end), 'source': 'vitals', 'class': 'vitals-red', 'key': gone,
                            'cost_min': dur, 'ref': refs.get(gone, ''),
                            'episode_start': _iso(seg_start)})
        for gone in [n for n in open_at if n in reported and n not in red_now]:   # REPORTED not-red is a recovery
            open_at.pop(gone)
            seg_start = seg_at.pop(gone, None)
            if seg_start is None:
                continue                     # the whole stretch was the written hold
            dur = round((t - seg_start) / 60.0, 1)
            if dur >= min_p:
                evs.append({'at': _iso(t), 'source': 'vitals', 'class': 'vitals-red', 'key': gone,
                            'cost_min': dur, 'ref': refs.get(gone, ''),
                            'episode_start': _iso(seg_start)})
    for name, start in open_at.items():                  # still red at its own last reading: one open episode so far
        seg_start = seg_at.get(name)
        if seg_start is None:
            continue
        end = seen.get(name) or last_t or seg_start
        dur = round((end - seg_start) / 60.0, 1)
        if dur >= min_p:
            evs.append({'at': _iso(end), 'source': 'vitals', 'class': 'vitals-red', 'key': name,
                        'cost_min': dur, 'ref': refs.get(name, ''),
                        'episode_start': _iso(seg_start)})
    return evs


def live_states(path=VITALS, max_age_s=3600, now=None):
    """{meter: state} from the NEWEST vitals reading, or {} when the record cannot be read or its last line is older
    than max_age_s - a stale reading is no evidence either way (LIVE-GREEN)."""
    now = time.time() if now is None else now
    try:
        rows = read_jsonl(path)
    except OSError:
        return {}
    if not rows:
        return {}
    last = rows[-1][1]
    t = _epoch(last.get('at'))
    if t is None or now - t > max_age_s:
        return {}
    return {str(m.get('name') or '?'): str(m.get('state') or '') for m in last.get('meters') or [] if isinstance(m, dict)}


def from_desktop_health(path=DESK_HEALTH, down_states=SEAT_DOWN_STATES):
    """ONE event per seat-death EPISODE, cost = the minutes the seat was down (one event per sample scored five seats at
    82,000 and buried every real fault). A seat that is down at the last sample is one open episode so far.
    Only SEAT_DOWN_STATES is a death: a paused seat, a seat inside its start grace and a live server with a dead waker
    are all states the fleet chose, and none of them is an outage.
    An episode still open at the end closes at the LAST SAMPLE THAT LISTED THE SEAT, never at the file's last line: a seat
    that stops being reported is not down for ever (measured 11-28 21:3xZ: rigel was last read 'flapping' on 11-25, then
    dropped out of the sample, and was working - score 8,889 for a seat that never stopped).
    SEAT-GAP (t_261203221625f9ad05, 12-03): the same holds when the seat COMES BACK. A seat that was down at its last listing and
    is then absent for more than SEAT_GAP_S closes that episode at its last listing; a later listing, up or down, finds it unknown
    (a down one opens a NEW episode). Measured on the real record: 1 of 56 seat episodes spans such a gap - rigel, 194 h."""
    evs, down_since, last_t, refs, seen, up_since = [], {}, None, {}, {}, {}
    for _n, d in read_jsonl(path):
        t = _epoch(d.get('at'))
        if t is None:
            continue
        last_t = t
        for seat in d.get('seats') or []:
            try:
                name, state = str(seat[0]), str(seat[1])
            except (TypeError, IndexError):
                continue
            if name in down_since and t - seen.get(name, t) > SEAT_GAP_S:      # SEAT-GAP: not listed for a long time = unknown, not down
                start, end = down_since.pop(name), seen[name]
                up_since.pop(name, None)
                evs.append({'at': _iso(end), 'source': 'desktop_health', 'class': 'seat-death', 'key': name,
                            'cost_min': max(1.0, round((end - start) / 60.0, 1)), 'ref': refs.get(name, ''),
                            'episode_start': _iso(start)})
            seen[name] = t
            if state in down_states:
                up_since.pop(name, None)        # down again inside the up-window: the blip was not a recovery (SEAT-UP)
                if name not in down_since:
                    down_since[name] = t
                    refs[name] = 'seat %s read %s' % (name, state)
            elif name in down_since:
                up_since.setdefault(name, t)    # first non-down sample of a possible recovery (SEAT-UP)
        for back in [n for n in down_since if n in up_since and t - up_since[n] >= SEAT_UP_S]:
            start = down_since.pop(back)
            end = up_since.pop(back)
            evs.append({'at': _iso(end), 'source': 'desktop_health', 'class': 'seat-death', 'key': back,
                        'cost_min': max(1.0, round((end - start) / 60.0, 1)), 'ref': refs.get(back, ''),
                        'episode_start': _iso(start)})
    for name, start in down_since.items():
        end = up_since.get(name) or seen.get(name) or last_t or start
        evs.append({'at': _iso(end), 'source': 'desktop_health', 'class': 'seat-death', 'key': name,
                    'cost_min': max(1.0, round((end - start) / 60.0, 1)), 'ref': refs.get(name, ''),
                    'episode_start': _iso(start)})
    return evs


def from_landings(path=LANDS, files_fn=None):
    """a landing whose own kit broke: a REVERT. The key is the tool file the reverted landing touched (the thing to fix),
    never the branch name - a branch is not a file, so no landing could ever be blamed for one."""
    evs = []
    for _n, d in read_jsonl(path):
        kind = str(d.get('kind') or '')
        if kind.upper() not in ('REVERT', 'REVERTED'):
            continue
        sha = str(d.get('sha') or '')
        evs.append({'at': d.get('at'), 'source': 'land_events', 'class': 'revert',
                    'key': (primary_file(sha, files_fn) if COMMIT_RX.match(sha) else '') or str(d.get('branch') or '?'),
                    'cost_min': COST_ALARM, 'ref': str(d.get('branch') or sha), 'sha': sha})
    return evs


def from_codex(path=CODEX, files_fn=None):
    """a verified commit that FAILED review. The fallback key is the tool file that commit touched, so every verify fail on the
    same tool is ONE cluster; the sha rides along as evidence and is blamed outright. Keying by sha made one cluster per
    verify fail (232 of them), which is one PROBLEM row per event - exactly what the brief forbids.

    SYMBOLIC-KEY (forge 12-06, row t_2612062219443c5b9c): only a real commit id may name a file. A seat ran
    `codex_verify.py HEAD --row ...` 37 times, so its records said sha 'HEAD', and `landing_files` resolved that LABEL
    against the LIVE checkout at run time: 29 verify fails on one row were keyed tools/vitals_reds_live.py at 17:37..21:50Z
    and the same code at 23:0xZ answered tools/test_sweep_parity_live.py - a cluster named after whichever tool the live
    tree happened to sit on, which mints a PROBLEM row for a file the review never touched.

    A review whose findings name files is keyed to those files; the commit's files are the fallback for an unlocalized one."""
    evs = []
    for _n, d in read_jsonl(path):
        if str(d.get('verdict') or '').upper() != 'FAIL':
            continue
        sha = str(d.get('sha') or '')
        reported = d.get('finding_files')
        keys = sorted({f for f in reported if isinstance(f, str) and f.endswith('.py')}) if isinstance(reported, list) else []
        try:
            total = int(d.get('n_findings') or 0)
        except (TypeError, ValueError):
            total = 0
        raw_loc = d.get('n_localized')
        if raw_loc is None:
            localized = total if keys else 0
        else:
            try:
                localized = max(0, min(int(raw_loc), total)) if total else 0
            except (TypeError, ValueError):
                localized = total if keys else 0
        unlocalized = max(0, total - localized)
        counts = d.get('finding_file_counts') if isinstance(d.get('finding_file_counts'), dict) else {}
        shares = {}
        if keys and localized:
            if all(isinstance(counts.get(key), int) and counts.get(key) > 0 for key in keys):
                for key in keys:
                    shares[key] = COST_VERIFY_FAIL * counts[key] / total
            else:
                for key in keys:
                    shares[key] = COST_VERIFY_FAIL * localized / total / len(keys)
        if unlocalized or not shares:
            primary = (primary_file(sha, files_fn) if re.fullmatch(r'[0-9a-fA-F]{7,64}', sha) else '') or 'codex-verify'
            shares[primary] = shares.get(primary, 0.0) + (COST_VERIFY_FAIL * unlocalized / total if total and unlocalized else (0.0 if shares else COST_VERIFY_FAIL))
        for key, cost in shares.items():
            evs.append({'at': d.get('at'), 'source': 'codex_verify', 'class': 'verify-fail',
                        'key': key, 'cost_min': cost,
                        'ref': 'row %s, %s finding(s)' % (d.get('row'), d.get('n_findings')), 'sha': sha})
    return evs


def from_judge(path=JUDGE):
    evs = []
    for _n, d in read_jsonl(path):
        v = d.get('verdict') or {}
        if str(v.get('result') or '') not in ('fail',):
            continue
        evs.append({'at': d.get('judged_at') or d.get('after'), 'source': 'judge', 'class': 'meter-fail',
                    'key': str(d.get('meter') or ''), 'cost_min': COST_METER_FAIL,
                    'ref': 'row %s: %s' % (d.get('row'), str(v.get('why') or '')[:140])})
    return evs


PY_RX = re.compile(r'\b([\w./\\-]+\.py)\b')
SHA_RX = re.compile(r'\b([0-9a-f]{8,40})\b')

COMMIT_RX = re.compile(r'^[0-9a-fA-F]{7,40}$')      # a commit id, never a label (HEAD, a branch name)
FIXES_RX = re.compile(r'^\s*FIXES:\s*([0-9a-f]{7,40})\b', re.I | re.M)
# a board row is an alarm only when its title IS an ALARM/HEALTH row: 'ALARMing disk' merely shares the letters
ALARM_TITLE_RX = re.compile(r'^(?:ALARM|HEALTH)(?![A-Za-z0-9])')


def landing_messages(repo=REPO, n=1200):
    """{sha: '<subject>\\n<body>'} for the newest n commits of the live checkout, from ONE git log (not one call a sha)"""
    try:
        r = subprocess.run(['git', '-C', repo, 'log', '-n', str(n), '--format=%H%x00%B%x00%x01'],
                           capture_output=True, text=True, timeout=180)
    except (OSError, subprocess.SubprocessError):
        return {}
    out = {}
    for chunk in (r.stdout or '').split('\x01'):
        parts = chunk.split('\x00')
        if len(parts) >= 2 and parts[0].strip():
            out[parts[0].strip()] = parts[1].strip()
    return out


def from_fix_commits(lands, log_fn=None, files_fn=None):
    """engine's source (11-28 21:28Z), in its EXACT form only: a LANDED commit carrying a `FIXES: <sha>` trailer is the
    fleet's own record of 'this landing broke that'. The event is blamed on the named sha and keyed by the tool file that
    sha touched; its cost is the minutes between the two landings - a real clock interval, never an invented weight - and
    one event per fix commit, so a cluster's n is how many landings were spent fixing the same broken one.

    WHY ONLY THE TRAILER, and not 'a message that names an earlier 8-hex sha' (measured 11-28 21:4xZ over 1,200 commits):
    - 462 tokens in that window name another real commit, and 344 of them (75 %) sit inside a `Merge commit '<sha>''`
      line - git's own boilerplate, not a fleet statement that anything was fixed;
    - of the five the row's acceptance names, f238ddd3 and 5a0550ab appear in NO commit message at all, and 07eb9e0d
      appears only in that merge boilerplate;
    - the best of the three that are named scores 397 (ae257a22, named 397 min later), against a top-8 floor of 6,302:
      0 of the 5 reach the top 8, and engine's own condition was at least 3.
    So the loose form is dropped rather than tuned into looking right, and the trailer - zero commits carry it as I write
    this - makes the source exact from the first commit that does."""
    landed = {}
    for _n, d in lands:
        if str(d.get('kind') or '').upper() != 'LANDED':
            continue
        sha, t = str(d.get('sha') or ''), _epoch(d.get('at'))
        if sha:
            landed[sha] = t
    msgs = (log_fn or landing_messages)()
    evs = []
    for sha, t in landed.items():
        msg = msgs.get(sha) or msgs.get(sha[:12]) or ''
        m = FIXES_RX.search(msg)
        if not m:
            continue
        tok = m.group(1)
        named = next((s for s in landed if s != sha and len(tok) >= 7 and s.startswith(tok)), None)
        if not named or not t or not landed.get(named) or t <= landed[named]:
            continue                       # a fix lands AFTER what it fixes; a trailer naming a later sha is noise
        spent = t - landed[named]
        evs.append({'at': _iso(t), 'source': 'fix_commit', 'class': 'fix-names-landing',
                    'key': primary_file(named, files_fn) or named[:12], 'cost_min': round(spent / 60.0, 1),
                    'ref': 'fixed by %s: %s' % (sha[:12], msg.splitlines()[0][:120]), 'sha': named})
    return evs


def from_ledger(path=LEDGER):
    """a refuted idea: the tool file it names is the key (a landing that touched that file can be blamed); an idea that
    names no file keeps its row id, which is honest - it is not a file, so no landing is blamed for it."""
    evs = []
    try:
        d = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return evs
    for r in (d.get('rows') if isinstance(d, dict) else d) or []:
        if str(r.get('verdict') or '') != 'refuted':
            continue
        idea = str(r.get('idea') or '')
        m = PY_RX.search(idea)
        # LEDGER-AT: each idea is dated by ITS OWN row's 'at', never by the file's. The ledger file is rewritten on every
        # append, so its top-level 'at' is the last write: all 61 refuted ideas sat at 2026-11-28T22:37:37Z while their
        # rows span 11-04..11-28 (measured 11-28 22:4xZ, engine's RSI-SCORE verifier). The file's 'at' is only a fallback
        # for an old row that carries none.
        evs.append({'at': r.get('at') or (d.get('at') if isinstance(d, dict) else None), 'source': 'ledger',
                    'class': 'refuted',
                    'key': (m.group(1).replace('\\', '/') if m else str(r.get('id') or '?')),
                    'cost_min': COST_REFUTED, 'ref': idea[:140]})
    return evs


def from_rows(rows):
    """ALARM and HEALTH board rows: each costs its owner a turn. `rows` is what the caller read from the board."""
    evs = []
    for r in rows or []:
        title = str(r.get('title') or '')
        if not ALARM_TITLE_RX.match(title):
            continue
        m = re.search(r'\b([A-Z][A-Z0-9_-]{3,})\b', title)
        evs.append({'at': str(r.get('created_at') or ''), 'source': 'board', 'class': 'alarm-row',
                    'key': (m.group(1) if m else title[:24]), 'cost_min': COST_ALARM, 'ref': title[:160],
                    'ref_id': str(r.get('id') or '')})
    return evs


def _scorecard():
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    import lead_scorecard
    return lead_scorecard


def fault_phrase(text, cls, LS=None):
    """the words that made the message this class (the match, 60 characters at most): the row's ref. Never the message: the
    admin's lines carry account labels, and no model is here to paraphrase them, so the row names the fault words, the time
    and the digest that holds the lines in full."""
    LS = LS or _scorecard()
    t = LS.NAMED_ONLY.sub(' ', text or '')
    rx = dict(LS.CLASS_RX).get(cls) or LS.REBUKE
    m = rx.search(t) or LS.REBUKE.search(t)
    return ' '.join(m.group(0).split())[:60] if m else ''


def _collapse_bursts(lines, window_s):
    """same-class corrections closer than `window_s` apart are ONE complaint episode (LM-AIM: the rule should fire only
    when real waste persists, not once per utterance of the same gripe). `lines` is [(t, text)]; the first of a run wins,
    so the episode's own time and words reach the event."""
    out = []
    for t, text in sorted(lines):
        if out and t - out[-1][0] < window_s:
            continue
        out.append((t, text))
    return out


def from_corrections(keep=None, now=None):
    """CORRECTION-LOOP: the admin's true corrections of the last 24 h (lead_scorecard's keep list: (ts, class, text), requests
    already out), one event per correction for each class corrected CORR_MIN times or more, key 'correction:<class>'. `keep`
    is the seam the plant fills; a real pass reads engine's own transcripts, and an unreadable folder raises OSError (named
    in `broken`, never read as 'no corrections'). CORR_READ keeps the count of every class read, one correction included."""
    now = time.time() if now is None else now
    LS = _scorecard()
    if keep is None:
        if not os.path.isdir(LS.TRANSCRIPTS):
            raise OSError('engine transcripts not readable: %s' % LS.TRANSCRIPTS)
        keep = []
        LS.corrections_from_transcripts(LS.TRANSCRIPTS, since_day=_iso(now - CORR_WINDOW_S)[:10], keep=keep)
    by_class = {}
    for ts, cls, text in keep:
        t = _epoch(ts)
        if t is not None and now - CORR_WINDOW_S <= t <= now:
            by_class.setdefault(str(cls), []).append((t, str(text)))
    CORR_READ.clear()
    CORR_READ.update({c: len(v) for c, v in by_class.items()})
    evs = []
    for cls, lines in sorted(by_class.items()):
        if len(lines) < CORR_MIN:
            continue
        for t, text in _collapse_bursts(lines, CORR_BURST_S):
            # the admin's local clock (UTC-5, as the digest says it) so the row reads like his day;
            # datetime with a UTC base so the conversion is exact whatever the system timezone
            import datetime as _dt
            lt = (_dt.datetime.fromtimestamp(t, tz=_dt.timezone.utc) - _dt.timedelta(hours=5)).replace(tzinfo=None)
            ref = '%s [%s] %s' % (lt.strftime('%m-%d %I:%M %p'), cls, fault_phrase(text, cls, LS) or '(no phrase)')
            evs.append({'at': _iso(t), 'source': 'corrections', 'class': 'correction', 'key': CORR_PREFIX + cls,
                        'cost_min': COST_CORRECTION, 'ref': ref})
    return evs


SOURCES = [('vitals', from_vitals), ('desktop_health', from_desktop_health), ('land_events', from_landings),
           ('codex_verify', from_codex), ('judge', from_judge), ('ledger', from_ledger),
           ('corrections', from_corrections)]

# the record files the sources read: every sha they name is one primary_file() will ask git about WHILE it reads, which is
# before any event exists to build an ask list from (FAIL-SIGNAL-SPEED, see shas_in_files)
ASK_SCAN = [EVENTS, VITALS, LANDS] + sorted(glob.glob(os.path.join(ENG, 'records', '*.jsonl')))
SHA_ANY_RX = re.compile(r'(?<![0-9a-fA-F])[0-9a-f]{8,40}(?![0-9a-fA-F])')


def shas_in_files(paths=None, cap=10 * 1024 * 1024):
    """every sha-looking token in the record files, read in one pass. FAIL-SIGNAL-SPEED: a source calls primary_file()
    for each of its own commits as it reads, so that git question is asked before any event list exists; reading these
    files first turns those per-sha calls into the same batched answer. Measured 12-08: 823 of 3,618 asks happened
    before the first batch and cost rev-list + diff-tree each."""
    got = set()
    for p in (paths or ASK_SCAN):
        try:
            if os.path.getsize(p) > cap:            # a big non-source log: not worth reading for shas
                continue
            with io.open(p, encoding='utf-8', errors='replace') as fh:
                for ln in fh:
                    for m in SHA_ANY_RX.finditer(ln):
                        got.add(m.group(0))
        except OSError:
            continue
    return sorted(got)


# -- BLAME: which landing introduced it -------------------------------------------------------------------------------
_FIRST_PARENT = {}


_SNAP = {}
_SNAP_FILES_N = 2000


def _snapshot(repo=REPO):
    """the pass's git answers from two logs over origin/master (FAIL-SIGNAL-SPEED): parents+subject for the
    WHOLE history (one format-only log, no diffs — seconds), and files-vs-first-parent for the newest
    _SNAP_FILES_N commits (--diff-merges=first-parent, so a merge's entry carries its diff against its first
    parent — the same two-tree diff diff-tree computes for that side). A sha outside either map keeps its
    single-call fallback at the caller. None (uncached, like first_parent on a bad read) only when the
    parents log itself fails; a failed files log just leaves files1 empty."""
    key = os.path.abspath(str(repo))
    if key in _SNAP:
        return _SNAP[key]
    try:
        r = subprocess.run(['git', '-C', repo, 'log', '--format=%x01%H%x00%P%x00%s', 'origin/master'],
                           capture_output=True, text=True, timeout=180)
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode != 0:
        return None
    parents, subject, files1 = {}, {}, {}
    for chunk in (r.stdout or '').split('\x01'):
        lines = chunk.splitlines()
        if not lines:
            continue
        head = lines[0].split('\x00')
        if len(head) < 3 or not head[0].strip():
            continue
        sha = head[0].strip()
        parents[sha] = head[1].split()
        subject[sha] = head[2].strip()
    try:
        r2 = subprocess.run(['git', '-C', repo, 'log', '-n', str(_SNAP_FILES_N), '--diff-merges=first-parent',
                             '--name-only', '--format=%x01%H', 'origin/master'],
                            capture_output=True, text=True, timeout=300)
        if r2.returncode == 0:
            for chunk in (r2.stdout or '').split('\x01'):
                lines = chunk.splitlines()
                if not lines or not lines[0].strip():
                    continue
                files1[lines[0].strip()] = [ln.strip() for ln in lines[1:] if ln.strip()]
    except (OSError, subprocess.SubprocessError):
        pass                                # files1 stays empty: callers fall back per sha, answers unchanged
    snap = {'parents': parents, 'subject': subject, 'files1': files1}
    _SNAP[key] = snap
    return snap


_REACHABLE = {}


def _reachable(repo=REPO):
    """(origin/master set, all-refs set) from two rev-list spawns, cached per repo on success only:
    reached_master's ancestor question over a whole pass, answered from sets, not one spawn a sha."""
    key = os.path.abspath(str(repo))
    if key in _REACHABLE:
        return _REACHABLE[key]
    try:
        rm = subprocess.run(['git', '-C', repo, 'rev-list', 'origin/master'], capture_output=True, text=True, timeout=180)
        ra = subprocess.run(['git', '-C', repo, 'rev-list', '--all'], capture_output=True, text=True, timeout=180)
    except (OSError, subprocess.SubprocessError):
        return None
    if rm.returncode != 0 or ra.returncode != 0:
        return None
    got = ({ln.strip() for ln in (rm.stdout or '').splitlines() if ln.strip()},
           {ln.strip() for ln in (ra.stdout or '').splitlines() if ln.strip()})
    _REACHABLE[key] = got
    return got


_BLOB_PROC = {}


def _close_blob(proc):
    try:
        if proc.poll() is None:
            proc.stdin.close()
            proc.wait(timeout=10)
    except Exception:                                  # noqa: BLE001 - exit-time cleanup only
        pass


def _catfile_proc(repo):
    """the one `git cat-file --batch` reader for this repo (None when it cannot start; a failure is
    cached so a broken reader is never retried spawn after spawn)"""
    key = os.path.abspath(str(repo))
    proc = _BLOB_PROC.get(key)
    if proc is None:
        try:
            proc = subprocess.Popen(['git', '-C', repo, 'cat-file', '--batch'],
                                    stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        except (OSError, subprocess.SubprocessError):
            proc = False
        _BLOB_PROC[key] = proc
        if proc:
            import atexit
            atexit.register(_close_blob, proc)
    return proc or None


def _object_exists(sha, repo=REPO):
    """True/False from the object store via the batch reader (the object's content is read and discarded
    to keep the stream aligned), None when the reader cannot answer — the distinction reached_master
    needs for a sha no ref reaches: present-but-unreachable is False there, absent keeps the old True."""
    proc = _catfile_proc(repo)
    if proc is None:
        return None
    try:
        proc.stdin.write(('%s\n' % sha).encode('utf-8'))
        proc.stdin.flush()
        head = proc.stdout.readline().decode('utf-8', 'replace').strip().split()
        if len(head) < 2:
            return None
        if head[1] == 'missing':
            return False
        proc.stdout.read(int(head[2]))
        proc.stdout.read(1)                            # the LF after each batch object
        return True
    except (OSError, ValueError):
        _BLOB_PROC[os.path.abspath(str(repo))] = False
        return None


def _blob_text(sha, path, repo=REPO):
    """the text of sha:path: one `git cat-file --batch` reader per repo for the whole pass
    (FAIL-SIGNAL-SPEED), falling back to today's single `git show` when the batch reader cannot run."""
    proc = _catfile_proc(repo)
    if proc:
        try:
            proc.stdin.write(('%s:%s\n' % (sha, path)).encode('utf-8'))
            proc.stdin.flush()
            head = proc.stdout.readline().decode('utf-8', 'replace').strip().split()
            if len(head) >= 3 and head[1] != 'missing':
                data = proc.stdout.read(int(head[2]))
                proc.stdout.read(1)                    # the LF after each batch object
                return data.decode('utf-8', 'replace')
            return ''
        except (OSError, ValueError):
            _BLOB_PROC[os.path.abspath(str(repo))] = False   # a broken reader is never retried; the show below answers
    try:
        return subprocess.run(['git', '-C', repo, 'show', '%s:%s' % (sha, path)],
                              capture_output=True, text=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return ''


def first_parent(repo=REPO):
    """the commits on origin/master's FIRST-parent chain, as a set, cached per repo for this run: a landing merge on
    master has its master side as the first parent, a branch that merged master in has it as the other one, and only
    this tells the two sides apart at read time (MERGE-KEY)."""
    key = os.path.abspath(str(repo))
    got = _FIRST_PARENT.get(key)
    if got is None:
        try:
            r = subprocess.run(['git', '-C', repo, 'rev-list', '--first-parent', 'origin/master'],
                               capture_output=True, text=True, timeout=120)
        except (OSError, subprocess.SubprocessError):
            return set()                      # cannot answer: not cached, so a later call may still get the real chain
        if r.returncode != 0:
            # no origin/master (a repo on main) or git could not read it: the callers keep their documented fallback, but
            # a FAILED read is never cached as if it were a valid empty chain - that poisoned every later call in the run.
            return set()
        got = {ln.strip() for ln in (r.stdout or '').splitlines() if ln.strip()}
        _FIRST_PARENT[key] = got
    return got


_WINDOW = {}          # FAIL-SIGNAL-SPEED: repo -> {sha: {'files', 'parents', 'subject'}} from ONE git log
WINDOW_N = 2000       # commits one pass can ask about: the events of two days reach back further than master's own
                      # first-parent chain (a branch commit that landed by a merge is not on it), so the read walks
                      # EVERY commit in the range and uses --diff-merges=first-parent for a merge's own side.


def window_landings(repo=REPO, limit=None):
    """FAIL-SIGNAL-SPEED (forge 12-08, row t_26120810223893bb77): the window's own commits, read ONCE.

    Measured 12-08: the pass that started 06:20:59Z was still alive at 10:21Z (34 s of CPU in 4 h), one git subprocess
    per question per sha (`rev-list --parents -n 1`, then a `diff-tree`, then a `merge-base --is-ancestor`), and every
    spawn on this laptop costs 1-10 s under load. ONE `git log --diff-merges=first-parent --name-only --format=...`
    answers all three questions for every commit in the window:

      files    the .py and doc files the commit changed on its OWN side - for a merge, the diff against the FIRST
               parent, which is the side _landing_files_uncached picks when that parent is on master's chain
               (MERGE-KEY). A merge whose first-parent diff is EMPTY (MERGE-EMPTY-SIDE) or that is a sync merge
               (MERGE-KEY-FF) is NOT answered from here: those two keep their own per-sha call.
      parents  its parent shas, for `len(parents) >= 2`
      subject  its subject line, for is_master_sync() and for commit_subject()

    The window is master's newest WINDOW_N commits AND their merged-in branch commits (no `--first-parent`): an event
    names the sha of a branch commit that reached master by a merge, and that sha must not fall back to a spawn of its
    own. A sha outside the window, or a repo git cannot read, gets {} and every caller falls back to the single call it
    made before this function existed.
    """
    key = os.path.abspath(str(repo))
    got = _WINDOW.get(key)
    if got is not None:
        return got
    n = int(limit or WINDOW_N)
    try:
        r = subprocess.run(['git', '-C', repo, 'log', '--diff-merges=first-parent', '--name-only',
                            '--format=%x01%H%x02%P%x02%s', 'origin/master', '-n', str(n)],
                           capture_output=True, text=True, timeout=180, errors='replace')
    except (OSError, subprocess.SubprocessError):
        return {}                            # cannot answer: not cached, so a later call may still get the real map
    if r.returncode != 0:
        return {}                            # no origin/master (a repo on main): every caller keeps its fallback
    got, cur = _parse_window(r.stdout)
    _WINDOW[key] = got
    _WINDOW_SHORT[key] = _alias(got)
    return got


def _alias(ids):
    """{first 8 and first 12 hex: full id}, an ambiguous prefix dropped to None.

    The events and the land records keep the abbreviation git printed at the time (8, 9 or 12 chars) and the batched
    calls answer with FULL ids, so a lookup by the abbreviation needs this to hit at all: without it every abbreviated
    sha missed the batch and took the per-sha path (measured 12-08: 3,216 of 3,608 asks, 6,983 spawns a pass)."""
    got = {}
    for s in ids:
        for w in (8, 12):
            k = s[:w]
            if len(k) < w:
                continue
            if k in got and got[k] != s:
                got[k] = None
            else:
                got[k] = s
    return got


def _parse_window(text):
    """(map, last entry) of `git log --name-only --format=%x01%H%x02%P%x02%s` output: FAIL-SIGNAL-SPEED's one parser,
    used by the window log and by the exact ask list, so both read the same way"""
    got, cur = {}, None
    for ln in (text or '').splitlines():
        if ln.startswith('\x01'):
            head = ln[1:].split('\x02')
            sha = head[0].strip()
            parents = head[1].split() if len(head) > 1 else []
            subject = head[2] if len(head) > 2 else ''
            cur = {'files': [], 'parents': parents, 'subject': subject}
            if sha:
                got[sha] = cur
            else:
                cur = None
            continue
        f = ln.strip()
        if cur is not None and f:
            cur['files'].append(f)
    return got, cur


_PREFETCH = {}
_PREFETCH_SHORT = {}
_PREFETCH_ASKED = {}
_WINDOW_SHORT = {}
PREFETCH_CHUNK = 500
LANDING_LOG_ARGS = ['log', '--no-walk=unsorted', '--stdin', '--name-only', '--diff-merges=first-parent',
                    '--format=%x01%H%x02%P%x02%s']


def _batched(argv, part, repo):
    """ONE git call over `part` handed in on stdin: its stdout, or None when git refused the whole batch"""
    try:
        r = subprocess.run(['git', '-C', repo] + argv, input='\n'.join(part) + '\n',
                           capture_output=True, text=True, timeout=180, errors='replace')
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


def _read_in_batches(argv, part, repo, take, depth=0):
    """`part` read by ONE git call. A call git refuses - one ambiguous 8-char abbreviation in the list is enough - says
    nothing about the other 499, so it is split in half until the sha git cannot read stands alone: log2(n) extra calls
    for one bad sha, never n. Measured 12-08: without the split 360 of 3,130 landings went per-sha for this reason."""
    out = _batched(argv, part, repo)
    if out is not None:
        take(out)
        return
    if len(part) <= 1 or depth > 3:
        return                              # git cannot read this one: the per-sha call answers it, as it always did
    mid = len(part) // 2
    _read_in_batches(argv, part[:mid], repo, take, depth + 1)
    _read_in_batches(argv, part[mid:], repo, take, depth + 1)


_RESOLVED = {}


def resolved_ids(shas, repo=REPO, chunk=2000):
    """{token git can read: its FULL sha}, ONE `cat-file --batch-check` per 2,000 tokens (git keeps the input order, so
    the answers line up with the tokens). FAIL-SIGNAL-SPEED: the records keep the abbreviation git printed at the time -
    8, 9 or 12 chars - while every batched call answers with FULL ids, so this is what makes a later lookup land; a
    token git cannot read (another repo's sha, a hash that is no object) is simply left out and keeps the per-sha path
    that always answered it."""
    key = os.path.abspath(str(repo))
    got = _RESOLVED.setdefault(key, {})
    want = [s for s in dict.fromkeys(str(x or '') for x in shas) if SHA_RX.match(s) and s not in got]
    for i in range(0, len(want), chunk):
        part = want[i:i + chunk]
        try:
            r = subprocess.run(['git', '-C', repo, 'cat-file', '--batch-check'],
                               input='\n'.join(part) + '\n', capture_output=True, text=True, timeout=180,
                               errors='replace')
        except (OSError, subprocess.SubprocessError):
            continue
        for tok, ln in zip(part, (r.stdout or '').splitlines()):
            bits = ln.split()
            if len(bits) == 3 and bits[1] == 'commit':
                got[tok] = bits[0]
    return got


def _full(sha, repo=REPO):
    """the full id of a sha this pass has already resolved, else the sha unchanged - never a git call"""
    return (_RESOLVED.get(os.path.abspath(str(repo))) or {}).get(str(sha)) or str(sha)


def prefetch_landings(shas, repo=REPO, chunk=None):
    """FAIL-SIGNAL-SPEED: the shas a pass is ABOUT to ask about, read in one call each chunk of them, whatever their age.

    The window log (window_landings) only reaches back WINDOW_N commits, and the events file keeps weeks of them; a sha
    older than the window would otherwise cost its own rev-list + diff-tree pair, which is the 4 h pass this row exists
    to kill. `git log --no-walk --stdin --name-only --diff-merges=first-parent` answers exactly the shas handed to it,
    so a pass pays one call per PREFETCH_CHUNK shas instead of three calls per sha.
    """
    key = os.path.abspath(str(repo))
    got = _PREFETCH.setdefault(key, {})
    asked = _PREFETCH_ASKED.setdefault(key, set())
    want = [s for s in dict.fromkeys(str(x or '') for x in shas) if SHA_RX.match(s) and s not in asked]
    asked.update(want)
    if not want:
        return got
    res = resolved_ids(want, repo)                       # the records keep git's abbreviation; ask by full id
    want = sorted({res.get(s) for s in want if res.get(s)} - set(got))
    if not want:
        _PREFETCH_SHORT[key] = _alias(got)
        return got
    n = int(chunk or PREFETCH_CHUNK)
    for i in range(0, len(want), n):
        _read_in_batches(LANDING_LOG_ARGS, want[i:i + n], repo,
                         lambda out: got.update(_parse_window(out)[0]))
    _trace('PREFETCH-asked-%d-map-%d' % (len(asked), len(got)))
    _PREFETCH_SHORT[key] = _alias(got)
    return got


_UNION = {}
_UNION_SHORT = {}
_UNION_ASKED = {}
UNION_CHUNK = 200
UNION_ARGS = ['diff-tree', '--stdin', '-r', '--name-only', '-m']
SHA40_RX = re.compile(r'^[0-9a-f]{40}$')


def _parse_unions(text, got):
    """`diff-tree --stdin -m` prints the sha once per parent-diff: every file below a sha belongs to that commit's union"""
    cur = None
    for ln in (text or '').splitlines():
        f = ln.strip()
        if not f:
            continue
        if SHA40_RX.match(f):
            cur = f
            got.setdefault(cur, [])
        elif cur is not None:
            got[cur].append(f)
    return got


def prefetch_unions(shas, repo=REPO, chunk=None):
    """FAIL-SIGNAL-SPEED (forge 12-08): the MERGE-UNION files of every sha a pass will ask about, one `git diff-tree
    --stdin -r --name-only -m` per UNION_CHUNK shas. It is the same answer the per-sha `-m` call gives (both parents'
    diffs, unioned), so it is used only where that per-sha call is what the code would do: a merge whose first-parent
    chain does not name ONE own side. Measured on the real repo 12-08: a pass asked about 3,605 shas it had no batched
    answer for and paid 7,273 spawns and 607 s of git for them; this turns that into one call per 200."""
    key = os.path.abspath(str(repo))
    got = _UNION.setdefault(key, {})
    asked = _UNION_ASKED.setdefault(key, set())
    want = [s for s in dict.fromkeys(str(x or '') for x in shas) if SHA_RX.match(s) and s not in asked]
    asked.update(want)
    if not want:
        return got
    res = resolved_ids(want, repo)                       # same reason as prefetch_landings: ask by full id
    want = sorted({res.get(s) for s in want if res.get(s)} - set(got))
    if not want:
        _UNION_SHORT[key] = _alias(got)
        return got
    n = int(chunk or UNION_CHUNK)
    for i in range(0, len(want), n):
        part = want[i:i + n]
        _read_in_batches(UNION_ARGS, part, repo, lambda out: _parse_unions(out, got))
        for s in part:
            got.setdefault(s, [])
    _UNION_SHORT[key] = _alias(got)
    return got


def union_files(sha, repo=REPO):
    """the union files of ONE sha: from the prefetched batch when it has them, else None and the per-sha `-m` call
    answers (the old answer). A 12-char abbreviation is resolved to the full id the batch printed."""
    key = os.path.abspath(str(repo))
    got = _UNION.get(key)
    if got is None:
        return None
    s = _full(sha, repo)                     # deterministic first: the resolved full id
    if s not in got:
        full = None
        for w in (12, 8):
            if len(s) >= w:
                full = _UNION_SHORT.get(key, {}).get(s[:w])
                if full:
                    break
        if not full:
            return None
        s = full
    v = got.get(s)
    return sorted(set(v)) if v is not None else None


def _prefetch(events, lands, repo=REPO):
    """the ask list of a pass, read in batches: the events' own shas and every landing blame can name. Both prefetches
    are ADDITIVE, so a second call after another source adds its events reads only the shas nobody has asked for yet"""
    try:
        ask = [e.get('sha') for e in events]
        if isinstance(lands, list):
            for l in lands:
                # lands is read as (n, dict) pairs by read_jsonl and blame() unpacks them that way; a bare dict is
                # accepted too, so this reads the same two shapes the pass does
                d = l[1] if (isinstance(l, (tuple, list)) and len(l) == 2 and isinstance(l[1], dict)) else l
                if isinstance(d, dict):
                    ask.append(d.get('sha') or d.get('landing'))
        prefetch_landings(ask, repo)
        prefetch_unions(ask, repo)                         # the merge-union answer for the same shas, one call per 200
    except (TypeError, ValueError):
        pass


def window_entry(sha, repo=REPO):
    """the batched entry for one sha, or None - one dict lookup, no git: the pass's own ask list (prefetch_landings)
    first, then the window log's map, which reaches back WINDOW_N commits. The event's 12-char abbreviation is resolved
    to the full id the batch printed; a miss here is what made the whole pass pay per-sha."""

    def _get(store, short, s):
        hit = store.get(s)
        if hit is not None:
            return hit
        for w in (12, 8):                       # the 8, 9 and 12 chars the events and the land records keep
            full = short.get(s[:w]) if len(s) >= w else None
            if full:
                return store.get(full)
        return None

    key = os.path.abspath(str(repo))
    s = _full(sha, repo)                     # the records keep 8, 9 or 12 chars; the batch answers with full ids
    hit = _get(_PREFETCH.get(key) or {}, _PREFETCH_SHORT.get(key) or {}, s)
    if hit is not None:
        return hit
    m = window_landings(repo)
    hit = _get(m, _WINDOW_SHORT.get(key) or {}, s)
    if hit is None:
        _trace('WINDOW-MISS-prefetch-%d-alias-%d-window-%d-repo-%s' % (
            len(_PREFETCH.get(key) or {}), len(_PREFETCH_SHORT.get(key) or {}), len(m), key[-14:]), sha)
    return hit


def _starts_a_window_merge(entry, first):
    """True when this window entry is a merge whose own side is the MASTER side (a sync merge, MERGE-KEY-FF): its
    first-parent diff is what master brought in, so the batched file list must not answer for it"""
    if not entry or len(entry.get('parents') or []) < 2:
        return False
    subj = entry.get('subject') or ''
    if not SYNC_MERGE_RX.match(subj):
        return False
    if SYNC_BY_NAME_RX.match(subj):
        return True
    other = entry['parents'][1]
    return other in (first or set())


def _own_side_is_the_first_parent(entry, first):
    """True when the batched first-parent file list IS the own side _landing_files_uncached would pick.

    Measured on the real repo (100 landings, 12-08): it holds for a commit with one parent, and for a merge whose ONLY
    parent on master's first-parent chain is its first parent - the lander's own shape. It does not hold when both
    parents are on the chain (a sync merge landed by fast-forward: the first-parent diff is what master brought in,
    and the per-sha code answers with the `-m` union), when none is (a fixture or a runner repo), or when the chain
    parent is the second one (MERGE-KEY-FF). Those keep their per-sha calls: 18 of those 100 did, and they are the
    cases MERGE-KEY and MERGE-EMPTY-SIDE were written for."""
    parens = entry.get('parents') or []
    if len(parens) <= 1:
        return True
    on = [p for p in parens if p in (first or set())]
    return len(on) == 1 and on[0] == parens[0] and not _starts_a_window_merge(entry, first)


_MASTER_REACHED = {}
_REACHABLE = {}
_REACH_PREFIX = {}
FULL_SHA_RX = re.compile(r'^[0-9a-f]{40}$')
SHORT_SHA_RX = re.compile(r'^[0-9a-f]{8,40}$')   # git's own abbreviation in the events file (8 or 12 there); see reached_master


def _index(ids):
    """({first 8: full}, {first 12: full}) with an AMBIGUOUS prefix stored as None, so it is never answered from here.
    The events file keeps git's own abbreviation (measured 12-08: 793 of 1076 at 12 chars, 10 at 8), and this is what
    answers those without a spawn"""
    p8, p12 = {}, {}
    for s in ids:
        for n, m in ((8, p8), (12, p12)):
            k = s[:n]
            if k in m and m[k] != s:
                m[k] = None                     # two commits share this prefix: keep merge-base for it
            else:
                m[k] = s
    return p8, p12


def _prefixed(maps, s):
    """the full id s abbreviates, from the index, or None when the index cannot answer it"""
    p8, p12 = maps
    m, n = (p12, 12) if len(s) >= 12 else (p8, 8)
    full = m.get(s[:n]) if m else None
    return full if full and full.startswith(s) else None


def reachable_prefix(repo=REPO):
    """({first 8: full}, {first 12: full}) for the commits origin/master reaches, built once from the same ONE rev-list"""
    key = os.path.abspath(str(repo))
    if key in _REACH_PREFIX:
        return _REACH_PREFIX[key]
    reach = master_reachable(repo)
    if reach is None:
        return {}, {}
    got = _index(reach)
    _REACH_PREFIX[key] = got
    return got


def master_reachable(repo=REPO):
    """EVERY commit origin/master reaches, as a set, from ONE `git rev-list origin/master` per run, or None when git
    cannot answer. FAIL-SIGNAL-SPEED (forge 12-08, row t_26120810223893bb77): the old code asked
    `git merge-base --is-ancestor <sha> origin/master` once PER EVENT, and one spawn costs 1-10 s under this laptop's
    load; the answer for every event at once is this set."""
    key = os.path.abspath(str(repo))
    if key in _REACHABLE:
        return _REACHABLE[key]
    try:
        r = subprocess.run(['git', '-C', repo, 'rev-list', 'origin/master'],
                           capture_output=True, text=True, timeout=300, errors='replace')
    except (OSError, subprocess.SubprocessError):
        return None                          # not cached: a later call may still get the real set
    if r.returncode != 0:
        return None                          # no origin/master (a repo on main): callers keep merge-base
    got = {ln.strip() for ln in (r.stdout or '').splitlines() if ln.strip()}
    if not got:
        return None
    _REACHABLE[key] = got
    return got


_ALL_PREFIX = {}


def repo_prefix(repo=REPO):
    """({first 8: full}, {first 12: full}) for the commits THIS REPO has, from ONE `git rev-list --all`. It is what lets
    reached_master say NO without a spawn: a commit this repo holds that origin/master does not reach is not an
    ancestor - exactly what `merge-base --is-ancestor` answers with exit 1."""
    key = os.path.abspath(str(repo))
    if key in _ALL_PREFIX:
        return _ALL_PREFIX[key]
    try:
        r = subprocess.run(['git', '-C', repo, 'rev-list', '--all'],
                           capture_output=True, text=True, timeout=300, errors='replace')
    except (OSError, subprocess.SubprocessError):
        return {}, {}                        # not cached: a later call may still get the real map
    if r.returncode != 0:
        return {}, {}
    ids = [ln.strip() for ln in (r.stdout or '').splitlines() if ln.strip()]
    if not ids:
        return {}, {}
    got = _index(ids)
    _ALL_PREFIX[key] = got
    return got


def reached_master(sha, repo=REPO):
    """True when sha reached origin/master: `git merge-base --is-ancestor` answers 0 yes, 1 no. When git cannot answer
    (no repo, no origin/master, any other exit) it answers True - the old rule - because a check that cannot see must
    never hide a fault. FAIL-SIGNAL-SPEED: answered from _reachable's sets — ancestor of origin/master iff in its
    rev-list; an abbreviation resolves only when unique in --all; anything the sets cannot resolve (not a commit
    here, ambiguous, sets unavailable) keeps the cannot-answer True, exactly as the per-sha call's other exits did."""
    key = (str(sha), os.path.abspath(str(repo)))
    if key not in _MASTER_REACHED:
        got = _reachable(repo)
        if got is None:
            _MASTER_REACHED[key] = True
        else:
            ms, als = got
            s = str(sha)
            if s in ms:
                _MASTER_REACHED[key] = True
            else:
                hits = _prefix_hits(als, s, repo)
                if len(hits) == 1:
                    _MASTER_REACHED[key] = hits[0] in ms
                elif len(hits) > 1:
                    _MASTER_REACHED[key] = True       # ambiguous abbreviation: merge-base errors -> old rule
                else:
                    # no ref reaches it: a commit the store still holds (deleted branch, detached) is NOT an
                    # ancestor — merge-base answered 1 for exactly those; only an unresolvable sha keeps True
                    _MASTER_REACHED[key] = _object_exists(s, repo) is not True
    return _MASTER_REACHED[key]


_PREFIX = {}                    # (repo, len) -> {prefix: [ids]}: the same "which commits start with this" in one lookup


def _prefix_hits(als, s, repo):
    """every id in `als` that starts with `s`, from a prefix index built once per token length: the scan was 8.6 s of a
    263 s pass (942 events x ~30k ids). Exactly the list `[x for x in als if x.startswith(s)]` gives."""
    if not s:
        return []
    key = (os.path.abspath(str(repo)), len(s))
    idx = _PREFIX.get(key)
    if idx is None:
        idx = {}
        for x in als:
            idx.setdefault(x[:len(s)], []).append(x)
        _PREFIX[key] = idx
    return idx.get(s, [])


def master_reached_only(events, repo=REPO):
    """BRANCH-ONLY (engine 05:47Z, from site 98719): FAIL-SIGNAL counted a seat's OWN verify-fails on its fix branch shas
    as new failures of the file it was fixing, so a PROBLEM fed on its own fix attempts (mira, FREE-FIX fail_signal, 8
    fails 03:17-03:59Z). An event with a sha counts only once that sha reached master; an event with no sha keeps
    today's rule."""
    return [e for e in events if not e.get('sha') or reached_master(e['sha'], repo)]


# a merge OF master INTO a branch: by name ('origin/master', 'master') or by a master commit's sha (the fleet's builders
# write "Merge commit '5dfe9b53...' into engine/cv-codex-verify"); the lander's own "Merge commit '<sha>' into HEAD" is not
SYNC_MERGE_RX = re.compile(r"^Merge (?:remote-tracking )?(?:branch|commit) '(?:(?:origin/)?master|[0-9a-f]{7,40})'(?: of \S+)? "
                           r"into (?!HEAD$|master$)\S+$", re.I)


SYNC_BY_NAME_RX = re.compile(r"^Merge (?:remote-tracking )?branch '(?:origin/)?master'", re.I)
LANDER_MERGE_RX = re.compile(r"^Merge commit '[0-9a-f]{7,40}' into HEAD$")


def is_master_sync(sha, parents, repo=REPO, subject_of=None, first=None):
    """MERGE-KEY-FF-2 (the verifier of 52c59deb): a merge OF master INTO a branch. Named ('origin/master', 'master') it is one;
    by a bare sha ("Merge commit 'abcdef1' into feat") only when that merged commit is master's own - a lander merge
    ('Merge commit ... into HEAD') or a commit on master's first-parent chain - never another branch's commit merged in"""
    subject_of = subject_of or (lambda s: commit_subject(s, repo))
    subj = subject_of(sha)
    if not SYNC_MERGE_RX.match(subj):
        return False
    if SYNC_BY_NAME_RX.match(subj):
        return True
    other = parents[1] if len(parents) > 1 else ''
    on_chain = (first if first is not None else first_parent(repo))
    return other in on_chain or bool(LANDER_MERGE_RX.match(subject_of(other)))


def commit_subject(sha, repo=REPO):
    """a commit's subject line, or '' when git cannot read it (from the pass snapshot when it holds the sha)"""
    snap = _snapshot(repo)
    if snap is not None:
        subj = snap['subject'].get(str(sha))
        if subj is not None:
            return subj
    try:
        r = subprocess.run(['git', '-C', repo, 'log', '-1', '--format=%s', sha], capture_output=True, text=True, timeout=60)
        return (r.stdout or '').strip()
    except (OSError, subprocess.SubprocessError):
        return ''


def _trace(tag, sha='', repo=REPO):
    """FAIL-SIGNAL-SPEED diagnosis: B4L_FS_MISS=<file> writes one line per decision, so a pass can be read instead of
    guessed at. Costs nothing unless the variable is set."""
    if not os.environ.get('B4L_FS_MISS'):
        return
    try:
        with io.open(os.environ['B4L_FS_MISS'], 'a', encoding='utf-8') as fh:
            fh.write('%s %s\n' % (tag, str(sha)[:12]))
    except OSError:
        pass


_PAIR = {}                      # (repo, against, sha) -> every path `diff-tree -r --name-only against sha` names
# FAIL-SIGNAL-SPEED-2: the tree walk reads through the reader the pass already has (_catfile_proc/_BLOB_PROC above,
# master 90b4be8e1) - ONE `git cat-file --batch` process per repo answers blobs, commits and trees alike.


def _read_object(rev, repo=REPO):
    """(oid, type, bytes) of one object through the batch reader, or None when git cannot answer. `<rev>^{tree}`
    resolves a commit to its tree in the same round trip: no separate spawn."""
    proc = _catfile_proc(repo)
    if proc is None:
        return None
    try:
        proc.stdin.write(('%s\n' % rev).encode('utf-8'))
        proc.stdin.flush()
        head = proc.stdout.readline().decode('utf-8', 'replace').split()
        if len(head) < 3:                                # "<rev> missing" / "<rev> ambiguous": the stream stays aligned
            return None
        size = int(head[2])
        data = proc.stdout.read(size)
        proc.stdout.read(1)                              # the LF that follows every object
        if len(data) != size:
            return None
        return head[0], head[1], data
    except (OSError, ValueError):
        _BLOB_PROC[os.path.abspath(str(repo))] = False     # a broken stream is never read again; the caller spawns instead
        return None


def _tree_entries(data):
    """a raw tree object as {name: (mode, oid)}: `<mode> <name>\\0<20 raw bytes>` repeated, no separator"""
    out = {}
    i, n = 0, len(data or b'')
    while i < n:
        sp = data.find(b' ', i)
        if sp < 0:
            return None
        nul = data.find(b'\0', sp + 1)
        if nul < 0 or nul + 21 > n:
            return None
        mode = data[i:sp].decode('ascii', 'replace')
        name = data[sp + 1:nul].decode('utf-8', 'replace')
        out[name] = (mode, data[nul + 1:nul + 21].hex())
        i = nul + 21
    return out


_ENTRIES = {}                   # (repo, tree oid) -> {name: (mode, oid)}: ONE parse per tree for the whole pass


def _entries_of(oid, repo=REPO):
    """the entries of one tree object read by id, or None. MEMOISED: the pass walks 1,205 pairs and the SAME directory
    tree shows up in many of them (measured 12-08: 5,647 parses, 50 s of a 263 s pass)"""
    key = (os.path.abspath(str(repo)), oid)
    got = _ENTRIES.get(key)
    if got is None:
        obj = _read_object(oid, repo)
        if obj is None or obj[1] != 'tree':
            return None
        got = _tree_entries(obj[2])
        if got is None:
            return None
        _ENTRIES[key] = got
    return got


def _all_files(oid, prefix, repo=REPO, depth=0):
    """every file path under one tree object: what `diff-tree -r` prints for a directory that came or went. A submodule
    (mode 160000) is a file entry for `-r`, never a directory to walk into."""
    if depth > 40:
        return []
    entries = _entries_of(oid, repo)
    if entries is None:
        return []
    out = []
    for name, (mode, child) in entries.items():
        path = prefix + name
        if mode == '40000':
            out.extend(_all_files(child, path + '/', repo, depth + 1))
        else:
            out.append(path)
    return out


def _pair_files(a, b, repo=REPO):
    """every path `git diff-tree -r --name-only <a> <b>` names, read from the two trees through the ONE batch reader. The
    walk visits a directory only when its id changed and stops at every name both sides hold unchanged, which is what
    makes a sync merge - two trees thousands of directories apart - cheaper than spawning git for each landing. None
    when git cannot answer, so the caller keeps its per-sha call."""
    ra, rb = _read_object('%s^{tree}' % a, repo), _read_object('%s^{tree}' % b, repo)
    if ra is None or rb is None or ra[1] != 'tree' or rb[1] != 'tree':
        return None
    ea0, eb0 = _tree_entries(ra[2]), _tree_entries(rb[2])
    if ea0 is None or eb0 is None:
        return None
    found = set()
    stack = [('', ea0, eb0)]
    while stack:
        prefix, ea, eb = stack.pop()
        for name in list(ea) + [k for k in eb if k not in ea]:
            e1, e2 = ea.get(name), eb.get(name)
            if e1 == e2:
                continue
            path = prefix + name
            t1 = bool(e1) and e1[0] == '40000'
            t2 = bool(e2) and e2[0] == '40000'
            if t1 and t2:                                # both directories: only a changed one is walked into
                na, nb = _entries_of(e1[1], repo), _entries_of(e2[1], repo)
                if na is None or nb is None:
                    return None
                stack.append((path + '/', na, nb))
                continue
            if t1:
                found.update(_all_files(e1[1], path + '/', repo))
            elif t2:
                found.update(_all_files(e2[1], path + '/', repo))
            if not t1 and not t2:
                found.add(path)                          # a file changed, or came, or went
            elif e1 and e2:
                found.add(path)                          # `-r` names the entry itself on a change of type too
            # one side a directory and the other absent: only its files are named, never the directory
    return sorted(found)


def pair_files(a, sha, repo=REPO):
    """the memoised two-tree diff of ONE landing, or None when the batch reader could not answer"""
    key = (os.path.abspath(str(repo)), str(a), str(sha))
    if key in _PAIR:
        return _PAIR[key]
    got = _pair_files(a, sha, repo)
    if got is not None:
        _PAIR[key] = got
    return got


def prefetch_files(shas, repo=REPO):
    """FAIL-SIGNAL-SPEED-2: read every landing's own-side files BEFORE the sources ask for them, through the batch
    reader. Only a sha the landing map already holds is read: a sha outside it kept its per-sha calls (prefetch_landings
    told the same story), so this adds no spawn of its own - it turns 1,346 per-sha `diff-tree` calls into a walk of the
    two trees, one `cat-file --batch` process for the whole pass."""
    land = _PREFETCH.get(os.path.abspath(str(repo))) or {}
    n = 0
    for s in shas:
        full = _full(s, repo)
        if not full or full not in land:
            continue
        try:
            landing_files(full, repo)
            n += 1
        except (OSError, ValueError, TypeError):
            continue
    return n


def _landing_files_uncached(sha, repo=REPO):
    """the files a commit changed on its OWN side. `diff-tree` is the command, never `git show --stat`: a MERGE commit
    has no stat at all, and 23 of the 40 landings I sampled are merges (measured 11-28 21:2xZ). A merge has TWO
    boundaries, and `-m` unions them, so a verify fail on a branch that merged master in was keyed by a file only
    MASTER changed - the 11-28 tools/free_flow.py cluster of 12 events (cdd300f0 merged master into a stream_switch
    branch; the findings named stream_switch.py, the key became free_flow.py). MERGE-KEY: the own side is the diff
    against the parent on origin/master's first-parent chain; when that chain cannot name one side (a runner, a
    fixture with no origin/master), the old union is kept."""
    sha = _full(str(sha), repo)                  # the records keep git's abbreviation; the snapshot is keyed by full id
    snap = _snapshot(repo)                       # FAIL-SIGNAL-SPEED: parents/subject/files from one log when held
    parents = snap['parents'].get(str(sha)) if snap is not None else None
    if parents is None:
        # FAIL-SIGNAL-SPEED-2: the snapshot log reaches back over origin/master's HISTORY only; a sha it does not hold
        # (a branch-only commit, one this clone lost) is answered by the pass's own batched ask map instead - measured
        # 12-08: 296 per-sha `rev-list --parents` calls, 296 s of a 334 s pass
        entry = window_entry(sha, repo)
        if entry is not None:
            parents = list(entry.get('parents') or [])
    if parents is None:
        try:
            r = subprocess.run(['git', '-C', repo, 'rev-list', '--parents', '-n', '1', sha],
                               capture_output=True, text=True, timeout=60)
            parents = (r.stdout or '').split()[1:]
        except (OSError, subprocess.SubprocessError):
            return []
    against = None
    if len(parents) >= 2:
        on = [p for p in parents if p in first_parent(repo)]
        if len(on) == 1:
            against = on[0]
        # MERGE-KEY-FF (engine 11-29, the Opus review of c16e2cb9, verified on 0f883b6a): a branch whose tip is 'Merge
        # origin/master into <branch>' (Rule 5.4's sync) lands by FAST-FORWARD, so that merge and its FIRST parent (the
        # branch's own commit) are both on master's first-parent chain and the master side (the second parent) is not -
        # the diff above was taken against the branch's own parent and returned only what master brought in
        # (0f883b6a keyed tools/guard_watch.py instead of tools/vitals.py). A merge OF master INTO a branch is told by its
        # own subject: its master side is the second parent.
        if against == parents[0] and is_master_sync(sha, parents, repo):
            against = parents[1]
    def _diff_single(a):
        if a:
            # FAIL-SIGNAL-SPEED-2 (forge 12-08): a two-tree diff comes from the batch tree reader - both trees read through
            # ONE `git cat-file --batch` process for the whole pass - so a side the snapshot did not answer costs a walk,
            # not a spawn. The call below stays for `diff-tree -m` (a is None: the union of every parent) and for a repo
            # git cannot read.
            got = pair_files(a, sha, repo)
            if got is not None:
                _trace('PAIR', sha)
                return got
        cmd = ['git', '-C', repo, 'diff-tree', '-r', '--name-only', '--no-commit-id']
        cmd += [a, sha] if a else ['-m', sha]
        _trace('DIFF', sha)
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        except (OSError, subprocess.SubprocessError):
            return []
        return sorted({ln.strip() for ln in (r.stdout or '').splitlines() if ln.strip()})

    def _diff(a):
        # FAIL-SIGNAL-SPEED: the snapshot's first-parent diff answers the a==parents[0] side and the
        # single-parent case with no spawn; the -m union of a 2-parent merge is files1 | diff-vs-P2;
        # every other side (root, octopus, sha outside the snapshot) keeps today's single call.
        if snap is not None:
            f1 = snap['files1'].get(str(sha))
            if f1 is not None:
                if a is not None and parents and a == parents[0]:
                    return sorted(set(f1))
                if a is None and len(parents) == 1:
                    return sorted(set(f1))
                if a is None and len(parents) == 2:
                    return sorted(set(f1) | set(_diff_single(parents[1])))
        return _diff_single(a)

    if against is None:
        # no ONE own side (a merge of master into a branch, a branch commit whose parent is off master's chain): the
        # answer is `diff-tree -m`, read for the whole pass in one batched call (FAIL-SIGNAL-SPEED; prefetch_unions).
        # `_diff(None)` below still answers from the snapshot when the batch did not cover the sha.
        u = union_files(sha, repo)
        if u is not None:
            _trace('UNION', sha)
            return [f for f in u if f.endswith('.py')]
        _trace('UNION-MISS', sha)
    files = _diff(against)
    if not files and len(parents) >= 2:
        # MERGE-EMPTY-SIDE (engine's FIX 01:42Z): a merge whose diff against the master-side parent is EMPTY brought its
        # change from the OTHER side, so that side is the commit's own change. Measured: 993770f3 (Merge 'X' into
        # engine_he...) has an empty first-parent diff and tools/seat_model_sync.py through its second parent - the old
        # code stopped at the empty side and keyed the review 'codex-verify'.
        for p_ in parents:
            if p_ == against:
                continue
            files = _diff(p_)
            if files:
                break
    return [f for f in files if f.endswith('.py')]


_FILES_CACHE = {}


def landing_files(sha, repo=REPO):
    """a landing's .py files, MEMOISED per (sha, repo): MINT-GUARD asks once per cluster, and without this that is one git
    subprocess per (key, landing) pair - thousands of them, and the hourly pass never finished (measured 03:2xZ)."""
    k = (str(sha), str(repo))
    if k not in _FILES_CACHE:
        _FILES_CACHE[k] = _landing_files_uncached(sha, repo)
    return _FILES_CACHE[k]


TEST_RX = re.compile(r'(^|/)test_|_test\.py$')
SHA_RX = re.compile(r'^[0-9a-fA-F]{7,40}$')     # HEAD-KEY: only a commit id can name the files a failure belongs to


DOC_TOOL_RX = re.compile(r'\b(tools/[A-Za-z0-9_./-]+\.py)\b')


def doc_area_tool(sha, repo=REPO):
    """the tool a docs/build/<area>.md change is ABOUT, read from the doc itself (its own header names the tool). Measured
    11-29 01:5xZ: 81aa8805 and 1dfabe1f changed only docs/build/lander.md, a doc entry about the lander, and keying them by
    nothing dropped ten unrelated reviews into one 'codex-verify' bucket."""
    snap = _snapshot(repo)                       # FAIL-SIGNAL-SPEED: the snapshot's name list for a non-merge sha
    docs = None
    if snap is not None:
        parents = snap['parents'].get(str(sha))
        files = snap['files1'].get(str(sha)) if parents is not None else None
        if files is not None and len(parents) < 2:
            docs = [f for f in files if f.startswith('docs/build/') and f.endswith('.md')]
    if docs is None:
        try:
            r = subprocess.run(['git', '-C', repo, 'show', '--name-only', '--format=', sha],
                               capture_output=True, text=True, timeout=60)
        except (OSError, subprocess.SubprocessError):
            return ''
        docs = [f.strip() for f in (r.stdout or '').splitlines() if f.strip().startswith('docs/build/') and f.strip().endswith('.md')]
    for d in docs:
        body = _blob_text(sha, d, repo)
        m = DOC_TOOL_RX.search(body or '')
        if m:
            return m.group(1)
    return ''


def primary_file(sha, files_fn=None):
    """the ONE tool file a failure on this commit belongs to: a non-test tools/*.py first, then any non-test .py, then a
    test. A commit's own file set is the honest 'tool file' key the brief asks for - the sha is EVIDENCE, never a key:
    keying 232 verify fails by sha made 232 clusters of one event each, which is the one-row-per-event the brief forbids."""
    # HEAD-KEY (engine 12-07, row t_26120702263617344f): a record whose sha is a NAME (46 codex-verify FAILs carry 'HEAD')
    # resolves to whatever commit is checked out NOW, not the commit that was judged - 53 unrelated reviews keyed to
    # tools/desktop_node.py and minted 'PROBLEM tools/desktop_node.py: 50 failure(s)'. A name is no evidence of a file.
    if files_fn is None and not SHA_RX.match(str(sha or '')):   # a seam's files_fn names its own files, label or not
        return ''
    files = (files_fn or landing_files)(sha) or []
    if not files:
        return doc_area_tool(sha) if files_fn is None else ''   # a docs-only change keys by the tool its BUILD doc names

    def rank(f):
        # non-Python files rank below test files: a docs-only landing must not outrank a test
        is_py = f.endswith('.py')
        is_test = TEST_RX.search(f)
        if is_py and f.startswith('tools/') and not is_test:
            return (0, f)
        if is_py and not is_test:
            return (1, f)
        if is_py and is_test:
            return (2, f)
        return (3, f)
    return sorted(files, key=rank)[0]


def _same_file(key, f):
    """True when an event's key and a landing's file name the SAME file even in different forms: the key can be an
    absolute path (/build/src/main.py) while a landing lists it repo-relative (src/main.py), and a bare substring test
    (`key in f`) then finds nothing. A trailing-components match is trusted only across the absolute/relative boundary,
    where one form is the other's tail: two relative paths that merely share a tail (src/main.py, other/src/main.py)
    are different files. The old substring test stays as the fallback for a bare module name, which is still how many
    events key their file."""
    raw_a = str(key or '').replace('\\', '/')
    raw_b = str(f or '').replace('\\', '/')
    a, b = raw_a.strip('/'), raw_b.strip('/')
    if not a or not b:
        return False
    if a == b:
        return True
    if raw_a.startswith('/') != raw_b.startswith('/') and (a.endswith('/' + b) or b.endswith('/' + a)):
        return True
    return '/' not in a and a in b


def blame(events, lands, landing_files_fn=landing_files):
    """attach the sha of the landing that caused an event. An event that NAMES a landed sha blames it outright (a verify
    FAIL names the commit it reviewed - 197 of 232 do); otherwise the closest landing within BLAME_WINDOW_S that touched
    the event's key wins."""
    by_sha = {}
    for _n, d in lands:
        if str(d.get('kind') or '').upper() != 'LANDED':
            continue
        sha, t = str(d.get('sha') or ''), _epoch(d.get('at'))
        if sha and t:
            by_sha[sha] = t
    files = {sha: set(landing_files_fn(sha)) for sha in by_sha}
    for e in events:
        t, key = _epoch(e.get('at')), str(e.get('key') or '')
        own = str(e.get('sha') or '')
        if own:
            for sha in by_sha:                          # the event names its own landing: no window, no file match
                if len(own) >= 7 and (sha.startswith(own) or own.startswith(sha[:12])):
                    e['sha'] = sha[:12]
                    own = e['sha']
                    break
            if own:
                e['sha'] = own[:12]
            continue
        if t is None or not key:
            continue
        best, best_dt = None, None
        for sha, lt in by_sha.items():
            if abs(t - lt) > BLAME_WINDOW_S:
                continue
            hit = any(_same_file(k, f) for f in files.get(sha, ()) for k in (key,))
            if not hit:
                continue
            dt_ = abs(t - lt)
            if best_dt is None or dt_ < best_dt:
                best, best_dt = sha, dt_
        if best:
            e['sha'] = best[:12]
    return events



# -- TRIAGE: cluster, rank, mint once --------------------------------------------------------------------------------
def clusters(events, now=None):
    """{key: {n, cost_min, sources, classes, first_at, last_at, sha}} - one cluster per key, ranked by cost x repeats"""
    now = now if now is not None else time.time()
    out = {}
    for e in events:
        t = _epoch(e.get('at'))
        if t is None or now - t > REPEATS_WINDOW_S:
            continue
        c = out.setdefault(str(e.get('key') or '?'), {'n': 0, 'cost_min': 0.0, 'sources': set(), 'classes': set(),
                                                      'first_at': '', 'last_at': '', 'first_t': None, 'last_t': None,
                                                      'sha': '', 'ref': '', 'refs': []})
        c['n'] += 1
        c['cost_min'] += float(e.get('cost_min') or 0)
        c['sources'].add(str(e.get('source')))
        c['classes'].add(str(e.get('class')))
        ea = str(e.get('at') or '')
        # FIRST-LAST by instant, never by string: ISO times with different UTC offsets ('+00:00' vs 'Z', '-05:00') do not
        # sort by time as strings, so the old min()/max() could name a later event as first (PHONE-REVIEW, corrected).
        if c['first_t'] is None or t < c['first_t']:
            c['first_t'], c['first_at'] = t, ea
        if c['last_t'] is None or t > c['last_t']:
            c['last_t'], c['last_at'] = t, ea
        if e.get('sha') and not c['sha']:
            c['sha'] = str(e['sha'])
        if e.get('ref') and not c['ref']:
            c['ref'] = str(e['ref'])[:160]
        if e.get('ref') and str(e['ref'])[:160] not in c['refs'] and len(c['refs']) < CORR_REFS:
            c['refs'].append(str(e['ref'])[:160])
    for c in out.values():
        c.pop('first_t', None)
        c.pop('last_t', None)
        c['sources'], c['classes'] = sorted(c['sources']), sorted(c['classes'])
        c['score'] = round(c['cost_min'] * max(1, c['n']), 1)     # cost x repeats, the brief's rank
    return out


# -- DECLARED PAUSES: a fault we chose to have is not a failure ------------------------------------------------
JOBS_FILE = os.path.join(HOME, 'B4L', 'jobs', 'jobs.json')
PAUSE_NOTE_STATE = os.path.join(ENG, 'fail_pause_notes.json')
PAUSE_NOTE_EVERY_S = 24 * 3600        # an open row gets ONE note a day per paused cluster, never a note an hour
# Engine's 21:54Z triage: 4 of the 8 PROBLEM rows the job minted were on-purpose pauses. Each entry names the keys and
# the declaration it rests on; `since` is the instant that declaration began, read from the admin's own word quoted in
# the job's why_paused. The backers are the jobs the fleet already marks disabled ON PURPOSE (vitals.paused_jobs,
# feed_age_check's PAUSED map and live_loop_feed.paused_writers all read jobs.json this way) - so an entry applies only
# while its backers are still paused, and a pause that was resumed cannot keep hiding a real fault.
DECLARED_PAUSES = [
    {'keys': ['gpu_duty', 'stage2_days'], 'backers': ['engine_1000_feed', 'forge_feed'],
     'since': '2026-11-26T17:15:00Z',
     'why': "the admin strategy freeze: FREE-FLEET-FREEZE (the admin 11-26 12:1x PM local, quoted by the backers)"},
    {'keys': ['phone_seats'], 'backers': ['engine_1000_feed', 'forge_feed'],
     'since': '2026-11-26T17:15:00Z',
     'why': 'the card supply is held: FREE-FLEET-FREEZE (the admin 11-26 12:1x PM local)'},
    {'keys': ['uptime'], 'backers': ['wifi_keep', 'wifi_prefer', 'wifi_reconnect'],
     'since': '2026-11-28T17:20:00Z',
     'why': "the Wi-Fi keeper is paused until Starlink (the admin 11-28 ~12:2x PM local: 'close the keep wifi alive tool')"},
]


def paused_jobs(path=JOBS_FILE):
    """{name: why} for every job disabled ON PURPOSE - the fleet's own convention, read here the way
    vitals.paused_jobs, feed_age_check's PAUSED map and live_loop_feed.paused_writers read it. {} when unreadable."""
    try:
        doc = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    rows = doc.get('jobs') if isinstance(doc, dict) else doc
    out = {}
    for j in rows or []:
        if not isinstance(j, dict) or j.get('enabled') is not False:
            continue
        w = j.get('why_paused') or (j.get('why') if str(j.get('why') or '').startswith('PAUSED') else '')
        if w:
            out[str(j.get('name'))] = str(w)
    return out


def declared_pauses(jobs=None, declares=None):
    """({key: {since, why}}, [(why, [backers no longer paused])]) - the pauses still declared TODAY. An entry whose
    backers are not all paused is DROPPED and reported, so the table can never keep a resumed fault suppressed."""
    jobs = paused_jobs() if jobs is None else jobs
    out, stale = {}, []
    for d in (DECLARED_PAUSES if declares is None else declares):
        backers = d.get('backers') or []
        missing = [b for b in backers if b not in jobs]
        if missing:
            stale.append((d.get('why'), missing))
            continue
        for k in d.get('keys') or []:
            out[k] = {'since': _epoch(d.get('since')), 'why': d.get('why'), 'backers': backers}
    return out, stale


def _since(pause):
    """the pause's start as an instant: declared_pauses() normalizes it already, but a raw declaration carries the
    timestamp STRING the events store uses - comparing that string to an event's float is a TypeError, not a verdict."""
    s = (pause or {}).get('since')
    return s if s is None or isinstance(s, (int, float)) else _epoch(s)


def pause_covers(events, pause):
    """Does a STANDING declared pause explain this whole cluster? Two shapes, both "we chose this":
      - every event is INSIDE the pause: the reds are the paused state itself;
      - every event is BEFORE it: the fault stopped when the pause began, so the reds are history, not a live fault.
    Measured 11-28 22:0xZ, and it is why this rule exists: gpu_duty (16 events), stage2_days (2) and phone_seats (18)
    have had ZERO reds since the 11-26 freeze - every one of their events precedes it. Engine's wording ("a cluster whose
    events all fall inside a declared pause") covers the first shape; this covers the same truth from the other side.
    A cluster with events on BOTH sides is NOT covered: it kept failing through the pause, so the pause does not explain
    it - it is named as straddling and still mints."""
    since = _since(pause)
    if since is None:
        return False
    ts = [_epoch(e.get('at')) for e in events]
    ts = [t for t in ts if t is not None]
    if not ts:
        return False
    return all(t >= since for t in ts) or all(t < since for t in ts)


def pause_shape(events, pause):
    """'inside' | 'before' | 'straddles' | '' - what the cluster looks like against the pause, for the printed line"""
    since = _since(pause)
    ts = [t for t in (_epoch(e.get('at')) for e in events) if t is not None]
    if since is None or not ts:
        return ''
    before = sum(1 for t in ts if t < since)
    if before == 0:
        return 'inside'
    if before == len(ts):
        return 'before'
    return 'straddles' 


def note_paused_once(key, row_id, pause, note_row, dry=False, state_path=None, now=None):
    """ONE note a day per paused cluster on the row that already exists - a declared pause is news once, not hourly.
    Returns True when a note was written."""
    now = now if now is not None else time.time()
    path = state_path or PAUSE_NOTE_STATE
    try:
        st = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        st = {}
    last = float(st.get(key) or 0)
    if now - last < PAUSE_NOTE_EVERY_S:
        return False
    if not dry:
        note_row(row_id, 'DECLARED PAUSE, not a fault (fail_signal %s): %s. The cluster is held while the pause stands; '
                         'this row is not a fix target until it ends.' % (_iso(now), pause.get('why')))
        st[key] = now
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(st, f, sort_keys=True)
        except OSError:
            pass
        return True
    return False


def mintable(cl, min_cost=MIN_COST, max_n=None):
    """the clusters above the line, hardest first - and never more than max_n of them (the brief's top 8)"""
    tops = [(k, v) for k, v in sorted(cl.items(), key=lambda kv: -kv[1]['score']) if v['score'] >= min_cost]
    return tops[:max_n] if max_n else tops


def live_green(tops, events, states):
    """([(key, cluster) to mint], [keys dropped]) - LIVE-GREEN: a cluster whose key is a vitals meter the NEWEST reading
    reports GREEN is a recovered fault, and minting it sends FREE-FIX seats after a dead one (measured 11-28 23:0xZ:
    lead_share, empty_shards, live_stale and uptime were GREEN while their clusters minted 4 rows and 8 seat rows).
    Only a cluster whose EVERY event is vitals-sourced is dropped: a tool-file key carrying verify fails is never
    touched by this rule."""
    src = {}
    for e in events:
        src.setdefault(str(e.get('key')), set()).add(str(e.get('source')))
    keep, done = [], []
    for k, c in tops:
        if str(states.get(k) or '').upper() == 'GREEN' and src.get(k) == {'vitals'}:
            done.append(k)
        else:
            keep.append((k, c))
    return keep, done


# A Python finding may have spaces in its path. Other keys still end at the first whitespace or title separator.
PROBLEM_RX = re.compile(r'PROBLEM\s+(.+?(?=:\s+\d+\s+(?:failures?|corrections?)\(s\)\s+in\s+\d+\s+[hd],\s+score\s+-?\d+(?:\s|$))|correction:.+?(?=:\s+\d+\s+(?:failures?|corrections?)\(s\)\s+in\s+\d+\s+[hd],\s+score\s+-?\d+(?:\s|$))|correction:.+(?=:\s+\d+\s+(?:failures?|corrections?)(?:\(s\))?(?:\s+in\s+\d+\s+[hd],\s+score\s+-?\d+)?(?:\s|$))|[\w./\\+@~%() =#,;!$&\'`\[\]^-]*\.py(?!\s*:\s*[A-Za-z])(?:(?::\s+\d+\s+(?:failures?|corrections?)\b)|:(?!\s+\d+\s+(?:failures?|corrections?)\b)[^:]*|[^:])*(?=:\s+\d+\s+(?:failures?|corrections?)\b)|[\w./\\+@~%() =#,;!$&\'`\[\]^-]+?\.py(?=:\s|$)|(?:(?!\.py:\s).)+?(?=:\s+\d+\s+(?:failures?|corrections?)\(s\)\s+in\s+\d+\s+[hd],\s+score\s+-?\d+(?:\s|$))|(?:(?!\.py:\s).)+(?=:\s+\d+\s+(?:failures?|corrections?)\b)|\S+?)(?::\s|\s|$)')


def problem_rows(rows):
    """{key: {'id', 'status'}} from the board rows a caller read - 'PROBLEM <key>' rows only.
    The key comes back WITHOUT the title's colon: with `PROBLEM\\s+(\\S+)` it was 'live_stale:' while a cluster's key is
    'live_stale', so no open row ever matched and the job re-minted the same eight rows every run (17 rows for 8 clusters
    in three minutes, measured 11-28 21:5xZ).
    A VOID row holds nothing and reopens nothing - it is skipped, and it would otherwise win the key, because the board
    answers newest-first and a voided duplicate IS the newest row with that title. Where several rows share a key the OPEN
    one wins, so an open row is held even when a closed or voided copy sits in front of it."""
    out = {}
    for r in rows or []:
        m = PROBLEM_RX.match(str(r.get('title') or ''))
        if not m:
            continue
        st = str(r.get('status') or '')
        if st == 'void':
            continue
        key, row = m.group(1).replace('\\', '/'), {'id': str(r.get('id') or ''), 'status': st, 'done_at': str(r.get('done_at') or '')}
        cur = out.get(key)
        if cur is None:
            out[key] = row
            continue
        cur_open, new_open = cur['status'] in OPEN_STATUSES, st in OPEN_STATUSES
        if new_open and not cur_open:
            out[key] = row                                   # an OPEN row always wins: it holds the key
        elif new_open == cur_open and not new_open:
            # CLOSED-ROW-LATEST (CODEX-VERIFY 5675dfc4, :797): several closed rows for one key used to be decided by READ
            # ORDER, so the close time in the quiet test could be an older row's and the verdict flipped on ordering rather
            # than on the newest fix. The LATEST close is the one that matters; an unreadable close is the earlier of two.
            if (_epoch(row.get('done_at')) or 0) > (_epoch(cur.get('done_at')) or 0):
                out[key] = row
    return out


OPEN_STATUSES = ('todo', 'claimed', 'running', 'blocked')
REOPEN_WORDS = 'the cluster came back after its fix landed: the fix failed'
REOPEN_UNPROVEN = ('the cluster is above the line and this row is closed, but the close time or the newest failure time is '
                   'unreadable - so this is NOT proof that the fix failed')
KEY_SOURCES_HINT = ('the events this cluster holds come from: %s. do_not_repeat for the file first; the top PLAYBOOK '
                    'bullets are the memory to read before the fix.')


def cap_tops(tops, known, max_n):
    """the run's top-N cap, with the admin's corrections outside it: every other cluster keeps the cap of max_n, and EVERY
    correction class above the line posts in the pass (CORRECTION-LOOP-ALL: no per-run cap on new correction rows).
    Measured on the live dry pass 11-29 01:0xZ: tool files scoring
    3,000-14,000 filled all 8 places, so no correction class would ever post; a first version gave them 2 new rows a run and
    CODEX-VERIFY failed it (three classes with two corrections each, only two posted that pass). One row per key while it is
    open keeps this to one row per class, ten at most, once; a class whose row is already open is held as before."""
    is_corr = lambda kv: kv[0].startswith(CORR_PREFIX)                       # noqa: E731
    is_open = lambda kv: (known or {}).get(kv[0], {}).get('status') in OPEN_STATUSES   # noqa: E731
    rest = [kv for kv in tops if not is_corr(kv)][:max_n]
    held = [kv for kv in tops if is_corr(kv) and is_open(kv)]
    new = [kv for kv in tops if is_corr(kv) and not is_open(kv)]
    return sorted(rest + held + new, key=lambda kv: -kv[1]['score'])


def corrections_note(key, c):
    """CORRECTION-LOOP: the note of a correction row - the class, the count, the fault words with their time, and where the
    admin's lines are in full. No name or id of his is copied: the digest holds the lines, and only the lead reads it.
    CORRECTION-GUARD (PROBLEM correction:selfblock t_26113018035060fe69): a class that already has a guard on disk carries
    it in the note, so the fixer arms or extends that guard instead of re-describing the fault."""
    cls = key[len(CORR_PREFIX):]
    return ('The admin corrected the lead %d time(s) as "%s" in the last 24 h (the loop reads a class of %d or more). The fault '
            'words each message matched, with the admin\'s local time: %s. His lines in full: %s. The fix is a change to how the '
            'lead works (a playbook line, a hook, a tool), judged on the meter %s_corrections and on fail:%s over 7 days.%s' % (
                c['n'], cls, CORR_MIN, '; '.join(c.get('refs') or [c.get('ref') or '?']), CORR_DIGEST, cls, key,
                (' ' + guard_line(cls)) if guard_line(cls) else ''))


# CORRECTION-GUARD (t_26113018035060fe69): the guard each correction class already has on disk. selfblock is the class the
# admin corrected three times (11-29 "caps", 11-30 "blocking yourself" / "blocked your self") while both tools existed.
CLASS_GUARD = {'selfblock': ('tools/selfblock_guard.py', 'tools/selfblock_stop.py')}


def guard_line(cls, root=None):
    """the guard a correction class already has on disk, as one line for its row; '' when the class has none. A guard that is
    not on disk is said as MISSING: the class then needs a guard written, never another playbook line.

    PHONE-REVIEW (engine 11-30 19:12Z, on t_261130181251d7d7f7): the guards live BESIDE this file, so the default root is
    this tool's own checkout (the tree that is really running: the live checkout, a worktree, or a test's fenced copy). REPO
    is home-derived (~/Desktop/bull4life_engine_v9) and a fenced HOME turned an existing guard into a false GUARD MISSING."""
    files = CLASS_GUARD.get(str(cls)) or ()
    if not files:
        return ''
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if root is None else root
    missing = [f for f in files if not os.path.exists(os.path.join(root, f))]
    if missing:
        return 'GUARD MISSING: %s - the class has no armed guard on disk, so the fix is to write one.' % ', '.join(missing)
    return ('GUARD EXISTS: %s - arm or extend it (Rule 0.4: its refusal names what it protects and how to change it), never '
            're-describe the fault in a playbook line.' % ', '.join(files))



def landings_for_key(lands, key, files_fn=None):
    """[(at, sha)] for every LANDED landing whose files include `key`, newest first. `key` must look like a file (a meter or
    an alarm has no file, and no landing can have touched it). This is the same join blame() uses, read the other way
    round: a landing that touched the file AFTER the cluster's newest failure is a FIX for that cluster."""
    k = str(key or '')
    if '/' not in k or not k.endswith('.py'):
        return []
    fn = files_fn or landing_files
    out = []
    for _n, d in lands or []:
        if str(d.get('kind') or '').upper() != 'LANDED':
            continue
        sha, at = str(d.get('sha') or ''), _epoch(d.get('at'))
        if not sha or at is None:
            continue
        if any(_same_file(k, f) for f in (fn(sha) or [])):
            out.append((at, sha))
    return sorted(out, reverse=True)


def blamed_shas(cluster):
    """{sha[:12]} the commits the cluster's own events NAME - the reviewed commits that FAILED. A landing of one of these
    can never be that cluster's fix: codex_verify runs on a READY sha BEFORE it lands (measured: 165 of the last 200 FAILs
    came before that same sha's LANDED event), so the culprit lands a minute after its own review and, before this rule,
    counted as the fix for its own failure."""
    out = set()
    c = cluster or {}
    for sha in [c.get('sha')] + [e.get('sha') for e in (c.get('events') or [])]:
        t = str(sha or '').strip()[:12]
        if t:
            out.add(t)
    return out


def fix_landing(lands, key, cluster, files_fn=None):
    """(at, sha) of the landing that fixed `cluster`, or None. MINT-GUARD-FIX (engine's review, finding f7367f82 on :913,
    reproduced on origin/master): a landing is the fix only when it is NEWER than the cluster's newest failure AND is not
    one of the commits the cluster blames. The old rule took the newest landing that touched the key's file, so
    'fixed: tools/lead_mastery.py by de2afee71e16' named the commit that de2afee7's own FAIL was about, and 23 clusters
    were reported fixed with 5 of them hiding their fault behind the culprit's landing. A cluster with nothing but its
    blamed sha after it is NOT fixed - it stays above the line and mints or reopens."""
    c = cluster or {}
    last = _epoch(c.get('last_at'))
    if last is None:                         # no readable failure time: 'a later landing fixed it' is not provable
        return None
    bad = blamed_shas(c)
    for at, sha in landings_for_key(lands, key, files_fn):
        if at is not None and at > last and not any(str(sha).startswith(b) for b in bad):
            return (at, sha)
    return None


def dismissal_of(rows):
    """{key: when it was dismissed} for the VOID rows on the board. A void row is a lead's or the mint's own decision that
    this cluster is not work; without this, skipping void rows let the mint re-create the same row from the same events
    (measured 02:44Z: t_261129004337f27996 was voided at 03:0xZ and re-minted as t_2611290244536c110a 40 minutes later)."""
    out = {}
    for r in rows or []:
        m = PROBLEM_RX.match(str(r.get('title') or ''))
        if not m or str(r.get('status') or '') != 'void':
            continue
        t = _epoch(r.get('done_at')) or _epoch(r.get('updated_at')) or 0
        out[m.group(1)] = max(t, out.get(m.group(1), 0))
    return out


def mint(tops, known, post_row, note_row, dry=False, min_cost=MIN_COST, lands=None, files_fn=None,
         dismissed=None, incomplete=False):
    """ONE `PROBLEM <key>` row per cluster above the line (never one per event); a key with an OPEN row is held; a key whose
    row is CLOSED and whose cluster came back is re-opened with a note on that row, not minted again.
    BOARD-READ-INCOMPLETE (row t_261130130143ef4fd3): a closed row this read could not SEE (a cut/failed board page) makes a
    cluster look unminted, so `incomplete=True` WITHHOLDS every new post and only reopens/quiets what it can see - a duplicate
    of a row sitting on an unread page is junk, and the next complete pass mints what is really missing.
    REOPEN-FRESH (engine_helper2 11-29): a closed row is reopened only for an event NEWER than its close. The cluster counts
    a week, so a fixed fault's older events keep it above the line for days, and the old rule noted 'the fix failed' on the
    closed row every hour (measured on the closed lead_mastery row, 00:43Z and 01:43Z 11-29). A closed row whose cluster
    holds nothing newer is `quiet`: no note, no new row. REOPEN-PROOF (CODEX-VERIFY 5675dfc4): a row with no readable close
    time is still REOPENED (it is above the line and closed) but its note does not claim the fix failed - that claim needs
    both times. Among several closed rows for one key the LATEST close is used, never the read order.
    -> {'posted': [(key, row_id)], 'held': [key], 'reopened': [(key, row_id)], 'would': [(key, title)],
        'quiet': [key], 'withheld': [(key, title)]}"""
    out = {'posted': [], 'held': [], 'reopened': [], 'would': [], 'quiet': [], 'fixed': [], 'dismissed': [],
           'withheld': []}
    for key, c in tops:
        old = (known or {}).get(key)
        title = 'PROBLEM %s: %d failure(s) in %d d, score %.0f' % (key, c['n'], REPEATS_WINDOW_S // 86400, c['score'])
        if key.startswith(CORR_PREFIX):                       # CORRECTION-LOOP: a day's count, not a week's
            title = 'PROBLEM %s: %d correction(s) in 24 h, score %.0f' % (key, c['n'], c['score'])
        last = _epoch(c.get('last_at'))
        dis = (dismissed or {}).get(key)
        if dis and last is not None and last <= dis:
            out['dismissed'].append(key)             # a void row already ruled this cluster out, and nothing new came
            continue
        fx = fix_landing(lands, key, c, files_fn) if lands is not None else None
        if fx is not None and last is not None:
            # MINT-GUARD (03:0xZ): the cluster's newest failure is OLDER than a landing that touched its file, so that
            # landing is a fix for it. Measured: 17 codex_verify events on tools/live_loop_feed.py, newest 21:49Z, fix
            # ca11a4d2 landed 23:56Z - yet the mint raised the row anyway, twice, and a paid seat was routed the sequel.
            out['fixed'].append((key, str(fx[1])[:12]))
            continue
        if old and old.get('status') in OPEN_STATUSES:
            out['held'].append(key)
            continue
        if old and old.get('id'):
            closed, last = _epoch(old.get('done_at')), _epoch(c.get('last_at'))
            proof = closed is not None and last is not None
            if proof and last <= closed:
                out['quiet'].append(key)                         # nothing failed since the close: no 'the fix failed'
                continue
            out['reopened'].append((key, old['id']))
            if not dry:
                # REOPEN-PROOF (CODEX-VERIFY 5675dfc4, :849): 'the fix failed' is a CLAIM about a landing, so it is written
                # only when both times are readable. With no close time (or an unreadable newest event) the row is still
                # reopened - it is above the line and it is closed - but the note says why it is not proof, instead of
                # telling a reader a fix failed on no evidence.
                head = REOPEN_WORDS if proof else REOPEN_UNPROVEN
                note_row(old['id'], '%s (fail_signal %s): %d failure(s), score %.0f, blamed %s. %s' % (
                    head, _iso(time.time()), c['n'], c['score'], c.get('sha') or 'no landing',
                    KEY_SOURCES_HINT % ', '.join(c.get('sources') or [])))
            continue
        if dry:
            out['would'].append((key, title))
            continue
        if incomplete:
            # BOARD-READ-INCOMPLETE: a closed duplicate of this cluster may sit on a page this read did not reach; posting
            # now would be a second row for one fault. Withhold and say so; the next complete pass decides.
            out['withheld'].append((key, title))
            continue
        row_id = post_row(title, key, c)
        if row_id:
            out['posted'].append((key, row_id))
    return out


def selftest():
    """the brief's four checks, on a hand-made replay - red first on an empty module, green here"""
    ok = 0

    def check(what, cond, detail=''):
        nonlocal ok
        if not cond:
            raise AssertionError('FAILED %s -> %s' % (what, detail))
        ok += 1

    base = 1795870000.0                                    # 2026-11-28T15:2xZ, the day the brief replays
    def ev(at, source, cls, key, cost=COST_ALARM, sha=''):
        return {'at': _iso(base + at), 'source': source, 'class': cls, 'key': key, 'cost_min': cost, 'ref': 'x', 'sha': sha}
    # a duplicate event and a second one: one cluster, two events
    cl = clusters([ev(0, 'vitals', 'vitals-red', 'fleet_hour', 60), ev(60, 'board', 'alarm-row', 'fleet_hour', 20)], now=base + 120)
    check('two events on one key make ONE cluster, cost x repeats', list(cl) == ['fleet_hour'] and cl['fleet_hour']['n'] == 2
          and cl['fleet_hour']['score'] == 160.0, cl)
    # the same event twice (an identical line) still dedupes to one cluster
    dup = [ev(0, 'vitals', 'vitals-red', 'x', 10), ev(0, 'vitals', 'vitals-red', 'x', 10)]
    check('a duplicate event adds no second key', list(clusters(dup, now=base)) == ['x'])
    # an old event outside the week does not count
    check('an event older than the week is not ranked', clusters([ev(-8 * 86400, 'judge', 'meter-fail', 'old', 99)], now=base) == {})
    # the rank is hardest first
    many = [ev(0, 'vitals', 'vitals-red', 'a', 10), ev(0, 'vitals', 'vitals-red', 'b', 90), ev(0, 'vitals', 'vitals-red', 'b', 90)]
    check('the rank is cost x repeats, hardest first', [k for k, _v in mintable(clusters(many, now=base + 10), min_cost=1)] == ['b', 'a'])
    # below the line nothing mints
    check('below the cost line nothing mints', mintable(clusters([ev(0, 'vitals', 'vitals-red', 'tiny', 1)], now=base + 10)) == [])
    # MINT: (a) two events on one key mint ONE row, never one per event
    tops = mintable(clusters([ev(0, 'vitals', 'vitals-red', 'k', 90), ev(60, 'board', 'alarm-row', 'k', 40)], now=base + 120), min_cost=1)
    posted, noted = [], []

    def post(title, key, c):
        posted.append((key, title))
        return 't_new_%d' % len(posted)
    m1 = mint(tops, {}, post, lambda i, t: noted.append((i, t)))
    check('MINT: two events on one key make ONE PROBLEM row', len(m1['posted']) == 1 and m1['posted'][0][0] == 'k'
          and posted[0][1].startswith('PROBLEM k:'), m1)
    # (b) an OPEN PROBLEM row for the key is not minted twice
    posted.clear()
    m2 = mint(tops, {'k': {'id': 't_open', 'status': 'todo'}}, post, lambda i, t: noted.append((i, t)))
    check('MINT: an OPEN PROBLEM row for the key holds it - nothing posted', m2['posted'] == [] and m2['held'] == ['k']
          and not posted, m2)
    # (c) a CLOSED row whose cluster came back is reopened by a note, not minted again
    posted.clear()
    noted.clear()
    m3 = mint(tops, {'k': {'id': 't_closed', 'status': 'done'}}, post, lambda i, t: noted.append((i, t)))
    check('MINT: a returned cluster reopens its closed row with a note and posts nothing new',
          m3['posted'] == [] and m3['reopened'] == [('k', 't_closed')] and not posted
          and noted and 'fix failed' in noted[0][1] and noted[0][0] == 't_closed', (m3, noted))
    # (d) a dry mint names the rows it would post and posts nothing
    posted.clear()
    m4 = mint(tops, {}, post, lambda i, t: noted.append((i, t)), dry=True)
    check('MINT: --dry names the row it would post and posts nothing', m4['would'] and m4['posted'] == [] and not posted, m4)
    # LIVE-GREEN (11-28 23:0xZ): four GREEN meters (lead_share, empty_shards, live_stale, uptime) minted 4 rows and 8
    # FREE-FIX seats; the newest reading said GREEN while the 7-day count said failure. A stale record is no evidence.
    # SYMBOLIC-KEY (forge 12-06, row t_2612062219443c5b9c): 29 verify-fail events carried sha 'HEAD' (a seat ran
    # `codex_verify.py HEAD --row ...`) and from_codex blamed them on whatever tool the LIVE tree sat on at that moment.
    # A label is not a commit, so it names no file.
    import json as _json
    import shutil as _shutil
    import tempfile as _tempfile
    ldir = _tempfile.mkdtemp(prefix='fs_sym_')
    try:
        cp = os.path.join(ldir, 'codex_verify.jsonl')
        with open(cp, 'w', encoding='utf-8') as fh:
            fh.write(_json.dumps({'at': _iso(base), 'sha': 'HEAD', 'row': 't_r', 'n_findings': 2,
                                  'verdict': 'FAIL'}) + '\n')
            fh.write(_json.dumps({'at': _iso(base), 'sha': 'b' * 40, 'row': 't_r', 'n_findings': 1,
                                  'verdict': 'FAIL'}) + '\n')
        asked = []

        def files_fn(sha):
            asked.append(sha)
            return ['tools/innocent.py'] if sha == 'HEAD' else ['tools/blamed.py']
        sym = from_codex(cp, files_fn)
        check('SYMBOLIC-KEY: a verify record whose sha is a label (HEAD) names no file - it keys codex-verify',
              [e['key'] for e in sym] == ['codex-verify', 'tools/blamed.py'] and asked == ['b' * 40], (sym, asked))
    finally:
        _shutil.rmtree(ldir, ignore_errors=True)
    import shutil
    import tempfile
    ldir = tempfile.mkdtemp(prefix='fs_live_')
    try:
        lp = os.path.join(ldir, 'vitals.jsonl')
        with open(lp, 'w', encoding='utf-8') as f:
            f.write(json.dumps({'at': _iso(base), 'meters': [{'name': 'empty_shards', 'state': 'GREEN'},
                                                             {'name': 'uptime', 'state': 'RED'}]}) + '\n')
        live = live_states(lp, now=base + 10)
        stale = live_states(lp, now=base + 7200)
        check('LIVE-GREEN: the newest reading is the live state; a record older than 1 h is no evidence',
              live == {'empty_shards': 'GREEN', 'uptime': 'RED'} and stale == {}, (live, stale))
        keep, done = live_green([('empty_shards', {'n': 3}), ('uptime', {'n': 1}), ('tools/x.py', {'n': 2})],
                                [ev(0, 'vitals', 'vitals-red', 'empty_shards', 60),
                                 ev(0, 'vitals', 'vitals-red', 'uptime', 60),
                                 ev(0, 'codex_verify', 'verify-fail', 'tools/x.py', 30)],
                                live)
        check('LIVE-GREEN: a vitals cluster reads GREEN in the newest reading is not minted; a RED meter and a tool key are',
              [k for k, _c in keep] == ['uptime', 'tools/x.py'] and done == ['empty_shards'], (keep, done))
    finally:
        shutil.rmtree(ldir, ignore_errors=True)
    # ---- the KEY is the brief's (a tool file, a meter or an alarm), never a sha, and the blame is exact ------------
    # (e) a MERGE landing has files: `git show --stat` answers nothing for one, which is how a landing stopped being
    #     blamed at all. This runs real git on a throwaway repo with a real merge - no fixture pretends to be a merge.
    import shutil
    import tempfile
    td = tempfile.mkdtemp(prefix='fs_merge_')
    try:
        def git(*args, cwd=td):
            return subprocess.run(['git', '-C', cwd] + list(args), capture_output=True, text=True, timeout=120)
        git('init', '-q', '-b', 'main')
        git('config', 'user.email', 'p@x'); git('config', 'user.name', 'p')
        for rel in ('tools/merge_host.py', 'tools/other.py'):
            os.makedirs(os.path.join(td, os.path.dirname(rel)), exist_ok=True)
        open(os.path.join(td, 'tools', 'merge_host.py'), 'w').write('A = 1\n')
        open(os.path.join(td, 'tools', 'other.py'), 'w').write('B = 1\n')
        git('add', '-A'); git('commit', '-qm', 'base')
        git('checkout', '-qb', 'side')
        open(os.path.join(td, 'tools', 'merge_host.py'), 'w').write('A = 2\n')
        git('commit', '-qam', 'side work')
        git('checkout', '-q', 'main')
        open(os.path.join(td, 'tools', 'other.py'), 'w').write('B = 2\n')
        git('commit', '-qam', 'main work')
        merged = subprocess.run(['git', '-C', td, 'merge', '--no-edit', 'side'], capture_output=True, text=True)
        files = landing_files('HEAD', repo=td)
        check('BLAME: a MERGE landing has files (git show --stat answers nothing for a merge, so the join found none)',
              merged.returncode == 0 and 'tools/merge_host.py' in files, (merged.stdout[-200:], files))
        check('the key of such a landing is its tool file, a non-test tools/*.py first',
              primary_file('HEAD', files_fn=lambda s: files) == 'tools/merge_host.py', files)
    finally:
        shutil.rmtree(td, ignore_errors=True)

    def files_of(sha):
        return {'a1b2c3d4': ['tools/target.py', 'tools/test_target.py'],
                'd4c3b2a1': ['tools/lead_queue.py', 'tools/lead_hold.py'],
                'bbbbbbbb2222': ['tools/target.py']}.get(sha, [])
    # (f) a codex verify FAIL keys by the tool file it reviewed, and carries its sha as evidence
    cdir = tempfile.mkdtemp(prefix='fs_codex_')
    try:
        p = os.path.join(cdir, 'codex.jsonl')
        with open(p, 'w', encoding='utf-8') as f:
            for sha in ('a1b2c3d4', 'a1b2c3d4', 'd4c3b2a1'):
                f.write(json.dumps({'at': _iso(base), 'row': 't_x', 'sha': sha, 'verdict': 'FAIL', 'n_findings': 2}) + '\n')
        evs = from_codex(p, files_fn=files_of)
        check('KEY: a verify FAIL keys by its tool file (not its sha) and carries the sha as evidence',
              [e['key'] for e in evs] == ['tools/target.py', 'tools/target.py', 'tools/lead_hold.py']
              and evs[0]['sha'] == 'a1b2c3d4', evs)
        cc = clusters(evs, now=base + 60)
        check('KEY: two verify fails on one tool are ONE cluster of 2, not two clusters of 1',
              sorted(cc) == ['tools/lead_hold.py', 'tools/target.py'] and cc['tools/target.py']['n'] == 2, cc)
    finally:
        shutil.rmtree(cdir, ignore_errors=True)
    # (g) an event that NAMES a landed sha blames it outright, with no file match and no 6 h window (it names a 7-char
    #     prefix, so only the join can produce the landing's own sha - 40 days back, far outside the window)
    lands = [(1, {'at': _iso(base - 40 * 86400), 'kind': 'LANDED', 'sha': 'feedbeefdead'})]
    e2 = [ev(0, 'codex_verify', 'verify-fail', 'tools/target.py', sha='feedbee')]
    blamed = blame(e2, lands, landing_files_fn=lambda s: [])
    check('BLAME: an event naming a 7-char prefix of a landed sha carries that landing, even 40 days later',
          blamed[0].get('sha') == 'feedbeefdead', blamed)
    # (h) a seat's state is a death only when it IS one: flapping and hung are, paused / start / waker are not
    hdir = tempfile.mkdtemp(prefix='fs_seat_')
    try:
        p = os.path.join(hdir, 'health.jsonl')
        rows = [('paused', 'canary'), ('start', 'orion'), ('waker', 'vega'), ('running', 'lyra'),
                ('flapping', 'rigel'), ('hung', 'capella'), ('running', 'rigel'), ('running', 'capella')]
        with open(p, 'w', encoding='utf-8') as f:
            for i, (_st, _nm) in enumerate(rows):
                f.write(json.dumps({'at': _iso(base + i * 600), 'seats': [[_nm, _st]]}) + '\n')
        sev = from_desktop_health(p)
        keys = sorted(e['key'] for e in sev)
        check('SEAT: only flapping and hung are deaths - a paused seat, a start and a dead waker are not outages',
              keys == ['capella', 'rigel'], sev)
    finally:
        shutil.rmtree(hdir, ignore_errors=True)
    # (i) the mint never posts more rows than --max, however many clusters are above the line
    wide = clusters([ev(0, 'vitals', 'vitals-red', 'm%02d' % i, 1000) for i in range(12)], now=base + 10)
    capped = mintable(wide, min_cost=1, max_n=8)
    check('MINT: above the line, at most --max clusters are posted (12 above it, 8 posted)',
          len(wide) == 12 and len(capped) == 8 and len(mintable(wide, min_cost=1)) == 12, (len(wide), len(capped)))
    # (k) SEAT-GAP (t_261203221625f9ad05): a seat that COMES BACK after a long absence is not billed for the absence (rigel: down at
    #     its last listing 11-25, in no sample for 8 days, 'running' again 12-03 - 11,652 min for a seat that was working)
    kd = tempfile.mkdtemp(prefix='fs_gap_')
    try:
        p = os.path.join(kd, 'health.jsonl')
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps({'at': _iso(base), 'seats': [['rigel', 'flapping'], ['solid', 'running']]}) + '\n')
            for i in range(1, 400):
                f.write(json.dumps({'at': _iso(base + i * 300), 'seats': [['solid', 'running']]}) + '\n')
            f.write(json.dumps({'at': _iso(base + 400 * 300), 'seats': [['rigel', 'running'], ['solid', 'running']]}) + '\n')
        kev = from_desktop_health(p)
        check('SEAT-GAP: a seat that returns after a long absence closes its episode at its last listing (1 min), not at the return',
              len(kev) == 1 and kev[0]['key'] == 'rigel' and kev[0]['cost_min'] == 1.0, kev)
        p2 = os.path.join(kd, 'edge.jsonl')
        with open(p2, 'w', encoding='utf-8') as f:
            f.write(json.dumps({'at': _iso(base), 'seats': [['s', 'flapping']]}) + '\n')
            f.write(json.dumps({'at': _iso(base + SEAT_GAP_S), 'seats': [['s', 'running']]}) + '\n')
        gev = from_desktop_health(p2)
        check('SEAT-GAP: an absence of exactly SEAT_GAP_S keeps the episode continuous (the limit is strict)',
              len(gev) == 1 and gev[0]['cost_min'] == SEAT_GAP_S / 60.0, gev)
    finally:
        shutil.rmtree(kd, ignore_errors=True)
    # (k2) SEAT-UP (PROBLEM sirius, t_2612091937326a26d1): a blip to non-down does NOT close the episode; only
    # SEAT_UP_S of continuous non-down does, billed to the first non-down sample of that closing run. On the
    # pre-SEAT-UP logic each blip closed an episode (sirius minted 12 events for one crash-loop).
    ud = tempfile.mkdtemp(prefix='fs_seatup_')
    try:
        p = os.path.join(ud, 'health.jsonl')
        seq = ['flapping', 'running', 'flapping', 'running', 'flapping'] + ['running'] * 7
        with open(p, 'w', encoding='utf-8') as f:
            for i, st in enumerate(seq):
                f.write(json.dumps({'at': _iso(base + i * 300), 'seats': [['sirius', st], ['solid', 'running']]}) + '\n')
        uev = from_desktop_health(p)
        check('SEAT-UP: blips do not close the episode - one event, billed to the first non-down of the closing run (25 min)',
              len(uev) == 1 and uev[0]['key'] == 'sirius' and uev[0]['cost_min'] == 25.0
              and uev[0]['at'] == _iso(base + 1500), uev)
    finally:
        shutil.rmtree(ud, ignore_errors=True)
    # (j) an episode closes at the last sample that NAMED it: a seat that drops out of the sample is not down for ever
    #     (rigel was last read 'flapping' on 11-25, then vanished from the record and scored 8,889 while working)
    jd = tempfile.mkdtemp(prefix='fs_gone_')
    try:
        p = os.path.join(jd, 'health.jsonl')
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps({'at': _iso(base), 'seats': [['ghost', 'flapping'], ['solid', 'running']]}) + '\n')
            for i in range(1, 13):                          # an hour of samples that never list 'ghost' again
                f.write(json.dumps({'at': _iso(base + i * 300), 'seats': [['solid', 'running']]}) + '\n')
        gev = from_desktop_health(p)
        check('SEAT: a seat that drops out of the sample closes its episode at its own last reading, not an hour later',
              len(gev) == 1 and gev[0]['key'] == 'ghost' and gev[0]['cost_min'] == 1.0, gev)
        p2 = os.path.join(jd, 'vitals.jsonl')
        with open(p2, 'w', encoding='utf-8') as f:
            f.write(json.dumps({'at': _iso(base), 'meters': [{'name': 'gone_meter', 'state': 'RED'}]}) + '\n')
            for i in range(1, 13):
                f.write(json.dumps({'at': _iso(base + i * 300), 'meters': [{'name': 'other', 'state': 'GREEN'}]}) + '\n')
        vev = from_vitals(p2)
        check('METER: a meter the record stops reporting closes its red episode at its own last reading',
              len(vev) == 1 and vev[0]['key'] == 'gone_meter' and vev[0]['cost_min'] == 0.0, vev)
        # FALSE-ALARM BUDGET (math-1129 fact 188): persistence threshold filters out transient spikes that clear alone
        vev_filtered = from_vitals(p2, min_persist_m=60.0)
        check('METER: min_persist_m drops transient single-reading episodes under threshold',
              len(vev_filtered) == 0, vev_filtered)
    finally:
        shutil.rmtree(jd, ignore_errors=True)
    # (k) engine's source, EXACT form only: a `FIXES: <sha>` trailer is an event blamed on the named sha; a message that
    #     merely names a sha (merge boilerplate, a quoted id) is NOT - 344 of the 462 naming tokens in the last 1,200
    #     commits sit inside a `Merge commit '<sha>'` line
    klands = [(1, {'at': _iso(base - 7200), 'kind': 'LANDED', 'sha': 'dddddddd4444'}),
              (2, {'at': _iso(base - 3600), 'kind': 'LANDED', 'sha': 'bbbbbbbb2222'}),
              (3, {'at': _iso(base - 600), 'kind': 'LANDED', 'sha': 'cccccccc3333'}),
              (4, {'at': _iso(base), 'kind': 'LANDED', 'sha': 'aaaaaaaa1111'})]
    kmsg = {'aaaaaaaa1111': 'WAKER-ONLY: the desktop keeper stops killing working seats.\n\nFIXES: bbbbbbbb\n',
            'cccccccc3333': "Merge commit 'dddddddd4444' into board\n\nBOARD-SMALL: a smaller board copy",
            'dddddddd4444': 'its own message names nothing landed',
            'bbbbbbbb2222': 'BOARD-SMALL FIX mentions dddddddd4444 in prose but carries no trailer'}
    kev = from_fix_commits(klands, log_fn=lambda: kmsg, files_fn=files_of)
    check('FIX-COMMIT: a FIXES: trailer is one event blamed on the NAMED sha; naming a sha in prose or in merge '
          'boilerplate is not an event', len(kev) == 1 and kev[0]['sha'] == 'bbbbbbbb2222'
          and kev[0]['cost_min'] == 60.0 and kev[0]['key'] == 'tools/target.py', kev)
    check('FIX-COMMIT: a trailer naming a sha that never landed is not an event',
          from_fix_commits([(1, {'at': _iso(base), 'kind': 'LANDED', 'sha': 'eeeeeeee5555'})],
                           log_fn=lambda: {'eeeeeeee5555': 'x\n\nFIXES: 1234567890\n'}) == [])
    # (l) the DEDUPE must read a REAL title: "PROBLEM live_stale: 15 failure(s) ..." carries a colon after the key, and
    #     matching `\\S+` took 'live_stale:' as the key - so no open row ever matched and the job re-minted the same rows
    #     every run (17 rows for 8 clusters in 3 minutes on the live board).
    real = [{'id': 't_real_1', 'status': 'todo', 'title': 'PROBLEM live_stale: 15 failure(s) in 7 d, score 67154'}]
    known = problem_rows(real)
    lcl = clusters([ev(0, 'vitals', 'vitals-red', 'live_stale', 900)], now=base + 10)
    posted2 = []
    m5 = mint(mintable(lcl, min_cost=1), known, lambda t, k, c: (posted2.append(t) or 't_new'), lambda i, t: None)
    check("DEDUPE: a real 'PROBLEM <key>: ...' title yields the bare key, so its open row HOLDS the cluster "
          "(the colon in the key is what made the job mint 17 rows for 8 clusters)",
          list(known) == ['live_stale'] and m5['held'] == ['live_stale'] and m5['posted'] == [] and not posted2,
          (known, m5))
    # (m) a VOID duplicate must never win the key: the board answers newest-first, so a voided copy of a title sits in
    #     front of the real open row. Preferring it re-OPENED eight rows and noted them "the fix failed" (measured live
    #     21:53Z), which is a lie about a row that was voided as a duplicate.
    mixed = [{'id': 't_void_newer', 'status': 'void', 'title': 'PROBLEM live_stale: 15 failure(s)'},
             {'id': 't_open_real', 'status': 'todo', 'title': 'PROBLEM live_stale: 15 failure(s)'}]
    k2 = problem_rows(mixed)
    m6 = mint(mintable(clusters([ev(0, 'vitals', 'vitals-red', 'live_stale', 900)], now=base + 10), min_cost=1),
              k2, lambda t, k, c: 't_wrong', lambda i, t: None)
    check('DEDUPE: a VOID duplicate in front of the real row does not win the key - the OPEN row holds the cluster and '
          'nothing is reopened or noted', k2.get('live_stale', {}).get('id') == 't_open_real'
          and m6['held'] == ['live_stale'] and m6['reopened'] == [] and m6['posted'] == [], (k2, m6))
    # (n) the read must look for the rows it needs, not trust the newest page: status reads + the PROBLEM search
    calls = []

    class FakeHub:
        def call(self, path, payload=None):
            calls.append(path)
            if 'status=' in path:
                return {'tasks': [{'id': 't_open_1', 'status': 'todo', 'title': 'PROBLEM k: 2 failure(s)'}], 'more': False}
            return {'tasks': [{'id': 't_closed_1', 'status': 'done', 'title': 'PROBLEM k: 2 failure(s)'}], 'more': False, 'next': 'c1'}

    got = board_rows(FakeHub())
    check('READ: the dedupe reads every OPEN status and searches the PROBLEM title, so its rows cannot scroll out of a '
          'flat newest-400 window',
          any('status=todo' in c for c in calls) and any('q=PROBLEM' in c for c in calls) and len({r['id'] for r in got}) == 2,
          (calls, [r['id'] for r in got]))
    # ---- DECLARED PAUSES (engine's 21:54Z triage): a fault we chose to have is not a failure --------------------
    pc = {'engine_1000_feed': 'FREE-FLEET-FREEZE', 'forge_feed': 'FREE-FLEET-FREEZE'}
    decl = [{'keys': ['gpu_duty'], 'backers': ['engine_1000_feed', 'forge_feed'], 'since': '2026-11-26T17:15:00Z',
             'why': 'the strategy freeze'}]
    # (o) a cluster whose every event falls inside the declared pause is NOT minted, and its existing open row gets one note
    paus, stale = declared_pauses(jobs=pc, declares=decl)
    pev = [ev(1800, 'vitals', 'vitals-red', 'gpu_duty', 900), ev(3600, 'vitals', 'vitals-red', 'gpu_duty', 900)]
    sup = pause_covers(pev, paus['gpu_duty'])
    notes = []
    pdir = tempfile.mkdtemp(prefix='fs_pause_')          # its own state file, so no earlier run can decide this one
    try:
        sp = os.path.join(pdir, 'notes.json')
        wrote = note_paused_once('gpu_duty', 't_row', paus['gpu_duty'], lambda i, n: notes.append((i, n)),
                                 state_path=sp, now=base)
        wrote2 = note_paused_once('gpu_duty', 't_row', paus['gpu_duty'], lambda i, n: notes.append((i, n)),
                                  state_path=sp, now=base + 60)
    finally:
        shutil.rmtree(pdir, ignore_errors=True)
    check('PAUSE: a cluster whose events all fall inside the declared pause is held, never minted (its open row gets ONE '
          'note a day, not one an hour)', sup and stale == [] and len(paus) == 1 and wrote is True and wrote2 is False
          and len(notes) == 1, (sup, paus, stale, wrote, wrote2, notes))
    # (p) the SAME declaration does not apply once its backers resume: the fault must mint again
    resumed = {'engine_1000_feed': 'FREE-FLEET-FREEZE'}          # forge_feed is enabled again
    paus2, stale2 = declared_pauses(jobs=resumed, declares=decl)
    check('PAUSE: a declaration whose backer is no longer paused is DROPPED and said - a resumed pause cannot keep '
          'hiding a real fault', paus2 == {} and stale2 == [('the strategy freeze', ['forge_feed'])], (paus2, stale2))
    # (q) an event BEFORE the pause is not covered: partial coverage is a real fault, not a pause
    mixed_ev = [ev(-3 * 86400, 'vitals', 'vitals-red', 'gpu_duty', 900),   # 11-25, BEFORE the 11-26 freeze
                ev(1800, 'vitals', 'vitals-red', 'gpu_duty', 900)]         # and one after it
    all_before = [ev(-3 * 86400, 'vitals', 'vitals-red', 'gpu_duty', 900), ev(-2 * 86400, 'vitals', 'vitals-red', 'gpu_duty', 900)]
    check('PAUSE: a cluster that kept failing THROUGH the pause (events on both sides) is NOT covered and still mints; '
          'one that stopped when the pause began (all events before it) IS covered - the shape measured on gpu_duty, '
          'stage2_days and phone_seats',
          pause_covers(mixed_ev, paus['gpu_duty']) is False and pause_shape(mixed_ev, paus['gpu_duty']) == 'straddles'
          and pause_covers(all_before, paus['gpu_duty']) is True and pause_shape(all_before, paus['gpu_duty']) == 'before',
          (mixed_ev, all_before))
    # ---- TRUTH OF THE FILE (engine's FIX 22:47Z, from its RSI-SCORE verifier) --------------------------------------
    # (u) a refuted idea is dated by ITS OWN row's 'at', never by the ledger file's: the file is rewritten on every append,
    #     so its 'at' is the last write and all 61 ideas sat at that one instant while their rows span 11-04..11-28
    ldir = tempfile.mkdtemp(prefix='fs_ledger_')
    try:
        lp = os.path.join(ldir, 'ledger.json')
        json.dump({'at': _iso(base), 'rows': [
            {'id': 'l1', 'verdict': 'refuted', 'at': _iso(base - 86400), 'idea': 'the fix on tools/a.py was wrong'},
            {'id': 'l2', 'verdict': 'refuted', 'at': _iso(base - 5 * 86400), 'idea': 'no file named here'},
            {'id': 'l3', 'verdict': 'kept', 'at': _iso(base), 'idea': 'not refuted'}]}, open(lp, 'w', encoding='utf-8'))
        lev = from_ledger(lp)
        check('LEDGER-AT: each refuted idea carries its OWN row at, not the file at (the file is rewritten instead)',
              [e['at'] for e in lev] == [_iso(base - 86400), _iso(base - 5 * 86400)]
              and len(lev) == 2 and lev[0]['key'] == 'tools/a.py' and lev[1]['key'] == 'l2', lev)
    finally:
        shutil.rmtree(ldir, ignore_errors=True)
    # (v) the events file is replaced, never truncated in place: a reader during the write cannot see a cut-off list
    edir = tempfile.mkdtemp(prefix='fs_atomic_')
    try:
        target = os.path.join(edir, 'fail_events.jsonl')
        open(target, 'w', encoding='utf-8').write('OLD LINE\n')
        seen = {}

        def recorder(tmp, path):
            seen['tmp'] = tmp
            seen['path'] = path
            seen['tmp_lines'] = open(tmp, encoding='utf-8').read().splitlines()
            seen['target_before_replace'] = open(path, encoding='utf-8').read().splitlines()
            _safe_replace(tmp, path)                     # what state_io.replace does

        write_events([ev(0, 'vitals', 'vitals-red', 'k', 5)], path=target, replace_fn=recorder)
        after = open(target, encoding='utf-8').read().splitlines()
        check('ATOMIC-EVENTS: the whole list is written to a temp file and renamed in - the live file still held its old '
              'contents when the replace was called, so no reader meets a half-written list',
              seen.get('path') == target and seen.get('tmp') != target and seen['tmp_lines'] and len(seen['tmp_lines']) == 1
              and seen['target_before_replace'] == ['OLD LINE'] and len(after) == 1, (seen, after))
    finally:
        shutil.rmtree(edir, ignore_errors=True)
    # (w) each source publishes where its coverage begins, so a day before it is 'unavailable', not 0 minutes
    cdir = tempfile.mkdtemp(prefix='fs_cov_')
    try:
        a1 = os.path.join(cdir, 'v.jsonl')
        for i, at in enumerate((base - 3600, base - 7200)):
            open(a1, 'a', encoding='utf-8').write(json.dumps({'at': _iso(at), 'meters': []}) + '\n')
        a2 = os.path.join(cdir, 'empty.jsonl')
        open(a2, 'w', encoding='utf-8').write('\n')
        cov = coverage({'vitals': a1, 'codex_verify': a2, 'land_events': os.path.join(cdir, 'absent.jsonl')})
        ctarget = os.path.join(cdir, 'cov.json')
        write_coverage(cov, path=ctarget, replace_fn=lambda t, pth: _safe_replace(t, pth))
        back = json.load(open(ctarget, encoding='utf-8'))
        check('COVERAGE: each source publishes the first at its OWN records carry, an empty source and an unreadable one '
              'are None (unknown, never a made-up 0), and the map is written beside the events',
              back.get('vitals') == _iso(base - 7200) and back.get('codex_verify') is None
              and back.get('land_events') is None, back)
    finally:
        shutil.rmtree(cdir, ignore_errors=True)
    # ---- REOPEN-PROOF (CODEX-VERIFY 5675dfc4 on REOPEN-FRESH, :849 and :797) ---------------------------------------
    # (y1) no close time is NOT proof: the row is reopened, but the note must not tell a reader the fix failed.
    posted_y, noted_y = [], []
    my = mint([('tools/p.py', {'n': 3, 'cost_min': 90.0, 'score': 270.0, 'sha': '', 'last_at': _iso(base - 3600),
                             'sources': ['codex_verify']})],
              {'tools/p.py': {'id': 't_nodate', 'status': 'done', 'done_at': ''}},
              lambda t, k2, c: (posted_y.append(t) or 't_n'), lambda i2, t: noted_y.append((i2, t)))
    check('REOPEN-PROOF: a closed row with NO close time reopens WITHOUT claiming the fix failed',
          my['reopened'] == [('tools/p.py', 't_nodate')] and noted_y and REOPEN_WORDS not in noted_y[0][1]
          and 'NOT proof' in noted_y[0][1], (my, noted_y))
    # (y2) an unreadable newest event is the same: no proof, no claim
    noted_y.clear()
    my2 = mint([('tools/p.py', {'n': 3, 'cost_min': 90.0, 'score': 270.0, 'sha': '', 'last_at': 'not-a-time',
                              'sources': ['codex_verify']})],
               {'tools/p.py': {'id': 't_nodate', 'status': 'done', 'done_at': _iso(base - 7200)}},
               lambda t, k2, c: (posted_y.append(t) or 't_n'), lambda i2, t: noted_y.append((i2, t)))
    check('REOPEN-PROOF: an unreadable newest event is not proof either', noted_y
          and REOPEN_WORDS not in noted_y[0][1] and 'NOT proof' in noted_y[0][1], (my2, noted_y))
    # (y3) several closed rows for one key: the LATEST close decides, never the read order
    pr = problem_rows([{'id': 't_old', 'title': 'PROBLEM tools/p.py: 9 failure(s)', 'status': 'done',
                        'done_at': _iso(base - 5 * 86400)},
                       {'id': 't_new', 'title': 'PROBLEM tools/p.py: 2 failure(s)', 'status': 'done',
                        'done_at': _iso(base - 3600)},
                       {'id': 't_open', 'title': 'PROBLEM tools/q.py: 1 failure(s)', 'status': 'todo'},
                       {'id': 't_oldclosed', 'title': 'PROBLEM tools/q.py: 9 failure(s)', 'status': 'done',
                        'done_at': _iso(base - 9 * 86400)}])
    check('CLOSED-ROW-LATEST: with two closed rows the LATEST close is the one kept, and an OPEN row still wins its key '
          'even when a closed copy of the same key comes LATER in the read',
          pr.get('tools/p.py', {}).get('id') == 't_new' and pr.get('tools/q.py', {}).get('id') == 't_open', pr)
    # (y4) and that choice decides the verdict: the later close makes the key quiet where the older one would have reopened
    noted_y.clear()
    my3 = mint([('tools/p.py', {'n': 2, 'cost_min': 60.0, 'score': 180.0, 'sha': '', 'last_at': _iso(base - 7200),
                              'sources': ['codex_verify']})],
               pr, lambda t, k2, c: (posted_y.append(t) or 't_n'), lambda i2, t: noted_y.append((i2, t)))
    check('CLOSED-ROW-LATEST: the newest close makes the key quiet (its events are older), so no false reopen',
          my3['quiet'] == ['tools/p.py'] and not noted_y, (my3, noted_y))
    # ---- MINT-GUARD (03:0xZ): a cluster whose newest failure predates a landing that touched its file is FIXED ----------
    fix_at = base - 2 * 86400
    lands_fx = [(1, {'kind': 'LANDED', 'sha': 'ca11a4d2bbbb', 'at': _iso(fix_at)})]
    files_fx = lambda sha: ['tools/live.py'] if sha.startswith('ca11a4d2') else []          # noqa: E731
    posted_m, noted_m = [], []
    old_ev = [{'at': _iso(fix_at - 86400), 'key': 'tools/live.py', 'source': 'codex_verify', 'class': 'verify-fail',
               'cost_min': 30.0, 'ref': 'x', 'sha': ''}]
    cl_fixed = [('tools/live.py', {'n': 17, 'cost_min': 510.0, 'score': 8670.0, 'sha': '', 'last_at': _iso(fix_at - 86400),
                                   'sources': ['codex_verify']})]
    m1 = mint(cl_fixed, {}, lambda t, k, c: (posted_m.append(t) or 't_new'), lambda i, t: noted_m.append((i, t)),
              lands=lands_fx, files_fn=files_fx)
    check('MINT-GUARD: a cluster whose newest event is OLDER than a landing that touched its file mints nothing and names '
          'the landing (the live 17-event live_loop_feed case: newest 21:49Z, fix ca11a4d2 at 23:56Z)',
          m1['posted'] == [] and m1['fixed'] == [('tools/live.py', 'ca11a4d2bbbb')] and not posted_m, m1)
    cl_new = [('tools/live.py', {'n': 18, 'cost_min': 540.0, 'score': 9720.0, 'sha': '', 'last_at': _iso(fix_at + 3600),
                                 'sources': ['codex_verify']})]
    m2 = mint(cl_new, {}, lambda t, k, c: (posted_m.append(t) or 't_new'), lambda i, t: noted_m.append((i, t)),
              lands=lands_fx, files_fn=files_fx)
    check('MINT-GUARD: ONE failure AFTER that landing is a live cluster again and mints',
          m2['posted'] == [('tools/live.py', 't_new')] and m2['fixed'] == [], m2)
    # a meter or an alarm key has no file, so no landing can have fixed it - the guard must not touch those
    m3 = mint([('live_stale', {'n': 5, 'cost_min': 300.0, 'score': 1500.0, 'sha': '', 'last_at': _iso(fix_at - 86400),
                               'sources': ['vitals']})], {}, lambda t, k, c: (posted_m.append(t) or 't_new'),
              lambda i, t: noted_m.append((i, t)), lands=lands_fx, files_fn=files_fx)
    check('MINT-GUARD: a meter key (no file) is never called fixed by a landing', m3['posted'] and m3['fixed'] == [], m3)
    # a VOID row suppresses its own cluster until something newer arrives
    dis = {'tools/live.py': _epoch(_iso(fix_at - 7200))}
    m4 = mint(cl_fixed, {}, lambda t, k, c: (posted_m.append(t) or 't_new'), lambda i, t: noted_m.append((i, t)),
              lands=[], files_fn=files_fx, dismissed=dis)
    check('MINT-GUARD: a VOID row holds its cluster quiet while nothing new arrives (voiding a stale row must not make the '
          'mint raise it again)', m4['posted'] == [] and m4['dismissed'] == ['tools/live.py'], m4)
    m5 = mint(cl_new, {}, lambda t, k, c: (posted_m.append(t) or 't_new'), lambda i, t: noted_m.append((i, t)),
              lands=[], files_fn=files_fx, dismissed=dis)
    check('MINT-GUARD: an event after the void is newer than the dismissal, so the cluster is offered again',
          m5['dismissed'] == [] and m5['posted'] == [('tools/live.py', 't_new')], m5)
    # MINT-GUARD-FIX (finding f7367f82): the commit a cluster BLAMES is never its own fix; a different later landing is
    _key = 'tools/lead_mastery.py'
    _cl = {'key': _key, 'last_at': '2026-11-29T02:20:08Z', 'sha': 'de2afee71e16',
           'events': [{'at': '2026-11-29T02:20:08Z', 'sha': 'de2afee71e16'}]}
    _culprit = [('e', {'kind': 'LANDED', 'sha': 'de2afee71e16', 'at': '2026-11-29T02:21:04Z'})]
    check('MINT-GUARD-FIX: the commit a cluster blames is never that cluster\'s fix',
          fix_landing(_culprit, _key, _cl, files_fn=lambda _s: [_key]) is None)
    _later = _culprit + [('e2', {'kind': 'LANDED', 'sha': 'abc123def456', 'at': '2026-11-29T03:21:04Z'})]
    check('MINT-GUARD-FIX: a DIFFERENT landing after the failure is the fix',
          (fix_landing(_later, _key, _cl, files_fn=lambda _s: [_key]) or (None, None))[1] == 'abc123def456')
    # BOARD-READ-INCOMPLETE (row t_261130130143ef4fd3, PROBLEM live_stale re-minted): with the closed row VISIBLE mint()
    # reopens or quiets it and never posts a duplicate, so an identical second row can only be posted when the dedupe board
    # read is incomplete (a cut page or a failed page). On an incomplete read the post is WITHHELD, never posted blind.
    _cl = [('live_stale', {'n': 12, 'cost_min': 900.0, 'score': 54140.0, 'sha': '', 'last_at': _iso(base),
                           'sources': ['vitals'], 'classes': ['vitals-red']})]
    _w = []
    m7 = mint(_cl, {}, lambda t, k, c: (_w.append(t) or 't_x'), lambda i, t: None, incomplete=True)
    check('BOARD-INCOMPLETE: an incomplete PROBLEM read WITHHOLDS the post (a duplicate of a row on an unread page is junk)',
          m7['posted'] == [] and len(m7['withheld']) == 1 and m7['withheld'][0][0] == 'live_stale', m7)
    check('BOARD-INCOMPLETE: the withheld row is not posted to the board', not _w, (_w, m7))
    m8 = mint(_cl, {}, lambda t, k, c: 't_y', lambda i, t: None)          # complete read: the post still goes
    check('BOARD-INCOMPLETE: a COMPLETE read still posts the row', m8['posted'] == [('live_stale', 't_y')] and not m8['withheld'], m8)
    print('FAIL_SIGNAL SELFTEST: %d of %d' % (ok, ok))
    return 0


def hub_call():
    """the one hub client the fleet uses, imported here so a --replay or a selftest never needs it"""
    cc_dir = os.path.join(HOME, 'B4L_CommandCenter')
    if cc_dir not in sys.path:
        sys.path.insert(0, cc_dir)
    import cc
    return cc.Hub('engine')


BOARD_PROBLEM_MAX_PAGES = 60     # the title search follows the hub's `next` to the end; this cap only stops a runaway.
# WHY 60 (measured 11-30 17:5xZ): the board held 2,500 'PROBLEM ' rows and 532 of them were newer than the close of
# t_261130130144b8040e, whose closed row sat on page 12 of that same search while the read stopped at 3 pages (300
# rows). Invisible close = the dedupe sees no row for the key, and the same two correction events mint a second
# PROBLEM row (t_2611301509148059ee), so two FREE-FIX seats chase one complaint. 60 pages is 6,000 rows, a day of
# churn; a read that gives up at the cap is NAMED as a hole (BOARD_PROBLEM_CUT), never read as an empty board.
BOARD_PROBLEM_CUT = []           # the cut's own line, when the cap stopped the read; main prints it with the holes
BOARD_PROBLEM_FAIL = []          # a PROBLEM page that raised: a hole too, so the dedupe must not post blind (see mint)


def board_rows(hub, limit=400):
    """the board's rows for the open-PROBLEM dedupe and the ALARM/HEALTH source. It reads EVERY OPEN status and searches
    the title 'PROBLEM', never one flat 'newest 400': the board churns ~100 rows an hour, and the eight rows the job
    minted at 21:46Z had scrolled out of that window by 21:53Z - which is how the job came to re-mint them (measured
    11-28 21:5xZ). The title search follows the hub's `next` to the end (a closed row is as deep as the board is long:
    11-30, page 12 of 2,500), and a read stopped at BOARD_PROBLEM_MAX_PAGES is named in BOARD_PROBLEM_CUT, never read as
    an empty board. The open reads are ~100 small rows; the PROBLEM search keeps the rows the reopen path needs. A read
    that fails is skipped, never counted as 'no rows'."""
    rows, seen = [], set()

    def take(path):
        d = None
        for _try in range(2):                           # a failed page is retried once: a transient hub error is not the board's end
            try:
                d = hub.call(path)
            except Exception:                          # noqa: BLE001 - one failed read is a hole, not an empty board
                d = None
            if d is not None:
                break
        if d is None:                                  # a None answer or a raise: a failed page, not an empty one
            BOARD_PROBLEM_FAIL.append(path)
            return None
        d = d or {}
        for r in d.get('tasks') or []:
            i = str(r.get('id') or '')
            if i and i not in seen:
                seen.add(i)
                rows.append(r)
        return d

    for st in OPEN_STATUSES:
        take('/api/v2/tasks?limit=%d&status=%s' % (limit, st))
    nxt = None
    pages = 0
    del BOARD_PROBLEM_CUT[:]
    del BOARD_PROBLEM_FAIL[:]
    for _page in range(BOARD_PROBLEM_MAX_PAGES):
        d = take('/api/v2/tasks?limit=100&q=PROBLEM' + (('&next=' + nxt) if nxt else ''))
        nxt = (d or {}).get('next')
        pages += 1
        if not d or not d.get('more') or not nxt:
            break
    else:
        BOARD_PROBLEM_CUT.append('board-problem (%d rows read, the hub still had more)' % (pages * 100))
    return rows


def _count_spawns():
    """FAIL-SIGNAL-SPEED's own evidence: B4L_FS_SPAWNS=1 prints how many git calls a pass made and of which kind, so the
    next agent measures the pass instead of guessing at it (the row's ceiling is 300 s; one spawn costs 1-10 s here)"""
    if not os.environ.get('B4L_FS_SPAWNS'):
        return
    real = subprocess.run
    seen = {}

    def run(cmd, **kw):
        try:
            key = str(cmd[3]) if len(cmd) > 3 else str(cmd[:1])
        except Exception:
            key = '?'
        seen[key] = seen.get(key, 0) + 1
        return real(cmd, **kw)

    def report():
        for k, v in sorted(seen.items(), key=lambda kv: -kv[1]):
            print('FAIL_SIGNAL SPAWNS %-34s %d' % (k, v))
        print('FAIL_SIGNAL SPAWNS total %d' % (sum(seen.values()),))

    subprocess.run = run
    atexit.register(report)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--replay', metavar='DATE')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--min-cost', type=float, default=MIN_COST, help='the score line (default %(default)s)')
    ap.add_argument('--min-persist', type=float, default=MIN_PERSIST_MINUTES,
                    help='minimum episode duration (minutes) for vitals red events (default %(default)s)')
    ap.add_argument('--max', type=int, default=MAX_PER_RUN, help='at most this many rows a run (default %(default)s)')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    _count_spawns()
    now = time.time()
    try:                                                   # FAIL-SIGNAL-SPEED: the shas the sources are ABOUT to ask about
        known = shas_in_files()                            # (they call primary_file while they read) read in one batch
        prefetch_landings(known, REPO)
        prefetch_unions(known, REPO)
        prefetch_files(known, REPO)                        # and their own-side files, through the batch tree reader
    except (OSError, ValueError, TypeError):
        pass
    events, broken, rows = [], [], []
    for name, fn in SOURCES:
        try:
            if name == 'vitals':
                events += fn(min_persist_m=a.min_persist)
            else:
                events += fn()
        except (OSError, ValueError) as e:                 # a source that cannot be read is named, never read as zero
            broken.append('%s (%s)' % (name, type(e).__name__))
    if os.environ.get('B4L_FAIL_ROWS'):                    # a caller that read the board hands its rows here
        try:
            rows = json.load(open(os.environ['B4L_FAIL_ROWS'], encoding='utf-8'))
        except (OSError, ValueError):
            broken.append('board-fixture')
    elif not a.replay:
        try:
            rows = board_rows(hub_call())
        except Exception as e:                             # noqa: BLE001 - a board that does not answer is a named hole
            broken.append('board (%s)' % type(e).__name__)
        broken.extend(BOARD_PROBLEM_CUT)                   # a read stopped at its cap is a hole, not an empty board
        broken.extend(BOARD_PROBLEM_FAIL)                  # a page that raised is a hole too: the dedupe may be missing rows
    try:
        events += from_rows(rows)
    except (TypeError, ValueError):
        broken.append('board-rows')
    try:
        lands = read_jsonl(LANDS)
        # FAIL-SIGNAL-SPEED (12-08): read every sha this pass is about to ask about ONCE, BEFORE blame() asks - the
        # events' own shas and every landing they can be blamed on. Measured: 3,216 of the shas blame asks about were
        # read per-sha (rev-list + diff-tree each) only because this read sat AFTER blame, so the batch never saw them.
        _prefetch(events, lands)
        events = blame(events, lands)
        try:                                               # engine's source: a fix commit that names the landing it fixes
            events += from_fix_commits(lands)
            _prefetch(events, lands)
        except (OSError, ValueError, subprocess.SubprocessError):
            broken.append('fix_commit')
    except OSError:
        broken.append('land_events')
        lands = []
    events = master_reached_only(events)                   # BRANCH-ONLY: a fix branch's own fails are not new failures
    cl = clusters(events, now=now)
    above = [kv for kv in sorted(cl.items(), key=lambda kv: -kv[1]['score']) if kv[1]['score'] >= a.min_cost]
    pauses, stale_pauses = declared_pauses()
    tops, paused_tops, straddle = [], [], []
    for k, c in mintable(cl, min_cost=a.min_cost, max_n=None):
        p = pauses.get(k)
        kev = [e for e in events if str(e.get('key')) == k]
        shape = pause_shape(kev, p) if p else ''
        if p and pause_covers(kev, p):
            paused_tops.append((k, dict(p, shape=shape)))
        else:
            if shape == 'straddles':
                straddle.append((k, p.get('why')))
            tops.append((k, c))
    tops, live_done = live_green(tops, events, live_states(now=now))   # LIVE-GREEN: never mint a recovered meter
    tops = cap_tops(tops, problem_rows(rows), a.max)     # the top-N cap counts only what will really be minted
    out = {'events': len(events), 'clusters': len(cl), 'broken': broken, 'above': len(above), 'corrections': dict(CORR_READ),
           'paused': paused_tops, 'straddle': straddle, 'stale_pauses': stale_pauses, 'live_green': live_done,
           'mint': {}}
    if not a.replay:
        try:
            hub = hub_call()
            known = problem_rows(rows)
            incomplete = bool(BOARD_PROBLEM_CUT or BOARD_PROBLEM_FAIL)   # a board read with a hole: never post blind

            def note_row(row_id, note):
                try:
                    hub.call('/api/v2/tasks/%s/update' % row_id, {'note': note})
                except Exception:                          # noqa: BLE001 - a failed note is said, never fatal
                    broken.append('note %s' % row_id)

            def post_row(title, key, c):
                r = hub.call('/api/v2/tasks', {'title': title, 'fleet': 'engine', 'lane': 'engine', 'kind': 'build',
                                               'difficulty': 2, 'stale_after_h': 72,
                                               'brief_rel': 'engine/current/plan/rsi-real-loop-brief.md'}) or {}
                rid = str((r.get('task') or {}).get('id') or '')
                if rid and key.startswith(CORR_PREFIX):
                    note_row(rid, corrections_note(key, c))
                return rid

            out['mint'] = mint(tops, known, post_row, note_row, dry=a.dry, lands=lands,
                               files_fn=landing_files, dismissed=dismissal_of(rows), incomplete=incomplete)
            for k, pz in paused_tops:                    # a declared pause is said ONCE, on the row that already exists
                row = (known or {}).get(k) or {}
                if row.get('status') in OPEN_STATUSES:
                    note_paused_once(k, row.get('id'), pz, note_row, dry=a.dry)
        except Exception as e:                             # noqa: BLE001
            broken.append('hub (%s)' % type(e).__name__)
    if a.json:
        print(json.dumps({'events': out['events'], 'clusters': out['clusters'], 'broken': out['broken'],
                          'above': out['above'], 'min_cost': a.min_cost, 'max': a.max, 'mint': out['mint'],
                          'live_green': out['live_green'], 'corrections': out['corrections'],
                          'top': [{'key': k, **v} for k, v in tops[:10]]},
                         indent=1, default=str))
    else:
        print('fail_signal %s: %d event(s), %d cluster(s), %d above the line of %.0f%s' % (
            _iso(now), len(events), len(cl), out['above'], a.min_cost,
            ('; posting the top %d' % len(tops)) if out['above'] > len(tops) else ''))
        if broken:
            print('  unreadable: ' + ', '.join(broken))
        if CORR_READ:                                       # CORRECTION-LOOP: the classes the pass read, one correction included
            print('  corrections read (24 h): %s; %d or more of a class is a failure' % (
                ', '.join('%s %d' % kv for kv in sorted(CORR_READ.items(), key=lambda kv: -kv[1])), CORR_MIN))
        if out['paused']:
            print('  held as DECLARED PAUSES (%d): %s' % (
                len(out['paused']), ', '.join('%s [%s]' % (k, pz.get('shape')) for k, pz in out['paused'])))
        if out['straddle']:
            print('  straddles its pause, so still minted (%d): %s' % (
                len(out['straddle']), ', '.join('%s (%s)' % (k, str(w)[:70]) for k, w in out['straddle'])))
        if out['stale_pauses']:
            print('  declarations no longer backed by a paused job (%d): %s' % (
                len(out['stale_pauses']), '; '.join('%s -> %s' % (str(w)[:50], ','.join(b)) for w, b in out['stale_pauses'])))
        for k, v in tops[:8]:
            print('  %-34s score %8.1f  n %2d  %s  %s' % (k[:34], v['score'], v['n'], (v['sha'] or 'no sha')[:12],
                                                          ','.join(v['classes'])[:40]))
        m = out['mint'] or {}
        if m:
            print('mint: %d posted, %d held (open row), %d reopened, %d fixed since (no event after a landing that '
                  'touched the file), %d dismissed (void row, nothing new), %d withheld (board read incomplete), %d would post' % (
                      len(m.get('posted') or []), len(m.get('held') or []), len(m.get('reopened') or []),
                      len(m.get('fixed') or []), len(m.get('dismissed') or []), len(m.get('withheld') or []),
                      len(m.get('would') or [])))
            for k, _t in (m.get('withheld') or [])[:5]:
                print('   withheld: %-30s board read incomplete (a duplicate may sit on an unread page)' % str(k)[:30])
            for k, sha in (m.get('fixed') or [])[:5]:
                print('   fixed: %-34s by landing %s' % (str(k)[:34], sha))
    if not a.dry:
        cov = coverage()                              # coverage before events: a reader never sees new events with stale coverage
        write_events(events)                          # atomic: a reader never sees a half-written list
        write_coverage(cov)                           # each source's coverage start, beside the events
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
