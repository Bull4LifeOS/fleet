#!/usr/bin/env python3
"""ship_ledger.py - one lineage row per live ship (V<n>), joined from every record a ship leaves, with gate flags.

Read-only on every source; stdlib only (plus ship_route.forbidden, imported, never edited). A pure core (ledger()) and a
thin main.

Sources (every path injectable):
  versions    master_builds/VERSIONS.md, the '| V<n> |' rows: V, coin words, knob text, live median, candidate median,
              gain, better / worse, 'p (N looks)', evidence, state
  ship_log    studies/out/ship_log.jsonl (deduped by ship id; two lines of one ship id merge their store commits)
  ship_root   ~/.b4l_ship: every live_change_*/route.json (vn, tag, store_key, knob, label, fields, ts) and which ship dir
              holds a bc_before*.json (the rollback)
  shipped     ~/B4L/agents/engine/shipped.json ({label: {knobs, mark}})
  scoreboard  ~/B4L/agents/engine/scoreboard.json (rows with a `live` store mark)

A row is a ship when its state says 'sent to the bot' (and not WITHDRAWN), or a route.json names it.

Flags:
  no_live_fan      the evidence says 'fan off', or has no 'live-fan'
  looks_high       looks >= 20
  not_marked_live  no scoreboard row of this tag carries a live mark from this ship or a later one on the tag (a store
                   sha of this V or of a later V on the same tag; a row's own live_ts, when it has one, at or after the
                   ship ts)
  stacked_on       an earlier ship on the same tag that shares a field or a knob name (the nearest one is named)
  prereg_missing   no 8-hex sha after 'pre-registered' / 'prereg' in the evidence

Every output string goes through ship_route.forbidden() (setting names such as flip_max_equity_frac are allowed words);
a string that fails is written as '[withheld: <why>]'.

    python tools/ship_ledger.py build [--print] [--json]   # writes studies/out/ship_ledger.json (tmp + os.replace)
    python tools/ship_ledger.py --print                    # the markdown table, writes nothing
    python tools/ship_ledger.py --json                     # the ledger on stdout, writes nothing
    python tools/ship_ledger.py --selftest                 # fixtures in a tempdir, writes nothing outside it
"""
import argparse
import glob
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from ship_route import forbidden  # noqa: E402  (read only; ship_route is never edited here)

PATHS = {
    'versions': os.path.join(ROOT, 'master_builds', 'VERSIONS.md'),
    'ship_log': os.path.join(ROOT, 'studies', 'out', 'ship_log.jsonl'),
    'ship_root': os.path.expanduser('~/.b4l_ship'),
    'shipped': os.path.expanduser('~/B4L/agents/engine/shipped.json'),
    'scoreboard': os.path.expanduser('~/B4L/agents/engine/scoreboard.json'),
    'out': os.path.join(ROOT, 'studies', 'out', 'ship_ledger.json'),
}
# setting names that hold a word forbidden() guards against in prose (flip_max_equity_frac holds 'equity')
ALLOW = ('flip_max_equity_frac',)
LOOKS_HIGH = 20

ROW_RX = re.compile(r'^\| V(\d+) \|')
NUM_RX = re.compile(r'-?\d+(?:\.\d+)?')
BW_RX = re.compile(r'(\d+)\s*/\s*(\d+)')
LOOKS_RX = re.compile(r'\((\d+)(?:\s+looks?)?\s*[,)]')
FIELD_RX = re.compile(r'(?<![\w.])([a-z][a-z0-9]*_[a-z0-9_]+)\s+(\[[^\]]*\]|[-\w.:]+)\s*->\s*(\[[^\]]*\]|[-\w.:]+)')
KNOB_RX = re.compile(r'(B4L_[A-Z0-9_]+)\s+(\{[^}]*\}|[^\s,;()+]+)')
CFG_WORD_RX = re.compile(r'(?<![\w.])([a-z][a-z0-9]*_[a-z0-9_]+)\s+x(\d+(?:\.\d+)?)')
TAG_RX = re.compile(r'\b([A-Z]{2,6}\d+m[WT])(?:_C)?\b')
COIN_RX = re.compile(r'^([A-Z]{2,6})(?:\s+(\d+)m\s+(wide|tight))?\b')
PREREG_RX = re.compile(r'pre-?reg(?:istered)?\b[^;,()]{0,40}?(?<![0-9a-f])([0-9a-f]{8})(?![0-9a-f])')
READ_RX = re.compile(r'\b(?:read|engine-math)\s+([0-9a-f]{8})(?![0-9a-f])')
STORE_RX = re.compile(r'\bstores?\b([^;)]*)')
HEX8_RX = re.compile(r'(?<![0-9a-f])(?<!pins )([0-9a-f]{8})(?![0-9a-f])')
SHIPDIR_RX = re.compile(r'live_change_(\d{4}[a-z]?)((?:/[a-z](?![A-Za-z0-9_]))*)')     # 1105c/d, never 1105a/bc_before
COMMIT_RX = re.compile(r'\bcommit ([0-9a-f]{8})')
VREF_RX = re.compile(r'(?<![\w])V(\d+)(?![\w])')


