#!/usr/bin/env python3
"""agent_records - the live page's agents read working / waiting / down from THEIR OWN records (LIVE-AGES step 3 AGENT-RECORDS,
row t_261119144312ed2ff8, brief engine/current/plan/live-ages-1119.md section 3).

The admin: 11-16 13:1xZ (RECORD-FIRST) "why engine helper is flying when she idle right now ? ... you still dont know who is live
and who is idle"; 11-19 06:1xZ (SELF-IDLE) "it show bot agent working and i am not sure she is"; 11-19 05:3xZ (OUTPUT-TRUTH) "maybe
you logic and tools still broken that they provide you false info". So the eight agents the goal names are judged by the one
record each writes itself - never the hub's work_status word, a lease, 'online', an app-session word or a guess.

    agent            record (its own write)                                         working        waiting                    down
    engine           newest ~/.claude-engine/projects/*/*.jsonl (its own dir; no AppData-Local-Temp scaffold)   age < 600
    site             newest ~/.claude-site/projects/*/*.jsonl (ditto)
    engine_helper    newest ~/.claude-helper/projects/C--Users-xxxxx-B4L-Lanes-shared/*.jsonl          age < 600      process up, or no      process gone and
    engine_helper2   newest ~/.claude-helper2/.../C--Users-xxxxx-B4L-agents-engine-helper2/*.jsonl                    process read and       age >= 600, or
    forge            newest ~/.dsh/sessions/--C-Users-xxxxx-B4L_DeepSeek-workspace--/*/session.v3.jsonl.zstd           age < 1800             age >= 1800 with
    atlas            agent_ctl.hermes_turn_at('atlas'): its last Hermes turn                                                                     no process read
    polaris          agent_ctl.oc_turn_at('opencode1'): its last OpenCode turn line
    bot              the hub registry row: heartbeat_age_s, stopped, last_msg_age_s, task_age_s       beat <= 120 and   beat <= 120       beat > 120, none
                                                                                                    min(msg, task) <= 900                  or stopped
    phone_honor/s23  presence seen_s + the board rows it claimed or closed                            a claim/close     seen <= 300       seen > 300
                                                                                                    <= 900 s
    each phone seat  seat i working while i < the phone's claims of the last 900 s (newest first), else waiting; down with the phone

forge's trap (measured): agent_ctl.log_age_s globs EVERY dsh workspace (superagent, B4L_Atlas) and takes the minimum, so forge read
fresh on another workspace's write; here only forge's own workspace counts.

    python -X utf8 -B tools/agent_records.py [--json]     the eight agents' states now
"""
import glob
import json
import math
import os
import sys
import time
from datetime import datetime, timezone

HOME = os.path.expanduser('~')
WORK_S = 600                     # CLI_WORK_S: a record written in the last 10 minutes is an agent at work
WAIT_S = 1800                    # with no process read, a record under 30 min is an agent still up
BEAT_S = 120                     # a box agent's hub heartbeat this fresh is its own process beating
BOT_WORK_S = 900                 # the bot at work: a message it sent or a task word it wrote in 15 min
SEEN_S = 300                     # a phone that posted its presence in 5 min is up
CLAIM_WORK_S = 900               # a phone seat at work: a card it claimed or closed in 15 min
CLAIM_SKEW_S = 60                # clock skew tolerated on a claim stamp (phone_claims keeps t <= now + this)
CLAUDE_PROJECTS = os.path.join('.claude-helper', 'projects')
# AUDIT-M28 (forge 11-21, row t_261120155926c83b6b): the two LEADS work in a Claude Code CLI of their own and were missing from this
# table, so the page fell back to the hub's word and drew engine and site - both at work, their transcripts moving every few minutes -
# as 'waiting' (read off the served LIVE_LOOP.data.js: engine rec=None, site rec=None, while engine_helper's record was 177 s old).
# Each lead's own ~/.claude-<lead>/projects holds only ITS sessions, so 'projects/*/*.jsonl' is its own record; the AppData-Local-Temp
# folders are test scaffolds (hp-cc-*, te-side-*, te-probe-*) and a write there is not a lead at work, so they are dropped below.
CLAUDE_PROJECTS_SKIP = ('C--Users-xxxxx-AppData-Local-Temp-',)
RECORDS = {
    'engine': ('claude', os.path.join('.claude-engine', 'projects', '*', '*.jsonl')),
    'site': ('claude', os.path.join('.claude-site', 'projects', '*', '*.jsonl')),
    'engine_helper': ('claude', os.path.join(CLAUDE_PROJECTS, 'C--Users-xxxxx-B4L-Lanes-shared', '*.jsonl')),
    # HELPER-LOGINS (site 11-20): this seat has its own config folder; the old path read a record nothing writes (12-07)
    'engine_helper2': ('claude', os.path.join('.claude-helper2', 'projects', 'C--Users-xxxxx-B4L-agents-engine-helper2', '*.jsonl')),
    'forge': ('dsh', os.path.join('.dsh', 'sessions', '--C-Users-xxxxx-B4L_DeepSeek-workspace--', '*', 'session.v3.jsonl.zstd')),
    'atlas': ('hermes', 'atlas'),
    'polaris': ('opencode', 'opencode1'),
    'bot': ('registry', 'bot'),
    'phone_honor': ('phone', 'phone_honor'),
    'phone_s23': ('phone', 'phone_s23'),
}
NAMES = tuple(RECORDS)
_WORDS = {'claude': 'its Claude session transcript', 'dsh': "its own dsh workspace's session",
          'hermes': 'its last Hermes turn', 'opencode': 'its last OpenCode turn'}
