#!/usr/bin/env python
"""last_model.py - ONE answer to "which model is this seat running": the model that answered its LAST turn.

MODEL-TRUTH-2 (site's row t_26111704250187dc8c, the admin 11-17 04:1xZ via engine 78680: "the session keeps model
gemini-3.8-flash while the profile's own model is inclusionai/ling-3.2-flash:free ... WHAT WE RUNNING GEMINI FLASH OR
LING 3.2 WHY THE NAMING IN SUCH CHAOS"). Three places used to answer differently: the pane printed the profile's
`model.default` (only the FIRST choice), the live page printed the router's newest pick, the agent table had a third
read. This module is the one reader; `last_model(seat)` returns the same record for all of them:

    {'model': 'ling-3.2-flash', 'raw': 'inclusionai/ling-3.2-flash:free', 'route': 'OpenRouter',
     'key_name': 'b4l-nous-a1', 'backup': False, 'at': '2026-11-17T05:40:12Z', 'age_min': 3,
     'source': 'its newest Hermes session', 'why': '', 'words': 'ling-3.2-flash - OpenRouter - b4l-nous-a1'}

The stores, and only the stores (a pin in a config is a wish, not a fact):
  * Hermes seats (`<profile>/state.db`): the newest `sessions` row holds `model` (the model that session runs on) plus
    `billing_provider` and `billing_base_url`; `messages` has no model column. Measured 11-17: router4's newest session
    ran `meituan/longcat-2.5:free` on openrouter.ai while its config said ling-3.2-flash:free - the store wins.
  * OpenCode seats (`<seat>/data/opencode/opencode.db`): the newest `session_message` row of type 'assistant' carries
    the model and provider under `model` or in top-level `modelID` and `providerID` fields.
  * Phones: the hub's public GET /cc/api/v2/devices gives `model` and `model_at` (what the phone reported with its own
    last answer). A phone that reports none says "not reported" - never a guess.
  * Claude app seats: the open app session's own record (passed in; the feed reads it).
  * A seat whose runner writes one line a run (RUN_LOGS): free_engine's logs/runs.jsonl, gemini_paid's turns.jsonl. The newest
    run that did not fail names the model, and it wins over an older store of the same name (MODEL-FROM-LOG, site 12-02: the
    app and the live page said free_engine runs flint-v1.0, from the Hermes profile it left on 12-01, while 22 of its 22 good
    runs were nemotron; and gemini_paid gemini-3.8-flash-low, the word it wrote on the hub before Google took that model away).

The words are the brief's: the model's own name without maker or ':free', then the route, then the key's NAME, e.g.
`ling-3.2-flash - OpenRouter - OR_KEY_A2`; a seat that fell off its default says `gemini-3.8-flash (its backup) -
Google - GOOGLE_KEY_A1`. A key NAME is never a value (Rule 0.1): only the name the provider field carries.

    python -X utf8 -B tools/last_model.py --selftest      # the planted stores; every plant red before it was written
    python -X utf8 -B tools/last_model.py                 # every seat now, one line each
"""
import glob
import json
import os
import re
import sqlite3
import sys
import time

HOME = os.path.expanduser('~')
OC_HOME = os.path.join(HOME, 'B4L_OpenCode')                                   # <seat>/data/opencode/opencode.db
HERMES_HOME = os.path.join(HOME, 'AppData', 'Local', 'hermes', 'profiles')      # <profile>/state.db
AGENTS_HOME = os.path.join(HOME, 'B4L', 'agents')                               # <seat>/<one of RUN_LOGS>
RUN_LOGS = (os.path.join('logs', 'runs.jsonl'), 'turns.jsonl')                  # one JSON line a run: {at, model, ...}
W_DEVICES = 'https://bull4life.com/cc/api/v2/devices'                           # the hub's tokenless devices route

# the seat's star name and the store that holds it (seat_roster in the CC owns the names; this is the fallback map).
# 'polaris': 'opencode1' is MEASURED disk layout (folders lyra/opencode1-3/orion, lyra and vega on 11-21, row t_26112103160542949d:
# the map lacked it, so when seat_roster cannot import the fallback answered no-store for a seat that HAS one).
STAR_TO_STORE = {'sirius': 'router4', 'deneb': 'router2', 'altair': 'router3', 'rigel': 'router1', 'polaris': 'opencode1'}
STORE_TO_STAR = {v: k for k, v in STAR_TO_STORE.items()}

# the routes we run on, by the base url the store records (a route word, never a url, is what a person reads)
ROUTES = (
    ('openrouter.ai', 'OpenRouter'), ('api.openai.com', 'OpenAI'), ('nousresearch', 'Nous'),
    ('aliyuncs.com', 'Qwen plan'), ('googleapis.com', 'Google'), ('anthropic.com', 'Anthropic'),
    ('opencode.ai', 'old gate'), ('deepseek.com', 'DeepSeek'), ('moonshot', 'Moonshot'), ('z.ai', 'Z.ai'),
    ('127.0.0.1:4001', 'NVIDIA'),                                              # the laptop's own proxy to NVIDIA NIM (nim_proxy.py)
)
KEY_NAME = re.compile(r'^[A-Za-z][A-Za-z0-9_.-]{2,}$')      # a key NAME ('b4l-nous-a1', 'OR_KEY_A2'), never a value
NOT_KEY = ('custom', 'default', 'none', 'null', '')