# ---------- pure helpers ----------

def num(cell):
    m = NUM_RX.search(cell or '')
    return float(m.group(0)) if m else None


def value(s):
    """'[1, 2]' -> list, 'none' -> None, '8' -> 8, '26.0' -> 26.0, 'hl2' -> 'hl2'"""
    s = s.strip()
    if s.lower() in ('none', 'null'):
        return None
    try:
        return json.loads(s)
    except ValueError:
        return s


def label_of(tag):
    return tag[:-2] if tag and tag.endswith('_C') else tag


def norm_label(coin):
    """a scoreboard / shipped.json coin: a bare coin (ENA) is its 3m wide tag (ENA3mW); a label stays itself"""
    return coin + '3mW' if re.fullmatch(r'[A-Z]+', coin or '') else coin


def tag_of(coin_words, knob_text):
    """'XRP 9m tight' -> XRP9mT_C; a bare 'ENA' -> ENA3mW_C unless the knob text says 'on the XRP3mT tag'"""
    m = re.search(r'on the ' + TAG_RX.pattern + ' tag', knob_text)
    if m:
        return m.group(1) + '_C'
    b = re.search(r'\(([A-Z]+\d+m(?:SWPW|SWP|T_C|W_C|T|W))\)\s*$', coin_words.strip())
    if b:                          # the row names its tag: 'NEAR 3m sweep wide (NEAR3mSWPW)' (11-23: read as NEAR3mW_C)
        return b.group(1)
    c = COIN_RX.match(coin_words.strip())
    if not c:
        return None
    if c.group(2):
        return '%s%sm%s_C' % (c.group(1), c.group(2), 'W' if c.group(3) == 'wide' else 'T')
    return c.group(1) + '3mW_C'


def parse_knobs(text):
    """the knob text -> ({name: value as text}, set of names for overlap); B4L_CFG_SCALE is split per setting it scales"""
    knobs, cfg = {}, {}
    for name, val in KNOB_RX.findall(text):
        if name == 'B4L_CFG_SCALE':
            if val.startswith('{'):
                try:
                    cfg.update({k: v for k, v in json.loads(val).items()})
                except ValueError:
                    pass
            continue
        knobs.setdefault(name, val)
    for word, x in CFG_WORD_RX.findall(text):
        cfg.setdefault(word, float(x))
    if cfg:
        knobs['B4L_CFG_SCALE'] = json.dumps(cfg)
    return knobs, knob_names(knobs)


def knob_names(knobs):
    names = set()
    for k, v in knobs.items():
        if k == 'B4L_CFG_SCALE':
            try:
                names |= {'B4L_CFG_SCALE.' + s for s in json.loads(v)}
            except (ValueError, TypeError):
                names.add(k)
        else:
            names.add(k)
    return names


def parse_fields(text):
    return {f: {'before': value(b), 'after': value(a)} for f, b, a in FIELD_RX.findall(text)}


def stores_in(text):
    out = []
    for region in STORE_RX.findall(text):
        for h in HEX8_RX.findall(region):
            if h not in out:
                out.append(h)
    return out


