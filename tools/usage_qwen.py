"""usage_qwen.py - the Qwen agents' month in calls and tokens, by model (SITE-58, engine 2026-10-18;
SITE-58b, atlas 2026-10-19: the Qwen agents moved to Hermes on 10-19, so the month is counted from BOTH records).

Two record sources on this computer, merged into one month:
* HERMES (the agents' harness since 10-19): %LOCALAPPDATA%/hermes/state.db and every profiles/<name>/state.db.
  Its table session_model_usage holds one row per (session, model, task) with api_call_count, input, output,
  cache-read, cache-write and reasoning tokens and first/last seen as unix seconds. A row whose life INTERSECTS
  the month counts whole; when its life reaches outside the month it is counted whole and said in `why`
  (no per-hour breakdown exists, and the tool never guesses one). Only the plan's rows count: a model that names
  qwen or a billing url on Aliyun's token-plan host; the rest (openrouter's deepseek, the admin's own readings)
  is not the Qwen month. Cache-read and cache-write tokens join tokens_in, because Qwen Code's input_token_count
  already carried the whole prompt, cache included; reasoning_tokens stay inside output_tokens (adding them twice
  would inflate the month). One row per (session, model, task): if the same key stands in two databases the fuller
  (more calls) is the record; the other is a stale copy.
* QWEN CODE (before the move): ~/B4L_Qwen/<agent>/.qwen/projects/*/chats/*.jsonl, one ui_telemetry event
  'qwen-code.api_response' per answered call and one 'qwen-code.api_error' per failed call.

The month's counts write engine/current/data/usage-qwen.json, the file the app's usage_qwen feed reads (apps/cc/
src/b4l_cc/feeds.py keeps schema, at, month, calls, tokens_in, tokens_out, by_model, console, state and why).

No key is read: the counts are our own records, and they count only the calls of the agents on this laptop. The plan's
balance is Alibaba's console's alone: console stays null until the admin's own reading is given (--console USED/OF),
and the app says the live balance is shown only in Alibaba's console.

THE PLAN'S OWN MONTH (SITE-58, site 2026-10-19): the plan's quota is not the calendar month. When it runs out, the
plan answers every agent HTTP 429 insufficient_quota, "Your token-plan 1-month quota has been exhausted. The quota will
reset at 10-19 16:00:00 UTC." (first on 10-19 at 08:28:01Z, atlas; every Qwen agent stopped). Hermes writes that answer
in each profile's logs (agent.log, errors.log). `plan` in the document is the month the plan itself names: it ends at
the newest reset the plan said and repeats month by month from there, with the plan calls counted inside it (Hermes
records) and `ran_out`, the newest month whose quota ran out: when, which agent first, which agents, until when. The
plan says its reset only when its quota runs out, so before the first such answer `plan` is null.

    python tools/usage_qwen.py                     the month as the feed would get it, printed
    python tools/usage_qwen.py --publish           and written to the hub (engine/current/data/usage-qwen.json)
    python tools/usage_qwen.py --month 2026-10 [--root DIR] [--hermes DIR] [--console USED/OF]
    python tools/usage_qwen.py --selftest           its rules and one plant for each, counted
"""
import argparse
import calendar
import glob
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import time
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

SCHEMA = 'b4l.usage_qwen/1'
SLUG = 'usage-qwen'
ANSWER, FAILED = 'qwen-code.api_response', 'qwen-code.api_error'


def qwen_root():
    return os.environ.get('B4L_QWEN_ROOT') or os.path.join(os.path.expanduser('~'), 'B4L_Qwen')


def hermes_home():
    """the harness home on this computer: %LOCALAPPDATA%/hermes, or the XDG one elsewhere; B4L_HERMES_ROOT wins"""
    env = os.environ.get('B4L_HERMES_ROOT')
    if env:
        return env
    lad = os.environ.get('LOCALAPPDATA')
    if lad:
        # the fleet's own rule is the PATH, not its existence: hermes_room_try.py:721 (default_home) and
        # the retired agent_cards_data (HERMES_HOME) both joined LOCALAPPDATA and 'hermes' with no test, and a missing folder
        # must not fall back to ~/.hermes - a DIFFERENT install, whose rows would then be counted as ours (forge 12-03,
        # row t_26120315003314140d).
        return os.path.join(lad, 'hermes')
    return os.path.join(os.path.expanduser('~'), '.hermes')


def hermes_dbs(root):
    """{agent: state.db} - the profiles' own databases and the home's (agent 'hermes' = the default profile)"""
    out = {}
    g = os.path.join(root, 'state.db')
    if os.path.isfile(g):
        out['hermes'] = g
    pdir = os.path.join(root, 'profiles')
    try:                                                        # finding 14: a root made of $HOME or * must not glob-match
        names = sorted(os.listdir(pdir))
    except OSError:
        names = []
    for name in names:
        p = os.path.join(pdir, name, 'state.db')
        if os.path.isfile(p):
            out[os.path.basename(name)] = p
    return out


def on_plan(model, base_url):
    """a row of OUR plan: the billing host is Aliyun's token-plan (*.aliyuncs.com), and that is ALL (engine's FIX
    57495 point 2): a qwen model reached through another provider, a free one on the fleet, is not the Token Plan.
    The billing_base_url column is what Hermes says it paid through. `model` is never the rule - it stands in the
    signature only as the selftest's plant seam, the way tail's --now stands (it proves a name-based filter is caught)."""
    return 'aliyuncs.com' in str(base_url or '').lower()


def read_baseline(path=None):
    """the fixed Qwen Code baseline (engine's FIX 57495 point 1): the last count of the hub before the agents'
    Qwen Code records left this computer. Default path ~/B4L/agents/engine/qwen_month/qwen_code_last_count_
    20261018T175056Z.json, B4L_QWEN_BASELINE or --baseline win. Its month ONLY gets these numbers - the chats' own
    calls after its time are lost with their records, which makes the month a lower bound and says so."""
    p = path or os.environ.get('B4L_QWEN_BASELINE') or os.path.join(
        os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'qwen_month', 'qwen_code_last_count_20261018T175056Z.json')
    try:
        d = json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError):
        return None, p
    if not isinstance(d, dict):                              # finding 15: a top-level list (or anything not a dict) is not a config
        return None, p

    def _norm_table(table):
        out = {}
        if not isinstance(table, dict):                      # findings 10/18/21: a list or other non-dict table is not a table
            return out
        for k, r in table.items():
            if isinstance(r, dict):
                out[k] = {'calls': _int(r.get('calls')), 'tokens_in': _int(r.get('tokens_in')),
                          'tokens_out': _int(r.get('tokens_out')), 'errors': _int(r.get('errors'))}
            else:                                            # a null or non-dict nested entry normalizes to zeroed counters
                out[k] = {'calls': 0, 'tokens_in': 0, 'tokens_out': 0, 'errors': 0}
        return out

    bm = d.get('by_model') or {}
    ba = d.get('by_agent') or {}
    fields = {'calls': _int(d.get('calls')), 'errors': _int(d.get('errors')),
              'tokens_in': _int(d.get('tokens_in')), 'tokens_out': _int(d.get('tokens_out')),
              'by_model': _norm_table(bm), 'by_agent': _norm_table(ba)}
    return {'month': str(d.get('month') or ''), 'at': str(d.get('at') or ''), 'fields': fields}, p


