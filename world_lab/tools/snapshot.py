#!/usr/bin/env python3
"""snapshot.py - write world_lab/data/snapshot/world.json from the REAL feeds (engine 12-15, row WORLD-LAB t_261215192521169de6).

Runs on the engine laptop only (it reads the laptop's own files and the hub). The output is committed to this PUBLIC repo,
so every field is ALLOWLISTED and every free-text field is scrubbed: no IP, path, email, user name, key name, account id or
fund figure ever leaves the laptop. engine also runs the Suite's scrub gate (its deny-list lives outside every repo) over
the file before each commit.
REUSE-CHECKED: feeds_one.py / system_graph.py / helper_autofeed.py build hub feeds for our own pages (private data, no
scrub); this tool's job is the public, allowlisted copy for the runners, and it reads the same sources they do
(agent_table.json, jobs.json, vitals.jsonl, the machines feed, board_snapshot) rather than computing any number itself.

    python world_lab/tools/snapshot.py            write the file
    python world_lab/tools/snapshot.py --check    print counts only, write nothing
"""
import datetime as dt
import json
import os
import re
import sys

HOME = os.path.expanduser('~')
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'snapshot', 'world.json')
AGENT_TABLE = os.path.join(HOME, 'B4L', 'agents', 'engine', 'agent_table.json')
JOBS = os.path.join(HOME, 'B4L', 'jobs', 'jobs.json')
VITALS = os.path.join(HOME, 'B4L', 'agents', 'engine', 'vitals.jsonl')
SCHEMA = 'b4l-world/1'

# ---- scrubbing (every free-text field passes through scrub) ----
IPV4 = re.compile(r'\b\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?\b')
EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+')
WINPATH = re.compile(r'[A-Za-z]:[\\/][^\s\'"|,;)]*')
POSIX_HOME = re.compile(r'(?:/c)?/(?:Users|home|data/data)/[^\s\'"|,;)]*')
KEYNAME = re.compile(r'\b[A-Z][A-Z0-9_]*(?:_API_KEY|_KEY_ID|_KEY_SECRET|_TOKEN|_SECRET)\b')
TOKENISH = re.compile(r'\b(?:sk|ghp|gho|xox[bp])-?[A-Za-z0-9_-]{8,}\b')
MONEY = re.compile(r'\$\s?-?\d[\d,.]*')
FUNDCTX = re.compile(r'\b(fund|twin|pnl|equity|balance|drawdown|gain|loss|live week|wallet|account)\b', re.I)
PCT = re.compile(r'[-+]?\d+(?:\.\d+)?\s?%')
HOME_NAME = os.path.basename(HOME)


def scrub(text, n=120):
    s = str(text or '')
    if HOME_NAME and len(HOME_NAME) > 2:
        s = re.sub(re.escape(HOME_NAME), '<user>', s, flags=re.I)
    for rx, rep in ((EMAIL, '<email>'), (WINPATH, '<path>'), (POSIX_HOME, '<path>'), (IPV4, '<host>'),
                    (KEYNAME, '<key>'), (TOKENISH, '<token>'), (MONEY, '<money>')):
        s = rx.sub(rep, s)
    if FUNDCTX.search(s):
        s = PCT.sub('<pct>', s)
    return s[:n]


# ---- regions (plan section 2) ----
REGION_OF_UNIT = (('R10', lambda a: a['name'] == 'engine'),
                  ('R2', lambda a: a['name'] == 'bot'),
                  ('R3', lambda a: a['name'] in ('site', 'site2')),
                  ('R5', lambda a: a.get('harness') == 'phone' or a['name'].startswith('phone')),
                  ('R6', lambda a: a.get('harness') == 'github-runner' or a['name'] == 'gitlead'),
                  ('R7', lambda a: a.get('harness') == 'server'))
