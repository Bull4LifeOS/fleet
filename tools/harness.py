#!/usr/bin/env python3
"""harness.py - THE HARNESS STATUS: one read of the whole system's truth, each item with its source and its age.

Why (the admin 11-21: the desktop app becomes the Harness, the place the lead reads the system and acts through; engine's
plan ~/B4L/agents/engine/plans/HARNESS_1121.md). Every section below answers a fault the lead found BY HAND on 11-20:
  - agents: engine_helper2 read "awake" for two hours while every turn died on "Please run /login" (its transcript said
    so; the roster did not). Each Claude seat's own last lines are read now, and a logged-out seat is RED.
  - ram: a helper's GPU compile reached 14.4 GB private and free RAM fell to 2.0 GB before anyone saw it. The biggest
    processes are named now, with their size.
  - card: the DOGE fan serve sat 20 min at 0 CPU and 0 % GPU (a RAM squeeze, then its own pacing rule); a serve-run that
    does nothing over the sample is AMBER now, beside the queue head, the card's load and temperature, and whether the
    compiled kernel is current (a cold compile costs ~30 min and ~13 GB).
  - ship: DOGE1mT_C sat 39 h at fan_started behind 'rows not all back'. Every candidate on its way to the bot shows its
    stage, how long it has been there and the check's own progress line.
  - jobs: autoship's log was "nowhere" for a day; every job's log is site_jobs_logs/<job>.log, named here with its age,
    beside the job's last result, its fails and whether it is late.

    python -X utf8 -B tools/harness.py              the report: RED and AMBER first, then every section
    python -X utf8 -B tools/harness.py --json       the same items as JSON (for the app and for agents)
    python -X utf8 -B tools/harness.py --section lead|vitals|bot|agents|jobs|card|ram|ship
    python -X utf8 -B tools/harness.py --selftest   planted readings (tonight's faults + a healthy control), no live read

Read-only: it writes nothing and stops nothing. A source that cannot be read is ONE item '<source>: not readable (why)'
and never stops the rest (fleet-doctor's rule). The judges are pure functions of the readings, so the selftest drives
them with readings shaped like the real ones.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

HOME = os.path.expanduser('~')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, 'tools')
CC = os.path.join(HOME, 'B4L_CommandCenter')
ENGINE = os.path.join(HOME, 'B4L', 'agents', 'engine')
JOBS_JSON = os.path.join(HOME, 'B4L', 'jobs', 'jobs.json')
JOBS_STATUS = os.path.join(CC, 'site_jobs_status.json')
JOB_LOGS = os.path.join(CC, 'site_jobs_logs')
MODES = os.path.join(CC, 'agent_modes.json')
AUTOSHIP_STATE = os.path.join(ENGINE, 'autoship_state.json')
AUTOSHIP_BOX = os.path.join(ENGINE, 'autoship_box.json')
AUTOSHIP_RUNS = os.path.join(HOME, 'B4L_work', 'autoship_runs.jsonl')
# the RUNNING system lives in the live checkout, whatever checkout this file runs from (a worktree copy read its own
# empty __pycache__ and called the card's compiled kernel stale; measured 11-21 01:4xZ)
LIVE = os.path.expanduser(os.environ.get('B4L_LIVE_ROOT') or os.path.join('~', 'Desktop', 'bull4life_engine_v9'))
LIVE_TOOLS = os.path.join(LIVE, 'tools')
NP = os.path.join(LIVE, 'liquidity_sweep_test', 'gpu_spike', 'numba_port')
BOARD_SNAP = os.path.join(ENGINE, 'board_snapshot.json')
ROUND_JSON = os.path.join(ENGINE, 'round.json')
LOCAL_HARNESSES = ('claude', 'hermes', 'opencode', 'dsh', 'agy')
# a phone's own presence line, e.g. "5 of 5 seat(s) waiting for a card | 86%+ 22.0C | ..." (the B4L Seat app writes it)
SEATS_WAIT_PAT = re.compile(r'(\d+) of (\d+) seat\(s\) (\w+)')    # the app's own verb: waiting, answering, ...
PHONE_QUIET_S = 15 * 60     # round.STALL_MIN: cards open and no phone claimed or answered one for this long

OK, AMBER, RED, INFO = 'ok', 'amber', 'red', 'info'
RANK = {RED: 0, AMBER: 1, INFO: 2, OK: 3}

# the limits, each with the reason it is that number
# RAM-FLOOR-3 (the admin 11-28 10:1x PM local: "our floor is 3gb ram.. not 6gb"): the floor is 3 GB - seat_stop parks
# under it (B4L_SEAT_PARK_FLOOR_GB 3) and fanout_gate refuses under it (FLOOR-3) - so AMBER is under the floor and RED is
# the 11-19 freeze shape (2.0 GB free, measured 11-20 22:2xZ)
RAM_RED_GB = 2.0
RAM_AMBER_GB = 3.0
PROC_AMBER_GB = 8.0         # one process this big is worth a name on the first screen
PROC_RED_GB = 12.0          # 11-20: the cold kernel compile swung 4.8-12.7 GB; the helper's probe reached 14.4 GB
CARD_TEMP_AMBER = 75.0      # the admin 11-17: 50 % of the card "so you will not cook it"; 52-64 C measured on 11-20
CARD_TEMP_RED = 82.0
SERVE_STALL_S = 15 * 60     # a serve-run older than this that used neither CPU nor the card over the sample
SHIP_STALL_S = 3 * 3600     # a ship candidate in one stage longer than a whole monthly check should take
SHIP_ASK_STALL_S = 24 * 3600   # autoship.ASK_ANSWER_S: an ask the bot has not answered in a day
SHIP_TERMINAL = ('shipped', 'failed', 'None', '', 'skipped', 'dropped', 'void')
SHIP_QUEUED_STALL_S = 24 * 3600   # SHIP-BACK: a sweep waiting on the bot's load report longer than a day
LOGIN_PAT = re.compile(r'Please run /login|Login reached its time limit|OAuth token (?:has )?expired|'
                       r'authentication_error|invalid x-api-key|Invalid API key', re.I)
QUOTA_PAT = re.compile(r'credit balance is too low|usage limit reached|Claude AI usage limit|rate_limit_error', re.I)
# OC-LIMIT (engine 11-21 03:4xZ, measured): polaris's OpenCode Go plan hit its monthly limit and every wake failed with
# 'Failed to drain Session ... OpenCode Go usage limit reached (monthly, resets in 2d 11h)' - 79 times - while the harness,
# agent_ctl and the live page read it awake and at work: its log moved every minute with /api/event polls.
# AUTH-PAT-401 (engine 11-22 16:3xZ, measured): a bare \b401\b matched atlas's healthy line 'tool terminal completed
# (401.32s, 1036 chars)', the deck read 'auth or quota errors', and the admin was told atlas might be out of its plan
# while its calls succeeded. A 401 counts only as a status: next to HTTP, status, code or error, or as '401 Unauthorized'.
OTHER_AUTH_PAT = re.compile(r'(?:\bHTTP|\bstatus|\bcode|\berror)\W{0,4}(?:code\W{0,3})?401\b(?![.,]\d)|\b401\s+Unauthorized|'
                            r'Unauthorized|invalid api key|insufficient_quota|quota exceeded|usage limit reached', re.I)


def item(section, name, state, value, source, age_s=None, why='', **extra):
    """one harness item. SYSTEM-TAB (site's contract, 11-24): `extra` carries plain / owner / bar / trend where known;
    a None extra is left out, so the app draws only what it gets"""
    out = {'section': section, 'name': name, 'state': state, 'value': value, 'source': source,
           'age_s': None if age_s is None else int(age_s), 'why': why}
    out.update({k: v for k, v in extra.items() if v is not None})
    return out


# SYSTEM-TAB: the owner of each section's items where the section alone decides it (jobs and agents carry their own)
SECTION_OWNER = {'vitals': 'engine', 'lead': 'engine', 'ram': 'engine', 'card': 'forge', 'bot': 'bot'}


def with_owner(items):
    """each item gets an `owner` (pure): its own if set, the agent itself for an agent item, else its section's owner"""
    out = []
    for i in items:
        i = dict(i)                                             # pure: the caller's own dicts are never written
        if not i.get('owner'):
            if i.get('section') == 'agents' and ' ' not in str(i.get('name') or ''):
                i['owner'] = i.get('name')
            elif i.get('section') in SECTION_OWNER:
                i['owner'] = SECTION_OWNER[i['section']]
        out.append(i)
    return out


def unreadable(section, source, err):
    return item(section, source, AMBER, 'not readable', source, why=str(err)[:200])


def _json(path, default=None):
    with open(path, encoding='utf-8') as f:
        return json.load(f) if default is None else (json.load(f) or default)


def _mtime_age(path, now):
    try:
        return now - os.path.getmtime(path)
    except OSError:
        return None


def _tail(path, nbytes=24000):
    with open(path, 'rb') as f:
        f.seek(0, 2)
        size = f.tell()
        f.seek(max(0, size - nbytes))
        return f.read().decode('utf-8', 'replace')


def fmt_age(s):
    if s is None:
        return '?'
    s = int(s)
    if s < 120:
        return '%ds' % s
    if s < 7200:
        return '%dm' % (s // 60)
    if s < 172800:
        return '%.1fh' % (s / 3600.0)
    return '%.1fd' % (s / 86400.0)


# ------------------------------------------------------------------------------------------------------------- agents
def login_state(lines):
    """('logged_out' | 'quota' | 'ok' | 'unknown', the deciding text) from a Claude transcript's last JSONL lines, in
    order: the newest of (an auth error, a quota error, a normal assistant answer) wins. 11-20: engine_helper2's last
    line was 'Login reached its time limit . Please run /login' for two hours."""
    verdict, why = 'unknown', ''
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        try:
            d = json.loads(s)
        except ValueError:
            d = None
        if isinstance(d, dict) and d.get('type') == 'assistant' and not d.get('isApiErrorMessage'):
            # AUDIT-FIX F20 (t_26120816220273047e): a normal answer is read before the raw patterns, so an assistant
            # QUOTING 'Please run /login' is 'ok', never logged out. A died turn's error record carries
            # isApiErrorMessage and still falls through to the patterns below.
            verdict, why = 'ok', 'a normal answer'
            continue
        if LOGIN_PAT.search(s):
            m = LOGIN_PAT.search(s)
            verdict, why = 'logged_out', s[max(0, m.start() - 40):m.end() + 20]
            continue
        if QUOTA_PAT.search(s):
            m = QUOTA_PAT.search(s)
            verdict, why = 'quota', s[max(0, m.start() - 40):m.end() + 20]
            continue
    return verdict, why


def _phone_card_rule(card=None):
    """the phones' own rule for a card they take: loop_v2.is_phone_card, the B4L Seat app's Cards.kt isPhoneCard line for
    line (PHONE-APP-RULE 11-21: the laptop dispatcher's rule counted 193 JUDGE rows the app never takes).
    No argument: the predicate comes back (the lazy form the reader uses). With a card: its verdict."""
    for d in (TOOLS, LIVE_TOOLS):
        if d not in sys.path:
            sys.path.insert(0, d)
    import loop_v2
    pred = loop_v2.is_phone_card
    return pred if card is None else pred(card)     # finding 2: a card argument is evaluated, not ignored


def read_agents(now=None, run=subprocess.run):
    """{'rows': agent_ctl list --json, 'modes': agent_modes.json, 'tails': {name: [last lines]}, 'tail_src': {name: path}}"""
    now = now or time.time()
    out = {'rows': [], 'modes': {}, 'tails': {}, 'tail_src': {}, 'claims': {}, 'board_age_s': None, 'errors': []}
    try:                                                         # who holds claimed rows (the board snapshot, no hub call)
        doc = _json(BOARD_SNAP)
        _ep = doc.get('at_epoch')
        out['board_age_s'] = (now - float(_ep)) if _ep else None        # AUDIT-FIX F3 (t_26120816220273047e): no epoch on the snapshot is an unknown age, never now-minus-1970
        phone_card = _phone_card_rule()
        supply = {'open': 0, 'newest_phone': None}
        # RSI-CARD-SHORT (engine 11-28): the copy keeps a phone's closed card a day; the newest phone answer older than that
        # comes from the copy's tally (its close hour), so judge_supply's 'no phone claimed or answered one for ...' still
        # turns AMBER after a day instead of reading no answer at all
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import board_snapshot as BS
        for t in (doc.get('rows') or doc.get('tasks') or []) + BS.tally_rows(doc, statuses=('done', 'void')):
            who = str(t.get('assignee') or '')
            if str(t.get('status')) in ('claimed', 'running') and who:
                out['claims'][who] = out['claims'].get(who, 0) + 1
            if str(t.get('status')) == 'todo' and not who and phone_card(t.get('title')):
                supply['open'] += 1
            if who.startswith('phone'):
                for k in ('claimed_at', 'updated_at', 'done_at'):
                    if t.get(k):
                        ts = _iso(t[k], 0)
                        if ts and (supply['newest_phone'] is None or ts > supply['newest_phone']):
                            supply['newest_phone'] = ts
        out['supply'] = supply
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append((BOARD_SNAP, str(e)))
    try:
        out['round'] = _json(ROUND_JSON) or {}
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append((ROUND_JSON, str(e)))
    try:
        r = run([sys.executable, '-X', 'utf8', '-B', os.path.join(CC, 'agent_ctl.py'), 'list', '--json'],
                capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120, cwd=CC)
        d = json.loads(r.stdout or '{}')
        out['rows'] = d.get('agents', []) if isinstance(d, dict) else list(d)
    except Exception as e:                                       # noqa: BLE001 - one unread source is one line
        out['errors'].append(('agent_ctl.py list --json', str(e)))
    try:
        out['modes'] = _json(MODES) or {}
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append((MODES, str(e)))
    try:                                                         # each Claude seat's newest transcript (agent_ctl's own paths)
        if CC not in sys.path:
            sys.path.insert(0, CC)
        import agent_ctl as AC
        for a in AC.AGENTS:
            if a.get('harness') != 'claude' or not a.get('profile'):
                continue
            paths = AC._transcripts(a['profile'])
            if not paths:
                continue
            newest = max(paths, key=lambda p: os.path.getmtime(p))
            out['tails'][a['name']] = _tail(newest).splitlines()[-60:]
            out['tail_src'][a['name']] = newest
        for a in AC.AGENTS:                                      # hermes / opencode: their own logs (agent_ctl.log_age_s's paths)
            p = None
            if a.get('harness') == 'hermes':
                p = os.path.join(HOME, 'AppData', 'Local', 'hermes', 'profiles', a['name'], 'logs', 'agent.log')
            elif a.get('harness') == 'opencode':
                p = os.path.join(HOME, 'B4L_OpenCode', a['name'], 'data', 'opencode', 'log', 'opencode.log')
            if p and os.path.exists(p):
                out['tails'][a['name']] = _tail(p, 24000).splitlines()[-60:]
                out['tail_src'][a['name']] = p
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append(('agent transcripts (agent_ctl.AGENTS)', str(e)))
    return out


def judge_agents(r, now=None):
    now = now or time.time()
    items = [unreadable('agents', src, e) for src, e in r.get('errors') or []]
    modes = r.get('modes') or {}
    tails = r.get('tails') or {}                                           # AUDIT-FIX F9 (t_26120816220273047e): a null tails/tail_src (a JSON null field) is no tails, never a crash
    tail_src = r.get('tail_src') or {}
    for a in r.get('rows') or []:
        name, harness = a.get('name'), a.get('harness')
        mode = (modes.get(name) or {})
        paused = mode.get('mode') == 'paused'
        health = a.get('health') or ('running' if a.get('running') else 'down')
        log_age = a.get('log_age_s')
        src = tail_src.get(name) or 'agent_ctl.py list'
        if paused:
            items.append(item('agents', name, INFO, 'paused by %s (%s)' % (mode.get('by'), str(mode.get('why'))[:70]),
                              'agent_modes.json', now - _iso(mode.get('at'), now)))
            continue
        state, why = OK, ''
        value = '%s, %s, own log %s old' % (harness, health, fmt_age(log_age))
        if harness == 'claude' and name in tails:
            v, w = login_state(tails[name])
            if v == 'logged_out':
                state, why = RED, 'logged out: its newest turn ended on "%s" - every wake dies here until a /login' % w.strip()[:90]
                value = 'LOGGED OUT (%s)' % value
            elif v == 'quota':
                state, why = AMBER, 'quota: "%s"' % w.strip()[:90]
        elif harness in ('hermes', 'opencode') and name in tails:
            bad = [ln for ln in tails[name] if OTHER_AUTH_PAT.search(ln)]     # OC-LIMIT: idle polls bury it in 10
            if bad and a.get('running'):
                lim = re.search(r'usage limit reached[^"]*?(\(.*?\))?', bad[-1])
                if lim:
                    state, why = RED, 'out of quota, every turn fails: "%s"' % bad[-1][bad[-1].find('usage limit'):][:110]
                else:
                    state, why = AMBER, 'auth or quota errors in its last log lines: "%s"' % bad[-1].strip()[:90]
        held = (r.get('claims') or {}).get(name, 0)
        if state == OK and harness not in LOCAL_HARNESSES:      # the bot's server, a desktop app: this laptop sees only its door
            if held and (a.get('running') is False or health in ('dormant', 'stopped', 'down')):   # finding 4: a non-local
                state, why = AMBER, 'not running (%s) but holds %d claimed row(s): they wait on a seat that is not there' % (health, held)   # seat holding claims is not "fine"
            else:
                state, why = INFO, 'read from here: %s' % health
        elif state == OK and health == 'deaf':
            state, why = AMBER, 'deaf (agent_ctl): up but not reading its inbox'
        elif state == OK and health == 'far':
            state, why = AMBER, 'far (agent_ctl): out of reach'
        elif state == OK and log_age is not None and 0 <= log_age < 900 and (health in ('dormant', 'stopped', 'down') or a.get('running') is False):   # finding 11: a negative age is not "recent"
            why = 'its own log moved %s ago although the roster says %s: its own record wins' % (fmt_age(log_age), health)
        elif state == OK and health in ('dormant', 'stopped', 'down') or (state == OK and a.get('running') is False):
            if held:
                state, why = AMBER, 'not running (%s) but holds %d claimed row(s): they wait on a seat that is not there' % (health, held)
            else:
                state, why = INFO, 'not running (%s)' % health
        if held:
            value += ', holds %d claimed row(s)' % held
        if harness == 'phone':
            seats = SEATS_WAIT_PAT.search(str(a.get('last') or ''))
            value = '%s %s%s' % (health, str(a.get('route') or a.get('last') or '')[:60],
                                 ', %s' % seats.group(0) if seats else '')
            awake = health in ('awake', 'working')
            if not (held and not awake):                        # finding 10: a phone holding claimed rows keeps the AMBER above
                state = OK if awake else INFO
                why = '' if awake else 'a phone that is not awake: its seats take no card'
        items.append(item('agents', name, state, value, src, log_age, why))
    return items + judge_supply(r, now)


def judge_supply(r, now=None):
    """CARD-SUPPLY (engine 11-21, measured): both phones read 'ok, awake' here while their own lines said '5 of 5 seat(s)
    waiting for a card' - round 19 sat in its grill with 0 cards the app takes open (01:57-02:05Z). Awake is not working:
    this item reads the work itself - the cards the phones can take, the seats waiting, the newest phone claim or answer,
    and the round's state."""
    now = now or time.time()
    s = r.get('supply')
    if not s:
        return []
    phones = [a for a in r.get('rows') or [] if a.get('harness') == 'phone' and a.get('health') in ('awake', 'working')]
    open_cards = s.get('open')                                 # finding 12: a missing/NaN open-count reads as 0 (fail toward "out of cards", never a silent OK)
    if not isinstance(open_cards, (int, float)) or open_cards != open_cards:
        open_cards = 0
    waiting = seats = 0
    for a in phones:
        m = SEATS_WAIT_PAT.search(str(a.get('last') or ''))
        if m:
            waiting += int(m.group(1)) if m.group(3) == 'waiting' else 0
            seats += int(m.group(2))
    rd = r.get('round') or {}
    rtxt = 'round %s %s' % (rd.get('round', '?'), rd.get('state', '?'))
    quiet = (now - s['newest_phone']) if s.get('newest_phone') else None
    value = '%d card(s) the phones take open; %d of %d phone seats waiting; newest phone claim or answer %s ago; %s' % (
        open_cards, waiting, seats, fmt_age(quiet), rtxt)
    state, why = OK, ''
    if phones and open_cards == 0 and waiting:
        state, why = AMBER, ('the phones are out of cards: %d seat(s) wait and no card they take is open (%s) - the next '
                             'round or a feed run refills them' % (waiting, rtxt))
    elif phones and open_cards and quiet is not None and quiet > PHONE_QUIET_S:
        state, why = AMBER, ('%d card(s) open but no phone claimed or answered one for %s: the seats are not pulling - read '
                             'a phone screen (tools/phone_look.py)' % (open_cards, fmt_age(quiet)))
    return [item('agents', 'card supply', state, value, 'board_snapshot.json + round.json + the phones\' own lines',
                 r.get('board_age_s'), why)]


def _iso(s, now):
    from datetime import datetime, timezone
    t = str(s)
    if t.endswith('Z'):
        t = t[:-1] + '+00:00'
    try:
        dt = datetime.fromisoformat(t)                       # AUDIT-FIX F1/F2 (t_26120816220273047e): an offset is honoured, never truncated away and read as UTC
    except (TypeError, ValueError):
        return now
    if dt.tzinfo is None:                                    # the stamps are UTC: no local clock, so no daylight hour
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.timestamp()


# --------------------------------------------------------------------------------------------------------------- jobs
def read_jobs():
    out = {'jobs': [], 'status': {}, 'logs': {}, 'errors': []}
    try:
        j = _json(JOBS_JSON)
        jobs = j.get('jobs', []) if isinstance(j, dict) else j    # finding 13: an explicit "jobs": null is not the [] default
        out['jobs'] = jobs if isinstance(jobs, list) else []
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append((JOBS_JSON, str(e)))
    try:
        s = _json(JOBS_STATUS)
        st = s.get('jobs', s) if isinstance(s, dict) else None
        out['status'] = st if isinstance(st, dict) else {}       # "jobs": null (or a list) is no status, never None
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append((JOBS_STATUS, str(e)))
    for job in out['jobs']:
        if not isinstance(job, dict):                            # finding 5: a scalar in the list is reported, not a crash
            continue
        name = job.get('name')
        if not isinstance(name, str) or not name:                # findings 10, 15 (this row): an unnamed job has no log to name - never a 'None.log'
            continue
        p = os.path.join(JOB_LOGS, '%s.log' % name)
        out['logs'][name] = p if os.path.exists(p) else None
    return out


def judge_jobs(r, now=None):
    now = now or time.time()
    items = [unreadable('jobs', src, e) for src, e in r.get('errors') or []]
    for job in r.get('jobs') or []:
        if not isinstance(job, dict):                            # a scalar in the list is skipped, not a crash
            continue
        name = job.get('name')
        if not isinstance(name, str) or not name:                # findings 10, 15 (this row): an unnamed job cannot be judged or keyed
            continue
        if not job.get('enabled', True):
            continue
        st = (r.get('status') or {}).get(name) or {}
        every = float(job.get('every') or st.get('every_s') or 0)
        limit = float(job.get('limit') or st.get('limit_s') or 0)
        last = _iso(st.get('last_start'), None) if st.get('last_start') else None
        age = (now - last) if last else None
        log = (r.get('logs') or {}).get(name)
        log_age = _mtime_age(log, now) if log else None
        res = str(st.get('last_result') or '')
        state, why = OK, ''
        if not st:
            state, why = AMBER, 'never ran (no status row)'
        elif st.get('running') and age is not None and limit and age > limit * 1.2:
            state, why = AMBER, 'running %s, over its limit %s' % (fmt_age(age), fmt_age(limit))
        elif res and res not in ('ok', 'running', 'wait', 'waiting', 'skip'):
            state, why = RED, 'last result: %s' % res[:120]
        elif age is not None and every and not st.get('running') and age > max(3 * every, every + 600):
            state, why = AMBER, 'late: last start %s ago, every %s' % (fmt_age(age), fmt_age(every))
        if log is None and state == OK:
            state, why = AMBER, 'no log at %s' % os.path.join(JOB_LOGS, '%s.log' % name)
        # FAILS-24H (engine 11-30, site 90353): 'fails 26' was the LIFETIME count and the lead queue read it as a streak
        # (auto_land: 26 lifetime, 1 in 24 h). The day's count leads; the lifetime one rides in brackets when the status has it.
        f24 = st.get('fails_24h')
        ever = st.get('fails')
        fails = ('fails %s in 24 h%s' % (f24, '' if ever is None else ' (%s ever)' % ever)) if f24 is not None else 'fails %s ever' % (ever or 0)
        ran = 'last %s %s ago' % (res or '-', fmt_age(age)) if age is not None else 'no start on record'
        value = '%s, %s%s' % (ran, fails, ', running' if st.get('running') else '')
        items.append(item('jobs', name, state, value, log or JOBS_STATUS, log_age if log else age, why,
                          owner=job.get('owner')))
    return items


# --------------------------------------------------------------------------------------------------------------- card
def drop_launchers(serves, parent_of):
    """SERVE-SHIM (engine 11-23 22:3xZ): a venv's python.exe is a launcher that starts the real interpreter as its child
    with the same command line and never uses a CPU-second itself (pid 30244 above pid 14884, the serve keeper, 11-23). It
    was judged as an idle serve-run (AMBER 'doing nothing') on every read. A serve whose own child is a serve is that
    launcher: only the child is judged.
    SHIM-CPU (engine 11-24, found by the Codex verifier on d520accc): 'a serve whose child is a serve' alone also hid a
    REAL serve-run that started another one - a working or stalled parent vanished from the read. A launcher uses no CPU
    of its own, so only a parent at or under LAUNCHER_CPU_S over the sample is dropped."""
    pids = {s[0].pid for s in serves}
    parents = set()
    for s in serves:
        try:
            parents.add(parent_of(s[0]))
        except Exception:                                    # noqa: BLE001 - a process that left keeps its row
            continue
    def cpu_s(s):                                                # finding 6: an unmeasured CPU is not 0
        try:
            return float(s[1])
        except (TypeError, ValueError, OverflowError):           # a huge int counter (an inflated CPU read) is not idle either
            return None                                          # None/garbage/NaN is not an idle reading: the parent is kept

    shims = {s[0].pid for s in serves
             if s[0].pid in (parents & pids) and (lambda v: v is not None and v == v and 0 <= v <= LAUNCHER_CPU_S)(cpu_s(s))}   # AUDIT-FIX F12 (t_26120816220273047e): a negative garbage delta is not an idle reading
    return [s for s in serves if s[0].pid not in shims]


LAUNCHER_CPU_S = 0.5


def _gpu_row(line):
    """one nvidia-smi csv line as floats; a field that is no number ('[N/A]', '[Not Supported]') is None there, never a dropped sample"""
    row = []
    for x in line.split(','):
        try:
            row.append(float(x.strip()))
        except ValueError:
            row.append(None)
    return row


def read_card(sample_s=5.0, run=subprocess.run):
    """the card over a short sample (util, temp, power, memory every 250 ms), its compute processes, the serve-runs and
    their CPU over the same sample, the card queue's head and whether the compiled trace kernel is current"""
    out = {'samples': [], 'apps': [], 'serves': [], 'queue': None, 'stale': None, 'sample_s': sample_s, 'errors': []}
    side = None
    try:
        import psutil
        serves = []
        for p in psutil.process_iter(['pid', 'cmdline', 'create_time']):
            c = ' '.join(p.info['cmdline'] or [])
            if 'serve-run' in c and 'gpu_score_arm' in c:
                try:
                    serves.append([p, sum(p.cpu_times()[:2]), c])
                except psutil.Error:
                    continue
        serves = drop_launchers(serves, lambda p: p.ppid())
        n = max(1, int(sample_s / 0.25))
        side = threading.Thread(target=_card_side, args=(out,), daemon=True)   # HARNESS-FAST: queue + kernel during the sample
        side.start()
        # -lms streams forever: read a fixed number of lines instead
        proc = subprocess.Popen(['nvidia-smi', '--query-gpu=utilization.gpu,temperature.gpu,power.draw,memory.used,memory.total',
                                 '--format=csv,noheader,nounits', '-lms', '250'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                text=True, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        try:
            for _ in range(n):
                ln = proc.stdout.readline()
                if not ln:
                    break
                out['samples'].append(_gpu_row(ln))   # AUDIT-FIX F8 (t_26120816220273047e): one unreadable field nulls itself, not the whole sample
        finally:
            proc.kill()
        for s in serves:
            try:
                s[1] = sum(s[0].cpu_times()[:2]) - s[1]
                out['serves'].append({'pid': s[0].pid, 'age_s': time.time() - s[0].create_time(), 'cpu_s': s[1],
                                      'run': (re.search(r'--run (\d+)', s[2]) or [None, None])[1]})
            except psutil.Error:
                continue
        a = run(['nvidia-smi', '--query-compute-apps=pid,used_memory', '--format=csv,noheader,nounits'],
                capture_output=True, text=True, timeout=10).stdout
        for ln in a.splitlines():
            pid = ln.split(',')[0].strip()
            if pid.isdigit():
                try:
                    name = ' '.join(psutil.Process(int(pid)).cmdline())[-80:]
                except psutil.Error:
                    name = '?'
                out['apps'].append({'pid': int(pid), 'what': name})
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append(('nvidia-smi', str(e)))
    if side is None:
        _card_side(out)                                          # the sample never started: read them here
    else:
        side.join(60)
    return out


def _card_side(out):
    """the card queue's head and whether the compiled trace kernel is current (pure reads of the live checkout)"""
    try:
        if LIVE_TOOLS not in sys.path:
            sys.path.insert(0, LIVE_TOOLS)
        import gpu_coin_loop as L
        w = L._rsi_wait_rows()
        out['queue'] = {'n': len(w), 'head': [r[1] for r in w[:3]]}
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append(('gpu_coin_loop._rsi_wait_rows', str(e)))
    try:
        src = os.path.join(NP, 'b4l_wt_gpu.py')
        caches = glob.glob(os.path.join(NP, '__pycache__', 'b4l_wt_gpu._sweep_kernel_wt_q-*.nbi'))
        out['stale'] = (not caches) or min(os.path.getmtime(c) for c in caches) < os.path.getmtime(src)   # finding 7: the OLDEST kernel cache decides, one fresh .nbi must not hide a stale sibling
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append(('the kernel cache', str(e)))


def stale_kernel_text(cost=None):
    """the card line for a stale kernel, built from the measured cold compile and the RAM the warm waits for (the same
    rule as gpu_score_arm.ram_wait; HARNESS-CARD-COST, engine 12:5xZ: the fixed '~30 min, ~13 GB, waits for 14 GB' was
    printed while the measurement said 5.6 min, 2.24 GB)"""
    try:
        import gpu_score_arm as G
        peak, mins, measured = cost or G.compile_cost()
        need = G.cold_need_gb((peak, mins, measured))
        src = 'measured' if measured else 'the 11-20/21 estimate'
        return 'STALE: the next warm compiles cold (~%.0f min, ~%.1f GB, %s; waits for %.0f GB free)' % (mins, peak, src, need)
    except Exception as e:                                          # noqa: BLE001 - the line never breaks the judge
        return 'STALE: the next warm compiles cold (the cost could not be read: %s)' % str(e)[:60]


def judge_card(r):
    items = [unreadable('card', src, e) for src, e in r.get('errors') or []]
    s = [x for x in r.get('samples') or [] if x and x[0] is not None]
    if s:
        util = sum(x[0] for x in s) / len(s)
        temps = [x[1] for x in s if len(x) > 1 and isinstance(x[1], (int, float))]   # finding 13: '[N/A]' is no temperature
        temp = max(temps) if temps else None                 # a cut line or [N/A]: no temperature, never a crash
        power = [x[2] for x in s if len(x) > 2 and isinstance(x[2], (int, float))]   # AUDIT-FIX F11/F16 (this row): '[N/A]' power is no reading, as for temps (finding 13)
        mem = s[-1][3] if len(s[-1]) > 3 and isinstance(s[-1][3], (int, float)) else None   # the same class, the memory field
        state, why = OK, ''
        if temp is None:
            state, why = AMBER, 'temperature not read'
        elif temp >= CARD_TEMP_RED:
            state, why = RED, 'card at %.0f C' % temp
        elif temp >= CARD_TEMP_AMBER:
            state, why = AMBER, 'card at %.0f C' % temp
        items.append(item('card', 'load', state, '%.0f %% busy over %.0f s, %s C, %.0f W, %s MB used' % (
            util, r.get('sample_s', 5), '?' if temp is None else '%.0f' % temp, (sum(power) / len(power)) if power else 0,
            int(mem) if mem is not None else '?'),
            'nvidia-smi', 0, why or 'one short sample; the 50 %% cap is judged over 10 minutes'))
    serving = r.get('apps') or []
    for sv in r.get('serves') or []:
        idle_card = (not s) or (sum(x[0] for x in s) / len(s)) < 1.0
        if sv['age_s'] > SERVE_STALL_S and sv['cpu_s'] < 0.2 and idle_card:
            items.append(item('card', 'serve-run %s' % sv['run'], AMBER,
                              'pid %s, %s old, %.1f CPU-s and the card idle over the sample' % (sv['pid'], fmt_age(sv['age_s']), sv['cpu_s']),
                              'psutil + nvidia-smi', 0, 'doing nothing: waiting on RAM, a lock or a rest (py-spy dump --pid %s shows where)' % sv['pid']))
        else:
            items.append(item('card', 'serve-run %s' % sv['run'], OK, 'pid %s, %s old, %.1f CPU-s in the sample' % (
                sv['pid'], fmt_age(sv['age_s']), sv['cpu_s']), 'psutil', 0))
    if serving:
        items.append(item('card', 'on the card', INFO, '; '.join('%s %s' % (a['pid'], a['what'][-50:]) for a in serving[:4]),
                          'nvidia-smi --query-compute-apps', 0))
    q = r.get('queue')
    if q is not None:
        items.append(item('card', 'queue', OK, '%d run(s) waiting; next %s' % (q['n'], ', '.join(str(x) for x in q['head']) or '-'),
                          'gpu_coin_loop._rsi_wait_rows', 0))
    if r.get('stale') is not None:
        items.append(item('card', 'compiled kernel', AMBER if r['stale'] else OK,
                          stale_kernel_text(r.get('cost')) if r['stale'] else 'current',
                          'numba_port/__pycache__ vs b4l_wt_gpu.py', 0))
    return items


# ---------------------------------------------------------------------------------------------------------------- ram
def read_ram(top=6):
    out = {'free_gb': None, 'total_gb': None, 'swap_gb': None, 'top': [], 'errors': []}
    try:
        import psutil
        v, sw = psutil.virtual_memory(), psutil.swap_memory()
        out.update(free_gb=v.available / 2 ** 30, total_gb=v.total / 2 ** 30, swap_gb=sw.used / 2 ** 30)
        procs = []
        for p in psutil.process_iter(['pid', 'name', 'cmdline']):
            try:
                m = p.memory_info()
                _priv = getattr(m, 'private', None)
                priv = m.rss if _priv is None else _priv        # AUDIT-FIX F13 (t_26120816220273047e): a measured private 0 is 0, only a missing one falls back to rss
                procs.append((priv / 2 ** 30, p.info['pid'], p.info['name'], ' '.join(p.info['cmdline'] or []), m.rss / 2 ** 30))
            except psutil.Error:
                continue
        procs.sort(reverse=True)
        out['top'] = [{'gb': g, 'pid': pid, 'name': n, 'what': c[-110:], 'ws_gb': ws} for g, pid, n, c, ws in procs[:top]]
    except Exception as e:                                       # noqa: BLE001
        out['errors'].append(('psutil', str(e)))
    return out


def judge_ram(r):
    items = [unreadable('ram', src, e) for src, e in r.get('errors') or []]
    if r.get('free_gb') is not None:
        f = r['free_gb']
        state = RED if f <= RAM_RED_GB else AMBER if f < RAM_AMBER_GB else OK   # RAM-FLOOR-3b (codex 51225d08): 2.0 GB IS the freeze shape
        why = {RED: 'the 11-19 freeze shape: stop the biggest research process first',
               AMBER: 'under the %g GB floor: seats park, fan-outs and cold compiles wait' % RAM_AMBER_GB, OK: ''}[state]
        items.append(item('ram', 'free', state, '%.1f GB free of %.1f, swap %.1f GB used' % (f, r['total_gb'], r['swap_gb']),
                          'psutil', 0, why))
    for p in r.get('top') or []:
        state = RED if p['gb'] >= PROC_RED_GB else AMBER if p['gb'] >= PROC_AMBER_GB else INFO
        ws = p.get('ws_gb')
        # PAGED-OUT (engine 12-01 ~11:0x AM local, measured): AppXSvc's svchost held 12.6 GB private with 0.3 GB in RAM (a
        # Windows leak, paged out; 6.7 GB free) and read RED on every lead_queue wake. A process squeezes the laptop by what it
        # holds in RAM: a big private size with a small working set is reserved commit, AMBER, never the freeze shape
        if state == RED and ws is not None and ws < PROC_AMBER_GB:
            state = AMBER
        why = 'one process this size can squeeze the laptop' if state != INFO else ''
        # ADMIN-FIX (engine 12-01, the admin's yes): the AppXSvc leak has a fix engine can ask for without admin rights
        if why and 'appxsvc' in str(p.get('what') or '').lower():
            why = 'the AppXSvc leak: python tools/admin_fix.py request restart-appxsvc (the admin-fix task, within 5 min)'
        items.append(item('ram', 'pid %s %s' % (p['pid'], p['name']), state, '%.1f GB private%s: %s' % (
                          p['gb'], (', %.1f GB in RAM' % ws) if ws is not None else '', (p.get('what') or '')[-80:]),
                          'psutil (private bytes, not the working set)', 0, why))
    return items


# --------------------------------------------------------------------------------------------------------------- ship
# SHIP-BACK (engine 11-24 5:3x AM local): the section was retired at 4:0x AM on the premise that the box autopilot
# it read had retired; it had not - autoship_step is a live laptop job (state written 04:53 local), and a real
# candidate (the trunk, 24/0 fresh) entered it an hour later. Back, with queued_restart judged.
def read_ship():
    out = {'state': {}, 'box': {}, 'changes': {}, 'errors': []}
    for key, path in (('state', AUTOSHIP_STATE), ('box', AUTOSHIP_BOX)):
        try:
            out[key] = _json(path) or {}
        except Exception as e:                                   # noqa: BLE001
            out['errors'].append((path, str(e)))
    try:                                                         # the newest stage change per tag, from the pass log
        with open(AUTOSHIP_RUNS, encoding='utf-8', errors='replace') as f:
            for ln in f:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                if d.get('stage_before') != d.get('stage_after') and d.get('tag'):
                    out['changes'][d['tag']] = d.get('at')
    except OSError as e:
        out['errors'].append((AUTOSHIP_RUNS, str(e)))
    return out


def judge_ship(r, now=None):
    now = now or time.time()
    items = [unreadable('ship', src, e) for src, e in r.get('errors') or []]
    for key, rec in (r.get('state') or {}).items():
        if not isinstance(rec, dict):
            continue
        stage = str(rec.get('stage'))
        if stage in SHIP_TERMINAL:
            continue
        if stage == 'queued_restart':
            # SHIP-BACK (engine 11-24, measured): NEAR3mSWPW sat at queued_restart 2 days waiting for the bot's load
            # report, and this section skipped the stage, so nothing said so. A wait past SHIP_QUEUED_STALL_S is AMBER.
            box = (r.get('box') or {}).get(key) or {}
            tag = box.get('tag') or key.split('|')[0]
            since = rec.get('queued') or r.get('changes', {}).get(tag)   # the date it was queued, else its last stage change
            age = (now - _iso(since, now)) if since else None
            state, why = (AMBER, 'waits the bot\'s load report for %s (the bot loads a sweep at a restart)' % fmt_age(age)) \
                if (age is not None and age > SHIP_QUEUED_STALL_S) else \
                (AMBER, 'its queued stamp is %s in the future: clock skew or a bad stamp' % fmt_age(-age)) \
                if (age is not None and age < 0) else (OK, '')   # AUDIT-FIX F17 (this row): a future stamp is never the fresh OK judge_lead already refuses it
            items.append(item('ship', tag, state, 'queued_restart (the bot owns it)', 'autoship_state.json', age, why,
                              owner='bot'))
            continue
        box = (r.get('box') or {}).get(key) or {}
        tag = box.get('tag') or key.split('|')[0]
        since = r.get('changes', {}).get(tag)
        age = (now - _iso(since, now)) if since else None
        fan = box.get('fan') or {}
        progress = fan.get('why') or fan.get('verdict') or ''
        state, why = OK, ''
        if box.get('state') == 'error':
            state, why = RED, 'the check ended in error: %s' % json.dumps(fan)[:120]
        elif stage == 'leader':
            # SHIP-LEADER (engine 11-21, measured): DOGE1mT_C parked at 'leader' at 02:18Z on 'evidence number missing from
            # the read commit' and the harness read it 'ok leader (box keep)'. A row at leader waits for the lead to act.
            state, why = AMBER, 'parked for the lead: %s' % str(rec.get('why') or 'no reason saved')[:160]
        elif stage == 'asked':
            progress = 'asked the bot in DM %s' % rec.get('dm')
            if age is not None and age > SHIP_ASK_STALL_S:
                state, why = AMBER, 'the bot has not answered the ship ask (DM %s) for %s' % (rec.get('dm'), fmt_age(age))
            elif age is not None and age < 0:                      # AUDIT-FIX F17 (this row): the same future-stamp class
                state, why = AMBER, 'the ask stamp is %s in the future: clock skew or a bad stamp' % fmt_age(-age)
        elif age is not None and age < 0:                          # AUDIT-FIX F17 (this row): a stage stamp in the future is skew, never the stage's fresh OK
            state, why = AMBER, 'its stage stamp is %s in the future: clock skew or a bad stamp' % fmt_age(-age)
        elif age is not None and age > SHIP_STALL_S:
            state, why = AMBER, 'in %s for %s' % (stage, fmt_age(age))
        items.append(item('ship', tag, state, '%s (box %s) %s' % (stage, box.get('state') or '-', progress[:110]),
                          'autoship_state.json + autoship_box.json', age, why))
    return items


# --------------------------------------------------------------------------------------------------------------- lead
# LEAD (engine 11-21, SuperLeader parts 5 and 7): the two numbers the lead is judged by, read on every wake so neither can
# rot unread (the 11-16 scorecard log stopped 11-17 and read 0 for four days). Corrections come from engine's own
# transcripts (lead_scorecard.corrections_from_transcripts); the gain is hours since the newest ship in the ship log.
SHIP_LOG = os.path.join(LIVE, 'studies', 'out', 'ship_log.jsonl')
SHIP_LIMIT_S = 36 * 3600            # live_panels' ship_log limit and rsi_meter's STALL_H
CPU_LEDGER = os.path.join(HOME, 'B4L', 'gate', 'cpu_off_refusals.jsonl')   # cpu_off.note (CLOSED-LANES)


LANE_QUIET_S = 6 * 3600     # LANE-QUIET: a lane with no refusal for this long is fixed or idle, not closed


def read_refusals(path=CPU_LEDGER, now=None, window_s=86400, last=None):
    """{(prog, script, flags): count} of the CPU switch's refusals in the window; {} when there is no ledger yet.
    `last` (a dict), when given, gets each key's newest refusal time (LANE-QUIET)."""
    now = now or time.time()
    out = {}
    try:
        lines = open(path, encoding='utf-8', errors='replace').read().splitlines()
    except OSError:
        return out
    for ln in lines[-20000:]:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        at = _ship_epoch(r.get('at'))
        if at is None or now - at > window_s:
            continue
        k = (str(r.get('prog')), str(r.get('script') or ''), ' '.join(r.get('card_refuses') or []))
        out[k] = out.get(k, 0) + 1
        if last is not None:
            last[k] = max(last.get(k, 0), at)
    return out


LAYERS_OFF_FILE = os.path.join(os.path.expanduser('~'), 'engine_loop', 'loop2', 'LAYERS_OFF.json')   # loop_v2.LAYERS_OFF


def layers_held(path=None):
    """HELD-LANE (engine 12-01): the reason layers are held (LAYERS_OFF.json's 'why'), or '' when they run"""
    try:
        with open(path or LAYERS_OFF_FILE, encoding='utf-8') as f:
            d = json.load(f)
    except FileNotFoundError:
        return ''
    except OSError:                                                    # AUDIT-FIX F21 (t_26120816220273047e): present but unreadable is still present - the hold stands
        return 'held'
    except ValueError:
        return 'held'
    return str((d or {}).get('why') or 'held') if isinstance(d, dict) else 'held'


def judge_refusals(ref, last=None, now=None, held=None):
    """CLOSED-LANES: a refused program with no other lane is AMBER and names itself; a multistart_survival run the card
    serves (no flag it refuses) is only the card's backlog. LANE-QUIET (engine 11-23 03:4xZ, measured): 'loop_v2
    build_values rs902623m7_5e707d' read AMBER 'a CLOSED LANE ... port it' at 03:40Z from 16 refusals in 24 h, though
    LAYER-CODE-VALUES had opened that lane at 17:5xZ and the newest refusal was 17:54Z - 10 h quiet. A lane whose newest
    refusal is LANE_QUIET_S old is INFO with that time: a lane still closed refuses at every tick."""
    items = []
    now = now or time.time()
    for k, n in sorted(ref.items(), key=lambda kv: -kv[1]):
        prog, script, flags = k
        backlog = prog == 'fleet_offload_local' and script == 'multistart_survival.py' and not flags
        name = prog + (' ' + script if script else '') + (' ' + flags if flags else '')
        quiet = last is not None and k in last and now - last[k] >= LANE_QUIET_S
        # HELD-LANE (engine 12-01 ~2:4x PM local, measured): 'layer_screen' read AMBER 'a CLOSED LANE ... port it' from 31
        # refusals (30 at 01Z, 1 at 19:33Z) while LAYERS_OFF.json holds the layers (the admin 11-26) - a refusal there is the
        # hold working, not a lane to port. INFO while the layers are held; AMBER again the day they run
        if held and prog.startswith('layer'):
            items.append(item('lead', 'cpu-off: ' + name, INFO, '%d refusals in 24 h' % n, 'cpu_off_refusals.jsonl', 0,
                              'layers are held (LAYERS_OFF): the refusal is the hold, not a closed lane'))
            continue
        if quiet:
            items.append(item('lead', 'cpu-off: ' + name, INFO,
                              '%d refusals in 24 h, none for %.0f h' % (n, (now - last[k]) / 3600.0),
                              'cpu_off_refusals.jsonl', 0, 'quiet: fixed or idle, not a closed lane'))
            continue
        items.append(item('lead', 'cpu-off: ' + name, INFO if backlog else AMBER,
                          '%d refusals in 24 h' % n, 'cpu_off_refusals.jsonl', 0,
                          '' if backlog else 'a CLOSED LANE: the CPU switch refuses it and no GPU lane runs it - port it'))
    return items


def read_lead(now=None, transcripts=None, ship_log=SHIP_LOG):
    now = now or time.time()
    sys.path.insert(0, TOOLS)
    import lead_scorecard as LS
    today = time.strftime('%Y-%m-%d', time.gmtime(now))
    yday = time.strftime('%Y-%m-%d', time.gmtime(now - 86400))
    corr = LS.corrections_from_transcripts(LS.TRANSCRIPTS if transcripts is None else transcripts, since_day=yday)   # AUDIT-FIX F14 (this row): an explicit [] reads none, not the defaults
    last = None                                  # (epoch, text) of the newest ship; ship_log writes 'ts' as 2026-11-15T18:11Z
    rlast = {}                                   # LANE-QUIET: each lane's newest refusal
    refs = read_refusals(now=now, last=rlast)
    try:
        with open(ship_log, encoding='utf-8', errors='replace') as f:
            for ln in f:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                at = _ship_epoch(d.get('ts') or d.get('at'))
                if at is not None and (last is None or at > last[0]):
                    last = (at, str(d.get('ts') or d.get('at')))
    except OSError as e:
        return {'corr': corr, 'today': today, 'yday': yday, 'last_ship': None, 'ship_err': str(e), 'refusals': refs, 'refusals_last': rlast}   # AUDIT-FIX F5 (this row): the unreadable branch names the same keys as the success return
    return {'corr': corr, 'today': today, 'yday': yday, 'last_ship': last, 'refusals': refs, 'refusals_last': rlast}


def _ship_epoch(s):
    """a ship log time (with or without seconds) as UTC epoch; None when unreadable - never 'now', which would read as fresh"""
    import calendar
    for fmt in ('%Y-%m-%dT%H:%M:%SZ', '%Y-%m-%dT%H:%MZ', '%Y-%m-%dT%H:%M:%S'):
        try:
            return calendar.timegm(time.strptime(str(s)[:20].rstrip(), fmt))
        except (TypeError, ValueError):
            continue
    return None


def judge_lead(r, now=None):
    now = now or time.time()
    t, y = r['corr'].get(r['today'], {}), r['corr'].get(r['yday'], {})
    nt, ny = sum(t.values()), sum(y.values())
    top = ', '.join('%s %d' % (k, v) for k, v in sorted(t.items(), key=lambda kv: -kv[1])[:3]) or 'none'
    state = OK if nt < ny or nt == 0 else AMBER
    items = [item('lead', 'admin corrections', state, 'today %d, yesterday %d (%s)' % (nt, ny, top),
                  "engine's transcripts", 0, '' if state == OK else 'not falling: the scorecard class at the top is the next fix')]
    if r.get('ship_err'):
        items.append(unreadable('lead', 'ship_log.jsonl', r['ship_err']))
    else:
        last = r.get('last_ship')
        age = (now - last[0]) if last else None
        if age is None:
            st, why = RED, 'no ship in the log (limit 36 h): find the stalled gate'
        elif age < 0:                                            # finding 5: a stamp in the future is skew, never OK
            st, why = AMBER, 'the newest ship time is %s in the future: clock skew or a bad stamp' % fmt_age(-age)
        elif age > SHIP_LIMIT_S:
            st, why = AMBER, 'no ship in %s (limit 36 h): find the stalled gate' % fmt_age(age)
        else:
            st, why = OK, ''
        items.append(item('lead', 'last ship', st, (last[1] if last else 'none') + ' (a better strategy live on the bot)',
                          'ship_log.jsonl', age, why))
    return items + judge_refusals(r.get('refusals') or {}, r.get('refusals_last'), now, held=layers_held())


# ---------------------------------------------------------------------------------------------------------------- bot
# BOT-LOGIN (engine 11-21, measured): the bot agent's Claude login expired at 02:53Z ('Login reached its time limit ·
# Please run /login'); it read 'deaf' on the hub for 14 h, the DOGE ship ask sat unread, and a session restart at 16:2xZ
# could not help (its first prompt met 'Not logged in'). The bot's newest session file is read over ssh (read only, the
# tail of one file) and judged by the same login_state as the laptop's Claude seats.
BOT_HOST = 'b4l-vultr'
BOT_PROJECT = '~/.claude/projects/-home-bull4life-bot'


def read_bot(run=subprocess.run):
    cmd = 'f=$(ls -t %s/*.jsonl 2>/dev/null | head -1); [ -n "$f" ] && tail -c 24000 "$f"' % BOT_PROJECT
    p = run(['ssh', '-o', 'ConnectTimeout=10', '-o', 'BatchMode=yes', BOT_HOST, cmd], capture_output=True, text=True,
            timeout=25)
    if p.returncode != 0 and not p.stdout:
        return {'error': (p.stderr or 'ssh exit %d' % p.returncode).strip()[:160]}
    return {'lines': p.stdout.splitlines()[1:]}       # the first line may be cut mid-way by tail -c


def judge_bot(r):
    if r.get('error'):
        return [unreadable('bot', 'the bot session file over ssh', r['error'])]
    v, why = login_state(r.get('lines') or [])
    if v == 'logged_out':
        return [item('bot', 'bot login', RED, 'NOT LOGGED IN: %s' % why[:120], 'bot session file (ssh)', 0,
                     "the bot agent cannot take a turn; the admin's /login in its pane on the box (tmux window 1)")]
    if v == 'quota':
        return [item('bot', 'bot login', AMBER, 'quota: %s' % why[:120], 'bot session file (ssh)', 0, 'out of quota')]
    return [item('bot', 'bot login', OK if v == 'ok' else INFO, v, 'bot session file (ssh)', 0, '')]


# HARNESS-VITALS (engine 11-24 07:3xZ, the admin 2:3x AM local, on the app's harness panel: "the entire info is wrong"):
# the panel read '0 red, 0 amber of 155 items - nothing is red' while engine's own vitals held three RED meters
# (stage2_days 22.9, stale_candles 24, hlev_swap 128.6 h): the harness never read vitals. The newest recorded vitals
# reading (tools/vitals.py --record, hourly, ~/B4L/agents/engine/vitals.jsonl) is one more section, one item per meter,
# its state as vitals judged it and its age the reading's own. A reading over VITALS_STALE_S old is itself AMBER.
VITALS_STALE_S = 3 * 3600
VITALS_STATE = {'RED': RED, 'AMBER': AMBER, 'GREEN': OK, 'BLIND': AMBER}


def read_vitals():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import vitals as V
    out = {'reading': V.last_reading(), 'history': [], 'plain': {}}
    try:
        with open(V.HISTORY, encoding='utf-8') as f:
            out['history'] = [json.loads(ln) for ln in f.read().splitlines()[-200:] if ln.strip()]
    except (OSError, ValueError):
        pass
    try:
        import work_tree
        out['plain'] = dict(work_tree.METER_PLAIN)
    except Exception:                                            # noqa: BLE001 - no plain names is no failure
        pass
    return out


TREND_HOURS = 24


def hourly_trend(history, name, now):
    """SYSTEM-TAB (pure): the meter's value in each of the last TREND_HOURS whole hours, oldest first - the newest
    reading inside that hour, None where no reading fell in it or the value is no number"""
    slots = [None] * TREND_HOURS
    top = int(now // 3600)                                       # the current hour is the last slot
    for rd in history or []:
        at = _iso(rd.get('at'), None)
        if at is None:
            continue
        k = TREND_HOURS - 1 - (top - int(at // 3600))
        if not 0 <= k < TREND_HOURS:
            continue
        for m in rd.get('meters') or []:
            if m.get('name') == name:
                v = m.get('value')
                slots[k] = v if isinstance(v, (int, float)) and not isinstance(v, bool) and v == v and abs(v) != float('inf') else None   # finding 6: NaN is no number; AUDIT-FIX F18 (this row): inf is no number either
    return slots


def judge_vitals(r, now=None):
    now = now or time.time()
    rd = r.get('reading')
    if not rd:
        return [item('vitals', 'vitals reading', AMBER, 'no reading on record', 'vitals.jsonl', why='the job vitals writes it')]
    at = _iso(rd.get('at'), None)
    age = (now - at) if at else None
    out = []
    if age is None or age > VITALS_STALE_S:
        out.append(item('vitals', 'vitals reading', AMBER, 'the newest reading is %s old' % fmt_age(age), 'vitals.jsonl',
                        age, 'the hourly job vitals may be down'))
    for m in rd.get('meters') or []:
        st = VITALS_STATE.get(str(m.get('state')), INFO)
        name = str(m.get('name'))
        out.append(item('vitals', name, st, str(m.get('value'))[:40], 'vitals.jsonl', age,
                        str(m.get('why') or '')[:200] if st in (RED, AMBER) else '',
                        plain=(r.get('plain') or {}).get(name), bar=m.get('target') or None,
                        trend=hourly_trend(r.get('history'), name, now) if r.get('history') else None))
    return out


# ------------------------------------------------------------------------------------------------------------- report
SECTIONS = {
    'lead': (read_lead, judge_lead),
    'vitals': (read_vitals, judge_vitals),
    'bot': (read_bot, judge_bot),
    'agents': (read_agents, judge_agents),
    'jobs': (read_jobs, judge_jobs),
    'card': (read_card, judge_card),
    'ram': (read_ram, judge_ram),
    'ship': (read_ship, judge_ship),
}


def _section(name):
    read, judge = SECTIONS[name]
    try:
        return judge(read())
    except Exception as e:                                       # noqa: BLE001 - a section's fault is its own line
        return [unreadable(name, '%s section' % name, '%s: %s' % (type(e).__name__, e))]


def status(sections=None):
    """HARNESS-FAST (engine 11-21 03:1xZ, measured): the sections were read one after another - card 8.4 s, ram 2.5 s,
    agents 1.1 s, ship 0.6 s = 12.6 s on a quiet laptop, and 20.9 / 31.3 s in the app under site's build. They read
    different sources and write nothing, so they are read side by side and the wall time is the slowest section; inside
    the card section the queue scan and the kernel check run during its 5 s sample. The items keep the section order."""
    t0 = time.time()
    names = list(sections) if sections is not None else list(SECTIONS)              # finding 9: an empty list is "nothing", not "everything"
    with ThreadPoolExecutor(max_workers=max(1, len(names))) as ex:
        parts = list(ex.map(_section, names))
    items = with_owner([i for part in parts for i in part])
    return {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'took_s': round(time.time() - t0, 1), 'items': items}


def render(rep):
    def _s(v):                          # finding 10: a missing/None/non-string value renders as a word, never a traceback
        return '' if v is None else str(v)
    items = rep['items']
    reds = [i for i in items if i['state'] == RED]
    ambers = [i for i in items if i['state'] == AMBER]
    out = ['HARNESS %s  %d RED, %d AMBER  (read in %.1f s)' % (rep['at'], len(reds), len(ambers), rep['took_s'])]
    if reds or ambers:
        out.append('')
        for i in sorted(reds + ambers, key=lambda x: (RANK[x['state']], x['section'])):
            out.append('  %-5s %-6s %-22s %s' % (i['state'].upper(), i['section'], _s(i.get('name'))[:22], _s(i.get('value'))[:90]))
            out.append('        why: %s | source: %s, %s old' % (_s(i.get('why'))[:120], os.path.basename(str(i['source'])), fmt_age(i['age_s'])))
    for sec in SECTIONS:
        rows = [i for i in items if i['section'] == sec]
        if not rows:
            continue
        out += ['', sec.upper()]
        for i in sorted(rows, key=lambda x: (RANK[x['state']], _s(x.get('name')))):
            out.append('  %-5s %-24s %s' % (i['state'], _s(i.get('name'))[:24], _s(i.get('value'))[:100]))
    return '\n'.join(out)


# ----------------------------------------------------------------------------------------------------------- selftest
def selftest():
    ok = []
    now = 1795230000.0

    def t(cond, what):
        ok.append(bool(cond))
        print('%s %s' % ('PASS' if cond else 'FAIL', what))

    def find(items, section, name):
        return next((i for i in items if i['section'] == section and i['name'] == name), None)

    # HARNESS-VITALS: each meter of the newest vitals reading is an item in its own state; an old reading is AMBER itself
    rd = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 600)), 'meters': [
        {'name': 'stage2_days', 'state': 'RED', 'value': 22.9, 'why': '2,476 arms wait'},
        {'name': 'gpu_duty', 'state': 'GREEN', 'value': 46.4, 'why': 'ok'},
        {'name': 'weekly_yield', 'state': 'AMBER', 'value': 0.3, 'why': 'layers 0 of 73'}]}
    vi = judge_vitals({'reading': rd}, now)
    old = judge_vitals({'reading': dict(rd, at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 5 * 3600)))}, now)
    t(find(vi, 'vitals', 'stage2_days')['state'] == RED and find(vi, 'vitals', 'gpu_duty')['state'] == OK
      and find(vi, 'vitals', 'weekly_yield')['state'] == AMBER and find(vi, 'vitals', 'vitals reading') is None
      and find(old, 'vitals', 'vitals reading')['state'] == AMBER
      and judge_vitals({'reading': None}, now)[0]['state'] == AMBER,
      'HARNESS-VITALS: a RED vitals meter is a RED harness item (the panel read "nothing is red" with 3 RED meters); '
      'an old or missing reading is AMBER')

    # SYSTEM-TAB contract: plain, bar and a 24-slot hourly trend on vitals items; an owner on every item
    hist = [{'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - h * 3600)),
             'meters': [{'name': 'stage2_days', 'value': 20.0 + h}]} for h in (30, 5, 2, 0)]
    hist.append({'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 2 * 3600 + 60)),
                 'meters': [{'name': 'stage2_days', 'value': None}]})
    tr = hourly_trend(hist, 'stage2_days', now)
    rd['meters'][0]['target'] = '<= 7 days'
    vc = judge_vitals({'reading': rd, 'history': hist, 'plain': {'stage2_days': 'Days of GPU tests waiting'}}, now)
    s2 = find(vc, 'vitals', 'stage2_days')
    t(len(tr) == 24 and tr[-1] == 20.0 and tr[-6] == 25.0 and tr[-3] is None and tr.count(None) == 22
      and s2['plain'] == 'Days of GPU tests waiting' and s2['bar'] == '<= 7 days' and s2['trend'] == tr
      and 'plain' not in find(vc, 'vitals', 'gpu_duty') and 'bar' not in find(vc, 'vitals', 'gpu_duty'),
      'SYSTEM-TAB: a vitals item carries its plain name, its bar and 24 hourly values oldest first '
      '(30 h ago is out, a later None in the same hour wins, an unknown field is left out)')
    ow = with_owner([item('vitals', 'stage2_days', RED, '1', 's'), item('agents', 'deneb', OK, '1', 's'),
                     item('agents', 'card supply', OK, '1', 's'), item('jobs', 'site_land', RED, '1', 's', owner='site'),
                     item('jobs', 'x', OK, '1', 's')])
    t([i.get('owner') for i in ow] == ['engine', 'deneb', None, 'site', None],
      'SYSTEM-TAB: owner = its own (a job\'s), the agent for an agent item, else its section\'s; none is guessed')

    # AUTH-PAT-401: a duration of 401 seconds is no auth error; a real 401 status still is
    t(not OTHER_AUTH_PAT.search('2026-11-22 10:16:27,737 INFO [local-x] agent.tool_executor: tool terminal completed (401.32s, 1036 chars)')
      and all(OTHER_AUTH_PAT.search(s) for s in ('HTTP 401 from /v1/chat', 'Error code: 401 - {"error"', '401 Unauthorized',
                                                   'status=401', 'usage limit reached (resets 12:00)')),
      'AUTH-PAT-401: "401.32s" is a duration, not an auth error; HTTP 401, Error code: 401 and 401 Unauthorized still are')

    # LEAD (engine 11-21): corrections from the transcripts, and the hours since the newest ship
    import collections as _c
    day = time.strftime('%Y-%m-%d', time.gmtime(now))
    yd = time.strftime('%Y-%m-%d', time.gmtime(now - 86400))
    lr = {'corr': {day: _c.Counter({'idle': 3}), yd: _c.Counter({'idle': 9})}, 'today': day, 'yday': yd,
          'last_ship': (now - 5 * 86400, '2026-11-15T18:11Z')}
    li = judge_lead(lr, now)
    t(find(li, 'lead', 'admin corrections')['state'] == OK, 'lead: corrections falling (3 < 9) read ok')
    lr2 = dict(lr, corr={day: _c.Counter({'idle': 9}), yd: _c.Counter({'idle': 3})})
    t(find(judge_lead(lr2, now), 'lead', 'admin corrections')['state'] == AMBER, 'lead: corrections rising read amber')
    t(find(li, 'lead', 'last ship')['state'] == AMBER and 'no ship in' in find(li, 'lead', 'last ship')['why'],
      'lead: a ship 5 days old reads amber with its age')
    t(_ship_epoch('2026-11-15T18:11Z') == _ship_epoch('2026-11-15T18:11:00Z') is not None,
      'lead: a ship time without seconds parses like one with them')
    t(_ship_epoch('soon') is None and find(judge_lead(dict(lr, last_ship=None), now), 'lead', 'last ship')['state'] == RED,
      'lead: an unreadable ship time is RED, never fresh')
    # CLOSED-LANES: today's two stalls as the ledger records them, and the card's backlog that is not one
    import tempfile as _tf
    led = os.path.join(_tf.mkdtemp(prefix='hz_'), 'refusals.jsonl')
    at = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 600))
    old = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 3 * 86400))
    with open(led, 'w', encoding='utf-8') as f:
        for r in ([{'at': at, 'prog': 'sweep_round', 'script': '', 'card_refuses': []}] * 3
                  + [{'at': at, 'prog': 'fleet_offload_local', 'script': 'multistart_survival.py',
                      'card_refuses': ['--pf-net', '--replay-out']}]
                  + [{'at': at, 'prog': 'fleet_offload_local', 'script': 'multistart_survival.py', 'card_refuses': []}] * 5
                  + [{'at': old, 'prog': 'quick_triage', 'script': '', 'card_refuses': []}]):
            f.write(json.dumps(r) + '\n')
        f.write('not json\n')
    rf = judge_refusals(read_refusals(led, now=now))
    t(find(rf, 'lead', 'cpu-off: sweep_round')['state'] == AMBER and 'CLOSED LANE' in find(rf, 'lead', 'cpu-off: sweep_round')['why'],
      'lead: a program the switch refuses with no other lane is a CLOSED LANE (sweep_round, 11-20..21)')
    t(find(rf, 'lead', 'cpu-off: fleet_offload_local multistart_survival.py --pf-net --replay-out')['state'] == AMBER,
      'lead: the weekly replays (flags the card refuses) are a CLOSED LANE')
    t(find(rf, 'lead', 'cpu-off: fleet_offload_local multistart_survival.py')['state'] == INFO,
      'lead: a run the card serves is its backlog, not a closed lane')
    t(find(rf, 'lead', 'cpu-off: quick_triage') is None and read_refusals(os.path.join(led + '.gone')) == {},
      'lead: refusals older than 24 h and a missing ledger add nothing')
    quiet_at = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - 10 * 3600))
    with open(led, 'a', encoding='utf-8') as f:
        for _ in range(16):
            f.write(json.dumps({'at': quiet_at, 'prog': 'loop_v2 build_values rs902623m7_5e707d', 'script': '',
                                'card_refuses': []}) + '\n')
    lq = {}
    rq = judge_refusals(read_refusals(led, now=now, last=lq), lq, now)
    bv = find(rq, 'lead', 'cpu-off: loop_v2 build_values rs902623m7_5e707d')
    t(bv['state'] == INFO and 'none for 10 h' in bv['value'] and find(rq, 'lead', 'cpu-off: sweep_round')['state'] == AMBER,
      'LANE-QUIET: 16 refusals 10 h ago and none since is INFO (fixed or idle); a lane refused 10 min ago stays a CLOSED LANE')
    # BOT-LOGIN: the bot's session file as it read 02:53Z..17:3xZ, a healthy one, and an ssh that fails
    class _P:
        def __init__(self, out, rc=0, err=''):
            self.stdout, self.returncode, self.stderr = out, rc, err
    cut = '{"type":"assistant","message":{"content":"x"}}\n'
    dead = cut + '{"type":"assistant","message":{"content":"done"}}\n' + \
        '{"type":"assistant","isApiErrorMessage":true,"message":{"content":"Login reached its time limit · Please run /login"}}\n'
    b = judge_bot(read_bot(run=lambda *a, **k: _P(dead)))
    t(b[0]['state'] == RED and 'NOT LOGGED IN' in b[0]['value'], 'bot: an expired login reads RED with the admin\'s fix')
    t(judge_bot(read_bot(run=lambda *a, **k: _P(cut + '{"type":"assistant","message":{"content":"ok"}}\n')))[0]['state'] == OK,
      'bot: a normal answer reads ok')
    t(judge_bot(read_bot(run=lambda *a, **k: _P('', 255, 'ssh: connect timed out')))[0]['state'] != OK,
      'bot: an ssh that fails is unreadable, never ok')

    # tonight's faults, as their readings looked
    a = {'rows': [{'name': 'engine_helper2', 'harness': 'claude', 'running': True, 'health': 'awake', 'log_age_s': 30},
                  {'name': 'engine_helper', 'harness': 'claude', 'running': True, 'health': 'awake', 'log_age_s': 40},
                  {'name': 'nous1', 'harness': 'hermes', 'running': False, 'health': 'down', 'log_age_s': 9000}],
         'modes': {'nous1': {'mode': 'paused', 'by': 'engine', 'at': '2026-11-20T16:00:13Z', 'why': "the admin's word"}},
         'tails': {'engine_helper2': ['{"type":"user","message":{"content":"wake"}}',
                                      '{"type":"assistant","isApiErrorMessage":true,"message":{"content":[{"type":"text","text":"Login reached its time limit \\u00b7 Please run /login"}]}}'],
                   'engine_helper': ['{"type":"assistant","message":{"content":[{"type":"text","text":"Please run /login"}]}}',
                                     '{"type":"user","message":{"content":"/login"}}',
                                     '{"type":"assistant","message":{"content":[{"type":"text","text":"Done: READY"}]}}']},
         'tail_src': {'engine_helper2': 'x.jsonl', 'engine_helper': 'y.jsonl'}, 'errors': []}
    a['rows'] += [{'name': 'atlas', 'harness': 'hermes', 'running': False, 'health': 'stopped', 'log_age_s': 5000},
                  {'name': 'polaris', 'harness': 'opencode', 'running': False, 'health': 'stopped', 'log_age_s': 66},
                  {'name': 'rigel', 'harness': 'hermes', 'running': False, 'health': 'dormant', 'log_age_s': 90000},
                  {'name': 'bot', 'harness': 'server', 'running': None, 'health': 'far', 'log_age_s': None}]
    a['claims'] = {'atlas': 3}
    ag = judge_agents(a, now)
    t(find(ag, 'agents', 'atlas')['state'] == AMBER and '3 claimed' in find(ag, 'agents', 'atlas')['why'],
      'a stopped seat that holds 3 claimed rows is AMBER (the rows wait on nobody)')
    t(find(ag, 'agents', 'rigel')['state'] == INFO, 'a dormant seat holding nothing is INFO, not a fault')
    t(find(ag, 'agents', 'polaris')['state'] == OK and 'own record wins' in find(ag, 'agents', 'polaris')['why'],
      "a seat the roster calls stopped but whose own log moved 66 s ago is OK (its own record wins)")
    t(find(ag, 'agents', 'bot')['state'] == INFO, "the bot's server reads 'far' from this laptop: INFO, not a fault")
    t(find(ag, 'agents', 'engine_helper2')['state'] == RED, 'a seat whose newest turn ended on "Please run /login" is RED (logged out)')
    t(find(ag, 'agents', 'engine_helper')['state'] == OK, 'a seat that logged in again since is OK (the newest line wins)')
    t(find(ag, 'agents', 'nous1')['state'] == INFO and 'paused' in find(ag, 'agents', 'nous1')['value'],
      "a seat paused by the admin's word is shown as paused, not as down")
    # OC-LIMIT, polaris's own log 11-21 03:34-03:36Z: the quota failure, then minutes of idle polls after it
    oc = ['timestamp=2026-11-21T03:34:27.976Z level=ERROR run=ddc1c812 message="Failed to drain Session" cause="AI.Error: '
          'OpenCode Go usage limit reached (monthly, resets in 2d 11h). To keep going now, turn on Extra Usage"'] + [
          'timestamp=2026-11-21T03:3%d:27.995Z level=INFO run=ddc1c812 message="Sent HTTP response" role=server '
          'http.method=GET http.url=/api/event http.status=200' % k for k in range(5)] * 3
    lim = judge_agents({'rows': [{'name': 'polaris', 'harness': 'opencode', 'running': True, 'health': 'awake',
                                  'log_age_s': 60}], 'modes': {}, 'tails': {'polaris': oc}, 'tail_src': {}, 'errors': []}, now)
    t(find(lim, 'agents', 'polaris')['state'] == RED and 'out of quota' in find(lim, 'agents', 'polaris')['why'],
      'an OpenCode seat whose turns fail on its usage limit is RED (out of quota), even with idle polls after it')

    # CARD-SUPPLY, as 11-21 01:57-02:05Z read: both phones awake, 5 of 5 seats waiting, round 19 in its grill, 0 cards
    ph = [{'name': 'phone_honor', 'harness': 'phone', 'running': True, 'health': 'awake', 'log_age_s': 29,
           'route': 'hub presence (29 s ago)', 'last': '5 of 5 seat(s) waiting for a card | 86%+ 22.0C'},
          {'name': 'phone_s23', 'harness': 'phone', 'running': True, 'health': 'awake', 'log_age_s': 17,
           'route': 'hub presence (17 s ago)', 'last': '5 of 5 seat(s) waiting for a card | streaming'}]
    dry = dict(a, rows=ph, claims={}, supply={'open': 0, 'newest_phone': now - 480}, round={'round': 19, 'state': 'grill'})
    sup = find(judge_agents(dry, now), 'agents', 'card supply')
    t(sup and sup['state'] == AMBER and 'out of cards' in sup['why'] and 'round 19 grill' in sup['why'],
      'both phones awake with 10 seats waiting and 0 cards they take open is AMBER (out of cards), naming the round')
    t('5 of 5 seat(s) waiting' in find(judge_agents(dry, now), 'agents', 'phone_s23')['value'],
      "a phone's line shows its own seats-waiting count, not only 'awake'")
    deaf = find(judge_agents(dict(dry, supply={'open': 92, 'newest_phone': now - 1800}), now), 'agents', 'card supply')
    t(deaf['state'] == AMBER and 'not pulling' in deaf['why'], '92 cards open and no phone claim for 30 min is AMBER (not pulling)')
    fed = find(judge_agents(dict(dry, supply={'open': 92, 'newest_phone': now - 20}, round={'round': 20, 'state': 'open'}), now),
               'agents', 'card supply')
    t(fed['state'] == OK and '92 card(s)' in fed['value'], 'cards open and a phone claim 20 s ago is OK')
    busy = [dict(x, last='5 of 5 seat(s) answering [D3] RSI-CARD LZ811178 [TEXT] Build RS906170') for x in ph]
    work = find(judge_agents(dict(dry, rows=busy, supply={'open': 0, 'newest_phone': now - 5}), now), 'agents', 'card supply')
    t(work['state'] == OK and '0 of 10 phone seats waiting' in work['value'],
      'seats ANSWERING their last cards with 0 open is OK, not out of cards (the app line says answering)')

    ram = {'free_gb': 2.0, 'total_gb': 31.7, 'swap_gb': 3.3,
           'top': [{'gb': 14.4, 'pid': 16508, 'name': 'python.exe', 'what': 'python -u engine_helper2/tmp/k8/warm_k8.py'},
                   {'gb': 1.8, 'pid': 34508, 'name': 'python.exe', 'what': 'gpu_score_arm.py serve-run --run 96795211473'}],
           'errors': []}
    rm = judge_ram(ram)
    t(find(rm, "ram", "free")["state"] == RED, "2.0 GB free is RED: the 11-19 freeze shape (RAM-FLOOR-3b, codex 51225d08)")
    t(find(rm, 'ram', 'pid 16508 python.exe')['state'] == RED and 'warm_k8' in find(rm, 'ram', 'pid 16508 python.exe')['value'],
      'the 14.4 GB compile is RED and named by its command line')

    from io import StringIO
    from types import SimpleNamespace
    from unittest.mock import patch

    # Keep the sampler offline while exercising its fixed-length CSV read.
    with (patch.dict(sys.modules, psutil=SimpleNamespace(process_iter=lambda _: [])),
          patch.object(subprocess, 'Popen') as popen,
          patch(__name__ + '._card_side')):
        popen.return_value.stdout = StringIO(
            '0, 52, 6, 900, 8151\n'
            '15, 53, [N/A], 901, 8151\n'
            '20, 54, 9, 905, 8151\n'
            '25, 55, 10, 906, 8151\n'
            '30, 56, 12, 907, 8151\n'
        )
        sampled = read_card(sample_s=1.0, run=lambda *a, **k: _P(''))
    t(sampled['samples'] == [[0.0, 52.0, 6.0, 900.0, 8151.0],
                            [15.0, 53.0, None, 901.0, 8151.0],
                            [20.0, 54.0, 9.0, 905.0, 8151.0],
                            [25.0, 55.0, 10.0, 906.0, 8151.0]]
      and not sampled['errors'], 'read_card collects four parsed samples in one second')

    card = {'samples': [[0.0, 52.0, 6.0, 900.0, 8151.0]] * 20, 'apps': [], 'queue': {'n': 93, 'head': [96795211473]},
            'serves': [{'pid': 34508, 'age_s': 1200, 'cpu_s': 0.0, 'run': '96795211473'}], 'stale': False, 'sample_s': 5, 'errors': []}
    cd = judge_card(card)
    t(find(cd, 'card', 'serve-run 96795211473')['state'] == AMBER, 'a serve-run 20 min old with 0 CPU and an idle card is AMBER (stalled)')
    P = type('P', (), {})
    shim, real, other = P(), P(), P()
    shim.pid, real.pid, other.pid = 30244, 14884, 555
    par = {30244: 32704, 14884: 30244, 555: 1}
    kept = drop_launchers([[shim, 0.0, 'x'], [real, 268.0, 'x'], [other, 1.0, 'x']], lambda p: par[p.pid])
    t([s[0].pid for s in kept] == [14884, 555], 'SERVE-SHIM: the venv launcher (a serve whose child is a serve) is dropped; '
      'the real serve and an unrelated one stay (11-23: pid 30244 was AMBER on every read)')
    busy = P()
    busy.pid = 777
    par2 = {777: 1, 14884: 777}
    kept2 = drop_launchers([[busy, 41.0, 'x'], [real, 268.0, 'x']], lambda p: par2[p.pid])
    t([s[0].pid for s in kept2] == [777, 14884], 'SHIM-CPU: a serve-run that uses CPU stays judged even when it started '
      'a serve child (the Codex verifier, 11-24: the old rule hid it)')
    t(find(cd, 'card', 'compiled kernel')['state'] == OK, 'a current kernel cache is OK')
    hot = judge_card(dict(card, samples=[[100.0, 84.0, 60.0, 4000.0, 8151.0]] * 20, serves=[], stale=True))
    # HARNESS-CARD-COST (engine 12:5xZ, measured 11-24: the card line said ~30 min, ~13 GB, waits for 14 GB; the measured
    # cold compile is 5.6 min, 2.24 GB, so the warm waits for 6 GB): the line is built from the measurement and the RAM need
    # ram_wait uses, never from the 11-20/21 estimate while a measurement exists
    meas = judge_card(dict(card, samples=[[0.0, 52.0, 6.0, 900.0, 8151.0]] * 20, serves=[], stale=True, cost=(2.24, 5.6, True)))
    mline = find(meas, 'card', 'compiled kernel')['value']
    t('~6 min' in mline and '2.2 GB' in mline and 'waits for 6 GB' in mline and '14 GB' not in mline,
      'HARNESS-CARD-COST: a measured cold compile is printed from its measurement and the RAM the warm waits for (%s)' % mline)
    est = judge_card(dict(card, samples=[[0.0, 52.0, 6.0, 900.0, 8151.0]] * 20, serves=[], stale=True, cost=(13.0, 30.0, False)))
    eline = find(est, 'card', 'compiled kernel')['value']
    t('~30 min' in eline and '13.0 GB' in eline and 'waits for 14 GB' in eline,
      'HARNESS-CARD-COST: until a measurement exists the line keeps the 11-20/21 estimate (%s)' % eline)
    t(find(hot, 'card', 'load')['state'] == RED and find(hot, 'card', 'compiled kernel')['state'] == AMBER,
      'a card at 84 C is RED; a stale kernel cache is AMBER (the next warm compiles cold)')

    ship = {'state': {'DOGE|auto: gpu-DOGE1mT_C-72be1c70': {'stage': 'fan_started'}, 'X|y': {'stage': 'shipped'}},
            'box': {'DOGE|auto: gpu-DOGE1mT_C-72be1c70': {'tag': 'DOGE1mT_C', 'state': 'running', 'fan': {'why': 'rows not all back'}}},
            'changes': {'DOGE1mT_C': '2026-11-19T08:01:00Z'}, 'errors': []}
    sp = judge_ship(ship, now)
    t(find(sp, 'ship', 'DOGE1mT_C')['state'] == AMBER and 'rows not all back' in find(sp, 'ship', 'DOGE1mT_C')['value'],
      'a candidate stuck at fan_started for a day is AMBER with its own progress line')
    t(find(sp, 'ship', 'X') is None, 'a shipped candidate is not listed')
    parked = judge_ship(dict(ship, state={'DOGE|auto: gpu-DOGE1mT_C-72be1c70': {'stage': 'leader',
        'why': 'evidence number missing from the read commit: live_med, cand_med, p, looks'}}), now)
    t(find(parked, 'ship', 'DOGE1mT_C')['state'] == AMBER and 'evidence number missing' in find(parked, 'ship', 'DOGE1mT_C')['why'],
      "a candidate parked at 'leader' is AMBER with its own reason (11-21 it read 'ok')")
    asked = judge_ship(dict(ship, state={'DOGE|auto: gpu-DOGE1mT_C-72be1c70': {'stage': 'asked', 'dm': 81835}},
                            changes={'DOGE1mT_C': '2026-11-21T02:53:00Z'}), now)
    t(find(asked, 'ship', 'DOGE1mT_C')['state'] == OK and 'DM 81835' in find(asked, 'ship', 'DOGE1mT_C')['value'],
      'a fresh ship ask to the bot is OK and names its DM')

    qk = 'NEAR|auto: gpu-NEAR3mSWPW-53cb2d43'
    qr = judge_ship(dict(ship, state={qk: {'stage': 'queued_restart', 'queued': '2026-11-22T04:54:37Z'}},
                         box={qk: {'tag': 'NEAR3mSWPW'}}, changes={'NEAR3mSWPW': '2026-11-24T09:53:10Z'}),
                    _iso('2026-11-24T10:00:00Z', now))
    t(find(qr, 'ship', 'NEAR3mSWPW')['state'] == AMBER and find(qr, 'ship', 'NEAR3mSWPW')['owner'] == 'bot',
      'SHIP-BACK: a sweep at queued_restart 2 days without the bot\'s load report is AMBER, the bot\'s (11-24 NEAR3mSWPW)')
    jobs = {'jobs': [{'name': 'autoship_step', 'every': 1800, 'limit': 1750, 'enabled': True},
                     {'name': 'gone_job', 'every': 60, 'enabled': True}],
            'status': {'autoship_step': {'last_start': '2026-11-21T00:18:24Z', 'last_result': 'ok', 'fails': 4, 'running': False},
                       'gone_job': {'last_start': '2026-11-20T10:00:00Z', 'last_result': 'rc 1', 'fails': 9}},
            'logs': {'autoship_step': __file__, 'gone_job': None}, 'errors': []}
    jb = judge_jobs(jobs, _iso('2026-11-21T00:20:00Z', now))
    t(find(jb, 'jobs', 'autoship_step')['state'] == OK and find(jb, 'jobs', 'autoship_step')['source'] == __file__,
      "a job that ran on time is OK and names its own log")
    t(find(jb, 'jobs', 'gone_job')['state'] == RED, 'a job whose last run failed is RED')

    # the healthy control: no RED, no AMBER anywhere
    calm = (judge_agents(dict(a, claims={}, rows=a['rows'] + ph, supply={'open': 92, 'newest_phone': now - 20},
                              round={'round': 20, 'state': 'open'},
                              tails={'engine_helper2': ['{"type":"assistant","message":{"content":[{"type":"text","text":"ok"}]}}']}), now)
            + judge_ram(dict(ram, free_gb=12.0, top=[dict(ram['top'][1])]))
            + judge_card(dict(card, samples=[[45.0, 58.0, 20.0, 900.0, 8151.0]] * 20, serves=[dict(card['serves'][0], cpu_s=3.0)]))
            + judge_ship(dict(ship, changes={'DOGE1mT_C': '2026-11-21T00:10:00Z'}), now))
    bad = [(i['section'], i['name'], i['state']) for i in calm if i['state'] in (RED, AMBER)]
    t(not bad, 'the healthy control raises nothing (got %s)' % bad)

    rep = {'at': 'T', 'took_s': 1.0, 'items': ag + rm + cd + sp}
    text = render(rep)
    t(text.splitlines()[0].startswith('HARNESS T  ') and text.index('RED') < text.index('AGENTS'),
      'the report puts RED and AMBER before the sections')
    t(login_state(['{"type":"assistant"}', 'Login reached its time limit'])[0] == 'logged_out', 'a bare error line counts')
    # MUTATE-PLANTS (t_261124002806c637f9, proven on t_261122195726658895): each line
    # kills exactly one mutant of tools/harness.py the forty-two original checks let live.
    t(fmt_age(119) == '119s' and fmt_age(120) == '2m', 'fmt_age flips to minutes at exactly 120 s')
    t(find(judge_ram({'free_gb': RAM_RED_GB, 'total_gb': 31.7, 'swap_gb': 0.0, 'top': [], 'errors': []}), 'ram', 'free')['state'] == RED
      and find(judge_ram({'free_gb': RAM_RED_GB + 0.1, 'total_gb': 31.7, 'swap_gb': 0.0, 'top': [], 'errors': []}), 'ram', 'free')['state'] == AMBER,
      'free RAM exactly at the RED line (2.0 GB, the 11-19 freeze shape) reads RED; just above it AMBER (RAM-FLOOR-3b)')
    t(judge_refusals({('p3', '', ''): 1}, {('p3', '', ''): now - LANE_QUIET_S}, now)[0]['state'] == INFO, 'a lane silent for exactly LANE_QUIET_S reads quiet, not closed')
    t(read_bot(run=lambda *a, **k: _P('FIRST-CUT\n{"type":"assistant","message":{"content":"ok"}}\n'))['lines'] == ['{"type":"assistant","message":{"content":"ok"}}'], "read_bot drops the tail's possibly-cut first line")
    print('harness selftest: %d of %d' % (sum(ok), len(ok)))
    return 0 if all(ok) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(prog='harness.py', description='one read of the whole system, each item with its source and age')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--section', choices=sorted(SECTIONS), action='append')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    rep = status(a.section)
    print(json.dumps(rep, indent=1) if a.json else render(rep))
    return 0


if __name__ == '__main__':
    sys.exit(main())