def month_span(month):
    """[start, end) as unix seconds for 'YYYY-MM' (UTC)"""
    y, _, m = month.partition('-')
    lo = calendar.timegm((int(y), int(m), 1, 0, 0, 0, 0, 0, 0))
    ny, nm = (int(y) + 1, 1) if int(m) == 12 else (int(y), int(m) + 1)
    return lo, calendar.timegm((ny, nm, 1, 0, 0, 0, 0, 0, 0))


QUOTA_GONE = '1-month quota has been exhausted'
RESET_SAID = re.compile(r'1-month quota has been exhausted\. The quota will reset at (\d{1,2})-(\d{1,2}) '
                        r'(\d{1,2}):(\d{2}):(\d{2}) UTC')
LOG_AT = re.compile(r'^(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2}):(\d{2})')
TS_ISO = re.compile(r'^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2}):(\d{2})(?:\.\d+)?(?:Z|([+-])(\d{2}):?(\d{2}))?$')


def ts_utc(ts):
    """a chat line's event.timestamp as a naive UTC string: '2026-12-01T00:30:00+03:00' -> '2026-11-30T21:30:00Z'.
    A timestamp with no zone is read as the UTC wall clock, as before. A line that cannot be read returns None (finding 9):
    an explicit offset is no longer bucketed by its raw wall digits."""
    m = TS_ISO.match(str(ts).strip())
    if not m:
        return None
    y, mo, d, h, mi, s = (int(g) for g in m.group(1, 2, 3, 4, 5, 6))
    epoch = calendar.timegm((y, mo, d, h, mi, s, 0, 0, 0))
    sign, oh, om = m.group(7), m.group(8), m.group(9)
    if sign:
        shift = int(oh) * 3600 + int(om) * 60
        epoch += -shift if sign == '+' else shift
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(epoch))


def iso(t):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))


def hermes_logs(root):
    """{agent: [log files]}: each profile's agent.log and errors.log with their rotated copies, and the home's
    ('hermes' = the default profile, as in hermes_dbs)"""
    out = {}
    for agent, d in [('hermes', os.path.join(root, 'logs'))] + [
            (os.path.basename(os.path.dirname(p)), p) for p in sorted(glob.glob(os.path.join(root, 'profiles', '*', 'logs')))]:
        fs = sorted(p for p in (glob.glob(os.path.join(d, 'agent.log*')) + glob.glob(os.path.join(d, 'errors.log*')))
                    if os.path.isfile(p))                    # an agent.log.d folder is not a log file (finding 1)
        if fs:
            out[agent] = fs
    return out


def local_epoch(y, mo, d, h, mi, s):
    """a Hermes log time (this computer's own clock; the line writes no zone) as unix seconds"""
    return int(time.mktime((y, mo, d, h, mi, s, 0, 0, -1)))


def quota_said(root=None):
    """the plan's own answers when its quota ran out, from the Hermes logs: [(at, agent, reset)] in unix seconds,
    oldest first, once per (at, agent). A line counts only with its own time at its start and the plan's sentence in it
    (a traceback line without a time is the same answer again). The reset's year is the answer's UTC year, the next one
    when that date has already passed (a December answer naming January)."""
    hits = set()
    for agent, files in hermes_logs(root or hermes_home()).items():
        for p in files:
            try:
                f = open(p, encoding='utf-8', errors='replace')
            except OSError:
                continue
            with f:
                for ln in f:
                    if QUOTA_GONE not in ln:
                        continue
                    t, r = LOG_AT.match(ln), RESET_SAID.search(ln)
                    if not t or not r:
                        continue
                    y, mo, d, h, mi, s = (int(x) for x in t.groups())
                    rm, rd, rh, rmi, rs = (int(x) for x in r.groups())
                    try:
                        at = local_epoch(y, mo, d, h, mi, s)
                        # finding 19: the answer is local and the reset is UTC - take the year from the answer's UTC
                        # instant, and the next one when that date has passed (a December answer naming January, or a
                        # reset a few hours ahead while the local clock is already in the next month)
                        ry = time.gmtime(at).tm_year
                        reset = calendar.timegm((ry, rm, rd, rh, rmi, rs, 0, 0, 0))
                        if reset < at:
                            reset = calendar.timegm((ry + 1, rm, rd, rh, rmi, rs, 0, 0, 0))
                    except (OverflowError, ValueError):
                        continue
                    hits.add((at, agent, reset))
    return sorted(hits)


def add_months(t, k):
    """unix seconds t moved k whole months in UTC, keeping its day and time (a day past the month's end is its last)"""
    g = time.gmtime(t)
    y, m = divmod(g.tm_mon - 1 + k, 12)
    y, m = g.tm_year + y, m + 1
    return calendar.timegm((y, m, min(g.tm_mday, calendar.monthrange(y, m)[1]), g.tm_hour, g.tm_min, g.tm_sec, 0, 0, 0))


def unix(s):
    return calendar.timegm(time.strptime(s, '%Y-%m-%dT%H:%M:%SZ'))


def plan_span(reset, now):
    """the plan's own month around `now`: [start, end) in unix seconds, from a reset the plan named (unix seconds),
    which repeats month by month both ways"""
    k = 0
    while add_months(reset, k - 1) > now:
        k -= 1
    while add_months(reset, k) <= now:
        k += 1
    return add_months(reset, k - 1), add_months(reset, k)


