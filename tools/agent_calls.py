"""agent_calls.py - model requests per hour for every agent on this laptop, read from each harness's own log (engine, 11-04).

The admin's goal, item 2: know "what agents and how much api calls we can do per agents in an hour to keep the fleet
alive 24 hours". The seats' calls are counted by fleet_hour from the runners' tables; the agents on harnesses
(OpenCode, Hermes, dsh) are not seats and were counted by hand once (FLEET_PLAN_1104). This reads them every time,
read-only, and says per agent: the last hour, the best hour today, and today's total.

One model request is: an assistant message in OpenCode's session_message table (~/B4L_OpenCode/<agent>/data/opencode/
opencode.db), an assistant message in Hermes's messages table (~/AppData/Local/hermes/profiles/<agent>/state.db), or
one step/start record in a dsh session log (~/.dsh/sessions/*/*/session.v3.jsonl.zstd, forge).

    python tools/agent_calls.py            one line per agent
    python tools/agent_calls.py --json
    python tools/agent_calls.py --write [path]   the live page's calls file (CALLS-FILE below), by hour, key and provider
    python tools/agent_calls.py --write [path] --cache [cache]   the same file, only moved sources read (METERS-CACHE)
    python tools/agent_calls.py --selftest
"""
import calendar
import collections
import copy
import glob
import json
import os
import sqlite3
import sys
import threading
import time
import types

import net_retry                     # CALLS-DNS (11-28): importing it installs the fleet's DNS-GUARD, so EVERY name lookup in
                                    # this process (the two hub reads too) is bounded by a helper thread, not by urlopen
try:  # REPLACE-SAFE (engine 11-23): a reader's lock on Windows never kills the pass
    from state_io import replace as _safe_replace
except ImportError:  # copied alone (the box): the bare replace, as before
    _safe_replace = os.replace

HOME = os.path.expanduser('~')
OPENCODE = os.path.join(HOME, 'B4L_OpenCode')
HERMES = os.path.join(HOME, 'AppData', 'Local', 'hermes', 'profiles')
DSH = os.path.join(HOME, '.dsh', 'sessions')
DSH_AGENT = 'forge'                  # the one agent on dsh (agent_ctl: forge, harness dsh)
WORK_MIN = 30                        # an hour with at least this many requests is a working hour (quiet hours: 1-46, FLEET_PLAN_1104)
QWEN_AGENTS = os.path.join(HOME, 'B4L_CommandCenter', 'qwen_agents.py')   # site's roster of the Hermes agents


def _ro(path):
    return sqlite3.connect('file:%s?mode=ro' % path.replace(os.sep, '/'), uri=True, timeout=10)


def _secs(t):
    t = float(t)
    return t / 1000.0 if t > 1e12 else t


def opencode_times(db, since):
    c = _ro(db)
    try:
        q = "select time_created from session_message where type = 'assistant' and time_created >= ?"
        return [_secs(t) for (t,) in c.execute(q, (since * 1000,))]
    finally:
        c.close()


def hermes_times(db, since):
    c = _ro(db)
    try:
        return [_secs(t) for (t,) in c.execute("select timestamp from messages where role = 'assistant' and timestamp >= ?", (since,))]
    finally:
        c.close()


def _step_times(raw, since):
    """the step/start times at or after `since` in decoded dsh session text"""
    out = []
    for ln in raw.splitlines():
        if '"step/start"' not in ln:
            continue
        try:
            t = _secs(json.loads(ln).get('time') or 0)
        except ValueError:
            continue
        if t >= since:
            out.append(t)
    return out


def dsh_times(root, since):
    import zstandard
    out = []
    for p in glob.glob(os.path.join(root, '*', '*', 'session.v3.jsonl.zstd')):
        if os.path.getmtime(p) < since:
            continue
        with open(p, 'rb') as f:
            raw = zstandard.ZstdDecompressor().stream_reader(f).read().decode('utf-8', 'replace')
        out.extend(_step_times(raw, since))
    return out


def hermes_roster(path=QWEN_AGENTS):
    """the Hermes agents that are still on the fleet: the keys of site's qwen_agents.AGENTS (read with ast, never imported).
    A retired agent (titan, 11-04 16:2xZ) keeps its profile folder, so the folder alone is no proof of a live agent.
    None when the file cannot be read: then every profile counts."""
    import ast
    try:
        tree = ast.parse(open(path, encoding='utf-8').read())
    except (OSError, SyntaxError, ValueError):
        return None
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == 'AGENTS' for t in node.targets) \
                and isinstance(node.value, ast.Dict):
            return {k.value for k in node.value.keys if isinstance(k, ast.Constant)}
    return None


def agents(opencode=OPENCODE, hermes=HERMES, dsh=DSH, roster=QWEN_AGENTS):
    """[(agent, harness, reader)] for every agent whose log exists and that is not retired"""
    out = []
    for d in sorted(glob.glob(os.path.join(opencode, '*', 'data', 'opencode', 'opencode.db'))):
        out.append((d.split(os.sep)[-4], 'opencode', lambda s, d=d: opencode_times(d, s)))
    live = hermes_roster(roster)
    for d in sorted(glob.glob(os.path.join(hermes, '*', 'state.db'))):
        name = d.split(os.sep)[-2]
        if name.startswith('zz'):                     # zzfb*: throwaway probe profiles
            continue
        if live is None or name in live:
            out.append((name, 'hermes', lambda s, d=d: hermes_times(d, s)))
    if os.path.isdir(dsh):
        out.append((DSH_AGENT, 'dsh', lambda s: dsh_times(dsh, s)))
    return out


