#!/usr/bin/env python3
"""fleet_goal_feed.py - THE FREE FLEET'S CURRENT GOAL AS ONE METER, for the page's headline (engine, 2026-11-05).

The admin, 11-05 04:0xZ: "how can i see if the fleet improving or failing the goal ... they made 12k calls with zero
gain?". The page showed loop v2's numbers (parked 11-05, last gain 10-31), not what the fleet works on. Today's goal is
G2: the share of one-token engine faults (tools/g2_mutants.py) that our tests catch. A fleet kill card passes when its
test fails on the faulted engine and passes on the real one; it is GAIN only once it is committed (landed) to the repo.

  batches   each measured batch: faults tried, caught by the old tests, survivors (= kill cards)
  landed    kill tests committed in the repo (git ls-files engines/test_kill_*.py), and per batch
  score     caught by the tests at measure time, and the score with the landed tests counted (measured again by a new run)
  calls     the fleet's model calls today (tools/key_use.py, the call file), and calls per landed test

G2 LIVE (11-16): the trial totals come from the runner-era supply (~/B4L/agents/engine/supply/state.json), which the
GitHub runners wrote and which has not moved since they stopped on 11-14 - so it is the BASE, aged and named, never the
clock the page reads. What moves is the repo: kill tests land every day and each one names the fault it kills in its own
file name. `live` carries that read: its `at` is the newest kill test landed, `kill_tests_since_base` and
`faults_since_base` count what landed since the base, and `base` carries the frozen totals with their age.

Built into the loop-live feed's fleet_goal block (b4l.fleet_goal/1; the separate fleet-goal.json hub publish was retired by G3-A2); key names never, values never.

    python tools/fleet_goal_feed.py            build and print the one line
    python tools/fleet_goal_feed.py --print    build and print the whole doc
    python tools/fleet_goal_feed.py --open-cards   read the runners' open cards per file into supply/money_open.json
    python tools/fleet_goal_feed.py --selftest
"""
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ENG = os.path.expanduser('~/B4L/agents/engine')
# each measured batch keeps its own pair of files (g2_batch<N>_result.json, g2_batch<N>_mutants.json); a batch still on
# GitHub has no result file yet and is left out
BATCHES = [('batch %d' % k, os.path.join(ENG, 'g2_batch%d_result.json' % k), os.path.join(ENG, 'g2_batch%d_mutants.json' % k))
           for k in range(1, 21)]
REMEASURED = os.path.join(ENG, 'g2_remeasure.json')     # {batch: {"tried", "caught", "at"}} from a run after landing


GIT_CACHE = os.path.join(ENG, 'supply', 'fleet_goal_git_cache.json')   # GOAL-BUILD-FAST: file list + shown blobs, keyed by HEAD sha


def _head_sha(root=ROOT):
    """current HEAD sha; None when git is unavailable"""
    try:
        r = subprocess.run(['git', '-C', root, 'rev-parse', 'HEAD'], capture_output=True, text=True,
                           creationflags=FLAGS)
        if r.returncode != 0:      # AUDIT-FIX #10/#16/#19: an unborn HEAD echoes the literal 'HEAD' and exits 128
            return None
        return r.stdout.strip() or None
    except (OSError, ValueError):
        return None


def _git_cache():
    """read the on-disk git cache; returns {} when missing or unreadable"""
    try:
        with open(GIT_CACHE, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _save_git_cache(c):
    try:
        os.makedirs(os.path.dirname(GIT_CACHE), exist_ok=True)
        tmp = GIT_CACHE + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(c, f)
        os.replace(tmp, GIT_CACHE)
    except OSError:
        pass


def landed_tests(root=ROOT):
    """the committed kill tests' file names (cached by HEAD sha)"""
    sha = _head_sha(root)
    c = _git_cache()
    if sha and c.get('head') == sha and isinstance(c.get('landed'), list):
        return list(c['landed'])
    # AUDIT-FIX 4: HEAD's tree, not the index: a staged-but-uncommitted file is not landed, and the cache below is keyed by HEAD's sha
    r = subprocess.run(['git', '-C', root, 'ls-tree', '-r', '--name-only', 'HEAD', '--', 'engines'], capture_output=True, text=True,
                       creationflags=FLAGS)
    out = [p for p in r.stdout.split() if re.search(r'engines/test_kill_\d+_\d+\.py$', p)]
    if sha:
        c['head'] = sha
        c['landed'] = out
        _save_git_cache(c)
    return out


def line_of(path):
    """engines/test_kill_<line>_<col>.py -> (line, col)"""
    m = re.search(r'test_kill_(\d+)_(\d+)\.py$', path)
    return (int(m.group(1)), int(m.group(2))) if m else None


def batch_row(name, res, mlist, landed):
    """one batch: tried, caught, survivors, landed kill tests whose (line, col) is one of this batch's faults"""
    faults = {(m['line'], m['col']) for m in (mlist or {}).get('mutants', [])}
    mine = [p for p in landed if line_of(p) in faults]
    tried, caught = int(res.get('tried') or 0), int(res.get('caught') or 0)
    return {'batch': name, 'tried': tried, 'caught': caught, 'survived': int(res.get('survived') or 0),
            'score': round(100.0 * caught / tried, 1) if tried else None, 'landed': len(mine),
            'score_if_landed_hold': round(100.0 * min(tried, caught + len(mine)) / tried, 1) if tried else None}


SUPPLY_STATE = os.path.join(ENG, 'supply', 'state.json')
FOLD_CACHE_DIR = os.path.join(ENG, 'supply')       # GOAL-BUILD-FAST: kill_fold's parsed rows, one file per root
KILL_RE = re.compile(r'^(tools|studies|portfolio_sim|engines)/test_kill_(.+?)_(\d+)_(g(\d+)|\d+)(?:_t\d+)?\.py$')   # TRY-3 (11-09): a retry's own file, _t2/_t3


def _iso_z(ts):
    """a unix time as the feed's UTC stamp"""
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(ts))


KILL_FILE_RE = re.compile(r'(?:^|/)test_kill_[^/]*\.py$')       # AUDIT-FIX 5: the BASENAME is test_kill_*.py, as repo_kill_tests' doc says