def ran_out(hits):
    """the newest plan month whose quota ran out: {at, first, agents, until} (the first answer of that month, its agent,
    every agent the plan stopped, and the reset it named); None when it never ran out here"""
    if not hits:
        return None
    resets = [h[2] for h in hits if h[2] is not None and h[2] == h[2]]   # findings 4, 17, 20: a None or NaN reset is no reset
    if not resets:
        return None
    until = max(resets)
    mine = [h for h in hits if h[2] == until]
    if not mine:
        return None
    first = min(mine, key=lambda h: h[0])               # key by the answer timestamp h[0], not the agent tuple
    return {'at': iso(first[0]), 'first': first[1], 'agents': sorted({h[1] for h in mine}), 'until': iso(until)}


def kept_path():
    """where the publisher keeps the newest ran_out, so the plan's month outlives the logs it was read from"""
    env = os.environ.get('B4L_QWEN_KEPT')
    if env:
        return env
    home = os.path.expanduser('~')
    if not os.path.isabs(home):                              # finding 4: HOME='' made expanduser('') => a cwd-relative path
        home = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(home, 'B4L', 'agents', 'engine', 'qwen_month', 'plan_ran_out.json')


def read_kept(path=None):
    """the kept ran_out, or None when there is none or it is not one (a hand-edited or half-written file)"""
    try:
        with open(path or kept_path(), encoding='utf-8') as f:
            d = json.load(f)
        unix(d['at'])                            # both must read as times: strptime raises otherwise
        unix(d['until'])
    except (OSError, ValueError, TypeError, KeyError):
        return None
    if not isinstance(d.get('first'), str) or not isinstance(d.get('agents'), list):
        return None
    return {'at': d['at'], 'first': d['first'], 'agents': [str(a) for a in d['agents']], 'until': d['until']}


def keep(out, path=None):
    """write ran_out to the kept file when it differs from the one kept and names the same reset or a newer one (more
    agents stopped in the same month update it; an older month never replaces a newer); the publisher only. True when
    written."""
    if not out:
        return False
    old = read_kept(path)
    if old and (old == out or out['until'] < old['until']):
        return False
    p = path or kept_path()
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False)
    _safe_replace(tmp, p)
    return True


def keep_row(hit, row):
    """dedupe one (session, model, task) seen in two databases: the row with the MORE calls is the record
    (Hermes updates the row as a session lives; a smaller one is a stale copy), never both"""
    return row if hit is None or row['calls'] > hit['calls'] else hit


def read_hermes(month, root=None, span=None):
    """the month's plan calls from the Hermes records: (fields, read, straddles). One row per (session, model,
    task); a key seen in two databases keeps the row with the more calls, never both. span = [start, end) in unix
    seconds instead of the calendar month (the plan's own month)."""
    root = root or hermes_home()
    dbs = hermes_dbs(root)
    lo, hi = span or month_span(month)
    best = {}
    rows_read = 0
    for agent, path in dbs.items():
        try:
            con = sqlite3.connect('file:%s?mode=ro' % path.replace('\\', '/'), uri=True)
        except sqlite3.Error:
            continue
        try:
            cur = con.execute('select session_id, model, task, api_call_count, input_tokens, output_tokens,'
                              ' cache_read_tokens, cache_write_tokens, billing_base_url, first_seen, last_seen'
                              ' from session_model_usage')
            for sid, model, task, calls_i, tin, tout, cr, cw, url, seen0, seen1 in cur:
                rows_read += 1
                if not on_plan(model, url):
                    continue
                if (seen1 or 0) < lo or (seen0 or 0) >= hi:      # the row's life never touched the month
                    continue
                key = (sid, str(model or ''), str(task or ''))
                row = {'model': str(model or 'model not said'), 'agent': agent,
                       'calls': max(0, int(calls_i or 0)), 'tin': max(0, int(tin or 0)) + max(0, int(cr or 0))
                       + max(0, int(cw or 0)), 'tout': max(0, int(tout or 0)),
                       'straddle': (seen0 or 0) < lo or (seen1 or 0) >= hi}
                best[key] = keep_row(best.get(key), row)
        except sqlite3.Error:                                    # no such table, a locked file: the source says none
            pass
        finally:
            con.close()
    calls = tin = tout = straddles = 0
    by_model, by_agent = {}, {}
    for row in best.values():
        calls += row['calls']
        tin += row['tin']
        tout += row['tout']
        straddles += 1 if row['straddle'] else 0
        m = by_model.setdefault(row['model'], {'calls': 0, 'tokens_in': 0, 'tokens_out': 0, 'errors': 0})
        a = by_agent.setdefault(row['agent'], {'calls': 0, 'tokens_in': 0, 'tokens_out': 0, 'errors': 0})
        for r in (m, a):
            r['calls'] += row['calls']
            r['tokens_in'] += row['tin']
            r['tokens_out'] += row['tout']
    fields = {'calls': calls, 'errors': 0, 'tokens_in': tin, 'tokens_out': tout, 'by_model': by_model, 'by_agent': by_agent}
    return fields, {'dbs': len(dbs), 'rows': rows_read}, straddles


def chat_files(root):
    """{agent: [chat files]} for every agent folder under root that has Qwen Code chats; an empty root is no scan at all"""
    if not root:
        return {}                       # finding 8: an empty root glob would walk the current working directory
    out = {}
    for d in sorted(glob.glob(os.path.join(root, '*', '.qwen', 'projects', '*', 'chats'))):
        agent = os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(d)))))
        out.setdefault(agent, []).extend(sorted(glob.glob(os.path.join(d, '*.jsonl'))))
    return out


def _int(x):
    try:
        return max(0, int(x))
    except (TypeError, ValueError):
        return 0