def summary(times, now):
    """{'last_hour', 'best_hour', 'today'} from request times (UTC day of now)"""
    day0 = now - now % 86400
    hours = collections.Counter(int(t // 3600) for t in times if t >= day0)
    return {'last_hour': sum(1 for t in times if now - 3600 <= t <= now),
            'best_hour': max(hours.values()) if hours else 0,
            'today': sum(hours.values())}


def read(now=None, found=None):
    now = now or time.time()
    since = now - now % 86400 - 3600
    rows = []
    for name, harness, reader in (found if found is not None else agents()):
        try:
            s = summary(reader(since), now)
        except Exception as e:  # noqa: BLE001 (one unreadable log never stops the panel)
            s = {'error': '%s %s' % (type(e).__name__, str(e)[:80])}
        rows.append(dict(agent=name, harness=harness, **s))
    return rows


def day_hours(times, day0):
    """the 24 hourly counts of one UTC day (day0 = its first second)"""
    h = [0] * 24
    for t in times:
        if day0 <= t < day0 + 86400:
            h[int((t - day0) // 3600)] += 1
    return h


def read_day(day, found=None, work=WORK_MIN):
    """one full UTC day ('YYYY-MM-DD') per agent: total, the 24 hours, best hour, working hours (>= work requests) and the
    mean of a working hour - the day budget the goal's item 2 asks for, from a day that is over"""
    import calendar
    day0 = calendar.timegm(time.strptime(day, '%Y-%m-%d'))
    rows = []
    for name, harness, reader in (found if found is not None else agents()):
        try:
            h = day_hours(reader(day0), day0)
        except Exception as e:  # noqa: BLE001
            rows.append({'agent': name, 'harness': harness, 'error': '%s %s' % (type(e).__name__, str(e)[:80])})
            continue
        wk = [x for x in h if x >= work]
        rows.append({'agent': name, 'harness': harness, 'day': day, 'total': sum(h), 'best_hour': max(h), 'working_hours': len(wk),
                     'working_mean': round(sum(wk) / len(wk)) if wk else 0, 'hours': h})
    return rows


def day_line(r):
    if 'error' in r:
        return 'agent %-10s %-8s unreadable: %s' % (r['agent'], r['harness'], r['error'])
    return 'agent %-10s %-8s %s: %5d requests, %2d working hours (mean %s), best hour %3d | %s' % (
        r['agent'], r['harness'], r['day'], r['total'], r['working_hours'], float(r['working_mean']), r['best_hour'],
        ' '.join('%d' % x for x in r['hours']))


def line(r):
    if 'error' in r:
        return 'agent %-10s %-8s unreadable: %s' % (r['agent'], r['harness'], r['error'])
    return 'agent %-10s %-8s %4d requests last hour, best hour %4d, today %5d' % (
        r['agent'], r['harness'], r['last_hour'], r['best_hour'], r['today'])


class _IdentityDecompressor(object):
    """the stand-in for zstandard when the package is not installed: the fixture is written as plain bytes, so returning
    the opened file itself is faithful to dsh_times (it only calls .stream_reader(f).read()). The same stand-in the
    fleet's kill sandbox uses, tools/test_kill_agent_calls_63_g6.py:10-15."""

    def stream_reader(self, f):
        return f


def _zstd_fixture(path, body):
    """write `body` at `path` as a zstd stream the way dsh_times reads it, on a machine WITH and WITHOUT zstandard (the
    fleet's kill sandbox has none: tools/test_kill_agent_calls_63_g6.py:11). Without the package it writes the payload
    plainly and installs _IdentityDecompressor in sys.modules for the duration, returning the token the caller must hand
    back to _zstd_restore. A plant that needs an optional package must not turn a green baseline red on a machine that
    lacks it: a red baseline kills no mutant, and the plant's survivor then hides (review of 0c0d3d46, 11-17 H1)."""
    try:
        import zstandard as z                          # the real frame when the package is there
        with open(path, 'wb') as f, z.ZstdCompressor().stream_writer(f) as w:
            w.write(body)
        return None
    except (ImportError, AttributeError):              # missing, or a stand-in module that carries no compressor
        pass
    with open(path, 'wb') as f:                        # plainly: the reader gets an identity stream below
        f.write(body)
    shim = sys.modules.get('zstandard')
    if shim is not None and hasattr(shim, 'ZstdDecompressor'):
        return None                                    # a stand-in is already installed (the kill sandbox's pytest fixture)
    standin = types.ModuleType('zstandard')
    standin.ZstdDecompressor = _IdentityDecompressor
    sys.modules['zstandard'] = standin
    return standin


def _zstd_restore(token):
    """undo _zstd_fixture: only the module it installed itself is removed, never one a test put there."""
    if token is not None and sys.modules.get('zstandard') is token:
        sys.modules.pop('zstandard', None)


def selftest():
    import tempfile
    d = tempfile.mkdtemp(prefix='agent_calls_')
    now = 1793800000.0                                 # 2026-11-04T15:46:40Z
    oc = os.path.join(d, 'oc', 'opencode1', 'data', 'opencode')
    os.makedirs(oc)
    c = sqlite3.connect(os.path.join(oc, 'opencode.db'))
    c.execute('create table session_message (id text, session_id text, type text, seq int, time_created int, time_updated int, data text)')
    for i, t in enumerate([now - 100, now - 200, now - 4000, now - 90000]):
        c.execute('insert into session_message values (?, ?, ?, ?, ?, ?, ?)', ('m%d' % i, 's', 'assistant', i, int(t * 1000), 0, '{}'))
    c.execute('insert into session_message values (?, ?, ?, ?, ?, ?, ?)', ('u', 's', 'user', 9, int((now - 50) * 1000), 0, '{}'))
    c.commit()
    c.close()
    hm = os.path.join(d, 'hm', 'titan')
    os.makedirs(hm)
    os.makedirs(os.path.join(d, 'hm', 'zzfb1'))
    c = sqlite3.connect(os.path.join(hm, 'state.db'))
    c.execute('create table messages (id integer primary key, role text, timestamp real)')
    c.executemany('insert into messages (role, timestamp) values (?, ?)', [('assistant', now - 10), ('tool', now - 20), ('assistant', now - 7200)])
    c.commit()
    c.close()
    os.makedirs(os.path.join(d, 'hm', 'retired1'))
    open(os.path.join(d, 'hm', 'retired1', 'state.db'), 'w').close()
    roster = os.path.join(d, 'qwen_agents.py')
    with open(roster, 'w', encoding='utf-8') as f:
        f.write('AGENTS = {\n    # a comment\n    "titan": ("m", "M", "high"),\n}\n')
    found = agents(os.path.join(d, 'oc'), os.path.join(d, 'hm'), os.path.join(d, 'none'), roster)
    ok = 0
    assert [(a, h) for a, h, _ in found] == [('opencode1', 'opencode'), ('titan', 'hermes')], found; ok += 1   # zz and retired left out
    assert hermes_roster(os.path.join(d, 'missing.py')) is None and len(agents(os.path.join(d, 'oc'), os.path.join(d, 'hm'), os.path.join(d, 'none'), os.path.join(d, 'missing.py'))) == 3; ok += 1   # no roster: every profile
    rows = {r['agent']: r for r in read(now, found)}
    assert rows['opencode1'] == {'agent': 'opencode1', 'harness': 'opencode', 'last_hour': 2, 'best_hour': 2, 'today': 3}, rows; ok += 1
    assert rows['titan']['last_hour'] == 1 and rows['titan']['today'] == 2, rows; ok += 1   # a tool message is no request
    day0 = now - now % 86400                           # 2026-11-04T00:00Z
    d = read_day('2026-11-04', [('a', 'dsh', lambda s: [day0 + 10, day0 + 20, day0 + 3600 * 5] + [day0 + 7200 + i for i in range(30)] + [day0 - 5, day0 + 86400])], work=30)[0]
    assert d['total'] == 33 and d['hours'][0] == 2 and d['hours'][2] == 30 and d['hours'][5] == 1 and d['working_hours'] == 1 and d['working_mean'] == 30, d; ok += 1   # the day's edges are out
    bad = read(now, [('x', 'opencode', lambda s: 1 / 0)])[0]
    assert bad['error'].startswith('ZeroDivisionError') and 'unreadable' in line(bad); ok += 1   # one bad log never stops it
    # PLANT (:64, kills the survivor `getmtime(p) < since` -> `<=`): a session file whose mtime EQUALS since is still read -
    # the skip is for OLDER files, and every fixture until now was minutes away from the boundary.
    # `d` is a dict from here on (read_day reassigns it), so the plant gets its own root.
    # The fixture goes through _zstd_fixture, so this plant also runs where zstandard is missing (see its docstring).
    pd = tempfile.mkdtemp(prefix='agent_calls_plant_')
    ds = os.path.join(pd, 'p', 'q')
    os.makedirs(ds)
    sp = os.path.join(ds, 'session.v3.jsonl.zstd')
    token = _zstd_fixture(sp, (json.dumps({'type': 'step/start', 'time': now + 10}) + '\n').encode('utf-8'))
    try:
        os.utime(sp, (now, now))
        eq = dsh_times(pd, os.path.getmtime(sp))       # the file's OWN mtime as `since`: equal, not older
    finally:
        _zstd_restore(token)
    assert eq == [now + 10], eq; ok += 1
    # PLANT (:289, kills the survivor `account (\d)` -> `(\d+)`): a two-digit account keeps BOTH digits in the key NAME -
    # every roster fixture so far named a one-digit account, so the truncation had never been fed.
    rp = os.path.join(pd, 'agent_ctl_roster.py')
    with open(rp, 'w', encoding='utf-8') as f:
        f.write("AGENTS = [\n    _a('nova12', 'opencode', 'free fleet: account 12', port=4105),\n]\n")
    got_key = seat_key('nova12', 'opencode-go', ctl_tables(rp))
    assert got_key == 'OC_KEY_A12', got_key; ok += 1
    # CALLS-DNS (11-28, t_26112806450237be58): urlopen's timeout never bounds the DNS lookup - on the slow link one run
    # hung ~9 min (killed 06:10:53Z). The devices read must run in a ~5 s bounded thread, and a lookup that never returns
    # must end in about 5 s WITH the last devices list kept, never blank the phones.
    real_read_devices, real_hub_read = globals()['_read_devices'], globals()['_hub_read']
    globals()['_read_devices'] = lambda: (time.sleep(30), {'fresh': {'model': 'new'}})[1]
    globals()['_hub_read'] = lambda rel: {}
    try:
        t0 = time.time()
        _, devs_p, _, why_p = phone_sources({'kept': {'model': 'a word'}})
        took_p = time.time() - t0
    finally:
        globals()['_read_devices'], globals()['_hub_read'] = real_read_devices, real_hub_read
    assert 4.5 <= took_p <= 6.5 and devs_p == {'kept': {'model': 'a word'}} and any(w.startswith('devices:') for w in why_p), \
        (took_p, devs_p, why_p); ok += 1
    # CALLS-DNS: the written table carries the devices list, so the NEXT failed read keeps it across processes (a round
    # trip through a real file, the way a periodic --write run and the run after it would).
    tp = os.path.join(pd, 'calls_devices.json')
    tdev = calls_table(now, [('a', 'opencode', lambda s: [], lambda raw: '')],
                       phones={'rank': {}, 'devices': {'ph': {'model': 'w'}}, 'routes': [], 'why': []})
    write_calls(tp, tdev)
    assert tdev['devices'] == {'ph': {'model': 'w'}} and kept_devices(tp) == {'ph': {'model': 'w'}}, \
        (tdev.get('devices'), kept_devices(tp)); ok += 1
    print('AGENT_CALLS SELFTEST: %d of %d' % (ok, ok))
    return 0


# CALLS-FILE (site 11-15, engine's GRILL 75567 item 3): the live page's Fleet, Providers, Models and At work clocks read
# every agent's model requests by hour, key and provider. The runner rooms' tables that fed them ended 11-14; each harness
# keeps its own record, so this writes it once a round to CALLS_OUT:
#   {"at": ISO, "hours": 24, "agents": [{agent, harness, requests} | {agent, harness, error}],
#    "devices": {name: {"model": word}},   # the last devices list, kept across a failed read
#    "rows": [{agent, harness, key, provider, hour: 'YYYY-MM-DDTHH' (UTC), requests}]}
# A request is what read() counts (an assistant message; a dsh step). Its provider is the harness's own word for it
# (OpenCode: the message's providerID; Hermes: the session's billing base URL, else the profile's), in the feed's provider
# names. Its key is a key NAME, never a value: the seat's own Go plan key for opencode-go, else agent_ctl's route for that
# provider (HELPER_CHAIN, DAY_ROUTES), a Hermes profile's one key name in its config.yaml, '' when no record says.
# "agents" lists every agent read, so an agent with no request is a true 0 and an unreadable log says so.
CALLS_OUT = os.path.join(HOME, 'B4L', 'agents', 'engine', 'agent_calls.json')
AGENT_CTL = os.path.join(HOME, 'B4L_CommandCenter', 'agent_ctl.py')
CALLS_HOURS = 24
PROVIDER_HOSTS = (('opencode.ai', 'opencode-go'), ('orcarouter.ai', 'orca'), ('nvidia.com', 'nvidia'), ('openrouter.ai', 'openrouter'),
                  ('nousresearch.com', 'nous'), ('deepseek.com', 'deepseek'), ('aliyuncs.com', 'alibaba'),
                  ('googleapis.com', 'google'), ('vercel', 'vercel'))
PROVIDER_PREFIX = (('opencode', 'opencode-go'), ('oc-', 'opencode-go'), ('sa-oc-', 'opencode-go'), ('orca', 'orca'), ('nvidia', 'nvidia'),
                   ('deepseek', 'deepseek'), ('openrouter', 'openrouter'), ('or-', 'openrouter'), ('nous', 'nous'),
                   ('google', 'google'), ('gemini', 'google'), ('vercel', 'vercel'))


def provider_id(raw):
    """an OpenCode providerID, a dsh route name or a base URL, in the feed's provider names (provider_limits, key_table)"""
    s = str(raw or '').strip().lower()
    for host, p in PROVIDER_HOSTS:
        if host in s:
            return p
    for pre, p in PROVIDER_PREFIX:
        if s.startswith(pre):
            return p
    return s


def ctl_tables(path=AGENT_CTL):
    """agent_ctl's roster and key routes, read with ast (never imported): {'roster': {name: (harness, what)},
    'go_key': {agent: key name}, 'routes': {provider: key name}, 'launch_key': {OpenCode agent: key name}}; each part
    empty when its file cannot be read"""
    import ast
    out = {'roster': {}, 'go_key': {}, 'routes': {}}
    try:
        tree = ast.parse(open(path, encoding='utf-8').read())
    except (OSError, SyntaxError, ValueError):
        return out
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, 'id', '') == '_a' and len(node.args) >= 3 \
                and all(isinstance(a, ast.Constant) and isinstance(a.value, str) for a in node.args[:3]):
            out['roster'][node.args[0].value] = (node.args[1].value, node.args[2].value)
        if not isinstance(node, ast.Assign) or not node.targets:
            continue
        name = getattr(node.targets[0], 'id', '')
        try:
            val = ast.literal_eval(node.value)
        except (ValueError, SyntaxError, TypeError):
            continue
        if name == 'HELPER_GO_KEY' and isinstance(val, dict):
            out['go_key'].update({k: v for k, v in val.items() if isinstance(k, str) and isinstance(v, str)})
        elif name in ('HELPER_CHAIN', 'DAY_ROUTES') and isinstance(val, list):
            for r in val:
                if isinstance(r, dict) and r.get('provider') and r.get('key'):
                    out['routes'].setdefault(str(r['provider']), str(r['key']))
    out['launch_key'] = launch_keys()
    return out


# LIVE-TRUE polaris-key-placeholder (engine 11-19 14:2xZ, ported onto E5 11-20): polaris (opencode1) showed on 'OC_KEY',
# HELPER_CHAIN's placeholder, while its launcher loads OC_KEY_A2: opencode_run.ps1 asks free_key.py for the place-th vault
# name with its prefix, sorted (opencode_agents.KEYS), and the names map gives that vault name's public name. Names only.
OC_AGENTS = os.path.join(HOME, 'B4L_CommandCenter', 'opencode_agents.py')
KEY_NAMES_MAP = os.path.join(HOME, '.b4l_key_names_map.json')


def launch_keys(agents_path=None, map_path=None):
    """{OpenCode agent: the public key NAME its launcher loads}, {} when either file cannot be read"""
    import ast
    try:
        tree = ast.parse(open(agents_path or OC_AGENTS, encoding='utf-8').read())
        rows = (json.load(open(map_path or KEY_NAMES_MAP, encoding='utf-8')) or {}).get('names') or []
    except (OSError, SyntaxError, ValueError, AttributeError):
        return {}
    keys = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == 'KEYS' for t in node.targets):
            try:
                keys = ast.literal_eval(node.value)
            except (ValueError, SyntaxError, TypeError):
                keys = {}
    pub = {str(r['vault']): str(r['new']) for r in rows if isinstance(r, dict) and r.get('vault') and r.get('new')}
    out = {}
    for agent, v in (keys.items() if isinstance(keys, dict) else ()):
        if not (isinstance(v, (tuple, list)) and len(v) == 3 and isinstance(v[2], int)):
            continue
        names = sorted(n for n in pub if n.startswith(str(v[1])))
        if 1 <= v[2] <= len(names):
            out[agent] = pub[names[v[2] - 1]]
    return out


def seat_key(agent, raw, T):
    """the key NAME behind one request: an OpenCode seat's own Go plan (the key its launcher loads, else HELPER_GO_KEY, else
    'account N' in its roster line) for opencode-go, else agent_ctl's route for that provider, else ''"""
    import re
    raw = str(raw or '')
    m = re.match(r'(oc-go|openrouter|nous|google|orca|nvidia)-a(\d+)$', raw)     # DESK-CALLS: the id names the account
    if m:
        return {'oc-go': 'OC_KEY_A', 'openrouter': 'OR_KEY_A', 'nous': 'NOUS_KEY_A', 'google': 'GEMINI_KEY_A',
                'orca': 'ORCA_KEY_A', 'nvidia': 'NVIDIA_KEY_A'}[m.group(1)] + m.group(2)
    if raw in ('opencode-go', 'opencode'):
        if agent in (T.get('launch_key') or {}):
            return T['launch_key'][agent]
        if agent in (T.get('go_key') or {}):
            return T['go_key'][agent]
        m = re.search(r'account (\d+)', (T.get('roster') or {}).get(agent, ('', ''))[1])
        if m:
            return 'OC_KEY_A' + m.group(1)
    return (T.get('routes') or {}).get(raw, '')


def opencode_reqs(db, since, model=False):
    """[(t, providerID)] of the assistant messages since `since`; with model=True [(t, providerID, model id)]"""
    c = _ro(db)
    try:
        out = []
        q = "select time_created, data from session_message where type = 'assistant' and time_created >= ?"
        for t, data in c.execute(q, (since * 1000,)):
            try:
                m = json.loads(data or '{}').get('model') or {}
                pid, mid = m.get('providerID') or '', m.get('id') or m.get('modelID') or ''
            except (ValueError, AttributeError):
                pid, mid = '', ''
            out.append((_secs(t), pid, str(mid)) if model else (_secs(t), pid))
        return out
    finally:
        c.close()


def split_session(times, usage):
    """CALLS-TRUTH: [(t, base URL, model)] for one Hermes session's assistant messages (`times`, ascending seconds) over its
    usage rows `usage` = [(model, base URL, api_call_count, first_seen, last_seen)]. The database keeps no model on a message, only
    the session's calls per (model, base) and when each was first and last seen, so each message goes to the row whose seen-window
    holds its time and that has the most calls left (a fallback chain's switch lands the calls on the model that answered them,
    not all on the busiest); a time inside no window goes to the nearest window's row; a message past every count still goes to
    its window's row. A session with no usage row is the caller's (fallback)."""
    rows = [[str(m or ''), str(b or ''), int(n or 0), float(a or 0), float(z or 0)] for m, b, n, a, z in usage]
    out = []
    for t in times:
        inside = [r for r in rows if r[3] <= t <= r[4]]     # a window holds t: the old +/-1 s put a seam time in two (#3)
        pool = inside or [min(rows, key=lambda r: min(abs(t - r[3]), abs(t - r[4])))]
        r = max(pool, key=lambda r: r[2])
        r[2] -= 1
        out.append((t, r[1], r[0]))
    return out


def hermes_reqs(db, since, fallback='', model=False):
    """[(t, base URL)] of the assistant messages since `since`: the base URL of the usage row each message belongs to
    (split_session), else `fallback` (the profile's base_url) when the session or the database keeps no usage row;
    with model=True [(t, base URL, model)], the model of that same row"""
    c = _ro(db)
    try:
        has = c.execute("select 1 from sqlite_master where type = 'table' and name = 'session_model_usage'").fetchone()
        msgs = c.execute("select session_id, timestamp from messages where role = 'assistant' and timestamp >= ? order by timestamp",
                         (since,)).fetchall()
        if not has:
            return [(_secs(t), fallback) + (('',) if model else ()) for _s, t in msgs]
        by_s = {}
        for sid, t in msgs:
            by_s.setdefault(sid, []).append(_secs(t))
        cols = {r[1] for r in c.execute("pragma table_info(session_model_usage)")}
        seen = "first_seen, last_seen" if {'first_seen', 'last_seen'} <= cols else "0, 1e18"      # an older database: no windows
        out = []
        for sid, ts in by_s.items():
            use = c.execute("select model, billing_base_url, api_call_count, %s from session_model_usage "
                            "where session_id = ?" % seen, (sid,)).fetchall()
            if not use:
                out += [(t, fallback) + (('',) if model else ()) for t in ts]
                continue
            out += [(t, b or fallback) + ((m,) if model else ()) for t, b, m in split_session(ts, [(m, b, n, a, z)
                                                                                                   for m, b, n, a, z in use])]
        return sorted(out)
    finally:
        c.close()


def hermes_profile(folder):
    """(base_url, key name) from a Hermes profile's config.yaml: its first base_url, and its key NAME when it names exactly
    one (a name only: the value is never read)"""
    import re
    try:
        t = open(os.path.join(folder, 'config.yaml'), encoding='utf-8', errors='replace').read()
    except OSError:
        return '', ''
    m = re.search(r'^\s*base_url\s*:\s*["\']?([^"\'\s#]+)', t, re.M)
    names = sorted(set(re.findall(r'\b([A-Z][A-Z0-9_]*(?:KEY|TOKEN)[A-Z0-9_]*)\b', t)))
    return (m.group(1) if m else ''), (names[0] if len(names) == 1 else '')


# CALLS-KEYS (engine 11-19 08:4xZ, read on the public page's Providers > Limits: 3,390 calls in 24 h under "Provider not
# named" - forge's dsh steps carried no provider - and Alibaba "no named key" - atlas's Hermes config names more than one
# key): forge's provider and key come from its route by the hour of the step (agent_ctl DAY_ROUTES: the Go plan's
# deepseek-v4.1-flash on OC_KEY_A1 from 00 to 14Z, the official DeepSeek key at night in China, NIGHT_OFFICIAL), and a
# Hermes step whose profile names no single key takes the provider's own key name.
FORGE_DAY_END_H = 14
PROVIDER_KEY = {'alibaba': 'QWEN_API_KEY', 'deepseek': 'DEEPSEEK_API_KEY', 'opencode-go': 'OC_KEY_A1', 'nous': 'NOUS_KEY_A1'}
# LIVE-TRUE forge-provider-by-clock (engine 11-19 14:2xZ, ported onto E5 11-20): the hour rule above put 3,458 Nous calls on
# OC_KEY_A1 and 1,110 on DEEPSEEK_API_KEY; every dsh step now takes the provider its own records name (model/selection,
# request/context: _dsh_scan), and the key is the dsh profile's apiKeyEnv for that provider id (dsh_key_names), else the
# provider's own key above. forge_route stays only for a step whose file names no provider at all.
DSH_PROFILES = os.path.join(HOME, '.dsh', 'profiles')
DSH_PROVIDER_RECS = ('model/selection', 'request/context')


def dsh_key_names(root=None):
    """{dsh provider id: key NAME} from every dsh profile's cordis.patch.yml (llm-pi-ai providers: <id>: apiKeyEnv: NAME).
    Names only: the value is never read. The first profile (by name) that lists an id wins."""
    import re
    out = {}
    root = DSH_PROFILES if root is None else root     # an empty relative root is a root, not "unset" (AUDIT-FIX t_261206110745b94ed2 #4)
    if root is None:
        return {}
    for p in sorted(glob.glob(os.path.join(root, '*', 'cordis.patch.yml'))):
        try:
            lines = open(p, encoding='utf-8', errors='replace').read().splitlines()
        except OSError:
            continue
        stack = []
        for ln in lines:
            s_ = ln.split('#', 1)[0].rstrip()
            if not s_.strip():
                continue
            ind = len(s_) - len(s_.lstrip(' -'))
            while stack and stack[-1][0] >= ind:
                stack.pop()
            m = re.match(r'^\s*-?\s*apiKeyEnv\s*:\s*([A-Z][A-Z0-9_]*)\s*$', s_)
            if m and len(stack) >= 2 and stack[-2][1] == 'providers':
                out.setdefault(stack[-1][1], m.group(1))
                continue
            k = re.match(r'^\s*-?\s*([A-Za-z0-9_.@/-]+)\s*:', s_)
            if k:
                stack.append((ind, k.group(1)))
    return out


def _dsh_scan(text, st):
    """read decoded dsh session text into st {'steps': [[t, provider or None, model]], 'cur': [provider, model] or None,
    'first': ...}: a step takes the first provider its own records name after it; a step with none takes the provider in
    force when the next step starts"""
    steps = st['steps']
    for ln in text.splitlines():
        if '"step/start"' not in ln and not any(('"%s"' % r) in ln for r in DSH_PROVIDER_RECS):
            continue
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        ty, d = r.get('type'), r.get('data')
        if ty == 'step/start':
            if steps and steps[-1][1] is None and st['cur']:
                steps[-1][1:] = list(st['cur'])
            steps.append([_secs(r.get('time') or 0), None, ''])
        elif ty in DSH_PROVIDER_RECS and isinstance(d, dict) and d.get('provider'):
            st['cur'] = [str(d['provider']), str(d.get('model') or '')]
            st['first'] = st['first'] or list(st['cur'])
            if steps and steps[-1][1] is None:
                steps[-1][1:] = list(st['cur'])
    return st


def _dsh_resolve(st, since):
    """[(t, provider, model)] at or after `since`: the last open step takes the provider in force, a step before the
    file's first provider record takes that first one; forge_route's clock word when the file names none"""
    steps = [list(x) for x in st['steps']]
    if steps and steps[-1][1] is None and st['cur']:
        steps[-1][1:] = list(st['cur'])
    first = st['first'] or None
    out = []
    for t, pv, m in steps:
        if t < since:
            continue
        out.append((t, pv, m) if pv else ((t, first[0], first[1]) if first else (t, forge_route(t), '')))
    return out


def dsh_reqs(root, since):
    """[(t, dsh provider id, model)] of the step/start records since `since`, each file read whole.
    A file is read regardless of its filesystem mtime: records at or after `since` in an older-mtime
    file must not be dropped (audit finding 2)."""
    import zstandard
    out = []
    for p in glob.glob(os.path.join(root, '*', '*', 'session.v3.jsonl.zstd')):
        with open(p, 'rb') as f:
            raw = zstandard.ZstdDecompressor().stream_reader(f).read().decode('utf-8', 'replace')
        out += _dsh_resolve(_dsh_scan(raw, {'steps': [], 'cur': None, 'first': None}), since)
    return out


def forge_route(t):
    """forge's provider word for a step at time t: 'oc-go-a1' by day (before FORGE_DAY_END_H UTC), else 'deepseek'"""
    return 'oc-go-a1' if time.gmtime(t).tm_hour < FORGE_DAY_END_H else 'deepseek'


# CALLS-CLAUDE (engine 11-19 09:5xZ, read on the public page: the Providers tab listed OpenCode Go, Alibaba and DeepSeek
# but no Claude seat, while the Claude seats make most of the fleet's model calls): each Claude seat's own transcript
# (an assistant message is one model call) under provider 'anthropic'. The 'key' is the account's masked label, never a
# token: the desktop app and the CLI log in, they hold no key.
# CALLS-NEUTRAL (engine 11-20, landed-audit M32): the labels are neutral - names derived from the login accounts reached the
# public live page (Rule 3 keeps account labels off pages)
CLAUDE_HOMES = (('.claude-engine', 'claude-login-1'), ('.claude-helper', 'claude-login-2'))
# LIVE-TRUE anthropic-one-account-shown-as-two-keys (engine 11-19, ported 11-20): the two config folders sign in to ONE
# account (the same oauthAccount.accountUuid), so folders that share it share one label - the label of the first such
# folder in CLAUDE_HOMES order (claude_account_labels). Only the id is read, never a token or an address.
CLAUDE_STATE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'agent_calls_claude')   # the live feed's record folder (none yet)


def claude_account_labels(home=None):
    """{config folder: neutral key label} of the Claude folders on this laptop; folders on one account share a label"""
    out, by_id = {}, {}
    for h, label in CLAUDE_HOMES:
        if not os.path.isdir(os.path.join(home or HOME, h)):
            continue
        try:
            uid = ((json.load(open(os.path.join(home or HOME, h, '.claude.json'), encoding='utf-8')) or {})
                   .get('oauthAccount') or {}).get('accountUuid')
        except (OSError, ValueError, AttributeError):
            uid = None
        out[h] = by_id.setdefault(uid, label) if uid else label
    return out
CLAUDE_SEAT_OF = (('engine-helper2', 'engine_helper2'), ('engine-helper', 'engine_helper'), ('Lanes-shared', 'engine_helper'),
                  ('bull4life-engine-v9', 'engine'), ('Bull4Life-platform', 'site'))


# LIVE-TRUE claude-calls-lines-tail-nosubagents (engine 11-19, ported 11-20): one model call is one requestId. Claude Code
# writes one line per content block (2dbce438: 5,704 assistant lines, 2,610 requests), a resumed session repeats old
# messages in its new file, the sub-agents write <session>/subagents/**/*.jsonl (engine: 6,322 of its 9,134 requests in
# 24 h), and the old 8 MB tail held 835 of 5,704 lines. So a seat's calls are its distinct ids over every file, each in the
# hour of its first time; through the cache each file is read whole once, then only the bytes added since.
# CALLS-CACHE-TRUE (row t_261204001938683ee6, site 12-04): the read without a cache still kept that 8 MB tail, so the live
# page counted engine 2,621 of its 5,662 calls in 24 h, engine_helper 163 of 1,097 and site 545 of 1,373 (00:28Z; the live
# 219 MB session alone lost 2,530), and every warm cached answer was thousands above it. Both reads now read every line.
def _claude_call(d):
    """(call id, model) of one parsed transcript line that is a model call, else None: one requestId, or on a line that
    carries none one message.id 'msg_...' (the blocks of one answer share it); a synthetic line is no call"""
    if not isinstance(d, dict) or d.get('type') != 'assistant':
        return None
    m = d.get('message') if isinstance(d.get('message'), dict) else {}
    if str(m.get('model') or '') == '<synthetic>':       # an error/notice line, never a model call (AUDIT-FIX #16)
        return None
    rid = d.get('requestId') or (m.get('id') if str(m.get('id') or '').startswith('msg_') else None)
    return (str(rid), str(m.get('model') or '')) if rid else None


def _claude_line(line):
    """(epoch s, call id, model) of one raw transcript line (bytes or str) that is a model call, else None"""
    b = line if isinstance(line, bytes) else line.encode('utf-8', 'replace')
    if b'"assistant"' not in b or (b'"requestId"' not in b and b'"msg_' not in b):
        return None
    try:
        d = json.loads(b)
        t = calendar.timegm(time.strptime(str(d.get('timestamp'))[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, TypeError, AttributeError):
        return None
    c = _claude_call(d)
    return (t, c[0], c[1]) if c else None


def _claude_lines(data, cut):
    """[(t, call id, model)] of the model calls in transcript text stamped at or after `cut` ('YYYY-MM-DDTHH:MM:SS')"""
    import calendar as _cal
    cut_t = _cal.timegm(time.strptime(cut, '%Y-%m-%dT%H:%M:%S'))
    out = []
    for line in (data.splitlines() if isinstance(data, (str, bytes)) else data):
        c = _claude_line(line)
        if c and c[0] >= cut_t:
            out.append(c)
    return out


def _first_calls(calls):
    """[(t, 'anthropic', model)], one per call id, at the id's first time"""
    first = {}
    for t, rid, mdl in calls:
        if rid not in first or t < first[rid][0]:
            first[rid] = (t, mdl)
    return sorted((t, 'anthropic', m) for t, m in first.values())


def claude_reqs(files, since):
    """[(t, 'anthropic', model)], one per distinct call in these transcripts (one seat's files, sub-agents included) at or
    after `since`, every line read (streamed: a 300 MB session is never held whole) - the read without a cache"""
    cut = time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(since))
    calls = []
    for f in files:
        try:
            if os.path.getmtime(f) < since:
                continue
            with open(f, 'rb') as fh:
                calls.extend(_claude_lines(fh, cut))
        except OSError:
            continue
    return _first_calls(calls)


def claude_seats(home=None):
    """[(seat, key label, [transcript files])] for the Claude seats on this laptop. LIVE-TRUE-HEADLINE: a session's
    subagents write their own transcripts under <session>/subagents/[workflows/wf_*/]agent-*.jsonl, so that folder is
    read to the bottom; a workflow's journal.jsonl is no transcript. Folders on one account share one label."""
    seats, labels = {}, claude_account_labels(home)
    for h, _label in CLAUDE_HOMES:
        label = labels.get(h)
        if label is None:
            continue
        for d in glob.glob(os.path.join(home or HOME, h, 'projects', '*')):
            seat = next((s_ for k, s_ in CLAUDE_SEAT_OF if k in os.path.basename(d)), None)
            if seat:
                seats.setdefault((seat, label), []).extend(
                    f for f in glob.glob(os.path.join(d, '*.jsonl')) +
                    glob.glob(os.path.join(d, '*', 'subagents', '**', '*.jsonl'), recursive=True)
                    if os.path.basename(f) != 'journal.jsonl')
    return [(s_, label, fs) for (s_, label), fs in sorted(seats.items())]


# CALLS-TRUTH: free_engine is Claude Code run by its own loop (run.py) on OpenRouter and Vercel through ANTHROPIC_BASE_URL, with a
# free model; its transcripts (its own CLAUDE_CONFIG_DIR) name every call's id and model, and its logs/runs.jsonl names the base
# URL of each run. A call's provider is the base of the run whose time window holds it, else the base that model last ran on,
# else OpenRouter for a ':free' id; ('' when none says: never a guess). No account label: it is no Anthropic seat.
FREE_ENGINE = os.path.join(HOME, 'B4L', 'agents', 'free_engine')


def free_engine_files(root=None):
    """the transcripts of free_engine's Claude config (sub-agents included)"""
    d = os.path.join(root or FREE_ENGINE, 'claude_cfg', 'projects')
    return [f for f in glob.glob(os.path.join(d, '*', '*.jsonl')) +
            glob.glob(os.path.join(d, '*', '*', 'subagents', '**', '*.jsonl'), recursive=True) if os.path.basename(f) != 'journal.jsonl']


def free_engine_runs(root=None):
    """[(start s, end s, base URL, model)] from the loop's logs/runs.jsonl (a run's 'at' is its end, 'secs' its length)"""
    out = []
    try:
        lines = open(os.path.join(root or FREE_ENGINE, 'logs', 'runs.jsonl'), encoding='utf-8').read().splitlines()
    except OSError:
        return out
    for ln in lines:
        try:
            r = json.loads(ln)
            end = calendar.timegm(time.strptime(str(r['at'])[:19], '%Y-%m-%dT%H:%M:%S'))
            out.append((end - float(r.get('secs') or 0) - 5, end + 5, str(r.get('base') or ''), str(r.get('model') or '')))
        except (ValueError, KeyError, TypeError):
            continue
    return out


def free_engine_provider(t, model, runs):
    """the base URL word of the provider that answered the call at `t` on `model` (provider_id maps it), '' when no record says"""
    held = [(base, m) for a, z, base, m in runs if a <= t <= z and base]
    for base, m in held:                                  # AUDIT-FIX: a run's window is padded, so two can hold one call: the one that ran its model
        if m == model:
            return base
    if held:
        return held[0][0]
    for a, z, base, m in sorted(runs, key=lambda r: r[1], reverse=True):
        if m == model and base:
            return base
    return 'openrouter.ai' if str(model).endswith(':free') else ''


def free_engine_reqs(read, root=None):
    """`read`(since) -> [(t, 'anthropic', model)] of the transcripts (claude_reqs, or its cached twin), as [(t, provider word, model)]"""
    def go(since):
        runs = free_engine_runs(root)
        return [(t, free_engine_provider(t, m, runs), m) for t, _p, m in read(since)]
    return go


# METERS-CACHE (SYSTEM-OPT E5, engine 11-19): --write read the whole 24 h of every source again every 120 s, 4.0 s CPU a
# run (112.6 CPU s/h), most of it the live forge dsh session (49 MB of 32,596 appended zstd frames, 192 MB decompressed
# whole each time). With a cache (calls_agents(cache=...), kept by tools/meters.py in CALLS_CACHE) a source answers from
# its last read while its signature holds; a database or a transcript that moved is read again the same way as without
# the cache; a dsh session that grew is decompressed only from the end of its last whole frame. Every answer equals the
# uncached read at the same `since` (tools/test_meters.py); an entry older than CACHE_MAX_AGE_S is read whole again.
CALLS_CACHE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'meters_cache.json')
CACHE_V = 2                         # 2 (LIVE-TRUE-CALLS): db rows [t, raw, model], dsh steps, claude calls
CACHE_MAX_AGE_S = 3600
ZSTD_MAGIC = b'\x28\xb5\x2f\xfd'
ZSTD_CHUNK = 16384


def _head(path, at, n):
    try:
        with open(path, 'rb') as f:
            f.seek(at)
            return f.read(n).hex()
    except OSError:
        return None


def _db_sig(path):
    """a sqlite file's signature: size and mtime of the db and its -wal, the db's change counter and the wal's header
    (its salts change when the wal starts over, which keeps its size)"""
    out = []
    for p in (path, path + '-wal'):
        try:
            st = os.stat(p)
            out += [st.st_size, st.st_mtime_ns]
        except OSError:
            out += [None, None]
    return out + [_head(path, 24, 4), _head(path + '-wal', 0, 32)]


def _fresh(e, since, now):
    return bool(e) and e['since'] <= since and now - e['at'] < CACHE_MAX_AGE_S


def _db_cached(cache, path, extra, since, read):
    """read(since) of one database, or its last answer cut to `since` while its signature and `extra` hold"""
    box, now, sig = cache.setdefault('db', {}), time.time(), _db_sig(path)
    e = box.get(path)
    if _fresh(e, since, now) and e['sig'] == sig and e['extra'] == extra:
        e.update(since=since, rows=[r for r in e['rows'] if r[0] >= since], tick=cache['tick'])
        return [tuple(r) for r in e['rows']]
    rows = read(since)
    norm = [[r[0], r[1], r[2] if len(r) > 2 else ''] for r in rows]
    box[path] = {'sig': sig, 'extra': extra, 'since': since, 'at': now, 'tick': cache['tick'],
                 'rows': norm}
    return [tuple(r) for r in norm]


def _zstd_frames(data, pos=0):
    """(end, bytes) of the whole zstd frames in `data` from `pos`: a frame still being written is left for the next read.
    ValueError when a frame does not start with the zstd magic."""
    import zstandard
    d, out, n, mv = zstandard.ZstdDecompressor(), [], len(data), memoryview(data)
    while pos < n:
        if bytes(mv[pos:pos + 4]) != ZSTD_MAGIC:
            raise ValueError('no zstd frame at byte %d' % pos)
        o, p, part = d.decompressobj(), pos, []
        while not o.eof:
            if p >= n:
                return pos, b''.join(out)
            chunk = mv[p:p + ZSTD_CHUNK]
            part.append(o.decompress(chunk))
            p += len(chunk)
        pos = p - len(o.unused_data)
        out.append(b''.join(part))
    return pos, b''.join(out)


def _dsh_entries(root, since, cache):
    """[(path, entry)] of the session files since `since`, each entry brought up to date. A file whose size and mtime held
    answers from its last read; one that grew (same file, larger, mtime not back) is decompressed from the end of its last
    whole frame, the bytes after its last newline carried; any other change, or bytes that are not a frame start, read the
    whole file. An entry keeps the step times ('ts', dsh_times_inc) and the steps with their providers (LIVE-TRUE-CALLS:
    'steps', 'cur', 'first', dsh_reqs_inc)."""
    import zstandard
    zerr = getattr(zstandard, 'ZstdError', ValueError)    # the fleet's kill sandbox has a stand-in module without it
    box, now, out = cache.setdefault('dsh', {}), time.time(), []
    for p in glob.glob(os.path.join(root, '*', '*', 'session.v3.jsonl.zstd')):
        st = os.stat(p)
        if st.st_mtime < since:
            continue
        sig, e = [st.st_size, st.st_mtime_ns], box.get(p)
        if not (_fresh(e, since, now) and e['sig'] == sig):
            grew = _fresh(e, since, now) and e['off'] is not None and st.st_size > e['sig'][0] and st.st_mtime_ns >= e['sig'][1]
            off, carry, at = (e['off'], e['carry'].encode('latin-1'), e['at']) if grew else (0, b'', now)
            sc = ({'steps': [x for x in e['steps'] if x[0] >= since], 'cur': e['cur'], 'first': e['first']} if grew
                  else {'steps': [], 'cur': None, 'first': None})
            try:
                with open(p, 'rb') as f:
                    f.seek(off)
                    end, body = _zstd_frames(f.read())
                text = carry + body
                cut = text.rfind(b'\n') + 1
                _dsh_scan(text[:cut].decode('utf-8', 'replace'), sc)
                e = dict(sc, sig=sig, since=since, at=at, off=off + end, carry=text[cut:].decode('latin-1'))
            except (ValueError, zerr, AttributeError):
                with open(p, 'rb') as f:
                    raw = zstandard.ZstdDecompressor().stream_reader(f).read().decode('utf-8', 'replace')
                sc = _dsh_scan(raw, {'steps': [], 'cur': None, 'first': None})
                e = dict(sc, sig=sig, since=since, at=now, off=None, carry='')
            box[p] = e
        e.update(since=since, steps=[x for x in e['steps'] if x[0] >= since], tick=cache['tick'])
        e['ts'] = [x[0] for x in e['steps']]
        out.append((p, e))
    return out


def dsh_times_inc(root, since, cache):
    """dsh_times through the cache (_dsh_entries)"""
    out = []
    for _p, e in _dsh_entries(root, since, cache):
        out.extend(e['ts'] + _step_times(e['carry'].encode('latin-1').decode('utf-8', 'replace'), since))
    return out


def dsh_reqs_inc(root, since, cache):
    """dsh_reqs through the cache: [(t, dsh provider id, model)], equal to dsh_reqs at the same `since`"""
    out = []
    for _p, e in _dsh_entries(root, since, cache):
        sc = {'steps': [list(x) for x in e['steps']], 'cur': e['cur'], 'first': e['first'],
              'provider': e.get('provider')}
        _dsh_scan(e['carry'].encode('latin-1').decode('utf-8', 'replace'), sc)
        out += _dsh_resolve(sc, since)
    return out


def claude_reqs_inc(files, since, cache, budget=None):
    """claude_reqs through the cache, every call counted (LIVE-TRUE-CALLS): a transcript whose size and mtime held answers
    from its last read; one that GREW is read only from where the last pass stopped (whole lines); any other change reads
    it whole again, and a file never read is read whole - so every answer equals claude_reqs at the same `since`.
    CALLS-CACHE-TRUE (row t_261204001938683ee6): no cold-read budget unless a caller passes one. The old default (100 MB
    of never-read files a pass, the rest left for later passes) made a fresh cache count engine 2,608, 4,201, 5,624 and
    5,670 on four passes (12-04), the climb the live page read as a cache over-count; a fresh-cache --write --cache run
    reads it all in one pass (10.7 s, then 3.0 s warm, 12-04). `budget` (bytes of never-read files, newest first) is for
    a caller that takes a short answer."""
    box, now, calls = cache.setdefault('claude', {}), time.time(), []
    cut = time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(since))
    left = [float('inf') if budget is None else budget]

    def mt(f):
        try:
            return os.path.getmtime(f)
        except OSError:
            return 0
    for f in sorted(files, key=mt, reverse=True):
        try:
            st = os.stat(f)
            if st.st_mtime < since:
                continue
            sig, e = [st.st_size, st.st_mtime_ns], box.get(f)
            if not (_fresh(e, since, now) and e['sig'] == sig):
                grew = _fresh(e, since, now) and st.st_size > e['sig'][0] and st.st_mtime_ns >= e['sig'][1]
                if not grew:
                    if e is None and left[0] <= 0:
                        continue                         # a file never read waits for the next pass's budget
                    if e is None:
                        left[0] -= st.st_size
                start, old = (e['off'], [c for c in e['calls'] if c[0] >= 0]) if grew else (0, [])
                with open(f, 'rb') as fh:
                    fh.seek(start)
                    data = fh.read()
                whole = data[:data.rfind(b'\n') + 1]          # a line still being written is read next pass
                e = box[f] = {'sig': sig, 'since': since, 'at': now, 'off': start + len(whole),
                              'calls': old + [list(c) for c in _claude_lines(whole, cut)]}
        except OSError:
            continue
        cut_t = calendar.timegm(time.gmtime(since))
        e.update(since=since, calls=[c for c in e['calls'] if c[0] >= cut_t], tick=cache['tick'])
        calls.extend(tuple(c) for c in e['calls'])
    return _first_calls(calls)


