#!/usr/bin/env python
"""opencode_room_try.py - ONE AGENT ON THE OPENCODE CLI IN AN ENGINE ROOM (engine, 2026-10-14).

The admin, 10-14: "you will set the opencode keys with opencode cli and openrouter orca vercel and all the rest with
hermes for the best results ... and nothing throw http". Measured that day: the old OpenCode free gate answers a direct call with 403
"OpenCode's free tier can only be used from within OpenCode", so an OpenCode key works ONLY through its own CLI. This is
hermes_room_try.py's twin for that harness: the same rooms, the same judge, the same rounds and stop rule, the same card
in the Command Center.

    python tools/opencode_room_try.py --room <room> --agent engine_musespark01 --key OC_KEY_A1 \
        --model opencode/muse-spark-1.3-contributor-free [--tasks N --rounds N --minutes M] [--until <epoch>] --presence
    no --tasks/--rounds/--minutes = NO CAPS (hermes_room_try.py): one session, task after task, until the room has none for it

What it writes, per agent: <out>/ws/opencode.json = the model, the account's key by NAME ({env:OC_KEY}), the room as an
MCP server (engine_mcp.py) beside OpenCode's own tools, and a free small model. The key's value is read by NAME from the
vault (or the runner's environment) and given to the child only; never printed.
T23a (ENG-30): a V2 round runs the RUN LINE (`--format json`: one JSON line an event). Its lines are saved to
<out>/run.json; the room's tasks/usage.jsonl gets one row a step_finish event (the provider's own tokens and cost, the
X3 chat record's source); and the log - the fleet repo is PUBLIC - holds the agent's own words only, never a raw event
line. A round that brings no step_finish keeps the old fallback: one row from OpenCode's own export, with its reason.
    python tools/opencode_room_try.py --selftest
OPENCODE'S OWN TOOLS STAY ON (measured 10-14, five configs one at a time): the old OpenCode free gate refuses its free tier ("only from
within OpenCode") as soon as the built-in tools are switched off OR denied by permission; the same config with them on,
plus the room as MCP, answers. So an OpenCode agent can run a shell: it belongs on a RUNNER (a throwaway sandbox VM),
as the lanes ran it; on this laptop only a short proof. The prompt sends it to the room's tools.
THE MONEY GUARD: the model must be on the old OpenCode free gate's own list and free there (priced 0, or a free model by its name).
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hermes_room_try as H  # noqa: E402  (the shared parts: the prompt, the stop rule's words, the card, key reading)

from oc_urls import OC_GO_URL, OC_OLD_GATE_URL as OLD_GATE_URL  # noqa: E402  (the provider's addresses, written once)
GO = OC_GO_URL                                 # the OpenCode Go plan (the admin 10-24: "Go plan yes"): its own model list
# a round's words that say the provider stopped this key for now (a 5-hour, weekly or daily window, a rate): the agent goes
# on with the next key it holds instead of stopping (the admin 10-24: replace keys without losing the agent)
BIG_MODELS = ('opencode-go/deepseek-v4.1-flash',)   # the admin 10-24 ~23:30Z: DeepSeek V4.1 Flash on the Go plan builds
LIMIT_RE = re.compile(r'\b429\b|rate.?limit|quota|usage limit|limit (?:reached|exceeded)|too many requests|insufficient|exhausted', re.I)


def month_cap(win, now=None):
    """the share of the MONTHLY Go allowance this key may have used by now, in % (the admin 11-02 23:5xZ: "you dont need to
    care from 5 hours you should care about the monthy beacuse it is paid"): an even pace over the plan's month, one day
    ahead (the month that ends at the door's monthly resetsAt and began a calendar month before). `win` = the usage door's
    {'monthly': {percent, resetsAt}, ...}. None when the door gave no monthly window. The 5-hour and weekly windows are the
    provider's own: its 429 stops a seat there, and the runner cools and swaps it."""
    import calendar
    now = time.time() if now is None else now
    try:
        end_t = time.strptime(str(win['monthly']['resetsAt'])[:19], '%Y-%m-%dT%H:%M:%S')
    except (KeyError, TypeError, ValueError):
        return None
    end = calendar.timegm(end_t)
    y, m = (end_t.tm_year, end_t.tm_mon - 1) if end_t.tm_mon > 1 else (end_t.tm_year - 1, 12)
    start = calendar.timegm((y, m, min(end_t.tm_mday, calendar.monthrange(y, m)[1]), end_t.tm_hour, end_t.tm_min, end_t.tm_sec))
    return 100.0 * min(1.0, max(0.0, (now - start + 86400.0) / float(end - start)))


def go_paced(key, now=None):
    """(ok, words): may a Go plan QUOTA model (a paid one: deepseek-v4.1-flash and the rest; never beam-free or
    iceman-contributor-free, which are unlimited) run on this key now? Yes while the key's MONTHLY use is under month_cap()
    (the admin 10-26: "so the plan lasts the month"; 11-02: only the month counts). The key's own usage door, so the site's
    agents on the same key count too."""
    import urllib.request
    try:
        req = urllib.request.Request(GO + '/usage', headers={'Authorization': 'Bearer ' + key, 'User-Agent': 'curl/8.5.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read().decode('utf-8'))
        d = d.get('data', d) if isinstance(d, dict) else {}
        if not isinstance(d, dict):
            d = {}
        win = d.get('usage') if isinstance(d.get('usage'), dict) else {}
    except Exception as e:                                                       # noqa: BLE001
        return False, 'the Go plan usage door could not be read (%s)' % type(e).__name__
    cap = month_cap(win, now)
    if cap is None:
        return False, 'the Go plan usage door gave no monthly window'
    mo = float((win.get('monthly') or {}).get('percent') or 0)
    if mo != mo or mo >= cap:           # NaN percent is not a valid pace: deny the run
        return False, 'the Go plan is at its monthly pace (%.0f %% used, %.1f %% allowed by now)' % (mo, cap)
    return True, 'inside the monthly pace (%.0f %% used, %.1f %% allowed by now)' % (mo, cap)


def go_quota(model):
    """True for a PAID Go plan model (opencode-go/deepseek-v4.1-flash, glm-5.3, ...): the month's pace holds it. The Go
    free models (beam-free, iceman-contributor-free: unlimited on the plan's own page, the admin 11-02) are never held."""
    m = split_variant(model)[0]
    base = m.split('/', 1)[1] if m.startswith('opencode-go/') else m
    return base in ('glm-5.3', 'deepseek-v4.1-flash') or (m.startswith('opencode-go/') and not m.endswith('-free'))


def split_variant(model):
    """'opencode-go/beam-free#max' -> ('opencode-go/beam-free', 'max'): -m takes provider/model, the effort goes to --variant. No variant -> None."""
    m, _, v = ('' if model is None else str(model)).partition('#')
    return m, v or None
TOOLS_WORDS = ('THIS ROOM\'S TOOLS are named engine_<tool> here (engine_guide, engine_next_task, engine_submit, engine_finish, '
               'engine_web_read, engine_look, engine_press ...). Do the work ONLY through them: do not run shell commands, '
               'do not write or edit files. ')


def shown(owes):
    return ', '.join(owes[:6]) + (' and %d more' % (len(owes) - 6) if len(owes) > 6 else '')


def round_message(out, rnd, tasks, owes, handoff=''):
    """one round's message: what the owner said from the app since the last round (the tile's messages, read once), the room's tool names,
    then the work (the first prompt with the agent's handoff above it, or the one that sends a round back to what it still owes)"""
    return H.steer_text(out) + TOOLS_WORDS + ((H.handoff_lead(handoff) + H.first_prompt(tasks)) if rnd == 1 else (H.AGAIN % shown(owes)))


def old_gate_free(model, key):
    """(free, words): the model on the old OpenCode free gate's own list, and free there; a Go plan model (opencode-go/...) on the Go plan's
    own list (the plan is the admin's, already paid: its windows are the provider's, read on the page's usage table)"""
    import urllib.request
    model = split_variant(model)[0]
    if model.startswith('opencode-go/'):
        mid = model.split('/', 1)[1]
        try:
            req = urllib.request.Request(GO + '/models', headers={'Authorization': 'Bearer ' + key, 'User-Agent': 'curl/8.5.0'})
            with urllib.request.urlopen(req, timeout=40) as r:
                ids = {m.get('id') for m in (json.loads(r.read().decode('utf-8')).get('data') or [])}
        except Exception as e:                                                   # noqa: BLE001
            return False, 'the OpenCode Go model list could not be read (%s)' % type(e).__name__
        return (mid in ids), ('on the OpenCode Go plan' if mid in ids else '%s is not on the list of the OpenCode Go plan' % mid)
    mid = model.split('/', 1)[1] if model.startswith('opencode/') else model
    try:
        req = urllib.request.Request(OLD_GATE_URL + '/models', headers={'Authorization': 'Bearer ' + key, 'User-Agent': 'curl/8.5.0'})
        with urllib.request.urlopen(req, timeout=40) as r:
            data = json.loads(r.read().decode('utf-8')).get('data') or []
    except Exception as e:
        return False, 'the model list of the old OpenCode free gate could not be read (%s)' % type(e).__name__
    row = next((m for m in data if m.get('id') == mid), None)
    if row is None:
        return False, '%s is not on the old OpenCode free gate\'s list' % mid
    price = {k: v for k, v in (row.get('pricing') or {}).items() if not isinstance(v, (dict, list)) and v is not None}
    if price:
        paid = {}
        for k, v in price.items():
            nv = H._num(v)
            if nv is not None and not math.isfinite(nv):   # NaN/inf pricing is unreadable pricing: fail closed, never free
                return False, 'pricing for %s is not readable (NaN/inf value in the old gate list)' % mid
            if nv is not None and nv != 0:
                paid[k] = v
        return (not paid), ('free on the old OpenCode free gate' if not paid else 'NOT FREE on the old OpenCode free gate: %s' % paid)
    if 'free' in mid.lower() or mid == 'big-pickle':
        return True, 'free on the old OpenCode free gate (its free model, by name: %s)' % mid
    return False, 'the old OpenCode free gate lists no price for %s and it is not one of its free models' % mid


# E4 (engine 10-14, from sonnet2's review): OpenCode keeps its own shell (see above), and on a Linux runner a process
# can read the environment of every other process of the SAME user (/proc/<pid>/environ), where the job's tokens are.
# So on a runner that made the user (run_room.sh exports B4L_AGENT_USER), the OpenCode CLI runs as that user: its shell
# reaches no process of the job's user. Only its own key (OC_KEY) and PATH go with it; files it makes are writable by
# the job (umask 000), the room being a shared folder.
AGENT_USER = os.environ.get('B4L_AGENT_USER', '') if os.name != 'nt' else ''


def as_agent_user(cmd):
    if not cmd:
        return []
    if os.name == 'nt' or not AGENT_USER:
        return list(cmd)
    import shutil
    exe = shutil.which(cmd[0]) or cmd[0]                     # sudo's secure_path may not hold node's folder: a full path
    try:
        import pwd
        home = pwd.getpwnam(AGENT_USER).pw_dir
    except (KeyError, ImportError) as e:
        raise RuntimeError('B4L_AGENT_USER %r has no passwd entry on this host (%s)' % (AGENT_USER, type(e).__name__)) from e
    # its OWN home and XDG folders: a GitHub runner sets XDG_CONFIG_HOME=/home/runner/.config, which the agent user may not
    # write (measured 10-15 00:11Z: "EACCES: permission denied, mkdir '/home/runner/.config/opencode'")
    xdg = ['HOME=' + home, 'XDG_CONFIG_HOME=%s/.config' % home, 'XDG_DATA_HOME=%s/.local/share' % home,
           'XDG_CACHE_HOME=%s/.cache' % home, 'XDG_STATE_HOME=%s/.local/state' % home]
    # B4L_RUNNER (10-16): the room's runner id for the case judge (room_runner.py sets it); sudo drops what is not named here
    return ['sudo', '-n', '-u', AGENT_USER, '-H', '--preserve-env=OC_KEY,PYTHONIOENCODING,B4L_RUNNER', '--',
            '/usr/bin/env'] + xdg + ['PATH=' + os.environ.get('PATH', '/usr/bin:/bin'), exe] + list(cmd[1:])


def major_version(opencode):
    """1 or 2: which OpenCode this is ('opencode v2.0.29' is V2; '1.19.0' is V1). OpenCode 2 (@opencode/cli, 10-15) has no
    --dir on `run` (the working folder is the project), runs on a shared background service unless told --standalone,
    and asks before a tool runs unless --auto: a headless agent needs both."""
    try:
        out = subprocess.run([opencode, '--version'], capture_output=True, text=True, timeout=60).stdout or ''
    except Exception as e:                                                      # noqa: BLE001 - a failed probe aborts, never guesses V1
        raise RuntimeError('cannot detect the OpenCode major version (%s: %s)' % (type(e).__name__, e)) from e
    m = re.search(r'(\d+)\.\d+\.\d+', out)
    if not m:
        raise RuntimeError('cannot detect the OpenCode major version from --version output %r' % out[:80])
    return int(m.group(1))


def run_cmd(opencode, ws, model, msg, major, session=None):
    # OpenCode 2 (2.1.4, `run --help`): --model provider/model#variant, the effort inside the name (10-24 ~20:05Z: a
    # --variant flag was refused, 'Unrecognized flag: --variant', runner 7); OpenCode 1 knows no variant: dropped there
    cmd = run_cmd_plain(opencode, ws, model if major >= 2 else split_variant(model)[0], msg, major)
    if session and major >= 2:                           # ONE SESSION ACROSS ROUNDS (the admin 10-25 ~01:05Z: agents end
        cmd[cmd.index('-m'):cmd.index('-m')] = ['--session', session]   # their turn fast; a new round was a new session that
    return cmd                                           # read the guide again): the next round goes on in the same one


def run_cmd_plain(opencode, ws, model, msg, major):
    """the command of one round: V1 `run --dir <ws> -m <model>`; V2 the RUN LINE `run --format json --standalone
    --auto -m <model>` in the folder (T23a: one JSON line an event; its step_finish lines carry the provider's own
    tokens and cost, noninteractive.ts:496-508 at 37df62f)"""
    try:
        mj = int(major)
    except (TypeError, ValueError):
        mj = 1
    if mj >= 2:
        return [opencode, 'run', '--format', 'json', '--standalone', '--auto', '-m', model, msg]
    return [opencode, 'run', '--dir', ws, '-m', model, msg]


STALL_S = int(os.environ.get('B4L_OC_STALL_S') or 900)


LIVE_CAP = 60000
LIVE_PICK = re.compile(r'error|limit|429|5\d\d|retry|refus|denied|timeout|quota', re.I)


def live_line(path, line, key=''):
    """append one of the CLI's lines to its live log (cli_live.log), the key masked, 400 characters at most; the file is cut
    to its last half past LIVE_CAP. 11-02: the runner killed hung seats at 10 minutes and nothing the CLI said was kept, so
    20 Go seats in a row stalled with no reason anyone could read."""
    if not path:
        return
    try:
        if key:
            line = line.replace(key, '<key>')
        with open(path, 'a', encoding='utf-8', newline='\n') as f:
            f.write(time.strftime('%H:%M:%SZ ', time.gmtime()) + line.rstrip('\n')[:400] + '\n')
        if os.path.getsize(path) > LIVE_CAP:
            text = open(path, encoding='utf-8', errors='replace').read()
            keep = max(0, LIVE_CAP // 2)
            open(path, 'w', encoding='utf-8', newline='\n').write(text[-keep:] if keep else '')
    except OSError:
        pass


def run_watched(cmd, env, cwd, limit, stall=None, live=None, key=''):
    """(rc, stdout, stderr) of one round. rc 'TIMEOUT' past `limit` seconds (the output dropped, as subprocess.run did);
    rc 'STALL' when the CLI wrote nothing on stdout for `stall` seconds (10-25 12:40Z: opencode-go/beam-free got 429 from
    upstream, the CLI retried it in silence and the round hung until the machine's window ended, 5 seats lost); the output
    so far is kept so its error events are read"""
    import threading
    stall = STALL_S if stall is None else stall
    p = subprocess.Popen(cmd, env=env, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         text=True, encoding='utf-8', errors='replace')
    out, err, last = [], [], [time.time()]

    def pump(f, into, mark):
        for line in iter(f.readline, ''):
            into.append(line)
            if mark:
                last[0] = time.time()
            if not mark or LIVE_PICK.search(line):        # every stderr line; the stdout events that name a fault
                live_line(live, ('err ' if not mark else 'out ') + line, key)
        f.close()
    ts = [threading.Thread(target=pump, args=(p.stdout, out, True), daemon=True),
          threading.Thread(target=pump, args=(p.stderr, err, False), daemon=True)]
    for t in ts:
        t.start()
    t0, rc = time.time(), None
    while rc is None:
        try:
            rc = p.wait(timeout=5)
        except subprocess.TimeoutExpired:
            if limit is not None and time.time() - t0 > limit:
                rc = 'TIMEOUT'
            elif stall is not None and time.time() - last[0] > stall:
                rc = 'STALL'
            if rc is not None:
                p.kill()
                p.wait()
    for t in ts:
        t.join(timeout=10)
    return rc, ''.join(out), ''.join(err)


def stop_agent_user_procs(ws):
    """a round that timed out: sudo cannot pass on a KILL, so the agent user's processes of this workspace are ended"""
    if AGENT_USER and ws:
        pat = r'(^|[\s=])' + re.escape(ws) + r'(\s|$)'
        subprocess.run(['sudo', '-n', 'pkill', '-KILL', '-u', AGENT_USER, '-f', pat], capture_output=True, timeout=30)


SESSION_RE = re.compile(r'\b(ses_[A-Za-z0-9]+)\b')


def session_ids(opencode, env, wrap, cwd):
    """the session ids OpenCode lists now, read through its own CLI (`session list`); sessions are per project, so it runs in the round's folder.
    A FAILED list raises (the caller reports it as such); only a successful call may answer the empty set."""
    r = subprocess.run(wrap([opencode, 'session', 'list']), env=env, cwd=cwd, capture_output=True, text=True, encoding='utf-8',
                       errors='replace', timeout=120)
    if r.returncode != 0:
        raise RuntimeError('opencode session list failed (rc %s)' % r.returncode)
    return set(SESSION_RE.findall(r.stdout or ''))


def round_usage(opencode, before, env, wrap, cwd):
    """THE ROUND'S OWN COUNTS (opus_boost 01:20Z): the one session OpenCode made in this round, read from its export
    (`export <id>`: info.tokens and info.cost). A count OpenCode does not give is None with the reason, never 0."""
    if before is None:
        return {'in_tokens': None, 'reason': 'OpenCode session list failed before the round'}
    try:
        new = sorted(session_ids(opencode, env, wrap, cwd) - before)
    except Exception as e:                                                      # noqa: BLE001
        return {'in_tokens': None, 'reason': 'OpenCode session list failed (%s)' % type(e).__name__}
    if len(new) != 1:
        return {'in_tokens': None, 'reason': 'OpenCode made %d sessions in this round (need 1)' % len(new)}
    try:
        r = subprocess.run(wrap([opencode, 'export', new[0]]), env=env, cwd=cwd, capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=120)
        if not r.stdout:
            return {'in_tokens': None, 'reason': 'OpenCode export failed (empty output)', 'session': new[0]}
        info = (json.loads(r.stdout or '{}').get('info') or {})
    except Exception as e:                                                      # noqa: BLE001
        return {'in_tokens': None, 'reason': 'OpenCode export failed (%s)' % type(e).__name__, 'session': new[0]}
    tk = info.get('tokens') or {}
    if tk.get('input') is None:
        return {'in_tokens': None, 'reason': 'OpenCode export has no input token count', 'session': new[0]}
    if tk.get('output') is None:
        return {'in_tokens': None, 'reason': 'OpenCode export has no output token count', 'session': new[0]}
    if info.get('cost') is None:
        return {'in_tokens': None, 'reason': 'OpenCode export has no cost', 'session': new[0]}
    _min = info.get('model') if isinstance(info.get('model'), dict) else {}
    _model = _min.get('id') or _min.get('modelID') or info.get('modelID') or info.get('modelId') \
        or (info.get('model') if isinstance(info.get('model'), str) else None)
    return {'in_tokens': tk.get('input'), 'out_tokens': tk.get('output'), 'cost': info.get('cost'),
            'model': _model, 'session': new[0]}


def parse_events(stdout_text):
    """THE RUN LINE'S EVENTS (T23a): `opencode run --format json` prints one JSON line an event
    ({"type", "timestamp" in ms, "sessionID", ...}). Returns (events, raw_lines): the parsed dicts and the exact
    event lines, which are SAVED to agents/<id>/run.json - never printed (the fleet repo is public)."""
    events, raw = [], []
    for line in str(stdout_text or '').splitlines():
        line = line.strip()
        if not line.startswith('{'):
            continue
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if isinstance(e, dict):
            events.append(e)
            raw.append(line)
    return events, raw


def said_text(events):
    """what the agent SAID: the text parts of the run's events, in order. This is the ONLY thing of a run that may
    reach the log (T23a: the log stays short and holds no raw event line, so a grep for an event type finds 0)."""
    out = []
    for e in events:
        if e.get('type') == 'text':
            raw = (e.get('part') or {}).get('text')
            if raw is None:
                continue
            t = str(raw).strip()
            if t:
                out.append(t)
    return '\n'.join(out)


KEYLIKE = re.compile(r'(?i)(sk-[A-Za-z0-9_-]{12,}|bearer\s+[A-Za-z0-9._-]{12,})')


def scrub_key(text, key):
    """a text of a round that is saved or printed, with the key's value replaced by <key> and anything key-like by
    <redacted>: run.json sits in the room folder the workflow uploads as the artifact of a PUBLIC repo, and a tool output
    can print the key (an agent running env). The room's own rule, as tools/hermes_room_try.py:486-505 scrubs its files."""
    text = str(text or '')
    if key:
        text = text.replace(key, '<key>')
    return KEYLIKE.sub('<redacted>', text)


def save_run(out, raw, key):
    """the run line's event lines appended to <out>/run.json, each scrubbed (scrub_key)"""
    if not out:
        return
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'run.json'), 'a', encoding='utf-8', newline='\n') as f:
        f.write(''.join(scrub_key(l, key).rstrip('\r\n') + '\n' for l in raw))


def step_usage_rows(events, agent, model, at):
    """ONE USAGE ROW A step_finish (T23a: X3's chat records are written from the run line's own counts): the step's
    tokens.input/output and cost as the provider reported them, its session id and its own time beside them; a step
    that carries no count keeps its row with None and the reason, never 0 (opus_boost 01:20Z). api_calls is None
    here; the caller puts the round's room-tool count on the round's last row."""
    rows = []
    for e in events:
        if e.get('type') != 'step_finish':
            continue
        part = e.get('part') or {}
        tk = part.get('tokens') or {}
        when = at
        ts = e.get('timestamp')
        if isinstance(ts, (int, float)) and ts > 0 and math.isfinite(ts):
            sec = ts / 1000.0 if ts > 1e11 else float(ts)       # event timestamps arrive in ms or in s: scale by magnitude
            when = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(sec))
        inp, outp, cost = tk.get('input'), tk.get('output'), part.get('cost')
        sess = e.get('sessionID') or part.get('sessionID')
        rows.append({'at': when, 'agent': agent, 'model': model, 'provider': 'opencode',
                     'in_tokens': inp if isinstance(inp, int) else None,
                     'out_tokens': outp if isinstance(outp, int) else None,
                     'cost': cost if isinstance(cost, (int, float)) else None,
                     'api_calls': None, 'hermes_session': sess,
                     'reason': None if isinstance(inp, int) and isinstance(outp, int)
                     else 'the step_finish event carries no token count'})
    return rows


SEAT_RULES = """# RULES FOR THIS SEAT (you MUST follow every line)
1. MUST put a number in every claim you submit; a claim with no number is refused.
2. MUST give a rule as a python block `def fire(df):` (numpy and pandas only, causal); df carries open, high, low, close, volume, bybit_close, basis_bps, funding, funding_bybit (NaN when a source is missing); the judge runs it.
3. MUST run your check on the candle sample before you submit, and say what it printed.
4. MUST NOT invent a file, a line or a quote; if you find nothing, say so in finish().
5. MUST submit ONE answer per task, then finish(task_id, 1-3 lines), then next_task().
6. If a tool errors twice, MUST state the error text exactly in finish() and take the next task.
"""


def seat_rules_on(agent):
    """X24 test (10-31): half the seats (even sum of the name's characters) get an AGENTS.md with MUST rules at the top; B4L_SEAT_RULES=0 turns it off, 1 gives it to all. A missing agent (None) has no rules."""
    if agent is None:
        return False
    mode = os.environ.get('B4L_SEAT_RULES', 'half')
    if mode in ('0', 'off'):
        return False
    return mode in ('1', 'all') or sum(map(ord, str(agent))) % 2 == 0


def config(model, room, agent, python, only=''):
    model = split_variant(model)[0] or 'opencode/muse-spark-1.3-contributor-free'
    env = {**H.runner_env(), 'B4L_ROOM': room, 'B4L_AGENT': agent}   # caller's room/agent win over the runner's
    env['B4L_MODEL'] = model             # the card rating's skip/prefer follow the model (a fallback re-runs config)
    if model in BIG_MODELS:            # the paced builder seat takes only the loop's heavy cards
        env['B4L_TIER'] = 'big'
    if only:
        env['B4L_ONLY'] = only                               # this agent takes only these task ids of the room
    return {
        '$schema': 'https://opencode.ai/config.json',
        'model': model,
        'small_model': model,             # the same model for titles and summaries: nothing else is called
        # the old-gate free tier and the Go plan answer the same account key (the opencode-go provider needs it named too)
        'provider': {'opencode': {'options': {'apiKey': '{env:OC_KEY}'}}, 'opencode-go': {'options': {'apiKey': '{env:OC_KEY}'}}},
        # no 'tools' and no 'permission' block: either one makes old gate refuse the free tier (see the docstring)
        'mcp': {'engine': {'type': 'local', 'command': [python, H.SERVER], 'enabled': True, 'environment': env}},
    }


def selftest():
    n = [0, 0]

    def check(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    sample = '\n'.join([
        json.dumps({'type': 'step_start', 'timestamp': 1760000000000, 'sessionID': 'ses_x', 'part': {'type': 'step-start'}}),
        json.dumps({'type': 'text', 'timestamp': 1760000001000, 'sessionID': 'ses_x',
                    'part': {'type': 'text', 'text': 'ANSWER: the agent said this.'}}),
        json.dumps({'type': 'step_finish', 'timestamp': 1760000002000, 'sessionID': 'ses_x',
                    'part': {'id': 'p1', 'sessionID': 'ses_x', 'messageID': 'm1', 'type': 'step-finish', 'reason': 'stop',
                             'cost': 0, 'tokens': {'input': 1234, 'output': 56, 'reasoning': 0, 'cache': {'read': 0, 'write': 0}}}}),
        json.dumps({'type': 'step_finish', 'timestamp': 1760000003500, 'sessionID': 'ses_x',
                    'part': {'id': 'p2', 'type': 'step-finish', 'reason': 'stop', 'cost': None, 'tokens': {}}}),
        'a line that is no event'])
    events, raw = parse_events(sample)
    check(len(events) == 4 and len(raw) == 4 and all(l.startswith('{') for l in raw),
          'the run line: one JSON line an event, saved as it came; a line that is no event is not saved (%d events, %d raw lines)'
          % (len(events), len(raw)))
    said = said_text(events)
    check(said == 'ANSWER: the agent said this.' and 'step_finish' not in said and '"type"' not in said,
          'only the agent\'s own words may reach the log: the text parts, in order, never a raw event line')
    check(said_text([e for e in events if e.get('type') != 'text']) == '',
          'plant: a round with no text part prints nothing at all (the raw events stay in run.json)')
    at = '2026-10-19T05:00:00Z'
    rows = step_usage_rows(events, 'a1', 'm1', at)
    exp1 = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(1760000002))
    check(len(rows) == 2
          and rows[0] == {'at': exp1, 'agent': 'a1', 'model': 'm1', 'provider': 'opencode', 'in_tokens': 1234,
                          'out_tokens': 56, 'cost': 0, 'api_calls': None, 'hermes_session': 'ses_x', 'reason': None}
          and rows[1]['in_tokens'] is None and rows[1]['out_tokens'] is None and rows[1]['cost'] is None
          and 'no token count' in (rows[1]['reason'] or ''),
          'one usage row a step_finish: the provider\'s own counts, its session and its own time; a step with no '
          'counts keeps the row with None and the reason, never 0')
    check(step_usage_rows([e for e in events if e.get('type') != 'step_finish'], 'a1', 'm1', at) == [],
          'plant: no step_finish, no usage row (the caller falls back to OpenCode\'s own export)')
    check(run_cmd('oc', '/ws', 'opencode-go/beam-free#max', 'hi', 2)[-1] == 'hi' and '--variant' not in run_cmd('oc', '/ws', 'opencode-go/beam-free#max', 'hi', 2)
          and run_cmd('oc', '/ws', 'opencode-go/beam-free#max', 'hi', 2)[7] == 'opencode-go/beam-free#max'
          and run_cmd('oc', '/ws', 'opencode-go/beam-free#max', 'hi', 1)[5] == 'opencode-go/beam-free'
          and config('opencode-go/kimi-k3.1-pro#max', '/r', 'a', 'py')['model'] == 'opencode-go/kimi-k3.1-pro'
          and 'opencode-go' in config('m', '/r', 'a', 'py')['provider']
          and LIMIT_RE.search('Error: 429 Too Many Requests') and LIMIT_RE.search('5-hour usage limit reached')
          and not LIMIT_RE.search('it answered the task'),
          'a Go plan model: -m provider/model, the effort as --variant, the opencode-go provider keyed, a limit read as a limit')
    check(run_cmd('oc', '/ws', 'm', 'hi', 2, session='ses_1') == ['oc', 'run', '--format', 'json', '--standalone', '--auto', '--session', 'ses_1', '-m', 'm', 'hi'],
          'a continued round names its session before the model (OpenCode 2 run --session)')
    check(run_cmd('oc', '/ws', 'm', 'hi', 2) == ['oc', 'run', '--format', 'json', '--standalone', '--auto', '-m', 'm', 'hi']
          and run_cmd('oc', '/ws', 'm', 'hi', 1) == ['oc', 'run', '--dir', '/ws', '-m', 'm', 'hi'],
          'the V2 round runs the RUN LINE (--format json, --standalone, --auto); V1 stays as it was')
    # engine, landing ENG-30: run.json is in the public artifact, so a key a tool output printed is saved scrubbed
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix='oc_room_try_')
    try:
        fake = 'nova0123456789abcdef0123456789xyz'
        lines = [json.dumps({'type': 'tool_use', 'part': {'state': {'output': 'OC_KEY=' + fake + '\nPATH=/usr/bin'}}}),
                 json.dumps({'type': 'text', 'part': {'text': 'my header was Bearer abcdefghijklmnopqrst'}})]
        save_run(os.path.join(tmp, 'a'), lines, fake)
        body = open(os.path.join(tmp, 'a', 'run.json'), encoding='utf-8').read()
        check(fake not in body and '<key>' in body and 'abcdefghijklmnopqrst' not in body and body.count('\n') == 2,
              'run.json is in the public artifact: a tool output that printed the key is saved with <key>, a bearer '
              'token with <redacted>, one line an event')
        keep = globals()['scrub_key']
        globals()['scrub_key'] = lambda text, key: str(text or '')
        try:
            save_run(os.path.join(tmp, 'b'), lines, fake)
            leaked = fake in open(os.path.join(tmp, 'b', 'run.json'), encoding='utf-8').read()
        finally:
            globals()['scrub_key'] = keep
        check(leaked, 'plant: with the scrub off the key reaches run.json, so the check above is the one that sees it')
        check(scrub_key('it said OC_KEY=' + fake, fake) == 'it said OC_KEY=<key>',
              'the agent\'s words printed to the public log go through the same scrub')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    # engine_helper 10-20 (BH7107): the room's server, and so its judge, is told the runner it runs on; none when none is set
    os.environ['B4L_RUNNER'] = '4'
    try:
        env_on = config('opencode/m-free', '/room', 'researcher-21', 'python3')['mcp']['engine']['environment']
    finally:
        os.environ.pop('B4L_RUNNER', None)
    env_off = config('opencode/m-free', '/room', 'researcher-21', 'python3')['mcp']['engine']['environment']
    check(env_on.get('B4L_RUNNER') == '4' and 'B4L_RUNNER' not in env_off,
          'the server\'s environment names the runner it runs on (B4L_RUNNER), and nothing when no runner is set')
    # the Go pace (11-02: the month only): a month 10-23 15:20 .. 11-23 15:20 (31 days); on 11-02 00:00 9.36 days are gone
    import calendar
    win = {'monthly': {'percent': 33, 'resetsAt': '2026-11-23T15:20:58.000Z'}}
    t0 = calendar.timegm((2026, 11, 2, 0, 0, 0))
    c = month_cap(win, t0)
    check(c is not None and 33.0 < c < 33.8, 'month_cap: (9.36 days gone + 1) of 31 = 33.4 %% (got %s)' % c)
    check(month_cap(win, t0 + 30 * 86400) == 100.0 and month_cap({}, t0) is None, 'month_cap: 100 %% by the end of the month; no window -> None')
    check(go_quota('opencode-go/deepseek-v4.1-flash#max') and not go_quota('opencode-go/beam-free') and not go_quota('opencode-go/iceman-contributor-free')
          and not go_quota('opencode/glm-5.3-flash-free'), 'go_quota: a paid Go model is paced; the Go free and old-gate free models never are')
    print('OPENCODE ROOM SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


def _ledger(path):
    """the room ledger's rows: blank or truncated lines (a judge killed mid-write) are skipped, never fatal"""
    if not os.path.exists(path):
        return []
    led = []
    for l in open(path, encoding='utf-8'):
        l = l.strip()
        if not l:
            continue
        try:
            led.append(json.loads(l))
        except ValueError:
            continue
    return led


def main():
    if '--selftest' in sys.argv:
        return selftest()
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--room', required=True)
    ap.add_argument('--agent', required=True)
    ap.add_argument('--key', required=True, help='the NAME of the OpenCode key (OC_KEY_<ACCOUNT> on a runner, OPENCODE_KEY_<ACCOUNT> in the vault)')
    ap.add_argument('--keys', default='', help='more key NAMEs, a comma list: a round the provider stops for a limit goes on with the next one held')
    ap.add_argument('--fallback', action='append', default=[], help='PROVIDER,KEYNAME,MODEL (repeat): when every key is stopped for a '
                    'limit, the same agent goes on with this model (the roster\'s fallback, as hermes_room_try.py takes it)')
    ap.add_argument('--model', default='opencode/muse-spark-1.3-contributor-free')
    ap.add_argument('--tasks', type=int, default=0, help='0 (default) = no count: task after task until the room has none for it; N = a score')
    ap.add_argument('--rounds', type=int, default=0, help='0 (default) = no cap: a round with no tool call still stops it')
    ap.add_argument('--minutes', type=float, default=0, help='a round\'s time; 0 (default) = no cap of ours (see --until)')
    ap.add_argument('--until', type=float, default=0, help='epoch seconds: the machine\'s own end (a runner\'s job window); 0 = none')
    ap.add_argument('--only', default='', help='task ids this agent may take, a comma list; default: any')
    ap.add_argument('--opencode', default=os.environ.get('B4L_OPENCODE') or 'opencode')
    ap.add_argument('--python', default=sys.executable)
    ap.add_argument('--out', default='')
    ap.add_argument('--log', default='')
    ap.add_argument('--presence', action='store_true')
    ap.add_argument('--show-config', action='store_true')
    a = ap.parse_args()
    if a.log:
        sys.stdout = H._Tee(a.log)
    room = os.path.abspath(a.room)
    out = os.path.abspath(a.out or os.path.join(room, 'agents', a.agent))
    ws = os.path.join(out, 'ws')
    cfg = config(a.model, room, a.agent, a.python, a.only)
    if a.show_config:
        print(json.dumps(cfg, indent=1))
        return 0
    names = [a.key] + [k for k in (a.keys or '').split(',') if k and k != a.key]
    held = [(n, H.key_value(n) or os.environ.get(n, '')) for n in names]
    held = [(n, v) for n, v in held if len(v) >= 16]
    if not held:
        print('no key named %s: nothing was run' % a.key)
        return 1
    ki = 0
    key = held[0][1]
    backups = []                                         # (key name, model): the roster's fallbacks this runner holds
    for spec in a.fallback:
        parts = [x.strip() for x in spec.split(',')]
        if len(parts) == 3 and parts[1] and parts[2]:
            backups.append((parts[1], parts[2]))
    free, said = old_gate_free(a.model, key)
    print('price: %s' % said)
    if not free:
        print('REFUSED: an agent runs only on a model that is free; nothing was run')
        return 1
    if go_quota(a.model):                                # 11-02: a paid Go seat (the strong builder) starts only inside the month's pace
        ok = False
        for kn, kv in held:                              # every held key gets its pace read before any refusal
            ok, why = go_paced(kv)
            print('Go plan seat %s on key %s: %s' % (a.model, kn, why), flush=True)
            if ok:
                key = kv
                break
        while not ok and backups:
            kn, fm = backups.pop(0)
            kv = H.key_value(kn) or os.environ.get(kn, '')
            if len(kv) < 16 or not go_paced(kv)[0] or not old_gate_free(fm, kv)[0]:
                continue
            ok, key, a.model = True, kv, fm
            print('the month is at its pace: this seat starts on its unlimited backup %s' % fm, flush=True)
            cfg = config(a.model, room, a.agent, a.python, a.only)
        if not ok:
            print('REFUSED: the Go plan is at its monthly pace and no free backup is held; nothing was run')
            return 1
    os.makedirs(ws, exist_ok=True)
    with open(os.path.join(ws, 'opencode.json'), 'w', encoding='utf-8') as f:
        json.dump(cfg, f, indent=1)
    if seat_rules_on(a.agent):
        with open(os.path.join(ws, 'AGENTS.md'), 'w', encoding='utf-8') as f:
            f.write(SEAT_RULES)
    env = H.child_env(os.environ)                       # minus every key and token (CC_TOK, CC_ENGINE_KEY, provider keys)
    for k in ('CLAUDECODE', 'CLAUDE_CODE_CHILD_SESSION', 'ANTHROPIC_BASE_URL'):
        env.pop(k, None)
    env.update(PYTHONIOENCODING='utf-8', OC_KEY=key)
    started = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())

    def left():
        """what this agent still owes the room (H.room_owes): --only ids, a score's count, or (no cap) the room's open tasks
        ITS MODEL MAY TAKE (11-05 finding 2): the tier-big seat of BIG_MODELS owes only the leader's [master] cards, and a
        limited seat owes only the heavy kinds, so a round is never sent AGAIN against a card next_task refuses."""
        tier = 'big' if split_variant(a.model)[0] in BIG_MODELS else 'limited'
        return H.room_owes(room, a.agent, a.tasks, started, a.only, a.model, tier)

    def called():
        p = os.path.join(room, 'tasks', 'calls.jsonl')
        return sum(1 for l in open(p, encoding='utf-8') if '"%s"' % a.agent in l) if os.path.exists(p) else 0

    # started through agent_screen.py by room_runner.py (see hermes_room_try.py): no prompt answer here, a message is the next round's first words
    screen_end = H.start_screen(room, a.agent, out) if H.screen_on() else (lambda: None)
    so = ''
    rnd = 0
    try:
        major = major_version(a.opencode)
    except RuntimeError as e:
        print('REFUSED: %s; nothing was run' % e, flush=True)
        return 1
    print('OpenCode %d' % major, flush=True)
    handoff_in = H.handoff_get(a.agent) if a.presence else ''
    if handoff_in:
        print('its handoff from its last runner: %d characters' % len(handoff_in), flush=True)
    sess = None                                          # the session the next round continues (B4L_OC_CONTINUE=0: a new one each round)
    keep_session = os.environ.get('B4L_OC_CONTINUE', '1') != '0'
    while a.rounds <= 0 or rnd < a.rounds:
        rnd += 1
        owes = left()
        if rnd > 1 and not owes:
            break
        lim = H.round_seconds(a.minutes, a.until)
        if lim is not None and lim <= 30 and a.until:
            print('the machine\'s window is ending: no new round')
            break
        n0 = called()
        wrap = as_agent_user if AGENT_USER else (lambda c: c)
        try:
            before = session_ids(a.opencode, env, wrap, ws)             # this round's sessions start from these
        except Exception:                                                # noqa: BLE001 - round_usage says why
            before = None
        if a.presence:
            H.presence(a.agent, a.model, 'working', 'room %s: %s' % (os.path.basename(room), 'taking tasks' if rnd == 1 else 'sent back to ' + shown(owes)))
        msg = round_message(out, rnd, a.tasks, owes, handoff_in)
        cmd = run_cmd(a.opencode, ws, a.model, msg, major, session=sess if (keep_session and rnd > 1) else None)
        continued = bool(keep_session and rnd > 1 and sess)
        if AGENT_USER:
            cmd = as_agent_user(cmd)
        print('%s start%s: agent %s (OpenCode CLI), model %s, room %s' % (
            time.strftime('%H:%M:%SZ', time.gmtime()), '' if rnd == 1 else ' AGAIN (round %d%s; left: %s)' % (
                rnd, ' of %d' % a.rounds if a.rounds > 0 else '', shown(owes)), a.agent, a.model, room), flush=True)
        t0 = time.time()
        live_line(os.path.join(out, 'cli_live.log'), 'round %d start: %s' % (rnd, a.model))
        rc, so, se = run_watched(cmd, env, ws, lim, live=os.path.join(out, 'cli_live.log'), key=key)
        if rc == 'STALL':
            print('it hung: no output for %d s; its last lines: %s' % (STALL_S, ' | '.join(
                ln.strip()[:160] for ln in (se.strip().splitlines() or ['(nothing on stderr)'])[-3:]).replace(key, '<key>')), flush=True)
        so = re.sub(r'\x1b\[[0-9;?]*[A-Za-z]', '', so or '')
        if rc in ('TIMEOUT', 'STALL'):
            stop_agent_user_procs(ws)
        if rc == 'STALL':
            print('it wrote nothing for %d s (a provider retrying a limit in silence): this round ends' % STALL_S, flush=True)
        # T23a: a V2 round's events are SAVED to agents/<id>/run.json, and only the agent's own words reach the log
        # (the fleet repo is public: no raw event line ever does); the usage rows come from the step_finish lines
        events, said = [], so
        if major >= 2:
            events, raw = parse_events(so)
            said = said_text(events)
            if raw:
                save_run(out, raw, key)                  # scrubbed: run.json goes into the public artifact
        print('%s end: rc %s, %.0f s, answer %d characters%s' % (time.strftime('%H:%M:%SZ', time.gmtime()), rc, time.time() - t0, len(said),
                                                              ' (the same session)' if continued else ''), flush=True)
        errs = ''
        for e in events:                                 # the provider's own words, so a note says WHY (10-25 03:50Z: the
            if isinstance(e, dict) and e.get('type') == 'error':   # notes read only "rc 1, answer 0 characters")
                er = e.get('error') if isinstance(e.get('error'), dict) else {}
                w = '%s (%s): %s' % (er.get('type') or '?', er.get('status') or '-', scrub_key(str(er.get('message') or er)[:200], key))
                errs += ' | ' + w
                print('its error: ' + w, flush=True)
        ids = sorted({e.get('sessionID') for e in events if isinstance(e, dict) and e.get('sessionID')})
        if continued and rc not in (0, 'TIMEOUT') and time.time() - t0 < 60:
            # the continued session failed at once (10-25 02:48Z, engine_helper: 12 agents ended rc 1 in 1-3 s on the
            # continued round, and the failure handed them to their fallback or stopped them): this agent goes on with a
            # fresh session every round for the rest of the window, and this round is done again from the first prompt
            keep_session, sess, rnd = False, None, 0
            print('the continued session failed (rc %s): fresh sessions from now on, this round again' % rc, flush=True)
            continue
        if continued and (rc not in (0,) or called() == n0):
            sess = None                                  # a continued round that failed or did nothing: the next starts fresh
        elif ids:
            sess = ids[-1]
        rows = step_usage_rows(events, a.agent, a.model, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
        if rows:
            rows[-1]['api_calls'] = called() - n0            # the round's room-tool calls ride on its last step
        else:
            u = round_usage(a.opencode, before, env, wrap, ws)   # no step_finish came: OpenCode's own export answers
            rows = [{'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'agent': a.agent,
                     'model': u.get('model') or a.model, 'provider': 'opencode', 'in_tokens': u.get('in_tokens'),
                     'out_tokens': u.get('out_tokens'), 'cost': u.get('cost'), 'api_calls': called() - n0,
                     'hermes_session': u.get('session'), 'reason': u.get('reason')}]
        os.makedirs(os.path.join(room, 'tasks'), exist_ok=True)
        with open(os.path.join(room, 'tasks', 'usage.jsonl'), 'a', encoding='utf-8', newline='\n') as f:
            for row in rows:
                f.write(json.dumps(row) + '\n')
        if said.strip():
            print('it said: ' + scrub_key(said.strip(), key)[-700:], flush=True)
        if se.strip() and rc not in (0, 'TIMEOUT'):
            print('stderr tail: ' + se.replace(key, '<key>').strip()[-300:], flush=True)
        if rc not in (0, 'TIMEOUT') or called() == n0:
            if LIMIT_RE.search(se + '\n' + said + errs) and ki + 1 < len(held):
                ki += 1
                key = held[ki][1]
                env['OC_KEY'] = key
                print('the provider stopped this key for now (a limit): the same agent goes on with key %s' % held[ki][0], flush=True)
                continue
            # a model that fails for ANY reason (not only a limit) hands the agent to its next fallback (10-24 22:55Z: in
            # the burn, opencode-go/deepseek-v4-pro and v4.1-flash ended in 1-2 s with rc 1 and no answer, and their
            # agents stopped for the rest of the window although a free fallback was set)
            while backups and (LIMIT_RE.search(se + '\n' + said + errs) or rc not in (0, 'TIMEOUT')
                               or (called() == n0 and time.time() - t0 < 120)):   # or no tool and over in 2 minutes
                kn, fm = backups.pop(0)
                kv = H.key_value(kn) or os.environ.get(kn, '')
                ok, why = old_gate_free(fm, kv) if len(kv) >= 16 else (False, 'key %s not held here' % kn)
                # a Go plan QUOTA model: only inside the pace. A Go free model (beam-free, iceman-contributor-free: cost 0,
                # outside the plan's windows) is not paced (11-02: iceman was paced by a 'beam-free' name match)
                if ok and go_quota(fm):
                    ok, why = go_paced(kv)
                    print('Go plan fallback %s: %s' % (fm, why), flush=True)
                if not ok:
                    print('fallback %s skipped: %s' % (fm, why), flush=True)
                    continue
                key, a.model = kv, fm
                sess = None                              # another model (or key): a new session
                env['OC_KEY'] = key
                cfg = config(a.model, room, a.agent, a.python, a.only)
                with open(os.path.join(ws, 'opencode.json'), 'w', encoding='utf-8') as f:
                    json.dump(cfg, f, indent=1)
                print('the first model cannot go on (%s): the same agent goes on with %s' % (
                    'a limit' if LIMIT_RE.search(se + '\n' + said + errs) else 'rc %s' % rc, fm), flush=True)
                break
            else:
                fm = None
            if fm:
                continue
        if rc == 'TIMEOUT' or called() == n0:
            print('it called no tool of the room in this round (or the machine\'s window ended): stopped (round %d)' % rnd)
            break
    screen_end()
    if a.presence:
        print('its handoff for its next runner: %s' % ('saved' if H.handoff_put(a.agent, H.handoff_text(room, a.agent, a.model, said[-1500:] if said else '', handoff_in))
                                                        else 'not saved'), flush=True)
        H.presence(a.agent, a.model, 'idle', 'room %s: its turn ended%s' % (os.path.basename(room), '' if not left() else '; left: ' + shown(left())))
    led = _ledger(os.path.join(room, 'ledger.jsonl'))
    for s in [x for x in led if x.get('agent') == a.agent]:
        print('  judge: %-10s %-8s %s s' % (s.get('task'), s.get('verdict'), s.get('seconds')))
    return 0


if __name__ == '__main__':
    sys.exit(main())