def read_month(month, root=None, after=''):
    """the month's calls of every agent's chats: (doc fields, counts of what was read). after = the fixed baseline's time
    (ISO, UTC): a call at or before it is in the baseline already, so it is counted there and not here (read's 'in_baseline')"""
    root = root or qwen_root()
    files = chat_files(root)
    seen = set()
    calls = errors = tin = tout = 0
    by_model, by_agent = {}, {}
    lines = skipped = in_base = 0
    for agent, fs in files.items():
        for p in fs:
            with open(p, encoding='utf-8', errors='replace') as f:
                for ln in f:
                    lines += 1
                    try:
                        o = json.loads(ln)
                    except ValueError:
                        skipped += 1
                        continue
                    if not isinstance(o, dict) or o.get('type') != 'system' or o.get('subtype') != 'ui_telemetry':
                        continue
                    ui = (o.get('systemPayload') or {}).get('uiEvent') or {}
                    name = ui.get('event.name')
                    if name not in (ANSWER, FAILED):
                        continue
                    ts = ts_utc(ui.get('event.timestamp') or o.get('timestamp') or '')
                    if ts is None:
                        skipped += 1
                        continue
                    if ts[:7] != month:
                        continue
                    if after and ts[:19] <= after[:19]:     # the baseline holds it (engine, landing SITE-58b)
                        in_base += 1
                        continue
                    key = (o.get('sessionId'), ui.get('response_id') or o.get('uuid'), name)
                    if key in seen:
                        continue
                    seen.add(key)
                    model = str(ui.get('model') or 'model not said')
                    m = by_model.setdefault(model, {'calls': 0, 'tokens_in': 0, 'tokens_out': 0, 'errors': 0})
                    a = by_agent.setdefault(agent, {'calls': 0, 'tokens_in': 0, 'tokens_out': 0, 'errors': 0})
                    if name == FAILED:
                        errors += 1
                        m['errors'] += 1
                        a['errors'] += 1
                        continue
                    i, x = _int(ui.get('input_token_count')), _int(ui.get('output_token_count'))
                    calls, tin, tout = calls + 1, tin + i, tout + x
                    for r in (m, a):
                        r['calls'] += 1
                        r['tokens_in'] += i
                        r['tokens_out'] += x
    fields = {'calls': calls, 'errors': errors, 'tokens_in': tin, 'tokens_out': tout, 'by_model': by_model, 'by_agent': by_agent}
    read = {'agents': len(files), 'files': sum(len(v) for v in files.values()), 'lines': lines, 'skipped': skipped,
            'in_baseline': in_base}
    return fields, read


def merge(into, src):
    """add one source's fields into the other's, cell by cell, same shapes"""
    into['calls'] += src['calls']
    into['errors'] += src['errors']
    into['tokens_in'] += src['tokens_in']
    into['tokens_out'] += src['tokens_out']
    for table in ('by_model', 'by_agent'):
        dst = into[table]
        for name, r in src[table].items():
            hit = dst.setdefault(name, {'calls': 0, 'tokens_in': 0, 'tokens_out': 0, 'errors': 0})
            for f in ('calls', 'tokens_in', 'tokens_out', 'errors'):
                hit[f] += r[f]


def plan_part(hermes=None, now=None, base=None, kept_file=None):
    """the plan's own month (see THE PLAN'S OWN MONTH above): {start, end, calls, tokens_in, tokens_out, by_agent,
    ran_out, why}, or None before the plan has named its reset on this computer. Counted from the Hermes records only:
    the Qwen Code chats left this computer, and the fixed baseline is a calendar month's count that cannot be cut."""
    now = time.time() if now is None else now
    out, kept = ran_out(quota_said(hermes)), read_kept(kept_file)
    src = 'the agents\' logs'
    if kept and (out is None or kept['until'] > out['until']):  # the logs rotated past it: the kept answer stands
        out, src = kept, 'the kept answer (%s)' % (kept_file or kept_path()).replace(os.path.expanduser('~'), '~')
    if out is None:
        return None
    span = plan_span(unix(out['until']), now)
    fields, hread, straddles = read_hermes('', hermes, span)
    short = ''
    if base and base.get('at') and base['at'] > iso(span[0]):
        short = ('; the Qwen Code calls before %s are not in it (their records left this computer), so it is a lower '
                 'bound' % base['at'])
    why = ('the month the plan itself names: its answer to %s at %s said "the quota will reset at %s" (read from %s); '
           'it repeats month by month from there. Counted from the Hermes records (%d databases, %d rows read; %d rows '
           'of a session that reaches outside the month counted whole)%s' % (
               out['first'], out['at'], out['until'], src, hread['dbs'], hread['rows'], straddles, short))
    return {'start': iso(span[0]), 'end': iso(span[1]), 'calls': fields['calls'], 'tokens_in': fields['tokens_in'],
            'tokens_out': fields['tokens_out'], 'by_agent': fields['by_agent'], 'ran_out': out, 'why': why}


def document(month=None, root=None, console=None, hermes=None, baseline=None, now=None, kept_file=None):
    """the feed's document for the month (UTC; default this month): the fixed Qwen Code baseline, the Hermes
    records since the 10-19 move, and any Qwen Code chats still standing on this computer - one month, three
    records, no call twice (each lives in the one harness that made it); and `plan`, the plan's own month.
    now = unix seconds (the selftest's seam; default the clock)."""
    now = time.time() if now is None else now
    at = iso(now)
    month = month or at[:7]
    base, bpath = read_baseline(baseline)
    applies = bool(base) and base['month'] == month
    fields, read = read_month(month, root, base['at'] if applies else '')
    hfields, hread, straddles = read_hermes(month, hermes)
    merge(fields, hfields)
    bound = ''
    if applies:
        merge(fields, base['fields'])
        bound = 'Qwen Code to %s + Hermes since (%d chat calls at or before it are in the baseline, counted once); ' % (
            base['at'], read['in_baseline'])
    elif base is None:
        bound = 'the saved Qwen Code baseline does not stand at %s: the month is missing its pre-Hermes part; ' % (
            bpath.replace(os.path.expanduser('~'), '~'))
    else:                                                   # finding 11: a baseline that stands but names another month
        bound = ('the saved baseline stands at %s, not %s: the month is missing its pre-Hermes part; ' % (base['month'], month))
    doc = {'schema': SCHEMA, 'at': at, 'month': month, **fields, 'console': console}
    home = (hermes or hermes_home()).replace(os.path.expanduser('~'), '~')
    if not read['files'] and not hread['dbs'] and not applies:
        doc.update(state='none', why='no Qwen record of either harness stands on this computer '
                                     '(no chats under %s, no Hermes database under %s)' % (
                                         (root or qwen_root()).replace(os.path.expanduser('~'), '~'), home))
    else:
        doc.update(state='ok', why='counted from the agents\' own records on this computer: %d Hermes databases '
                                    '(%d rows read), %d Qwen Code chat files (%d lines, %d not read); %d rows of a '
                                    'session that reaches outside the month counted whole; %sQwen Code calls made '
                                    'after the baseline left with their records, so the month is a lower bound; '
                                    'calls of the plan made elsewhere are not in them' % (
                                        hread['dbs'], hread['rows'], read['files'], read['lines'], read['skipped'],
                                        straddles, bound))
    doc['plan'] = plan_part(hermes, now, base, kept_file)
    return doc