def _ctl_cached(path, cache):
    """ctl_tables(path), kept while agent_ctl.py's size and mtime hold"""
    try:
        st = os.stat(path)
        sig = [path, st.st_size, st.st_mtime_ns]
    except OSError:
        return ctl_tables(path)
    e = cache.get('ctl')
    if not (e and e['sig'] == sig):
        T = ctl_tables(path)
        e = cache['ctl'] = {'sig': sig, 'T': copy.deepcopy({'roster': {k: list(v) for k, v in T['roster'].items()},
                                                          'go_key': T['go_key'], 'routes': T['routes'],
                                                          'launch_key': T.get('launch_key') or {}})}
    T = e['T']
    return {'roster': {k: tuple(v) for k, v in T['roster'].items()}, 'go_key': copy.deepcopy(dict(T['go_key'])),
            'routes': copy.deepcopy(dict(T['routes'])), 'launch_key': copy.deepcopy(dict(T.get('launch_key') or {}))}


_NUM, _LIST, _STR = (int, float), (list,), (str,)
CACHE_SHAPE = {'db': {'sig': _LIST, 'extra': _STR, 'since': _NUM, 'at': _NUM, 'rows': _LIST},
               'dsh': {'sig': _LIST, 'since': _NUM, 'at': _NUM, 'off': _NUM + (type(None),), 'carry': _STR, 'ts': _LIST,
                       'steps': _LIST, 'cur': _LIST + (type(None),), 'first': _LIST + (type(None),)},
               'claude': {'sig': _LIST, 'since': _NUM, 'at': _NUM, 'off': _NUM, 'calls': _LIST}}