def ship_dir_names(text):
    out = []
    for base, more in SHIPDIR_RX.findall(text):
        names = ['live_change_' + base] + ['live_change_' + base[:-1] + s for s in more.split('/') if s] \
            if base[-1:].isalpha() else ['live_change_' + base]
        for n in names:
            if n not in out:
                out.append(n)
    return out


def is_shipped(state):
    """sent by ship_route ('sent to the bot'), or live through the bot's daily restart queue ('LIVE <hh:mm>Z <date>
    through the bot's daily restart queue': V72/V73 by hand, V74+ by autoship). 11-23: the queue ships counted as none,
    so the RSI meter said 'Ships: no output for 191.7 h' while five were live."""
    s = str(state or '')
    return ('sent to the bot' in s or bool(re.match(r'\s*LIVE \d\d:\d\dZ .*daily restart queue', s))) and 'WITHDRAWN' not in s


def parse_versions(text):
    rows = []
    for line in text.splitlines():
        if not ROW_RX.match(line):
            continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) < 10:
            continue
        bw = BW_RX.search(c[6])
        lk = LOOKS_RX.search(c[7])
        knobs, names = parse_knobs(c[2])
        rows.append({
            'vn': c[0], 'n': int(c[0][1:]), 'coin': c[1], 'knob_text': c[2],
            'live_median': num(c[3]), 'cand_median': num(c[4]), 'pct': c[5],
            'better': int(bw.group(1)) if bw else None, 'worse': int(bw.group(2)) if bw else None,
            'p': num(c[7]), 'looks': int(lk.group(1)) if lk else None,
            'evidence': c[8], 'state': c[9], 'tag': tag_of(c[1], c[2]),
            'knobs': knobs, 'names': names, 'fields': parse_fields(c[2]),
        })
    return rows


def dedupe_ship_log(lines):
    """one entry per ship id; a second line of the same id merges its store commit and rollback in"""
    by, order = {}, []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
        except ValueError:
            continue
        sid = r.get('ship')
        if not sid:
            continue
        stores = COMMIT_RX.findall(str(r.get('store', '')))
        dirs = ship_dir_names(str(r.get('rollback', '')))
        if sid not in by:
            by[sid] = {'ship': sid, 'ts': r.get('ts'), 'go': str(r.get('go', '')), 'stores': [], 'dirs': []}
            order.append(sid)
        e = by[sid]
        e['stores'] += [s for s in stores if s not in e['stores']]
        e['dirs'] += [d for d in dirs if d not in e['dirs']]
    return [by[s] for s in order]


def stacked_on(row, earlier):
    """the nearest earlier ship on the same tag sharing a field or a knob name, else None"""
    mine = set(row['fields']) | row['names']
    for e in sorted(earlier, key=lambda r: -r['n']):
        if e['tag'] == row['tag'] and mine & (set(e['fields']) | e['names']):
            return e['vn']
    return None


def marked_live(row, later_same_tag, scoreboard):
    stores = set(row['stores'])
    for r in later_same_tag:
        stores |= set(r['stores'])
    lab = label_of(row['tag'])
    for sb in scoreboard:
        if not isinstance(sb, dict) or not sb.get('live') or norm_label(sb.get('coin')) != lab:
            continue
        if str(sb['live'])[:8] in stores:
            return True
        lts = sb.get('live_ts')
        if lts and row.get('ts') and str(lts) >= str(row['ts']):
            return True
    return False


