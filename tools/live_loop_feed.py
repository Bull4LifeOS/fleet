"""live_loop_feed.py - THE FREE FLEET LOOP's live page feed (engine 2026-10-24). Run every minute by B4L ENGINE TASKS.

1. One ssh read of the box: `fleet_loop.py live` (the loop, the router, the fleet's health; key names only) ->
   ~/B4L_Lanes_shared/LIVE_LOOP.data.js beside LIVE.html (window.B4L_LIVE = {...}), written whole; a failed read keeps the last good data and
   adds the error and its time, so the page says it is stale instead of going blank.
3. Every 6 hours: THE ROUTER, here where the vault is (refresh_router).
2. Once an hour: engine_helper's catalog.json, rate_tiers.json and call_totals.json (read only) copied to the box's
   router folder, so the router on the box uses her newest figures, limits and her rooms' calls.

    python tools/live_loop_feed.py            (one round)
    python tools/live_loop_feed.py --selftest
"""
import json
import os
import re
import subprocess
import tempfile
import sys
import calendar
import copy
import math
import time
from state_io import replace as _safe_replace

BORN = time.time()      # 11-08: the jobs runner's 180 s limit counts from the process start, imports included

# MODEL-TRUTH-2 (site's row t_26111704250187dc8c, the admin 11-17 04:1xZ: "WHAT WE RUNNING GEMINI FLASH OR LING 3.2 WHY
# THE NAMING IN SUCH CHAOS"): ONE reader answers "which model is this seat running" - tools/last_model.py, from the seat's
# own store. The page, the agent table and the pane all read that answer instead of a pin in a config.
try:
    if os.path.dirname(os.path.abspath(__file__)) not in sys.path:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import last_model as LM                                          # noqa: N812 (the one model reader)
except Exception:                                                    # noqa: BLE001 (the page still builds without it)
    LM = None

HERE = os.path.join(os.path.expanduser('~'), 'B4L_Lanes_shared')   # the live page's folder (LIVE.html)
OUT = os.path.join(HERE, 'LIVE_LOOP.data.js')
# the loop's box: ~/.b4l_loop_box on this laptop holds its ssh address, never the repo. Since 10-27 21:24Z it is the Vultr
# box (the Google VM closes 10-28), written as the ssh alias from ~/.ssh/config; a user@host address still uses the Google
# key. The Vultr box also runs the live bot, so every python this reader starts there runs in the loop's slice at nice 19
# with OOM score 1000: it yields to the bot, and if the box ever runs out of memory it dies before the bot. No memory cap
# (the admin 10-27: no caps; the loop's cause, the layer build, moved to the runners).
_BOXF = os.path.join(os.path.expanduser('~'), '.b4l_loop_box')
BOX = open(_BOXF, encoding='utf-8').read().strip() if os.path.isfile(_BOXF) else ''
KEY = os.path.expanduser('~/.ssh/google_compute_engine')
SSH = ['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20'] + (['-i', KEY] if '@' in BOX else []) + ['-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=2'] + [BOX]
CAPPED = '' if '@' in BOX else 'systemd-run --user --scope --quiet --slice=b4l-engine-loop.slice choom -n 1000 -- nice -n 19 '


def capped(cmd):
    """a python started on the bot's box runs in the loop's slice, at nice 19 and OOM score 1000 (dies before the bot)"""
    return CAPPED + cmd if CAPPED else cmd


HELPER = os.path.expanduser('~/B4L/agents/engine_helper/quality')   # moved 10-26
HELPER_FILES = ('catalog.json', 'rate_tiers.json', 'call_totals.json')
SYNC_STAMP = os.path.join(HERE, '.live_loop_sync')
FLAGS = 0x08000000 if os.name == 'nt' else 0          # no console window per call

DEADLINE = 165   # the jobs runner's 180 s limit minus margin: no step may run past this (counted from BORN)

def _remaining():
    return DEADLINE - (time.time() - BORN)

def step_timeout(own):
    """a step's own timeout, capped by what is left of DEADLINE (never more than is left)"""
    r = _remaining()
    if r <= 0:
        return 0
    return own if own < r else r

def skip_if_late(name):
    """True when fewer than 10 s are left before DEADLINE: the step is skipped and logged."""
    if _remaining() < 10:
        print('%s: skipped (less than 10 s left of the %d s deadline)' % (name, DEADLINE))
        return True
    return False


LIST_MAX = 20     # the admin 11-02: "endless spam" on this page; a list shows its newest rows and a total, never every row


def quiet(data):
    """The page shows what changed, not every row ever made (the admin 11-02). loop2.layers (8,398 rows, 0.7 MB) is not drawn by
    the page at all: only its count is kept. The leader's optimization ledger (1,386 rows of judged rules) keeps its newest
    LIST_MAX rows and its total. Returns the same dict, changed in place."""
    l2 = data.get('loop2')
    if isinstance(l2, dict) and isinstance(l2.get('layers'), list):
        l2['layers_count'] = len(l2['layers'])
        l2.pop('layers')
    ld = data.get('leader')
    if isinstance(ld, dict) and isinstance(ld.get('ledger'), list) and len(ld['ledger']) > LIST_MAX:
        ld['ledger_total'] = len(ld['ledger'])
        ld['ledger'] = ld['ledger'][-LIST_MAX:]
    return data


VERSIONS_MD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'master_builds', 'VERSIONS.md')


# LAND-KINDS (engine 11-15): the landing commits of the free seats. gain_hours and fleet_moves matched only "Land N", "Ship V"
# and "G2 batch", while the seats land as "kill G2 ..." (vega 61, opencode2 18 in 12 h), "past TRY-3 ...", "RSI-CARD ...",
# "LAYER ..." / "layer: ...", and the lander merges as "Merge commit '<sha>' into HEAD": the page said "0 tests landed".
LAND_KINDS = (('land', re.compile(r'^Land ')), ('past', re.compile(r'^(kill )?past TRY-\d', re.I)),
              ('kill', re.compile(r'^kill G\d', re.I)), ('rsi_card', re.compile(r'^RSI-CARD\b')),
              ('layer', re.compile(r'^LAYER\b', re.I)), ('merge', re.compile(r"^Merge commit '")),
              ('ship', re.compile(r'^Ship V\d+')))


def land_kind(subj):
    """the landing kind of a commit subject (LAND_KINDS), or None when it lands nothing"""
    for kind, rx in LAND_KINDS:
        if rx.match(subj or ''):
            return kind
    return None


def land_tests(kind, subj):
    """the tests one landing commit lands: 'Land ...' says N test files, 'Land N held ...' or its PJ ids; a kill G2 or past
    TRY-3 commit lands one test file unless it says N test files; a card, a layer, a merge or a ship lands no test"""
    m = re.search(r'\b(\d+) test files\b', subj)
    if kind == 'land':
        m = m or re.match(r'Land (\d+) ', subj)
        return int(m.group(1)) if m else len(re.findall(r'\bPJ\d{4}\b', subj))
    if kind in ('kill', 'past'):
        return int(m.group(1)) if m else 1
    return 0


def git_log(hours, flags=True, names=False):
    """'%cI<TAB>%s' lines of the repo's last `hours`, read the way the feed always read them (land_hours with
    creationflags, fleet_moves without, as before); the read is recorded (READS['git'], its time the newest commit's).
    `names` also prints each commit's changed files, so a test file landed under a plain subject counts (LIVE-TRUTH-4)"""
    kw = {'creationflags': FLAGS} if flags else {}
    argv = ['git', '-C', REPO, 'log', '--since', '%d hours ago' % hours, '--format=%cI%x09%s']
    if names:
        # LAND-ONCE: an '@<sha> <parents>' line under each commit, and a merge's files against its first parent (the files
        # its branch brought), so _landings counts each landing once, at the hour it reached master
        argv[-1] = '--format=%cI%x09%s%n@%H %P'
        argv += ['--diff-merges=first-parent', '--name-status']     # TESTS-NAMED: A new, M edited, D deleted (not counted)
    r = subprocess.run(argv,
                       capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=step_timeout(60), **kw)
    log = getattr(r, 'stdout', None) or ''
    eps = [_epoch_of(ln.split('\t', 1)[0]) for ln in log.splitlines() if '\t' in ln]
    eps = [e for e in eps if e is not None]
    _read('git', getattr(r, 'returncode', 0) == 0, max(eps) if eps else None,
          (getattr(r, 'stderr', None) or '').strip()[-120:])
    return log


MOVE_HEADS = {'kill': 'Landed: a test that catches engine faults', 'past': 'Landed: a test that catches a past fault',
              'rsi_card': 'Landed: a research layer card', 'layer': 'Landed: a layer', 'merge': 'The lander merged a branch'}


def fleet_moves(hours=12, log=None):
    """11-05: the page's "Happening now" since loop v2 was parked: the fleet's own moves from the repo's history, newest
    first. A landed set of fleet tests, a seat's landed test, card or layer (LAND-KINDS), the lander's merge, a ship to
    the bot, a new batch of engine faults to catch."""
    import datetime as _dt
    if log is None:
        log = git_log(hours, flags=False)
    out = []
    for line in log.splitlines():
        if '\t' not in line:
            continue
        when, subj = line.split('\t', 1)
        try:
            ts = _dt.datetime.fromisoformat(when).astimezone(_dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        except ValueError:
            continue
        kind = land_kind(subj)
        if kind == 'land':
            n = land_tests(kind, subj)
            if n:
                out.append({'ts': ts, 'type': 'fleet', 'kind': 'land', 'head': 'The fleet landed %d tests' % n,
                            'sub': 'each passed alone in a clean copy of the engine, then was committed'})
        elif kind == 'ship':
            out.append({'ts': ts, 'type': 'fleet', 'kind': 'ship', 'head': 'Sent to the bot: ' + subj.split(':')[0][5:],
                        'sub': subj.split(':', 1)[1].strip()[:140] if ':' in subj else ''})
        elif kind:
            out.append({'ts': ts, 'type': 'fleet', 'kind': kind, 'head': MOVE_HEADS[kind], 'sub': subj[:140]})
        elif subj.startswith('G2 batch'):
            out.append({'ts': ts, 'type': 'fleet', 'kind': 'faults', 'head': 'New engine faults for the fleet to catch',
                        'sub': subj[:140]})
    return out[:8]


# GAIN PER HOUR, CARDS SUPPLY AND DEMAND, RUNNING NOW (engine 11-05, the admin: "idle in this time ... is a sin"): what the
# fleet made each hour of the last 24, read only from the records that already hold it. Each reader takes its records as an
# argument (the selftest feeds it a small fixture) and reads the real file when given none.
ENG_HOME = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine')
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHIP_LOG = os.path.join(REPO, 'studies', 'out', 'ship_log.jsonl')
LANDED_STATE = os.path.join(ENG_HOME, 'project_landed.json')            # tools/project_land.py STATE
CARD_ROWS = os.path.join(ENG_HOME, 'card_rating_rows.jsonl')            # tools/card_rating.py ROWS (fleet_hour's 'closed')
SUPPLY_LOGS = (os.path.join(ENG_HOME, 'orchestrator.log'), os.path.join(ENG_HOME, 'supply', 'loop.log'))
ORCH_LOG = os.path.join(ENG_HOME, 'orchestrator.log')
FH_FILE = os.path.join(ENG_HOME, 'router_home', 'fleet_hour.json')               # tools/fleet_hour.py build(), refreshed detached
FH_EVERY_S = 600
GH_HOURS = 24


def hour_keys(now, hours=GH_HOURS):
    """the last `hours` UTC hours ending with the current one, oldest first: ['2026-11-05T22', ...]"""
    h0 = int(now // 3600) * 3600
    return [time.strftime('%Y-%m-%dT%H', time.gmtime(h0 - 3600 * k)) for k in range(hours - 1, -1, -1)]


def _hour_of(ts):
    """'2026-11-05T21:56Z' / '...:56:12Z' / '-05:00' offsets -> '2026-11-05T21' (UTC); None when it is no time"""
    import datetime as _dt
    s = str(ts or '').strip()
    if re.match(r'^\d{4}-\d\d-\d\dT\d\d:\d\dZ$', s):
        s = s[:-1] + ':00Z'
    try:
        t = _dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
    except ValueError:
        return None
    if t.tzinfo is None:
        t = t.replace(tzinfo=_dt.timezone.utc)
    return t.astimezone(_dt.timezone.utc).strftime('%Y-%m-%dT%H')


def _count_into(keys, hours):
    """[n per hour of `keys`] from a list of hour strings"""
    c = {}
    for h in hours:
        c[h] = c.get(h, 0) + 1
    return [c.get(k, 0) for k in keys]


def land_hours(keys, log=None):
    """tests landed per hour and landing commits per hour (git log %cI, subject and changed files): every LAND_KINDS
    commit is a landing commit and lands land_tests() tests, and any commit that changed a test_*.py lands those (LIVE-TRUTH-4:
    the seats land tests under plain subjects - 'tkeo-ref-floor: ...', 'LZ005549: ...' - so the page said 0 in 241 commits).
    Returns ([tests per hour], [commits per hour])"""
    if log is None:
        log = git_log(len(keys) + 1, names=True)
    tests, commits = {}, {}
    for _kind, h, n, _new in _landings(log):
        tests[h] = tests.get(h, 0) + n
        commits[h] = commits.get(h, 0) + 1
    return [tests.get(k, 0) for k in keys], [commits.get(k, 0) for k in keys]


def land_new_hours(keys, log):
    """TESTS-NAMED: the test files the landings of each hour ADDED (git status A), beside land_hours' added + edited"""
    new = {}
    for _kind, h, _n, a in _landings(log):
        new[h] = new.get(h, 0) + a
    return [new.get(k, 0) for k in keys]


TEST_FILE = re.compile(r'(^|/)test_[^/]*\.py$')
COMMIT_IDS = re.compile(r'^@([0-9a-f]{7,40})((?: [0-9a-f]{7,40})*)\s*$')
FILE_STATUS = re.compile(r'^([ACDMRTUXB])\d*\t')      # a --name-status line: 'A<TAB>path', 'R100<TAB>old<TAB>new'


def _changes(log):
    """(when, subject, [test files], sha, [parents], [new test files]) for each commit of a git log read with --name-only
    or --name-status; a git log without file lines yields every commit with no files (fleet_moves reads it the same way);
    one without '@' lines has no sha. TESTS-NAMED: a test file the commit deleted is no test landed; one it added is new."""
    out, cur = [], None
    for line in (log or '').splitlines():
        st = FILE_STATUS.match(line)
        if '\t' in line and not st:
            when, subj = line.split('\t', 1)
            cur = (when, subj, [], [None], [], [])
            out.append(cur)
        elif cur is not None and COMMIT_IDS.match(line):
            m = COMMIT_IDS.match(line)
            cur[3][0] = m.group(1)
            cur[4].extend(m.group(2).split())
        elif st and cur is not None:
            path = line.rsplit('\t', 1)[-1].strip()
            if st.group(1) != 'D' and TEST_FILE.search(path):
                cur[2].append(path)
                if st.group(1) == 'A':
                    cur[5].append(path)
        elif line.strip() and cur is not None and TEST_FILE.search(line.strip()):
            cur[2].append(line.strip())
    return [(w, s_, f, sha[0], par, new) for w, s_, f, sha, par, new in out]


def _merged_branches(changes):
    """LAND-ONCE (engine 11-19, live-page truth: 'Land commits' read 256 in 24 h while 170 commits reached master): the
    shas a lander merge of the window brought - reachable from its other parents, not from its first. Each is counted
    inside its merge (whose files are its branch's), never again at its own branch hour."""
    par = {sha: p for _w, _s, _f, sha, p, _n in changes if sha}

    def reach(starts):
        seen, todo = set(), [x for x in starts if x in par]
        while todo:
            x = todo.pop()
            if x not in seen:
                seen.add(x)
                todo += [y for y in par[x] if y in par]
        return seen
    out = set()
    for _w, subj, _f, _sha, p, _n in changes:
        if len(p) > 1 and land_kind(subj) == 'merge':
            out |= reach(p[1:]) - reach(p[:1])
    return out


def _landings(log):
    """(kind, hour, tests, new tests) for each landing commit of a git log; a 'Land' commit that names no test is no landing.
    LIVE-TRUTH-4: a commit that changed a test file is a landing even when its subject names no kind ('tests'), and the
    files it changed count beside the subject's own N ('16 test files' and 16 names are one landing, never 32).
    LAND-ONCE: with the commit graph ('@' lines), a lander merge is one landing with its branch's files, a commit its
    branch brought is not counted again, and any other merge (a sync of origin/master) lands nothing itself."""
    changes = _changes(log)
    merged = _merged_branches(changes)
    for when, subj, files, sha, parents, new in changes:
        kind, h = land_kind(subj), _hour_of(when)
        if not h or (sha and sha in merged) or (len(parents) > 1 and kind != 'merge'):
            continue
        n = land_tests(kind, subj) if kind else 0
        if files:
            n = max(n, len(files))
        if not kind and not n:
            if sha and len(parents) <= 1:            # LAND-ONCE: a direct commit on master lands, with no test
                yield 'direct', h, 0, 0
            continue
        if kind == 'land' and not n:
            continue
        yield (kind or 'tests'), h, n, len(new)


def land_kind_hours(keys, log):
    """{kind: [landing commits per hour]} for the kinds seen: which seat work landed when"""
    out = {}
    for kind, h, _n, _a in _landings(log):
        if h in keys:
            out.setdefault(kind, [0] * len(keys))[keys.index(h)] += 1
    return out


def held_hours(keys, state=None):
    """project_land's own records (project_landed.json): the answers it HELD back per hour (a check failed in the clean
    worktree, so it was not committed)"""
    if state is None:
        try:
            state = json.load(open(LANDED_STATE, encoding='utf-8'))
        except (OSError, ValueError):
            state = {}
    return _count_into(keys, [_hour_of(v.get('at')) for v in state.values() if isinstance(v, dict) and v.get('held')])


def ship_hours(keys, lines=None):
    """settings shipped to the bot per hour (studies/out/ship_log.jsonl): one ship id once, though it may write two stores;
    and the ships of the window, newest first"""
    if lines is None:
        try:
            lines = open(SHIP_LOG, encoding='utf-8').read().splitlines()
        except OSError:
            lines = []
    seen, ships = set(), []
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        h = _hour_of(r.get('ts'))
        if not h or h not in keys or r.get('ship') in seen:
            continue
        seen.add(r.get('ship'))
        ships.append({'ts': r.get('ts'), 'go': str(r.get('go') or '')[:160]})
    return _count_into(keys, [_hour_of(s['ts']) for s in ships]), sorted(ships, key=lambda s: _hour_of(s['ts']) + str(s['ts']), reverse=True)


SUPPLY_RE = re.compile(r'\b(s\d{3}): (\d+) tried, (\d+) survived \(score ([\d.]+) %\), (\d+) cards queued')


def supply_hours(keys, texts=None):
    """kill cards made by tools/card_supply.py per hour: each batch's 'sNNN: T tried, S survived (score X %), K cards queued'
    line, at the first time any of its logs said it (the orchestrator's cycle log and the supply loop's own log)"""
    if texts is None:
        texts = []
        for p in SUPPLY_LOGS:
            try:
                texts.append(open(p, encoding='utf-8', errors='replace').read())
            except OSError:
                pass
    first = {}
    for text in texts:
        for line in text.splitlines():
            ts = line[:20]
            h = _hour_of(ts)
            if not h:
                continue
            for m in SUPPLY_RE.finditer(line):
                name = m.group(1)
                if name not in first or ts < first[name][0]:
                    first[name] = (ts, h, int(m.group(5)), int(m.group(2)), int(m.group(3)))
    made = {}
    for ts, h, k, _t, _s in first.values():
        made[h] = made.get(h, 0) + k
    return [made.get(k, 0) for k in keys], len(first)


def closed_hours(keys, lines=None):
    """cards closed per hour: tools/card_rating.py's rows (one per card, run and model; fleet_hour's 'closed'), and passed"""
    if lines is None:
        try:
            lines = open(CARD_ROWS, encoding='utf-8').read().splitlines()
        except OSError:
            lines = []
    closed, passed = [], []
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        h = _hour_of(r.get('at'))
        closed.append(h)
        if r.get('pass') is True or str(r.get('pass')) in ('True', 'true'):   # integer 1 is not a pass (AUDIT-FIX t_261204213604e1c97a #4)
            passed.append(h)
    return _count_into(keys, closed), _count_into(keys, passed)


CYCLE_RE = re.compile(r'^(\S+Z) working (\{[^}]*\}) of (\{[^}]*\}) \| dead \{[^}]*\} \| open (\{[^}]*\})')


def cycle_hours(keys, lines=None):
    """the fleet's seats per hour from the orchestrator's cycle lines ('working {r: n} of {r: n} | dead .. | open {r: n}'),
    the last cycle of each hour: seats working, seats, open cards, and the silent seats on runners with no open card (they
    wait for cards). None for an hour with no cycle"""
    import ast
    if lines is None:
        try:
            lines = open(ORCH_LOG, encoding='utf-8', errors='replace').read().splitlines()
        except OSError:
            lines = []
    last = {}
    for ln in lines:
        m = CYCLE_RE.match(ln)
        h = _hour_of(m.group(1)) if m else None
        if not h or h not in keys:
            continue
        try:
            w, of, op = (ast.literal_eval(m.group(i)) for i in (2, 3, 4))
        except (ValueError, SyntaxError):
            continue
        last[h] = (m.group(1), w, of, op)
    out = {'working': [], 'seats': [], 'open': [], 'waiting': [], 'at': []}
    for k in keys:
        if k not in last:
            for v in out.values():
                v.append(None)
            continue
        at, w, of, op = last[k]
        out['at'].append(at)
        out['working'].append(sum(int(v) for v in w.values()))
        out['seats'].append(sum(int(v) for v in of.values()))
        out['open'].append(sum(int(v) for v in op.values()))
        out['waiting'].append(sum(max(0, int(of.get(r, 0)) - int(w.get(r, 0))) for r in of if not int(op.get(r, 0) or 0)))
    return out


FREE_FLOW = os.path.join(ENG_HOME, 'free_flow.jsonl')         # tools/free_flow.py METER: one line a pass (every 15 min)


def flow_lines(path=None):
    try:
        return open(path or FREE_FLOW, encoding='utf-8').read().splitlines()
    except (OSError, UnicodeDecodeError):
        return []      # a non-UTF-8 free_flow file must not crash the round


def flow_hours(keys, lines=None):
    """per hour from free_flow's meter (one line a 15-min pass): rows posted, judged and passed, summed over the hour's
    passes; the awake free agents, the open free rows and the rows closed in the last hour from the hour's LAST pass
    (closed_1h is a rolling hour, so it is never summed). None for an hour with no pass."""
    last, sums = {}, {}
    for ln in flow_lines() if lines is None else lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        h = _hour_of(r.get('at')) if isinstance(r, dict) else None
        if not h or h not in keys:
            continue
        if h not in last or str(r.get('at')) >= str(last[h].get('at')):
            last[h] = r
        s_ = sums.setdefault(h, {'posted': 0, 'judged': 0, 'passed': 0, 'passes': 0})
        for k in ('posted', 'judged', 'passed'):
            s_[k] += int(r.get(k) or 0)
        s_['passes'] += 1
    out = {k: [] for k in ('posted', 'judged', 'passed', 'awake', 'open', 'closed_1h')}
    for k in keys:
        for f in ('posted', 'judged', 'passed'):
            out[f].append(sums[k][f] if k in sums else None)
        out['awake'].append(int(last[k].get('awake_free') or 0) if k in last else None)
        out['open'].append(int(last[k].get('open_free') or 0) if k in last else None)
        out['closed_1h'].append(int(last[k].get('closed_1h') or 0) if k in last else None)
    out['passes'] = [sums[k]['passes'] if k in sums else None for k in keys]   # per hour, not one total (AUDIT-FIX t_261204213604e1c97a #5)
    return out


def gain_hours(now=None, goal=None, **src):
    """THE PAGE'S GAIN ROW: per hour of the last 24 (UTC), from real records only; each list is one value an hour, oldest
    first. src overrides a reader's records (the selftest): log, state, ships, flow.
    LIVE-LOCAL (11-15): the cards and the seats come from free_flow.py's meter (the free seats' board rows); the card
    supply, card_rating and the orchestrator's cycle lines stopped with the runner rooms on 11-14, so supply_hours,
    closed_hours and cycle_hours are no longer read here."""
    now = time.time() if now is None else now
    keys = hour_keys(now)
    log = src.get('log')
    if log is None:
        log = git_log(len(keys) + 1, names=True)   # LIVE-TRUTH-4: a test file under a plain subject is a landing too
    landed, land_commits = land_hours(keys, log)
    shipped, ships = ship_hours(keys, src.get('ships'))
    fl = flow_hours(keys, src.get('flow'))
    # GAIN-CARDS-SEATS (engine 11-19 08:2xZ, read on the public page): 'Cards made' read 0 in every hour and 'Seats' read 1,
    # because free_flow posts no cards any more (research_feed and forge_feed do: 658 round-3 rows by 06:23Z) and its
    # 'awake' list holds only polaris (the phones and the Claude seats are not free_flow's). Cards made is now the free
    # lane's rows by created_at hour, from the board (todo + done today: hours before today's 00Z have no reading, None);
    # the seats are fleet_hour's count for the current hour only (it keeps no history), None before.
    made_src, seats_src = src.get('made'), src.get('seats_now')
    live = 'flow' not in src                         # a selftest that hands its own flow never reads the board
    made_info = {}
    made = made_src if made_src is not None else (board_made_hours(keys, now, info=made_info) if live else None)
    closed = src.get('closed') if src.get('closed') is not None else (board_closed_hours(keys) if live else None)
    seats_now = seats_src if seats_src is not None else (fleet_hour_seats() if live else None)
    seats_row, working_row = fl['awake'], [None] * len(keys)
    if seats_now:
        seats_row = [None] * (len(keys) - 1) + [seats_now.get('seats')]
        working_row = [None] * (len(keys) - 1) + [seats_now.get('working')]
    g = goal or {}
    return {'hours': keys, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)),
            'landed': landed, 'landed_new': land_new_hours(keys, log), 'land_commits': land_commits,
            'land_kinds': land_kind_hours(keys, log),
            'held': held_hours(keys, src.get('state')),
            'shipped': shipped, 'ships': ships[:6],
            'cards_made': made if made is not None else fl['posted'], 'supply_batches': sum(x or 0 for x in fl['passes']),   # the page's one total; flow_hours keeps them per hour (AUDIT-FIX t_261204213604e1c97a #5)
            'cards_closed': closed if closed is not None else fl['closed_1h'], 'cards_judged': fl['judged'],
            'cards_passed': fl['passed'],
            'working': working_row, 'seats': seats_row, 'open': fl['open'], 'waiting': [None] * len(keys),
            'caught_more': g.get('caught_more'), 'landed_tests_g2': g.get('landed_tests'), 'goal': g.get('goal'),
            'sources': {'landed': "git log of master, each landing once at the hour it reached master (the lander's Merge "
                                  "commit with the files its branch brought, or a direct commit); tests: the test_*.py "
                                  "files a landing added or changed (each once per landing; a deleted one is not counted)",
                        'shipped': 'studies/out/ship_log.jsonl (one ship id once)',
                        'cards_made': (('the board: free-lane rows of every status (void and claimed too) by created_at hour, '
                                        'from board_snapshot' if made_info.get('source') != 'hub' else
                                        'the board: free-lane todo, doing and done rows by created_at hour (board_snapshot '
                                        'not fresh: void rows not counted)') +
                                       ' (every feed: research_feed, forge_feed, loop_v2); hours before today 00Z are not read'
                                       if made is not None
                                       else 'free_flow.jsonl: rows posted to the free lane, summed per hour'),
                        'cards_closed': ('the board: free-lane rows set done, by done_at hour (board_snapshot)'
                                         if closed is not None else
                                         "free_flow.jsonl: rows done in the 60 min before the hour's last pass"),
                        'open': "free_flow.jsonl: open free-lane rows at the hour's last pass",
                        'seats': ("fleet_hour: the agents that run plus each phone seat, this hour only (no history kept)"
                                  if seats_now else "free_flow.jsonl: awake free agents at the hour's last pass"),
                        'caught_more': 'fleet_goal_feed.py (faults caught beyond the old tests)'}}


def board_made_hours(keys, now=None, rows=None, info=None):
    """GAIN-CARDS-SEATS: free-lane rows made per hour (created_at). An hour before today's 00Z UTC is None: those rows may
    be done and gone from both reads. None on a failed read, never a row of zeros.
    LIVE-TRUE-HEADLINE (engine 11-19 14:3xZ: 'Cards made' 2,010 today against 4,831): the todo + done-today reads missed
    every void (696) and claimed (13) row made today, and the done walk re-read page 2. The rows of EVERY status come from
    board_snapshot (the laptop's one copy of the board, no hub call); a stale snapshot falls back to todo + doing + done
    and `info['source']` says which."""
    if rows is None:
        def old():
            b = board_more(now=now)
            return list(b.get('todo') or []) + list(board_doing()) + list(b.get('done') or [])
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import board_snapshot as BS
            st = {}
            rows = BS.rows(lane='free', fallback=old, stats=st)
            if info is not None:
                info['source'] = st.get('source')
        except Exception:                                # noqa: BLE001 - the row says not read, the page shows dots
            return None
    day = time.strftime('%Y-%m-%d', time.gmtime(now or time.time()))
    count = {}
    seen = set()
    for r in rows:
        rid = r.get('id')
        if rid in seen or str(r.get('lane') or '') != 'free':
            continue
        seen.add(rid)
        h = str(r.get('created_at') or '')[:13]
        count[h] = count.get(h, 0) + 1
    out = []
    for k in keys:
        kk = str(k)[:13]
        out.append(None if kk[:10] < day else count.get(kk, 0))
    return out


def board_closed_hours(keys, rows=None, snap_path=None):
    """CARDS-CLOSED-BOARD (engine 11-19, live-page truth): free-lane rows set done per clock hour (done_at), from the
    board's laptop copy (tools/board_snapshot.py, refreshed every minute: no hub call). free_flow's closed_1h was a
    rolling hour at its 15-min passes, so an hour with no pass (11-18T23..11-19T04, 2,472 closes on the board) read
    blank and 12Z read 213 where the board says 147. None when the snapshot is missing or stale, never zeros."""
    if rows is None:
        try:
            import board_snapshot as BS
            rows = BS.rows(statuses=('done',), lane='free', fallback=lambda: None, path=snap_path)
        except Exception:                                # noqa: BLE001 - unread: the caller falls back, the page says so
            return None
        if rows is None:
            return None
    count, seen = {}, set()
    for r in rows:
        rid = r.get('id')
        if rid in seen or str(r.get('lane') or '') != 'free' or str(r.get('status') or 'done') != 'done':
            continue
        seen.add(rid)
        h = str(r.get('done_at') or '')[:13]
        count[h] = count.get(h, 0) + 1
    if not count:            # no closed data at all (empty snapshot / nothing matches): None, never a list of zeros
        return None
    return [count.get(str(k)[:13], 0) for k in keys]      # a missing hour within data is 0 (summable); None only when there is no data / the snapshot is missing or stale


def fleet_hour_seats(path=None):
    """GAIN-CARDS-SEATS: {'seats', 'working'} from fleet_hour.json (SEATS-REAL), or None when unread"""
    try:
        d = json.load(open(path or FH_FILE, encoding='utf-8'))
        return {'seats': int(d.get('seats')), 'working': int(d.get('working') or 0)} if d.get('seats') else None
    except (OSError, ValueError, TypeError):
        return None


def start_detached(lock, argv, cwd=None, spawn=None):
    """take `lock` (this pid) and start argv DETACHED. A start that fails (no python, a test's FLEET-FENCE) takes its lock
    back, so the next round tries again instead of reading 'running' for the lock's whole life (site 11-12: a test under
    the fence left the LIVE router lock, and the live router read 'building' for 30 min)"""
    open(lock, 'w').write(str(os.getpid()))
    try:
        p = (spawn or subprocess.Popen)(argv, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                        stderr=subprocess.DEVNULL, creationflags=FLAGS)
    except Exception:
        os.remove(lock)
        raise
    return p                                    # the started process (AUDIT-FIX t_261204213604e1c97a #9)

def fh_build_code(path, lock, here):
    """FH-LOCK-ALWAYS (engine 11-28 6:1x AM local; vitals dead_links read fleet_hour.json dead, 23 min old against its 15 min
    cadence): the detached build removed its lock only after a SUCCESS, so one build that failed on the slow link held the
    next one off for the lock's 10 min and the file aged past its cadence. The lock now goes in a finally - a failed build
    is retried on the next round (pure: the program text the detached python runs)"""
    return '\n'.join([
        'import json, os, sys, time',
        'sys.path.insert(0, %r)' % here,
        'try:',
        '    import fleet_hour as F',
        '    b = F.build(time.strftime("%Y-%m-%d", time.gmtime()))',
        '    o = {k: b.get(k) for k in ("day", "at", "seats", "working", "waiting", "open", "cards")}',
        '    json.dump(o, open(%r, "w", encoding="utf-8"))' % (path + '.tmp'),
        '    os.replace(%r, %r)' % (path + '.tmp', path),
        'finally:',
        '    try:',
        '        os.remove(%r)' % lock,
        '    except OSError:',
        '        pass'])


def fleet_hour_now(every_s=FH_EVERY_S, path=FH_FILE, spawn=True):
    """tools/fleet_hour.py's reading NOW (seats working, seats, open cards, the WAITING FOR CARDS line). Its build takes
    about a minute (the runners' tables and queues on the hub), so the feed never runs it: when the file is older than
    every_s it starts one build detached (a lock file, one at a time) and serves the file that is there"""
    try:
        fresh = time.time() - os.path.getmtime(path) < every_s
    except OSError:
        fresh = False
    if spawn and not fresh:
        lock = path + '.lock'
        try:
            busy = time.time() - os.path.getmtime(lock) < 600
        except OSError:
            busy = False
        if not busy:
            code = fh_build_code(path, lock, os.path.dirname(os.path.abspath(__file__)))
            start_detached(lock, [sys.executable, '-X', 'utf8', '-c', code], cwd=REPO)
    try:
        b = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    if not isinstance(b, dict):       # a list or string payload is not a fleet_hour record
        return {}
    op = b.get('open')
    return {'at': b.get('at'), 'seats': b.get('seats'), 'working': b.get('working'), 'waiting': b.get('waiting') or '',
            'open_total': sum(op.values()) if isinstance(op, dict) else None,
            'waiting_n': int(re.match(r'WAITING FOR CARDS: (\d+)', b.get('waiting') or '').group(1))
            if re.match(r'WAITING FOR CARDS: (\d+)', b.get('waiting') or '') else 0}


HUB_TRIES = 2       # HUB-RETRY (forge 11-26, row t_261125115558a7a6cd): one attempt turns a spiky hub into a dead section
HUB_GAP_S = 2.0
HUB_RETRY_WITHIN_S = 4.0   # SLOT-SAFE (forge 11-26, row t_261126101730cd8d55): a failure that already took longer than
# this is a SLOT loss, not a flake - retrying it spends the round's budget and leaves the section dead anyway
HUB_FAST_S = 4.0           # the second attempt's own timeout: the measured spike is a 16.05 s first read, then 1.22 s


def hub_try(call, tries=HUB_TRIES, gap=HUB_GAP_S, fast=None, within_s=HUB_RETRY_WITHIN_S):
    """HUB-RETRY: answer one hub read, or raise as the call did. A section that dies on one flaky read leaves the live page
    showing 'not alive' until the next cycle, so the read is worth a second try 2 s later. Measured 11-26 on this laptop:
    the same endpoint answered in 16.05 s and then in 1.22 s two minutes apart, the loop's own line read 'hub failed: no
    answer in 30 s' on three consecutive runs while the hub was up, and the four sections the meter called dead (agents,
    world, flow, gain_hours) are exactly the hub-reading ones.

    SLOT-SAFE (11-26 10:14Z, the served page): the sections agents/world/stations read 'not alive' with every recorded
    input ok - their `why` was 'no answer in 35 s' / 'no answer in 10 s', i.e. the round's own slot expired. A retry that
    re-arms the same 15 s timeout after a 15 s timeout spends 32 s of a 20-35 s slot and leaves the section dead anyway,
    so a failure that came back LATE is re-raised instead of retried, and the second attempt (when it runs) uses `fast`,
    a short-timeout variant of the same read: the spike is a slow first read followed by a fast second one.

    A local call (agent_ctl) is never retried: it is cold, not flaky, and it caches. Nothing succeeds twice faster than
    once: the first try is the only one that usually runs."""
    last = None
    tries = max(1, int(tries))
    for i in range(tries):
        t0 = time.time()
        try:
            return call()
        except Exception:                                    # a retry is the point: any failure is worth it
            if i == tries - 1:
                raise
            if time.time() - t0 > within_s:                   # SLOT-SAFE: this failure already ate the slot
                raise
            last = sys.exc_info()[1]
            time.sleep(gap)
            if fast is not None:
                call = fast                                   # the second attempt is the cheap one
    raise last or RuntimeError('hub_try: no attempt ran')    # unreachable while tries >= 1; keeps the return honest


def running_rows(fetch=None, fleet='engine'):
    """RUNNING NOW: the board rows of engine's fleet in status running or claimed (hub /api/v2/tasks); newest first.
    RUNNING-CLAIMED (engine 11-19, live-page truth): the panel read '1 rows in status running' while 25 rows were in
    progress as 'claimed' (the board's own word for a taken row; board_doing reads both). Workflows and subagents are no
    board rows, so the page no longer promises them."""
    if fetch is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import fleet_lanes as FL
        fetch = lambda p: hub_try(lambda: FL.api(p, timeout=20), fast=lambda: FL.api(p, timeout=5))  # noqa: E731 (SLOT-SAFE)
    out, seen, more = [], set(), False
    for st in ('running', 'claimed'):
        r = fetch('/api/v2/tasks?fleet=%s&status=%s&limit=100' % (fleet, st)) or {}
        rows = r.get('tasks') if isinstance(r, dict) else r
        more = more or bool(isinstance(r, dict) and r.get('more'))
        for x in rows or []:
            if not isinstance(x, dict) or x.get('status', st) != st or x.get('id') in seen:
                continue
            seen.add(x.get('id'))
            out.append({'id': x.get('id'), 'title': str(x.get('title') or '')[:200], 'kind': x.get('kind'), 'lane': x.get('lane'),
                        'who': x.get('assignee') or x.get('agent') or x.get('created_by'),
                        'since': x.get('claimed_at') or x.get('created_at'), 'updated': x.get('updated_at')})
    out.sort(key=lambda x: str(x.get('since') or ''), reverse=True)
    return {'rows': out, 'count': len(out), 'more': more}


def running_last_good(old, error):
    """the last good running block with this round's error beside it; a page from an older shape (a bare list of rows)
    keeps its rows instead of raising inside dict() (finding 14)"""
    if isinstance(old, dict):
        return dict(old, error=error)
    rows = [r for r in old if isinstance(r, dict)] if isinstance(old, list) else []
    return {'rows': rows, 'count': len(rows), 'more': False, 'error': error}


# LIVE-TRUE-VERSIONS (11-19): the scoreboard re-marks a pass after its V row is written (FRESH-TAINT 11-16 22:39Z made
# V70 and V71 IN-SAMPLE, fresh_clean false: hunted on their own fresh bars, so "must never reach the live bot"), and
# VERSIONS.md never heard of it. Each V row is joined to the scoreboard row whose `live` names it.
VERSIONS_BOARD = os.path.join(ENG_HOME, 'scoreboard.json')


def versions_taint(board=None):
    """{'V70': 'IN-SAMPLE'}: the V rows whose scoreboard row (its `live` starts 'V70 ...') no longer holds a clean CONFIRMED
    fresh read; the scoreboard rows' list, or a path to it (VERSIONS_BOARD when None). Unreadable: {}"""
    if board is None or isinstance(board, str):
        try:
            board = json.load(open(board or VERSIONS_BOARD, encoding='utf-8'))
        except (OSError, ValueError):
            return {}
    out = {}
    for r in board if isinstance(board, list) else []:
        m = re.match(r'V(\d+)\b', str(r.get('live') or '')) if isinstance(r, dict) else None
        if not m:
            continue
        fresh = r.get('fresh') if isinstance(r.get('fresh'), dict) else {}
        verdict = str(fresh.get('verdict') or '')
        if r.get('fresh_clean') is False or (verdict and verdict != 'CONFIRMED'):
            out['V' + m.group(1)] = verdict if verdict and verdict != 'CONFIRMED' else 'fresh_clean false'
    return out


def versions_rows(path=None, board=None):
    """the rows of the versions table (master_builds/VERSIONS.md), in its order: id, coin, what, before, after, gain, accounts, state.
    A row the scoreboard no longer holds CONFIRMED (versions_taint) says so at the front of its state, unless the
    record already says it."""
    out = []
    for line in open(path or VERSIONS_MD, encoding='utf-8'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        # a table row of 10 cells; not the header (#) and not the line under it (---); a FAILED line's id is '--'
        if not line.startswith('|') or len(cells) != 10 or cells[0] == '#' or cells[0].startswith('---'):
            continue
        out.append({'id': cells[0], 'coin': cells[1], 'what': cells[2], 'before': cells[3], 'after': cells[4], 'gain': cells[5],
                    'accounts': cells[6], 'state': cells[9]})   # State is the 10th cell (master_builds/VERSIONS.md header); #10 REFUTED
    taint = versions_taint(board) if out else {}
    for r in out:
        t = taint.get(r['id'])
        if t and t not in r['state']:                    # the record may say it already (V70, V71)
            r['state'] = '[scoreboard now: %s] %s' % (t, r['state'])
    return out


# LIVE-TRUE (engine 11-15, the plan agreed with site): the page shows only live, true numbers. The feed carries the gain
# chain, the newest ships and the RSI meter from files on THIS laptop, and marks every section by its source: a live one
# gets "alive": true and "at" (the source's own time), a dead one "alive": false and a short "why", so site's page layer
# stops drawing it. The two OLD GitHub accounts are off since 11-14 (tools/gh_down.py gh_off()) and the Vultr box runs the bot
# only since 11-14, so a section read only from either is dead. Nothing is deleted here: the old reads stay, only marked.
# GH-FLEET (12-07): the runners are back since 12-06 on the NEW org Bull4LifeOS/fleet, read by gh_fleet_read below.
GH_OFF_SINCE = '11-14'
BOX_BOT_ONLY = True          # the box runs the live bot only (11-14): loop v2, the hunts and the rooms' health left it
LIVE_MAX_AGE_H = 6.0         # a laptop source not written in this long is dead (it cannot be read as "now"); since G2 LIVE
#                              (11-16) it judges `wf`'s supply read, and no longer the G2 line (whose base is an `_event`)
CHAIN_S = 10                 # the gain chain's read: five small local files
SHIPS_N = 5                  # the newest ships the page shows
MONEY_SRC = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'supply', 'state.json')
BOARD_SNAP = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'board_snapshot.json')   # board_snapshot.SNAP_PATH
JOBS_JSON = os.path.join(os.path.expanduser('~'), 'B4L', 'jobs', 'jobs.json')    # live_workflows.JOBS: read only


def _iso(ts):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(ts))


def _epoch_of(ts):
    """an ISO time ('...T20:41Z', '...T20:41:05Z', '...+00:00', fractions) -> epoch s; None when it is no time"""
    import datetime as _dt
    t = str(ts or '').strip()
    if re.match(r'^\d{4}-\d\d-\d\dT\d\d:\d\dZ$', t):
        t = t[:-1] + ':00Z'
    try:
        d = _dt.datetime.fromisoformat(t.replace('Z', '+00:00'))
    except ValueError:
        return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=_dt.timezone.utc)
    return d.timestamp()


def _gh_is_off():
    """gh_down.gh_off(); True when it cannot be read (off since 11-14 is the safe answer)"""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import gh_down
        return bool(gh_down.gh_off())
    except Exception:                                    # noqa: BLE001
        return True


# GH-FLEET (engine 12-07, LIVE-FRESH; the admin 12-07: "the live misses ... the GitHub runner agents; after all you have more
# active agents on the live"): GitHub runners are back since 12-06 on a NEW org, Bull4LifeOS, public repo 'fleet' (GitHub
# Free; a public repo's standard runners have no minute cap - the admin 12-07: show their use honestly). The two OLD accounts
# stay suspended: gh_down.gh_off() still keeps every tool off them, and the parts read from them stay retired. The feed reads
# the new org's own records once a round: the runs of the last 24 h with the ones in progress (actions/runs), the jobs of each
# run in progress and of each finished run not read yet (a finished run's jobs never change, so they are kept), and the
# burst's gate and model chain (burst/BURST_ON, burst/model_chain.json, once an hour). The token is read from its file by
# path and goes only into the request header, never printed or written; the whole call set has GH_FLEET_S; a failed read
# keeps the last good copy with its own age.
GH_FLEET_REPO = 'Bull4LifeOS/fleet'
GH_FLEET_SINCE = '2026-12-06'
GH_FLEET_TOKEN = os.path.join(os.path.expanduser('~'), '.b4l_gh_fleet.token')
GH_FLEET_CACHE = os.path.join(ENG_HOME, 'gh_fleet_cache.json')
GH_FLEET_S = 10            # the whole call set's time in a round
GH_FLEET_EVERY_S = 100     # one call set a round (the round is 120 s): a younger cache is read, never fetched again
GH_FLEET_CHAIN_S = 3600    # BURST_ON and the model chain change only by a commit: read once an hour
GH_FLEET_JOB_READS = 12    # finished runs whose jobs one round reads (the runs in progress are read every round)
GH_FLEET_HOURS = 24
GH_API = 'https://api.github.com'
GH_BURST_WF = 'superleader_burst.yml'
GH_STUDY_WFS = ('study_workers.yml', 'study_run.yml')
GH_ACTIVE = ('in_progress', 'queued', 'waiting', 'requested', 'pending')
BURST_TITLE = re.compile(r'(\d+)\s*x\s*(\d+)\s*\(([^()]+)\)')    # its run-name: 'SuperLeader Burst <runners> x <agents> (<model>)'
BURST_RUNNER_JOB = re.compile(r'^runner\d+$')                       # the burst's agent jobs (gate and chain are no runners of agents)
GH_NO_CAP = ("a public repo on GitHub Free: its standard runners' minutes are free and have no cap (the admin 12-07); these are "
             "the minutes used, shown as they are")


def gh_fleet_get(path, deadline, token=None, opener=None):
    """GH-FLEET: one GET of the GitHub API for the new org, as JSON. The token is read from its file by path and sent only in
    the Authorization header (an HTTP error's text names the status, never the header). opener: a test's stand-in."""
    import urllib.request
    if token is None:
        with open(GH_FLEET_TOKEN, encoding='utf-8') as f:
            token = f.read().strip()
    left = deadline - time.time()
    if left <= 0.2:
        raise TimeoutError('no time left of the %d s GitHub read' % GH_FLEET_S)
    req = urllib.request.Request(GH_API + path, headers={
        'Authorization': 'Bearer ' + token, 'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'b4l-live-feed'})
    with (opener or urllib.request.urlopen)(req, timeout=left) as r:      # noqa: S310 (api.github.com, https)
        return json.loads(r.read().decode('utf-8'))


def _gh_run(r):
    return {k: r.get(k) for k in ('id', 'name', 'display_title', 'path', 'status', 'conclusion', 'event', 'created_at',
                                  'run_started_at', 'updated_at', 'run_attempt')}


def _gh_job(j):
    return {k: j.get(k) for k in ('name', 'status', 'conclusion', 'started_at', 'completed_at')}


def _gh_par(calls, deadline, get):
    """{key: answer or the Exception} of get(path, deadline) for each (key, path), side by side, all ending by deadline
    (measured 12-07 17:50Z: one runs page of 100 takes ~3 s, a jobs or contents read ~0.5-1.4 s - in a row they passed 10 s)"""
    import threading
    res = {}

    def go(k, p):
        try:
            res[k] = get(p, deadline)
        except Exception as e:                                # noqa: BLE001 (each answer is judged by its reader)
            res[k] = e
    ths = [threading.Thread(target=go, args=(k, p), daemon=True) for k, p in calls]
    for t in ths:
        t.start()
    for t in ths:
        t.join(max(0.0, deadline - time.time()))
    for k, _ in calls:
        res.setdefault(k, TimeoutError('no answer in the %d s GitHub read' % GH_FLEET_S))
    return dict(res)


def gh_fleet_fetch(prev=None, now=None, get=None, budget=GH_FLEET_S):
    """GH-FLEET: one call set -> {at, runs, total_24h, jobs: {run id: [job]}, chain, chain_at, burst_on, partial?}, in two
    steps of reads side by side: (1) the runs of the last 24 h - two pages of every workflow, and each of the burst's and
    the studies' workflows on its own (a busy test workflow can never push them off the list) - with the burst's chain and
    gate when due; (2) the jobs of each run in progress and of up to GH_FLEET_JOB_READS finished runs not read yet (burst and
    studies first). prev: the last good copy (its finished runs' jobs are kept; its chain while younger than GH_FLEET_CHAIN_S).
    get: a test's stand-in for gh_fleet_get(path, deadline). The first runs page must answer (else this raises); any other
    read that fails keeps what prev had for a finished run, drops a running run's old jobs (a stale 'in progress' is no
    runner now) and is named in 'partial'."""
    import base64
    now = time.time() if now is None else now
    prev = prev if isinstance(prev, dict) else {}
    get = get or gh_fleet_get
    deadline = time.time() + budget
    since = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - GH_FLEET_HOURS * 3600))
    q = 'per_page=100&created=%%3E%%3D%s' % since
    calls = [('all1', '/repos/%s/actions/runs?%s&page=1' % (GH_FLEET_REPO, q)),
             ('all2', '/repos/%s/actions/runs?%s&page=2' % (GH_FLEET_REPO, q))]
    calls += [('wf:' + wf, '/repos/%s/actions/workflows/%s/runs?%s' % (GH_FLEET_REPO, wf, q)) for wf in (GH_BURST_WF,) + GH_STUDY_WFS]
    chain, chain_at, burst_on = prev.get('chain') or [], prev.get('chain_at'), prev.get('burst_on')
    due = not chain_at or now - (_epoch_of(chain_at) or 0) >= GH_FLEET_CHAIN_S
    if due:
        calls += [('chain', '/repos/%s/contents/burst/model_chain.json' % GH_FLEET_REPO),
                  ('on', '/repos/%s/contents/burst/BURST_ON' % GH_FLEET_REPO)]
    got = _gh_par(calls, deadline, get)
    if isinstance(got['all1'], Exception):
        raise got['all1']
    partial, runs, total = [], {}, got['all1'].get('total_count')
    for k, _ in calls:
        d = got.get(k)
        if k in ('chain', 'on'):
            continue
        if isinstance(d, Exception):
            if k != 'all2' or int(total or 0) > 100:
                partial.append('the runs (%s): %s' % (k, str(d)[:80] or d.__class__.__name__))
            continue
        for r in (d or {}).get('workflow_runs') or []:
            if isinstance(r, dict) and r.get('id') is not None:
                runs[str(r['id'])] = _gh_run(r)
    runs = sorted(runs.values(), key=lambda r: str(r.get('created_at') or ''), reverse=True)
    if due:
        try:
            if isinstance(got['chain'], Exception):
                raise got['chain']
            if isinstance(got['on'], Exception):
                raise got['on']
            chain = [str(x) for x in (json.loads(base64.b64decode(got['chain'].get('content') or '').decode('utf-8'))
                                      .get('chain') or [])]
            burst_on, chain_at = base64.b64decode(got['on'].get('content') or '').decode('utf-8').strip(), _iso(now)
        except Exception as e:                                # noqa: BLE001 (the last chain read stands, with its own time)
            partial.append('the burst chain: %s' % (str(e)[:80] or e.__class__.__name__))
    old = prev.get('jobs') if isinstance(prev.get('jobs'), dict) else {}
    active = [r for r in runs if r.get('status') in GH_ACTIVE]
    act_ids = {str(r['id']) for r in active}
    prev_active = {str(r['id']) for r in (prev.get('runs') or []) if isinstance(r, dict) and r.get('status') in GH_ACTIVE}
    # finding 15: a run that was in progress in prev and is finished now must be refetched - its kept jobs are stale
    jobs = {k: v for k, v in old.items() if k in {str(r['id']) for r in runs} and k not in act_ids and k not in prev_active}
    rank = lambda r: 0 if _gh_kind(os.path.basename(str(r.get('path') or ''))) in ('burst', 'study') else 1   # noqa: E731
    done = sorted([r for r in runs if str(r['id']) not in act_ids and str(r['id']) not in jobs], key=rank)
    todo = active + done[:GH_FLEET_JOB_READS]
    got = _gh_par([(str(r['id']), '/repos/%s/actions/runs/%s/jobs?per_page=50' % (GH_FLEET_REPO, r['id'])) for r in todo],
                  deadline, get)
    for r in todo:
        d = got.get(str(r['id']))
        if isinstance(d, Exception) or not isinstance(d, dict):
            partial.append('the jobs of run %s: %s' % (r['id'], str(d)[:80] or d.__class__.__name__))
            continue
        jobs[str(r['id'])] = [_gh_job(j) for j in d.get('jobs') or [] if isinstance(j, dict)]
    out = {'at': _iso(now), 'runs': runs, 'total_24h': total if total is not None else len(runs), 'jobs': jobs,
           'chain': chain, 'chain_at': chain_at, 'burst_on': burst_on}
    if partial:
        out['partial'] = partial[:LIST_MAX]
    return out


def gh_fleet_read(path=GH_FLEET_CACHE, fetch=None, clock=time.time, every_s=GH_FLEET_EVERY_S):
    """GH-FLEET: the round's copy of the new org's records - the cache while it is younger than every_s, else one call set
    (gh_fleet_fetch, its own GH_FLEET_S) written to the cache. A failed set serves the last good copy with 'error' and
    'stale_s' (never an empty fleet that reads as none running). Records the read 'gh_fleet' for the section marks."""
    now = clock()
    try:
        with open(path, encoding='utf-8') as f:
            last = json.load(f)
    except (OSError, ValueError):
        last = None
    last = last if isinstance(last, dict) else None
    last_at = _epoch_of((last or {}).get('at'))
    if last is not None and last_at is not None and 0 <= now - last_at < every_s:
        _read('gh_fleet', True, last_at)
        return last
    try:
        doc = within(lambda: (fetch or gh_fleet_fetch)(last, now), GH_FLEET_S + 1)
    except Exception as e:                                    # noqa: BLE001 (the last good copy stays, marked)
        why = 'GitHub (%s) not read: %s' % (GH_FLEET_REPO, str(e)[:100] or e.__class__.__name__)
        _read('gh_fleet', False, last_at, why)
        if last is not None:
            return dict(last, error=why, stale_s=int(now - last_at) if last_at is not None else None)
        return {'error': why, 'runs': [], 'jobs': {}, 'chain': []}
    try:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(doc, f)
        _safe_replace(tmp, path)
    except OSError as e:
        print('gh fleet: the cache was not written (%s)' % str(e)[:80], flush=True)
    _read('gh_fleet', True, now)
    return doc


def _quiet(fn):
    """fn() whose failure is its own record's business (a background read of the round): never raised"""
    try:
        return fn()
    except Exception:                                    # noqa: BLE001
        return None


def gh_fleet_now():
    """gh_fleet_read once a live round (the world's thread and the round share one call set). Only the feed job (JOB_RUN)
    calls GitHub and writes the cache: a test or a tool that calls main() reads the cache file as it is (no call, no write;
    an error when there is none)"""
    if not JOB_RUN:
        return gh_fleet_cached(GH_FLEET_CACHE) or {'runs': None, 'error': 'not read: only the feed job reads GitHub'}
    return round_once('gh_fleet', gh_fleet_read)


def gh_fleet_cached(path=GH_FLEET_CACHE):
    """the last call set the cache holds, with no GitHub call (None when there is none yet)"""
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else None
    except (OSError, ValueError):
        return None


def _gh_mins(a, b, lo, hi):
    """minutes of [a, b] inside [lo, hi] (epochs); 0 when either end is unknown or they do not meet"""
    if a is None or b is None:
        return 0.0
    return max(0.0, min(b, hi) - max(a, lo)) / 60.0


def _gh_kind(wf):
    return 'burst' if wf == GH_BURST_WF else 'study' if wf in GH_STUDY_WFS else 'tests' if 'test' in wf else 'other'


def gh_fleet_block(raw, now=None):
    """GH-FLEET: the page's view of the new org (pure). running: each run in progress with its kind, its runners x agents
    and model input (a burst run's own inputs, read from its run name) and its jobs; last_24h: the runs per workflow and
    conclusion, and the runner minutes of the jobs read (one job = one runner; minutes inside the last 24 h, never billed:
    minutes_cap None, GH_NO_CAP); study_runs_24h: the engine's study runs (study_workers, study_run); burst: its gate
    (burst/BURST_ON), its model chain and the runner jobs and agents it runs now."""
    now = time.time() if now is None else now
    raw = raw if isinstance(raw, dict) else {}
    lo, jobs = now - GH_FLEET_HOURS * 3600, raw.get('jobs') or {}
    chain = [str(x) for x in raw.get('chain') or []]
    running, by_wf, mins, read_runs = [], {}, 0.0, 0
    for r in raw.get('runs') or []:
        if not isinstance(r, dict):
            continue
        wf = os.path.basename(str(r.get('path') or '')) or str(r.get('name') or '')
        kind, active = _gh_kind(wf), r.get('status') in GH_ACTIVE
        w = by_wf.setdefault(wf, {'workflow': wf, 'name': r.get('name'), 'kind': kind, 'runs': 0, 'running': 0, 'success': 0,
                                  'failure': 0, 'cancelled': 0, 'other': 0, 'runner_minutes': 0.0})
        w['runs'] += 1
        if active:
            w['running'] += 1
        elif r.get('conclusion') in ('success', 'failure', 'cancelled'):
            w[r['conclusion']] += 1
        else:
            w['other'] += 1
        js = jobs.get(str(r.get('id')))
        if js is not None:
            read_runs += 1
            m = sum(_gh_mins(_epoch_of(j.get('started_at')),
                             _epoch_of(j.get('completed_at')) or (now if j.get('status') == 'in_progress' else None), lo, now)
                    for j in js if isinstance(j, dict))
            w['runner_minutes'] += m
            mins += m
        if not active:
            continue
        t = BURST_TITLE.search(str(r.get('display_title') or '')) if kind == 'burst' else None
        live = [j for j in js or [] if isinstance(j, dict) and j.get('status') in GH_ACTIVE]
        running.append({'run': r.get('id'), 'workflow': wf, 'kind': kind, 'title': r.get('display_title') or r.get('name'),
                        'status': r.get('status'), 'started': r.get('run_started_at') or r.get('created_at'),
                        'runners': int(t.group(1)) if t else None, 'agents_per_runner': int(t.group(2)) if t else None,
                        'model_input': t.group(3).strip() if t else None, 'jobs_read': js is not None,
                        'jobs_running': sum(1 for j in live if j.get('status') == 'in_progress'),
                        'jobs_queued': sum(1 for j in live if j.get('status') != 'in_progress'),
                        'jobs': [{'job': j.get('name'), 'status': j.get('status'), 'started': j.get('started_at')} for j in live]})
    for w in by_wf.values():
        w['runner_minutes'] = round(w['runner_minutes'], 1)
    bursts = [x for x in running if x['kind'] == 'burst']
    b_jobs = [(x, j) for x in bursts for j in x['jobs'] if j['status'] == 'in_progress' and BURST_RUNNER_JOB.match(str(j['job'] or ''))]
    study = [w for w in by_wf.values() if w['kind'] == 'study']
    n_runs = len([r for r in raw.get('runs') or [] if isinstance(r, dict)])
    on = raw.get('burst_on')
    out = {'repo': GH_FLEET_REPO, 'org': GH_FLEET_REPO.split('/')[0], 'since': GH_FLEET_SINCE, 'plan': 'GitHub Free, public repo',
           'minutes_cap': None, 'minutes_cap_why': GH_NO_CAP,
           'old_accounts': 'the two old GitHub accounts stay suspended (since 11-14); the feed reads nothing from them',
           'at': raw.get('at'), 'running': running,
           'now': {'runs': len(running), 'jobs': sum(x['jobs_running'] for x in running), 'burst_jobs': len(b_jobs),
                   'burst_agents': sum(int(x.get('agents_per_runner') or 0) for x, _ in b_jobs),
                   'study_jobs': sum(x['jobs_running'] for x in running if x['kind'] == 'study')},
           'last_24h': {'runs': raw.get('total_24h') if raw.get('total_24h') is not None else n_runs, 'listed': n_runs,
                        'by_workflow': sorted(by_wf.values(), key=lambda w: (-w['runs'], w['workflow'])),
                        'runner_minutes': round(mins, 1),
                        'runner_minutes_from': "the jobs of %d of %d runs (a finished run's jobs are read once)" % (read_runs, n_runs)},
           'study_runs_24h': {k: sum(w[k] for w in study) for k in ('runs', 'running', 'success', 'failure', 'cancelled', 'other')},
           'burst': {'on': (str(on).strip() == '1') if on is not None else None, 'chain': chain, 'chain_at': raw.get('chain_at'),
                     'first': chain[0] if chain else None, 'runs_now': len(bursts), 'jobs_now': len(b_jobs),
                     'agents_now': sum(int(x.get('agents_per_runner') or 0) for x, _ in b_jobs),
                     'chain_why': 'each burst agent walks burst/model_chain.json in order (free models only): the first '
                                  'while its keys answer, the next on a refusal'},
           'source': 'gh api repos/%s/actions/runs (24 h) and runs/<id>/jobs; burst/BURST_ON and burst/model_chain.json' % GH_FLEET_REPO}
    out['study_runs_24h']['runner_minutes'] = round(sum(w['runner_minutes'] for w in study), 1)
    if raw.get('error'):
        out['error'] = raw['error']
        if raw.get('stale_s') is not None:
            out['stale_s'] = raw['stale_s']
    if raw.get('partial'):
        out['partial'] = raw['partial']
    return out


def world_runners(now=None, block=None):
    """GH-FLEET: the burst's runners as agents of the world, kind 'runner': ONE entry per runner job in progress of a burst
    run, carrying that run's agents per runner (its own input) - no seat is invented, the agents are counted on the entry.
    Model: the first of the burst's model chain, its provider the chain entry's door (each agent starts there). Outside a
    live round (a test, a detached build) no GitHub is read: [] unless the block is given."""
    if block is None:
        if _ROUND is None:
            return []
        block = gh_fleet_block(gh_fleet_now(), now)
    chain = ((block or {}).get('burst') or {}).get('chain') or []
    prov, _, mid = (chain[0] if chain else '').partition('/')
    out = []
    for x in (block or {}).get('running') or []:
        if x.get('kind') != 'burst':
            continue
        for j in x.get('jobs') or []:
            if j.get('status') != 'in_progress' or not BURST_RUNNER_JOB.match(str(j.get('job') or '')):
                continue
            n = x.get('agents_per_runner')
            row = 'SuperLeader burst run %s: %s agents on this runner' % (x.get('run'), n if n is not None else 'its')
            out.append({'name': 'gh %s (run %s)' % (j.get('job'), x.get('run')), 'kind': 'runner', 'machine': 'github',
                        'harness': 'github actions', 'role': 'runner', 'state': 'working', 'retired': False,
                        'model': mid or (x.get('model_input') or ''), 'provider': prov if mid else '',
                        'model_from': ('burst/model_chain.json: the first of %d (an agent takes the next on a refusal)' % len(chain)
                                       if mid else "the run's model input"),
                        'agents': n, 'run': x.get('run'), 'job': j.get('job'), 'workflow': x.get('workflow'),
                        'row': row, 'row_title': row, 'row_since': j.get('started'), 'since': j.get('started'), 'done_24h': None,
                        'source': 'gh api repos/%s/actions/runs/%s/jobs' % (GH_FLEET_REPO, x.get('run'))})
    return out


def chain_block(read=None):
    """THE GAIN CHAIN (tools/gain_chain_read.py chain()): hall, pending, fresh, ship, version, each with its ok/BRK state,
    its counts and its why, and the first break. `read` is a test's stand-in for gain_chain_read.chain."""
    if read is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import gain_chain_read as GC
        read = GC.chain
    c = read() or {}
    stages = [dict(s, state='ok' if s.get('ok') else 'BRK') for s in c.get('stages') or [] if isinstance(s, dict)]
    return {'at': c.get('generated'), 'stages': stages, 'first_break': c.get('first_break'),
            'first_break_why': c.get('first_break_why'), 'source': 'tools/gain_chain_read.py'}   # preserve None (AUDIT-FIX t_261204213604e1c97a #11)


def _v_date(state):
    """'GO, sent to the bot 00:20Z 11-13 (store ...' -> '11-13 00:20Z'; a bare '11-13' when no time; None when neither.
    The 'LIVE hh:mm[:ss]Z mm-dd' time wins over the send time (V69: sent 09:2xZ, LIVE 17:05:20Z), and seconds are never
    read as hh:mm (V71 'LIVE 18:11:20Z 11-15' gave 11:20Z before 11-19)"""
    s = str(state or '')
    m = (re.search(r'\bLIVE (\d\d:[\dx]{2})(?::\d\d)?Z (\d\d-\d\d)\b', s)
         or re.search(r'(?<![\d:])(\d\d:\d\d)(?::\d\d)?Z (\d\d-\d\d)\b', s))
    if m:
        return '%s %sZ' % (m.group(2), m.group(1))
    m = re.search(r'\b(1[0-2]|0\d)-([0-3]\d)\b', s)
    return m.group(0) if m else None


def ships_block(versions_path=None, log_lines=None, n=SHIPS_N, mtime=os.path.getmtime):
    """THE NEWEST SHIPS from the laptop only: the last V rows of master_builds/VERSIONS.md (number, coin, change, gain,
    date) and the newest ships of studies/out/ship_log.jsonl (one ship id once). Never GitHub. `at` is the newer of the
    two sources' own times (the newest ship's ts, the VERSIONS.md write)."""
    vp = versions_path or VERSIONS_MD
    rows = [r for r in versions_rows(vp) if re.match(r'^V\d+$', r.get('id') or '')]
    rows.sort(key=lambda r: int(r['id'][1:]))
    vers = [{'v': int(r['id'][1:]), 'coin': r['coin'], 'change': r['what'][:200], 'gain': r['gain'],
             'date': _v_date(r['state'])} for r in rows[-n:][::-1]]
    if log_lines is None:
        try:
            log_lines = open(SHIP_LOG, encoding='utf-8').read().splitlines()
        except OSError:
            log_lines = []
    seen, log, vts = set(), [], {}
    for ln in log_lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if not isinstance(r, dict) or r.get('ship') in seen:
            continue
        seen.add(r.get('ship'))
        log.append({'ship': r.get('ship'), 'ts': r.get('ts'), 'go': str(r.get('go') or '')[:200]})
        mv = re.match(r'V(\d+) ', str(r.get('go') or ''))
        mt = re.match(r'\d{4}-(\d\d-\d\d)T(\d\d:[\dx]{2})', str(r.get('ts') or ''))
        if mv and mt:                                    # the ship log is the primary record of a V's ship time
            vts[int(mv.group(1))] = '%s %sZ' % mt.groups()
    for v in vers:
        v['date'] = vts.get(v['v'], v['date'])
    log.sort(key=lambda s: str(s.get('ts') or ''), reverse=True)
    times = []
    try:
        times.append(_iso(mtime(vp)))
    except OSError:
        pass
    if log and _epoch_of(log[0].get('ts')) is not None:
        times.append(_iso(_epoch_of(log[0]['ts'])))     # '2026-11-13T20:41Z' in the mtime's own form
    return {'at': max(times) if times else None, 'versions': vers, 'log': log[:n],
            'sources': {'versions': 'master_builds/VERSIONS.md (the last V rows)',
                        'log': 'studies/out/ship_log.jsonl (one ship id once)'}}


# LIVE-INPUTS (engine 11-15, the admin: every tab of the live page shows old or incorrect info): a section's mark is the age
# of its INPUTS, never the build's own time. Every top-level section carries `inputs_at` (the newest time of its inputs)
# and `alive` (every input within its cadence); the whole record per section, input by input, is data['sections'].
# Three kinds of input:
#   job    a file a periodic job writes: its time is its mtime, dead past the job's cadence (10 min unless named)
#   event  a file written only when its event happens (a ship, a study note): its time is its mtime, and it is live
#          while it can be read - the newest ship stays the newest ship until the next one
#   read   a store or a service read in this round (a seat's session db, a log, the hub, git log, ssh): its time is the
#          read's (or the newest record it read), and it is dead when the read failed
# and `gh`: a part that exists only on the OLD accounts' GitHub runners, dead while they are off (gh_down.gh_off, since
# 11-14). The new org's runners (since 12-06) are the section gh_fleet, a 'read' of this round (gh_fleet_read).
READS = {}          # {name: {'ok', 'at', 'why'}}: this round's reads (main clears it)
ERRORS = {}         # {section: why}: a section whose build failed this round (its last good value stays, marked dead)
CAD = 600           # the default cadence: 10 min
# CARRY-READS (engine 11-24 02:1xZ, polled every 5 s for 3 min): the round's first flushes mark every section whose read
# comes in a later stage 'not read this round', so fleet_moves, gain_hours, hunts_running and running read DEAD on the
# public page for ~10 s of every 2-min round (21:12:52 and 21:15:02 local), and vitals live_stale went RED on a reading
# that landed in that gap. A read not done yet this round now carries the last round's good read of the same input while
# it is at most CARRY_S old: the page lags one round instead of flashing dead, and a read that failed, or one older than
# CARRY_S, is still dead.
PREV_READS = {}     # {input name: epoch of its last good read}, from the last page's sections (main fills it)
PREV_PAGE_AT = 0    # epoch of the last page's own 'written': a good read is carried on the page's age, not its data's
CARRY_S = CAD


def prev_reads(page):
    """{input name: epoch} of every 'read' input the page's sections last marked ok (pure)"""
    out = {}
    for sec in ((page or {}).get('sections') or {}).values():
        for i in (sec or {}).get('inputs') or [] if isinstance(sec, dict) else []:
            if isinstance(i, dict) and i.get('kind') == 'read' and i.get('ok') and not i.get('carried'):
                t = _epoch_of(i.get('at'))
                if t:
                    out[i.get('name')] = max(out.get(i.get('name'), 0), t)
    return out


def _rsi_gh_off():
    """RSI-TRUE-INPUTS: the old accounts' GitHub is off (gh_down.gh_off), so the RSI section is judged on the laptop loop's
    own inputs (the orchestrator files of the runner era stay retired; the new org's study runs are counted in
    rsi.improves_now, never as these files)"""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import gh_down
        return bool(gh_down.gh_off())
    except Exception:                                    # noqa: BLE001 - no switch readable: the old accounts are off since 11-14, so the laptop loop's own inputs stand (finding 11)
        return True


def _read(name, ok, at=None, why=''):
    """record one read of this round: ok, its time (the newest record it read, else now) and why it failed"""
    READS[name] = {'ok': bool(ok), 'at': at if at is not None else time.time(),
                   'why': '' if ok else (str(why) or 'not readable')}


def _job(name, path, cadence_s=CAD, why='', writers=(), quiet_if=None):
    """writers: the jobs.json jobs that write this input (LIVE-PAUSED: all of them paused on purpose -> the section is
    PAUSED, not dead); quiet_if: a QUIET check - while it holds, a silent input has no work, it is not dead"""
    d = {'kind': 'job', 'name': name, 'path': path, 'cadence_s': cadence_s, 'cadence_why': why}
    if writers:
        d['writers'] = list(writers)
    if quiet_if:
        d['quiet_if'] = quiet_if
    return d


OFF_ON_PURPOSE = re.compile(r'^(PAUSED|OFF)\b|\bOFF:')


def paused_writers(path=None):
    """{job: why} for every job disabled ON PURPOSE (why_paused, or a why that starts 'PAUSED' or 'OFF', or says 'OFF:' as
    the 11-30 JOB-AUDIT lines do); {} when unreadable.
    OFF-IS-PAUSED (engine 12-04, row t_261204032301601a29): the audit turned loop_v2_stage2 and text_layer_land OFF with a
    written reason ('JOB-AUDIT ... OFF: duplicates the tick'), and the sections they feed (world, tests_running, rsi) read
    dead for 13.7-74.9 h because only a why starting 'PAUSED' counted. A job switched off with its reason written is off on
    purpose; a disabled job with no such word still reads dead."""
    path = path or os.path.join(os.path.expanduser('~'), 'B4L', 'jobs', 'jobs.json')
    try:
        jobs = (json.load(open(path, encoding='utf-8')) or {}).get('jobs') or []
        return {str(j.get('name')): str(j.get('why_paused') or j.get('why') or '')[:120] for j in jobs
                if isinstance(j, dict) and j.get('enabled', True) is False
                and (j.get('why_paused') or OFF_ON_PURPOSE.search(str(j.get('why') or '')))}
    except (OSError, ValueError, AttributeError, TypeError):
        return {}


def _event(name, path, why=''):
    return {'kind': 'event', 'name': name, 'path': path, 'cadence_why': why}


def _rd(name, ref):
    return {'kind': 'read', 'name': name, 'ref': ref}


def _gh(name):
    return {'kind': 'gh', 'name': name}


def _newest_mtime(path, mtime=os.path.getmtime):
    """the newest mtime of a path, a list of paths or a glob; None when none can be read"""
    import glob
    got = []
    for p in (path if isinstance(path, (list, tuple)) else [path]):
        for q in ([p] if not _is_glob(p) else glob.glob(p)):   # a path that EXISTS is read whole, never globbed
            try:
                got.append(mtime(q))
            except OSError:
                pass
    return max(got) if got else None


def _is_glob(p):
    """is this ONE path a wildcard? A LIST is always named files: str(['a', 'b']) starts with '[', so testing the repr
    made every list path a pattern. A literal path that EXISTS is named even when its folder holds '[' or '?' - the
    character is part of the name, not a wildcard."""
    if not isinstance(p, str):
        return False
    bi = p.find('[')
    ci = bi + 1
    if ci < len(p) and p[ci] == '!':
        ci += 1                      # negation ([!...]): the ']' after '!' is still a literal first member, not the close (PHONE-REVIEW t_261207233547702492)
    if ci < len(p) and p[ci] == ']':
        ci += 1                      # a ']' first in the class is a literal member, not the close (finding 23)
    has_magic = any(c in p for c in '*?') or (bi >= 0 and ']' in p[ci:])   # an unclosed '[' is literal, not magic
    return has_magic and not os.path.exists(p)


# JOB-GRACE (engine_helper 11-30, row t_2611300653104d8e6f, PROBLEM live_stale 12 failures in 7 d): a job input is alive
# for its cadence PLUS this much. The writer runs every cadence, so at exactly cadence + a few seconds the file is not yet
# rewritten: flow and gain_hours read dead at "21 min (its cadence 20 min)" and one runner stall of agent_calls_write
# (written every 2 min, read dead at 11 min of a 10 min cadence, 11-30 02:07Z) turned six one-input sections RED at once.
# A grace of one minute clears the jitter; a writer that is really stopped is still dead 60 s later, and the 20 and 10 min
# cadences keep their meaning. Events, reads and the QUIET / paused excuses are unchanged.
JOB_GRACE_S = 60


def input_fresh_now(spec, now, mtime=None):
    """DEAD-LINKS-AGREE (forge 11-27, row t_26112702034944c796, the review of a6ad4312): is this input, judged by ITS OWN
    cadence against the clock now, inside it? ONE predicate, called by both readers of the map's dead_links list - this
    page (section_marks) and the fleet's meter (vitals.recheck_dead) - so the two can never answer differently about one
    link again. True only for a timed input (kind == 'job') with a path, a cadence_s and a readable newest mtime INSIDE
    the cadence: a list of paths and a glob are read by their newest existing entry (_newest_mtime), a file with no
    mtime (missing, unreadable) is not fresh, and a mtime in the FUTURE is not fresh either - that is a clock ahead, not
    data (clamping it to 0 would turn a broken clock into a live feed).

    AN EVENT IS ALIVE WHEN IT HAPPENED (this row, 11-29): an event has no cadence by definition (_event: 'written when
    a gate child runs'), so 'older than cadence' is not a fault it can have, and requiring kind == 'job' answered False
    for every event - the map's dead list then held the gate log RED for a whole 6-hour cycle however recently the child
    wrote it (measured 11-29 18:07Z: gpu_coin_loop_gate.log RED, written 5 min before the read; the page's own _resolve
    already read it ok). A NAMED event file that is missing stays not-fresh (a renamed VERSIONS.md is not a live feed),
    and a glob event with no file has not happened here - the same rule _resolve applies."""
    if not isinstance(spec, dict) or not spec.get('path'):
        return False
    if spec.get('kind') == 'event':
        at = _newest_mtime(spec['path'], mtime or os.path.getmtime)
        if at is None:
            return any(_is_glob(p) for p in (spec['path'] if isinstance(spec['path'], (list, tuple)) else [spec['path']]))
        return 0 <= now - at          # it happened: alive, whatever the map's 'older than cadence' said
    if spec.get('kind') != 'job' or not spec.get('cadence_s'):
        return False
    at = _newest_mtime(spec['path'], mtime or os.path.getmtime)
    if at is not None and 0 <= now - at <= float(spec['cadence_s']) + JOB_GRACE_S:
        return True
    # QUIET-BY-DESIGN (engine 11-27, row t_26112704012272d031): an input whose writer writes only when it has work is quiet,
    # not dead, while no work waits for it - gpu_coin_loop_rsi.log read dead every night: 3,979 arms queued, all of them
    # layer arms the admin's LAYERS_OFF holds, so 0 waited for the card and no stage-2 turn had anything to log. The
    # moment one arm waits, a silent log is dead again. A clock ahead (a future mtime) is never excused.
    q = QUIET.get(spec.get('quiet_if'))
    return bool(q and (at is None or at <= now) and q())


def stage2_waiting():
    """arms waiting for the GPU card's stage 2 (vitals.funnel_queue over loop v2's state: layer arms held by LAYERS_OFF do
    not wait); None when unreadable"""
    try:
        import vitals as _V                                   # lazy: vitals imports this module the same way
        home = os.path.join(os.path.expanduser('~'), 'engine_loop', 'loop2')
        st = json.load(open(os.path.join(home, 'state.json'), encoding='utf-8'))
        return _V.funnel_queue(st.get('arm_queue') or {}, os.path.exists(os.path.join(home, 'LAYERS_OFF.json')))
    except Exception:                                          # noqa: BLE001 - unreadable: never excuses a silent input
        return None


QUIET = {'stage2_empty': lambda: stage2_waiting() == 0}


def _resolve(spec, now, reads, mtime, off):
    """one input -> {name, kind, at, ok, why?, cadence_min?}"""
    k, at, ok, why = spec['kind'], None, False, ''
    if k in ('job', 'event'):
        at = _newest_mtime(spec['path'], mtime)
        _paths = spec['path'] if isinstance(spec['path'], (list, tuple)) else [spec['path']]
        if at is None and k == 'event' and any(_is_glob(p) for p in _paths):
            # EVENT-NOT-YET (engine 11-16): an event pattern with no file has not happened here; it has no cadence, so it
            # cannot be late. A NAMED event file that is missing still reads 'not readable' (forge's review M3: a renamed
            # VERSIONS.md would have silenced its mark)
            ok = True
        elif at is None:
            why = 'not readable'
        elif k == 'event':
            ok = True
        else:
            ok = now - at <= spec['cadence_s'] + JOB_GRACE_S
            why = '' if ok else 'not written in %s (its cadence %s)' % (_dur(now - at), _dur(spec['cadence_s']))
            q = QUIET.get(spec.get('quiet_if'))
            if not ok and at <= now and q and q():
                # QUIET-BY-DESIGN (engine 11-27): the section marks give the same excuse input_fresh_now gives - its writer
                # has no work waiting (11-27: the rsi section read dead while 0 stage-2 arms waited); said, never hidden
                ok, why, spec = True, '', dict(spec, quiet=True)
    elif k == 'read':
        r = reads.get(spec['ref'])
        prev = PREV_READS.get(spec['name'])
        if r is None and prev and (now - prev <= CARRY_S or now - PREV_PAGE_AT <= CARRY_S):
            # CARRY-READS: a later stage reads it; the last good read stands while the last PAGE is fresh (a read's `at` is
            # its data's time - the newest commit, the file's mtime - so it can be days old and still be a good read)
            at, ok, spec = prev, True, dict(spec, carried=True)
        elif r is None:
            why = 'not read this round'
        else:
            at, ok, why = r.get('at'), bool(r.get('ok')), r.get('why') or ''
    elif k == 'gh':
        why = ('GitHub is off since %s for the two old accounts (gh_down.gh_off): their runner rooms are retired; the new '
               "org's runners are the gh_fleet section" % GH_OFF_SINCE) if off else ''
        ok = not off
        at = time.time() if ok else None
    out = {'name': spec['name'], 'kind': k, 'at': _iso(at) if at else None, 'ok': ok}
    if spec.get('carried'):
        out['carried'] = True                            # CARRY-READS: the last round's read, not this round's
    if spec.get('quiet'):
        out['quiet'] = 'no work waiting for its writer'  # QUIET-BY-DESIGN: alive because idle, and it says so
    if k == 'job':
        out['cadence_min'] = round(spec['cadence_s'] / 60.0, 1)
    if spec.get('cadence_why'):
        out['cadence_why'] = spec['cadence_why']
    if not ok:
        out['why'] = why or 'not readable'
    return out, at


def _dur(s):
    s = float(s)
    return '%.0f min' % (s / 60) if s < 5400 else '%.1f h' % (s / 3600)


def section_inputs():
    """{section: [input]} for every top-level section the feed writes. A section with no entry here is marked dead
    ('no inputs named'), so a new section cannot reach the page unmarked."""
    E = ENG_HOME
    reg, ctl, tab = _rd('hub registry', 'registry'), _job('agent_ctl list (cached)', W_CACHE, 900,
                                                          'refreshed detached once 10 min old; the call itself takes ~11 s'), \
        _job('agent_table.json', AGENT_TABLE, 2 * CAD,
             'the agent_table job runs every 10 min; allow one missed write')
    # LIVE-DEAD-SECTIONS (engine_helper 11-23, row t_26112318454859f3d4): the hall is written only when a hunt turn lands rows, and the card
    # serves stage 2 most of its busy time (76 %, 11-23), so a 60-min clock on the hall read 1.8 h as dead while the loop ran
    # (rsi, chain, gpu_loop). The loop's state is written on every card turn, RSI or hunt (gpu_coin_loop.rsi_turn): the clock.
    gpu_why = 'written on every card turn, RSI or hunt: an RSI card turn at least every 90 min (RSI_TURN_S 2700 + a 30-min hunt box)'
    gpu_state = _job('gpu_coin_loop_state.json', W_GPU, 90 * 60, gpu_why, writers=('forge_gpu_coin_loop', 'loop_v2_stage2'))
    hall = _event('gpu_coin_loop_hall.json', GPU_HALL_F, 'written when a hunt turn lands rows; the card serves stage 2 most of its time')
    vers, shiplog = _event('VERSIONS.md', VERSIONS_MD, 'written on a ship'), _event('ship_log.jsonl', SHIP_LOG, 'written on a ship')
    flow = _job('free_flow.jsonl', FREE_FLOW, 1200, 'the cc sched job runs free_flow.py every 15 min')
    router = _job('router.json', ROUTER_JSON, 7 * 3600, 'the router is rebuilt every 6 h (ROUTER_S); its build takes up to 25 min')
    census = _job('census.json', CENSUS_JSON, 7 * 3600, 'built with the router, every 6 h')
    calls = _job("agent_calls.json (site's writer)", AGENT_CALLS, CAD)
    h6 = 'gain_chain_read FILE_MAX_AGE_H: the chain writes these within a few hours'
    # EVENT-FILES (engine 11-16 13:3xZ, the admin: "make sure averything live"): the RSI block read "read failed" and the chain
    # "not live" on these three files' ages (scoreboard 11.7 h, pending arms 69 h). Each is written when its event happens -
    # a pass gets a scoreboard row, an arm waits, a ship is decided - not on a clock, so a quiet day is not a dead feed.
    # The meter's own stall rules (rsi_meter STALL_H) still say when the loop itself stands still.
    sb = _event('scoreboard.json', os.path.join(E, 'scoreboard.json'), 'written when a hunt passes or a row is marked')
    autoship = _event('autoship_state.json', os.path.join(E, 'autoship_state.json'), 'written when a ship is decided')
    pending = _event('research_arms_pending.json', os.path.join(E, 'research_arms_pending.json'),
                     'written when a study arm waits for a hunt round')
    # G2 LIVE (11-16, row t_261116101449a0299a): the G2 section's BASE is the runner-era supply, which has not moved since
    # the GitHub runners went off on 11-14 - so it is an event (readable, aged, and never "dead" for its age), not a clock.
    # The section is kept live by the repo, whose kill tests land every day: the `git` read below, which
    # fleet_goal_feed.live names as what its `at`, kill_tests_since_base and faults_since_base were read from.
    money = _event('supply/state.json (the G2 BASE: the runner era)', MONEY_SRC,
                   'the fault hunt card supply the old accounts\' GitHub runners wrote, off since 11-14: the base the live count starts '
                   'from, not a clock')
    # LIVE-TRUE (engine/live-true, 11-20): `wf` read that frozen file until wf-money-loop-retired moved its kill loop to
    # the board's rows; kept as wf's clock, it marked the whole Workflows tab 'Not live: supply/state.json (the money path):
    # not written in 135.8 h' (the live feed, 11-20 00:49Z), a file the tab no longer reads. wf's clock is now what it
    # reads: the board's laptop copy (board_snapshot.json, written every 60 s), and the job table as an event.
    board_snap = _job("board_snapshot.json (the board's laptop copy)", BOARD_SNAP, 600,
                      'the board_snapshot job writes it every 60 s; 10 min is ten missed writes')
    job_table = _event('jobs.json (the job table)', JOBS_JSON, 'written when a job is edited, never on a clock')
    git = _rd('git log', 'git')
    return {
        'fleet': [_rd('seat stores (OpenCode opencode.db, Hermes state.db)', 'seats'), reg, ctl, tab],
        'agents': [reg, ctl, tab],
        'world': [_rd('laptop (cpu, ram, card)', 'laptop'), reg, ctl, tab, gpu_state,
                  _job('phone (link guard or seat measure)', [W_LINK, W_PHONE], CAD),
                  _job('board rows done (cached)', W_DONE_CACHE, CAD, 'refreshed in the round once 2 min old'),
                  _rd('hub board: claimed and running rows (row_since)', 'board')],
        'work_tree': [_job('work_tree.json (engine work tree: goal, criteria, changes, verdicts, work in flight)',
                           WORK_TREE, 1800, 'the work_tree job writes it every 30 min')],
        'goals': [_rd('hub board: claimed and running rows', 'board'),
                  _rd('hub board: todo rows, rows done today, the LIVE-FULL row', 'board_more'),
                  _rd('hub goals (/api/v2/goals)', 'hub_goals'),
                  _event('GATES.md', GATES_MD, "written when one of engine's gates is checked")],
        # RSI-TRUE-INPUTS (engine 11-15 19:2xZ, site's age check): off GitHub the orchestrator, the box autopilot, the research
        # feed and autoship_box stopped (11-14), and the RSI loop runs as loop_v2 (loop2.log) and the GPU loop's gate on this
        # laptop. The section read dead on six retired files while its meter showed hunts 0.1 h ago; under gh_off the section is
        # judged on the inputs that run. autoship and the pending queue stay in 'chain', which reads them honestly.
        'rsi': ([hall, sb,
                 _job('gate readings (coin_hunt *.fresh.json, *.hold.json)',
                      [os.path.join(RSI_GATE_HOME, '*.fresh.json'), os.path.join(RSI_GATE_HOME, '*.hold.json')], 12 * 3600,
                      'rsi_meter STALL_H gate (12 h)',
                      # OFF-IS-PAUSED (engine 12-04): the gate children run inside the GPU loop (gpu_coin_loop ->
                      # desktop_gate brings each .fresh.json back), so a paused loop writes no gate reading
                      writers=('forge_gpu_coin_loop',)),
                 # RSI-INPUTS-HONEST (engine 11-19 05:0xZ, site's live-panels.json): the gate log is written only when a
                 # gate child runs (gates ride the card's RSI turns, gate_turns 0), shipped.json only on a ship: both are
                 # EVENTS, and judging them as hourly jobs greyed the RSI card, 'Waiting' and the flows strip for 38-82 h
                 # while the loop ran. loop_v2 ticks every ~20 min (10-min cadence read 11 min as dead). The stage-2 heart
                 # is gpu_coin_loop_rsi.log: a card turn at least every 90 min.
                 _event('gpu_coin_loop_gate.log (the GPU loop gate)', os.path.join(E, 'gpu_coin_loop_gate.log'),
                        'written when a gate child runs; gates ride the RSI card turns'),
                 _event('shipped.json', os.path.join(E, 'shipped.json'), 'written on a ship'),
                 _job('gpu_coin_loop_rsi.log (stage 2 on the card)', os.path.join(E, 'gpu_coin_loop_rsi.log'), 90 * 60,
                      'an RSI card turn at least every 90 min (RSI_TURN_S 2700 + a 30-min hunt box) while arms wait; quiet, '
                      'not dead, while none waits (QUIET-BY-DESIGN)',
                      writers=('forge_gpu_coin_loop', 'loop_v2_stage2'), quiet_if='stage2_empty'),
                 # EXPLORE-FROM-PHONES (engine 11-20): the laptop loop v2 is off (no CPU research on the laptop, the admin
                 # 11-20); the explore stage's output is the phones' answers landed as layers by the text lander
                 _job('text_layer_land.json (the phones answers landed as layers)',
                      os.path.join(E, 'text_layer_land.json'), 30 * 60, 'the text lander lands answers on every pass',
                      writers=('text_layer_land',)),
                 vers, shiplog] if _rsi_gh_off() else
                [_job('orchestrator.log', os.path.join(E, 'orchestrator.log'), CAD),
                _job('orchestrator_state.json', os.path.join(E, 'orchestrator_state.json'), CAD),
                _job('research_arms.json', os.path.join(E, 'research_arms.json'), 3 * 3600, 'rsi_meter STALL_H explore (3 h)'),
                _job('research_feed_state.json', os.path.join(E, 'research_feed_state.json'), 3 * 3600, 'rsi_meter STALL_H explore (3 h)'),
                _job('autopilot_state.json', os.path.join(E, 'autopilot_state.json'), 6 * 3600, 'rsi_meter STALL_H hunt (6 h)'),
                hall, sb, autoship, pending,
                _job('gate readings (coin_hunt *.fresh.json, *.hold.json)',
                     [os.path.join(RSI_GATE_HOME, '*.fresh.json'), os.path.join(RSI_GATE_HOME, '*.hold.json')], 12 * 3600,
                     'rsi_meter STALL_H gate (12 h)'),
                _job('autoship_box.json', os.path.join(E, 'autoship_box.json'), 36 * 3600, 'rsi_meter STALL_H implant (36 h)'),
                _job('shipped.json', os.path.join(E, 'shipped.json'), 36 * 3600, 'rsi_meter STALL_H implant (36 h)'),
                _job('loop2.log (the laptop loop v2)', RSI_LOOP2_LOG, CAD), vers, shiplog]),
        'chain': [hall, autoship, sb,
                  # SHIPLOG-LIMIT (forge 84413, measured): ships come 2-4 days apart, so a 24 h window read every quiet
                  # day as dead. MAP-RED VERSIONS.md (engine_helper 12-06): the 4-day clock was still a clock - at 101.7 h the Map filed
                  # a MAP-RED row while ship_log.jsonl held ships of the same morning (06:30Z) and autoship_step ran every 30 min.
                  # VERSIONS.md changes only when a V row ships, so it is an event, as the ships section's own input already is
                  _event('VERSIONS.md (chain)', GC_VERSIONS, 'written on a ship; no clock (the ship log is the daily proof)')],
        'ships': [vers, shiplog],
        'versions': [vers, sb],                 # LIVE-TRUE-VERSIONS: the V rows' states join the scoreboard (versions_taint)
        'fleet_goal': ([_event('GATES.md', GATES_MD, "written when one of engine's gates is checked")] if G2_RETIRED else
                       [_event('G2 batch results', os.path.join(E, 'g2_batch*_result.json'), 'written when a batch is measured'),
                        money, _rd('git log (the kill tests landed)', 'git')]),
        'gain_hours': [git, shiplog, flow, _event('project_landed.json', LANDED_STATE, 'written when project_land lands or holds')],
        'fleet_moves': [git],
        'flow': [flow],
        'agent_calls': [calls],
        'providers': [calls, reg, ctl],
        'fleet_calls': [calls, reg, ctl],       # FLEET-CALLS: the sum of the providers block, the same inputs
        'stations': [_rd('hub board: claimed and running rows', 'board'), _rd('hub board: todo rows, rows done today, the LIVE-FULL row', 'board_more')],
        'routes': [router], 'kinds': [router], 'models': [router], 'router_written': [router],
        'gpu_loop': [gpu_state, hall],
        'running_now': [_rd('this laptop: the live processes (psutil) and the GPU owner line', 'running_now')],
        'lab': [_event('studies/lab/state.json', LAB_STATE, 'tools/lab_state.py writes it on a study note or verdict')],
        'stops': [_rd("stop logs (Hermes errors.log, the seats' waker.log, agent_ctl.log)", 'stops')],
        'usage': [_job('usage.json', os.path.join(USAGE_DIR, 'usage.json'), 900,
                       'refreshed every 10 min (USAGE_S) by a detached build of up to ~80 s')],
        # SYSTEM-ON-LIVE (engine 11-26): the System section's one reading, written by the job system_map_feed every 10 min
        'graph': [_rd('the system graph (tools/system_graph.py: jobs, their runs, the data links)', 'graph')],
        'system': [_job('system_map.json (the System section)', SYSTEM_MAP, 1800,
                        'the job system_map_feed writes it every 10 min (~90 s a run); 30 min allows two missed runs')],
        # MACHINES-VIEW (12-10): the public page's machines line reads the hub document once a round (machines_block)
        'machines': [_rd('hub machines.json (engine machines_publish, every 300 s)', 'machines_doc')],
        # LIVE-TRUE (providers, 11-19): the provider cards' doors and agent_ctl's Go pace, from the usage reading and their records
        'provider_doors': [_job('usage.json', os.path.join(USAGE_DIR, 'usage.json'), 900, 'refreshed every 10 min (USAGE_S)'),
                           _event('burn_pace.jsonl (the Claude week)', BURN_PACE, 'burn_modes writes a line each 10-min run')],
        'go_pace': [_job('usage.json', os.path.join(USAGE_DIR, 'usage.json'), 900, 'refreshed every 10 min (USAGE_S)'),
                    _event('forge_go_day.json', GO_DAY, "agent_ctl seeds it at the day's first Go plan read")],
        'hunts_running': [_rd('the box: coin_hunt processes (ssh)', 'box_hunts')],
        'model_table': [census, _event("engine_helper's catalog.json", os.path.join(HELPER, 'catalog.json'),
                                       'engine_helper rewrites it when it re-rates the models'), calls],
        'model_pass': [_rd("site's model-rank.json (the door's judged answers per model)", 'model_rank')],
        'gain': [sb],
        'seat_audit': [router, _rd("the hub registry (the world's agents)", 'registry')],
        'team_mode': [_rd('the hub board (the rows done today)', 'board_more')],
        # LIVE-DEAD-SECTIONS: the provider cards and the key table count from the calls file (calls_meter); the room meter left
        'provider_limits': [calls],
        'key_table': [calls, _job('vault key names', VAULT_NAMES, 7200, 'read at most once an hour')],
        'leader': [_job('leader_deck.json', LEADER_FILE, 1500, 'rebuilt detached once 5 min old by live_helper_publish (every 900 s); leader_deck.py takes 1-2 min, so its age peaks near 17 min: cadence = job 900 + 600 slack')],
        'engine': [_rd("engine's transcript (tool call times)", 'engine')],
        'cards_now': [_job('fleet_hour.json', FH_FILE, 900, 'refreshed detached once 10 min old (FH_EVERY_S)')],
        'running': [_rd('hub board: running rows', 'running')],
        # GH-FLEET (engine 12-07): the new org's runs and jobs, read this round (or its cache, younger than one round)
        'gh_fleet': [_rd('GitHub fleet (gh api repos/%s/actions/runs and the jobs of each run)' % GH_FLEET_REPO, 'gh_fleet')],
        'wf': [_job('live_workflows box read (ssh, cached)', LW_BOX, 900, 'the box read is cached 10 min (BOX_EVERY_S)'),
               _job('live_workflows agents (cached)', LW_AG, CAD, 'cached 5 min (AG_EVERY_S)'), board_snap, job_table],
    }


META = ('schema', 'written', 'fed', 'alive', 'sections', 'left', 'budget', 'panels',   # panels: LIVE-AGES, its own ages
        'model_harness')   # MODEL-HARNESS-META (engine 12-08, FIXES 5231d6d7): a constant table of this file, no input to age; as a
#                            section it read "no inputs named" (dead on the page) and mark_sections stamped 'alive' INTO the constant
NO_STAMP = ('routes', 'kinds', 'provider_limits')      # maps keyed by name: a stamped 'alive' would read as one more name


def section_marks(data, now=None, reads=None, mtime=os.path.getmtime, off=None, specs=None, errors=None, dead_links=None,
                  paused=None, map_at=None):
    """{section: {alive, inputs_at, age_min, inputs, why?, paused?}} for every top-level section of data (META aside);
    paused: {job: why} of the jobs paused on purpose (None = read jobs.json)"""
    now = time.time() if now is None else now
    reads = READS if reads is None else reads
    errors = ERRORS if errors is None else errors
    off = _gh_is_off() if off is None else off
    specs = section_inputs() if specs is None else specs
    dead_map = {}
    if dead_links is not None:
        dead_map = {dl['source']: dl.get('reason', 'dead link') for dl in dead_links} if isinstance(dead_links, list) else dead_links
    else:
        try:
            mp = os.path.join('C:', os.sep, 'B4L', 'map.json') if os.name == 'nt' else os.path.join(os.path.expanduser('~'), 'B4L', 'map.json')
            if os.path.exists(mp):
                with open(mp, encoding='utf-8') as f:
                    md = json.load(f)
                fe = next((e for e in md.get('entries', []) if e.get('kind') == 'feeds'), None)
                if fe:
                    for dl in fe.get('dead_links', []):
                        dead_map[dl['source']] = dl.get('reason', 'dead link')
                map_at = os.path.getmtime(mp) if map_at is None else map_at
        except Exception:
            pass
    out = {}
    for sec in data:
        if sec in META:
            continue
        sp_list = specs.get(sec) or []
        got = [_resolve(sp, now, reads, mtime, off) for sp in sp_list]
        ins = [g[0] for g in got]                         # every resolved input; the dead-link pass below re-judges each (AUDIT-FIX t_261204213604e1c97a #15)
        for sp, (i, i_at) in zip(sp_list, got):           # DEAD-LINKS-WRITER: each input with ITS spec, by position
            reason = dead_map.get(i['name'])
            if reason is None or not i.get('ok'):
                continue
            # DEAD-LINKS-LIVE (engine 11-26): the map is built every 6 h; an input judged by its own cadence just now (a job)
            # is the truth for an age mark. A WRITER mark (disabled, retired, in no enabled job) holds unless the input was
            # written after the map was built (a writer runs after all); an input with no cadence (an event, a read) takes it.
            # DEAD-LINKS-AGREE (forge 11-27, t_26112702034944c796): the freshness is input_fresh_now - the SAME predicate
            # vitals.recheck_dead calls - so a list path, a missing file and a future mtime get one answer from both readers.
            if input_fresh_now(sp, now, mtime):
                # QUIET-NOT-WRITER (FREE-FIX seat B, row t_2611291857537c779e): the WRITER override's 'fresh for one cadence'
                # premise needs a file ACTUALLY inside its cadence. A link cleared only by QUIET-BY-DESIGN (stale file, no work
                # waiting) is not a writer that still runs, so the map's writer mark must not keep it dead - the same rule
                # vitals.recheck_dead now uses (DEAD-LINKS-AGREE: one map list, one answer). An EVENT has no cadence, so that
                # premise never applies to it: the old rule stands (a writer mark keeps it dead unless it was written after the
                # map) - a 40-hour-old event marked 'writer retired' is not a live feed (DEAD-LINKS-LIVE).
                cad = sp.get('cadence_s')
                quiet_cleared = cad is not None and not (i_at is not None and 0 <= now - i_at <= float(cad))
                if 'writer' not in str(reason) or quiet_cleared or (map_at is not None and i_at and i_at > map_at):
                    continue
            i['ok'] = False
            i['why'] = 'dead link: %s' % reason
        ats = [g[1] for g in got if g[1]]
        d = data.get(sec)
        err = errors.get(sec) or (d.get('error') if isinstance(d, dict) else None)
        bad = [i for i in ins if not i['ok']]
        ia = max(ats) if ats else None
        m = {'alive': bool(ins) and not bad and not err, 'inputs_at': _iso(ia) if ia else None,
             'age_min': round((now - ia) / 60.0, 1) if ia else None, 'inputs': [i for i in ins if i['ok'] or i['name'] not in dead_map]}   # a dead link is no input; any other input stays with its why (AUDIT-FIX t_261204213604e1c97a #15)
        if not m['alive']:
            whys = ([str(err)[:160]] if err else []) + ['%s: %s' % (i['name'], i['why']) for i in bad]
            m['why'] = '; '.join(whys or ['no inputs named for this section'])
            # LIVE-PAUSED (engine 11-25 05:3xZ): every stale input is written only by jobs the owner paused ON PURPOSE (the
            # admin's 11-24 RSI pause) -> the section is PAUSED, with the job's own reason, not a dead section to fix
            specs_of = {x.get('name'): x for x in specs.get(sec) or [] if isinstance(x, dict)}
            pw = paused if paused is not None else paused_writers()
            ws = [specs_of.get(i['name'], {}).get('writers') for i in bad]
            held = [bool(w and all(j in pw for j in w)) or str(i.get('why') or '').startswith('PAUSED') for i, w in zip(bad, ws)]
            if bad and not err and all(held) and any(i['ok'] for i in ins):
                # PART-PAUSED (engine 12-07, LIVE-FRESH; the admin 12-07: "your RSI is stale"): one input paused ON PURPOSE
                # marked the whole section PAUSED while every other input was live (rsi: text_layer_land off since 11-30
                # while the GPU hunts, gates and ships wrote within the hour), so the page greyed a live section. A section
                # with live inputs stays alive; each paused input is one line 'paused: <what> since <date> (<why>)'.
                m['alive'] = True
                m.pop('why', None)
                parts = []
                for i, w in zip(bad, ws):
                    reason = str((pw.get(w[0]) if w else '') or i.get('why') or 'paused on purpose')[:120]
                    parts.append({'name': i['name'], 'since': i.get('at'), 'why': reason, 'writers': list(w or []),
                                  'line': 'paused: %s since %s (%s)' % (i['name'], str(i.get('at') or '')[:10] or
                                                                        'before its records', reason)})
                    i['paused'] = True
                m['paused_inputs'] = parts
                m['paused_line'] = ' · '.join(p['line'] for p in parts)
            elif bad and not err and all(w and all(j in pw for j in w) for w in ws):
                m['paused'] = True
                m['why'] = 'PAUSED (%s off: %s) - %s' % (', '.join(sorted({j for w in ws for j in w})),
                                                       pw[ws[0][0]][:90], m['why'])
            elif bad and not err and all(str(i.get('why') or '').startswith('PAUSED') for i in bad):
                # PAUSED-READ (forge 11-26, row t_261126102633b40d3a): a READ of a hub artifact has no local writer path to
                # consult, so its own reader says PAUSED with the job's reason (model_pass: model_rank is off on purpose).
                # The section is then the owner's decision, exactly like a paused job line - the meter skips it (vitals
                # m_live_stale: 'not sec.get("paused")') instead of holding a RED nobody can fix by re-sourcing.
                m['paused'] = True
        out[sec] = m
    return out


# the page's own marks (data['alive']): each element the page draws -> the section it is drawn from (and, for the money
# line, the one input it shows). The elements whose section left the feed are dead with the reason.
ELEMENTS = (('rsi', 'rsi', None), ('chain', 'chain', None), ('ships', 'ships', None), ('fleet_goal', 'fleet_goal', None),
            ('world', 'world', None), ('gain_hours', 'gain_hours', None), ('versions', 'versions', None),
            ('money_code', 'wf', 'supply/state.json'), ('model_calls', 'agent_calls', None), ('tool_calls', 'agent_calls', None),
            ('fleet', 'fleet', None), ('tests_running', 'gpu_loop', None),
            ('code_check', 'stops', None), ('loop_cards', 'flow', None), ('goals', 'goals', None),
            # GH-FLEET (engine 12-07): the GitHub runner fleet's compute view is back - the new org Bull4LifeOS/fleet (since
            # 12-06) is the gh_fleet section; the two old accounts stay suspended and nothing reads them
            ('compute', 'gh_fleet', None))
GONE_ELEMENTS = {'climbs': "loop v2's climbs on the box: loop2 left the feed 11-15 (the box runs the bot only since 11-14)",
                 'loop_words': "the page's static line about loop v2's cards: loop v2 parked 2026-11-05"}


def live_marks(sections):
    """{element: {alive, key, source, at | why, last_at?}} from the section marks"""
    out = {}
    for name, key, only in ELEMENTS:
        s = sections.get(key)
        if s is None:
            out[name] = {'alive': False, 'key': key, 'source': key, 'why': 'section %s is not in the feed this round' % key}
            continue
        ins = [i for i in s['inputs'] if only is None or i['name'].startswith(only)]
        alive = (s['alive'] if only is None else bool(ins) and all(i['ok'] for i in ins))
        at = max([i['at'] for i in ins if i.get('at')] or [None]) if only else s.get('inputs_at')
        m = {'alive': alive, 'key': key, 'source': '; '.join(i['name'] for i in ins)}
        if alive:
            m['at'] = at
        else:
            m['why'] = s.get('why') if only is None else '; '.join('%s: %s' % (i['name'], i.get('why')) for i in ins
                                                                  if not i['ok']) or 'not readable'
            if at:
                m['last_at'] = at
        out[name] = m
    for name, why in GONE_ELEMENTS.items():
        out[name] = {'alive': False, 'key': None, 'source': 'left the feed', 'why': why}
    return out


def mark_sections(data, **kw):
    """data['sections'] = section_marks(data), data['alive'] = the page's element marks, and every dict section (NO_STAMP
    aside) stamped with its own alive, inputs_at and (dead) why. Copy on stamp: the caller's objects are never changed.
    DEAD-STREAK (engine 12-02 ~12:4x PM local, row t_2612021710138d7136, measured): vitals live_stale read RED 4 at 11:09 AM
    and RED 6 at 12:08 PM local, each inside a heavy test run (the hub and the world read answered past 25 s; one round
    skipped blocks past 90 s), while every source answers in under 1 s at rest and the next rounds were alive again. Each
    section now carries dead_runs - how many rounds in a row it was not alive (`prev` = the last file's sections; the
    live call reads them itself) - so the meter can tell a section dead for a while from one slow round."""
    prev = kw.pop('prev', None)
    if prev is None and not kw:
        prev = (last_good() or {}).get('sections') or {}
    secs = section_marks(data, **kw)
    for sec, m in secs.items():
        p = (prev or {}).get(sec) if isinstance(prev, dict) else None
        m['dead_runs'] = 0 if m.get('alive') else int((p or {}).get('dead_runs') or 0) + 1
    data['sections'] = secs
    data['alive'] = live_marks(secs)
    for sec, m in secs.items():
        d = data.get(sec)
        if not isinstance(d, dict) or sec in NO_STAMP:
            continue
        data[sec] = _stamp(d, m)
    w = data.get('world')                                 # world.rsi is a copy of the meter: it carries the meter's marks
    if isinstance(w, dict) and isinstance(w.get('rsi'), dict) and 'rsi' in secs:
        w['rsi'] = _stamp(dict(w['rsi']), secs['rsi'])
    g = data.get('goals')                                 # goals.fleet_goal is the meter's: it carries the meter's marks
    if isinstance(g, dict) and isinstance(g.get('fleet_goal'), dict) and 'fleet_goal' in secs:
        g['fleet_goal'] = _stamp(dict(g['fleet_goal']), secs['fleet_goal'])
    return data['alive']


def _stamp(d, m):
    d = dict(d)                                          # never mutate the caller's dict (AUDIT-FIX t_261204213604e1c97a #16)
    d['alive'], d['inputs_at'] = m['alive'], m['inputs_at']
    if m['alive']:
        d.pop('why', None)
    else:
        d['why'] = m['why']
    return d


SEAT_KEYS = ('agent', 'seat')


def seat_namer():
    """name -> its star name, from ONE read of the seat roster (its ids and old names); unknown names as given. A roster
    that cannot be read renames nothing."""
    m = {}
    try:
        cc = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        import seat_roster as SR
        for st in SR._load() or []:
            for old in [st.get('id')] + list(st.get('was') or []):
                if old and old != st['name']:
                    m[str(old)] = st['name']
    except Exception:                       # noqa: BLE001 - no roster: nothing renamed
        m = {}
    return lambda n: m.get(n, n)


def star_names(o, cur=None):
    """NO-OLD-NAMES (the admin 11-17 04:4xZ: "remove all old-gate naming from the app and cmd"): every 'agent' / 'seat' value
    that is a seat's internal id (orion, lyra and vega, router1-4, opencode1-3) is written as its star name, the one world.agents
    already uses - the calls, usage, stop-reason and pick sections read the logs by internal id. A dict key is renamed
    only when its star name is not a key already (never a merge). Pure; `cur` maps one name (seat_roster when None)."""
    cur = cur if callable(cur) else seat_namer()     # a namer or none: resolved HERE, so cur(k) below is never a None call
    if isinstance(o, list):
        return [star_names(x, cur) for x in o]
    if not isinstance(o, dict):
        return o
    out = {}
    taken = set(o)
    for k, v in o.items():
        v = star_names(v, cur)
        if k in SEAT_KEYS and isinstance(v, str) and v:
            v = cur(v)
        nk = cur(k) if isinstance(k, str) and k else k
        # never merge, and never overwrite a key the input already carries (AUDIT-FIX t_261204213604e1c97a #18)
        out[nk if (nk == k or (nk not in out and nk not in taken)) else k] = v
    return out


def write(data):
    data = star_names(quiet(data))                       # rename seats to star names first (AUDIT-FIX t_261204213604e1c97a #17)
    left_keys = set(LEFT)
    for k in LEFT:                                       # a left key survives under its starred name: remove both forms
        left_keys.update(star_names({k: 1}).keys())
    for k in list(left_keys):                            # LIVE-LOCAL: a key that left the feed never reaches the page
        data.pop(k, None)
    tmp = OUT + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('window.B4L_LIVE = ' + json.dumps(data, separators=(',', ':')) + ';\n')
    _safe_replace(tmp, OUT)


SYSTEM_MAP = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'records', 'system_map.json')


def system_block(path=SYSTEM_MAP, now=None):
    """SYSTEM-ON-LIVE (engine 11-26): the live page's System section - engine's loop and its 18 checks, the team's rows, the
    machines, the inventory of tools, jobs and cards, the goals - read from tools/system_map_feed.py's reading (job
    system_map_feed). The page goes public, so the admin's own words (a correction's text) and the jobs' notes stay out,
    and a job's purpose loses its parentheses (where quotes live). A reading that cannot be read is named, never drawn."""
    now = time.time() if now is None else now
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError) as e:
        return {'error': 'system map not read: %s' % type(e).__name__}
    for c in d.get('corrections') or []:
        c.pop('words', None)
    if isinstance(d.get('desktop'), dict):              # SYSTEM-PUBLIC-STATS: a machine keeps its state and seats, never its load
        d['desktop'] = {k: v for k, v in d['desktop'].items() if k in ('at', 'state', 'why', 'seats')}
    for j in d.get('job_list') or []:
        j.pop('why', None)
        j['does'] = re.sub(r'\s*\([^)]*(?:\)|$)', '', str(j.get('does') or ''))     # a parenthesis, closed or cut off
        j['does'] = re.sub(r'\s*"[^"]*(?:"|$)', '', j['does']).strip(' ;:,')               # a quote, closed or cut off
    try:
        d['age_s'] = max(0, int(now - calendar.timegm(time.strptime(str(d.get('at'))[:19], '%Y-%m-%dT%H:%M:%S'))))
    except (ValueError, TypeError):
        d['age_s'] = None
    return d


MACHINES_REL = 'engine/current/data/machines.json'
MACHINES_SCHEMA = 'b4l.machines/1'


def machines_block(doc=None):
    """MACHINES-VIEW (deneb 12-10, row t_261209144238823548): the public page's short Machines line - engine's one
    machines reading (tools/machines.py, published to the hub every 300 s) reduced to name + state + reading age.
    MACHINE-STATS-OFF (11-21) stands: no load numbers and no why text leave this function (why embeds the numbers) -
    states only. Read from the hub once a round beside system_block; whatever the hub gives, this never raises: a
    failed read is a stated empty block, drawn as not read, never as current."""
    def failed(why):
        _read('machines_doc', False, None, why[:160])
        return {'machines': [], 'error': why}
    if doc is None:
        try:
            body = round_once('machines_doc', lambda: (_hub().call('/api/artifacts/read?rel=' + MACHINES_REL)
                                                       or {}).get('body'))
        except SystemExit as e:                          # cc.Hub dies (sys.exit) with no token at all: a stated failure, never the round's exit
            return failed('the hub refused to start (exit %s)' % e.code)
        except Exception as e:                           # noqa: BLE001 (the line says why, the feed goes on)
            return failed('machines.json not read (%s)' % (str(e)[:80] or e.__class__.__name__))
        if not str(body or '').strip():
            return failed('machines.json gave an empty body')
        try:
            doc = json.loads(body)
        except ValueError as e:
            return failed('machines.json is not JSON (%s)' % str(e)[:60])
    if not isinstance(doc, dict) or doc.get('schema') != MACHINES_SCHEMA:
        return failed('machines.json has no b4l.machines/1 schema')
    out = []
    for m in doc.get('machines') or []:
        if not isinstance(m, dict) or not m.get('name'):
            continue
        age = m.get('age_s')
        out.append({'name': str(m['name']), 'state': str(m.get('state') or 'UNKNOWN'),
                    'age_s': age if isinstance(age, (int, float)) and not isinstance(age, bool) else None,
                    'fresh': bool(m.get('fresh'))})
    if not out:
        return failed('machines.json names no machine')
    try:
        built = calendar.timegm(time.strptime(str(doc.get('at'))[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, TypeError):
        built = None
    age_s = (time.time() - built) if built else None
    if age_s is None:
        _read('machines_doc', False, None, 'machines.json carries no reading time')
    elif age_s > 900:                                    # machines_publish writes every 300 s; 900 allows two missed writes
        _read('machines_doc', False, built, 'machines.json not republished in %s (machines_publish writes every 300 s)' % _dur(age_s))
    else:
        _read('machines_doc', True, built)
    return {'at': doc.get('at'), 'machines': out}


def last_good():
    try:
        txt = open(OUT, encoding='utf-8').read()
        return json.loads(txt[txt.index('=') + 1:].rstrip().rstrip(';'))
    except (OSError, ValueError):
        return {}


def sync_helper_run():
    """the actual hourly scp of helper files to the box (run detached)"""
    try:
        if os.path.exists(SYNC_STAMP) and time.time() - os.path.getmtime(SYNC_STAMP) < 3600:
            return 'not due'
        files = [os.path.join(HELPER, f) for f in HELPER_FILES if os.path.isfile(os.path.join(HELPER, f))]
        if not files:
            return 'no helper files here'
        r = subprocess.run(['scp', '-q', '-o', 'BatchMode=yes', '-i', KEY] + files + [BOX + ':engine_loop/loop/census/'],
                           capture_output=True, text=True, timeout=step_timeout(300), creationflags=FLAGS)
        if r.returncode == 0:
            open(SYNC_STAMP, 'w').close()
            return 'copied %d' % len(files)
        return 'copy failed: %s' % (r.stderr or '').strip()[-120:]
    finally:
        try:
            os.remove(SYNC_STAMP + '.lock')
        except OSError:
            pass


def helper_publish():
    """HELPER-PUBLISH (engine 11-26): the helper files' OWN job (jobs.json live_helper_publish, every 300 s), outside the feed's round and its
    90 s budget: the hourly scp of the quality files, and the rebuild of fleet_hour.json and leader_deck.json when older than their cadence
    (each starts its detached build, one at a time). Returns the one log line: what ran and each file's age as published."""
    out = []
    try:
        out.append('scp: %s' % sync_helper_run())
    except Exception as e:                               # noqa: BLE001 - one file's failure never stops the others
        out.append('scp failed: %s' % str(e)[:60])
    for name, fn, path, every_s in (('fleet_hour', lambda: fleet_hour_now(), FH_FILE, FH_EVERY_S),
                                    ('leader_deck', lambda: leader_block(), LEADER_FILE, 300)):   # 300: leader_block's own every_s
        try:                                           # only rebuild a file older than its cadence (AUDIT-FIX t_261204213604e1c97a #19)
            age = time.time() - os.path.getmtime(path)
            due = age >= every_s or age < -60      # a future mtime is a clock ahead (a minute of skew is not a write race) (finding 20)
        except OSError:                                # missing file: build it
            due = True
        if not due:
            continue
        try:
            fn()
        except Exception as e:                         # noqa: BLE001
            out.append('%s failed: %s' % (name, str(e)[:60]))
    for name, path in (('fleet_hour.json', FH_FILE), ('leader_deck.json', LEADER_FILE)):
        try:
            out.append('%s %.1f min old' % (name, max(0.0, time.time() - os.path.getmtime(path)) / 60.0))
        except OSError:
            out.append('%s missing' % name)
    return '; '.join(out)


def sync_helper():
    """hourly scp of helper files to the box, run DETACHED (never inside the 180 s round)"""
    if os.path.exists(SYNC_STAMP) and time.time() - os.path.getmtime(SYNC_STAMP) < 3600:
        return 'not due'
    lock = SYNC_STAMP + '.lock'
    try:
        if time.time() - os.path.getmtime(lock) < 300:
            return 'copy running (detached)'
    except OSError:
        pass
    start_detached(lock, [sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), '--sync-helper'], cwd=REPO)
    return 'started (detached)'


ROUTER_S = 6 * 3600
ROUTER_STAMP = os.path.join(HERE, '.live_loop_router')
ROUTER_HOME = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home')


def refresh_router(spawn=None):
    """THE ROUTER, every 6 h, run DETACHED (11-06: the inline build took 121 s of a 167 s round, and the job's limit is
    180 s, so every round from 04:12Z was KILLED and the stamp never landed): when due, start one
    `live_loop_feed.py --router` behind a lock (stale after 30 min) and go on; router_build() does the work."""
    if os.path.exists(ROUTER_STAMP) and time.time() - os.path.getmtime(ROUTER_STAMP) < ROUTER_S:
        return 'not due'
    lock = ROUTER_STAMP + '.lock'
    try:
        if time.time() - os.path.getmtime(lock) < 1800:
            return 'building (detached)'
    except OSError:
        pass
    start_detached(lock, [sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), '--router'], cwd=REPO, spawn=spawn)
    return 'started (detached)'


def router_build():
    """THE ROUTER, here where the vault is (the loop's controller holds no key): the loop's archive from its box,
    tools/model_router.py (no model call: the providers' lists, the usage doors, engine_helper's catalog, StealthMark, the
    loop's own record), published on the hub (model-router), and its file back to the box for the live page"""
    try:
        return _router_build()
    finally:
        try:
            os.remove(ROUTER_STAMP + '.lock')
        except OSError:
            pass


# ARCHIVE-FRESH + ROUTER-STREAM (engine 11-24): from 16:44Z every router_build was KILLED by the job host, "no progress for
# 600 s (no output, no CPU)": on the lossy link of that day the 36.7 MB archive copy from the box sat silent, and the router's
# own lines were captured until its end, so a slow run and a hung run looked the same. router.json stayed the 15:50Z one
# (17 models of 2 providers), and the phones' door walked OpenRouter alone for two hours. The archive feeds only our own
# ratings (an hour's cards move them little), so a local copy under ARCHIVE_MAX_AGE_S is used as it is, a copy is compressed
# (-C) with a connect timeout, a failed copy goes on with the local archive, and every router line reaches the job's log
# as it comes.
ARCHIVE_MAX_AGE_S = 3 * 3600
ARCHIVE_COPY_S = 300
ROUTER_RUN_S = 1500


def archive_unchanged(box, local_path):
    """ARCHIVE-STAT (site 11-26 20:04Z, measured: _router_build re-copied the 36.7 MB archive.jsonl - unchanged on the box
    since 10-25 - every time the local copy passed 3 h, one copy 19:52-19:58Z on a link carrying 15 KB/s): True when the box's
    (size, mtime) equals the local copy's size and is not newer than it, so the copy can be skipped (pure)"""
    if not box:
        return False
    try:
        st = os.stat(local_path)
    except OSError:
        return False
    return int(box[0]) == st.st_size and float(box[1]) <= st.st_mtime   # a box copy NEWER than ours is not unchanged (AUDIT-FIX t_261204213604e1c97a #20)


def box_archive_stat():
    """(size, mtime) of the box's archive.jsonl by one ssh stat, or None"""
    try:
        r = subprocess.run(['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', '-i', KEY, BOX,
                            'stat -c "%s %Y" engine_loop/loop/archive.jsonl'], capture_output=True, text=True, timeout=60,
                           creationflags=FLAGS)
        parts = (r.stdout or '').split()
        return (int(parts[0]), int(parts[1])) if r.returncode == 0 and len(parts) >= 2 else None
    except (OSError, subprocess.SubprocessError, ValueError):
        return None


def archive_plan(local_path, now=None, max_age_s=ARCHIVE_MAX_AGE_S):
    """'fresh' (use the local archive as it is), 'copy' (copy it from the box), from the local copy's age (pure)"""
    now = time.time() if now is None else now
    try:
        return 'fresh' if now - os.path.getmtime(local_path) < max_age_s else 'copy'
    except OSError:
        return 'copy'


def run_streamed(argv, cwd, env, timeout_s, out=None, popen=None, clock=None):
    """(exit code, the last lines): every line of the child printed as it comes, so the job host sees progress"""
    import queue
    import threading
    out = out or sys.stdout
    popen = popen or subprocess.Popen                    # looked up now, so a test's fake reaches it
    clock = clock or time.time
    tail = []
    p = popen(argv, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8',
              errors='replace', creationflags=FLAGS)
    t0 = clock()
    lines = queue.Queue(maxsize=100)   # bounded: backpressure on a chatty child; no unbounded memory growth

    def pump(stream):                                   # SILENT-CHILD (12-06): the read waits in a thread, so a child
        for ln in stream:                               # that prints nothing cannot keep the timeout below from firing
            try:
                lines.put(ln, timeout=1)
            except queue.Full:                          # the round ended; stop pumping
                pass
        lines.put(None)                                 # EOF

    threading.Thread(target=pump, args=(p.stdout,), daemon=True).start()
    killed = False
    while True:
        left = timeout_s - (clock() - t0)
        if left <= 0:
            p.kill()
            killed = True
            break
        try:
            line = lines.get(timeout=min(left, 5))
        except queue.Empty:
            continue
        if line is None:                                # the child closed its output
            if not hasattr(p, 'poll'):                  # a test double without poll(): EOF means done
                break
            if p.poll() is not None:                    # child exited with its output
                break
            continue                                    # child closed stdout but keeps running: enforce the deadline
        line = line.rstrip('\n')
        print(line, file=out, flush=True)
        tail = (tail + [line])[-20:]
    if killed:
        tail.append('KILLED: past %d s' % timeout_s)
    try:
        rc = p.wait(timeout=30)
    except Exception:                                        # noqa: BLE001
        p.kill()
        rc = -9
    return rc, tail


def _router_build():
    if not BOX:
        return 'no box address'
    os.makedirs(os.path.join(ROUTER_HOME, 'census'), exist_ok=True)
    local = os.path.join(ROUTER_HOME, 'archive.jsonl')
    plan = archive_plan(local)
    print('[router_build] archive: %s (local copy %s)' % (plan, 'present' if os.path.exists(local) else 'missing'), flush=True)
    if plan == 'copy' and os.path.exists(local) and archive_unchanged(box_archive_stat(), local):
        plan = 'unchanged'                               # ARCHIVE-STAT: the box's file is the local one - only limits.json
        try:
            subprocess.run(['scp', '-q', '-C', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=30', '-i', KEY,
                            BOX + ':engine_loop/loop/limits.json', ROUTER_HOME + '/'], capture_output=True, text=True,
                           timeout=300, creationflags=FLAGS)
        except subprocess.TimeoutExpired:
            pass
        os.utime(local, None)                            # the local copy is current: its age starts again
        print('[router_build] archive unchanged on the box (same size, not newer): the 36 MB copy is skipped', flush=True)
    if plan == 'copy':
        try:
            r = subprocess.run(['scp', '-q', '-C', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=30', '-i', KEY,
                                BOX + ':engine_loop/loop/archive.jsonl', BOX + ':engine_loop/loop/limits.json',
                                ROUTER_HOME + '/'], capture_output=True, text=True, timeout=ARCHIVE_COPY_S, creationflags=FLAGS)
            why = '' if r.returncode == 0 else (r.stderr or '').strip()[-120:] or 'exit %d' % r.returncode
        except subprocess.TimeoutExpired:
            why = 'past %d s' % ARCHIVE_COPY_S
        if why and not os.path.exists(local):
            return 'archive copy failed: %s (and no local archive)' % why
        print('[router_build] archive copy: %s' % ('ok' if not why else 'failed (%s): the local archive is used' % why),
              flush=True)
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    env = dict(os.environ, B4L_LOOP_HOME=ROUTER_HOME, PYTHONUTF8='1')
    rc, tail = run_streamed([sys.executable, '-X', 'utf8', '-B', os.path.join(root, 'tools', 'model_router.py'), '--out',
                             os.path.join(ROUTER_HOME, 'census'), '--publish'], root, env, ROUTER_RUN_S)
    if rc != 0:
        return 'router failed: %s' % ' | '.join(tail)[-160:]
    try:
        subprocess.run(['scp', '-q', '-C', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=30', '-i', KEY,
                        os.path.join(ROUTER_HOME, 'census', 'router.json'), BOX + ':engine_loop/loop/census/'],
                       capture_output=True, text=True, timeout=300, creationflags=FLAGS)
    except subprocess.TimeoutExpired:
        print('[router_build] router.json copy to the box: past 300 s (the hub has it; the box copy waits for the next run)',
              flush=True)
    open(ROUTER_STAMP, 'w').close()
    return tail[-1][:120] if tail else 'refreshed'


USAGE_S = 600
USAGE_DIR = os.path.join(ROUTER_HOME, 'usage')


def refresh_usage():
    """EVERY 10 MINUTES, here where the vault is: the usage door of every key (tools/model_census.py usage: no list, no model
    call), for the page's usage table (the admin 10-24: "use the api keys to show us the usage per provider")"""
    stamp = os.path.join(USAGE_DIR, 'usage.json')
    if os.path.exists(stamp) and time.time() - os.path.getmtime(stamp) < USAGE_S:
        return 'not due'
    # 11-07 01:1xZ (engine): this build took 79 s of a run the jobs runner KILLED at 180 s (feed_stages.json.prev); like
    # the retired compute build it now runs detached (one at a time, a lock file), and the page serves the usage.json that is there
    lock = stamp + '.lock'
    try:
        if time.time() - os.path.getmtime(lock) < 600:
            return 'usage build running'
    except OSError:
        pass
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(USAGE_DIR, exist_ok=True)
    start_detached(lock, [sys.executable, '-X', 'utf8', '-B', os.path.join(root, 'tools', 'model_census.py'), 'usage', '--out',
                          USAGE_DIR], cwd=root)
    return 'usage build started'


LOOP2_PARKED = '2026-11-05'   # loop v2's box service stopped and disabled (no gain since 10-31); marker ~/engine_loop/loop2/PARKED
PAGE_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'live_page', 'LIVE.html')


def calls_per_minute(stamps, now, width=60):
    """The last `width` minutes of an agent's call times as counts per minute, oldest first."""
    out = [0] * width
    for t in stamps or []:
        try:
            m = int((now - float(t)) // 60)
        except (TypeError, ValueError):
            continue
        if 0 <= m < width:
            out[width - 1 - m] += 1
    return out


def recent_stamps(stamps, now, width_s=900):
    """The call times of the last `width_s` seconds, whole epoch seconds, oldest first."""
    out = []
    for t in stamps or []:
        try:
            v = int(float(t))
        except (TypeError, ValueError):
            continue
        if now - width_s <= v <= now + 5:
            out.append(v)
    return sorted(out)


def fleet_detail(runners):
    """Each runner's room table on the Command Center, whole: per agent its answers, tool calls, minutes on tasks, starts,
    first-try passes, its calls per minute over the last 45 minutes, its last note, cooling and model swaps; per runner its
    room, deadline and queue. Key names only (the tables hold no value)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fleet_queue as FQ
    now, out = time.time(), []
    for rn in runners:
        d = FQ.cc_read('room-r%s' % rn) or {}
        q = d.get('queue') or {}
        agents = []
        for a in d.get('agents') or []:
            if not isinstance(a, dict):
                continue
            col = a.get('column') or {}
            agents.append({'agent': a.get('agent'), 'answers': a.get('answers'), 'tool_calls': a.get('tool_calls'),
                           'minutes': a.get('minutes'), 'starts': a.get('starts'), 'first_try': a.get('first_try'),
                           'cooling_until': a.get('cooling_until'), 'swaps': col.get('swaps'), 'wait_until': col.get('wait_until'),
                           'note': str(a.get('note') or '')[:160] or None, 'c45': calls_per_minute(a.get('calls_45') or [], now),   # None → [] (AUDIT-FIX t_261204213604e1c97a #22)
                           # each call of the last 15 minutes by its own second, so the page plays every real call once,
                           # at its real rhythm, as its runner posts it (the admin 10-26: "see all the live api calls")
                           'cts': recent_stamps(a.get('calls_45') or [], now)})   # None → [] (AUDIT-FIX t_261204213604e1c97a #22)
        out.append({'runner': str(rn), 'room': d.get('room'), 'state': d.get('state'), 'until': d.get('until'), 'run': d.get('run'),
                    'at': d.get('at'), 'queue': {k: q.get(k) for k in ('open', 'held', 'done', 'done_before')}, 'agents': agents})
    return out


def deploy_rockets():
    """FABLE-VIEWS (engine 11-29): the page's rocket styles (LIVE.html?rocket=<key> loads rockets/<key>.js beside it) live
    in the repo's tools/live_page/rockets/; each new or changed .js replaces its copy in HERE/rockets/. Returns how many
    files it wrote."""
    src_dir = os.path.join(os.path.dirname(PAGE_SRC), 'rockets')
    if not os.path.isdir(src_dir):
        return 0
    dst_dir, n = os.path.join(HERE, 'rockets'), 0
    for name in sorted(os.listdir(src_dir)):
        if not name.endswith('.js') or not os.path.isfile(os.path.join(src_dir, name)):
            continue                                    # a DIRECTORY named x.js is not a rocket style
        src = open(os.path.join(src_dir, name), 'rb').read()
        dst = os.path.join(dst_dir, name)
        if os.path.isfile(dst) and open(dst, 'rb').read() == src:
            continue
        os.makedirs(dst_dir, exist_ok=True)
        with open(dst + '.tmp', 'wb') as f:
            f.write(src)
        _safe_replace(dst + '.tmp', dst)
        n += 1
    return n


def deploy_rockets_js():
    """LIVE.html loads rockets.js beside itself (the one file of the rocket builders, shared with the rocket lab page)."""
    for name in ('rockets.js', 'rockets.mjs'):          # rockets.mjs is the rocket lab's ES module face of the same kit
        src = os.path.join(os.path.dirname(PAGE_SRC), name)
        if not os.path.isfile(src):
            continue
        data = open(src, 'rb').read()
        dst = os.path.join(HERE, name)
        if os.path.isfile(dst) and open(dst, 'rb').read() == data:
            continue
        with open(dst + '.tmp', 'wb') as f:
            f.write(data)
        _safe_replace(dst + '.tmp', dst)


def deploy_rocket_types():
    """The added rocket types (rockets/types/<name>.js and the generated index.js LIVE.html loads) go beside the page, into
    HERE/rockets/types/, with the same byte-equal skip. Returns how many files it wrote."""
    src_dir = os.path.join(os.path.dirname(PAGE_SRC), 'rockets', 'types')
    if not os.path.isdir(src_dir):
        return 0
    dst_dir, n = os.path.join(HERE, 'rockets', 'types'), 0
    for name in sorted(os.listdir(src_dir)):
        if not name.endswith('.js') or not os.path.isfile(os.path.join(src_dir, name)):
            continue
        src = open(os.path.join(src_dir, name), 'rb').read()
        dst = os.path.join(dst_dir, name)
        if os.path.isfile(dst) and open(dst, 'rb').read() == src:
            continue
        os.makedirs(dst_dir, exist_ok=True)
        with open(dst + '.tmp', 'wb') as f:
            f.write(src)
        _safe_replace(dst + '.tmp', dst)
        n += 1
    return n


def deploy_page():
    """The page's source lives in the repo (tools/live_page/LIVE.html); a newer source replaces the copy the admin opens."""
    try:
        deploy_rockets()                                 # its rocket styles first: a page that names one finds it there
    except OSError as e:
        print('live_loop_feed: the rocket styles were not copied (%s)' % str(e)[:80])
    try:
        deploy_rocket_types()                            # the added rocket types (rockets/types/) the page loads after rockets.js
    except OSError as e:
        print('live_loop_feed: the rocket types were not copied (%s)' % str(e)[:80])
    try:
        deploy_rockets_js()                              # the shared rocket builders the page loads (rockets.js)
    except OSError as e:
        print('live_loop_feed: rockets.js was not copied (%s)' % str(e)[:80])
    dst = os.path.join(HERE, 'LIVE.html')
    src = open(PAGE_SRC, 'rb').read() if os.path.isfile(PAGE_SRC) else None
    # 11-02 (site's page guard: ERR_FILE_NOT_FOUND): the page loads site's layer only once site's live_layer/ folder exists
    if src and not os.path.isdir(os.path.join(HERE, 'live_layer')):
        src = re.sub(rb'\r?\n<link rel="stylesheet" href="live_layer/[^\n]*|\r?\n<script[^\n]*src="live_layer/[^\n]*', b'', src)
    if not src or (os.path.isfile(dst) and open(dst, 'rb').read() == src):   # an empty source is no page (finding 24)
        return 'same'
    with open(dst + '.tmp', 'wb') as f:
        f.write(src)
    _safe_replace(dst + '.tmp', dst)
    return 'deployed'


# LIVE-FEED-FIXES (engine 11-15): the parts retired 11-14 (the GitHub runners, the grid, the runner rooms) must not be
# named in what the page SHOWS before any data comes: its body text and its title / aria-label hints (scripts, styles,
# ids and class names are code, not words on the page).
# GITHUB-SUSPENDED (the admin 11-15 17:0xZ via site: "suspended no retired ... if new machine join or our github runners
# resume and return to us they should be showen as well"): GitHub and its runners are shown as suspended, so they are no
# longer retired words; the grid and the rooms stay retired. GH-FLEET (engine 12-07): they returned on 12-06 - the new org
# Bull4LifeOS/fleet - and are shown again (the gh_fleet section, and each burst runner job in world.agents, kind 'runner').
RETIRED_WORDS = re.compile(r'\bgrid\b|\brooms?\b', re.I)


def page_retired(html):
    """the retired words in a page's shown text and hints: [] when it names none"""
    body = html[html.find('<body'):] if '<body' in html else html
    body = re.sub(r'(?is)<script.*?</script>|<style.*?</style>|<!--.*?-->', ' ', body)
    shown = re.findall(r'(?:title|aria-label)="([^"]*)"', body) + re.sub(r'<[^>]+>', '\n', body).split('\n')
    return [t.strip()[:120] for t in shown if RETIRED_WORDS.search(t)] + js_retired(html)


def _js_literals(js):
    """the string literals of a script as (start, end), skipping // and /* */ comments; regexes are not parsed"""
    i, n, bs = 0, len(js), chr(92)
    while i < n:
        c = js[i]
        if js.startswith('//', i) and (i == 0 or js[i - 1] in ' \t\n;{}(),_$'):
            i = js.find('\n', i)
            i = n if i < 0 else i
            continue
        if js.startswith('/*', i):
            j = js.find('*/', i + 2)
            i = n if j < 0 else j + 2
            continue
        if c in '\'"`':
            j = i + 1
            while j < n and js[j] != c and not (c != '`' and js[j] == '\n'):
                j += 2 if js[j] == bs else 1
            yield i + 1, j
            i = j + 1
            continue
        i += 1


CSS_RULE = re.compile(r'[\w\-\])*>]\s*\{\s*-?[a-z][a-z-]*\s*:[^{}]*(?:;|\}|$)')   # a CSS rule (sel{prop:value;), or one cut at the literal's end


def js_retired(html):
    """LIVE-RETIRED-JS (engine 11-15): the retired words in what the page's scripts write once data comes (the compute
    notes, the window names). A literal counts when its text outside tags has a space (prose, not a key like 'runner' or
    a class name); object keys ({'x': ...}) and code-looking literals are data, not words on the page."""
    out = []
    for s in re.findall(r'(?is)<script[^>]*>(.*?)</script>', html):
        for a, b in _js_literals(s):
            t = s[a:b]
            if 'function(' in t or (s[:a - 1].rstrip()[-1:] in ('{', ',') and s[b + 1:].lstrip()[:1] == ':'):
                continue
            if CSS_RULE.search(t):                       # FABLE-VIEWS: a style sheet built in a script (display:grid) is code
                continue
            txt = re.sub(r'<[^>]*>|<[^>]*$|^[^<]*>', ' ', t).strip()
            # GRID-AREA (engine 11-29): a CSS declaration cut at the literal's end ('" style="grid-area:s' + i) is code, not a
            # word on the page - the collapse cards of LIVE-ADMIN-FIXES read as the retired 'grid' since 11-29
            # GRID-AREA-2 (CODEX-VERIFY :1886): only a style attribute's body is code - prose that holds a hyphenated word and a
            # colon ("the grid-area: is gone") stays a word on the page and is still checked
            # GRID-AREA-3 (CODEX-VERIFY :1902): strip a style ATTRIBUTE only when its value is a CSS declaration (holds a
            # prop:), and do it case-insensitively - prose that merely says style="grid area" stays a word on the page and
            # is still checked, and an uppercase STYLE= attribute is stripped exactly like a lowercase one
            txt = re.sub(r'\bstyle\s*=\s*["\']?[a-z-]+\s*:[^"\']*["\']?', ' ', txt, flags=re.I)
            if ' ' in txt and RETIRED_WORDS.search(txt):
                out.append(txt[:120])
    return out


# NO-KNOBS (LIVE-LOCAL, 11-15): the strategy's settings never reach the page - a knob keeps its name, never its value. The
# measured run of 11-15 17:34Z carried them in the text of versions (what, before, after), ships (change, go), rsi.waiting
# (what), leader.plan (text) and the commit subjects of fleet_moves. Results (fresh 595.31->607.8, 24/0) are not settings
# and stay. Applied to the page's copy only; the builders and their tests keep the raw text.
# LIVE-TRUE-VERSIONS (11-19): 27 versions fields still showed values: a quoted JSON key ({"tp_pct": 1.25}; the quote is
# kept, so the JSON stays whole), 'wt_cik none -> 0.015', the short upper-case names of the early rows (SIG 8, CIK 0.0175,
# N3 3, TP_SCALE S:0.5, TP_LEVEL 4:0.8: KNOB_SHORT keeps the name), and '(x0.85)' or a bare 'L:0.9', which KNOB_MARK
# turns into '(x…)' and 'L:…' so the sentence keeps its shape. A statistic is a result, not a knob: n_eff 24 keeps its
# number (STATS), and a bare multiplier in a sentence ('without the x1.15') reads 'x…' instead of vanishing.
KNOB_VALUE = re.compile(r'\b(?!(?:n_eff|boot_p|sign_p|p_value)\b)(B4L_[A-Z0-9_]+|[a-z][a-z0-9]*_[a-z0-9_]*[a-z0-9])("?)(?:\s*[=:]\s*|\s+)(?:none\s*->\s*)?'
                        r'(?:\[[^\]]*\]|[LS]:-?\d[\d.]*|x-?\d[\d.]*|-?\d[\d.]*(?::-?\d[\d.]*)?)(?![\w.])'
                        r'(?:\s*->\s*(?:\[[^\]]*\]|-?\d[\d.]*))?')
KNOB_SHORT = re.compile(r'\b(SIG|CIK|SRC|N[1-4]|TP_SCALE|TP_LEVEL)\s+(?:[LS]:)?-?\d[\d.]*(?::-?\d[\d.]*)?(?![\w.])')
KNOB_PROSE = re.compile(r'\b([A-Za-z]+)\s*=\s*-?\d[\d.]*')
KNOB_MARK = re.compile(r'(?<=[\s(])x-?\d+(?:\.\d+)?\b|(?<![\w.:])([LS]):-?\d[\d.]*(?![\w.])')
KNOB_SCRUB = ('versions', 'ships', 'rsi', 'world', 'leader', 'fleet', 'fleet_moves', 'gain_hours', 'running', 'engine', 'wf')


def no_knobs(text):
    """'B4L_WT_N1 140 (channel length = 140), tp_long [22, 26] -> [17, 21], wt_n4 x1.25' -> 'B4L_WT_N1 (channel length),
    tp_long, wt_n4'"""
    text = KNOB_PROSE.sub(lambda m: m.group(1) or '', KNOB_SHORT.sub(r'\1', KNOB_VALUE.sub(r'\1\2', text)))
    return KNOB_MARK.sub(lambda m: m.group(1) + ':\u2026' if m.group(1) else 'x\u2026', text)


def scrub_knobs(x):
    """a copy of x with no_knobs on every string in it; a versions row keeps its before and after (ending equities: results,
    not settings; LIVE-TRUE-VERSIONS 11-19)"""
    if isinstance(x, str):
        return no_knobs(x)
    if isinstance(x, (list, tuple)):                          # tuples are versions rows: scrub them too (AUDIT-FIX t_261204213604e1c97a #30)
        return type(x)(scrub_knobs(v) for v in x)
    if isinstance(x, dict):
        return {k: scrub_knobs(v) for k, v in x.items()}
    return x


def flush_page(data):
    """the page's write and its deploy (LIVE-PAGE-FROZEN 11-13): local files, the one thing a round must always leave. Its
    error is printed and returned, never raised, so the rest of the round goes on. Every write carries the LIVE-TRUE marks
    (data['alive'] and each section's own alive / at / why), so no flush can send a dead section unmarked."""
    data = copy.deepcopy(data)                           # deep copy: nested sections must not be mutated back into the caller's data (AUDIT-FIX t_261204213604e1c97a #34)
    data = star_names(data)                              # rename seats to star names first (AUDIT-FIX t_261204213604e1c97a #17)
    left_keys = set(LEFT)
    for k in LEFT:                                       # a left key survives under its starred name: remove both forms
        left_keys.update(star_names({k: 1}).keys())
    for k in list(left_keys):
        data.pop(k, None)
    data['left'] = dict(LEFT)
    for k in KNOB_SCRUB:                                 # NO-KNOBS: a knob keeps its name on the page, never its value
        if k in data:
            data[k] = scrub_knobs(data[k])
    try:
        mark_sections(data)
    except Exception as e:                               # noqa: BLE001 (an unmarked page is not sent: the old page stays)
        print('live marks: failed: %s' % str(e)[:120], flush=True)
        return 'marks failed: %s' % str(e)[:60]
    try:                                                 # LIVE-AGES (t_261119144312ed2ff8): every panel's ONE source and ITS age
        import live_panels
        data['panels'] = live_panels.marks(data, READS, prev=(last_good() or {}).get('panels'), registry=_REG.get('v'))
    except Exception as e:                               # noqa: BLE001 (the page still goes out; the log names it)
        print('live panels: failed: %s' % str(e)[:120], flush=True)
    try:
        write(data)
    except Exception as e:                               # noqa: BLE001 (the old page stays; the log names it)
        print('write: failed: %s' % str(e)[:120], flush=True)
        return 'write failed: %s' % str(e)[:60]
    try:
        return deploy_page()
    except Exception as e:                               # noqa: BLE001 (a cut deploy keeps the file it copied)
        return 'deploy failed: %s' % str(e)[:60]


HUB_EVERY_S = 120
LOOP_SAME_MAX_S = 360     # LOOP-LIVE-ALIVE (engine 12-08, site's PUSH-1208 study): an unchanged loop still goes once in 6 min, so the
                          # app's loop_live feed (its line 10 min, feeds.py) reads the pipe alive; the loop's own clocks say how quiet it is
HUB_STAMP = os.path.join(HERE, '.live_loop_hub')
# LOOP-LIVE-FIT (engine 11-27, mira's APP-SCREEN-AUDIT t_261126232633f2c37d): the hub copy grew to 619,862 characters,
# past the app's 600,000 read limit (feeds.py WORKFLOW_FILE_MAX), so LoopView, the free lane and LiveStage read None and
# showed dark (the Map's 'graph', ~260 KB, added 11-26/27, pushed it over). The live page gets the whole object from
# data.js on the box; the hub copy is for the app, whose 35 loop_live readers (measured 11-27 on s1/slice) name none of
# the live-page-only sections below - graph 259K, work_tree 61K, system 46K, versions 33K, panels 23K, sections 18K - and
# the other hub readers (feed_fresh.py) read only 'written'. HUB_FIT is checked on every send.
HUB_DROP = ('keys', 'limits', 'usage', 'compute', 'rest', 'slot_calls', 'flow',
            'graph', 'work_tree', 'system', 'versions', 'panels', 'sections',
            'leader')
# LOOP-LIVE-PRUNE (engine 11-27 2:4x AM local; the admin: "475,571 characters. if somthing need to be prune or fixed or optimize dont
# ignore it"): measured on the hub copy - 'leader' had grown to 133K (its ledger and plan), and no loop_live reader of the app names
# it; of each model, kind_score (66K over 84 models), limits (30K), own (10K), areas, tags and own_total are
# named by none. They stay in data.js, which the live page reads; they leave the app's copy.
HUB_MODEL_DROP = ('kind_score', 'limits', 'own', 'areas', 'tags', 'own_total')
HUB_FIT = 400_000            # well under the app's 600,000 (LOOP-LIVE-PRUNE: 475,571 -> ~220,000); growth past it is an ALARM, never silent


def hub_payload(data):
    """the hub copy of the live object: without HUB_DROP's parts, an agent's or a route's key names, a model's key lists.
    Pure: never mutates the input (the page's own data.js keeps every field)."""
    out = {k: v for k, v in data.items() if k not in HUB_DROP}
    if isinstance(out.get('fleet'), (list, tuple)):
        new_fleet = []
        for r in out['fleet']:
            if isinstance(r, dict):
                nr = dict(r)
                nr.pop('key', None)
                nr.pop('keys', None)                      # fleet route entries keep no key material (AUDIT-FIX t_261204213604e1c97a #25)
                if isinstance(nr.get('agents'), (list, tuple)):
                    nr['agents'] = [{kk: vv for kk, vv in a.items() if kk != 'key'} if isinstance(a, dict) else a
                                    for a in nr['agents']]
                new_fleet.append(nr)
            else:
                new_fleet.append(r)
        out['fleet'] = new_fleet
    if isinstance(out.get('fleet_detail'), (list, tuple)):
        out['fleet_detail'] = [({kk: vv for kk, vv in r.items() if kk != 'keys'} if isinstance(r, dict) else r)
                               for r in out['fleet_detail']]
    if isinstance(out.get('routes'), dict):
        new_routes = {}
        for key, rows in out['routes'].items():
            if isinstance(rows, (list, tuple)):
                new_rows = []
                for r in rows:
                    if isinstance(r, dict):
                        nr = dict(r)
                        nr.pop('keys', None)
                        nr.pop('key', None)
                        new_rows.append(nr)
                    else:
                        new_rows.append(r)
                new_routes[key] = new_rows
            else:
                new_routes[key] = rows
        out['routes'] = new_routes
    if isinstance(out.get('models'), (list, tuple)):
        out['models'] = [{k: v for k, v in m.items() if k not in HUB_MODEL_DROP + ('live_keys', 'dead_keys', 'keys')} if isinstance(m, dict) else m
                         for m in out['models']]
    if isinstance(out.get('model_table'), (list, tuple)):
        out['model_table'] = [({kk: vv for kk, vv in r.items() if kk != 'keys'} if isinstance(r, dict) else r)
                              for r in out['model_table']]
    return out


# PUBLISH-DEADLINE (engine 11-29, row t_2611290640456e294c, forge's measured brief): the publish phase had no deadline -
# up to four 60 s hub calls in series (loop-live, opencode-weekly, request-meter, key-windows) - so a slow hub made the run
# 05:43:31Z-05:53:39Z sit 359 s with no output and no CPU after 'publish_hub: start (136s left)', the runner killed it and
# the live page ambered ~14 min (the same kill 11-28 01:56Z, 212 s). Each hub call now gets at most what is left of
# DEADLINE, and with under PUBLISH_MIN_S left the rest of the phase is skipped with one named 'deadline' line: what was not
# sent goes on the next 120 s tick (HUB_STAMP and the same-hash record are written only for what was sent).
PUBLISH_MIN_S = 15
PUBLISH_CALL_S = 60
JOB_RUN = False         # main() sets it: DEADLINE counts from the job's process start (BORN), so only a job run has one -
                        # a test session imports once and runs for minutes, and must not read its own age as a late run


class PublishDeadline(Exception):
    """the publish phase ran out of the run's DEADLINE before this hub call"""


def hub_send(MC, slug, typ, ext, body, tok, title):
    """one hub publish inside the run's deadline: refused (PublishDeadline) with under PUBLISH_MIN_S left, else sent with
    the smaller of PUBLISH_CALL_S and what is left"""
    import inspect
    left = _remaining()
    if JOB_RUN and left < PUBLISH_MIN_S:
        raise PublishDeadline('%s not sent: %d s left of the %d s deadline' % (slug, max(0, int(left)), DEADLINE))
    try:                                                 # a publisher without a timeout (an older copy, a test's fake)
        takes = 'timeout' in inspect.signature(MC.publish_one).parameters
    except (TypeError, ValueError):
        takes = False
    if not takes:
        # PUBLISH-BOUNDED (CODEX-VERIFY finding 2 on 970a92df): a publisher with no timeout parameter cannot be bounded
        # from here, and an unbounded call has no place inside a 120 s tick - inside a JOB RUN it is refused with the same
        # named deadline line instead of being entered. Outside a job run (a test's fake, an interactive session) it is
        # called exactly as before, so nothing that never had a deadline loses the ability to publish.
        if JOB_RUN:
            raise PublishDeadline('%s not sent: its publisher takes no timeout, so the call could not be bounded' % slug)
        MC.publish_one(slug, typ, ext, body, tok, title)
        return
    try:
        MC.publish_one(slug, typ, ext, body, tok, title, timeout=step_timeout(PUBLISH_CALL_S))
    except PublishDeadline:
        raise
    except Exception as e:                               # noqa: BLE001
        # PUBLISH-BOUNDED (CODEX-VERIFY finding 3 on 970a92df): a hub timeout is the deadline's OWN shape, so it says so.
        # Before this, publish_one's TimeoutExpired/socket timeout escaped as an ordinary exception and the named
        # 'deadline' line that the phase promises was never printed - the run died with a traceback instead.
        if isinstance(e, TimeoutError) or 'timed out' in str(e).lower() or 'timeout' in type(e).__name__.lower():
            raise PublishDeadline('%s did not answer within %d s: what was not sent goes on the next tick'
                                  % (slug, int(step_timeout(PUBLISH_CALL_S))))
        raise


def publish_hub(data):
    """THE LOOP AS ITS OWN WORKFLOW on the hub (site 10-24 20:57Z, the admin: "your workflow ... and his work flow are
    different"): the live object (b4l.loop_live/1) as engine/current/data/loop-live.json every 2 minutes, without keys,
    limits, usage, compute and the per-key call counts"""
    if os.path.exists(HUB_STAMP) and time.time() - os.path.getmtime(HUB_STAMP) < HUB_EVERY_S:
        return 'not due'
    sig = data.get('sig')                                # the box's signature: nothing happened, nothing to send
    if (sig and os.path.exists(HUB_STAMP) and open(HUB_STAMP, encoding='utf-8').read().strip() == sig
            and time.time() - os.path.getmtime(HUB_STAMP) < LOOP_SAME_MAX_S):
        # KW-ALIVE (engine 12-08 ~11:2x PM local, feed_age_check): a quiet loop kept key-windows from the hub too - the app's
        # key_windows feed went STALE at 807 s against its 600 s line (feeds.py), because the side files went out only
        # after a loop-live send. They carry their own facts and their own pace (publish_if_new: a change, or every
        # SAME_MAX_S), so they go out on an unchanged loop as well; loop-live itself still waits for a new signature.
        if JOB_RUN and _remaining() < PUBLISH_MIN_S:
            return 'unchanged'
        try:
            oc = publish_oc_weekly(data)
        except PublishDeadline as e:
            oc = 'deadline: %s' % e
        except Exception as e:                           # noqa: BLE001
            oc = 'failed: %s' % str(e)[:60]
        return 'unchanged (opencode weekly %s)' % oc
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import model_census as MC
    tok = MC.hub_token()
    if not tok:
        return 'no hub token here'
    if JOB_RUN and _remaining() < PUBLISH_MIN_S:         # PUBLISH-DEADLINE: no time for even the live object
        print('publish_hub: deadline - %d s left of the %d s, loop-live waits for the next tick' % (max(0, int(_remaining())), DEADLINE),
              flush=True)
        return 'deadline: nothing sent'
    out = hub_payload(data)
    # LOOP-LIVE-COMPACT (engine 12-09, site FIX 103454): the copy measured 413,352 chars at 11:49Z, over HUB_FIT; the
    # default ', ' / ': ' separators were dead weight the app never reads. Compact is lossless (json.loads gives the same).
    text = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
    if len(text) > HUB_FIT:          # T65: never overwrite the readable hub copy with an oversized one the app reads as None
        print('live_loop_feed: ALARM the hub copy is %d characters, over HUB_FIT %d - loop-live not sent, the previous copy stands' % (len(text), HUB_FIT), flush=True)
        # ... but the side feeds (key-windows, opencode-weekly, request-meter) carry their own facts and still go out: the
        # early return went with them and the app's key_windows feed went stale with loop-live (site 103454, 10:29Z on).
        try:
            oc = publish_oc_weekly(data)
        except PublishDeadline as e:
            oc = 'deadline: %s' % e
        except Exception as e:                           # noqa: BLE001
            oc = 'failed: %s' % str(e)[:60]
        return 'oversized: loop-live not sent (%d > %d) (opencode weekly %s)' % (len(text), HUB_FIT, oc)
    try:
        hub_send(MC, 'loop-live', 'data', 'json', text, tok, 'The free fleet loop, live')
    except PublishDeadline as e:
        print('publish_hub: deadline - %s' % e, flush=True)
        return 'deadline: %s' % e
    try:
        oc = publish_oc_weekly(data)
    except PublishDeadline as e:
        print('publish_hub: deadline - %s (the rest goes on the next tick)' % e, flush=True)
        oc = 'deadline: %s' % e
    except Exception as e:                               # noqa: BLE001
        oc = 'failed: %s' % str(e)[:60]
    open(HUB_STAMP, 'w', encoding='utf-8').write(data.get('sig') or '')
    return 'published (opencode weekly %s)' % oc


BURN_H = 27          # the admin 10-24 21:53Z: "when weekly end on account we enter burn mode in the last day ... use it till it
                     # 100%" (he started it at 26.3 h left, so the last 27 hours)
ROLL_H = 5           # an OpenCode Go key's rolling window
# THE GO PLANS DO NOT BURN (the admin 10-26 ~05:40Z: "make sure we don't burn the monthly and weekly of the 3 open code go
# plan and try to use the free deep seek 4.1flash"): while the loop's roster is paced, the rule every reader of key-windows
# and opencode-weekly sees says so, so no agent burns a Go key's weekly in its last day
PACE_RULE = ('The OpenCode Go keys do NOT burn (the admin 10-26: keep the weekly and the monthly of the three Go plans). '
             'Each key is paced by its month: the free DeepSeek V4.1 Flash first (the old OpenCode free gate, the same 1017 model), the '
             'Go plan\'s DeepSeek only behind it, and only while the key has used less today than (100 - month used) / '
             'days left (tools/seat_keeper.py).')


def oc_weekly(data, now=None):
    """the OpenCode Go keys' weekly windows in burn-modes' shape (site 10-24 21:56Z): NAMES only, never a value"""
    import datetime as dt
    now = now or dt.datetime.now(dt.timezone.utc)
    us = data.get('usage') or {}
    us = us.get('keys') or us
    roster = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'compute', 'fleet_kit', 'room_lane',
                          'ai_fleet.json')      # 11-01: the AI fleet's one roster (was roster_loop.json, now retired)
    seats = {}
    try:
        paced = bool(json.load(open(roster, encoding='utf-8')).get('pace'))
    except (OSError, ValueError):
        paced = False
    try:
        for rn, agents in (json.load(open(roster, encoding='utf-8')).get('runners') or {}).items():
            for a in agents:
                if a.get('provider') == 'opencode':
                    seats.setdefault(a.get('key'), []).append('runner %s %s' % (rn, a.get('word') or a.get('model')))
    except (OSError, ValueError):
        pass
    out = []
    for name in sorted(k for k in us if k.startswith('OC_KEY')):
        raw = us[name] or {}                       # may be {"usage": {...}} (double-nested) or {"weekly": ...} (single-nested)
        w = raw.get('usage') if isinstance(raw, dict) and 'usage' in raw else raw
        w = (w.get('usage') if isinstance(w, dict) and 'usage' in w else w) or {}   # the second level the old read took too (AUDIT-FIX t_261204213604e1c97a #31); a null inner reads empty
        wk, roll, mon = w.get('weekly') or {}, w.get('rolling') or {}, w.get('monthly') or {}
        if wk.get('percent') is None or not wk.get('resetsAt'):
            continue
        used = int(wk['percent'])
        reset = dt.datetime.fromisoformat(wk['resetsAt'].replace('Z', '+00:00'))
        left_h = max(0.0, (reset - now).total_seconds() / 3600.0)
        mode = 'DONE' if used >= 100 else ('PACED' if paced else ('BURNING' if left_h <= BURN_H else 'OFF'))
        windows = max(1, int(-(-left_h // ROLL_H)))
        row = {'kind': 'opencode', 'account': 'OpenCode Go %s' % name.rsplit('_', 1)[-1], 'key_name': name,
               'who': ', '.join(seats.get(name, [])) or 'no loop seat',
               'weekly_used_pct': used, 'weekly_resets_utc': reset.strftime('%Y-%m-%dT%H:%M:%SZ'), 'mode': mode,
               'why': {'PACED': 'paced by its month: the free DeepSeek V4.1 Flash first, the Go one behind it only inside (100 - used) / days left of the month a day',
                       'DONE': 'the weekly is used up; it starts again at the reset',
                       'BURNING': '%.1f h to the weekly reset and %d%% left: every OpenCode seat of this key runs a Go model' % (left_h, 100 - used),
                       'OFF': '%.1f h to the weekly reset: burn starts %d h before it' % (left_h, BURN_H)}[mode],
               'windows_left': windows, 'budget_per_window_pct': round((100 - used) / windows, 1)}
        if mon.get('percent') is not None:            # THE MONTH binds (the admin 10-24 ~23:30Z: the week is half of it)
            mreset = dt.datetime.fromisoformat(mon['resetsAt'].replace('Z', '+00:00'))
            days = max(1.0, (mreset - now).total_seconds() / 86400.0)
            row.update(monthly_used_pct=int(mon['percent']), monthly_resets_utc=mreset.strftime('%Y-%m-%dT%H:%M:%SZ'),
                       day_allowance_pct=round((100 - float(mon['percent'])) / days, 2))
            r5, rw = GO_REQS['deepseek-v4.1-flash']
            rm = 2 * rw                               # the plan: 5 h = 20 %, week = 50 %, month = 100 % of one pool
            row['deepseek_requests'] = {'per_5h_cap': r5, 'per_week_cap': rw, 'per_month': rm,
                                        'per_day_even': rm // 30, 'per_5h_even': rm * 5 // (30 * 24),
                                        'today_allowed': int(rm * row['day_allowance_pct'] / 100),
                                        'left_this_month': int(rm * (100 - float(mon['percent'])) / 100)}
        if roll.get('percent') is not None:          # the Go plan's rolling window (5 h) is real, so it is sent
            row['five_hour_used_pct'] = int(roll['percent'])
            row['five_hour_resets_utc'] = roll.get('resetsAt', '')[:19] + 'Z'
        out.append(row)
    return {'generated_utc': now.strftime('%Y-%m-%dT%H:%M:%SZ'),
            'rule': PACE_RULE if paced else ('An OpenCode Go key burns in the last %d hours before its weekly reset until it '
                                             'is used to 100%%; its rolling %d-hour window paces it.' % (BURN_H, ROLL_H)),
            'accounts': out}


QWEN_EVERY_S = 600
QWEN_CACHE = os.path.join(HERE, '.qwen_window.json')


def qwen_row(now=None):
    """the Qwen Token Plan's month as a burn row (site 10-24 22:01Z, the admin: "add the qwen and deepseek"): its window is
    the plan's own month (tools/usage_qwen.py plan_part: the reset the plan itself named); its used share is shown only
    in Alibaba's console, so weekly_used_pct is null unless the plan ran out this month (100). Read every 10 minutes."""
    import datetime as dt
    now = now or dt.datetime.now(dt.timezone.utc)
    if now.tzinfo is None:                           # a naive now is UTC too (datetime.now()): the compare with an aware until raised TypeError (CODEX-VERIFY 12-06)
        now = now.replace(tzinfo=dt.timezone.utc)
    pp = None
    try:
        if os.path.exists(QWEN_CACHE) and time.time() - os.path.getmtime(QWEN_CACHE) < QWEN_EVERY_S:
            pp = json.load(open(QWEN_CACHE, encoding='utf-8'))
    except (OSError, ValueError):
        pp = None
    if pp is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import usage_qwen as UQ
        pp = UQ.plan_part() or {}
        json.dump(pp, open(QWEN_CACHE, 'w', encoding='utf-8'))
    if not pp.get('end'):
        return None
    end = dt.datetime.fromisoformat(pp['end'].replace('Z', '+00:00'))
    out = pp.get('ran_out') or {}
    until = dt.datetime.fromisoformat(out['until'].replace('Z', '+00:00')) if out.get('until') else None   # parse the offset timestamp (AUDIT-FIX t_261204213604e1c97a #23)
    if until is not None and until.tzinfo is None:   # a naive stamp is UTC: comparing it with an aware now raised TypeError
        until = until.replace(tzinfo=dt.timezone.utc)
    spent = bool(until) and until > now and out.get('at', '') >= pp.get('start', '')
    left_h = max(0.0, (end - now).total_seconds() / 3600.0)
    mode = 'DONE' if spent else ('BURNING' if left_h <= 24 else 'OFF')
    agents = sorted((pp.get('by_agent') or {}).keys())
    return {'kind': 'qwen', 'account': 'Qwen Token Plan', 'key_name': 'QWEN_API_KEY', 'period': 'month',
            'who': ('the Qwen agents on Hermes: ' + ', '.join(agents)) if agents else 'the Qwen agents on Hermes',
            'weekly_used_pct': 100 if spent else None, 'weekly_resets_utc': end.strftime('%Y-%m-%dT%H:%M:%SZ'), 'mode': mode,
            'why': ('the plan answered that its quota is spent; it resets at the end of its month' if spent else
                    '%.0f h to the plan month\'s reset; its used share is shown only in Alibaba\'s console (our records: '
                    '%d calls, %d M tokens in since %s)' % (left_h, pp.get('calls') or 0, (pp.get('tokens_in') or 0) // 1000000,
                                                            pp.get('start', '?')[:10]))}


def usage_on_disk():
    """the usage meter's own last reading (b4l.key_usage/1: keys -> usage.usage.{rolling,weekly,monthly}), or {}: a live
    round that read NO usage (its data['usage'] is the empty dict of a failed read) must not publish "no Go keys" - on
    12-07 10:48:21Z key-windows carried only Qwen for five minutes, then the same code carried all three Go keys."""
    try:
        with open(os.path.join(USAGE_DIR, 'usage.json'), encoding='utf-8') as f:
            doc = json.load(f)
    except (OSError, ValueError):
        return {}
    return doc if isinstance(doc, dict) else {}


def deepseek_row():
    """DeepSeek's key is pay-per-use: it has no window that resets, and the view still names the plan (mode OFF, with why)"""
    return {'kind': 'deepseek', 'account': 'DeepSeek', 'key_name': 'DEEPSEEK_API_KEY', 'period': 'pay-per-use',
            'who': 'no live seat', 'weekly_used_pct': None, 'weekly_resets_utc': None, 'mode': 'OFF',
            'why': 'pay-per-use: every turn is billed as it is used, so there is no window to burn and no reset to wait on'}


def key_windows(data):
    """every key with a window to burn, in burn-modes' shape: the OpenCode Go keys (weekly), the Qwen Token Plan
    (monthly), and DeepSeek (pay-per-use, mode OFF: named, never burned). A round whose own usage read came back empty
    re-reads the meter's file, so one failed read cannot publish "no Go keys" (12-07 10:48Z, the Burn view 0/10)."""
    doc = oc_weekly(data)
    if not doc['accounts'] and isinstance(data, dict) and 'usage' in data:
        disk = usage_on_disk()
        if disk:
            doc = oc_weekly({'usage': disk})
    for a in doc['accounts']:
        a['period'] = 'week'
    try:
        q = qwen_row()
    except Exception:                                    # noqa: BLE001 (the OpenCode rows still go)
        q = None
    if q:
        doc['accounts'].append(q)
    doc['accounts'].append(deepseek_row())
    if doc['rule'] == PACE_RULE:
        doc['rule'] = PACE_RULE + ' The Qwen Token Plan burns in the last day of its month. DeepSeek is pay-per-use, nothing to burn.'
    else:
        doc['rule'] = ('A key burns in the last day before its window resets until it is used to 100%%: the OpenCode Go keys '
                       'weekly (the last %d hours, paced by their %d-hour window), the Qwen Token Plan monthly. DeepSeek is '
                       'pay-per-use, nothing to burn.' % (BURN_H, ROLL_H))
    return doc


SAME_HASHES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'studies', 'out', 'publish_facts.json')
SAME_MAX_S = 240          # FEEDS-ONE 10-27: an unchanged body still goes once every 2 periods (120 s), so its age proves it alive


def publish_if_new(MC, slug, body, tok, title, now=None, path=SAME_HASHES, max_s=SAME_MAX_S, send=None):
    """publish only when the body's facts changed (feeds_one's strict hash: every time-like key and value out), or when
    the last publish is max_s old. FEEDS-ONE pass 2 (10-27): key-windows wrote 8 times in 24 min, 3 with new facts."""
    import feeds_one as FO
    now = time.time() if now is None else now
    h = FO.facts_hash(body)
    try:
        seen = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError):
        seen = {}
    last = seen.get(slug) or {}
    if last.get('hash') == h and now - float(last.get('at') or 0) < max_s:
        return False
    (send or (lambda *a: hub_send(MC, *a)))(slug, 'reference', 'json', body, tok, title)   # PUBLISH-DEADLINE
    seen[slug] = {'hash': h, 'at': now}
    try:
        json.dump(seen, open(path, 'w', encoding='utf-8'))
    except OSError:
        pass
    return True


def publish_oc_weekly(data):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import model_census as MC
    tok = MC.hub_token()
    if not tok:
        return 'no hub token here'
    body = oc_weekly(data)
    publish_if_new(MC, 'opencode-weekly', json.dumps(body, ensure_ascii=False), tok, 'OpenCode Go weekly windows')
    if data.get('request_meter'):
        publish_if_new(MC, 'request-meter', json.dumps(data['request_meter'], ensure_ascii=False), tok,
                       'Requests per key, hour and day')
    kw = key_windows(data)
    publish_if_new(MC, 'key-windows', json.dumps(kw, ensure_ascii=False), tok, 'Every key window to burn')
    return '%d keys, key-windows %d' % (len(body['accounts']), len(kw['accounts']))


# THE GO PLAN'S OWN TABLE (opencode.ai/docs/go, read 10-24 ~21:58Z; the admin: "your table is lacking because open code
# say in their model plan what are the best value models"): the requests one key's plan buys of a model per 5 hours and
# per week, as the plan estimates them (one dollar pool a key: the 5-hour cap is 20 % of the month, the week 50 %)
GO_REQS = {'glm-5.3-flash': (6320, 15790), 'glm-5.3': (220, 540), 'glm-5.2': (880, 2150), 'kimi-k3.1-pro': (147, 368),
           'kimi-k3': (110, 250), 'kimi-k2.7-code': (1350, 3380), 'longcat-2.0': (11400, 28600), 'step-5-preview': (430, 1070),
           'mimo-v2.6-flash': (30100, 75200), 'mimo-v2.6-pro': (3250, 8150), 'mimo-v2.5': (30100, 75200),
           'mimo-v2.5-pro': (3250, 8150), 'minimax-m3.1-flash': (3880, 9690), 'minimax-m3': (3200, 8000),
           'muse-spark-1.3-contributor': (45300, 113300), 'muse-spark-1.2-contributor': (45300, 113300),
           'qwen3.8-max': (160, 400), 'qwen3.8-flash': (5400, 13500), 'qwen3.7-plus': (4300, 10800),
           'deepseek-v4.1-flash': (34670, 86670), 'deepseek-v4-pro': (1050, 2600), 'hy4-preview': (1350, 3380),
           'hy3': (4300, 10750), 'grok-4.7': (169, 423), 'gpt-6-luna': (4230, 10560), 'gpt-5.6-luna': (2050, 5100),
           'claude-haiku-5-5': (3850, 9620), 'gemini-4-argon': (440, 1080)}


# the retired room request meter's file (no writer since 11-14; RETIRED-BUILDERS 11-23): nothing here reads it, it stays as
# the path live_panels' 'meter' source is checked against (test_live_panels)
METER = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'request_meter.jsonl')


KEY_PROVIDER = (('ORCA_', 'orca'), ('OR_KEY_', 'openrouter'), ('OC_KEY_', 'opencode'), ('NOUS_', 'nous'),
                ('VERCEL_', 'vercel'), ('NVIDIA_', 'nvidia'), ('QWEN_', 'alibaba'), ('DEEPSEEK_', 'deepseek'), ('GEMINI_', 'google'))



LEADER_FILE = os.path.join(ROUTER_HOME, 'leader_deck.json')


def leader_block(every_s=300):
    """THE LEADER'S DECK AND LEDGER (engine 10-29): tools/leader_deck.py's runners, loop variants, seat scores and optimization
    ledger. The deck takes a minute or two (ssh and hub reads), so the feed never builds it: when the file is older than every_s
    it starts `leader_deck.py publish` detached (one at a time, a lock file) and serves the file that is there."""
    lock = LEADER_FILE + '.lock'
    try:
        fresh = time.time() - os.path.getmtime(LEADER_FILE) < every_s
    except OSError:
        fresh = False
    if not fresh:
        try:
            busy = time.time() - os.path.getmtime(lock) < 600
        except OSError:
            busy = False
        if not busy:
            tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leader_deck.py')
            start_detached(lock, [sys.executable, '-X', 'utf8', tool, 'publish'])
    return json.load(open(LEADER_FILE, encoding='utf-8'))


# OPT-FROM-LANDINGS (row t_26112617284243d9fe; engine's DM 85773): the page's "Optimizations found" table reads what actually
# LANDED instead of the hand-fed OPTIMIZATIONS.jsonl, whose two machine writers (fleet_doctor, fleet_orchestrator) stopped on
# 11-13/14 and which nothing has fed since. Source: ~/B4L/agents/engine/records/land_events.jsonl - engine_autoland writes one
# line per land - read as one row per BRANCH for the last 7 days, with the page showing the newest first. Each has its subject from
# `git log origin/master` (the first line: every engine commit names the fault and the fix), the agent and the local time.
# NOTHING is appended to the old file: it stays as history, and the page's source is re-pointed in live_panels to land_events.
LAND_EVENTS = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'records', 'land_events.jsonl')
LAND_DAYS = 7
LAND_SUBJECTS_N = 800            # git log origin/master lines read for the subjects (one read a round)


def landings(events, subjects, now, days=LAND_DAYS):
    """the panel's rows for the last `days` of LANDED lines (pure): newest landing per branch, oldest first for quiet(), in the shape the table
    already draws ({id, at, kind, what, evidence, status}); `subjects` maps sha[:8] -> the commit's first line. A landing
    whose subject is not in it still shows (its branch names it), never dropped silently."""
    out, seen = [], set()
    for e in reversed(list(events or [])):                  # the file is oldest-first: read it newest-first here
        if not isinstance(e, dict) or str(e.get('kind') or '').upper() != 'LANDED':
            continue
        t = _epoch_of(e.get('at'))
        if not t or now - t > days * 86400:
            continue
        branch = str(e.get('branch') or '').strip()
        if not branch or branch in seen:
            continue
        sha = str(e.get('sha') or '')
        subj = str((subjects or {}).get(sha[:8]) or '').strip()
        if subj.lower().startswith('merge '):
            continue                                            # a merge line names no fault: that branch's own landing does
        seen.add(branch)
        out.append({'id': sha[:8] or branch, 'at': _iso(t), 'kind': 'tool',
                    'what': subj or ('landed %s' % branch),
                    'evidence': '%s | %s | %s' % (branch, str(e.get('agent') or '?'), sha[:8]),
                    'status': 'applied'})
    out.reverse()                                                 # quiet() keeps the newest rows from the end
    return out


def landings_rows(now=None, path=None):
    """the rows of the real land_events file + git log origin/master; never raises (an unread source is no rows, never the
    old ledger's ghost)"""
    now = time.time() if now is None else now
    path = path or LAND_EVENTS
    try:
        ev = [json.loads(ln) for ln in open(path, encoding='utf-8') if ln.strip()][-4000:]
    except (OSError, ValueError):
        ev = []
    subjects = {}
    if ev:
        try:
            p = subprocess.run(['git', '-C', REPO, 'log', '-n', str(LAND_SUBJECTS_N), '--format=%H %s', 'origin/master'],
                               capture_output=True, text=True, timeout=60)
            for ln in (p.stdout or '').splitlines():
                h, _, s = ln.partition(' ')
                subjects[h[:8]] = s.strip()
        except (OSError, subprocess.SubprocessError):
            subjects = {}
    return landings(ev, subjects, now)


# Each provider's cap as the provider states it or as our own keys met it (engine 10-26). 'how': documented = the
# provider's own words; measured = what our keys hit (the 429 text, the reset time); none seen = no limit hit yet.
CAPS = {
    'openrouter': {'per_key_day': 1000, 'per_key_min': 20, 'how': 'measured',   # DAY-CAP-RULE: the ':free' ids' day only
                   'said': '1,000 free calls a day a key on the ids ending in ":free" (429 "free-models-per-day-high-balance", '
                           'resets 00:00 UTC), 20 a minute; stealth: no daily cap'},
    'opencode': {'per_key_day': None, 'how': 'none seen',
                 'said': 'free old gate models: no limit hit in 24 h on any key (up to 609 calls in one hour)'},
    'nous': {'per_key_day': None, 'how': 'measured',   # LIVE-TRUE: a 10-26 reading of the runners' free calls, dated so it is not read as today's
             'said': 'read 10-26 on the runner seats (free models, not the paid credits forge uses now): a limit in about 9 of 24 hours, about 85 an hour'},
    'vercel': {'per_key_day': None, 'how': 'measured', 'said': 'daily cap on some free models (resets 00:00 UTC); stealth models need bought credits'},
    'orca': {'per_key_day': None, 'how': 'measured', 'said': '$6 free credit an account on orca/dub; free models hit a limit some hours'},
    'nvidia': {'per_key_min': 40, 'per_key_day': 57600, 'how': 'documented', 'said': '40 calls a minute a key'},
}


VAULT_NAMES = os.path.join(ROUTER_HOME, 'vault_key_names.json')
KEY_PREFIX = (('ORCA_', 'orca'), ('OR_KEY_', 'openrouter'), ('OC_KEY_', 'opencode'), ('OPENCODE_', 'opencode'), ('NOUS_', 'nous'),
              ('VERCEL_', 'vercel'), ('NVIDIA_API_KEY', 'nvidia'), ('NVIDIA_KEY_', 'nvidia'))


def vault_provider_names(every_s=3600):
    """the model-provider key NAMES in the vault (never a value), read at most once an hour"""
    try:
        if time.time() - os.path.getmtime(VAULT_NAMES) < every_s:
            return json.load(open(VAULT_NAMES, encoding='utf-8'))
    except (OSError, ValueError):
        pass
    import vault_keys as V
    got = sorted(n for n in V.names() if any(n.startswith(p if isinstance(p, str) else p[0]) for p in KEY_PREFIX))   # KEY_PREFIX entries may be (prefix, provider) tuples or bare prefix strings (AUDIT-FIX t_261204213604e1c97a #27)
    json.dump(got, open(VAULT_NAMES, 'w', encoding='utf-8'))
    return got


def key_table(meter, vault=None, roster=None, names_map=None):
    """the admin 11-02 ("you dont use all our keys"): every provider key the vault or the roster knows, by its set name when it
    has one, with its seats in the roster and its calls from the meter. A key with no seat, or seats and no call, says so."""
    import fleet_budget as FB
    import vault_keys as V
    roster = FB.roster_keys() if roster is None else roster
    names_map = V.load_names_map() if names_map is None else names_map
    vault = vault_provider_names() if vault is None else vault
    set_of = {v: k for k, v in (names_map or {}).items()}
    names = set(roster) | set(meter) | {set_of.get(n, n) for n in vault}
    rows = []
    for k in sorted(names):
        m = meter.get(k) or {}
        prov = (roster.get(k) or {}).get('provider') or m.get('provider') or next(
            (p for pre, p in KEY_PREFIX if (names_map.get(k) or k).startswith(pre)), '?')
        seats = (roster.get(k) or {}).get('seats', 0)
        c24 = m.get('last_24h', 0)
        # T68 (AUDIT-FIX t_261207233547702492): roster seats and meter calls are separate facts - a key called
        # without a roster seat must not read 'never used' when the meter recorded its calls.
        state = ('in use' if seats and c24 else
                 'seats but no call in 24 h' if seats else
                 'no seat but called in 24 h' if c24 else
                 'no seat: never used')
        rows.append({'key': k, 'provider': prov, 'seats': seats, 'in_vault': (names_map.get(k) or k) in vault,
                     'last_hour': m.get('last_hour', 0), 'last_24h': c24, 'busiest_hour': m.get('busiest_hour', 0), 'state': state})
    return rows


PHONE_WORD_MAX_S = 3600                         # a phone's presence word older than this says nothing about the key it uses now
_ROUTES = {}


def phone_routes(ttl=600):
    """site's published route table (free-route.json routes), read at most every `ttl` s; [] when it cannot be read"""
    if _ROUTES.get('v') is not None and time.time() - _ROUTES.get('t', 0) < ttl:
        return _ROUTES['v']
    import net_retry as NR                           # NET-BLIP-SWEEP: a link error is not "no routes"
    try:
        v = (json.loads((NR.retry_once(_hub().call, '/api/artifacts/read?rel=site/current/data/free-route.json') or {}).get('body') or '{}')).get('routes') or []
    except Exception as e:                           # noqa: BLE001 (no read: the phones stay out of the key map)
        if NR.is_network_error(e) and _ROUTES.get('v') is not None:
            return _ROUTES['v']                      # the link failed: keep the last table read (its age is _ROUTES['t']), never drop the phones
        return []
    if v:                                                # an empty table is not kept: the next publish is read at once
        _ROUTES.update(t=time.time(), v=v)
    return v


def phone_seat_keys(devices=None, routes=None, now=None):
    """PROVIDERS-TRUTH (engine 11-19, the admin: "you think we have 4 providers?"): the key NAME each phone calls with now, from
    the phone's OWN presence model word ('<model> . <PROVIDER> . <slot>', the hub's devices route) read against the route
    table (site's free-route.json). A phone whose word is unread, stale (older than PHONE_WORD_MAX_S), names no provider or
    names a provider whose key the routes do not fix is left out - never OC_KEY_A1 by default (the app's route changed to
    NVIDIA and OpenRouter and the constant said Go plan)."""
    import agent_calls as AC
    now = time.time() if now is None else float(now)
    try:
        devs = round_once('world_devices', world_devices) if devices is None else devices   # AUDIT-M30: the round's read
    except Exception:                                # noqa: BLE001
        return {}
    T = AC.route_table(round_once('phone_routes', phone_routes) if routes is None else routes)
    out = {}
    for name, d in (devs or {}).items():
        if not str(name).startswith('phone_') or not isinstance(d, dict):
            continue
        try:
            fresh = now - float(d.get('model_at')) <= PHONE_WORD_MAX_S
        except (TypeError, ValueError):
            fresh = False
        key = AC.word_key(AC.parse_word(d.get('model')), T) if fresh else ''
        if key and key != 'OC_KEY_A1':   # the default from word_key is not a valid key: leave the phone out (AUDIT-FIX t_261204213604e1c97a #24)
            out[str(name)] = key
    return out


def live_seat_keys(now=None, devices=None, routes=None, agent_calls=None):
    """KEYS-LIVE (engine 11-19 06:2xZ, the admin: the Burn tab's 'calls in 24 h' and 'agents on it' were 0 on every key):
    the key each LIVE seat calls with now, from its own config: atlas on QWEN_API_KEY (its Alibaba token plan); forge on the
    key its own latest calls name in agent_calls (LIVE-TRUE forge-provider-by-clock: the old hour rule said OC_KEY_A1 / 
    DEEPSEEK_API_KEY while its dsh log said Nous); the phones from their own presence word (phone_seat_keys, PROVIDERS-TRUTH).
    A seat whose key name is not read here is left out, never guessed."""
    out = {'atlas': 'QWEN_API_KEY'}
    fk = next((a.get('by_key') or {} for a in (agent_calls or {}).get('agents') or [] if a.get('agent') == 'forge'), {})
    fk = sorted(((int(v.get('this_hour') or 0), int(v.get('requests_24h') or 0), k) for k, v in fk.items() if k), reverse=True)
    if fk:
        out['forge'] = fk[0][2]
    out.update(phone_seat_keys(devices, routes, now))
    return out


def key_table_live(rows, agent_calls=None, phone_calls=None, seat_keys=None, now=None):
    """the key table with its LIVE seats and calls: 'seats' = live seats on the key, 'last_hour' / 'last_24h' = their calls
    (site's per-agent counts, the phones' door counts), None where no live counter covers the key - the old room roster
    and room meter were retired 11-14 and read 0 everywhere, which looked measured."""
    seat_keys = live_seat_keys(now, agent_calls=agent_calls) if seat_keys is None else seat_keys
    per = {}
    # PROVIDERS-TRUTH: a phone's calls are in agent_calls by the key each call used (its rows), so they count on THOSE keys; the
    # seat map and the door total below would put all of a phone's calls on the one key its last call named. LIVE-TRUE: the
    # same for every agent whose rows name their keys (forge's 24 h is spread over Nous, the Go plan and DeepSeek)
    row_phones = {a.get('agent') for a in (agent_calls or {}).get('agents') or [] if a.get('by_key')}
    for a in (agent_calls or {}).get('agents') or []:
        if a.get('agent') in row_phones:
            for k, v in (a.get('by_key') or {}).items():
                o = per.setdefault(k, {'h': 0, 'd': 0, 'seats': set()})
                o['h'] += int(v.get('this_hour') or 0)
                o['d'] += int(v.get('requests_24h') or 0)
                o['seats'].add(a.get('agent'))
            continue
        k = seat_keys.get(_seat_current(a.get('agent')) if '_seat_current' in globals() else a.get('agent'))
        if k:
            o = per.setdefault(k, {'h': 0, 'd': 0, 'seats': set()})
            o['h'] += int(a.get('this_hour') or 0)
            o['d'] += int(a.get('requests_24h') or 0)
            o['seats'].add(a.get('agent'))
    for ph, n in (phone_calls or {}).items():
        k = seat_keys.get(ph)
        if k and ph not in row_phones:
            o = per.setdefault(k, {'h': 0, 'd': None, 'seats': set()})
            o['h'] += int(n or 0)
            o['seats'].add(ph)
    live = {}
    for sn, k in seat_keys.items():
        live.setdefault(k, set()).add(sn)
    out = []
    for r in rows or []:
        k = r.get('key')
        seats = sorted(live.get(k) or [])
        m = per.get(k)
        r = dict(r, seats=len(seats), seat_names=seats, last_hour=(m or {}).get('h') if m else None,
                 last_24h=(m or {}).get('d') if m else None)
        r['state'] = ('in use' if m and m.get('h') else 'live seat, no call this hour' if seats and m
                      else 'live seat, calls not counted here' if seats else 'no live seat')
        r['calls_from'] = 'site agent_calls + the phones\' door counts' if m else ''
        out.append(r)
    known = {r.get('key') for r in out}
    for k in sorted(set(live) - known):
        m = per.get(k) or {}
        out.append({'key': k, 'provider': next((pv for pre, pv in KEY_PROVIDER if str(k).startswith(pre)), '?'), 'seats': len(live[k]),
                    'seat_names': sorted(live[k]), 'in_vault': None,
                    'last_hour': m.get('h'), 'last_24h': m.get('d'), 'busiest_hour': None,
                    'state': 'in use' if m.get('h') else 'live seat, calls not counted here'})
    return out


def _hour_keys(agent_calls):
    """the calls file's own 24 hour labels, oldest first, from its `at` ('YYYY-MM-DDTHH'); [] when it has none"""
    import datetime as _dt
    at = str((agent_calls or {}).get('at') or '')
    try:
        t = _dt.datetime.strptime(at[:13], '%Y-%m-%dT%H')
    except ValueError:
        return []
    return [(t - _dt.timedelta(hours=h)).strftime('%Y-%m-%dT%H') for h in range(23, -1, -1)]


def _meter_hours(bh):
    """the meter fields of one by_hour list (the 24 hour labels oldest first, the CURRENT hour last).

    `last_hour` is the last COMPLETE hour - the bucket before the hour in progress - because that is what
    agent_calls_block's own `last_hour` means (its 'this_hour' is by_hour[-1]), and provider_limits adds a key's calls and
    a keyless seat's calls into ONE number per provider: mixing the completed hour with the hour in progress there would be
    a silent lie on every provider card. DECIDED on PROVIDER-TABLES-3 #1 (row t_2611271840411e7094): match the block, not
    the row's first draft, which had counted the hour in progress."""
    bh = [int(x or 0) for x in (bh or [])]
    busy = sorted(x for x in bh if x > 0)
    return {'last_hour': bh[-2] if len(bh) >= 2 else 0, 'last_24h': sum(bh), 'busiest_hour': max(bh) if bh else 0,
            'by_hour': bh, 'hours_seen': len(busy),
            'steady_per_hour': busy[len(busy) // 2] if busy else None}


def _meter_of(rows, hours):
    """the meter fields of one key's (or one provider's) rows over the file's 24 hour labels"""
    where = {h: i for i, h in enumerate(hours)}
    bh = [0] * 24
    for r in rows or []:
        i = where.get(str(r.get('hour') or ''))
        if i is not None:
            bh[i] += int(r.get('requests') or 0)
    return _meter_hours(bh)


def calls_meter(agent_calls):
    """LIVE-DEAD-SECTIONS (engine_helper 11-23, row t_26112318454859f3d4): {key: {provider, last_hour, last_24h, busiest_hour, by_hour,
    hours_seen, hours_with_a_limit, steady_per_hour, month_pct_now, month_pct_24h}} - the fields the room meter gave, counted
    live. A limit hit and the Go month % are not in the calls file: None (not measured), never 0.

    PROVIDER-TABLES-3 #1 (row t_2611271840411e7094, measured 11-27 18:4xZ and 23:2xZ): two things, and only the second is
    this function's own fault. (1) The page does NOT hand this function the raw file: `data['agent_calls']` is
    agent_calls_block()'s output, which carries a `keys` list, so the key table itself was never empty. (2) What IS missing
    there are the calls of a seat with NO key name - every Hermes seat logs the model and the provider, not the vault key
    (`key: ''`): `keys` holds one lumped `''` entry for ALL of them, naming ONE provider (measured: 2,359 calls under
    'nvidia' whose rows were nvidia + openrouter + vercel + orca), and this function skipped that entry, so a provider living
    only on keyless calls (openrouter, vercel) read 0 calls in provider_limits. Those calls are counted per provider by
    keyless_calls, never as a key here - a key table must not invent a key. (3) A raw calls file (no `keys`) is read from its
    `rows`, so a reader that is handed the file rather than the block still counts; a `keys` list reads exactly as before."""
    out = {}
    keys = (agent_calls or {}).get('keys')
    if keys:                                             # the shape this read before: unchanged, field for field
        for k in keys:
            if not isinstance(k, dict) or not k.get('key'):
                continue
            bh = [int(x or 0) for x in (k.get('by_hour') or [])]
            busy = sorted(x for x in bh if x > 0)
            out[k['key']] = {'provider': k.get('provider'), 'last_hour': int(k.get('last_hour') or 0),
                             'last_24h': int(k.get('requests_24h') or 0), 'busiest_hour': max(bh) if bh else 0,
                             'by_hour': bh, 'hours_seen': len(bh), 'hours_with_a_limit': None,
                             'steady_per_hour': busy[len(busy) // 2] if busy else None,
                             'month_pct_now': None, 'month_pct_24h': None}
            if isinstance(k.get('models'), dict) and k['models']:
                out[k['key']]['models'] = dict(k['models'])     # DAY-CAP-RULE: provider_limits counts the ':free' ones
        return out
    hours = _hour_keys(agent_calls)
    if not hours:
        return out
    by_key = {}
    for r in (agent_calls or {}).get('rows') or []:
        if not isinstance(r, dict) or not str(r.get('key') or '').strip():
            continue
        got = by_key.setdefault(str(r['key']), {'provider': None, 'rows': []})
        got['rows'].append(r)
        got['provider'] = got['provider'] or r.get('provider')
    for k, got in by_key.items():
        m = _meter_of(got['rows'], hours)
        m.update({'provider': got.get('provider'), 'hours_with_a_limit': None, 'month_pct_now': None,
                  'month_pct_24h': None})
        ms = _models_of(got['rows'], hours)
        if ms:
            m['models'] = ms                                # DAY-CAP-RULE: provider_limits counts the ':free' ones
        out[k] = m
    return out


def _models_of(rows, hours):
    """{model: calls} of rows inside the file's 24 hour labels (DAY-CAP-RULE: the split a provider's day cap needs)"""
    where = set(hours or ())
    out = {}
    for r in rows or []:
        if str(r.get('hour') or '') in where and r.get('model'):
            out[str(r['model'])] = out.get(str(r['model']), 0) + int(r.get('requests') or 0)
    return out


def keyless_calls(agent_calls):
    """PROVIDER-TABLES-3 #1: {provider: meter} for the model calls a seat made with NO key name - the Hermes seats log the
    model and the provider, not the vault key (`key: ''`). Those calls are real and must count on their provider, but they
    must not become a key row: provider_limits adds them, key_table never sees them. The meter shape is calls_meter's.

    TWO SHAPES, because both reach this function: agent_calls_block()'s `keyless` ({provider: by_hour} - the page's own
    input, split per provider by the block) and a raw calls file's `rows`. The block's single `''` key entry is NOT a
    substitute for either: it sums every keyless call under one provider name (measured 11-27 23:2xZ: 2,359 under 'nvidia'
    whose rows were nvidia + openrouter + vercel + orca), which is the misattribution this row exists to kill."""
    out = {}
    kl = (agent_calls or {}).get('keyless')
    klm = (agent_calls or {}).get('keyless_models') or {}
    if isinstance(kl, dict) and kl:                      # the page's path: the block already split them per provider
        for prov, by in kl.items():
            if str(prov or '').strip():
                out[str(prov)] = _meter_hours(by)
                if isinstance(klm.get(prov), dict) and klm[prov]:
                    out[str(prov)]['models'] = dict(klm[prov])   # DAY-CAP-RULE: provider_limits counts the ':free' ones
        return out
    hours = _hour_keys(agent_calls)
    if not hours:
        return out
    by_prov = {}
    for r in (agent_calls or {}).get('rows') or []:
        if not isinstance(r, dict) or str(r.get('key') or '').strip():
            continue
        prov = str(r.get('provider') or '').strip()
        if prov:
            by_prov.setdefault(prov, []).append(r)
    for prov, rows in by_prov.items():
        out[prov] = _meter_of(rows, hours)
        ms = _models_of(rows, hours)
        if ms:
            out[prov]['models'] = ms                        # DAY-CAP-RULE: provider_limits counts the ':free' ones
    return out


def _day_calls(p, v):
    """DAY-CAP-RULE (the admin 12-08): of one meter entry's 24 h calls, the ones its provider's day cap binds - only those on a
    model tools/day_cap.py names day-capped when the entry carries its models (OpenRouter: the ':free' ids; a stealth route's
    calls never spend the day), else all of them (no split known)"""
    import day_cap as DC
    ms = v.get('models')
    if not isinstance(ms, dict) or not ms:
        return v.get('last_24h') or 0
    return sum(int(n or 0) for mdl, n in ms.items() if DC.day_capped(p, mdl))


def provider_limits(meter, keyless=None):
    """per provider: its keys, our calls (last hour, 24 h; room tool calls, a lower bound of the model calls), the busiest
    hour, hours with a limit, and our NEED at today's pace (an hour, a day, a week, a month) against its CAP a day.

    PROVIDER-TABLES-3 #1 (row t_2611271840411e7094): `keyless` is keyless_calls()' {provider: meter} - the calls a seat made
    with no key name (every Hermes seat). They are added to the provider's counts and are NOT counted as a key, so `keys`,
    cap_day and use_of_cap stay honest. For a keyless-only provider, the daily cap and limit hours are unmeasured."""
    out = {}
    day_n = {}                                          # DAY-CAP-RULE: {provider: the 24 h calls its day cap binds}
    for k, v in (meter or {}).items():
        p = v.get('provider') or next((pv for pre, pv in KEY_PROVIDER if k.startswith(pre)), '?')
        o = out.setdefault(p, {'keys': 0, 'last_hour': 0, 'last_24h': 0, 'busiest_hour': 0, 'limit_hours': 0, 'steady': 0})
        o['keys'] += 1
        o['last_hour'] += v.get('last_hour') or 0
        o['last_24h'] += v.get('last_24h') or 0
        day_n[p] = day_n.get(p, 0) + _day_calls(p, v)
        o['busiest_hour'] = max(o['busiest_hour'], v.get('busiest_hour') or 0)
        lh = v.get('hours_with_a_limit')               # None: the calls file has no limit hits (not measured, never 0)
        o['limit_hours'] = None if lh is None and not o['limit_hours'] else max(o['limit_hours'] or 0, lh or 0)
        o['steady'] += v.get('steady_per_hour') or 0
        bh = v.get('by_hour') or [0] * 24
        o['by_hour'] = [a + b for a, b in zip(o.get('by_hour') or [0] * 24, bh)]
    for p, v in (keyless or {}).items():
        o = out.setdefault(p, {'keys': 0, 'last_hour': 0, 'last_24h': 0, 'busiest_hour': 0, 'limit_hours': None, 'steady': 0})
        o['last_hour'] += v.get('last_hour') or 0
        o['last_24h'] += v.get('last_24h') or 0
        day_n[p] = day_n.get(p, 0) + _day_calls(p, v)
        o['busiest_hour'] = max(o['busiest_hour'], v.get('busiest_hour') or 0)
        o['steady'] += v.get('steady_per_hour') or 0
        bh = v.get('by_hour') or [0] * 24
        o['by_hour'] = [a + b for a, b in zip(o.get('by_hour') or [0] * 24, bh)]
    for p, o in out.items():
        cap = CAPS.get(p, {})
        d = o['last_24h']
        o.update({'need_hour': round(d / 24), 'need_day': d, 'need_week': d * 7, 'need_month': d * 30, 'how': cap.get('how', 'unknown'),
                  'said': cap.get('said', ''), 'cap_day': cap['per_key_day'] * o['keys'] if o['keys'] and cap.get('per_key_day') else None})
        # DAY-CAP-RULE (the admin 12-08): the day cap's share counts only the calls it binds - a stealth-heavy OpenRouter key
        # is never shown as spent; the calls no day cap binds are named apart (only when there are some)
        dn = min(d, day_n.get(p, d))
        if dn < d:
            o['no_day_cap_24h'] = d - dn
        o['use_of_cap'] = round(100.0 * dn / o['cap_day']) if o['cap_day'] else None
    return out


def model_calls(data):
    """our own calls today per (provider, model), from the router's per-key counts ('KEY NAME|model id': calls); every key
    of one provider summed, so a model's row says how hard the fleet leans on that provider's copy of it"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from model_census import norm
    keys, out = data.get('keys') or {}, {}
    for k, v in (data.get('slot_calls') or {}).items():
        kn, _, model = str(k).partition('|')
        if not model or not isinstance(v, (int, float)):
            continue
        prov = (keys.get(kn) or {}).get('provider') or next((p for pre, p in KEY_PROVIDER if kn.startswith(pre)), None)
        if model.startswith('opencode-go/'):
            prov = 'opencode-go'
        out[(prov, norm(model))] = out.get((prov, norm(model)), 0) + int(v)
    return out


# LIVE-TRUE usage-door-missing-claude-qwen (engine 11-19 14:2xZ): the usage-door table listed only usage.json's 17 keys, so the
# Claude account - whose weekly window burn_modes reads from the account's own usage endpoint every 10 minutes - had no
# row. burn_modes keeps that reading in BURN_PACE (one line a run: masked account, weekly used %, reset); it goes into the
# usage reading under the calls file's key name for that account, matched through the same config folders, never guessed.
BURN_PACE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'burn_pace.jsonl')
CLAUDE_DOOR_MAX_S = 3 * 3600           # an older weekly reading says nothing about now


def claude_door(usage, pace_log=None, now=None, labels=None):
    """the usage reading with each Claude account's weekly window added as keys[<CLAUDE_ACCOUNT_x>] (provider anthropic).
    labels: {masked account label: key name}, built from agent_calls.claude_account_labels and burn_modes.account_label of
    the same folders; the masked label is only matched, never written."""
    import agent_calls as AC
    now = time.time() if now is None else now
    if labels is None:
        import burn_modes as BM
        labels = {}
        for h, key in AC.claude_account_labels().items():
            m = BM.account_label(os.path.join(AC.HOME, h))
            if m and m != '?':
                labels.setdefault(m, key)
    last, hist = {}, {}
    try:
        for ln in open(pace_log or BURN_PACE, encoding='utf-8'):
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if isinstance(r, dict) and r.get('account') in labels and r.get('used') is not None:
                last[r['account']] = r                   # the log is in time order: an account's last line is its reading
                hist.setdefault(r['account'], []).append(r)
    except OSError:
        return usage
    out = dict(usage or {})
    keys = dict(out.get('keys') or {})
    for acct, r in last.items():
        try:
            t = float(r.get('t'))
        except (TypeError, ValueError):
            continue
        if now - t > CLAUDE_DOOR_MAX_S:
            continue
        wk = {'percent': r['used'], 'resetsAt': r.get('reset')}
        wk.update(burn_rate(hist.get(acct) or [], r, now))   # BURN-RATE-FEED: the pace the admin asked to see
        keys[labels[acct]] = {'provider': 'anthropic', 'door': 'burn_modes (the account\'s usage endpoint)', 'state': 'read',
                              'read_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t)),
                              'usage': {'usage': {'weekly': wk}}}
    out['keys'] = keys
    return out


def _reset_s(s):
    """a weekly reset string ('2026-11-29T05:00Z') as epoch seconds, None when it is not one"""
    try:
        return calendar.timegm(time.strptime(str(s)[:16], '%Y-%m-%dT%H:%M'))
    except (TypeError, ValueError):
        return None


def burn_rate(rows, newest, now, window_s=3600, min_span_s=1800):
    """BURN-RATE-FEED (engine 11-28 3:5x AM local; the admin 1:59 AM: "build a tool that help you measure how much you burn in an
    hour"): {'rate_per_h': weekly points used per hour over about the last hour, 'need_per_h': the points per hour that use the
    rest of the week by its reset} from burn_modes' own readings (pure). The rate compares the newest reading with the oldest one
    of the same week inside window_s, and needs at least min_span_s between them (a shorter span says nothing); a reading of
    another week (the reset moved) never counts."""
    out = {}
    try:
        t1, u1, reset = float(newest['t']), float(newest['used']), newest.get('reset')
    except (KeyError, TypeError, ValueError):
        return out
    # REVIEW-8 (11-28, replayed on 130 real readings): burn_modes writes one week's reset as '05:00Z' or '04:59Z' by turns, so
    # an exact string match dropped same-week readings and rate_per_h was missing on 16 of 130 rounds. Resets within an hour
    # are the same week; a new week moves the reset by about 7 days.
    r1 = _reset_s(reset)
    same = [x for x in rows if (x.get('reset') == reset or (r1 is not None and _reset_s(x.get('reset')) is not None
                                                            and abs(_reset_s(x.get('reset')) - r1) <= 3600))
            and x.get('used') is not None and t1 - float(x.get('t') or 0) <= window_s]
    if same:
        same = sorted(same, key=lambda x: float(x.get('t') or 0))   # oldest same-week reading first (AUDIT-FIX t_261204213604e1c97a #29)
        t0, u0 = float(same[0]['t']), float(same[0]['used'])
        if t1 - t0 >= min_span_s:
            out['rate_per_h'] = round((u1 - u0) / ((t1 - t0) / 3600.0), 2)
    try:
        left_h = (calendar.timegm(time.strptime(str(reset)[:16], '%Y-%m-%dT%H:%M')) - now) / 3600.0
    except (TypeError, ValueError):
        left_h = None
    if left_h and left_h > 0:
        out['need_per_h'] = round(max(0.0, 100.0 - u1) / left_h, 2)
        out['hours_left'] = round(left_h, 1)
    return out


def provider_doors(usage):
    """LIVE-TRUE limits-hardcoded-caps (engine 11-19 14:2xZ): the provider cards' limit came only from CAPS, a table of 10-26
    with no anthropic, alibaba or deepseek and an 'opencode' that never matched 'opencode-go', so every card read 'unknown'
    while the Go keys' and the Claude account's doors were read every 10 minutes. -> {provider: {used_pct, window, resets,
    key, keys, how: 'door'}}: the month where a key's door has one (the Go plan), else the week (the Claude account), and
    of those the key furthest used (the card's worst case); 'keys' = the keys with a reading. A provider with no door
    reading is not listed (its card keeps saying so)."""
    got = {}
    for k, v in ((usage or {}).get('keys') or {}).items():
        u = v.get('usage') if isinstance(v, dict) else None
        g = u.get('usage') if isinstance(u, dict) else None
        if not isinstance(g, dict):
            continue
        for rank, (win, name) in enumerate((('monthly', 'month'), ('weekly', 'week'))):
            w = g.get(win)
            if isinstance(w, dict) and isinstance(w.get('percent'), (int, float)):
                got.setdefault(v.get('provider') or '?', []).append((rank, -w['percent'], k, name, w.get('resetsAt')))
                break
    out = {}
    for p, xs in got.items():
        rank, neg, k, name, reset = min(xs)
        out[p] = {'used_pct': -neg, 'window': name, 'resets': reset, 'key': k, 'keys': len(xs),   # all keys with a reading (AUDIT-FIX t_261204213604e1c97a #33)
                  'how': 'door'}
    return out


# LIVE-TRUE go-pace-panel-empty (engine 11-19 14:2xZ): the page's Go plan panel said "nothing writes the Go plan pacing"
# while agent_ctl paces every Go key each day (_go_pace, agent_ctl.py:1773): its day file forge_go_day.json holds the
# day's start month % per key, and the usage door the month now. go_pace_day redoes that arithmetic READ ONLY (agent_ctl
# owns and seeds the day file; the feed never writes it). GO_SLACK_H and GO_STALE_S are agent_ctl's own values.
GO_DAY = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter', 'forge_go_day.json')
GO_SLACK_H = 1.0
GO_STALE_S = 3 * 3600


def go_pace_day(usage, day_file=None, now=None):
    """{day, keys: {OC_KEY: {month, reset, week, start, today, allow, due, over, over_whole}}, written, stale}: used today =
    month now - month at the day's start; the day's share (allow) = (100 - start) / days to the month's reset; due by now =
    allow x (the UTC day's fraction + GO_SLACK_H h); over = used >= due (agent_ctl's gate), over_whole = used >= allow.
    A key with no start for TODAY says start None (never 0 as if measured)."""
    import calendar
    now = time.time() if now is None else now
    today = time.strftime('%Y-%m-%d', time.gmtime(now))
    try:
        day = json.load(open(day_file or GO_DAY, encoding='utf-8')) or {}
    except (OSError, ValueError):
        day = {}
    start = (day.get('start') or {}) if day.get('day') == today else {}
    ts = lambda s: calendar.timegm(time.strptime(str(s)[:19], '%Y-%m-%dT%H:%M:%S'))   # noqa: E731
    try:
        stale = now - ts((usage or {}).get('written') or (usage or {}).get('at')) > GO_STALE_S
    except (TypeError, ValueError):
        stale = True
    out = {}
    for k, v in sorted(((usage or {}).get('keys') or {}).items()):
        u = v.get('usage') if k.startswith('OC_KEY') and isinstance(v, dict) else None
        g = u.get('usage') if isinstance(u, dict) else None
        mo = (g.get('monthly') if isinstance(g, dict) else None) or {}
        try:
            pct, reset = float(mo['percent']), ts(mo['resetsAt'])
        except (KeyError, TypeError, ValueError):
            continue
        row = {'month': pct, 'reset': str(mo['resetsAt'])[:19], 'week': (g.get('weekly') or {}).get('percent'),
               'start': None, 'today': None, 'allow': None, 'due': None, 'over': None, 'over_whole': None}
        if k in start:
            s0 = float(start[k])
            allow = max(0.0, (100.0 - s0) / max(1.0, (reset - now) / 86400.0))
            due = allow * ((now % 86400) / 86400.0 + GO_SLACK_H / 24.0)
            used = pct - s0
            row.update(start=s0, today=round(used, 1), allow=round(allow, 2), due=round(due, 2), over=used >= due,
                       over_whole=used >= allow)
        out[k] = row
    return {'day': day.get('day'), 'today': today, 'keys': out, 'written': (usage or {}).get('written'), 'stale': stale,
            'source': "agent_ctl._go_pace's arithmetic on forge_go_day.json and the usage door, read only"}


def go_pace_block(usage):
    """RETIRED with seat_keeper 11-01 and not called (the page's go_pace is go_pace_day above).
    THE GO PLAN'S PACE (tools/seat_keeper.py; the admin 10-26: keep the Go plans' weekly and monthly): each OpenCode key's
    month used, what it used today, what today allows ((left) / (days left)), and whether its Go DeepSeek stands behind
    the free one ('go') or not ('free')"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import seat_keeper as SK
    try:
        day = json.load(open(SK.PACE_DAY, encoding='utf-8'))
    except (OSError, ValueError):
        day = {}
    out = {}
    for k in sorted((usage.get('keys') or {})):
        mo = SK.month_of(usage, k) if k.startswith('OC_KEY') else None
        if not mo:
            continue
        g = ((((usage['keys'][k] or {}).get('usage') or {}).get('usage')) or {})
        start = (day.get('start') or {}).get(k, mo[0])
        out[k] = {'month': mo[0], 'reset': mo[1][:19], 'today': round(mo[0] - start, 1),
                  'allow': round(SK.allowance(start, mo[1]), 2), 'want': (day.get('want') or {}).get(k),
                  'week': (g.get('weekly') or {}).get('percent'), 'rolling': (g.get('rolling') or {}).get('percent')}
    return {'day': day.get('day'), 'keys': out, 'free_model': SK.PACE_FREE, 'go_model': SK.PACE_MODEL}


def gain_block():
    """THE GAIN (11-03, the admin: "20k api calls in 1 hours but i see no improvment?"): what the fleet's work changed in the
    strategy, offline. The hunter's best holdout per coin (scoreboard.json, autopilot), the invent screen's counts and
    winners (tools/invent_screen.py), and the master builder's day (health.builder_budget)."""
    home = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine')
    best = {}
    try:
        for r in json.load(open(os.path.join(home, 'scoreboard.json'), encoding='utf-8')):
            try:
                d, s_ = float(r.get('default')), float(r.get('stack'))
            except (TypeError, ValueError):
                continue
            if r.get('failed') or d <= 0:
                continue
            g = 100.0 * (s_ - d) / d
            if r.get('coin') not in best or g > best[r['coin']]['gain_pct']:
                best[r['coin']] = {'coin': r.get('coin'), 'default': d, 'stack': s_, 'gain_pct': round(g, 1), 'better': r.get('better'),
                                   'worse': r.get('worse'), 'p': r.get('boot_p'), 'bot': r.get('bot') or 'offline only'}
    except (OSError, ValueError):
        pass
    inv = {}
    try:
        ix = json.load(open(os.path.join(home, 'invent', 'index.json'), encoding='utf-8'))
        for e in ix.values():
            inv[e.get('state')] = inv.get(e.get('state'), 0) + 1
        wins = [{'env': e.get('env'), 'value': e.get('value'), 'model': e.get('model')} for e in ix.values() if e.get('state') == 'beats']
    except (OSError, ValueError):
        wins = []
    builder = ''
    # LIVE-DEAD-SECTIONS: the builder's day (health.builder_budget) read the room meter's samples (off 11-14): no line
    return {'hunter': [best[c] for c in sorted(best)], 'invent': {'retired': True, 'why': 'invent screen retired 11-14'}, 'winners': wins, 'builder': None}


def world_seats(world, agent_calls, with_name=False):
    """[(provider, normalized model, state)] (with_name: and the agent's name) of every world agent with ONE provider: opencode-go by the model's prefix, else the
    one provider its agent_calls row lists. An agent over several providers counts nowhere (LIVE-TABLES, the same rule as
    model_table's part A)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from model_census import norm
    ac = {r.get('agent'): r for r in (agent_calls or {}).get('agents') or []}
    cur = seat_namer()                                       # agent_calls is keyed by internal id (opencode1) until write()
    ac.update({cur(k): v for k, v in list(ac.items()) if cur(k) not in ac})
    out = []
    # MODELS-PHONE-SEATS (engine 11-19 08:4xZ, read on the public page: the Models tab said "0 seats" on beam-free (Go plan)
    # while the two phones ran 10 seats on it): a phone is in no agent_calls row, so it counted nowhere. A phone's model
    # words name the provider ('beam-free · Go plan · a1' -> opencode-go, '... Vercel' -> vercel), and it adds one seat for
    # each seat its machine lists (5 a phone).
    nseats, mwords = {}, {}
    for m in (world or {}).get('machines') or []:
        for k in ('id', 'name', 'label'):
            if m.get(k):
                nseats[str(m[k])] = len(m.get('seats') or []) or 1
                mwords[str(m[k])] = m.get('model')
    for a in (world or {}).get('agents') or []:
        model = a.get('model')
        name = a.get('name') or a.get('agent')
        if not model:
            continue
        if a.get('harness') == 'phone' or str(name).startswith('phone_'):
            # best-flagged-hardcoded-empty (11-19): every provider the phone app names (agent_calls.PHONE_WORDS: OpenRouter,
            # NVIDIA, Pollinations ...), not only Go plan and Vercel; the machine's words keep the vendor prefix
            from agent_calls import parse_word
            pw = parse_word(mwords.get(str(name)) or model) or {}
            if pw.get('provider'):
                out.extend([(pw['provider'], norm(pw['model']), a.get('state'), name)] * nseats.get(str(name), 1))
            continue
        provs = [p for p in ((ac.get(name) or {}).get('providers') or []) if p]
        # a world model reads 'deepseek-v4.1-flash (opencode-go)': the words in brackets are its route, never the model
        rt = re.match(r'^(.*?)\s*\(([^()]*)\)\s*$', str(model))
        route = re.sub(r'-a\d+$', '', rt.group(2).strip().lower()) if rt else None
        model = rt.group(1) if rt else model
        prov = 'opencode-go' if str(model).startswith('opencode-go/') or route == 'opencode-go' else (
            provs[0] if len(provs) == 1 else route)
        if prov is not None:
            out.append((prov, norm(model), a.get('state'), name))
    return out if with_name else [x[:3] for x in out]


def world_flags(router, seated, used):
    """best-flagged-hardcoded-empty (engine 11-19): seat_audit's own rule on the world's working or waiting seats, one row
    an agent: flagged when a callable model of its provider live on a key scores SA.GAP+ more (its own score, or the
    router's placeholder when unmeasured) and no seat uses that model, or when its provider is in the router but its model
    is not. A provider the router does not know (anthropic, alibaba, pollinations) is not judged; nor a Go plan seat (its
    pacing is seat_keeper's). used: {(provider, normalized model): seats}."""
    import seat_audit as SA
    from model_census import norm
    by, prov = SA.index(router)
    seats = {}
    for p, n, state, name in seated:
        if state in ('working', 'waiting') and p in prov:
            seats[(name, p, n)] = seats.get((name, p, n), 0) + 1
    rows = []
    for (name, p, n), k in sorted(seats.items()):
        m = by.get((p, n))
        row = {'room': 'world', 'agent': name, 'seats': k, 'runner': name, 'slot': '', 'provider': p, 'model': n,
               'score': None, 'best': None, 'best_score': None, 'gap': None}
        if m is None:
            rows.append(dict(row, flag='not in the router'))
            continue
        if SA.go_plan(m):
            continue
        hit = None
        for kind in ('research', 'strategy'):
            sc = SA.rank_score(m, kind)
            sc = SA.score_of(m, kind) if sc is None else sc
            best, bsc = None, None
            for c in prov[p]:
                cs = SA.measured(c, kind) if c.get('class') in SA.CALLABLE and c.get('live_keys') else None
                if cs is not None and (bsc is None or cs > bsc):
                    best, bsc = c, cs
            if best is None or sc is None:
                continue
            g = round(bsc - sc, 1)
            if g >= SA.GAP and not used.get((p, norm(best.get('model')))) and (hit is None or g > hit['gap']):
                hit = dict(row, kind=kind, model=m.get('model'), score=sc, best=best.get('model'), best_score=bsc, gap=g,
                           flag='a better model of %s is free on its key, unused by any seat' % p)
        if hit:
            rows.append(hit)
    return rows


def seat_audit_block(world=None, agent_calls=None, router=None):
    """IS EVERY SEAT ON ITS PROVIDER'S BEST MODEL (tools/seat_audit.py, the admin 10-26): each provider's top models for the
    rooms' two kinds with the seats on each, and the seats that could move up.
    LIVE-TABLES B (site 11-15): with the world given (no runner room under gh_off), the seats are the world's working or
    waiting agents on each (provider, model), the same count in both kinds (a laptop agent is not split by kind), the
    seats world_flags flags, and seats_from says 'world.agents'."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import seat_audit as SA
    from model_census import norm
    if router is None:
        router = json.load(open(SA.ROUTER, encoding='utf-8'))
    if world is not None:
        on = {}
        seated = world_seats(world, agent_calls, with_name=True)
        for p, m, state, _name in seated:
            if state in ('working', 'waiting'):
                on[(p, m)] = on.get((p, m), 0) + 1
        best = {p: {kind: [{'model': m, 'score': sc, 'seats': on.get((p, norm(m)), 0)} for m, sc in top]
                    for kind, top in kinds.items()} for p, kinds in SA.best_per_provider(router).items()}
        by, _ = SA.index(router)
        for (p, n), k in sorted(on.items()):                 # a model seats are on is shown under its provider, top 3 or not
            if (p, n) in by and p in best:
                for kind, xs in best[p].items():
                    if not any(norm(x['model']) == n for x in xs) and SA.rank_score(by[(p, n)], kind) is not None:
                        xs.append({'model': by[(p, n)].get('model'), 'score': SA.rank_score(by[(p, n)], kind), 'seats': k})
        return {'router_written': router.get('written'), 'gap': SA.GAP, 'seats': sum(on.values()),
                'flagged': world_flags(router, seated, on), 'best': best, 'seats_from': 'world.agents'}
    rows = SA.audit(router, SA.load_rosters(), rooms=SA.load_rooms())
    on = {}
    for r in rows:
        k = '%s|%s|%s' % (r['provider'], r['kind'], norm(r['model']))
        on[k] = on.get(k, 0) + 1
    best = {p: {kind: [{'model': m, 'score': sc, 'seats': on.get('%s|%s|%s' % (p, kind, norm(m)), 0)} for m, sc in top]
                for kind, top in kinds.items()} for p, kinds in SA.best_per_provider(router).items()}
    return {'router_written': router.get('written'), 'gap': SA.GAP, 'seats': len(rows),
            'flagged': [r for r in rows if r['flag']], 'best': best}


AI_FLEET = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'compute', 'fleet_kit', 'room_lane', 'ai_fleet.json')


def roster_runners(path=AI_FLEET):
    """the runner numbers the AI fleet's one roster lists (the kept windows); {'0', '1', '2'} if it cannot be read"""
    try:
        return set((json.load(open(path, encoding='utf-8')).get('runners') or {}).keys()) or {'0', '1', '2'}
    except (OSError, ValueError):
        return {'0', '1', '2'}


MODEL_RANK_MAX_S = 6 * 3600     # MODEL-PASS-FRESH (forge 11-26, row t_261126102633b40d3a): a page panel whose document
# has not been rebuilt in 6 h (24 missed runs of a 15-min job) is not current, even when the read of it answered


def _finite(v):
    """v as a finite number, None when it is missing; ValueError for anything else - a string, a bool, inf, nan, or an int
    too big for a float (that last one raises OverflowError, which no (TypeError, ValueError) guard catches)"""
    if v is None:
        return None
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError('not a number: %r' % (v,))
    try:
        ok = math.isfinite(v)
    except OverflowError:
        ok = False
    if not ok:
        raise ValueError('not a finite number')
    return v


def _wilson_low(k, n, z=1.96):
    """the Wilson score interval's lower bound of k passes in n (pure; 0.0 for n <= 0)"""
    if n <= 0:
        return 0.0
    p = min(max(k / n, 0.0), 1.0)
    return (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / (1 + z * z / n)


def model_pass_door(rank=None, min_answers=None):
    """MODEL-PASS-PANEL (site's FIX 83804, row t_261123190815463db4): the page's PASS-per-model table from the DOOR's own judged
    answers (site's model-rank.json), not the runner windows that ended 11-14. One row per exact model id with min_answers or
    more answers, wilson_low first: {model, answers, passed, rate, median_s}. rank: the document (None reads it from the hub, once
    a round). Whatever the hub gives - a failed read, an empty body, JSON that is not an object, a row with a non-numeric field -
    this never raises (it runs unguarded in main()) and never answers an empty table that reads as a result: a document with no
    usable model is a stated failure ({'rows': [], 'alive': False, 'why'}). CODEX-VERIFY's three findings on e406dc1d, 11-24."""
    src, floor = "the door's judged answers (model-rank.json)", int(min_answers or 20)

    def failed(why):
        _read('model_rank', False, None, why[:120])
        return {'rows': [], 'alive': False, 'why': why, 'source': src, 'since': None, 'min_answers': floor}
    if rank is None:
        try:
            body = round_once('model_rank_doc', lambda: (_hub().call('/api/artifacts/read?rel=site/current/data/model-rank.json')
                                                          or {}).get('body'))
        except Exception as e:                           # noqa: BLE001 (the panel says why, the feed goes on)
            return failed('the hub did not give model-rank.json (%s)' % (str(e)[:80] or e.__class__.__name__))
        if not str(body or '').strip():
            return failed('the hub gave model-rank.json with an empty body')
        try:
            rank = json.loads(body)
        except ValueError as e:
            return failed('model-rank.json is not JSON (%s)' % str(e)[:60])
    # MODEL-PASS-CARDS7D (engine 12-08): models (the door's judged layer answers) is empty while every layer card source is
    # held - model-rank.json's judged 0 - and the section read dead from 04:15Z to 09:15Z. The same measure on the cards the
    # phones DO work: site's cards_7d (PHONE-HARNESS 5cb09beaf, each model's credited / judged cards over 7 days), its
    # Wilson low computed here. A document with neither table stays a stated failure.
    if isinstance(rank, dict) and not (isinstance(rank.get('models'), dict) and rank['models']):
        c7 = rank.get('cards_7d') if isinstance(rank.get('cards_7d'), dict) else {}
        if isinstance(c7.get('models'), dict) and c7['models']:
            conv = {}
            for name, m in c7['models'].items():
                if not isinstance(m, dict):
                    conv[name] = m                       # malformed: the loop below counts it bad
                    continue
                try:
                    low = _wilson_low(int(m.get('credited') or 0), int(m.get('judged') or 0))
                except (TypeError, ValueError, OverflowError):
                    low = None
                conv[name] = {'answers': m.get('judged'), 'pass': m.get('credited'), 'pass_pct': m.get('credit_pct'),
                              'wilson_low': low, 'median_s': None}
            rank = dict(rank, models=conv, since=c7.get('since') or rank.get('since'))
            src = "the phones' credited / judged cards over %s days (model-rank.json cards_7d)" % (c7.get('days') or 7)
    if not isinstance(rank, dict) or not isinstance(rank.get('models'), dict) or not rank['models']:
        return failed('model-rank.json holds no models')
    # FINITE (PROBLEM t_2611282147003e1e4e, CODEX-VERIFY on 0e0678d1): JSON's 1e999 is inf and int(inf) raises OverflowError,
    # an ArithmeticError the (TypeError, ValueError) guards never caught - one such number ended the whole round (main()
    # calls this unguarded). Every number here is a finite one or the row is left out; a missing rate or median stays None.
    try:
        floor = int(min_answers or rank.get('min_answers') or 20)
    except (TypeError, ValueError, OverflowError):
        pass
    rows, bad = [], 0
    for name, m in rank['models'].items():
        try:                                             # a malformed row is left out, never a crashed round
            answers = int(m.get('answers') or 0)
            if answers < floor:
                continue
            rows.append({'model': str(name), 'answers': answers, 'passed': int(m.get('pass') or 0),
                         'rate': _finite(m.get('pass_pct')), 'median_s': _finite(m.get('median_s')),
                         '_low': _finite(m.get('wilson_low') or 0)})
        except (AttributeError, TypeError, ValueError, OverflowError):
            bad += 1
            continue
    if not rows:                                         # the docstring's promise: an empty table is a stated failure
        return failed('model-rank.json holds no model with %d+ answers and numeric fields (%d of %d malformed)'
                      % (floor, bad, len(rank['models'])))
    rows.sort(key=lambda r: (-r['_low'], -r['answers'], r['model']))
    for r in rows:
        del r['_low']
    try:                                                 # READS carries epoch seconds: the document's own build time, else now
        built = calendar.timegm(time.strptime(str(rank.get('built'))[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, TypeError):
        built = None
    # MODEL-PASS-FRESH (forge 11-26, row t_261126102633b40d3a): the page read this panel ALIVE on a document built
    # 2026-11-24T13:33:50Z - 44 h earlier - while its producer, the model_rank job, is disabled ON PURPOSE (site 11-24
    # 18:0xZ: the farm link is sick, RTT ~530 ms, loss ~33 %, so its ssh to the box timed out every 15 min). A read that
    # ANSWERED is not a source that is CURRENT: the document's own `built` is the clock, and a paused producer says
    # PAUSED with its own reason - the same word the section marks already speak for a paused job line.
    pw = paused_writers()
    age_s = (time.time() - built) if built else None
    age = _dur(age_s) if age_s is not None else 'no built stamp'
    if 'model_rank' in pw:
        _read('model_rank', False, built, 'PAUSED (model_rank off: %s) - the door\'s answers are %s old'
              % (pw['model_rank'][:100], age))
    elif age_s is None or age_s > MODEL_RANK_MAX_S:
        _read('model_rank', False, built, 'not rebuilt in %s (the model_rank job rebuilds it every 15 min while it runs; '
              'the page allows %s)' % (age, _dur(MODEL_RANK_MAX_S)))
    else:
        _read('model_rank', True, built)
    return {'rows': rows, 'source': src, 'since': rank.get('since'), 'min_answers': floor}


def score_key(provider, model):
    """(provider, model) as tools/model_score.py records them (pure): the Go plan's models under 'opencode' with the
    'opencode-go/' prefix, every other provider without its account suffix"""
    if provider == 'opencode-go':
        return ('opencode', 'opencode-go/' + str(model))
    return (re.sub(r'-a\d+$', '', str(provider or '')), str(model))


def own_scores(record=None):
    """LIVE-MODEL-SCORES (engine 11-29; the admin: "most of the models have no score"): {(provider, model): {k, n}} - our own
    6-task code-checked verdicts (tools/model_score.py, run for every free census model by SCORE-SWEEP); {} when unreadable"""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import model_score as MS
        return {key: {'k': k, 'n': n} for key, (n, k) in MS.pass_rates(record or MS.RECORD).items()}
    except Exception:                                        # noqa: BLE001 - no record: the column reads empty
        return {}


# MODEL-WORD-ROUTE (engine 12-07, LIVE-FRESH; the admin 12-07: "the live misses the new stealth model"): measured on the
# page at 17:22Z - the census lists tinsel-alpha on three doors (nous, openrouter, vercel; class stealth) and the table drew
# those rows, but its 'Agents now' read 1 while 16 phone seats, nous1 and sirius ran it, and a stray row 'tinsel-alpha
# (nous)' marked 'no census row' stood beside them. The world names a seat's model in words - 'tinsel-alpha · Vercel'
# (the phones), 'tinsel-alpha (Nous)', 'tinsel-alpha (its backup) (OpenRouter)' (the seats' records) - and the table joined
# those words whole: a phone calls several providers (no single one) and norm() kept the brackets. The words name the door.
PROVIDER_WORDS = (('go plan', 'opencode-go'), ('opencode go', 'opencode-go'))


def model_word_route(word, known):
    """(provider, model) a world model word names (pure): the provider is the first part after ' · ' or the last bracket
    that names one of 'known' (the census's providers, compared without case or punctuation; 'Go plan' is opencode-go),
    None when none does; the model is the word before its first ' · ' with every bracket and a trailing ' · last ran ...'
    cut."""
    flat = lambda s: re.sub(r'[^a-z0-9]', '', str(s).lower())        # noqa: E731
    kn = {flat(p): p for p in known or () if p}
    kn.update({flat(w): p for w, p in PROVIDER_WORDS if p in (known or ())})
    w = re.sub(r'\s*·\s*last ran\b.*$', '', str(word or '')).strip()
    parts = [x.strip() for x in w.split('·')]
    head = parts[0]
    cands = parts[1:] + list(reversed(re.findall(r'\(([^()]*)\)', head)))
    prov = next((kn[flat(c)] for c in cands if flat(c) in kn), None)
    return prov, re.sub(r'\s*\([^()]*\)', '', head).strip()


# MODELS-SETUP (engine 12-08; the admin 12-08 ~7:2x PM local: "the open code keys should run the model throw the opencode
# agents.. and the nous throw hermes, but in what harness/agent we should use for the orca/openrouter/ and the rest"): the harness
# each provider's routes run in, shown on the Models tab's provider line. Go and Zen are OpenCode's own gateways; Nous is Hermes'
# home; the plain APIs run in any harness that calls them - OpenCode first (its sub-agents), Hermes second, Claude Code through an
# Anthropic-compatible gateway (the 4-arm harness test after the burn decides the order per model).
MODEL_HARNESS = {
    'opencode-go': 'OpenCode (its own gateway; the key works only there)',
    'opencode-client': 'OpenCode (Zen: its own client)',
    'opencode': 'OpenCode (Zen: its own client)',
    'nous': 'Hermes (Nous Portal)',
    'anthropic': 'Claude Code',
    'google': 'OpenCode or Hermes; Antigravity on the Google plan',
    'openrouter': 'OpenCode or Hermes; Claude Code through its Anthropic endpoint',
    'vercel': 'OpenCode or Hermes; Claude Code through its Anthropic endpoint',
    '*': 'OpenCode or Hermes (a plain API); Claude Code through LiteLLM',
}


def model_table(data, census=None, catalog=None):
    """EVERY MODEL OUR KEYS REACH, one row a model and provider: its class (free, stealth, preview, go-free, go-quota), its limit,
    StealthMark from engine_helper's catalog, our own record from the router, and the fleet's agents on it now.
    census and catalog: the files' own reads, passed in by the selftest (None reads the files)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from model_census import norm
    cen = census
    if cen is None:
        try:
            cen = json.load(open(os.path.join(ROUTER_HOME, 'census', 'census.json'), encoding='utf-8'))
        except (OSError, ValueError):
            return []
    cat = catalog
    if cat is None:
        try:
            cat = json.load(open(os.path.join(HELPER, 'catalog.json'), encoding='utf-8')).get('models') or {}
        except (OSError, ValueError):
            cat = {}
    sm = {}
    for k, m in (cat.items() if isinstance(cat, dict) else []):
        q = ((m.get('quality') or {}).get('stealthmark') or {})
        if q.get('overall') is not None:
            for n in [k] + list(m.get('ids') or []):
                sm.setdefault(norm(n), (q.get('overall'), q.get('rank'), q.get('of')))
    own, lim, best = {}, {}, {}
    ranks = {}                                               # its place in each task kind's route (the router's own order)
    import bisect
    import collections
    for kind, route in (data.get('routes') or {}).items():
        route = route or []
        # 11-07 (engine): the same ranks without the two scans of the whole route per model (n^2, 78-100+ s of a killed feed
        # run under load): the scores sorted once, the models above by bisect, the ties by a count
        asc = sorted((x.get('score') or 0) for x in route)
        same = collections.Counter(x.get('score') for x in route)
        for r in route:                                       # a tie shares its place (1 + the models scored above it)
            above = len(asc) - bisect.bisect_right(asc, r.get('score') or 0)
            if same[r.get('score')] > 10:
                continue                                      # a score shared by many models says nothing (no data for this kind)
            ranks.setdefault((r.get('provider'), norm(r.get('model'))), []).append((above + 1, kind, r.get('score'), len(route)))
    for key, rk in ranks.items():
        best[key] = [{'kind': k, 'rank': i, 'of': of, 'score': sc} for i, k, sc, of in sorted(rk, key=lambda x: (x[0], -(x[2] or 0)))[:2]]
    aa_by = {}                                               # LIVE-MODEL-SCORES: Artificial Analysis's subject indexes (AA-JOIN)
    bench_by = {}
    for m in data.get('models') or []:
        n = norm(m.get('model'))
        # AA-MERGE (CODEX-VERIFY :3250): two router rows of one model (two providers) each carry part of its record - merge
        # them, a later row filling only the fields the first one lacked
        if isinstance(m.get('aa'), dict) and m['aa']:
            held = aa_by.setdefault(n, {})
            held.update({k: v for k, v in m['aa'].items() if held.get(k) is None and v is not None})
        if isinstance(m.get('bench'), dict) and m['bench']:  # LIVE-BENCH-COL: Epoch AI's open benchmarks (EPOCH-JOIN)
            held = bench_by.setdefault(n, {})
            held.update({k: v for k, v in m['bench'].items() if held.get(k) is None and v is not None})
        if m.get('stealthmark') is not None:                 # the router's own StealthMark where the catalog has none
            sm.setdefault(n, (m.get('stealthmark'), None, None))
        o = own.setdefault(n, {'cards': 0, 'wins': 0})
        for v in (m.get('own') or {}).values():
            o['cards'] = max(o['cards'], 0) + int(v.get('cards') or 0)
            o['wins'] += int(v.get('wins') or 0)
        lim[(m.get('provider'), n)] = m.get('limit') or {}
    agents, calls_24h, raw_model, users = {}, {}, {}, {}
    known = {m.get('provider') for m in cen.get('models') or [] if m.get('provider')}
    fleet_seats = [a for r in data.get('fleet') or [] for a in r.get('agents') or []]
    ac = {r.get('agent'): r for r in (data.get('agent_calls') or {}).get('agents') or []}
    cur = seat_namer()                                       # agent_calls is keyed by internal id (opencode1) until write()
    ac.update({cur(k): v for k, v in list(ac.items()) if cur(k) not in ac})
    # LIVE-TABLES A (site 11-15): an agent counts on its model once. The fleet's seats first (the runner rooms and the laptop
    # session stores), then the world's agents the fleet does not name. An agent's provider: opencode-go for an opencode-go
    # model, else its own provider, else the one provider its agent_calls row lists (an agent over several providers counts
    # in agents only, never in a row's calls)
    seats = [(a.get('agent'), a) for a in fleet_seats]
    named = {a.get('agent') for a in fleet_seats}
    seats += [(a.get('name') or a.get('agent'), a) for a in (data.get('world') or {}).get('agents') or [] if (a.get('name') or a.get('agent')) not in named]
    for name, a in seats:
        model = a.get('model')
        if not model:
            continue
        # a seat's route names its key (nvidia-a1 = NVIDIA key A1): its provider is the route's family (agent_calls.route_family)
        provs = list(dict.fromkeys(re.sub(r'-a\d+$', '', p) for p in ((ac.get(name) or {}).get('providers') or []) if p))
        wprov = None
        if not a.get('provider'):                             # MODEL-WORD-ROUTE: the door the words name, the model without them
            wprov, model = model_word_route(model, known)
            if not model:
                continue
        prov = 'opencode-go' if str(model).startswith('opencode-go/') else (re.sub(r'-a\d+$', '', a.get('provider') or '') or wprov
                                                                             or (provs[0] if len(provs) == 1 else None)
                                                                             or ('anthropic' if str(model).startswith('claude-') else None))
        if prov is None:
            continue
        key = (prov, norm(model))
        raw_model.setdefault(key, str(model))
        x = agents.setdefault(key, {'on': 0, 'working': 0, 'stopped': 0})
        x['on'] += 1
        x['working'] += a.get('state') == 'working'
        x['stopped'] += a.get('state') == 'stopped'
        if name:
            users.setdefault(key, []).append(str(name))
        if len(provs) == 1:
            calls_24h[key] = calls_24h.get(key, 0) + int((ac.get(name) or {}).get('requests_24h') or 0)
    calls = model_calls(data)
    rooms = {}                                               # our rooms' own record per model (tools/loop2_live.py model_record)
    for kind, ms in ((data.get('loop2') or {}).get('models') or {}).items():
        for mm, r in (ms or {}).items():
            x = rooms.setdefault(norm(mm), {'cards': 0, 'wins': 0, 'minutes': 0.0, 'rate_ends': 0, 'starts': 0})
            for k in x:
                x[k] += r.get(k) or 0
    ours = own_scores()
    rows = []
    for m in cen.get('models') or []:
        n = norm(m.get('model'))
        s3 = sm.get(n) or (None, None, None)
        l = lim.get((m.get('provider'), n)) or {}
        # the census writes the Go plan's own models as 'paid' since MODEL-BOOK P1 (listed, never routed); the page's Go
        # plan chip, pill and limit words read the census's own name for them, 'go-quota' (model-table-paid-class-filters)
        cls = 'go-quota' if m.get('provider') == 'opencode-go' and m.get('class') == 'paid' else m.get('class')
        rows.append({'provider': m.get('provider'), 'model': m.get('model'), 'name': n, 'class': cls,
                     'keys': len(m.get('keys') or []), 'sm': s3[0], 'rank': s3[1], 'of': s3[2],
                     'per_day': l.get('per_day'), 'per_min': l.get('per_min'), 'used_today': l.get('used_today'),
                     'own': own.get(n), 'agents': agents.get((m.get('provider'), n)),
                     'calls_today': calls.get((m.get('provider'), n)),
                     'calls_24h': calls_24h.get((m.get('provider'), n)), 'rooms': rooms.get(n),
                     'context': m.get('context'), 'max_out': m.get('max_out'), 'size_from': m.get('size_from'),
                     'tags': (m.get('tags') or [])[:6], 'best': best.get((m.get('provider'), n)) or [],
                     'ours': ours.get(score_key(m.get('provider'), m.get('model'))), 'aa': aa_by.get(n),
                     'bench': bench_by.get(n), 'caps': m.get('caps'),
                     **(dict(zip(('go_5h', 'go_week'), GO_REQS[m.get('model')])) if m.get('provider') == 'opencode-go'
                        and m.get('model') in GO_REQS else {})})
    # LIVE-TABLES A2 (site 11-15, engine): the rows with agents are exactly the distinct models the live agents use. A model
    # with no census row gets its own row, marked 'no census row' and never dropped.
    have = {(r['provider'], r['name']) for r in rows}
    for key in agents:
        if key in have:
            continue
        rows.append({'provider': key[0], 'model': raw_model.get(key, key[1]), 'name': key[1], 'class': None, 'keys': 0, 'sm': None,
                     'rank': None, 'of': None, 'per_day': None, 'per_min': None, 'used_today': None, 'own': None,
                     'agents': agents[key], 'calls_today': None, 'calls_24h': calls_24h.get(key), 'rooms': None,
                     'context': None, 'max_out': None, 'size_from': None, 'tags': [], 'best': [],
                     'note': 'no census row'})
    # STEALTH-BURST (engine 12-07, LIVE-FRESH): the GitHub burst's models - burst/model_chain.json of the new org, read by
    # gh_fleet_read (tinsel-alpha first, on nous, openrouter and vercel) - each carry who uses them: 'burst' (its place in the
    # chain, the burst's runner jobs and agents now) and 'used_by'. A chain model with no census row gets its own row, marked.
    gb = (data.get('gh_fleet') or {}).get('burst') or {}
    chain = [str(c) for c in gb.get('chain') or []]
    by_key = {(r['provider'], r['name']): r for r in rows}
    for i, full in enumerate(chain):
        prov, _, mid = full.partition('/')
        if not mid:
            continue
        key = (prov, norm(mid))
        r = by_key.get(key)
        if r is None:
            r = {'provider': prov, 'model': mid, 'name': key[1], 'class': None, 'keys': 0, 'sm': None, 'rank': None, 'of': None,
                 'per_day': None, 'per_min': None, 'used_today': None, 'own': None, 'agents': agents.get(key),
                 'calls_today': None, 'calls_24h': calls_24h.get(key), 'rooms': None, 'context': None, 'max_out': None,
                 'size_from': None, 'tags': [], 'best': [], 'note': 'no census row (on the GitHub burst chain)'}
            rows.append(r)
            by_key[key] = r
        r['burst'] = {'place': i + 1, 'of': len(chain), 'on': gb.get('on'), 'runs_now': gb.get('runs_now'),
                      'jobs_now': gb.get('jobs_now'), 'chain_agents_now': gb.get('agents_now'),
                      'from': 'burst/model_chain.json (%s), read %s' % (GH_FLEET_REPO, gb.get('chain_at') or 'never')}
        users.setdefault(key, []).append('the GitHub burst (#%d of %d in its chain%s)' % (
            i + 1, len(chain), ', %d agents on %d runners now' % (gb['agents_now'], gb['jobs_now']) if gb.get('jobs_now') else ''))
    for r in rows:                                           # who uses it: the seats joined above, then the burst
        u = users.get((r['provider'], r['name']))
        if u:
            r['used_by'] = u[:LIST_MAX]
    rows.sort(key=lambda x: (-(x['sm'] or 0), x['name']))
    return rows


STAGES_FILE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'router_home', 'feed_stages.json')
TIMED = ('refresh_usage', 'box_hunts', 'model_table',
         'gain_block', 'seat_audit_block', 'key_table',
         'leader_block', 'versions_rows', 'engine_view', 'sync_helper', 'refresh_router', 'publish_hub', 'write',
         'fleet_hour_now', 'running_rows', 'fleet_moves', 'deploy_page')


FEED_BUDGET_S = 90    # 11-07 04:5xZ (engine): past this, the optional stages are skipped and keep their last good value
ESSENTIAL = ('refresh_usage', 'sync_helper', 'refresh_router', 'write', 'deploy_page', 'publish_hub',
             # HELPER-PUBLISH (engine 11-26, forge's measure 09:2xZ): leader_block and fleet_hour_now read a LOCAL file (milliseconds; the
             # build they start is detached), yet three of four rounds skipped them 'past 90 s' (box_hunts 21 s, a 24-30 s hub wait before
             # them), so the page's copies of fleet_hour.json and leader_deck.json read 33-41 min old beside fresh files (3.7 min). They stay
             # capped by their own step caps and DEADLINE; only the 90 s optional-stage gate no longer skips them.
             'leader_block', 'fleet_hour_now',
             # FEED-CORE-FIRST (engine 11-28, the admin on the live page's At work now: "fake"): running_rows feeds the
             # running section beside At work now; on the slow link of 11-28 the feed said 'running_rows skipped: the run is
             # past 90 s' round after round (4 of the 13 rounds with stage records 07:26-08:01Z; it starts 38-87 s into a
             # round, and 204 of the 293 rounds in 12 h ran past 90 s), while the step took 1.9-4.8 s when it ran. Its own
             # cap (20 s) and DEADLINE still bound it. The world and agents blocks are no stages: they are built ~10-25 s
             # into the round, before the first flush, outside this gate (ATW_CORE, selftest).
             'running_rows')
ATW_CORE = ('world', 'agents', 'running_rows')   # FEED-CORE-FIRST: what At work now and the running section are drawn from
# LIVE-PAGE-FROZEN (11-13 05:0xZ): `write` and `deploy_page` are LOCAL FILE steps - milliseconds, and they cannot hang - so
# they are never cut by the deadline and never skipped for want of time. Measured: read_box 40.8 s on a loaded machine,
# then 'write: failed: write skipped: no time left' (site_jobs_logs/live_loop_feed.log.2, 05:23:58Z) and the page kept its
# old data for 25 min while every round completed. The page is the one thing a round must always leave behind.
# LIVE-STALE-LOCAL (engine 12-08): fleet_hour_now and leader_block read a LOCAL file (their rebuild is a detached process), yet a round
# whose early blocks ran long (world 33 s, fleet 25 s, gain hours 41 s: 140 s in) skipped them 'no time left' (a cap cut to DEADLINE
# minus the write reserve), so cards_now read dead. They are local steps: never skipped for time.
LOCAL_STEPS = ('write', 'deploy_page', 'fleet_hour_now', 'leader_block')

# LIVE-FIT (11-12, engine 17:07Z): every step that reads the network, the hub, the box (ssh) or starts a subprocess is cut
# at its own cap AND at what is left of DEADLINE minus the write reserve; a step with no time left is skipped, the page is
# always written. Measured: publish_hub started 140 s into the 17:00Z run and the 180 s limit killed the run before its one
# summary line, so the job's log was 0 bytes; the stages file named the step, the log could not. Each stage now prints a
# flushed line when it starts and when it ends, so a killed run's log names the step it died in.
STEP_CAPS = {
    'refresh_usage': 20, 'box_hunts': 30,
    'model_table': 15, 'gain_block': 20,
    'seat_audit_block': 10, 'key_table': 15,
    'leader_block': 15, 'versions_rows': 10, 'engine_view': 20, 'fleet_hour_now': 30, 'running_rows': 20,
    'fleet_moves': 10, 'sync_helper': 15, 'refresh_router': 15, 'publish_hub': 30, 'deploy_page': 15, 'write': 10,
}
LAST = ('write', 'deploy_page', 'publish_hub')      # the page and its publish: their own time IS the reserve


def keep_wf(built, prev, why='the flows read nothing this round'):
    """LIVE-TABLES D (site 11-15): the flows section is never dropped. A round that builds nothing (or fails) keeps the last good
    flows, marked dead with its reason; the 19:40:43Z feed had none, and the flows strip went blank."""
    if built:
        return built
    return dict(prev or {}, alive=False, why=why)


def check_keep_wf():
    """LIVE-TABLES D1: a built flows wins; an empty or failed round keeps the last good one, dead, with its reason. A planted
    mutant that returns the empty build as-is drops the section and fails this."""
    assert keep_wf({'flow': [1]}, {'flow': [0]}) == {'flow': [1]}
    kept = keep_wf({}, {'flow': [0]}, why='timed out')
    assert kept == {'flow': [0], 'alive': False, 'why': 'timed out'}, kept
    assert keep_wf(None, None) == {'alive': False, 'why': 'the flows read nothing this round'}
    return True


# AUDIT-M30 (engine_helper 11-21, row t_26112015592877468f; LANDED_AUDIT_1120 M30): one round read the hub's devices route
# twice (world_phones, then the key table's phone_seat_keys: two uncached 12 s urlopens) and site's model-rank.json twice
# (providers, then the key table), and a failed read was tried again each time - a slow hub cost a round already close to
# DEADLINE two more timeouts. A live round now reads each of them once and every later caller of that round gets the same
# answer, a failure included. None outside a live round (the selftest, a test, a detached build): every read is fresh, as before.
_ROUND = None
_ROUND_LOCKS = {}


def round_once(name, fn):
    """fn()'s answer, read once per live round under `name` (a raised error is the answer too); fn() itself outside one"""
    memo = _ROUND
    if memo is None:
        return fn()
    import threading
    lock = _ROUND_LOCKS.setdefault(name, threading.Lock())
    with lock:                                   # two threads of one round (the world's sources) never read it twice
        if name not in memo:
            try:
                memo[name] = (True, fn())
            except Exception as e:               # noqa: BLE001 (raised again to every caller of this round)
                memo[name] = (False, e)
    ok, v = memo[name]
    if ok:
        return v
    raise v


def within(fn, secs):
    """fn() in a daemon thread, at most `secs` s: its value, or TimeoutError (the thread is left to finish on its own and
    never holds the process at exit)"""
    import threading
    if secs <= 0:                                            # no time left: never start the work at all
        raise TimeoutError('no time left of the %d s deadline' % DEADLINE)
    box = {}

    def go():
        try:
            box['v'] = fn()
        except Exception as e:                               # noqa: BLE001 (raised again in the caller)
            box['e'] = e
    th = threading.Thread(target=go, daemon=True)
    th.start()
    th.join(secs)
    if th.is_alive():
        raise TimeoutError('no answer in %d s' % secs)
    if 'e' in box:
        raise box['e']
    return box.get('v')


G2_RETIRED = True     # G2-RETIRED (engine 11-16): the fleet's goal is the engine's gates; the runner-era G2 meter is not built
# MAP-RED-ROWS (engine 11-28, MAP-TRUE): a feed round files one board row per red part of the Map (system_graph.file_red_rows);
# B4L_MAP_RED_ROWS=0 turns it off for a run by hand. The selftest returns before the round, so a test never files a row.
MAP_RED_ROWS = os.environ.get('B4L_MAP_RED_ROWS', '1') != '0'
GOAL_BUILD_S = 40     # 11-10: the goal meter's build (every batch's result file) ran with no limit after engine_view; 4 of 5
                      # KILLED runs of 11-10 00:56-01:35Z stopped there, in no stage, 110-160 s before the jobs runner's limit.
                      # A hard cap, not a budget stage: the meter is the page's headline and is never skipped while it answers


WRITE_RESERVE_S = 30  # 11-12 (site 70985): write + deploy_page + publish_hub after the capped builds (publish_hub ~20 s under load)


def left_for(cap, reserve=WRITE_RESERVE_S):
    """CAP-FROM-LEFT (11-12, site 70985): a capped build's limit is its own cap cut to what is left of DEADLINE minus what
    write() and the publish need. The fixed caps (goal 40 + gain 40 + tabs 150) ignored the budget: from 15:00Z every run
    was KILLED at 180 s after engine_view, before write(), and the page went stale. Now the late builds keep their last
    good value and the page is always written."""
    return max(0.0, min(cap, _remaining() - reserve))


def goal_build():
    """the fleet's goal meter (fleet_goal_feed.build), at most GOAL_BUILD_S s and never past what is left"""
    import fleet_goal_feed as FG
    return within(FG.build, left_for(GOAL_BUILD_S))


# BUSY-LAPTOP (engine 11-16 13:4xZ): the build was 3.4 s alone, over 10 s while the GPU loop and 10 seats ran - the RSI
# block read 'no answer in 10 s' on the served page.
# LIVE-TRUTH-4 (engine 11-16 19:3xZ, the served page at 19:23Z: 'read failed, last good shown · not live' / 'no answer in
# 25 s'): raising the slot was not a fix - a laptop at 55/65 GB commit cannot promise the build inside a round. The meter is
# built OUTSIDE the round by its own detached step (rsi_now starts it when the file is due, like fleet_hour_now) and the
# round only reads the file; the file's own 'at' says how fresh it is.
RSI_FILE = os.path.join(ENG_HOME, 'rsi_meter.json')      # the detached build's file (live_loop_feed.py --rsi)
RSI_EVERY_S = 300                                        # its own pace: 5 min, the age the page draws
# 11-13 (RSI-H2): local files only (orchestrator.log's tail, the scoreboard, the ledger); 0.26 s measured
# LIVE-PAGE-FROZEN (11-13 05:5xZ): the workflows build was the one big step still unwrapped, with a 150 s cap and no stage
# record, so a round it ran long in was KILLED at the runner's 180 s before write() - 5 of the 6 kills of the last hour
# died with 'no stage recorded' right after the 12 stage entries. Its own reads are cached 10 and 5 min, so 20 s is a slow
# round for it; past that it keeps the last good value (the block's except) and the page is still written.
WF_BUILD_S = 20


def rsi_build(meter=None, now=None):
    """RSI-H2 (fable's push plan, 11-13): the RSI loop's meter (tools/rsi_meter.py) for the page's loop headline, with each
    stage's stall limit so the page colours a stage without knowing the meter's constants. `meter` is a test's stand-in."""
    import datetime as _dt
    import rsi_meter as RM
    m = meter() if meter else RM.meter(RM.real_sources(), now or _dt.datetime.now(_dt.timezone.utc))
    return dict(m, limit_h=dict(RM.STALL_H), wait_limit_h=RM.WAIT_H)


def rsi_now(every_s=RSI_EVERY_S, path=RSI_FILE, spawn=True, build=None, clock=time.time):
    """LIVE-TRUTH-4: the page's RSI meter from its own file, built by its own detached step. The round never builds it:
    when the file is older than every_s the round starts one build detached (a lock file, one at a time) and serves the
    file that is there; with no file yet it says so and still starts the build. `build` is a test's stand-in."""
    try:
        fresh = clock() - os.path.getmtime(path) < every_s
    except OSError:
        fresh = False
    if spawn and not fresh:
        lock = path + '.lock'
        try:
            busy = clock() - os.path.getmtime(lock) < 120
        except OSError:
            busy = False
        if not busy:
            try:
                start_detached(lock, [sys.executable, '-X', 'utf8', os.path.abspath(__file__), '--rsi'], cwd=REPO)
            except Exception as e:                       # noqa: BLE001 (a build that cannot start never blanks the page)
                print('rsi meter: the detached build did not start (%s)' % str(e)[:120], flush=True)
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {'error': 'the meter has no file yet (its own step builds it)'}


def rsi_run(path=RSI_FILE, build=None, clock=time.time):
    """LIVE-TRUTH-4: one build of the meter into its own file (the --rsi child), written tmp+replace so a read never sees
    a half file. Its own cap: nothing here waits on the round's deadline."""
    m = within(build or (lambda: rsi_build()), 90)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(m, f)
    _safe_replace(tmp, path)
    return m


# LIVE-FRESH (engine 12-07; the admin 12-07: "your RSI is stale"): measured on the page at 17:13Z - the RSI section read
# PAUSED as a whole for one input (text_layer_land, off since 11-30 while LAYERS_OFF.json holds) while its hunts, gates and
# ships wrote within the hour (fixed in section_marks: PART-PAUSED), and it drew numbers whose loops stopped long ago as
# current: the explore ideas (stage-2 loop / text lander, newest 12-01, 159.9 h), the research arms (research_arms*.json,
# 11-13, 577 h: '48 arms for the next round, 1 waiting'), the research writer's yield (11-13) and loop v2's judged batches
# and holdout reads (loop2.log: 12-03 and before 11-24). rsi_fresh moves each such part to rsi.paused with its last values,
# its date and why its loop is off, and adds rsi.improves_now: what improves the system NOW, from real records.
RSI_OFF_H = 24
LAYERS_OFF_JSON = os.path.join(os.path.expanduser('~'), 'engine_loop', 'loop2', 'LAYERS_OFF.json')   # loop_v2.LAYERS_OFF
LEDGER_CACHE = os.path.join(ENG_HOME, 'ledger_24h_cache.json')
LEDGER_EVERY_S = 600       # the hub ledger's read (~2 s) once in ten minutes, beside the round
LEDGER_S = 10


def _path_get(d, path):
    """(found, value) of a dotted path in nested dicts"""
    cur = d
    for k in path.split('.'):
        if not isinstance(cur, dict) or k not in cur:
            return False, None
        cur = cur[k]
    return True, cur


def _path_set(d, path, v):
    ks = path.split('.')
    for k in ks[:-1]:
        d = d.get(k) if isinstance(d, dict) else None
    if isinstance(d, dict):
        d[ks[-1]] = v


def _mtime_or_none(path, mtime=os.path.getmtime):
    try:
        return mtime(path)
    except OSError:
        return None


def loop2_last(path=None, nbytes=4 << 20):
    """{'explore'|'hunt'|'gate': epoch} - loop v2's newest idea, judged batch and holdout read in loop2.log's tail
    (rsi_meter.loop2's own patterns); a stage with no line in the tail is missing; {} when unreadable"""
    try:
        import rsi_meter as RM
        import datetime as _dt
        lines = _tail_lines(path or RSI_LOOP2_LOG, nbytes)
        last = RM.loop2(lines, _dt.datetime.now(_dt.timezone.utc))['last']
        return {k: v.timestamp() for k, v in last.items() if hasattr(v, 'timestamp')}
    except Exception:                                        # noqa: BLE001 (no log: every loop v2 part reads off)
        return {}


def rsi_sources(meter, now, mtime=os.path.getmtime, l2=None):
    """LIVE-FRESH: [(what, fields, newest epoch or None, writer jobs, stage)] - each part of the RSI meter whose numbers come
    only from loops that may be off, with the newest output of those loops. The other parts (the board's cards, the GPU
    hunts and gates, the ships, the seats, the forward marks) are read live each build and are never listed here."""
    ex = (meter or {}).get('explore') or {}
    l2 = l2 or {}
    arms = [t for t in (_mtime_or_none(os.path.join(ENG_HOME, n), mtime)
                        for n in ('research_arms.json', 'research_arms_pending.json')) if t]
    l2hg = [t for t in (l2.get('hunt'), l2.get('gate')) if t]
    return [
        ('explore ideas (the stage-2 loop, and the text lander landing the phones answers as layers)',
         ('explore.harvest', 'explore.loop2'), _epoch_of((ex.get('harvest_source') or {}).get('at')),
         ('text_layer_land', 'loop_v2_stage2'), 'explore'),
        ('research arms (research_arms.json, research_arms_pending.json: the research feed)',
         ('explore.arms_waiting', 'explore.arms_next_round'), max(arms) if arms else None, (), None),
        ("the research writer's yield (research_feed_state.json)", ('explore.yield',),
         _epoch_of((ex.get('yield') or {}).get('at')), (), None),
        ("loop v2's judged batches and holdout reads (loop2.log)", ('hunt.loop2_rounds', 'gate.loop2_holdout_reads'),
         max(l2hg) if l2hg else None, ('loop_v2_stage2',), None),
    ]


def _layers_off(path=LAYERS_OFF_JSON):
    """LAYERS_OFF.json (the hold on strategy layers) as a dict, {} when there is none"""
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {'why': 'LAYERS_OFF.json holds'}
    except FileNotFoundError:
        return {}
    except (OSError, ValueError):
        return {'why': 'LAYERS_OFF.json holds (not readable as JSON)'}


def rsi_fresh(meter, now=None, paused=None, layers=None, mtime=os.path.getmtime, l2=None, improves=None):
    """LIVE-FRESH: the page's copy of the RSI meter with no old number drawn as current. A part whose every source is older
    than RSI_OFF_H moves to rsi.paused - its fields' last values, the date of its newest output and why its loop is off -
    and its fields read None in place (every key stays: the page and live_workflows read them). The explore stage's clock
    moves with its ideas only when they are paused ON PURPOSE (a writer job off with its reason, or LAYERS_OFF.json): its
    stall line leaves 'stalls' and its limit reads None (no stall limit while paused on purpose); last_h keeps its honest
    age. A stall nobody chose stays a stall. improves: rsi_improves()'s block, set as rsi.improves_now. paused, layers, l2:
    the jobs paused on purpose, the layer hold and loop2_last() (None reads each)."""
    if not isinstance(meter, dict) or not isinstance(meter.get('last_h'), dict):
        return meter
    m = json.loads(json.dumps(meter))                        # the page's copy; the meter's own file is never changed
    now = time.time() if now is None else now
    paused = paused_writers() if paused is None else paused
    layers = _layers_off() if layers is None else layers
    l2 = loop2_last() if l2 is None else l2
    out, stages = [], []
    for what, fields, newest, writers, stage in rsi_sources(m, now, mtime, l2):
        if newest is not None and now - newest <= RSI_OFF_H * 3600:
            continue
        whys = (['LAYERS_OFF.json: %s' % str(layers.get('why') or 'held')[:110]] if layers and 'text_layer_land' in writers else [])
        whys += ['%s %s' % (j, str(paused[j])[:110]) for j in writers if j in paused]
        on_purpose = bool(whys)
        why = '; '.join(dict.fromkeys(whys)) or 'no running job writes it'
        e = {'what': what, 'since': _iso(newest) if newest else None, 'why': why, 'on_purpose': on_purpose,
             'writers': list(writers), 'fields': {}}
        for f in fields:
            ok, v = _path_get(m, f)
            if ok and v is not None:
                e['fields'][f] = v
                _path_set(m, f, None)
        lh = (m.get('last_h') or {}).get(stage) if stage else None
        if stage and on_purpose and (lh is None or lh > RSI_OFF_H):
            gone = [s for s in m.get('stalls') or [] if str(s).startswith(stage + ':')]
            m['stalls'] = [s for s in m.get('stalls') or [] if s not in gone]
            e.update(stage=stage, stalls=gone)
            if isinstance(m.get('limit_h'), dict) and m['limit_h'].get(stage) is not None:
                e['limit_h'] = m['limit_h'][stage]
                m['limit_h'][stage] = None
            stages.append(stage)
        if not e['fields'] and 'stage' not in e:
            continue
        e['line'] = 'paused: %s since %s (%s)' % (what, time.strftime('%Y-%m-%d', time.gmtime(newest)) if newest
                                                  else 'before its records', why)
        out.append(e)
    m['paused'] = out
    m['paused_line'] = ' · '.join(e['line'] for e in out)
    m['paused_stages'] = stages
    m['fresh_rule'] = ('a part whose every source is older than %d h is listed in paused with its last values, its date and '
                       'why, never drawn as current' % RSI_OFF_H)
    if improves is not None:
        m['improves_now'] = improves
    return m


def ledger_24h_read(path=LEDGER_CACHE, call=None, clock=time.time, every_s=LEDGER_EVERY_S):
    """LIVE-FRESH: the hub ledger's newest rows (the do-not-repeat ledger search_ledger reads: /api/v2/ledger) - id,
    verdict, by and time only - cached every_s in path; a failed read serves the last good copy with its error"""
    now = clock()
    try:
        with open(path, encoding='utf-8') as f:
            last = json.load(f)
    except (OSError, ValueError):
        last = None
    last = last if isinstance(last, dict) else None
    at = _epoch_of((last or {}).get('at'))
    if last is not None and at is not None and 0 <= now - at < every_s:
        return last
    try:
        lr = within(call or (lambda: _hub().call('/api/v2/ledger?limit=500', tries=1, timeout=LEDGER_S, deadline=LEDGER_S)),
                    LEDGER_S + 1)
        rows = lr if isinstance(lr, list) else ((lr or {}).get('rows') or [])
        keep = [{'id': r.get('id'), 'verdict': r.get('verdict'), 'by': r.get('by'), 'at': r.get('at')}
                for r in rows if isinstance(r, dict)]
        ats = [t for t in (_epoch_of(r['at']) for r in keep) if t]
        doc = {'at': _iso(now), 'rows': [r for r in keep if (_epoch_of(r['at']) or 0) >= now - 2 * 86400],
               'read': len(keep), 'oldest': _iso(min(ats)) if ats else None, 'source': 'the hub ledger (/api/v2/ledger?limit=500)'}
    except Exception as e:                                   # noqa: BLE001 (the last good copy stays, marked)
        why = 'the hub ledger not read: %s' % (str(e)[:100] or e.__class__.__name__)
        return dict(last, error=why) if last is not None else {'rows': [], 'error': why}
    try:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(doc, f)
        _safe_replace(tmp, path)
    except OSError:
        pass
    return doc


def _at_epoch(v):
    """an ISO time or an epoch number -> epoch s, None when neither"""
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return float(v)
    return _epoch_of(v)


def rsi_improves(now=None, land_lines=None, gh=None, ledger=None, hall=None):
    """LIVE-FRESH: what improves the system NOW, each part from its own record over the last 24 h, with its newest time and
    its source: landings (the landers' LANDED lines, land_events.jsonl), the runner study runs (the new org's study_workers
    and study_run runs, the GitHub fleet cache), study verdicts (the hub ledger search_ledger reads) and GPU hunt turns
    (gpu_coin_loop_hall.json: a turn that landed rows, by tag and time). A source that cannot be read says so on its part
    (n None and 'error'), never a 0. gh, ledger, hall, land_lines: a test's records (None reads them)."""
    now = time.time() if now is None else now
    lo = now - 86400
    out = {'hours': 24, 'at': _iso(now)}
    try:
        ats = []
        for ln in (_tail_lines(LAND_EVENTS, 2 << 20) if land_lines is None else land_lines):
            try:
                e = json.loads(ln)
            except ValueError:
                continue
            t = _epoch_of(e.get('at')) if isinstance(e, dict) and str(e.get('kind') or '').upper() == 'LANDED' else None
            if t is not None and lo <= t <= now + 60:
                ats.append(t)
        out['landings'] = {'n': len(ats), 'at': _iso(max(ats)) if ats else None}
    except Exception as e:                                   # noqa: BLE001
        out['landings'] = {'n': None, 'error': str(e)[:100] or e.__class__.__name__}
    out['landings']['source'] = "records/land_events.jsonl (the landers' LANDED lines)"
    g = gh_fleet_cached() if gh is None else gh
    if isinstance(g, dict) and g.get('runs') is not None and not (g.get('error') and not g.get('at')):
        b = gh_fleet_block(g, now)
        sr = b['study_runs_24h']
        out['runner_studies'] = dict(sr, n=sr['runs'], read_at=g.get('at'))
        if g.get('error'):
            out['runner_studies']['error'] = g['error']
    else:
        out['runner_studies'] = {'n': None, 'error': (g or {}).get('error') or 'the GitHub fleet cache is not written yet'}
    out['runner_studies']['source'] = 'gh api repos/%s/actions/runs: study_workers.yml and study_run.yml' % GH_FLEET_REPO
    lg = ledger if ledger is not None else _w_json(LEDGER_CACHE, None)
    if isinstance(lg, dict) and isinstance(lg.get('rows'), list) and lg.get('at'):
        rs = [r for r in lg['rows'] if isinstance(r, dict) and lo <= (_epoch_of(r.get('at')) or 0) <= now + 60]   # finding 12: a future stamp is clock skew, not a verdict
        by = {}
        for r in rs:
            by[str(r.get('verdict') or 'none')] = by.get(str(r.get('verdict') or 'none'), 0) + 1
        out['verdicts'] = {'n': len(rs), 'kept': by.get('kept', 0), 'refuted': by.get('refuted', 0), 'void': by.get('void', 0),
                           'by_verdict': by, 'at': max((r.get('at') for r in rs if r.get('at')), default=None),
                           'read_at': lg.get('at')}
        if lg.get('oldest') and (_epoch_of(lg['oldest']) or 0) > lo:
            out['verdicts']['capped'] = 'the read holds the newest %s rows, back to %s only' % (lg.get('read'), lg['oldest'])
        if lg.get('error'):
            out['verdicts']['error'] = lg['error']
    else:
        out['verdicts'] = {'n': None, 'error': (lg or {}).get('error') or 'the ledger cache is not written yet'}
    out['verdicts']['source'] = 'the hub ledger (/api/v2/ledger, what search_ledger reads)'
    h = _w_json(GPU_HALL_F, None) if hall is None else hall
    if isinstance(h, dict):
        turns, rows_n = set(), 0
        for tag, rs in h.items():
            for r in rs if isinstance(rs, list) else []:
                t = _at_epoch((r or {}).get('at')) if isinstance(r, dict) else None
                if t is not None and lo <= t <= now + 60:
                    rows_n += 1
                    turns.add((tag, t))
        out['gpu_hunt_turns'] = {'n': len(turns), 'rows': rows_n, 'tags': len({k for k, _ in turns}),
                                 'at': _iso(max(t for _, t in turns)) if turns else None}
    else:
        out['gpu_hunt_turns'] = {'n': None, 'error': 'gpu_coin_loop_hall.json not readable'}
    out['gpu_hunt_turns']['source'] = 'gpu_coin_loop_hall.json (a hunt turn that landed rows: its tag and time)'
    word = lambda p: '?' if out[p].get('n') is None else str(out[p]['n'])     # noqa: E731
    out['line'] = ('24 h: %s landings · %s runner study runs · %s study verdicts (%s kept) · %s GPU hunt turns'
                   % (word('landings'), word('runner_studies'), word('verdicts'),
                      '?' if out['verdicts'].get('n') is None else out['verdicts'].get('kept'), word('gpu_hunt_turns')))
    return out


HUB_TABLES_S = 30     # 11-08: the hub's twelve room tables took 7.9 s at rest and 40-80 s under load, untimed, before key_table


def hub_tables():
    """the hub's room tables (fleet_seats.read_tables), at most HUB_TABLES_S s"""
    import fleet_seats as FS
    return within(FS.read_tables, HUB_TABLES_S)


def box_hunts():
    """the hunts the autopilot runs on the box now (coin_hunt.py run <TAG>), or None when the box does not answer"""
    r = subprocess.run(SSH + ["ps -eo args | grep '[c]oin_hunt.py run' | awk '{print $NF}'"], capture_output=True, text=True,
                           timeout=step_timeout(40), creationflags=FLAGS)
    return sorted(set((r.stdout or '').split())) if r.returncode == 0 else None


class FeedBudget(Exception):
    """an optional stage skipped because the run is past FEED_BUDGET_S (main's own except keeps that block's last good value)"""


def note_killed(path=STAGES_FILE):
    """11-10 (site's doctor: live_loop_feed KILLED at 180 s 35 times on 11-09): the run before this one did not finish
    (a stage still 'running', or no 'write'), so the jobs runner killed it. Its stages go to <path>.killed.jsonl, one line
    per killed run, so the slow stage is known later and not only for the 2 minutes until the next run."""
    try:
        with open(path, encoding='utf-8') as f:
            last = json.load(f)
    except (OSError, ValueError):
        return False
    st = last.get('stages') or {}
    if 'write' in st and not any(isinstance(v, dict) for v in st.values()):
        return False
    try:
        with open(path + '.killed.jsonl', 'a', encoding='utf-8') as f:
            f.write(json.dumps(last) + '\n')
    except OSError:
        return False
    return True


def unstage(names=TIMED, g=None):
    """LIVE-FIT: put every stage time_stages wrapped back to its own function, so a second run in the same process (a test,
    or a supervisor that calls main twice) never reads the first run's start in the budget check."""
    g = globals() if g is None else g
    for n in names:
        fn = g.get(n)
        if callable(fn) and hasattr(fn, '__wrapped__'):
            g[n] = fn.__wrapped__


_REC = {}     # the run in progress: {'rec': ..., 'clock': ..., 'save': callable} - mark() writes into it; empty outside a run


def mark(what):
    """LIVE-STAGES-D (site's brief part D, row FEED-STAGES-TIMED): name what the round is doing RIGHT NOW. A round also
    spends seconds in blocks that are not stages (the goal meter, the world, the first flush, the workflows tab), and
    `feed_stages.json` used to hide them: site measured ~16 s before the first stage, ~34 s between deploy_page and
    refresh_usage, ~41 s between engine_view and fleet_hour_now. A mark leaves a point in the run's own record, so
    timeline_of() names those seconds instead of leaving them untimed. A no-op outside a run (a test, a helper import)."""
    rec = _REC.get('rec')
    if not rec:
        return
    clock = _REC.get('clock') or time.time
    rec.setdefault('marks', []).append({'at': round(clock() - rec['start'], 1), 'what': str(what)[:40]})
    save = _REC.get('save')
    if callable(save):
        save()


def timeline_of(rec, now=None, floor=1.0):
    """EVERY second of the run, named: the stages it timed and, between them, the block the last mark says was running.
    Answers {'wall_s', 'in_stages_s', 'untimed_s', 'largest_untimed_s', 'segments': [{'at', 'what', 's'}]}; a second that
    no stage and no mark covers is the word 'untimed', which is what this row exists to make impossible. The one rule to
    keep it honest: put a mark() before every long block that is not a timed stage."""
    now = time.time() if now is None else float(now)
    wall = round(now - rec['start'], 1)
    spans = {}
    for name, st in (rec.get('starts') or {}).items():
        d = (rec.get('stages') or {}).get(name)
        st = float(st)
        if isinstance(d, dict):                                # still running: its end is now
            end = wall
        elif isinstance(d, (int, float)):                      # done: start + its own seconds
            end = st + float(d)
        elif isinstance(d, str):                               # 'skipped' / 'cut at 20s': nothing timed to add
            end = st
        else:
            continue
        spans[name] = (st, max(st, min(end, wall)))
    pts = set()
    for a, b in spans.values():
        pts.add(round(a, 1))
        pts.add(round(b, 1))
    for m in rec.get('marks') or []:
        pts.add(round(float(m['at']), 1))
    pts = sorted(p for p in pts if 0 <= p <= wall)
    segs, cur = [], 0.0
    for p in pts + [wall]:
        if p - cur < floor:
            continue
        mid = (cur + p) / 2.0
        what = next((n for n, (a, b) in spans.items() if a <= mid <= b), None)
        if what is None:
            before = [m for m in (rec.get('marks') or []) if float(m['at']) <= mid]
            what = str(before[-1]['what']) if before else 'untimed'
        segs.append({'at': round(cur, 1), 'what': what, 's': round(p - cur, 1)})
        cur = p
    unt = [s for s in segs if s['what'] == 'untimed']
    blocks = {}
    for s in segs:                                         # the named blocks that are not stages, as their own totals
        if s['what'] not in spans and s['what'] != 'untimed':
            blocks[s['what']] = round(blocks.get(s['what'], 0.0) + s['s'], 1)
    return {'wall_s': wall,
            'in_stages_s': round(sum(s['s'] for s in segs if s['what'] in spans), 1),
            'blocks': blocks,
            'named_s': round(sum(s['s'] for s in segs if s['what'] != 'untimed'), 1),
            'untimed_s': round(sum(s['s'] for s in unt), 1),
            'largest_untimed_s': round(max([s['s'] for s in unt] or [0.0]), 1),
            'segments': segs}


def time_stages(names=TIMED, path=STAGES_FILE, g=None, clock=time.time, budget=None, born=None, caps=None,
                reserve=WRITE_RESERVE_S):
    """wrap each named stage so a run records {stage: seconds} as it goes (the file is rewritten after every stage, so a run
    the jobs runner kills still shows the stage it was in: 'running' with its start), AND prints a flushed line per stage so
    the killed run's own log names the step. caps {stage: seconds}: the stage runs under within(fn, left_for(cap, reserve)),
    so no network/hub/ssh/subprocess step can run past DEADLINE; a stage with no time left is skipped ('skipped: no time').
    11-07 00:5xZ (engine): the feed was KILLED at its 180 s limit 192 of 487 runs since 11-06 and one run of it takes 15 s;
    the job's log keeps only the last line, so the slow stage was unknown."""
    g = globals() if g is None else g
    if born is not None and hasattr(born, 'timestamp'):
        if getattr(born, 'tzinfo', None) is None and hasattr(born, 'replace'):
            import datetime as dt
            born = born.replace(tzinfo=dt.timezone.utc).timestamp()   # a naive datetime is UTC, never the host's local zone (CODEX-VERIFY 12-06)
        else:
            born = born.timestamp()                       # a tz-aware born mixes with the epoch float clock() (AUDIT-FIX t_261204213604e1c97a #1)
    rec = {'pid': os.getpid(), 'start': clock() if born is None else min(float(born), clock()), 'stages': {},
           'starts': {}, 'marks': []}                     # LIVE-STAGES-D: stage start offsets and the run's own marks
    _REC.clear()
    _REC.update({'rec': rec, 'clock': clock, 'save': None})
    note_killed(path)
    try:
        _safe_replace(path, path + '.prev')                  # the run before (a killed one) stays readable beside this one
    except OSError:
        pass

    def save():
        try:
            rec['timeline'] = timeline_of(rec, clock())   # LIVE-STAGES-D: the whole run named, rewritten after every stage
        except Exception:                                 # noqa: BLE001 (the timeline never costs a run its record)
            pass
        try:
            tmp = path + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as f:
                json.dump(rec, f)
            _safe_replace(tmp, path)
        except OSError:
            pass
    _REC['save'] = save

    def wrap(name, fn):
        def run(*a, **kw):
            t = clock()
            if name in LOCAL_STEPS:                       # LIVE-PAGE-FROZEN: a local file step always runs
                rec['stages'][name] = {'running': round(t - rec['start'], 1)}
                rec.setdefault('starts', {})[name] = round(t - rec['start'], 1)
                save()
                try:
                    v = fn(*a, **kw)
                finally:
                    rec['stages'][name] = round(clock() - t, 1)
                    save()
                    print('%s: %.1fs' % (name, rec['stages'][name]), flush=True)
                return v
            if budget is not None and name not in ESSENTIAL and t - rec['start'] > budget:
                # 11-07: under load every stage ran 5-10x its time (read_box 24 s, key_table 17 s, engine_view 20 s) and the jobs
                # runner KILLED the run at 180 s before write(): the page kept old data. Now the late optional stages are
                # skipped (their blocks keep the last good value) and the data is always written.
                rec['stages'][name] = 'skipped'
                save()
                print('%s: skipped (past %d s)' % (name, budget), flush=True)
                raise FeedBudget('%s skipped: the run is past %d s' % (name, budget))
            rec['stages'][name] = {'running': round(t - rec['start'], 1)}
            rec.setdefault('starts', {})[name] = round(t - rec['start'], 1)
            save()
            bounded = caps is not None and name in caps
            secs = 0.0
            if bounded:                                       # LIVE-FIT: its own cap, cut to what is left of DEADLINE
                cap = caps[name]
                secs = max(0.0, min(cap, _remaining() - 2)) if name in LAST else left_for(cap, reserve)
                if secs <= 0:
                    rec['stages'][name] = 'skipped: no time'
                    save()
                    print('%s: skipped: no time' % name, flush=True)
                    raise FeedBudget('%s skipped: no time left' % name)
                print('%s: start (%ds left)' % (name, int(_remaining())), flush=True)
            try:
                v = within(lambda: fn(*a, **kw), secs) if bounded else fn(*a, **kw)
            except TimeoutError:
                if not bounded:
                    raise
                rec['stages'][name] = 'cut at %ds' % int(secs)
                save()
                print('%s: cut at %ds' % (name, int(secs)), flush=True)
                raise
            except Exception:
                rec['stages'][name] = round(clock() - t, 1)
                save()
                print('%s: failed after %.1fs' % (name, clock() - t), flush=True)
                raise
            rec['stages'][name] = round(clock() - t, 1)
            save()
            print('%s: %.1fs' % (name, rec['stages'][name]), flush=True)
            return v
        run.__wrapped__ = fn
        return run
    for n in names:
        if callable(g.get(n)) and not hasattr(g[n], '__wrapped__'):
            g[n] = wrap(n, g[n])
    return rec


# LIVE-LOCAL (engine 11-15, row of the admin's "every tab shows old or incorrect info", site's map of the causes): the box
# stopped rebuilding ~/engine_loop/live/live.json at 11-14T02:01:34Z (its builders live only on engine/fleet-loop and
# GitHub is off since 11-14), but the feed copied 44 of its keys whole every minute and said fed.ok true because the
# read worked. The feed no longer reads that file (nor fleet_loop.py live, read_loop2 or room_health on the box): each key
# with a live successor is rebuilt here from the laptop's own records, every other one LEAVES the feed (LEFT), so the page
# never draws a 39 h old number as now.
FEED_SCHEMA = 'b4l.loop_live/2'
_HOME = os.path.expanduser('~')
AGENT_TABLE = os.path.join(ENG_HOME, 'agent_table.json')                 # tools/agent_table.py OUT
AGENT_CALLS = os.path.join(ENG_HOME, 'agent_calls.json')                 # site's agent_calls.py writer: {"at", "rows": [...]}
ROUTER_JSON = os.path.join(ROUTER_HOME, 'census', 'router.json')        # the router this laptop builds (router_build)
CENSUS_JSON = os.path.join(ROUTER_HOME, 'census', 'census.json')
GPU_HALL_F = os.path.join(ENG_HOME, 'gpu_coin_loop_hall.json')           # tools/gpu_coin_loop.py: {tag: [{score, individual, at}]}
LAB_STATE = os.path.join(REPO, 'studies', 'lab', 'state.json')           # tools/lab_state.py
OC_HOME = os.path.join(_HOME, 'B4L_OpenCode')                            # <seat>/data/opencode/opencode.db, <seat>/state/waker.log
HERMES_HOME = os.path.join(_HOME, 'AppData', 'Local', 'hermes', 'profiles')
def _hermes_seats():
    """LIVE-AUTO: the free Hermes seats from agent_ctl's roster (a rename or a new seat needs no edit here)"""
    try:
        sys.path.insert(0, os.path.join(_HOME, 'B4L_CommandCenter')) if os.path.join(_HOME, 'B4L_CommandCenter') not in sys.path else None
        import agent_ctl as _A
        got = tuple(a['name'] for a in _A.AGENTS if a.get('harness') == 'hermes' and str(a.get('what') or '').startswith('free fleet'))
        return got or ('router1', 'router2', 'router3', 'router4')
    except Exception:                       # noqa: BLE001
        return ('router1', 'router2', 'router3', 'router4')


HERMES_SEATS = _hermes_seats()                                            # <seat>/state.db, logs/agent.log, logs/errors.log
CTL_LOG = os.path.join(_HOME, 'B4L_CommandCenter', 'agent_ctl.log')      # agent_ctl's log: '<at> door fault <agent> <why>'
LW_BOX = os.path.join(ENG_HOME, 'live_workflows_box.json')               # live_workflows.BOX_CACHE ({t, v}: its ssh to the box)
LW_AG = os.path.join(ENG_HOME, 'live_workflows_agents.json')             # live_workflows.AG_CACHE
RSI_GATE_HOME = os.path.expanduser(os.environ.get('B4L_COIN_HUNT_HOME', '~/engine_loop/coin_hunt'))   # rsi_meter.GATE_HOME
RSI_LOOP2_LOG = os.path.join(os.environ.get('B4L_LOOP2_HOME') or os.path.join(_HOME, 'engine_loop', 'loop2'), 'loop2.log')
GC_VERSIONS = os.path.join(_HOME, 'Desktop', 'bull4life_engine_v9', 'master_builds', 'VERSIONS.md')   # gain_chain_read.VERSIONS
FLEET_S = 25          # BUSY-LAPTOP: the seat stores (opencode.db, state.db of every seat) read past 10 s under load
LOCAL_S = 10          # each rebuilt section's own slice of the deadline: laptop files only (measured well under 1 s each)
BOX_PART_MAX_S = 900  # fed.ok: every part still read from the box is at most 15 min old

# the keys that left the feed 11-15, each with its reason (a key with no live successor is not faked)
LEFT = {
    'window_h': "the box loop's window: the box stopped writing live.json 11-14T02:01Z",
    'fleet_models': 'empty on the box', 'rest': 'empty on the box', 'errors': 'empty on the box',
    'fleet_live_errors': 'empty on the box',
    'pipe': "loop v2's card pipe on the box (parked 11-05); the free seats' flow is in 'flow' (free_flow.jsonl)",
    'shortlist': "loop v2's shortlist on the box (parked 11-05)",
    'loop': "the box loop's live view (loop v2 parked 11-05)",
    'loop2': 'loop v2 on the box (parked 11-05); it carried the trunk\'s knob values',
    'keys': "the box router's key table; calls per key are in agent_calls (site's agent_calls.json)",
    'slot_calls': "the box router's calls per key and model; calls are in agent_calls (no model there)",
    'limits': "the box router's dead-slot list of 10-24",
    'fleet_detail': "the runner room tables of the old GitHub accounts (suspended 11-14); the seats are in 'fleet', their "
                    "calls in agent_calls; the new org's runners are in 'gh_fleet' and world.agents (kind 'runner')",
    'github': "the old GitHub accounts (suspended since 11-14); the new org Bull4LifeOS/fleet (since 12-06) is 'gh_fleet'",
    'workflows': "the old accounts' workflow call counts (suspended 11-14); the new org's runs per workflow are "
                 "gh_fleet.last_24h",
    'minutes': "the old accounts' GitHub minutes (suspended 11-14); the new org's runner minutes, with no cap, are "
               "gh_fleet.last_24h.runner_minutes",
    'scoreboard': "the runner rooms' seat scoreboard (a GitHub run)",
    # LIVE-DEAD-SECTIONS (engine_helper 11-23, row t_26112318454859f3d4): four sections read the runner rooms, retired 11-14
    'compute': "the old accounts' GitHub workflow runs (suspended 11-14); the new org's runs are 'gh_fleet' (the page's "
               "compute mark reads it); the laptop's CPU, RAM and card are on the world card",
    'request_meter': "the room request meter (the runner rooms' tool calls, off 11-14); the requests per key are the calls "
                     "file's (agent_calls), which the page draws",
    'sizing': "the room sizing (agents per key from the room meter, off 11-14); the page sizes from the calls file",
    'proof': 'the box proof run of 10-29 (its studies ran on GitHub)',
    'room_health': "tools/room_errors.py on the box (the runner rooms); why agents stop is in 'stops'",
    'disk': "the box's disk (the box runs the bot only)",
    'sig': "the box file's signature", 'box_at': "the box file's time", 'changed_at': "the box file's change time",
    'fleet_hub_error': "the hub's runner room tables (retired 11-14)",
}
LEFT.update({k: 'loop v1, frozen since 10-25' for k in (
    'ticker', 'plan_ideas', 'kinds_day', 'wins_day', 'replicated_day', 'replicated_counts', 'feed', 'niches', 'wins',
    'promoted', 'candidates', 'loop_v1')})
ROUTER_KEYS = ('routes', 'kinds', 'models', 'router_written')


def _ro_db(path):
    """a session store opened read-only (the seat owns it; nothing here writes it)"""
    import sqlite3
    return sqlite3.connect('file:%s?mode=ro' % path.replace(os.sep, '/'), uri=True, timeout=2)


def _store_mtime(db):
    """a WAL store's own time: the newer of the db and its -wal"""
    return max([os.path.getmtime(p) for p in (db, db + '-wal') if os.path.exists(p)] or [0.0]) or None


def oc_seat(name, db):
    """an OpenCode seat from its opencode.db: the model and the time of its last answer (never a word of it)"""
    c = _ro_db(db)
    try:
        row = c.execute("SELECT time_created, data FROM session_message WHERE type='assistant' "
                        "ORDER BY time_created DESC LIMIT 1").fetchone()
    finally:
        c.close()
    m = (json.loads(row[1]).get('model') or {}) if row else {}
    return {'agent': name, 'harness': 'opencode', 'model': m.get('id') or '', 'provider': m.get('providerID') or '',
            'last_call': _iso(row[0] / 1000.0) if row else None}


def hermes_seat(name, db):
    """a Hermes seat from its state.db: its newest session's model and the time of its last answer"""
    c = _ro_db(db)
    try:
        last = c.execute("SELECT max(timestamp) FROM messages WHERE role='assistant'").fetchone()
        ses = c.execute('SELECT model FROM sessions ORDER BY started_at DESC LIMIT 1').fetchone()
    finally:
        c.close()
    return {'agent': name, 'harness': 'hermes', 'model': (ses[0] if ses else '') or '', 'provider': '',
            'last_call': _iso(float(last[0])) if last and last[0] else None}


def seat_stores(oc_home=None, hermes_home=None, hermes_seats=HERMES_SEATS):
    """every free seat on the laptop from its own session store (READS['seats']: ok when every store read)"""
    import glob
    out, bad, mts = [], [], []
    stores = [(os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(db)))), db, oc_seat)
              for db in sorted(glob.glob(os.path.join(oc_home or OC_HOME, '*', 'data', 'opencode', 'opencode.db')))]
    stores += [(n, os.path.join(hermes_home or HERMES_HOME, n, 'state.db'), hermes_seat) for n in hermes_seats]
    for name, db, fn in stores:
        try:
            out.append(fn(name, db))
            mts.append(_store_mtime(db))
        except Exception as e:                           # noqa: BLE001 (one store that cannot be read is named, the rest stand)
            why = str(e)[:80] or e.__class__.__name__
            bad.append('%s: %s' % (name, why))
            out.append({'agent': name, 'harness': fn.__name__.split('_')[0], 'error': 'store not readable: %s' % why})
    _read('seats', not bad and bool(out), max([m for m in mts if m] or [0]) or None, '; '.join(bad) or 'no seat store')
    return out


def fleet_block(seats, agents, roster=None):
    """THE FLEET (was the box's runner rows): one row, the laptop, with every free seat - its harness, model and last
    answer from its own store, its state and row from the world's agents (hub registry, agent_ctl, the app sessions)"""
    by = {a.get('name'): a for a in agents or [] if isinstance(a, dict)}
    cur = seat_namer()                                   # a store is named by its folder (opencode1), the world by star name (polaris)
    rows = []
    for s in seats or []:
        # SEAT-NAME-JOIN (live-true-machines 11-19) and fleet-name-join-states-unknown (live-true-more 11-19): a seat is named
        # after its store folder (opencode1) while world.agents uses the star names (polaris) since NO-OLD-NAMES 11-17; the
        # join tries the star name first, then the store id, so a working seat never reads 'unknown'. The row is named by
        # its star name ('agent' and 'name'); 'id' keeps the store id, the name the call counts use.
        nm = cur(s.get('agent'))
        a = by.get(nm) or by.get(s.get('agent')) or by.get(_seat_current(s.get('agent'))) or {}
        if not by.get(nm) and s.get('agent') in by:
            nm = s.get('agent')
        r = {'agent': nm, 'id': s.get('agent'), 'harness': s.get('harness'), 'model': s.get('model') or a.get('model') or '',
             'provider': s.get('provider') or '', 'last_call': s.get('last_call'), 'state': a.get('state') or 'unknown',
             'task': a.get('row') or '', 'name': a.get('name') or _seat_current(s.get('agent'))}   # ROOM-CALLS: the star name
        if s.get('error'):
            r['error'] = s['error']
        if not r['model'] and roster:                    # TABLE-ROSTER: a seat with no model of its own takes the table's
            r['model'] = next((_table_model(w) for w in roster if w.get('id') in (r['agent'], r['id'])), '')
        rows.append(r)
    have = {r['agent'] for r in rows} | {r['id'] for r in rows}
    for w in roster or []:                               # TABLE-ROSTER: a free seat the table lists and the stores do not
        if w.get('class') == 'free_seat' and w.get('id') not in have:
            a = by.get(w['id']) or {}
            rows.append({'agent': w['id'], 'id': w['id'], 'harness': w.get('harness'), 'model': _table_model(w), 'provider': w.get('provider') or '',
                         'last_call': None, 'state': a.get('state') or _table_state(w), 'task': a.get('row') or '', 'name': w['id']})
    lasts = [r['last_call'] for r in rows if r.get('last_call')]
    return [{'runner': None, 'machine': 'laptop', 'room': 'the free seats (OpenCode, Hermes)', 'state': 'running',
             'at': max(lasts) if lasts else None, 'agents': rows}]


def agents_block(world, now=None):
    """THE AGENTS COUNT (was the box's heartbeat counts): world.agents by state.

    AGENTS-SECTION-LAST (atlas 12-02, row t_2612021725013f6de2, from the live_stale meter): a round that misses the
    agents slot is not an unreadable page - world_build already served the LAST GOOD table into world.agents with its
    own time and left the failure beside it in agents_error (AGENTS-LAST, :6799-6811, pinned by
    tools/test_world_agents_last.py). This block used to raise on that error even with the copy in hand, so the page
    drew its agents from the copy and its own section still read not alive: `agents` is named in 79 of the 87 RED
    readings of that meter (11-29 -> 12-02), the top single cause. Now a dated copy is drawn and STAMPED WITH ITS OWN
    AGE (at / stale_s / from, the PHONE-DOOR idiom, :6465-6469); only a round with no dated copy says not readable, so
    an old table never passes for a fresh one and an empty page never passes for a read."""
    now = time.time() if now is None else now
    w = world if isinstance(world, dict) else {}
    ags, err, world_err = w.get('agents'), w.get('agents_error'), w.get('error')
    cp = _epoch_of(w.get('agents_at'))            # the copy's OWN time; None when it carries no readable time
    if world_err or not isinstance(ags, list) or (err and not (ags and cp is not None)):
        raise RuntimeError('world agents not readable: %s' % (world_err or err or 'no list'))
    by = {}
    for a in ags:
        st = str(a.get('state') or 'unknown')
        by[st] = by.get(st, 0) + 1
    o = {'at': w.get('at'), 'total': len(ags), 'working': by.get('working', 0), 'waiting': by.get('waiting', 0),
         'paused': by.get('paused', 0), 'stopped': by.get('stopped', 0), 'by_state': by,
         'rule': "world.agents: the hub's work_status, agent_ctl and the app sessions; 'working' only with a row or a "
                 "thread, else 'waiting'"}
    # GH-FLEET (engine 12-07): the burst's runner jobs (kind 'runner') are one entry each; the agents they run, counted
    rn = [a for a in ags if isinstance(a, dict) and a.get('kind') == 'runner']
    o['runner_jobs'], o['runner_agents'] = len(rn), sum(int(a.get('agents') or 0) for a in rn)
    if isinstance(w.get('table_census'), dict):     # TABLE-ROSTER: the one table's count of each class
        o['table_census'] = dict(w['table_census'])
    if err:                    # the rows are the copy's: the section says when they were read and why it is a copy
        age = max(0, int(now - cp))
        o['at'] = w.get('agents_at')
        o['stale_s'] = age
        o['from'] = 'the last good agents table, %s old - %s' % (_age_text(age), err)
    return o


def routes_block(path=None):
    """THE ROUTER (was the box's copy): routes, kinds, models and its time, from the router.json this laptop builds"""
    d = json.load(open(path or ROUTER_JSON, encoding='utf-8'))
    return {'routes': d.get('routes') or {}, 'kinds': d.get('kinds') or {}, 'models': d.get('models') or [],
            'router_written': d.get('written')}


def flow_block(lines=None, now=None):
    """THE FREE FLOW (successor of the box's card pipe): free_flow.py's newest meter line and its last 24 h"""
    now = time.time() if now is None else now
    rows = []
    for ln in flow_lines() if lines is None else lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if isinstance(r, dict) and _epoch_of(r.get('at')) is not None:
            rows.append(r)
    if not rows:
        raise RuntimeError('free_flow.jsonl: no meter line')
    rows.sort(key=lambda r: _epoch_of(r['at']))
    last, day = rows[-1], [r for r in rows if _epoch_of(r['at']) >= now - 86400]
    return {'at': last.get('at'), 'awake': list(last.get('awake') or []), 'awake_free': last.get('awake_free'),
            'open_free': last.get('open_free'), 'closed_1h': last.get('closed_1h'), 'woken': last.get('woken'),
            'passes_24h': len(day), 'posted_24h': sum(int(r.get('posted') or 0) for r in day),
            'judged_24h': sum(int(r.get('judged') or 0) for r in day), 'passed_24h': sum(int(r.get('passed') or 0) for r in day),
            'source': 'tools/free_flow.py METER (free_flow.jsonl), one line a 15-min pass'}


def agent_calls_block(path=None, now=None):
    """THE CALLS PER AGENT (item 3 of LIVE-LOCAL: site builds the writer, the feed only reads it): agent_calls.json
    {"at", "rows": [{"agent", "key", "provider", "hour", "requests"}]} -> per agent and per key: the hour in progress, the
    hour before it and the 24 h.
    While the file is absent the section says 'not readable' (an unread count is never 0)."""
    now = time.time() if now is None else now
    p = path or AGENT_CALLS
    try:
        d = json.load(open(p, encoding='utf-8'))
    except OSError:
        raise RuntimeError("not readable: %s is not there yet (site's agent_calls.py writer)" % os.path.basename(p))
    except ValueError:
        raise RuntimeError('not readable: %s is not JSON' % os.path.basename(p))
    hours = hour_keys(now)
    agents, keys, unplaced = {}, {}, 0
    keyless = {}                                         # PROVIDER-TABLES-3 #1: the calls with NO key name, PER PROVIDER
    keyless_models = {}                                  # DAY-CAP-RULE: {provider: {model: calls}} of those keyless calls
    for r in (d.get('rows') if isinstance(d, dict) else None) or []:
        if not isinstance(r, dict):
            continue
        h = r.get('hour')
        h = h if isinstance(h, str) and re.match(r'^\d{4}-\d\d-\d\dT\d\d$', h) else _hour_of(h)
        try:
            n = int(r.get('requests') or 0)
        except (TypeError, ValueError):
            continue
        if h not in hours:
            unplaced += h is None
            continue
        i = hours.index(h)
        if not r.get('key') and r.get('provider'):
            # a Hermes seat's call: the harness log names the model and the provider, not the vault key. It counts on its
            # PROVIDER here, because the lumped `''` key below can only name one provider for all of them (this row's fault)
            keyless.setdefault(r['provider'], [0] * len(hours))[i] += n
            if r.get('model'):
                km = keyless_models.setdefault(r['provider'], {})
                km[r['model']] = km.get(r['model'], 0) + n
        a = agents.setdefault(r.get('agent'), {'agent': r.get('agent'), 'by_hour': [0] * len(hours), 'keys': set(),
                                               'providers': set(), 'by_provider': {}, 'by_key': {}, 'models': {}})
        a['by_hour'][i] += n
        if r.get('key'):
            a['by_key'].setdefault(r['key'], [0] * len(hours))[i] += n
        if r.get('provider'):                              # PROVIDERS-TRUTH: an agent over several providers keeps each one's own count
            a['by_provider'].setdefault(r['provider'], [0] * len(hours))[i] += n
        a['keys'].add(r.get('key'))
        a['providers'].add(r.get('provider'))
        k = keys.setdefault(r.get('key'), {'key': r.get('key'), 'provider': r.get('provider'), 'by_hour': [0] * len(hours),
                                           'agents': set(), 'models': {}})
        k['by_hour'][i] += n
        if r.get('model'):                                 # LIVE-TRUE models-not-shown: the model each row's own record names
            for o in (a, k):
                o['models'][r['model']] = o['models'].get(r['model'], 0) + n
        k['agents'].add(r.get('agent'))
    # LIVE-TRUE-HEADLINE: the rolling 60 minutes the writer counts (agent_calls.py last_60m), per agent and per provider;
    # None for a file written before it (the page then names the clock hour it counts)
    w60 = (d.get('last_60m') if isinstance(d, dict) else None) or None
    w60_a, w60_p = {}, {}
    for r in (w60 or {}).get('rows') or []:
        if isinstance(r, dict):
            n = int(r.get('requests') or 0)
            w60_a[r.get('agent')] = w60_a.get(r.get('agent'), 0) + n
            w60_p[(r.get('agent'), r.get('provider'))] = w60_p.get((r.get('agent'), r.get('provider')), 0) + n
    on = w60 is not None
    outa = [{'agent': a['agent'], 'this_hour': a['by_hour'][-1], 'last_hour': a['by_hour'][-2], 'requests_24h': sum(a['by_hour']),
             'by_hour': a['by_hour'], 'last_60m': w60_a.get(a['agent'], 0) if on else None,
             # engine/live-true: a provider's last_60m only when the file has it (absent, never None, on an older file)
             'by_provider': {pv: dict({'this_hour': h[-1], 'last_hour': h[-2]},
                                      **({'last_60m': w60_p.get((a['agent'], pv), 0)} if on else {}))
                             for pv, h in a['by_provider'].items()},
             'by_key': {k: {'this_hour': h[-1], 'requests_24h': sum(h)} for k, h in a['by_key'].items()},
             'keys': sorted(str(x) for x in a['keys'] if x), 'providers': sorted(str(x) for x in a['providers'] if x),
             'models': a['models']}
            for a in agents.values()]
    outk = [{'key': k['key'], 'provider': k['provider'], 'this_hour': k['by_hour'][-1], 'last_hour': k['by_hour'][-2],
             'requests_24h': sum(k['by_hour']), 'by_hour': k['by_hour'],   # LIVE-TRUE: the 24 h chart and the cards' busiest hour
             'agents': len(k['agents']), 'models': k['models']} for k in keys.values()]
    outa.sort(key=lambda r: -r['requests_24h'])
    outk.sort(key=lambda r: -r['requests_24h'])
    return {'at': d.get('at') if isinstance(d, dict) else None, 'hours': hours, 'agents': outa, 'keys': outk,
            'keyless': {p: h for p, h in keyless.items()},   # PROVIDER-TABLES-3 #1: per provider, never a key
            'keyless_models': keyless_models,                # DAY-CAP-RULE: provider_limits counts only the ':free' calls
            'unplaced_rows': unplaced, 'source': "site's agent_calls.py -> agent_calls.json",
            'last_60m': {'from': w60.get('from'), 'to': w60.get('to')} if on else None}


def gpu_loop_block(state_path=None, hall_path=None, now=None):
    """THE GPU COIN LOOP (the hunts moved to the laptop's card): its turns, the gates it sent in 24 h and its hall's size.
    Counts and times only: no individual, no knob, no setting, no score leaves this file."""
    now = time.time() if now is None else now
    sp, hp = state_path or W_GPU, hall_path or GPU_HALL_F
    st = json.load(open(sp, encoding='utf-8'))
    hall = json.load(open(hp, encoding='utf-8'))
    gates = [float(t) for t in (st.get('gate_sent') or {}).values() if isinstance(t, (int, float))]
    rows = [r for v in hall.values() if isinstance(v, list) for r in v if isinstance(r, dict)]
    news = [e for e in (_epoch_of(r.get('at')) for r in rows) if e is not None]
    return {'at': _iso(os.path.getmtime(sp)), 'turns': st.get('turns'), 'rsi_turns': st.get('rsi_turns'),
            'timeboxes': st.get('timeboxes'), 'last_kind': st.get('last_kind'),
            'desk_hunts': st.get('desk_hunts'), 'desk_last': _iso(st['last_desk_at']) if isinstance(st.get('last_desk_at'), (int, float)) else None,
            'warm_tag': (st.get('wt_warm') or {}).get('tag'),
            'gates_sent_24h': sum(1 for t in gates if t >= now - 86400), 'gate_last': _iso(max(gates)) if gates else None,
            'hall': {'tags': len(hall), 'rows': len(rows), 'newest_at': _iso(max(news)) if news else None},
            'source': 'gpu_coin_loop_state.json + gpu_coin_loop_hall.json (tools/gpu_coin_loop.py)'}


def lab_block(path=None, now=None):
    """THE ENGINE LAB (studies/lab/state.json, tools/lab_state.py): its notes and verdicts of the last 24 h by lane and
    status, and the lab fleet's counts. Titles, bodies and metrics stay out (they carry settings)."""
    now = time.time() if now is None else now
    d = json.load(open(path or LAB_STATE, encoding='utf-8'))
    ev = [e for e in d.get('events') or [] if isinstance(e, dict) and _epoch_of(e.get('ts')) is not None]
    day = [e for e in ev if _epoch_of(e['ts']) >= now - 86400]
    lanes, status = {}, {}
    for e in day:
        lanes[str(e.get('lane'))] = lanes.get(str(e.get('lane')), 0) + 1
        status[str(e.get('status'))] = status.get(str(e.get('status')), 0) + 1
    fl = d.get('fleet') if isinstance(d.get('fleet'), dict) else {}
    newest = max((_epoch_of(e['ts']) for e in day), default=None)   # the 24 h window's newest, as events_24h counts
    return {'at': d.get('updated'), 'events_24h': len(day), 'by_lane_24h': lanes, 'by_status_24h': status,
            'newest_event_at': _iso(newest) if newest else None,
            'fleet': {'retired': True, 'why': 'lab fleet retired 10-15', 'updated': fl.get('updated'),
                      'workers': fl.get('workers', 0), 'busy': fl.get('busy', 0), 'idle': fl.get('idle', 0)},
            'source': 'studies/lab/state.json (tools/lab_state.py)'}


# WHY AGENTS STOP (LIVE-LOCAL item 5): the end reasons of the last 24 h, counted per agent from the agents' own logs.
STOP_HOURS = 24
HERMES_STOPS = ((re.compile(r'API call failed after \d+ retries\. HTTP 429'), 'rate limit (429) after its retries'),
                (re.compile(r'API call failed after \d+ retries\. Connection error'), 'connection error after its retries'),
                (re.compile(r'API call failed after \d+ retries\. key_cmd .* timed out'), 'key fetch timed out after its retries'),
                (re.compile(r'API call failed after \d+ retries'), 'model call failed after its retries'),
                (re.compile(r'Non-retryable client error'), 'non-retryable client error'),
                (re.compile(r'Init-time provider resolution failed'), 'no provider at start'))
HERMES_LINE = re.compile(r'^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d),\d+ (?:ERROR|WARNING) (?:\[[^\]]*\] )?(.*)$')
WAKER_STOPS = (('delivery stopped at timeout', 'delivery stopped at timeout'), ('delivery hung', 'delivery hung'),
               ('interrupted', 'interrupted'), ('waker-pick refused', 'waker-pick refused'))
WAKER_LINE = re.compile(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ) (\S+) (.*)$')
DOOR_LINE = re.compile(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ) door fault (\S+) (.*)$')


def _tail_lines(path, nbytes=4 << 20):
    with open(path, 'rb') as f:
        f.seek(0, 2)
        size = f.tell()
        f.seek(max(0, size - nbytes))
        return f.read().decode('utf-8', 'replace').splitlines()


def stop_events(hermes, wakers, ctl_lines, since):
    """[(agent, reason, epoch, source)] from Hermes errors.log lines (local time), each seat's waker.log lines and
    agent_ctl.log's door fault lines, at or after `since`"""
    ev = []
    for agent, lines in (hermes or {}).items():
        for ln in lines:
            m = HERMES_LINE.match(ln)
            if not m:
                continue
            try:
                t = time.mktime(time.strptime(m.group(1), '%Y-%m-%d %H:%M:%S'))     # Hermes writes its local time
            except (ValueError, OverflowError):
                continue
            if t < since:
                continue
            for rx, reason in HERMES_STOPS:
                if rx.search(m.group(2)):
                    ev.append((agent, reason, t, 'hermes errors.log'))
                    break
    for seat, lines in (wakers or {}).items():
        for ln in lines:
            m = WAKER_LINE.match(ln)
            t = _epoch_of(m.group(1)) if m else None
            if t is None or t < since:
                continue
            for word, reason in WAKER_STOPS:
                if word in m.group(3):
                    ev.append((m.group(2) or seat, reason, t, 'waker.log'))
                    break
    for ln in ctl_lines or []:
        m = DOOR_LINE.match(ln)
        t = _epoch_of(m.group(1)) if m else None
        if t is None or t < since or m.group(2) == 'selfcheck' or 'not a door fault' in m.group(3):
            continue
        ev.append((m.group(2), 'door failover (2 faults in a row)' if 'DOOR-FAILOVER' in m.group(3) else 'door fault', t,
                   'agent_ctl.log'))
    return ev


def stops_block(now=None, hermes=None, wakers=None, ctl_lines=None, modes=None):
    """WHY AGENTS STOP: {rows: [{agent, reason, n, last, source}], agents: [{agent, n, last, reasons}]}, newest first,
    over the last STOP_HOURS, and held: [{agent, reason, why, since, source}], every agent agent_ctl's mode file holds
    'paused' now (a lead's Pause or Stop; it takes only Resume), whatever its age. Given no lines it reads the real logs
    and agent_modes.json (READS['stops']); given lines, `modes` is that file's {name: {mode, by, at, why}}."""
    now = time.time() if now is None else now
    real = hermes is None and wakers is None and ctl_lines is None
    mts, bad = [], []
    if real:
        import glob
        hermes, wakers = {}, {}
        for n in HERMES_SEATS:
            p = os.path.join(HERMES_HOME, n, 'logs', 'errors.log')
            try:
                hermes[n] = _tail_lines(p)
                mts.append(os.path.getmtime(p))
            except OSError as e:
                bad.append('%s errors.log: %s' % (n, e.__class__.__name__))
        for p in sorted(glob.glob(os.path.join(OC_HOME, '*', 'state', 'waker.log'))):
            try:
                wakers[os.path.basename(os.path.dirname(os.path.dirname(p)))] = _tail_lines(p)
                mts.append(os.path.getmtime(p))
            except OSError:
                pass                                     # a seat with no waker log yet has stopped nothing
        try:
            ctl_lines = _tail_lines(CTL_LOG)
            mts.append(os.path.getmtime(CTL_LOG))
        except OSError as e:
            ctl_lines = []
            bad.append('agent_ctl.log: %s' % e.__class__.__name__)
        try:
            with open(W_MODES, encoding='utf-8') as f:
                modes = json.load(f) or {}
        except FileNotFoundError:
            modes = {}                                   # agent_ctl writes it at its first press: nothing held yet
        except (OSError, ValueError) as e:
            modes = {}
            bad.append('agent_modes.json: %s' % e.__class__.__name__)
    ev = stop_events(hermes, wakers, ctl_lines, now - STOP_HOURS * 3600)
    rows, per = {}, {}
    for agent, reason, t, src in ev:
        r = rows.setdefault((agent, reason), {'agent': agent, 'reason': reason, 'n': 0, 'last': t, 'source': src})
        r['n'] += 1
        r['last'] = max(r['last'], t)
        a = per.setdefault(agent, {'agent': agent, 'n': 0, 'last': t, 'reasons': {}})
        a['n'] += 1
        a['last'] = max(a['last'], t)
        a['reasons'][reason] = a['reasons'].get(reason, 0) + 1
    out_rows = sorted(rows.values(), key=lambda r: -r['last'])
    out_ag = sorted(per.values(), key=lambda r: -r['last'])
    held = sorted(({'agent': k, 'reason': 'paused by %s' % (v.get('by') or 'someone'), 'why': str(v.get('why') or ''),
                    'since': v.get('at'), 'source': 'agent_modes.json'} for k, v in (modes or {}).items()
                   if isinstance(v, dict) and v.get('mode') == 'paused'), key=lambda h: str(h['since'] or ''), reverse=True)
    for r in out_rows + out_ag:
        r['last'] = _iso(r['last'])
    if real:
        _read('stops', not bad, max(mts) if mts else None, '; '.join(bad))
    return {'at': _iso(max(mts)) if mts else _iso(now), 'hours': STOP_HOURS, 'total': len(ev), 'rows': out_rows,
            'agents': out_ag, 'held': held,
            'sources': {'hermes': 'AppData/Local/hermes/profiles/router1-4/logs/errors.log: a model call that failed after its '
                                  'retries, a non-retryable client error, no provider at start',
                        'opencode': "B4L_OpenCode/<seat>/state/waker.log: 'delivery stopped at timeout', 'delivery hung', "
                                    "'interrupted', 'waker-pick refused'",
                        'door': "B4L_CommandCenter/agent_ctl.log: agent_ctl door-fault ('door fault <agent>'; a judged "
                                "'not a door fault' and the self-check are left out)",
                        'held': "B4L_CommandCenter/agent_modes.json: agent_ctl's own mode file; an agent held 'paused' there (a "
                                "lead's Pause or Stop) takes only Resume"}}


def fed_block(prev=None, now=None, mtime=os.path.getmtime):
    """THE FEED'S OWN STATE: ok only while every part still read from the box is at most BOX_PART_MAX_S old - the
    coin_hunt process list (ssh, this round), live_workflows' cached box read (ssh) and leader_deck.py's deck (ssh and hub,
    rebuilt detached). A part that failed this round keeps the time of its last good read, so its age keeps growing."""
    now = time.time() if now is None else now
    prev = prev if isinstance(prev, dict) else {}
    lastp = prev.get('box_parts') if isinstance(prev.get('box_parts'), dict) else {}

    def last(name):
        return _epoch_of((lastp.get(name) or {}).get('at'))
    r = READS.get('box_hunts')
    parts = {'hunts_running': r['at'] if r and r.get('ok') else last('hunts_running')}
    c = _w_json(LW_BOX, {}) or {}
    v = c.get('v') if isinstance(c, dict) else None
    parts['wf_box'] = float(c['t']) if isinstance(v, dict) and not v.get('error') and c.get('t') else last('wf_box')
    try:
        parts['leader_deck'] = mtime(LEADER_FILE)
    except OSError:
        parts['leader_deck'] = last('leader_deck')
    out, stale = {}, []
    for name, at in parts.items():
        ok = at is not None and now - at <= BOX_PART_MAX_S
        out[name] = {'at': _iso(at) if at else None, 'age_min': round((now - at) / 60.0, 1) if at else None, 'ok': ok}
        if not ok:
            stale.append(name)
    fed = {'at': _iso(now), 'ok': not stale, 'box_parts': out}
    if stale:
        fed['error'] = 'box-read parts over %d min old: %s' % (BOX_PART_MAX_S // 60, ', '.join(stale))
        fed['last_ok'] = prev.get('at') if prev.get('ok') else prev.get('last_ok')
    return fed


def key_table_step(data, cap=None):
    """the key table: key_table() (a timed stage, STEP_CAPS) and then its LIVE seats and calls. AUDIT-M30: the live part
    (the devices route, site's route table, the phones' door counts) ran outside any cap; it now runs through put() at
    LOCAL_S and what is left of DEADLINE, on this round's own reads (round_once), and a slow hub keeps the last good table
    with the error on it instead of costing the round."""
    try:
        mk = calls_meter(data.get('agent_calls'))           # LIVE-DEAD-SECTIONS: per key, from the calls file
        mark('key table')
        rows = key_table(mk)
        put(data, 'key_table', lambda: key_table_live(rows, data.get('agent_calls'),
                                                      round_once('phone_calls_hour', phone_calls_hour)),
            cap=LOCAL_S if cap is None else cap)
        kt = data.get('key_table') if isinstance(data.get('key_table'), list) else []
        # a provider whose keys make no call gets its card too (Orca and NVIDIA had none: their idle limit was invisible)
        # LIVE-DEAD-SECTIONS: this is now the cards' only writer (the room meter's copy left), so a row without a provider
        # cannot cost the round its cards
        data['provider_limits'] = provider_limits(
            dict({r['key']: {'provider': r.get('provider')} for r in kt if r.get('key')}, **mk),
            keyless=keyless_calls(data.get('agent_calls')))     # PROVIDER-TABLES-3 #1: a seat's keyless calls count on its provider
    except Exception as e:                               # noqa: BLE001 (a window too)
        print('key table: %s' % str(e)[:120])


def put(data, key, fn, cap=LOCAL_S):
    """data[key] = fn() within its cap; a failure keeps the last good value with the error on it (a list: as it was) and
    is recorded in ERRORS, so the section is marked dead whatever its shape"""
    mark(key)                                            # LIVE-STAGES-D: this block's seconds are named after the section
    try:
        data[key] = within(fn, left_for(cap))
    except Exception as e:                               # noqa: BLE001 (one section never costs the round)
        why = str(e)[:160] or e.__class__.__name__
        ERRORS[key] = why
        lg = last_good().get(key)
        data[key] = dict(lg, error=why) if isinstance(lg, dict) else (lg if lg is not None else {'error': why})


# DETACHED-CHILDREN (engine 11-28 3:1x AM local; the FEED-CORE-FIRST builder measured 67 of 72 'killed' records in 12 h
# false): the detached children of a round never wrap the round's stages - --warm-ctl was missing, so its time_stages call
# logged the round still running as killed and moved its stage file to .prev
DETACHED = ('--router', '--sync-helper', '--rsi', '--helper-publish', '--warm-ctl')


def public_graph(g):
    """MAP-RED-FEED (forge 12-04, row t_26120401021718c119): the public feed carries no job's script file name.

    A job node's `tool` is the base name of its argv (system_graph: `temp_sweep.py`, `fleet_live_publish.py`) - the file
    name the page's own tools strip from every button, and the one that stopped the whole feed on 12-04 01:07:56Z: site's
    guard refuses a quoted stat head ANYWHERE in the feed (fleet_live_publish.SERVED_HEADS, and fleet_live_check.py on the
    box), so a job whose script is named `temp_...` read as a temperature stat: the feed was refused every 2 min ('a
    machine stat ("temp_)') while the page kept shipping, and bull4life.com's fleet tab sat on the 00:53:23Z feed. The CC's
    own Map keeps the name (it reads system_graph straight, not this copy), so nothing is lost where it is not public.
    """
    for n in (g or {}).get('nodes') or []:
        info = n.get('info') if isinstance(n, dict) else None
        if isinstance(info, dict) and n.get('kind') == 'job':
            info.pop('tool', None)
    return g


def main(argv):
    if '--selftest' in argv:
        os.environ['B4L_LIVE_NO_PICKS'] = '1'           # LIVE-AUTO: the selftest never reads the live pick log
        return selftest()
    if '--helper-publish' in argv:                       # HELPER-PUBLISH: the helper files' own job; never a feed round
        print('LIVE HELPER PUBLISH: %s' % helper_publish())
        return 0
    global JOB_RUN
    JOB_RUN = __name__ == '__main__'                     # PUBLISH-DEADLINE: the job runs this file as a script; a test that
    #                                                      calls main() in a long session is no job run and keeps no deadline
    if not set(argv) & set(DETACHED):
        unstage()                                             # LIVE-FIT: a fresh run wraps its own stages
        time_stages(budget=FEED_BUDGET_S, born=BORN, caps=STEP_CAPS)
        globals()['_ROUND'] = {}                              # AUDIT-M30: this round reads the devices route and the calls once
    if '--rsi' in argv:                                  # the detached build of the RSI meter's file (LIVE-TRUTH-4)
        try:
            rsi_run()
        finally:
            try:
                os.remove(RSI_FILE + '.lock')             # start_detached wrote it; the child releases it
            except OSError:
                pass
        return 0
    if '--router' in argv:                               # the detached build refresh_router starts (11-06)
        print(router_build())
        return 0
    if '--warm-ctl' in argv:                             # the detached agent_ctl refresh (LIVE-NOW-FAST)
        # WARM-CTL-TIMEOUT (engine 11-15 18:3xZ): `agent_ctl list` now takes over 14 s, so the detached refresh timed out on
        # every round, world_cache.json stopped at 17:58Z and the world read dead ("not written in 27 min"). The child is
        # detached and blocks no round, so it waits WARM_CTL_S.
        try:
            print(world_ctl_run(timeout=WARM_CTL_S))
        finally:                                         # CTL-ONCE: the next stale round may start the next child
            try:
                os.remove(W_CTL_LOCK)
            except OSError:
                pass
        return 0
    if '--sync-helper' in argv:                          # the detached hourly scp of helper files (JOBS-RED-3)
        print(sync_helper_run())
        return 0
    READS.clear()
    _last_page = last_good()                             # CARRY-READS: the last page's good reads, for the first flushes
    PREV_READS.clear()
    PREV_READS.update(prev_reads(_last_page))
    globals()['PREV_PAGE_AT'] = _epoch_of((_last_page or {}).get('written')) or 0   # CARRY-PAGE-AGE: the page's own age
    ERRORS.clear()
    _REG.clear()
    _BOARD.clear()
    _CTL.clear()
    # GH-FLEET + LIVE-FRESH (engine 12-07): the new org's call set (its own 10 s) and the hub ledger's newest rows start now,
    # beside the round's first reads: the world's runners and the gh_fleet section wait on this round's call set
    # (round_once), the RSI's improves_now reads the copies they keep (one round old at most), never waiting on either
    import threading as _threading
    for _fn in (gh_fleet_now, ledger_24h_read) if JOB_RUN else ():     # only the job calls out (a test's main() never)
        _threading.Thread(target=lambda f=_fn: _quiet(f), daemon=True).start()
    prev_fed = (_last_page or {}).get('fed')
    # GOAL-FIRST (engine 71810, 11-13 07:3xZ): the fleet's goal meter reads LOCAL result files only (its fold rows are
    # cached), so it is built first and always gets its own 40 s.
    goal_doc, goal_err = None, ''
    # G2-RETIRED (engine 11-16 13:5xZ): the G2 meter counts faults the old accounts' GitHub runners tried (off since 11-14) and its build
    # ran past its 40 s every round under load - its thread kept running after the cut and starved the RSI and fleet
    # reads ('no answer in 25 s'; seat_stores alone takes 0.8 s). The fleet's goal is the engine's gates (goals_block).
    if not G2_RETIRED:
        try:
            mark('goal meter')
            goal_doc = goal_build()
        except Exception as e:                           # noqa: BLE001 (the last good meter stays, marked, once data exists)
            goal_err = str(e)[:160]
    # LIVE-LOCAL (engine 11-15): no box file and no box loop read any more - the round starts from nothing but its own
    # build, and every section below is built on this laptop (or leaves the feed: LEFT).
    data = {'schema': FEED_SCHEMA, 'written': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
    # 11-13 (RSI-H2): the RSI loop as one meter, the loop's headline. LIVE-TRUTH-4: the meter is built OUTSIDE the round by
    # its own detached step (rsi_now reads its file and starts one build when it is due), so the round's load cannot turn
    # the headline into 'no answer in 25 s'; its own 'at' says how fresh it is.
    try:
        mark('rsi')
        data['rsi'] = rsi_now()
        try:                                             # LIVE-FRESH: no old number drawn as current; what improves now
            data['rsi'] = rsi_fresh(data['rsi'], improves=rsi_improves())
        except Exception as e:                           # noqa: BLE001 (the meter as built stands)
            print('rsi fresh: %s' % str(e)[:120], flush=True)
    except Exception as e:                               # noqa: BLE001 (the last good meter stays, marked)
        data['rsi'] = dict(last_good().get('rsi') or {}, error=str(e)[:160])
    # LIVE-TRUE (11-15): the gain chain and the newest ships, laptop files only, set before the first flush like the meter
    try:
        mark('chain')
        data['chain'] = within(chain_block, left_for(CHAIN_S))
    except Exception as e:                               # noqa: BLE001 (the last good chain stays, marked dead by its error)
        data['chain'] = dict(last_good().get('chain') or {}, error=str(e)[:160])
    try:
        mark('ships')
        data['ships'] = ships_block()
    except Exception as e:                               # noqa: BLE001 (the same)
        data['ships'] = dict(last_good().get('ships') or {}, error=str(e)[:160])
    # LIVE-NOW (engine 11-15, row t_2611150131016a6fb8): the world the page draws - laptop and phone, the agents on each,
    # engine and forge as ships, the RSI loop, the retired parts listed. Laptop-local reads only, its own 20 s, and it is set
    # BEFORE the first flush so a later stage that gets cut cannot take the live view with it.
    try:
        # the meter is already built above: world_rsi reuses it instead of paying rsi_build a second time
        mark('world')
        data['world'] = within(lambda: world_build(src={'rsi': lambda now: world_rsi(meter=data.get('rsi'), now=now)}),
                               left_for(WORLD_S))
    except Exception as e:                               # noqa: BLE001 (the last good world stays, marked)
        data['world'] = dict(last_good().get('world') or {}, error=str(e)[:160])
    # LIVE-LOCAL: the sections the box file carried, rebuilt from the laptop's own records
    put(data, 'fleet', lambda: fleet_block(seat_stores(), (data.get('world') or {}).get('agents'), table_roster()), FLEET_S)
    put(data, 'agents', lambda: agents_block(data.get('world')))
    put(data, 'gh_fleet', lambda: gh_fleet_block(gh_fleet_now()), GH_FLEET_S + 2)   # GH-FLEET: the new org's runners
    try:
        mark('routes')
        data.update(within(routes_block, left_for(LOCAL_S)))
    except Exception as e:                               # noqa: BLE001 (the last good router keys stay, marked dead)
        for k in ROUTER_KEYS:
            ERRORS[k] = str(e)[:160] or e.__class__.__name__
            data[k] = last_good().get(k)
    put(data, 'flow', flow_block)
    put(data, 'agent_calls', agent_calls_block)
    put(data, 'stations', lambda: stations_block(board_doing(), board_more(), data.get('rsi')))
    put(data, 'gpu_loop', gpu_loop_block)
    put(data, 'running_now', running_now)                # LIVE-TRUE-HEADLINE: what runs now, from live processes
    put(data, 'lab', lab_block)
    put(data, 'stops', stops_block)
    # GOAL-LINE-LATE (11-13): the page's headline is the fleet's goal meter, built first above; here only its result is placed
    if goal_doc is not None:
        data['fleet_goal'] = goal_doc
    elif not G2_RETIRED:
        data['fleet_goal'] = dict(last_good().get('fleet_goal') or {}, error=goal_err or 'not built')
    # LIVE-FEED-GOALS: engine, site, bot and shared with their counts, and the free fleet's goal named with its n of m
    put(data, 'goals', lambda: goals_block(fleet_doc=data.get('fleet_goal')), GOALS_S)
    put(data, 'work_tree', work_tree_block)              # WORK-TREE-PAGE: the tree the admin follows (engine 11-22)
    if G2_RETIRED:                                       # the section carries the gates' goal, read this round
        fg = (data.get('goals') or {}).get('fleet_goal')
        data['fleet_goal'] = dict(fg) if isinstance(fg, dict) else {'error': 'GATES.md: not read this round'}
    data['fed'] = fed_block(prev_fed)
    data['system'] = system_block()                      # SYSTEM-ON-LIVE: one local file read (job system_map_feed writes it)
    data['machines'] = machines_block()                  # MACHINES-VIEW: the public page's states line (states only)
    # LIVE-TRUE-HEADLINE (engine 11-19 14:22Z, polled): the first flush carried the previous round's engine block, stamped
    # alive=false 'not read this round', for 14-25 s of every round (the page drew its stale calls as live); engine's
    # transcript read (0.2-0.3 s, laptop files) is built here, before the first flush, like the world and the ships
    try:
        mark('engine')
        data['engine'] = engine_view()
        _read('engine', True)
    except Exception as e:                               # noqa: BLE001 (the ship is extra; the page still draws)
        _read('engine', False, None, str(e)[:120])
        data['engine'] = {'agent': 'engine', 'active': False, 'error': str(e)[:120]}
    # LIVE-PAGE-FROZEN (engine 71795, 07:0xZ): a round killed LATER must not cost the page. The core this round already has
    # goes out here, over the last good data, so the optional sections lag one round instead of vanishing; the round flushes
    # again after the stages and after the tab. (flush_page drops every LEFT key, so the last good data cannot bring one back.)
    base = dict(last_good() or {})
    base.update(data)
    flush_page(base)
    mark('usage')
    us = refresh_usage()                                 # 11-01: seat_keeper.py is retired with roster_loop.json; it is no longer run here
    try:
        data['usage'] = json.load(open(os.path.join(USAGE_DIR, 'usage.json'), encoding='utf-8'))
    except (OSError, ValueError):
        data['usage'] = {}
    try:                                                 # LIVE-TRUE: the Claude account's own weekly door joins the Go keys'
        data['usage'] = claude_door(data['usage'])
    except Exception as e:                               # noqa: BLE001 (extra: the other doors stay)
        print('claude door: %s' % str(e)[:120])
    data['provider_doors'] = provider_doors(data['usage'])   # LIVE-TRUE: the provider cards' limit from the doors read above
    try:                                                 # LIVE-TRUE go-pace-panel-empty: agent_ctl's Go pace, read only
        data['go_pace'] = go_pace_day(data['usage'])
    except Exception as e:                               # noqa: BLE001 (the panel says no reading)
        print('go pace: %s' % str(e)[:120])
    try:                                                 # the hunts the autopilot runs on the box now (coin_hunt.py run <TAG>)
        mark('box hunts')
        got = box_hunts()
        _read('box_hunts', got is not None, None, 'the box did not answer')
        data['hunts_running'] = got if got is not None else (last_good().get('hunts_running') or [])
    except Exception as e:                               # noqa: BLE001
        _read('box_hunts', False, None, str(e)[:120])
        data['hunts_running'] = last_good().get('hunts_running') or []
    try:
        mark('model table')
        data['model_table'] = model_table(data)
        data['model_harness'] = MODEL_HARNESS                # MODELS-SETUP: the provider line's harness
    except Exception as e:                                   # noqa: BLE001 (the table is extra; the page still draws)
        data['model_table'] = []
        print('model table: %s' % str(e)[:120])
    data['model_pass'] = model_pass_door()                   # MODEL-PASS-PANEL: the door's own PASS per model, never the dead runner windows
    try:
        mark('gain')
        data['gain'] = gain_block()
    except Exception as e:                                   # noqa: BLE001 (extra)
        data['gain'] = {}
        print('gain: %s' % str(e)[:120])
    try:
        mark('seat audit')
        data['seat_audit'] = seat_audit_block(data.get('world'), data.get('agent_calls'))
    except Exception as e:                                   # noqa: BLE001 (extra too)
        data['seat_audit'] = {}
        print('seat audit: %s' % str(e)[:120])
    # PROVIDERS-LATE (engine 11-16 14:5xZ): built from the FINAL world and call counts - built right after agent_calls it
    # served opencode-go 0 calls and no nous while the same data.js carried capella 209 and rigel 112 this hour
    # LIVE-TRUE-HEADLINE: the transcripts' own Claude count (claude_calls_hour, ~4 s now that it reads the subagents) is
    # read only when the calls file has no Claude row - while it has one, providers_block never uses it
    claude_in_calls = any('anthropic' in (c.get('providers') or []) for c in ((data.get('agent_calls') or {}).get('agents') or []))
    put(data, 'providers', lambda: providers_block((data.get('world') or {}).get('agents'), data.get('agent_calls'),
                                                   phone_calls=round_once('phone_calls_hour', phone_calls_hour),
                                                   claude_calls=None if claude_in_calls else claude_calls_hour()))
    put(data, 'fleet_calls', lambda: fleet_calls(data.get('providers'), (data.get('agent_calls') or {}).get('hours')))
    try:                                                     # LIVE-TABLES C: the team card's own count (the board's rows done today)
        mark('team mode')
        _mo = board_more()                                   # wf-team-mode-paid-as-free: agent_ctl's cached answer says who is paid
        data['team_mode'] = team_mode(_mo['done'], (data.get('world') or {}).get('agents'),
                                      ctl=(_w_json(W_CACHE) or {}).get('ctl'), capped=_mo.get('done_capped'))
    except Exception as e:                                   # noqa: BLE001 (extra: the card says GREY)
        data['team_mode'] = None
        print('team mode: %s' % str(e)[:120])
    # LIVE-DEAD-SECTIONS (t_26112318454859f3d4): the room request meter (the runner rooms' tool calls every
    # 10 min into request_meter.jsonl) read rooms retired 11-14 - its samples were zeros that looked measured, and the sizing
    # read them. The calls file is the live count (every agent's own session log, by key and hour): the key table and the
    # provider cards count from it; the request table and the sizing panel left the feed (the page draws both from it).
    meter = 'the calls file (agent_calls)'
    key_table_step(data)
    try:
        mark('leader')
        _ld = leader_block()                             # its ledger is cut to the newest rows in write() (quiet)
        # OPT-FROM-LANDINGS: the optimizations table is the LANDINGS (landings_rows never raises; an unread source is no rows,
        # never the old ledger's ghost)
        _ld['ledger'] = landings_rows()
        _ld['ledger_total'] = len(_ld['ledger'])
        data['leader'] = _ld
    except Exception as e:                               # noqa: BLE001 (the deck is extra; the last good read stays)
        data['leader'] = dict(last_good().get('leader') or {}, error=str(e)[:160])
    # 11-02: the one record of what improved (master_builds/VERSIONS.md), drawn as the page's Versions table
    try:
        mark('versions')
        data['versions'] = versions_rows()
    except Exception as e:                               # noqa: BLE001 (the last good read stays)
        ERRORS['versions'] = str(e)[:160]
        data['versions'] = last_good().get('versions') or []
    # 11-05 (the admin: "idle in this time ... is a sin"): the gain per hour, cards supply against demand, and what runs now
    try:
        mark('gain hours')
        data['gain_hours'] = within(lambda: gain_hours(goal=data.get('fleet_goal')), left_for(GOAL_BUILD_S))
    except Exception as e:                               # noqa: BLE001 (the last good row stays, marked)
        data['gain_hours'] = dict(last_good().get('gain_hours') or {}, error=str(e)[:160])
    try:                                                 # SYSTEM-GRAPH (engine 11-26): the Map's nodes and links and the Flow lanes,
        import system_graph                              # after the gain reading, so a lane's landings are the gain table's own
        # MAP-RED-FEED: the public copy drops each job's script name, so no `temp_...`, `cpu_...` file name can stop
        data['graph'] = public_graph(system_graph.build(world=data.get('world'), goals=data.get('goals'),
                                                        versions=data.get('versions'), system=data.get('system'),
                                                        gain=data.get('gain_hours')))
        _read('graph', not data['graph'].get('unread'), None, '; '.join(data['graph'].get('unread') or [])[:120])
    except Exception as e:                               # noqa: BLE001 (the Map says it was not built; the page still draws)
        _read('graph', False, None, str(e)[:120])
        data['graph'] = {'error': str(e)[:160]}
    if MAP_RED_ROWS and not data['graph'].get('error'):  # MAP-TRUE step 4 (engine 11-28): each red part files ONE board row
        try:                                             # (deduped by part and day, 10 a day, 3 a round, 20 s at most)
            mark('map red rows')
            system_graph.file_red_rows(data['graph'])
        except Exception as e:                           # noqa: BLE001 (a row not filed never stops the page)
            ERRORS['map red rows'] = str(e)[:160]
    try:
        mark('cards now')
        data['cards_now'] = fleet_hour_now()
    except Exception as e:                               # noqa: BLE001
        data['cards_now'] = dict(last_good().get('cards_now') or {}, error=str(e)[:160])
    try:
        mark('running rows')
        data['running'] = running_rows()
        _read('running', True)
    except Exception as e:                               # noqa: BLE001 (a hub read that drops keeps the last good rows)
        _read('running', False, None, str(e)[:120])
        data['running'] = running_last_good(last_good().get('running'), str(e)[:160])
    try:
        mark('fleet moves')
        data['fleet_moves'] = fleet_moves()
    except Exception as e:                               # noqa: BLE001 (the ticker is extra)
        ERRORS['fleet_moves'] = str(e)[:160]
        data['fleet_moves'] = []
    # LIVE-PAGE-FROZEN (11-13 06:4xZ): the page is written HERE, before the workflows tab, and again after it.
    mark('page')
    page = flush_page(data)
    # 11-11 (the admin: "show me your work flows" + "a tab that will show the agent hierarchy"): each loop stage by stage and
    # the tree of who leads whom (tools/live_workflows.py; its box and agent reads are cached 10 and 5 min)
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import live_workflows as LW
        mark('workflows tab')
        data['wf'] = keep_wf(within(lambda: LW.build(data), left_for(WF_BUILD_S)), last_good().get('wf'))
    except Exception as e:                               # noqa: BLE001 (the tabs are extra; the page still draws)
        data['wf'] = keep_wf(None, last_good().get('wf'), why=str(e)[:160])
    data['fed'] = fed_block(prev_fed)                    # again: the box parts read since the first flush
    page = flush_page(data)                              # again, now with the tab (a local write, 0.3 s)
    try:
        mark('hub publish')
        hub = publish_hub(data)
    except Exception as e:                               # noqa: BLE001 (the hub copy is a window; the page still has its file)
        hub = 'failed: %s' % str(e)[:80]
    # G3-A2: the separate fleet-goal.json hub publish is retired (no reader; the Suite reads the fleet_goal block inside loop-live)
    try:                                                 # MODEL-SCORES-PHONE (site 94609): the table the phone app reads
        hub = '%s; phone model scores %s' % (hub, within(lambda: publish_model_scores(), left_for(10, 0)))
    except Exception as e:                               # noqa: BLE001 (the phone keeps its last copy)
        hub = '%s; phone model scores failed: %s' % (hub, str(e)[:60])
    helper = 'own job (live_helper_publish)'               # HELPER-PUBLISH: the scp and the fleet_hour / leader_deck rebuilds run in their own job
    try:
        mark('router')
        router = refresh_router()
    except Exception as e:                               # noqa: BLE001
        router = 'failed: %s' % str(e)[:60]
    print('LIVE LOOP FEED: %s; helper files %s; router %s; usage %s; hub %s; meter %s; page %s' % (
        'ok' if data['fed']['ok'] else 'stale (%s)' % data['fed'].get('error', '')[:80], helper, router, us, hub, meter, page))
    return 0


# THE MOTHER SHIP (the admin 10-29: "add yourself to the visual ... when you join the fleet work you should be shown as
# well, both as the mother ship and in at work now"): engine, the fleet's lead, read from its own session on this laptop.
# Only the TIMES of its tool calls are read from the newest transcript (never a word of it); the task is the newest row of
# engine's work list (QUEUE.md), cut to its words.
ENGINE_TX = os.path.join(os.path.expanduser('~'), '.claude-engine', 'projects',   # the folder is named from the checkout's
                         __import__('re').sub(r'[^A-Za-z0-9]', '-',                 # own path, so no name is written here
                                              os.path.join(os.path.expanduser('~'), 'Desktop', 'bull4life_engine_v9')))
ENGINE_QUEUE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'QUEUE.md')
ENGINE_NOW = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'NOW.json')   # 11-10: what engine does now
NOW_FRESH_S = 3 * 3600
ENGINE_TAIL = 6 << 20                                       # the last 6 MB of the transcript hold far more than 15 minutes


def _iso_s(ts):
    import calendar
    try:
        return calendar.timegm(time.strptime(str(ts)[:19], '%Y-%m-%dT%H:%M:%S'))
    except (ValueError, TypeError):
        return None


def engine_calls(lines):
    """[(t, is_tool_call)] from transcript lines: every stamped entry, flagged when it is an assistant tool call"""
    out = []
    for ln in lines:
        try:
            o = json.loads(ln)
        except ValueError:
            continue
        t = _iso_s(o.get('timestamp'))
        if t is None:
            continue
        c = ((o.get('message') or {}).get('content')) if o.get('type') == 'assistant' else None
        n = sum(1 for x in c if isinstance(x, dict) and x.get('type') == 'tool_use') if isinstance(c, list) else 0
        out.extend([(t, True)] * n or [(t, False)])
    return out


def engine_task(path=ENGINE_QUEUE):
    import re
    try:
        rows = [x.strip() for x in io_lines(path) if x.startswith('- ')]
    except OSError:
        return ''
    if not rows:
        return ''
    t = re.sub(r'^- \S+ \([^)]*\) (?:OPEN|DONE|PARKED)?:?\s*', '', rows[-1])
    return re.sub(r'\s+', ' ', t)[:140]


def io_lines(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        return f.readlines()


# 11-07 (engine): after the account move engine runs from ~/.claude (account 1), so the page read the old folder's last
# transcript and said "resting Â· last call 46.2h ago" while engine worked. Both folders are read; the newest file wins.
ENGINE_TX_ALT = ENGINE_TX.replace(os.sep + '.claude-engine' + os.sep, os.sep + '.claude' + os.sep)


def engine_now(path=ENGINE_NOW, now=None):
    """{'doing', 'next', 'blocked', 'at'} from engine's NOW.json while it is under NOW_FRESH_S old, else None.
    11-10 (the admin: "the info you share with master on live isnt updated or current or lacking"): the page's engine line
    read the last row of QUEUE.md, last written 10-30; engine writes NOW.json at each step of its work."""
    now = time.time() if now is None else now
    try:
        d = json.load(open(path, encoding='utf-8'))
        at = time.mktime(time.strptime(d['at'], '%Y-%m-%dT%H:%M:%SZ')) - time.timezone
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if now - at > NOW_FRESH_S:
        return None
    return {k: str(d.get(k) or '')[:240] for k in ('doing', 'next', 'blocked', 'at')}


def engine_done(n=5, hours=12, root=REPO):
    """engine's own newest commits (the fleet's 'Land ...' and merge commits left out): [{'at', 'what'}], newest first; the
    page's record of what engine finished, which can never go stale while engine commits"""
    try:
        out = subprocess.run(['git', '-C', root, 'log', '--since=%d hours ago' % hours, '--format=%cI	%s', '-n', '200'],
                             capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=30).stdout
    except (OSError, subprocess.SubprocessError):
        return []
    rows = []
    for line in out.splitlines():
        at, _, what = line.partition('	')
        if not what or what.startswith(('Land ', 'Merge ', 'CI drain')):
            continue
        try:                                              # the page reads Z times; git gives the laptop's offset
            import datetime
            at = datetime.datetime.fromisoformat(at).astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        except ValueError:
            pass
        rows.append({'at': at, 'what': what[:160]})
        if len(rows) >= n:
            break
    return rows


def engine_view(now=None, tx_dir=ENGINE_TX, queue=ENGINE_QUEUE):
    import glob
    now = time.time() if now is None else now
    dirs = [tx_dir] + ([ENGINE_TX_ALT] if tx_dir == ENGINE_TX else [])
    files = sorted((f for d in dirs for f in glob.glob(os.path.join(d, '*.jsonl'))), key=os.path.getmtime)
    if not files:
        return {'agent': 'engine', 'active': False}
    # LIVE-TRUE-HEADLINE (engine 11-19 13:4xZ): engine works through its subagents (<session>/subagents/**, 98 % of its
    # model calls that hour), and the row read the main transcript only; the subagent transcripts written in the last
    # 15 min are read beside it (a workflow's journal.jsonl is no transcript)
    subs = [f for f in glob.glob(os.path.join(os.path.splitext(files[-1])[0], 'subagents', '**', '*.jsonl'), recursive=True)
            if os.path.basename(f) != 'journal.jsonl' and now - os.path.getmtime(f) <= 900]
    ev = []
    for fn in [files[-1]] + subs:
        with open(fn, 'rb') as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - (ENGINE_TAIL if fn == files[-1] else ENGINE_TAIL >> 1)))   # a subagent: 3 MB
            ev += engine_calls(f.read().decode('utf-8', 'replace').splitlines()[1:])
    calls = sorted(t for t, c in ev if c and now - t <= 900)
    last = max([t for t, _ in ev] or [0])
    since = last                                          # the current stretch of work: back to the first gap of 10 minutes
    for t in sorted((t for t, _ in ev), reverse=True):
        if since - t > 600:
            break
        since = t
    iso = lambda t: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))  # noqa: E731
    return {'agent': 'engine', 'name': 'engine', 'model': 'claude-opus-5-5', 'harness': 'Claude Code', 'provider': 'anthropic',
            'role': 'the fleet\'s lead', 'active': bool(last) and now - last < 300, 'last': iso(last) if last else None,
            'since': iso(since) if last else None, 'cts': calls, 'task': engine_task(queue),
            **(engine_live() if queue == ENGINE_QUEUE else {})}


def engine_live():
    """the real page's extra engine fields: NOW.json (fresh) as the task line, and the newest own commits"""
    nw = engine_now()
    done = engine_done()
    out = {'done': done}
    if nw:
        out.update(task=nw['doing'], next=nw['next'], blocked=nw['blocked'], now_at=nw['at'])
    elif done:
        out.update(task='last done: ' + done[0]['what'], now_at=done[0]['at'])
    return out


# ---- LIVE-NOW (engine 11-15 01:3xZ, row t_2611150131016a6fb8): the fleet we run TODAY, read on the laptop only ----------
# The admin: "show the phone and the laptop insted ? and the free fleet and your self and forge". One world the page draws:
# the laptop, the phone, the agents per machine, engine and forge as ships, the RSI loop - and the parts that are GONE are
# listed as retired, never drawn as "offline" (the GH pools, the runner rooms, the grid).
WORLD_SCHEMA = 'b4l.world/1'
RETIRED = ('gh', 'gh2', 'runner_rooms', 'grid')   # the OLD accounts' runner fleets, suspended 11-14 for good: a list, not an
#                                                   "offline" part. The new org's runners (12-06) are no retired part: world_runners
WORLD_S = 35                                      # its own slice of the 165 s deadline; SLOT-LOAD (engine 11-16): 20 -> 35 under load
HOME_ = os.path.expanduser('~')
W_GPU = os.path.join(HOME_, 'B4L', 'agents', 'engine', 'gpu_coin_loop_state.json')
W_OWNER = os.path.join(HOME_, 'B4L', 'tmp', 'gpu.owner')
W_LOOP2 = os.path.join(HOME_, 'engine_loop', 'loop2', 'state.json')
W_JOBS = os.path.join(HOME_, 'B4L_CommandCenter', 'site_jobs_status.json')
W_PHONE = os.path.join(HOME_, 'B4L', 'agents', 'engine_helper', 'current', 'phone_seats', 'measure.jsonl')
# PHONES-DOOR-LAST (AUDIT-M23 + AUDIT-M27, forge 11-21, rows t_2611201559258ace60 and t_26112015592794fa43): the phones' door counts
# come from site's model-rank.json over the hub, and a round that could not read it served 0 calls - a measured 0 for a read that never
# happened - while the page's phones block was rewritten empty, losing up to 23 h of the calls it had drawn. The last good read now
# lives here and is served with its age.
W_PHONE_LAST = os.path.join(HOME_, 'B4L', 'agents', 'engine', 'phone_calls_last.json')
W_LINK = os.path.join(HOME_, 'B4L', 'tmp', 'phone_link_last.json')
# LIVE-TRUST-C (forge 11-17 03:3xZ, row t_2611170306453c4a4c; the admin "the live page holds old info"): the GPU runs in
# 60 s turns, so ONE nvidia-smi sample per run made the page read 100 % at 02:56:30Z and 0 % at 02:59Z. The feed keeps its
# own ring of the newest 10 min in engine's router_home and the page can say "41 % busy over 10 min (now 0 %)". No daemon.
W_GPU_RING = os.path.join(HOME_, 'B4L', 'agents', 'engine', 'router_home', 'gpu_samples.json')
GPU_RING_S = 600            # the window the share is measured over: the last ten minutes
GPU_BUSY_PCT = 10           # "busy" means above 10 %: below that the card is idle between two turns
GPU_RING_READS = 10         # samples a run takes, 0.2 s apart: 10 points every two minutes is 300 a window
GPU_RING_GAP = 0.2
PHONE_SILENT_S = 600        # a phone silent longer than this is not drawn (the brief's own 10 min)
# DEVICES (site 11-17 04:09Z, answering my HELP NEED on t_2611170306453c4a4c): the hub's public, tokenless, CORS-open
# read of the phones' presence - {"devices": [{name, state, last_seen, task, model, model_at}], "ts"}; only a presence
# that says 'N of N seat(s)' is listed (the laptop's USB driver 'phone_runner' is not). This is where the MODEL comes from:
# no other public route carries it.
W_DEVICES = 'https://bull4life.com/cc/api/v2/devices'
PHONE_SEATS_RE = re.compile(r'(\d+)\s+of\s+(\d+)\s+seat', re.I)
PHONE_TOK_RE = re.compile(r'tokens today\s+([\d.]+k?)\s+in\s*/\s*([\d.]+k?)\s+out', re.I)
W_HUB = 'https://bull4life.com/cc'                # the registry is public: the same read fleet_status makes (auth=False)
W_CTL = os.path.join(HOME_, 'B4L_CommandCenter', 'agent_ctl.py')
W_CACHE = os.path.join(HERE, 'world_cache.json')   # the agent_ctl answer, reused for W_CTL_TTL
W_MODES = os.path.join(HOME_, 'B4L_CommandCenter', 'agent_modes.json')   # agent_ctl's own mode file: {name: {mode: paused}}
W_CTL_TTL = 600
# FX-WORLDSLOT (engine 11-15): the world ran out of its 20 s slot ("no answer in 20 s") because its sources ran one after
# another (laptop 1.5 s, registry 1.2 s, board 2.1 s warm; 5-10x that under load). They now run side by side, each with
# W_SRC_S of the slot: a source that does not answer in time says so in its own place and the rest of the world still
# writes. The board count (done_24h) is cached W_DONE_TTL, so a slow board is paid once per 2 min, not every round.
W_SRC_S = 25   # SLOT-LOAD (engine 11-16 18:0xZ, site 77639): world_agents overran 12 s at ~92 % CPU (GPU hunt); 25 s, still under WORLD_S
W_DONE_TTL = 120
W_DONE_S = 6
W_DONE_CACHE = os.path.join(HERE, 'world_done_cache.json')


def _w_utc(ts=None):
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(ts if ts is not None else time.time()))


def _w_json(path, default=None):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def _w_epoch(iso):
    try:
        import calendar
        return calendar.timegm(time.strptime(str(iso), '%Y-%m-%dT%H:%M:%SZ'))
    except (ValueError, TypeError):
        return 0


# LAPTOP-JOBS (live-true-machines 11-19): the Machines tab's "laptop jobs working now" counted GitHub jobs (0 since 11-14) while
# the laptop ran 21-36 compute processes. One pass over the laptop's python processes counts the compute scripts by name:
# names first (a snapshot), a command line only for python, the parents from one snapshot (a ppid() per process took 12 s at
# 100 % CPU; this pass took 0.07 s). An allowlist, because agent tooling (MCP servers, cc.py, guards, tests) is never a job.
LAPTOP_JOB_SCRIPTS = ('layer_screen.py', 'screen_runner.py', 'multistart_survival.py', 'event_study.py', 'gpu_eval_server.py',
                      'gpu_coin_loop.py', 'app_hunter.py', 'gpu_score_arm.py', 'coin_hunt.py')


def laptop_procs(procs=None):
    """{'jobs': {script: n}, 'runs': {rid: {script: n}}}: the compute scripts running on the laptop, and the processes that
    serve each local offload run (`--run <rid>`). `procs` is a test's [(pid, ppid, cmdline)]. A venv launcher and its child
    (the same arguments) count once."""
    if procs is None:
        import psutil
        pm = psutil._ppid_map()
        procs = []
        for p in psutil.process_iter(['name']):
            if str(p.info.get('name') or '').lower().startswith('python'):
                try:
                    procs.append((p.pid, pm.get(p.pid), p.cmdline()))
                except Exception:                        # noqa: BLE001 (it ended, or it is not ours to read)
                    pass
    args = {pid: list(cl or [])[1:] for pid, _, cl in procs}
    jobs, runs = {}, {}
    for pid, ppid, _ in procs:
        a = args[pid]
        if ppid in args and args[ppid] == a:             # the venv launcher's child: the launcher is the one counted
            continue
        py = [x for x in a if str(x).lower().endswith('.py')]
        name = os.path.basename(str(py[0])) if py else ''
        if name == 'fleet_offload.py' and 'local-worker' in a:
            name = 'fleet_offload.py local-worker'
        elif name not in LAPTOP_JOB_SCRIPTS:
            continue
        jobs[name] = jobs.get(name, 0) + 1
        if '--run' in a[:-1] and str(a[a.index('--run') + 1]).isdigit():
            r = runs.setdefault(str(a[a.index('--run') + 1]), {})
            r[name] = r.get(name, 0) + 1
    return {'jobs': jobs, 'runs': runs}


def laptop_offload(runs, root=None):
    """LAPTOP-OFFLOAD (live-true-machines 11-19): each local offload run that a process serves NOW (laptop_procs' runs): its
    script and its shards done of all, from studies/out/fleet/<rid>/LOCAL.json and each shard's exit.txt (fleet_offload's
    shard_done), and the processes serving it by script. Never a bare WORKER.pid: 5 of the 6 live ones read 11-19 were reused
    by other programs, and no run folder has a run-level exit.txt."""
    root = root or os.path.join(REPO, 'studies', 'out', 'fleet')
    try:
        import fleet_offload as FO
        done_fn = FO.shard_done
    except Exception:                                    # noqa: BLE001
        def done_fn(out, rel=None):
            return os.path.exists(os.path.join(out, 'exit.txt'))
    out = []
    for rid, by in sorted((runs or {}).items()):
        try:
            loc = json.load(open(os.path.join(root, rid, 'LOCAL.json'), encoding='utf-8'))
        except (OSError, ValueError):
            loc = {}
        shards = [str(s) for s in loc.get('shards') or []]
        rel = loc.get('script') or ''
        out.append({'rid': rid, 'script': os.path.basename(str(rel)) or '?', 'of': len(shards),
                    'done': sum(1 for s in shards if done_fn(os.path.join(root, rid, s), rel)), 'procs': dict(by)})
    return out


W_HOLD_S = 30 * 60   # gpu_coin_loop GPU_TURN_S / engine_tab_feed GPU_HOLD_S: an owner line this old holds nothing


def _w_cmdline(pid):
    """the pid's command line; None when the pid is gone, [] when it cannot be read"""
    import psutil
    try:
        return psutil.Process(pid).cmdline()
    except psutil.NoSuchProcess:
        return None
    except (psutil.AccessDenied, OSError):
        return []


def w_gpu_holder(owner, now=None, cmdline=None, namer=None):
    """GPU-HOLDER (finding gpu-holder-names-seat-id, 11-19): the owner line '<tag> <unix start> <pid>' as (what holds the
    card, for whom). The tag is gpu_take's lock identity ('opencode1' by default for forge's coin-loop job), not the
    process: the holder is named by the pid's own script ('gpu_coin_loop.py'), the tag only by its star name. None when
    the line is W_HOLD_S old or its pid is gone - the rule gpu_take and engine_tab_feed.read_gpu_owner apply."""
    parts = (owner or '').split()[:3]
    now = time.time() if now is None else now
    try:
        if now - float(parts[1]) >= W_HOLD_S:
            return None
    except (IndexError, ValueError):
        return None
    who, what = (namer or seat_namer())(parts[0]), ''
    if len(parts) > 2 and parts[2].isdigit():
        try:
            argv = (cmdline or _w_cmdline)(int(parts[2]))
        except Exception:                                # noqa: BLE001 - no psutil: the tag's star name stands
            argv = []
        if argv is None:
            return None
        py = [a for a in argv if str(a).lower().endswith('.py')]
        what = os.path.basename(str(py[0] if py else (argv[0] if argv else '')))
    return what or who, who


def world_laptop(now=None):
    """the laptop's own numbers: CPU and RAM read here, the card by nvidia-smi, and WHO holds it."""
    out = {'id': 'laptop', 'cpu_pct': None, 'ram_free_gb': None, 'ram_total_gb': None,
           'gpu_pct': None, 'gpu_holder': 'idle', 'gpu_what': ''}
    try:
        import psutil
        out['cpu_pct'] = round(psutil.cpu_percent(interval=0.2), 1)
    except Exception:                                    # noqa: BLE001 (a source that fails says so where it is)
        out['cpu_pct'] = None
    try:                                                 # RAM by GlobalMemoryStatusEx, the brief's own source
        import ctypes

        class _M(ctypes.Structure):
            _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong),
                        ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong),
                        ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong),
                        ('ullTotalVirtual', ctypes.c_ulonglong), ('ullAvailVirtual', ctypes.c_ulonglong),
                        ('ullAvailExtendedVirtual', ctypes.c_ulonglong)]
        m = _M()
        m.dwLength = ctypes.sizeof(_M)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        out['ram_free_gb'] = round(m.ullAvailPhys / 2 ** 30, 1)
        out['ram_total_gb'] = round(m.ullTotalPhys / 2 ** 30, 1)
    except Exception:                                    # noqa: BLE001
        out['ram_free_gb'] = out['ram_total_gb'] = None
    ring = gpu_ring_take(now)
    out['gpu_pct'] = ring[-1][1] if ring else None        # the sample (kept: the layer reads gpu_pct today)
    out['gpu_pct_now'] = out['gpu_pct']                  # LIVE-TRUST-C: the point, named for what it is
    out['gpu_busy_10m'] = gpu_busy(ring, now)            # the share above 10 % over the last 10 min, None if unsampled
    out['gpu_samples'] = len(ring)
    warm = (_w_json(W_GPU, {}) or {}).get('wt_warm') or {}
    owner = ''
    try:
        owner = open(W_OWNER, encoding='utf-8').read().strip()
    except OSError:
        owner = ''
    if warm.get('key') and (now or time.time()) - float(warm.get('at') or 0) < 3600:
        out['gpu_holder'], out['gpu_what'] = 'warm', warm.get('tag') or warm['key']
    elif owner:                                          # '<tag> <unix start> <pid>' - a turn on the card (GPU-HOLDER)
        # LIVE-TRUE-HEADLINE (engine 11-19 13:58Z: '(hunt, opencode1)' while forge's GPU coin loop job ran an RSI card run):
        # the line's first field is the loop's default agent name (polaris's old id); its pid's own process tree says who
        # holds the card and what it runs. GPU-HOLDER (computeworldwoul): a line W_HOLD_S old holds nothing, and the tag
        # is only ever shown by its star name (gpu_for). engine/live-true: a line whose pid runs no python process now holds
        # nothing; with no process list, or no pid on the line, w_gpu_holder names the pid's script or the star name.
        parts = owner.split()
        try:
            stale = (now or time.time()) - float(parts[1]) >= W_HOLD_S
        except (IndexError, ValueError):
            stale = True
        procs = None if stale else proc_rows()
        g = gpu_holder_of(parts, procs) if procs is not None else None
        if stale:
            pass
        elif g:
            out['gpu_holder'] = g['kind']
            out['gpu_what'] = ' '.join(x for x in (g['holder'], g['tag'], ('run ' + g['run']) if g['run'] else '') if x)
            out['gpu_for'] = seat_namer()(parts[0])
        elif procs is None or not (len(parts) > 2 and parts[2].isdigit()):
            held = w_gpu_holder(owner, now)
            if held:
                out['gpu_holder'], out['gpu_what'], out['gpu_for'] = 'hunt', held[0], held[1]
    st = _w_json(W_LOOP2, {}) or {}
    batches = st.get('batches') or {}
    if batches:
        bid, b = max(batches.items(), key=lambda kv: _w_epoch((kv[1] or {}).get('at')))
        out['local_batch'] = {'id': bid, 'arms': len((b or {}).get('arms') or {}), 'state': (b or {}).get('state') or 'idle'}
    else:
        out['local_batch'] = {'id': '', 'arms': 0, 'state': 'idle'}
    jobs = (_w_json(W_JOBS, {}) or {}).get('jobs') or {}
    out['lander'] = 'landing' if (jobs.get('engine_autoland') or {}).get('running') else 'idle'
    try:                                                 # LAPTOP-JOBS: the compute processes by script (never a 0 for unread)
        lp = laptop_procs()
        out['jobs'], out['offload'] = lp['jobs'], laptop_offload(lp['runs'])
    except Exception as e:                               # noqa: BLE001
        out['jobs'], out['jobs_error'] = None, 'processes not readable: %s' % (str(e)[:80] or e.__class__.__name__)
    _read('laptop', True)
    return out


def proc_rows():
    """[(pid, ppid, command line)] of this laptop's PYTHON processes (every run running_now looks for is one), or None when
    they cannot be read. Measured 11-19 16:2xZ on the loaded laptop: process_iter(['ppid', ...]) took 13-15 s (a snapshot per
    process); one ppid map, the names, then the ~110 python command lines take under 1 s."""
    try:
        import psutil
    except ImportError:
        return None
    try:
        pmap = psutil._psplatform.ppid_map()
    except Exception:                                    # noqa: BLE001 (a platform without the map asks each process)
        pmap = None
    rows = []
    for p in psutil.process_iter(['pid', 'name']):
        try:
            if not str(p.info.get('name') or '').lower().startswith('python'):
                continue
            pid = p.info['pid']
            rows.append((pid, pmap.get(pid) if pmap is not None else p.ppid(), ' '.join(p.cmdline() or [])))
        except Exception:                                # noqa: BLE001 (a process that left or hides its line)
            continue
    return rows


def gpu_holder_of(parts, procs):
    """{holder, kind, tag, run, since, pid} of the card's holder from the gpu.owner fields ('<agent> <start> <pid>') while
    that pid lives, what it runs read from its own process tree; None when the line names no live pid"""
    by = {int(p[0]): p for p in procs or []}
    if len(parts) < 3 or not parts[2].isdigit() or int(parts[2]) not in by:
        return None
    kids = {}
    for pid, ppid, _c in procs:
        kids.setdefault(ppid, []).append(int(pid))
    root, tree, todo = int(parts[2]), [], [int(parts[2])]
    while todo and len(tree) < 200:
        q = todo.pop()
        tree.append(q)
        todo += [k for k in kids.get(q, []) if k not in tree]
    cmds = [by[q][2] or '' for q in tree if q in by]
    loop = 'gpu_coin_loop.py' in (by[root][2] or '')
    hunt = next((c for c in cmds if 'app_hunter.py' in c), None)
    arm = next((c for c in cmds if 'gpu_score_arm.py' in c), None)
    m = RUN_HUNT_RX.search(hunt or '')
    r = RUN_ID_RX.search(arm or '')
    kind = 'hunt' if hunt else 'rsi' if arm else 'gate' if any('gpu_parity.py' in c for c in cmds) else 'turn'
    py = [w for w in (by[root][2] or '').split() if w.lower().endswith('.py')]       # GPU-HOLDER: never the tag
    return {'holder': 'GPU coin loop' if loop else (os.path.basename(py[0].replace('\\', '/')) if py
                                                     else seat_namer()(parts[0])), 'kind': kind,
            'tag': m.group(1) if m else '', 'run': r.group(1) if r else '',
            'since': _w_utc(float(parts[1])) if re.match(r'^[0-9]+([.][0-9]+)?$', parts[1]) else None, 'pid': root}


RUN_HUNT_RX = re.compile(r'gpu_coin_loop[\\/]([A-Za-z0-9]+)-\d+')
RUN_ID_RX = re.compile(r'--run\s+(\d+)')
PY_SCRIPT_RX = re.compile(r'''([^\s"'\\/]+\.py)(?=["']?(?:\s|$))''')
PY_INLINE_RX = re.compile(r'(?:^|\s)-[cm](?:\s|$)')


def proc_script(cmd):
    """the file name of the script a python command line (proc_rows' joined form) runs: its first '*.py' word; '' for
    'python -c' (code) or 'python -m' (a module) before it. engine/live-true review: running_now matched 'layer_screen.py'
    ANYWHERE in the line, so a 'python -c' probe naming it, a pytest of a test_*layer_screen.py and
    studies/sweep_layer_screen.py each counted as a live layer screen (measured 11-19 23:2xZ: 9 counted, 8 real)."""
    s = str(cmd or '')
    m = PY_SCRIPT_RX.search(s)
    return '' if not m or PY_INLINE_RX.search(s[:m.start()]) else m.group(1)


def running_now(now=None, procs=None, owner_path=None, loop2_path=None):
    """RUNNING-NOW (LIVE-TRUE-HEADLINE, engine 11-19 13:39Z: the page read '0 running: nothing' while the card ran a 30-min
    DOGE3mT hunt at 100 %, 14-17 layer screens ran and loop v2 workers computed): what runs NOW, from live processes only.
    - gpu: the card's holder from ~/B4L/tmp/gpu.owner ('<agent> <start> <pid>') while that pid lives; what it runs from its
      own process tree (app_hunter.py -> a hunt, its tag from the --out folder; gpu_score_arm.py -> an RSI card run;
      gpu_parity.py -> a gate). Never a status file alone (DOGE3mT's said 'running' 8 min after its hunt was cut).
    - screens: the live studies/layer_screen.py runs (a run's own pool workers are not counted again).
    - arms: loop v2 arms whose run has a live local worker (a batch flagged 'running' with no worker is not counted).
    The old counter (D.loop2, gone 11-15; 'a hunt ended under 15 min ago') could not see any of these."""
    now = time.time() if now is None else now
    procs = proc_rows() if procs is None else procs
    if procs is None:
        raise RuntimeError('the processes are not readable (psutil)')
    by = {int(p[0]): p for p in procs}
    try:
        parts = open(owner_path or W_OWNER, encoding='utf-8').read().split()
    except OSError:
        parts = []
    gpu = gpu_holder_of(parts, procs)
    screens = sum(1 for pid, ppid, c in procs if proc_script(c) == 'layer_screen.py'
                  and proc_script((by.get(ppid) or (0, 0, ''))[2]) != 'layer_screen.py')
    live_runs = {m.group(1) for _p, _pp, c in procs if proc_script(c) == 'fleet_offload.py' and 'local-worker' in (c or '')
                 for m in [RUN_ID_RX.search(c)] if m}
    arms, batches = 0, []
    for bid, b in sorted(((_w_json(loop2_path or W_LOOP2, {}) or {}).get('batches') or {}).items()):
        b = b or {}
        if b.get('state') != 'running':
            continue
        runs = {str(k): str(v) for k, v in (b.get('runs') or {}).items()}
        n = sum(1 for a in (b.get('arms') or {}) if runs.get(str(a)) in live_runs)
        if n:
            arms += n
            batches.append({'id': bid, 'arms': n})
    _read('running_now', True)
    return {'at': _w_utc(now), 'gpu': gpu, 'screens': screens, 'arms': arms, 'arm_batches': batches,
            'n': (1 if gpu else 0) + screens + arms}


def world_phone(now=None):
    """the phone: its link, its battery temperature and its seats, from the guard's own measurements."""
    link = _w_json(W_LINK, None)
    if link is None:
        raise RuntimeError('%s not readable' % os.path.basename(W_LINK))
    out = {'id': 'phone', 'link': link.get('line') or 'off', 'link_at': link.get('at') or '', 'temp_c': None, 'seats': []}
    last = None
    try:
        with open(W_PHONE, encoding='utf-8') as f:
            for line in f:
                try:
                    last = json.loads(line)
                except ValueError:
                    pass
    except OSError:
        last = None
    if last:
        out['temp_c'] = last.get('temp_c')
        if last.get('at') and _w_epoch(last.get('at')) > _w_epoch(out['link_at']):
            out['link_at'] = last['at']            # the guard measures the link every minute: it is the fresher evidence
        if last.get('source') in ('usb', 'wifi'):
            out['link'] = last['source']
    return out


def gpu_sample():
    """one nvidia-smi utilization reading; None when the card or its driver cannot be read (the page draws '-' )"""
    try:
        r = subprocess.run(['nvidia-smi', '--query-gpu=utilization.gpu', '--format=csv,noheader,nounits'],
                           capture_output=True, text=True, timeout=step_timeout(10), creationflags=FLAGS)
        return int(float((r.stdout or '').strip().splitlines()[0]))
    except Exception:                                    # noqa: BLE001
        return None


def gpu_ring_take(now=None, reads=GPU_RING_READS, gap=GPU_RING_GAP, path=None, read=None, sleep=None):
    """LIVE-TRUST-C: the ring of GPU samples, the newest 10 min only. It keeps what the last runs left (older than the
    window is dropped on every read, so the file never grows), adds `reads` fresh points `gap` apart - a run is one
    sample, ten a run is 2 s of the budget - and returns the ring as [[epoch, pct], ...]. A failed read adds nothing: the
    share is then made of what was really measured, never of a filled-in number.
    `now`/`read`/`sleep`/`path` are the test's own stand-ins (a plant must not touch the live file, and a test's clock
    must never be written as the real one)."""
    now = time.time() if now is None else float(now)
    path = path or W_GPU_RING
    read = read or gpu_sample
    ring = []
    for s in (_w_json(path, {}) or {}).get('samples') or []:
        try:
            t, p = float(s[0]), s[1]
        except (TypeError, ValueError, IndexError):
            continue
        if t >= now - GPU_RING_S:
            ring.append([t, None if p is None else int(p)])
    for i in range(max(0, int(reads))):
        if i:
            (sleep or time.sleep)(gap)
        v = read()
        if v is not None:
            ring.append([now + i * float(gap), int(v)])
    ring = sorted(s for s in ring if s[0] >= now - GPU_RING_S)[-600:]
    try:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump({'at': _w_utc(now), 'samples': ring}, f)
        _safe_replace(tmp, path)
    except (OSError, TypeError, ValueError):              # a ring that cannot be written still answers this run
        pass
    return ring


def gpu_busy(samples, now=None, busy=GPU_BUSY_PCT, span=GPU_RING_S):
    """the share of the window's samples above `busy` percent, as an int; None when the window holds no sample at all
    (never 0: 'nothing measured' and 'the card was idle' are different sentences on the page)"""
    now = time.time() if now is None else float(now)
    pts = [s for s in samples or [] if s and s[0] >= now - span and len(s) > 1 and s[1] is not None]
    if not pts:
        return None
    return int(round(100.0 * sum(1 for s in pts if s[1] > busy) / len(pts)))


def _presence_row(name, last, route='', running=True, log_age_s=None, seen_s=None, model=''):
    """ONE phone's presence parsed out of its own words (the shape both sources answer in): the seat count is what makes
    it a phone's presence at all, so a line without 'N of N seat(s)' is not one. Nothing is invented: a field the line
    does not name is None."""
    m = PHONE_SEATS_RE.search(str(last or ''))
    if not m or not name:
        return None
    tok = PHONE_TOK_RE.search(str(last or ''))
    parts = [p.strip() for p in str(last or '').split('|')]
    when = parts[1] if len(parts) > 1 else str(last or '')
    batt = re.search(r'(\d{1,3})\s*%', when)
    temp = re.search(r'([\d.]+)\s*C\b', when)
    cpu = re.search(r'cpu\s+(\d+)\s*%', str(last or ''))
    ram = re.search(r'ram\s+(\d+)\s*%', str(last or ''))
    gpu = re.search(r'gpu\s+(\d+)\s*%', str(last or ''))
    return {'name': name, 'seats': int(m.group(2)), 'seats_waiting': int(m.group(1)),
            'running': bool(running), 'log_age_s': log_age_s, 'seen_s': seen_s, 'route': route, 'last': str(last or ''),
            'battery_pct': int(batt.group(1)) if batt else None,
            'temp_c': float(temp.group(1)) if temp else None,
            'cpu_pct': int(cpu.group(1)) if cpu else None,
            'ram_pct': int(ram.group(1)) if ram else None,
            'gpu_pct': int(gpu.group(1)) if gpu else None,
            'tokens_today': ({'in': tok.group(1), 'out': tok.group(2)} if tok else None),
            'model': str(model or '')}


def phone_presence(ctl=None):
    """LIVE-TRUST-A: the phones' OWN presence, as agent_ctl reads it from the hub - one dict per ENROLLED phone. Its own
    words on 11-17 03:2xZ: `route: 'hub presence (7 s ago)'`, `last: '3 of 3 seat(s) waiting for a card | 100%+ 34.5C |
    app cpu 7% . ram 71% . gpu n/a | tokens today 26.4k in / 36.0k out'`. A ctl row that reports no seat count is not an
    enrolled phone's presence (the Termux runner's own `pass: {...}` line is not one) and is never drawn as a phone."""
    out = []
    for a in (world_agent_ctl() if ctl is None else ctl) or []:
        if str(a.get('harness') or '') != 'phone':
            continue
        route = str(a.get('route') or '')
        seen = re.search(r'(\d+)\s*s ago', route)
        p = _presence_row(str(a.get('name') or a.get('id') or ''), a.get('last'), route=route,
                          running=a.get('running'), log_age_s=a.get('log_age_s'),
                          seen_s=int(seen.group(1)) if seen else None, model=a.get('model') or '')
        if p is not None:
            p['health'] = str(a.get('health') or '')
            p['source'] = 'agent_ctl'
            out.append(p)
    return out


def world_devices(timeout=12):
    """the hub's public devices route (site 11-17 04:09Z): the phones' presence WITH the self-reported model. Returns
    {name: device}; {} when the route answers nothing, so the feed keeps agent_ctl's read and leaves model ''. """
    import urllib.request

    def _once():
        with urllib.request.urlopen(W_DEVICES, timeout=timeout) as r:      # noqa: S310 (our own https hub)
            return json.load(r)

    def _fast():
        with urllib.request.urlopen(W_DEVICES, timeout=min(timeout, HUB_FAST_S)) as r:
            return json.load(r)
    got = (hub_try(_once, fast=_fast) or {}).get('devices') or []
    return {str(d.get('name') or ''): d for d in got if d.get('name')}


def device_presence(devices=None, now=None):
    """the same presence, read from the devices route: state, last_seen, the seat line and the model (with model_at, the
    epoch the phone last reported it). One dict per phone, the same shape phone_presence answers, so a run can draw its
    phones from either read and take the model from this one alone."""
    now = time.time() if now is None else float(now)
    devs = (world_devices() if devices is None else devices) or {}
    out = []
    for name, d in devs.items():
        last_seen = str(d.get('last_seen') or '')
        seen = None
        if last_seen:
            t = _w_epoch(last_seen)
            seen = int(now - t) if t else None
        p = _presence_row(name, d.get('task'), route='devices (%s)' % (last_seen or 'no time'),
                          running=str(d.get('state') or '') in ('online', 'working', 'waiting'),
                          seen_s=seen, model=d.get('model') or '')
        if p is None:
            continue
        p['health'] = str(d.get('state') or '')
        p['source'] = 'devices'
        p['last_seen'] = last_seen
        ma = d.get('model_at')
        if ma:
            try:
                p['model_at'] = _w_utc(float(ma))
                p['model_at_s'] = int(now - float(ma))
            except (TypeError, ValueError):
                pass
        out.append(p)
    return out


def merge_presence(ctl_pres, dev_pres):
    """the two reads as one list per phone: the devices route wins on the model and its time (it is the only source of
    it), agent_ctl on the seats/cpu/ram line when both answer; a phone only one of them names is still drawn."""
    ctl_by = {p['name']: p for p in ctl_pres or []}
    dev_by = {p['name']: p for p in dev_pres or []}
    out = []
    for name in sorted(set(ctl_by) | set(dev_by)):
        c, d = ctl_by.get(name) or {}, dev_by.get(name) or {}
        p = dict(c or d)
        for k in ('model', 'model_at', 'model_at_s', 'last_seen'):
            if d.get(k) not in (None, ''):
                p[k] = d[k]
        if not p.get('model'):
            p['model'] = c.get('model') or ''
        if d.get('seen_s') is not None and (c.get('seen_s') is None or d['seen_s'] < c['seen_s']):
            p['seen_s'] = d['seen_s']                # the fresher of the two reads, never an average
        p['sources'] = [s for s, src in (('agent_ctl', c), ('devices', d)) if src]
        out.append(p)
    return out



def seat_rows(machines, rows):
    """SEATS-FROM-BOARD (engine 11-19 06:1xZ, the admin: "it still dont show me the free fleet ... rockets"): every phone
    seat carried row '' whatever it held, so the scene drew no rocket for the free fleet. The board's claimed/running rows
    of each phone go onto its seats in order (a seat with a card is a task in flight); the phone reads 'working' while
    any seat holds one, and seats_working / seats_waiting say how many."""
    held = {}
    for t in rows or []:
        if str(t.get('status')) in ('claimed', 'running'):
            by = str((t.get('claim') or {}).get('by') or t.get('assignee') or '')
            held.setdefault(by, []).append(t)
    for m in machines or []:
        mine = sorted(held.get(m.get('id')) or [], key=lambda t: str((t.get('claim') or {}).get('at') or t.get('claimed_at')
                                                                     or t.get('updated_at') or ''), reverse=True)
        seats = m.get('seats') or []
        for i, seat in enumerate(seats):
            t = mine[i] if i < len(mine) else None
            seat['row'] = str(t.get('title') or '')[:120] if t else ''
            seat['row_id'] = t.get('id') if t else ''
        busy = min(len(mine), len(seats))
        m['seats_working'] = busy
        m['seats_waiting'] = len(seats) - busy
        if busy and m.get('state') in ('awake', 'waiting', '', None):   # a DOWN phone stays down (LIVE-AGES)
            m['state'] = 'working'
    return machines


def world_phones(now=None, presence=None, guard=None, devices=None):
    """LIVE-TRUST-A: ONE machine per phone its own presence names, instead of the single {'id': 'phone'} the guard drew
    for both. Each carries the seats its presence reports (N of 'N of N seat(s)'), its state, battery, temperature, the
    cpu/ram/gpu it reports (cpu_pct None + 'not reported by the phone' when it says nothing - never a guess), tokens today,
    the model its presence reports and seen_at. A phone silent longer than PHONE_SILENT_S (10 min) is not drawn at all.
    The Honor keeps the USB guard's link and temperature on ITS machine (W_LINK, W_PHONE).
    Two reads answer: agent_ctl (seats, cpu/ram line) and the hub's devices route (the model and model_at); merge_presence
    takes the model from the route and the fresher seen_at, and a phone only one of them names is still drawn."""
    now = time.time() if now is None else float(now)
    if presence is None:
        try:
            devs = round_once('world_devices', world_devices) if devices is None else devices   # AUDIT-M30
        except Exception:                                # noqa: BLE001 (no route answer: agent_ctl's read stands, model '')
            devs = {}
        pres = merge_presence(phone_presence(), device_presence(devs, now))
    else:
        pres = list(presence)
    out = []
    for p in pres:
        age = p.get('seen_s')
        silent = age is not None and age > PHONE_SILENT_S   # LIVE-AGES: a silent enrolled phone is drawn DOWN, never hidden
        n = int(p.get('seats') or 0)
        m = {'id': p.get('name') or 'phone', 'label': p.get('name') or 'phone',
             'what': 'an enrolled phone, %d seat(s)' % n,
             'state': 'down' if silent else (str(p.get('health') or '') or ('working' if p.get('running') else 'waiting')),
             'seats': [{'seat': i + 1, 'agent': p.get('name') or 'phone', 'row': ''} for i in range(n)],
             'seats_waiting': p.get('seats_waiting'),
             'battery_pct': p.get('battery_pct'), 'temp_c': p.get('temp_c'),
             'cpu_pct': p.get('cpu_pct'), 'ram_pct': p.get('ram_pct'), 'gpu_pct': p.get('gpu_pct'),
             'tokens_today': p.get('tokens_today'), 'model': str(p.get('model') or ''),
             'model_at': p.get('model_at') or '', 'model_at_s': p.get('model_at_s'),
             'presence': str(p.get('last') or '')[:300], 'presence_source': p.get('sources') or [],
             'seen_at': _w_utc(now - age) if age is not None else (_w_utc(now) if p.get('running') else '')}
        if m['cpu_pct'] is None:
            m['cpu_note'] = 'not reported by the phone'
        out.append(m)
    hon = [m for m in out if m['id'] == 'phone_honor']
    if hon:                                              # the Honor is the one on the USB guard: its link and temp are the
        try:                                             # guard's own measurements, so they ride on ITS machine
            g = (guard if guard is not None else world_phone(now))
            if g.get('link'):
                hon[0]['link'] = g.get('link')
                hon[0]['link_at'] = g.get('link_at') or ''
            if g.get('temp_c') is not None:
                hon[0]['temp_c_guard'] = g.get('temp_c')
                hon[0]['temp_c'] = g.get('temp_c')
        except Exception:                                # noqa: BLE001 (no guard read: the presence's own temp stands)
            pass
    if presence is None:                                 # a live read only: the selftest's planted presence keeps its seats
        try:
            # AUDIT-M21 (engine_helper2's LANDED_AUDIT_1120, row t_261120155923405468): this read ran UNCAPPED,
            # after the 12 s devices read, inside the 'phones' source thread; a slow hub overran W_SRC_S (25 s),
            # world_build fell back to the single guard machine, and BOTH phones were drawn DOWN while up
            # (measured on 58b2242b). Read the round's own cache first - the agents source already swept it under
            # W_BOARD_S - else cap the sweep: a board that cannot answer in W_SEAT_BOARD_S costs the page a seat
            # TITLE, never a phone.
            rows = _BOARD['doing'] if 'doing' in _BOARD else within(board_doing, W_SEAT_BOARD_S)
            seat_rows(out, rows)
        except Exception:                                # noqa: BLE001 (no board read: the seats keep row '')
            pass
    return out


_REG = {}


REG_CACHE = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'records', 'registry_cache.json')
REG_STALE_S = 1800
REG_FRESH_S = 240               # REG-FRESH: a copy this young is used with no hub call (the roster changes a few times a
# day). 240, not 300: live_panels gives the `bot` source limit_s = 300 s and its stamp is this read's own time, so at 300 the
# cache window and the amber limit were the SAME number and a copy served at ~295 s was one slow round from amber
# (PANEL-BOT-HEARTBEAT, row t_261127091134ea5e99). 60 s of slack now.


def _rows(v):
    """the registry answer as rows: a non-empty list holding at least one row object. An empty page is NOT a registry -
    the hub can answer 200 with nothing in it (a restart, a mirror blip, a proxy's empty body), and the page's `bot`
    source, whose whole data IS this read, then carries its old stamp and goes AMBER with the bot's name on it."""
    return isinstance(v, list) and any(isinstance(r, dict) for r in v)



def registry_read(ttl=60, cache=None, now=None, read=None):
    """the hub registry once a round (world_agents and the fleet share it); READS['registry'] says whether it answered.
    REG-CACHE (engine 11-26 2:3x PM local, measured: the live page's agents section read 'not readable (no answer in 25 s)'
    for over an hour - world_agents waits on /api/v2/registry, which answered in 7.8 s and then past its 15 s cap, while the
    roster it returns changes a few times a day; _REG lived in one process and the feed starts fresh each round): a good read
    is kept on disk, and a failed one answers with that copy while it is under REG_STALE_S old (READS says it is the
    copy and its age); an older or missing copy fails as before."""
    now = time.time() if now is None else now
    cache = cache or REG_CACHE
    if _REG.get('v') is not None and now - _REG.get('t', 0) < ttl:
        return _REG['v']
    # REG-FRESH (engine 11-26 3:4x PM local, measured: with the copy on disk the agents section still read 'no answer in
    # 25 s' - the live read waits its 15 s timeout (+ a 4 s retry) before the copy is used, and the section's other reads
    # then overrun its slot on the slow link): a copy younger than REG_FRESH_S answers at once, with no hub call
    try:
        with open(cache, encoding='utf-8') as f:
            c = json.load(f)
        if 0 <= now - float(c.get('t') or 0) < REG_FRESH_S and _rows(c.get('v')):
            _REG.update(t=float(c['t']), v=c['v'])
            _read('registry', True, float(c['t']))
            return c['v']
    except (OSError, ValueError, TypeError, AttributeError, OverflowError):
        pass       # FINITE (PROBLEM t_2611282147003e1e4e): a 400-digit 't' raised OverflowError past this guard every round
    try:
        v = (read or world_registry)()
    except Exception as e:                               # noqa: BLE001 (recorded, then raised to the caller as before)
        why = str(e)[:120] or e.__class__.__name__
        try:
            with open(cache, encoding='utf-8') as f:
                c = json.load(f)
            age = now - float(c.get('t') or 0)
            if 0 <= age <= REG_STALE_S and isinstance(c.get('v'), list) and c['v']:
                _read('registry', True, float(c['t']))        # the copy's own time: the page shows its true age
                return c['v']
        except (OSError, ValueError, TypeError, AttributeError, OverflowError):
            pass
        _read('registry', False, None, why)
        raise
    if not _rows(v):
        # REG-NO-ROWS (PANEL-BOT-HEARTBEAT, row t_261127091134ea5e99): a live read that answers NO ROWS is not a registry.
        # The hub can answer 200 with an empty page (a restart, a mirror blip, a proxy's empty body); the old code stamped
        # that as a good read, overwrote the good disk copy with [], and the page's `bot` source - whose whole data is this
        # read - carried its stamp and went AMBER with the bot's name on it, then the Doctor's ALARM named the WRITER (bot)
        # instead of the feed. So: answer the disk copy (already validated as rows) while it is under REG_STALE_S, with the
        # COPY's own time - the age it yields is honest, those heartbeat_age_s values were computed against that same time -
        # and never overwrite a good copy with an empty page. With no usable copy the read is recorded as FAILED whatever
        # the hub said, so feed_read_failed blames the feed and the Doctor never DMs the writer for it.
        try:
            with open(cache, encoding='utf-8') as f:
                c = json.load(f)
            age = now - float(c.get('t') or 0)
            if 0 <= age <= REG_STALE_S and _rows(c.get('v')):
                _read('registry', True, float(c['t']))        # the copy's own time, as the exception path does
                return c['v']
        except (OSError, ValueError, TypeError, AttributeError, OverflowError):
            pass
        _read('registry', False, None, 'the hub answered no rows')
        return v
    _REG.update(t=now, v=v)
    try:
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        with open(cache + '.tmp', 'w', encoding='utf-8') as f:
            json.dump({'t': now, 'v': v}, f)
        _safe_replace(cache + '.tmp', cache)
    except OSError:
        pass
    _read('registry', True)
    return v


def world_registry(timeout=15):
    """the hub's public registry - the same read fleet_status makes; work_status is the state the hub itself holds"""
    import urllib.request

    def _get(t):
        # REG-GZIP (site 11-26 20:04Z, measured: the read asked for no compression and took 20,091 B; with gzip Caddy sends
        # 3,260 B - 6x fewer bytes on a laptop link carrying 15 KB/s)
        req = urllib.request.Request(W_HUB + '/api/v2/registry', headers={'Accept-Encoding': 'gzip'})
        with urllib.request.urlopen(req, timeout=t) as r:   # noqa: S310 (our own https hub)
            body = r.read()
            hd = getattr(r, 'headers', None)             # an answer without headers (a test's fake) is read plain
            return json.loads(gzip_body(body, hd.get('Content-Encoding') if hd is not None else None))

    def _once():
        return _get(timeout)

    def _fast():
        return _get(min(timeout, HUB_FAST_S))
    return (hub_try(_once, fast=_fast) or {}).get('agents') or []


def gzip_body(body, encoding):
    """the bytes of an answer, un-gzipped when the server says it sent gzip (REG-GZIP; pure)"""
    if str(encoding or '').lower() == 'gzip':
        import gzip as _gz
        return _gz.decompress(body).decode('utf-8')
    return body.decode('utf-8') if isinstance(body, bytes) else body


WARM_CTL_S = 90     # the detached --warm-ctl child's own wait (no round waits for it)


CTL_COLD_S = 45   # COLD-CTL (forge 11-16 17:54Z): `agent_ctl list --json` measures 16 s now; a 14 s cold call could never seed


def world_ctl_run(timeout=14):
    """one agent_ctl list --json, cached: the ONE place the call is paid (blocks only on a cold cache). COLD-CTL: never under
    CTL_COLD_S, so a lost cache can be seeded again (at 14 s every cold call timed out and wrote nothing)"""
    timeout = max(CTL_COLD_S, timeout)
    r = subprocess.run([sys.executable, '-X', 'utf8', '-B', W_CTL, 'list', '--json'],
                       capture_output=True, text=True, timeout=step_timeout(timeout), creationflags=FLAGS)
    got = (json.loads(r.stdout or '{}') or {}).get('agents') or []
    if got:
        try:
            with open(W_CACHE, 'w', encoding='utf-8') as f:
                json.dump({'at': time.time(), 'ctl': got}, f)
        except OSError:
            pass
    return got


# CTL-ONCE (engine 11-20, landed-audit H5): three readers a round (phone_presence, world_agents, apply_records) each
# called world_agent_ctl, and on a stale cache each started its own detached `agent_ctl list` (16 s, up to 90 s under
# load); the slower the laptop, the staler the cache, and every round started three more - a load loop. Now one answer
# a round (_CTL, cleared by main like _BOARD) and at most ONE warm child at a time (W_CTL_LOCK, freed by the child).
_CTL = {}
W_CTL_LOCK = os.path.join(HERE, 'world_cache.warm.lock')
W_CTL_LOCK_S = WARM_CTL_S + 60                           # a lock older than the child's own wait is a dead child's


def world_agent_ctl(now=None, spawn=None):
    """harness and machine per agent, from agent_ctl (10.9 s measured). A warm cache answers at once; a STALE one is served
    as it is and refreshed in a DETACHED child, so a slow call never sits inside the world's 20 s."""
    if 'ctl' in _CTL:
        return _CTL['ctl']
    cached = _w_json(W_CACHE, None) or {}
    if cached.get('ctl'):
        t = now or time.time()
        if t - float(cached.get('at') or 0) >= W_CTL_TTL:
            try:
                busy = t - os.path.getmtime(W_CTL_LOCK) < W_CTL_LOCK_S
            except OSError:
                busy = False
            if not busy:
                try:
                    start_detached(W_CTL_LOCK, [sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), '--warm-ctl'],
                                   spawn=spawn)
                except Exception:                        # noqa: BLE001 - a failed start frees its lock (start_detached)
                    pass
        _CTL['ctl'] = cached['ctl']
        return cached['ctl']
    try:
        got = world_ctl_run()
    except (subprocess.TimeoutExpired, OSError, ValueError):
        got = []
    _CTL['ctl'] = got
    return got


def world_done_24h(now=None):
    """the board count, from a W_DONE_TTL cache when it is fresh (one read per 2 min, not per round); else read now"""
    t = now or time.time()
    c = _w_json(W_DONE_CACHE, None) or {}
    if isinstance(c.get('done'), dict) and 0 <= t - float(c.get('at') or 0) < W_DONE_TTL:
        return c['done']
    out = world_done_24h_read(now)
    try:
        tmp = W_DONE_CACHE + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump({'at': t, 'done': out}, f)
        _safe_replace(tmp, W_DONE_CACHE)
    except OSError:
        pass
    return out


def task_pages(hub, q, stop=None, flags=None, **kw):
    """BOARD-PAGES-SWEEP (atlas 11-18, row t_261118211514f8c956): the hub answers at most 1,000 rows a call whatever
    the limit - follow the 'next' cursor until 'more' is false (engine's todo_rows way, f03656c9). stop(page): a
    windowed newest-first reader may quit once a page passes its window; flags['complete'] says whether the walk ran
    to the end (a repeated cursor stops it). Same helper as tools/agent_table.py.
    LIVE-TRUE-HEADLINE (engine 11-19, measured 13:41Z): the hub reads only the FIRST after= of a query, and each page
    appended one more, so page 3 asked 'after=c1&after=c2', got page 2 again and stopped: 3,000 rows, 2,000 unique,
    complete False. The cursor now REPLACES the last one on the base query, and a row comes back once (by id)."""
    rows, seen, ids, base = [], set(), set(), q
    while True:
        d = hub.call('/api/v2/tasks?' + q, **kw) or {}
        page = d.get('tasks') or []
        for t in page:
            k = t.get('id') if isinstance(t, dict) else None
            if k is None or k not in ids:
                ids.add(k)
                rows.append(t)
        nxt = d.get('next') or ''
        if stop and page and stop(page):
            break                                     # a windowed read that passed its window is a finished read
        if not d.get('more'):
            break
        if not nxt or nxt in seen:                    # the fault to disclose: more is promised but no new cursor
            if flags is not None:
                flags['complete'] = False
            break
        seen.add(nxt)
        q = base + '&after=%s' % nxt
    if flags is not None and 'complete' not in flags:
        flags['complete'] = True
    return rows


def world_done_24h_read(now=None):
    """{agent: rows closed in the last 24 h} through cc.Hub, the one client the fleet uses. None when it cannot read (the
    board needs an agent token): the page shows null and the reason, NEVER 0 - a zero is a fact, an unread is not."""
    # WORLD-FAST (engine 11-28): the walk re-downloaded ~3.2 MB of done rows (1,000 a page) every refresh, while the laptop's
    # board snapshot holds every row closed in the last 7 days (BOARD-SMALL e2997d3b); a fresh snapshot answers, the hub
    # walk is only the fallback
    try:
        import board_snapshot as BS
        snap = BS.rows(statuses=('done',), lane=None, max_age_s=MORE_SNAP_S, fallback=lambda: None)
    except Exception:                                    # noqa: BLE001 - no snapshot module or no file: the hub walk below
        snap = None
    if snap is not None:
        since = (now or time.time()) - 86400
        out = {}
        for t in snap:
            who = t.get('assignee')
            if who and _w_epoch(t.get('done_at') or t.get('updated_at')) >= since:
                out[who] = out.get(who, 0) + 1
        return out
    try:
        sys.path.insert(0, os.path.join(HOME_, 'B4L_CommandCenter'))
        from cc import Hub
        since = (now or time.time()) - 86400
        # BOARD-PAGES-SWEEP: 'limit=500' saw only the first page; the done list is newest first, so the walk follows
        # 'next' until a page's last row is older than the 24 h the page counts.
        # LIVE-TRUE-HEADLINE (engine 11-19 14:0xZ: 'N done in 24 h' read engine 97 against 796): the walk re-read page 2 (the
        # cursor fault, fixed in task_pages) and stopped on done_at, while the hub sorts done rows by updated_at. It stops on
        # the sort key now, 1,000 rows a call (the hub's most), and a walk that could not finish is no count: a short number
        # looks like a fact.
        fl = {}
        rows = task_pages(Hub('engine'), 'status=done&limit=1000', flags=fl,
                          stop=lambda page: (_epoch_of(str(page[-1].get('updated_at') or page[-1].get('done_at') or ''))
                                             or 1e18) < since)
    except (Exception, SystemExit) as e:                 # noqa: BLE001 - cc.Hub dies (SystemExit 2) with no agent token:
        raise RuntimeError('board: not readable (%s)' % (str(e)[:80] or e.__class__.__name__))   # that is an unread board, never a crash
    if not fl.get('complete', True):
        raise RuntimeError('board: the done walk did not finish (a repeated cursor), so the 24 h count would be short')
    since = (now or time.time()) - 86400
    out = {}
    for t in rows:
        who = t.get('assignee')
        if who and _w_epoch(t.get('done_at') or t.get('updated_at')) >= since:
            out[who] = out.get(who, 0) + 1
    return out


W_STATE = {'working': 'working', 'waiting': 'waiting', 'paused': 'paused'}


def world_modes(path=None):
    """{agent: mode} from agent_ctl's mode file (plain JSON a person may edit); {} when it cannot be read"""
    try:
        with open(path or W_MODES, encoding='utf-8') as f:
            got = json.load(f) or {}
    except (OSError, ValueError):
        return {}
    return {k: str(v.get('mode') or '') for k, v in got.items() if isinstance(v, dict)}


WORD_STALE_S = 1800
BEAT_FRESH_S = 120          # BOX-BEAT (site 11-17 04:1xZ): the hub's own heartbeat, measured 11.6 s old on the bot while
                            # the page drew it 'stopped'; two minutes is a live beat, and an old one proves nothing
STALE_BUSY_S = 4 * 3600     # RECORD-FIRST-JUDGES (forge's review M2 on 0fa8378b): the fleet's own landings ran 86.7 and
                            # 139.6 min (~B4L_work/land_runs.jsonl), so a 1 h bound cut a busy seat mid-turn to 'waiting'


def world_state(reg, ctl, mode=None):
    """LIVE-FEED-FIXES (engine 11-15, lyra paused at 03:19Z drawn 'working' from a stale hub heartbeat): a PAUSED agent
    (agent_ctl's mode file, or its 'dormant' health) reads paused and an agent whose process is gone (agent_ctl
    running False) reads stopped, whatever the hub's last work_status says. Otherwise the hub's work_status first and
    agent_ctl fills in what the hub does not say. An open Claude app session still wins after this (app_overlay)."""
    ctl = ctl or {}
    # DESK-NOT-PAUSED (site 12-02, DM 92889, tried by her reviewer on the real lists): orion, lyra and vega work on the
    # desktop while their agent_modes.json mark 'paused' binds only THIS laptop (it keeps a second copy from starting
    # here), so the page drew them Paused. DESK-NOT-PAUSED-2 (site 92913, her checker): the mark never pauses a desktop seat
    # at all - with 'running is True' in the test, a desktop seat its desktop reads STOPPED (or read over 15 min ago) still
    # drew Paused and a dead seat hid. agent_ctl's desktop row never writes 'dormant' for a desktop seat, so `where` decides.
    if (mode == 'paused' and ctl.get('where') != 'desktop') or str(ctl.get('health') or '').lower() == 'dormant':
        return 'paused'
    # STATE-TRUTH (engine 11-16, the admin's screenshot 01:3xZ: forge, router1, router3, orion and the phone drawn 'stopped'
    # while they ran): a seat whose process runs, or whose own health says awake/working (the phone has no laptop
    # process), is UP. The hub's 'offline'/'deaf' presence word is older than agent_ctl's process read, so it never turns
    # an up seat into 'stopped': up and not at work reads 'waiting'.
    health = str(ctl.get('health') or '').lower()
    if health == 'far' and (ctl.get('harness') == 'phone' or ctl.get('where') == 'phone'):
        # LIVE-AUTO (engine 11-16 04:1xZ, the admin: "not sure the live still show all the agents currectly"): the phone's
        # read failed for a moment (Termux sshd did not answer) and the page drew the phone and its 4 seats 'stopped'
        # while it worked. A seat agent_ctl cannot reach is 'unreachable', never 'stopped'.
        return 'unreachable'
    hb = (reg or {}).get('heartbeat_age_s')
    hub_online = isinstance(hb, (int, float)) and hb < 600 and not (reg or {}).get('stopped')
    up = ctl.get('running') is True or health in ('working', 'awake') or (not ctl and hub_online)
    if ctl.get('running') is False and not up:
        return 'stopped'
    # RECORD-FIRST (engine 11-16 13:1xZ, the admin: "why engine helper is flying when she idle right now ? ... you still dont
    # know who is live and who is idle"): a seat with its own record (the last turn of OpenCode or Hermes, the dsh or Claude
    # session write) is judged by that record alone. The hub's work_status is a word somebody wrote (the waker wrote
    # polaris's "delivers a DM held 47 min"; orion's word "all routed rows claimed" read working with no row).
    rec = ctl.get('turn_age_s') if 'turn_age_s' in ctl else ctl.get('log_age_s')
    if up and isinstance(rec, (int, float)) and rec >= 0:
        # forge's review M2 (11-16): agent_ctl says 'working' while its server runs a turn, so a turn stuck 38 h flew; a
        # 'working' or busy word counts only while the record is under STALE_BUSY_S. The first bound was an hour, which
        # the fleet's own record contradicts (landings of 86.7 and 139.6 min in ~/B4L_work/land_runs.jsonl: a busy seat
        # mid-turn read 'waiting' while it worked). A turn older than 4 h is stuck, not at work.
        return 'working' if rec < 600 or ((health == 'working' or ctl.get('busy') is True) and rec < STALE_BUSY_S) else 'waiting'
    ws = str((reg or {}).get('work_status') or '').lower()
    # STALE-WORD (engine 11-16 04:2xZ, the admin: "engine helper is idle and not working .. same for bot agent"): the hub's
    # work_status is the agent's own last word, kept until it says another - bot's 'working' was 9.8 h old, site's 12.7 h,
    # engine_helper's 6.5 h, while the app read site and engine_helper waiting. A 'working' word older than WORD_STALE_S
    # is not a reading: the agent reads 'waiting' unless a live source (its process, its app session) says otherwise.
    age, msg = (reg or {}).get('task_age_s'), (reg or {}).get('last_msg_age_s')
    if ws == 'working' and isinstance(age, (int, float)) and age > WORD_STALE_S and not (
            isinstance(msg, (int, float)) and msg <= WORD_STALE_S):
        ws = 'waiting'                               # an old word and no message in 30 min (bot 11-16: 9.8 h, 64 min)
    # BOX-BEAT (site 11-17 04:1xZ, the page said the bot was stopped while the hub's presence had it online): a box agent
    # has no laptop process, so agent_ctl can never prove it up and its work_status word ('deaf' on the bot) is not a
    # reading either. MEASURED on the hub's registry 11-17 04:4xZ for the bot: heartbeat 2026-11-17T04:40:20Z (age 11.6 s),
    # status 'active', stopped false, waiter listening, while work_status was 'deaf' 3.8 h old. A heartbeat that fresh is
    # the agent's own process beating, so the agent is UP and not at work ('waiting'), never 'stopped'. A laptop agent its
    # own process list says is gone already returned above, so this never lifts a seat agent_ctl proved down.
    beat = (reg or {}).get('heartbeat_age_s')
    if isinstance(beat, (int, float)) and 0 <= beat <= BEAT_FRESH_S and (reg or {}).get('stopped') is False:
        return 'working' if ws == 'working' else 'waiting'
    if ws in W_STATE:
        return W_STATE[ws]
    if up:
        # AWAKE-AT-WORK (engine 11-16 04:2xZ): agent_ctl's 'awake' means its DM waiter is armed, not that it is idle - forge
        # read 'waiting' with its session written seconds before. Its own record decides: the last turn (OpenCode, Hermes)
        # or the session/transcript write (dsh, Claude) inside 10 min is at work.
        rec = ctl.get('turn_age_s') if 'turn_age_s' in ctl else ctl.get('log_age_s')
        fresh = isinstance(rec, (int, float)) and 0 <= rec < 600
        return 'working' if health == 'working' or ctl.get('busy') is True or fresh else 'waiting'
    if ws in ('asleep', 'deaf'):
        if hub_online:
            return 'waiting'
        return 'paused' if (ctl or {}).get('waiter') else 'stopped'
    if ws in ('offline', 'stopped', 'dead'):
        return 'stopped'
    if (ctl or {}).get('running'):
        return 'working'
    if (ctl or {}).get('waiter'):
        return 'waiting'
    return 'stopped'


TASK_STALE_S = 12 * 3600       # the HEALTH H17 limit: task words not changed in 12 h are not "what it works on now"
FUND_WORDS = re.compile(r'(\$|usd|usdt|equity|balance|safety|fund|pnl|margin|wallet)\W{0,3}\d|\d[\d,]*\.\d+\s*(\$|usd|usdt)', re.I)


def world_row(reg):
    """BOT-ROW (site 11-15 15:25Z): the row text the public page shows. Words older than TASK_STALE_S say nothing about now
    and are dropped; text that carries a fund figure ('safety 257.02') never reaches the page."""
    reg = reg or {}
    text = str(reg.get('task') or '')
    age = reg.get('task_age_s')
    if isinstance(age, (int, float)) and age > TASK_STALE_S:
        return ''
    return '' if FUND_WORDS.search(text) else text[:120]


def world_stale(state, reg):
    """BOT-ROW: the hub's 'working' on task words older than TASK_STALE_S and no message in 30 min reads 'waiting'
    (the bot read 'working' on its 11-06 words, idle since 11-13)"""
    reg = reg or {}
    age, msg = reg.get('task_age_s'), reg.get('last_msg_age_s')
    if state == 'working' and isinstance(age, (int, float)) and age > TASK_STALE_S and             not (isinstance(msg, (int, float)) and msg < 1800):
        return 'waiting'
    return state


PHONE_SEAT = re.compile(r'^phone\d*$')                # the phone's runner and its seats phone1-4: they run ON the phone


FUND_BOX = 'fund box'
BOX_WHERE = ('server', 'box', 'vultr', FUND_BOX)      # agent_ctl says 'server' for the bot


def world_machine(name, where):
    """the machine an agent runs on: the phone's seats sit on the phone whatever the registry's runs_on says (it says
    laptop for phone1-4); the bot runs on the fund box (the vultr box) whatever its runs_on says (it says laptop: wrong,
    LIVE-FEED-GOALS 11-15); anything else not laptop/phone/fund box reads laptop ('desktop app' is the laptop's app)"""
    if str(name or '') == 'bot':
        return FUND_BOX
    if PHONE_SEAT.match(str(name or '')):
        return 'phone'
    where = str(where or 'laptop').lower()
    if where in BOX_WHERE:
        return FUND_BOX
    return where if where in ('laptop', 'phone') else 'laptop'


NO_ROW = ('', 'idle', 'none', 'waiting', '-', 'n/a')


def has_row(text):
    """a row the agent works on: not empty and not a word that says it has none ('idle')"""
    return str(text or '').strip().lower() not in NO_ROW


PICK_FRESH_MIN = 120


def seat_picks(lines=None):
    """LIVE-AUTO: {seat: {provider, model, key, age_min}} from agent_ctl.log's pick lines (leader_deck.seat_models, the
    deck's SEAT MODELS); {} when it cannot be read, or in the selftest (B4L_LIVE_NO_PICKS: never the live log there)"""
    if os.environ.get('B4L_LIVE_NO_PICKS') and lines is None:
        return {}
    try:
        import leader_deck as LD
        return {x['seat']: x for x in LD.seat_models(lines)}
    except Exception:                       # noqa: BLE001 - one source down never blanks the page
        return {}


# SEAT-ROSTER (engine 11-16): the hub proves each free seat by its star name while agent_ctl, its mode file and its
# picks may still say the old one. Both are the same agent: they join under one name, so the seat's board row and timer
# meet its process. The mapping is owned by ~/B4L_CommandCenter/seat_roster.py (SR.current / SR.internal); this file
# asks the roster instead of keeping its own copy, so the next rename needs no edit here.


def _seat_current(name):
    """canonical (star) name for a seat, or `name` when the roster cannot be read"""
    try:
        cc = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        import seat_roster as SR
        return SR.current(name) or name
    except Exception:                       # noqa: BLE001 - no roster: the name as given
        return name


def _seat_internal(name):
    """internal id for a seat (old spelling), or `name` when the roster cannot be read"""
    try:
        cc = os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
        if cc not in sys.path:
            sys.path.append(cc)
        import seat_roster as SR
        return SR.internal(name) or name
    except Exception:                       # noqa: BLE001 - no roster: the name as given
        return name


def world_agents(now=None, reg=None, ctl=None, done=None, app=None, modes=None, table=None, board=None, models=None,
                 picks=None):
    """every agent, the machine it runs on, its harness and model, its state, its row now and its rows in 24 h.
    `table` is agent_table.json's agents (a test's stand-in; read from the file when None). LIVE-FEED-GOALS: `board` is
    the board's claimed + running rows (read once for every agent when None: board_doing), `models` (name, registry
    model) -> (model, source) (agent_model when None)."""
    reg = registry_read() if reg is None else reg
    ctl = world_agent_ctl() if ctl is None else ctl
    modes = world_modes() if modes is None else modes
    board_err = ''
    live_board = board is None                           # HELD-NOT-CURRENT reads today's closed rows only on the live path
    if board is None:
        try:
            board = within(board_doing, W_BOARD_S)
        except Exception as e:                           # noqa: BLE001 (row_since says not readable; the rest still builds)
            board, board_err = [], (str(e)[:120] or e.__class__.__name__)
            if not board_err.startswith('board'):
                board_err = 'board: not readable (%s)' % board_err
            _read('board', False, None, board_err)
    done_err = ''
    if done is None:
        try:
            done = within(lambda: world_done_24h(now), W_DONE_S)   # the counts never hold the agent table
        except Exception as e:                           # noqa: BLE001 (counts are worth less than the rest of the world)
            done, done_err = None, str(e)[:120]
            # wf-team-mode-paid-as-free: the whole 24 h walk (no longer cut at page 2) takes 6-10 s, 7-13 pages (measured
            # 11-19 15:58Z), past W_DONE_S. The read left running still writes W_DONE_CACHE, so a timeout serves that count
            # while it is under 3 TTLs old, instead of null counts every round.
            _c = _w_json(W_DONE_CACHE, None) or {}
            if isinstance(e, TimeoutError) and isinstance(_c.get('done'), dict) and \
                    0 <= (now or time.time()) - float(_c.get('at') or 0) < 3 * W_DONE_TTL:
                done, done_err = _c['done'], ''
    # SEAT-ROSTER: join both ways. A ctl name that is an alias of a hub-proven id maps onto that id, whether the
    # hub speaks the new (star) name or the old one; the guard `cand not in _ids` keeps the map inert when both spellings
    # are already proven (so no row is re-keyed and no duplicate is created).
    _ids = {str(a.get('id') or '') for a in reg or []}
    _sn = {}
    for a in ctl or []:
        n = str(a.get('name') or a.get('id') or '')
        if not n:
            continue
        for cand in (_seat_current(n), _seat_internal(n)):
            if cand != n and cand in _ids and n not in _ids:
                _sn[n] = cand
                break
    # merge instead of overwrite: when ctl lists both spellings, keep the running / laptop one
    by = {}
    for n, a in ((str(a.get('name') or a.get('id')), a) for a in ctl or []):
        key = _sn.get(n, n)
        if key not in by:
            by[key] = a
        else:
            def _score(x):
                s = 0
                if x.get('running') is True:
                    s += 2
                if str(x.get('health') or '').lower() in ('working', 'awake'):
                    s += 1
                if x.get('where') == 'laptop':
                    s += 1
                return s
            if _score(a) > _score(by[key]):
                by[key] = a
    modes = {_sn.get(n, n): m for n, m in (modes or {}).items()}
    rows = []
    seen = set()
    for a in reg or []:
        name = str(a.get('id') or '')
        if not name:
            continue
        c = by.get(name) or {}
        seen.add(name)
        rows.append({'name': name, 'machine': world_machine(name, c.get('where') or a.get('runs_on')),
                     'harness': c.get('harness') or '', 'model': a.get('model') or '',
                     'state': world_stale(world_state(a, c, modes.get(name)), a),
                     'row': world_row(a),
                     'done_24h': (int(done.get(name) or 0) if done is not None else None),
                     'role': 'lead' if name in ('site', 'site2', 'engine', 'bot') else
                             ('ship' if name in ('forge',) else 'seat')})
    _tab = {}
    try:                                                 # AGENT-TABLE (11-15): score, skills and thread per agent
        if table is None:
            with open(AGENT_TABLE, encoding='utf-8') as _f:
                table = (json.load(_f) or {}).get('agents') or []
        _tab = {a.get('name'): a for a in table if isinstance(a, dict)}
        for _r in rows:
            _t = _tab.get(_r.get('name')) or {}
            if _t:
                # LOOP-LIVE-SCORE (site 12-04, row t_26120403473650f708): 'score' is the table's MEASURED score (held of
                # pushed rows, credited answers; None under its sample floor), never the rating (a hand grade: atlas 7, site 10)
                _r['score'] = _t.get('score')
                _r['score_from'] = _t.get('score_from')
                _r['rating'] = _t.get('rating')
                _r['skills'] = _t.get('skills') or []
                _r['thread'] = _t.get('thread') or []
    except (OSError, ValueError):                        # no table yet: the world still builds
        pass
    for name, c in by.items():                           # a seat agent_ctl knows and the registry does not yet
        if name in seen:
            continue
        rows.append({'name': name, 'machine': world_machine(name, c.get('where')),
                     'harness': c.get('harness') or '', 'model': '', 'state': world_state({}, c, modes.get(name)),
                     'row': '', 'done_24h': (int(done.get(name) or 0) if done is not None else None), 'role': 'seat'})
    # LIVE-TRUST-B (forge 11-17 03:3xZ, row t_2611170306453c4a4c; the admin 03:0xZ: "it still broken and hold old info"):
    # an agent with no hub presence, no ctl process and no session in 24 h is not drawn. MEASURED on 11-17 03:2xZ:
    # agent_ctl lists 'phone' - the Termux runner's own row (route 'usb', last '2026-11-17T03:17:05Z pass: {"paused":
    # false, "answered": 44 ...}') - beside the two ENROLLED phones (route 'hub presence (7 s ago)', last '3 of 3
    # seat(s) ...'), so the page drew a third, model-less 'phone' agent that posts no presence anywhere and is in no
    # registry row. The enrolled phones carry a seat count in their own words; the runner's pass line cannot.
    def _no_presence_phone(name):
        c = by.get(name) or {}
        return (name not in _ids and str(c.get('harness') or '') == 'phone'
                and not PHONE_SEATS_RE.search(str(c.get('last') or '')))
    if by:
        rows = [r for r in rows if not _no_presence_phone(r.get('name'))]
    rows = app_overlay(rows, done, app)
    # ROSTER-ONLY (t_261116211440ed3e40, the admin 11-16 21:1xZ: "QROQ ALL OF THE GROUQ ARE NOT PART OF THE FREE FLEET AND
    # NOT OUR CURRECT AGENT LIST SO WHY I SEE IT? ... WHY PHONE 1-4 ARE STILL LISTING?"): the world lists ONLY the roster -
    # a seat agent_ctl lists (read from agent_ctl, never a copy) or an open app session. A name only the hub registry still
    # holds (groq, groq2, phone1-4, cc_app, fable) is not drawn, folded or counted; the phone is its one seat 'phone'. With
    # no agent_ctl answer the roster is unknown: the rows stand and the retired flag below still folds the leftovers.
    if by:
        rows = [r for r in rows if r['name'] in by or r.get('app')]
    # PHONE-SEATS (engine 11-16, the admin: 'it dont show the phone agent or dont mark them currectly'): phone1-4 are the
    # phone's own seats with no agent_ctl row, so the hub's old 'offline' drew them 'stopped' while the phone worked. A
    # phone seat with no process read of its own takes the phone's state.
    _ph = next((r for r in rows if r['name'] == 'phone'), None)
    if _ph is not None:
        for r in rows:
            if re.match(r'^phone\d+$', r['name']) and r['name'] not in by and r.get('state') == 'stopped':
                r['state'] = 'waiting' if _ph.get('state') in ('working', 'waiting') else _ph.get('state')
    # LIVE-AUTO: an agent with no row in agent_ctl's roster, no open app session and no phone of its own is retired (the
    # hub keeps old names: groq, groq2, cc_app, fable); the page folds it away instead of drawing it 'stopped' among the
    # fleet. A new name in agent_ctl's roster shows up by itself; nothing here lists names.
    for r in rows:
        # STALE-WORD: an agent that holds a row while it is not at work says so (the page draws it idle, not busy)
        r['row_idle'] = bool(r.get('row')) and r.get('state') not in ('working',)
        r['retired'] = (r['name'] not in by and not r.get('app') and not re.match(r'^phone\d*$', r['name'])
                        and r.get('state') in ('stopped', 'paused'))
    regs = {str(a.get('id') or ''): a for a in reg or []}
    models = models or agent_model
    picks = seat_picks() if picks is None else picks
    picks = {_sn.get(n, n): v for n, v in (picks or {}).items()}   # SEAT-NAMES
    for r in rows:                                       # LIVE-FEED-GOALS: the true model and the row the agent took, and when
        a = regs.get(r['name']) or {}
        m, src = models(r['name'], a.get('model') or '')
        if not m and r.get('app') and r.get('model') and not MODEL_LABEL.search(str(r['model'])):
            m, src = r['model'], 'claude app session'
        # MODEL-FROM-SESSION (engine 11-16 15:2xZ, the admin: "engine helper is sonnet 5.5 and engine helper 2 is haiku ...
        # why you dont know that by your self"): the registry model is a word the agent wrote once (engine_helper's said
        # haiku); the open app session's own record names the model it runs now, so it wins
        sm = str((r.get('app') or {}).get('model') or '')
        if sm and not MODEL_LABEL.search(sm):
            m, src = sm, 'its open app session'
        # CLI-MODEL-WINS (engine 11-19 11:3xZ, the admin's screenshot: the 3D scene still said engine_helper2 'Haiku 5.5'
        # after CLI-SEATS: the harness came from the CLI read, the model from the registry's old word): a seat's CLI
        # transcript names the model it runs now, so it wins like the app session's record.
        cm = str((r.get('cli') or {}).get('model') or '')
        if cm and not MODEL_LABEL.search(cm):
            m, src = cm, 'its CLI transcript'
        r['model'], r['model_from'] = m, src
        pk = picks.get(r['name'])
        if pk and pk.get('age_min') is not None and pk['age_min'] <= PICK_FRESH_MIN and src not in ('its open app session', 'its CLI transcript'):
            # LIVE-AUTO: a seat that picks its model per turn (FREE-ROUTE, the helpers' chain, forge's day walk) shows the
            # model of its NEWEST pick and the key name it runs on, not the pin in its config.
            # MODEL-FROM-SESSION (atlas's review of 62aab6cd, F3): the app session's own record is the model it runs NOW, so a
            # fresh pick does not overwrite it (the block above set it; this one used to replace it) - the pick's key belongs
            # to the pick's model and is not shown beside another model.
            r['model'], r['model_from'], r['model_key'] = pk['model'], 'its newest pick (%d min ago)' % pk['age_min'], pk.get('key') or ''
        # MODEL-ANSWERED (engine 12-09, site 102843): agent_table reads a seat's OWN TURNS of the last hour wherever it runs;
        # this laptop's store of a desktop seat is an old session (nous1, sirius: stealth/tinsel-alpha, 597 calls) and named a
        # model they no longer answer with. The answered model wins, except for a Claude seat's own session or CLI record.
        _tm = _tab.get(r['name']) or {}
        if str(_tm.get('model_from') or '').startswith('its own turns') and _tm.get('model') and \
                src not in ('its open app session', 'its CLI transcript'):
            r['model'], r['model_from'] = str(_tm['model']), 'its answered turns, last hour (agent table)'
            r.pop('model_key', None)
        # PAUSED-MODEL-AGE (live-page truth 11-19, finding paused-seat-model-52h-old): a paused or stopped seat's store model
        # is its LAST session's (rigel, deneb, altair, sirius: 53 h old, while their config now names ling-3.2-flash), so
        # the words name how long ago it ran, from agent_ctl's last turn (not the store's session start, 5 h older).
        _c = by.get(r['name']) or {}
        _age = _c.get('turn_age_s')
        # PAUSED-DATE (live-page truth 11-19, finding paused-seat-old-models; engine/live-true joins it here): with no turn age
        # from agent_ctl, the words carry the day of the store's own record (agent_model's MODEL_AT; rigel 11-17 04:10Z).
        # ' · ', never ',' or '/' (the page's modelName and short() cut there).
        if r.get('state') in ('paused', 'stopped') and r.get('model') and \
                r.get('model_from') in ('its newest Hermes session', 'its newest OpenCode answer'):
            if isinstance(_age, (int, float)) and _age >= 0:
                r['model_age_s'] = int(_age)
                r['model'] += ' · last ran %s ago' % ('%d min' % (_age // 60) if _age < 3600 else '%d h' % round(_age / 3600))
            elif MODEL_AT.get(r['name']):
                r['model'] += ' · last ran %s' % MODEL_AT[r['name']][5:10]
        t = current_row(r['name'], board, a.get('task'))
        if t and live_board and moved_on(r['name'], t, done_today(now)):
            # HELD-NOT-CURRENT (engine 11-20, the admin 13:1xZ: 'engine helper2 working non stop for 10 hours ... a lie'): it
            # held FREE-MUTATE tools-indicator-layers from 11-19 18:17Z, lease renewed, 0 notes, while it closed 30 other
            # rows today. A claim older than the agent's newest closed row is a row it HOLDS, not its current work: no row
            # words, no timer; row_held names it.
            r['row_held'] = row_words(t.get('title'))
            t = None
        r['row_since'] = (claim_start(t) if live_board else row_claimed(t)) if t else None
        r['row_title'] = row_words(t.get('title')) if t else ''
        if board_err:
            r['row_since_why'] = board_err
        # CLAIM-TIMER (the admin 11-16 04:2xZ: "you had a timer on every task agent took and when agent closed a task the
        # timer closed .. easy, why you make stuff over complicated and dont use your own tools"): the board's claim IS the
        # timer - claimed_at starts it, closing the row stops it, the lease (claim.until, renewed while it works) says it
        # still runs. A seat whose timer runs is working; one whose lease ended holds the row idle. Nothing else is needed.
        if t and not board_err:
            # CLAIM-TIMER-ANY (polaris review M1, 11-16): the timer runs while ANY of the agent's claims holds a live lease,
            # not only the newest row's (a seat with two claims read idle when its newest lease lapsed first)
            live = any(_lease_live(x, now) for x in board or [] if x.get('assignee') == r['name'])
            r['timer'] = {'since': r['row_since'], 'lease_until': (t.get('claim') or {}).get('until'), 'running': live}
            # RECORD-FIRST (engine 11-16 13:1xZ): the lease is the row's TIMER, never the agent's state. engine_helper held a
            # live lease while its app session's last turn was 38 h old, and the page flew its rocket. A held row with a
            # running timer and an idle agent reads 'waiting' (row_idle False: it still holds the row).
            # M2: a stopped or paused seat holding a row is idle whatever its lease says (STALE-WORD stands)
            r['row_idle'] = (not live) or r.get('state') not in ('working', 'waiting')
    return working_needs_work(rows)


def working_needs_work(rows):
    """LIVE-LOCAL item 6 (11-15: vega read 'working' on the row 'idle', router2 on no row at all): an agent is 'working'
    only with a row or a thread - its board row, agent_table's thread, or an open app session's title - else 'waiting'"""
    for r in rows:
        if r.get('state') == 'working' and not has_row(r.get('row')) and not r.get('thread') and \
                not (r.get('app') or {}).get('title') and not (r.get('timer') or {}).get('running'):   # CLAIM-TIMER: a running timer is a row
            r['state'] = 'waiting'
    return rows


# CLI-SEATS (engine 11-19 08:4xZ, site's answer 80373: the page called engine_helper "Claude app" and engine_helper2
# "Haiku 5.5 · Claude app" while both run Sonnet 5.5 in the Claude Code CLI since 11-18): a seat that moved to the CLI is
# read from its CLI transcript; when that transcript is newer than the app session, the CLI wins (harness and model).
CLI_SEATS = {'engine_helper': ('.claude-helper', 'C--Users-xxxxx-B4L-Lanes-shared'),
             'engine_helper2': ('.claude-helper', 'C--Users-xxxxx-B4L-agents-engine-helper2'),
             # CLI-LEADS (engine 11-19 12:3xZ): engine and site moved to the CLI (LOGIN_MOVE_1119); the page still said 'claude app,
             # its open app session, waiting' for both from the closed app's session store
             'engine': ('.claude-engine', 'C--Users-xxxxx-Desktop-bull4life-engine-v9'),
             'site': ('.claude-engine', 'C--Users-xxxxx-Desktop-Bull4Life-platform')}
CLI_WORK_S = 600              # a CLI transcript written in the last 10 minutes is a seat at work


CLI_TS_RX = re.compile(r'"timestamp":"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.\d+)?Z"')


def cli_session(name, home=None, now=None):
    """{'age_s', 'model', 'turn_ended', 'sub_age_s'} of the seat's newest CLI transcript, or None.
    LIVE-TRUE-HEADLINE (engine 11-19 14:16Z: site idle since 12:35:12Z read 'working', cli age 81 s): something touches the
    idle transcript's mtime every hour at :15:10 with no new entry, so the age is taken from the newest stamped entry in the
    tail (the line's own top-level timestamp, its last one), the file's mtime only when the tail has no stamp."""
    import calendar
    import glob
    spec = CLI_SEATS.get(name)
    if not spec:
        return None
    d = os.path.join(home or os.path.expanduser('~'), spec[0], 'projects', spec[1])
    try:
        f = max(glob.glob(os.path.join(d, '*.jsonl')), key=os.path.getmtime)
        age = (now or time.time()) - os.path.getmtime(f)
        with open(f, 'rb') as fh:
            fh.seek(max(0, os.path.getsize(f) - 60000))
            tail = fh.read().decode('utf-8', 'replace')
    except (OSError, ValueError):
        return None
    for line in reversed(tail.splitlines()):
        ts = CLI_TS_RX.findall(line)
        if ts:
            age = (now or time.time()) - calendar.timegm(time.strptime(ts[-1], '%Y-%m-%dT%H:%M:%S'))
            break
    # LIVE-TRUE-HEADLINE (engine 11-19 13:21Z: site and engine_helper2 read 'working' 6 min after their turns ended, the
    # title 8 of 11 for 6): the newest TURN entry (queue-operation, permission-mode and the other bookkeeping lines are not
    # turns) says whether the turn ended; a lead whose main turn ended while its subagents still write is still at work
    ended = False
    for line in reversed(tail.splitlines()):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if isinstance(o, dict) and o.get('type') in ('user', 'assistant', 'attachment', 'system'):
            ended = o.get('type') == 'system' and o.get('subtype') in ('turn_duration', 'stop_hook_summary')
            break
    subs = []
    for q in glob.glob(os.path.join(os.path.splitext(f)[0], 'subagents', '**', '*.jsonl'), recursive=True):
        try:
            subs.append(os.path.getmtime(q))
        except OSError:
            pass
    ms = re.findall(r'"model":"(claude-[a-z0-9.-]+)"', tail)
    return {'age_s': age, 'model': ms[-1] if ms else '', 'turn_ended': ended,
            'sub_age_s': (now or time.time()) - max(subs) if subs else None}


def desktop_app_up(procs=None):
    """True while a Claude desktop app process runs (a claude.exe that is not the Claude Code CLI: npm's node_modules or
    the native installer's .local/bin), False when none runs, None when the process list cannot be read.
    `procs` is [(name, exe)] (a test's stand-in; psutil when None)."""
    try:
        if procs is None:
            import psutil
            procs = [(p.info.get('name'), p.info.get('exe')) for p in psutil.process_iter(['name', 'exe'])]
        for name, exe in procs:
            e = str(exe or '').replace('\\', '/').lower()
            if str(name or '').lower() == 'claude.exe' and '/node_modules/' not in e and '/.local/bin/' not in e:
                return True
        return False
    except Exception:                                    # noqa: BLE001 (unknown: the app record stands, as before)
        return None


def app_overlay(rows, done, app=None, app_up=None):
    """APP-ALIVE (the admin 11-15 ~02:00Z: site "is alive and live in the same app as you and you keep calling her idle"):
    an agent with an open session in the Claude desktop app is alive whatever agent_ctl or the hub heartbeat say; its
    state comes from the app's own record (tools/app_sessions.py). An app agent the other sources lack is added.
    APP-DOWN (engine 11-19 13:3xZ, finding site2-closed-app-shown-up): the page drew site2 'waiting' from an app session
    33 h old while no desktop app ran (agent_ctl: running False, dormant). A session is open only while the app holds it:
    with no app process (`app_up` False; probed on the live read) a record between turns adds nothing and agent_ctl's
    answer stands; a turn within app_sessions.WORKING_S still counts."""
    live = app is None                                   # CLI-SEATS: only the live read looks at the CLI transcripts
    if app is None:
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import app_sessions as AS
            app = AS.alive()
        except Exception:                                # noqa: BLE001 (the other sources still stand)
            app = {}
    by = {r['name']: r for r in rows}
    for name, s in app.items():
        cli = cli_session(name) if live else None
        cli_new = bool(cli) and (s.get('age_s') is None or cli['age_s'] < float(s.get('age_s') or 0))
        if not cli_new and s.get('state') != 'working':
            if app_up is None and live:
                app_up = desktop_app_up()
            if app_up is False:                          # APP-DOWN: the closed app holds no session open
                continue
        r = by.get(name)
        if s.get('state') == 'stopped' and not cli_new:
            continue                                     # LIVE-TRUE-HEADLINE: the app is closed, its old record says nothing
        if r is None:
            r = {'name': name, 'machine': 'laptop', 'harness': '', 'model': '', 'row': '',
                 'done_24h': int((done or {}).get(name) or 0) if done is not None else None,
                 'role': 'lead' if name in ('site', 'site2', 'engine', 'bot') else 'seat'}
            rows.append(r)
            by[name] = r
        if cli_new:
            busy = ((not cli.get('turn_ended') and cli['age_s'] < CLI_WORK_S) or
                    (cli.get('sub_age_s') is not None and cli['sub_age_s'] < CLI_WORK_S))
            # LIVE-TRUE-HEADLINE: the CLI is the newer record, so its idle seat waits (the older app record never decides)
            r.update(state='working' if busy else 'waiting', harness='claude code cli',
                     model=cli['model'] or r.get('model') or '',
                     model_from='its CLI transcript', cli={'age_s': round(cli['age_s']), 'model': cli['model']})
            continue
        rec = {'session': s.get('session'), 'title': s.get('title'), 'age_s': s.get('age_s'), 'model': s.get('model') or ''}
        # PAUSED-STALE-APP (engine 11-19, site2 drawn 'waiting' 33 h after its last act while agent_modes.json had it paused
        # by site and agent_ctl read it dormant): app_sessions.alive() calls any unarchived session 'waiting' at any age, so
        # a deliberate pause wins over a session older than STALE_BUSY_S. 'stopped' is not kept: an app lead has no process.
        if r.get('state') == 'paused' and isinstance(s.get('age_s'), (int, float)) and s['age_s'] > STALE_BUSY_S:
            r['app'] = rec
            continue
        r.update(state=s['state'], harness='claude app', model=r.get('model') or s.get('model') or '', app=rec)
    return rows


PROVIDER_LABEL = {'anthropic': 'Claude (Anthropic)', 'openrouter': 'OpenRouter', 'opencode-go': 'OpenCode Go',
                  'alibaba': 'Alibaba (Qwen)', 'nous': 'Nous', 'deepseek': 'DeepSeek', 'orca': 'Orca',
                  'google': 'Google (Gemini)', 'phone': 'the phone seats (free)', 'nvidia': 'NVIDIA (free)',
                  'vercel': 'Vercel AI Gateway (free)'}


def provider_of_seat(a):
    """PROVIDERS-ALL (engine 11-16 14:3xZ): the provider a seat's own model names, or '' - the planets came from the key-named
    call counts only, so OpenRouter (no key name), Claude (never counted) and forge (empty list) had no planet"""
    m, h, n = str(a.get('model') or '').lower(), str(a.get('harness') or '').lower(), str(a.get('name') or '')
    if m.startswith('claude') or h in ('claude app', 'claude'):
        return 'anthropic'
    if m.startswith('opencode-go/') or 'oc_key' in str(a.get('model_key') or '').lower():
        return 'opencode-go'
    if m.endswith(':free') or m.startswith('inclusionai/') or m.startswith('openrouter/'):
        return 'openrouter'
    if 'qwen' in m:
        return 'alibaba'
    if 'gemini' in m or h == 'agy':
        return 'google'
    if h == 'dsh':                                       # forge: DeepSeek through the OpenCode Go plan (seat models: OC_KEY_A1)
        return 'deepseek' if 'deepseek_api' in str(a.get('model_key') or '').lower() else 'opencode-go'
    if h == 'phone' or n.startswith('phone'):
        return 'phone'
    return ''


CLAUDE_HOMES = ('.claude-engine', '.claude-helper', '.claude-site')
CLAUDE_SEAT_OF = (('engine-helper2', 'engine_helper2'), ('engine-helper', 'engine_helper'), ('Lanes-shared', 'engine_helper'),
                  ('bull4life-engine-v9', 'engine'), ('Bull4Life-platform', 'site'))


def claude_calls_hour(now=None, homes=None, tail_bytes=3_000_000, state_dir=None):
    """PROVIDERS-CLAUDE (engine 11-19 06:2xZ, the admin: "CLAUDE not counted"): {seat: model calls in the last hour}.
    LIVE-TRUE claude-calls-lines-tail-nosubagents: read from agent_calls' own Claude record (CLAUDE_STATE, one file per seat:
    each distinct call and its first time, sub-agents included), read only, so this fallback cannot drift from the calls
    file's count. engine/live-true: the record is used while one was written in the last 15 min (or `state_dir` is named);
    otherwise (no record, or `homes` named) the transcripts themselves are read: only one written in the last hour, only its
    last tail_bytes. LIVE-TRUE-HEADLINE (engine 11-19): that read takes the subagents' transcripts (<session>/subagents/**)
    too, and a call is one unique id per seat (agent_calls._claude_call: the requestId, else the message.id), as
    tools/agent_calls.py counts it."""
    import glob
    import agent_calls as AC
    now = time.time() if now is None else now
    if homes is None:
        recs = glob.glob(os.path.join(state_dir or AC.CLAUDE_STATE, '*_CLAUDE_*.json'))
        fresh = [p for p in recs if state_dir or now - os.path.getmtime(p) <= 900]
        if fresh:
            out = {}
            for p in fresh:
                seat = os.path.basename(p).rsplit('_CLAUDE_', 1)[0]
                try:
                    reqs = (json.load(open(p, encoding='utf-8')) or {}).get('reqs') or {}
                except (OSError, ValueError, AttributeError):
                    continue
                out[seat] = out.get(seat, 0) + sum(1 for v in reqs.values() if isinstance(v, list) and v and now - 3600 <= v[0] <= now)
            return out
    out, ids = {}, {}
    for home in homes or [os.path.join(os.path.expanduser('~'), h) for h in CLAUDE_HOMES]:
        for f in glob.glob(os.path.join(home, 'projects', '*', '**', '*.jsonl'), recursive=True):
            try:
                if os.path.basename(f) == 'journal.jsonl' or now - os.path.getmtime(f) > 3600:
                    continue
                proj = os.path.relpath(f, os.path.join(home, 'projects')).split(os.sep)[0]
                seat = next((s_ for k, s_ in CLAUDE_SEAT_OF if k in proj), None)
                if not seat:
                    continue
                with open(f, 'rb') as fh:
                    fh.seek(max(0, os.path.getsize(f) - tail_bytes))
                    data = fh.read()
            except OSError:
                continue
            n, seen = 0, ids.setdefault(seat, set())
            for line in data.splitlines():
                c = AC._claude_line(line)
                if c is None or not (now - 3600 <= c[0] <= now) or c[1] in seen:
                    continue
                seen.add(c[1])
                n += 1
            out[seat] = out.get(seat, 0) + n
    return out


_PHONE_DOOR = {'at': None, 'why': '', 'stale_s': None}    # the phones' door read: when it last answered, and why this round did not


def _age_text(sec):
    """'45 s' / '12 min' / '3.2 h': an age in words, for a row that shows a count read a while ago"""
    sec = int(sec or 0)
    return '%d s' % sec if sec < 60 else ('%d min' % (sec // 60) if sec < 5400 else '%.1f h' % (sec / 3600.0))


def _phone_calls_last(why, path=None):
    """the phones' last good door counts from W_PHONE_LAST, with the age of that read; None (not counted, never 0) when there is none"""
    global _PHONE_DOOR
    try:
        with open(path or W_PHONE_LAST, encoding='utf-8') as f:
            d = json.load(f)
        age = max(0.0, time.time() - float(d.get('at') or 0))
        calls = {str(k): int(v or 0) for k, v in (d.get('calls') or {}).items()}
    except Exception:                                   # noqa: BLE001 (no last good read: the phone provider is not counted)
        _PHONE_DOOR = {'at': None, 'why': why, 'stale_s': None}
        return None
    _PHONE_DOOR = {'at': d.get('at'), 'why': why, 'stale_s': int(age)}
    return calls


def phone_calls_hour(rank=None):
    """PROVIDERS-PHONE (engine 11-19, site's pointer): {phone: model calls in the last hour} from site's
    model-rank.json calls[model].by_phone_1h (the phones' door counts, a rolling hour every 15 min).
    A FAILED READ IS NOT A ZERO (AUDIT-M23 + AUDIT-M27, forge 11-21, rows t_2611201559258ace60 / t_26112015592794fa43): this answered
    {} when the hub read failed, and providers_block counts a PROVIDER whose source is not None as counted - so the page read 'phone: 0
    calls this hour', a measured 0 for a read that never happened, and every failed round served the phones block empty, so the history
    the page keeps lost up to 23 h of the phones' calls. Now the last good read is served WITH ITS AGE (o['stale_s'], named in
    calls_from), and with no last good read the answer is None: the provider says 'not counted', which is the truth."""
    global _PHONE_DOOR
    if rank is None:
        try:
            body = (_hub().call('/api/artifacts/read?rel=site/current/data/model-rank.json') or {}).get('body')
        except Exception as e:                          # noqa: BLE001 (a failed read: the last good answer, with its age)
            return _phone_calls_last('the hub read failed: %s' % str(e)[:80])
        if not str(body or '').strip():                 # an empty body is a MISSING artifact, not a measured zero
            return _phone_calls_last('the hub gave model-rank.json with an empty body')
        try:
            rank = json.loads(body)
        except ValueError as e:
            return _phone_calls_last('model-rank.json is not JSON (%s)' % str(e)[:60])
        if not isinstance(rank, dict):                  # a null or list body is a MISSING artifact, not a measured zero (CODEX-VERIFY 12-06)
            return _phone_calls_last('model-rank.json is not an object (%s)' % type(rank).__name__)
    out = {}
    for v in (rank.get('calls') or {}).values():
        for ph, n in ((v or {}).get('by_phone_1h') or {}).items():
            out[ph] = out.get(ph, 0) + int(n or 0)
    _PHONE_DOOR = {'at': time.time(), 'why': '', 'stale_s': None}
    try:                                                # the next round that cannot read serves these, never a 0
        with open(W_PHONE_LAST, 'w', encoding='utf-8') as f:
            json.dump({'at': _PHONE_DOOR['at'], 'calls': out}, f)
    except OSError:
        pass
    return out


def fleet_calls(providers, hours=None):
    """FLEET-CALLS (engine 11-19 06:5xZ, measured): the page's headline read '446 model calls by the fleet this hour' from
    agent_calls alone, while the Providers block of the same data.js counted Claude 993 and the phone seats 396 more. The
    headline is now the sum of every COUNTED provider, with its parts; a provider with seats but no count is named in
    'uncounted', never added as 0. {total, parts: [[label, calls]], uncounted: [label], window, window_text} or None when
    nothing is counted.
    LIVE-TRUE-HEADLINE (engine 11-19 13:39Z): the headline said 'in the last hour' over the clock hour in progress for every
    seat and a rolling hour for the phones. A part counts the rolling 60 min when its provider has it (window '60 min':
    the calls file's last_60m, the phones' door counts, the Claude transcripts).
    LIVE-TRUE fleet-calls-window-mislabel (11-19 14:0xZ): a part with no rolling count but a last FULL clock hour
    (calls_last_hour, from agent_calls) gives that hour, named from hours (agent_calls' own hour keys), never the hour in
    progress (4 min at 14:04Z: 53 shown, 633 made in 13:00-14:00Z). 'window' is '60 min', 'full hour' or 'mixed';
    'window_text' says each part's window in words."""
    parts, unc, ws = [], [], {}
    h = str((hours or [])[-2]) if len(hours or []) >= 2 else ''
    full_w = ('the hour %s:00-%02d:00Z' % (h[11:13], (int(h[11:13]) + 1) % 24) if re.match(r'^\d{4}-\d\d-\d\dT\d\d$', h)
              else 'the last full clock hour')
    for o in providers or []:
        if o.get('counted') and o.get('calls_hour') is not None:
            lab = o.get('label') or o.get('provider')
            if o.get('window') == '60 min' or (o.get('calls_last_hour') is None and o.get('calls_from')):
                w, n = '60 min', o['calls_hour']
            elif o.get('calls_last_hour') is not None:
                w, n = full_w, o['calls_last_hour']
            else:
                w, n = o.get('window') or 'the hour in progress', o['calls_hour']
            parts.append([lab, int(n)])
            ws.setdefault(w, []).append(lab)
        else:
            unc.append(o.get('label') or o.get('provider'))
    if not parts:
        return None
    parts.sort(key=lambda kv: -kv[1])
    say = lambda w: 'the last 60 min' if w == '60 min' else w      # noqa: E731
    if list(ws) == ['60 min']:
        win, text = '60 min', 'in the last 60 min'
    elif list(ws) == [full_w]:
        win, text = 'full hour', 'in ' + full_w
    elif full_w in ws:
        win, text = 'mixed', 'in %s (%s)' % (full_w, '; '.join('%s: %s' % (', '.join(str(x) for x in ls), say(w))
                                                               for w, ls in ws.items() if w != full_w))
    else:
        win, text = 'mixed', 'in mixed windows (' + '; '.join(
            '%s: %s' % (say(w), ', '.join(str(x) for x in ls)) for w, ls in ws.items()) + ')'
    return {'total': sum(n for _, n in parts), 'parts': parts, 'uncounted': unc, 'window': win, 'window_text': text}


def providers_block(agents, calls, phone_calls=None, claude_calls=None):
    """[{provider, label, seats, working, models, calls_hour, counted}] for every provider an UP seat uses (working, waiting
    or unreachable), joined with the call counts where they exist (agent_calls.agents[].providers / this_hour). A provider
    with seats but no counted calls says calls_hour None and counted False - never a 0 that looks measured."""
    out = {}
    counted, last = {}, {}
    unsplit_now, unsplit_last = {}, {}
    for c in (calls or {}).get('agents') or []:
        bp = c.get('by_provider')
        if not isinstance(bp, dict):
            # engine/live-true: a row with no split counts its hour once (under its first provider), but the seat still
            # used each provider it lists, so it sits on each of them (how much on each is not known)
            nm0 = _seat_current(c.get('agent'))
            if int(c.get('this_hour') or 0) > 0 or int(c.get('last_60m') or 0) > 0:
                unsplit_now.setdefault(nm0, set()).update(c.get('providers') or [])
            if int(c.get('last_hour') or 0) > 0:
                unsplit_last.setdefault(nm0, set()).update(c.get('providers') or [])
        for i, pv in enumerate(c.get('providers') or []):
            # PROVIDERS-NAMES (engine 11-16 15:1xZ): the call counts name seats by their internal id (opencode1, orion),
            # the agents by their star name (polaris, orion) - unmapped, nous, orca and deepseek vanished and every
            # counted provider read 0 calls on the served page
            # PROVIDERS-TRUTH: the agent's calls through THIS provider, not its total. FLEET-CALLS-ONCE (live-true 11-19,
            # measured 14:26Z: fleet_calls 315, the seats 238) and fleet-calls-double-count (forge's 92 OpenCode Go calls also
            # read as DeepSeek 92: 184 for 92): a provider the split leaves out had none of its calls, and with no split at
            # all the seat's hour goes once, under its first provider - never its whole hour on each
            own = (bp.get(pv) or {}) if isinstance(bp, dict) else ({} if i else c)
            # LIVE-TRUE-HEADLINE: the rolling 60 min when the calls file has it, else the clock hour in progress (named so)
            w = own.get('last_60m')
            counted.setdefault(pv, {})[_seat_current(c.get('agent'))] = int(own.get('this_hour') or 0) if w is None else int(w)
            last.setdefault(pv, {})[_seat_current(c.get('agent'))] = int(own.get('last_hour') or 0)
    up = set()
    for a in agents or []:
        if a.get('state') not in ('working', 'waiting', 'unreachable') or a.get('retired'):
            continue
        n = a.get('name')
        up.add(n)
        # LIVE-TRUE deepseek-planet-double-count (engine 11-19 13:3xZ) and forge-calls-double-counted (11-19): every provider
        # of the agent's 24 h took the seat, so forge (all calls on OC_KEY_A1 since 00Z, its DeepSeek key 0) lit DEEPSEEK as
        # '1 working' (DeepSeek 0 in the headline). A seat sits on the providers it calls this hour, else last hour, else its
        # own route; the 24 h list only when none of them names one.
        provs = (set(pv for pv, ags in counted.items() if ags.get(n, 0) > 0) | unsplit_now.get(n, set())
                 or set(pv for pv, ags in last.items() if ags.get(n, 0) > 0) | unsplit_last.get(n, set())
                 or {provider_of_seat(a)} - {''} or set(pv for pv, ags in counted.items() if n in ags))
        for pv in provs:
            if not pv:
                continue
            o = out.setdefault(pv, {'provider': pv, 'label': PROVIDER_LABEL.get(pv, pv), 'seats': [], 'working': 0,
                                    'models': [], 'calls_hour': None, 'calls_last_hour': None, 'counted': False,
                                    'at': (calls or {}).get('at')})
            o['seats'].append(a.get('name'))
            o['working'] += a.get('state') == 'working'
            if a.get('model') and a['model'] not in o['models']:
                o['models'].append(a['model'])
    hour_w = 'the hour since %s:00Z' % str((((calls or {}).get('hours') or [''])[-1]))[11:13]
    for pv, o in out.items():
        own = phone_calls if pv == 'phone' else claude_calls if pv == 'anthropic' else None
        if own is not None and pv not in counted:
            o['counted'] = True
            o['window'] = '60 min'                       # both own sources count a rolling hour
            if pv == 'phone':
                # PHONE-PLANET (engine 11-21, the admin: "the planets ... why some stuff there show 0?"): the phones' door
                # counts are by PHONE ('phone_honor': 202) and the planet's seats are SEATS ('phone_honor·2'..'·5'), so
                # the sum by seat name read 0 while 10 seats answered 249 calls in the hour. Each phone counts once.
                o['calls_hour'] = sum(int(own.get(ph) or 0) for ph in sorted({str(sn).split('·')[0] for sn in o['seats']}))
            else:
                o['calls_hour'] = sum(int(own.get(sn) or 0) for sn in o['seats'])
            o['calls_from'] = ('the phones\' door counts (site model-rank.json by_phone_1h)' if pv == 'phone'
                               else 'each Claude seat\'s own transcript, model calls in the last hour')
            if pv == 'phone' and _PHONE_DOOR.get('stale_s') is not None:
                # AUDIT-M23/M27 (forge 11-21): the count is the LAST GOOD read, and it says so on the row it feeds
                o['stale_s'] = int(_PHONE_DOOR['stale_s'])
                o['calls_from'] = ('the phones\' door counts (site model-rank.json by_phone_1h): the last good read, %s old - %s'
                                   % (_age_text(o['stale_s']), _PHONE_DOOR.get('why') or 'not read this round'))
            continue
        if pv in counted:
            o['counted'] = True
            o['window'] = '60 min' if (calls or {}).get('last_60m') else hour_w
            o['calls_hour'] = sum(v for k, v in counted[pv].items() if k in o['seats'])
            # PROVIDERS-AT (site 18:16Z): the last FULL hour is the steadier number; 'at' is the call counts' own read time
            # (every UP seat: one that moved off this provider this hour still made its last-hour calls here)
            o['calls_last_hour'] = sum(v for k, v in (last.get(pv) or {}).items() if k in up)
    return sorted(out.values(), key=lambda o: (-o['working'], -len(o['seats']), o['provider']))


STATION_CARD = re.compile(r'\bRSI-CARD\b')
STATION_CHECK = re.compile(r'\bFREE-(REVIEW|MUTATE|PLANTS)\b')


def stations_block(doing, more, rsi, now=None):
    """LIVE-STATIONS (engine 11-16 14:4xZ, the admin: "so many 0 on the live ,,,, all of those are dead info no one
    update"): the scene's three stations read loop v1/v2 and the runner rooms (d.pipe, d.loop2, d.room_health), all
    retired 11-14/15, so they drew 0 forever. Their live sources: THE LOOP = the RSI study cards on the board (open now,
    done today); CODE CHECK = the free fleet's reviews, mutation runs and plants (doing now, done today); TESTING = the
    GPU hunt rounds and fresh-account reads of the RSI meter (24 h). Each part carries the time it was read."""
    now = time.time() if now is None else now
    last_h = lambda r: (_epoch_of(r.get('done_at')) or 0) >= now - 3600   # noqa: E731 (LIVE-TRUE: done in the last hour, not the day's mean)
    todo, done = (more or {}).get('todo') or [], (more or {}).get('done') or []
    t = lambda r, rx: bool(rx.search(str(r.get('title') or '')))   # noqa: E731
    at = _iso((more or {}).get('at')) if (more or {}).get('at') else None
    cards_open = sum(t(r, STATION_CARD) for r in todo) + sum(t(r, STATION_CARD) for r in doing or [])
    cards_done = sum(t(r, STATION_CARD) for r in done)
    capped = bool((more or {}).get('done_capped'))       # the done walk could not finish: today is a floor
    chk_doing = sum(t(r, STATION_CHECK) for r in doing or [])
    chk_done = sum(t(r, STATION_CHECK) for r in done)
    rs = rsi or {}
    hunt, gate = rs.get('hunt') or {}, rs.get('gate') or {}
    return {'at': _w_utc(now),
            'loop': {'cards_open': cards_open, 'cards_done_today': cards_done, 'cards_done_h': sum(t(r, STATION_CARD) and last_h(r) for r in done),
                     'capped': capped, 'at': at, 'what': 'RSI study cards on the board: open (todo + taken) now, done in the last hour, done today'},
            'check': {'doing': chk_doing, 'done_today': chk_done, 'done_h': sum(t(r, STATION_CHECK) and last_h(r) for r in done), 'capped': capped, 'at': at,
                      'what': "the free fleet's reviews, mutation runs and plants: taken now, done in the last hour, done today"},
            'test': {'hunts_24h': hunt.get('finished'), 'finalist_reads_24h': gate.get('gpu_gate_reads'), 'fresh_reads_24h': gate.get('fresh_reads'),
                     'fresh_confirmed_24h': gate.get('fresh_confirmed'), 'at': rs.get('at'),
                     'what': 'GPU hunt rounds and fresh-account reads in 24 h (the RSI meter)'}}


SHIP_ROLES = (('forge', 'the mother ship'), ('engine', 'leads the free fleet'))   # forge first: the mother ship


def world_ships(agents):
    """engine and forge as ships, each with its row now; site, site2 and bot run as named nodes in agents"""
    by = {a.get('name'): a for a in agents or []}
    out = []
    for name, role in SHIP_ROLES:
        a = by.get(name) or {}
        row = a.get('row')
        out.append({'name': name, 'role': role, 'row': row if row is not None else ''})
    return out


def world_rsi(now=None, meter=None):
    """the RSI loop from the laptop: the meter itself (the keys the page's rsiHead() reads: last_h, limit_h, explore,
    hunt, gate, implant, waiting, stalls, hours, at), the batches running and read, the arms waiting and the meter's
    three lines. `meter` is the meter main() already built (a dict, used as it is: rsi_build calls a callable, and
    passing it the dict was the world's "'dict' object is not callable" of 11-15) or a test's callable."""
    m = dict(meter) if isinstance(meter, dict) else rsi_build(meter=meter)
    try:
        import rsi_meter as RM
        # LIVE-FRESH: the page's meter carries None for a part moved to rsi.paused; the meter's lines read zeros there, and
        # the explore line names the paused part instead of an old count
        safe = json.loads(json.dumps(m))
        ex = safe.get('explore') if isinstance(safe.get('explore'), dict) else {}
        for k, v in (('harvest', {}), ('arms_waiting', 0), ('arms_next_round', 0), ('loop2', {'ideas': 0, 'posted': 0})):
            if k in ex and ex[k] is None:
                ex[k] = v
        for sec, k in (('hunt', 'loop2_rounds'), ('gate', 'loop2_holdout_reads')):
            if isinstance(safe.get(sec), dict) and k in safe[sec] and safe[sec][k] is None:
                safe[sec][k] = 0
        lines = RM.lines(safe)
        if m.get('paused_line'):
            lines = ['explore  %s study cards queued on the board; %s' % (ex.get('cards_queued'), m['paused_line'])
                     if ln.strip().startswith('explore') else ln for ln in lines]
    except Exception:                                    # noqa: BLE001 (the counts below still stand)
        lines = []
    def pick(label):
        for ln in lines:
            if ln.strip().startswith(label):
                return ln.strip()[len(label):].strip()
        return ''
    batches = ((_w_json(W_LOOP2, {}) or {}).get('batches') or {})
    since = (now or time.time()) - 86400
    return dict(m, batches_running=sum(1 for b in batches.values() if (b or {}).get('state') == 'running'),
                batches_read_24h=sum(1 for b in batches.values()
                                     if (b or {}).get('state') == 'read' and _w_epoch((b or {}).get('at')) >= since),
                arms_waiting=int(((m.get('explore') or {}).get('arms_waiting')) or 0),
                meter={'explore': pick('explore'), 'hunt': pick('hunt'), 'gate': pick('gate')})


W_AGENTS_LAST = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'world_agents_last.json')


def phone_seat_agents(agents, machines):
    """PHONE-SEAT-ROCKETS (engine 11-20, the admin 13:2xZ: "you dont count the free fleet on the phone as rockets"): each
    phone runs five seats at once, but the scene seated each phone as ONE agent, so ten workers drew two pads. Every phone
    seat is now an agent of its own on the phone's towers: the phone's own row stands for its seat 1, and seats 2..n are
    added as '<phone>·<n>' (machine 'phone', the phone's model). A working seat holds its newest card's words and is at
    work since the oldest card its phone closed in the window, so it flies; a waiting seat waits on its pad; a down
    phone's seats are not seated. Changes `agents` in place."""
    by = {a.get('name'): a for a in agents if isinstance(a, dict)}
    for m in machines or []:
        parent = by.get(m.get('id'))
        seats = m.get('seats') if isinstance(m, dict) else None
        if not parent or parent.get('machine') != 'phone' or not isinstance(seats, list):
            continue
        for i, seat in enumerate(seats):
            st = seat.get('state')
            if st not in ('working', 'waiting'):
                continue
            on = st == 'working' and bool(seat.get('row'))
            words = row_words(seat.get('row')) if on else ''
            fields = {'row': seat.get('row') or '' if on else '', 'row_title': words,
                      'row_since': m.get('work_since') if on else None}
            if i == 0:
                parent.update(fields)
                continue
            name = '%s·%d' % (m['id'], i + 1)
            if name in by:
                continue
            a = dict(name=name, machine='phone', harness=parent.get('harness') or 'phone', model=parent.get('model') or '',
                     state=st, role='seat', seat_of=m['id'], retired=False, done_24h=0, row_idle=False, **fields)
            agents.append(a)
            by[name] = a
    return agents


def apply_records(agents, machines, now=None, reg=None, ctl=None, rows=None, rs=None):
    """LIVE-AGES step 3 (row t_261119144312ed2ff8; the admin 11-16 RECORD-FIRST "you still dont know who is live and who is idle",
    11-19 SELF-IDLE "it show bot agent working and i am not sure she is"): the eight agents the goal names read working / waiting /
    down from their OWN record (tools/agent_records.py), never the hub's word. a['rec'] carries the true word; a['state'] keeps
    the old words (down -> stopped) so registry_sync, the publisher and site's towers read it as before; state_from='record'.
    A name the world does not list gets a minimal row; each phone machine gets its rec and its seats' states. Changes in place."""
    import agent_records as AR
    now = time.time() if now is None else float(now)
    rs = rs or AR.record_state
    reg = _REG.get('v') if reg is None else reg
    by_reg = {str(r.get('id') or r.get('name') or ''): r for r in (reg or []) if isinstance(r, dict)}
    ctl_up = {}
    for c in (ctl if ctl is not None else []) or []:
        if isinstance(c, dict) and c.get('name') and c.get('running') in (True, False):
            ctl_up[str(c['name'])] = c['running']
    if rows is None:
        # PHONE-SEATS-SEEN (engine 11-20, the admin read the page 13:0xZ: no free-fleet rockets; landed-audit M22): this ran
        # inside world_build, BEFORE the round's board_more() read (the 'stations' step), so today's closed cards were never
        # here and every phone seat read 'waiting, no card in 15 min' while the phones closed 221 [TEXT] cards (114 + 107,
        # the newest at 13:06Z) - their cards are closed under the phone's name, never claimed. The board is read here
        # (one cached read a round either way); a failed read leaves what the cache holds.
        try:
            doing = board_doing()
        except Exception:                                # noqa: BLE001 (the cache's rows, as before)
            doing = _BOARD.get('doing') or []
        try:
            more = board_more(now=now)
        except Exception:                                # noqa: BLE001
            more = _BOARD.get('more') or {}
        rows = list(doing or []) + list(((more or {}).get('done')) or [])
    mach = {str(m.get('id')): m for m in machines or [] if isinstance(m, dict)}
    by_name = {a.get('name'): a for a in agents if isinstance(a, dict)}
    for n in AR.NAMES:
        kind = AR.RECORDS[n][0]
        if kind == 'registry' and n not in by_reg:
            continue                                     # no registry read this round: the bot keeps its row as built
        m = mach.get(n)
        seen = None
        if m is not None:
            t = _w_epoch(m.get('seen_at')) if m.get('seen_at') else None
            seen = int(max(0, now - t)) if t else None
        try:
            rec = rs(n, now=now, proc_up=ctl_up.get(n), reg=by_reg.get(n), presence_s=seen,
                     board_rows=rows, seats=len((m or {}).get('seats') or []) or None)
        except Exception as e:                           # noqa: BLE001 (an unreadable record is said on the row, never a guess)
            rec = {'state': 'down', 'record': '', 'at': None, 'age_s': None, 'why': 'record not readable: %s' % type(e).__name__,
                   'unreadable': True}
        a = by_name.get(n)
        if a is None:
            a = {'name': n, 'machine': 'phone' if kind == 'phone' else ('box' if kind == 'registry' else 'laptop'),
                 'harness': {'claude': 'claude', 'dsh': 'dsh', 'hermes': 'hermes', 'opencode': 'opencode', 'registry': 'server',
                             'phone': 'phone'}[kind]}
            agents.append(a)
            by_name[n] = a
        a['rec'] = rec
        a['state'] = AR.OLD_WORD[rec['state']]
        a['state_from'] = 'record'
        if m is not None and kind == 'phone':
            m['rec'] = {k: v for k, v in rec.items() if k != 'seats'}
            if rec['state'] == 'down':
                m['state'] = 'down'
            # PHONE-SEATS-SEEN: a phone's cards are closed within a minute and never left claimed, so seat_rows found no
            # row for any seat and seats_working stayed 0. A working seat carries the card its phone closed most recently
            # (newest first, one a seat, closed in the last 15 min) so the scene flies it on a named card, and the counts
            # follow the seats' own states.
            fresh = sorted((t for t in rows or [] if t.get('assignee') == n and str(t.get('status')) == 'done'
                            and now - (_w_epoch(t.get('done_at')) or 0) <= AR.CLAIM_WORK_S),
                           key=lambda t: str(t.get('done_at') or ''), reverse=True)
            for i, seat in enumerate(m.get('seats') or []):
                if i < len(rec.get('seats') or []):
                    seat['state'] = rec['seats'][i]['state']
                    seat['why'] = rec['seats'][i]['why']
                if seat.get('state') == 'working' and not seat.get('row') and i < len(fresh):
                    seat['row'] = str(fresh[i].get('title') or '')[:120]
                    seat['row_id'] = fresh[i].get('id') or ''
            if fresh:
                m['work_since'] = fresh[-1].get('done_at')   # the oldest card closed in the window: at work since
            busy = sum(1 for seat in m.get('seats') or [] if seat.get('state') == 'working')
            m['seats_working'], m['seats_waiting'] = busy, len(m.get('seats') or []) - busy
    return agents


def _records_for(src):
    """the records pass world_build runs: the one a caller hands ('records'), none when a test plants the agents itself, else
    apply_records. RECORDS-LIVE (engine_helper2 11-19 16:4xZ, measured on the public page: all eight read 'no record read'): the
    live round calls world_build(src={'rsi': ...}), so 'any src means a test' turned the records off in the live feed."""
    src = src or {}
    if 'records' in src:
        return src['records']
    return None if 'agents' in src else apply_records


# MODEL-SCORES-FEED (engine 13:5xZ, row t_261124134546368a78; the admin: "your agent list missing the scores"): each seat
# carries its model's score from our bench (data/model_value.json, the tables of engine/current/data/model-value.md) and the
# picks for its work; a seat whose model is not a pick is flagged. The model string is matched on its last path segment,
# case blind (opencode-go/deepseek-v4.1-flash -> deepseek-v4.1-flash). Bench numbers are read with their own key (11-class,
# 14-class, 6-defect): a score is never compared across keys by this code.
MODEL_VALUE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'model_value.json')


def model_key(model):
    """a seat's model string as the table's id: its last path segment, lower case ('' for none).
    MODEL-KEY-PLAIN (engine 11-28, the admin 9:51 AM local: "some agent dont say there model + ... add the score of the ai
    models by our table"): the world's strings carry decorations - ' (opencode-go)', ' (its backup)', ' (Codex, Plus)',
    ', effort max', ' · last ran 269 h ago' - and the table's ids keep ':free', so only 1 of 25 seats matched (forge).
    Both sides are read without them."""
    s = re.split(r'\s+·\s+', str(model or '').strip())[0]
    s = re.split(r',\s*effort\b', s, flags=re.I)[0]
    s = re.sub(r'\s*\([^)]*\)', '', s)
    s = s.rsplit('/', 1)[-1].strip().lower()
    return re.sub(r':free$', '', s)


def load_model_value(path=None):
    """{id: entry} from data/model_value.json; {} when the file is not readable (the seats then say 'unknown model')"""
    try:
        with open(path or MODEL_VALUE, encoding='utf-8') as f:
            doc = json.load(f)
        return {model_key(e.get('id')): e for e in doc.get('models') or [] if isinstance(e, dict) and e.get('id')}
    except (OSError, ValueError, AttributeError, TypeError):
        return {}


def add_model_scores(agents, mv=None):
    """MODEL-SCORES-FEED: every seat gets model_score (its bench text, or None), model_pick (its picks, a list) and
    model_flag ('not a pick' | 'unknown model' | 'no model read' | None). -> how many seats matched a table entry"""
    mv = load_model_value() if mv is None else mv
    matched = 0
    for a in agents or []:
        key = model_key(a.get('model'))
        e = mv.get(key) if key else None
        if not key:
            a.update(model_score=None, model_pick=[], model_flag='no model read', model_score_k=None, model_score_word='no model read')
            continue
        if e is None:
            a.update(model_score=None, model_pick=[], model_flag='unknown model', model_score_k=None, model_score_word='not scored')
            continue
        matched += 1
        b = e.get('bench') or {}
        score = '%s/%s (%s)' % (b.get('matched'), b.get('of'), b.get('bank') or 'key') if b else None
        pick = list(e.get('pick') or [])
        flag = None if pick else 'not a pick'
        # CODEX-VERIFY (14:24Z): a model with any pick passed a seat whose work its picks do not name. The seat's work is known
        # only from its row title: a review or verify row needs a pick that names review or verify.
        if pick and seat_work(a) == 'review' and not any(re.search(r'review|verify', p, re.I) for p in pick):
            flag = 'not a pick for its work'
        # SCORE-K (engine 11-28, the admin's YES to "size = our table's model score"): the page sizes a rocket by
        # model_score_k (0..1, matched / of on the model's own bench) and prints model_score_word; a model with no bench
        # reads 'not scored'. Banks differ (11-class, 14-class, 6-defect), so the word names the bank.
        try:
            k = round(float(b.get('matched')) / float(b.get('of')), 3) if b and float(b.get('of') or 0) > 0 else None
        except (TypeError, ValueError):
            k = None
        a.update(model_score=score, model_pick=pick, model_flag=flag, model_score_k=k,
                 model_score_word=('%s/%s on the %s' % (b.get('matched'), b.get('of'), b.get('bank') or 'key')) if k is not None else 'not scored')
    return matched


MODEL_SCORES_STAMP = os.path.join(HERE, '.model_scores_phone')
MODEL_SCORES_EVERY_S = 6 * 3600                      # an unchanged table is sent again after 6 h, so 'at' never ages past it


LOOP2_STATE = os.path.join(os.path.expanduser('~'), 'engine_loop', 'loop2', 'state.json')
QUALITY_WINDOW_H = 24


def _quality_block(c):
    """MODEL-QUALITY-FEED: one pj_by_model / pj_by_seat entry as the phone reads it; None when it has no answers"""
    if not isinstance(c, dict) or not c.get('answered'):
        return None
    pa, pc = c.get('plants_answered') or 0, c.get('plants_caught') or 0
    ca, cp = c.get('clean_answered') or 0, c.get('clean_passed') or 0
    ag, dg = c.get('pairs_agree') or 0, c.get('pairs_disagree') or 0
    return {'answered': c['answered'], 'plant_acc': round(pc / pa, 3) if pa else None,
            'clean_pass': round(cp / ca, 3) if ca else None,
            'agree_share': round(ag / (ag + dg), 3) if ag + dg else None, 'window_h': QUALITY_WINDOW_H}


def load_loop2_state(path=None):
    """{} when the loop2 state file does not read (read only)"""
    try:
        with open(path or LOOP2_STATE, encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def model_scores_body(mv=None, now=None, state=None):
    """MODEL-SCORES-PHONE (site 94609, 12-03 3:5x PM local: the phone app's 'Models and their speed' bars show names and
    answers but no score, and a phone's scoped token reads only phone_runner/): the model table as the phone reads it.
    -> {schema, at, models: {short name: {score 'matched/of' | None, bank, k 0..1 | None, pick [..], flag}}}; the short name
    is the table id's last path part with ':free' and '-free' dropped (the names the phones' seats print)."""
    mv = load_model_value() if mv is None else mv
    state = load_loop2_state() if state is None else state
    qual = {k: _quality_block(v) for k, v in (state.get('pj_by_model') or {}).items()}
    models = {}
    for key, e in sorted((mv or {}).items()):
        if not key or not isinstance(e, dict):
            continue
        b = e.get('bench') or {}
        try:
            k = round(float(b.get('matched')) / float(b.get('of')), 3) if b and float(b.get('of') or 0) > 0 else None
        except (TypeError, ValueError):
            k = None
        pick = [str(p) for p in (e.get('pick') or [])]
        models[re.sub(r'-free$', '', key)] = {
            'score': '%s/%s' % (b.get('matched'), b.get('of')) if k is not None else None,
            'bank': (b.get('bank') or 'key') if k is not None else None, 'k': k, 'pick': pick,
            'flag': None if pick else 'not a pick',
            'quality': qual.get(re.sub(r'-free$', '', key))}
    return {'schema': 'b4l.model_scores/1', 'at': _iso(time.time() if now is None else now), 'models': models}


def phone_judge_bodies(state=None, now=None):
    """{phone: {schema 'b4l.phone_judge/1', at, phone, seats: {'seat:model': {seat, model, + the quality fields}}}} from the
    loop2 state's pj_by_seat; only seats of a phone (name 'phone_*') go out"""
    state = load_loop2_state() if state is None else state
    out = {}
    for key, c in sorted((state.get('pj_by_seat') or {}).items()):
        q = _quality_block(c)
        seat = str((c or {}).get('seat') or '')
        if q is None or not seat.startswith('phone_'):
            continue
        q.update(model=c.get('model') or 'unknown', answered=c['answered'], with_call=c.get('with_call') or 0)
        out.setdefault(seat, {'schema': 'b4l.phone_judge/1', 'at': _iso(time.time() if now is None else now),
                              'phone': seat, 'seats': {}})['seats'][key] = q
    return out


def publish_model_scores(factory=None, body=None, stamp=MODEL_SCORES_STAMP, now=None, state=None):
    """the body above to phone_runner/current/data/model-scores.json with the phone identity's own client (phone_compute's
    hub_for: its token is read by NAME, never printed); sent when the models changed or the last send is 6 h old"""
    body = body if body is not None else model_scores_body(now=now)
    if not body.get('models'):
        return 'no model table'
    if factory is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import phone_compute as PC
        factory = PC.hub_for
    res = _publish_scores_only(factory, body, stamp, now)
    j = publish_phone_judge(factory, stamp, now, state)      # the judge files go out whether or not the model table changed
    return res + (j if j != '; judge files: unchanged' else '')


def _publish_scores_only(factory, body, stamp, now):
    import hashlib
    sig = hashlib.sha1(json.dumps(body['models'], sort_keys=True).encode('utf-8')).hexdigest()
    t = time.time() if now is None else now
    try:
        old = open(stamp, encoding='utf-8').read().strip()
        if old == sig and t - os.path.getmtime(stamp) < MODEL_SCORES_EVERY_S:
            return 'unchanged'
    except OSError:
        pass
    r = factory('phone_runner').call('/api/artifacts', {
        'slug': 'model-scores', 'type': 'data', 'ext': 'json', 'history': False,
        'title': 'Our model table for the phone app: each model\'s score on our bench and its picks',
        'body': json.dumps(body, indent=1, sort_keys=True)})
    with open(stamp, 'w', encoding='utf-8') as f:
        f.write(sig)
    return 'published %d models (%s)' % (len(body['models']), (r.get('rel') if isinstance(r, dict) else None) or 'sent')


def publish_phone_judge(factory, stamp, now=None, state=None):
    """MODEL-QUALITY-FEED: judge-<phone>.json per phone under phone_runner/, each with its own stamp (the same dedupe or 6 h)"""
    import hashlib
    t = time.time() if now is None else now
    sent = []
    for phone, jb in phone_judge_bodies(state, now).items():
        sig = hashlib.sha1(json.dumps(jb['seats'], sort_keys=True).encode('utf-8')).hexdigest()
        st_path = '%s_judge_%s' % (stamp, re.sub(r'\W', '_', phone))
        try:
            if open(st_path, encoding='utf-8').read().strip() == sig and t - os.path.getmtime(st_path) < MODEL_SCORES_EVERY_S:
                continue
        except OSError:
            pass
        factory('phone_runner').call('/api/artifacts', {
            'slug': 'judge-' + phone, 'type': 'data', 'ext': 'json', 'history': False,
            'title': 'Judged quality of the answers of %s in the last %d h, per seat and model' % (phone, QUALITY_WINDOW_H),
            'body': json.dumps(jb, indent=1, sort_keys=True)})
        with open(st_path, 'w', encoding='utf-8') as f:
            f.write(sig)
        sent.append(phone)
    return '; judge files: %s' % (', '.join(sent) or 'unchanged')


def seat_work(a):
    """the work a seat is doing, from its row title: 'review' for a review or verify row, else '' (not known)"""
    text = str(a.get('row_title') or a.get('row') or '')
    return 'review' if re.search(r'review|verify', text, re.I) else ''


def copy_model_fields(machines, agents):
    """CODEX-VERIFY (14:24Z): a machine's seat records are built before the score step, so each takes its agent's fields by name"""
    by = {a.get('name'): a for a in agents or [] if isinstance(a, dict)}
    for m in machines or []:
        for s in (m.get('seats') or []) if isinstance(m, dict) else []:
            a = by.get(s.get('agent')) if isinstance(s, dict) else None
            if a is not None:
                s.update({k: a.get(k) for k in ('model_score', 'model_pick', 'model_flag')})


# TABLE-ROSTER (engine 12-08, gate G3 part C): the flat roster of loop-live (world.agents, world.phones, the phone machines,
# the fleet room) is drawn from the ONE table (tools/agent_table.py, agent_table.json), so the Command Center counts what
# the census counts. Additive and guarded: a missing, old (over 40 min) or empty table changes nothing. GitHub workers are
# not added as agents (the runner rows already carry them); the table's count rides in world.table_census.
TABLE_ROSTER_MAX_AGE_S = 40 * 60


def table_roster(path=None, now=None):
    """The table's worker rows, or None when the table is missing, not ours, empty or older than TABLE_ROSTER_MAX_AGE_S."""
    now = time.time() if now is None else now
    try:
        t = json.load(open(path or AGENT_TABLE, encoding='utf-8'))
        at = _epoch_of(t.get('at'))
        ws = t.get('workers')
        if not str(t.get('schema') or '').startswith('b4l.agent_table') or not isinstance(ws, list) or not ws:
            return None
        if at is None or now - at > TABLE_ROSTER_MAX_AGE_S:
            return None
        return [w for w in ws if isinstance(w, dict) and w.get('id')]
    except (OSError, ValueError, TypeError, AttributeError):
        return None


def _table_model(w):
    """The table decorates a model ('glm-5.4 (opencode-go) - last ran 12-03'); the feed's field is the bare name."""
    return str(w.get('model') or '').split(' \u00b7 ')[0].strip()


def _table_state(w):
    return 'working' if str(w.get('state') or '') == 'working' else 'waiting'


def apply_table_roster(agents, machines, phone_ids, roster):
    """Overlay the table on the world's flat roster (in place). Returns (phone_ids, census). Phone devices and their seats
    and the free seats are added when missing and given a model when empty; nothing that exists is renamed or removed."""
    by = {a.get('name'): a for a in agents if isinstance(a, dict)}
    mach = {m.get('id'): m for m in machines if isinstance(m, dict)}
    devs, census = [], {}
    for w in roster or []:
        cls = str(w.get('class') or '')
        c = census.setdefault(cls, {'n': 0, 'working': 0})
        c['n'] += 1
        c['working'] += 1 if _table_state(w) == 'working' else 0
        if cls == 'phone_seat' and w.get('up'):
            c['up'] = c.get('up', 0) + 1
        wid, model = str(w.get('id')), _table_model(w)
        if cls == 'phone_seat':
            m = re.match(r'^(phone_[a-z0-9]+)_s(\d+)$', wid)
            if not m:
                continue
            dev, n = m.group(1), int(m.group(2))
            if dev not in devs:
                devs.append(dev)
            name = dev if n == 1 else '%s\u00b7%d' % (dev, n)
            a = by.get(name)
            if a is None:
                a = dict(name=name, machine='phone', harness=w.get('harness') or 'phone', model=model, state=_table_state(w),
                         role='seat', retired=False, done_24h=0, row_idle=False, row='', row_title='', row_since=None)
                if n > 1:
                    a['seat_of'] = dev
                agents.append(a)
                by[name] = a
            elif not a.get('model') and model:
                a['model'] = model
            md = mach.get(dev)
            if md is None:
                md = {'id': dev, 'seats': []}
                machines.append(md)
                mach[dev] = md
            if isinstance(md.get('seats'), list) and not any(s.get('seat') == n for s in md['seats'] if isinstance(s, dict)):
                md['seats'].append({'seat': n, 'agent': name, 'row': '', 'state': _table_state(w)})
        elif cls == 'free_seat':
            a = by.get(wid)
            if a is None:
                a = dict(name=wid, machine='laptop', harness=w.get('harness') or '', model=model, state=_table_state(w),
                         role='seat', retired=False, done_24h=0, row_idle=False, row='', row_title='', row_since=None)
                agents.append(a)
                by[wid] = a
            elif not a.get('model') and model:
                a['model'] = model
    if census:      # the same shape as agent_table.census_of: per class n and working, plus the total
        census['total'] = {'n': sum(c['n'] for c in census.values()), 'working': sum(c['working'] for c in census.values())}
    return (sorted(set(phone_ids or []) | set(devs)) if devs else list(phone_ids or [])), census




def world_build(now=None, src=None, agents_cache=None):
    """ONE world: each source guarded in its own place, so a source that cannot be read says so THERE and the rest still
    writes (the plant: an unreadable phone must not blank the laptop or the agents)."""
    src = src or {}

    import threading
    fns = {'laptop': world_laptop, 'phone': world_phone, 'phones': world_phones, 'agents': world_agents,
           'rsi': world_rsi, 'runners': world_runners}       # GH-FLEET: the burst's runner jobs (world_runners)
    res = {}

    def run(name):
        try:
            res[name] = (src.get(name) or fns[name])(now)
        except Exception as e:                           # noqa: BLE001
            res[name] = {'error': '%s: not readable (%s)' % (name, str(e)[:120] or e.__class__.__name__)}
    ths = {n: threading.Thread(target=run, args=(n,), daemon=True) for n in fns}
    for th in ths.values():
        th.start()
    end = time.time() + W_SRC_S                          # one shared cap: the sources run side by side, not in a row

    def got(name):
        ths[name].join(max(0.0, end - time.time()))
        if name not in res:                              # still running: this source alone is marked, the world still writes
            return {'error': '%s: not readable (no answer in %d s)' % (name, W_SRC_S)}
        return res[name]

    lap, phs = got('laptop'), got('phones')
    if not isinstance(phs, list) or not phs:             # LIVE-TRUST-A: no presence is said, not guessed - the ONE
        ph = got('phone')                                # machine the guard describes stands, and phones_error says why
        machines = [dict({'id': 'laptop'}, **lap), dict({'id': 'phone'}, **ph)]
        phones_err = (phs.get('error') if isinstance(phs, dict) else '') or 'phones: no presence reported'
        phone_ids = []
    else:
        machines, phones_err = [dict({'id': 'laptop'}, **lap)] + phs, ''
        phone_ids = [m.get('id') for m in phs]
    agents = got('agents')
    rec_fn = _records_for(src)                          # LIVE-AGES step 3
    cache = agents_cache or W_AGENTS_LAST
    agents_at = None
    if isinstance(agents, dict):                         # AGENTS-LAST (site 11-15 07:3xZ): an unreadable agent table keeps the LAST GOOD
        agents_err, agents = agents.get('error'), []     # list with its own age, never an empty page; the error stays beside it
        try:
            last = json.load(open(cache, encoding='utf-8'))
            if not str(last.get('at') or '').startswith('1970'):     # CACHE-SAFE: a test's clock is never the last good
                agents, agents_at = list(last.get('agents') or []), last.get('at')
        except (OSError, ValueError):
            pass
    else:
        agents_err = ''
        # CACHE-SAFE (engine 11-16 17:5xZ): the selftest called world_build with now=1000 and no agents_cache, so every
        # landing that ran it overwrote the LIVE cache with {at: 1970-01-01, agents: []}; when the agents read then timed
        # out under load, the page drew 0 agents, 0 providers and empty machines (site 17:38Z). An empty list is never
        # written as the last good, and a test's clock (now < 2026) never touches the real file.
        try:
            if not agents or (now is not None and now < 1.7e9 and cache == W_AGENTS_LAST):
                raise ValueError('not a last good to keep')
            tmp = cache + '.tmp'
            json.dump({'at': _w_utc(now), 'agents': agents}, open(tmp, 'w', encoding='utf-8'))
            _safe_replace(tmp, cache)
        except (OSError, TypeError, ValueError):
            pass
    # the phone's seats are the agents that run ON it: one source, so a seat and its row never disagree. LIVE-TRUST-A:
    # each phone machine keeps the seats its OWN presence reported; this fills only a machine that has none (the guard's
    # single-machine fallback), and the phones' own seat agents are named by their own row.
    on = [a for a in agents if a.get('machine') == 'phone']
    on = [a for a in on if a.get('name') != 'phone'] or on            # the runner itself is no seat when its seats are listed
    for m in machines:
        if m.get('id') in ('laptop', 'box'):
            continue
        if isinstance(m.get('seats'), list) and not m.get('seats'):
            m['seats'] = [{'seat': i + 1, 'agent': a.get('name'), 'row': a.get('row') or ''}
                          for i, a in enumerate(on)]
    if rec_fn is not None:                               # LIVE-AGES step 3: the eight agents from their own records
        try:
            if rec_fn is apply_records:
                apply_records(agents, machines, now, ctl=world_agent_ctl(now))
            else:
                rec_fn(agents, machines, now)
        except Exception as e:                           # noqa: BLE001 (the world still writes; the log names it)
            print('agent records: failed: %s' % str(e)[:120], flush=True)
        try:
            phone_seat_agents(agents, machines)
        except Exception as e:                           # noqa: BLE001
            print('phone seats: failed: %s' % str(e)[:120], flush=True)
    # TABLE-ROSTER (engine 12-08): the flat roster follows the one table (src['table'] for tests; the real file only on a real clock)
    table_census = None
    try:
        roster = src['table'] if 'table' in src else (table_roster(now=now) if (now is None or now >= 1.7e9) else None)
        if roster:
            phone_ids, table_census = apply_table_roster(agents, machines, phone_ids, roster)
    except Exception as e:                               # noqa: BLE001
        print('table roster: failed: %s' % str(e)[:120], flush=True)
    # GH-FLEET (engine 12-07): the burst's runner jobs on the new org join the agents, kind 'runner' - one entry per job in
    # progress, its agents counted on it. Added after the last-good cache above: an old copy never carries an old runner.
    rn, runners_err = got('runners'), ''
    if isinstance(rn, list):
        agents.extend(a for a in rn if isinstance(a, dict))
    elif isinstance(rn, dict):
        runners_err = str(rn.get('error') or 'runners: not readable')
    # BOX-MACHINE (engine 11-16 14:4xZ, the admin: "you missing cludia"): the fund box (Vultr) runs the live bot and its
    # Claude agent; the page drew the laptop and the phone only. Its state is the bot seat's own (no box read from here).
    on_box = [a for a in agents if a.get('harness') == 'server' or a.get('name') == 'bot' or a.get('machine') in ('box', 'vultr')]
    machines.append({'id': 'box', 'label': 'the fund box (Vultr)', 'what': 'the live bot and its Claude agent',
                     'up': any(a.get('state') in ('working', 'waiting', 'unreachable') for a in on_box),
                     'seats': [{'seat': i + 1, 'agent': a.get('name'), 'row': a.get('row') or '', 'state': a.get('state')}
                               for i, a in enumerate(on_box)]})
    add_model_scores(agents)                         # MODEL-SCORES-FEED: each seat's score and pick
    copy_model_fields(machines, agents)              # the machine seats take the same fields (CODEX-VERIFY)
    out = {'schema': WORLD_SCHEMA, 'at': _w_utc(now), 'machines': machines, 'agents': agents,
           'phones': phone_ids,                           # LIVE-TRUST-A: which machines are phones, by their own names (the
           'ships': world_ships(agents), 'rsi': got('rsi'), 'retired': list(RETIRED)}   # layer keys its cards on this)
    if table_census:
        out['table_census'] = table_census
    if runners_err:
        out['runners_error'] = runners_err
    if agents_err:
        out['agents_error'] = agents_err
        if agents_at:
            out['agents_at'] = agents_at
    if phones_err:                                       # no phone presence this minute: the page says so, beside the
        out['phones_error'] = phones_err                 # ONE guard machine it still draws (never two invented phones)
    return out


# LIVE-FEED-GOALS (engine 11-15, row t_261115181803c947a1; site's LIVE_V2_PLAN part B). The admin 18:1xZ on the live page:
# "it dont show how much the agent working since it took it start"; "99.1%? what is it? real goal? of the free fleet? ...
# what about the goal and tasks of the engine/site/bot/mutual? about counts?". The fields site draws At work and the hero
# from (the contract):
#   world.agents[]: machine ('laptop' | 'phone' | 'fund box'), row_since (ISO claim time of the agent's current board row,
#     or None; row_since_why when the board was not readable), row_title (that row's title in words: no row id, no [Dn]),
#     model (from the agent's own config) and model_from (where it was read: 'opencode.json', 'hermes config.yaml',
#     'registry', 'claude app session', or why none)
#   goals: {at, day, engine, site, bot, shared}, each lead {lead, goal, counts {open, doing, done}, counts_at, now}; goal
#     {id, title, at, source, ...} (engine: GATES.md boxes done/of/pct/open; site and bot: their live hub goal), now
#     {id-free title, since, status} or None; shared the same shape on the LIVE-FULL row and its LIVE-STEP/LIVE-FEED rows
#   goals.fleet_goal: {goal, label, title, number, unit, n, of, what, at, source}, stamped with the fleet_goal section's
#     alive / inputs_at (the meter's inputs), as world.rsi carries the rsi section's
GATES_MD = os.path.join(HOME_, 'B4L', 'agents', 'engine', 'GATES.md')
SHARED_ROW = 't_2611151657033a86e3'                  # LIVE-FULL: the one row site and engine share today
SHARED_STEP = re.compile(r'\bLIVE-(STEP|FEED)')      # its steps (\b: APP-ALIVE-FEED is not one)
LEADS = ('engine', 'site', 'bot')
W_BOARD_S = 6                                        # the board's claimed + running read, inside the world's agents source
W_SEAT_BOARD_S = 2                                   # AUDIT-M21 (row t_261120155923405468, atlas 11-21): the phones' seat
                                                     # read, capped - it rides the 'phones' source AFTER the 12 s devices
                                                     # read, and uncapped a slow hub took the source past W_SRC_S (25 s) and
                                                     # the page lost BOTH phones (LANDED_AUDIT_1120 on 58b2242b, measured)
GOALS_S = 15                                         # the goals section's slice: three board reads and the goals read
ROW_ID = re.compile(r'\bt_[0-9a-f]{12,}\b')
ROW_TAG = re.compile(r'\[D\d+\]')
MODEL_LABEL = re.compile(r'free fleet|^\W*$')        # registry labels that name no model ('free fleet app agent', a lone dash)
FLEET_GOAL_LABEL = {'G2': 'G2: faults the tests catch'}
_BOARD = {}                                          # this round's board reads (main clears it)


def _hub():
    sys.path.insert(0, os.path.join(HOME_, 'B4L_CommandCenter'))
    from cc import Hub
    return Hub('engine')


def _board_why(e):
    return 'board: not readable (%s)' % (str(e)[:80] or e.__class__.__name__)


NET_WORDS = ('getaddrinfo', 'gaierror', 'timed out', 'connection reset', 'connection aborted', 'temporarily unavailable',
             'name or service not known', 'urlopen error')


def once_more(fn, sleep=None):
    """BOARD-RETRY (forge 82669, measured 12:32Z): a resolver blip (gaierror 11001) failed board, board_more and running
    in one round, and the page aged the source as if it had gone stale while the hub answered the same minute. A read that
    fails on the network is tried once more after 2 s; any other failure is raised at once (a real fault stays loud)."""
    try:
        return fn()
    except (Exception, SystemExit) as e:                  # noqa: BLE001
        if not any(w in str(e).lower() for w in NET_WORDS):
            raise
        (sleep or time.sleep)(2)
        return fn()


def board_doing(hub=None):
    """the board's claimed + running rows: ONE read for every agent and every lead, cached for the round.
    WORLD-FAST (engine 11-28; the FEED-CORE-FIRST builder sampled world_build at 5-26 s): three threads asked at once, each
    missed the empty cache and each parsed the whole board snapshot (72 MB then); the first one in reads it, the others wait
    on the lock and take its answer"""
    if 'doing' in _BOARD:
        return _BOARD['doing']
    with _BOARD_LOCK:
        if 'doing' in _BOARD:
            return _BOARD['doing']
        return _board_doing_read(hub)


def _board_doing_read(hub=None):
    """board_doing's read, under _BOARD_LOCK"""
    if hub is None:
        # DOING-SNAPSHOT (engine 11-27, measured: the agents section read 'no answer in 25 s' - world_agents took 17.7 s
        # on a quiet link and 39 s on tonight's Wi-Fi, its hub calls in a row): the claimed and running rows come from the
        # laptop's board snapshot like board_more's (MORE-SNAPSHOT), when it is at most MORE_SNAP_S old; else the hub
        try:
            import board_snapshot as BS
            snap = BS.rows(statuses=('claimed', 'running'), lane=None, max_age_s=MORE_SNAP_S, fallback=lambda: None)
        except Exception:                                # noqa: BLE001 - no snapshot module: the hub read below
            snap = None
        if snap is not None:
            _BOARD['doing'] = list(snap)
            _read('board', True)
            return _BOARD['doing']
    try:
        h = hub or _hub()
        rows = []
        for st in ('claimed', 'running'):
            rows += once_more(lambda st=st: task_pages(h, 'status=%s&limit=300' % st))   # BOARD-PAGES-SWEEP + BOARD-RETRY
    except (Exception, SystemExit) as e:                 # noqa: BLE001 (cc.die raises SystemExit without a token)
        _read('board', False, None, _board_why(e))
        raise RuntimeError(_board_why(e))
    _BOARD['doing'] = rows
    _read('board', True)
    return rows


MORE_SNAP_S = 600
import threading as _threading
_BOARD_LOCK = _threading.Lock()                     # WORLD-FAST: one snapshot parse per round (board_doing)


def snapshot_board(path=None, max_age_s=MORE_SNAP_S):
    """MORE-SNAPSHOT (engine 11-26 4:0x PM local, measured: the live page's agents section read 'no answer in 35 s' -
    world_agents took 52 s, 33.5 s of it in task_pages and 30.8 s in board_more, walking every todo row and today's done
    rows through the hub on a link carrying 15 KB/s): (todo rows, done rows) from the laptop's board snapshot
    (tools/board_snapshot.py, every row, refreshed every minute) when it is at most max_age_s old; None otherwise (then
    the hub walk, as before)."""
    try:
        import board_snapshot as BS
        todo = BS.rows(statuses=('todo',), lane=None, max_age_s=max_age_s, fallback=lambda: None, path=path)
        done = BS.rows(statuses=('done',), lane=None, max_age_s=max_age_s, fallback=lambda: None, path=path)
    except Exception:                                    # noqa: BLE001 - no snapshot module: the hub walk
        return None
    return (todo, done) if todo is not None and done is not None else None


def board_more(hub=None, now=None):
    """the todo rows, the rows done today (UTC) and the LIVE-FULL row, one read each, cached for the round.
    BOARD-PAGES-SWEEP (row t_261118211514f8c956): both reads follow 'next' - todo to the last page, done until a
    page's last row is no longer today (newest first). `done_capped` now means what the page must disclose: the walk
    could NOT finish (a repeated cursor), so today's list may be short; a finished walk makes it False whatever the
    row count - the old one-page read capped every busy day silently."""
    if 'more' in _BOARD:
        return _BOARD['more']
    day = time.strftime('%Y-%m-%d', time.gmtime(now or time.time()))
    fl = {}
    try:
        h = hub or _hub()
        snap = snapshot_board() if hub is None else None   # MORE-SNAPSHOT: the laptop's copy first (no page walk)
        if snap is not None:
            todo, page = snap
        else:
            todo = once_more(lambda: task_pages(h, 'status=todo&limit=1000'))               # BOARD-RETRY
            # LIVE-TRUE-HEADLINE: the hub lists done rows newest-UPDATED first (0 inversions in 12,167 pairs; done_at had
            # 4,198), so the walk stops on the sort key: a page ending on a row done yesterday but touched today stopped it
            page = task_pages(h, 'status=done&limit=1000', flags=fl,
                              stop=lambda p: str(p[-1].get('updated_at') or p[-1].get('done_at') or '9999')[:10] < day)
        shared = (h.call('/api/v2/tasks/' + SHARED_ROW) or {}).get('task') or {}
    except (Exception, SystemExit) as e:                 # noqa: BLE001
        _read('board_more', False, None, _board_why(e))
        raise RuntimeError(_board_why(e))
    done = list({t.get('id') or id(t): t for t in page if str(t.get('done_at') or '')[:10] == day}.values())   # one per row
    out = {'day': day, 'todo': todo, 'done': done, 'shared': shared, 'at': time.time(),
           'done_capped': not fl.get('complete', True)}
    _BOARD['more'] = out
    _read('board_more', True)
    return out


def hub_goals_read(hub=None):
    """the hub's goals (/api/v2/goals, the list list_goals shows)"""
    try:
        got = ((hub or _hub()).call('/api/v2/goals') or {}).get('goals') or []
    except (Exception, SystemExit) as e:                 # noqa: BLE001
        why = 'hub goals: not readable (%s)' % (str(e)[:80] or e.__class__.__name__)
        _read('hub_goals', False, None, why)
        raise RuntimeError(why)
    _read('hub_goals', True)
    return got


def row_claimed(t):
    """when the agent TOOK the row: claimed_at (claim.at moves on every renew_claim, so it is only the fallback)"""
    return (t or {}).get('claimed_at') or ((t or {}).get('claim') or {}).get('at') or None


def row_words(title):
    """a row's title in words: no row id, no [Dn] difficulty tag"""
    s = ROW_TAG.sub(' ', ROW_ID.sub(' ', str(title or '')))
    s = re.sub(r'\s+([:,;])', r'\1', re.sub(r'\s+', ' ', s)).strip(' :-,;')
    return s[:140]


def _lease_live(t, now=None):
    """CLAIM-TIMER: a row's lease runs - claim.until in the future and the board does not mark it expired"""
    c = t.get('claim') or {}
    until = _w_epoch(c.get('until') or '')
    return bool(until) and until > (now or time.time()) and not c.get('expired')


def done_today(now=None):
    """the board's rows closed today (board_more's one cached read a round), or what the cache holds when it fails"""
    try:
        return (board_more(now=now) or {}).get('done') or []
    except Exception:                                    # noqa: BLE001
        return ((_BOARD.get('more') or {}).get('done')) or []


HELD_AFTER_S = 2 * 3600   # HELD-NOT-CURRENT: a claim younger than this is current (a lead closes stale rows while it works)


def not_held(name, row, more):
    """HELD-NOT-CURRENT for the goal cards and engine's At work row (goals.<lead>.now): the row, or None when the lead
    closed a row after claiming it (it holds it, it does not work it). `more` is board_more()'s answer (its 'done')."""
    return None if row and moved_on(name, row, (more or {}).get('done') or []) else row


def moved_on(name, row, done):
    """HELD-NOT-CURRENT: True when the agent has left `row`: nothing happened on it for HELD_AFTER_S (its own last activity:
    the claim or updated_at, which moves with every note) and the agent closed another row after that. A row it still
    writes notes on is current, however many rows it closes beside it (engine_helper2 11-20: a mutation run in the
    background, notes every 30-60 min, while it closed 13 other rows)."""
    last = max(_w_epoch(row_claimed(row)) or 0, _w_epoch(row.get('updated_at')) or 0)
    if not last or time.time() - last < HELD_AFTER_S:
        return False
    return any(t.get('assignee') == name and t.get('id') != row.get('id') and (_w_epoch(t.get('done_at')) or 0) > last
               for t in done or [])


_CLAIM_START = {}


def claim_start(row, hub=None):
    """CLAIM-START (engine 11-20, engine_helper2's ANSWER): when the holder took the row THIS time. The hub keeps claimed_at
    from an earlier claim after the row went back to todo (FREE-MUTATE: claimed_at 11-19 18:17Z, but its events say
    'claimed' 11-20 11:31:03Z), so a timer from claimed_at read 21 h for 4 h of work. A claim under HELD_AFTER_S old is
    taken as it is; an older one is read from the row's own events (newest 'claimed'), once per row and update."""
    at = row_claimed(row)
    if not row or not at or time.time() - (_w_epoch(at) or 0) < HELD_AFTER_S:
        return at
    key = (row.get('id'), row.get('updated_at'))
    if key not in _CLAIM_START:
        try:
            h = hub or _hub()
            ev = ((h.call('/api/v2/tasks/%s' % row.get('id')) or {}).get('task') or {}).get('events') or []
            took = [str(e.get('at')) for e in ev if isinstance(e, dict) and e.get('kind') == 'claimed' and e.get('at')]
            _CLAIM_START[key] = max(took + [str(at)])
        except (Exception, SystemExit):                  # noqa: BLE001 (the board's own claimed_at, as before)
            _CLAIM_START[key] = at
    return _CLAIM_START[key]


def current_row(name, doing, hint=''):
    """the agent's current row among the claimed + running rows assigned to it: the one its own task words name (a row id),
    else its running row, else its claim; the newest claim among those. LIVE-TRUTH-4: a row the lead itself made in its own
    lane and set claimed counts as its own even when the board wrote no assignee (engine's three claimed rows had none, and
    its card read 'now on no board row' while it held them)"""
    mine = [t for t in doing or [] if t.get('assignee') == name or
            (not t.get('assignee') and t.get('created_by') == name and str(t.get('lane') or '') == name)]
    if not mine:
        return None
    ids = set(ROW_ID.findall(str(hint or '')))
    pool = [t for t in mine if t.get('id') in ids] or [t for t in mine if t.get('status') == 'running'] or mine
    return max(pool, key=lambda t: _w_epoch(row_claimed(t)))


def hermes_model(path):
    """model.default of a Hermes config.yaml, and no other value of the file (it holds keys)"""
    try:
        with open(path, encoding='utf-8') as f:
            text = f.read()
    except OSError:
        return ''
    try:
        import yaml
    except ImportError:                                  # no PyYAML: the one line under `model:`
        m = re.search(r'^model:[ \t]*\n(?:[ \t]+.*\n)*?[ \t]+default:[ \t]*["\']?([^"\'\n#]+)', text, re.M)
        return m.group(1).strip() if m else ''
    try:
        m = (yaml.safe_load(text) or {}).get('model')
    except Exception:                                    # noqa: BLE001 (a broken file names no model)
        return ''
    if isinstance(m, dict):
        return str(m.get('default') or '').strip()
    return m.strip() if isinstance(m, str) else ''


MODEL_AT = {}               # PAUSED-DATE: {name: 'at' of the store record agent_model last read for it}


def agent_model(name, reg_model='', oc_home=None, hermes_home=None):
    """(model, source): the agent's TRUE model - MODEL-TRUTH-2: the seat's own STORE first (the model that answered its
    last turn, tools/last_model.py), then an OpenCode seat's opencode.json 'model', then a Hermes router's config.yaml
    model.default (a wish, not a fact: only when its store holds no session), else the registry's model (the Claude
    agents' own record). A registry label that names no model ('free fleet app agent') is never shown: the model is ''
    and the source says why."""
    if LM is not None:
        try:
            rec = LM.last_model(name, oc_home=oc_home, hermes_home=hermes_home)
            if rec.get('model'):
                route = (' (%s)' % rec['route']) if rec.get('route') else ''
                MODEL_AT[str(name)] = rec.get('at') or ''   # PAUSED-DATE: when that last turn ran (world_agents)
                # PAUSED-MODEL-AGE: the store's own 'its backup' marker (the seat fell off its default) is kept
                return rec['model'] + (' (its backup)' if rec.get('backup') else '') + route, rec['source']
        except Exception:                                # noqa: BLE001 (a store read never blanks the page)
            pass
    oc = os.path.join(oc_home or OC_HOME, str(name), 'opencode.json')
    if os.path.isfile(oc):
        try:
            with open(oc, encoding='utf-8') as f:
                m = str((json.load(f) or {}).get('model') or '').strip()
            if m:
                return m, 'opencode.json'
        except (OSError, ValueError):
            pass
    hc = os.path.join(hermes_home or HERMES_HOME, str(name), 'config.yaml')
    if os.path.isfile(hc):
        m = hermes_model(hc)
        if m:
            return m, 'hermes config.yaml'
    rm = str(reg_model or '').strip()
    if rm and not MODEL_LABEL.search(rm):
        return rm, 'registry'
    if PHONE_SEAT.match(str(name)):
        return '', 'not readable here: the phone keeps its own model chain'
    return '', 'no config read; the registry names no model (%s)' % (rm or 'empty')


def lead_owns(lead, t):
    """a lead's row: its lane, or assigned to it, or (site, bot) its own fleet - every row's fleet is 'engine' else"""
    return t.get('lane') == lead or t.get('assignee') == lead or (lead != 'engine' and t.get('fleet') == lead)


def _counts(rows3, keep):
    todo, doing, done = rows3
    return {'open': sum(1 for t in todo if keep(t)), 'doing': sum(1 for t in doing if keep(t)),
            'done': sum(1 for t in done if keep(t))}


def _now_row(t):
    return {'title': row_words(t.get('title')), 'since': row_claimed(t), 'status': t.get('status'),
            'by': t.get('assignee')} if t else None


def engine_gates(path=None, mtime=os.path.getmtime):
    """engine's goal: GATES.md, its `- [x]` boxes of all `- [` boxes, and the open boxes' ids"""
    p = path or GATES_MD
    with open(p, encoding='utf-8') as f:
        text = f.read()
    boxes = re.findall(r'^[ \t]*- \[(.)\][ \t]+(\S+)', text, re.M)
    done = sum(1 for b, _ in boxes if b in 'xX')
    head = next((ln.lstrip('#').strip() for ln in text.splitlines() if ln.startswith('#')), 'engine gates')
    return {'id': 'GATES', 'title': head[:200], 'done': done, 'of': len(boxes),
            'pct': round(100.0 * done / len(boxes), 1) if boxes else None,
            'open': [i for b, i in boxes if b not in 'xX'], 'at': _iso(mtime(p)), 'source': 'GATES.md (~/B4L/agents/engine)'}


def lead_goal(lead, goals):
    """a lead's live hub goal: its active goal (owner = the lead) updated last"""
    mine = [g for g in goals or [] if g.get('owner') == lead and g.get('status') == 'active']
    if not mine:
        return {'id': None, 'title': '', 'why': 'no active hub goal with owner %s' % lead, 'source': 'hub /api/v2/goals'}
    g = max(mine, key=lambda g: str(g.get('updated') or ''))
    ms = [m for m in g.get('milestones') or [] if m.get('status') != 'dropped']
    return {'id': g.get('id'), 'title': str(g.get('title') or '')[:200], 'progress': g.get('progress'),
            'milestones_done': sum(1 for m in ms if m.get('status') == 'done'), 'milestones': len(ms),
            'at': g.get('updated'), 'source': 'hub /api/v2/goals'}


def _val(x, read):
    """a stand-in value, a callable to call, or None: the real read"""
    return read() if x is None else (x() if callable(x) else x)


def goals_block(now=None, doing=None, more=None, hub_goals=None, gates_path=None, mtime=os.path.getmtime, fleet_doc=None):
    """the hero's goals: engine, site, bot and shared, each with its goal, its rows' counts today and the row it is on
    now. Each read is guarded in its place: a part that cannot be read says why there, and the rest still builds."""
    errs = {}

    def get(name, x, read):
        try:
            return _val(x, read)
        except Exception as e:                           # noqa: BLE001
            errs[name] = str(e)[:160] or e.__class__.__name__
            return None
    dg = get('doing', doing, board_doing)
    mo = get('more', more, lambda: board_more(now=now))
    hg = get('hub_goals', hub_goals, hub_goals_read)
    day = (mo or {}).get('day') or time.strftime('%Y-%m-%d', time.gmtime(now or time.time()))
    rows3 = ((mo or {}).get('todo') or [], dg or [], (mo or {}).get('done') or [])
    board_at = _iso((mo or {}).get('at')) if mo and mo.get('at') else None
    board_why = '; '.join(errs[k] for k in ('doing', 'more') if k in errs)
    out = {'at': _w_utc(now), 'day': day, 'counts_what': 'open = todo; doing = claimed or running; done = done today (UTC '
           'day); a lead\'s rows = its lane, assigned to it, or its fleet (site, bot)'}
    for lead in LEADS:
        if lead == 'engine':
            try:
                goal = engine_gates(gates_path, mtime)
            except (OSError, ValueError) as e:
                goal = {'id': 'GATES', 'why': 'GATES.md: not readable (%s)' % str(e)[:80], 'source': 'GATES.md'}
        else:
            goal = lead_goal(lead, hg) if hg is not None else {'id': None, 'why': errs.get('hub_goals'),
                                                               'source': 'hub /api/v2/goals'}
        d = {'lead': lead, 'goal': goal, 'counts': None if board_why else _counts(rows3, lambda t, L=lead: lead_owns(L, t)),
             'counts_at': board_at, 'now': _now_row(not_held(lead, current_row(lead, dg), mo)) if dg is not None else None}
        if board_why:
            d['why'] = board_why
        out[lead] = d
    sh = (mo or {}).get('shared') or {}
    step = lambda t: (SHARED_STEP.search(str(t.get('title') or '')) or SHARED_ROW in (t.get('depends_on') or [])) \
        and t.get('id') != SHARED_ROW                    # noqa: E731
    steps_doing = [t for t in dg or [] if step(t)]
    out['shared'] = {'lead': 'shared', 'goal': {'id': SHARED_ROW, 'title': row_words(sh.get('title')), 'status': sh.get('status'),
                                                'by': sh.get('assignee'), 'done_at': sh.get('done_at'),
                                                'at': sh.get('updated_at') or sh.get('done_at'),
                                                'source': 'hub board row LIVE-FULL and its LIVE-STEP / LIVE-FEED rows'},
                     'counts': None if board_why else _counts(rows3, step), 'counts_at': board_at,
                     'now': _now_row(max(steps_doing, key=lambda t: _w_epoch(row_claimed(t)))) if steps_doing else None}
    if board_why:
        out['shared']['why'] = board_why
    # DEAD-GOALS (engine 11-16 13:2xZ, the admin: "why you show me dead goals? ... the goal info is deleted so why it is
    # still on my page?"): a shared row that is closed is no goal; the card leaves the page with it
    if str(sh.get('status') or '') in ('done', 'void'):
        out.pop('shared', None)
    # the free fleet's goal is the admin's 11-14 goal, the engine's gates (GATES.md, read this round): G2 counted faults
    # the old accounts' GitHub runners tried, and those are off since 11-14, so its 99.1 % could only stand still
    eg = (out.get('engine') or {}).get('goal') or {}
    if eg.get('of') and eg.get('done') == eg.get('of'):
        # GOAL-HONEST (engine 11-21 05:3xZ, the admin: "the goal 100 %? for real? your endless task can reach 100 %?"):
        # GATES.md's 31 of 31 boxes are a finished goal, and the crown drew it as OUR GOAL 100 % for days. The RSI loop has
        # no percent: its outcome is a better strategy reaching the bot. The crown carries that instead - days since the
        # last ship, read from the ship log - which resets on every ship and grows while nothing reaches the bot.
        out['fleet_goal'] = sg = last_ship_goal(now)
        if out.get('engine') is not None and sg.get('number') is not None:
            # the ENGINE lead card drew the same finished goal ('GATES 31/31'); it carries the loop's outcome as its status
            out['engine']['goal'] = {'id': 'SHIPS', 'title': 'better strategies live on the bot: %s' % sg['what'],
                                     'status': '%s days since a ship' % sg['number'], 'source': sg['source'], 'at': sg['at']}
        if out.get('engine') is not None:
            sc = lead_score(now)                              # SCORECARD-JOB: the lead's own score under its goal
            if sc:
                out['engine']['score'] = sc
            vt = vitals_line(now)                             # VITALS-PAGE: the system's health under the same goal
            if vt:
                out['engine']['vitals'] = vt
            sl = superleader_line(now)                        # SUPERLEADER-CHECK: the master goal, read by code
            if sl:
                out['engine']['superleader'] = sl
    elif eg.get('of') is not None and not eg.get('why'):   # capella M-2: GATES read (even with 0 boxes) is the goal
        out['fleet_goal'] = {'goal': 'GATES', 'label': 'the engine goal', 'title': eg.get('title') or '',
                             'number': eg.get('pct'), 'unit': '%', 'n': eg.get('done'), 'of': eg.get('of'),
                             'what': 'gates met; open: %s' % ', '.join(eg.get('open') or []) if eg.get('open') else 'gates met',
                             'at': eg.get('at'), 'source': eg.get('source') or 'GATES.md'}
    elif fleet_doc is not None:                          # GATES.md unreadable this round: the G2 meter, marked as before
        try:
            out['fleet_goal'] = fleet_goal_now(fleet_doc)
        except (TypeError, ValueError) as e:
            out['fleet_goal'] = {'why': 'fleet_goal: not readable (%s)' % str(e)[:80], 'source': 'fleet_goal'}
    if mo and mo.get('done_capped'):
        out['done_capped'] = True
    return out


LEAD_SCORE = os.path.join(HOME_, 'B4L', 'agents', 'engine', 'lead_score.json')
LEAD_SCORE_MAX_S = 3 * 3600
VITALS = os.path.join(HOME_, 'B4L', 'agents', 'engine', 'vitals.jsonl')
WORK_TREE = os.path.join(HOME_, 'B4L', 'agents', 'engine', 'work_tree.json')
WORK_TREE_MAX_S = 2 * 3600


def work_tree_block(now=None, path=None):
    """WORK-TREE-PAGE (engine 11-22, the admin: "i dont see worktrees or work flow or evolving tree"): the work tree
    (tools/work_tree.py, job work_tree) for the page's tree section - the goal, each criterion with the changes made for it
    and the judge's verdicts, engine's open rows, the worktrees in flight by owner. An old or unreadable tree says so."""
    import calendar
    now = time.time() if now is None else now
    try:
        with open(path or WORK_TREE, encoding='utf-8') as f:
            t = json.load(f)
        age = now - calendar.timegm(time.strptime(str(t['at']), '%Y-%m-%dT%H:%M:%SZ'))
    except (OSError, ValueError, KeyError, TypeError) as e:
        return {'error': 'work_tree.json: not readable (%s)' % str(e)[:80]}
    if age > WORK_TREE_MAX_S:
        return {'error': 'work_tree.json is %.1f h old (the work_tree job writes it every 30 min)' % (age / 3600.0), 'at': t.get('at')}
    return t
SL_MEASURES = os.path.join(HOME_, 'B4L', 'agents', 'engine', 'sl_measures.json')


def superleader_line(now=None, path=None):
    """SL-18-NOT-SUPERLEADER (engine 12-10): the SuperLeader's reading on the ENGINE card is its four measures (breakthrough,
    improves itself, needs the admin less, multiplies the fleet) from ~/B4L/agents/engine/sl_measures.json (tools/sl_measures.py),
    never the 18 upkeep checks of superleader.json. None when the record is missing, unreadable or older than LEAD_SCORE_MAX_S."""
    import calendar
    now = time.time() if now is None else now
    try:
        with open(path or SL_MEASURES, encoding='utf-8') as f:
            d = json.load(f)
        at = calendar.timegm(time.strptime(str(d['at']), '%Y-%m-%dT%H:%M:%SZ'))
        if now - at > LEAD_SCORE_MAX_S:
            return None
        ms, parts = [], []
        for m in d.get('measures') or []:
            if not isinstance(m, dict) or m.get('this_week') is None:
                continue
            v, unit = m['this_week'], m.get('unit')
            val = ('%d' % v) if unit == 'count' else ('%.0f %%' % (100 * v)) if unit == 'share' else ('%.1f h' % v)
            h = m.get('hold') if isinstance(m.get('hold'), dict) else None
            if h and h.get('k') is not None and h.get('n') is not None:
                val += ' (holds %d of %d)' % (int(h['k']), int(h['n']))
            ms.append({'name': m.get('name'), 'this_week': v, 'last_week': m.get('last_week'), 'unit': unit, 'text': val})
            parts.append('%s %s' % (str(m.get('name')).replace('_', ' '), val))
        if not ms:
            return None
        return {'text': 'SuperLeader measures: ' + '; '.join(parts), 'measures': ms, 'at': d['at'],
                'source': 'tools/sl_measures.py, ~/B4L/agents/engine/sl_measures.json'}
    except (OSError, ValueError, KeyError, TypeError):
        return None


def vitals_line(now=None, path=None):
    """VITALS-PAGE (engine 11-21, SuperLeader 'see all'): the ENGINE card's health line from the newest recorded vitals
    reading (tools/vitals.py, job vitals): how many meters are red, which with their values, and the first red's fix
    path. None when the record is missing or older than LEAD_SCORE_MAX_S: an old reading is not shown as today's."""
    import calendar
    now = time.time() if now is None else now
    try:
        with open(path or VITALS, encoding='utf-8') as f:
            d = json.loads([x for x in f.read().splitlines() if x.strip()][-1])
        at = calendar.timegm(time.strptime(str(d['at']), '%Y-%m-%dT%H:%M:%SZ'))
        if now - at > LEAD_SCORE_MAX_S:
            return None
        ms = [m for m in d.get('meters') or [] if isinstance(m, dict)]
        red = [m for m in ms if m.get('state') == 'RED']
        if not red:
            text = 'vitals: all %d meters green' % len(ms)
        else:
            fix = ''
            try:
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
                import vitals as V
                fix = V.FIX_PATH.get(red[0].get('name'), '')
            except Exception:                                  # noqa: BLE001 - the line stands without its fix path
                pass
            # VITALS-SHORT (engine 11-21, the page at 1707x960): the card shows the reds only; the first red's fix path
            # rides in the tooltip - in the card it ran to 7 lines and cut mid-sentence
            text = 'vitals: %d of %d red - %s' % (
                len(red), len(ms), ', '.join('%s %s' % (m.get('name'), m.get('value')) for m in red[:3]))
            return {'text': text, 'red': len(red), 'of': len(ms), 'at': d['at'], 'fix': fix,
                    'source': 'tools/vitals.py (job vitals), ~/B4L/agents/engine/vitals.jsonl'}
        return {'text': text, 'red': len(red), 'of': len(ms), 'at': d['at'],
                'source': 'tools/vitals.py (job vitals), ~/B4L/agents/engine/vitals.jsonl'}
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        return None


def lead_score(now=None, path=None):
    """SCORECARD-JOB (engine 11-21, SuperLeader part 5): the lead's score line for the ENGINE goal card, from the hourly
    job's file (tools/lead_scorecard.py --out): the admin's corrections today against yesterday, and the overdue
    hand-offs. None when the file is missing or older than LEAD_SCORE_MAX_S: an old score is not shown as today's."""
    import calendar
    now = time.time() if now is None else now
    try:
        with open(path or LEAD_SCORE, encoding='utf-8') as f:
            d = json.load(f)
        at = calendar.timegm(time.strptime(str(d['at']), '%Y-%m-%dT%H:%M:%SZ'))
        if now - at > LEAD_SCORE_MAX_S:
            return None
        return {'text': 'lead score: %d corrections from the admin today (%d yesterday) · %d overdue hand-offs'
                        % (int(d['corrections']), int(d['corrections_yesterday']), int(d['overdue'])),
                'at': d['at'], 'source': 'tools/lead_scorecard.py (job lead_scorecard)'}
    except (OSError, ValueError, KeyError, TypeError):
        return None


def last_ship_goal(now=None, path=None):
    """GOAL-HONEST: {'goal': 'SHIPS', number = days since the newest ship in the ship log (one decimal), what = that ship's
    version and coin}. A ship log that cannot be read is a 'why', never a number."""
    import calendar
    now = time.time() if now is None else now
    p = path or SHIP_LOG
    last = None
    try:
        with open(p, encoding='utf-8') as f:
            for ln in f:
                try:
                    r = json.loads(ln)
                except ValueError:
                    continue
                ts = str(r.get('ts') or '')
                if ts and (last is None or ts > str(last.get('ts'))):
                    last = r
    except OSError as e:
        return {'goal': 'SHIPS', 'label': 'better strategies live', 'why': 'ship log: not readable (%s)' % e,
                'source': 'studies/out/ship_log.jsonl'}
    if not last:
        return {'goal': 'SHIPS', 'label': 'better strategies live', 'why': 'ship log: no ship yet',
                'source': 'studies/out/ship_log.jsonl'}
    ts = str(last['ts'])
    t = calendar.timegm(time.strptime(ts[:16], '%Y-%m-%dT%H:%M'))
    m = re.match(r'(V\d+) (\S+)', str(last.get('go') or ''))
    name = '%s %s' % (m.group(1), m.group(2)) if m else str(last.get('ship') or '')
    return {'goal': 'SHIPS', 'label': 'days since a better strategy went live', 'title': 'better strategies live on the bot',
            'number': round(max(0.0, (now - t) / 86400.0), 1), 'unit': 'days', 'n': None, 'of': None,
            'what': 'last ship %s, %s' % (name, ts[5:].replace('T', ' ')), 'at': ts, 'source': 'studies/out/ship_log.jsonl'}


def fleet_goal_now(doc):
    """the free fleet's CURRENT goal (G2, faults the tests catch) as the hero says it: its number now and n of m, from the
    meter's whole-repo count (fleet_goal.wide: the 99.1 % the page drew with no name), else the engine count. G2 LIVE
    (11-16): when the doc carries `live`, the line also says that the faults TRIED are the runner-era base and what has
    landed since it - so a reader sees which half moves and which half cannot."""
    doc = doc or {}
    w = doc.get('wide') or {}
    lb = doc.get('live') or {}
    if w.get('tried'):
        n, m = int(w.get('caught') or 0) + int(w.get('killed_by_landed') or 0), int(w['tried'])
        what = 'faults our tests catch of the faults tried in %s code files: %s by the old tests, %s more by the %s kill ' \
               'tests the fleet landed' % (w.get('files'), w.get('caught'), w.get('killed_by_landed'), w.get('kill_tests_landed'))
        src = 'fleet_goal.wide (fleet_goal_feed.wide: the whole repo)'
        if lb.get('kill_tests_since_base') is not None:
            what += '; the %s tried are the runner-era base (GitHub off since %s) and %s kill tests have landed since it, ' \
                    'naming %s faults' % (m, GH_OFF_SINCE, lb.get('kill_tests_since_base'), lb.get('faults_since_base'))
            src += ' + fleet_goal_feed.live (the repo: the kill tests landed since the base)'
    else:
        n, m = int(doc.get('caught_now') or 0), int(doc.get('tried_now') or 0)
        what, src = 'engine faults our tests catch of the faults tried', 'fleet_goal caught_now / tried_now (the engine)'
    g = doc.get('goal') or 'G2'
    return {'goal': g, 'label': FLEET_GOAL_LABEL.get(g) or '%s: %s' % (g, doc.get('title') or ''), 'title': doc.get('title'),
            'number': round(100.0 * n / m, 1) if m else None, 'unit': '%', 'n': n, 'of': m, 'what': what,
            'at': doc.get('at'), 'source': src}


# THE CHECKS OF LIVE-LOCAL items 2 and 4, as functions of a module, so the same check runs on this code (green) and on a
# copy of the code it replaces (red): _OldMarks and _OldLand below are those copies, kept as the plants.
LAND_PLANT_LOG = '\n'.join([      # real subjects of 11-14/15 (git log --format=%cI%x09%s)
    '2026-11-15T11:58:38-05:00\tKill G2: 6 faults of load_sweep lines 628-655 (row t_261114180658039eea): one test file catches the catalog gate',
    '2026-11-15T11:40:00-05:00\tkill G2 t_261114181005e88490: test_kill_multi_replay_1044_g6.py catches 6 faults',
    "2026-11-15T11:30:00-05:00\tKILL G2 multi_replay 791-812: one test file catches six faults in main()'s overlay hero walk",
    '2026-11-15T11:20:00-05:00\tpast TRY-3 t_26111418064896dad5: test_past_try_641_647.py catches both faults',
    '2026-11-15T11:10:00-05:00\tRSI-CARD LZ005381: Pisarenko harmonic decomposition layer',
    '2026-11-15T11:00:00-05:00\tlayer: epps_sync',
    "2026-11-15T10:50:00-05:00\tMerge commit '9b3fa3e17304be440bb501897a2b796efc9a154b' into HEAD",
    '2026-11-15T10:40:00-05:00\tShip V21: ENA 3m wide (fresh 24/0)',
    "2026-11-15T10:30:00-05:00\tMerge remote-tracking branch 'origin/master' into opencode2/sweep-size-knob",
    '2026-11-15T10:20:00-05:00\tRSI-CARDS: the feed reads the card ledger',
    '2026-11-15T10:10:00-05:00\tSWEEP-SIZE-KNOB (row t_261115161518408b71): sweep_knobs drops order_usd_t0'])


def check_item2(mod):
    """item 2: a section built now from inputs 31 h old is NOT alive, and it carries inputs_at"""
    now = _epoch_of('2026-11-15T17:00:00Z')
    old = {'orchestrator.log': 31 * 3600, 'orchestrator_state.json': 31 * 3600, 'autopilot_state.json': 31 * 3600}
    data = {'rsi': {'at': '2026-11-15T16:59:30Z', 'hours': 24, 'last_h': {}}}
    _keep = getattr(mod, '_rsi_gh_off', None)            # RSI-TRUE-INPUTS: this check proves the AGE rule, in the GitHub-on
    if _keep is not None:                                # world whose rsi inputs include the orchestrator files
        mod._rsi_gh_off = lambda: False
    try:
        mod.mark_sections(data, now=now, off=True, mtime=lambda p: now - old.get(os.path.basename(p), 60))
    finally:
        if _keep is not None:
            mod._rsi_gh_off = _keep
    r = data['rsi']
    assert r.get('alive') is False, 'rsi reads alive=%r while orchestrator.log is 31 h old' % r.get('alive')
    assert r.get('inputs_at'), 'rsi carries no inputs_at'


def check_item4(mod):
    """item 4: the seats' landing commits count in gain_hours' land rows and in fleet_moves"""
    keys = mod.hour_keys(_epoch_of('2026-11-15T17:30:00Z'))
    landed, commits = mod.land_hours(keys, LAND_PLANT_LOG)
    assert sum(landed) == 4, 'tests landed %d, want 4 (two kill G2, KILL G2, past TRY-3)' % sum(landed)
    assert sum(commits) == 8, 'landing commits %d, want 8 (and RSI-CARD, layer, the lander merge, Ship V)' % sum(commits)
    kinds = {m.get('kind') for m in mod.fleet_moves(log=LAND_PLANT_LOG)}
    want = {'kill', 'past', 'rsi_card', 'layer', 'merge', 'ship'}
    assert want <= kinds, 'fleet_moves kinds %s miss %s' % (sorted(kinds), sorted(want - kinds))


def _task(id_, title, assignee, status, claimed_at, claim_at=None, lane='engine', fleet='engine', done_at=None, depends_on=()):
    """one board row in the hub's real shape (GET /api/v2/tasks, read 11-15 18:2xZ: every key it carries)"""
    return {'id': id_, 'fleet': fleet, 'lane': lane, 'goal_id': '', 'kind': 'build', 'title': title, 'brief_rel': '',
            'prereg_rel': '', 'assignee': assignee, 'status': status, 'evidence': [], 'verdict': None,
            'depends_on': list(depends_on), 'stale_after_h': 6, 'created_by': 'engine', 'created_at': claimed_at,
            'claimed_at': claimed_at, 'updated_at': claim_at or claimed_at, 'done_at': done_at, 'piece': None, 'agent': None,
            'check_dir': None, 'tier': None, 'retry_of': None, 'control': None, 'difficulty': 3, 'area': 'code', 'check': None,
            'area_from': 'lane', 'claim': {'by': assignee, 'at': claim_at, 'until': None} if claim_at else None,
            'stale': False, 'ready': None}


# the real claimed + running rows of 11-15 18:2xZ (titles as the board holds them)
GOALS_DOING = [
    _task('t_261115181803c947a1', '[D5] LIVE-FEED-GOALS: feed gives machine, row_since, true model per agent, and real goals '
          'with counts for the hero', 'engine', 'claimed', '2026-11-15T18:18:08Z', '2026-11-15T18:18:08Z'),
    _task('t_26111518123200e11a', "[D5] RSI-ARM-ON-CARD: the GPU loop's RSI turn scores its arm on the card", 'engine',
          'claimed', '2026-11-15T18:12:37Z', '2026-11-15T18:12:37Z'),
    _task('t_261114083901d9dd6f', "LEAD-SELF [D6]: engine's orders healthy the first time", 'engine', 'claimed',
          '2026-11-14T08:39:06Z', '2026-11-15T11:29:45Z', lane='fleet'),
    _task('t_2611150636240b3101', '[D4] W25: forge_intake: log the first failure reason, fix the top cause (742 fails in 2,832)',
          'opencode2', 'running', '2026-11-15T09:19:02Z', '2026-11-15T17:03:49Z'),
    _task('t_261115124301ec76c7', '[D3] FREE-REVIEW lz005365-tsallis-entropy-lay: an independent review of the branch', 'vega',
          'claimed', '2026-11-15T13:11:22Z', '2026-11-15T18:10:32Z', lane='free'),
    _task('t_261115180715508eae', '[D2] kill 3 survivors of agent_table (lines 429, 419, 66)', 'vega', 'running',
          '2026-11-15T18:07:17Z', lane='free'),
    _task('t_26111517593790b48b', '[D2] kill peak-index mutant in multi_replay', 'vega', 'running', '2026-11-15T17:59:41Z', lane='free'),
    _task('t_2611151431375d8aae', '[D3] RSI-CARD LZ005398 Build RS000661 method 2 as a layer: Variable-order', 'router1', 'claimed',
          '2026-11-15T14:59:35Z', '2026-11-15T18:14:33Z', lane='free'),
    _task('t_261115071350b7c4d5', 'HEALTH H17:bot: task words changed 203.5h ago (limit 12h).', 'router3', 'claimed',
          '2026-11-15T17:59:26Z', '2026-11-15T17:59:26Z', lane='bot'),
    _task('t_2611151739489b256f', '[D4] BUILD-ON-LAPTOP: the site is built on the laptop; the fund box only the bot', 'site',
          'running', '2026-11-15T17:39:51Z', '2026-11-15T17:39:51Z', lane='site', fleet='site')]


def check_goals_agents(mod):
    """LIVE-FEED-GOALS 1-3: machine, row_since + row_title (the claim time of the agent's current row, read once from the
    board), the true model from each agent's own config; a board that cannot be read says so and the rest still builds"""
    import tempfile
    try:
        d = tempfile.mkdtemp(prefix='goals_models_')
        oc, he = os.path.join(d, 'oc'), os.path.join(d, 'hermes')
        for seat in ('orion', 'vega'):                    # real opencode.json shape (its keys, 11-15)
            os.makedirs(os.path.join(oc, seat))
            json.dump({'$schema': 'https://opencode.ai/config.json', 'autoupdate': False, 'instructions': [], 'mcp': {},
                       'model': 'opencode-go/beam-free', 'permission': {}, 'provider': {}, 'share': 'disabled',
                       'small_model': 'opencode-go/beam-free'}, open(os.path.join(oc, seat, 'opencode.json'), 'w'))
        for prof, m in (('router1', 'inclusionai/ling-3.2-flash:free'), ('nous1', 'stepfun/step-3.7-flash:free')):
            os.makedirs(os.path.join(he, prof))         # real config.yaml shape: model {default, provider, context_length}
            open(os.path.join(he, prof, 'config.yaml'), 'w').write(
                'model:\n  default: %s\n  provider: custom\n  context_length: 131072\nproviders:\n  custom:\n'
                '    api_key: SECRET-NEVER-SHOWN\n' % m)
        reg = [{'id': 'vega', 'work_status': 'working', 'task': 'kill 3 survivors', 'task_age_s': 60, 'model': 'opencode-go/beam-free', 'runs_on': 'laptop'},
               {'id': 'orion', 'work_status': 'working', 'task': 'W40 row', 'task_age_s': 60, 'model': 'free fleet app agent', 'runs_on': 'laptop'},
               {'id': 'router1', 'work_status': 'working', 'task': 'a layer', 'task_age_s': 60, 'model': 'free fleet app agent', 'runs_on': 'laptop'},
               {'id': 'nous1', 'work_status': 'offline', 'task': '', 'model': 'longcat-2.5-preview', 'runs_on': 'laptop'},
               {'id': 'bot', 'work_status': 'working', 'task': 'the fund', 'task_age_s': 60, 'model': 'claude-opus-5-5', 'runs_on': 'laptop'},
               {'id': 'site', 'work_status': 'working', 'task': 'the look', 'task_age_s': 60, 'model': 'claude-opus-5-5, effort max', 'runs_on': 'laptop'},
               {'id': 'engine', 'work_status': 'working', 'task': 'RSI-ARM-ON-CARD t_26111518123200e11a', 'task_age_s': 60,
                'model': 'claude-opus-5-5, effort max', 'runs_on': 'laptop'},
               {'id': 'phone', 'work_status': 'offline', 'model': 'free fleet seat', 'runs_on': 'laptop'}]
        ctl = [{'name': 'vega', 'where': 'laptop', 'harness': 'opencode', 'running': True, 'health': 'awake'},
               {'name': 'router1', 'where': 'laptop', 'harness': 'hermes', 'running': True, 'health': 'awake'},
               {'name': 'bot', 'where': 'server', 'harness': 'server', 'running': None, 'health': 'awake'},
               # ROSTER-ONLY: every registry name here is a roster seat (the world lists agent_ctl's seats only)
               {'name': 'orion', 'where': 'laptop'}, {'name': 'nous1', 'where': 'laptop'}, {'name': 'site', 'where': 'laptop'},
               {'name': 'engine', 'where': 'laptop'}, {'name': 'phone', 'where': 'phone', 'harness': 'phone'}]
        models = lambda n, m: mod.agent_model(n, m, oc_home=oc, hermes_home=he)   # noqa: E731
        try:
            got = mod.world_agents(reg=reg, ctl=ctl, done={}, app={}, modes={}, table=[], board=GOALS_DOING, models=models)
        except TypeError:                                # the base's signature: its own output is what is checked
            got = mod.world_agents(reg=reg, ctl=ctl, done={}, app={}, modes={}, table=[])
        by = {a['name']: a for a in got}
        print_shapes = os.environ.get('B4L_GOALS_SHOW')
        if print_shapes:
            for a in by.values():
                print('  agent %-8s machine %-8s row_since %-20s model %-34s from %s | %s' % (
                    a['name'], a.get('machine'), a.get('row_since'), a.get('model'), a.get('model_from'), a.get('row_title')))
        assert by['vega'].get('row_since') == '2026-11-15T18:07:17Z', 'vega row_since %r, want its running row 18:07:17Z' % by['vega'].get('row_since')
        assert by['bot']['machine'] == 'fund box', 'bot machine %r, want fund box' % by['bot'].get('machine')
        assert (by['phone']['machine'], by['vega']['machine']) == ('phone', 'laptop'), by
        assert by['vega']['row_title'] == 'kill 3 survivors of agent_table (lines 429, 419, 66)', by['vega']
        assert by['router1']['row_since'] == '2026-11-15T14:59:35Z', 'the claim time, never the renewal: %r' % by['router1']['row_since']
        assert by['router1']['row_title'] == 'RSI-CARD LZ005398 Build RS000661 method 2 as a layer: Variable-order', by['router1']
        assert by['engine']['row_since'] == '2026-11-15T18:12:37Z' and by['engine']['row_title'].startswith('RSI-ARM-ON-CARD:'), by['engine']
        assert by['bot']['row_since'] is None and by['bot']['row_title'] == '', by['bot']
        assert not [a for a in by.values() if ROW_ID.search(a['row_title']) or ROW_TAG.search(a['row_title'])], 'an id in row_title'
        want = {'orion': ('opencode-go/beam-free', 'opencode.json'), 'vega': ('opencode-go/beam-free', 'opencode.json'),
                'router1': ('inclusionai/ling-3.2-flash:free', 'hermes config.yaml'),
                'nous1': ('stepfun/step-3.7-flash:free', 'hermes config.yaml'), 'bot': ('claude-opus-5-5', 'registry'),
                'site': ('claude-opus-5-5, effort max', 'registry')}
        got = {k: (by[k]['model'], by[k].get('model_from')) for k in want}
        for k in want:                                   # MODEL-PICK-FLAKE (forge 11-17 03:4xZ, measured red on base
            assert got[k][0] == want[k][0], 'models %s, want %s' % (got, want)   # 7e6c3d25 too): the checks ran against the
            # LIVE picks file, so a seat that changed its model since the plant was written moved the source label to 'its
            # newest pick (N min ago)' and failed a plan that is right. The model's VALUE is what the plant is about; the
            # source is either the pin in its config or that newer pick, both the same answer.
            assert got[k][1] == want[k][1] or str(got[k][1]).startswith('its newest pick'), 'models %s, want %s' % (got, want)
        assert by['phone']['model'] == '' and 'phone' in by['phone']['model_from'], by['phone']
        assert 'free fleet' not in json.dumps([a['model'] for a in by.values()]), 'a label kept as a model'
        assert 'SECRET' not in json.dumps(list(by.values())), 'a config value other than the model left the file'
        keep = (dict(mod._BOARD), mod._hub, dict(mod.READS), mod.MORE_SNAP_S)   # the board cannot be read: row_since says so
        mod._BOARD.clear()
        mod._hub = lambda: (_ for _ in ()).throw(OSError('HTTP 503'))
        mod.MORE_SNAP_S = -1                             # DOING-SNAPSHOT: no snapshot young enough either, so the hub is asked
        try:
            nb = mod.world_agents(reg=reg[:1], ctl=ctl[:1], done={}, app={}, modes={}, table=[], models=models)
        finally:
            mod._BOARD.clear()
            mod._BOARD.update(keep[0])
            mod._hub = keep[1]
            mod.MORE_SNAP_S = keep[3]
            mod.READS.clear()
            mod.READS.update(keep[2])
        assert nb[0]['row_since'] is None and nb[0]['row_since_why'].startswith('board: not readable'), nb
        assert nb[0]['model'] == 'opencode-go/beam-free' and nb[0]['state'] == 'working', nb
    except (TypeError, AttributeError, KeyError) as e:
        raise AssertionError('%s: %s' % (e.__class__.__name__, e))


def check_goals(mod):
    """LIVE-FEED-GOALS 4-5: the goals of engine (GATES.md), site and bot (the hub) and the shared LIVE-FULL, each with its
    open/doing/done counts today and the row it is on now; the free fleet's goal G2 named with its number and n of m"""
    import tempfile
    try:
        fn = getattr(mod, 'goals_block', None)
        assert fn is not None, 'no goals section (goals_block) in this feed'
        gp = os.path.join(tempfile.mkdtemp(prefix='goals_gates_'), 'GATES.md')
        open(gp, 'w', encoding='utf-8').write(      # real GATES.md lines (11-15)
            '# engine goal (the admin 11-14: "improve and optimize ... your own health and rules review")\n'
            'Gate = one outcome, with evidence.\n\n## Gain reaches the bot\n'
            '- [x] a1 GPU hunts WaveTrend tags by day: one WT hunt finishes on the card and writes its hall\n'
            '  EVIDENCE: 11-15 07:08:52Z: the first fixed-code GPU turn - [ ] not a box\n'
            '- [ ] a4 candles fresh under gh_off and the HLEV model renewed at its 2026-11-18T16:00Z boundary\n'
            '- [ ] f1 no agent deaf: registry unanswered_dm older than 10 min = 0 for every helper\n'
            '- [x] f2 every awake helper closes a row per 2 h\n- [ ] r3 the GPU card switches strategy every 30 min or less\n')
        todo = [_task('t_2611150636210a0001', '[D4] W30: a todo row', None, 'todo', '2026-11-15T06:36:21Z'),
                _task('t_2611150636210a0002', '[D3] W31: another', None, 'todo', '2026-11-15T06:36:22Z'),
                _task('t_2611150636210a0003', '[D3] RSI-CARD LZ1: a card', None, 'todo', '2026-11-15T06:36:23Z', lane='free'),
                _task('t_2611150636210a0004', '[D3] BOT-1: a bot row', None, 'todo', '2026-11-15T06:36:24Z', lane='bot'),
                _task('t_2611150636210a0005', '[D2] PUB-1: a public page row', None, 'todo', '2026-11-15T06:36:25Z',
                      lane='public', fleet='site')]
        done = [_task('t_26111517334946e6c7', "[D2] LIVE-STEP5: site's zigzag fix", 'engine', 'done', '2026-11-15T17:33:49Z',
                      done_at='2026-11-15T17:34:14Z'),
                _task('t_26111516574528695e', '[D6] LIVE-FEED-LOCAL: the live feed is built on the laptop', 'engine', 'done',
                      '2026-11-15T16:57:45Z', done_at='2026-11-15T18:16:27Z'),
                _task('t_261115043236c831bc', "APP-ALIVE-FEED: Suite sidecar feeds carry each agent's true state", 'engine',
                      'done', '2026-11-15T04:32:36Z', done_at='2026-11-15T09:42:31Z'),
                _task('t_2611151200000a0006', '[D3] SITE-X: a site row', 'site', 'done', '2026-11-15T12:00:00Z', lane='site',
                      fleet='site', done_at='2026-11-15T13:00:00Z'),
                _task('t_2611151200000a0007', '[D3] HEALTH H13:bot: a bot row', 'router3', 'done', '2026-11-15T12:00:00Z',
                      lane='bot', done_at='2026-11-15T14:00:00Z')]
        shared = _task(SHARED_ROW, '[D6] LIVE-FULL: every tab of the live page live again from the new fleet\'s sources; '
                       'rockets only for tasks', 'site', 'done', '2026-11-15T16:57:03Z', lane='site', fleet='site',
                       done_at='2026-11-15T17:40:43Z')
        more = {'day': '2026-11-15', 'todo': todo, 'done': done, 'shared': shared, 'at': _epoch_of('2026-11-15T18:20:00Z')}
        goals = [{'id': 'g_engine', 'title': 'ENGINE - Engine todo (owner lane): never idle while one item is below 100%',
                  'owner': 'engine', 'status': 'active', 'progress': 99, 'milestones': [], 'updated': '2026-11-14T20:36:40Z'},
                 {'id': 'goal_cc_perfect', 'title': 'CC-PERFECT', 'owner': 'site', 'status': 'done', 'progress': 100,
                  'milestones': [], 'updated': '2026-11-15T08:20:27Z'},
                 {'id': 'goal_doctor', 'title': 'DOCTOR: no agent leaves junk', 'owner': 'site', 'status': 'active',
                  'progress': 33, 'milestones': [{'title': 'a', 'status': 'done'}, {'title': 'b', 'status': 'open'},
                                                 {'title': 'c', 'status': 'open'}], 'updated': '2026-11-15T08:20:43Z'},
                 {'id': 'g_sync_1103', 'title': 'SYNC-1103', 'owner': 'site', 'status': 'active', 'progress': 57,
                  'milestones': [], 'updated': '2026-11-14T20:36:37Z'},
                 {'id': 'g_bot', 'title': 'LIVE fund + hosted users run hands-off and honest (bot lane)', 'owner': 'bot',
                  'status': 'active', 'progress': 76, 'milestones': [{'title': 'x', 'status': 'done'},
                                                                     {'title': 'y', 'status': 'dropped'}],
                  'updated': '2026-11-15T13:46:25Z'}]
        g = fn(now=_epoch_of('2026-11-15T18:20:00Z'), doing=GOALS_DOING, more=more, hub_goals=goals, gates_path=gp,
               mtime=lambda p: _epoch_of('2026-11-15T09:14:00Z'))
        if os.environ.get('B4L_GOALS_SHOW'):
            print('  goals', json.dumps(g, indent=1)[:4000])
        e = g['engine']
        assert (e['goal']['done'], e['goal']['of'], e['goal']['open']) == (2, 5, ['a4', 'f1', 'r3']), e['goal']
        assert e['goal']['pct'] == 40.0 and e['goal']['at'] == '2026-11-15T09:14:00Z', e['goal']
        assert e['counts'] == {'open': 2, 'doing': 4, 'done': 3}, 'engine counts %s' % e['counts']
        assert e['now']['title'].startswith('LIVE-FEED-GOALS:') and e['now']['since'] == '2026-11-15T18:18:08Z', e['now']
        s = g['site']
        assert s['goal']['id'] == 'goal_doctor' and (s['goal']['milestones_done'], s['goal']['milestones']) == (1, 3), s['goal']
        assert s['counts'] == {'open': 1, 'doing': 1, 'done': 1} and s['now']['since'] == '2026-11-15T17:39:51Z', s
        b = g['bot']
        assert b['goal']['id'] == 'g_bot' and b['goal']['at'] == '2026-11-15T13:46:25Z' and b['goal']['milestones'] == 1, b
        assert b['counts'] == {'open': 1, 'doing': 1, 'done': 1} and b['now'] is None, b
        # DEAD-GOALS (engine 11-16): the LIVE-FULL row is closed (done), so no shared card (red before: it stood as 'done')
        assert 'shared' not in g, g.get('shared')
        assert all(g[k].get('counts_at') == '2026-11-15T18:20:00Z' for k in ('engine', 'site', 'bot')), g
        # DEAD-GOALS: the free fleet's goal is the engine's gates read this round, never the frozen G2 meter
        assert (g['fleet_goal']['n'], g['fleet_goal']['of'], g['fleet_goal']['number']) == (2, 5, 40.0) and             g['fleet_goal']['at'] == '2026-11-15T09:14:00Z', g['fleet_goal']
        assert 'shared' not in fn(now=_epoch_of('2026-11-15T18:20:00Z'), doing=GOALS_DOING, more=dict(more, shared=dict(shared, status='void')),
                                  hub_goals=goals, gates_path=gp, mtime=lambda p: _epoch_of('2026-11-15T09:14:00Z')),             'DEAD-GOALS: a void shared row leaves the page too (capella M-3)'
        _open_more = dict(more, shared=dict(shared, status='claimed'))
        _go = fn(now=_epoch_of('2026-11-15T18:20:00Z'), doing=GOALS_DOING, more=_open_more, hub_goals=goals, gates_path=gp,
                 mtime=lambda p: _epoch_of('2026-11-15T09:14:00Z'))
        sh = _go['shared']
        assert sh['goal']['title'].startswith('LIVE-FULL:') and sh['goal']['status'] == 'claimed', sh['goal']
        assert sh['counts'] == {'open': 0, 'doing': 1, 'done': 2}, 'shared counts %s (APP-ALIVE-FEED is no step)' % sh['counts']
        assert sh['now']['by'] == 'engine' and sh['now']['title'].startswith('LIVE-FEED-GOALS'), sh['now']
        boom = lambda: (_ for _ in ()).throw(RuntimeError('board: not readable (HTTP 503)'))   # noqa: E731
        g2 = fn(now=_epoch_of('2026-11-15T18:20:00Z'), doing=boom, more=boom, hub_goals=boom, gates_path=gp,
                mtime=lambda p: 0)
        assert g2['engine']['goal']['done'] == 2 and g2['engine']['counts'] is None, g2['engine']
        assert g2['engine']['why'].startswith('board: not readable') and g2['site']['goal'].get('why'), g2
        fg = mod.fleet_goal_now({'goal': 'G2', 'title': 'Our tests catch engine faults', 'at': '2026-11-15T17:59:40Z',
                                 'tried_now': 7115, 'caught_now': 6697, 'score_with_landed': 97.4,
                                 'wide': {'files': 781, 'batches': 2195, 'tried': 218309, 'caught': 175445,
                                          'killed_by_landed': 40899, 'kill_tests_landed': 19283,
                                          'files_with_landed_tests': 771, 'score_measured': 80.4, 'score_with_landed': 99.1}})
        assert (fg['label'], fg['number'], fg['n'], fg['of']) == ('G2: faults the tests catch', 99.1, 216344, 218309), fg
        assert fg['at'] == '2026-11-15T17:59:40Z' and fg['source'].startswith('fleet_goal.wide'), fg
        assert fn(doing=[], more=more, hub_goals=[], gates_path=os.path.join(os.path.dirname(gp), 'no_such_gates.md'),
                  fleet_doc={'goal': 'G2', 'wide': {'tried': 4, 'caught': 3}})['fleet_goal']['n'] == 3,             'goals falls back to the G2 meter only when GATES.md cannot be read'
        fe = mod.fleet_goal_now({'goal': 'G2', 'tried_now': 7115, 'caught_now': 6697})
        assert (fe['number'], fe['n'], fe['of']) == (94.1, 6697, 7115), fe
    except (TypeError, AttributeError, KeyError) as e:
        raise AssertionError('%s: %s' % (e.__class__.__name__, e))


class _OldGoals:
    """the base LIVE-FEED-GOALS replaces (ca7b885d): world_agents took no board and no model source, every agent's model
    was the registry's words, the bot read 'laptop', and there was no goals section and no fleet_goal.current"""
    _BOARD = {}

    @staticmethod
    def world_agents(now=None, reg=None, ctl=None, done=None, app=None, modes=None, table=None):
        rows = world_agents(now, reg, ctl, done, app, modes, table, board=[], models=lambda n, m: (m, 'registry'))
        for r in rows:
            for k in ('row_since', 'row_title', 'model_from', 'row_since_why'):
                r.pop(k, None)
            if r['name'] == 'bot':
                r['machine'] = 'laptop'
        return rows


class _OldMarks:
    """the rule LIVE-INPUTS replaces (LIVE-TRUE, 11-15 morning): a laptop-built dict section was alive when it had its own
    time and no error (_dict_at) - the time of its BUILD, whatever the age of its inputs"""

    @staticmethod
    def mark_sections(data, now=None, off=None, mtime=None):
        for key in ('rsi', 'chain', 'ships', 'fleet_goal', 'world', 'gain_hours'):
            d = data.get(key)
            if isinstance(d, dict):
                at = d['at'] if not d.get('error') and d.get('at') else None
                d['alive'] = bool(at)
                if at:
                    d.setdefault('at', at)
        return data


class _OldLand:
    """the readers LAND-KINDS replaces: only 'Land ...', 'Ship V' and 'G2 batch' commits counted"""
    hour_keys = staticmethod(hour_keys)

    @staticmethod
    def land_hours(keys, log=None):
        tests, commits = {}, {}
        for line in (log or '').splitlines():
            if '\t' not in line:
                continue
            when, subj = line.split('\t', 1)
            if not subj.startswith('Land '):
                continue
            m = re.search(r'\b(\d+) test files\b', subj) or re.match(r'Land (\d+) ', subj)
            n = int(m.group(1)) if m else len(re.findall(r'\bPJ\d{4}\b', subj))
            h = _hour_of(when)
            if h and n:
                tests[h] = tests.get(h, 0) + n
                commits[h] = commits.get(h, 0) + 1
        return [tests.get(k, 0) for k in keys], [commits.get(k, 0) for k in keys]

    @staticmethod
    def fleet_moves(hours=12, log=None):
        out = []
        for line in (log or '').splitlines():
            if '\t' not in line:
                continue
            _when, subj = line.split('\t', 1)
            m = re.match(r'Land (\d+) ', subj)
            n = int(m.group(1)) if m else len(re.findall(r'\bPJ\d{4}\b', subj))
            if subj.startswith('Land ') and n:
                out.append({'kind': 'land'})
            elif re.match(r'Ship V\d+', subj):
                out.append({'kind': 'ship'})
            elif subj.startswith('G2 batch'):
                out.append({'kind': 'faults'})
        return out[:8]


def check_model_table_agents_rows():
    """LIVE-TABLES A2 (site 11-15, engine): the rows with agents equal the distinct (provider, model) the agents use. A world
    model with no census row (alibaba qwen3.8-flash here) gets its own row marked 'no census row', never dropped. Plant: the
    old code showed no row for it (red), so this check fails there."""
    census = {'models': [{'provider': 'openrouter', 'model': 'inclusionai/ling-3.2-flash:free', 'class': 'free', 'keys': ['OR_KEY_A1']}]}
    data = {'fleet': [], 'world': {'agents': [
        {'name': 'router1', 'model': 'inclusionai/ling-3.2-flash:free', 'state': 'working'},
        {'name': 'alibaba1', 'model': 'qwen3.8-flash', 'state': 'waiting'}]},
        'agent_calls': {'agents': [
            {'agent': 'router1', 'providers': ['openrouter'], 'requests_24h': 10},
            {'agent': 'alibaba1', 'providers': ['alibaba'], 'requests_24h': 5}]}}
    rows = model_table(data, census=census, catalog={})
    with_agents = {(r['provider'], r['name']) for r in rows if sum((r.get('agents') or {}).values())}   # a non-empty agents dict of all zeros has no agents (AUDIT-FIX t_261204213604e1c97a #3)
    live = {('openrouter', 'ling-3.2-flash'), ('alibaba', 'qwen3.8-flash')}      # the two models the agents use, normalised
    assert with_agents == live, (with_agents, live)
    extra = [r for r in rows if r.get('note') == 'no census row']
    assert len(extra) == 1 and extra[0]['provider'] == 'alibaba' and extra[0]['agents']['on'] == 1, extra
    return True


def check_model_table_world():
    """LIVE-TABLES A1 (site 11-15): with no runner room, an agent counts on its model from the world, its provider is its
    agent_calls row's one provider (or opencode-go by the model's prefix), and its calls go to that row only when it names
    one provider. A mutant that counts data['fleet'] alone leaves every agents None and fails these asserts."""
    census = {'models': [
        {'provider': 'opencode-go', 'model': 'opencode-go/beam-free', 'class': 'go-free', 'keys': ['OC_KEY_A1']},
        {'provider': 'openrouter', 'model': 'inclusionai/ling-3.2-flash:free', 'class': 'free', 'keys': ['OR_KEY_A1']},
        {'provider': 'opencode-go', 'model': 'opencode-go/deepseek-v4.1-flash', 'class': 'go-free', 'keys': ['OC_KEY_A1']}]}
    data = {'fleet': [], 'world': {'agents': [
        {'name': 'orion', 'model': 'opencode-go/beam-free', 'state': 'working'},
        {'name': 'router1', 'model': 'inclusionai/ling-3.2-flash:free', 'state': 'waiting'},
        {'name': 'opencode1', 'model': 'opencode-go/deepseek-v4.1-flash#max', 'state': 'working'}]},
        'agent_calls': {'agents': [
            {'agent': 'orion', 'providers': ['opencode-go'], 'requests_24h': 2155},
            {'agent': 'router1', 'providers': ['openrouter'], 'requests_24h': 626},
            {'agent': 'opencode1', 'providers': ['deepseek', 'opencode-go', 'orca'], 'requests_24h': 2368}]}}
    rows = {r['model']: r for r in model_table(data, census=census, catalog={})}
    beam, ling, ds = rows['opencode-go/beam-free'], rows['inclusionai/ling-3.2-flash:free'], rows['opencode-go/deepseek-v4.1-flash']
    assert beam['agents'] == {'on': 1, 'working': 1, 'stopped': 0} and beam['calls_24h'] == 2155, beam
    assert ling['agents'] == {'on': 1, 'working': 0, 'stopped': 0} and ling['calls_24h'] == 626, ling
    assert ds['agents']['on'] == 1 and ds['calls_24h'] is None, ds
    return True


LEADS = ('engine', 'site', 'site2', 'bot')                  # the leaders: the rows they make
FREE_HARNESSES = ('opencode', 'hermes', 'dsh', 'phone')       # the free fleet's harnesses (a world agent's own harness)


def team_mode(done_rows, world_agents, now=None, ctl=None, capped=False):
    """LIVE-TABLES C (site 11-15): the leaders' tasks the FREE FLEET finished today (UTC). A row counts when a lead made it
    (created_by in LEADS) and a free-fleet world agent (its harness in FREE_HARNESSES) did it (assignee). GREEN when one
    was done in the last hour, AMBER when done today, GREY when none. None done is a GREY line, never a blank."""
    now = time.time() if now is None else now
    day0 = time.mktime(time.strptime(time.strftime('%Y-%m-%d', time.gmtime(now)), '%Y-%m-%d')) - time.timezone
    harness = {a.get('name') or a.get('agent'): a.get('harness') for a in world_agents or []}
    # wf-team-mode-paid-as-free (13:00Z 11-19: forge, polaris and atlas counted as the free fleet, the phones left out):
    # agent_ctl's own 'what' decides paid ('paid DeepSeek on dsh'), not the harness; the phone seats are the free fleet
    paid = {str(a.get('name') or a.get('id') or ''): str(a.get('what') or '').lower().startswith('paid') for a in ctl or []}
    mine = []
    for t in done_rows or []:
        at = _iso_epoch(t.get('done_at'))
        if at is None or at < day0 or t.get('created_by') not in LEADS:
            continue
        if harness.get(t.get('assignee')) not in FREE_HARNESSES or paid.get(t.get('assignee')):
            continue
        mine.append((at, t))
    if not mine:
        out = {'done': 0, 'hours': None, 'last_h': 0, 'line': 'no leader task done by the free fleet today', 'state': 'GREY',
               'at': _iso(now)}
        if capped:                                       # a cut walk is no proof of none: it says so
            out.update(capped=True, line='no leader task done by the free fleet in the part of the board read (list cut)')
        return out
    mine.sort(key=lambda x: x[0])
    at, last = mine[-1]
    hours = max(1, int((now - day0) // 3600) + 1)
    last_h = sum(1 for x, _ in mine if now - x < 3600)
    words = row_words(last.get('title'))[:60]
    rid = str(last.get('id') or '')[:12]
    line = '%d leader tasks done by the free fleet today; last: %s (%s) by %s at %s' % (
        len(mine), words, rid, last.get('assignee'), time.strftime('%H:%MZ', time.gmtime(at)))
    out = {'done': len(mine), 'hours': hours, 'last_h': last_h, 'line': line,
           'state': 'GREEN' if last_h else 'AMBER', 'at': _iso(now)}
    if capped:                                           # the board walk was cut: the count is a floor, and the card says so
        out.update(capped=True, line='at least ' + line + ' (the board list was cut)')
    return out


def _iso_epoch(s):
    """an ISO timestamp (UTC, 'Z') as epoch seconds, or None"""
    try:
        return time.mktime(time.strptime(str(s)[:19], '%Y-%m-%dT%H:%M:%S')) - time.timezone
    except (TypeError, ValueError):
        return None


def check_team_mode():
    """LIVE-TABLES C1 (site 11-15): the leader's row done 10 min ago to vega and the site's row done 3 h ago to router2 count
    (2 done, 1 in the last hour, GREEN, the line names vega's row); orion's own row (created by orion, not a lead) does not.
    A planted mutant with no lead filter counts 3."""
    now = 1_800_000_000.0
    today = time.strftime('%Y-%m-%dT', time.gmtime(now))
    ago = lambda s: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now - s))
    done = [
        {'id': 't_a1', 'title': '[D3] FREE-CHECK: a check for the fleet', 'created_by': 'engine', 'assignee': 'vega', 'done_at': ago(600)},
        {'id': 't_b2', 'title': '[D2] FETCH: a search', 'created_by': 'site', 'assignee': 'router2', 'done_at': ago(3 * 3600)},
        {'id': 't_c3', 'title': 'a row orion made itself', 'created_by': 'orion', 'assignee': 'orion', 'done_at': ago(60)},
    ]
    world = [{'name': 'vega', 'harness': 'opencode'}, {'name': 'router2', 'harness': 'hermes'}, {'name': 'orion', 'harness': 'opencode'}]
    tm = team_mode(done, world, now=now)
    assert tm['done'] == 2 and tm['last_h'] == 1 and tm['state'] == 'GREEN', tm
    assert 'vega' in tm['line'] and 't_a1' in tm['line'], tm['line']
    assert team_mode([], world, now=now) == {'done': 0, 'hours': None, 'last_h': 0,
                                              'line': 'no leader task done by the free fleet today', 'state': 'GREY',
                                              'at': _iso(now)}
    return True


def check_seat_audit_world():
    """LIVE-TABLES B1 (site 11-15): with the world and no runner room, the opencode-go best lists beam: its seats are 1 in both
    kinds, flagged is empty, and seats_from says world.agents. A plant: the old block counted the rooms' rosters, and it fails
    this (the rosters are empty under gh_off)."""
    import seat_audit as SA
    real = SA.best_per_provider
    SA.best_per_provider = lambda router, kinds=('research', 'strategy'), top=3: {
        'opencode-go': {'research': [('opencode-go/beam-free', 9.0)], 'strategy': [('opencode-go/beam-free', 8.0)]}}
    try:
        world = {'agents': [{'name': 'orion', 'model': 'opencode-go/beam-free', 'state': 'working'}]}
        agent_calls = {'agents': [{'agent': 'orion', 'providers': ['opencode-go'], 'requests_24h': 2155}]}
        b = seat_audit_block(world, agent_calls, router={'written': 'x'})
    finally:
        SA.best_per_provider = real
    seats = {k: b['best']['opencode-go'][k][0]['seats'] for k in ('research', 'strategy')}
    assert seats == {'research': 1, 'strategy': 1} and b['flagged'] == [] and b['seats_from'] == 'world.agents', b
    return True


def selftest():
    global OUT
    # ONE-ROOM (site 12-02): each run left 23 folders in %TEMP% (43,000 there by 12-02).
    # Now every temp folder of a run lands in one, and that one goes when the run ends.
    import atexit, sweep as _one_sw, tempfile as _one_tf
    _one_tf.tempdir = _one_tf.mkdtemp(prefix='llf_st_')
    atexit.register(_one_sw.remove, _one_tf.tempdir)
    import board_snapshot as _BSM, threading as _thr                     # WORLD-FAST plants
    _real_rows, _calls = _BSM.rows, []
    def _slow_rows(**kw):
        _calls.append(kw.get('statuses'))
        time.sleep(0.2)
        return [{'id': 'r1', 'status': 'claimed', 'assignee': 'x'}] if kw.get('statuses') == ('claimed', 'running') else [
            {'id': 'd1', 'status': 'done', 'assignee': 'forge', 'done_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - 3600))},
            {'id': 'd2', 'status': 'done', 'assignee': 'forge', 'done_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - 3 * 86400))}]
    try:
        _BSM.rows = _slow_rows
        _BOARD.pop('doing', None)
        _ths = [_thr.Thread(target=board_doing) for _ in range(3)]
        [x.start() for x in _ths]
        [x.join() for x in _ths]
        if _calls.count(('claimed', 'running')) != 1:
            raise AssertionError('WORLD-FAST: three threads must parse the board snapshot once, not %d times' % _calls.count(('claimed', 'running')))
        if world_done_24h_read() != {'forge': 1}:
            raise AssertionError('WORLD-FAST: the 24 h done count comes from a fresh snapshot (one row in 24 h), got %r' % (world_done_24h_read(),))
    finally:
        _BSM.rows = _real_rows
        _BOARD.pop('doing', None)
    if '--warm-ctl' not in DETACHED or '--rsi' not in DETACHED:      # DETACHED-CHILDREN: a child never wraps the round's stages
        raise AssertionError('DETACHED-CHILDREN: --warm-ctl (and --rsi) must not wrap the round stages: %r' % (DETACHED,))
    import tempfile as _tf, subprocess as _sp                    # FH-LOCK-ALWAYS: a build that fails still frees its lock
    _fd = _tf.mkdtemp(prefix='fh_lock_')
    with open(os.path.join(_fd, 'fleet_hour.py'), 'w', encoding='utf-8') as _f:
        _f.write('def build(day):\n    raise RuntimeError("the link dropped")\n')
    _lk = os.path.join(_fd, 'fh.lock')
    open(_lk, 'w').close()
    _sp.run([sys.executable, '-X', 'utf8', '-c', fh_build_code(os.path.join(_fd, 'fh.json'), _lk, _fd)], capture_output=True, timeout=60)
    if os.path.exists(_lk) or os.path.exists(os.path.join(_fd, 'fh.json')):
        raise AssertionError('FH-LOCK-ALWAYS: a failed fleet_hour build must free its lock and write no file')
    with open(os.path.join(_fd, 'fleet_hour.py'), 'w', encoding='utf-8') as _f:
        _f.write('def build(day):\n    return {"day": day, "seats": 3}\n')
    open(_lk, 'w').close()
    _sp.run([sys.executable, '-X', 'utf8', '-c', fh_build_code(os.path.join(_fd, 'fh.json'), _lk, _fd)], capture_output=True, timeout=60)
    if os.path.exists(_lk) or json.load(open(os.path.join(_fd, 'fh.json'), encoding='utf-8')).get('seats') != 3:
        raise AssertionError('FH-LOCK-ALWAYS: a good build writes its file and frees its lock')
    import shutil as _sh
    _sh.rmtree(_fd, ignore_errors=True)                       # REVIEW-8: the plant left one fh_lock_* folder in %TEMP% per run
    if os.path.exists(_fd):
        raise AssertionError('REVIEW-8: the FH-LOCK plant must remove its temp folder')
    _mk = {m: model_key(m) for m in ('deepseek-v4.1-flash (opencode-go) · last ran 11-28', 'hy4-preview-free (its backup) (b4l-orca)',
                                     'claude-opus-5-5, effort max', 'gpt-6.2-sol (Codex, Plus)', 'opencode-go/Beam:free', 'DeepSeek-V4.1-Flash')}
    if list(_mk.values()) != ['deepseek-v4.1-flash', 'hy4-preview-free', 'claude-opus-5-5', 'gpt-6.2-sol', 'beam', 'deepseek-v4.1-flash']:
        raise AssertionError('MODEL-KEY-PLAIN: a decorated model string reads as its table id (%r)' % (_mk,))
    _sk = [{'model': 'deepseek-v4.1-flash (opencode-go)'}, {'model': 'claude-opus-5-5'}, {'model': None}]   # SCORE-K plants
    add_model_scores(_sk, {'deepseek-v4.1-flash': {'id': 'deepseek-v4.1-flash', 'bench': {'matched': 4, 'of': 11, 'bank': '11-class key'}, 'pick': ['review']}})
    if [(x.get('model_score_k'), x.get('model_score_word')) for x in _sk] != [(0.364, '4/11 on the 11-class key'), (None, 'not scored'), (None, 'no model read')]:
        raise AssertionError('SCORE-K: a seat carries its model score as 0..1 and a word (%r)' % ([(x.get('model_score_k'), x.get('model_score_word')) for x in _sk],))
    _bn = time.time()                                         # REVIEW-8: a one-minute jitter in the reset is the same week
    _br = [{'t': _bn - 3000, 'reset': '2026-11-29T05:00Z', 'used': 52.0}, {'t': _bn - 1800, 'reset': '2026-11-29T05:00Z', 'used': 53.0},
           {'t': _bn, 'reset': '2026-11-29T04:59Z', 'used': 53.0}]
    if burn_rate(_br, _br[-1], _bn).get('rate_per_h') is None:
        raise AssertionError('REVIEW-8: a reset written 04:59Z beside 05:00Z is the same week (rate_per_h missing)')
    _bw = [{'t': _bn - 3000, 'reset': '2026-11-22T05:00Z', 'used': 90.0}, {'t': _bn, 'reset': '2026-11-29T05:00Z', 'used': 2.0}]
    if burn_rate(_bw, _bw[-1], _bn).get('rate_per_h') is not None:
        raise AssertionError('REVIEW-8: a reading of another week (the reset moved 7 days) never counts')
    unstage()                                                 # a long-lived test process: the real stages, not a run's wrappers
    import tempfile
    _BOARD.clear()
    _BOARD['doing'] = []                                      # LIVE-FEED-GOALS: no world_agents check below reads the real board
    real = OUT
    OUT = os.path.join(tempfile.mkdtemp(prefix='feed_'), 'd.js')
    try:
        write({'a': 1, 'fed': {'ok': True, 'at': 't0'}})
        assert last_good() == {'a': 1, 'fed': {'ok': True, 'at': 't0'}}
        assert open(OUT, encoding='utf-8').read().startswith('window.B4L_LIVE = {')
        # CARRY-PAGE-AGE (row t_2611270807537c0f6b): a carry's clock is the last PAGE's own write time, never the input's
        # `at` (for git log that is the newest commit's date, for model-rank.json the file's age: days old). A page written
        # 60 s ago with a good git-log read whose data is 2 h old is carried on this round's first flush; a page older than
        # CARRY_S, and a read that failed this round, stay dead. (Red on master: a good read with old data was never carried.)
        _now = time.time()
        _saved = dict(PREV_READS)
        _saved_at = globals().get('PREV_PAGE_AT')

        def _last_page(ago_s, at_s):
            return {'written': _iso(_now - ago_s),
                    'sections': {'gain_hours': {'inputs': [
                        {'name': 'git log', 'kind': 'read', 'ok': True, 'at': _iso(_now - at_s)}]}}}

        try:
            for _ago, _want in ((60, True), (CARRY_S + 100, False)):
                _p = _last_page(_ago, 7200)
                PREV_READS.clear()
                PREV_READS.update(prev_reads(_p))
                globals()['PREV_PAGE_AT'] = _epoch_of(_p.get('written')) or 0
                _c, _ = _resolve({'kind': 'read', 'name': 'git log', 'ref': 'git'}, _now, {}, {}, 0)
                assert _c['ok'] is _want and bool(_c.get('carried')) is _want, (_ago, _c)
                if _want:
                    assert _epoch_of(_c['at']) == int(_now - 7200), _c    # KEEP: the carried line keeps the DATA's time
            _p = _last_page(60, 7200)
            PREV_READS.clear()
            PREV_READS.update(prev_reads(_p))
            globals()['PREV_PAGE_AT'] = _epoch_of(_p.get('written')) or 0
            _c, _ = _resolve({'kind': 'read', 'name': 'git log', 'ref': 'git'}, _now,
                             {'git': {'ok': False, 'at': None, 'why': 'the file is gone'}}, {}, 0)
            assert not _c['ok'] and _c.get('why') == 'the file is gone', _c      # a failed read stays dead
        finally:
            PREV_READS.clear()
            PREV_READS.update(_saved)
            globals()['PREV_PAGE_AT'] = _saved_at or 0
        # the admin 11-02 ("endless spam"): the page gets the newest rows and a total, never every row
        fm = fleet_moves(log='2026-11-05T00:43:00-05:00\tLand 52 held G2 kill tests (x)\n2026-11-05T00:20:00-05:00\tLand PJ6346 PJ6367 (project_land land)\n'
                          '2026-11-04T23:09:00-05:00\tShip V19: DOGE 3m wide wt_src ohlc4 (fresh 24/0)\n2026-11-05T00:10:00-05:00\tfix: x\n')
        assert [m['head'] for m in fm] == ['The fleet landed 52 tests', 'The fleet landed 2 tests', 'Sent to the bot: V19'] and fm[0]['ts'] == '2026-11-05T05:43:00Z', fm
        # NO-OLD-NAMES plant: the sections read by internal id show the star names; a key whose star name is already a key
        # is never merged; other words are left alone (red before: 'orion' reached the page)
        _cur = {'orion': 'orion', 'router1': 'rigel'}
        _sn = star_names({'calls': [{'agent': 'orion', 'model': 'm'}], 'picks': [{'seat': 'router1'}],
                          'by_agent': {'orion': 3, 'orion': 1}, 'stops': [{'agent': 'site', 'reason': 'orion text stays'}]},
                         cur=lambda n: _cur.get(n, n))
        assert _sn == {'calls': [{'agent': 'orion', 'model': 'm'}], 'picks': [{'seat': 'rigel'}],
                       'by_agent': {'orion': 3, 'orion': 1}, 'stops': [{'agent': 'site', 'reason': 'orion text stays'}]}, _sn
        q = quiet({'loop2': {'layers': [{}] * 8398, 'climbs': [1]}, 'leader': {'ledger': list(range(1386))}})
        assert 'layers' not in q['loop2'] and q['loop2']['layers_count'] == 8398 and q['loop2']['climbs'] == [1]
        assert q['leader']['ledger'] == list(range(1366, 1386)) and q['leader']['ledger_total'] == 1386
        # OPT-FROM-LANDINGS (row t_26112617284243d9fe): the page's optimizations table is the LANDED lines of the last 7 days -
        # one row per BRANCH (the newest landing of it), oldest first for quiet(), with its commit subject from git log; a landing
        # older than 7 days, a line that is not LANDED and an unread file make no row at all (and never the old ledger).
        _land = 1795694400                          # 2026-11-26T12:00:00Z, the clock the planted landings are read at
        _evs = [{'at': '2026-11-19T11:59:59Z', 'kind': 'LANDED', 'branch': 'engine/old', 'sha': 'cccccccc33', 'agent': 'engine'},
                {'at': '2026-11-26T09:00:00Z', 'kind': 'FIX', 'branch': 'engine/x', 'sha': 'bbbbbbbb22', 'agent': 'engine'},
                {'at': '2026-11-26T10:00:00Z', 'kind': 'LANDED', 'branch': 'engine/a', 'sha': 'aaaaaaaa11', 'agent': 'engine'},
                {'at': '2026-11-26T10:30:00Z', 'kind': 'LANDED', 'branch': 'engine/b', 'sha': 'eeeeeeee55', 'agent': 'mira'},
                {'at': '2026-11-26T11:00:00Z', 'kind': 'LANDED', 'branch': 'engine/a', 'sha': 'dddddddd44', 'agent': 'forge'}]
        _lr = landings(_evs, {'dddddddd': 'the newer landing of a', 'aaaaaaaa': 'the older landing of a'}, _land)
        assert [r['id'] for r in _lr] == ['eeeeeeee', 'dddddddd'], _lr      # oldest first, one row per branch, no FIX/old line
        assert _lr[1]['what'] == 'the newer landing of a' and _lr[1]['status'] == 'applied' and _lr[1]['kind'] == 'tool', _lr[1]
        assert _lr[1]['evidence'] == 'engine/a | forge | dddddddd', _lr[1]
        assert [r['what'] for r in landings(_evs, {}, _land)] == ['landed engine/b', 'landed engine/a']   # no subject: named
        _edge = dict(_evs[0], at='2026-11-19T12:00:00Z')
        assert [r['id'] for r in landings([_edge], {}, _land)] == ['cccccccc']  # exactly seven days is still in the window
        _merge = dict(_evs[-1], at='2026-11-26T11:30:00Z', sha='ffffffff66')
        assert landings(_evs + [_merge], {'dddddddd': 'the newer landing of a',
                                        'ffffffff': "Merge remote-tracking branch 'origin/master'"}, _land) == _lr
        assert landings_rows(now=_land, path=os.path.join(tempfile.mkdtemp(prefix='noev_'), 'x.jsonl')) == []   # unread: no rows
    finally:
        OUT = real
    # the page plays each call once by its own second: the window keeps the last 15 minutes, drops junk, sorts
    assert recent_stamps([1000, 'x', None, 990.7, 50, 1003], 1000) == [990, 1000, 1003]
    assert recent_stamps([1006], 1000) == [] and recent_stamps(None, 1000) == []
    # a model's calls today: every key of its provider summed; the fleet's ORCA_API_KEY counts as Orca by its name
    sc = {'ORCA_KEY_A1|tencent/hy4-preview-free': 21, 'ORCA_API_KEY|tencent/hy4-preview-free': 7, 'OC_KEY_A1|glm-5.3': 'x',
          'OC_KEY_A2|deepseek-v4.1-flash-free': 13, 'bad': 4}
    got = model_calls({'slot_calls': sc, 'keys': {'OC_KEY_A2': {'provider': 'opencode'}}})
    assert got == {('orca', 'hy4-preview'): 28, ('opencode', 'deepseek-v4.1-flash-1017'): 13}, got
    # FEEDS-ONE: an unchanged body (only its times moved) is not published again until it is SAME_MAX_S old
    sent, p = [], os.path.join(tempfile.mkdtemp(prefix='same_'), 'h.json')
    snd = lambda *a: sent.append(a[0])  # noqa: E731
    b1 = json.dumps({'written': '2026-10-27T20:00:00Z', 'accounts': [{'key': 'A', 'pct': 40}]})
    b2 = json.dumps({'written': '2026-10-27T20:02:00Z', 'accounts': [{'key': 'A', 'pct': 40}]})
    b3 = json.dumps({'written': '2026-10-27T20:04:00Z', 'accounts': [{'key': 'A', 'pct': 41}]})
    r = [publish_if_new(None, 'kw', b1, 't', 'x', now=1000, path=p, send=snd),
         publish_if_new(None, 'kw', b2, 't', 'x', now=1120, path=p, send=snd),
         publish_if_new(None, 'kw', b3, 't', 'x', now=1130, path=p, send=snd),
         publish_if_new(None, 'kw', b3, 't', 'x', now=1130 + SAME_MAX_S, path=p, send=snd)]
    assert r == [True, False, True, True] and sent == ['kw', 'kw', 'kw'], (r, sent)
    # the mother ship: tool calls counted by their times only, the stretch of work since the last 10-minute gap
    d = tempfile.mkdtemp(prefix='eng_')
    q = os.path.join(d, 'Q.md')
    open(q, 'w', encoding='utf-8').write('# q\n- 53a (10-29 02:10Z) DONE: rockets\n- 53b (10-29 02:20Z) OPEN: the leg stop-flip, screened\n')
    stamp = lambda t: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(t))  # noqa: E731
    T = 1800000000
    rows = ['{"x":1}', json.dumps({'type': 'user', 'timestamp': stamp(T - 2000)}),
            json.dumps({'type': 'assistant', 'timestamp': stamp(T - 400), 'message': {'content': [{'type': 'tool_use'}, {'type': 'tool_use'}]}}),
            json.dumps({'type': 'assistant', 'timestamp': stamp(T - 60), 'message': {'content': [{'type': 'text', 'text': 'secret'}, {'type': 'tool_use'}]}}),
            'not json']
    open(os.path.join(d, 's.jsonl'), 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
    v = engine_view(now=T, tx_dir=d, queue=q)
    assert v['active'] and v['cts'] == [T - 400, T - 400, T - 60] and v['task'] == 'the leg stop-flip, screened', v
    assert v['since'] == stamp(T - 400)[:19] + 'Z' and 'secret' not in json.dumps(v), v
    assert not engine_view(now=T + 600, tx_dir=d, queue=q)['active']
    n = 5
    # 11-05 GAIN PER HOUR: real-shaped records of 2026-11-05 (the commits, project_landed, ship_log, the logs, card_rating)
    NOW = 1793916000.0                                       # 2026-11-05T22:00:00Z
    keys = hour_keys(NOW)
    assert len(keys) == 24 and keys[-1] == '2026-11-05T22' and keys[0] == '2026-11-04T23', keys
    assert _hour_of('2026-11-05T21:56Z') == '2026-11-05T21' and _hour_of('2026-11-05T15:50:45-05:00') == '2026-11-05T20'
    assert _hour_of('loop start') is None
    log = ('2026-11-05T16:56:32-05:00\tShip V20: XRP 9m tight take-profit level 1 x0.8 (tp_long 32.5 -> 26.0)\n'
           '2026-11-05T15:50:45-05:00\tLand PJ8428 PJ8437 PJ8438 (project room cover cards): 16 test files, each passed alone (project_land land)\n'
           '2026-11-05T15:10:05-05:00\tLand PJ8354 PJ8362 (project room cover cards): 2 test files, each passed alone (project_land land)\n'
           '2026-11-05T02:49:44-05:00\tLand 83 held G2 kill tests (land run of 07:28Z): each passed alone\n'
           '2026-11-05T02:19:04-05:00\tLand PJ6418 PJ6428 PJ6617 (x)\n'
           '2026-11-03T02:19:04-05:00\tLand PJ1 (y): 9 test files\n'
           '2026-11-05T15:00:00-05:00\tfix: Land tests later\n')
    landed, lc = land_hours(keys, log)
    assert landed[keys.index('2026-11-05T20')] == 18 and lc[keys.index('2026-11-05T20')] == 2, landed
    assert landed[keys.index('2026-11-05T07')] == 86 and sum(landed) == 104, landed     # 83 held G2 + 3 PJ ids; 11-03 is out
    n += 1
    st = {'PJ8682': {'at': '2026-11-05T21:32Z', 'files': ['a']}, 'PJ8690': {'at': '2026-11-05T21:40Z', 'files': ['b'], 'held': 'fails alone'},
          'PJ8691': {'at': '2026-11-05T21:41Z', 'files': ['c'], 'held': 'x', 'held_dir': 'd'}, 'PJ1': {'at': '2026-10-01T00:00Z', 'held': 'old'}}
    hd = held_hours(keys, st)
    assert hd[keys.index('2026-11-05T21')] == 2 and sum(hd) == 2, hd
    n += 1
    sl = [json.dumps({'ship': '20261105T2156Z', 'ts': '2026-11-05T21:56Z', 'go': 'XRP 9m tight TP_LEVEL 1:0.8', 'store': 'a'}),
          json.dumps({'ship': '20261105T2156Z', 'ts': '2026-11-05T21:56Z', 'go': 'XRP 9m tight TP_LEVEL 1:0.8', 'store': 'b'}),
          json.dumps({'ship': '20261105T0409Z', 'ts': '2026-11-05T04:09Z', 'go': 'DOGE 3m wide WT_SRC ohlc4'}),
          json.dumps({'ship': '20261101T0000Z', 'ts': '2026-11-01T00:00Z', 'go': 'old'}), 'not json']
    sh, ships = ship_hours(keys, sl)
    assert sum(sh) == 2 and sh[keys.index('2026-11-05T21')] == 1 and [s['ts'] for s in ships] == ['2026-11-05T21:56Z', '2026-11-05T04:09Z'], (sh, ships)
    n += 1
    orch = ('2026-11-05T17:53:39Z working {} | actions: card supply: s003: 23 tried, 13 survived (score 43.5 %), 3 cards queued; '
            's004: 192 tried, 86 survived (score 55.2 %), 23 cards queued; s005 sent: 50 faults of x\n')
    sup = ('2026-11-05T17:40:00Z open 9: s003: 23 tried, 13 survived (score 43.5 %), 3 cards queued\n'
           '2026-11-05T22:01:16Z open 33: s025: 47 tried, 14 survived (score 70.2 %), 3 cards queued; s026: 27 tried, 9 survived (score 66.7 %), 3 cards queued\n')
    made, nb = supply_hours(keys, [orch, sup])
    assert nb == 4 and made[keys.index('2026-11-05T17')] == 26 and made[keys.index('2026-11-05T22')] == 6 and sum(made) == 32, made
    n += 1                                                   # s003 counted once, at the first log that said it
    rows = [json.dumps({'id': 'PJ8802', 'kind': 'kill', 'pass': True, 'at': '2026-11-05T22:02:38Z'}),
            json.dumps({'id': 'PJ8798', 'kind': 'kill', 'pass': False, 'at': '2026-11-05T22:05:02Z'}),
            json.dumps({'id': 'PJ8700', 'kind': 'kill', 'pass': True, 'at': '2026-11-05T20:05:02Z'})]
    cl, ps = closed_hours(keys, rows)
    assert cl[-1] == 2 and ps[-1] == 1 and sum(cl) == 3, (cl, ps)
    n += 1
    cyc = ["2026-11-05T21:01:05Z working {'0': 1, '1': 0, '2': 1} of {'0': 7, '1': 4, '2': 5} | dead {'0': 0} | open {'0': 0, '1': 0, '2': 2} | actions",
           "2026-11-05T21:37:37Z working {'0': 0, '1': 0, '2': 1} of {'0': 7, '1': 6, '2': 5} | dead {'0': 0} | open {'0': 0, '1': 3, '2': 1} | x",
           "2026-11-05T19:31:51Z working {'0': 2} of {'0': 7} | dead {} | open {'0': 0}", 'junk']
    cy = cycle_hours(keys, cyc)
    i21 = keys.index('2026-11-05T21')
    assert (cy['working'][i21], cy['seats'][i21], cy['open'][i21], cy['waiting'][i21]) == (1, 18, 4, 7), cy   # the last cycle of 21Z; r0 waits
    assert cy['waiting'][keys.index('2026-11-05T19')] == 5 and cy['working'][keys.index('2026-11-05T20')] is None
    n += 1
    _fl = ['{"at": "2026-11-05T21:12:38Z", "awake": ["router1", "orion"], "awake_free": 2, "closed_1h": 4, "judged": 1, "open_free": 9, "passed": 1, "posted": 2, "woken": 0}',
           '{"at": "2026-11-05T21:57:28Z", "awake": ["router1", "orion", "vega"], "awake_free": 3, "closed_1h": 5, "judged": 0, "open_free": 7, "passed": 0, "posted": 1, "woken": 1}',
           'not json']
    gh = gain_hours(NOW, {'caught_more': 1339, 'landed_tests': 218, 'goal': 'G2'}, log=log, state=st, ships=sl, flow=_fl)
    assert gh['hours'] == keys and sum(gh['landed']) == 104 and gh['caught_more'] == 1339 and len(gh['seats']) == 24 and gh['sources']['shipped']
    _i21 = keys.index('2026-11-05T21')
    assert (gh['cards_made'][_i21], gh['cards_closed'][_i21], gh['seats'][_i21], gh['open'][_i21], gh['supply_batches']) == (3, 5, 3, 7, 2), gh
    assert gh['cards_made'][_i21 - 1] is None and gh['land_kinds']['ship'][_i21] == 1, gh   # an hour with no pass: None, never 0
    n += 1
    # PLANTS (row t_2611170245492c3a31): the five mutants of tools/live_loop_feed.py that still survive on master.
    # atlas's FREE-MUTATE scored 10 survivors at a52ebbb1; on 9019b413e M01 (land PJ fallback), M02 (kill lands 0),
    # M04 (fleet_moves cap), M08 (running filter) and M09 (newest first) are already killed by plants below, so they
    # need none. Each plant here is a hand-written input and its expected value, never computed the way the code does.
    # M03: a land that names 0 tests lands NO row - a 0-test land is not a fleet move.
    _fm0 = fleet_moves(log='2026-11-05T00:43:00-05:00\tLand 0 tests here\n')
    assert _fm0 == [], _fm0
    n += 1
    # M05: a build exactly FH_EVERY_S old is NOT fresh (the test is a strict <), so it is rebuilt; a newer file is fresh.
    _fd5 = tempfile.mkdtemp(prefix='fh5_')
    _fp5 = os.path.join(_fd5, 'fleet_hour.json')
    json.dump({'at': 'x', 'seats': 1, 'working': 1, 'open': {}, 'waiting': ''}, open(_fp5, 'w'))
    _started = []
    _real_time, _real_sd = globals()['time'], globals()['start_detached']

    class _FakeClock:
        T = 1000000.0

        @staticmethod
        def time():
            return _FakeClock.T

    globals()['time'], globals()['start_detached'] = _FakeClock, (lambda *a, **k: _started.append(a))
    try:
        os.utime(_fp5, (_FakeClock.T - FH_EVERY_S, _FakeClock.T - FH_EVERY_S))
        fleet_hour_now(path=_fp5, spawn=True)
        _at_boundary = list(_started)
        _started.clear()
        os.utime(_fp5, (_FakeClock.T - FH_EVERY_S + 1, _FakeClock.T - FH_EVERY_S + 1))
        fleet_hour_now(path=_fp5, spawn=True)
        _newer = list(_started)
    finally:
        globals()['time'], globals()['start_detached'] = _real_time, _real_sd
    assert _at_boundary and not _newer, (_at_boundary, _newer)
    n += 1
    # M06: a lock 5 min old is busy (no second build); a lock 11 min old is free (exactly one build).
    _fd6 = tempfile.mkdtemp(prefix='fh6_')
    _fp6 = os.path.join(_fd6, 'fleet_hour.json')
    json.dump({'at': 'x', 'seats': 1, 'working': 1, 'open': {}, 'waiting': ''}, open(_fp6, 'w'))
    _lk6, _started6 = _fp6 + '.lock', []
    _now6 = time.time()
    _real_sd6 = globals()['start_detached']
    globals()['start_detached'] = lambda *a, **k: _started6.append(a)
    try:
        os.utime(_fp6, (_now6 - FH_EVERY_S * 3, _now6 - FH_EVERY_S * 3))
        open(_lk6, 'w').close()
        os.utime(_lk6, (_now6 - 300, _now6 - 300))
        fleet_hour_now(path=_fp6, spawn=True)
        _busy5 = list(_started6)
        _started6.clear()
        os.utime(_lk6, (_now6 - 660, _now6 - 660))
        fleet_hour_now(path=_fp6, spawn=True)
        _free11 = list(_started6)
    finally:
        globals()['start_detached'] = _real_sd6
    assert not _busy5 and _free11, (_busy5, _free11)
    n += 1
    # HELPER-PUBLISH (engine 11-26): the helper files' own job. (1) the round no longer starts sync_helper and says so, (2) leader_block and
    # fleet_hour_now are never skipped by the 90 s gate, (3) helper_publish runs on its own - a round whose budget is spent changes nothing - and
    # reports each file's age as published; one step failing never stops the others. Red on master: no helper_publish, sync_helper in the round.
    import inspect as _insp
    _msrc = _insp.getsource(main)
    assert "helper = 'own job" in _msrc and 'sync_helper()' not in _msrc and "'--helper-publish' in argv" in _msrc, 'the round still starts sync_helper'
    assert 'leader_block' in ESSENTIAL and 'fleet_hour_now' in ESSENTIAL, ESSENTIAL
    _hd = tempfile.mkdtemp(prefix='hpub_')
    _g = globals()
    _o = (_g['FH_FILE'], _g['LEADER_FILE'], sync_helper_run, fleet_hour_now, leader_block)
    _calls = []
    try:
        globals()['FH_FILE'], globals()['LEADER_FILE'] = os.path.join(_hd, 'fh.json'), os.path.join(_hd, 'ld.json')
        open(_g['FH_FILE'], 'w').write('{}')
        open(_g['LEADER_FILE'], 'w').write('{}')
        globals()['sync_helper_run'] = lambda: _calls.append('scp') or 'not due'
        globals()['fleet_hour_now'] = lambda: _calls.append('fh') or {}
        globals()['leader_block'] = lambda: (_ for _ in ()).throw(RuntimeError('deck build died'))     # one step failing never stops the others
        _hp = helper_publish()
        assert _calls == ['scp'] and 'fleet_hour.json 0.0 min old' in _hp \
            and 'leader_deck.json 0.0 min old' in _hp and 'scp: not due' in _hp, _hp   # fresh files: no rebuild
        _calls[:] = []
        _old = time.time() - 3600                                                # a file past its cadence: rebuilt
        os.utime(_g['FH_FILE'], (_old, _old))
        os.utime(_g['LEADER_FILE'], (_old, _old))
        _hp = helper_publish()
        assert _calls == ['scp', 'fh'] and 'leader_deck failed: deck build died' in _hp and 'scp: not due' in _hp, _hp
    finally:
        globals()['FH_FILE'], globals()['LEADER_FILE'], globals()['sync_helper_run'], globals()['fleet_hour_now'], globals()['leader_block'] = _o
    n += 1
    # M07: a fleet_hour file with no WAITING line reads waiting_n 0, never 1.
    _fp7 = os.path.join(tempfile.mkdtemp(prefix='fh7_'), 'fleet_hour.json')
    json.dump({'at': '2026-11-05T22:08:34Z', 'seats': 111, 'working': 29, 'open': {'0': 2, '1': 0, '11': 1},
               'waiting': 'no line here names the waiting seats'}, open(_fp7, 'w'))
    _fh7 = fleet_hour_now(path=_fp7, spawn=False)
    assert _fh7['waiting_n'] == 0 and _fh7['waiting'] == 'no line here names the waiting seats', _fh7
    n += 1
    # M10: the gain row's ships are the newest 6 of the window, the oldest one dropped.
    _sl7 = [json.dumps({'ship': 'S%02d' % i, 'ts': '2026-11-05T%02d:00Z' % (i + 10), 'go': 'g%d' % i})
            for i in range(7)]
    _gh7 = gain_hours(NOW, {'caught_more': 1, 'landed_tests': 1, 'goal': 'G2'}, log=log, state=st, ships=_sl7, flow=_fl)
    assert len(_gh7['ships']) == 6 and _gh7['ships'][0]['go'] == 'g6' and _gh7['ships'][-1]['go'] == 'g1', _gh7['ships']
    n += 1

    # LIVE-TRUTH-4 plant (the page said 'Tests landed 0 in 241 commits'): a test file landed under a plain subject counts,
    # and a 'Land ... 16 test files' commit whose diff names the same 16 files is 16, never 32. Red on master: only LAND_KINDS
    # subjects counted, so the seats' plain-subject landings (tools/test_versions_public.py, the layer tests) read 0.
    _glog = '\n'.join([
        '2026-11-05T21:30:00Z\ttkeo-ref-floor: the slow reference floors q90 at 0, and one frame enters that regime',
        'studies/layers/test_tkeo_energy_share.py',
        '2026-11-05T21:40:00Z\tLand PJ1 PJ2 (x): 16 test files, each passed alone'] +
        ['tools/test_a.py'] * 7 + ['tools/test_b.py'] * 9 +
        ["2026-11-05T21:50:00Z\tMerge commit 'abc' into HEAD"])
    _gl_t, _gl_c = land_hours(keys, _glog)
    assert _gl_t[_i21] == 17 and _gl_c[_i21] == 3, (_gl_t[_i21], _gl_c[_i21])
    assert _gl_t[keys.index('2026-11-05T21')] == 17, _gl_t
    n += 1
    # LIVE-TRUTH-4 plant: the RSI meter is served from its own file, and a due round starts its build ONCE (a lock), never
    # builds it inside the round. Red on master: main built it with within(rsi_build) and the served page read 'no answer
    # in 25 s'.
    import inspect
    _main_src = inspect.getsource(main)
    assert "data['rsi'] = rsi_now()" in _main_src and 'within(rsi_build' not in _main_src, 'the round still builds the meter'
    _rsid = tempfile.mkdtemp(prefix='rsi_file_')
    _rp = os.path.join(_rsid, 'rsi_meter.json')
    _spawned, _real_sd = [], globals()['start_detached']
    _C = 1.0e9

    def _fake_sd(lock, argv, cwd=None, spawn=None):
        _spawned.append(argv)
        open(lock, 'w', encoding='utf-8').write('1')
    globals()['start_detached'] = _fake_sd
    try:
        assert rsi_now(path=_rp, spawn=False) == {'error': 'the meter has no file yet (its own step builds it)'}
        json.dump({'at': '2026-11-05T22:00Z', 'hours': 24}, open(_rp, 'w', encoding='utf-8'))
        os.utime(_rp, (_C - 10, _C - 10))
        assert rsi_now(path=_rp, spawn=False, clock=lambda: _C) == {'at': '2026-11-05T22:00Z', 'hours': 24}
        os.utime(_rp, (_C - RSI_EVERY_S - 10, _C - RSI_EVERY_S - 10))
        _got = rsi_now(path=_rp, clock=lambda: _C)
        assert _got['at'] == '2026-11-05T22:00Z' and len(_spawned) == 1 and _spawned[0][-1] == '--rsi', _spawned
        json.dump({'at': '2026-11-05T23:00Z', 'hours': 24}, open(_rp, 'w', encoding='utf-8'))
        assert rsi_now(path=_rp, clock=lambda: _C)['at'] == '2026-11-05T23:00Z'
        assert len(_spawned) == 1, 'a live lock starts no second build'
    finally:
        globals()['start_detached'] = _real_sd
        import shutil
        shutil.rmtree(_rsid, ignore_errors=True)
    n += 1
    # LIVE-TRUTH-4 plant: the engine card names the engine's own claimed row even when the board wrote no assignee (the
    # served card read 'now on no board row' while engine held three); red on master: current_row required assignee.
    _erow = _task('t_261116191831df1b3b', '[D2] SHA-FETCH-FIRST: the lander fetches first', None, 'claimed',
                  '2026-11-16T19:18:31Z', lane='engine')
    _erow['created_by'], _erow['assignee'] = 'engine', None
    assert current_row('engine', [_erow]) is not None and current_row('engine', [_erow])['id'] == _erow['id']
    assert current_row('site', [_erow]) is None, 'a lane owner is not every lead'
    n += 1
    fd = tempfile.mkdtemp(prefix='fh_')
    fp = os.path.join(fd, 'fleet_hour.json')
    assert fleet_hour_now(path=fp, spawn=False) == {}
    json.dump({'at': '2026-11-05T22:08:34Z', 'seats': 111, 'working': 29, 'open': {'0': 2, '1': 0, '11': 1},
               'waiting': 'WAITING FOR CARDS: 75 silent seats on 12 runners have no open card they could take (r0 3)'}, open(fp, 'w'))
    fh = fleet_hour_now(path=fp, spawn=False)
    assert (fh['working'], fh['seats'], fh['open_total'], fh['waiting_n']) == (29, 111, 3, 75), fh
    n += 1
    got = []
    rr = running_rows(lambda p: got.append(p) or {'tasks': [
        {'id': 't_1', 'title': 'WORKFLOW panel-gain-upgrade (2 agents)', 'kind': 'build', 'lane': 'engine', 'status': 'running',
         'assignee': None, 'created_by': 'engine', 'created_at': '2026-11-05T22:07:38Z', 'claimed_at': None},
        {'id': 't_2', 'title': 'SUBLEAD forge r0-r2', 'kind': 'build', 'status': 'running', 'agent': 'forge', 'created_at': '2026-11-05T20:00:00Z'},
        {'id': 't_3', 'title': 'done one', 'status': 'done'}], 'count': 3, 'more': False})
    assert 'fleet=engine&status=running' in got[0] and rr['count'] == 2 and [r['id'] for r in rr['rows']] == ['t_1', 't_2'], rr
    assert rr['rows'][1]['who'] == 'forge' and rr['rows'][0]['who'] == 'engine'
    n += 1
    # 11-07: the usage build runs detached (it took 79 s of a killed run): a due run starts it once, the next sees it running
    global USAGE_DIR
    real_ud, real_po = USAGE_DIR, subprocess.Popen
    USAGE_DIR = tempfile.mkdtemp(prefix='usage_')
    spawned = []
    subprocess.Popen = lambda *a, **k: spawned.append(a[0])
    try:
        assert refresh_usage() == 'usage build started' and refresh_usage() == 'usage build running' and len(spawned) == 1
        assert spawned[0][-3:] == ['usage', '--out', USAGE_DIR]
    finally:
        USAGE_DIR, subprocess.Popen = real_ud, real_po
    # 11-07: every stage records its seconds as the run goes; a stage that raises still records them; nothing is wrapped twice
    sp = os.path.join(tempfile.mkdtemp(prefix='stages_'), 's.json')
    tk = [100.0]

    def _slow():
        tk[0] += 7
        return 1

    def _boom():
        tk[0] += 2
        raise ValueError('x')
    gg = {'slow': _slow, 'boom': _boom}
    time_stages(('slow', 'boom', 'absent'), sp, gg, clock=lambda: tk[0])
    assert gg['slow']() == 1
    try:
        gg['boom']()
    except ValueError:
        pass
    assert json.load(open(sp))['stages'] == {'slow': 7.0, 'boom': 2.0}
    time_stages(('slow',), sp, gg)
    assert gg['slow'].__wrapped__ is _slow
    tk2 = [0.0]
    gb = {'gain_block': lambda: 'ran', 'write': lambda: 'wrote'}
    time_stages(('gain_block', 'write'), sp, gb, clock=lambda: tk2[0], budget=120)
    tk2[0] = 130.0
    try:
        gb['gain_block']()
        raise AssertionError('an optional stage past the budget must be skipped')
    except FeedBudget:
        pass
    assert gb['write']() == 'wrote' and json.load(open(sp))['stages']['gain_block'] == 'skipped'
    # FEED-CORE-FIRST (engine 11-28): past the budget the stages behind At work now still run while another optional stage
    # is still skipped; the world and agents blocks are never stages the gate can reach (or they are ESSENTIAL).
    # Red without the change: running_rows raised FeedBudget ('running_rows skipped: the run is past 90 s').
    tk4 = [0.0]
    gk = {'running_rows': lambda: {'rows': [], 'count': 0}, 'gain_block': lambda: 'ran'}
    time_stages(('running_rows', 'gain_block'), sp, gk, clock=lambda: tk4[0], budget=FEED_BUDGET_S)
    tk4[0] = FEED_BUDGET_S + 40.0
    try:
        _rr = gk['running_rows']()
    except FeedBudget as _e:
        raise AssertionError('FEED-CORE-FIRST: running_rows past the budget must still run (%s)' % _e)
    try:
        gk['gain_block']()
        raise AssertionError('FEED-CORE-FIRST: gain_block past the budget must still be skipped')
    except FeedBudget:
        pass
    _st4 = json.load(open(sp))['stages']
    assert _rr == {'rows': [], 'count': 0} and isinstance(_st4['running_rows'], (int, float)) and \
        _st4['gain_block'] == 'skipped', _st4
    assert all(_k in ESSENTIAL or _k not in TIMED for _k in ATW_CORE), (ATW_CORE, ESSENTIAL)
    import inspect as _insp4
    _msrc4 = _insp4.getsource(main)
    assert _msrc4.index("mark('world')") < _msrc4.index("put(data, 'agents'") < _msrc4.index('flush_page(base)'), \
        'FEED-CORE-FIRST: the world and agents blocks are built before the first flush, ~10-25 s into the round'
    n += 1
    # LIVE-PAGE-FROZEN (11-13 05:23:58Z): the page is a LOCAL file write, so it runs even with the deadline spent; the
    # measured round reached it with under 2 s left and the old wrapper skipped it, leaving the page 25 min stale.
    gb2 = {'write': lambda: 'wrote'}
    time_stages(('write',), sp, gb2, caps={'write': 10})
    old_born, old_deadline = BORN, DEADLINE
    try:
        globals()['BORN'] = time.time() - (DEADLINE - 0.5)
        assert gb2['write']() == 'wrote' and isinstance(json.load(open(sp))['stages']['write'], (int, float))
    finally:
        globals()['BORN'] = old_born
        globals()['DEADLINE'] = old_deadline
    n += 1
    # 11-08: the budget counts from the process start (imports included), and a slow read is cut at its own limit
    tk3 = [50.0]
    gc = {'gain_block': lambda: 'ran'}
    time_stages(('gain_block',), sp, gc, clock=lambda: tk3[0], budget=90, born=0.0)
    tk3[0] = 95.0
    try:
        gc['gain_block']()
        raise AssertionError('the budget must count from the process start')
    except FeedBudget:
        pass
    t0 = time.time()
    try:
        within(lambda: time.sleep(5), 0.2)
        raise AssertionError('a read past its limit must raise')
    except TimeoutError:
        pass
    assert time.time() - t0 < 2 and within(lambda: 7, 1) == 7
    # 11-10: a run the jobs runner killed (a stage still running, or no write) is kept in <path>.killed.jsonl
    kp = sp + '.killed.jsonl'
    if os.path.exists(kp):
        os.remove(kp)
    json.dump({'pid': 1, 'start': 0, 'stages': {'read_box': 3.0, 'write': 0.1, 'publish_hub': {'running': 170.0}}}, open(sp, 'w'))
    assert note_killed(sp) is True
    json.dump({'pid': 2, 'start': 0, 'stages': {'read_box': 3.0, 'write': 0.1, 'publish_hub': 2.0}}, open(sp, 'w'))
    assert note_killed(sp) is False
    json.dump({'pid': 3, 'start': 0, 'stages': {'read_box': 3.0}}, open(sp, 'w'))
    assert note_killed(sp) is True
    assert [json.loads(x)['pid'] for x in open(kp)] == [1, 3]
    os.remove(kp)
    # 11-10: the goal meter's build and gain_hours are cut at GOAL_BUILD_S (a stall there got the run KILLED, in no stage)
    _gb = dict(globals())
    try:
        import types as _ty
        sys.modules['fleet_goal_feed'] = _ty.SimpleNamespace(build=lambda: time.sleep(3) or {'late': 1})
        globals()['GOAL_BUILD_S'] = 0.2
        t0 = time.time()
        try:
            goal_build()
            raise AssertionError('a goal build past its limit must raise')
        except TimeoutError:
            pass
        assert time.time() - t0 < 2
    finally:
        sys.modules.pop('fleet_goal_feed', None)
        globals()['GOAL_BUILD_S'] = _gb['GOAL_BUILD_S']
    try:
        within(lambda: 1 / 0, 1)
        raise AssertionError('an error inside must reach the caller')
    except ZeroDivisionError:
        pass
    # CAP-FROM-LEFT (11-12, site 70985): late in the run a capped build gets only what is left minus the write reserve
    _born = globals()['BORN']
    try:
        globals()['BORN'] = time.time() - (DEADLINE - WRITE_RESERVE_S - 5)       # 5 s left after the reserve
        assert 4 <= left_for(40) <= 5 and left_for(2) == 2, left_for(40)
        globals()['BORN'] = time.time() - DEADLINE                               # past the deadline: no time
        assert left_for(40) == 0.0
        ran = []
        try:
            within(lambda: ran.append(1), left_for(40))
            raise AssertionError('a build with no time left must raise')
        except TimeoutError:
            pass
        assert ran == [], 'a build with no time left is never started'
        globals()['BORN'] = time.time()
        assert left_for(40) == 40, 'early in the run the cap is the build\'s own'
    finally:
        globals()['BORN'] = _born
    n += 1
    # LIVE-FIT (11-12, engine 17:07Z): a network/hub step is cut at its cap, the page is still written after it, and the
    # log names the step - the raw call proves the old code would run it to the end (red without the cap).
    import contextlib as _ctx
    import io as _io
    _born3 = globals()['BORN']
    try:
        globals()['BORN'] = time.time()
        out = _io.StringIO()
        started, wrote = [], []

        def _slow_net():
            started.append(1)
            time.sleep(2.0)
            return 'late'

        gd = {'slow_net': _slow_net, 'write': lambda: wrote.append(1) or 'wrote'}
        with _ctx.redirect_stdout(out):
            time_stages(('slow_net',), os.path.join(tempfile.mkdtemp(prefix='fit_'), 's.json'), gd, caps={'slow_net': 0.5})
            t0 = time.time()
            try:
                gd['slow_net']()
                raise AssertionError('a network step past its cap must be cut')
            except TimeoutError:
                pass
            cut = time.time() - t0
            gd['write']()                                   # main always reaches write(): the page is written
        log = out.getvalue()
        assert cut < 1.5 and started == [1] and wrote == [1], (cut, started, wrote)
        assert 'slow_net: start' in log and 'slow_net: cut at 0s' in log, log
        t0 = time.time()
        _slow_net()                                        # the OLD code: the same step runs its full 2 s
        assert time.time() - t0 > 1.5, 'the plant must show the old code runs past the cap'
        globals()['BORN'] = time.time() - DEADLINE         # no time left: the step is skipped, never started
        ran2 = []
        ge = {'late_net': lambda: ran2.append(1)}
        with _ctx.redirect_stdout(_io.StringIO()):
            time_stages(('late_net',), os.path.join(tempfile.mkdtemp(prefix='fit2_'), 's.json'), ge, caps={'late_net': 5})
            try:
                ge['late_net']()
                raise AssertionError('a step with no time left must be skipped')
            except FeedBudget:
                pass
        assert ran2 == [], ran2
    finally:
        globals()['BORN'] = _born3
    # LIVE-NOW PLANTS (engine 11-15, row t_2611150131016a6fb8): the world is drawn from what runs TODAY. Each of the three
    # is red on the code it replaces - one error blanking the whole world, the retired list dropped, agent_ctl outvoting the
    # hub's own work_status.
    _tmpc = os.path.join(tempfile.gettempdir(), 'world_agents_last_selftest.json')
    _w = world_build(now=1000, agents_cache=_tmpc, src={'laptop': lambda now: {'id': 'laptop', 'cpu_pct': 7.5},
                                    'phone': lambda now: (_ for _ in ()).throw(RuntimeError('adb: no device')),
                                    'phones': lambda now: (_ for _ in ()).throw(RuntimeError('hub: no presence')),
                                    'agents': lambda now: [{'name': 'orion', 'machine': 'laptop', 'state': 'working'}],
                                    'rsi': lambda now: {'batches_running': 1}})
    assert _w['machines'][1]['id'] == 'phone' and 'not readable' in _w['machines'][1]['error'], _w['machines'][1]
    assert 'not readable' in (_w.get('phones_error') or ''), _w.get('phones_error')   # LIVE-TRUST-A: said, not guessed
    # LIVE-TRUST-A plant (forge 11-17 03:3xZ): TWO phones are TWO machines, in their own presence's names, and the guard's
    # single 'phone' machine is not drawn beside them. Red on the code it replaces (one machine called 'phone').
    _wp = world_build(now=1000, agents_cache=_tmpc, src={'laptop': lambda now: {'cpu_pct': 5.0},
                                    'phone': lambda now: {'id': 'phone', 'seats': []},
                                    'phones': lambda now: [{'id': 'phone_s23', 'state': 'awake', 'seats': [{'seat': 1}]},
                                                           {'id': 'phone_honor', 'state': 'awake',
                                                            'seats': [{'seat': 1}, {'seat': 2}]}],
                                    'agents': lambda now: [], 'rsi': lambda now: {}})
    assert [m['id'] for m in _wp['machines']] == ['laptop', 'phone_s23', 'phone_honor', 'box'], _wp['machines']
    assert [len(m.get('seats') or []) for m in _wp['machines'][1:3]] == [1, 2], _wp['machines']
    assert not _wp.get('phones_error'), _wp.get('phones_error')
    assert _w['machines'][2]['id'] == 'box' and 'seats' in _w['machines'][2], 'BOX-MACHINE: the fund box is on the page'
    assert _w['machines'][0]['cpu_pct'] == 7.5 and _w['agents'][0]['name'] == 'orion', _w
    assert _w['retired'] == ['gh', 'gh2', 'runner_rooms', 'grid'], _w['retired']
    # FX-WORLDSLOT plant (engine 11-15): a slow source is cut at W_SRC_S and marked in its own place; the rest still writes.
    # Red on the code it replaces: the sources ran in a row, so a slow one held the whole world past its slot (blanked).
    global W_SRC_S
    _keep, W_SRC_S = W_SRC_S, 1
    _slow_done = []                                   # ORDER-NOT-CLOCK: set when the slow source finishes its sleep
    import threading
    _slow_ev = threading.Event()                      # the slow source waits on this instead of a wall-clock sleep
    try:
        _t0 = time.time()
        _ws = world_build(now=1000, agents_cache=_tmpc, src={'laptop': lambda now: {'cpu_pct': 3.0}, 'phone': lambda now: {'seats': []},
                                         'phones': lambda now: [],
                                         'agents': lambda now: (_slow_ev.wait(60), _slow_done.append(1), [])[2],
                                         'rsi': lambda now: {'x': 1}})
        _dt = time.time() - _t0
        _cut_held = not _slow_done                    # the world returned while the slow source still slept
    finally:
        W_SRC_S = _keep
        _slow_ev.set()                                # let the slow source finish (never a 10 s sleep for the plant)
    # FLAKE-FIX (engine_helper2 11-19, FIX seq 80591): the bound was 2.5 s for a 1 s cap, and a loaded laptop (thread starts at idle
    # priority) read 2.6 s with the cut working; world_build is 1.0 s here on master and branch alike. What the plant proves is
    # that the world does NOT wait for the slow source: any bound under 4 s keeps that (sources run in a row read >= 4 s).
    # ORDER-NOT-CLOCK (engine 11-20, FIX seq on LIVE-TRUE-LAND: 7.0 s read on a loaded laptop; WORLD-CUT-PLANT 12-07): the proof is
    # the ORDER - the world returned while the source still waited - never a wall-clock bound that load can break. _dt is printed
    # in the message for a reader, it is NOT asserted: a loaded laptop could take 10 s to even reach the join with the cut working.
    assert _cut_held, 'the world waited for one slow source (the cut did not hold: world %.1f s, the source finished first)' % _dt
    assert 'no answer in 1 s' in (_ws.get('agents_error') or ''), _ws
    assert _ws['machines'][0]['cpu_pct'] == 3.0 and _ws['rsi'] == {'x': 1}, _ws
    # forge FIRST, as the mother ship (engine 11-15 01:53Z)
    assert _w['ships'][0]['name'] == 'forge' and _w['ships'][0]['role'] == 'the mother ship', _w['ships']
    _ag = world_agents(reg=[{'id': 'orion', 'work_status': 'working', 'task': 'a row now', 'model': 'm'}],
                       ctl=[{'name': 'orion', 'harness': 'opencode', 'where': 'laptop', 'health': 'awake',
                             'running': True}], done={'orion': 3}, app={}, modes={}, table=[])
    assert len(_ag) == 1 and _ag[0]['state'] == 'working', _ag
    assert _ag[0]['done_24h'] == 3 and _ag[0]['harness'] == 'opencode' and _ag[0]['machine'] == 'laptop', _ag
    # WARM-CTL-TIMEOUT: the detached refresh waits long enough for agent_ctl list (23.5 s measured 11-15 18:3xZ)
    assert globals().get('WARM_CTL_S', 0) >= 45, 'the --warm-ctl child must wait at least 45 s (agent_ctl list is over 14 s)'
    _src = open(os.path.abspath(__file__), encoding='utf-8').read()
    assert 'world_ctl_run(timeout=WARM_CTL_S)' in _src, 'the --warm-ctl path passes WARM_CTL_S'

    # RSI-TRUE-INPUTS: under gh_off the rsi section is judged on the inputs that run, never the retired orchestrator files
    _o = globals()['_rsi_gh_off']
    globals()['_rsi_gh_off'] = lambda: True
    try:
        _rn = [x.get('name') for x in section_inputs()['rsi'] if isinstance(x, dict)]
    finally:
        globals()['_rsi_gh_off'] = _o
    assert not any('orchestrator' in str(n) or 'autopilot' in str(n) for n in _rn) and any('text_layer_land.json' in str(n) for n in _rn) and not any('loop2.log' in str(n) for n in _rn), _rn

    # STATE-TRUTH (engine 11-16): an up seat is never 'stopped' because the hub's presence word is old
    assert world_state({'work_status': 'offline'}, {'running': True}) == 'waiting'
    assert world_state({'work_status': 'deaf'}, {'running': True, 'health': 'deaf', 'waiter': False}) == 'waiting'
    assert world_state({'work_status': 'offline'}, {'running': False, 'health': 'working'}) == 'working'   # the phone
    assert world_state({'work_status': 'offline'}, {'running': False, 'health': 'stopped'}) == 'stopped'
    # BOT-ROW (site 11-15 15:25Z): stale task words are dropped, a fund figure never reaches the page, stale 'working' waits
    _bot = world_agents(reg=[{'id': 'bot', 'work_status': 'working', 'task': 'hlev book, safety 257.02', 'task_age_s': 762604,
                              'last_msg_age_s': 1828, 'model': 'm'}], ctl=[], done={}, app={}, modes={}, table=[])
    assert _bot[0]['row'] == '' and _bot[0]['state'] == 'waiting', _bot
    assert world_row({'task': 'safety 257.02 on the book', 'task_age_s': 60}) == '', 'a fund figure is never shown'
    assert world_row({'task': 'W33: drift_feed incremental', 'task_age_s': 60}) == 'W33: drift_feed incremental'
    assert world_stale('working', {'task_age_s': 762604, 'last_msg_age_s': 30}) == 'working', 'a talking agent still works'
    # APP-ALIVE (the admin 11-15 ~02:00Z): an open app session beats agent_ctl's "stopped" and the hub's "offline", an app
    # agent the other sources lack is added, and a failed board read gives done_24h None, never a crash or a 0
    _ga = world_agents(reg=[{'id': 'site', 'work_status': 'offline', 'task': 'the look', 'model': 'm'}],
                       ctl=[{'name': 'site', 'harness': 'claude', 'where': 'laptop', 'health': 'stopped', 'running': False}],
                       done={'site': 2}, modes={}, table=[], app={'site': {'state': 'working', 'session': 'local_s', 'title': 't', 'model': 'o', 'age_s': 9},
                                              'site2': {'state': 'waiting', 'session': 'local_t', 'title': 'u', 'model': 'o', 'age_s': 900}})
    _by = {a['name']: a for a in _ga}
    assert _by['site']['state'] == 'working' and _by['site']['row'] == 'the look' and _by['site']['done_24h'] == 2, _ga
    assert _by['site2']['state'] == 'waiting' and _by['site2']['harness'] == 'claude app' and _by['site2']['done_24h'] == 0, _ga
    _ov = app_overlay([], None, {'site': {'state': 'working', 'session': 's', 'title': 't', 'model': 'o', 'age_s': 1}})
    assert _ov[0]['done_24h'] is None and _ov[0]['state'] == 'working', _ov     # no board read: None, never 0
    # LIVE-FEED-FIXES (engine 11-15). (1) lyra paused at 03:19Z was drawn 'working' from the hub's stale heartbeat: a
    # paused mode (the mode file or agent_ctl's 'dormant') reads paused, no process reads stopped, the hub notwithstanding
    _fx = {a['name']: a for a in world_agents(
        reg=[{'id': 'lyra', 'work_status': 'working'}, {'id': 'vega', 'work_status': 'working'},
             {'id': 'nous1', 'work_status': 'working'}, {'id': 'orion', 'work_status': 'working', 'task': 'W40 row'},
             {'id': 'phone1', 'work_status': 'offline', 'runs_on': 'laptop'}, {'id': 'phone4', 'runs_on': 'laptop'}],
        ctl=[{'name': 'lyra', 'where': 'laptop', 'running': False, 'health': 'dormant'},
             {'name': 'vega', 'where': 'laptop', 'running': False, 'health': 'stopped'},
             {'name': 'nous1', 'where': 'laptop', 'running': True, 'health': 'awake'},
             {'name': 'orion', 'where': 'laptop', 'running': True, 'health': 'awake'},
             {'name': 'phone', 'where': 'phone', 'running': False, 'health': 'stopped'}],
        done={}, app={}, modes={'lyra': 'paused', 'nous1': 'paused', 'forge': 'day'}, table=[])}
    assert _fx['lyra']['state'] == 'paused' and _fx['nous1']['state'] == 'paused', _fx
    assert _fx['vega']['state'] == 'stopped' and _fx['orion']['state'] == 'working', _fx
    assert world_state({'work_status': 'working'}, {}, 'paused') == 'paused'
    # DESK-NOT-PAUSED (site 92889): the laptop's paused mark never pauses a seat running on the desktop; a laptop one stays paused
    assert world_state({}, {'where': 'desktop', 'running': True, 'health': 'awake'}, 'paused') == 'waiting'
    assert world_state({}, {'where': 'laptop', 'running': False, 'health': 'dormant'}, 'paused') == 'paused'
    assert world_state({}, {'where': 'desktop', 'running': False, 'health': 'dormant'}, 'paused') == 'paused'
    # DESK-NOT-PAUSED-2 (site 92913): a desktop seat its desktop reads STOPPED shows stopped, never hidden as paused
    # (red before: the 'running is True' test drew it paused); a desktop-app seat ('desktop app', nous1/mira/site2) stays paused
    assert world_state({}, {'where': 'desktop', 'running': False, 'health': 'stopped'}, 'paused') == 'stopped'
    assert world_state({}, {'where': 'desktop app', 'running': False, 'health': 'stopped'}, 'paused') == 'paused'
    assert world_state({'work_status': 'working'}, {'running': None}) == 'working'     # unknown (the bot): not "no process"
    # (2) the phone sits on the phone. ROSTER-ONLY (the admin 11-16 21:1xZ, "PHONE 1-4 ... ARE OLD AND DEAD NAMES"): the
    # registry's phone1 and phone4 are not in agent_ctl's roster, so they are not listed; the phone is its one seat
    assert [_fx[k]['machine'] for k in ('phone', 'orion')] == ['phone', 'laptop'] and not {'phone1', 'phone4'} & set(_fx), _fx
    _ps = {a['name']: a for a in world_agents(
        reg=[{'id': 'phone', 'work_status': 'working'}, {'id': 'phone1', 'work_status': 'offline', 'runs_on': 'laptop'}],
        ctl=[{'name': 'phone', 'where': 'phone', 'running': False, 'health': 'working'}],
        done={}, app={}, modes={}, table=[])}
    assert _ps['phone']['state'] != 'stopped' and 'phone1' not in _ps, _ps
    assert world_machine('phones_guard', 'laptop') == 'laptop' and world_machine('x', 'desktop app') == 'laptop'
    _wp = world_build(now=1000, agents_cache=_tmpc, src={'laptop': lambda now: {}, 'phone': lambda now: {'seats': []}, 'phones': lambda now: [], 'rsi': lambda now: {},
                                     'agents': lambda now: [_fx['phone'], _fx['orion']]})
    assert [x['agent'] for x in _wp['machines'][1]['seats']] == ['phone'], _wp['machines'][1]
    # ROSTER-ONLY PLANT (t_261116211440ed3e40): registry-only names never reach the world - groq on a fresh 'working' word
    # too (the old retired flag folded only stopped/paused names, so it was drawn at work); an open app session stays
    # (engine_helper2 has no agent_ctl line); no agent_ctl answer = roster unknown, the rows stand. Red on the old code.
    _ro = [a['name'] for a in world_agents(
        reg=[{'id': 'groq', 'work_status': 'working', 'task': 'a row', 'task_age_s': 60, 'last_msg_age_s': 30},
             {'id': 'cc_app', 'work_status': 'offline'}, {'id': 'phone3', 'work_status': 'offline', 'runs_on': 'laptop'},
             {'id': 'orion', 'work_status': 'working', 'task': 'x'}],
        ctl=[{'name': 'orion', 'where': 'laptop', 'running': True, 'health': 'awake'}, {'name': 'phone', 'where': 'phone', 'health': 'awake'}],
        done={}, app={'engine_helper2': {'state': 'waiting', 'session': 'local_h2', 'title': 'h2', 'model': 'm', 'age_s': 60}},
        modes={}, table=[])]
    assert sorted(_ro) == ['engine_helper2', 'orion', 'phone'], _ro
    _rk = [a['name'] for a in world_agents(reg=[{'id': 'orion', 'work_status': 'working'}, {'id': 'lyra'}], ctl=[],
                                           done={}, app={}, modes={}, table=[])]
    assert sorted(_rk) == ['lyra', 'orion'], _rk
    # (3) world.rsi: main() hands world_rsi the meter it built (a dict); it was called as a function ("'dict' object is
    # not callable" on the live page 11-15) - now the world carries the meter whole, the keys rsiHead() reads
    _m = {'at': '2026-11-15T03:59Z', 'hours': 24, 'last_h': {'explore': 1.0, 'hunt': None, 'gate': 2.0, 'implant': None},
          'limit_h': {'explore': 3, 'hunt': 6, 'gate': 12, 'implant': 36}, 'explore': {'cards_queued': 2, 'arms_waiting': 1},
          'hunt': {'finished': 0}, 'gate': {'fresh_reads': 0}, 'implant': {'ships': 0}, 'waiting': [], 'stalls': []}
    _wr = world_build(now=1000, agents_cache=_tmpc, src={'laptop': lambda now: {}, 'phone': lambda now: {}, 'phones': lambda now: [], 'agents': lambda now: [],
                                     'rsi': lambda now: world_rsi(meter=_m, now=now)})['rsi']
    assert 'error' not in _wr, _wr
    # CACHE-SAFE plants: an empty agent list is never kept as the last good, and a last good stamped 1970 is never read.
    # CACHE-SAFE-JUDGES (LIVE-TRUTH-4 fold, antares M1/M2 of 6aa7e8e7): the plants use their own directory per run (no
    # shared %TEMP% names two seats can fight over) and remove it; the 1970-WRITE clause (now < 1.7e9) gets a plant of its
    # own - pointing the module's W_AGENTS_LAST at a temp file, a test clock never writes it (red on a mutant that drops
    # the clock guard: the file appears with at=1970-01-01T00:16:40Z).
    import shutil
    _cd = tempfile.mkdtemp(prefix='llf-cache-')
    _tc2 = os.path.join(_cd, 'last2.json')
    _tc3 = os.path.join(_cd, 'last3.json')
    try:
        world_build(now=1.8e9, agents_cache=_tc2, src={'laptop': lambda now: {}, 'phone': lambda now: {}, 'phones': lambda now: [], 'agents': lambda now: [],
                                                        'rsi': lambda now: {}})
        assert not os.path.exists(_tc2), 'CACHE-SAFE: an empty list was written as the last good'
        json.dump({'at': '1970-01-01T00:16:40Z', 'agents': [{'name': 'ghost'}]}, open(_tc2, 'w', encoding='utf-8'))
        _wg = world_build(now=1.8e9, agents_cache=_tc2, src={'laptop': lambda now: {}, 'phone': lambda now: {},
                                                              'agents': lambda now: {'error': 'no answer in 12 s'}, 'rsi': lambda now: {}})
        assert [a.get('name') for a in _wg['agents']] == [], 'CACHE-SAFE: a 1970 last good was read'
        _keep_last = globals()['W_AGENTS_LAST']
        globals()['W_AGENTS_LAST'] = _tc3
        try:
            world_build(now=1000, src={'laptop': lambda now: {}, 'phone': lambda now: {}, 'phones': lambda now: [],
                                       'agents': lambda now: [{'name': 'orion', 'machine': 'laptop'}], 'rsi': lambda now: {}})
        finally:
            globals()['W_AGENTS_LAST'] = _keep_last
        assert not os.path.exists(_tc3), 'CACHE-SAFE: a test clock wrote the live last good (at=1970)'
    finally:
        shutil.rmtree(_cd, ignore_errors=True)
    assert all(k in _wr for k in ('at', 'hours', 'last_h', 'limit_h', 'explore', 'hunt', 'gate', 'implant', 'waiting',
                                  'stalls', 'batches_running', 'arms_waiting')), sorted(_wr)
    assert _wr['arms_waiting'] == 1 and _wr['last_h'] == _m['last_h'], _wr
    # (4) the retired parts are not named in the page the feed deploys (its shown text and hints)
    assert page_retired('<body><p>one GitHub job holds 9 agents</p><b title="the grid node">x</b></body>'), 'plant'
    assert page_retired('<body><style>.a{display:grid}</style><div class="grid" id="runners">Machines</div></body>') == []
    assert page_retired('<body><script>x.textContent="The grid nodes of our account"</script></body>'), 'plant js'
    assert page_retired('<body><script>st.textContent=".v{display:grid;grid-template-columns:repeat(3, 1fr);gap:8px}"+'
                        '\'.w h3{display:none}.x{display:grid;min-height:calc(100vh - 150px)\'</script></body>') == [], 'css in js'
    assert page_retired('<body><script>x.innerHTML="<b>{the grid is gone}</b>"</script></body>'), 'prose in braces'
    assert page_retired('<body><script>var K={\'called no tool of the room\':1},c=r.kind===\'runner\';'
                        'h=\'<b class="room x">\'+n+\' seats</b>\'</script></body>') == []
    assert page_retired('<body><script>h+=\'<section class="vfs-card" style="grid-area:s\'+i+\'">\'</script></body>') == [], \
        'GRID-AREA: a CSS declaration in a built tag is code'
    assert page_retired('<body><script>x.textContent="the grid nodes are back"</script></body>'), 'GRID-AREA: prose still counts'
    _left = page_retired(open(PAGE_SRC, encoding='utf-8').read())
    assert _left == [], _left
    # LIVE-NOW-FAST (engine 11-15 01:48Z, row t_261115014827d89dfa): agent_ctl costs 11.7 s against a 20 s slice, so a warm
    # cache must answer with NO subprocess at all, and a 401 from the tasks list must be 0 counts, never an exception.
    _c0, _t0 = globals()['W_CACHE'], globals()['W_CTL_TTL']
    globals()['W_CACHE'] = os.path.join(tempfile.mkdtemp(prefix='wctl_'), 'c.json')
    _CTL.clear()                                         # CTL-ONCE: this check is its own round
    try:
        with open(W_CACHE, 'w', encoding='utf-8') as f:
            json.dump({'at': time.time(), 'ctl': [{'name': 'orion', 'harness': 'opencode', 'where': 'laptop'}]}, f)
        _o_run = subprocess.run
        subprocess.run = lambda *a, **k: (_ for _ in ()).throw(AssertionError('agent_ctl must not run on a warm cache'))
        try:
            _got = world_agent_ctl()
        finally:
            subprocess.run = _o_run
        assert _got and _got[0]['name'] == 'orion', _got
        try:
            _d = world_done_24h()
        except RuntimeError as _e:                  # the board unreadable: null + the reason, never 0
            _d = None
        assert _d is None or isinstance(_d, dict), _d
    finally:
        globals()['W_CACHE'], globals()['W_CTL_TTL'] = _c0, _t0
    n += 1
    # LIVE-TRUE (engine 11-15): the chain from a planted gain_chain_read result, each stage ok/BRK with its counts and why
    # and the first break; the newest ships from VERSIONS.md and the ship log
    _plant = {'generated': '2026-11-15T08:00:00Z', 'first_break': 'pending', 'first_break_why': 'autoship_state not written in 6 h',
              'stages': [{'stage': 'hall', 'ok': True, 'tags': 4, 'age_min': 3.0, 'why': ''},
                         {'stage': 'pending', 'ok': False, 'arms_pending': 2, 'autoship_waiting': 1,
                          'why': 'autoship_state not written in 6 h'},
                         {'stage': 'fresh', 'ok': True, 'confirmed': 3, 'other': 1, 'why': ''},
                         {'stage': 'ship', 'ok': False, 'shipped': 0, 'why': 'no shipped rows'},
                         {'stage': 'version', 'ok': True, 'last_v': 68, 'what': 'ADA 9m tight', 'why': ''}]}
    _ch = chain_block(read=lambda: _plant)
    assert [s['state'] for s in _ch['stages']] == ['ok', 'BRK', 'ok', 'BRK', 'ok'], _ch
    assert _ch['stages'][1]['arms_pending'] == 2 and _ch['stages'][1]['why'] and _ch['stages'][4]['last_v'] == 68, _ch
    assert _ch['first_break'] == 'pending' and _ch['at'] == '2026-11-15T08:00:00Z', _ch
    _vd = os.path.join(tempfile.mkdtemp(prefix='ships_'), 'VERSIONS.md')
    with open(_vd, 'w', encoding='utf-8') as _f:
        for _i in (66, 68, 67):
            _f.write('| V%d | XRP 6m | wt_n4 x1.25 | 1 | 2 | +%d%% | 24 / 0 | p | ev | GO, sent to the bot 00:20Z 11-1%d (store) |\n'
                     % (_i, _i - 60, _i - 60))
        _f.write('| # | coin | what | b | a | g | acc | p | ev | state |\n')
    _sl = ['{"ship": "S1", "ts": "2026-11-13T20:41Z", "go": "ADA 9m tight"}', '{"ship": "S1", "ts": "2026-11-13T20:41Z", "go": "dup"}',
           'not json', '{"ship": "S0", "ts": "2026-11-12T10:00Z", "go": "XRP"}']
    _sh = ships_block(_vd, _sl, n=2, mtime=lambda p: 1763000000.0)     # VERSIONS.md written 2025-11-13T02:13:20Z
    assert [v['v'] for v in _sh['versions']] == [68, 67] and _sh['versions'][0]['date'] == '11-18 00:20Z', _sh
    assert [s['ship'] for s in _sh['log']] == ['S1', 'S0'] and _sh['at'] == '2026-11-13T20:41:00Z', _sh
    n += 1
    # LIVE-INPUTS (item 2): a section is alive only while EVERY input is within its cadence, and it carries inputs_at (the
    # newest input time). Plant: check_item2 is red on the old marks, which read rsi alive from its own build time.
    check_item2(sys.modules[__name__])
    try:
        check_item2(_OldMarks)
        raise RuntimeError('plant: the item 2 check must be red on the old marks')
    except AssertionError:
        pass
    _now = _epoch_of('2026-11-15T17:00:00Z')
    _ages = {'/a': 300, '/b': 3000, '/old': 700, '/ev': 40 * 3600}
    _mt = lambda p: _now - _ages[p] if p in _ages else (_ for _ in ()).throw(OSError(p))   # noqa: E731
    _sp = {'x': [_job('a', '/a'), _job('b', '/b', 3600, 'an hourly job')], 'y': [_job('a', '/a'), _job('old', '/old')],
           'e': [_event('ev', '/ev')], 'g': [_gh('the runner rooms')], 'r': [_rd('the hub', 'hub')], 'gone': [_job('m', '/missing')],
           'lst': [_job('a', '/a')], 'routes': [_job('a', '/a')]}
    _dd = {'x': {'at': 'now'}, 'y': {'at': 'now'}, 'e': {}, 'g': {}, 'r': {}, 'gone': {}, 'lst': [1, 2], 'routes': {'config': []},
           'u': {}, 'err': {'error': 'no answer in 10 s'}}
    _sm = section_marks(_dd, now=_now, reads={'hub': {'ok': False, 'at': None, 'why': 'HTTP 503'}}, mtime=_mt, off=True,
                        specs=dict(_sp, err=[_job('a', '/a')]), errors={})
    assert _sm['x']['alive'] is True and _sm['x']['inputs_at'] == _iso(_now - 300) and _sm['x']['age_min'] == 5.0, _sm['x']
    assert _sm['y']['alive'] is False and 'old: not written in 12 min (its cadence 10 min)' in _sm['y']['why'], _sm['y']
    # JOB-GRACE (engine_helper 11-30, row t_2611300653104d8e6f): a writer one minute late is alive, a stopped one is dead.
    # Red without the change: cadence + 30 s read 'not written in 10 min' and the section dead (the 11-30 02:07Z RED).
    _jg = {'/in': CAD + 30, '/edge': CAD + JOB_GRACE_S, '/out': CAD + JOB_GRACE_S + 30}
    _jm = lambda p: _now - _jg[p]                                                              # noqa: E731
    assert [input_fresh_now(_job('j', k), _now, _jm) for k in ('/in', '/edge', '/out')] == [True, True, False], _jg
    _jr = section_marks({'a': {}, 'b': {}}, now=_now, mtime=_jm, off=True, specs={'a': [_job('j', '/in')], 'b': [_job('j', '/out')]})
    assert _jr['a']['alive'] is True and _jr['b']['alive'] is False and 'not written in' in _jr['b']['why'], _jr
    assert _sm['e']['alive'] is True and _sm['e']['age_min'] == 2400.0, _sm['e']          # an event file is live while readable
    assert _sm['g']['alive'] is False and 'GitHub is off' in _sm['g']['why'], _sm['g']
    assert _sm['r']['alive'] is False and 'HTTP 503' in _sm['r']['why'] and _sm['gone']['why'] == 'm: not readable', _sm
    # LIVE-PAUSED (11-25): a section whose every stale input is written only by jobs paused on purpose reads PAUSED
    _pp = section_marks({'y': {'at': 'now'}, 'z': {'at': 'now'}}, now=_now, reads={}, mtime=_mt, off=True, errors={},
                        specs={'y': [_job('old', '/old', writers=('loop_v2_stage2',))],
                               'z': [_job('old', '/old', writers=('loop_v2_stage2', 'live_job'))]},
                        paused={'loop_v2_stage2': 'PAUSED 2026-11-24T23:21:26Z by engine (the admin: RSI)'})
    assert _pp['y'].get('paused') is True and _pp['y']['why'].startswith('PAUSED (loop_v2_stage2 off') and _pp['y']['alive'] is False, _pp['y']
    assert not _pp['z'].get('paused'), 'a section with one writer still enabled stays dead, never paused: %r' % _pp['z']
    # OFF-IS-PAUSED (engine 12-04, row t_261204032301601a29): a job switched off with its reason written ('OFF: ...', as the
    # 11-30 JOB-AUDIT wrote them) is off on purpose like a PAUSED one; a disabled job with no reason stays a dead writer
    import tempfile as _tf
    _jd = _tf.mkdtemp()
    _jp = os.path.join(_jd, 'jobs.json')
    with open(_jp, 'w', encoding='utf-8') as _f:
        json.dump({'jobs': [{'name': 'audit_off', 'enabled': False, 'why': 'JOB-AUDIT (engine 11-30): OFF: duplicates the tick'},
                            {'name': 'word_off', 'enabled': False, 'why': 'OFF until the layer hold ends'},
                            {'name': 'paused', 'enabled': False, 'why': 'PAUSED 2026-12-03 by forge'},
                            {'name': 'bare_off', 'enabled': False, 'why': 'runs the old tick every 18 min'},
                            {'name': 'on_off_word', 'enabled': True, 'why': 'OFF: but enabled'}]}, _f)
    _pw = paused_writers(_jp)
    assert sorted(_pw) == ['audit_off', 'paused', 'word_off'], _pw
    os.remove(_jp)
    os.rmdir(_jd)
    assert _sm['u']['alive'] is False and _sm['u']['why'] == 'no inputs named for this section', _sm['u']
    assert _sm['err']['alive'] is False and _sm['err']['why'].startswith('no answer in 10 s'), _sm['err']
    # DEAD-LINKS-LIVE (engine 11-26 00:4xZ, measured): the rsi section read dead at 7:3x PM local on the map's 5:17 PM list
    # while gpu_coin_loop_rsi.log (5 min old) and the gate readings (22 min old) were inside their cadence. A job input read
    # fresh NOW stays alive; an event input (no cadence to judge it by) still takes the map's mark.
    _dl = section_marks({'x': {'at': 'now'}, 'e': {}}, now=_now, reads={}, mtime=_mt, off=True, errors={},
                        specs={'x': [_job('a', '/a')], 'e': [_event('ev', '/ev')]}, paused={},
                        dead_links=[{'source': 'a', 'reason': 'source older than cadence (22.5 h > 1.5 h)'},
                                    {'source': 'ev', 'reason': 'writer retired'}])
    assert _dl['x']['alive'] is True, 'DEAD-LINKS-LIVE: a job input fresh now beats the 6-hourly map: %r' % _dl['x']
    assert _dl['e']['alive'] is False and 'dead link: writer retired' in _dl['e']['why'], _dl['e']
    # DEAD-LINKS-WRITER (Codex on a6ad4312 + 9062ccb8): inputs are matched to their spec by position, never by name (a job and
    # an event both named 'a' kept the event alive); a timed input marked for its WRITER is cleared only by a write after the map
    _dw = section_marks({'s': {'at': 'now'}, 'w': {'at': 'now'}, 'v': {'at': 'now'}}, now=_now, reads={}, mtime=_mt, off=True,
                        errors={}, paused={}, map_at=_now - 600,
                        specs={'s': [_job('a', '/a'), _event('a', '/ev')], 'w': [_job('b', '/b', 3600)], 'v': [_job('a', '/a')]},
                        dead_links=[{'source': 'a', 'reason': 'writer retired'},
                                    {'source': 'b', 'reason': 'writer not in any enabled job'}])
    assert _dw['s']['alive'] is False and 'dead link: writer retired' in _dw['s']['why'], 'by position: the event takes the mark: %r' % _dw['s']
    assert _dw['w']['alive'] is False, 'a writer mark with no write since the map (b: 50 min old, map 10 min) stays: %r' % _dw['w']
    assert _dw['v']['alive'] is True, 'a writer mark with a write since the map (a: 5 min old, map 10 min) clears: %r' % _dw['v']
    # DEAD-LINKS-AGREE (forge 11-27, row t_26112702034944c796, the review of a6ad4312): this page and the fleet's meter
    # (vitals.recheck_dead) read ONE map list, so the freshness they judge it by is ONE predicate, input_fresh_now. Plants:
    # a mtime in the FUTURE is a clock ahead, never fresh data (the page cleared that mark under a bare `cadence_s` test
    # while the meter kept it dead); a LIST path is still judged by its newest existing entry (world's seat measure, rsi's
    # gate readings). The meter's own discriminating cases (a list path and a glob it used to keep dead) are in
    # tools/test_vitals.py, next to both readers.
    def _mt2(p):
        if p == '/future':
            return _now + 3600
        if p in _ages:
            return _now - _ages[p]
        raise OSError(p)
    _ag = section_marks({'l': {'at': 'now'}, 'f': {'at': 'now'}}, now=_now, reads={}, mtime=_mt2, off=True, errors={},
                        paused={}, specs={'l': [_job('a', ['/missing', '/a'])], 'f': [_job('b', '/future')]},
                        dead_links=[{'source': 'a', 'reason': 'source older than cadence (22.5 h > 1.5 h)'},
                                    {'source': 'b', 'reason': 'source older than cadence (22.5 h > 1.5 h)'}])
    assert _ag['l']['alive'] is True, 'a list path is judged by its newest existing entry: %r' % _ag['l']
    assert _ag['f']['alive'] is False and 'dead link:' in _ag['f']['why'], 'a mtime in the future is not fresh: %r' % _ag['f']
    # QUIET-BY-DESIGN in the section marks: a quiet input is ok and says quiet; with work waiting it is not ok
    _qs2 = QUIET.get('stage2_empty')
    try:
        QUIET['stage2_empty'] = lambda: True
        _r, _ = _resolve(_job('q', '/a', 60, quiet_if='stage2_empty'), _now, {}, _mt2, False)
        assert _r['ok'] is True and _r.get('quiet') and 'why' not in _r, _r
        QUIET['stage2_empty'] = lambda: False
        _r, _ = _resolve(_job('q', '/a', 60, quiet_if='stage2_empty'), _now, {}, _mt2, False)
        assert _r['ok'] is False and 'not written in' in _r['why'] and not _r.get('quiet'), _r
    finally:
        QUIET['stage2_empty'] = _qs2
    # QUIET-BY-DESIGN (engine 11-27): a silent input whose QUIET check holds (no stage-2 arm waits) is not dead; the same
    # input with work waiting is dead; a future mtime is never excused; an unknown check excuses nothing
    _qs = QUIET.get('stage2_empty')
    try:
        QUIET['stage2_empty'] = lambda: True
        _old = _job('q', '/a', 60, quiet_if='stage2_empty')                     # '/a' is far older than 60 s
        assert input_fresh_now(_old, _now, _mt2) is True, 'no work waiting: a silent input is quiet, not dead'
        assert input_fresh_now(_job('q', '/future', 60, quiet_if='stage2_empty'), _now, _mt2) is False, 'a clock ahead is never quiet'
        assert input_fresh_now(_job('q', '/a', 60, quiet_if='nope'), _now, _mt2) is False, 'an unknown check excuses nothing'
        QUIET['stage2_empty'] = lambda: False
        assert input_fresh_now(_old, _now, _mt2) is False, 'an arm waits: the same silent input is dead'
    finally:
        QUIET['stage2_empty'] = _qs
    _dm = dict(_dd)
    mark_sections(_dm, now=_now, reads={}, mtime=_mt, off=True, specs=_sp, errors={})
    assert _dm['x']['alive'] is True and _dm['x']['inputs_at'] == _iso(_now - 300) and 'why' not in _dm['x'], _dm['x']
    assert _dm['y']['alive'] is False and _dm['y']['why'] and _dd['y'] == {'at': 'now'}, 'stamped on a copy only'
    assert _dm['lst'] == [1, 2] and _dm['sections']['lst']['alive'] is True and _dm['routes'] == {'config': []}, _dm
    assert _dm['alive']['rsi']['alive'] is False and _dm['alive']['climbs']['alive'] is False, _dm['alive']
    # DEAD-STREAK: a dead section counts the rounds in a row it was dead (from the last file's sections); an alive one is 0
    assert _dm['sections']['y']['dead_runs'] == 1 and _dm['sections']['x']['dead_runs'] == 0, _dm['sections']['y']
    _dm2 = dict(_dd)
    mark_sections(_dm2, now=_now, reads={}, mtime=_mt, off=True, specs=_sp, errors={},
                  prev={'y': {'dead_runs': 2}, 'x': {'dead_runs': 5}})
    assert _dm2['sections']['y']['dead_runs'] == 3 and _dm2['sections']['x']['dead_runs'] == 0, _dm2['sections']
    # fed.ok: false when any part still read from the box is over 15 min old (each part keeps its last good read's time)
    global LW_BOX, LEADER_FILE
    _keep = (LW_BOX, LEADER_FILE, dict(READS))
    try:
        _fd = tempfile.mkdtemp(prefix='fed_')
        LW_BOX, LEADER_FILE = os.path.join(_fd, 'lwbox.json'), os.path.join(_fd, 'leader.json')
        json.dump({'t': _now - 120, 'v': {'ctls': [], 'arms': {}}}, open(LW_BOX, 'w'))
        open(LEADER_FILE, 'w').close()
        READS.clear()
        _read('box_hunts', True, _now - 60)
        _f1 = fed_block({}, now=_now, mtime=lambda p: _now - 300)
        assert _f1['ok'] is True and set(_f1['box_parts']) == {'hunts_running', 'wf_box', 'leader_deck'}, _f1
        READS.clear()
        _read('box_hunts', False, None, 'ssh: no route')             # failed now: its last good read was 20 min ago
        _prev = {'at': '2026-11-15T16:40:00Z', 'ok': True, 'box_parts': {'hunts_running': {'at': _iso(_now - 1200)}}}
        _f2 = fed_block(_prev, now=_now, mtime=lambda p: _now - 300)
        assert _f2['ok'] is False and 'hunts_running' in _f2['error'] and _f2['last_ok'] == '2026-11-15T16:40:00Z', _f2
        assert _f2['box_parts']['hunts_running']['age_min'] == 20.0, _f2
        json.dump({'t': _now - 60, 'v': {'error': 'ssh: timeout'}}, open(LW_BOX, 'w'))       # a failed box read is no read
        _f3 = fed_block({}, now=_now, mtime=lambda p: _now - 300)
        assert _f3['ok'] is False and _f3['box_parts']['wf_box']['at'] is None, _f3
    finally:
        LW_BOX, LEADER_FILE = _keep[0], _keep[1]
        READS.clear()
        READS.update(_keep[2])
    n += 1
    # LIVE-LOCAL (item 1): the box file is never read, its keys are rebuilt from the laptop's own records (real shapes:
    # opencode.db session_message, Hermes state.db, router.json, free_flow.jsonl, the GPU loop's files, studies/lab), and a
    # key with no live successor never reaches the page
    assert not [f for f in ('read_box', 'read_live', 'read_loop2', 'room_health') if f in globals()], 'a box reader is left'
    import sqlite3 as _sq
    _sd = tempfile.mkdtemp(prefix='seats_')
    _oc = os.path.join(_sd, 'oc', 'vega', 'data', 'opencode')
    os.makedirs(_oc)
    _c = _sq.connect(os.path.join(_oc, 'opencode.db'))
    _c.execute('CREATE TABLE session_message (id TEXT PRIMARY KEY, session_id TEXT NOT NULL, type TEXT NOT NULL, seq INTEGER NOT NULL, '
               'time_created INTEGER NOT NULL, time_updated INTEGER NOT NULL, data TEXT NOT NULL)')
    _T = int(_now * 1000)
    for _i, (_ty, _t, _d) in enumerate([
            ('user', _T - 9000, {'time': {'created': _T - 9000}, 'text': 'a DM', 'files': []}),
            ('assistant', _T - 8000, {'time': {'created': _T - 8000, 'completed': _T - 7000}, 'agent': 'build',
                                      'model': {'id': 'beam-free', 'providerID': 'opencode-go', 'variant': 'max'},
                                      'content': [{'type': 'text', 'text': 'secret words'}], 'finish': 'stop', 'cost': 0,
                                      'tokens': {'input': 855, 'output': 303, 'reasoning': 15, 'cache': {'read': 0, 'write': 0}}}),
            ('idle', _T - 6000, {'time': {'created': _T - 6000}, 'outcome': 'completed'})]):
        _c.execute('INSERT INTO session_message VALUES (?,?,?,?,?,?,?)', ('m%d' % _i, 's1', _ty, _i, _t, _t, json.dumps(_d)))
    _c.commit()
    _c.close()
    _hd = os.path.join(_sd, 'hermes', 'router9')
    os.makedirs(_hd)
    _c = _sq.connect(os.path.join(_hd, 'state.db'))
    _c.execute('CREATE TABLE sessions (id TEXT PRIMARY KEY, model TEXT, started_at REAL, ended_at REAL, end_reason TEXT)')
    _c.execute('CREATE TABLE messages (id INTEGER PRIMARY KEY, session_id TEXT, role TEXT, content TEXT, timestamp REAL)')
    _c.execute("INSERT INTO sessions VALUES ('local-1', 'beam-free', ?, NULL, NULL)", (_now - 90000,))
    _c.execute("INSERT INTO sessions VALUES ('local-2', 'inclusionai/ling-3.2-flash:free', ?, NULL, NULL)", (_now - 3000,))
    _c.execute("INSERT INTO messages VALUES (1, 'local-2', 'assistant', 'private', ?)", (_now - 120.5,))
    _c.execute("INSERT INTO messages VALUES (2, 'local-2', 'tool', 'x', ?)", (_now - 60,))
    _c.commit()
    _c.close()
    _keep_reads = dict(READS)
    try:
        _seats = seat_stores(os.path.join(_sd, 'oc'), os.path.join(_sd, 'hermes'), ('router9', 'router8'))
        _rs = dict(READS['seats'])
    finally:
        READS.clear()
        READS.update(_keep_reads)
    _bs = {x['agent']: x for x in _seats}
    assert _bs['vega'] == {'agent': 'vega', 'harness': 'opencode', 'model': 'beam-free', 'provider': 'opencode-go',
                           'last_call': _iso((_T - 8000) / 1000.0)}, _bs['vega']
    assert _bs['router9']['model'] == 'inclusionai/ling-3.2-flash:free' and _bs['router9']['last_call'] == _iso(_now - 120.5), _bs
    assert 'error' in _bs['router8'] and _rs['ok'] is False and 'router8' in _rs['why'], (_bs, _rs)   # a missing store says so
    assert 'secret words' not in json.dumps(_seats) and 'private' not in json.dumps(_seats), 'no word of a seat reaches the feed'
    _fb = fleet_block(_seats, [{'name': 'vega', 'state': 'waiting', 'row': '', 'model': 'x'},
                               {'name': 'router9', 'state': 'working', 'row': 'W43 cost-aware routing'}])
    _fa = {a['agent']: a for a in _fb[0]['agents']}
    assert _fb[0]['machine'] == 'laptop' and _fa['router9']['state'] == 'working' and _fa['router9']['task'] == 'W43 cost-aware routing', _fb
    assert _fa['vega']['state'] == 'waiting' and _fb[0]['at'] == _iso((_T - 8000) / 1000.0), _fb    # the newest answer
    _sc0 = globals()['_seat_current']
    globals()['_seat_current'] = lambda n: {'router1': 'rigel'}.get(n, n)
    try:            # SEAT-NAME-JOIN: the seat's store id (router1) meets its star-named world row (rigel); red before: 'unknown'
        _fr = fleet_block([{'agent': 'router1', 'harness': 'hermes'}], [{'name': 'rigel', 'state': 'working', 'row': 'R1'}])
    finally:
        globals()['_seat_current'] = _sc0
    assert (_fr[0]['agents'][0]['state'], _fr[0]['agents'][0]['task']) == ('working', 'R1'), _fr
    _ab = agents_block({'at': 't', 'agents': [{'state': 'working'}, {'state': 'waiting'}, {'state': 'waiting'}, {'state': 'stopped'}]})
    assert (_ab['total'], _ab['working'], _ab['waiting'], _ab['stopped']) == (4, 1, 2, 1), _ab
    _rj = os.path.join(_sd, 'router.json')
    json.dump({'schema': 'b4l.router/1', 'written': '2026-11-15T17:10:54Z', 'by': 'tools/model_router.py',
               'kinds': {'config': {'reasoning': 0.6}}, 'own_takeover': 20, 'keys': {'OC_KEY_A1': {}},
               'models': [{'provider': 'opencode', 'model': 'beam-free'}], 'routes': {'config': [{'model': 'beam-free', 'keys': ['OC_KEY_A1']}]},
               'sources': {}}, open(_rj, 'w'))
    _rb = routes_block(_rj)
    assert set(_rb) == set(ROUTER_KEYS) and _rb['router_written'] == '2026-11-15T17:10:54Z' and _rb['models'][0]['model'] == 'beam-free', _rb
    _ffl = ['{"at": "2026-11-14T09:21:53Z", "awake": ["orion", "lyra", "vega"], "awake_free": 3, "closed_1h": 0, "judged": 0, "open_free": 6, "passed": 0, "posted": 6}',
            '{"at": "2026-11-15T16:57:28Z", "awake": ["router1", "router2", "router3", "router4", "orion", "lyra", "vega"], "awake_free": 7, "closed_1h": 5, "judged": 1, "open_free": 27, "passed": 0, "posted": 1, "woken": 1}']
    _flb = flow_block(_ffl, now=_now)
    assert (_flb['at'], _flb['awake_free'], _flb['open_free'], _flb['passes_24h'], _flb['posted_24h']) == (
        '2026-11-15T16:57:28Z', 7, 27, 1, 1), _flb
    # item 3: the calls per agent are read from site's agent_calls.json; while it is absent the section says 'not readable'
    _cp = os.path.join(_sd, 'agent_calls.json')
    try:
        agent_calls_block(_cp, now=_now)
        raise AssertionError('an absent agent_calls.json must be not readable')
    except RuntimeError as _e:
        assert str(_e).startswith('not readable'), _e
    json.dump({'at': '2026-11-15T16:58:00Z', 'rows': [
        {'agent': 'router2', 'key': 'OR_KEY_A2', 'provider': 'openrouter', 'hour': '2026-11-15T16', 'requests': 55},
        {'agent': 'router2', 'key': 'OR_KEY_A2', 'provider': 'openrouter', 'hour': '2026-11-15T15', 'requests': 40},
        {'agent': 'vega', 'key': 'OC_KEY_A3', 'provider': 'opencode', 'hour': '2026-11-15T16:00:00Z', 'requests': 7},
        {'agent': 'vega', 'key': 'OC_KEY_A3', 'provider': 'opencode', 'hour': '2026-11-13T01', 'requests': 9}]}, open(_cp, 'w'))
    _acb = agent_calls_block(_cp, now=_now)
    _aa = {a['agent']: a for a in _acb['agents']}
    assert (_aa['router2']['last_hour'], _aa['router2']['requests_24h'], _aa['vega']['requests_24h']) == (55, 95, 7), _acb
    assert _acb['keys'][0] == {'key': 'OR_KEY_A2', 'provider': 'openrouter', 'this_hour': 0, 'last_hour': 55, 'requests_24h': 95,
                               'by_hour': [0] * 21 + [40, 55, 0], 'agents': 1, 'models': {}}, _acb   # LIVE-TRUE: each key's own 24 hours
    # PROVIDER-TABLES-3 #1 COUNT (row t_2611271840411e7094): a seat with NO key name - every Hermes seat, `key: ''` - makes
    # real calls, and the block lumped ALL of them into one `''` entry naming ONE provider (measured 11-27 23:2xZ: 2,359
    # calls under 'nvidia' whose rows were nvidia + openrouter + vercel + orca) while calls_meter skipped that entry, so a
    # provider living only on keyless calls (openrouter, vercel) read 0 calls in provider_limits. The `''` entry is the trap,
    # not a substitute: it is asserted below to still name a single provider. Red on master: no `keyless` split, no
    # keyless_calls, a raw `rows` file answered {} from calls_meter, and provider_limits took no keyless argument.
    _kp = os.path.join(_sd, 'agent_calls_keyless.json')
    json.dump({'at': '2026-11-15T17:50:00Z', 'rows': [
        {'agent': 'rigel', 'key': 'OR_KEY_A2', 'provider': 'openrouter', 'hour': '2026-11-15T16', 'requests': 55},
        {'agent': 'rigel', 'key': '', 'provider': 'openrouter', 'hour': '2026-11-15T16', 'requests': 3},
        {'agent': 'deneb', 'key': '', 'provider': 'vercel', 'hour': '2026-11-15T16', 'requests': 20},
        {'agent': 'deneb', 'key': '', 'provider': 'vercel', 'hour': '2026-11-15T15', 'requests': 122}]}, open(_kp, 'w'))
    # the page's own input is the BLOCK, read at _now (17:00Z), so its 24 labels end at T17 and the last complete hour is T16
    _kb = agent_calls_block(_kp, now=_now)
    assert _kb['keyless']['openrouter'] == [0] * 22 + [3, 0] and _kb['keyless']['vercel'] == [0] * 21 + [122, 20, 0], \
        _kb['keyless']
    _k0 = _kb['keys'][0]                                      # the keys list is sorted by 24 h: the lumped '' entry is first
    assert (_k0['key'], _k0['provider'], _k0['requests_24h'], _k0['by_hour'][22]) == ('', 'openrouter', 145, 23), \
        ('the "" entry sums EVERY keyless seat under ONE provider name (openrouter 3 + vercel 20 = 23 in T16): '
         'it must never be read as a provider split', _k0)
    _kl = keyless_calls(_kb)                                  # the block's split, per provider, never a key
    assert set(_kl) == {'openrouter', 'vercel'} and (_kl['vercel']['last_hour'], _kl['vercel']['last_24h']) == (20, 142), _kl
    _kl_raw = keyless_calls(json.load(open(_kp, encoding='utf-8')))      # a raw calls file: the same numbers from `rows`
    assert {p: (v['last_hour'], v['last_24h']) for p, v in _kl_raw.items()} == \
        {p: (v['last_hour'], v['last_24h']) for p, v in _kl.items()}, (_kl, _kl_raw)
    _mk_raw = calls_meter(json.load(open(_kp, encoding='utf-8')))
    assert (_mk_raw['OR_KEY_A2']['last_hour'], _mk_raw['OR_KEY_A2']['last_24h']) == (55, 55) \
        and '' not in _mk_raw, ('a raw rows file is counted per key, and a keyless row is never a key', _mk_raw)
    assert '' not in calls_meter(_kb) and all(calls_meter(_kb)), 'the block path: no empty key either'
    # last_hour is the last COMPLETE hour on every path (agent_calls_block's own meaning), so a key's hour and a keyless
    # seat's hour are the same hour when provider_limits adds them into one number
    _pl = provider_limits(dict({'OR_KEY_A2': {'provider': 'openrouter'}, 'GO_KEY_1': {'provider': 'google'}},
                               **calls_meter(_kb)), keyless=keyless_calls(_kb))
    assert (_pl['openrouter']['last_hour'], _pl['openrouter']['last_24h'], _pl['openrouter']['keys']) == (58, 58, 1), \
        ('the keyed calls and the keyless calls count on one provider, and ONE key', _pl['openrouter'])
    assert (_pl['vercel']['last_24h'], _pl['vercel']['keys']) == (142, 0), \
        ('a provider living only on keyless calls is counted, and owns no key', _pl['vercel'])
    assert _pl['google']['last_24h'] == 0, ('a provider with no calls stays 0', _pl['google'])
    n += 1
    _gs, _gh_ = os.path.join(_sd, 'gpu_state.json'), os.path.join(_sd, 'gpu_hall.json')
    json.dump({'scp_at': _now - 900, 'turns': 87, 'cursor': 81, 'wt_warm': {'key': 'c9f5629f@_sweep_kernel_wt_q#26', 'secs': 659.3,
               'at': _now - 3000, 'variant': 'xrp_tight_low_lev_3m_counter', 'tag': 'ENA3mW_C', 'ready': True},
               'gate_sent': {'ADA6mSWPW:fresh': _now - 1800, 'DOGE1mSWP:fresh': _now - 90000}, 'last_kind': 'bot', 'timeboxes': 4,
               'rsi_turns': 7, 'long_tags': {'ENA1mT_C': {'boxes': 2, 'at': _now - 100}}}, open(_gs, 'w'))
    json.dump({'XRP6mSWP': [{'score': 82.2788, 'individual': {'B4L_WT_N3': '5', 'tp_long': 32.5}, 'at': '2026-11-14T10:34:08Z'},
                            {'score': 80.1, 'individual': {'B4L_WT_N3': '4'}, 'at': '2026-11-15T16:34:08Z'}],
               'ENA1mT_C': [{'score': 70.0, 'individual': {'B4L_WT_N3': '6'}, 'at': '2026-11-15T15:00:00Z'}]}, open(_gh_, 'w'))
    _gl = gpu_loop_block(_gs, _gh_, now=_now)
    assert (_gl['turns'], _gl['gates_sent_24h'], _gl['hall']['tags'], _gl['hall']['rows'], _gl['hall']['newest_at']) == (
        87, 1, 2, 3, '2026-11-15T16:34:08Z'), _gl
    assert not re.search(r'individual|score|B4L_WT|tp_long|variant|sweep_kernel', json.dumps(_gl)), 'no knob or setting leaves the GPU loop'
    _lp = os.path.join(_sd, 'lab.json')
    json.dump({'goal': 'ENGINE LAB', 'lanes': {'hlev': {}}, 'updated': '2026-11-15T11:43:11Z', 'charts': [],
               'events': [{'ts': '2026-11-15T11:43:11Z', 'lane': 'hlev', 'kind': 'verdict', 'title': 'HLEV x1.25 tp 32.5',
                           'body': 'b', 'metrics': {'tp_long': 32.5}, 'status': 'PASS'},
                          {'ts': '2026-11-10T00:00:00Z', 'lane': 'wt', 'kind': 'note', 'title': 't', 'body': '', 'metrics': {}, 'status': ''}],
               'fleet': {'updated': '2026-11-15T11:40:00Z', 'workers': 3, 'busy': 1, 'idle': 2, 'stages': {}}}, open(_lp, 'w'))
    _lb = lab_block(_lp, now=_now)
    assert (_lb['events_24h'], _lb['by_status_24h'], _lb['fleet']['workers']) == (1, {'PASS': 1}, 3), _lb
    assert 'x1.25' not in json.dumps(_lb) and 'tp_long' not in json.dumps(_lb), 'no title or metric (settings) leaves the lab'
    # a key that left the feed never reaches the page, even from the last good data; the page is told what left and why
    _real_out, _real_dp, _real_ms = OUT, globals()['deploy_page'], globals()['mark_sections']
    OUT = os.path.join(tempfile.mkdtemp(prefix='left_'), 'd.js')
    globals()['deploy_page'] = lambda: 'same'
    # ISOLATED PLANT (engine 11-15): the section marks read the live files' mtimes by default, and a dead live source's
    # "not written in N min" text leaked into the planted page. The plant's marks use a fixed fresh mtime, never a live file.
    globals()['mark_sections'] = lambda d: _real_ms(d, now=_now, mtime=lambda p: _now - 60)
    try:
        flush_page({'schema': FEED_SCHEMA, 'loop2': {'trunk': {'B4L_WT_N3': '5'}}, 'feed': [], 'sig': 'd6128def', 'keys': {},
                    'pipe': {'cards_open': 79}, 'go_pace': {}, 'flow': _flb,
                    # NO-KNOBS: real texts of 11-15 17:34Z (versions, ships, rsi.waiting, leader.plan)
                    # before / after are the row's real ending equities (V67 582.88 -> 647.43): results, so they stay
                    'versions': [{'id': 'V67', 'what': 'B4L_WT_N1 140 (WaveTrend channel length = 140: the slow line)',
                                  'before': '582.88', 'after': '647.43', 'gain': '+11%'}],
                    'ships': {'log': [{'go': 'ADA 9m tight B4L_TP_LEVEL 1:0.8: fresh 595.31->607.8 24/0'}]},
                    'rsi': {'waiting': [{'what': 'NEAR: bb_mult 1.56, bblf_p 0.16, bblf_set_thr 64'}]},
                    'leader': {'plan': [{'text': 'V26 DOGE 9m tight wt_n1 598 wt_n4 800, tp_long [22, 26] -> [17, 21]'}]}})
        _lg = last_good()
    finally:
        OUT, globals()['deploy_page'], globals()['mark_sections'] = _real_out, _real_dp, _real_ms
    assert not set(_lg) & set(LEFT), set(_lg) & set(LEFT)
    assert _lg['left']['loop2'] and _lg['flow']['awake_free'] == 7 and 'flow' in _lg['sections'] and 'B4L_WT_N3' not in json.dumps(_lg), _lg
    _kj = json.dumps({k: _lg[k] for k in ('versions', 'ships', 'rsi', 'leader')})
    # ANCHORED (engine 11-15): only the planted knob values fail it. The old bare \b64\b banned a live 'not written in 64 min'.
    _LEAK = re.compile(r'bblf_set_thr 64|wt_n1 598|wt_n4 800|= 140|1:0\.8|1\.56|0\.16|\[22')
    assert not _LEAK.search(_kj), _kj
    # the new check still fails when a planted knob value leaks (the plant of the anchored check)
    assert _LEAK.search('NEAR: bblf_set_thr 64') and _LEAK.search('V26 wt_n4 800') and _LEAK.search('B4L_WT_N1 = 140')
    # and the old bare check fails on today's live line, which is why it was narrowed
    assert re.search(r'\b64\b', 'gpu_coin_loop_hall.json: not written in 64 min (its cadence 60 min)')
    assert 'B4L_WT_N1' in _kj and 'bb_mult' in _kj and '595.31->607.8' in _kj and _lg['versions'][0]['gain'] == '+11%', _kj
    # LIVE-TRUE-VERSIONS (11-19): the Before and After columns are results and reach the page (blank on all 74 rows before)
    assert (_lg['versions'][0]['before'], _lg['versions'][0]['after']) == ('582.88', '647.43'), _lg['versions']
    n += 1
    # LAND-KINDS (item 4): the seats' landing commits count. Plant: check_item4 is red on the old readers ('Land N' only).
    check_item4(sys.modules[__name__])
    try:
        check_item4(_OldLand)
        raise RuntimeError('plant: the item 4 check must be red on the old readers')
    except AssertionError:
        pass
    n += 1
    # WORKING-NEEDS-WORK (item 6): 'working' only with a row or a thread (real registry shapes: vega's row 'idle', router2's '')
    _w6 = {a['name']: a for a in world_agents(
        reg=[{'id': 'vega', 'work_status': 'working', 'task': 'idle', 'task_age_s': None, 'model': 'opencode-go/beam-free', 'runs_on': 'laptop'},
             {'id': 'router2', 'work_status': 'working', 'task': '', 'task_age_s': 11388.7, 'model': 'inclusionai/ling-3.2-flash:free',
              'runs_on': 'laptop'},
             {'id': 'router1', 'work_status': 'working', 'task': '', 'task_age_s': 50.0, 'runs_on': 'laptop'},
             {'id': 'engine', 'work_status': 'working', 'task': 'fix-first: d26 test isolation, site plan, GPU chain',
              'task_age_s': 3000.0, 'last_msg_age_s': 6.0, 'runs_on': 'laptop'}],
        ctl=[{'name': n_, 'where': 'laptop', 'running': True, 'health': 'awake'} for n_ in ('vega', 'router2', 'router1', 'engine')],
        done={}, app={}, modes={}, table=[{'name': 'router1', 'thread': ['t_261115063627321cd7'], 'rating': 4, 'score': 6.9,
                                   'score_from': '37 of 45 pushed rows held', 'skills': []}])}
    assert (_w6['router1']['score'], _w6['router1']['rating'], _w6['router1']['score_from']) == (
        6.9, 4, '37 of 45 pushed rows held'), _w6['router1']                  # LOOP-LIVE-SCORE: the measured score, the rating beside it
    assert (_w6['vega']['state'], _w6['router2']['state'], _w6['router1']['state'], _w6['engine']['state']) == (
        'waiting', 'waiting', 'working', 'working'), _w6
    assert working_needs_work([{'state': 'working', 'row': '', 'app': {'title': 'LIVE-PAGE'}}])[0]['state'] == 'working'
    # WHY AGENTS STOP (item 5): the end reasons per agent over 24 h, newest first, from real-shaped log lines
    _lt = lambda t: time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(t))   # noqa: E731 (Hermes writes local time)
    _herm = {'router2': [
        '%s,012 ERROR [local-1287a2f0] agent.conversation_loop: API call failed after 3 retries. HTTP 429: Provider returned error | provider=custom model=inclusionai/ling-3.2-flash:free msgs=80' % _lt(_now - 3600),
        '%s,010 WARNING [local-1287a2f0] agent.conversation_loop: API call failed (attempt 2/3) error_type=RateLimitError thread=hermes-gateway_469029:19244' % _lt(_now - 3500),
        '%s,001 ERROR agent.conversation_loop: API call failed after 3 retries. Connection error. | provider=custom' % _lt(_now - 1800),
        "%s,001 WARNING run_agent: Init-time provider resolution failed: primary 'openrouter' unresolvable" % _lt(_now - 30 * 3600),
        'Traceback (most recent call last):']}
    _wak = {'opencode2': ['2026-11-15T16:34:33Z opencode2 delivery stopped at timeout: pid 30484 run 25776,10872 started 2026-11-15T16:09:33Z waited 1501 s',
                          '2026-11-15T16:34:33Z opencode2 session retired after the stopped delivery: the next delivery starts a new one',
                          '2026-11-15T12:37:41Z opencode2 delivery hung: no event in the server log for 300 s (session ses_e2 never went ready): pid 6328'],
            'opencode3': ["2026-11-15T11:16:57Z opencode3 waker-pick refused, the DM is held (34 min): no route of the helpers' chain answers"]}
    _ctl = ['2026-11-15T13:38:52Z door fault selfcheck selfcheck m: not a door fault - its session store cannot be read: not counted',
            '2026-11-15T15:00:00Z door fault orion orion opencode-go/beam-free: door fault 1 of 2 (no answer after its start)',
            '2026-11-15T15:10:00Z door fault orion DOOR-FAILOVER orion: opencode-go/beam-free faulted 2 times in a row (x): its next pick moves']
    _st = stops_block(now=_now, hermes=_herm, wakers=_wak, ctl_lines=_ctl)
    assert [a['agent'] for a in _st['agents']] == ['opencode2', 'router2', 'orion', 'opencode3'] and _st['total'] == 7, _st
    assert {(r['agent'], r['reason']): r['n'] for r in _st['rows']} == {
        ('router2', 'rate limit (429) after its retries'): 1, ('router2', 'connection error after its retries'): 1,
        ('opencode2', 'delivery stopped at timeout'): 1, ('opencode2', 'delivery hung'): 1, ('opencode3', 'waker-pick refused'): 1,
        ('orion', 'door fault'): 1, ('orion', 'door failover (2 faults in a row)'): 1}, _st['rows']
    n += 1
    # LIVE-FEED-GOALS (row t_261115181803c947a1): 1-3 machine, row_since/row_title, the true model; 4-5 the goals with
    # counts and the free fleet's goal named. Real shapes: board rows, opencode.json, a Hermes config.yaml, GATES.md, the
    # hub goals, fleet_goal.wide. Plant: both checks are red on the base (ca7b885d's shapes, _OldGoals).
    check_goals_agents(sys.modules[__name__])
    check_goals(sys.modules[__name__])
    for _chk in (check_goals_agents, check_goals):
        try:
            _chk(_OldGoals)
            raise RuntimeError('plant: %s must be red on the base' % _chk.__name__)
        except AssertionError:
            pass
    assert world_machine('bot', 'laptop') == 'fund box' and world_machine('x', 'server') == 'fund box'
    assert row_words('LEAD-SELF [D6]: t_261114083901d9dd6f engine orders') == 'LEAD-SELF: engine orders'
    _gm = {'fleet_goal': {'at': 'x'}, 'goals': {'engine': {}, 'fleet_goal': {'n': 1}}}     # every new section is marked
    mark_sections(_gm, now=_now, reads={}, mtime=lambda p: _now - 60, off=True, errors={},
                  specs={'fleet_goal': [_job('a', '/a')], 'goals': [_rd('hub board', 'board')]})
    assert _gm['goals']['alive'] is False and 'hub board: not read this round' in _gm['goals']['why'], _gm['goals']
    assert _gm['goals']['fleet_goal']['alive'] is True and _gm['goals']['fleet_goal']['inputs_at'] == _iso(_now - 60), _gm
    assert _gm['alive']['goals']['alive'] is False and section_inputs()['goals'], _gm['alive']
    # G2 LIVE (row t_261116101449a0299a): the G2 section's BASE is 50 h old and must not make the section dead - the
    # repo's git read does, and ITS time is the section's time. The plant is the OLD input list (state.json as a `_job`
    # with a 6 h limit), which named that 50 h old file and read "not live: its inputs are from 11-14".
    assert not G2_RETIRED or [i.get('name') for i in section_inputs()['fleet_goal']] == ['GATES.md'],         'G2-RETIRED: the goal section reads GATES.md'
    _g2r = globals()['G2_RETIRED']
    globals()['G2_RETIRED'] = False
    try:
        _gspec = section_inputs()['fleet_goal']
    finally:
        globals()['G2_RETIRED'] = _g2r
    assert any(i.get('kind') == 'read' and i.get('ref') == 'git' for i in _gspec), _gspec
    _gd = {'fleet_goal': {'at': 'x'}}
    _mt50 = lambda p: _now - 50 * 3600                                                    # noqa: E731
    mark_sections(_gd, now=_now, reads={'git': {'ok': True, 'at': _now - 60, 'why': ''}}, mtime=_mt50, off=True,
                  errors={}, specs={'fleet_goal': _gspec})
    assert _gd['fleet_goal']['alive'] is True and _gd['fleet_goal']['inputs_at'] == _iso(_now - 60), _gd['fleet_goal']
    assert any(i['name'].startswith('supply/state.json (the G2 BASE') and i['ok'] and i.get('at')
               for i in _gd['sections']['fleet_goal']['inputs']), _gd['sections']['fleet_goal']['inputs']
    # LIVE-TRUE (11-20): `wf` no longer reads that frozen file (wf-money-loop-retired), so it never names it; its clock is
    # the board's laptop copy it reads.
    _wf = section_inputs()['wf']
    assert not any(i.get('path') == MONEY_SRC for i in _wf) and any(
        i.get('kind') == 'job' and i.get('path') == BOARD_SNAP for i in _wf), _wf
    _old_g = [x for x in _gspec if 'g2_batch' in str(x.get('path', ''))] + \
        [_job('supply/state.json (the money path)', MONEY_SRC, 6 * 3600, 'the fault hunt card supply; a 6 h limit')]
    mark_sections(_gd, now=_now, reads={'git': {'ok': True, 'at': _now - 60, 'why': ''}}, mtime=_mt50, off=True,
                  errors={}, specs={'fleet_goal': _old_g})
    assert _gd['fleet_goal']['alive'] is False and 'not written in 50.0 h' in _gd['fleet_goal']['why'], _gd['fleet_goal']
    n += 1
    check_model_table_world()
    check_model_table_agents_rows()
    check_seat_audit_world()
    check_team_mode()
    check_keep_wf()
    _BOARD.clear()
    n += 1
    # ARCHIVE-FRESH + ROUTER-STREAM (11-24: every router_build KILLED "no progress for 600 s" on a silent archive copy)
    _td = tempfile.mkdtemp(prefix='arch_')
    _ap = os.path.join(_td, 'archive.jsonl')
    assert archive_plan(_ap) == 'copy', 'no local archive: copy it'
    open(_ap, 'w').close()
    assert archive_plan(_ap) == 'fresh' and archive_plan(_ap, now=time.time() + ARCHIVE_MAX_AGE_S + 5) == 'copy', \
        'a local archive under ARCHIVE_MAX_AGE_S is used as it is; an older one is copied again'
    import io as _io

    class _P:
        def __init__(self, *a, **k):
            self.stdout = iter(['[census] nous: 410 models listed on NOUS_KEY_A1\n', 'MODEL ROUTER: 40 models\n'])

        def wait(self, timeout=None):
            return 0

        def kill(self):
            pass
    _buf = _io.StringIO()
    _rc, _tail = run_streamed(['x'], '.', {}, 60, out=_buf, popen=_P)
    assert _rc == 0 and _tail[-1] == 'MODEL ROUTER: 40 models' and '[census] nous' in _buf.getvalue(), \
        'every router line reaches the job log as it comes, and the last line is the result'
    _clk = iter([0, 0, 99999, 99999])
    _rc2, _tail2 = run_streamed(['x'], '.', {}, 60, out=_io.StringIO(), popen=_P, clock=lambda: next(_clk))
    assert _tail2[-1].startswith('KILLED: past 60 s'), 'a router past its time is stopped and says so'
    n += 1
    # SYSTEM-ON-LIVE (engine 11-26, the admin: the whole system on the live page, live and moving): the page goes public on
    # bull4life.com, so the admin's own words and the jobs' notes stay out; a job's purpose keeps no parenthesis (quotes live there)
    _sd = tempfile.mkdtemp(prefix='sys_')
    _sp = os.path.join(_sd, 'system_map.json')
    with open(_sp, 'w', encoding='utf-8') as _f:
        json.dump({'at': '2026-11-26T13:36:56Z', 'corrections': [{'t': '7:55 AM', 'kind': 'other', 'words': 'private words'}],
                   'job_list': [{'name': 'keep', 'does': 'ONE door to start agents (the admin: "a quote")', 'why': 'a note'},
                                {'name': 'wifi', 'does': 'WIFI-KEEP (site 11-18; the admin 19:2xZ: "please add your self to fix our wi'},
                                {'name': 'pub', 'does': 'the live page, read only; the admin said "do all'}],
                   'checks': [{'name': 'lead_share', 'met': False}]}, _f)
    _sb = system_block(_sp, now=calendar.timegm((2026, 11, 26, 13, 46, 56)))
    assert _sb['corrections'] == [{'t': '7:55 AM', 'kind': 'other'}] and _sb['job_list'] == [{'name': 'keep', 'does': 'ONE door to start agents'},
                                                                                       {'name': 'wifi', 'does': 'WIFI-KEEP'},
                                                                                       {'name': 'pub', 'does': 'the live page, read only; the admin said'}] \
        and _sb['age_s'] < 999999 and _sb['checks'] == [{'name': 'lead_share', 'met': False}], 'the system block drops the admin\'s words and the jobs\' notes'
    assert 'error' in system_block(os.path.join(_sd, 'none.json')), 'a missing reading is named, never drawn as current'
    # SYSTEM-PUBLIC-STATS (engine 11-26 14:5xZ, measured): the section named CPU, RAM and GPU load, and the publisher refused
    # every page from 14:46Z ("the public page still holds a machine stat"), so bull4life.com kept the 14:42Z copy. The admin's
    # privacy word (11-21, MACHINE-STATS-OFF): no machine stat on the public page - not in the section's code, not in its data.
    with open(_sp, 'w', encoding='utf-8') as _f:
        json.dump({'at': '2026-11-26T13:36:56Z', 'desktop': {'at': 'x', 'why': 'up 19 h, 5 seats running', 'ram_free_gb': 10.1,
                                                            'cpu_pct': 4.3, 'seats': [['orion', 'running']]}}, _f)
    assert system_block(_sp, now=0)['desktop'] == {'at': 'x', 'why': 'up 19 h, 5 seats running', 'seats': [['orion', 'running']]}, \
        'the desktop keeps its state and seats; its load goes'
    _pg = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'live_page', 'LIVE.html'), encoding='utf-8').read()
    _blk = _pg[_pg.index('SYSTEM-ON-LIVE start'):_pg.index('SYSTEM-ON-LIVE end')]
    for _w in ('gpu_pct', 'cpu_pct', 'ram_free_gb', 'ram_total_gb', '% busy', 'gpu_busy_10m', 'gpu_what', 'gpu_holder'):
        assert _w not in _blk, 'the System section names a machine stat (%s): the publisher refuses the page' % _w
    n += 1
    # MACHINES-VIEW (row t_261209144238823548): the public line carries name/state/age/fresh only - a stats-carrying
    # entry shrinks to those four keys, a wrong schema is a stated failure, never drawn as current
    _mb = machines_block({'schema': 'b4l.machines/1', 'at': '2026-12-10T00:00:00Z', 'machines': [
        {'name': 'laptop', 'state': 'GREEN', 'age_s': 12, 'fresh': True, 'why': 'ok', 'load': 91, 'free_gb': 1.0},
        {'name': 'box', 'state': 'AMBER', 'age_s': 900, 'fresh': False}]})
    assert _mb == {'at': '2026-12-10T00:00:00Z', 'machines': [{'name': 'laptop', 'state': 'GREEN', 'age_s': 12, 'fresh': True},
                                                           {'name': 'box', 'state': 'AMBER', 'age_s': 900, 'fresh': False}]}, \
        'the machines line projects name/state/age/fresh only (MACHINE-STATS-OFF)'
    assert machines_block({'schema': 'other'})['machines'] == [] and 'error' in machines_block({'schema': 'other'}), \
        'a wrong-schema machines document is a stated failure, never drawn as current'
    assert machines_block({'schema': 'b4l.machines/1', 'machines': [{'state': 'GREEN'}]})['machines'] == [], \
        'a machine entry with no name is dropped, never invented'
    _hub_bak = _hub
    def _hub_die():
        raise SystemExit(2)                              # cc.Hub's die() with no token anywhere
    globals()['_hub'] = _hub_die
    try:
        assert machines_block()['machines'] == [] and 'refused to start' in machines_block()['error'], \
            'a hub that exits on construction is a stated failure, never the round exit'
    finally:
        globals()['_hub'] = _hub_bak
    n += 1
    # REG-GZIP and ARCHIVE-STAT (site 11-26): a gzip answer is un-gzipped, a plain one read as it is; an unchanged box archive
    # (same size, not newer) skips the 36.7 MB copy, a changed or unreadable one does not
    import gzip as _gzt
    _js = json.dumps({'agents': [{'id': 'a'}]})
    assert json.loads(gzip_body(_gzt.compress(_js.encode()), 'gzip')) == json.loads(gzip_body(_js.encode(), None))
    _ar = os.path.join(_td, 'archive.jsonl')
    with open(_ar, 'w', encoding='utf-8') as _f:
        _f.write('x' * 100)
    _m = os.path.getmtime(_ar)
    assert archive_unchanged((100, _m - 86400 * 30), _ar) and not archive_unchanged((101, _m - 10), _ar) \
        and not archive_unchanged((100, _m + 3600), _ar) and not archive_unchanged(None, _ar) \
        and not archive_unchanged((100, _m), os.path.join(_td, 'none.jsonl')), 'ARCHIVE-STAT: skip only an unchanged box file'
    n += 1
    # REG-CACHE: a good read is kept; a failed read answers with a copy under REG_STALE_S old; an older copy fails as before
    _rc = os.path.join(_td, 'reg.json')
    _REG.clear()
    assert registry_read(cache=_rc, now=1000.0, read=lambda: [{'id': 'a'}]) == [{'id': 'a'}] and os.path.exists(_rc)
    _REG.clear()

    def _down():
        raise TimeoutError('timed out')
    assert registry_read(cache=_rc, now=1000.0 + 600, read=_down) == [{'id': 'a'}] and READS['registry']['ok'] \
        and READS['registry']['at'] == 1000.0, 'a slow hub answers with the copy of 10 min ago, its time kept'
    _REG.clear()
    try:
        registry_read(cache=_rc, now=1000.0 + REG_STALE_S + 60, read=_down)
        raise AssertionError('a copy past REG_STALE_S must not answer')
    except TimeoutError:
        pass
    assert not READS['registry']['ok']
    _REG.clear()
    # MORE-SNAPSHOT: a fresh board snapshot gives (todo, done) with no hub walk; an old one gives None (the hub walk)
    _bs = os.path.join(_td, 'snap.json')
    with open(_bs, 'w', encoding='utf-8') as _f:
        json.dump({'schema': 2, 'at_epoch': time.time(), 'rows': [{'id': 'a', 'status': 'todo', 'lane': 'engine'},
                                                                   {'id': 'b', 'status': 'done', 'lane': 'free'}]}, _f)
    _sb = snapshot_board(path=_bs)
    assert _sb is not None and [r['id'] for r in _sb[0]] == ['a'] and [r['id'] for r in _sb[1]] == ['b'], _sb
    with open(_bs, 'w', encoding='utf-8') as _f:
        json.dump({'schema': 2, 'at_epoch': time.time() - MORE_SNAP_S - 60, 'rows': []}, _f)
    assert snapshot_board(path=_bs) is None, 'an old snapshot: the hub walk'
    n += 1
    # REG-FRESH: a copy under REG_FRESH_S answers with no hub call at all; an older one asks the hub first
    _asked = []
    _ask = lambda: _asked.append(1) or [{'id': 'b'}]
    assert registry_read(cache=_rc, now=1000.0 + REG_FRESH_S - 10, read=_ask) == [{'id': 'a'}] and not _asked, \
        'a copy 5 min young answers with no hub call'
    _REG.clear()
    assert registry_read(cache=_rc, now=1000.0 + REG_FRESH_S + 10, read=_ask) == [{'id': 'b'}] and _asked == [1], \
        'an older copy: the hub is asked first'
    _REG.clear()
    n += 1
    # MAP-RED-FEED: the public copy of the Map carries no job's script file name (a `temp_sweep.py` stopped the feed 12-04)
    _pg = {'nodes': [{'id': 'j:temp_sweep', 'kind': 'job', 'info': {'what': 'the old folders', 'tool': 'temp_sweep.py', 'runs': 0}},
                     {'id': 'j:ok', 'kind': 'job', 'info': {'what': 'y', 'owner': 'site'}},
                     {'id': 'engine', 'kind': 'person', 'info': {'what': 'z'}}]}
    public_graph(_pg)
    assert _pg['nodes'][0]['info'] == {'what': 'the old folders', 'runs': 0}, _pg['nodes'][0]
    assert _pg['nodes'][1]['info'] == {'what': 'y', 'owner': 'site'} and _pg['nodes'][2]['info'] == {'what': 'z'}, _pg
    assert '"temp_' not in json.dumps(_pg, separators=(',', ':')), 'the public copy holds no quoted stat head'
    n += 1
    print('LIVE LOOP FEED SELFTEST: %d of %d' % (n, n))
    assert CTL_COLD_S >= 30, 'COLD-CTL: agent_ctl list takes 16 s; a cold call under 30 s cannot seed the cache'
    # MODEL-FROM-SESSION plant (the admin 15:2xZ: "engine helper is sonnet 5.5"): the open session's model beats the registry
    _mm = {a['name']: a for a in world_agents(reg=[{'id': 'engine_helper', 'work_status': 'waiting', 'model': 'claude-haiku-5-5'}],
                                              ctl=[], done={}, modes={}, table=[], board=[], picks={},
                                              models=lambda n, m: (m, 'registry'),
                                              app={'engine_helper': {'state': 'working', 'session': 's', 'title': 't',
                                                                     'model': 'claude-sonnet-5-5', 'age_s': 5}})}
    assert _mm['engine_helper']['model'] == 'claude-sonnet-5-5' and _mm['engine_helper']['model_from'] == 'its open app session', _mm['engine_helper']
    # PROVIDERS-ALL plants (the admin 14:3xZ: "you missing alibaba you missing cludia you missing openrouter"): every provider
    # an up seat uses gets an entry - OpenRouter seats with no key name, Claude seats never counted, forge on dsh - and an
    # uncounted provider says None, never a measured-looking 0 (red before: there was no providers block at all)
    _pv = {o['provider']: o for o in providers_block(
        [{'name': 'rigel', 'state': 'working', 'harness': 'hermes', 'model': 'inclusionai/ling-3.2-flash:free'},
         {'name': 'engine', 'state': 'working', 'harness': 'claude app', 'model': 'claude-opus-5-5'},
         {'name': 'forge', 'state': 'waiting', 'harness': 'dsh', 'model': 'DeepSeek-V4.1-Flash'},
         {'name': 'atlas', 'state': 'waiting', 'harness': 'hermes', 'model': 'qwen3.8-flash'},
         {'name': 'nova9', 'state': 'stopped', 'harness': 'opencode', 'model': 'opencode-go/beam-free'}],
        {'agents': [{'agent': 'rigel', 'providers': ['openrouter', 'nous'], 'this_hour': 58}]})}
    assert sorted(_pv) == ['alibaba', 'anthropic', 'nous', 'opencode-go', 'openrouter'], sorted(_pv)
    assert _pv['openrouter']['calls_hour'] == 58 and _pv['openrouter']['working'] == 1, _pv['openrouter']
    assert 'calls_last_hour' in _pv['openrouter'] and 'at' in _pv['openrouter'], 'PROVIDERS-AT: last full hour and read time'
    assert _pv['anthropic']['calls_hour'] is None and _pv['anthropic']['counted'] is False, _pv['anthropic']
    assert _pv['opencode-go']['seats'] == ['forge'], 'a stopped seat names no provider; forge is OpenCode Go'
    _sc = globals()['_seat_current']
    globals()['_seat_current'] = lambda n: {'router1': 'rigel'}.get(n, n)
    try:
        _pn = {o['provider']: o for o in providers_block(
            [{'name': 'rigel', 'state': 'working', 'harness': 'hermes', 'model': 'inclusionai/ling-3.2-flash:free'}],
            {'agents': [{'agent': 'router1', 'providers': ['openrouter', 'nous'], 'this_hour': 58}]})}
    finally:
        globals()['_seat_current'] = _sc
    assert _pn['openrouter']['calls_hour'] == 58 and _pn['nous']['seats'] == ['rigel'],         'PROVIDERS-NAMES: calls counted under the internal id reach the star-named seat (red before: nous missing, 0 calls)'
    # LIVE-STATIONS plant (the admin 14:4xZ: "so many 0 on the live"): the stations count the live board and meter, never
    # the retired loop v2 / room fields (red before: no stations block, the page drew 0 from d.pipe / d.loop2)
    _sb = stations_block([{'title': '[D3] RSI-CARD LZ1 x'}, {'title': '[D3] FREE-REVIEW y'}],
                         {'todo': [{'title': '[D3] RSI-CARD LZ2 x'}, {'title': '[D2] OTHER'}],
                          'done': [{'title': '[D3] RSI-CARD LZ0'}, {'title': '[D3] FREE-MUTATE z'}, {'title': '[D3] FREE-PLANTS w'}],
                          'at': _epoch_of('2026-11-16T14:00:00Z')},
                         {'at': '2026-11-16T14:00Z', 'hunt': {'finished': 47}, 'gate': {'gpu_gate_reads': 42, 'fresh_reads': 3,
                                                                                        'fresh_confirmed': 3}},
                         now=_epoch_of('2026-11-16T14:00:00Z'))
    assert (_sb['loop']['cards_open'], _sb['loop']['cards_done_today'], _sb['check']['doing'], _sb['check']['done_today'],
            _sb['test']['hunts_24h'], _sb['test']['finalist_reads_24h']) == (2, 1, 1, 2, 47, 42), _sb
    # LIVE-AUTO (engine 11-16): far reads unreachable; a pick sets the model; an unknown stopped name is retired
    assert world_state({}, {'health': 'far', 'running': None, 'harness': 'phone'}) == 'unreachable', 'a far phone reads unreachable, never stopped'
    assert world_state({'work_status': 'working', 'task_age_s': 35489, 'last_msg_age_s': 3834}, {'health': 'far', 'running': None, 'harness': 'server'}) == 'waiting',         'a 9.8 h old working word on the box (bot) is not working'
    assert world_state({'work_status': 'working', 'task_age_s': 120}, {'health': 'far', 'running': None, 'harness': 'server'}) == 'working',         'a fresh working word stands'
    assert world_state({}, {'health': 'awake', 'running': True, 'log_age_s': 20}) == 'working', 'awake with a 20 s old record is at work'
    # BOX-BEAT (forge 11-17 04:4xZ, site's FIX): the bot's own registry record - heartbeat 11.6 s old, status active,
    # stopped false, waiter listening, work_status 'deaf' 3.8 h old - is an UP agent, and the page must not say stopped.
    _box = {'health': 'far', 'running': None, 'harness': 'server'}
    assert world_state({'work_status': 'deaf', 'heartbeat_age_s': 11.6, 'stopped': False}, _box) == 'waiting',         'BOX-BEAT: a fresh hub heartbeat makes a deaf box agent up (waiting), never stopped'
    assert world_state({'work_status': 'working', 'heartbeat_age_s': 11.6, 'stopped': False}, _box) == 'working',         'BOX-BEAT: a fresh working word on a beating agent stands'
    assert world_state({'work_status': 'deaf', 'heartbeat_age_s': 4000, 'stopped': False}, _box) == 'stopped',         'BOX-BEAT: a 67-min old heartbeat does not lift the deaf word'
    assert world_state({'work_status': 'deaf', 'heartbeat_age_s': 11.6, 'stopped': True}, _box) == 'stopped',         'BOX-BEAT: the hub saying stopped wins over its own heartbeat'
    assert world_state({'work_status': 'deaf', 'heartbeat_age_s': 11.6, 'stopped': False},
                       {'running': False, 'health': 'deaf'}) == 'stopped',         'BOX-BEAT: a seat agent_ctl proves gone stays stopped (the beat never lifts a laptop agent)'
    assert world_state({'work_status': 'deaf', 'heartbeat_age_s': 11.6}, {'health': 'far', 'running': None, 'harness': 'phone'}) == 'unreachable',         'BOX-BEAT: an unreachable phone still reads unreachable, not waiting'
    # CLAIM-TIMER: the board's claim is the timer - a live lease reads working, an ended lease holds the row idle
    _t0 = 1794800000.0
    _brd = [{'id': 't_live', 'assignee': 'orion', 'status': 'claimed', 'title': '[D3] LIVE: a', 'claimed_at': '2026-11-16T03:00:00Z',
             'claim': {'by': 'orion', 'at': '2026-11-16T03:00:00Z', 'until': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_t0 + 900))}},
            {'id': 't_old', 'assignee': 'lyra', 'status': 'claimed', 'title': '[D3] OLD: b', 'claimed_at': '2026-11-16T01:00:00Z',
             'claim': {'by': 'lyra', 'at': '2026-11-16T01:00:00Z', 'until': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_t0 - 900))}}]
    _ct = {a['name']: a for a in world_agents(now=_t0, reg=[{'id': 'orion', 'work_status': 'waiting'}, {'id': 'lyra', 'work_status': 'working'}],
                                              ctl=[{'name': n_, 'where': 'laptop', 'running': True, 'health': 'awake', 'turn_age_s': 30} for n_ in ('orion', 'lyra')],
                                              done={}, app={}, modes={}, table=[], board=_brd, models=lambda n, m: (m, 'registry'), picks={})}
    assert _ct['orion']['state'] == 'working' and _ct['orion']['timer']['running'] is True and _ct['orion']['row_since'] == '2026-11-16T03:00:00Z', _ct['orion']
    assert _ct['lyra']['row_idle'] is True and _ct['lyra']['timer']['running'] is False, _ct['lyra']
    # CLAIM-TIMER-ANY (polaris M1-M3): two claims, the NEWEST lapsed and the older live -> working; a board 'expired' mark
    # with a future until -> not running; a stopped seat with a live lease -> row idle
    _isz = lambda s: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(s))
    _b2 = [{'id': 't_a', 'assignee': 'orion', 'status': 'claimed', 'title': '[D3] A', 'claimed_at': '2026-11-16T01:00:00Z',
            'claim': {'by': 'orion', 'until': _isz(_t0 + 900)}},
           {'id': 't_b', 'assignee': 'orion', 'status': 'claimed', 'title': '[D3] B', 'claimed_at': '2026-11-16T03:00:00Z',
            'claim': {'by': 'orion', 'until': _isz(_t0 - 60)}},
           {'id': 't_x', 'assignee': 'lyra', 'status': 'claimed', 'title': '[D3] X', 'claimed_at': '2026-11-16T03:00:00Z',
            'claim': {'by': 'lyra', 'until': _isz(_t0 + 900), 'expired': True}},
           {'id': 't_s', 'assignee': 'vega', 'status': 'claimed', 'title': '[D3] S', 'claimed_at': '2026-11-16T03:00:00Z',
            'claim': {'by': 'vega', 'until': _isz(_t0 + 900)}}]
    _c2 = {a['name']: a for a in world_agents(now=_t0, reg=[{'id': n_, 'work_status': 'waiting'} for n_ in ('orion', 'lyra', 'vega')],
                                              ctl=[{'name': 'orion', 'where': 'laptop', 'running': True, 'health': 'awake', 'turn_age_s': 30},
                                                   {'name': 'lyra', 'where': 'laptop', 'running': True, 'health': 'awake'},
                                                   {'name': 'vega', 'where': 'laptop', 'running': False, 'health': 'stopped'}],
                                              done={}, app={}, modes={}, table=[], board=_b2, models=lambda n, m: (m, 'registry'), picks={})}
    assert _c2['orion']['timer']['running'] is True and _c2['orion']['state'] == 'working' and _c2['orion']['row_idle'] is False, _c2['orion']
    assert _c2['lyra']['timer']['running'] is False and _c2['lyra']['row_idle'] is True, _c2['lyra']
    assert _c2['vega']['row_idle'] is True, _c2['vega']
    # RECORD-FIRST plants (engine 11-16 13:1xZ): a live lease never flies an idle agent - a seat whose last turn is 1 h old
    # and an app agent whose last turn is 38 h old (engine_helper) both read waiting while their timer runs; the hub's
    # 'working' word does not beat a seat's own 1 h old record (red before: lease promoted both, the word won)
    _b3 = [{'id': 't_h', 'assignee': 'orion', 'status': 'claimed', 'title': '[D3] H', 'claimed_at': '2026-11-16T03:00:00Z',
            'claim': {'by': 'orion', 'until': _isz(_t0 + 900)}},
           {'id': 't_e', 'assignee': 'engine_helper', 'status': 'claimed', 'title': '[D3] FREE-REVIEW x', 'claimed_at': '2026-11-16T03:00:00Z',
            'claim': {'by': 'engine_helper', 'until': _isz(_t0 + 900)}}]
    _c3 = {a['name']: a for a in world_agents(now=_t0, reg=[{'id': 'orion', 'work_status': 'working', 'task_age_s': 60},
                                                            {'id': 'engine_helper', 'work_status': 'working', 'task_age_s': 60}],
                                              ctl=[{'name': 'orion', 'where': 'laptop', 'running': True, 'health': 'awake', 'turn_age_s': 3600}],
                                              done={}, app={'engine_helper': {'state': 'waiting', 'session': 's', 'title': 'engine_helper',
                                                                               'model': 'h', 'age_s': 138937}},
                                              modes={}, table=[], board=_b3, models=lambda n, m: (m, 'registry'), picks={})}
    assert _c3['orion']['state'] == 'waiting' and _c3['orion']['timer']['running'] is True and _c3['orion']['row_idle'] is False, _c3['orion']
    assert _c3['engine_helper']['state'] == 'waiting' and _c3['engine_helper']['timer']['running'] is True, _c3['engine_helper']
    # forge's review M1/M2 plants: the 10-min edge is pinned both sides, and a 'working' health with a 38 h old turn is stuck
    assert world_state({}, {'health': 'awake', 'running': True, 'turn_age_s': 599}) == 'working' and         world_state({}, {'health': 'awake', 'running': True, 'turn_age_s': 601}) == 'waiting', 'RECORD-FIRST: the 10-min edge'
    assert world_state({}, {'health': 'working', 'running': True, 'turn_age_s': 138937}) == 'waiting', 'a 38 h turn is stuck'
    assert world_state({}, {'health': 'working', 'running': True, 'turn_age_s': 1200}) == 'working', 'a 20-min turn works'
    # RECORD-FIRST-JUDGES (forge's review M2 on 0fa8378b, engine 11-16 20:5xZ): the busy bound is 4 h, from the fleet's own
    # landings. RED before: at 5200 s a busy seat mid-turn read 'waiting'. The 14401 plant is what kills the old bound
    # widened back to a day (mutant M_world_3600: 3600 -> 86400 goes red here).
    assert world_state({}, {'health': 'working', 'running': True, 'busy': True, 'turn_age_s': 5200}) == 'working',         'a busy seat 87 min into a real landing is still at work'
    assert world_state({}, {'health': 'working', 'running': True, 'busy': True, 'turn_age_s': 14399}) == 'working',        'the stale-busy bound holds to 4 h'
    assert world_state({}, {'health': 'working', 'running': True, 'busy': True, 'turn_age_s': 14401}) == 'waiting',        'a turn older than 4 h is stuck, not at work'
    assert _resolve({'kind': 'event', 'name': 'V', 'path': '/no/such/VERSIONS.md'}, 0, {}, lambda p: (_ for _ in ()).throw(OSError()), False)[0]['ok'] is False,         'a named event file that is missing is not readable'
    # forge's review M1 on 0fa8378b: a LIST of named files is not a pattern (str(['a','b']) starts with '['), and a
    # literal path that exists is named even when its folder holds '['. RED before: the list read ok with no file at all.
    _br = os.path.join(tempfile.gettempdir(), 'rev[0]vmsfgtz6')
    os.makedirs(_br, exist_ok=True)
    _bp = os.path.join(_br, 'note.md')
    try:
        open(_bp, 'w').close()                    # a real file in a folder whose name holds '['
        assert _is_glob(['/no/such/A.md', '/no/such/B.md']) is False and _is_glob('/no/such/VERSIONS.md') is False
        assert _is_glob('/no/such/glob_*.md') is True and _is_glob(_bp) is False
        assert _resolve({'kind': 'event', 'name': 'V', 'path': ['/no/such/A.md', '/no/such/B.md']}, 0, {},
                        lambda p: (_ for _ in ()).throw(OSError()), False)[0]['ok'] is False,         'a list of named event files that are gone is not readable, not not-yet'
        assert _resolve({'kind': 'event', 'name': 'V', 'path': ['/no/such/glob_*.md']}, 0, {},
                        lambda p: (_ for _ in ()).throw(OSError()), False)[0]['ok'] is True,          'a list holding a glob with no match is still an event that has not happened'
        assert _resolve({'kind': 'event', 'name': 'V', 'path': _bp}, 0, {}, os.path.getmtime, False)[0]['ok'] is True,         'a real file in a bracketed folder is named, not a pattern'
    finally:
        os.remove(_bp)
        os.rmdir(_br)
    assert world_state({'work_status': 'working', 'task_age_s': 60}, {'health': 'awake', 'running': True, 'turn_age_s': 3600}) == 'waiting',         'RECORD-FIRST: a fresh hub word does not beat the seat own 1 h old turn'
    assert world_state({}, {'health': 'awake', 'running': True, 'log_age_s': 20, 'turn_age_s': 3600}) == 'waiting', \
        'an OpenCode or Hermes seat is judged by its last turn, not its idle log lines'
    _la = {a['name']: a for a in world_agents(reg=[{'id': 'orion', 'work_status': 'working', 'task': 'x', 'model': 'm'},
                                                   {'id': 'groq', 'work_status': 'offline', 'task': '', 'model': 'g'}],
                                              ctl=[{'name': 'orion', 'where': 'laptop', 'harness': 'opencode', 'running': True, 'health': 'awake'}],
                                              done={}, app={}, modes={}, table=[], board=[], models=lambda n, m: (m, 'registry'),
                                              picks={'orion': {'model': 'opencode-go/beam-free', 'key': 'OC_KEY_A1', 'age_min': 3}})}
    assert _la['orion']['model'] == 'opencode-go/beam-free' and _la['orion']['model_key'] == 'OC_KEY_A1', _la['orion']
    # ROSTER-ONLY (t_261116211440ed3e40): a name outside agent_ctl's roster is no longer folded as retired, it is not listed
    assert 'groq' not in _la and _la['orion']['retired'] is False, (sorted(_la), _la['orion'])
    # MODEL-FROM-SESSION F3 (atlas's review of 62aab6cd; engine 11-16 19:5xZ): the app session's own record is the model a
    # seat runs NOW, so a fresh per-turn pick does not overwrite it (red before: the pick block replaced the session model
    # set one line above). Its M3: a session word that names no model ('—') never wins - the pick still does.
    _ms = {a['name']: a for a in world_agents(now=_t0, reg=[{'id': 'engine_helper', 'work_status': 'working', 'model': 'haiku'}],
                                              ctl=[], done={}, app={'engine_helper': {'state': 'waiting', 'session': 's',
                                                                                     'model': 'claude-sonnet-5.5', 'age_s': 60}},
                                              modes={}, table=[], board=[], models=lambda n, m: (m, 'registry'),
                                              picks={'engine_helper': {'model': 'opencode-go/beam-free', 'key': 'OC_KEY_A1', 'age_min': 3}})}
    assert _ms['engine_helper']['model'] == 'claude-sonnet-5.5' and _ms['engine_helper']['model_from'] == 'its open app session', _ms['engine_helper']
    assert not _ms['engine_helper'].get('model_key'), 'a pick key is not shown beside the session model: %s' % _ms['engine_helper']
    _md = {a['name']: a for a in world_agents(now=_t0, reg=[{'id': 'engine_helper', 'work_status': 'working', 'model': 'haiku'}],
                                              ctl=[], done={}, app={'engine_helper': {'state': 'waiting', 'session': 's',
                                                                                     'model': '\u2014', 'age_s': 60}},
                                              modes={}, table=[], board=[], models=lambda n, m: (m, 'registry'),
                                              picks={'engine_helper': {'model': 'opencode-go/beam-free', 'key': 'OC_KEY_A1', 'age_min': 3}})}
    assert _md['engine_helper']['model'] == 'opencode-go/beam-free', _md['engine_helper']
    # SEAT-ROSTER plant (pytest moves HOME, so the real roster is unreachable here): plant the rename map.
    import sys as _sys, types as _types
    _fake_sr = _types.ModuleType('seat_roster')
    _m = {'orion': 'orion', 'lyra': 'lyra', 'vega': 'vega', 'opencode1': 'polaris', 'opencode2': 'capella',
          'opencode3': 'antares', 'router1': 'rigel', 'router2': 'deneb', 'router3': 'altair', 'router4': 'sirius'}
    _fake_sr.current = lambda n: _m.get(n, n)
    _fake_sr.internal = lambda n: {v: k for k, v in _m.items()}.get(n, n)
    _fake_sr.role = lambda n: 'free-oc' if n in _m or n in _m.values() else None
    _sys.modules['seat_roster'] = _fake_sr
    # SEAT-ROSTER: the hub says orion, agent_ctl still says orion: ONE agent named orion, its process and its timer joined
    _sn = world_agents(now=_t0, reg=[{'id': 'orion', 'work_status': 'working'}],
                       ctl=[{'name': 'orion', 'where': 'laptop', 'harness': 'opencode', 'running': True, 'health': 'awake'}],
                       done={}, app={}, modes={'orion': 'on'}, table=[], models=lambda n, m: (m, 'registry'),
                       picks={'orion': {'model': 'opencode-go/beam-free', 'key': 'OC_KEY_A1', 'age_min': 3}},
                       board=[{'id': 't_sn', 'assignee': 'orion', 'status': 'claimed', 'title': '[D3] SN: a',
                               'claimed_at': '2026-11-16T03:00:00Z', 'claim': {'by': 'orion', 'at': '2026-11-16T03:00:00Z',
                               'until': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(_t0 + 900))}}])
    assert [a['name'] for a in _sn] == ['orion'], [a['name'] for a in _sn]
    assert _sn[0]['state'] == 'working' and _sn[0]['harness'] == 'opencode' and _sn[0]['timer']['running'] is True, _sn[0]
    assert _sn[0]['model_key'] == 'OC_KEY_A1' and _sn[0]['retired'] is False, _sn[0]

    return 0


def run(argv=None):
    """THE ROUND AS THE JOB STARTS IT (engine 71795, 11-13 06:5xZ): a stage skipped for want of time is NOT a crash. The
    stage wrapper raises FeedBudget on purpose ('<stage> skipped: no time left'), and forge's S5 job read that raise as a
    Traceback at live_loop_feed.py:1632. Here it ends the round cleanly instead: the page is written from the last good
    data with the skipped stage named (data['budget']), one line says so, and the exit code is 0. A round with no last good
    to write writes nothing - an empty page is worse than yesterday's."""
    try:
        return main(sys.argv[1:] if argv is None else argv)
    except FeedBudget as e:
        stage = str(e).split(' skipped')[0].strip() or 'a stage'
        print('%s: the round ends here: %s' % (stage, str(e)[:160]), flush=True)
        base = {}
        try:
            base = dict(last_good() or {})
        except Exception as x:                               # noqa: BLE001 (no last good is said, never raised)
            print('last good: %s' % str(x)[:120], flush=True)
        if base:
            base['budget'] = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'stage': stage, 'why': str(e)[:160]}
            try:
                page = flush_page(base)
            except Exception as x:                           # noqa: BLE001 (a page that cannot be written prints)
                page = 'not written: %s' % str(x)[:80]
        else:
            page = 'kept: no last good to write'
        print('LIVE LOOP FEED: ok; a stage was skipped for want of time (%s); page %s' % (stage, page), flush=True)
        return 0


if __name__ == '__main__':
    sys.exit(run())