def _entry_ok(e, shape):
    """one cache entry has every field of its part, each of its type (bool is no number), and its rows/times read"""
    if not isinstance(e, dict):
        return False
    for k, types_ in shape.items():
        v = e.get(k, KeyError)
        if v is KeyError or isinstance(v, bool) or not isinstance(v, types_):
            return False
    if 'ts' in shape and not all(isinstance(t, _NUM) and not isinstance(t, bool) for t in e['ts']):
        return False                    # before the rows/calls branches, which answer for their own fields only (AUDIT-FIX)
    if 'rows' in shape:
        return all(isinstance(r, list) and len(r) == 3 and isinstance(r[0], _NUM)
                   and not isinstance(r[0], bool) and isinstance(r[1], str) and isinstance(r[2], str)
                   for r in e['rows'])
    if 'calls' in shape:    # claude: [t, call id, model] each, read to a byte offset
        return _is_int(e['off']) and e['off'] >= 0 and len(e['sig']) == 2 and all(
            isinstance(c, list) and len(c) == 3 and isinstance(c[0], _NUM) and not isinstance(c[0], bool)
            and isinstance(c[1], str) and isinstance(c[2], str) for c in e['calls'])
    if 'steps' in shape and not all(isinstance(x, list) and len(x) == 3 and isinstance(x[0], _NUM)
                                    and not isinstance(x[0], bool)
                                    and (x[1] is None or isinstance(x[1], str)) and isinstance(x[2], str) for x in e['steps']):
        return False
    if 'carry' in shape and any(ord(ch) > 255 for ch in e['carry']):     # the carry is bytes kept as latin-1
        return False
    if 'off' in shape:      # dsh_times_inc indexes sig as [size, mtime_ns] and seeks to off: ints, off a byte offset
        sig, off = e['sig'], e['off']
        if len(sig) != 2 or not all(_is_int(x) for x in sig) or not (off is None or (_is_int(off) and off >= 0)):
            return False
    return all(isinstance(t, _NUM) and not isinstance(t, bool) for t in e['ts'])