KW = (('R5', ('phone', 'seat_app', 'adb')),
      ('R6', ('burst', 'runner', 'fleet_repo', 'github', 'lane_')),
      ('R1', ('gpu', 'hunt', 'loop', 'sweep', 'candle', 'stage2', 'kernel', 'card_parity', 'trunk', 'ship', 'confirm',
              'shard', 'hlev', 'engine_lab', 'grid', 'run_gate')),
      ('R2', ('bot', 'fund', 'live_tag', 'sim_fidelity', 'twin', 'live_stale')),
      ('R9', ('model', 'provider', 'key_', 'census_model', 'rate', 'stealth', 'gateway', 'litellm')),
      ('R7', ('vitals', 'machine', 'load', 'ram', 'desktop', 'backup', 'uptime', 'vultr', 'window', 'flash', 'process',
              'census', 'disk', 'idle')),
      ('R4', ('seat', 'free_', 'strength', 'roster', 'skill', 'expert', 'context_load', 'burn', 'opencode', 'hermes')),
      ('R10', ('retro', 'memory', 'lead_hold', 'correction', 'playbook', 'sl_', 'superleader')),
      ('R3', ('site', 'suite', 'page', 'broadcast', 'guides', 'dead_links', 'release', 'publish', 'feed_age')))


def region_kw(name, owner=''):
    n = (name or '').lower()
    if owner == 'site':
        return 'R3'
    for rid, words in KW:
        if any(w in n for w in words):
            return rid
    return 'R8'


def unit_kind(a):
    if a['name'] in ('engine', 'site', 'bot'):
        return 'lead'
    h = a.get('harness')
    if h == 'github-runner':
        return 'runner'
    if h == 'phone':
        return 'phone_seat'
    if h == 'server':
        return 'server'
    return 'free_seat' if a.get('fleet') == 'free' else 'paid_seat'


def num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def units():
    at = json.load(open(AGENT_TABLE, encoding='utf-8'))
    out = []
    for a in at.get('agents') or []:
        p = a.get('power') or {}
        region = next((rid for rid, f in REGION_OF_UNIT if f(a)), 'R4')
        out.append({'id': a['name'], 'region': region, 'kind': unit_kind(a), 'harness': a.get('harness') or '',
                    'machine': a.get('machine') or '', 'model': scrub(a.get('model'), 60), 'rating': num(a.get('rating')),
                    'alive': a.get('alive') if a.get('alive') in ('working', 'waiting', 'stopped') else 'stopped',
                    'full_power': p.get('full') if isinstance(p.get('full'), bool) else None,
                    'why': scrub(p.get('why'), 140), 'held': scrub(a.get('held_text'), 20),
                    'row_now': scrub(a.get('row_now'), 80), 'score': num(a.get('score')),
                    'fail_rate': num(a.get('fail_rate')), 'done_7d': num(a.get('done_7d')),
                    'subagents': (a.get('subagents') or {}).get('may') if isinstance(a.get('subagents'), dict) else None,
                    'stealth': bool(a.get('stealth')), 'free': not num(a.get('price'))})
    return out, at.get('at') or ''


def jobs():
    d = json.load(open(JOBS, encoding='utf-8'))
    js = d if isinstance(d, list) else (d.get('jobs') or d)
    items = list(js.items()) if isinstance(js, dict) else [(j.get('name'), j) for j in js]
    return [{'id': n, 'region': region_kw(n, j.get('owner') or ''), 'owner': j.get('owner') or '',
             'every_s': num(j.get('every')), 'enabled': bool(j.get('enabled', True))} for n, j in items if n]


def meters():
    with open(VITALS, encoding='utf-8') as fh:
        last = fh.readlines()[-1]
    v = json.loads(last)
    out = []
    for m in v.get('meters') or []:
        lvl = str(m.get('state') or '').upper()
        out.append({'id': m.get('name'), 'region': region_kw(m.get('name')),
                    'value': num(m.get('value')), 'level': lvl if lvl in ('RED', 'AMBER', 'GREEN') else 'GREEN',
                    'target': scrub(m.get('target'), 80), 'why': scrub(m.get('why'), 140)})
    return out, v.get('at') or ''


def hub_read(rel):
    """A hub artifact through the laptop's own client (cc.py read), never a copy of it in this repo."""
    import subprocess
    cc = os.path.join(HOME, 'B4L_CommandCenter', 'cc.py')
    r = subprocess.run([sys.executable, '-X', 'utf8', '-B', cc, 'read', '--as', 'engine', rel], capture_output=True,
                       text=True, encoding='utf-8', timeout=120)
    return json.loads(r.stdout)


