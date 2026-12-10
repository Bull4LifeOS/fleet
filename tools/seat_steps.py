#!/usr/bin/env python3
"""seat_steps - what a seat really did: its model steps (assistant turns) in the last hour, from the seat's own record
(AGENT-TABLE-TRUTH, row t_261207185426692539: "working" was the DM waiter's heartbeat, and the shown model was the
configured one). One reader per kind of record; tools/agent_table.py uses them for this laptop's seats and
tools/desktop_node.py for the seats on the desktop. A record that cannot be read answers None (unknown), never "no steps".

    python -X utf8 -B tools/seat_steps.py            this laptop's seats now, one line each
"""
import calendar
import glob
import json
import os
import re
import sqlite3
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import last_model as LM                                       # noqa: E402  (the seat's store and the model's short name)

HOME = os.path.expanduser('~')
HOUR_S, RECENT_S = 3600, 900
# the Claude seats' profile and the folder each works in; None = every project of a profile that holds only that seat
CLAUDE = {'engine': ('.claude-engine', None), 'site': ('.claude-site', None),
          'engine_helper': ('.claude-helper', ('B4L_Lanes_shared',)),
          'engine_helper2': ('.claude-helper2', ('B4L', 'agents', 'engine_helper2')),
          'site2': ('.claude', ('Desktop', 'Bull4Life platform')),
          'engine_standin': ('.claude', ('Desktop', 'B4L-standins', 'engine-standin'))}
SCAFFOLD = '-AppData-Local-Temp'                             # test sessions' project folders: thousands, never a seat's
DSH = ('.dsh', 'sessions', '--C-Users-xxxxx-B4L_DeepSeek-workspace--')
ZSTD_MAGIC = bytes.fromhex('28b52ffd')


def epoch(stamp):
    """'2026-12-07T19:24:12.834Z' as epoch seconds, or None"""
    try:
        return float(calendar.timegm(time.strptime(str(stamp)[:19], '%Y-%m-%dT%H:%M:%S')))
    except ValueError:
        return None