def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def load_cache(path=CALLS_CACHE):
    """the cache file, every entry checked against CACHE_SHAPE: a part or an entry that does not read as this version's
    shape is dropped (that source is read whole again), so a damaged file costs one full read, never a tick that fails
    before it can write a good cache"""
    try:
        with open(path, encoding='utf-8') as f:
            c = json.load(f)
    except (OSError, ValueError):
        return {'v': CACHE_V}
    if not isinstance(c, dict) or c.get('v') != CACHE_V:
        return {'v': CACHE_V}
    for part, shape in CACHE_SHAPE.items():
        box = c.get(part)
        c[part] = {k: e for k, e in box.items() if _entry_ok(e, shape)} if isinstance(box, dict) else {}
    ctl = c.get('ctl')
    T = ctl['T'] if isinstance(ctl, dict) and isinstance(ctl.get('T'), dict) else None
    if not (isinstance(ctl.get('sig') if T else None, list) and isinstance(T.get('roster'), dict)
            and all(isinstance(v, list) and len(v) == 2 for v in T['roster'].values())
            and isinstance(T.get('go_key'), dict) and isinstance(T.get('routes'), dict)):
        c.pop('ctl', None)
    if not isinstance(c.get('tick'), int) or isinstance(c.get('tick'), bool):
        c['tick'] = 0
    return c