def repo_kill_tests(since_ts, root=ROOT):
    """G2 LIVE (row t_261116101449a0299a): (the kill tests in the repo NOW, the ones committed since `since_ts`).

    Read from the repo, which is the thing that still moves while the GitHub runners are off. A name is a kill test when
    it is `test_kill_*.py` under one of the four code roots; the landed side is [{'at', 'path'}] newest first. An
    unreadable git gives (None, []), so the live block falls back to the base and says so - never a guess."""
    try:
        r = subprocess.run(['git', '-C', root, 'ls-files', 'tools', 'studies', 'portfolio_sim', 'engines'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', creationflags=FLAGS)
        # a nonzero git exit (a moved .git, a stale worktree, a dubious ownership) is UNKNOWN, never a 0: a claimed
        # zero is exactly the guess the docstring above forbids
        now_n = (sum(1 for p in (getattr(r, 'stdout', None) or '').splitlines() if KILL_FILE_RE.search(p))
                 if getattr(r, 'returncode', 0) == 0 else None)
    except (OSError, ValueError):
        now_n = None
    try:
        with_since = _iso_z(since_ts)
        r2 = subprocess.run(['git', '-C', root, 'log', '--since=%s' % with_since, '--name-only', '--format=%ct', '--',
                             'tools', 'studies', 'portfolio_sim', 'engines'],
                            capture_output=True, text=True, encoding='utf-8', errors='replace', creationflags=FLAGS)
    except (OSError, ValueError):
        return None, []
    if getattr(r2, 'returncode', 0) != 0:              # the landed side is unread as well: no number, no claim
        return None, []
    rows, at = [], None
    for ln in (getattr(r2, 'stdout', None) or '').splitlines():
        ln = ln.strip()
        if not ln:
            continue
        if len(ln) == 10 and ln.isdigit():
            at = _iso_z(int(ln))                        # the commit's own unix time, in this feed's stamp
        elif at and KILL_FILE_RE.search(ln):
            rows.append({'at': at, 'path': ln})
    return now_n, rows


LIVE_BASE_WHY = ('the runner-era supply: the GitHub runners are off since 11-14, so its tried/caught totals are the base '
                 'the live count starts from, not a clock')


def live_block(state_path=SUPPLY_STATE, kill_now=None, rows=None, tried=None, caught=None, now=None, root=ROOT):
    """G2 LIVE (row t_261116101449a0299a): what the G2 line reads and WHEN, so the page can say a true read time.

    The base (supply/state.json) is the runner-era supply: the GitHub runners have been off since 11-14, so its tried and
    caught totals never move again. What DOES move is the repo - kill tests land every day and each one names the fault it
    kills in its own file name (test_kill_<file>_<line>_<col>.py). `rows` are the kill tests committed since the base was
    written (the selftest injects them; otherwise they are read from git), so this block's `at` is a moving read time and
    `base` carries the frozen totals with their age and why. A landed test whose name does not carry a fault is counted
    apart (`unnamed_since_base`), never dropped."""
    now = time.time() if now is None else now
    try:
        base_at = os.path.getmtime(state_path)
    except OSError:
        base_at = None
    if rows is None:
        kill_now, rows = repo_kill_tests(base_at, root) if base_at else (kill_now, [])
    rows = [r for r in rows if '/test_kill_' in (r.get('path') or '')]
    faults, unnamed = set(), 0
    for r in rows:
        m = KILL_RE.match(r['path'])
        if m:
            faults.add((m.group(1) + '/' + m.group(2) + '.py', int(m.group(3)), m.group(5) or m.group(4)))
        else:
            unnamed += 1
    ats = [r['at'] for r in rows if r.get('at')]
    base = {'at': _iso_z(base_at) if base_at else None,
            'age_h': round((now - base_at) / 3600.0, 1) if base_at else None,
            'tried': tried, 'caught': caught, 'why': LIVE_BASE_WHY}
    return {'at': max(ats) if ats else base['at'],
            'read_at': _iso_z(now),
            'read': 'the repo: git ls-files (the kill tests now) + git log (the ones landed since the base)',
            'kill_tests': kill_now, 'kill_tests_since_base': len(rows), 'faults_since_base': len(faults),
            'unnamed_since_base': unnamed, 'base': base}


POOL_CACHE = os.path.join(ENG, 'supply', 'pool_cache.json')   # {mutants file: pool}: each file is read once, ever


def pool_alive(g, cache=None):
    """a re-measure's survivors times its file's pool / the faults it sent (None when the pool is unknown). The pool is the
    batch's own (new batches carry it), else its mutants file's, kept in `cache`: the page runs every 2 minutes, and 700
    mutants files of 100 KB each a run under load is the kind of read that got the feed KILLED at 180 s."""
    cache = {} if cache is None else cache
    try:
        sent = int(g.get('sent') or 0)
        pool = g.get('pool') or cache.get(g.get('mutants'))
        if not pool:
            pool = int(json.load(open(g.get('mutants'), encoding='utf-8')).get('pool') or 0)
            cache[g.get('mutants')] = pool
    except (OSError, ValueError, TypeError, AttributeError):
        return None
    if not pool or not sent:
        return None
    return (int(g['survived']) * max(pool, sent) + sent - 1) // sent


_BIG = None


def off_money(target, res, mutants_path):
    """MONEY-SCOPE (11-11, engine): how many of a re-measure's survivors sit on lines money_scope calls chart or report
    code (0 for a file with no entry, or when the mutants file cannot be read)"""
    try:
        sys.path.insert(0, HERE)
        import money_scope as MS
        if target not in MS.OFF_MONEY or not res.get('survivors'):
            return 0
        md = json.load(open(mutants_path, encoding='utf-8'))
        by = {m['id']: m for m in md.get('mutants', [])}
        made = md.get('commit')
        src = None
        if made:
            key = '%s:%s' % (made, target)
            c = _git_cache()
            if c.get('head') == _head_sha() and isinstance(c.get('blobs'), dict) and c['blobs'].get(key):
                src = c['blobs'][key]
            else:
                shown = subprocess.run(['git', '-C', ROOT, 'show', key], capture_output=True, text=True,
                                       encoding='utf-8', errors='replace', creationflags=FLAGS)
                src = shown.stdout if shown.returncode == 0 else None   # AUDIT-FIX #14: a failed show is no blob, and never cached as one
                if src is not None and _head_sha():
                    c.setdefault('blobs', {})[key] = src
                    _save_git_cache(c)
        return sum(1 for r in res['survivors'] if isinstance(r, dict) and r.get('id') in by
                   and not MS.is_money(target, by[r['id']]['line'], src or None))
    except Exception:                                   # noqa: BLE001 (the feed never dies on a helper)
        return 0


def big_files():
    """card_supply.BIG's files (a file that never reaches 'done': its batches try part of its pool); read once"""
    global _BIG
    if _BIG is None:
        try:
            sys.path.insert(0, HERE)
            import card_supply as CS
            _BIG = set(CS.BIG)
        except Exception:                                   # noqa: BLE001 (the feed never dies on a helper import)
            _BIG = {'engines/bull4life_backtest_alt_v1.py'}
    return _BIG


def fold_kill_files(files, root=ROOT):
    """KILL-FOLD (GOAL-W6, opencode1): the origin paths that count as landed kill files from the folds IN `files` (the fold
    file itself committed), an origin still on disk beside its fold left to the file loop (counted once). An unreadable fold
    adds nothing: kill_fold.fold_kills prints the one line naming it."""
    rows = fold_rows(root)
    have = set(files)
    return list(dict.fromkeys(o for o, fp, _n in rows if fp in have and o not in have))   # AUDIT-FIX 10: an origin in two folds once


def fold_rows(root=ROOT):
    """kill_fold.fold_kills' rows, CACHED by the fold files' own (path, mtime, size). GOAL-BUILD-FAST (11-13): the AST parse
    of the 45 fold files was 4.4 s of the meter's 5.3 s build (profile 06:29Z: ast.parse 45 calls, compile 3.0 s), and it
    ran every round - under load that is the round's whole 40 s cap. A fold changes only when the daily fold job lands one,
    so the rows are served from a file until a fold's mtime or size moves. The git reads the row guessed at are 0.2 s."""
    import glob
    import hashlib
    key = hashlib.sha1(os.path.abspath(root).encode('utf-8')).hexdigest()[:10]
    cache = os.path.join(FOLD_CACHE_DIR, 'kill_fold-%s.json' % key)
    sig, usable = [], True
    for fp in sorted(glob.glob(os.path.join(root, '*', 'test_kill_*_fold.py'))):
        try:
            st = os.stat(fp)
        except OSError:
            continue
        mt = getattr(st, 'st_mtime_ns', None)  # AUDIT-FIX 9: whole nanoseconds; a float mtime (a ~240 ns step at today's clock) folds two edits into one signature
        if not isinstance(mt, int):            # a stat result with no ns field: the float, as before
            mt = st.st_mtime                   # FINDING 1: a NaN mtime must not crash the feed; keep full precision
        if mt != mt:                           # NaN is the only float that is not equal to itself
            usable = False                     # CODEX-VERIFY FIX ROUND: 0.0 here let two different folds of one size share a signature
        sig.append([os.path.relpath(fp, root).replace(os.sep, '/'), mt, st.st_size])
    try:
        if not usable:                         # no clock to trust: read fresh, never serve from the cache, never save to it
            raise ValueError('a fold has no usable mtime')
        with open(cache, encoding='utf-8') as f:
            c = json.load(f)
        if c.get('sig') == sig and isinstance(c.get('rows'), list):
            return [tuple(r) for r in c['rows']]
    except (OSError, ValueError):
        pass
    try:
        import kill_fold as KF
        rows = KF.fold_kills(root)
    except Exception as e:                                   # noqa: BLE001 (the meter never dies on a fold)
        print('kill fold: %s' % str(e)[:160])
        return []
    if not usable:
        return rows
    try:
        os.makedirs(FOLD_CACHE_DIR, exist_ok=True)
        tmp = '%s.%d.tmp' % (cache, os.getpid())          # two rounds at once never write one temp file
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump({'sig': sig, 'rows': rows, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}, f)
        os.replace(tmp, cache)
    except OSError:
        pass
    return rows


def _gap_time(t):
    """FINDING 2: a batch time that is NaN or non-numeric is not comparable: None, so wide() skips it instead of crashing or
    picking a stale gap. A missing or zero time reads as 0.0, the oldest there is: a first gap with no time is still adopted
    and any gap with a real time replaces it (CODEX-VERIFY FIX ROUND pins both in test_fleet_goal_feed.py)."""
    try:
        v = float(t or 0)
    except (TypeError, ValueError):
        return None
    return v if v == v else None


def wide(state_path=SUPPLY_STATE, files=None, root=ROOT):
    """G2 WIDE (11-07, engine): the whole fleet's fault hunt, not only the engine's first 20 batches. The admin, 11-07
    17:3xZ: "you goal stuck at 94%". The meter read the engine's 7,115 faults (done, 94.1 %) while card_supply had sent
    600+ batches over tools/, studies/ and portfolio_sim/ and the fleet had landed 9,800+ kill tests the page never counted.
    Every batch's faults are new ones (fresh_pick skips a fault an earlier batch held), so tried and caught add up over all
    batches. A landed kill test kills its own faults: test_kill_<stem>_<line>_<col>.py one, ..._<line>_g<n>.py n (the
    judge checks that it fails with each). Killed per file is capped at that file's survivors."""
    try:
        st = json.load(open(state_path, encoding='utf-8'))
    except (OSError, ValueError):
        return None
    per = {}
    for b in st.get('batches') or []:
        r = b.get('result')
        try:
            d = json.load(open(r, encoding='utf-8')) if isinstance(r, str) else (r or {})
        except (OSError, ValueError):
            continue
        if not d.get('tried'):
            continue
        f = per.setdefault(b['target'], {'tried': 0, 'caught': 0, 'survived': 0, 'batches': 0})
        if b.get('gap'):
            # REMEASURE (11-09, engine): a gap batch runs the file's faults again against today's tests. It was added on top
            # (each fault counted twice) and what it found was never used (d19_strip: 303 'alive', 34 on the re-measure).
            # The newest one is kept apart; a full one (90 % of the file's faults or more) gives the file's alive count.
            bt = _gap_time(b.get('t'))                 # FINDING 2: a missing/NaN/bad batch time must not crash or corrupt
            gt = _gap_time((f.get('gap') or {}).get('t'))  # the gap pick only advances on two real, comparable times
            if bt is not None and gt is not None and bt >= gt:
                f['gap'] = {'t': bt, 'tried': int(d['tried']), 'survived': int(d.get('survived') or 0),
                            'sent': b.get('faults'), 'mutants': b.get('mutants'), 'pool': b.get('pool'),
                            'off': off_money(b['target'], d, b.get('mutants')),
                            'ids': [s.get('id') for s in d.get('survivors') or [] if isinstance(s, dict)]}
            continue
        f['tried'] += int(d['tried'])
        f['caught'] += int(d.get('caught') or 0)
        f['survived'] += int(d.get('survived') or 0)
        f['batches'] += 1
    if files is None:
        sha = _head_sha()
        c = _git_cache()
        if sha and c.get('head') == sha and isinstance(c.get('files_all'), list):
            out = list(c['files_all'])
        else:
            out = subprocess.run(['git', '-C', ROOT, 'ls-files', 'tools', 'studies', 'portfolio_sim', 'engines'],
                                 capture_output=True, text=True, creationflags=FLAGS).stdout.split()
            if sha:
                c['head'] = sha
                c['files_all'] = out
                _save_git_cache(c)
    else:
        out = files
    kills, n_tests = {}, 0

    def count(path):                                         # a kill file and a fold origin count the same way
        nonlocal n_tests
        m = KILL_RE.match(path)
        if not m:
            return
        n_tests += 1
        target = '%s/%s.py' % (m.group(1), m.group(2))
        kills[target] = kills.get(target, 0) + (int(m.group(5)) if m.group(5) else 1)
    for path in list(out) + fold_kill_files(out, root):
        count(path)
    tried = sum(f['tried'] for f in per.values())
    caught = sum(f['caught'] for f in per.values())
    real = os.path.abspath(state_path) == os.path.abspath(SUPPLY_STATE)
    cache = {}
    if real:
        try:
            cache = json.load(open(POOL_CACHE, encoding='utf-8'))
        except (OSError, ValueError):
            cache = {}
    n_cache = len(cache)

    def alive(t, f):
        left = f['survived'] - min(f['survived'], kills.get(t, 0))
        g = f.get('gap')
        est = pool_alive(g, cache) if g else None
        if g and t in big_files() and g.get('tried'):
            # BIG-TRIED (11-10 21:3xZ, engine): a big file's re-measure is a sample of its whole pool (s3170: 400 of the
            # engine's 11,701 faults, 62 alive), but the meter counts only the faults its batches tried (about 5,650).
            # Scaled to the pool it said 1,800 alive and the engine's landed kills counted for nothing (99.3 -> 99.2 %);
            # the honest share is the re-measure's survival rate times the faults tried.
            # MONEY-SCOPE (11-11): the re-measure's survivors on chart / report lines are not money faults
            est = (max(0, int(g['survived']) - int(g.get('off') or 0)) * f['tried'] + int(g['tried']) - 1) // int(g['tried'])
        if est is not None:
            # REMEASURE-POOL (11-10, engine, the same rule as card_supply.live_gaps): the newest re-measure scaled to the
            # file's pool, less the kill tests landed since it was sent. The 90 % rule compared one re-measure (400 faults
            # at most) with every batch the file ever had, so ci_mae read 72 alive after a full re-measure found 0.
            gk = ((st.get('files') or {}).get(t) or {}).get('gap_kills')
            return min(f['survived'], max(0, est - max(0, kills.get(t, 0) - int(gk)))) if gk is not None else min(left, est)
        return min(left, g['survived']) if g and f['tried'] and g['tried'] >= 0.9 * f['tried'] else left
    alive_by = {t: alive(t, f) for t, f in per.items()}
    killed = sum(f['survived'] - alive_by[t] for t, f in per.items())
    if real and len(cache) != n_cache:
        try:
            tmp = POOL_CACHE + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as fh:
                json.dump(cache, fh)
            os.replace(tmp, POOL_CACHE)
        except OSError:
            pass
    landed = sum(1 for t in kills if t in per)
    # ENGINE-NOW (11-11, engine): the engine file's own line from the same count. The page's "the engine alone" read the
    # G2 meter of its first batches (94.1 %, frozen since 11-05) while the engine had 970 of ~5,700 tried faults alive.
    eng = {t: {'tried': per[t]['tried'], 'alive': alive_by[t],
               'score': round(100.0 * (per[t]['tried'] - alive_by[t]) / per[t]['tried'], 1) if per[t]['tried'] else None}
           for t in big_files() if t in per}
    return {'engine': eng, 'files': len(per), 'batches': sum(f['batches'] for f in per.values()), 'tried': tried, 'caught': caught,
            'killed_by_landed': killed, 'kill_tests_landed': n_tests, 'files_with_landed_tests': landed,
            'score_measured': round(100.0 * caught / tried, 1) if tried else None,
            'score_with_landed': round(100.0 * (caught + killed) / tried, 1) if tried else None,
            'alive_by_file': {t: n for t, n in alive_by.items() if n}, 'measured_files': sorted(per),
            # MONEY-WALL: the survivors each alive file's newest re-measure names, for money_path's tries (build drops it)
            'newest_gap': {t: {'mutants': f['gap'].get('mutants'), 'ids': f['gap'].get('ids') or []}
                           for t, f in per.items() if alive_by[t] and f.get('gap')}}


def money_files(root=ROOT):
    """G4: the money path's code files: card_supply's PRIORITY (hunts, world, ship route) and every engines/ and
    portfolio_sim/ module"""
    sys.path.insert(0, HERE)
    import card_supply as CS
    out = list(CS.PRIORITY)
    for d in CS.MONEY_DIRS:                  # FINDING 3: a missing money dir is skipped, not a crash
        try:
            names = os.listdir(os.path.join(root, d))
        except OSError:
            continue
        out += sorted('%s/%s' % (d, f) for f in names
                      if f.endswith('.py') and not f.startswith(('test_', '_')) and not f.endswith('_selftest.py'))
    return out


CARDS_STATE = os.path.join(ENG, 'project_cards_state.json')   # project_cards' state: 'engine' = every card key made
OPEN_FILE = os.path.join(ENG, 'supply', 'money_open.json')      # {"at", "open": {file: open cards}}: --open-cards writes it
OPEN_EVERY_S = 600
FLAGS = 0x08000000 if os.name == 'nt' else 0                    # no console window for the detached read


def named_of(target, gap, sent):
    """the survivors the file's newest re-measure names, by engine_cards' keys: 'tries' [faults with 0, 1, 2, 3 kill cards
    made: a first card, R: its TRY-2, R3: its TRY-3, the last], 'routed' (of the 3s, those with a P3: project card) and
    'equivalent' (EQ: atlas's judge proved them uncatchable; counted apart, never in the tries). None without a re-measure
    or the cards state"""
    if not gap or sent is None:
        return None
    if not hasattr(sent, '__contains__'):   # FINDING 4: a non-collection sent (0, -1, NaN) is not a membership test
        return None
    try:
        sys.path.insert(0, HERE)
        import engine_cards as EC
        by = {m['id']: m for m in json.load(open(gap['mutants'], encoding='utf-8'))['mutants']}
    except Exception:                                   # noqa: BLE001 (the feed never dies on a helper)
        return None
    out = {'tries': [0, 0, 0, 0], 'routed': 0, 'equivalent': 0}
    for i in gap.get('ids') or []:
        if i in by:
            k = EC.kill_key(by[i], target)
            if 'EQ:' + k in sent:
                out['equivalent'] += 1
                continue
            n = 3 if 'R3:' + k in sent else 2 if 'R:' + k in sent else 1 if k in sent else 0
            out['tries'][n] += 1
            out['routed'] += n == 3 and 'P3:' + k in sent
    return out


def money_path(w, files=None, root=ROOT, sent=None, open_by=None):
    """G4 MONEY-PATH (11-10, engine): each money file measured by the fault hunt with no fault alive. G2/G3 counted only
    files that had a test_<stem>*.py, so live_change.py (it writes the live store), world_sync, world_fidelity, the spot
    engine and the fund simulator were never in the score. done = measured and 0 alive.
    MONEY-WALL (11-12, site; engine's piece 0): the admin asked why 16 of 24 never moves. Each file left says its alive
    faults, the ones its newest re-measure names by cards made (`tries`), how many of those had all 3 (`past_try3`: no
    card comes for them) and the open cards that name the file; `why` says it in one line for the headline.
    With atlas's judge: `routed` = past TRY-3 with a project card (P3:), out of past_try3; `equivalent` = faults proved
    uncatchable (EQ:), out of the tries and out of `alive` (scaled like it); a file whose alive are all equivalent is done."""
    files = money_files(root) if files is None else files
    measured, alive = set((w or {}).get('measured_files') or []), (w or {}).get('alive_by_file') or {}
    gaps = (w or {}).get('newest_gap') or {}
    opened = open_by.get('open') if isinstance(open_by, dict) and isinstance(open_by.get('open'), dict) else None
    rows = [{'file': f, 'measured': f in measured, 'alive': alive.get(f, 0) if f in measured else None,
             'done': f in measured and not alive.get(f)} for f in files]
    for r in rows:
        if r['measured'] and not r['done']:
            nf = named_of(r['file'], gaps.get(r['file']), sent)
            named = sum(nf['tries']) + nf['equivalent'] if nf else None
            # MONEY-WALL EQ (atlas's judge, 11-12): a fault proved equivalent leaves the alive count, scaled to the file's
            # alive count the way the re-measure itself is (named == alive on a small file; a share of a big file's)
            eq = (r['alive'] * nf['equivalent'] + named // 2) // named if nf and named else 0
            r.update(alive=r['alive'] - eq, done=r['alive'] <= eq, named=named, tries=nf and nf['tries'],
                     past_try3=nf['tries'][3] - nf['routed'] if nf else None, routed=nf and nf['routed'],
                     equivalent=eq if nf else None,
                     cards_open=int(opened.get(r['file'], 0)) if opened is not None else None)
    done = sum(r['done'] for r in rows)
    stuck = [r for r in rows if r['measured'] and not r['done']]
    never = [r['file'] for r in rows if not r['measured']]

    def total(k, among=stuck):
        v = [r[k] for r in among if r.get(k) is not None]
        return sum(v) if v else None
    wall = {'alive': sum(r['alive'] for r in stuck), 'named': total('named'), 'past_try3': total('past_try3'),
            'routed': total('routed'), 'equivalent': total('equivalent', rows),
            'cards_open': (total('cards_open') or 0) if opened is not None else None,
            'open_at': open_by.get('at') if opened is not None else None, 'never_measured': never}
    left = len(stuck) + len(never)
    why = '%d file%s left: %d faults alive' % (left, '' if left == 1 else 's', wall['alive'])
    if wall['named'] is not None:
        why += '; the newest re-measures name %d, and %d of them had all 3 cards (no card comes)' % (wall['named'], wall['past_try3'])
    if wall['routed']:
        why += '; %d sent to the project room' % wall['routed']
    if wall['equivalent']:
        why += '; %d judged equivalent (counted apart, not alive)' % wall['equivalent']
    at = str(wall['open_at'] or '')           # FINDING 5: a non-UTC offset is never reported as a bogus UTC Z
    tod = at[11:16] if len(at) >= 16 else ''
    read = ''
    if tod:
        if at.endswith('Z'):
            read = tod + 'Z'
        elif len(at) > 16:
            # the offset is what follows the clock, with or without seconds or a fraction ('07:40+05:00', '07:40:00.25-03:30')
            read = tod + re.sub(r'^:\d\d(?:\.\d+)?', '', at[16:])
    why += ('; %d cards open on them%s' % (wall['cards_open'], (' (read %s)' % read) if read else '')
            if wall['cards_open'] is not None else '; open cards not read yet')
    if never:
        why += '; never measured: %s' % ', '.join(never)
    return {'files': len(rows), 'measured': sum(r['measured'] for r in rows), 'done': done,
            'score': round(100.0 * done / len(rows), 1) if rows else None,
            'left': [r['file'] for r in rows if not r['done']], 'rows': rows,
            'wall': wall, 'why': why if left else None}


def count_open(queues, closed):
    """{file: the open cards whose TARGET line names it}, from fleet_queue.read_all's queues less the closed ids"""
    closed = set(closed or [])              # FINDING 6: closed=None must not crash the membership test
    out = {}
    for v in (queues or {}).values():
        for c in (v or {}).get('tasks') or []:
            m = re.search(r'^TARGET: *(\S+)', str(c.get('text') or ''), re.M) if c.get('id') not in closed else None
            if c.get('id') and m:
                out[m.group(1)] = out.get(m.group(1), 0) + 1
    return out


def write_open(path=OPEN_FILE):
    """--open-cards: the kept runners' open cards per file (fleet_queue over the hub, ~7 s at rest), written whole"""
    if not path:                            # FINDING 7: an empty path must be rejected, never write .tmp in the cwd
        return None
    try:
        sys.path.insert(0, HERE)
        import fleet_queue as FQ
        from fleet_kept import KEPT
        queues, _d, _q, closed = FQ.read_all(list(KEPT))
        doc = {'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'open': count_open(queues, set(closed or []))}
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(doc, f)
        os.replace(path + '.tmp', path)
        return doc
    finally:
        try:
            os.remove(path + '.lock')
        except OSError:
            pass


def open_cards(path=OPEN_FILE, every_s=OPEN_EVERY_S, spawn=True, now=None):
    """the open cards per file as last read ({'at', 'open'}; None before the first read). The read takes ~7 s at rest and
    more under load, and the goal build is capped at 40 s (live_loop_feed GOAL_BUILD_S), so the build never waits for it:
    an older file starts one read detached (a lock, one at a time) and the build serves the file that is there, the way
    live_loop_feed.fleet_hour_now serves fleet_hour"""
    now = time.time() if now is None else now
    try:                                     # FINDING 8: a NaN/zero/negative every_s is treated as fresh (no spawn)
        if isinstance(every_s, (list, tuple)):   # T71: the slot can receive a list (kept runners); use the default interval
            es = float(OPEN_EVERY_S)
        else:
            es = float(every_s)
    except (TypeError, ValueError):
        es = None
    if es is None or es != es or es <= 0:    # NaN (es != es), zero, or negative: fresh, never spawn
        fresh = True
    else:
        try:
            fresh = (now - os.path.getmtime(path)) < es
        except OSError:
            fresh = False
    if spawn and not fresh:
        try:
            busy = now - os.path.getmtime(path + '.lock') < 600
        except OSError:
            busy = False
        if not busy:
            try:
                open(path + '.lock', 'w').write(str(os.getpid()))
                subprocess.Popen([sys.executable, '-X', 'utf8', os.path.abspath(__file__), '--open-cards'], cwd=ROOT,
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                 creationflags=FLAGS)
            except OSError:
                pass
    return _load(path)


def calls_today(day=None):
    sys.path.insert(0, HERE)
    import key_use
    return sum(key_use.day_calls(day).values())


def build(now=None, landed=None, batches=None, calls=None, remeasured=None, live=None):
    now = now or time.time()
    landed = landed_tests() if landed is None else landed
    rows = []
    for name, rp, lp in (BATCHES if batches is None else batches):
        try:
            res = json.load(open(rp, encoding='utf-8')) if isinstance(rp, str) else rp
            ml = json.load(open(lp, encoding='utf-8')) if isinstance(lp, str) else lp
        except (OSError, ValueError):
            continue
        rows.append(batch_row(name, res, ml, landed))
    tried = sum(r['tried'] for r in rows)
    caught = sum(r['caught'] for r in rows)
    n_land = sum(r['landed'] for r in rows)
    calls = calls_today() if calls is None else calls
    remeasured = remeasured if remeasured is not None else _load(REMEASURED)
    w = wide() if batches is None else None
    gaps = w.pop('newest_gap', None) if w else None       # MONEY-WALL: survivor ids for money_path only, never published
    mp = None
    if batches is None:
        sent = (_load(CARDS_STATE) or {}).get('engine')
        mp = money_path(dict(w or {}, newest_gap=gaps), sent=set(sent) if isinstance(sent, list) else None,
                        open_by=open_cards())
    # 11-05: a batch measured again after its tests landed counts with that measured number; the others with caught + landed
    t_now = c_now = 0
    for r in rows:
        m = (remeasured or {}).get(r['batch']) or {}
        if m.get('tried'):
            mc = int(m.get('caught') or 0)   # AUDIT-FIX #9: a re-measure that logged tried but no caught yet reads 0, never KeyError
            r['remeasured'] = {'tried': int(m['tried']), 'caught': mc, 'at': m.get('at'),
                               'score': round(100.0 * mc / int(m['tried']), 1)}
            t_now, c_now = t_now + int(m['tried']), c_now + mc
        else:
            t_now, c_now = t_now + r['tried'], c_now + min(r['tried'], r['caught'] + r['landed'])
    first = round(100.0 * c_now / t_now, 1) if t_now else None
    e_now = next(iter(((w or {}).get('engine') or {}).values()), None)
    if e_now and batches is None:
        e_now = dict(e_now, by_hour=alive_hours(e_now['alive'], now))
    if live is None and batches is None:
        # G2 LIVE (row t_261116101449a0299a): the base is the runner-era supply; the read time comes from the repo
        live = live_block(tried=(w or {}).get('tried'), caught=(w or {}).get('caught'), now=now)
    return {'format': 'b4l.fleet_goal/1', 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now)),
            'goal': 'G2', 'title': 'Our tests catch engine faults',
            'live': live,
            # ENGINE-NOW: with the wide count read, the engine's score is its file's score today; the first 20 batches'
            # score (frozen since 11-05) is kept apart
            'score_first_batches': first, 'engine_now': e_now,
            'what': 'Each fault is one changed token in the engine (a < made <=, a + made -). A kill card asks for a test '
                    'that passes on the real engine and fails on the faulted one. It counts only once it is committed.',
            'score_measured': round(100.0 * caught / tried, 1) if tried else None,
            'score_with_landed': e_now['score'] if e_now and e_now.get('score') is not None else first,
            'remeasured': remeasured,
            'tried': tried, 'caught': caught, 'landed_tests': n_land, 'batches': rows,
            'tried_now': t_now, 'caught_now': c_now, 'caught_more': c_now - caught,   # faults, not tests: what the score now counts
            'calls_today': calls, 'calls_per_landed_test': round(calls / n_land, 1) if n_land else None,
            'wide': w, 'money_path': mp,
            'next_goal': {'goal': 'G4', 'title': 'The money path measured: every file from a hunt to the live bot has tests '
                                                 'that catch its faults',
                          'since': '2026-11-10'}}


ALIVE_HOURS = os.path.join(ENG, 'engine_alive_hours.json')     # [{"at": "<ISO hour>", "alive": n}, ...] oldest first


def alive_hours(alive, now=None, path=ALIVE_HOURS):
    """BY-HOUR (11-11, engine; site's ask 69943): the engine's alive count, one point an hour (the hour's last reading), the
    last 24 UTC hours, oldest first. A missed hour is left out, never written as 0. The feed runs every minute, so this
    file is the history the page reads its 6 h change from (falling: the fleet gains; rising: it burns)."""
    now = time.time() if now is None else now
    hour = time.strftime('%Y-%m-%dT%H:00Z', time.gmtime(now))
    try:
        pts = [p for p in json.load(open(path, encoding='utf-8')) if isinstance(p, dict) and p.get('at')]
    except (OSError, ValueError):
        pts = []
    try:                                     # FINDING 9: a NaN/inf alive is rejected, never crashes the feed
        alive_i = int(alive)
    except (TypeError, ValueError, OverflowError):   # AUDIT-FIX 8: None is no number either
        alive_i = None
    cut = time.strftime('%Y-%m-%dT%H:00Z', time.gmtime(now - 23 * 3600))
    if alive_i is None:      # AUDIT-FIX #18: a missing reading still owes the 24 h cut the docstring promises
        return sorted((p for p in pts if p['at'] >= cut), key=lambda p: p['at'])
    pts = [p for p in pts if p['at'] != hour] + [{'at': hour, 'alive': alive_i}]
    pts = sorted((p for p in pts if p['at'] >= cut), key=lambda p: p['at'])
    try:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(pts, f)
        os.replace(tmp, path)
    except OSError:
        pass
    return pts


def _load(p):
    try:
        return json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError):
        return None


def selftest():
    n = [0, 0]

    def t(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    ml = {'mutants': [{'line': 271, 'col': 12}, {'line': 300, 'col': 4}, {'line': 9, 'col': 1}]}
    res = {'tried': 3, 'caught': 1, 'survived': 2}
    landed = ['engines/test_kill_271_12.py', 'engines/test_kill_999_1.py', 'engines/test_goal_x_1.py']
    d = build(0, landed, [('b', res, ml)], 1000, {})
    t(d['batches'][0]['landed'] == 1 and d['landed_tests'] == 1, 'a landed test counts only for its own batch fault')
    t(d['score_measured'] == 33.3 and d['score_with_landed'] == 66.7, 'score measured 1/3, with the landed test 2/3')
    t(d['calls_per_landed_test'] == 1000.0, 'calls per landed test')
    import tempfile
    tmp = tempfile.mkdtemp()
    r1 = os.path.join(tmp, 'r1.json')
    json.dump({'tried': 10, 'caught': 6, 'survived': 4}, open(r1, 'w'))
    r2 = os.path.join(tmp, 'r2.json')
    json.dump({'tried': 5, 'caught': 5, 'survived': 0}, open(r2, 'w'))
    sp = os.path.join(tmp, 'state.json')
    json.dump({'batches': [{'target': 'tools/calc.py', 'result': r1}, {'target': 'tools/calc.py', 'result': r2},
                           {'target': 'studies/x.py', 'result': None}]}, open(sp, 'w'))
    w = wide(sp, ['tools/test_kill_calc_2_g2_t2.py', 'tools/test_kill_calc_9_4.py', 'tools/test_kill_calc_7_g6_t3.py',
                  'engines/test_kill_271_12.py', 'tools/test_calc.py'])
    t(w['tried'] == 15 and w['caught'] == 11 and w['batches'] == 2, 'wide: faults add up over every batch of a file (10 + 5)')
    t(w['killed_by_landed'] == 4 and w['score_with_landed'] == 100.0,
      'wide: a g2 test kills 2, a single test 1, a g6 test 6, capped at the 4 survivors of the file')
    t(w['kill_tests_landed'] == 3 and w['score_measured'] == 73.3, 'wide: the engine kill tests stay in the old meter')
    r3, r4 = os.path.join(tmp, 'r3.json'), os.path.join(tmp, 'r4.json')
    json.dump({'tried': 10, 'caught': 2, 'survived': 8}, open(r3, 'w'))
    json.dump({'tried': 10, 'caught': 8, 'survived': 2}, open(r4, 'w'))
    sp2 = os.path.join(tmp, 'state2.json')
    json.dump({'batches': [{'target': 'tools/g.py', 'result': r3, 't': 1}, {'target': 'tools/g.py', 'result': r4, 't': 2, 'gap': True}]},
              open(sp2, 'w'))
    w2 = wide(sp2, [])
    t(w2['tried'] == 10 and w2['caught'] == 2 and w2['killed_by_landed'] == 6 and w2['score_with_landed'] == 80.0,
      'REMEASURE: a gap batch is not counted twice; a full re-measure gives the file its alive faults (8 -> 2)')
    pm, r5, r6 = os.path.join(tmp, 'pm.json'), os.path.join(tmp, 'r5.json'), os.path.join(tmp, 'r6.json')
    json.dump({'pool': 1000, 'mutants': []}, open(pm, 'w'))
    json.dump({'tried': 300, 'caught': 280, 'survived': 20}, open(r5, 'w'))
    json.dump({'tried': 380, 'caught': 378, 'survived': 2}, open(r6, 'w'))
    sp3 = os.path.join(tmp, 'state3.json')
    json.dump({'batches': [{'target': 'tools/p.py', 'result': r5} for _ in range(3)] +
               [{'target': 'tools/p.py', 'result': r6, 'gap': True, 't': 5, 'faults': 400, 'mutants': pm}],
               'files': {'tools/p.py': {'gap_kills': 2}}}, open(sp3, 'w'))
    w3 = wide(sp3, ['tools/test_kill_p_1_g2.py', 'tools/test_kill_p_2_1.py'])
    t(w3['tried'] == 900 and w3['killed_by_landed'] == 56,
      'REMEASURE-POOL: 60 survived over 900; a re-measure of 400 of 1,000 finds 2 (5 for the file), 1 kill since: 4 alive (%s)' % w3)
    json.dump({'batches': [{'target': 'tools/p.py', 'result': r5} for _ in range(3)] +
               [{'target': 'tools/p.py', 'result': r6, 'gap': True, 't': 5, 'faults': 400, 'pool': 1000,
                 'mutants': os.path.join(tmp, 'gone.json')}], 'files': {'tools/p.py': {'gap_kills': 2}}}, open(sp3, 'w'))
    t(wide(sp3, ['tools/test_kill_p_1_g2.py', 'tools/test_kill_p_2_1.py'])['killed_by_landed'] == 56,
      'REMEASURE-POOL: a batch that carries its pool needs no mutants file read')
    ah = os.path.join(tmp, 'ah.json')
    t0 = 1794355200.0                                      # 2026-11-11T00:00Z
    alive_hours(10, t0 - 25 * 3600, ah)                     # too old: dropped later
    alive_hours(9, t0 - 2 * 3600, ah)
    alive_hours(8, t0 + 60, ah)
    pts = alive_hours(7, t0 + 120, ah)
    t(pts == [{'at': '2026-11-10T22:00Z', 'alive': 9}, {'at': '2026-11-11T00:00Z', 'alive': 7}],
      'BY-HOUR: one point an hour (its last reading), the last 24 h, oldest first, a missed hour left out (%s)' % pts)
    global _BIG
    keep_big, _BIG = _BIG, {'tools/p.py'}
    r7 = os.path.join(tmp, 'r7.json')
    json.dump({'tried': 380, 'caught': 360, 'survived': 20}, open(r7, 'w'))
    json.dump({'batches': [{'target': 'tools/p.py', 'result': r5} for _ in range(3)] +
               [{'target': 'tools/p.py', 'result': r7, 'gap': True, 't': 5, 'faults': 400, 'pool': 10000}],
               'files': {'tools/p.py': {'gap_kills': 0}}}, open(sp3, 'w'))
    w7 = wide(sp3, [])
    _BIG = keep_big
    # KILL-FOLD Q2 (GOAL-W6, opencode1): a fold's origins count exactly like the files of their names
    import shutil
    import kill_fold as KF
    fr = tempfile.mkdtemp(prefix='fold_')
    os.makedirs(os.path.join(fr, 'tools'))
    open(os.path.join(fr, 'tools', 'q.py'), 'w').write('def f(x):\n    return x + 1\n')
    open(os.path.join(fr, 'tools', 'test_kill_q_5_g2.py'), 'w').write('import q\n\n\ndef test_a():\n    assert q.f(4) == 5\n')
    open(os.path.join(fr, 'tools', 'test_kill_q_9_3.py'), 'w').write('import q\n\n\ndef test_b():\n    assert q.f(8) == 9\n')
    rq = os.path.join(tmp, 'rq.json')
    json.dump({'tried': 4, 'caught': 0, 'survived': 4}, open(rq, 'w'))
    spq = os.path.join(tmp, 'stateq.json')
    json.dump({'batches': [{'target': 'tools/q.py', 'result': rq}]}, open(spq, 'w'))
    before = wide(spq, ['tools/test_kill_q_5_g2.py', 'tools/test_kill_q_9_3.py'], root=fr)
    KF.fold('q', fr, rm=True)
    after = wide(spq, ['tools/test_kill_q_fold.py'], root=fr)
    t(before['killed_by_landed'] == after['killed_by_landed'] == 3
      and before['kill_tests_landed'] == after['kill_tests_landed'] == 2,
      'KILL-FOLD: a fold counts its origins exactly like their files (g2 + single = 3 killed, 2 tests) (%s vs %s)' % (before, after))
    open(os.path.join(fr, 'tools', 'test_kill_q_fold.py'), 'w').write('KILLS = make()\n')
    quiet = wide(spq, ['tools/test_kill_q_fold.py'], root=fr)
    t(quiet['killed_by_landed'] == 0 and quiet['kill_tests_landed'] == 0,
      'KILL-FOLD: a fold whose KILLS is not a literal adds nothing and raises nothing')
    shutil.rmtree(fr, ignore_errors=True)
    t(w7['killed_by_landed'] == 12,
      'BIG-TRIED: a big file\'s re-measure (20 of 380 alive) scales to its 900 tried faults (48 alive), not its pool of '
      '10,000 (500, capped at all 60 survivors) (%s)' % w7['killed_by_landed'])
    d0 = build(0, [], [('b', res, ml)], 500, {})
    t(d0['calls_per_landed_test'] is None and d0['score_with_landed'] == d0['score_measured'], 'nothing landed: no gain shown')
    d2 = build(0, landed, [('b', res, ml), ('c', {'tried': 10, 'caught': 2, 'survived': 8}, {'mutants': []})], 0,
               {'c': {'tried': 10, 'caught': 9, 'at': 'x'}})
    t(d2['score_with_landed'] == round(100.0 * (2 + 9) / 13, 1) and d2['batches'][1]['remeasured']['score'] == 90.0,
      'a re-measured batch counts with its measured number, the others with caught + landed')
    t(d2['caught_more'] == d2['caught_now'] - d2['caught'] == 11 - 3, 'faults caught beyond the old tests, a count of faults')
    t(line_of('engines/test_kill_6436_65.py') == (6436, 65) and line_of('engines/test_goal_a_1.py') is None, 'file name to fault')
    mp = money_path({'measured_files': ['engines/e.py', 'tools/ship.py'], 'alive_by_file': {'tools/ship.py': 2}},
                    ['engines/e.py', 'tools/ship.py', 'portfolio_sim/sim.py'])
    t((mp['done'], mp['measured'], mp['score'], mp['left']) == (1, 2, 33.3, ['tools/ship.py', 'portfolio_sim/sim.py'])
      and mp['rows'][2]['alive'] is None, 'G4: a money file is done only when measured with 0 alive; an unmeasured one is left')
    # MONEY-WALL (11-12, site): each file left says its named faults by cards made, the ones past TRY-3, and its open cards
    mm = os.path.join(tmp, 'mm.json')
    json.dump({'mutants': [{'id': 'a%d' % i, 'line': 10 + i, 'col': 2} for i in range(4)] + [{'id': 'e1', 'line': 20, 'col': 3}]},
              open(mm, 'w'))
    sent = {'G2:tools/a.py:11:2', 'G2:tools/a.py:12:2', 'R:G2:tools/a.py:12:2', 'G2:tools/a.py:13:2', 'R:G2:tools/a.py:13:2',
            'R3:G2:tools/a.py:13:2', 'G2:20:3', 'R:G2:20:3', 'R3:G2:20:3'}
    eng = 'engines/bull4life_backtest_alt_v1.py'
    ww = {'measured_files': ['tools/a.py', eng, 'tools/ok.py'], 'alive_by_file': {'tools/a.py': 6, eng: 30},
          'newest_gap': {'tools/a.py': {'mutants': mm, 'ids': ['a0', 'a1', 'a2', 'a3', 'gone']}, eng: {'mutants': mm, 'ids': ['e1']}}}
    four = ['tools/a.py', eng, 'tools/ok.py', 'portfolio_sim/new.py']
    mw = money_path(ww, four, sent=sent, open_by={'at': '2026-11-12T07:40:00Z', 'open': {'tools/a.py': 2, 'tools/x.py': 5}})
    ra = mw['rows'][0]
    t(ra['tries'] == [1, 1, 1, 1] and (ra['named'], ra['past_try3'], ra['cards_open']) == (4, 1, 2),
      'MONEY-WALL: a file left counts its named faults by cards made (0, 1, 2, 3 of them); the one with 3 is past TRY-3 (%s)' % ra)
    t((mw['rows'][1]['past_try3'], mw['rows'][1]['cards_open']) == (1, 0) and 'tries' not in mw['rows'][2],
      "MONEY-WALL: the engine's own keys (G2:line:col) count; no open card on a file is 0 open; a done file has no wall line")
    t(mw['wall'] == {'alive': 36, 'named': 5, 'past_try3': 2, 'routed': 0, 'equivalent': 0, 'cards_open': 2,
                     'open_at': '2026-11-12T07:40:00Z', 'never_measured': ['portfolio_sim/new.py']},
      'MONEY-WALL: the wall adds the files left (%s)' % mw['wall'])
    # MONEY-WALL EQ (atlas's judge): EQ: proved uncatchable, P3: past TRY-3 sent to the project room
    me = money_path(ww, four, sent=sent | {'EQ:G2:tools/a.py:10:2', 'P3:G2:tools/a.py:13:2'})
    rq = me['rows'][0]
    t((rq['tries'], rq['named'], rq['equivalent'], rq['alive'], rq['routed'], rq['past_try3']) == ([0, 1, 1, 1], 4, 2, 4, 1, 0),
      'MONEY-WALL EQ: one of 4 named judged equivalent leaves the tries and 2 of 6 alive (scaled); the routed 3 is no '
      'longer "no card comes" (%s)' % rq)
    t(me['why'] == '3 files left: 34 faults alive; the newest re-measures name 5, and 1 of them had all 3 cards (no card '
                   'comes); 1 sent to the project room; 2 judged equivalent (counted apart, not alive); open cards not read '
                   'yet; never measured: portfolio_sim/new.py', 'MONEY-WALL EQ: why = %s' % me['why'])
    allq = money_path(ww, four, sent=sent | {'EQ:G2:20:3'})
    t(allq['done'] == mw['done'] + 1 and allq['rows'][1]['done'] and allq['rows'][1]['alive'] == 0
      and allq['wall']['equivalent'] == 30 and eng not in allq['left'],
      'MONEY-WALL EQ: a file whose named faults are all equivalent is done, so the meter moves (%d -> %d)' % (mw['done'], allq['done']))
    t(mw['why'] == '3 files left: 36 faults alive; the newest re-measures name 5, and 2 of them had all 3 cards (no card '
                   'comes); 2 cards open on them (read 07:40Z); never measured: portfolio_sim/new.py', 'MONEY-WALL: why = %s' % mw['why'])
    m0 = money_path(ww, four)
    t(m0['rows'][0]['tries'] is None and m0['why'] == '3 files left: 36 faults alive; open cards not read yet; never measured: '
      'portfolio_sim/new.py', 'MONEY-WALL: with no cards state and no open read, the line says only what it knows (%s)' % m0['why'])
    t(money_path(ww, ['tools/ok.py'])['why'] is None, 'MONEY-WALL: nothing left, no why')
    bad = money_path(ww, four, sent=sent, open_by={'at': 'x', 'open': ['not', 'a', 'dict']})
    t(bad['rows'][0]['cards_open'] is None and bad['wall']['open_at'] is None and bad['why'].endswith(
      'open cards not read yet; never measured: portfolio_sim/new.py'), 'MONEY-WALL: a broken open file reads as not read, never a crash')
    t(money_path(ww, four, sent=sent, open_by={'open': {}})['why'].count('0 cards open on them;') == 1,
      'MONEY-WALL: an open read with no time says the count without a time')
    r7, sp4 = os.path.join(tmp, 'r7.json'), os.path.join(tmp, 'state4.json')
    json.dump({'tried': 4, 'caught': 2, 'survived': 2, 'survivors': [{'id': 'a1'}, {'id': 'a3'}]}, open(r7, 'w'))
    json.dump({'batches': [{'target': 'tools/a.py', 'result': r3, 't': 1},
                           {'target': 'tools/a.py', 'result': r7, 't': 2, 'gap': True, 'mutants': mm}]}, open(sp4, 'w'))
    w4 = wide(sp4, [])
    t(w4['newest_gap'] == {'tools/a.py': {'mutants': mm, 'ids': ['a1', 'a3']}}
      and money_path(w4, ['tools/a.py'], sent=sent)['rows'][0]['tries'] == [0, 1, 0, 1],
      'MONEY-WALL: wide hands the newest re-measure\'s survivors to money_path: a1 had 1 card, a3 all 3 (%s)' % w4.get('newest_gap'))
    q = {'r1': {'tasks': [{'id': 'c1', 'text': 'x\nTARGET: tools/a.py\n'}, {'id': 'c2', 'text': 'TARGET: tools/a.py'},
                          {'id': 'c3', 'text': 'no target line'}, {'text': 'TARGET: tools/a.py'}]},
         'r2': {'tasks': [{'id': 'c4', 'text': 'TARGET: studies/s.py'}]}, 'r3': None}
    t(count_open(q, {'c2'}) == {'tools/a.py': 1, 'studies/s.py': 1}, 'MONEY-WALL: open cards per file, closed and id-less ones out')
    op = os.path.join(tmp, 'open.json')
    t(open_cards(op, spawn=False) is None, 'MONEY-WALL: no open read yet is None, never 0')
    json.dump({'at': 'x', 'open': {'tools/a.py': 1}}, open(op, 'w'))
    t(open_cards(op, spawn=False) == {'at': 'x', 'open': {'tools/a.py': 1}} and not os.path.exists(op + '.lock'),
      'MONEY-WALL: the build serves the last read and starts nothing with spawn off')
    # ------------------------------------------------ G2 LIVE (row t_261116101449a0299a): the read time moves with
    # the repo, and the runner-era supply stays the base, named and aged - never the clock the page reads.
    st5 = os.path.join(tmp, 'state5.json')
    json.dump({'batches': []}, open(st5, 'w'))
    os.utime(st5, (1700000000, 1700000000))            # the base written, then 50 h of no writes
    NOW5 = 1700180000.0
    rows5 = [{'at': '2026-11-16T09:10:00Z', 'path': 'engines/test_kill_bull4life_backtest_alt_v1_3819_5135.py'},
             {'at': '2026-11-16T09:10:00Z', 'path': 'engines/test_kill_bull4life_backtest_alt_v1_3819_5135.py'},
             {'at': '2026-11-16T08:00:00Z', 'path': 'engines/test_kill_1009_37.py'},
             {'at': '2026-11-16T08:00:00Z', 'path': 'tools/test_kill_calc_271_12.py'},
             {'at': '2026-11-16T08:00:00Z', 'path': 'tools/test_not_a_kill.py'}]
    lb = live_block(st5, kill_now=13694, rows=rows5, tried=218309, caught=175445, now=NOW5)
    t(lb['at'] == '2026-11-16T09:10:00Z' and lb['at'] != lb['base']['at'],
      'G2 LIVE: the read time is the newest kill test landed, not the base file\'s 50 h old mtime (%s vs %s)'
      % (lb['at'], lb['base']['at']))
    t(lb['base']['age_h'] == 50.0 and lb['base']['tried'] == 218309 and 'runners are off' in lb['base']['why'],
      'G2 LIVE: the base keeps its age (50.0 h) and totals and SAYS it is the runner era, never a clock (%s)' % lb['base'])
    t(lb['kill_tests_since_base'] == 4 and lb['faults_since_base'] == 2 and lb['unnamed_since_base'] == 1,
      'G2 LIVE: 4 kill tests landed since the base name 2 distinct faults; the 1 whose name carries no fault is counted '
      'apart, and a non-kill file is not counted (%s/%s/%s)'
      % (lb['kill_tests_since_base'], lb['faults_since_base'], lb['unnamed_since_base']))
    t(lb['kill_tests'] == 13694 and 'git' in lb['read'], 'G2 LIVE: the block names the repo count and the source it read')
    dsq = build(0, ['engines/test_kill_271_12.py'], [('b', res, ml)], 1000, {}, live=lb)
    t(dsq['live']['at'] == '2026-11-16T09:10:00Z', 'G2 LIVE: build carries the live block, so the page reads its time')
    old5 = {'at': _iso_z(os.path.getmtime(st5)), 'why': 'not written in 50.0 h (its cadence 6.0 h)'}
    t(old5['at'] != lb['at'] and lb['at'] > old5['at'],
      'G2 LIVE PLANT: the OLD reader (supply/state.json\'s own mtime) names %s and "not written in 50.0 h"; the fixed '
      'line reads %s' % (old5['at'], lb['at']))
    # ------------------------------------------------ G2 LIVE PLANTS (row t_26111613272575c525): the survivors of
    # the FREE-MUTATE run, killed here. The injected-row plants above never call repo_kill_tests, and their build()
    # call passes live= explicitly, so neither covers these lines.
    TS6 = 1794355200                                      # 2026-11-11T00:00:00Z, the planted commit's own time
    gr = tempfile.mkdtemp(prefix='killrepo_')
    os.makedirs(os.path.join(gr, 'tools'))
    open(os.path.join(gr, 'tools', 'test_kill_q_5_g2.py'), 'w').write('def test_a():\n    assert 1\n')
    genv = dict(os.environ, GIT_AUTHOR_DATE='@%d' % TS6, GIT_COMMITTER_DATE='@%d' % TS6,
                GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t')
    for gargs in (['git', 'init', '-q'], ['git', 'add', '-A'], ['git', 'commit', '-q', '-m', 'x']):
        subprocess.run(gargs, cwd=gr, env=genv, capture_output=True)
    now6, rows6 = repo_kill_tests(TS6 - 100, root=gr)
    shutil.rmtree(gr, ignore_errors=True)
    t(now6 == 1 and [r['path'] for r in rows6] == ['tools/test_kill_q_5_g2.py']
      and rows6[0]['at'] == '2026-11-11T00:00:00Z',
      'G2 LIVE PLANT repo: repo_kill_tests counts the committed kill test (1, not 0) and takes its landed stamp from '
      'the commit time, not the base (%s / %s)' % (now6, rows6))
    _keep = {k: globals()[k] for k in ('open_cards', 'wide')}
    globals()['open_cards'] = lambda *a, **k: None         # the plant never spawns an open-cards read
    globals()['wide'] = lambda *a, **k: {}                 # ... nor writes the fold and alive-hours caches
    try:
        db = build(now=NOW5, landed=[], batches=None, calls=0, remeasured={})
    finally:
        globals().update(_keep)
    lv = db.get('live') or {}
    t(isinstance(db.get('live'), dict) and lv.get('read_at') == '2023-11-17T00:13:20Z',
      'G2 LIVE PLANT build: build() called the page\'s way (no batch list) builds the live block itself, so the '
      'guard deciding it is live and not dead (%s)' % lv.get('read_at'))

    print('FLEET_GOAL_FEED SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--open-cards' in argv:
        d = write_open()
        print('fleet_goal_feed: %d open cards over %d files, written %s' % (sum(d['open'].values()), len(d['open']), OPEN_FILE))
        return 0
    doc = build()
    if '--print' in argv:
        print(json.dumps({k: v for k, v in doc.items() if k != 'what'}, indent=1))
        return 0
    w = doc.get('wide') or {}
    print('fleet_goal_feed: G2 %s %% measured, %s %% with %d landed tests; WIDE %s files %s %% -> %s %% with %s kill tests; '
          '%d calls today' % (doc['score_measured'], doc['score_with_landed'], doc['landed_tests'], w.get('files'),
                                           w.get('score_measured'), w.get('score_with_landed'), w.get('kill_tests_landed'),
                                           doc['calls_today']))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