def ledger(versions_text, ship_log_lines=(), routes=(), shipped=None, scoreboard=(), ship_root='', dir_files=None):
    """the pure core. routes: [(ship dir name, route dict)]; dir_files: {ship dir name: [file names]}. Returns rows."""
    dir_files = dir_files or {}
    shipped = shipped or {}
    log = dedupe_ship_log(ship_log_lines)
    by_vn = {}
    for d, rt in routes:
        if isinstance(rt, dict) and rt.get('vn'):
            by_vn.setdefault(rt['vn'], []).append((d, rt))
    rows = []
    for v in parse_versions(versions_text):
        rts = by_vn.get(v['vn'], [])
        if not (is_shipped(v['state']) or rts):
            continue
        r = dict(v)
        r['stores'] = stores_in(v['state']) + [s for s in stores_in(v['evidence']) if s not in stores_in(v['state'])]
        dirs = ship_dir_names(v['state'])
        r['ts'], r['store_key'] = None, None
        for d, rt in rts:
            r['tag'] = rt.get('tag') or r['tag']
            r['store_key'] = rt.get('store_key') or r['store_key']
            r['ts'] = rt.get('ts') or r['ts']
            if isinstance(rt.get('knob'), dict) and rt['knob']:
                r['knobs'] = {k: str(x) for k, x in rt['knob'].items()}
                r['names'] = knob_names(r['knobs'])
            for f, fv in (rt.get('fields') or {}).items():
                r['fields'][f] = {'before': fv.get('before'), 'after': fv.get('after'),
                                  'ship': fv.get('ship'), 'store': fv.get('store')}
                if fv.get('store') and fv['store'] not in r['stores']:
                    r['stores'].append(fv['store'])
                if fv.get('ship') and fv['ship'] not in dirs:
                    dirs.append(fv['ship'])
            if d not in dirs:
                dirs.append(d)
        qm = re.match(r'\s*LIVE (\d\d:\d\d)Z (\d\d-\d\d) .*daily restart queue', str(v['state'] or ''))
        for e in log:
            queue_ship = bool(qm and r.get('tag') and str(e.get('ship') or '').endswith('-' + str(r['tag'])) and
                              str(e.get('ts') or '')[11:16] == qm.group(1) and str(e.get('ts') or '')[5:10] == qm.group(2))
            if set(e['stores']) & set(r['stores']) or v['vn'] in ('V' + n for n in VREF_RX.findall(e['go'])) or queue_ship:
                r['ts'] = r['ts'] or e['ts']
                r['stores'] += [s for s in e['stores'] if s not in r['stores']]
                dirs += [x for x in e['dirs'] if x not in dirs]
        r['ship_dirs'] = [os.path.join(ship_root, d) for d in sorted(dirs) if d in dir_files]
        rbs = []
        for d in sorted(dirs):
            bc = sorted(f for f in dir_files.get(d, []) if re.fullmatch(r'bc_before.*\.json', f))
            if bc:
                rbs.append(os.path.join(ship_root, d, bc[0]))
        r['rollback'] = rbs[0] if rbs else None
        r['rollbacks'] = rbs
        r['prereg_shas'] = sorted(set(PREREG_RX.findall(v['evidence'])))
        r['read_shas'] = sorted(set(READ_RX.findall(v['evidence'])))
        sh = shipped.get(label_of(r['tag'])) if isinstance(shipped, dict) else None
        r['shipped_mark'] = sh.get('mark') if isinstance(sh, dict) else None
        rows.append(r)
    rows.sort(key=lambda x: x['n'])
    allow = ALLOW + tuple(sorted({s for r in rows for s in r['stores']}))   # store commits, as ship_route allows them
    for i, r in enumerate(rows):
        flags = []
        ev = r['evidence']
        if 'fan off' in ev or 'live-fan' not in ev:
            flags.append('no_live_fan')
        if r['looks'] is not None and r['looks'] >= LOOKS_HIGH:
            flags.append('looks_high')
        later = [x for x in rows[i + 1:] if x['tag'] == r['tag']]
        if not marked_live(r, later, scoreboard):
            flags.append('not_marked_live')
        r['stacked_on'] = stacked_on(r, rows[:i])
        if r['stacked_on']:
            flags.append('stacked_on')
        if not r['prereg_shas']:
            flags.append('prereg_missing')
        r['flags'] = flags
    return [public(r, allow) for r in rows]


OUT_KEYS = ('vn', 'coin', 'tag', 'store_key', 'knobs', 'fields', 'live_median', 'cand_median', 'pct', 'better', 'worse',
            'p', 'looks', 'prereg_shas', 'read_shas', 'stores', 'ts', 'ship_dirs', 'rollback', 'rollbacks', 'shipped_mark',
            'stacked_on', 'flags')


def public(r, allow=ALLOW):
    return scrub({k: r.get(k) for k in OUT_KEYS}, allow)