def save_cache(cache, path=CALLS_CACHE):
    """the cache without the sources this read did not touch (gone, or older than the window), written whole"""
    for part in ('db', 'dsh', 'claude'):
        cache[part] = {k: e for k, e in (cache.get(part) or {}).items() if e.get('tick') == cache.get('tick')}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(cache, f, separators=(',', ':'))
    _safe_replace(tmp, path)


def calls_agents(opencode=OPENCODE, hermes=HERMES, dsh=DSH, ctl=AGENT_CTL, roster=QWEN_AGENTS, cache=None):
    """[(agent, harness, reader, key_of)]: reader(since) -> [(t, provider word)], key_of(provider word) -> key name.
    Every OpenCode seat; the Hermes profiles agent_ctl's roster names (site's qwen_agents when agent_ctl cannot be read);
    forge on dsh. With `cache` (a dict, load_cache/save_cache) each reader answers through METERS-CACHE."""
    if cache is not None:
        cache['v'], cache['tick'] = CACHE_V, int(cache.get('tick') or 0) + 1
    T = ctl_tables(ctl) if cache is None else _ctl_cached(ctl, cache)

    def via(path, extra, read):
        return read if cache is None else (lambda s: _db_cached(cache, path, extra, s, read))
    out = []
    for d in sorted(glob.glob(os.path.join(opencode, '*', 'data', 'opencode', 'opencode.db'))):
        name = d.split(os.sep)[-4]
        out.append((name, 'opencode', via(d, '', lambda s, d=d: opencode_reqs(d, s, model=True)),
                    lambda raw, n=name: seat_key(n, raw, T)))
    live = {n for n, (h, _) in T['roster'].items() if h == 'hermes'} or hermes_roster(roster)
    for d in sorted(glob.glob(os.path.join(hermes, '*', 'state.db'))):
        name = d.split(os.sep)[-2]
        if name.startswith('zz') or (live is not None and name not in live):
            continue
        url, key = hermes_profile(os.path.dirname(d))
        out.append((name, 'hermes', via(d, url, lambda s, d=d, u=url: hermes_reqs(d, s, u, model=True)),
                    lambda raw, k=key: k or PROVIDER_KEY.get(provider_id(raw), '')))
    if os.path.isdir(dsh):
        dk = dsh_key_names()
        reqs = (lambda s: dsh_reqs(dsh, s)) if cache is None else (lambda s: dsh_reqs_inc(dsh, s, cache))
        out.append((DSH_AGENT, 'dsh', reqs, lambda raw: dk.get(str(raw or '')) or PROVIDER_KEY.get(provider_id(raw), '')))
    for seat, label, files in claude_seats():
        out.append((seat, 'claude', (lambda s, fs=files: claude_reqs(fs, s)) if cache is None else
                    (lambda s, fs=files: claude_reqs_inc(fs, s, cache)), lambda raw, k=label: k))
    fe = free_engine_files()
    if fe:                                            # CALLS-TRUTH: free_engine, counted from its own transcripts and run log
        out.append(('free_engine', 'claude', free_engine_reqs((lambda s: claude_reqs(fe, s)) if cache is None else
                                                              (lambda s: claude_reqs_inc(fe, s, cache))),
                    lambda raw: PROVIDER_KEY.get(provider_id(raw), '')))
    return out


# PROVIDERS-TRUTH (engine 11-19 11:3xZ; the admin: "you think we have 4 providers?"): the phones call NVIDIA, OpenRouter, Vercel
# and the Go plan, but they were in no calls row, so the Providers tab never saw them. Their OWN records, none of them a
# constant: site's model-rank.json calls[model].by_phone_1h (the phones' door counts, a rolling hour), the phones' presence model
# word ('<model> . <PROVIDER> . <slot>', the devices route) and the published route table (site's free-route.json: which
# provider and key NAME each model is reached by). A call is placed only where those records say which provider took it.
RANK_REL = 'site/current/data/model-rank.json'
ROUTE_REL = 'site/current/data/free-route.json'
DEVICES_URL = 'https://bull4life.com/cc/api/v2/devices'
PHONE_WORDS = (('go plan', 'opencode-go'), ('opencode', 'opencode-go'), ('nvidia', 'nvidia'), ('openrouter', 'openrouter'),
               ('vercel', 'vercel'), ('nous', 'nous'), ('orca', 'orca'), ('gemini', 'google'), ('google', 'google'),
               ('deepseek', 'deepseek'), ('pollinations', 'pollinations'))