def summary(steps, now):
    """[(epoch, model)] -> {steps_15m, models_1h: {model: steps}, most first, step_at}"""
    hour = [(t, LM.short_model(m)) for t, m in steps if m and now - HOUR_S <= t <= now + 120]
    mix = {}
    for _t, m in hour:
        mix[m] = mix.get(m, 0) + 1
    newest = max((t for t, _m in hour), default=None)
    return {'steps_15m': sum(1 for t, _m in hour if t >= now - RECENT_S),
            'models_1h': dict(sorted(mix.items(), key=lambda kv: (-kv[1], kv[0]))),
            'step_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(newest)) if newest else ''}


def tail(path, since, first=1 << 20, cap=1 << 26):
    """the file's last lines, read in growing blocks until the block starts before `since` (a transcript runs to 500 MB)"""
    size = os.path.getsize(path)
    n = first
    with open(path, 'rb') as f:
        while True:
            start = max(0, size - n)
            f.seek(start)
            lines = f.read().decode('utf-8', 'replace').split('\n')
            if start:
                lines = lines[1:]
            if not start or n >= cap:
                return lines
            for line in lines:
                try:
                    t = epoch(json.loads(line).get('timestamp'))
                except (ValueError, AttributeError):
                    continue
                if t is not None:
                    if t < since:
                        return lines
                    break
            n *= 4


def claude_folders(name, home=HOME):
    profile, cwd = CLAUDE[name]
    projects = os.path.join(home, profile, 'projects')
    if cwd:
        return [os.path.join(projects, re.sub(r'[^A-Za-z0-9]', '-', os.path.join(home, *cwd)))]
    try:
        return [e.path for e in os.scandir(projects) if e.is_dir() and SCAFFOLD not in e.name]
    except OSError:
        return []


def claude_steps(folders, since):
    """one step per assistant message id (a message is written as several lines), sub-agents included"""
    folders = [f for f in folders if os.path.isdir(f)]
    if not folders:
        return None
    seen = {}
    for folder in folders:
        base = glob.escape(folder)
        for p in glob.glob(os.path.join(base, '*.jsonl')) + glob.glob(os.path.join(base, '*', 'subagents', '*.jsonl')):
            try:
                if os.path.getmtime(p) < since:
                    continue
                lines = tail(p, since)
            except OSError:
                continue
            for line in lines:
                if '"assistant"' not in line:
                    continue
                try:
                    d = json.loads(line)
                    m = d.get('message') or {}
                    t, model = epoch(d.get('timestamp')), str(m.get('model') or '')
                except (ValueError, AttributeError):
                    continue
                if d.get('type') == 'assistant' and t and t >= since and model and not model.startswith('<'):
                    seen[m.get('id') or d.get('uuid')] = (t, model)
    return list(seen.values())


def _query(db, sql, args):
    if not os.path.isfile(db):
        return None
    try:
        c = LM._ro_db(db)
        try:
            return c.execute(sql, args).fetchall()
        finally:
            c.close()
    except (sqlite3.Error, OSError):
        return None


def opencode_steps(home, since):
    rows = _query(os.path.join(home, 'data', 'opencode', 'opencode.db'),
                  "SELECT time_created, data FROM session_message WHERE type='assistant' AND time_created >= ?",
                  (int(since * 1000),))
    if rows is None:
        return None
    out = []
    for t, data in rows:
        try:
            blob = json.loads(data)
            m = blob.get('model') if isinstance(blob.get('model'), dict) else {}
            model = str(m.get('id') or m.get('modelID') or blob.get('modelID') or '')
        except (ValueError, AttributeError, TypeError):
            continue
        out.append((t / 1000.0, model or '?'))
    return out


def hermes_steps(home, since):
    rows = _query(os.path.join(home, 'state.db'),
                  "SELECT m.timestamp, s.model FROM messages m JOIN sessions s ON s.id = m.session_id "
                  "WHERE m.role = 'assistant' AND m.timestamp >= ?", (since,))
    return None if rows is None else [(float(t), str(model or '?')) for t, model in rows]


def runlog_steps(folder, since):
    """a runner's own log, one JSON line a run: {at, model} (agy's turns.jsonl, a loop's logs/runs.jsonl)"""
    found, out = False, []
    for rel in LM.RUN_LOGS:
        p = os.path.join(folder, rel)
        if not os.path.isfile(p):
            continue
        found = True
        with open(p, 'rb') as f:
            f.seek(max(0, os.path.getsize(p) - (1 << 20)))
            lines = f.read().decode('utf-8', 'replace').split('\n')
        for line in lines:
            try:
                r = json.loads(line)
                t, model = epoch(r.get('at')), str(r.get('model') or '')
            except (ValueError, AttributeError):
                continue
            if t and t >= since and model and not r.get('error'):
                out.append((t, model))
    return out if found else None


def codex_steps(root, since):
    """one step per model response (its token record); the model is the turn's own context"""
    files = glob.glob(os.path.join(glob.escape(root), '*', '*', '*', '*.jsonl'))
    if not files:
        return None
    out = []
    for p in files:
        try:
            if os.path.getmtime(p) < since:
                continue
            model = '?'
            with open(p, encoding='utf-8', errors='replace') as f:
                for line in f:
                    if '"turn_context"' not in line and '"token_usage_record"' not in line:
                        continue
                    try:
                        d = json.loads(line)
                    except ValueError:
                        continue
                    if d.get('type') == 'turn_context':
                        model = str((d.get('payload') or {}).get('model') or model)
                    elif d.get('type') == 'token_usage_record' and (epoch(d.get('timestamp')) or 0) >= since:
                        out.append((epoch(d['timestamp']), model))
        except OSError:
            continue
    return out


def _zstd_tail(path, window=4 << 20):
    """the last frames of an appended zstd log, as text: start at a frame inside the file's last `window` bytes"""
    import zstandard
    with open(path, 'rb') as f:
        f.seek(max(0, os.path.getsize(path) - window))
        blob = f.read()
    at = blob.find(ZSTD_MAGIC)
    while at >= 0:
        try:
            out = zstandard.ZstdDecompressor().stream_reader(blob[at:], read_across_frames=True).read()
            if out:
                return out.decode('utf-8', 'replace')
        except zstandard.ZstdError:
            pass                                              # those four bytes were data, not a frame's start
        at = blob.find(ZSTD_MAGIC, at + 4)
    return ''


def dsh_steps(root, since):
    files = glob.glob(os.path.join(glob.escape(root), '*', 'session.v3.jsonl.zstd'))
    try:
        import zstandard                                      # noqa: F401
    except ImportError:
        return None
    if not files:
        return None
    out = []
    for p in files:
        try:
            if os.path.getmtime(p) < since:
                continue
            lines = _zstd_tail(p).split('\n')
        except OSError:
            continue
        model, early = '', []
        for line in lines:
            if '"request/context"' not in line and '"assistant/message"' not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get('type') == 'request/context':
                model = str((d.get('data') or {}).get('model') or model)
                out += [(t, model) for t in early]            # answers above the tail's first request ran on it too
                early = []
            elif d.get('type') == 'assistant/message':
                t = float(d.get('time') or 0) / 1000.0
                if t >= since and model:
                    out.append((t, model))
                elif t >= since:
                    early.append(t)
        out += [(t, '?') for t in early]
    return out


def seat_steps(name, harness, since, home=HOME):
    """[(epoch, model)] of a seat whose record is on THIS computer, else None"""
    if name in CLAUDE and harness in ('claude', 'desktop', ''):
        return claude_steps(claude_folders(name, home), since)
    if harness == 'dsh':
        return dsh_steps(os.path.join(home, *DSH), since)
    if harness == 'codex':
        return codex_steps(os.path.join(home, '.codex', 'sessions'), since)
    if harness in ('agy', 'loop'):
        return runlog_steps(os.path.join(home, 'B4L', 'agents', name), since)
    if harness in ('opencode', 'hermes'):
        kind, path = LM.store_of(name)
        if kind == 'opencode':
            return opencode_steps(path, since)
        if kind == 'hermes':
            return hermes_steps(path, since)
    return None


def main():
    now = time.time()
    for name, harness in (('engine', 'claude'), ('site', 'claude'), ('engine_helper', 'claude'),
                          ('engine_helper2', 'claude'), ('forge', 'dsh'), ('atlas', 'hermes'), ('gemini_paid', 'agy'),
                          ('free_engine', 'loop'), ('mira', 'codex')):
        t = time.time()
        s = seat_steps(name, harness, now - HOUR_S)
        print('%-16s %-8s %5.1f s  %s' % (name, harness, time.time() - t,
                                          'not readable' if s is None else json.dumps(summary(s, now))))
    return 0


if __name__ == '__main__':
    sys.exit(main())