def _ro_db(path):
    """a seat's store opened READ-ONLY (the seat owns it; nothing here ever writes it)"""
    return sqlite3.connect('file:%s?mode=ro' % path.replace(os.sep, '/'), uri=True, timeout=2)


def short_model(model):
    """the model's own name: no maker prefix, no ':free' tag (`inclusionai/ling-3.2-flash:free` -> `ling-3.2-flash`)"""
    m = str(model or '').strip()
    if not m:
        return ''
    m = m.rstrip('/')                                 # a trailing slash (or '.../ ') leaves no final empty segment
    parts = [p for p in m.split('/') if p]
    m = parts[-1] if parts else ''
    m = re.sub(r':(free|beta|preview)$', '', m)
    return m.strip()


def route_word(provider='', base_url=''):
    """the route a person reads: 'OpenRouter', 'Nous', 'Qwen plan', ... (the provider word when nothing matches)"""
    pstr = '' if provider is None else str(provider)
    bstr = '' if base_url is None else str(base_url)
    text = ('%s %s' % (pstr, bstr)).lower()
    for needle, word in ROUTES:
        if needle in text:
            return word
    p = pstr.strip()
    return '' if p.lower() in ('custom', 'default') else p


def key_name(provider=''):
    """the key's NAME when the store's provider field carries one ('b4l-nous-a1'), else '' (never a key's value)"""
    p = str(provider or '').strip()
    if p.lower() in NOT_KEY or '://' in p or not KEY_NAME.match(p):
        return ''
    return p


def _iso(t):
    try:
        return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(float(t)))
    except (TypeError, ValueError):
        return ''