def route_family(p):
    """a route's provider id without its account suffix: nvidia-a1 -> nvidia, openrouter-a3 -> openrouter"""
    import re
    return re.sub(r'-a\d+$', '', str(p or '').strip().lower())


def norm_model(m):
    """the door's name for a model, the way model_rank_feed counts it: no ':free', no '-free', lower case"""
    m = str(m or '').strip().lower()
    if m.endswith(':free'):
        m = m[:-5]
    if m.endswith('-free'):
        m = m[:-5]
    return m


def model_core(m):
    """CALLS-TRUTH: the part of a model name the door and the route table share. The door words 'hy3' where the route says
    'tencent/hy3-free' and 'private/nvidia/nemotron-3.5-super-120b-a12b' where it says 'nvidia/nemotron-3.5-super-vl-120b-a12b':
    no vendor path, no 'private' tag, no '-vl' (vision) tag, so the model's last path segment is the match key"""
    return norm_model(m).rsplit('/', 1)[-1].replace('-vl-', '-')


def route_table(routes):
    """{'models': {norm model: {family: {key names}}}, 'cores': {model core: {family: {key names}}}} from free-route.json's routes
    (key NAMES only, never a value); 'cores' is the same map by model_core, the second look when the door's word is no route's model"""
    models, cores = {}, {}
    for r in routes or []:
        if not isinstance(r, dict) or not r.get('model'):
            continue
        for tab, k in ((models, norm_model(r['model'])), (cores, model_core(r['model']))):
            fam = tab.setdefault(k, {}).setdefault(route_family(r.get('provider')), set())
            if r.get('key_name'):
                fam.add(str(r['key_name']))
    return {'models': models, 'cores': cores}


def route_fams(T, model):
    """{family: {key names}} that serve the door's word `model`: by its exact name, else by its core name"""
    return T['models'].get(norm_model(model)) or (T.get('cores') or {}).get(model_core(model)) or {}


def parse_word(word):
    """a phone's presence model word '<model> . <PROVIDER> . <slot>' -> {model, provider, slot} or None (the dot is U+00B7)"""
    parts = [x.strip() for x in str(word or '').split('·')]
    if len(parts) < 2 or not parts[0]:
        return None
    prov = next((p for w, p in PHONE_WORDS if w in parts[1].lower()), '')
    slot = parts[2].lower() if len(parts) > 2 and parts[2] else ''
    return {'model': parts[0], 'provider': prov, 'slot': slot}


def word_key(parsed, T):
    """the key NAME the presence word names: the family's one key, or the key of that account slot (a1 -> ..._A1); '' when the
    routes do not say (never a guess)"""
    if not parsed or not parsed['provider']:
        return ''
    keys = set()
    for fams in T['models'].values():
        keys |= fams.get(parsed['provider'], set())
    if parsed['provider'] == 'opencode-go' and not keys and parsed['slot'][1:].isdigit():
        return 'OC_KEY_A' + parsed['slot'][1:]
    if len(keys) == 1:
        return sorted(keys)[0]
    hit = [k for k in keys if parsed['slot'] and k.upper().endswith('_' + parsed['slot'].upper())]
    return hit[0] if len(hit) == 1 else ''


def phone_words(devices):
    """{phone: parsed presence word} for the phones whose word parses"""
    words = {}
    for name, d in (devices or {}).items():
        w = parse_word((d or {}).get('model'))
        if w:
            words[name] = w
    return words


def place_phone(T, w, model):
    """(provider, key NAME) of one phone's calls on the door's word `model`: the one family the route table gives that model, or,
    when several do, the family the phone's own presence word `w` names for that same model; ('', '') when no record can say
    (never a guess). The one placement every phone row goes through (CALLS-TRUTH: a carried row is placed again by it)."""
    fams = route_fams(T, model)
    if len(fams) == 1:
        prov = next(iter(fams))
    elif w and w['provider'] in fams and model_core(w['model']) == model_core(model):
        prov = w['provider']
    else:
        return '', ''
    ks = fams.get(prov) or set()
    if len(ks) == 1:
        return prov, sorted(ks)[0]
    # several keys serve this model: trust the presence word's key when it names
    # this provider; never guess when the phone's word names another provider
    if w and w['provider'] == prov:
        return prov, word_key(w, T)
    return prov, ''


def phone_rows(rank, devices, routes, by_model=False):
    """[(phone, provider, key, requests)] for the phones' last hour: the door counts by model (rank['calls'][model]
    ['by_phone_1h']) placed on the provider the route table gives that model - the one provider that serves it, or, when
    several do, the one the phone's own presence word names for that same model. A count that no record can place goes to
    provider '' (it stays in the agent's total, under no provider); the key is the family's one key, or the presence word's, else ''.
    by_model=True (PHONE-MODELS, engine 11-20): 5-tuples (phone, provider, key, model, requests) - the door counts BY model, so
    every phone row can name it (4,238 of 33,192 requests on the live table had no model, all of them the phones')."""
    T = route_table(routes)
    words = phone_words(devices)
    out = collections.Counter()
    for model, v in ((rank or {}).get('calls') or {}).items():
        for ph, n in ((v or {}).get('by_phone_1h') or {}).items():
            n = int(n or 0)
            if n <= 0:
                continue
            prov, key = place_phone(T, words.get(ph), model)
            out[(ph, prov, key, model)] += n
    if by_model:
        return [(ph, prov, key, m, n) for (ph, prov, key, m), n in sorted(out.items())]
    flat = collections.Counter()
    for (ph, prov, key, _m), n in out.items():
        flat[(ph, prov, key)] += n
    return [(ph, prov, key, n) for (ph, prov, key), n in sorted(flat.items())]


def _hub_read(rel):
    sys.path.insert(0, os.path.join(HOME, 'B4L_CommandCenter'))
    from cc import Hub
    return json.loads((Hub('engine').call('/api/artifacts/read?rel=' + rel) or {}).get('body') or '{}')


DNS_S = 5.0               # CALLS-DNS (11-28): urlopen's timeout never bounds the DNS lookup - one run hung ~9 min on the
                          # slow link (killed 06:10:53Z), so the devices read is waited on for at most this


def _read_devices():
    """{name: {'model': word}} from the hub's devices route; the whole read runs inside the bounded thread"""
    import urllib.request
    with urllib.request.urlopen(DEVICES_URL, timeout=12) as r:  # noqa: S310 (our own https hub)
        data = json.load(r) or {}
        devices = data if isinstance(data, list) else data.get('devices') or []
        return {str(d.get('name')): {'model': d.get('model')} for d in devices if d.get('name')}


def _bounded(fn, seconds):
    """(done, value): fn() in a daemon thread, waited at most `seconds`; a lookup that never returns leaves the thread
    behind and the caller goes on with its kept answer"""
    box = {}

    def run():
        try:
            box['v'] = fn()
        except BaseException as e:  # noqa: BLE001 - re-raised in the caller: a SystemExit must never read as a done run
            box['e'] = e

    th = threading.Thread(target=run, daemon=True)
    th.start()
    th.join(seconds)
    if th.is_alive():
        return False, None
    if 'e' in box:
        raise box['e']
    return True, box.get('v')


def kept_devices(path=CALLS_OUT):
    """the devices map of the table written before, so a failed devices read keeps the phones it already knew"""
    try:
        with open(path, encoding='utf-8') as f:
            return (json.load(f) or {}).get('devices') or {}
    except (OSError, ValueError):
        return {}


def phone_sources(kept=None):
    """(rank, devices, routes, why) read live; each part empty when its read fails, the reasons in `why`; a devices
    read that fails or never answers keeps `kept` (the last list written), so a slow DNS never blanks the phones"""
    why, rank, routes = [], {}, []
    try:
        rank = _hub_read(RANK_REL)
    except Exception as e:  # noqa: BLE001
        why.append('model-rank: %s' % type(e).__name__)
    try:
        routes = (_hub_read(ROUTE_REL) or {}).get('routes') or []
    except Exception as e:  # noqa: BLE001
        why.append('free-route: %s' % type(e).__name__)
    try:
        done, devs = _bounded(_read_devices, DNS_S)
        if done:
            return rank, devs, routes, why
        why.append('devices: no answer in %.0f s, kept the last list' % DNS_S)
    except Exception as e:  # noqa: BLE001
        why.append('devices: %s' % type(e).__name__)
    return rank, kept or {}, routes, why


def phone_table(now, rank, devices, routes, prior=None, hours=CALLS_HOURS):
    """(agents entries, rows) for the phones. The rank's counts are a rolling hour, built every 15 min: they land in the UTC hour
    of the rank's 'built' time (the latest build of an hour wins), and the phones' rows of earlier hours are carried from the
    file written before (`prior`), so the hours before this one stay measured"""
    built = str((rank or {}).get('built') or '')
    try:
        bt = calendar.timegm(time.strptime(built, '%Y-%m-%dT%H:%M:%SZ'))
    except ValueError:
        return [], []
    hr = time.strftime('%Y-%m-%dT%H', time.gmtime(bt))
    h0 = time.strftime('%Y-%m-%dT%H', time.gmtime(bt - (hours - 1) * 3600))
    rows = [dict(r) for r in (prior or []) if r.get('harness') == 'phone' and h0 <= str(r.get('hour')) < hr]
    T, words = route_table(routes), phone_words(devices)
    for r in rows:                            # CALLS-TRUTH: a carried row the route table could not place then is placed now
        if not r.get('provider') and r.get('model'):
            r['provider'], r['key'] = place_phone(T, words.get(r.get('agent')), r['model'])
    rows += [{'agent': ph, 'harness': 'phone', 'key': key, 'provider': prov, 'hour': hr, 'requests': n, 'model': m}
             for ph, prov, key, m, n in phone_rows(rank, devices, routes, by_model=True)]
    names = sorted({r['agent'] for r in rows} | set(devices or {}))
    return [{'agent': a, 'harness': 'phone', 'requests': sum(r['requests'] for r in rows if r['agent'] == a),
             'unplaced': sum(r['requests'] for r in rows if r['agent'] == a and not r['provider'] and r['hour'] == hr)}
            for a in names], rows