def console_of(text):
    """--console USED/OF (the admin's own reading of Alibaba's console, by hand): {credits_used, of, at}.
    A blank is no reading (None); anything else that is not USED/OF of numbers is a usage error naming what it wanted."""
    s = str(text or '').strip()
    if not s:
        return None
    used, sep, of = s.partition('/')
    if not sep:
        raise ValueError("--console expects USED/OF (e.g. '1200/5000'), got %r" % s)
    try:
        used_f = float(used)
        of_f = float(of) if of else None
    except ValueError:
        raise ValueError("--console expects numbers in USED/OF (e.g. '1200/5000'), got %r" % s) from None
    return {'credits_used': used_f, 'of': of_f, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}


PUBLISH_WAITS = (5, 15)   # JOB-USAGE-QWEN: the seconds before the 2nd and 3rd try when the hub is not reached


class HubUnreached(Exception):
    """the hub was not reached on any try (DNS or connect); its words are the last try's reason"""


def publish(doc, api=None, sleep=time.sleep, waits=PUBLISH_WAITS):
    """write the document to the hub as engine/current/data/usage-qwen.json (no history); returns its rel.
    JOB-USAGE-QWEN (doctor 11-05): every red run of the usage_qwen job was this one call failing to reach the hub,
    'urllib.error.URLError: <urlopen error [Errno 11001] getaddrinfo failed>' - the laptop's DNS dropping for seconds
    (11-04 09:44Z, 11-05 02:16Z and 02:48Z, the runner's own probe passing a few seconds later) while the month itself
    was already counted. So a hub not REACHED (URLError that is not an HTTP answer, or a socket error) is tried again
    after each of `waits`; an HTTP answer (the hub said no) is never retried. Every try failing raises HubUnreached:
    the run still ends red (exit 1), with one line naming the reason, not a traceback."""
    if api is None:
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import fleet_lanes as F
        api = F.api
    import urllib.error
    body = {'type': 'data', 'slug': SLUG, 'ext': 'json', 'title': 'The Qwen month: the Token Plan in calls and tokens',
            'history': False, 'body': json.dumps(doc, ensure_ascii=False)}
    why = ''
    for i in range(len(waits) + 1):
        if i:
            sleep(waits[i - 1])
        try:
            r = api('/api/artifacts', body, who='engine') or {}
        except urllib.error.HTTPError:
            raise                                    # the hub answered: its answer is the result, never a retry
        except (urllib.error.URLError, OSError) as e:
            why = str(getattr(e, 'reason', '') or e)
            continue
        return r.get('rel') or ''
    raise HubUnreached('the hub was not reached in %d tries (%s)' % (len(waits) + 1, why))


_ON_PLAN, _KEEP_ROW, _MONTH_SPAN, _READ_BASELINE = on_plan, keep_row, month_span, read_baseline
_PLAN_SPAN, _RAN_OUT, _READ_HERMES = plan_span, ran_out, read_hermes