OLD_WORD = {'working': 'working', 'waiting': 'waiting', 'down': 'stopped'}   # world.agents[].state keeps its old words


def _epoch(v):
    if v in (None, ''):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    # AUDIT-FIX t_2612072140573c220d (L66): the old [:19] truncation dropped a fractional part AND any
    # +05:00-style offset, reading offset stamps as UTC (hours wrong); parse the stamp as written.
    s = str(v).strip()
    try:
        dt = datetime.fromisoformat(s[:-1] + '+00:00' if s.endswith('Z') else s)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.timestamp()


def _num(v):
    """v as a finite float, or None when v is missing, non-numeric, a bool, NaN or infinite - an age that
    cannot be trusted reads as no read (AUDIT-FIX t_2612072140573c220d: NaN/inf ages used to pass the
    isinstance guards and crash int()/%d, or read as a live heartbeat/presence)"""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v) if math.isfinite(v) else None


def _ctl():
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    import agent_ctl
    return agent_ctl


def record_at(name, home=None, ctl=None):
    """(epoch of the agent's own newest record or None, the record's words) - one mtime or one agent_ctl call"""
    kind, ref = RECORDS[name]
    home = home or HOME
    if kind in ('claude', 'dsh'):
        got = []
        for p in glob.glob(os.path.join(home, ref)):
            if kind == 'claude' and any(skip in p for skip in CLAUDE_PROJECTS_SKIP):
                continue                                 # AUDIT-M28: a test scaffold's transcript is not a lead at work
            try:
                got.append(os.path.getmtime(p))
            except OSError:
                pass
        words = ('its Claude session transcript' if kind == 'claude' else "its own dsh workspace's session")
        return (max(got) if got else None), words
    if kind == 'hermes':
        try:
            return (ctl or _ctl()).hermes_turn_at(ref, home if home != HOME else None), 'its last Hermes turn'
        except Exception:                                # noqa: BLE001 (an unreadable record says so)
            return None, 'its last Hermes turn'
    if kind == 'opencode':
        try:
            return (ctl or _ctl()).oc_turn_at(ref, home if home != HOME else None), 'its last OpenCode turn'
        except Exception:                                # noqa: BLE001
            return None, 'its last OpenCode turn'
    return None, {'registry': 'its hub heartbeat', 'phone': 'its presence and its cards'}[kind]