def calls_table(now=None, found=None, hours=CALLS_HOURS, phones=None, prior_path=None):

    """the file's content: every agent's requests by UTC hour, key, provider and model over the last `hours` hours, and the
    rolling 60 minutes to `now` in 'last_60m' (LIVE-TRUE-HEADLINE, ported onto E5 11-20: the page's 'calls in the last
    hour' was the clock hour in progress for every seat and a rolling hour for the phones, so it fell from ~1,000 at :59
    to the phones alone at :01 while the burn was steady). The phones' part of last_60m is their door counts' own rolling
    hour (rank by_phone_1h), when the rank was built in the last hour."""
    now = now or time.time()
    h0 = int(now // 3600) - (hours - 1)
    rows, seen, w60 = collections.Counter(), [], collections.Counter()
    for name, harness, reader, key_of in (found if found is not None else calls_agents()):
        try:
            reqs = [(x[0], x[1], x[2] if len(x) > 2 else '') for x in reader(h0 * 3600) if x[0] <= now]
        except Exception as e:  # noqa: BLE001 (one unreadable log never stops the file)
            seen.append({'agent': name, 'harness': harness, 'error': '%s %s' % (type(e).__name__, str(e)[:80])})
            continue
        seen.append({'agent': name, 'harness': harness, 'requests': len(reqs)})
        for t, raw, mdl in reqs:
            rows[(name, harness, key_of(raw), provider_id(raw), time.strftime('%Y-%m-%dT%H', time.gmtime(t)), mdl)] += 1
            if t > now - 3600:
                w60[(name, harness, key_of(raw), provider_id(raw))] += 1
    # LIVE-TRUE models-not-shown: each row names the model its harness's own record gives (OpenCode model.id, Hermes
    # session_model_usage.model, dsh model/selection or request/context, Claude message.model); no 'model' when none does
    out_rows = [dict({'agent': a, 'harness': h, 'key': k, 'provider': p, 'hour': hr, 'requests': n}, **({'model': m} if m else {}))
                for (a, h, k, p, hr, m), n in sorted(rows.items())]
    if phones is None and found is None:                    # a live write: the phones' own records (PROVIDERS-TRUTH)
        rank, devs, routes, why = phone_sources(kept_devices(prior_path or CALLS_OUT))
        phones = {'rank': rank, 'devices': devs, 'routes': routes, 'why': why}
    if phones:
        prior = []
        try:
            prior = (json.load(open(prior_path or CALLS_OUT, encoding='utf-8')) or {}).get('rows') or []
        except (OSError, ValueError):
            pass
        pa, pr = phone_table(now, phones.get('rank'), phones.get('devices'), phones.get('routes'), prior, hours)
        seen += pa
        out_rows += pr
        try:
            bt = calendar.timegm(time.strptime(str((phones.get('rank') or {}).get('built') or ''), '%Y-%m-%dT%H:%M:%SZ'))
        except ValueError:
            bt = None
        if bt is not None and now - bt <= 3600:
            hr = time.strftime('%Y-%m-%dT%H', time.gmtime(bt))
            for r in pr:
                if r['hour'] == hr:
                    w60[(r['agent'], r['harness'], r['key'], r['provider'])] += r['requests']
        for w in phones.get('why') or []:
            seen.append({'agent': 'phones', 'harness': 'phone', 'error': w})
    iso = lambda t: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))  # noqa: E731
    return {'at': iso(now), 'hours': hours, 'agents': seen, 'rows': out_rows,
            'devices': dict((phones or {}).get('devices') or {}),
            'last_60m': {'from': iso(now - 3600), 'to': iso(now),
                         'rows': [{'agent': a, 'harness': h, 'key': k, 'provider': p, 'requests': n}
                                  for (a, h, k, p), n in sorted(w60.items())]}}


# DESK-CALLS (KEY-AUDIT t_2612081154320baa23, measured 12-08 15:27Z): every OpenCode and Hermes seat runs on the desktop, so
# its log is there and this laptop read them as 0 while they made 19,000 requests a day. The --write job asks the desktop
# for its own table (`--table`) and puts those seats in; an unreachable desktop keeps the rows written last.
DESK = 'b4l-desktop'
DESK_CMD = 'python -X utf8 -B Desktop/bull4life_engine_v9/tools/agent_calls.py --table'


def desk_table(run=None, host=DESK):
    """the desktop's own table, None when it does not answer"""
    import subprocess
    if run is None and not os.path.isfile(os.path.expanduser('~/.ssh/config')):
        return None                         # a machine (or a test home) with no ssh setup reaches no desktop
    try:
        p = (run or subprocess.run)(['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=15', host, DESK_CMD],
                                    capture_output=True, timeout=90, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        text = p.stdout.decode('utf-8', 'replace')
        return json.loads(next(ln for ln in text.splitlines() if ln.startswith('{')))
    except Exception:                       # noqa: BLE001 (the desktop is a source like any log: unread, never a crash)
        return None


def merge_desk(table, desk, prior=None):
    """`table` with the desktop's seats in it (marked where=desktop), in place of a seat this laptop read no request for"""
    if desk is None:                        # unreachable: the seats and rows written last stay, said as such
        kept = [dict(a, stale=True) for a in (prior or {}).get('agents') or [] if a.get('where') == 'desktop']
        names = {(a['agent'], a['harness']) for a in kept}
        add_rows = [r for r in (prior or {}).get('rows') or [] if (r.get('agent'), r.get('harness')) in names]
        add_60 = []
    else:
        kept = [dict(a, where='desktop') for a in desk.get('agents') or [] if a.get('requests')]
        names = {(a['agent'], a['harness']) for a in kept}
        add_rows = [r for r in desk.get('rows') or [] if (r.get('agent'), r.get('harness')) in names]
        add_60 = (desk.get('last_60m') or {}).get('rows') or []
    here = {(r['agent'], r['harness']) for r in table['rows']}
    kept = [a for a in kept if (a['agent'], a['harness']) not in here]       # a seat that works here is counted here
    names = {(a['agent'], a['harness']) for a in kept}
    table['agents'] = [a for a in table['agents'] if (a['agent'], a['harness']) not in names] + kept
    table['rows'] = table['rows'] + [r for r in add_rows if (r.get('agent'), r.get('harness')) in names]
    if table.get('last_60m') is not None:
        table['last_60m']['rows'] = table['last_60m']['rows'] + [r for r in add_60 if (r.get('agent'), r.get('harness')) in names]
    return table


def add_desk(path, prior, fetch=desk_table):
    """the file just written, with the desktop's seats merged in"""
    with open(path, encoding='utf-8') as f:
        t = json.load(f)
    return write_calls(path, merge_desk(t, fetch(), prior))


def write_calls(path=CALLS_OUT, table=None):
    """write the table whole (a temp file, then os.replace: a reader never sees half a file); returns the table"""
    table = table if table is not None else calls_table()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(table, f, indent=1)
    _safe_replace(tmp, path)
    return table


def write_cached(path=CALLS_OUT, cache_path=CALLS_CACHE, now=None):
    """write_calls through METERS-CACHE (the cache file kept at cache_path); returns the table. The phones' rows come from
    their own records exactly as a live write_calls() reads them (PROVIDERS-TRUTH: calls_table reads them by itself only
    when it is given no `found`)."""
    cache = load_cache(cache_path)
    rank, devs, routes, why = phone_sources(kept_devices(path))
    t = write_calls(path, calls_table(now, calls_agents(cache=cache),
                                      phones={'rank': rank, 'devices': devs, 'routes': routes, 'why': why}))
    save_cache(cache, cache_path)
    return t


# CALLS-WATCHDOG (engine 12-07, site 101115): the agent_calls_write job's --write run hung 11 times today with no output and
# no CPU (killed by the job's 300 s no-progress limit, the latest 18:29Z; a hub socket left in CLOSE_WAIT), and nothing said
# where it waited. A --write run now arms faulthandler: past WATCHDOG_S it prints EVERY thread's stack to stderr (the job's
# log) and exits, so a hang ends before the job's kill and names its own cause. The table written last stays as it was.
WATCHDOG_S = 240


def arm_watchdog(seconds=WATCHDOG_S, stream=None):
    """past `seconds` dump every thread's stack to `stream` (stderr) and exit the process (faulthandler, no thread of ours)"""
    import faulthandler
    f = stream or sys.stderr
    try:
        f.fileno()      # faulthandler needs a real fd; pytest's captured stderr (and StringIO) raise UnsupportedOperation
    except (AttributeError, OSError, ValueError):   # ValueError: a CLOSED stream's fileno - arming must never raise (PHONE-REVIEW 12-08)
        f = sys.__stderr__
    try:
        faulthandler.dump_traceback_later(seconds, exit=True, file=f)
    except (AttributeError, OSError, ValueError):
        pass            # a watchdog that cannot arm must never kill the run it guards


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--table' in argv:                                  # DESK-CALLS: this machine's harness logs only, one line
        print(json.dumps(calls_table(None, calls_agents())))
        return 0
    if '--write' in argv:
        arm_watchdog()
        i = argv.index('--write')
        path = argv[i + 1] if len(argv) > i + 1 and not argv[i + 1].startswith('--') else CALLS_OUT
        try:
            with open(path, encoding='utf-8') as f:
                prior = json.load(f)
        except (OSError, ValueError):
            prior = None
        if '--cache' in argv:                          # METERS-CACHE: the same file, only the moved sources read again
            j = argv.index('--cache')
            t = write_cached(path, argv[j + 1] if len(argv) > j + 1 and not argv[j + 1].startswith('--') else CALLS_CACHE)
        else:
            t = write_calls(path)
        if path == CALLS_OUT and os.path.isfile(path):
            t = add_desk(path, prior)
        print('agent_calls: %d agents, %d rows, %d requests in %d h -> %s' % (
            len(t['agents']), len(t['rows']), sum(r['requests'] for r in t['rows']), t['hours'], path))
        import faulthandler
        faulthandler.cancel_dump_traceback_later()        # done: a caller that lives on (a test run) is never ended later
        return 0
    if '--day' in argv:
        rows = read_day(argv[argv.index('--day') + 1])
        print(json.dumps(rows, indent=1) if '--json' in argv else '\n'.join(day_line(r) for r in rows))
        return 0
    rows = read()
    if '--json' in argv:
        print(json.dumps(rows, indent=1))
    else:
        for r in rows:
            print(line(r))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