def _age_min(at, now=None):
    if not at:
        return None
    try:
        import calendar
        t = calendar.timegm(time.strptime(str(at)[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, TypeError):
        return None
    return max(0, int(((now if now is not None else time.time()) - t) / 60))


def _hermes_default(home):
    """the profile's `model.default` - the FIRST choice, kept only to say 'it is off its default', never shown as truth"""
    for name in ('config.yaml', 'config.yml'):
        p = os.path.join(home, name)
        if not os.path.isfile(p):
            continue
        try:
            with open(p, encoding='utf-8') as f:
                text = f.read()
        except OSError:
            return ''
        m = re.search(r'^model:[ \t]*\n(?:[ \t]+.*\n)*?[ \t]+default:[ \t]*([^\n]+)', text, re.M)
        if m:
            value = m.group(1).strip()
            if not value.startswith(('"', "'")):
                value = re.split(r'(?:^|[ \t]+)#', value, maxsplit=1)[0]
                return '' if value in ('null', 'Null', 'NULL', '~') else value
            quoted = re.fullmatch(r"""(["'])([^"'\\]*)\1(?:[ \t]+#.*)?""", value)
            if quoted:
                return quoted.group(2).strip()
        try:
            import yaml
            val = (yaml.safe_load(text) or {}).get('model')
            if isinstance(val, dict):
                d = val.get('default')
                return ('' if d is None else str(d)).strip()     # 0 / False are real values, not 'missing'
            if isinstance(val, str):
                return val.strip()
        except Exception:
            pass
    return ''


def hermes_truth(profile, home=None, recent=6):
    """the newest Hermes session's own model plus its route and key name - and whether the seat is off its default
    (it ran on the profile's default in one of its last `recent` sessions and is not on it now: 'its backup')."""
    try:
        limit = int(recent)
    except (TypeError, ValueError, OverflowError):
        return None
    if limit <= 0:
        return None
    home = home or os.path.join(HERMES_HOME, str(profile))
    db = os.path.join(home, 'state.db')
    if not os.path.isfile(db):
        return None
    try:
        c = _ro_db(db)
        try:
            rows = c.execute('SELECT model, billing_provider, billing_base_url, started_at FROM sessions '
                             'ORDER BY started_at DESC LIMIT ?', (min(limit, 2**63 - 1),)).fetchall()
        finally:
            c.close()
    except (sqlite3.Error, OSError):
        return None
    if not rows:
        return None
    model, provider, base, started = (rows[0][0] or ''), (rows[0][1] or ''), (rows[0][2] or ''), rows[0][3]
    default = _hermes_default(home)
    older = [str(r[0] or '') for r in rows[1:]]
    short = short_model
    backup = bool(model and default and short(model) != short(default) and short(default) in [short(o) for o in older])
    return {'model': short_model(model), 'raw': model, 'route': route_word(provider, base),
            'key_name': key_name(provider), 'backup': backup, 'at': _iso(started),
            'source': 'its newest Hermes session', 'why': '', 'profile': str(profile),
            'default': short_model(default)}


def oc_truth(seat, home=None):
    """the newest OpenCode assistant message's own model and provider (an older message never wins)"""
    home = home or os.path.join(OC_HOME, str(seat))
    db = os.path.join(home, 'data', 'opencode', 'opencode.db')
    if not os.path.isfile(db):
        return None
    try:
        c = _ro_db(db)
        try:
            row = c.execute("SELECT time_created, data FROM session_message WHERE type='assistant' "
                            'ORDER BY time_created DESC LIMIT 1').fetchone()
        finally:
            c.close()
    except (sqlite3.Error, OSError):
        return None
    if not row:
        return None
    try:
        blob = json.loads(row[1]) or {}
    except ValueError:
        return None
    if not isinstance(blob, dict):
        return None
    m = blob.get('model') if isinstance(blob.get('model'), dict) else {}
    raw = str(m.get('id') or m.get('modelID') or blob.get('modelID') or '')
    provider = str(m.get('providerID') or m.get('provider') or blob.get('providerID') or '')
    if not raw:
        return None
    try:
        at = _iso(float(row[0]) / 1000.0) if row[0] is not None else ''
    except (TypeError, ValueError):
        at = ''
    return {'model': short_model(raw), 'raw': raw, 'route': route_word(provider, ''), 'key_name': key_name(provider),
            'backup': False, 'at': at,
            'source': 'its newest OpenCode answer', 'why': '', 'seat': str(seat)}


_DEVICES = [0.0, None, 0.0]       # (fetched_at, the_list, last_good_at) - one fetch serves all seats for DEVICES_TTL_S
DEVICES_TTL_S = 60
PHONE_TIMEOUT_S = 4.0


def log_truth(seat, home, tail=65536):
    """the model of the newest run a seat's own runner wrote down that did not fail, else of its newest run; None with no such log.
    Untagged runs belong to the per-seat directory. A run failed when its line says so:
    `error`, an `rc` that is not 0, or a `status` that is not SUCCESS."""
    for rel in RUN_LOGS:
        try:
            with open(os.path.join(home, rel), 'rb') as f:
                f.seek(0, 2)
                f.seek(max(0, f.tell() - tail))
                lines = f.read().decode('utf-8', 'replace').splitlines()
        except OSError:
            continue
        runs = []
        for ln in lines:
            try:
                r = json.loads(ln)
            except ValueError:
                continue                                                       # the first line of the tail may be cut
            if (isinstance(r, dict) and r.get('seat') in (None, str(seat))
                    and str(r.get('model') or '').strip()):
                runs.append(r)
        if not runs:
            continue
        def _no_error(r):
            e = r.get('error')
            return e is None or e is False        # absent, or an explicit boolean false: a good run; 0/'' are not the same
        good = [r for r in runs if _no_error(r) and r.get('rc') in (None, 0) and r.get('status') in (None, 'SUCCESS')]
        r = (good or runs)[-1]
        raw = str(r['model']).strip()
        return {'model': short_model(raw), 'raw': raw, 'route': route_word('', r.get('base') or ''), 'key_name': '', 'backup': False,
                'at': str(r.get('at') or ''), 'source': 'its newest run' if good else 'its newest run, which failed', 'why': ''}
    return None


def phone_truth(seat, devices=None, now=None):
    """a phone's self-reported model from the hub's devices route, "not reported" when it holds none"""
    devs = devices
    t_now = now if now is not None else time.time()
    if devs is None and _DEVICES[1] is not None and t_now - _DEVICES[0] < DEVICES_TTL_S:
        # DEVICES-ONCE: cached devices list under TTL answers without network
        devs = _DEVICES[1]
    if devs is None:
        try:
            import urllib.request
            with urllib.request.urlopen(W_DEVICES, timeout=PHONE_TIMEOUT_S) as r:      # noqa: S310 (our own https hub)
                devs = (json.load(r) or {}).get('devices') or []
            _DEVICES[0], _DEVICES[1], _DEVICES[2] = t_now, devs, t_now
        except Exception:                                                              # noqa: BLE001 (keep last good value)
            _DEVICES[0] = t_now                                                        # bound failed attempts: back off for TTL
            devs = _DEVICES[1] if _DEVICES[1] is not None else []
    for d in devs or []:
        if str(d.get('name') or '') != str(seat):
            continue
        raw = str(d.get('model') or '').strip()
        at = ''
        if d.get('model_at'):
            try:
                at = _iso(float(d['model_at']))
            except (TypeError, ValueError):
                at = ''
        if not raw:
            return {'model': '', 'raw': '', 'route': '', 'key_name': '', 'backup': False, 'at': at,
                    'source': 'the hub devices route', 'why': 'not reported by the phone', 'seat': str(seat)}
        return {'model': short_model(raw), 'raw': raw, 'route': '', 'key_name': '', 'backup': False, 'at': at,
                'source': 'the hub devices route', 'why': '', 'seat': str(seat)}
    return {'model': '', 'raw': '', 'route': '', 'key_name': '', 'backup': False, 'at': '',
            'source': 'the hub devices route', 'why': 'the phone has no row on the devices route', 'seat': str(seat)}


def internal_name(name):
    """the seat's internal id (the folder of its store) - 'polaris' is opencode1, 'sirius' is router4"""
    try:
        cc = os.path.join(HOME, 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        import seat_roster as SR                                        # noqa: N812
        return SR.internal(name) or name
    except Exception:                                                    # noqa: BLE001 (the fallback map still answers)
        return name


def store_of(seat, oc_home=None, hermes_home=None):
    """(kind, path) of the store that holds this seat, by the star name, the roster's internal id, and the fallback map"""
    raw = str(seat).strip() if seat is not None else ''
    if not raw:
        return '', ''
    names = []
    for n in (raw, internal_name(raw), STAR_TO_STORE.get(raw, raw), STORE_TO_STAR.get(raw, raw)):
        if n and n not in names:
            names.append(n)
    for n in names:
        oc = os.path.join(oc_home or OC_HOME, n)
        if os.path.isfile(os.path.join(oc, 'data', 'opencode', 'opencode.db')):
            return 'opencode', oc
    for n in names:
        h = os.path.join(hermes_home or HERMES_HOME, n)
        if os.path.isfile(os.path.join(h, 'state.db')):
            return 'hermes', h
    return '', ''


# LAST-MODEL-DESKTOP (engine_helper 12-10, row t_261210004402a7f0c5): the free seats run on b4l-desktop, so this laptop's copies of
# their stores are 6 to 11 days old (12-10: the table said deneb glm-5.4 and sirius tinsel-alpha, while deneb's desktop store answered
# muse-ember-1.1 at 00:38Z; SEAT-REMODEL-1210 was ordered on the stale reading). One ssh runs THIS file's own reader on the desktop
# (source on stdin, nothing deployed: the desktop's HOME and stores), and the newest answer of the two wins.
DESK_HOST = 'b4l-desktop'
DESK_TTL_S = 300          # one ssh per five minutes serves every seat of every table build in this process
DESK_TIMEOUT_S = 40
NO_DESK = [os.environ.get('B4L_NO_DESK') == '1']       # the desktop's own run never asks the desktop (main --json sets it)


def _desk_live(oc_home, hermes_home, agents_home):
    """a live call: no planted store, not the desktop's own run, not a pytest run (a test never opens an ssh)"""
    return (oc_home is None and hermes_home is None and agents_home is None and not NO_DESK[0]
            and 'PYTEST_CURRENT_TEST' not in os.environ)
_DESK = [0.0, None]       # (fetched_at, {star name: record} | None when the desktop did not answer)


def _desk_run(src, host=DESK_HOST, timeout=DESK_TIMEOUT_S):
    """the desktop reader's stdout: this file's source on stdin, '' when ssh failed (never raises)"""
    import subprocess
    try:
        p = subprocess.run(['ssh', '-o', 'BatchMode=yes', '-o', 'LogLevel=ERROR', '-o', 'ConnectTimeout=8', host,
                            'python -X utf8 - --json'], input=src.encode('utf-8'), capture_output=True, timeout=timeout)
        return p.stdout.decode('utf-8', 'replace') if p.returncode == 0 else ''
    except (OSError, subprocess.SubprocessError):
        return ''


def desk_records(now=None, run=None):
    """{star name: finished record} of every seat the DESKTOP holds a store for (a seat it has none for is left out), cached
    DESK_TTL_S; None when the desktop did not answer. `run(src)` is the transport (a test plants it)."""
    t = time.time() if now is None else now
    if _DESK[0] and t - _DESK[0] < DESK_TTL_S:
        return _DESK[1]
    recs = None
    try:
        with open(__file__, encoding='utf-8') as f:
            out = (run or _desk_run)(f.read())
        got = json.loads(out) if out and out.strip() else None
        if isinstance(got, dict):
            recs = {k: v for k, v in got.items() if isinstance(v, dict) and v.get('model') and v.get('source') != 'no store read'}
    except (OSError, ValueError):
        recs = None
    _DESK[0], _DESK[1] = t, recs
    return recs


def last_model(seat, oc_home=None, hermes_home=None, devices=None, app_model='', now=None, agents_home=None, desk='auto'):
    """{model, route, key_name, at, source, why, backup, raw, words}: the model that answered this seat's LAST turn.
    A phone reads the devices route; a Claude app seat its open session; else the seat's own store - this laptop's, or the
    desktop's when that answered later (`desk`: 'auto' reads it on a live call only, a dict is a planted answer, 'down' a
    planted silence, None skips it); a seat with no store says so in `why` and never suggests a model."""
    seat = str(seat or '')
    if re.match(r'^phone', seat, re.I):
        return finish(phone_truth(seat, devices=devices), now)
    if app_model:
        return finish({'model': short_model(app_model), 'raw': str(app_model), 'route': '', 'key_name': '',
                       'backup': False, 'at': '', 'source': 'its open app session', 'why': ''}, now)
    # a test that plants its stores (oc_home, hermes_home) never reads this laptop's real logs
    logs = agents_home or (None if (oc_home or hermes_home) else AGENTS_HOME)
    rec = log_truth(seat, os.path.join(logs, seat)) if logs and re.fullmatch(r'[a-z][a-z0-9_]*', seat) else None
    if rec:
        return finish(rec, now)
    kind, path = store_of(seat, oc_home=oc_home, hermes_home=hermes_home)
    rec = None
    if kind == 'opencode':
        rec = oc_truth(os.path.basename(path), home=path)
    elif kind == 'hermes':
        rec = hermes_truth(os.path.basename(path), home=path)
    if desk == 'auto':
        live = _desk_live(oc_home, hermes_home, agents_home)
        desk = (desk_records() or 'down') if live else None
    down = desk == 'down'
    d = desk.get(star_name(seat)) if isinstance(desk, dict) else None
    if d and (not rec or d.get('at', '') >= (rec.get('at') or '')):
        return finish(dict(d, source=str(d.get('source') or 'its newest answer') + ' (desktop)'), now)
    if rec:
        if down:
            rec = dict(rec, why=(rec.get('why') or '') + ' (the desktop did not answer: this is the laptop copy)')
        return finish(rec, now)
    return finish({'model': '', 'raw': '', 'route': '', 'key_name': '', 'backup': False, 'at': '',
                   'source': 'no store read', 'why': 'no session store for this seat on the laptop'
                   + (' (the desktop did not answer)' if down else '')}, now)


def finish(rec, now=None):
    """the one record shape every caller reads, with the brief's words"""
    r = dict(rec or {})
    r.setdefault('model', '')
    r.setdefault('raw', '')
    r.setdefault('route', '')
    r.setdefault('key_name', '')
    r.setdefault('backup', False)
    r.setdefault('at', '')
    r.setdefault('source', '')
    r.setdefault('why', '')
    r['age_min'] = _age_min(r.get('at'), now)
    if r['key_name'] and r['key_name'] == r['route']:
        r['key_name'] = ''          # a plan ('opencode-go') is the route, not the key's name: it is shown once
    parts = []
    if r['model']:
        parts.append(r['model'] + (' (its backup)' if r.get('backup') else ''))
        if r['route']:
            parts.append(r['route'])
        if r['key_name']:
            parts.append(r['key_name'])
    r['words'] = ' - '.join(parts) if parts else ('not reported' if not r['why'] else 'not reported: ' + r['why'])
    return r


def _roster():
    """the fleet's seat names from agent_ctl's own roster (a test profile is not a seat), () when it cannot be read"""
    try:
        cc = os.path.join(HOME, 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        import agent_ctl as A                                       # noqa: N812 (the CC's own roster)
        return tuple(a['name'] for a in A.AGENTS if isinstance(a, dict) and a.get('name'))
    except Exception:                                                # noqa: BLE001 (the store scan still answers)
        return ()


def star_name(name):
    """the seat's star name (the one the board and the page use) - the CC's seat_roster owns the renames"""
    try:
        cc = os.path.join(HOME, 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        import seat_roster as SR                                        # noqa: N812
        current = SR.current(name)
        if current and current != name:
            return current
    except Exception:                                                    # noqa: BLE001 (the fallback map still answers)
        pass
    return STORE_TO_STAR.get(name, name)


def fleet(seats=None, devices=None, now=None):
    """every seat we can name, one record each: the roster when it answers, else the stores we find"""
    if seats is not None:
        names = list(seats)
    else:
        names = list(_roster())
        if not names:
            names = sorted(set([STORE_TO_STAR.get(n, n) for n in _store_dirs(HERMES_HOME)] + _store_dirs(OC_HOME)))
    names += [str(d.get('name')) for d in (devices or []) if d.get('name') and d.get('name') not in names]
    names = list(dict.fromkeys(str(n) for n in names))          # one entry per input name, first occurrence wins
    # the dict is keyed by the seat's star name (the page's name); `n in names` was always true (dead branch).
    # two names that map to one star name are the same seat (star_name is bijective), so the collapse loses nothing.
    return {star_name(n): last_model(n, devices=devices, now=now) for n in names}


def _store_dirs(home):
    if not home:
        return []
    out = []
    for db in glob.glob(os.path.join(home, '*', 'state.db')) + glob.glob(os.path.join(home, '*', 'data', 'opencode', 'opencode.db')):
        n = db.split(os.sep)
        out.append(n[-1 - (2 if n[-1] == 'opencode.db' else 0)] if False else os.path.basename(
            os.path.dirname(db) if n[-1] == 'state.db' else os.path.dirname(os.path.dirname(os.path.dirname(db)))))
    return out


# -- the selftest: planted stores only, and every plant red before it was written -----------------------------------
def selftest():
    import tempfile
    ok = [0, 0]

    def check(name, got, want):
        ok[1] += 1
        if got == want:
            ok[0] += 1
        else:
            print('FAIL %s\n  got %r\n want %r' % (name, got, want))

    def mk_hermes(root, name, sessions, default='inclusionai/ling-3.2-flash:free'):
        h = os.path.join(root, name)
        os.makedirs(h, exist_ok=True)
        c = sqlite3.connect(os.path.join(h, 'state.db'))
        c.execute('CREATE TABLE sessions (model TEXT, billing_provider TEXT, billing_base_url TEXT, started_at REAL)')
        for s in sessions:
            c.execute('INSERT INTO sessions VALUES (?,?,?,?)', s)
        c.commit()
        c.close()
        with open(os.path.join(h, 'config.yaml'), 'w', encoding='utf-8') as f:
            f.write('model:\n  default: %s\n  fallbacks:\n  - gemini-3.8-flash\n' % default)
        return h

    root = tempfile.mkdtemp(prefix='lm_')
    # PLANT 1: the newest session's model wins over the profile's default, and the seat is marked as off its default
    mk_hermes(root, 'router4', [
        ('inclusionai/ling-3.2-flash:free', 'custom', 'https://openrouter.ai/api/v1', 1794885880.0),
        ('gemini-3.8-flash', 'custom', 'https://openrouter.ai/api/v1', 1794888630.0)])
    r = last_model('sirius', hermes_home=root, now=1794888740.0)
    check('MODEL-TRUTH-2: the newest Hermes session wins over the profile default', r['model'], 'gemini-3.8-flash')
    check('MODEL-TRUTH-2: off its default -> says so, with route and key name',
          (r['backup'], r['route'], r['words'].startswith('gemini-3.8-flash (its backup) - OpenRouter')),
          (True, 'OpenRouter', True))
    check('MODEL-TRUTH-2: a star seat name finds its store (sirius -> router4)', r['raw'], 'gemini-3.8-flash')
    check('MODEL-TRUTH-2: the age comes from the session start, not from now()', r['age_min'], 1)
    # PLANT 2: a key NAME is shown, a route-only word ('custom') is not
    mk_hermes(root, 'router1', [('stepfun/step-3.7-flash:free', 'b4l-nous-a1',
                                 'https://inference-api.nousresearch.com/v1', 1794886628.0)])
    r1 = last_model('rigel', oc_home=os.path.join(root, 'no_opencode'), hermes_home=root, now=1794886700.0)
    check('MODEL-TRUTH-2: a provider field that is a key NAME shows it, with its route',
          (r1['key_name'], r1['route'], r1['model']), ('b4l-nous-a1', 'Nous', 'step-3.7-flash'))
    mk_hermes(root, 'router2', [('qwen3.8-flash', 'custom', 'https://x.aliyuncs.com/compatible-mode/v1', 1794886000.0)])
    check('MODEL-TRUTH-2: provider "custom" is never shown as a key name',
          last_model('deneb', hermes_home=root, now=1794886100.0)['key_name'], '')
    # PLANT 3: an OpenCode store's newest assistant message wins, and an older one never does. The store folder is
    # the INTERNAL id ('opencode1', the measured disk layout; the old fixture said 'polaris', a folder that does not
    # exist) while the call is the STAR name - so the fallback map, not luck, answers (row t_26112103160542949d).
    seat = os.path.join(root, 'opencode', 'opencode1')
    os.makedirs(os.path.join(seat, 'data', 'opencode'), exist_ok=True)
    c = sqlite3.connect(os.path.join(seat, 'data', 'opencode', 'opencode.db'))
    c.execute('CREATE TABLE session_message (time_created INTEGER, type TEXT, data TEXT)')
    for t, mid in ((1000, 'claude-sonnet-5-5'), (2000, 'deepseek-v4.1-flash-1017')):
        c.execute('INSERT INTO session_message VALUES (?,?,?)',
                  (t, 'assistant', json.dumps({'model': {'id': mid, 'providerID': 'anthropic'}})))
    c.commit()
    c.close()
    ro = last_model('polaris', oc_home=os.path.join(root, 'opencode'), hermes_home=root, now=2002.0)
    check('MODEL-TRUTH-2: the newest OpenCode assistant message wins over an older one',
          (ro['model'], ro['source']), ('deepseek-v4.1-flash-1017', 'its newest OpenCode answer'))
    # the fallback map WITHOUT the roster: None in sys.modules makes `import seat_roster` raise ImportError, which
    # internal_name swallows and answers the star name itself - the map is what must still find the store
    # (red without STAR_TO_STORE['polaris']: dropping the hop at store_of's name list kept 252 checks green today)
    _saved_sr = sys.modules.get('seat_roster')
    sys.modules['seat_roster'] = None
    try:
        kind, path = store_of('polaris', oc_home=os.path.join(root, 'opencode'), hermes_home=root)
        check('MODEL-TRUTH-2: the fallback map resolves the star to its store when seat_roster cannot import',
              (kind, os.path.basename(path)), ('opencode', 'opencode1'))
    finally:
        if _saved_sr is None:
            sys.modules.pop('seat_roster', None)
        else:
            sys.modules['seat_roster'] = _saved_sr
    # PLANT 4: a phone with no model says "not reported", never a guess
    check('MODEL-TRUTH-2: a phone that reported no model says so and invents nothing',
          last_model('phone_s23', devices=[{'name': 'phone_s23', 'model': '', 'model_at': 1794880000}])['words'],
          'not reported: not reported by the phone')
    check('MODEL-TRUTH-2: a phone that reported one shows it with its age',
          (last_model('phone_honor', devices=[{'name': 'phone_honor', 'model': 'beam-free', 'model_at': 1794880000}],
                      now=1794880120.0)['model'], last_model('phone_honor', devices=[{'name': 'phone_honor',
                                                                                     'model': 'beam-free',
                                                                                     'model_at': 1794880000}],
                                                             now=1794880120.0)['age_min']),
          ('beam-free', 2))
    # MODEL-FROM-LOG (site 12-02): a seat's own run log names its model, over an older store of the same name
    ah = os.path.join(root, 'agents')
    for who, rel, lines in (
            ('loop_seat', os.path.join('logs', 'runs.jsonl'), [
                {'at': '2026-12-02T14:41:59Z', 'model': 'nvidia/nemotron-3.5-super-vl-120b-a12b', 'base': 'http://127.0.0.1:4001', 'rc': 0, 'error': False},
                {'at': '2026-12-02T15:15:00Z', 'model': 'recursive/flint-v1.0', 'base': 'https://ai-gateway.vercel.sh', 'rc': 1, 'error': True}]),
            ('agy_seat', 'turns.jsonl', [
                {'at': '2026-12-01T02:00:00Z', 'status': 'NO_MODEL', 'model': 'gemini-3.8-flash-low'},
                {'at': '2026-12-02T15:44:18Z', 'status': 'SUCCESS', 'model': 'gemini-4-hydrogen-low'}]),
            ('dead_seat', 'turns.jsonl', [{'at': '2026-12-01T02:00:00Z', 'status': 'ERROR', 'model': 'gone-model'}]),
            ('empty_seat', 'turns.jsonl', [])):
        p = os.path.join(ah, who, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write('cut line with no start}\n' + ''.join(json.dumps(x) + '\n' for x in lines))
    mk_hermes(root, 'loop_seat', [('recursive/flint-v1.0', 'custom', 'https://ai-gateway.vercel.sh', 1794880000.0)])
    import calendar
    rl = last_model('loop_seat', hermes_home=root, agents_home=ah, now=calendar.timegm((2026, 12, 2, 14, 51, 59)))
    check('MODEL-FROM-LOG: the newest run that did not fail names the model, not the store it left and not a failed run',
          (rl['words'], rl['at'], rl['age_min'], rl['source']),
          ('nemotron-3.5-super-vl-120b-a12b - NVIDIA', '2026-12-02T14:41:59Z', 10, 'its newest run'))
    check('MODEL-FROM-LOG: an Antigravity seat reads its turns', last_model('agy_seat', hermes_home=root, agents_home=ah)['model'], 'gemini-4-hydrogen-low')
    check('MODEL-FROM-LOG: with only failed runs it is the last one tried, and the source says so',
          [last_model('dead_seat', hermes_home=root, agents_home=ah)[k] for k in ('model', 'source')], ['gone-model', 'its newest run, which failed'])
    check('MODEL-FROM-LOG: an empty log falls to the store, and a planted store never meets the real logs',
          [last_model('empty_seat', hermes_home=root, agents_home=ah)['model'], last_model('loop_seat', hermes_home=root)['model']], ['', 'flint-v1.0'])
    # PLANT 5: a seat with no store never suggests the registry word or a default
    rs = last_model('nobody_here', oc_home=os.path.join(root, 'opencode'), hermes_home=root)
    check('MODEL-TRUTH-2: a seat with no store says so, with no model', (rs['model'], rs['words'].startswith('not reported')),
          ('', True))
    # PLANT 6: the name cleaning and the route words
    check('MODEL-TRUTH-2: short_model drops the maker and the :free tag',
          short_model('inclusionai/ling-3.2-flash:free'), 'ling-3.2-flash')
    check('MODEL-TRUTH-2: the route words',
          [route_word('', 'https://openrouter.ai/api/v1'), route_word('', 'https://inference-api.nousresearch.com/v1'),
           route_word('custom', 'https://token-plan.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1')],
          ['OpenRouter', 'Nous', 'Qwen plan'])
    check('MODEL-TRUTH-2: a :-tagged model keeps its name', short_model('gpt-5.5:beta'), 'gpt-5.5')
    # FREE-PLANTS (atlas 11-22, row t_261121145947003cad): three plants for the three real survivors of
    # polaris/current/audit/tools-last-model.md (M3 M6 M8); M10 is EQUIVALENT by that report's own proof
    # (fleet() keys the dict by star name, so the dropped guard only re-reads one store) - named, not tested.
    check('MODEL-TRUTH-2: custom/default are provider KINDS, never a route word',
          [route_word('default', ''), route_word('custom', '')], ['', ''])
    # the session window is EXACTLY `recent`: a default that ran only in the 7th-newest session is not 'its backup'
    mk_hermes(root, 'router7', [('gemini-3.8-flash', 'custom', 'https://openrouter.ai/api/v1', 2000.0 + i) for i in range(6)]
              + [('inclusionai/ling-3.2-flash:free', 'custom', 'https://openrouter.ai/api/v1', 1000.0)])
    check('MODEL-TRUTH-2: LIMIT is the promised window - 7th-place default is NOT backup, a widened read IS',
          [hermes_truth('router7', home=os.path.join(root, 'router7'), recent=6)['backup'],
           hermes_truth('router7', home=os.path.join(root, 'router7'), recent=7)['backup']], [False, True])
    # the OpenCode store writes time_created in MILLISECONDS: /1000 lands the row at its true minute.
    # (a full 2023-scale epoch would make the /1.0 mutant CRASH gmtime out of range - red, but a crash
    # is a worse deciding line than a FAIL; 2e9 ms is in range under both readings and tells the unit apart)
    seat8 = os.path.join(root, 'opencode', 'opencode8')
    os.makedirs(os.path.join(seat8, 'data', 'opencode'), exist_ok=True)
    c8 = sqlite3.connect(os.path.join(seat8, 'data', 'opencode', 'opencode.db'))
    c8.execute('CREATE TABLE session_message (time_created INTEGER, type TEXT, data TEXT)')
    c8.execute('INSERT INTO session_message VALUES (?,?,?)',
               (2000000000, 'assistant', json.dumps({'model': {'id': 'kimi-k3', 'providerID': 'openrouter'}})))
    c8.commit()
    c8.close()
    check('MODEL-TRUTH-2: an OpenCode store time is milliseconds - 2e9 reads 1970-01-24T03:33:20Z, not 2033',
          (oc_truth('opencode8', home=seat8) or {}).get('at'), '1970-01-24T03:33:20Z')
    # PLANT 8 (LAST-MODEL-DESKTOP): the desktop's later answer wins, an older one never does, and a silent desktop is said
    # (red before the merge existed: the laptop's 1970 copy answered deepseek for a seat the desktop ran on muse)
    oc_h = os.path.join(root, 'opencode')
    dsk = {'polaris': {'model': 'muse-ember-1.1', 'raw': 'meta/muse-ember-1.1:free', 'route': 'OpenRouter', 'key_name': '',
                       'at': '2026-12-10T00:38:06Z', 'source': 'its newest OpenCode answer', 'backup': False, 'why': ''}}
    rd = last_model('polaris', oc_home=oc_h, hermes_home=root, now=2002.0, desk=dsk)
    check('LAST-MODEL-DESKTOP: a later desktop answer wins over the laptop copy',
          (rd['model'], rd['source']), ('muse-ember-1.1', 'its newest OpenCode answer (desktop)'))
    old = {'polaris': dict(dsk['polaris'], at='1969-12-31T23:59:00Z')}
    check('LAST-MODEL-DESKTOP: an older desktop answer never wins',
          last_model('polaris', oc_home=oc_h, hermes_home=root, now=2002.0, desk=old)['model'], 'deepseek-v4.1-flash-1017')
    rn = last_model('polaris', oc_home=oc_h, hermes_home=root, now=2002.0, desk='down')
    check('LAST-MODEL-DESKTOP: a silent desktop leaves the laptop copy and says so',
          (rn['model'], 'did not answer' in rn['why']), ('deepseek-v4.1-flash-1017', True))
    check('LAST-MODEL-DESKTOP: a seat only the desktop holds is read from it',
          last_model('ghost', oc_home=oc_h, hermes_home=root, now=2002.0, desk={'ghost': dsk['polaris']})['model'], 'muse-ember-1.1')
    # desk_records: one transport call serves the TTL, drops the seats the desktop has no store for, and None is silence
    _DESK[0], _DESK[1] = 0.0, None
    calls = [0]

    def fake_run(src):
        calls[0] += 1
        return json.dumps({'deneb': dsk['polaris'], 'orion': {'model': '', 'source': 'no store read'}})
    d1 = desk_records(now=5000.0, run=fake_run)
    d2 = desk_records(now=5100.0, run=fake_run)
    check('LAST-MODEL-DESKTOP: desk_records keeps stores only, one call inside the TTL', (sorted(d1), d2 is d1, calls[0]), (['deneb'], True, 1))
    _DESK[0], _DESK[1] = 0.0, None
    check('LAST-MODEL-DESKTOP: a transport that gives nothing is None, not an empty fleet',
          desk_records(now=9000.0, run=lambda s: ''), None)
    _DESK[0], _DESK[1] = 0.0, None
    # PLANT 7 (LAST-MODEL-FAST): phone network calls are cached within TTL, and a network failure falls back to cached
    import urllib.error
    import urllib.request
    _DEVICES[0], _DEVICES[1], _DEVICES[2] = 0.0, None, 0.0
    net_calls = [0]
    def fake_urlopen_ok(req, timeout=4.0):
        net_calls[0] += 1
        class FakeResp:
            def __enter__(self): return self
            def __exit__(self, *args): pass
            def read(self): return b'{"devices": [{"name": "phone_s23", "model": "alpha-1", "model_at": 100}]}'
        return FakeResp()
    _saved_urlopen = urllib.request.urlopen
    urllib.request.urlopen = fake_urlopen_ok
    try:
        r1 = phone_truth('phone_s23', now=1000.0)
        check('LAST-MODEL-FAST: initial phone_truth fetches devices', (r1['model'], net_calls[0]), ('alpha-1', 1))
        r2 = phone_truth('phone_s23', now=1030.0)
        check('LAST-MODEL-FAST: second phone_truth within TTL makes no network call', (r2['model'], net_calls[0]), ('alpha-1', 1))
        # Network failure / timeout falls back to cached devices without raising or blocking
        def fake_urlopen_fail(req, timeout=4.0):
            net_calls[0] += 1
            raise urllib.error.URLError('network timeout simulation')
        urllib.request.urlopen = fake_urlopen_fail
        r3 = phone_truth('phone_s23', now=1100.0)
        check('LAST-MODEL-FAST: network error after TTL retains last good cached model', (r3['model'], net_calls[0]), ('alpha-1', 2))
        r4 = phone_truth('phone_s23', now=1120.0)
        check('LAST-MODEL-FAST: subsequent call after failure stays cached during failure backoff', (r4['model'], net_calls[0]), ('alpha-1', 2))
    finally:
        urllib.request.urlopen = _saved_urlopen
        _DEVICES[0], _DEVICES[1], _DEVICES[2] = 0.0, None, 0.0
    print('%s selftest: %d of %d' % (os.path.basename(__file__), ok[0], ok[1]))
    return 0 if ok[0] == ok[1] else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--json' in argv:                      # the desktop's side of desk_records: its own stores only, no phone read, no ssh back
        NO_DESK[0] = True
        print(json.dumps(fleet(devices=[])))
        return 0
    devs = None
    try:
        import urllib.request
        with urllib.request.urlopen(W_DEVICES, timeout=12) as r:          # noqa: S310 (our own https hub)
            devs = (json.load(r) or {}).get('devices') or []
    except Exception:                                                     # noqa: BLE001
        devs = []
    for name, rec in sorted(fleet(devices=devs).items()):
        print('%-12s %-58s %-22s %s' % (name, rec['words'], rec['source'], rec['at']))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