def _cli(rec, age, proc_up):
    rec = rec or {}          # AUDIT-FIX t_2612072140573c220d (T24): dict(None, ...) raised TypeError
    if age is None:
        st = 'waiting' if proc_up else 'down'
        return dict(rec, state=st, why='its record could not be read; %s' % ('its process runs' if proc_up else 'no process read'))
    if age < WORK_S:
        return dict(rec, state='working', why='its record moved %d s ago' % age)
    if proc_up is True or (proc_up is None and age < WAIT_S):
        return dict(rec, state='waiting', why='up, its record %d min old' % (age // 60))
    return dict(rec, state='down', why='its record %d min old and %s' % (age // 60, 'its process is gone' if proc_up is False else 'no process read'))


def _bot(rec, reg):
    reg = reg or {}
    beat = _num(reg.get('heartbeat_age_s'))
    if beat is None or reg.get('stopped') or beat > BEAT_S:
        why = 'stopped in the hub registry' if reg.get('stopped') else (
            'no heartbeat in the hub registry' if beat is None else 'heartbeat %d s old' % beat)
        return dict(rec, state='down', why=why, age_s=int(beat) if beat is not None else None)
    acts = [x for x in (_num(reg.get('last_msg_age_s')), _num(reg.get('task_age_s'))) if x is not None]
    act = min(acts) if acts else None
    st = 'working' if act is not None and act <= BOT_WORK_S else 'waiting'
    return dict(rec, state=st, age_s=int(beat),
                why='heartbeat %d s; %s' % (beat, 'its own message or task word %d s ago' % act if act is not None else 'no message or task word'))


def phone_claims(name, rows, now):
    """the times (newest first) this phone claimed or closed a card, from the board rows read this round"""
    ts = []
    for r in rows or []:
        c = r.get('claim') or {}
        if c.get('by') == name and _epoch(c.get('at')):
            ts.append(_epoch(c.get('at')))
        # AUDIT-FIX t_2612072140573c220d (L139): a card this phone claimed AND closed counts at its close
        # time too - the old elif let the stale claim hide a close 60 s ago (the header's claim/close rule)
        if r.get('status') == 'done' and r.get('assignee') == name:
            t = _epoch(r.get('done_at')) or _epoch(r.get('updated_at'))
            if t:
                ts.append(t)
    return sorted((t for t in ts if t <= now + CLAIM_SKEW_S), reverse=True)


def _phone(rec, name, now, presence_s, board_rows, seats):
    ts = phone_claims(name, board_rows, now)
    # AUDIT-FIX t_2612072140573c220d (T60): a claim stamped in the future (within the skew tolerance) is
    # fresh, but its age never reads negative; beyond the tolerance phone_claims has already dropped it.
    fresh = [t for t in ts if -CLAIM_SKEW_S <= now - t <= CLAIM_WORK_S]
    presence_s = _num(presence_s)      # AUDIT-FIX t_2612072140573c220d (T9/T34/T40/T51): NaN/''/inf presence is no read -> down
    sn = _num(seats)
    n = int(sn) if sn and sn > 0 else 5
    if presence_s is None or presence_s > SEEN_S:
        st = 'down'
        why = 'no presence read' if presence_s is None else 'its presence is %d min old' % (presence_s // 60)
    elif fresh:
        st, why = 'working', '%d card(s) claimed or closed in 15 min' % len(fresh)
    else:
        st, why = 'waiting', 'up (presence %d s), no card in 15 min' % presence_s
    work = min(n, len(fresh)) if st != 'down' else 0
    seat_rows = []
    for i in range(n):
        if st == 'down':
            seat_rows.append({'seat': i + 1, 'state': 'down', 'why': 'the phone is down'})
        elif i < work:
            seat_rows.append({'seat': i + 1, 'state': 'working', 'why': 'claimed %d min ago' % max(0, (now - fresh[i]) // 60)})
        else:
            seat_rows.append({'seat': i + 1, 'state': 'waiting', 'why': 'no card in 15 min'})
    last = ts[0] if ts else None
    return dict(rec, state=st, why=why, age_s=int(presence_s) if isinstance(presence_s, (int, float)) else None,
                at=_iso(now - presence_s) if isinstance(presence_s, (int, float)) else None,
                last_card_at=_iso(last), seats=seat_rows)


def _iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t)) if t is not None else None


def record_state(name, now=None, proc_up=None, reg=None, presence_s=None, board_rows=None, seats=None, home=None, at=None,
                 ctl=None):
    """{state: working|waiting|down, record, at, age_s, limit_s, why, seats?} for one of NAMES, from its own record only.
    `at` overrides the record read (a test, or a read the caller already made); `proc_up` is the process read (True / False /
    None = not read); `reg` the agent's hub registry row (the bot); presence_s / board_rows / seats the phone's."""
    now = time.time() if now is None else float(now)
    kind = RECORDS[name][0]
    if kind in ('claude', 'dsh', 'hermes', 'opencode'):
        # AUDIT-FIX t_2612072140573c220d (T24): an `at` override describes the caller's instant, so no fresh
        # record read happens under it (the words are the kind's constant, never a second read's)
        t, words = (at, _WORDS[kind]) if at is not None else record_at(name, home, ctl)
        age = int(max(0, now - t)) if t is not None else None
        rec = {'record': words, 'at': _iso(t), 'age_s': age, 'limit_s': WORK_S}
        return _cli(rec, age, proc_up)
    if kind == 'registry':
        return _bot({'record': 'its hub heartbeat', 'at': None, 'limit_s': BEAT_S}, reg)
    return _phone({'record': 'its presence and its cards', 'limit_s': SEEN_S}, name, now, presence_s, board_rows, seats)


def main(argv):
    out = {n: record_state(n) for n in NAMES if RECORDS[n][0] in ('claude', 'dsh', 'hermes', 'opencode')}
    if '--json' in argv:
        print(json.dumps(out, indent=1))
    else:
        for n, r in out.items():
            print('%-15s %-8s %s (%s)' % (n, r['state'], r['why'], r['record']))
        print('bot and the phones need the round\'s registry, presence and board reads (the feed passes them)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