def scrub(o, allow=ALLOW):
    """every string (keys too) through ship_route.forbidden(); a failing one is withheld, never echoed. allow: setting
    names and the store commit shas the sources name as stores (an all-digit sha such as 92525008 reads as an id)"""
    if isinstance(o, str):
        why = forbidden(o, allow=allow)
        return '[withheld: %s]' % why.split(' (')[0] if why else o
    if isinstance(o, dict):
        return {scrub(k, allow): scrub(v, allow) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [scrub(x, allow) for x in o]
    return o


def fmt(x):
    if x is None:
        return '-'
    return ('%g' % x) if isinstance(x, float) else str(x)


def markdown(rows):
    out = ['| V | coin | tag | knobs | live -> cand | better / worse | p (looks) | stacked on | rollback | flags |',
           '|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        knobs = ' + '.join('%s %s' % kv for kv in (r['knobs'] or {}).items())
        rb = os.path.basename(os.path.dirname(r['rollback'])) if r['rollback'] else '-'
        out.append('| %s | %s | %s | %s | %s -> %s | %s / %s | %s (%s) | %s | %s | %s |' % (
            r['vn'], r['coin'], r['tag'], knobs.replace('|', '/'), fmt(r['live_median']), fmt(r['cand_median']),
            fmt(r['better']), fmt(r['worse']), fmt(r['p']), fmt(r['looks']), r['stacked_on'] or '-', rb,
            ', '.join(r['flags']) or '-'))
    return '\n'.join(scrub(line) for line in out)


# ---------- thin io ----------

def read_text(p):
    try:
        with open(p, encoding='utf-8') as f:
            return f.read()
    except OSError:
        return ''


def read_json(p, default):
    try:
        with open(p, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def load(versions=None, ship_log=None, ship_root=None, shipped=None, scoreboard=None):
    versions = versions or PATHS['versions']
    ship_log = ship_log or PATHS['ship_log']
    ship_root = os.path.normpath(ship_root or PATHS['ship_root'])
    shipped = shipped or PATHS['shipped']
    scoreboard = scoreboard or PATHS['scoreboard']
    routes, dir_files = [], {}
    for d in sorted(glob.glob(os.path.join(ship_root, 'live_change_*'))):
        if not os.path.isdir(d):
            continue
        name = os.path.basename(d)
        dir_files[name] = sorted(os.listdir(d))
        if 'route.json' in dir_files[name]:
            routes.append((name, read_json(os.path.join(d, 'route.json'), {})))
    sb = read_json(scoreboard, [])
    return ledger(read_text(versions), read_text(ship_log).splitlines(), routes, read_json(shipped, {}),
                  sb if isinstance(sb, list) else [], ship_root, dir_files)


def write_atomic(path, obj):
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.ship_ledger.', suffix='.tmp', dir=d)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(obj, f, indent=1, ensure_ascii=False)
            f.write('\n')
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


# ---------- fixtures and checks (selftest and pytest share them) ----------

# verbatim copies of the real VERSIONS rows (V13 and V18 are the bases V21 and V20 stack on)
FIX_ROWS = [
    "| V13 | ENA | V9's stack re-checked on live's re-tuned ladder (10-25 catalog was stale): B4L_WT_SIG 8, B4L_WT_CIK 0.0175, B4L_TP_SCALE L:0.9, flip_max_equity_frac x1.15, B4L_TP_LEVEL 4:0.8 | 552.01 | 699.42 | +26.7% | 24 / 0 | 0.0002 (5, bar 0.01) | ~/engine_loop/s4/s4ena.log (s4ab.py fresh-pair, live fan both arms, pre-registered MATH_STUDY_V2 06:2xZ) | GO, sent to the bot 08:5xZ 11-04 (store 1e775d1b, pins 28884fc2) under the admin's ENA GO + standing GO; the bot must list ENA3mW_C in B4L_WT_OWN_N_TAGS for wt_sig / wt_cik to act |",
    '| V18 | XRP 9m tight | B4L_TP_SCALE L:1.25 (every long take-profit distance x1.25: tp_long [26, 36.25, 34, 35, 36] -> [32.5, 45.3125, 42.5, 43.75, 45]; hunter TOP family ap_XRP9mT_TOP_11041531 round 12, holdout 632.71 -> 685.54, 25 / 0) | 507.01 | 545.72 | +7.6% | 24 / 0 | 0.0002 (4 looks) | live-form fresh ~/engine_loop/s4/s4x_xrp9_tpsl.log (s4ab fresh-pair, live fan both arms, pre-registered MATH_STUDY_V2 02:4xZ 11-05); live-fan weekly check same log: 90 / 1, 0 deaths, 2431.24 -> 3046.8 | GO, sent to the bot 03:28Z 11-05 (store 7b608623) under the standing GO |',
    '| V20 | XRP 9m tight | B4L_TP_LEVEL 1:0.8 (take-profit level 1 alone x0.8 on both ladders: tp_long 32.5 -> 26.0, tp_short 8 -> 6.4; hunter ALL family ap_XRP9mT_ALL_11050824, holdout 685.54 -> 767.08, 25 / 0) | 545.72 | 622.49 | +14.1% | 24 / 0 | 0.0002 (8 looks) | fresh re-read on fresh accounts (scoreboard ap_XRP9mT_ALL_11050824); live-fan weekly check pre-registered MATH_STUDY_V2 60c80f08, read 41b645e7: 91 weekly starts 88 / 3, 0 deaths, 3046.8 -> 3302.82 | GO, sent to the bot 22:0xZ 11-05 (store 92525008 tp_long, c89b3ce5 tp_short; ships live_change_1105c/d) under the standing GO |',
    '| V21 | ENA 3m wide | B4L_TP_SCALE L:1.1 (every long take-profit distance x1.1: tp_long [18.9, 29.7, 31.5, 43.92, 59.4] -> [20.79, 32.67, 34.65, 48.312, 65.34]; on top of V13, whose stack held L:0.9, so net about x0.99) | 699.42 | 715.58 | +2.3% | 24 / 0 | 0.0002 (7 looks) | pre-registered MATH_STUDY_V2 e93439bc; live-fan weekly check cda8a30e (ledger l_261105222953ac1c94): 52 weekly starts 47 / 5, sign p 1.3e-9, 0 deaths, 980.34 -> 1009.79; NOTE: the worst low is deeper than live on 32 of 52 starts | GO from the admin 22:3xZ 11-05 ("ship it if it is better then live"), sent to the bot 22:32Z (store 362d68ed, ship live_change_1105e); bot live 22:40Z, box copy checked 22:4xZ |',
    '| V24 | XRP 3m tight | B4L_WT_SIG 8 + B4L_WT_SRC hl2 (the WaveTrend signal line is 8 long and the WaveTrend reads (high+low)/2: wt_sig none -> 8, wt_src none -> hl2; carried from XRP 3m wide V11, MATH_NEXT_1106b) | 470.75 | 561.87 | +19.4% | 24 / 0 | 0.0002 (28 looks) | holdout 549.73 -> 688.68, 24 / 1; fresh 24 / 0 (engine-math 388f3ce8, pre-registered 44df9168); fan off, so no live-fan check; risk: two keys new to this tag; the bot must list XRP3mT_C in B4L_WT_OWN_N_TAGS | GO, sent to the bot 00:46Z 11-06 (store 04912cf3 wt_sig, 80fbdd0e wt_src; ships live_change_1106a/b) under the admin 22:3xZ 11-05 ("ship it if it is better then live") |',
]
FIX_ROUTE_V24 = {
    "vn": "V24", "tag": "XRP3mT_C", "store_key": "xrp_tight_low_lev_3m_counter",
    "knob": {"B4L_WT_SIG": "8", "B4L_WT_SRC": "hl2"}, "label": "XRP3mT",
    "fields": {"wt_sig": {"before": None, "after": 8, "ship": "live_change_1106a", "store": "04912cf3"},
               "wt_src": {"before": None, "after": "hl2", "ship": "live_change_1106b", "store": "80fbdd0e"}},
    "ts": "2026-11-06T00:46Z"}
FIX_ROUTE_V21 = {
    "vn": "V21", "tag": "ENA3mW_C", "store_key": "ena_wide_low_lev_3m_counter",
    "knob": {"B4L_TP_SCALE": "L:1.1"}, "label": "ENA3mW",
    "fields": {"tp_long": {"before": [18.9, 29.7, 31.5, 43.92, 59.4], "after": [20.79, 32.67, 34.65, 48.312, 65.34],
                           "ship": "live_change_1105e", "store": "362d68ed"}},
    "ts": "2026-11-05T22:32Z"}
FIX_SHIP_LOG = [
    {"ship": "20261105T2156Z", "ts": "2026-11-05T21:56Z", "go": "XRP 9m tight TP_LEVEL 1:0.8",
     "store": "xxxxxxxxx-glitch/b4l-configs best_configs.json commit 92525008",
     "rollback": "~/.b4l_ship/live_change_1105c/bc_before.json (store) + git revert of the pins"},
    {"ship": "20261105T2156Z", "ts": "2026-11-05T21:56Z", "go": "XRP 9m tight TP_LEVEL 1:0.8",
     "store": "xxxxxxxxx-glitch/b4l-configs best_configs.json commit c89b3ce5",
     "rollback": "~/.b4l_ship/live_change_1105d/bc_before.json (store) + git revert of the pins"},
    {"ship": "20261106T0047Z", "ts": "2026-11-06T00:47Z", "go": "XRP 3m tight B4L_WT_SIG 8 + B4L_WT_SRC hl2",
     "store": "xxxxxxxxx-glitch/b4l-configs best_configs.json commit 04912cf3",
     "rollback": "~/.b4l_ship/live_change_1106a/bc_before.json (store) + git revert of the pins"},
    {"ship": "20261106T0047Z", "ts": "2026-11-06T00:47Z", "go": "XRP 3m tight B4L_WT_SIG 8 + B4L_WT_SRC hl2",
     "store": "xxxxxxxxx-glitch/b4l-configs best_configs.json commit 80fbdd0e",
     "rollback": "~/.b4l_ship/live_change_1106b/bc_before.json (store) + git revert of the pins"}]
# XRP9mT and XRP3mT carry their ship's mark; ENA carries only V13's (1e775d1b), so V21 is not marked live
FIX_SCOREBOARD = [{"coin": "XRP9mT", "live": "c89b3ce5"}, {"coin": "XRP3mT", "live": "80fbdd0e"},
                  {"coin": "ENA", "live": "1e775d1b"}]
FIX_SHIPPED = {"XRP3mT": {"knobs": {"B4L_WT_SIG": "8", "B4L_WT_SRC": "hl2"}, "mark": "80fbdd0e"}}


def write_fixtures(d):
    """the fixture world in directory d; returns the injectable paths"""
    p = {'versions': os.path.join(d, 'VERSIONS.md'), 'ship_log': os.path.join(d, 'ship_log.jsonl'),
         'ship_root': os.path.join(d, 'b4l_ship'), 'shipped': os.path.join(d, 'shipped.json'),
         'scoreboard': os.path.join(d, 'scoreboard.json')}
    with open(p['versions'], 'w', encoding='utf-8') as f:
        f.write('# versions\n\n| # | Coin | Candidate |\n|---|---|---|\n' + '\n'.join(FIX_ROWS) + '\n')
    with open(p['ship_log'], 'w', encoding='utf-8') as f:
        f.write(''.join(json.dumps(r) + '\n' for r in FIX_SHIP_LOG))
    for name, route in (('live_change_1106a', FIX_ROUTE_V24), ('live_change_1106b', FIX_ROUTE_V24),
                        ('live_change_1105e', FIX_ROUTE_V21), ('live_change_1105c', None), ('live_change_1105d', None)):
        sd = os.path.join(p['ship_root'], name)
        os.makedirs(sd, exist_ok=True)
        with open(os.path.join(sd, 'bc_before.json'), 'w', encoding='utf-8') as f:
            f.write('{}\n')
        if route:
            with open(os.path.join(sd, 'route.json'), 'w', encoding='utf-8') as f:
                json.dump(route, f, indent=1)
    with open(p['shipped'], 'w', encoding='utf-8') as f:
        json.dump(FIX_SHIPPED, f)
    with open(p['scoreboard'], 'w', encoding='utf-8') as f:
        json.dump(FIX_SCOREBOARD, f)
    return p


def by_vn(rows):
    return {r['vn']: r for r in rows}


def check_v24(rows):
    r = by_vn(rows)['V24']
    assert (r['live_median'], r['cand_median']) == (470.75, 561.87), r
    assert (r['better'], r['worse'], r['looks']) == (24, 0, 28), r
    assert r['tag'] == 'XRP3mT_C' and r['fields']['wt_sig']['before'] is None and r['fields']['wt_sig']['after'] == 8
    assert 'looks_high' in r['flags'] and 'no_live_fan' in r['flags'], r['flags']
    assert 'not_marked_live' not in r['flags'] and 'prereg_missing' not in r['flags'], r['flags']
    assert r['prereg_shas'] == ['44df9168'] and r['read_shas'] == ['388f3ce8'], r
    assert r['rollback'] and r['rollback'].endswith('bc_before.json'), r['rollback']
    return True


def check_v20(rows):
    r = by_vn(rows)['V20']
    assert r['tag'] == 'XRP9mT_C', r['tag']
    assert r['stacked_on'] == 'V18' and 'stacked_on' in r['flags'], (r['stacked_on'], r['flags'])
    assert r['prereg_shas'] == ['60c80f08'] and r['read_shas'] == ['41b645e7'], r
    assert {'tp_long', 'tp_short'} <= set(r['fields']) and 'not_marked_live' not in r['flags'], r
    return True


def check_v21(rows):
    r = by_vn(rows)['V21']
    assert r['stacked_on'] == 'V13' and 'stacked_on' in r['flags'], (r['stacked_on'], r['flags'])
    assert 'not_marked_live' in r['flags'], r['flags']          # its route.json has no scoreboard live mark
    assert by_vn(rows)['V13'].get('stacked_on') is None
    return True


CHECKS = (check_v24, check_v20, check_v21)


def selftest():
    with tempfile.TemporaryDirectory() as d:
        p = write_fixtures(d)
        rows = load(**p)
        for c in CHECKS:
            c(rows)
        out = os.path.join(d, 'out', 'ship_ledger.json')
        write_atomic(out, {'rows': rows})
        assert read_json(out, {})['rows'] == rows
        assert not [f for f in os.listdir(os.path.dirname(out)) if f.endswith('.tmp')]
        assert scrub('flip_max_equity_frac x1.15') == 'flip_max_equity_frac x1.15'
        assert scrub('the equity is 5000 USDT').startswith('[withheld:')
        g = globals()
        real = g['stacked_on']
        try:                                                     # the plant: without the stacked check V20 must fail
            g['stacked_on'] = lambda row, earlier: None
            try:
                check_v20(load(**p))
            except AssertionError:
                pass
            else:
                raise AssertionError('the plant passed: check_v20 does not see the stacked check')
        finally:
            g['stacked_on'] = real
        md = markdown(rows)
        assert '| V20 |' in md and '| V24 |' in md
    print('ship_ledger selftest: OK (%d checks, plant caught)' % len(CHECKS))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('verb', nargs='?', choices=['build'])
    ap.add_argument('--print', dest='md', action='store_true', help='print the markdown table')
    ap.add_argument('--json', action='store_true', help='print the ledger as JSON on stdout')
    ap.add_argument('--selftest', action='store_true')
    for k in ('versions', 'ship_log', 'ship_root', 'shipped', 'scoreboard', 'out'):
        ap.add_argument('--' + k.replace('_', '-'), dest=k, default=PATHS[k])
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    rows = load(a.versions, a.ship_log, a.ship_root, a.shipped, a.scoreboard)
    if a.verb == 'build':
        write_atomic(a.out, {'rows': rows})
        print('ship_ledger: %d ships -> %s' % (len(rows), a.out))
    if a.json:
        print(json.dumps({'rows': rows}, indent=1, ensure_ascii=False))
    if a.md or not (a.verb or a.json):
        print(markdown(rows))
    return 0


if __name__ == '__main__':
    sys.exit(main())
