#!/usr/bin/env python3
"""burn_fanout: the burn meter's newest reading and the sub-agents still running, read from file tails only.

BURN-FANOUT-HOLD (engine 12-10, row t_261210054915028353; the admin 12-10 05:43Z: "you ignore the burn meter and make
yourself weak and slow ... you are the bottle neck", the second correction of this fault after 12-03). Two readers share it:
lead_hold.py (the Stop hold BURN-IDLE: under a SLOW meter only a fan-out passes) and kit_hooks.py door (the mid-turn
nudge). It is its own small module so a hook that runs at every tool call never compiles lead_hold's 2400 lines (74 ms
measured 12-10) to read two files. Stdlib only; never a burn_modes run (minutes under load), never the hub.

REUSE-CHECKED: lead_hold.py's read_burn moved here whole (lead_hold keeps a wrapper for its --as paths); fanout_gate.py reads
the same log to REFUSE a launch on a fast burn (a gate, minutes of CPU sampling), burn_per_row.py counts tokens per landed
row, burn_meter_only.py / burn_meter_laptop.py (site's) write the meters' pages - none reads which sub-agents run.

    read_burn(path, now, lead)        the lead's account: {used, unused, hours, need, now, verdict, age_s} or None
    subagents_running(transcript)     the agent ids launched in the transcript's tail and not ended, or None (unread)
"""
import calendar
import json
import os
import re
import time

BURN_LOG = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'burn_pace.jsonl')
BURN_FRESH_S = 30 * 60          # the meter writes every 600 s; a reading older than three writes is not read
BURN_TAIL_BYTES = 256 * 1024    # the log is 700 KB and grows; its newest lines are the tail
BURN_NOW_WINDOW_S = 2 * 3600 + 600    # burn_modes' ACTUAL window (PACE_WINDOW_H 2 h + one write)


def read_burn(path=None, now=None, lead='engine', fresh_s=BURN_FRESH_S, tail_bytes=BURN_TAIL_BYTES):
    """the lead's account's newest fresh reading from the burn meter's log: {used, unused, hours, need, now, verdict, age_s},
    or None when there is none, it is stale, or it does not parse (a missing meter never blocks). The verdict is burn_modes'
    own (SLOW = under 0.7 of the target); 'now' (%/h, or None) is shown beside it, never a second verdict."""
    path = path or BURN_LOG
    now = time.time() if now is None else now
    try:
        with open(path, 'rb') as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - tail_bytes))
            lines = f.read().decode('utf-8', 'replace').splitlines()
    except OSError:
        return None
    best, seen = None, []
    for ln in lines:
        try:
            d = json.loads(ln)
            who = [w.strip() for w in str(d.get('who') or '').split('+')]
            if lead not in who or d.get('used') is None:
                continue
            t = float(d['t'])
        except (ValueError, TypeError, AttributeError, KeyError):
            continue                                  # a cut first line of the tail, a foreign line, or a partial one with no 't' (PHONE-REVIEW 12-03)
        seen.append((t, d))
        if best is None or t >= best[0]:
            best = (t, d)
    if best is None:
        return None
    t, d = best
    try:
        reset = calendar.timegm(time.strptime(str(d.get('reset')), '%Y-%m-%dT%H:%MZ'))
        used = float(d['used'])
    except (ValueError, TypeError, KeyError):
        return None
    hours = (reset - now) / 3600.0
    if now - t > fresh_s or hours <= 0:
        return None
    unused = max(0.0, 100.0 - used)
    return {'used': used, 'unused': unused, 'hours': hours, 'need': unused / hours, 'now': burn_now(seen, d, t),
            'verdict': str(d.get('verdict') or ''), 'age_s': now - t}


def burn_now(seen, d, t):
    """the account's %/h now, as the meter's ACTUAL counts it: the rise of its used % over the last 2 h of its own log lines
    (the same account_key, else the same masked account), from the last fall on (a reset or a pressed gift is a fall); None
    under 20 minutes of readings"""
    key = ('account_key', d.get('account_key')) if d.get('account_key') else ('account', d.get('account'))
    pts = []
    for ts, x in sorted(seen, key=lambda p: p[0]):
        if x.get(key[0]) != key[1] or t - ts > BURN_NOW_WINDOW_S or ts > t:
            continue
        try:
            u = float(x['used'])
        except (ValueError, TypeError, KeyError):
            continue
        if pts and u < pts[-1][1]:
            pts = []                                  # a fall: the week (or the gift) started again
        pts.append((ts, u))
    if len(pts) < 2 or pts[-1][0] - pts[0][0] < 1200:
        return None
    return (pts[-1][1] - pts[0][1]) / ((pts[-1][0] - pts[0][0]) / 3600.0)


# Which sub-agents run, from the session's own transcript (measured on engine's, 12-10): a launch is a tool_result whose
# toolUseResult reads {"status": "async_launched", "agentId": ID} (a REPL launch writes it as a virtual user line, after a
# virtual assistant tool_use named Agent); its end is a <task-notification> holding <task-id>ID</task-id> and a <status>
# (completed, failed, killed ...) in queue-operation / queued_command lines. The request-blob lines repeat a launch only
# escaped (\"async_launched\"), which the launch pattern does not match. The transcript grows ~20 MB an hour, so the
# 64 MB tail sees ~3 h of launches; one read (~25 ms) and two find passes (~25 ms each), the second from the oldest launch on.
FANOUT_TAIL_BYTES = 64 * 2 ** 20
_LAUNCH_AT = re.compile(rb'"async_launched"\s*,\s*"agentId"\s*:\s*"([\w-]+)"')
_NOTE_AT = re.compile(rb'<task-id>([\w-]+)</task-id>')
_NOTE_STATUS = re.compile(rb'<status>(\w+)</status>')


def _finds(b, needle, start=0):
    i = b.find(needle, start)
    while i != -1:
        yield i
        i = b.find(needle, i + 1)


def subagents_running(transcript_path, max_bytes=FANOUT_TAIL_BYTES):
    """the agent ids this session launched (async_launched) in the transcript's tail and not yet ended (no later
    task-notification with a status other than running), in launch order; None when the transcript cannot be read (an
    unread count is never 0 on a guess)"""
    try:
        with open(transcript_path, 'rb') as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - max_bytes))
            b = f.read()
    except (OSError, TypeError, ValueError):
        return None
    launched = {}                                     # id -> position of its launch
    for i in _finds(b, b'async_launched'):
        m = _LAUNCH_AT.match(b, i - 1)
        if m and m.group(1) not in launched:
            launched[m.group(1)] = m.start()
    if not launched:
        return []
    ended = set()
    for i in _finds(b, b'<task-id>', min(launched.values())):
        m = _NOTE_AT.match(b, i)
        if not m or m.group(1) not in launched or i <= launched[m.group(1)]:
            continue
        s = _NOTE_STATUS.search(b, m.end(), m.end() + 2000)
        if s and s.group(1) != b'running' and b.find(b'<task-id>', m.end(), s.start()) == -1:   # THIS notification's status
            ended.add(m.group(1))
    return [k.decode('ascii', 'replace') for k, _ in sorted(launched.items(), key=lambda kv: kv[1]) if k not in ended]