def selftest():
    t = tempfile.mkdtemp(prefix='usage_qwen_')
    ok = []
    env_kept = os.environ.get('B4L_QWEN_KEPT')
    os.environ['B4L_QWEN_KEPT'] = os.path.join(t, 'kept_default', 'plan_ran_out.json')   # never the publisher's file

    def check(name, cond):
        ok.append(bool(cond))
        print('  %s %s' % ('ok  ' if cond else 'FAIL', name))

    try:
        def chat(agent, rows):
            d = os.path.join(t, 'qwen', agent, '.qwen', 'projects', 'c--x-workspace', 'chats')
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, 's1.jsonl'), 'w', encoding='utf-8') as f:
                for r in rows:
                    f.write((r if isinstance(r, str) else json.dumps(r)) + '\n')

        def ev(name, ts, model, i, o, rid, sid='s1'):
            return {'type': 'system', 'subtype': 'ui_telemetry', 'sessionId': sid, 'uuid': rid + '-u', 'timestamp': ts,
                    'systemPayload': {'uiEvent': {'event.name': name, 'event.timestamp': ts, 'model': model,
                                                  'input_token_count': i, 'output_token_count': o, 'response_id': rid}}}
        chat('titan', [ev(ANSWER, '2026-10-19T00:00:01Z', 'qwen3.8-max', 100, 10, 'r1'),          # after the baseline (10-18 17:50:56Z)
                       ev(ANSWER, '2026-10-19T00:00:01Z', 'qwen3.8-max', 100, 10, 'r1'),          # the same call twice: once
                       ev(FAILED, '2026-10-19T01:00:00Z', 'qwen3.8-max', 0, 0, 'r2'),
                       ev(ANSWER, '2026-09-30T23:59:59Z', 'qwen3.8-max', 999, 999, 'r0'),        # last month: not counted
                       {'type': 'assistant', 'usageMetadata': {'promptTokenCount': 100}},        # the same call's message: not a second one
                       'not json'])
        chat('atlas', [ev(ANSWER, '2026-10-19T10:00:00Z', 'qwen3.8-flash', 50, 5, 'r9', 's2')])

        def db(path, rows):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            con = sqlite3.connect(path)
            con.execute('create table session_model_usage (session_id text, model text, billing_provider text,'
                        ' billing_base_url text, billing_mode text, task text, api_call_count integer,'
                        ' input_tokens integer, output_tokens integer, cache_read_tokens integer,'
                        ' cache_write_tokens integer, reasoning_tokens integer, estimated_cost_usd real,'
                        ' actual_cost_usd real, cost_status text, cost_source text, first_seen real, last_seen real)')
            for sid, model, url, task, c, i, o, cr, f0, f1 in rows:
                con.execute('insert into session_model_usage values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                            (sid, model, 'custom', url, '', task, c, i, o, cr, 0, 0, 0.0, 0.0, '', '', f0, f1))
            con.commit()
            con.close()

        PLAN = 'https://token-plan.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1'
        OATH = 'https://openrouter.ai/api/v1/'
        bf = os.path.join(t, 'baseline.json')
        json.dump({'schema': SCHEMA, 'at': '2026-10-18T17:50:56Z', 'month': '2026-10', 'calls': 3, 'errors': 0,
                   'tokens_in': 300, 'tokens_out': 30,
                   'by_model': {'qwen3.8-max': {'calls': 3, 'tokens_in': 300, 'tokens_out': 30, 'errors': 0}},
                   'by_agent': {}}, open(bf, 'w', encoding='utf-8'))
        OCT10 = calendar.timegm((2026, 10, 10, 8, 0, 0, 0, 0, 0))
        OCT12 = calendar.timegm((2026, 10, 12, 8, 0, 0, 0, 0, 0))
        SEP25 = calendar.timegm((2026, 9, 25, 8, 0, 0, 0, 0, 0))
        SEP01 = calendar.timegm((2026, 9, 1, 8, 0, 0, 0, 0, 0))
        SEP30 = calendar.timegm((2026, 9, 30, 20, 0, 0, 0, 0, 0))
        OCT05 = calendar.timegm((2026, 10, 5, 8, 0, 0, 0, 0, 0))
        h = os.path.join(t, 'hermes')
        db(os.path.join(h, 'state.db'), [
            ('sess-deep', 'deepseek/deepseek-chat', OATH, '', 4, 28805, 390, 25984, OCT10, OCT12),                # another plan, IN the month
            ('sess-both', 'qwen3.8-flash', PLAN, '', 9, 900, 90, 1000, OCT10, OCT12)])                          # the FULLER copy
        db(os.path.join(h, 'profiles', 'atlas', 'state.db'), [
            ('sess-both', 'qwen3.8-flash', PLAN, '', 5, 500, 50, 0, OCT10, OCT12),                              # the stale copy
            ('sess-a', 'qwen3.8-max', PLAN, '', 20, 2000, 200, 1500, SEP25, OCT05),
            ('sess-b', 'qwen3.8-flash', PLAN, '', 7, 700, 70, 0, SEP01, SEP30),                                 # last month only
            ('sess-c', 'qwen3.8-flash', PLAN, 'title_generation', 1, 317, 316, 0, OCT10, OCT12),
            ('sess-qother', 'qwen3.8-max', OATH, '', 6, 600, 60, 0, OCT10, OCT12)])                             # a qwen name through ANOTHER host: not the plan

        doc = document('2026-10', os.path.join(t, 'qwen'), hermes=h, baseline=bf)
        # hermes part alone: sess-both 9 calls (1900 in with cache, 90 out) + sess-a 20 (3500 in, 200 out)
        # + sess-c 1 (317 in, 316 out) = 30 calls, 5717 in, 606 out; the Qwen Code chats add 2 calls, 150 in, 15 out;
        # the fixed baseline adds its 3 (300 in, 30 out) to ITS month: 35 calls, 6167 in, 651 out
        check('both sources and the fixed baseline count, each call once',
              doc['calls'] == 35 and doc['tokens_in'] == 5717 + 150 + 300 and doc['tokens_out'] == 606 + 15 + 30
              and doc['errors'] == 1)
        check('another plan and a qwen name through another host never join the Qwen month',
              'deepseek/deepseek-chat' not in doc['by_model'] and doc['by_model']['qwen3.8-flash']['calls'] == 11
              and doc['by_model']['qwen3.8-max']['calls'] == 24)      # 20 hermes + 1 chat + 3 baseline, not + 6
        check('the baseline adds itself to its month only',
              document('2026-08', os.path.join(t, 'qwen'), hermes=h, baseline=bf)['calls'] == 0)
        check('the month says its lower bound in words',
              'Qwen Code to 2026-10-18T17:50:56Z + Hermes since' in doc['why'] and 'lower bound' in doc['why'])
        check('the same key in two databases keeps the fuller row (9), not both and not 5',
              doc['by_agent']['hermes']['calls'] == 9 and doc['by_agent']['atlas']['calls'] == 21 + 1)
        check('cache-read tokens count as input, as Qwen Code already carried them',
              doc['by_model']['qwen3.8-max']['tokens_in'] == 2000 + 1500 + 100 + 300)   # + the baseline's 300
        check('a month with no rows of its own counts nothing, whatever the files',
              document('2026-08', os.path.join(t, 'qwen'), hermes=h, baseline=bf)['calls'] == 0)
        check('the straddle is said, never guessed away', '1 rows of a' in doc['why'])
        empty = document('2026-10', os.path.join(t, 'nobody'), hermes=os.path.join(t, 'nowhere'),
                         baseline=os.path.join(t, 'nobase.json'))
        check('no records of either harness: state none', empty['state'] == 'none' and empty['calls'] == 0
              and empty['by_model'] == {})
        nob = document('2026-10', os.path.join(t, 'qwen'), hermes=h, baseline=os.path.join(t, 'nobase.json'))
        check('a baseline that does not stand is SAID, and the count loses its pre-Hermes part',
              'does not stand' in nob['why'] and nob['calls'] == 32)
        # engine, landing (review of ddb583188): the sentence is published, so its path says ~ for the home folder
        check('the missing baseline is named with ~ for the home folder, never the folder itself',
              os.path.expanduser('~') not in nob['why'] and '~' in nob['why'])
        # a chat line at or before the baseline's time is IN the baseline: once, not twice; a line after it counts
        chat2 = os.path.join(t, 'qwen2', 'titan', '.qwen', 'projects', 'c--x-workspace', 'chats')
        os.makedirs(chat2, exist_ok=True)
        with open(os.path.join(chat2, 's1.jsonl'), 'w', encoding='utf-8') as f:
            f.write(json.dumps(ev(ANSWER, '2026-10-18T17:00:00.250Z', 'qwen3.8-max', 40, 4, 'rb1', 'sb')) + '\n')
            f.write(json.dumps(ev(ANSWER, '2026-10-18T17:50:56.900Z', 'qwen3.8-max', 40, 4, 'rb2', 'sb')) + '\n')
            f.write(json.dumps(ev(ANSWER, '2026-10-18T18:00:00Z', 'qwen3.8-max', 40, 4, 'rb3', 'sb')) + '\n')
        twice = document('2026-10', os.path.join(t, 'qwen2'), hermes=os.path.join(t, 'nowhere'), baseline=bf)
        check('a chat line at or before the baseline is not counted twice: the baseline 3 + the one line after it',
              twice['calls'] == 4 and twice['tokens_in'] == 300 + 40)
        alone =document('2026-10', os.path.join(t, 'nobody'), hermes=os.path.join(t, 'nowhere'), baseline=bf)
        check('the baseline alone: its 3 calls and state ok', alone['calls'] == 3 and alone['state'] == 'ok')
        c = console_of('120/500')
        check('the console reading keeps USED/OF', c['credits_used'] == 120.0 and c['of'] == 500.0 and c['at'].endswith('Z'))
        check('never a key name or value in the document',
              not any(k in json.dumps(doc).lower() for k in ('api_key', 'token_plan_api', 'bearer')))

        # THE PLAN'S OWN MONTH (SITE-58, site): the plan's answers in the Hermes logs name its reset
        def log(agent, name, lines):
            d = os.path.join(h, 'profiles', agent, 'logs')
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, name), 'a', encoding='utf-8') as f:
                f.write(''.join(ln + '\n' for ln in lines))

        def said(y, mo, d, hh, mi, s, reset='10-19 16:00:00'):
            return ('%04d-%02d-%02d %02d:%02d:%02d,098 WARNING [s1] agent.conversation_loop: API call failed summary=HTTP '
                    '429: Your token-plan 1-month quota has been exhausted. The quota will reset at %s UTC.' % (
                        y, mo, d, hh, mi, s, reset))
        log('atlas', 'agent.log', [
            said(2026, 9, 18, 10, 0, 0, '09-19 16:00:00'),               # the month before: an older answer
            said(2026, 10, 19, 3, 28, 1),
            "openai.RateLimitError: Error code: 429 - {'error': {'message': 'Your token-plan 1-month quota has been "
            "exhausted. The quota will reset at 10-19 16:00:00 UTC.'}}"])  # a traceback line, no time: not an answer
        log('titan', 'errors.log', [said(2026, 10, 19, 3, 47, 59)])
        log('titan', 'agent.log', ['2026-10-19 03:40:00,001 WARNING [s2] HTTP 429: rate limit exceeded, retry in 5 s'])
        NOV02 = calendar.timegm((2026, 11, 2, 8, 0, 0, 0, 0, 0))
        db(os.path.join(h, 'profiles', 'titan', 'state.db'), [
            ('sess-new', 'qwen3.8-max', PLAN, '', 4, 400, 40, 0, NOV02, NOV02 + 600)])          # the next plan month
        kf = os.path.join(t, 'kept', 'plan_ran_out.json')
        R = calendar.timegm((2026, 10, 19, 16, 0, 0, 0, 0, 0))
        OUT = {'at': iso(local_epoch(2026, 10, 19, 3, 28, 1)), 'first': 'atlas', 'agents': ['atlas', 'titan'],
               'until': '2026-10-19T16:00:00Z'}

        def plan_at(stamp, hermes=h, kept_file=kf):
            return document('2026-10', os.path.join(t, 'qwen'), hermes=hermes, baseline=bf, now=unix(stamp),
                            kept_file=kept_file)['plan']
        p = plan_at('2026-10-19T12:00:00Z')
        check('the plan names its own month from its answer, never the calendar month',
              p['start'] == '2026-09-19T16:00:00Z' and p['end'] == '2026-10-19T16:00:00Z')
        check('its quota ran out: the first answer, every agent it stopped, until its reset; an older month, another '
              '429 and a traceback line are not this answer', p['ran_out'] == OUT)
        # 9 (sess-both) + 20 (sess-a) + 7 (sess-b, from 09-01: reaches outside, counted whole and said) + 1 (sess-c)
        check('the plan month counts its own span (37 calls), says the straddle and the lower bound before the move',
              p['calls'] == 37 and '1 rows of a session' in p['why'] and 'lower bound' in p['why']
              and p['tokens_in'] == 1900 + 3500 + 700 + 317)
        p2 = plan_at('2026-11-03T00:00:00Z')
        check('after the reset the next month counts only its own calls, and keeps the last ran-out as history',
              p2['start'] == '2026-10-19T16:00:00Z' and p2['end'] == '2026-11-19T16:00:00Z' and p2['calls'] == 4
              and p2['ran_out'] == OUT and 'lower bound' not in p2['why'])
        p3 = plan_at('2026-12-25T00:00:00Z')
        check('it repeats month by month: on 12-25 the month is 12-19 to 01-19',
              p3['start'] == '2026-12-19T16:00:00Z' and p3['end'] == '2027-01-19T16:00:00Z')
        dec = os.path.join(t, 'hermes_dec')
        os.makedirs(os.path.join(dec, 'profiles', 'atlas', 'logs'))
        with open(os.path.join(dec, 'profiles', 'atlas', 'logs', 'agent.log'), 'w', encoding='utf-8') as f:
            f.write(said(2026, 12, 30, 9, 0, 0, '01-19 16:00:00') + '\n')
        check('a December answer naming January resets next year',
              [x[2] for x in quota_said(dec)] == [calendar.timegm((2027, 1, 19, 16, 0, 0, 0, 0, 0))])
        check('no answer from the plan yet: plan is null, never a guessed month',
              plan_at('2026-10-19T12:00:00Z', os.path.join(t, 'nowhere')) is None)
        check('the publisher keeps the answer once; the same answer and an older month never rewrite it',
              keep(OUT, kf) and not keep(dict(OUT), kf)
              and not keep(dict(OUT, until='2026-09-19T16:00:00Z', at='2026-09-18T15:00:00Z'), kf))
        gone = plan_at('2026-10-19T12:00:00Z', os.path.join(t, 'nowhere'))
        check('the kept answer outlives the logs: the same month, named as kept',
              gone is not None and gone['ran_out'] == OUT and gone['start'] == '2026-09-19T16:00:00Z'
              and 'the kept answer' in gone['why'] and gone['calls'] == 0)

        # plants: one fault made in memory per rule - the checks above must notice every one
        NOKEPT = os.path.join(t, 'kept_none.json')                 # the plan's plants: the logs alone, no kept answer
        try:
            globals()['plan_span'] = lambda reset, now: month_span(iso(now)[:7])     # the calendar month again
            p7 = plan_at('2026-10-19T12:00:00Z', kept_file=NOKEPT)['start'] != '2026-09-19T16:00:00Z'
        finally:
            globals()['plan_span'] = _PLAN_SPAN
        check('plant calendar: the calendar month instead of the plan\'s IS caught', p7)
        try:
            globals()['ran_out'] = lambda hits: _RAN_OUT([x for x in hits if x[2] == min(y[2] for y in hits)])
            p8 = plan_at('2026-10-19T12:00:00Z', kept_file=NOKEPT)['ran_out'] != OUT
        finally:
            globals()['ran_out'] = _RAN_OUT
        check('plant oldest: taking the older month\'s answer IS caught', p8)
        try:
            globals()['read_hermes'] = lambda month, root=None, span=None: _READ_HERMES(month or '2026-10', root)
            p9 = plan_at('2026-10-19T12:00:00Z', kept_file=NOKEPT)['calls'] != 37
        finally:
            globals()['read_hermes'] = _READ_HERMES
        check('plant span: counting the calendar month inside the plan\'s IS caught', p9)
        try:
            globals()['on_plan'] = lambda m, u: True
            p1 = 'deepseek/deepseek-chat' in document('2026-10', os.path.join(t, 'qwen'), hermes=h,
                                                      baseline=bf)['by_model']
        finally:
            globals()['on_plan'] = _ON_PLAN
        check('plant filter: letting another plan through IS caught', p1)
        try:
            globals()['on_plan'] = lambda m, u: 'qwen' in str(m).lower() or 'aliyuncs.com' in str(u).lower()
            p5 = document('2026-10', os.path.join(t, 'qwen'), hermes=h, baseline=bf)['calls'] != 35
        finally:
            globals()['on_plan'] = _ON_PLAN
        check('plant name-rule: counting a qwen name through another host IS caught', p5)
        try:
            globals()['read_baseline'] = lambda path=None: (None, os.devnull)
            p6 = document('2026-10', os.path.join(t, 'qwen'), hermes=h, baseline=bf)['calls'] != 35
        finally:
            globals()['read_baseline'] = _READ_BASELINE
        check('plant baseline: dropping the fixed count IS caught', p6)
        try:
            globals()['keep_row'] = lambda hit, row: row        # the LAST row wins: the stale 5 beats the live 9
            p2 = document('2026-10', os.path.join(t, 'qwen'), hermes=h, baseline=bf)['calls'] != 35
        finally:
            globals()['keep_row'] = _KEEP_ROW
        check('plant dedupe: taking the thinner row IS caught', p2)
        try:
            globals()['month_span'] = lambda m: (0, 2 ** 62)    # no month window at all
            p3 = document('2026-10', os.path.join(t, 'qwen'), hermes=h, baseline=bf)['calls'] != 35
        finally:
            globals()['month_span'] = _MONTH_SPAN
        check('plant month: counting outside the window IS caught', p3)

        # JOB-USAGE-QWEN: a hub not reached is tried again; an HTTP answer is not; every try down is one HubUnreached
        import urllib.error

        def fake_api(answers):
            calls = []

            def api(path, data=None, who='engine'):
                calls.append((path, who))
                a = answers[len(calls) - 1]
                if isinstance(a, Exception):
                    raise a
                return a
            return api, calls
        slept = []
        dns = urllib.error.URLError(OSError(11001, 'getaddrinfo failed'))
        api, calls = fake_api([dns, {'rel': 'engine/current/data/usage-qwen.json'}])
        check('publish: a DNS drop on the first try is tried again and the second try publishes',
              publish({'m': 1}, api=api, sleep=slept.append) == 'engine/current/data/usage-qwen.json'
              and len(calls) == 2 and slept == [5])
        slept = []
        api, calls = fake_api([dns, dns, dns, {'rel': 'x'}])
        try:
            publish({'m': 1}, api=api, sleep=slept.append)
            down = ''
        except HubUnreached as e:
            down = str(e)
        check('publish: three tries all down raise HubUnreached naming the reason, after waits 5 and 15, no 4th try',
              'not reached in 3 tries' in down and 'getaddrinfo failed' in down and slept == [5, 15] and len(calls) == 3)
        slept = []
        api, calls = fake_api([urllib.error.HTTPError('u', 403, 'Forbidden', {}, None), {'rel': 'x'}])
        try:
            publish({'m': 1}, api=api, sleep=slept.append)
            said = None
        except urllib.error.HTTPError as e:
            said = e.code
        check('publish: an HTTP answer from the hub is never retried', said == 403 and len(calls) == 1 and slept == [])
        api, calls = fake_api([dns, {'rel': 'x'}])
        try:
            p4 = publish({'m': 1}, api=api, sleep=lambda s: None, waits=()) == 'x'
        except HubUnreached:
            p4 = False
        check('plant publish: with no retry (waits=()) the DNS drop IS a failed run', not p4)
    finally:
        shutil.rmtree(t, ignore_errors=True)
        if env_kept is None:
            os.environ.pop('B4L_QWEN_KEPT', None)
        else:
            os.environ['B4L_QWEN_KEPT'] = env_kept
    good = sum(ok)
    print('usage_qwen selftest %s (%d of %d)' % ('PASS' if good == len(ok) else 'FAIL', good, len(ok)))
    return 0 if good == len(ok) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--month', default='', help='YYYY-MM (UTC); default this month')
    ap.add_argument('--root', default='', help="the Qwen agents' folder (default B4L_QWEN_ROOT or ~/B4L_Qwen)")
    ap.add_argument('--hermes', default='', help='the Hermes home (default B4L_HERMES_ROOT, else LOCALAPPDATA/hermes)')
    ap.add_argument('--console', default='', help="the admin's own reading of Alibaba's console: USED/OF credits")
    ap.add_argument('--baseline', default='', help='the fixed Qwen Code count (default B4L_QWEN_BASELINE or '
                                                   '~/B4L/agents/engine/qwen_month/qwen_code_last_count_*.json)')
    ap.add_argument('--kept', default='', help="the plan's newest ran-out answer, kept by --publish (default "
                                               'B4L_QWEN_KEPT or ~/B4L/agents/engine/qwen_month/plan_ran_out.json)')
    ap.add_argument('--publish', action='store_true', help='write the document to the hub (and keep the plan\'s answer)')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    doc = document(a.month or None, a.root or None, console_of(a.console) if a.console else None, a.hermes or None,
                   a.baseline or None, kept_file=a.kept or None)
    print(json.dumps({k: doc[k] for k in ('month', 'calls', 'errors', 'tokens_in', 'tokens_out', 'state', 'why')}, ensure_ascii=False))
    for m, r in sorted(doc['by_model'].items()):
        print('  %-24s %6d calls %12d tokens in %10d out %4d failed' % (m, r['calls'], r['tokens_in'], r['tokens_out'], r['errors']))
    p = doc['plan']
    print('plan: %s' % ('not named yet (the plan names its month only when its quota runs out)' if p is None else
                        '%s to %s, %d calls, %d tokens in, %d out; ran out %s' % (
                            p['start'], p['end'], p['calls'], p['tokens_in'], p['tokens_out'],
                            'never here' if not p['ran_out'] else '%s (%s first; %s), until %s' % (
                                p['ran_out']['at'], p['ran_out']['first'], ', '.join(p['ran_out']['agents']),
                                p['ran_out']['until']))))
    if a.publish:
        try:
            rel = publish(doc)
        except HubUnreached as e:
            print('published NOTHING: %s' % e)
            return 1
        print('published %s' % (rel or 'NOTHING: the hub did not confirm'))
        if rel and p and p.get('ran_out'):   # finding 13: a plan that never ran out has nothing to keep
            kept = keep(p['ran_out'], a.kept or None)
            if kept is not False:            # finding 1: a keep that wrote but returns None is not a failure
                print('kept the plan\'s answer: ran out %s, until %s' % (p['ran_out']['at'], p['ran_out']['until']))
        return 0 if rel else 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