def machines():
    d = hub_read('engine/current/data/machines.json')
    out = []
    for m in d.get('machines') or []:
        kind = m.get('kind') or ''
        name = m.get('name') or ''
        mid = name if name in ('laptop', 'desktop', 'box') else (kind or 'machine') + '_' + str(len(out) + 1)
        g = m.get('gpu') or {}
        out.append({'id': mid, 'region': 'R7', 'kind': scrub(kind, 20), 'state': scrub(m.get('state'), 20),
                    'cpu_pct': num(m.get('cpu_pct')), 'ram_free_gb': num(m.get('ram_free_gb')),
                    'ram_total_gb': num(m.get('ram_total_gb')), 'disk_free_gb': num(m.get('disk_free_gb')),
                    'gpu_pct': num(g.get('util_pct') if isinstance(g, dict) else None), 'why': scrub(m.get('why'), 100)})
    return out, d.get('at') or ''


def quests(now):
    """Open rows from the laptop's ONE board copy (tools/board_snapshot.py in the engine repo), never a hub page walk."""
    sys.path.insert(0, os.path.join(HOME, 'Desktop', 'bull4life_engine_v9', 'tools'))
    import board_snapshot  # noqa: E402  (laptop only)
    rows = board_snapshot.rows(statuses=('todo', 'claimed', 'blocked'), fallback=lambda: [])
    out = []
    for t in rows:
        title = t.get('title') or ''
        mdiff = re.match(r'\s*\[D(\d+)\]', title)
        born = t.get('created_at') or ''
        try:
            age = (now - dt.datetime.fromisoformat(born.replace('Z', '+00:00'))).total_seconds() / 3600
        except ValueError:
            age = None
        out.append({'id': t.get('id'), 'region': region_kw(title + ' ' + (t.get('lane') or '')),
                    'title': scrub(title, 110), 'status': t.get('status'), 'lane': scrub(t.get('lane'), 20),
                    'assignee': scrub(t.get('assignee') or '', 24),
                    'difficulty': int(mdiff.group(1)) if mdiff else None, 'age_h': round(age, 1) if age is not None else None})
    return out


REGIONS = [
    {'id': 'R1', 'key': 'engine', 'name': 'Engine and hunts'},
    {'id': 'R2', 'key': 'bot', 'name': 'The bot and the fund (read only)'},
    {'id': 'R3', 'key': 'suite', 'name': 'The Suite and the site'},
    {'id': 'R4', 'key': 'seats', 'name': 'The free fleet seats'},
    {'id': 'R5', 'key': 'phones', 'name': 'The phones'},
    {'id': 'R6', 'key': 'runners', 'name': 'The GitHub runners'},
    {'id': 'R7', 'key': 'machines', 'name': 'The machines'},
    {'id': 'R8', 'key': 'board', 'name': 'The board and the plan'},
    {'id': 'R9', 'key': 'models', 'name': 'Models and keys (names only)'},
    {'id': 'R10', 'key': 'hq', 'name': 'HQ: engine itself'},
]


def main(argv):
    now = dt.datetime.now(dt.timezone.utc)
    u, u_at = units()
    m, m_at = meters()
    ma, ma_at = machines()
    q = quests(now)
    j = jobs()
    snap = {'schema': SCHEMA, 'at': now.strftime('%Y-%m-%dT%H:%M:%SZ'),
            'sources': {'units': {'name': 'agent table', 'at': u_at}, 'meters': {'name': 'vitals', 'at': m_at},
                        'machines': {'name': 'machines feed', 'at': ma_at}, 'jobs': {'name': 'job table', 'at': ''},
                        'quests': {'name': 'board (open rows)', 'at': now.strftime('%Y-%m-%dT%H:%M:%SZ')}},
            'regions': REGIONS, 'units': u, 'jobs': j, 'meters': m, 'machines': ma, 'quests': q}
    counts = {k: len(snap[k]) for k in ('units', 'jobs', 'meters', 'machines', 'quests')}
    print(json.dumps(counts))
    if '--check' in argv:
        return 0
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(snap, fh, indent=1, sort_keys=False)
        fh.write('\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
