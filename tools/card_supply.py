#!/usr/bin/env python3
"""card_supply.py - the free fleet's next kill cards, made without the leader (engine, 2026-11-05).

11-05 16:4xZ: 3 of 104 seats worked and the card pool was empty for hours. Every fault the engine's tests could miss had been
tried (7,205 of 7,205, score 95.6 %) and every survivor was already a card; the next batch on another file was a chain of
hand steps (gen, push, a box script, the runners, merge, scp, add_kills) that only ran while the leader typed it.
This tool runs that chain, up to INFLIGHT batches at once, from the orchestrator's cycle:

  step   with a batch on the runners: read its box log; when the shards are fetched, merge them on the box, copy the
         result home and queue its survivors as kill cards (engine_cards.add_kills, grouped by function).
         With none and fewer than --low open cards: pick the next file (PRIORITY first, then every file with a test
         beside it, longest first), make up to --max faults on it that no earlier batch tried, and send them.
  status the batch in flight and the files done.

A file is sent only when it is committed and pushed as it is here, and the agents' snapshot holds the same text (else a
fault's line would point at other code in the agents' copy). When the snapshot differs and no card is open, it is
published again first (project_snap_publish --via-box). A file with no fault left is marked done; a batch whose runs fail
twice marks its file failed (a batch that lands resets the count). A box that does not answer leaves a batch running; a job
that ended or aged out with no line in its log, or whose merge keeps failing, is lost: it frees its slot without counting a
fail, and LOST_RUN lost in a row (none landed between) mark the file failed. A job past its hours whose fleet_offload is
still alive keeps its slot (said once). A start whose ssh did not answer is held in flight as unconfirmed (an ERR line; its
name is never made again) until the box shows its pid; no pid after UNCONFIRMED_MIN minutes frees it as lost. An import of the target the batch commit lacks refuses the send. A failed batch, and one whose survivors the snapshot no longer holds (it moved during the batch), keeps its faults:
the next batch on the file makes them again. The runners run the faults (tools/fleet_offload.py study on the box, nice 19),
never the laptop.

    python tools/card_supply.py step [--low 60] [--max 400]         the loop's news; the loop started when none runs
    python tools/card_supply.py loop [--minutes 60] [--low 60] [--max 400]    a step every 90 s (what `step` starts)
    python tools/card_supply.py step --fg [--open N] [--low 60] [--max 400] [--dry]    one step here (refused while the loop runs)
    python tools/card_supply.py status
    python tools/card_supply.py --selftest
"""
import ast
import concurrent.futures
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time
import warnings

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine')
DIR = os.path.join(HOME, 'supply')
STATE = os.path.join(DIR, 'state.json')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
# the files that decide what reaches the bot first: the hunts' gates and worlds, then the ship route
PRIORITY = ['studies/stage2_ab.py', 'tools/coin_hunt.py', 'tools/world_sync.py', 'studies/multistart_survival.py',
            'tools/world_fidelity.py', 'tools/live_change.py', 'tools/export_best_configs.py', 'tools/approved_set.py',
            'tools/app_candidate.py', 'tools/proof_xrp3m.py', 'studies/fidelity_vectors.py', 'tools/hunt_watch.py']
CODE_DIRS = ('tools', 'studies', 'engines', 'portfolio_sim')
# WAVE (11-09): the fault kinds tools/g2_mutants.py makes. A file done on an older wave is measured once more; its earlier
# faults are skipped as tried, so that batch holds only the new kinds (wave 3: dropped return values, continue/break,
# any/all, in/not in). Read from g2_mutants itself so the two never disagree.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g2_mutants as G2M  # noqa: E402
WAVE = G2M.WAVE
OLD_BATCHES = os.path.join(HOME, 'g[23]_batch*_mutants.json')       # the batches sent by hand before this tool
MAX_HOURS = 4                                                       # a batch older than this on the runners is lost
LOST_RUN = 3                        # this many batches on one file lost in a row (none landed between) mark it failed
ERR_TRIES, ERR_HOURS = 3, 1         # a fetched batch whose merge failed this often over this long (box answering) is lost
# the box log lines that end a batch: its result, or fleet_offload's end without one (die() prints 'fleet_offload: ...',
# a run that failed, was cancelled or timed out). Review 11-05: die() and 'conclusion: timeout' matched nothing, so a dead
# batch held its slot for MAX_HOURS.
POLL_END = '^fetched [0-9]+ shard|^conclusion: (failure|cancelled|timeout)|Traceback|^error:|^fleet_offload: '


def git(*a):
    r = subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace', **NOWIN)
    return r.returncode, (r.stdout or '').strip()


def load():
    try:
        return json.load(open(STATE, encoding='utf-8'))
    except (OSError, ValueError):
        return {'current': None, 'files': {}, 'batches': []}


def save(st):
    os.makedirs(DIR, exist_ok=True)
    tmp = STATE + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(st, f, indent=1)
    # SAVE-RETRY (11-09, engine): a reader holding state.json for a moment (a panel, an editor) makes the rename fail with
    # WinError 5; three steps lost their whole save that way (11-08 08:12Z, 20:26Z, 11-09 13:09Z). Try again for ~3 s.
    for i in range(15):
        try:
            os.replace(tmp, STATE)
            return
        except PermissionError:
            if i == 14:
                raise
            time.sleep(0.2)


def candidates(root=ROOT):
    """[(target, tests_glob)]: PRIORITY first, then every code file with a test_<stem>*.py beside it, longest first.
    11-08 (engine): only a test file committed at HEAD counts. project_land writes a row's test into the tree before its
    commit; a batch sent then ran at HEAD, where no test existed, and all 162 faults of card_source2 came back 'unrun'."""
    out = {}
    head = set(head_blobs()) if root == ROOT else None      # None (a planted root): every file in the folder counts
    for d in CODE_DIRS:
        for t in glob.glob(os.path.join(root, d, 'test_*.py')):
            if head is not None and '%s/%s' % (d, os.path.basename(t)) not in head:
                continue
            stem = os.path.basename(t)[5:]
            f = os.path.join(root, d, stem)
            if os.path.exists(f):
                out['%s/%s' % (d, stem)] = '%s/test_%s*.py' % (d, stem[:-3])
            else:                                           # test_<stem>_<part>.py: its file is the longest stem that exists
                parts = stem[:-3].split('_')
                for k in range(len(parts) - 1, 0, -1):
                    g = os.path.join(root, d, '_'.join(parts[:k]) + '.py')
                    if os.path.exists(g):
                        out.setdefault('%s/%s.py' % (d, '_'.join(parts[:k])), '%s/test_%s*.py' % (d, '_'.join(parts[:k])))
                        break
    for t, g in MONEY_TESTS.items():                        # G4: money files whose tests go by another name
        if os.path.exists(os.path.join(root, *t.split('/'))) and glob.glob(os.path.join(root, *g.split('/'))):
            out.setdefault(t, g)

    def size(p):
        try:
            return sum(1 for _ in open(os.path.join(root, *p.split('/')), encoding='utf-8', errors='replace'))
        except OSError:
            return 0
    rest = sorted((p for p in out if p not in PRIORITY), key=lambda p: (-size(p), p))
    if root == ROOT:
        rest = sorted(rest, key=lambda p: p.split('/')[0] not in MONEY_DIRS)    # stable: size order kept inside each part
    return [(p, out[p]) for p in PRIORITY if p in out] + [(p, out[p]) for p in rest]


# MONEY-FIRST (11-09 13:5xZ, engine): in 24 h all 1,578 batches went to studies/ and tools/ scripts and none to the engine
# or the simulator. The money path goes first: the PRIORITY files (hunts, world, ship route), then engines/ and
# portfolio_sim/, then the rest. 226ff02c dropped the rest (MONEY-ONLY) and the admin called stopping the flow the worst
# choice: the flow is never stopped, it is pointed at gain.
MONEY_DIRS = ('engines', 'portfolio_sim')
# G4 MONEY-PATH (11-10, engine): the spot engine (1,473 lines, hunter_hooks runs it) has its tests as test_spot_*.py, so
# the test_<stem>*.py rule never made it a candidate and no fault was ever planted in it
MONEY_TESTS = {'engines/spot_backtest_alt_v1.py': 'engines/test_spot_*.py',
               # the engine itself: its 1,640 tests go by test_alt_*, test_burn_*, test_goal_*, test_kill_<line>_<col> (none
               # test_bull4life_*), so only the old 20 G2 batches measured it (94.1 %). Its first try (03:33Z) put the kit on
               # one git command line (WinError 206, fixed by ARGS-CAP); its map is BY-NAME (g2_mutants) and its batch BIG.
               'engines/bull4life_backtest_alt_v1.py': 'engines/test_*.py'}


_IMPORTS = {}       # (path, mtime) -> names: tests_for read all 2,476 test files each call, 14 s, up to 8 calls a step (11-05)


def imports(path):
    try:
        key = (path, os.path.getmtime(path))
    except OSError:
        return set()
    if key not in _IMPORTS:
        _IMPORTS[key] = _imports(path)
    return _IMPORTS[key]


def _imports(path):
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')                   # a test file's bad escape is not ours to report
            tree = ast.parse(open(path, encoding='utf-8', errors='replace').read())
    except (OSError, SyntaxError, ValueError):
        return set()
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            names |= {a.name for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
            names.add(n.module)
            names |= {'%s.%s' % (n.module, a.name) for a in n.names}
    return names


def deps(files, root=ROOT, cap=80):
    """the repo's own .py files the given files import, closed over their imports (at most cap): the runner kit needs them"""
    seen, todo = set(), list(files)
    while todo and len(seen) < cap:
        f = todo.pop(0)
        if f in seen:
            continue
        seen.add(f)
        for name in imports(os.path.join(root, *f.split('/'))):
            rel = name.replace('.', '/') + '.py'
            for d in ('',) + CODE_DIRS:
                p = (d + '/' + rel) if d else rel
                if os.path.isfile(os.path.join(root, *p.split('/'))) and p not in seen:
                    todo.append(p)
                    break
    return sorted(seen)


_TI = {'at': 0.0, 'root': None, 'idx': {}}
TEST_INDEX_S = 600      # 11-09: 120 s rebuilt it many times a step; a test landed in the last 10 minutes joins the next index
IMPORTS_CACHE = os.path.join(DIR, 'imports_cache.json')


def _imports_disk(load=True):
    """IMPORTS-DISK (11-09, engine): the parsed imports outlive the loop process. Each loop restart (every code change)
    parsed all 13,000 test files again: tests_for took 288 s cold. {path: [mtime, names]} on disk, an entry used only
    while its file's mtime is the same."""
    if load:
        try:
            for path, (mt, names) in json.load(open(IMPORTS_CACHE, encoding='utf-8')).items():
                _IMPORTS.setdefault((path, mt), set(names))
        except (OSError, ValueError, TypeError):
            pass
        return
    newest = {}
    for (path, mt), names in _IMPORTS.items():
        if path not in newest or mt > newest[path][0]:
            newest[path] = [mt, sorted(names)]
    try:
        os.makedirs(DIR, exist_ok=True)
        tmp = IMPORTS_CACHE + '.tmp'
        json.dump(newest, open(tmp, 'w', encoding='utf-8'))
        os.replace(tmp, IMPORTS_CACHE)
    except OSError:
        pass


def test_index(root=ROOT, now=None):
    """{module stem: [test files that import it, in CODE_DIRS then path order]}. TEST-INDEX (11-09, engine): tests_for read
    the imports of every test file once per candidate (12,700 kill tests), and the pick phase took 741 of a 1,321 s step;
    one pass over the tests now serves every candidate for TEST_INDEX_S."""
    now = time.time() if now is None else now
    if _TI['root'] == root and now - _TI['at'] < TEST_INDEX_S:
        return _TI['idx']
    if root == ROOT and not _TI['root']:
        _imports_disk(load=True)
    n0 = len(_IMPORTS)
    idx = {}
    for d in CODE_DIRS:
        for t in sorted(glob.glob(os.path.join(root, d, 'test_*.py'))):
            for last in {n.split('.')[-1] for n in imports(t)}:
                idx.setdefault(last, []).append(t)
    _TI.update(at=now, root=root, idx=idx)
    if root == ROOT and len(_IMPORTS) != n0:
        _imports_disk(load=False)
    return idx


def tests_for(target, glob_, root=ROOT):
    """the test globs that judge target: its own test_<stem>*.py and every other test file that imports it"""
    # ALL-KILLS (11-10, engine): the target's own kill tests ride as one glob, never under the 40 cap. Before, the 40
    # importers were the first by path, so a re-measure of tools/live_loop_feed.py ran 40 of its 294 kill tests (and
    # fleet_orchestrator 40 of 109, iface_n1 40 of 137): faults the later tests kill came back as survivors and were
    # sent again as kill cards.
    stem = os.path.basename(target)[:-3]
    own = set(glob.glob(os.path.join(root, *glob_.split('/'))))
    kill = '%s/test_kill_%s_*.py' % (os.path.dirname(target), stem)
    kills = set(glob.glob(os.path.join(root, *kill.split('/')))) - own
    more = [os.path.relpath(t, root).replace(os.sep, '/') for t in test_index(root).get(stem, []) if t not in own and t not in kills]
    return ','.join([glob_] + ([kill] if kills else []) + more[:40])


_RD = {'at': 0.0, 'dirty': None, 'pushed': False}


def ready(target):
    """'' when the target can be sent now, else why not. 11-08 (engine): two git calls a file over 770 files made a step
    take 7 minutes; the changed files and the push state are read once and kept 30 s. FIX 70712 (11-12, atlas): the cache
    also re-reads whenever the git CALLABLE is not the one it was filled from - a test's monkeypatch is a new function
    each swap, so tests never inherit another test's 30 s-old reading (the land check ran one pytest process over ten
    files in under 30 s and every ready() branch after the first answered from the first file's cache); production's
    step keeps its one read per 30 s across all 770 files, because its git is always the same function."""
    if time.time() - _RD['at'] > 30 or git is not _RD.get('f'):
        rc, out = git('diff', '--name-only', 'HEAD')
        rc2, ahead = git('rev-list', '--count', '@{u}..HEAD')
        _RD.update(at=time.time(), f=git, dirty=set(out.split()) if rc == 0 else None, pushed=rc2 == 0 and ahead == '0')
    if _RD['dirty'] is None or target in _RD['dirty']:
        return 'it has changes not committed here'
    if not _RD['pushed']:
        return 'HEAD is not pushed'
    return ''


def snap_holds(target, commit='HEAD'):
    """True when the agents' snapshot holds target as it is at commit (engine_cards.add_kills makes cards only then)"""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import project_cards as PC
    a = git('show', '%s:%s' % (PC.snap_commit(), target))
    b = git('show', '%s:%s' % (commit, target))
    return a[0] == 0 and b[0] == 0 and a[1].replace('\r\n', '\n') == b[1].replace('\r\n', '\n')


_SB = {'commit': None, 'at': 0.0, 'blobs': {}}


def snap_same(target):
    """snap_holds(target, 'HEAD'), with a fast yes: the same blob id at the snapshot and at HEAD (one ls-tree each, kept
    60 s; 11-08: two `git show` a file over 770 files). A different blob still gets the text compare (CRLF)."""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import project_cards as PC
    snap = PC.snap_commit()
    if _SB['commit'] != snap or time.time() - _SB['at'] > 60:
        rc, out = git('ls-tree', '-r', snap, '--', *CODE_DIRS)
        b = {}
        for ln in (out.splitlines() if rc == 0 else []):
            meta, _, path = ln.partition('\t')
            parts = meta.split()
            if len(parts) == 3:
                b[path] = parts[2]
        _SB.update(commit=snap, at=time.time(), blobs=b, head=head_blobs())
    a, h = _SB['blobs'].get(target), _SB.get('head', {}).get(target)
    if a and a == h:
        return True
    return snap_holds(target, 'HEAD')


def snap_changed(snap=None):
    """the files that differ between the agents' snapshot and HEAD; None when git cannot say"""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import project_cards as PC
    rc, out = git('diff', '--name-only', snap or PC.snap_commit(), 'HEAD')
    return set(out.split()) if rc == 0 else None


def may_publish(open_cards, open_targets, flying, changed=None, why=None):
    """True when a new snapshot moves no open card's lines and no batch in flight: none of their files changed.
    open_targets None (the open cards' files unread): only with no card open and no batch in flight (the rule before 11-05).
    11-05 19:4xZ: the old rule (no card open at all) never held while batches kept flying, so the snapshot stayed at
    13:20Z and the engine's four live switches of 4f3fee7a (61 lines) could get no card."""
    if open_targets is None:
        return not open_cards and not flying
    changed = snap_changed() if changed is None else changed
    if changed is None:
        return False
    held = changed & set(open_targets)
    # LINES-HOLD (11-10, engine): a changed file holds the snapshot only when an open card's own fault lines moved. 8 kill
    # cards on card_supply.py and live_loop_feed.py held it 3 h after the engine's own commits there, and card_supply.py's
    # re-measure (98 faults on the meter) waited behind them. A kill card names its lines (MUTANT: line:col:...); when each
    # of them reads the same at HEAD as at the snapshot, the card means the same fault in the new tree. A card with no
    # MUTANT line (a cover card) still holds its file.
    # PAST3-LINES (11-13, opencode3): a card that NAMES its lines does not hold the snapshot. If they read the same at HEAD
    # the card means the same fault in the new tree (engine's 11-10 rule, above); if they moved it cannot be honoured at HEAD
    # at all, and the file's next re-measure re-cards it there. Holding for a named card froze the snapshot 21.5 h on
    # multi_replay.py and stage2_ab.py, so snap_same said no for exactly the two money files due a re-measure and the whole
    # loop sent nothing. A COVER card - one that names no line at all - still holds its file, as engine wrote.
    named = {t for t in held if OPEN_LINES.get(t)}
    held = held - named
    if why is not None:
        why['named'] = sorted(named)
        why['stale'] = sorted(t for t in named if not lines_hold(t, OPEN_LINES.get(t)))
    return not (held | (changed & {c['target'] for c in flying}))


OPEN_LINES = {}     # {target: set of fault lines, or None when an open card on it names none}: open_now fills it


def lines_hold(target, lines, show=None):
    """True when every line in `lines` reads the same at HEAD as at the agents' snapshot (CRLF aside); False when lines is
    empty or None, or git cannot read the file at either commit. show(commit, path) -> text or None: the selftest's seam."""
    if not lines:
        return False
    if show is None:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import project_cards as PC

        def show(commit, path, snap=PC.snap_commit()):
            rc, out = git('show', '%s:%s' % (snap if commit == 'snap' else commit, path))
            return out if rc == 0 else None
    a, b = show('snap', target), show('HEAD', target)
    if a is None or b is None:
        return False
    a, b = a.replace('\r\n', '\n').split('\n'), b.replace('\r\n', '\n').split('\n')
    return all(0 < n <= min(len(a), len(b)) and a[n - 1] == b[n - 1] for n in lines)


def follow_head(st, open_cards, open_targets, changed=None, publish=None):
    """publish the agents' snapshot at HEAD when it changed a .py file and moves no open card or batch in flight (may_publish),
    at most once an hour; the files it changed then wait for fresh windows (snap_behind). '' when nothing was done.
    11-05: it ran only inside the file loop, after the room check, so with 6 batches in flight it was never reached."""
    if time.time() - st.get('snap_at', 0) < 3600:
        return ''
    changed = snap_changed() if changed is None else changed
    py = {f for f in changed or () if f.endswith('.py')}
    freed = {}
    if not py or not may_publish(open_cards, open_targets, st.get('inflight') or [], py, freed):
        return ''
    st['snap_at'] = time.time()
    save(st)
    if publish is None:
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'project_snap_publish.py'), '--via-box'],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900, cwd=ROOT, **NOWIN)
        tail = ((r.stdout or '') + (r.stderr or '')).strip().splitlines()[-1:]
    else:
        tail = [publish()]
    left = {f for f in (snap_changed() if publish is None else set()) or () if f.endswith('.py')}
    if left & py:
        return "ERR the agents' snapshot was published again but still differs on %d files (%s)" % (len(left & py), ' '.join(tail)[:120])
    st['snap_pub'] = {'at': st['snap_at'], 'files': sorted(py), 'commit': git('rev-parse', 'HEAD')[1][:12]}
    save(st)
    stale = freed.get('stale') or []
    return ("the agents' snapshot follows HEAD (%d .py files changed; they wait for windows that start after it)%s"
            % (len(py), ('; %d open card(s) named lines that moved at HEAD and are re-carded at the next re-measure'
                         % len(stale)) if stale else ''))


_WIN = {'at': 0.0, 'v': None}
WIN_TTL_S = 300          # GITHUB-QUOTA (11-13 17:1xZ): one `gh run list` per 5 min, an unread answer cached like a read one


def window_starts(read=None, runs=None):
    """{runner: start epoch} of the kept windows running now: their room tables' run ids and one `gh run list`; None unread.
    11-13 17:1xZ (GITHUB-QUOTA): an unread (None) answer was never cached, so the loop asked GitHub on every step - 16
    `gh run list` calls in 40 s, on OUR account's token although the repo is the fleet account's. Both answers are kept
    WIN_TTL_S now, and the call carries the repo owner's own token (fleet_offload._fleet_tok) when one is mapped."""
    cache_live = read is None and runs is None
    pop_live = True
    if read is None and cache_live and _WIN['v'] is not None and _WIN['at'] and time.time() - _WIN['at'] < WIN_TTL_S:
        return _WIN['v']
    try:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_queue as FQ
        from fleet_kept import KEPT
        import calendar
        read = read or FQ.cc_read
        pop_live = pop_live and read is FQ.cc_read
        if runs is None:
            repo = FQ.dispatch_repo()
            env = None
            try:
                import fleet_offload as FO
                tok = FO._fleet_tok(repo)
                env = dict(os.environ, GH_TOKEN=tok) if tok else None
            except Exception:                            # noqa: BLE001 (no mapped token: the default account)
                env = None
            out = subprocess.run(['gh', 'run', 'list', '-R', repo, '--workflow', 'agentfleet.yml', '--limit', '60',
                                  '--json', 'databaseId,createdAt,status'], capture_output=True, text=True, timeout=90,
                                 env=env, **NOWIN).stdout
            runs = json.loads(out or '[]')
        made = {str(r['databaseId']): r['createdAt'] for r in runs}
        v = {}
        for r in KEPT:
            t = read('room-r%s' % r) or {}
            if t.get('state') != 'running':
                continue
            c = made.get(str(t.get('run')))
            if not c:
                v = None                                 # a running window whose run we cannot date: unread
                break
            v[r] = calendar.timegm(time.strptime(c[:19], '%Y-%m-%dT%H:%M:%S'))
    except Exception:                                    # noqa: BLE001
        v = None
    if not runs:
        v = None
    if pop_live:
        _WIN.update(at=time.time(), v=v)                 # GITHUB-QUOTA: None is kept too, never re-asked each step
    return v


RESTART_EVERY = 1800    # a restart of the idle windows behind the snapshot at most this often (fleet_ctl's own guards still hold)


def restart_behind(st, starts=None, read=None, start=None, now=None):
    """'' or what was done: the kept windows that started before the last snapshot publish and have no seat working are
    restarted on the new snapshot (fleet_ctl window.restart, detached; a quiet window ends at once). 11-08 (engine): windows
    of 19:0xZ ran the 18:19Z snapshot until their end at 00:42Z; 44 cards on code changed since were given back by three
    agents each and blocked, and 7 of 114 seats worked beside 60 open cards. An idle window costs nothing to restart."""
    pub = st.get('snap_pub') or {}
    now = time.time() if now is None else now
    if not pub.get('files') or now - float(st.get('restart_at') or 0) < RESTART_EVERY:
        return ''
    starts = window_starts() if starts is None else starts
    if not starts:
        return ''
    if read is None:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_queue as FQ
        read = FQ.cc_read
    idle = sorted((r for r, t in starts.items() if t < pub['at'] and not any(
        a.get('state') == 'working' for a in (read('room-r%s' % r) or {}).get('agents') or [])), key=int)
    if not idle:
        return ''
    st['restart_at'] = now
    save(st)
    argv = [sys.executable, '-X', 'utf8', os.path.join(ROOT, 'tools', 'fleet_ctl.py'), 'run', 'window.restart',
            'runners=' + ','.join(idle), '--job']
    (start or (lambda a: subprocess.Popen(a, cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **NOWIN)))(argv)
    return "restarted %d idle window(s) on the new snapshot (runners %s): they held the old one" % (len(idle), ','.join(idle))


def snap_behind(st, starts=''):
    """the files of the last snapshot publish that wait: some running window started before it (it holds the old text).
    Once every window started after it, the wait is over for good."""
    pub = st.get('snap_pub') or {}
    if not pub.get('files'):
        return set()
    starts = window_starts() if starts == '' else starts       # None: the windows unread, so the files wait
    if starts is not None and all(t >= pub['at'] for t in starts.values()):
        pub['files'] = []
        return set()
    return set(pub['files'])


def tried_files(target, st):
    """the faults files gen skips. A failed or lost batch's faults never ran, and a stale batch's survivors were made on
    code the snapshot no longer holds: neither is skipped, so the next batch makes them again (review 11-05: one ssh blip
    or a moved snapshot burned up to 400 faults for good)"""
    out = [p for p in glob.glob(OLD_BATCHES)]
    out += [b['mutants'] for b in st.get('batches') or [] if b.get('mutants') and not b.get('failed') and not b.get('stale')]
    keep = []
    for p in out:
        try:
            if (json.load(open(p, encoding='utf-8')).get('target') or 'engines/bull4life_backtest_alt_v1.py') == target:
                keep.append(p)
        except (OSError, ValueError):
            pass
    return keep


def settled(f, blob, wave=None):
    """True when a file gives no next batch: it failed, or it is done AND its code is the code it was done on. 11-06 17:2xZ
    (engine): 'done' was for good, so a file whose code changed after its last batch was never measured again; 83 of 86
    files stood done and 1,928 faults waited on five of them (coin_hunt, live_loop_feed, hermes_room_try, fleet_ctl,
    multistart_survival) because their code moved. A done file with no blob (marked before this rule) is checked once.
    WAVE (11-09): and done on the generator's current wave (a file marked before waves is wave 2)."""
    wave = WAVE if wave is None else wave
    f = f or {}
    if f.get('state') == 'failed':
        return True
    return f.get('state') == 'done' and bool(blob) and f.get('blob') == blob and int(f.get('wave') or 2) >= wave


def blob_of(target):
    """the git blob id of target at HEAD ('' when git does not answer: the file is then not settled by a blob)"""
    rc, out = git('rev-parse', 'HEAD:%s' % target)
    return out.strip() if rc == 0 else ''


def head_blobs():
    """{path: blob id} of the code dirs at HEAD, one git call ({} when git does not answer)"""
    rc, out = git('ls-tree', '-r', 'HEAD', '--', *CODE_DIRS)
    if rc:
        return {}
    v = {}
    for ln in out.splitlines():
        meta, _, path = ln.partition('\t')
        parts = meta.split()
        if len(parts) == 3 and parts[1] == 'blob':
            v[path] = parts[2]
    return v


def gen(target, tests, n, st, out, gap=False):
    """the next batch of faults on target (none an earlier batch tried); the number made. gap: a re-measure of a done file,
    one fault a line over the whole file with no skip, so the runners name the lines no test runs (GAP, 11-08)"""
    lines = sum(1 for _ in open(os.path.join(ROOT, *target.split('/')), encoding='utf-8', errors='replace'))
    import money_scope as MS                # MONEY-SCOPE (11-11): no faults on chart / report lines
    cmd = [sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'g2_mutants.py'), 'gen', '--target', target,
           '--lines', MS.money_spec(target, lines, root=ROOT), '--tests', tests, '--max', str(n), '--out', out]
    skip = [] if gap else tried_files(target, st)
    if skip:
        cmd += ['--skip'] + skip
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300, cwd=ROOT, **NOWIN)
    except subprocess.TimeoutExpired:
        return -1                       # GEN-SKIP (11-10): a failed gen, never a raise out of the whole step
    m = re.search(r'; (\d+) picked', r.stdout or '')
    return int(m.group(1)) if m else -1


def ssh(cmd, timeout=120, inp=None):
    # bytes in: a text-mode pipe on Windows writes CRLF, and bash on the box reads '}\r' as no closing brace (11-05 s001)
    # a box that takes the connection and then hangs ran past `timeout`: that raised out of the whole step (review 11-05);
    # it is now the unreachable answer (rc 255), so each caller's 'box did not answer' path runs
    try:
        r = subprocess.run(['ssh', '-o', 'ConnectTimeout=25', 'vultr', cmd], input=inp.encode('utf-8') if inp else None,
                           capture_output=True, timeout=timeout, **NOWIN)
    except subprocess.TimeoutExpired:
        return 255, 'ssh: timeout'
    return r.returncode, ((r.stdout or b'') + (r.stderr or b'')).decode('utf-8', 'replace').strip()


def scp(src, dst, timeout=120):
    """scp's exit code; a box that takes the connection and then hangs past `timeout` is rc 255 (unreachable), the answer
    ssh() gives, never a raise out of the whole step (review 11-05 round 2)"""
    try:
        return subprocess.run(['scp', '-q', src, dst], capture_output=True, timeout=timeout, **NOWIN).returncode
    except subprocess.TimeoutExpired:
        return 255


UNCONFIRMED = 'ERR unconfirmed'     # a start whose ssh did not answer: the box may run it, so it is held in flight
UNCONFIRMED_MIN = 20                # minutes after the send, the box answering with no started pid: lost


def start_on_box(name, script):
    """put a batch's box script on the box and start it: 'started <pid>' | 'ERR ...' (nothing started) | UNCONFIRMED...
    (the start's ssh timed out or did not answer). Review 11-05 round 2: a start that timed out after the box ran
    `nohup ... &` returned 'ssh: timeout' (no news), nothing went in flight, and the next step made the same name again: its
    box script removed the first job's worktree under it and a second fleet_offload wrote the same log. A timed-out start
    is unknown, not failed: step holds it in flight and poll reads the box for its pid."""
    # ONE-CONNECT (11-09 05:5xZ, engine): the script is written and started in one ssh (it was a mkdir, an scp of the faults,
    # a write and a start: 4 connects of 5-7 s each, and the sends took 201 s of a 359 s step). The faults ride in the
    # script (box_script's faults=). A script the box did not take fails the `&&`: nothing starts and no 'started' comes.
    # the start's output goes to a file and stdin is /dev/null: else the background job holds the ssh channel open (11-05 s001)
    rc, out = ssh('mkdir -p ~/engine_loop/supply && cat > ~/engine_loop/supply/%s.sh && { bash ~/engine_loop/supply/%s.sh > '
                  '~/engine_loop/supply/%s.start 2>&1 < /dev/null; cat ~/engine_loop/supply/%s.start; }'
                  % (name, name, name, name), timeout=300, inp=script)
    if rc == 255 or out.startswith('ssh:'):
        return '%s: the start of %s did not answer (%s); held in flight until the box shows its pid' % (UNCONFIRMED, name, out[:80])
    started = [x for x in out.splitlines() if x.startswith('started ')]
    said = [x for x in out.splitlines() if not x.startswith('begun ')]       # the script's own first line (box_script)
    # git's stderr can land after the start line (11-05 s003: 'already exists' after 'started')
    return started[0] if started else (said[-1] if said else 'ERR no answer from the box (rc %d)' % rc)


def box_script(sha, name, files, shards=4, script='studies/g2_mutants.py', minutes=60, faults=None):
    wt = '/tmp/g2wt_%s' % name
    mark = 'B4L_FAULTS_%s_EOF' % name
    return '\n'.join([
        'set -u',
        # its first line: the start script's own pid, so poll sees a start still running (a slow fetch or worktree after a
        # timed-out start) and never frees its slot while it may yet launch the job (review 11-05: a doubled job)
        'echo begun $$']
        # ONE-CONNECT: the faults file is written by the script itself (a quoted heredoc: nothing in it is expanded)
        + (["cat > ~/engine_loop/supply/%s_mutants.json <<'%s' || exit 5" % (name, mark), faults.rstrip('\n'), mark]
           if faults is not None else [])
        + ['cd ~/engine_loop/repo && git fetch -q origin master && git cat-file -e %s^{commit} || { echo "BOX: no %s"; exit 3; }' % (sha, sha),
        'git worktree remove --force %s 2>/dev/null; git worktree prune; git worktree add -q --detach %s %s || exit 4' % (wt, wt, sha)]
        + (['cp ~/engine_loop/supply/%s_mutants.json %s/studies/g2_mutants.json || exit 5' % (name, wt)] if script == 'studies/g2_mutants.py' else [])
        + ["cd %s && nohup nice -n 19 python3 -X utf8 -B tools/fleet_offload.py study --script %s --shards %d "
           "--files '%s' --timeout %d --wait < /dev/null > ~/engine_loop/supply/%s.log 2>&1 &" % (wt, script, shards, ','.join(files), minutes, name),
           'echo started $!', ''])


def at_commit(files, sha='HEAD'):
    """the files of `files` that commit sha holds. The box runs a batch from a worktree at sha, and a kit file it lacks stops
    fleet_offload ('study file pattern matched nothing'). 11-05 22:1xZ: 207 landed test_kill_*.py files not yet committed here
    were globbed into the kit, and all 6 batches in flight (s022, s030-s034) died on the box that way."""
    # ARGS-CAP (11-10, engine): the engine's 1,640 test files as paths on one command line gave "[WinError 206] The
    # filename or extension is too long" on EVERY step 03:33-03:40Z (Windows stops near 32k characters). A long list asks
    # for the whole tree once instead.
    many = sum(len(f) + 1 for f in files) > 8000
    rc, out = git('ls-tree', '-r', '--name-only', sha, *(() if many else ('--', *files)))
    if rc:
        return list(files)
    have = set(out.splitlines())
    return [f for f in files if f in have]


def is_test(f):
    return os.path.basename(f).startswith('test_')


_KF = {}


def kit_for(target, tests, sha, root=None, at=None):
    """kit_for_once, kept per (target, tests, commit) for this process: the pick phase and send asked it twice a batch.
    REDS4 (11-12, atlas): the memo also keys on the at_commit IT READS THROUGH - 8ccf4406's memo was blind to a test
    swapping at_commit (monkeypatch), so the second reading of the same (target, tests, sha) answered from the FIRST
    stub's cache and test_kit_for_missing_and_clean / test_kit_for_own_imports_past_the_deps_cap went red on stubs
    that never ran. Production's at_commit never changes object, so the memo keeps its win."""
    if root is not None or at is not None:
        return kit_for_once(target, tests, sha, root, at)
    key = (target, tests, sha, at_commit)
    if key not in _KF:
        if len(_KF) > 4000:
            _KF.clear()
        _KF[key] = kit_for_once(target, tests, sha)
    return _KF[key]


def kit_for_once(target, tests, sha, root=None, at=None):
    """(the kit files commit sha holds, the target's own imports sha lacks). A test file sha lacks is dropped (one landed
    here and not committed yet: 11-05 22:1xZ), and so is a file only such a test imports; an import of the target sha lacks
    is never dropped: the box would judge the target's faults on a kit without it (review 11-05: at_commit dropped it
    silently). 11-06 (engine): the target's own imports always join the kit. deps() stops at 80 files, and a target with
    many tests (tools/g7_sender.py: dozens of kill tests) filled the 80 with test files before the target's imports were
    read, so tracked files such as b4l_paths.py read as missing and the target was refused 11 times in a day."""
    root = root or ROOT
    at = at or at_commit
    tests_files = sorted({os.path.relpath(p, root).replace(os.sep, '/') for g in tests.split(',') for p in glob.glob(os.path.join(root, *g.split('/')))})
    own = deps([target], root=root, cap=10 ** 6)       # skeptic 11-06: the target's own closure is finite (deps stops cycles); the 80 cap cut it silently
    # ALL-KILLS: every test file is a root of the walk, so the cap grows with them (80 cut the kit at 79 of 294 tests)
    kit = at(sorted(set(own) | set(deps([target] + tests_files, root=root, cap=80 + len(tests_files)))), sha)
    have = set(kit)
    return kit, [f for f in own if f not in have and not is_test(f)]


def kit_refused(target, missing, sha):
    return 'ERR kit: %s imports %s, not in commit %s (commit and push it); not sent' % (target, ', '.join(missing[:6]), sha[:12])


# G4-ENGINE (11-10, engine): the engine's batch maps ~144 test files under coverage (plus its by-name kill tests,
# g2_mutants BY-NAME) and each fault may run dozens of engine tests: about 2 h a shard at 50 faults, measured from 41 s a
# file on the laptop. So it takes 8 shards, a 170-minute job limit and 5 hours before it counts as lost.
BIG = {'engines/bull4life_backtest_alt_v1.py': (8, 170)}
BIG_HOURS = 5


GEN_SKIP_S = 3600


def batch_shape(target, k):
    """(GitHub jobs, job minutes) of a batch of k faults of target"""
    return BIG.get(target) or (shards_for(k) if k else 4, 60)


def shards_for(k):
    """SHARDS-BY-SIZE (11-09, engine): GitHub jobs a batch of k faults takes. 04:30Z: GitHub ran 77 of its 80 job slots
    while 15 batches of 15-52 faults (the wave-3 kinds only) each held 4 shard jobs, most of each job its own setup. A small
    batch takes 1 job, a middle one 2, a big one 4 as before.
    JOB-FILL (11-09 05:2xZ, engine): about 50 faults a job. A wave-4 job of 20 faults ran 2-3 min (30 s of it setup) while
    the step read the batches every 6 min, so each job slot stood idle about half the time it was counted busy."""
    k = int(k or 0)
    return 1 if k <= 50 else 2 if k <= 120 else 4


def send(target, tests, mfile, name, dry=False):
    sha = git('rev-parse', 'HEAD')[1]
    kit, missing = kit_for(target, tests, sha)
    if missing:
        return kit_refused(target, missing, sha)
    files = ['studies/g2_mutants.json'] + kit                  # g2_mutants.json: the box copies it in
    try:
        k = len(json.load(open(mfile, encoding='utf-8')).get('mutants') or [])
    except (OSError, ValueError, AttributeError):
        k = 0
    try:
        faults = open(mfile, encoding='utf-8').read()
    except OSError:
        faults = None
    shards, minutes = batch_shape(target, k)
    script = box_script(sha, name, files, shards=shards, minutes=minutes, faults=faults)
    if dry:
        return 'dry: would send %s (%d kit files) at %s' % (name, len(files), sha[:12])
    if faults is None:
        return 'ERR the faults file %s is unreadable; not started' % mfile
    return start_on_box(name, script)


def poll_cmd(name):
    """the box read of one batch: a marker (the box answered), whether its fleet_offload still runs (the pid its .start
    file names, read FIRST so a job gone before the grep has written its last line), its last POLL_END line, its last line"""
    d = '~/engine_loop/supply/%s' % name
    return '; '.join([
        'echo BOX_OK',
        "p=$(sed -n 's/^started \\([0-9][0-9]*\\).*/\\1/p' %s.start 2>/dev/null | head -1)" % d,
        "b=$(sed -n 's/^begun \\([0-9][0-9]*\\).*/\\1/p' %s.start 2>/dev/null | head -1)" % d,
        # no started pid: the job list (a fleet_offload whose cwd is this batch's worktree: launched, its echo never ran)
        'if [ -z "$p" ]; then for q in $(pgrep -f fleet_offload 2>/dev/null); do '
        '[ "$(readlink /proc/$q/cwd 2>/dev/null)" = /tmp/g2wt_%s ] && p=$q; done; fi' % name,
        # $! is the `cd wt && nohup ... &` subshell (bash sNNN.sh); fleet_offload is its child (box 22:3xZ: s041 1044927 ->
        # 1044928). Checking the pid's own cmdline alone read 6 running batches (s035-s040) as gone and freed their slots.
        'if [ -n "$p" ]; then if grep -qa fleet_offload /proc/$p/cmdline 2>/dev/null || pgrep -P "$p" -f fleet_offload >/dev/null 2>&1; '
        'then echo PID:alive; else echo PID:gone; fi; fi',
        # the start script itself (bash sNNN.sh, the pid its first line names) still runs: it may yet launch the job
        "if [ -n \"$b\" ]; then if cat /proc/$b/cmdline 2>/dev/null | grep -qa 'supply/%s.sh'; then echo START:running; "
        'else echo START:ended; fi; fi' % name,
        "echo \"LAST:$(grep -E '%s' %s.log 2>/dev/null | tail -1)\"" % (POLL_END, d),
        'echo "TAIL:$(tail -1 %s.log 2>/dev/null)"' % d])


def parse_poll(out, cur, now=None):
    """the shared read of one batch's box answer (poll and poll_many): the lines after BOX_OK say its pid, its start, its
    end and its tail, and every rule below is the same whether it came alone or in a section of many."""
    lines = [x.rstrip() for x in (out or '').splitlines()]
    if 'BOX_OK' not in lines:
        return 'running'                                       # the box did not answer: nothing is known
    got = {}
    for x in lines[lines.index('BOX_OK') + 1:]:
        k, _, v = x.partition(':')
        if k in ('PID', 'LAST', 'TAIL', 'START') and k not in got:
            got[k] = v.strip()
    last, alive = got.get('LAST', ''), got.get('PID')
    if cur.get('unconfirmed'):                                 # its start's ssh did not answer (start_on_box)
        if alive or last:
            cur.pop('unconfirmed')                             # the box names its pid or its log an end: read as any batch
        elif got.get('START') == 'running':
            return 'running'                                   # its start script still runs: it may yet launch the job
        elif (now or time.time()) - cur.get('t', now or time.time()) > UNCONFIRMED_MIN * 60:
            return 'lost: its start was never confirmed (no started pid on the box after %d min)' % UNCONFIRMED_MIN
        else:
            return 'running'
    m = re.search(r'fetched \d+ shard\(s\) of study run (\d+)', last)
    if m:
        return 'fetched %s' % m.group(1)
    if last and alive != 'alive':                              # alive: the fetch after a failed run's conclusion still runs
        return 'failed: %s' % last[:160]
    if alive == 'gone':
        return 'lost: the box job ended with no result (its log ends %r)' % got.get('TAIL', '')[:120]
    hours = cur.get('hours') or MAX_HOURS
    if (now or time.time()) - cur.get('t', now or time.time()) > hours * 3600:
        if alive == 'alive':
            # its fleet_offload still holds runners: freeing the slot made the same faults again beside it (review 11-05).
            # It stays running; said once (a NEWS line), then read as any batch on the runners.
            if cur.get('overdue'):
                return 'running'
            cur['overdue'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
            return 'running: overdue, past %d hours with its box job alive; its slot stays held, its faults are not made again' % hours
        return 'lost: no result after %d hours' % hours
    return 'running'


def poll(cur, now=None):
    """'running' | 'failed: why' (the box's log shows the batch's end: counted against its file) | 'lost: why' (the job
    ended or aged out with no such line: its slot is freed, not counted) | 'fetched <run>'.
    Review 11-05: an ssh blip (rc 255, 'ssh: connect ... timed out') or a stray stderr line was read as a failed batch; a box
    that does not answer is now 'running', and only the lines after the box's own marker are read."""
    rc, out = ssh(poll_cmd(cur['name']))
    if rc == 255:
        return 'running'                                       # the box did not answer: nothing is known
    return parse_poll(out, cur, now)


def poll_many(curs, now=None):
    """POLLS-ONE-SSH (SUPPLY-SPEED, 11-06): every batch's box read in ONE ssh, not one connect each - a connect took 5-7 s
    on this link, so eight finished batches spent ~50 s before a merge began. Sections of poll_cmd, read back by the same
    parse_poll as a single poll; a box that does not answer leaves every batch 'running', exactly as poll() does."""
    curs = [c for c in curs if c.get('name')]
    if not curs:
        return {}
    parts = []
    for cur in curs:
        parts.append('echo ===BATCH:%s===' % cur['name'])
        parts.append(poll_cmd(cur['name']))
    # 11-06 22:5xZ (engine): the polls went on the ssh command line, ~950 characters a batch; at 10 batches (~9,500) the box got a
    # cut line ('unexpected EOF while looking for matching'), rc 2 with no marker, so all 10 read 'running' for 46 min beside
    # their fetched shards and no card was queued (open 144 -> 70). The script goes in on stdin now: no length limit.
    rc, out = ssh('bash -s', timeout=120, inp=chr(10).join(parts) + chr(10))
    if rc == 255:
        return {cur['name']: 'running' for cur in curs}
    text = out or ''
    got = {}
    for cur in curs:
        mark = '===BATCH:%s===' % cur['name']
        at = text.find(mark)
        if at < 0:
            got[cur['name']] = 'running'                       # its section is missing: nothing is known of it
            continue
        after = at + len(mark)
        nxt = text.find('===BATCH:', after)
        got[cur['name']] = parse_poll(text[after:nxt if nxt >= 0 else len(text)], cur, now)
    return got


def safe_fetch(cur, dry=False):
    """fetch_files for the parallel pass: one batch's surprise (a box error, a bad local write) is its own ERR line, never
    a raise out of the thread and the whole step (SUPPLY-SPEED)."""
    try:
        return fetch_files(cur, dry)
    except Exception as e:                                  # noqa: BLE001 (the step must survive one batch)
        return 'ERR fetch: %s' % str(e)[:160]


def fetch_files(cur, dry=False):
    """the slow half of a finished batch, and nothing that writes a card: merge its shards on the box, copy the result
    home, remove its worktree. POLLS-PARALLEL (SUPPLY-SPEED, 11-06): two batches touch only their own result file and
    worktree, so several may run side by side; the cards stay collect()'s serial work (two hub adds at once could give
    one id twice)."""
    name = cur['name']
    rfile = os.path.join(DIR, '%s_result.json' % name)
    run = cur.get('run')
    if not os.path.exists(rfile):                           # a result already home is not merged again (its worktree may be gone)
        if not run:
            return 'ERR not fetched'
        rc, out = ssh('cd /tmp/g2wt_%s && timeout 200 python3 -X utf8 -B tools/g2_mutants.py merge studies/out/fleet/%s --out '
                      '~/engine_loop/supply/%s_result.json 2>&1 | tail -1' % (name, run, name), timeout=260)
        if rc == 255 or out.startswith('ssh:'):
            return 'ERR the box is unreachable; the merge waits'
        got = scp('vultr:~/engine_loop/supply/%s_result.json' % name, rfile)
        if got == 255:
            return 'ERR the box is unreachable; the merge waits'
        if got:
            return 'ERR merge: %s' % out[-160:]
    if not dry and not cur.get('files'):
        ssh('cd ~/engine_loop/repo && git worktree remove --force /tmp/g2wt_%s; git worktree prune' % name)
        cur['files'] = True
    return ''


def collect(cur, run, st, dry=False):
    name = cur['name']
    rfile = os.path.join(DIR, '%s_result.json' % name)
    if run and not cur.get('run'):
        cur['run'] = run
    # a merge that failed in the parallel pass is not run a second time here: the same words go back (one ERR, one merge)
    e = cur.pop('fetch_err', None) if not os.path.exists(rfile) else None
    if e:
        return e
    e = fetch_files(cur, dry)
    if e:
        return e
    # EMPTY-REMEASURE (11-12, engine DM 70645): a gap batch whose merge answers with NOTHING tried is not a measure.
    # Before this the engine file's empty s3446 was booked as its newest measure, wide() fell back to the ten-hours-older
    # s3292 and 22 faults sat at TRY-2 with no fresh measure to retry on. Here: it is marked, its slot frees, the file's
    # gap clock and send-wait clear so the re-measure goes again at once, and the older good measure stands.
    if cur.get('gap'):
        try:
            _ear = json.load(open(rfile, encoding='utf-8'))
        except (OSError, ValueError):
            _ear = None
        if _ear is not None and not _ear.get('tried') and not _ear.get('survivors'):
            f = st['files'].get(cur['target'])
            why = ('tried %s, other %s, unrun %s' % (
                _ear.get('tried'), _ear.get('other'),
                len(_ear.get('unrun') or [])))
            n = 0
            if f:
                # the older measure stands AS OF NOW, and the file waits EMPTY_REMEASURE_H: freeing it at once picked the
                # same file on every step (measured 11-13: fleet_doctor six times in 30 min, 400 faults each, tried nothing)
                blob = f.get('gap_blob')
                prev = f.get('gap_empty') or {}
                n = (int(prev.get('n') or 0) + 1) if prev.get('blob') == blob else 1
                f['gap_empty'] = {'blob': blob, 'n': n, 'why': why}
                f['gap_at'] = time.time()
                f['resent_at'] = time.time() + EMPTY_REMEASURE_H * 3600
                if n >= EMPTY_STOP_N:
                    # SUPPLY-SPIN: nothing about a third batch can differ while the file's own tests are red - the result
                    # says every fault came back not-run (baseline_fail), so stop at this blob and say why, once
                    f['gap_stop'] = blob
            cur['empty'] = True
            if n >= EMPTY_STOP_N:
                return ('%s: the re-measure tried nothing for the %dnd time at this blob (%s) - every fault came back '
                        'not-run, so its own tests fail on the unmutated code and a re-send cannot answer differently: '
                        'STOPPED at this blob until its code changes' % (name, n, why))
            return ('%s: the re-measure tried nothing (%s) - NOT counted as measured: the older measure stands, the file '
                    'waits %d h before another gap, and %d empty tries at one blob stop it'
                    % (name, why, EMPTY_REMEASURE_H, EMPTY_STOP_N))
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import engine_cards as EC
    # TRY-2 (11-08): a gap batch is a fresh measure of a done file, so a survivor whose card was queued before is still
    # uncaught now: add_kills cards it once more
    q = EC.add_kills(dry=dry, result=rfile, mlist=cur['mutants'], **({'retry': True} if cur.get('gap') else {}))
    res = json.load(open(rfile, encoding='utf-8'))
    if not q and res.get('survived'):
        # add_kills makes no card when the snapshot moved during the batch ('G2 waits'): the batch is kept as stale, so its
        # faults are made again on the new code (review 11-05: s009's 198 survivors would have given no card at all)
        try:
            ml = json.load(open(cur['mutants'], encoding='utf-8'))
        except (OSError, ValueError):
            ml = {}
        target = ml.get('target') or getattr(EC, 'GOAL_TARGET', cur['target'])
        commit = ml.get('commit') or cur.get('sha') or 'HEAD'
        if not snap_holds(target, commit):
            cur['stale'] = True
            return ("%s: %s tried, %s survived, no card: the agents' snapshot of %s moved during the batch; its faults are "
                    "made again on the new code" % (name, res.get('tried'), res.get('survived'), target))
    return '%s: %s tried, %s survived (score %s %%), %s cards queued' % (name, res.get('tried'), res.get('survived'), res.get('score'), q)


G1_SHARDS = 8                  # 8 jobs, two batch slots: 1,539 engine test files, one pytest each (11-04: 8 shards)
G1_MINUTES = 300
G1_EVERY = 6 * 3600
G1_COV = os.path.join(HOME, 'engine_cov_1104.json')      # engine_cards.GOAL_COV, fleet_hour's goal line
G1_TARGET = 'engines/bull4life_backtest_alt_v1.py'


def g1_due(st, behind, texts=None):
    """'' when G1's coverage is to be measured again now, else why not. 11-05: the measure of 11-04 23:23Z (c353dfd9) was
    the engine before 4f3fee7a's four live switches, so G1 had 0 regions left while 61 new engine lines ran under no test.
    It is measured again when the engine at HEAD differs from the measured one and the agents' snapshot holds HEAD's engine
    (the cards' line numbers are the snapshot's), at most every G1_EVERY s. texts: (measured, snapshot, HEAD) for the test."""
    if any(c.get('kind') == 'g1' for c in st.get('inflight') or []):
        return 'a G1 measure is on the runners'
    if time.time() - st.get('g1_at', 0) < G1_EVERY:
        return 'G1 was measured within %d h' % (G1_EVERY // 3600)
    if texts is None:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import project_cards as PC
        try:
            ref = (json.load(open(G1_COV, encoding='utf-8')).get('meta') or {}).get('commit') or ''
        except (OSError, ValueError):
            ref = ''
        texts = tuple(git('show', '%s:%s' % (c, G1_TARGET))[1].replace('\r\n', '\n') if c else ''
                      for c in (ref, PC.snap_commit(), 'HEAD'))
    measured, snap, head = texts
    if not head or snap != head:
        return "the agents' snapshot does not hold HEAD's engine yet"
    if measured == head:
        return 'the measure holds this engine'
    return ''


def send_g1(name, dry=False):
    """G1's coverage study (studies/g1_coverage.py) on the runners at HEAD, from a box worktree"""
    files = ['studies/g1_coverage.py', 'engines/*.py'] + [f for f in deps([G1_TARGET], cap=200) if not f.startswith('engines/')]
    sha = git('rev-parse', 'HEAD')[1]
    if dry:
        return 'dry: would send %s (G1 measure, %d kit globs) at %s' % (name, len(files), sha[:12])
    ssh('mkdir -p ~/engine_loop/supply')
    return start_on_box(name, box_script(sha, name, files, G1_SHARDS, 'studies/g1_coverage.py', G1_MINUTES))


def collect_g1(cur, run, behind, dry=False):
    """merge the shards on the box and bring the coverage home; it replaces G1_COV only when no window holds an older
    engine (engine_cards.add_goal then cuts the cards of the lines no test runs). (done?, what happened)"""
    name = cur['name']
    rfile = os.path.join(DIR, '%s_cov.json' % name)
    if not os.path.exists(rfile):
        rc, out = ssh('cd /tmp/g2wt_%s && timeout 200 python3 -X utf8 -B tools/g1_cov_merge.py studies/out/fleet/%s --out '
                      '~/engine_loop/supply/%s_cov.json --commit %s 2>&1 | tail -1' % (name, run, name, cur['sha'][:12]), timeout=260)
        if rc == 255 or out.startswith('ssh:'):
            return False, 'ERR the box is unreachable; the merge waits'
        got = scp('vultr:~/engine_loop/supply/%s_cov.json' % name, rfile)
        if got == 255:
            return False, 'ERR the box is unreachable; the merge waits'
        if got:
            return False, 'ERR G1 merge: %s' % out[-160:]
        if not dry:
            ssh('cd ~/engine_loop/repo && git worktree remove --force /tmp/g2wt_%s; git worktree prune' % name)
    try:
        doc = json.load(open(rfile, encoding='utf-8'))
        f = doc['files'][G1_TARGET]['summary']
    except (OSError, ValueError, KeyError):
        return True, 'ERR G1 result unreadable (%s)' % rfile
    said = 'G1 measured at %s: %.1f%% of the engine, %d statements never run' % (cur['sha'][:12], f['percent_covered'], f['missing_lines'])
    if G1_TARGET in behind:
        return False, said + '; it waits for the windows that hold the new snapshot'
    if not dry:
        tmp = G1_COV + '.tmp'
        json.dump(doc, open(tmp, 'w', encoding='utf-8'), indent=1)
        os.replace(tmp, G1_COV)
    return True, said + '; G1 cards follow from it (engine_cards.add_goal)'


INFLIGHT = 2        # the least batches on the runners at once (4 jobs each)
MAX_INFLIGHT = 60   # 11-09 04:2xZ (engine): 60. Wave-3 batches hold 15-52 faults (the new kinds only), 30 flew while GitHub ran 23 of
                    # its 80 job slots and every room stood near 0 open cards; JOB_ROOM still bounds it by the jobs GitHub runs.
                    # 11-08 20:1xZ (engine): 40. The fleet closed over 10 cards a minute and 16-20 batches could not feed it, while
                    # GitHub ran 15 of its 80 job slots; JOB_ROOM still bounds every batch by the jobs GitHub runs.
                    # 11-07 17:4xZ (engine): 20. At 14 a 13-min step gave about 5 cards a minute while 111 seats closed 7-10, and GitHub
                    # ran 14-24 of its 80 job slots; job_room still bounds every batch by the jobs GitHub runs.
                    # 11-07 00:3xZ (engine): back to 14. GitHub ran 15-30 of the 70-job room and the compute account had 0 runs queued,
                    # while 10 small batches (20-73 faults each) filled every slot: the slot count, not GitHub, held the cards back.
                    # (11-06: 10 until the batches split over both accounts' pools; JOB_ROOM still bounds every batch's jobs)
GEN_AT_ONCE = 8     # 11-09 (engine): 8. Gens took 14 s of a 905 s step and the sends of a group now go side by side (SEND-PARALLEL),
                    # while every room stood at 0 open cards (03:16Z, 1 of 113 seats at work). 11-08: 4 (each gen a subprocess)
RESENT_H = 24       # 11-06 (engine): a file that sent a batch waits this many hours before its next one (resent_at)
# SUPPLY_LOW (11-06 17:1xZ, engine): a batch starts only while fewer cards than this are open. 60 was about half a card a seat:
# the healed fleet closed about 7 cards a minute at 50 seats, so 60 lasted 5-8 minutes while a batch took 5-35 minutes to
# give its cards (s178 35 min, s195 36 min, s200 4 min), and the runners stood at 0 open at 16:25Z. 200 is about 25 minutes.
SUPPLY_LOW = 200
SUPPLY_PER_SEAT = 2     # CARDS-FOLLOW-SEATS (engine 11-13): open cards follow the SEATS - two a seat, the brief's own
                        # number ("a room's open cards should be about 2 x its working-or-waiting seats"). SUPPLY_LOW
                        # stays as the floor: it was sized for about 96 seats, and below the floor a batch starts even
                        # when the seat reading is missing.


def supply_low(seats, floor=SUPPLY_LOW):
    """the open-card level below which a batch starts: TWO per live seat (working or waiting).

    CARDS-FOLLOW-SEATS (engine 11-13): the level follows the SEATS instead of a constant - "open cards >= 2 x seats
    planned". SUPPLY_LOW is no longer a floor over a KNOWN reading (at 40 seats it would have held the old 200 and the
    rule would never bite); it is what stands when no seat reading happened, because a blind reading must never starve
    the supply. Pure, so the rule is testable. The brief's own plant: 40 seats with 10 cards open ask for at least 70
    (2 * 40 - 10)."""
    if not isinstance(seats, (int, float)):
        return int(floor)
    return SUPPLY_PER_SEAT * max(0, int(seats))


_APR_SEATS = None   # the selftest plants a seat count here, so no case reads the room tables


def live_seats_now():
    """the live seat count for supply_low(): the planted number a selftest set, else the room tables
    (research_feed.live_seats, state working or waiting), else None - and None keeps the SUPPLY_LOW floor, because a
    blind reading must never starve the supply."""
    if _APR_SEATS is not None:
        return _APR_SEATS
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import research_feed
        return research_feed.live_seats()
    except Exception:                                   # noqa: BLE001 (a blind reading is not a supply rule)
        return None


def live_low():
    """the open-card level for THIS run: two per live seat, SUPPLY_LOW when no seat reading happened."""
    return supply_low(live_seats_now())
JOB_ROOM = 80       # 11-07 07:5xZ (engine): GitHub's real ceiling, 80 job slots (was 70; 56 on 10-30). At 70 the hunts (45 jobs) and the
                    # 12 room windows left 3 batches while 373 files were ready and the fleet stood at 5 of 111 working; a job past
                    # the ceiling waits in GitHub's queue, it does not fail. The admin 11-05: "no caps", "dont cap yourself"


def inflight_for(held, windows):
    """batches at once: the job room the hunts' round lock and the runner windows leave, 4 jobs a batch, 2 to MAX_INFLIGHT.
    11-05 18:52Z: 15 of 104 seats worked because 2 batches (about 45 cards an hour) could not feed them, while the hunts held
    25 jobs and the windows 12 of the 56."""
    return max(INFLIGHT, min(MAX_INFLIGHT, (JOB_ROOM - int(held) - int(windows)) // 4))


def inflight_gh(running, flying, per=4):
    """batches at once from the jobs GitHub runs NOW on both accounts (hunts, windows, our own batches, queued ones too):
    the batches in flight plus one more for each 4 free jobs under JOB_ROOM, 2 to MAX_INFLIGHT.
    11-05 19:4xZ: round.lock said the hunts held 124 jobs (a 124-shard round is the lock's claim, sent in waves), so 2 went;
    GitHub ran 42 jobs in all (fleet_inventory), 14 under the room."""
    # per: the jobs a batch takes (JOB-FILL 11-09: the mean of the batches in flight; 4 when none flies). 4 for every batch
    # left 2 of each 4 free jobs unsent once SHARDS-BY-SIZE batches took 1-2.
    return max(INFLIGHT, min(MAX_INFLIGHT, int(flying) + max(0, (JOB_ROOM - int(running)) // max(1, int(per)))))


_GH = {'at': 0.0, 'v': None}
GH_EVERY = 600      # the jobs count is read at most every 10 minutes (about 25 gh calls, 1-2 minutes)


def gh_jobs(collect=None, now=None):
    """the running and queued jobs over both accounts (tools/fleet_inventory.collect), cached GH_EVERY s; None unread.
    No run at all reads as unread: the room windows are always runs, so an empty list is a gh failure, never a free box."""
    now = now or time.time()
    if collect is None and _GH['v'] is not None and now - _GH['at'] < GH_EVERY:
        return _GH['v']
    try:
        if collect is None:
            sys.path.insert(0, os.path.join(ROOT, 'tools'))
            import fleet_inventory as FI
            collect = FI.collect
        runs = collect()
    except Exception:                                       # noqa: BLE001
        return None
    if not runs:
        return None
    v = sum(int(r.get('running') or 0) + int(r.get('queued') or 0) for r in runs)
    _GH.update(at=now, v=v)
    return v


def job_room(flying=0, sent=()):
    """the batches this step may keep in flight: from the jobs GitHub runs now (gh_jobs); when GitHub is unread, from the
    box's round.lock holders (jobs) and the kept runner windows. sent: the batches in flight; one sent after the jobs count
    was read is not in that count yet, so its 4 jobs are added (11-06, engine build 2)"""
    at0 = _GH['at']
    running = gh_jobs()
    if running is not None:
        # OWN-JOBS (11-09, engine): 04:39Z the step read 79 of 80 jobs and sent nothing while GitHub ran about 25: the
        # count was up to 10 minutes old, its finished batches still counted, and each batch sent since added 4 jobs
        # (SHARDS-BY-SIZE batches take 1-2). Our own jobs are known exactly: the others are the count less our jobs at
        # the read, ours are added as they are now.
        jobs = lambda c: int(c.get('jobs') or 4)                                    # noqa: E731
        if _GH['at'] != at0 or 'ours' not in _GH:
            _GH['ours'] = sum(jobs(c) for c in sent or () if float(c.get('t') or 0) <= _GH['at'])
        running = max(0, running - int(_GH.get('ours') or 0)) + sum(jobs(c) for c in sent or ())
        live = [jobs(c) for c in sent or ()]
        per = max(1, round(sum(live) / float(len(live)))) if live else 4
        k = inflight_gh(running, flying, per)
        return k, 'GitHub runs %d jobs (room %d): %d in flight' % (running, JOB_ROOM, k)
    try:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import fleet_kept as FK
        windows = len(FK.ALL_RUNNERS)
    except Exception:                                       # noqa: BLE001
        windows = 12
    rc, out = ssh('cat ~/engine_loop/round.lock 2>/dev/null', timeout=60)
    try:
        now = time.time()
        held = sum(int(h.get('jobs') or 0) for h in (json.loads(out).get('holders') or {}).values()
                   if now - float(h.get('at') or 0) < 4 * 3600)
    except (ValueError, AttributeError, TypeError):
        return INFLIGHT, 'round.lock unread: %d in flight' % INFLIGHT
    k = inflight_for(held, windows)
    return k, 'GitHub unread; hunts hold %d jobs, %d windows: %d in flight' % (held, windows, k)


def lost_run(cur, st):
    """one more lost batch on cur's file; after LOST_RUN in a row (none landed between) the file is failed: '; <news>'.
    A lost batch counts no fail and its faults are made again, so a file whose box job always ended with no result was sent
    again forever (review 11-05). The G1 measure has its own clock (g1_due) and is not counted."""
    if cur.get('kind') == 'g1' or cur.get('unconfirmed'):     # a start the box never confirmed is the box's, not the file's
        return ''
    f = st['files'].setdefault(cur['target'], {})
    f['losts'] = f.get('losts', 0) + 1
    if f['losts'] < LOST_RUN or f.get('state') == 'failed':
        return ''
    f['state'] = 'failed'
    return '; %s marked failed: %d batches on it in a row lost with no result' % (cur['target'], f['losts'])


def erred(cur, st, msg, now=None):
    """a fetched batch whose collect said ERR: it stays in flight, until its merge failed ERR_TRIES times over ERR_HOURS
    with the box answering; then it is lost (its slot freed, its faults made again, its file not counted).
    Review 11-05: 'ERR merge' (its worktree gone after a box reboot) held the slot forever."""
    if msg.startswith('ERR the box is unreachable'):
        return True, msg
    now = now or time.time()
    cur['errs'] = int(cur.get('errs') or 0) + 1
    cur.setdefault('err_at', now)
    if cur['errs'] < ERR_TRIES or now - cur['err_at'] < ERR_HOURS * 3600:
        return True, msg
    cur['failed'] = 'lost: its merge failed %d times over %.1f h (%s)' % (cur['errs'], (now - cur['err_at']) / 3600, msg[:120])
    st['batches'].append(cur)
    return False, '%s %s%s' % (cur['name'], cur['failed'], lost_run(cur, st))


def finish(cur, st, dry, behind=None):
    """read one batch in flight; (still running?, what happened). A box answer already read by poll_many rides in
    cur['poll'] (never a new argument: the callers' own stubs keep their four)."""
    p = cur.pop('poll', None) or ('fetched %s' % cur['run'] if cur.get('run') else poll(cur))
    if p.startswith('running: '):
        return True, '%s %s' % (cur['name'], p[len('running: '):])
    if p == 'running':
        return True, '%s on the runners (%s, %d faults, %.0f min)' % (cur['name'], cur['target'], cur['faults'], (time.time() - cur['t']) / 60)
    if p.startswith('fetched') and cur.get('kind') == 'g1':
        cur['run'] = p.split()[1]
        done, msg = collect_g1(cur, cur['run'], behind or set(), dry)
        if msg.startswith('ERR'):
            return erred(cur, st, msg)
        if not done:
            return True, msg
        cur.update(done=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
        st['batches'].append(cur)
        return False, msg
    if p.startswith('fetched'):
        cur['run'] = p.split()[1]       # its shards are fetched: a later read merges them without asking the box's log again
        msg = collect(cur, cur['run'], st, dry)
        if msg.startswith('ERR'):
            return erred(cur, st, msg)
        cur.update(done=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), result=os.path.join(DIR, '%s_result.json' % cur['name']))
        f = st['files'].get(cur['target'])
        if f and f.get('fails'):
            f['fails'] = 0              # a batch on the file landed: two blips hours apart never mark it failed
        if f and f.get('losts'):
            f['losts'] = 0              # and its run of lost batches is over
        st['batches'].append(cur)
        return False, msg
    if p.startswith('lost'):
        cur['failed'] = p
        st['batches'].append(cur)
        return False, '%s %s%s' % (cur['name'], p, lost_run(cur, st))
    if p.startswith('failed'):          # the box's log shows the end: counted. 'lost' (no line, aged out) is not.
        f = st['files'].setdefault(cur['target'], {})
        f['fails'] = f.get('fails', 0) + 1
        if f['fails'] >= 2:
            f['state'] = 'failed'
    cur['failed'] = p
    st['batches'].append(cur)
    return False, '%s %s' % (cur['name'], p)


def fetch_set(fly, polled):
    """the batches the parallel pass merges: a run id already known, or a poll that says 'fetched <run>'. The run id is set
    here, before the merge: 11-06 23:0xZ (engine) finish() set it only after the parallel pass, so every batch's first merge
    said 'ERR not fetched' and waited one more step (10 batches at 23:02Z)."""
    out = []
    for c in fly:
        p = polled.get(c.get('name'), '')
        if c.get('kind') == 'g1' or not (c.get('run') or p.startswith('fetched')):
            continue
        if not c.get('run') and len(p.split()) > 1:
            c['run'] = p.split()[1]
        out.append(c)
    return out


LOOP_BEAT = os.path.join(DIR, 'loop.beat')
BEAT_AT = [None]            # None = DIR's loop.beat, read at the beat, so a test that moves DIR never beats for the live loop
                            # (site 11-12: card_supply_999_g6 beat the LIVE loop.beat 21x); the selftest points it at its folder


def beat(path=None):
    """one piece of a step is done (a poll, a fetch, a finish, a gen, a send): kick reads this file's time beside the log's.
    11-07 20:20-22:15Z: a step of up to 1,576 s wrote its only line at its end, so kick (SILENT_MIN 20) stopped a working loop
    every 25-30 min mid-send and no batch was sent from 20:11Z to 21:37Z; a call that hangs still beats no more"""
    try:
        with open(path or BEAT_AT[0] or os.path.join(DIR, 'loop.beat'), 'w', encoding='utf-8') as f:
            f.write('%d' % time.time())
    except OSError:
        pass


# GAP-AGAIN (11-09 20:1xZ, engine): at 19:49Z all 770 files stood done on wave 5, 'no file ready to send', 0 cards open and
# 0 of 113 seats at work, while the goal meter still held 3,903 faults alive in 147 files (98.5 % with the landed tests).
# A file got ONE gap batch a blob, so a survivor whose card failed or never came was never sent again. Now a done file whose
# faults are still alive (its survivors less its landed kill tests) is measured again every GAP_AGAIN_H hours; the batch
# re-runs its faults against today's tests and add_kills cards (retry) only the ones still alive. Biggest gap first.
# 11-09 21:5xZ: 6 h left the fleet with 2 cards open and 2 of 113 seats at work after it closed ~190 TRY-3 cards in 40 min,
# while 451 files had a kill test land after their newest measure. A measure is a few GitHub CPU minutes: 2 h.
GAP_AGAIN_H = 2          # GAP-DRAIN (11-12): the CLOCK is the fallback only, while the free seats cannot be read (queue_starved)
_LIVE = {'at': 0.0, 'v': {}, 'kills': {}, 'made': {}}


BIG_FRESH_ALIVE_MAX = 200   # FRESH-RATE (11-12): the old bar is the fallback only, while one rate cannot be read; see fresh_held
BIG_GAP_H = 12              # BIG-GAP: same, the fallback clock of big_gap_due


_AUTO = object()


def queue_starved(open_cards, seats=_AUTO):
    """GAP-DRAIN (11-12, MEASURE-NOT-CONSTANTS atlas): the re-measure trigger is the queue DRAINING, not the clock: the hub's
    open cards under the seats no card is headed for (research_feed.idle_seats, the same reading the study cap measures).
    Returns (starved, read); with read False the caller keeps GAP_AGAIN_H / BIG_GAP_H as the safe-side fallback.
    seats: omitted = read it live, None = blind (no reading happened), a number = planted for the selftest.
    11-09 21:5xZ's own words: 2 cards open and 2 of 113 seats at work while files waited on a 2 h clock."""
    if seats is _AUTO:
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import research_feed
            seats = research_feed.idle_seats()
        except Exception:                                   # noqa: BLE001 (an unreadable reading is not a drain)
            seats = None
    if not isinstance(seats, (int, float)):                 # None / sentinel left = blind: no drain claim, clock fallback
        return False, False
    return int(open_cards) < int(seats), True


def fresh_rates(target, f, kl_now, made, now):
    """FRESH-RATE's two numbers for a big file: (survivors made per hour by its newest FRESH batch, kill tests landed per
    hour since its last re-measure). made is live_gaps' {target: (batch_t, survived)}; kl_now the landed kill tests counted
    now vs the file's gap_kills at the last measure. None in a slot: that side unreadable, the caller falls back."""
    m = (made or {}).get(target)
    if not m:
        return None, None
    made_per_h = 3600.0 * int(m[1]) / max(60.0, now - float(m[0]))
    gap_at = float((f or {}).get('gap_at') or 0)
    gk = (f or {}).get('gap_kills')
    if not gap_at or gk is None or kl_now is None:
        return made_per_h, None
    return made_per_h, max(0, int(kl_now) - int(gk)) / max(0.25, (now - gap_at) / 3600.0)


def fresh_held(target, alive, made_per_h=None, landed_per_h=None):
    """FRESH-HOLD -> FRESH-RATE (11-12, MEASURE-NOT-CONSTANTS atlas): a big file gets no FRESH batch while its survivors are
    MADE faster than the fleet LANDS kills (made/hour > landed/hour) - 11-11's own numbers: ~90 survivors an hour old batch
    (one every 25 min) against ~40 kills a day: alive grew 784 -> 921 in 2.5 h. The old bar (alive > BIG_FRESH_ALIVE_MAX)
    stands only when a rate cannot be read (unreadable = the safe side, and it holds nothing when no fresh batch exists)."""
    if target not in BIG:
        return False
    if made_per_h is not None and landed_per_h is not None:
        return made_per_h > landed_per_h
    return alive > BIG_FRESH_ALIVE_MAX


def big_gap_due(target, f, alive, now=None, starved=False, seats_read=False, blob=None):
    """BIG-GAP (11-10 20:3xZ, engine): a big file (BIG) never reaches 'done' (each batch makes new faults), so it never had a
    gap batch: the engine's 1,114 survivors of 13 batches were never run against the tests landed since (1,480 G2 tests and
    more), the meter read 1,021 alive on it, and the fleet goal stood at 99.3-99.4 % for a day. 11-12 GAP-DRAIN: with the free
    seats READABLE, a starved queue re-measures at once and no drain means no re-measure - BIG_GAP_H is only the blind fallback.
    (The old form: once BIG_GAP_H after its last one, or now if it never had one.)"""
    now = now or time.time()
    if blob is not None and f.get('gap_stop') and f.get('gap_stop') == blob:
        return False                    # SUPPLY-SPIN: 2 empty re-measures at this blob - stopped until the code changes
    if target not in BIG or alive <= 0:
        return False
    if seats_read:
        return bool(starved)
    return now - float(f.get('gap_at') or 0) >= BIG_GAP_H * 3600


GAP_LANDED_MIN_H = 0.5   # LANDED-GAP (11-09, engine): a new kill test landed for the file re-measures it after this long
EMPTY_REMEASURE_H = 6    # EMPTY-REMEASURE-LOOP (11-13 11:2xZ): a gap batch that tried nothing backs its file off this long
#                          instead of freeing it at once - fleet_doctor was picked 6 times in 30 min, every step of the loop
EMPTY_STOP_N = 2         # SUPPLY-SPIN (11-13, engine's row): 2 empty re-measures at one blob STOP the file's gap batches -
#                          a third cannot answer differently while its own tests are red (measured: 16 sends, all baseline_fail)


KILL_ADD_RX = re.compile(r'^(tools|studies|portfolio_sim|engines)/test_kill_(.+?)_(\d+)_(g(\d+)|\d+)(?:_t\d+)?\.py$')

_FOLDS = {}       # root -> (signature, kill_fold.fold_kills(root)): the fold reading of one tree, read once per change


def _fold_sig(root):
    """the signature a fold reading is cached on: how many kill files the tree has, the newest one's mtime and the biggest
    one's size. A fold lands as a new file or a rewritten one, so both move; nothing else can change the reading, and the
    scan is a few hundred stats instead of a parse of every kill file."""
    n, newest, big = 0, 0.0, 0
    for d in CODE_DIRS:
        for p in glob.glob(os.path.join(root, d, 'test_kill_*.py')):
            try:
                st = os.stat(p)
            except OSError:                                  # a file that went away mid-scan is the next signature's news
                continue
            n += 1
            newest = max(newest, st.st_mtime)
            big = max(big, st.st_size)
    return (n, round(newest, 3), big)


def _folds(root):
    """kill_fold.fold_kills(root), read once per signature (FOLD-CACHE, row t_261203033523cdcc64). The reading parses
    every kill file in the tree - 5.3 s over this tree's 853 files, measured 12-03 - and one step asks for it up to 6
    times: card_supply's own selftest spent 32 of its 34 s here, and live_gaps/kills_added_after ask on every step."""
    sig = _fold_sig(root)
    hit = _FOLDS.get(root)
    if hit is not None and hit[0] == sig:
        return hit[1]
    import kill_fold as KF
    rows = KF.fold_kills(root)
    _FOLDS[root] = (sig, rows)
    return rows


def fold_kill_files(files, root=ROOT):
    """KILL-FOLD (GOAL-W6, opencode1): the origin paths that count as landed kill files from the folds IN `files` (the fold
    file itself committed), an origin still on disk beside its fold left to the file loop (counted once). An unreadable fold
    adds nothing: kill_fold.fold_kills prints the one line naming it."""
    try:
        rows = _folds(root)
    except Exception as e:                                   # noqa: BLE001 (supply never dies on a fold)
        print('kill fold: %s' % str(e)[:160])
        return []
    have = set(files)
    return [o for o, fp, _n in rows if fp in have and o not in have]


def kills_added_after(gap_at, log_text=None, root=ROOT):
    """{target: kill tests (counted like live_gaps) added after that target's gap_at}, from one git log; for files whose last
    re-measure came before LANDED-GAP recorded gap_kills (11-09). log_text is the planted log ('@<unix>' lines, then paths)"""
    if not gap_at:
        return {}
    key = tuple(sorted((t, int(float(v or 0))) for t, v in gap_at.items()))
    if log_text is None and _TA.get('key') == key and time.time() - float(_TA.get('at') or 0) < 600:
        return _TA['v']                       # the answer changes only when a test lands: one git log a step, not one a pick
    if log_text is None:
        since = int(min(gap_at.values()))
        log_text = git('log', '--diff-filter=A', '--since=@%d' % since, '--format=@%ct', '--name-only', '--',
                       'tools/test_kill_*', 'studies/test_kill_*', 'portfolio_sim/test_kill_*', 'engines/test_kill_*')[1]
    out, t_c = {}, 0

    def add(path, when):                                     # a kill file and a fold origin count the same way
        m = KILL_ADD_RX.match(path)
        if not m:
            return
        t = '%s/%s.py' % (m.group(1), m.group(2))
        if t in gap_at and when > gap_at[t]:
            out[t] = out.get(t, 0) + (int(m.group(5)) if m.group(5) else 1)
    folds = {}
    try:                                                     # a fold added in the log counts every origin it holds
        for origin, fp, _names in _folds(root):
            folds.setdefault(fp, []).append(origin)
    except Exception as e:                                   # noqa: BLE001
        print('kill fold: %s' % str(e)[:160])
    for ln in log_text.splitlines():
        ln = ln.strip()
        if ln.startswith('@'):
            t_c = int(ln[1:] or 0)
            continue
        for path in [ln] + folds.get(ln, []):
            add(path, t_c)
    return out


_TA = {'at': 0.0, 'key': None, 'v': {}}


def tests_added_after(gap_at, log_text=None, root=ROOT, rules=None):
    """{target: test files ADDED for it after its gap_at} - ANY name, not only test_kill_*: a past-3 card lands ONE test per
    function under its own file name and the goal cards name test_goal_*, so a kill-only count never sees them and a money
    file with landed tests keeps kills == gap_kills (engine 11-13 09:25Z: 4 money files settled at 25/25, 6/6, 5/5, 5/0
    while 418 faults sat alive). One git log; log_text is the planted log ('@<unix>' lines, then paths)."""
    if not gap_at:
        return {}
    key = tuple(sorted((t, int(float(v or 0))) for t, v in gap_at.items()))
    if log_text is None and _TA.get('key') == key and time.time() - float(_TA.get('at') or 0) < 600:
        return _TA['v']                       # the answer changes only when a test lands: one git log a step, not one a call
    if log_text is None:
        since = int(min(gap_at.values()))
        log_text = git('log', '--diff-filter=A', '--since=@%d' % since, '--format=@%ct', '--name-only', '--',
                       'tools/test_*.py', 'studies/test_*.py', 'portfolio_sim/test_*.py', 'engines/test_*.py')[1]
    if rules is None:                              # the caller's own order: candidates() reads 797 files, never twice a step
        rules = candidates(root)
    # the rule index: (directory, literal prefix after 'test_') -> target, from the caller's own globs. One dict lookup per
    # path instead of 797 fnmatch calls (measured 10 s a call the slow way), and exact for MONEY_TESTS' test_alt_* rule too.
    index = {}
    for target, glob_ in rules:
        d, _sl, pat = str(glob_).partition('/')
        name = pat.rsplit('/', 1)[-1]
        if name.startswith('test_'):
            index.setdefault(d, []).append((name[5:].split('*')[0], target))
    for d in index:
        index[d].sort(key=lambda x: -len(x[0]))
    out, t_c = {}, 0
    for ln in str(log_text or '').splitlines():
        ln = ln.strip()
        if ln.startswith('@'):
            t_c = int(ln[1:] or 0)
            continue
        if not ln:
            continue
        d, _slash, name = ln.partition('/')
        if not name.startswith('test_') or not name.endswith('.py'):
            continue
        stem = name[5:-3]
        target = None
        for prefix, cand in index.get(d, ()):
            if stem.startswith(prefix):
                target = cand
                break
        if target and t_c > float(gap_at.get(target) or 0):
            out[target] = out.get(target, 0) + 1
    if log_text is None:
        _TA.update(at=time.time(), key=key, v=out)
    return out


def gap_due(f, blob, alive, now=None, kills=None, starved=False, seats_read=False):
    """a done file's gap batch is due: its code changed since its last one, or (GAP-DRAIN, 11-12) the kill queue drained
    under the free seats and faults are still alive, or (LANDED-GAP) faults are alive and more kill tests of it are in the
    repo than at its last one, GAP_LANDED_MIN_H after it. The old GAP_AGAIN_H clock stands ONLY while the seats cannot be
    read (seats_read False): 11-09 23:5xZ's own note - 50 lane seats waited on 3 cards a room while files waited for the
    2-hour clock; a re-measure with no new test finds nothing new, a drained queue says the fleet is ready for one"""
    now = now or time.time()
    if f.get('gap_stop') and f.get('gap_stop') == blob:
        return False                    # SUPPLY-SPIN: 2 empty re-measures at this blob - stopped until the code changes
    age = now - float(f.get('gap_at') or 0)
    landed = kills is not None and f.get('gap_kills') is not None and kills > int(f.get('gap_kills') or 0)
    return (f.get('gap_blob') != blob or (alive > 0 and starved)
            or (alive > 0 and not seats_read and age >= GAP_AGAIN_H * 3600)
            or (alive > 0 and landed and age >= GAP_LANDED_MIN_H * 3600))


_POOL = {}


def pool_of(mutants_path):
    """a batch's fault pool from its mutants file, read once a process (None when unreadable). New batches carry it."""
    if mutants_path not in _POOL:
        try:
            _POOL[mutants_path] = int(json.load(open(mutants_path, encoding='utf-8')).get('pool') or 0) or None
        except (OSError, ValueError, TypeError, AttributeError):
            return None
    return _POOL[mutants_path]


def pool_alive(survived, sent, mutants_path, pool=None):
    """REMEASURE-POOL (11-10, engine): a re-measure's alive faults for the whole file: its survivors times pool / faults
    sent (a big file's re-measure sends 400 faults spread one per line over its pool), None when its pool is unknown.
    Before, a re-measure counted only when it tried 90 % of the faults ALL the file's batches ever tried; every code change
    re-batched the same lines, so that sum grew past what a 400-fault re-measure can try. ci_mae read 72 alive after a
    re-measure of all its 354 faults found 0, fidelity_vectors 358 (0 of 400), and 1,116 in all against about 227."""
    pool = pool or pool_of(mutants_path)
    try:
        sent = int(sent or 0)
    except (TypeError, ValueError):
        return None
    if not pool or not sent:
        return None
    return (survived * max(pool, sent) + sent - 1) // sent


def live_gaps(st, now=None, files=None, root=ROOT):
    """{target: faults still alive}: each file's survivors over all its batches less its landed kill tests (the goal
    meter's own count, tools/fleet_goal_feed.wide). Read at most every 10 minutes."""
    now = now or time.time()
    planted = files is not None
    if not planted and now - _LIVE['at'] < 600:
        return _LIVE['v']
    surv, tried, regap, fresh = {}, {}, {}, {}
    for b in st.get('batches') or []:
        r = b.get('result')
        try:
            d = json.load(open(r, encoding='utf-8')) if isinstance(r, str) else (r or {})
        except (OSError, ValueError):
            continue
        if not d.get('tried'):
            continue
        if b.get('gap'):            # a re-measure is kept apart (never counted twice); the newest one gives the alive count
            if float(b.get('t') or 0) >= regap.get(b['target'], (0, 0, 0))[0]:
                regap[b['target']] = (float(b.get('t') or 0), int(d['tried']), int(d.get('survived') or 0), b.get('faults'),
                                      b.get('mutants'), b.get('pool'))
            continue
        surv[b['target']] = surv.get(b['target'], 0) + int(d.get('survived') or 0)
        tried[b['target']] = tried.get(b['target'], 0) + int(d['tried'])
        bt = float(b.get('t') or 0)                     # FRESH-RATE: the NEWEST fresh (non-gap) batch of the target
        if bt >= float((fresh.get(b['target']) or (0,))[0]):
            fresh[b['target']] = (bt, int(d.get('survived') or 0))
    if files is None:
        files = git('ls-files', 'tools', 'studies', 'portfolio_sim', 'engines')[1].split()
    kill_rx = re.compile(r'^(tools|studies|portfolio_sim|engines)/test_kill_(.+?)_(\d+)_(g(\d+)|\d+)(?:_t\d+)?\.py$')   # TRY-3 (11-09): a retry's own file, _t2/_t3
    kills = {}
    for p in list(files) + fold_kill_files(files, root):
        m = kill_rx.match(p)
        if m:
            t = '%s/%s.py' % (m.group(1), m.group(2))
            kills[t] = kills.get(t, 0) + (int(m.group(5)) if m.group(5) else 1)
    v = {t: n - min(n, kills.get(t, 0)) for t, n in surv.items()}
    for t, (_at, gt, gs, sent, mpath, bpool) in regap.items():   # the goal meter's REMEASURE rule (tools/fleet_goal_feed.wide)
        if t not in v:
            continue
        est = pool_alive(gs, sent, mpath, bpool)
        if est is not None:                         # REMEASURE-POOL
            gk = ((st.get('files') or {}).get(t) or {}).get('gap_kills')
            v[t] = min(surv[t], max(0, est - max(0, kills.get(t, 0) - int(gk)))) if gk is not None else min(v[t], est)
        elif tried.get(t) and gt >= 0.9 * tried[t]:
            v[t] = min(v[t], gs)
    if not planted:
        _LIVE.update(at=now, v=v, kills=kills, made=fresh)
    return v


WT_OLD_S = 3 * 3600        # WT-SWEEP: a batch worktree this old that no batch in flight names and no process sits in is spent
WT_SWEEP_S = 3600          # the sweep runs at most once an hour (one ssh)


def wt_sweep_cmd(keep):
    """WT-SWEEP (11-11, site2's ALARM: the box disk was 100% full, 77 /tmp/g2wt_s* worktrees, ~28 GB): a batch removed its
    worktree only after a good merge, so every failed, timed-out or dropped batch left ~370 MB in /tmp. This removes, with git
    alone, each batch worktree older than WT_OLD_S that no batch in flight names and that is no process's cwd."""
    names = ' '.join('/tmp/g2wt_%s' % k for k in sorted(keep) if re.match(r'^[A-Za-z0-9_]+$', str(k)))
    return ('cd ~/engine_loop/repo || exit 3; now=$(date +%%s); use=" $(for p in /proc/[0-9]*; do readlink $p/cwd 2>/dev/null; done '
            '| grep -o "/tmp/g2wt_[A-Za-z0-9_]*" | sort -u | tr "\\n" " ") %s "; n=0; '
            'for d in $(git worktree list --porcelain | sed -n "s/^worktree \\(\\/tmp\\/g2wt_[A-Za-z0-9_]*\\)$/\\1/p"); do '
            'case "$use" in *" $d "*) continue;; esac; '
            '[ $(( now - $(stat -c %%Y "$d" 2>/dev/null || echo $now) )) -gt %d ] || continue; '
            'git worktree remove --force "$d" && n=$((n+1)); done; git worktree prune; echo "swept $n"') % (names, WT_OLD_S)


def step(open_cards, low=None, n=400, dry=False, inflight=None, open_targets=None, starved=()):
    low = live_low() if low is None else low          # CARDS-FOLLOW-SEATS: two a live seat
    st = load()
    if not dry and time.time() - float(st.get('wt_swept') or 0) > WT_SWEEP_S:
        keep = {c.get('name') for c in (st.get('inflight') or []) + ([st['current']] if st.get('current') else []) if c.get('name')}
        try:
            rc, out = ssh(wt_sweep_cmd(keep), timeout=300)
            if rc == 0:
                st['wt_swept'] = time.time()
        except Exception:                                   # noqa: BLE001 (the step goes on; the next one tries again)
            pass
    # STEP-TIMES (11-09, engine): a step took 836 s and a batch the runners finished in 7 minutes waited for the next step;
    # each phase's seconds go on the step's line so the slow one is measured, not guessed
    tm, t_last = {}, [time.time()]

    def lap(k):
        tm[k] = tm.get(k, 0.0) + time.time() - t_last[0]
        t_last[0] = time.time()
    fly = st.get('inflight') or ([st['current']] if st.get('current') else [])
    st.pop('current', None)
    msgs, keep = [], []
    behind = snap_behind(st) if st.get('snap_pub') else set()
    # POLLS-ONE-SSH: one connect reads every batch that still needs the box's log (a connect took 5-7 s on this link)
    polled = poll_many([c for c in fly if not c.get('run')])
    beat()
    # POLLS-PARALLEL: the merge, the copy home and the worktree removal of the fetched batches run side by side; the cards
    # stay serial in the loop below (EC.add_kills gives the ids, and two adds at once could give one id twice)
    fetching = fetch_set(fly, polled)
    if fetching:
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(8, len(fetching))) as pool:
            for cur, e in zip(fetching, pool.map(lambda c: safe_fetch(c, dry), fetching)):
                beat()
                if e:
                    cur['fetch_err'] = e
    lap('read')
    # DEFER (11-09): the batches' cards go to the hub in ONE fleet_queue add after this loop, not one add a batch
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import engine_cards as EC
    if not dry:
        EC.DEFER = []
    try:
        for cur in fly:
            if cur.get('name') in polled:
                cur['poll'] = polled[cur['name']]       # finish reads it from the batch itself (its four arguments stay)
            going, msg = finish(cur, st, dry, behind)
            beat()
            msgs.append(msg)
            if going:
                keep.append(cur)
            elif 'cards queued' in msg:
                m = re.search(r', (\d+) cards queued', msg)
                open_cards += int(m.group(1)) if m else 0
    finally:
        lap('cards')                    # the batches' finish; 'add' is the one hub add of their cards
        held = sum(len(pairs) for pairs, _d in (EC.DEFER or []))
        placed = EC.flush_deferred() if EC.DEFER is not None else 0
        lap('add')
        if held:
            msgs.append('%d cards in one add, %d placed' % (held, placed))
    st['inflight'] = keep
    if not dry:
        save(st)
    lap('save')
    if inflight is None:            # after the reads: a fetched batch's jobs have ended, so only `keep` still runs on GitHub
        inflight, why = job_room(len(keep), keep)
    else:
        why = '%d in flight' % inflight
    tried = 0
    busy = {c['target'] for c in keep}
    slots = lambda: sum(int(c.get('slots') or 1) for c in st['inflight'])
    if not dry:
        said = follow_head(st, open_cards, open_targets)
        if said:
            msgs.append(said)
            behind = snap_behind(st)
        said = restart_behind(st) if behind else ''
        if said:
            msgs.append(said)
    lap('room+follow')
    why_g1 = g1_due(st, behind) if not dry else 'dry'
    if not why_g1 and slots() + 2 <= inflight and G1_TARGET not in behind:
        name = 's%03d' % (len(st['batches']) + len(st['inflight']) + 1)
        out = send_g1(name, dry)
        held = not dry and out.startswith(UNCONFIRMED)     # the box may run it: its name and slots are held, never made again
        if out.startswith('started') or held:
            st['inflight'].append(dict({'name': name, 'kind': 'g1', 'slots': 2, 'hours': 6, 'target': G1_TARGET, 'faults': 0, 't': time.time(),
                                        'sent': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'sha': git('rev-parse', 'HEAD')[1]},
                                       **({'unconfirmed': True} if held else {})))
            st['g1_at'] = time.time()
            busy.add(G1_TARGET)
            save(st)
            msgs.append('%s G1: %s' % (name, out) if held else
                        '%s sent: the G1 coverage measure (%d shards) of %s' % (name, G1_SHARDS, G1_TARGET))
        else:
            msgs.append('%s G1: %s' % (name, out))
    # build 3 (11-06) made a file that sent a batch wait RESENT_H hours. 11-08 18:4xZ (engine): that wait was a wall: 516 files
    # settled and 224 waiting, so 'no file ready to send' for hours while 4 of 113 seats worked. The wait now only orders:
    # fresh files first, then the waiting ones, the soonest-due first, so a file gets its next batch whenever no other can.
    due = lambda t: float((st['files'].get(t) or {}).get('resent_at') or 0)
    order = candidates()
    order = [c for c in order if due(c[0]) <= time.time()] + sorted((c for c in order if due(c[0]) > time.time()), key=lambda c: due(c[0]))
    # GAP (11-08, engine): 595 of 740 files stood done and the fleet ran out of cards, while the faults on lines no test runs
    # never became a card (merge counted them only). Once no file has a fault batch to send, each done file gets one gap
    # batch at its blob: its 'unrun' faults come back and add_kills cards them. Again only when the file's code changes.
    blobs = head_blobs()
    live = live_gaps(st)
    kl = _LIVE.get('kills') or {}
    # LANDED-GAP backfill: a file re-measured before gap_kills was recorded gets it from git once (kills now less those added after)
    old_f = {t: float(f.get('gap_at') or 0) for t, f in st['files'].items() if f.get('gap_at') and f.get('gap_kills') is None
             and live.get(t, 0) > 0}
    if old_f:
        added = kills_added_after(old_f)
        for t in old_f:
            st['files'][t]['gap_kills'] = max(0, kl.get(t, 0) - added.get(t, 0))
    if not starved:                                      # production (no planting): the live seats reading re-measures on
        starved_now, seats_read = queue_starved(open_cards)
    else:                                                # the selftest PLANTS the pair (starved, read): no case depends on
        starved_now, seats_read = starved                # what the fleet happens to be doing while its tests run (FIX 70574)
    # MONEY-REMEASURE (engine 11-13 09:25Z): a test landed since the last measure (under ANY name) makes the file's gap due
    _added = tests_added_after({t: float((st['files'].get(t) or {}).get('gap_at') or 0)
                                for t, _ts in order if (st['files'].get(t) or {}).get('gap_at')}, rules=order)
    gaps = [(t, ts) for t, ts in order if blobs.get(t) and (
                ((st['files'].get(t) or {}).get('state') == 'done' and settled(st['files'].get(t), blobs[t])
                 and gap_due(st['files'].get(t) or {}, blobs[t], live.get(t, 0),
                             kills=(int((st['files'].get(t) or {}).get('gap_kills') or 0) + _added.get(t, 0)
                                    if (st['files'].get(t) or {}).get('gap_kills') is not None else kl.get(t, 0)),
                             starved=starved_now, seats_read=seats_read))
                or big_gap_due(t, st['files'].get(t) or {}, live.get(t, 0), starved=starved_now, seats_read=seats_read,
                               blob=blobs.get(t)))]
    gaps.sort(key=lambda c: -live.get(c[0], 0))         # GAP-AGAIN: the biggest live gap first
    # BIG-GAP: a big file's re-measure goes before its next fresh batch (a fresh one is nearly always in flight, and `busy`
    # would hold the re-measure behind it for good)
    big_first = [(t, ts, True) for t, ts in gaps if t in BIG]
    order = big_first + [(t, ts, False) for t, ts in order] + [(t, ts, True) for t, ts in gaps if t not in BIG]
    # GEN-PARALLEL (11-08, engine): one gen took 1-3 min and ran one at a time, so a step sent about one batch every 2 minutes
    # while the fleet closed over 10 cards a minute (151 open at 19:55Z, 3 at 20:08Z). Up to GEN_AT_ONCE files are picked,
    # their gens run side by side (each its own subprocess and out file), then the sends go one at a time as before.
    it = iter(order)
    stop = False
    while not stop and slots() < inflight and open_cards < low:
        picks = []
        for target, tests, gap in it:
            blob = blobs.get(target) or blob_of(target)     # the step's one ls-tree; blob_of only for a file it lacks
            if not blob:                # 11-06 review: git does not track it, so the box (which runs at HEAD) cannot test it
                continue
            if target in busy or (not gap and settled(st['files'].get(target), blob)) or ready(target):
                continue
            if any(p[0] == target for p in picks):
                continue                # BIG-GAP: a big file's re-measure and its fresh batch never go in one step
            if not gap:
                mh, lh = fresh_rates(target, st['files'].get(target) or {}, (kl.get(target) if kl else None),
                                     _LIVE.get('made') or {}, time.time())
                if fresh_held(target, live.get(target, 0), mh, lh):
                    continue                             # FRESH-RATE: kill what is alive before measuring more
            if target in behind:
                continue                # the windows that started before the new snapshot would judge its lines on the old one
            if not snap_same(target):
                continue                # the snapshot follows HEAD in follow_head (before this loop), never here
            tests = tests_for(target, tests)
            sha = git('rev-parse', 'HEAD')[1]
            missing = kit_for(target, tests, sha)[1]
            if missing:                 # refused before any fault is made; said once per commit and missing set
                f = st['files'].setdefault(target, {})
                if f.get('kit_missing') != [sha] + missing:
                    f['kit_missing'] = [sha] + missing
                    msgs.append(kit_refused(target, missing, sha))
                    if not dry:
                        save(st)
                continue
            (st['files'].get(target) or {}).pop('kit_missing', None)
            picks.append((target, tests, gap, blob))
            if len(picks) >= min(GEN_AT_ONCE, max(1, inflight - slots())):
                break
        lap('pick')
        if not picks:
            break
        base = len(st['batches']) + len(st['inflight']) + 1
        os.makedirs(DIR, exist_ok=True)
        jobs = [(p, 's%03d' % (base + i)) for i, p in enumerate(picks)]
        mf = lambda name: os.path.join(DIR, '%s_mutants.json' % name)
        if len(jobs) == 1:
            ks = [gen(jobs[0][0][0], jobs[0][0][1], n, st, mf(jobs[0][1]), **({'gap': True} if jobs[0][0][2] else {}))]
        else:
            with concurrent.futures.ThreadPoolExecutor(max_workers=len(jobs)) as pool:
                ks = list(pool.map(lambda j: gen(j[0][0], j[0][1], n, st, mf(j[1]), **({'gap': True} if j[0][2] else {})), jobs))
        beat()
        lap('gen')
        sends = []
        for ((target, tests, gap, blob), name), k in zip(jobs, ks):
            mfile = mf(name)
            tried += 1
            if k == 0 and gap:          # nothing to measure on this blob: its gap is known (none)
                st['files'].setdefault(target, {}).update(gap_blob=blob, gap_at=time.time(),
                                                          gap_kills=(_LIVE.get('kills') or {}).get(target, 0))
                if not dry:
                    save(st)
                continue
            if k == 0:
                st['files'].setdefault(target, {}).update(state='done', blob=blob_of(target), wave=WAVE)
                if not dry:
                    save(st)
                if tried >= 8 * GEN_AT_ONCE:
                    stop = True
                continue
            if k < 0:
                # GEN-SKIP (11-10, engine): the engine's gen ran past 300 s and the raise stopped every step from 04:31Z, all
                # files' sends with it. A failed gen now waits GEN_SKIP_S at the back of the order; the other files go on.
                msgs.append('ERR g2_mutants gen failed on %s: it waits %d min, the others go on' % (target, GEN_SKIP_S // 60))
                st['files'].setdefault(target, {})['resent_at'] = time.time() + GEN_SKIP_S
                if not dry:
                    save(st)
                continue
            name = 's%03d' % (len(st['batches']) + len(st['inflight']) + len(sends) + 1)     # the next free name (an empty gen left a gap)
            if mfile != mf(name):
                os.replace(mfile, mf(name))
                mfile = mf(name)
            sends.append((target, tests, gap, blob, name, mfile, k))
        lap('pick')
        # SEND-PARALLEL (11-09, engine): 16 sends one after another took 374 s of a 905 s step (each its own ssh to the box);
        # the batches of one gen group go side by side, then each answer is recorded in order as before. A failed or
        # unconfirmed send still stops the step, but the others of its group are kept: they did start.
        if len(sends) > 1 and not dry:
            with concurrent.futures.ThreadPoolExecutor(max_workers=len(sends)) as pool:
                outs = list(pool.map(lambda x: send(x[0], x[1], x[5], x[4], dry), sends))
        else:
            outs = [send(x[0], x[1], x[5], x[4], dry) for x in sends]
        beat()
        lap('send')
        for (target, tests, gap, blob, name, mfile, k), out in zip(sends, outs):
            held = not dry and out.startswith(UNCONFIRMED)     # the box may run it: its name and slot are held, never made again
            if dry or not (out.startswith('started') or held):
                msgs.append('%s: %s' % (name, out))
                stop = True
                continue
            st['inflight'].append(dict({'name': name, 'target': target, 'tests': tests, 'faults': k, 'jobs': batch_shape(target, k)[0],
                                        'mutants': mfile, **({'hours': BIG_HOURS} if target in BIG else {}),
                                        'pool': pool_of(mfile), 't': time.time(),
                                        'sent': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'sha': git('rev-parse', 'HEAD')[1]},
                                       **({'unconfirmed': True} if held else {}), **({'gap': True} if gap else {})))
            busy.add(target)
            if gap:
                st['files'].setdefault(target, {}).update(gap_blob=blob, gap_at=time.time(),
                                                          gap_kills=(_LIVE.get('kills') or {}).get(target, 0))  # GAP: once a blob (GAP-AGAIN: gap_at)
            else:
                st['files'].setdefault(target, {})['resent_at'] = time.time() + RESENT_H * 3600     # build 3: its next batch waits
            save(st)
            if held:
                msgs.append('%s: %s' % (name, out))
                stop = True
                continue
            msgs.append('%s sent: %d faults of %s%s' % (name, k, target, ' (gap: finds the lines no test runs)' if gap else ''))
    if not msgs:
        msgs.append('no batch: %d cards open (send under %d)' % (open_cards, low) if open_cards >= low else
                    'the job room is full (%d batch slots in flight of %d)' % (slots(), inflight) if slots() >= inflight else 'no file ready to send')
    lap('pick')
    return '; '.join(msgs + [why + ' [' + ', '.join('%s %.0f s' % kv for kv in sorted(tm.items(), key=lambda kv: -kv[1])) + ']'])


# ---------------------------------------------------------------------------------------------------- the supply loop
# 11-05 19:31Z: the step ran inside the orchestrator's cycle (1,031 s of a 1,450 s cycle), so a batch the runners finished in
# 15 minutes waited up to 35 minutes to be read, and the next one waited as long to be sent: 26-42 cards an hour while 94 of
# 100 seats had no card to take. Now `step` only reads the loop's new lines and starts the loop when none runs; the loop
# steps every LOOP_EVERY s for LOOP_MIN minutes (a new code of its own ends it; the next step starts it on the new code).
LOOP_PID = os.path.join(DIR, 'loop.pid')
LOOP_LOG = os.path.join(DIR, 'loop.log')
LOOP_SEEN = os.path.join(DIR, 'loop.seen')
LOOP_MIN = 360         # 11-07 17:3xZ (engine): at 60 the loop ended each hour and waited up to a whole orchestrator cycle for its
                       # restart (17:23Z: 6 cards open beside 43 working seats); it already ends on its own code change (code_stamp)
LOOP_EVERY = 90
ORCH_STOP = os.path.join(HOME, 'ORCH_STOP')
LOOP_CODE = ('tools/card_supply.py', 'tools/g2_mutants.py', 'tools/engine_cards.py', 'tools/fleet_inventory.py')
NEWS = ('sent', 'cards queued', 'ERR', 'failed', 'lost', 'snapshot', 'loop', 'overdue')


def loop_alive(pid_file=LOOP_PID):
    try:
        pid = int(open(pid_file, encoding='utf-8').read().split()[0])
        import psutil
        cmd = ' '.join(psutil.Process(pid).cmdline())
        return pid if 'card_supply' in cmd and ' loop' in cmd else 0
    except Exception:                                       # noqa: BLE001 (no file, no process, no psutil)
        return 0


def code_stamp(root=ROOT):
    out = []
    for f in LOOP_CODE:
        try:
            out.append(os.path.getmtime(os.path.join(root, *f.split('/'))))
        except OSError:
            out.append(0)
    return tuple(out)


def open_now():
    """(open cards on the kept runners, the files they name): queue tasks not yet closed (fleet_queue.read_all), each
    card's TARGET line"""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import fleet_queue as FQ
    from fleet_kept import KEPT
    queues, _d, _q, closed = FQ.read_all(list(KEPT))
    cards = [t for v in queues.values() for t in (v or {}).get('tasks') or [] if t.get('id') and t['id'] not in closed]
    targets = {m.group(1).strip() for t in cards for m in [re.search(r'^TARGET: *(\S+)', str(t.get('text') or ''), re.M)] if m}
    OPEN_LINES.clear()
    OPEN_LINES.update(card_lines(cards))
    return len(cards), targets


def card_lines(cards):
    """{target: the fault lines its open cards name (a kill card's MUTANT: line:col:..., or a past-3 card's
    `Keys: G2:file:line:col` list), or None when one of them names none}"""
    out = {}
    for c in cards:
        text = str(c.get('text') or '')
        m = re.search(r'^TARGET: *(\S+)', text, re.M)
        if not m:
            continue
        t, lines = m.group(1).strip(), {int(x) for x in re.findall(r'^MUTANT: *(\d+):', text, re.M)}
        # PAST3-LINES (11-13, opencode3): past3_card names its faults as `Keys: G2:<file>:<line>:<col>` mid-line and carries
        # no MUTANT line, so all 58 open cards read as cover cards and two of them froze the snapshot 21.5 h. Scoped to the
        # card's own TARGET: the card body's numbered code ("   409 | ...") is not a fault line.
        for seg in re.findall(r'(?:^|\s)Keys: *(.+)', text, re.M):
            for f, ln, _col in re.findall(r'([\w./\\-]+\.py):(\d+):(\d+)', seg):
                fk, tk = f.replace('\\', '/'), t.replace('\\', '/')
                if fk == tk or fk.endswith('/' + tk):        # the key's own file, never a name that merely ends the same
                    lines.add(int(ln))
        if not lines or (t in out and out[t] is None):
            out[t] = None
        else:
            out[t] = (out.get(t) or set()) | lines
    return out


def loop(minutes=LOOP_MIN, low=None, n=400, every=LOOP_EVERY, log_path=LOOP_LOG, pid_file=LOOP_PID, one=None):
    low = live_low() if low is None else low          # CARDS-FOLLOW-SEATS: two a live seat
    """a step every `every` s for `minutes`; one: a stand-in for (open_now, step) in the selftest"""
    os.makedirs(os.path.dirname(pid_file), exist_ok=True)
    other = loop_alive(pid_file)
    if other and other != os.getpid():
        print('card supply loop: another loop runs (pid %d)' % other)
        return 0
    open(pid_file, 'w', encoding='utf-8').write('%d\n' % os.getpid())
    born, end = code_stamp(), time.time() + minutes * 60

    def say(msg):
        with open(log_path, 'a', encoding='utf-8') as f:
            f.write('%s %s\n' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), msg))
    say('loop start pid %d for %d min' % (os.getpid(), minutes))
    why = 'its time is up'
    try:
        while time.time() < end:
            if os.path.exists(ORCH_STOP):
                why = 'ORCH_STOP'
                break
            if code_stamp() != born:
                why = 'its code changed'
                break
            t0 = time.time()
            try:
                if one is not None:
                    msg = one()
                else:
                    o, targets = open_now()
                    msg = 'open %d: %s' % (o, step(o, low, n, open_targets=targets))
                say('%s (%.0f s)' % (msg, time.time() - t0))
            except Exception as e:                          # noqa: BLE001 (one failed step never ends the loop)
                say('ERR step: %s' % str(e)[:200])
            while time.time() < min(end, t0 + every) and not os.path.exists(ORCH_STOP):
                time.sleep(min(5, max(0.01, every)))
    finally:
        say('loop end: %s' % why)
        if loop_alive(pid_file) in (0, os.getpid()):
            try:
                os.remove(pid_file)
            except OSError:
                pass
    if why == 'its code changed' and one is None:     # the rest of its time on the new code, not at the next cycle's step
        spawn(low, n)
    return 0


def news(log_path=LOOP_LOG, seen_path=LOOP_SEEN):
    """the loop's lines written since the last call that say something happened (a batch sent or read, an error)"""
    try:
        seen = int(open(seen_path, encoding='utf-8').read().strip() or 0)
    except (OSError, ValueError):
        seen = 0
    try:
        with open(log_path, 'rb') as f:
            f.seek(0, 2)
            size = f.tell()
            f.seek(seen if seen <= size else 0)
            body = f.read().decode('utf-8', 'replace')
            end = f.tell()
    except OSError:
        return []
    open(seen_path, 'w', encoding='utf-8').write(str(end))
    out = []
    for ln in body.splitlines():
        parts = [x.strip() for x in ln[21:].split('; ')]
        keep = [x for x in parts if any(w in x for w in NEWS)]
        if keep:
            out.append('%s %s' % (ln[11:16], '; '.join(keep)))
    return out


def spawn(low=None, n=400, start=None):
    low = live_low() if low is None else low          # CARDS-FOLLOW-SEATS: two a live seat, read here so the child gets a number
    """start a loop in the background (no window, its own process group, out of the caller's job when Windows allows)"""
    args = [sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), 'loop', '--low', str(low), '--max', str(n)]
    if start is not None:
        return start(args)
    os.makedirs(DIR, exist_ok=True)
    flags = (0x08000000 | 0x00000200) if os.name == 'nt' else 0
    out = open(os.path.join(DIR, 'loop.out'), 'a', encoding='utf-8')
    kw = dict(stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, cwd=ROOT, close_fds=True)
    try:
        return subprocess.Popen(args, creationflags=flags | (0x01000000 if os.name == 'nt' else 0), **kw).pid
    except OSError:
        return subprocess.Popen(args, creationflags=flags, **kw).pid


SILENT_MIN = 20         # 11-06: a loop whose log is this quiet is hung (04:58-05:38Z: pid alive, no line, 4 cards open)


def kick(low=None, n=400, start=None, pid_file=LOOP_PID, log_path=LOOP_LOG, seen_path=LOOP_SEEN, alive=None, stop=None, now=None,
         beat_path=None):
    """the orchestrator's step: the loop's news since the last kick, and the loop started when none runs, or when the one
    that runs has written no line for SILENT_MIN minutes (it is hung: stopped by its pid, then a new one starts)"""
    low = live_low() if low is None else low              # CARDS-FOLLOW-SEATS: two a live seat
    got = news(log_path, seen_path)
    pid = (alive or loop_alive)(pid_file)
    last = []
    for f in (log_path, beat_path or (LOOP_BEAT if log_path == LOOP_LOG else log_path + '.beat')):
        try:
            last.append(os.path.getmtime(f))
        except OSError:
            pass
    quiet = ((now or time.time()) - max(last)) / 60.0 if last else 0.0
    if pid and quiet >= SILENT_MIN:
        (stop or (lambda p: subprocess.run(['taskkill', '/T', '/F', '/PID', str(p)] if os.name == 'nt' else ['kill', str(p)],
                                           capture_output=True, **NOWIN)))(pid)
        state = 'loop pid %d silent %d min: stopped; loop started (pid %d)' % (pid, quiet, spawn(low, n, start))
    elif pid:
        state = 'loop pid %d runs' % pid
    else:
        state = 'loop started (pid %d)' % spawn(low, n, start)
    return '; '.join(got[-8:] + [state])


def status():
    st = load()
    fly = st.get('inflight') or ([st['current']] if st.get('current') else [])
    print('in flight: %s' % ('; '.join('%s %s (%d faults, sent %s)' % (c['name'], c['target'], c['faults'], c['sent']) for c in fly) or 'none'))
    for b in st.get('batches')[-10:]:
        print('  %s %s %s' % (b['name'], b['target'], b.get('failed') or ('stale (the snapshot moved; its faults are made again) %s'
                                                                         % b.get('done') if b.get('stale') else b.get('done'))))
    print('files done: %d, failed: %d' % tuple(sum(1 for v in st['files'].values() if v.get('state') == s) for s in ('done', 'failed')))
    return 0


def selftest():
    import tempfile
    n = [0, 0]
    global _APR_SEATS
    _save_seats, _APR_SEATS = _APR_SEATS, 40          # CARDS-FOLLOW-SEATS: no selftest case reads the room tables

    def t(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    d = tempfile.mkdtemp(prefix='supply_self_')
    BEAT_AT[0] = os.path.join(d, 'loop.beat')
    os.makedirs(os.path.join(d, 'tools'))
    os.makedirs(os.path.join(d, 'studies'))
    for p, s in {'tools/a.py': 'import b\nfrom studies import c\n' + 'x = 1\n' * 50, 'tools/b.py': 'import json\n', 'studies/c.py': 'import d\n',
                 'tools/d.py': '', 'tools/test_a.py': 'import a\n', 'tools/test_b_part.py': 'import b\n',
                 'studies/stage2_ab.py': 'y = 2\n', 'studies/test_stage2_ab.py': 'import stage2_ab\n'}.items():
        open(os.path.join(d, *p.split('/')), 'w').write(s)
    c = candidates(d)
    t(c[0] == ('studies/stage2_ab.py', 'studies/test_stage2_ab*.py'), 'a PRIORITY file comes first (%s)' % c[:1])
    t(batch_shape('engines/bull4life_backtest_alt_v1.py', 400) == (8, 170) and batch_shape('tools/x.py', 400) == (4, 60)
      and batch_shape('tools/x.py', 20) == (1, 60) and batch_shape('tools/x.py', 0) == (4, 60),
      'G4-ENGINE: the engine batch takes 8 jobs of 170 minutes; any other keeps SHARDS-BY-SIZE and 60')
    real_run = subprocess.run
    subprocess.run = lambda *a, **k: (_ for _ in ()).throw(subprocess.TimeoutExpired('gen', 300))
    try:
        t(gen('tools/card_supply.py', 'tools/test_card_supply*.py', 5, {'files': {}, 'batches': []}, os.path.join(d, 'g.json')) == -1,
          'GEN-SKIP: a gen past its time limit is a failed gen (-1), never a raise out of the step')
    finally:
        subprocess.run = real_run
    # ARGS-CAP: a long kit asks git for the whole tree once, never every path on one command line
    calls, real_git = [], globals()['git']
    globals()['git'] = lambda *a, **k: (calls.append(a), (0, 'x/a.py\nx/b.py\n'))[1]
    try:
        big = at_commit(['x/%s%d.py' % ('q' * 60, i) for i in range(300)] + ['x/a.py'], 'abc')
        small = at_commit(['x/a.py', 'x/c.py'], 'abc')
    finally:
        globals()['git'] = real_git
    t(big == ['x/a.py'] and calls[0] == ('ls-tree', '-r', '--name-only', 'abc') and small == ['x/a.py']
      and calls[1] == ('ls-tree', '-r', '--name-only', 'abc', '--', 'x/a.py', 'x/c.py'),
      'ARGS-CAP: 300 long kit paths ask git for the whole tree once; a short kit names its paths')
    # LINES-HOLD: an open kill card holds its changed file only when its own lines moved; a cover card always holds it
    texts = {('snap', 'tools/k.py'): 'a\nb\nc\nd\n', ('HEAD', 'tools/k.py'): 'a\nB\nc\nd\n'}
    sh = lambda commit, path: texts.get((commit, path))          # noqa: E731
    cl = card_lines([{'text': 'TARGET: tools/k.py\nMUTANT: 3:0:c:x\nMUTANT: 4:0:d:y\n'},
                     {'text': 'TARGET: tools/v.py\nMODE: cover\n'}, {'text': 'TARGET: tools/v.py\nMUTANT: 1:0:a:b\n'}])
    t(cl == {'tools/k.py': {3, 4}, 'tools/v.py': None} and lines_hold('tools/k.py', {3, 4}, sh)
      and not lines_hold('tools/k.py', {2, 3}, sh) and not lines_hold('tools/k.py', None, sh)
      and not lines_hold('tools/k.py', {9}, sh),
      'LINES-HOLD: kill lines that read the same at HEAD let the snapshot follow; a moved line, a cover card or a line past '
      'the end holds it')
    # PAST3-LINES (11-13, opencode3): past3_card names its faults in a `Keys: G2:file:line:col` list, mid-line - all 58 open
    # cards of 11-13 read as cover cards without this, and two of them froze the snapshot 21.5 h. The card body's numbered
    # code ("   7 | ...") must never count as a fault line, and another file's key in the same list is not this card's.
    pk = card_lines([{'text': '### c1 past TRY-3 at tools/p.py lines 7-9: write the one test\nboard: t_1\n'
                               'FLEET GOAL G3: these 2 faults each had THREE kill cards. Keys: G2:tools/p.py:9:8, '
                               'G2:tools/q.py:1:1\nThe code they sit in (today, numbered):\n   7 | def f():\n'
                               '   8 |     return 1\nTARGET: tools/p.py\n'}])
    t(pk == {'tools/p.py': {9}}, 'PAST3-LINES: a past-3 card names its fault lines in Keys: (scoped to its TARGET; the '
                                 'numbered code in its body is not a fault line) %r' % (pk,))
    # G4 MONEY-PATH: a money file whose tests go by another name is a candidate once such a test exists
    os.makedirs(os.path.join(d, 'engines'))
    open(os.path.join(d, 'engines', 'spot_backtest_alt_v1.py'), 'w').write('z = 3\n')
    no_test = 'engines/spot_backtest_alt_v1.py' not in dict(candidates(d))
    open(os.path.join(d, 'engines', 'test_spot_run.py'), 'w').write('import spot_backtest_alt_v1\n')
    t(no_test and dict(candidates(d)).get('engines/spot_backtest_alt_v1.py') == 'engines/test_spot_*.py',
      'G4: the spot engine is a candidate by its test_spot_* tests (MONEY_TESTS), and not before one exists')
    # 11-06: kit_for keeps the target's own imports when its tests fill deps()' 80-file cap (the plant: the old kit_for)
    import tempfile as _tf
    kr = _tf.mkdtemp(prefix='kitcap_')
    os.makedirs(os.path.join(kr, 'tools'))
    open(os.path.join(kr, 'tools', 'tgt.py'), 'w').write('import helper_own' + chr(10))
    open(os.path.join(kr, 'helper_own.py'), 'w').write('x = 1' + chr(10))
    for i in range(90):
        open(os.path.join(kr, 'tools', 'test_tgt_%02d.py' % i), 'w').write(('import tools.tgt' + chr(10) + 'import tools.m%02d' + chr(10)) % i)
        open(os.path.join(kr, 'tools', 'm%02d.py' % i), 'w').write('y = 2' + chr(10))
    every = lambda files, sha: list(files)                                       # noqa: E731 (the commit holds them all)
    kit_new, miss_new = kit_for('tools/tgt.py', 'tools/test_tgt_*.py', 'x', root=kr, at=every)
    tf = sorted('tools/test_tgt_%02d.py' % i for i in range(90))
    old_kit = every(deps(['tools/tgt.py'] + tf, root=kr), 'x')
    old_miss = [f for f in deps(['tools/tgt.py'], root=kr) if f not in set(old_kit) and not is_test(f)]
    __import__("shutil").rmtree(kr, ignore_errors=True)
    t(miss_new == [] and 'helper_own.py' in kit_new and old_miss == ['helper_own.py'],
      'a target with 90 tests keeps its own import in the kit (nothing reads missing); the old kit_for read helper_own.py '
      'as missing (%s / %s)' % (miss_new, old_miss))
    # 11-06: a done file is settled only on the code it was done on; the plant is the old rule (done for good)
    old_rule = lambda f, blob: (f or {}).get('state') in ('done', 'failed')     # noqa: E731
    t(settled({'state': 'done', 'blob': 'b1', 'wave': WAVE}, 'b1') and not settled({'state': 'done', 'blob': 'b1'}, 'b1')
      and not settled({'state': 'done', 'blob': 'b1', 'wave': 2}, 'b1') and settled({'state': 'done', 'blob': 'b1'}, 'b1', wave=2),
      'WAVE: a file done on an older wave of fault kinds is measured once more; done on this wave it is settled')
    cases = [({'state': 'done', 'blob': 'b1', 'wave': WAVE}, 'b1', True), ({'state': 'done', 'blob': 'b1'}, 'b2', False),
             ({'state': 'done'}, 'b2', False), ({'state': 'failed'}, 'b2', True), (None, 'b1', False),
             ({'state': 'done', 'blob': 'b1'}, '', False)]
    t(all(settled(f, b) == want for f, b, want in cases) and not all(old_rule(f, b) == want for f, b, want in cases)
      and bool(blob_of('tools/card_supply.py')),
      'a done file whose code changed (or done before blobs were kept) gives a next batch; the same code, or a failed file, '
      'does not; the old done-for-good rule fails this')
    # 11-06 review (skeptic): a candidate git does not track has no blob, so it is never settled and was measured again every
    # step; 9 of them spent the step's try budget (8) and the tracked file behind them never ran. The box runs at HEAD, so an
    # untracked file is skipped. The plant is the step as it was: the untracked files come first.
    _saved = {k: globals()[k] for k in ('candidates', 'blob_of', 'gen', 'load', 'save', 'ready', 'snap_same', 'kit_for', 'tests_for')}
    _gen_calls = []
    try:
        globals().update(candidates=lambda root=None: [('tools/untracked_%d.py' % i, 'tools/test_untracked_%d*.py' % i) for i in range(9)]
                         + [('tools/tracked.py', 'tools/test_tracked*.py')],
                         blob_of=lambda target: '' if 'untracked' in target else 'b1',
                         gen=lambda target, tests, n, st, out: _gen_calls.append(target) or 0,
                         load=lambda: {'files': {}, 'batches': [], 'inflight': []}, save=lambda st: None,
                         ready=lambda target: False, snap_same=lambda target: True,
                         kit_for=lambda target, tests, sha: ([], []), tests_for=lambda target, tests: tests)
        step(0, dry=True, inflight=14, starved=(False, False))
    finally:
        globals().update(_saved)
    t('tools/tracked.py' in _gen_calls and not [x for x in _gen_calls if 'untracked' in x],
      'a file git does not track is skipped: 9 untracked files ahead of a tracked one no longer use the step\'s tries (%s)' % _gen_calls)
    t(('tools/a.py', 'tools/test_a*.py') in c and ('tools/b.py', 'tools/test_b*.py') in c, 'test_b_part.py names tools/b.py')
    t([x for x, _ in c].index('tools/a.py') < [x for x, _ in c].index('tools/b.py'), 'the longer file comes first')
    t(deps(['tools/test_a.py'], d) == ['studies/c.py', 'tools/a.py', 'tools/b.py', 'tools/d.py', 'tools/test_a.py'],
      'the kit takes the imports, closed over theirs (%s)' % deps(['tools/test_a.py'], d))
    open(os.path.join(d, 'tools', 'test_other.py'), 'w').write('from tools import a\n')
    t(tests_for('tools/a.py', 'tools/test_a*.py', d) == 'tools/test_a*.py,tools/test_other.py', 'a test file that imports the target judges it too')
    # ALL-KILLS: 90 kill tests of a file all judge it (one glob, outside the 40 cap), and all 90 reach the kit (past the old 80)
    dk = tempfile.mkdtemp(prefix='allkills_')
    os.makedirs(os.path.join(dk, 'tools'))
    open(os.path.join(dk, 'tools', 'q.py'), 'w').write('X = 1\n')
    open(os.path.join(dk, 'tools', 'test_q.py'), 'w').write('import q\n')
    for i in range(90):
        open(os.path.join(dk, 'tools', 'test_kill_q_%d_g2.py' % i), 'w').write('import q\n')
    open(os.path.join(dk, 'tools', 'test_zz_other.py'), 'w').write('import q\n')
    _tk = tests_for('tools/q.py', 'tools/test_q*.py', dk)
    t(_tk == 'tools/test_q*.py,tools/test_kill_q_*.py,tools/test_zz_other.py', 'every kill test of a file judges it: %s' % _tk)
    _kk = kit_for('tools/q.py', _tk, 'x', root=dk, at=lambda fs, sha: fs)[0]
    t(len([f for f in _kk if f.startswith('tools/test_kill_q_')]) == 90, 'all 90 kill tests reach the kit (%d)' % len(_kk))
    s = box_script('abc123', 's001', ['studies/g2_mutants.json', 'tools/a.py'])
    t('git worktree add -q --detach /tmp/g2wt_s001 abc123' in s and "--files 'studies/g2_mutants.json,tools/a.py'" in s
      and '< /dev/null' in s and 'nice -n 19' in s and s.splitlines()[1] == 'echo begun $$',
      'the box script: its own pid first, a worktree at the commit, the faults copied, nice 19, no stdin')
    # ONE-CONNECT: the faults ride in the script; a real bash writes them byte for byte ($, backticks and quotes unexpanded)
    _fx = '{"mutants": [{"from": "$HOME `id` \'q\' \\\\n", "to": "pass"}]}\n'
    _fs = box_script('abc123', 's002', ['studies/g2_mutants.json'], faults=_fx)
    _fh = tempfile.mkdtemp(prefix='supply_fx_')
    os.makedirs(os.path.join(_fh, 'engine_loop', 'supply'))
    _bash = shutil.which('bash')
    # JOB-ONLY RED (11-12, engine 05:24Z): under the site_jobs environment PATH resolves bash to the WindowsApps WSL shim,
    # whose /root HOME cannot see a Windows temp dir - the same test was 81/81 in a shell and 80/81 in the job. Use Git's
    # own bash (a sibling of git.exe) and give it a POSIX HOME (/c/...), the only pair that can write the temp dir here.
    if _bash and os.name == 'nt' and 'windowsapps' in _bash.lower():
        _git = shutil.which('git')
        _cand = os.path.join(os.path.dirname(os.path.dirname(_git)), 'bin', 'bash.exe') if _git else ''
        _bash = _cand if _cand and os.path.exists(_cand) else None
    _home = _fh
    if os.name == 'nt' and len(_fh) > 1 and _fh[1] == ':':
        _home = '/' + _fh[0].lower() + _fh[2:].replace('\\\\', '/')
    if _bash:
        subprocess.run([_bash, '-s'], input=_fs.encode('utf-8'), env=dict(os.environ, HOME=_home), capture_output=True, timeout=60, **NOWIN)
        try:
            _got = open(os.path.join(_fh, 'engine_loop', 'supply', 's002_mutants.json'), encoding='utf-8').read()
        except OSError:
            _got = None
    else:
        _got = _fx
    t(_got == _fx and _fs.splitlines()[1] == 'echo begun $$' and _fs.index('s002_mutants.json <<') < _fs.index('cp ~/engine_loop'),
      'ONE-CONNECT: the box script writes the faults file itself, exactly, before it copies it into the worktree (%r)' % (_got,))
    t(poll.__doc__ and 'fetched' in poll.__doc__, 'poll names its answers')
    t(inflight_for(25, 12) == 10 and inflight_for(0, 12) == 17 and inflight_for(124, 12) == 2 and inflight_for(40, 12) == 7
      and inflight_for(50, 12) == 4, 'batches in flight follow the job room: 25 held -> 10, none -> 17 (68 free jobs / 4), 40 -> 7, a 124-job round -> 2')
    tp = os.path.join(d, 'tools', 'test_a.py')
    first = imports(tp)
    open(tp, 'w').write('import b\n')
    os.utime(tp, (time.time() + 5, time.time() + 5))
    t(first == {'a'} and imports(tp) == {'b'}, 'the import cache reads a test file again when it changes')
    t(inflight_gh(42, 2) == 11 and inflight_gh(60, 0) == 5 and inflight_gh(0, 1) == 21 and inflight_gh(50, 1) == 8
      and inflight_gh(80, 0) == 2, 'from GitHub: 42 jobs running, 2 in flight -> 11; 50 and 1 -> 8; at the room -> 2; an empty box -> 21 (1 + 80 / 4, under MAX_INFLIGHT 60)')
    t([shards_for(k) for k in (0, 15, 50, 51, 120, 121, 400)] == [1, 1, 1, 2, 2, 4, 4],
      'JOB-FILL: a batch of up to 50 faults takes 1 GitHub job, up to 120 takes 2, more takes 4')
    t(inflight_gh(40, 10, 2) == 30 and inflight_gh(40, 10, 1) == 50 and inflight_gh(40, 10) == 20,
      'JOB-FILL: 40 free jobs feed 20 more batches of 2 jobs, 40 of 1, 10 of 4')
    _gd = tempfile.mkdtemp(prefix='supply_gap_')
    _r1, _r2 = os.path.join(_gd, 'r1.json'), os.path.join(_gd, 'r2.json')
    json.dump({'tried': 50, 'survived': 7}, open(_r1, 'w'))
    json.dump({'tried': 50, 'survived': 9}, open(_r2, 'w'))
    _lg = live_gaps({'batches': [{'target': 'tools/a.py', 'result': _r1}, {'target': 'tools/a.py', 'result': _r2, 'gap': True},
                                 {'target': 'tools/b.py', 'result': _r1}]},
                    files=['tools/test_kill_a_12_g2_t3.py', 'tools/test_kill_a_14_1.py', 'tools/test_kill_a_40_7.py', 'tools/test_kill_b_3_g9.py'])
    _now = 1e9
    t(_lg == {'tools/a.py': 3, 'tools/b.py': 0}
      and gap_due({'gap_blob': 'x', 'gap_at': _now - 7 * 3600}, 'x', 3, _now) and not gap_due({'gap_blob': 'x', 'gap_at': _now - 3600}, 'x', 3, _now)
      and not gap_due({'gap_blob': 'x', 'gap_at': 0}, 'x', 0, _now) and gap_due({'gap_blob': 'old'}, 'x', 0, _now),
      'GAP-AGAIN: alive = survivors (gap batches not counted twice) less landed kill tests; a file with faults alive is '
      'measured again after %d h, a file with none only when its code changes (%s)' % (GAP_AGAIN_H, _lg))
    # REMEASURE-POOL: 3 old batches tried 900 (more than any one re-measure can), 60 survived. A re-measure of 400 of the
    # 1,000 faults now finds 2 alive: 2 x 1000 / 400 = 5 for the file, less the 1 kill landed since it was sent
    _pm, _pr = os.path.join(_gd, 'pm.json'), os.path.join(_gd, 'pr.json')
    json.dump({'pool': 1000, 'mutants': []}, open(_pm, 'w'))
    json.dump({'tried': 300, 'survived': 20}, open(_r1, 'w'))
    json.dump({'tried': 380, 'survived': 2}, open(_pr, 'w'))
    _pb = [{'target': 'tools/p.py', 'result': _r1} for _ in range(3)] + [
        {'target': 'tools/p.py', 'result': _pr, 'gap': True, 't': 5, 'faults': 400, 'mutants': _pm}]
    _pk = ['tools/test_kill_p_1_g2.py', 'tools/test_kill_p_2_1.py']
    _l1 = live_gaps({'batches': _pb, 'files': {'tools/p.py': {'gap_kills': 2}}}, files=_pk)
    _l2 = live_gaps({'batches': _pb, 'files': {'tools/p.py': {'gap_kills': 3}}}, files=_pk)
    _l3 = live_gaps({'batches': _pb, 'files': {}}, files=_pk)
    t(_l1 == {'tools/p.py': 4} and _l2 == {'tools/p.py': 5} and _l3 == {'tools/p.py': 5} and pool_alive(0, 354, _pm) == 0
      and pool_alive(3, 400, os.path.join(_gd, 'none.json')) is None,
      'REMEASURE-POOL: the newest re-measure scaled to its pool gives the alive count, less kills landed since (%s %s %s)' % (_l1, _l2, _l3))
    # KILL-FOLD Q2 (GOAL-W6, opencode1): live_gaps and kills_added_after count a fold's origins like their files
    import kill_fold as KF
    _fd = tempfile.mkdtemp(prefix='supply_fold_')
    os.makedirs(os.path.join(_fd, 'tools'))
    open(os.path.join(_fd, 'tools', 'q.py'), 'w').write('def f(x):\n    return x + 1\n')
    open(os.path.join(_fd, 'tools', 'test_kill_q_5_g2.py'), 'w').write('import q\n\n\ndef test_a():\n    assert q.f(4) == 5\n')
    open(os.path.join(_fd, 'tools', 'test_kill_q_9_3.py'), 'w').write('import q\n\n\ndef test_b():\n    assert q.f(8) == 9\n')
    _qr = os.path.join(_fd, 'r.json')
    json.dump({'tried': 6, 'survived': 6}, open(_qr, 'w'))
    _qs = {'batches': [{'target': 'tools/q.py', 'result': _qr}]}
    _qbefore = live_gaps(_qs, files=['tools/test_kill_q_5_g2.py', 'tools/test_kill_q_9_3.py'], root=_fd)
    KF.fold('q', _fd, rm=True)
    _qafter = live_gaps(_qs, files=['tools/test_kill_q_fold.py'], root=_fd)
    t(_qbefore == _qafter == {'tools/q.py': 3}, "KILL-FOLD: live_gaps counts a fold's origins like their files (%s vs %s)" % (_qbefore, _qafter))
    _qadd = kills_added_after({'tools/q.py': 100}, log_text='@150\ntools/test_kill_q_fold.py', root=_fd)
    t(_qadd == {'tools/q.py': 3}, "KILL-FOLD: a fold added in the log counts its origins at that commit (%s)" % _qadd)
    open(os.path.join(_fd, 'tools', 'test_kill_q_fold.py'), 'w').write('KILLS = make()\n')
    t(live_gaps(_qs, files=['tools/test_kill_q_fold.py'], root=_fd) == {'tools/q.py': 6},
      "KILL-FOLD: a fold whose KILLS is not a literal adds nothing and raises nothing")
    shutil.rmtree(_fd, ignore_errors=True)
    _ka = kills_added_after({'tools/a.py': 100, 'tools/b.py': 100}, log_text=chr(10).join([
        '@50', 'tools/test_kill_a_1_g4.py', '@150', 'tools/test_kill_a_9_g3_t2.py', 'tools/test_kill_b_2_7.py', 'studies/test_kill_c_1_g2.py']))
    t(_ka == {'tools/a.py': 3, 'tools/b.py': 1}, 'LANDED-GAP backfill: only the kill tests added after the last re-measure of a file count (%s)' % _ka)
    _big = next(iter(BIG))
    t(big_gap_due(_big, {}, 5, _now) and not big_gap_due(_big, {'gap_at': _now - 3600}, 5, _now)
      and big_gap_due(_big, {'gap_at': _now - (BIG_GAP_H + 1) * 3600}, 5, _now) and not big_gap_due(_big, {}, 0, _now)
      and not big_gap_due('tools/x.py', {}, 5, _now),
      'BIG-GAP: a big file with faults alive is re-measured (never one: now; then every BIG_GAP_H); a small file waits for done')
    t(fresh_held(_big, BIG_FRESH_ALIVE_MAX + 1) and not fresh_held(_big, BIG_FRESH_ALIVE_MAX)
      and not fresh_held('tools/x.py', 10 ** 6),
      'FRESH-HOLD fallback: with no rates readable a big file over BIG_FRESH_ALIVE_MAX alive still gets no fresh batch; a small file never')
    t(queue_starved(5, seats=10) == (True, True) and queue_starved(10, seats=10) == (False, True)
      and queue_starved(5, seats=None) == (False, False),
      'plant GAP-DRAIN reader: 5 open cards under 10 free seats is starved, 10 is not, and no reading is not a drain')
    t(gap_due({'gap_blob': 'x', 'gap_at': _now - 60}, 'x', 3, _now, starved=True, seats_read=True)
      and not gap_due({'gap_blob': 'x', 'gap_at': _now - 7 * 3600}, 'x', 3, _now, starved=False, seats_read=True)
      and big_gap_due(_big, {'gap_at': _now - 60}, 5, _now, starved=True, seats_read=True)
      and not big_gap_due(_big, {'gap_at': _now - 13 * 3600}, 5, _now, starved=False, seats_read=True),
      'plant GAP-DRAIN: a drained queue re-measures 60 s after its last one (the 2 h clock would refuse), and with the seats '
      'read NO drain means no re-measure even 13 h on (the old clocks stand only blind)')
    t(fresh_held(_big, 50, 90.0, 40.0) and not fresh_held(_big, 400, 10.0, 80.0)
      and not fresh_held('tools/x.py', 900, 90.0, 1.0),
      'plant FRESH-RATE: made 90/h against landed 40/h HOLDS at only 50 alive (the old 200 bar would send); the fleet '
      'out-killing the maker sends even at 400 alive (the old bar would hold); a small file is never held')
    # FRESH-RATE-EQUAL (FREE-PLANTS 11-21, M8 of forge's mutate run t_2611171227460c6c42): made == landed is a file whose
    # survivors do not grow, so it is NOT held; the mutant '>=' held it (40 made/h against 40 landed/h, 0 alive)
    t(fresh_held(_big, 0, 40.0, 40.0) is False and fresh_held(_big, 0, 41.0, 40.0) is True,
      'plant FRESH-RATE-EQUAL: survivors made at the very rate kills land (40/h vs 40/h) send the big file; 41/h vs 40/h holds it')
    _fr = fresh_rates(_big, {'gap_at': _now - 2 * 3600, 'gap_kills': 10}, 34, {_big: (_now - 3600, 40)}, _now)
    t(_fr[0] is not None and _fr[1] is not None and abs(_fr[0] - 40.0) < 0.1 and abs(_fr[1] - 12.0) < 0.1
      and fresh_rates(_big, {}, None, {}, _now) == (None, None),
      'FRESH-RATE math: one 40-survivor batch an hour old reads 40 made/h; 24 kill tests since a re-measure 2 h ago read '
      '12 landed/h; no records, both sides blind (the fallback holds)')
    t(gap_due({'gap_blob': 'x', 'gap_at': _now - 3600, 'gap_kills': 2}, 'x', 3, _now, kills=3)
      and not gap_due({'gap_blob': 'x', 'gap_at': _now - 600, 'gap_kills': 2}, 'x', 3, _now, kills=3)
      and not gap_due({'gap_blob': 'x', 'gap_at': _now - 3600, 'gap_kills': 3}, 'x', 3, _now, kills=3)
      and not gap_due({'gap_blob': 'x', 'gap_at': _now - 3600, 'gap_kills': 2}, 'x', 0, _now, kills=3),
      'LANDED-GAP: a new kill test in the repo re-measures a file with faults alive after %.1f h, not after %d h; no new test, '
      'too soon, or no fault alive: not due' % (GAP_LANDED_MIN_H, GAP_AGAIN_H))
    t(JOB_ROOM == 80 and MAX_INFLIGHT == 60 and SUPPLY_LOW == 200 and inflight_for(40, 12) == 7 and inflight_gh(50, 1) == 8 and inflight_gh(58, 0) == 5
      and inflight_gh(0, 7) == 27 and inflight_gh(0, 30) == 50 and inflight_gh(0, 50) == 60,
      'the job room is GitHub\'s 80 slots ("no caps", 11-05; 70 left 3 batches on 11-07), up to MAX_INFLIGHT (60): 40 held -> 7 and 50 on GitHub -> 8')
    t(gh_jobs(lambda: [], now=1.0) is None and gh_jobs(lambda: [{'running': 30, 'queued': 2}, {'running': 10}], now=2.0) == 42,
      'GitHub jobs: running plus queued over both accounts; no run at all is unread, never a free box')
    # 11-06 (engine, build 2): a batch sent after the jobs count was read is not in that count yet, so it adds its 4 jobs.
    # The plant is job_room as it was, which read the count alone.
    _gh_at, _gh_v, _gh_fn = _GH['at'], _GH['v'], gh_jobs
    try:
        globals()['gh_jobs'] = lambda collect=None, now=None: 40
        _GH.update(at=time.time() - 100, v=40)
        _GH.pop('ours', None)
        unseen_k = job_room(1, sent=[{'t': time.time()}])[0]        # 44 jobs: (80-44)//4 = 9, so 1 + 9 = 10
        _GH.pop('ours', None)
        seen_k = job_room(1, sent=[{'t': time.time() - 200}])[0]    # started before the read: already in the 40, so 1 + 10 = 11
        # OWN-JOBS: the read saw two batches of 4 jobs; one has ended since, so its 4 jobs are free: 36 -> 1 + 11 = 12
        _GH.pop('ours', None)
        b1, b2 = {'t': time.time() - 200, 'jobs': 4}, {'t': time.time() - 300, 'jobs': 4}
        job_room(2, sent=[b1, b2])
        freed_k = job_room(1, sent=[b2])[0]
        # a small batch sent after the read adds its own 1 job, not 4: 40 - 8 + 4 + 4 + 1 = 41; JOB-FILL: 3 jobs a batch
        # (the mean of 4, 4, 1) -> (80-41)//3 = 13, 3 + 13 = 16
        small_k = job_room(3, sent=[b1, b2, {'t': time.time(), 'jobs': 1}])[0]
    except Exception as e:                                          # noqa: BLE001
        unseen_k, seen_k, freed_k, small_k = repr(e), None, None, None
    finally:
        globals()['gh_jobs'] = _gh_fn
        _GH.update(at=_gh_at, v=_gh_v)
        _GH.pop('ours', None)
    t(freed_k == 12 and small_k == 16, 'OWN-JOBS: a batch that ended since the GitHub read frees its jobs; one sent since adds its own job count (%s / %s)' % (freed_k, small_k))
    t(unseen_k == 10 and seen_k == 11,
      'build 2: a batch sent after the GitHub count was read adds its 4 jobs (10 in flight; a batch the count saw gives 11): %s / %s' % (unseen_k, seen_k))
    # OWN-JOBS-FLOOR (FREE-PLANTS 11-21, M9 of forge's mutate run t_2611171227460c6c42): the read counted 12 jobs, but our
    # own batches on record sum to 40 (a count older than they are, or batch records with no 'jobs', read as 4 each). The
    # others' share is max(0, 12 - 40) = 0, never -28: 0 + 10 batches x 4 = 40 jobs, so (80 - 40) // 4 = 10 in flight.
    # Without the floor the step read 12 jobs and kept 17 batches (68 jobs on top of the 12 GitHub runs: past the 80).
    _gh_at, _gh_v, _gh_fn = _GH['at'], _GH['v'], gh_jobs
    try:
        globals()['gh_jobs'] = lambda collect=None, now=None: 12
        _GH.update(at=0.0, v=12, ours=40)
        _floor = job_room(0, sent=[{'name': 's%d' % i, 't': 0} for i in range(10)])
    except Exception as e:                                          # noqa: BLE001
        _floor = (repr(e), '')
    finally:
        globals()['gh_jobs'] = _gh_fn
        _GH.update(at=_gh_at, v=_gh_v)
        _GH.pop('ours', None)
    t(_floor == (10, 'GitHub runs 40 jobs (room 80): 10 in flight'),
      'plant OWN-JOBS-FLOOR: a GitHub count below our own jobs is no spare room: 10 batches in flight, not 17 (%s)' % (_floor,))
    # 11-06 (engine, build 3): a file that sent a batch waits RESENT_H hours before its next one (resent_at). The plant is step
    # as it was, which sent the same file again at once. No fault identity changes.
    _saved2 = {k: globals()[k] for k in ('candidates', 'blob_of', 'gen', 'load', 'save', 'ready', 'snap_same', 'kit_for', 'tests_for',
                                          'send', 'follow_head', 'g1_due')}
    _head_blobs = head_blobs
    _gen2, _sent2 = [], []
    _st_wait = {'files': {'tools/tracked.py': {'resent_at': time.time() + 3600}}, 'batches': [], 'inflight': []}
    _st_new = {'files': {}, 'batches': [], 'inflight': []}
    _cands = [('tools/tracked.py', 'tools/test_tracked*.py'), ('tools/fresh.py', 'tools/test_fresh*.py')]
    try:
        globals().update(candidates=lambda root=None: list(_cands), blob_of=lambda target: 'b1',
                         gen=lambda target, tests, n, st, out: _gen2.append(target) or 3, save=lambda st: None,
                         ready=lambda target: False, snap_same=lambda target: True, kit_for=lambda target, tests, sha: ([], []),
                         tests_for=lambda target, tests: tests, follow_head=lambda st, open_cards, open_targets: None,
                         g1_due=lambda st, behind: 'no', send=lambda target, tests, mfile, name, dry: _sent2.append(target) or 'started')
        globals()['load'] = lambda: _st_wait
        step(0, inflight=1, starved=(False, False))      # one slot: the fresh file takes it, the waiting one (listed first) does not
        _one = list(_sent2)
        _cands[1:] = []
        _st_wait['inflight'] = []
        step(0, inflight=1, starved=(False, False))      # no fresh file left: the waiting one is sent, not left idle (11-08)
        _two = list(_sent2)
        globals()['load'] = lambda: _st_new
        step(0, inflight=1, starved=(False, False))
    finally:
        globals().update(_saved2)
    # GAP (11-08): a done file gets one gap batch at its blob (gen with gap, no skip), and none again on the same blob
    _gaps, _gsent = [], []
    _st_gap = {'files': {'tools/done.py': {'state': 'done', 'blob': 'b1', 'wave': WAVE}}, 'batches': [], 'inflight': []}
    try:
        globals().update(candidates=lambda root=None: [('tools/done.py', 'tools/test_done*.py')], blob_of=lambda target: 'b1',
                         head_blobs=lambda: {'tools/done.py': 'b1'},
                         gen=lambda target, tests, n, st, out, gap=False: _gaps.append((target, gap)) or 5, save=lambda st: None,
                         ready=lambda target: False, snap_same=lambda target: True, kit_for=lambda target, tests, sha: ([], []),
                         tests_for=lambda target, tests: tests, follow_head=lambda st, open_cards, open_targets: None,
                         g1_due=lambda st, behind: 'no', send=lambda target, tests, mfile, name, dry: _gsent.append(target) or 'started',
                         load=lambda: _st_gap)
        step(0, inflight=4, starved=(False, False))
        _st_gap['inflight'] = []
        step(0, inflight=4, starved=(False, False))      # blind: none again on the same blob (the 11-08 rule, unchanged)
        _blind, _bsent = list(_gaps), list(_gsent)
        _st_gap['inflight'] = []
        _st_gap['batches'].append({'target': 'tools/done.py', 'result': {'tried': 50, 'survived': 9}})
        _LIVE['at'] = 0.0                                  # the step's live read must see the injected survivors, not the 10-min cache
        step(0, inflight=4, starved=(True, True))          # GAP-DRAIN at the step: the drained queue re-measures the same blob
        _drained = list(_gaps)
    finally:
        globals().update(_saved2)
        globals()['head_blobs'] = _head_blobs
    # RESTART-BEHIND (11-08): only an idle window that started before the publish restarts, at most once in RESTART_EVERY
    _rb, _save0 = [], globals()['save']
    globals()['save'] = lambda st: None
    try:
        _rst = {'snap_pub': {'files': ['tools/a.py'], 'at': 100.0}}
        _tabs = {'room-r3': {'agents': [{'state': 'working'}]}, 'room-r5': {'agents': [{'state': 'waiting'}]},
                 'room-r4': {'agents': [{'state': 'waiting'}]}}
        r1 = restart_behind(_rst, {'3': 50.0, '4': 150.0, '5': 60.0}, _tabs.get, _rb.append, now=10000.0)
        r2 = restart_behind(_rst, {'3': 50.0, '5': 60.0}, _tabs.get, _rb.append, now=10500.0)
        r3 = restart_behind({'snap_pub': {'files': []}}, {'5': 60.0}, _tabs.get, _rb.append, now=90000.0)
    finally:
        globals()['save'] = _save0
    t(r1.startswith('restarted 1 idle') and len(_rb) == 1 and 'runners=5' in _rb[0] and r2 == '' and r3 == '',
      'RESTART-BEHIND: an idle window older than the snapshot restarts; a working or newer one does not; once in 30 min (%s)' % r1)
    # GEN-PARALLEL (11-08): three files, one empty gen: three gens in one round, two sends, names with no hole
    _pg, _ps, _pdir = [], [], tempfile.mkdtemp()
    _st_par = {'files': {}, 'batches': [], 'inflight': []}
    _dir0 = globals()['DIR']

    def _pgen(target, tests, n, st, out, gap=False):
        _pg.append(target)
        open(out, 'w').write('{}')
        return 0 if target == 'tools/b.py' else 7
    try:
        globals().update(candidates=lambda root=None: [('tools/a.py', 'x'), ('tools/b.py', 'x'), ('tools/c.py', 'x')], blob_of=lambda target: 'b1',
                         head_blobs=lambda: {}, gen=_pgen, save=lambda st: None, DIR=_pdir,
                         ready=lambda target: False, snap_same=lambda target: True, kit_for=lambda target, tests, sha: ([], []),
                         tests_for=lambda target, tests: tests, follow_head=lambda st, open_cards, open_targets: None,
                         g1_due=lambda st, behind: 'no', send=lambda target, tests, mfile, name, dry: _ps.append((name, os.path.basename(mfile))) or 'started',
                         load=lambda: _st_par)
        step(0, inflight=4, starved=(False, False))
    finally:
        globals().update(_saved2)
        globals().update(head_blobs=_head_blobs, DIR=_dir0)
    t(sorted(_pg) == ['tools/a.py', 'tools/b.py', 'tools/c.py'] and _ps == [('s001', 's001_mutants.json'), ('s002', 's002_mutants.json')],
      'GEN-PARALLEL: the gens of one round run together; an empty one leaves no hole in the batch names (%s / %s)' % (_pg, _ps))
    t(_blind == [('tools/done.py', True)] and _bsent == ['tools/done.py']
      and _st_gap['files']['tools/done.py'].get('gap_blob') == 'b1'
      and len(_drained) == 2 and _drained[1] == ('tools/done.py', True),
      'GAP: a done file is sent once as a gap batch (no skip list) and not again on the same blob while the queue is not '
      'drained - a DRAINED queue (planted) re-measures it at once (%s / %s / %s)' % (_blind, _bsent, _drained))
    t(_one == ['tools/fresh.py'] and _two == ['tools/fresh.py', 'tools/tracked.py']
      and _st_new['files']['tools/tracked.py'].get('resent_at', 0) > time.time() + 23 * 3600,
      'build 3: a file that sent a batch within 24 h goes after the fresh files, and is sent when no fresh file is left; '
      'the send sets its resent_at (%s / %s)' % (_one, _two))
    lp, pf, sp = os.path.join(d, 'loop.log'), os.path.join(d, 'loop.pid'), os.path.join(d, 'loop.seen')
    said = iter(['open 3: s013 sent: 400 faults of tools/x.py; GitHub runs 40 jobs (room 70): 6 in flight',
                 'open 9: s013 on the runners (tools/x.py, 400 faults, 5 min); GitHub runs 44 jobs (room 70): 6 in flight'])
    last = ['']

    def one():
        last[0] = next(said, last[0])
        return last[0]
    # SELFTEST-STOP-FILE (engine 11-17): the loop also ends on ORCH_STOP, and the LIVE ~/B4L/agents/engine/ORCH_STOP (written
    # 11-14, the orchestrator stopped on purpose) ended this planted loop at once: 91/93 on every machine that has it, and a
    # RED for every branch the lander checks through card_supply's importers. The planted loop reads a stop file of its own.
    _stop0 = ORCH_STOP
    globals()['ORCH_STOP'] = os.path.join(d, 'ORCH_STOP')
    try:
        loop(0.0005, every=0.01, log_path=lp, pid_file=pf, one=one)
    finally:
        globals()['ORCH_STOP'] = _stop0
    body = open(lp, encoding='utf-8').read()
    t('loop start pid' in body and 'loop end: its time is up' in body and not os.path.exists(pf), 'the loop logs its steps and lets its pid go')
    got = news(lp, sp)
    t(len(got) == 3 and 's013 sent: 400 faults of tools/x.py' in got[1] and not any('on the runners' in g for g in got) and news(lp, sp) == [],
      'news: a sent batch and the loop start and end, once; a batch still running is not news (%s)' % got)
    k = kick(start=lambda args: 4242, pid_file=pf, log_path=lp, seen_path=sp)
    t(k == 'loop started (pid 4242)', 'a step with no loop running starts one and returns at once (%s)' % k)
    stopped = []                                          # 11-06: a live loop whose log is quiet for SILENT_MIN is hung
    mt = os.path.getmtime(lp)
    k = kick(start=lambda args: 4343, pid_file=pf, log_path=lp, seen_path=sp, alive=lambda f: 77, stop=stopped.append,
             now=mt + 60 * SILENT_MIN + 5)
    k2 = kick(start=lambda args: 4444, pid_file=pf, log_path=lp, seen_path=sp, alive=lambda f: 77, stop=stopped.append,
              now=mt + 60)
    t(stopped == [77] and 'silent' in k and 'pid 4343' in k and k2.endswith('loop pid 77 runs'),
      'a hung loop (alive, its log quiet %d min) is stopped and a new one starts; a recent line keeps it (%s | %s)' % (SILENT_MIN, k, k2))
    bp = lp + '.beat'                                     # 11-07: a long step that beats is working, not hung
    beat(bp)
    os.utime(bp, (mt + 60 * SILENT_MIN, mt + 60 * SILENT_MIN))
    k3 = kick(start=lambda args: 4545, pid_file=pf, log_path=lp, seen_path=sp, alive=lambda f: 77, stop=stopped.append,
              now=mt + 60 * SILENT_MIN + 5, beat_path=bp)
    k4 = kick(start=lambda args: 4646, pid_file=pf, log_path=lp, seen_path=sp, alive=lambda f: 77, stop=stopped.append,
              now=mt + 120 * SILENT_MIN, beat_path=bp)
    t(k3.endswith('loop pid 77 runs') and 'silent' in k4 and stopped == [77, 77],
      'a loop whose log is quiet but whose step beat a minute ago runs on; log and beat both quiet stop it (%s | %s)' % (k3, k4))
    fly = [{'target': 'tools/b.py'}]
    t(may_publish(3, {'tools/x.py'}, fly, {'engines/e.py', 'tools/y.py'}) and not may_publish(3, {'tools/y.py'}, fly, {'tools/y.py'})
      and not may_publish(0, set(), fly, {'tools/b.py'}) and not may_publish(1, None, [], set()) and may_publish(0, None, [], None),
      'a new snapshot may go when no open card and no batch in flight is on a file it changes (cards unread: none open)')
    # PAST3-LINES (11-13, opencode3): a card that NAMES its lines does not freeze the snapshot - same lines means the same
    # fault at HEAD (engine's rule), moved lines cannot be honoured there and the re-measure re-cards them. A cover card
    # (names no line at all) still holds it. The plant: two money files' past-3 cards held it 21.5 h.
    _ol, _lh = dict(OPEN_LINES), globals()['lines_hold']
    try:
        OPEN_LINES.clear()
        OPEN_LINES['tools/n.py'] = {3}                  # names a line that moved at HEAD
        OPEN_LINES['tools/c.py'] = None                 # a cover card
        globals()['lines_hold'] = lambda t, lines, show=None: False
        why = {}
        pub_named = may_publish(0, {'tools/n.py'}, [], {'tools/n.py'}, why)
        pub_cover = may_publish(0, {'tools/c.py'}, [], {'tools/c.py'}) or may_publish(0, {'tools/n.py', 'tools/c.py'}, [],
                                                                                       {'tools/c.py'})
        t(pub_named and why.get('stale') == ['tools/n.py'] and not pub_cover,
          'PAST3-LINES: a card that names its lines does not freeze the snapshot (moved lines are re-carded at HEAD); '
          'a cover card still holds it')
    finally:
        globals()['lines_hold'] = _lh
        OPEN_LINES.clear()
        OPEN_LINES.update(_ol)
    sp = {'snap_pub': {'at': 100.0, 'files': ['engines/e.py']}}
    t(snap_behind(sp, {'3': 50.0, '4': 150.0}) == {'engines/e.py'} and snap_behind(sp, None) == {'engines/e.py'}
      and snap_behind(sp, {'3': 120.0, '4': 150.0}) == set() and snap_behind(sp, {'3': 50.0}) == set(),
      'a changed file waits until every running window started after the snapshot, then for good')
    tabs = {'room-r%s' % r: {'state': 'running', 'run': str(900 + int(r))} for r in __import__('fleet_kept').KEPT}
    ws = window_starts(lambda slug: tabs.get(slug), [{'databaseId': 900 + int(r), 'createdAt': '2026-11-05T19:00:00Z'} for r in __import__('fleet_kept').KEPT])
    t(ws and all(abs(v - 1793905200.0) < 1 for v in ws.values()) and window_starts(lambda slug: tabs.get(slug), []) is None,
      'window starts: each running table run dated by GitHub (UTC); a run GitHub does not list is unread')
    t(g1_due({}, set(), ('old', 'new', 'new')) == '' and g1_due({}, set(), ('new', 'new', 'new')) == 'the measure holds this engine'
      and g1_due({}, set(), ('old', 'old', 'new')).startswith("the agents' snapshot") and g1_due({'g1_at': time.time()}, set(), ('a', 'b', 'b'))
      and g1_due({'inflight': [{'kind': 'g1'}]}, set(), ('a', 'b', 'b')) == 'a G1 measure is on the runners',
      'G1 is measured again when HEAD changed the engine and the snapshot holds it, once, at most every 6 h')
    gs = box_script('abc', 's020', ['studies/g1_coverage.py', 'engines/*.py'], 8, 'studies/g1_coverage.py', 300)
    t('--script studies/g1_coverage.py --shards 8' in gs and '--timeout 300' in gs and 'g2_mutants.json' not in gs,
      'the G1 box script: its own study, 8 shards, 300 min, no faults file')
    global STATE
    keep_state, STATE = STATE, os.path.join(d, 'state.json')
    try:
        fs = {'inflight': [{'target': 'tools/b.py'}]}
        r1 = follow_head(fs, 2, {'tools/x.py'}, {'engines/e.py', 'tools/b.py', 'data.jsonl'}, lambda: 'published')
        fs2 = {'inflight': [{'target': 'tools/b.py'}]}
        r2 = follow_head(fs2, 2, {'tools/x.py'}, {'engines/e.py', 'data.jsonl'}, lambda: 'published')
        r3 = follow_head(fs2, 2, {'tools/x.py'}, {'engines/f.py'}, lambda: 'published')
    finally:
        STATE = keep_state
    t(r1 == '' and r2.startswith("the agents' snapshot follows HEAD (1 .py files") and fs2['snap_pub']['files'] == ['engines/e.py']
      and r3 == '', 'the snapshot follows HEAD unless a batch in flight is on a changed file; once an hour (%r %r %r)' % (r1, r2, r3))
    # SUPPLY-SPEED (11-06): eight finished batches cost ONE ssh for their polls (a connect was 5-7 s), and the cards still
    # come one at a time, in the same order. The plant is today's code: one poll per batch, eight connects.
    _save = {k: globals()[k] for k in ('ssh', 'scp', 'DIR')}
    _calls = []
    _sd = tempfile.mkdtemp(prefix='supply_many_')
    _box = '\n'.join(sum([['===BATCH:s%03d===' % i, 'BOX_OK', 'LAST:fetched 2 shard(s) of study run 9'] for i in range(1, 9)], []))
    try:
        globals()['DIR'] = _sd
        globals()['ssh'] = lambda cmd, timeout=120, inp=None: (_calls.append(cmd), (0, _box))[1]
        globals()['scp'] = lambda src, dst, timeout=120: 0
        curs = [{'name': 's%03d' % i, 't': time.time()} for i in range(1, 9)]
        _inps = []
        globals()['ssh'] = lambda cmd, timeout=120, inp=None: (_calls.append(cmd), _inps.append(inp or ''), (0, _box))[2]
        got = poll_many(curs)
        t(len(_calls[0]) < 100 and all(poll_cmd(c['name']) in _inps[0] for c in curs),
          'the polls of every batch go in on stdin, never on the command line (10 batches cut the line at ~9,500 characters)')
        globals()['ssh'] = lambda cmd, timeout=120, inp=None: (_calls.append(cmd), (0, _box))[1]
        t(len(_calls) == 1 and all(v == 'fetched 9' for v in got.values()),
          'POLLS-ONE-SSH: 8 batches are polled in one ssh and every answer is read (%d connect(s))' % len(_calls))
        _calls.clear()
        old = [poll(c) for c in curs]
        t(len(_calls) == 8 and old == [got[c['name']] for c in curs],
          'the old way (a poll per batch) makes 8 connects and reads the same answers - the plant this check reddens (%d)' % len(_calls))
        # the cards: one add_kills per finished batch, in the same order, after the files are home (parallel moves files only)
        import engine_cards as _EC
        _ek = _EC.add_kills
        _ff = globals()['fetch_files']
        added = []
        try:
            _EC.add_kills = lambda dry=False, result=None, mlist=None: added.append((os.path.basename(result), os.path.basename(mlist))) or 1
            globals()['fetch_files'] = lambda cur, dry=False: ''
            for c in curs:
                open(os.path.join(_sd, '%s_result.json' % c['name']), 'w').write('{"survived": [], "tried": 2}')
                open(os.path.join(_sd, '%s_mutants.json' % c['name']), 'w').write('{}')
                c.update(run='9', mutants=os.path.join(_sd, '%s_mutants.json' % c['name']))
                collect(c, '9', {'files': {}, 'batches': [], 'inflight': []}, dry=True)
            t(added == [('s%03d_result.json' % i, 's%03d_mutants.json' % i) for i in range(1, 9)],
              'the same cards: one add_kills per batch, in flight order (%s)' % (added[:2],))
        finally:
            _EC.add_kills = _ek
            globals()['fetch_files'] = _ff
    finally:
        globals().update(_save)
        __import__('shutil').rmtree(_sd, ignore_errors=True)
    selftest_robust(t, d)
    # MONEY-REMEASURE (engine 11-13 09:25Z): a test landed under ANY name counts for its target since its last measure - the
    # past-3 cards land one test per function under their own file name, which a kill_rx-only count never saw.
    t(tests_added_after({'tools/card_supply.py': 1000.0}, log_text='@1010\ntools/test_card_supply_landed.py\n')
      == {'tools/card_supply.py': 1},
      'MONEY-REMEASURE: a test added after the gap counts for its target, whatever its name')
    t(tests_added_after({'tools/card_supply.py': 1000.0}, log_text='@900\ntools/test_card_supply_old.py\n') == {}
      and tests_added_after({}) == {},
      'MONEY-REMEASURE: a test added BEFORE the gap does not count, and no gap dates means nothing counts')
    # CARDS-FOLLOW-SEATS (engine 11-13): the open-card level follows the LIVE seats - two a seat - and never falls below
    # the floor. The brief's own plant: 40 seats with 10 cards open ask for at least 70 more (2 * 40 - 10).
    t(supply_low(40) == 80 and supply_low(40) - 10 >= 70,
      'CARDS-FOLLOW-SEATS: 40 live seats ask for 80 open cards, so 10 open leaves an ask of 70')
    t(supply_low(96) == 192 and supply_low(0) == 0 and supply_low(None) == SUPPLY_LOW,
      'CARDS-FOLLOW-SEATS: 96 seats ask for 192, no live seat asks for nothing, and no seat reading keeps the SUPPLY_LOW floor')
    t(live_low() == 80 and live_seats_now() == 40,
      'CARDS-FOLLOW-SEATS: the run reads the live seats (40 planted) and steps under 80, not the old 200 constant')
    _APR_SEATS = _save_seats
    print('card_supply selftest: %d/%d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


def selftest_robust(t, d):
    """review 11-05 (card_path_review_1105 SUPPLY): an ssh blip, a dead box job, a merge that keeps failing and a snapshot
    that moved during a batch. The box is a stand-in that answers the very command poll sends (its grep pattern, its
    marker and pid lines), so the cases read the same box whichever command is asked."""
    import types
    g = globals()
    keep = {k: g.get(k) for k in ('ssh', 'collect', 'snap_holds', 'DIR', 'OLD_BATCHES', 'subprocess', 'ROOT', 'git', 'STATE',
                                  'candidates', 'ready', 'snap_same', 'tests_for', 'kit_for', 'gen', 'follow_head', 'g1_due')}
    T = 'tools/x.py'

    def box(log, alive=None, reach=True, noise='', start=None):
        def f(cmd, timeout=120, inp=None):
            if not reach:
                return 255, 'ssh: connect to host vultr port 22: Connection timed out'
            m = re.search(r"grep -E '([^']*)'", cmd)
            hits = [x for x in log if m and re.search(m.group(1), x)]
            out = ['BOX_OK'] if 'echo BOX_OK' in cmd else []
            if 'PID:alive' in cmd and alive is not None:
                out.append('PID:' + ('alive' if alive else 'gone'))
            if 'START:running' in cmd and start:
                out.append('START:' + start)            # the start script's pid (its 'begun' line) runs or ended
            out.append(('LAST:' if 'LAST:' in cmd else '') + (hits[-1] if hits else ''))
            if 'TAIL:' in cmd:
                out.append('TAIL:' + (log[-1] if log else ''))
            if noise:
                out.append(noise)                       # ssh() puts stderr after stdout
            return 0, '\n'.join(out).strip()
        return f

    def case(what, fn):
        was = {k: g.get(k) for k in keep}
        try:
            ok = fn()
        except Exception as e:                          # noqa: BLE001 (a missing name on the old code is a FAIL, not a stop)
            ok, what = False, '%s (%s: %s)' % (what, type(e).__name__, e)
        finally:
            g.update(was)                               # each case's stand-ins end with it
        t(ok, what)

    def cur(**k):
        return dict({'name': 's900', 'target': T, 'faults': 400, 't': time.time() - 600, 'mutants': os.path.join(d, 's900_m.json'),
                     'sha': 'abc'}, **k)

    def read(log, **k):
        g['ssh'] = box(log, **k)
        return poll(cur())
    try:
        case('supply poll: an unreachable box (ssh rc 255) is running, never failed',
             lambda: read([], reach=False) == 'running')
        case('supply poll: stray stderr from a box that answered with no end line is running',
             lambda: read(['  in_progress 1/4 jobs (60s)'], alive=True, noise='Warning: Permanently added vultr (ED25519)') == 'running')
        case("supply poll: fleet_offload's die() line with its job gone is failed",
             lambda: read(['  in_progress 0/4 jobs', 'fleet_offload: study dispatch failed: HTTP 422'], alive=False)
             == 'failed: fleet_offload: study dispatch failed: HTTP 422')
        case('supply poll: a timed-out wait with its job gone is failed',
             lambda: read(['  in_progress 3/4 jobs (5400s)', 'conclusion: timeout'], alive=False) == 'failed: conclusion: timeout')
        case('supply poll: a job gone with no end line (box reboot) is lost, not running',
             lambda: read(['  in_progress 2/4 jobs (900s)'], alive=False).startswith('lost: the box job ended'))
        case('supply poll: a failed conclusion while its fetch still runs is running',
             lambda: read(['conclusion: failure'], alive=True) == 'running')
        case('supply poll: the shards fetched after a failed conclusion are fetched',
             lambda: read(['conclusion: failure', 'fetched 3 shard(s) of study run 777'], alive=False) == 'fetched 777')

        def blip():
            g['ssh'] = box([], reach=False)
            st = {'files': {}, 'batches': []}
            going, _ = finish(cur(), st, True)
            return going and not st['batches'] and not st['files']
        case('supply finish: an ssh blip keeps the batch in flight and counts no fail', blip)

        def lost():
            g['ssh'] = box(['  in_progress 2/4 jobs'], alive=False)
            st = {'files': {}, 'batches': []}
            going, msg = finish(cur(), st, True)
            return (not going and st['batches'][0]['failed'].startswith('lost') and not (st['files'].get(T) or {}).get('fails')
                    and 'lost' in NEWS)
        case('supply finish: a lost job frees its slot without counting against its file', lost)

        def reset():
            g['collect'] = lambda c, run, st, dry=False: 's900: 10 tried, 1 survived (score 90 %), 1 cards queued'
            st = {'files': {T: {'fails': 1}}, 'batches': []}
            finish(cur(run='777'), st, True)
            g['ssh'] = box(['conclusion: failure'], alive=False)
            finish(cur(name='s901'), st, True)
            return st['files'][T].get('state') != 'failed' and st['files'][T]['fails'] == 1
        case('supply finish: a batch that lands resets its file fails; one blip later never marks it failed', reset)

        def empty_re():
            g['DIR'] = d
            rf = os.path.join(d, 's999_result.json')
            open(rf, 'w', encoding='utf-8').write('{"tried": 0, "survived": 0, "survivors": []}')
            mf = os.path.join(d, 's999_m.json')
            json.dump({'target': T, 'mutants': []}, open(mf, 'w', encoding='utf-8'))
            st = {'files': {T: {'state': 'done', 'blob': 'b', 'gap_at': time.time() - 3600.0, 'gap_blob': 'b',
                                'gap_kills': 5, 'resent_at': time.time() + 3600.0}}, 'batches': [], 'inflight': []}
            c = cur(name='s999', run='777', gap=True, mutants=mf)
            msg = collect(c, '777', st, True)
            f = st['files'][T]
            return ('NOT counted as measured' in msg and c.get('empty')
                    and abs(f['gap_at'] - time.time()) < 60 and f['resent_at'] > time.time() + 5 * 3600
                    and not st['batches'])
        case('EMPTY-REMEASURE: a gap batch whose result tried nothing is NOT a measure: the older one stands, and the '
             'file WAITS (gap_at now, resent_at +6 h) instead of being freed to be picked again on every step '
             '(fleet_doctor was picked six times in 30 min)', empty_re)

        def empty_stop():
            g['DIR'] = d
            rf = os.path.join(d, 's998_result.json')
            open(rf, 'w', encoding='utf-8').write(
                '{"tried": 0, "caught": 0, "survived": 0, "other": 400, "survivors": [], "unrun": []}')
            mf = os.path.join(d, 's998_m.json')
            json.dump({'target': T, 'mutants': []}, open(mf, 'w', encoding='utf-8'))
            st = {'files': {T: {'state': 'done', 'blob': 'b', 'gap_at': time.time() - 3600.0, 'gap_blob': 'b',
                                'gap_kills': 5, 'resent_at': 0.0}}, 'batches': [], 'inflight': []}
            m1 = collect(cur(name='s998', run='777', gap=True, mutants=mf), '777', st, True)
            f = st['files'][T]
            first = 'tried 0, other 400, unrun 0' in m1 and not f.get('gap_stop') and f['gap_empty']['n'] == 1
            m2 = collect(cur(name='s999', run='778', gap=True, mutants=mf), '778', st, True)
            stopped = ('STOPPED' in m2 and f.get('gap_stop') == 'b' and f['gap_empty']['n'] == 2)
            # stopped at this blob, open again when the code changes: the DRAIN branch would make it due (starved, seats read)
            t_now = time.time()
            due_same = gap_due(f, 'b', 3, t_now, kills=6, starved=True, seats_read=True)
            due_new = gap_due(f, 'b2', 3, t_now, kills=6, starved=True, seats_read=True)
            big = big_gap_due('engines/bull4life_backtest_alt_v1.py',
                              {'gap_stop': 'b', 'gap_blob': 'b', 'gap_at': t_now - 99 * 3600}, 3,
                              starved=True, seats_read=True, blob='b')
            return first and stopped and not due_same and due_new and not big
        case('SUPPLY-SPIN: 2 empty re-measures at one blob STOP its gap batches (fresh or big), with the counts in the '
             'line (fleet_doctor was sent 16 times, every batch all baseline_fail); a new blob re-opens it', empty_stop)

        def err_merge():
            g['collect'] = lambda c, run, st, dry=False: 'ERR merge: cd: /tmp/g2wt_s900: No such file or directory'
            st = {'files': {}, 'batches': []}
            c = cur(run='777', errs=ERR_TRIES - 1, err_at=time.time() - 2 * 3600)
            going, msg = finish(c, st, True)
            g['collect'] = lambda c, run, st, dry=False: 'ERR the box is unreachable; the merge waits'
            st2 = {'files': {}, 'batches': []}
            c2 = cur(run='778', errs=9, err_at=time.time() - 9 * 3600)
            going2, _ = finish(c2, st2, True)
            c3 = cur(run='779')
            g['collect'] = lambda c, run, st, dry=False: 'ERR merge: x'
            going3, _ = finish(c3, st2, True)
            return (not going and st['batches'][0]['failed'].startswith('lost') and going2 and not st2['batches']
                    and going3 and c3['errs'] == 1)
        case('supply finish: a merge failing 3 times over 1 h frees its slot; an unreachable box or a first ERR keeps it', err_merge)

        def stale(holds):
            g['collect'], g['DIR'] = keep['collect'], d
            g['snap_holds'] = lambda target, commit='HEAD': holds
            g['ssh'] = box([])
            g['OLD_BATCHES'] = os.path.join(d, 'no_such_batch*.json')
            json.dump({'tried': 10, 'survived': 3, 'score': 70.0}, open(os.path.join(d, 's900_result.json'), 'w', encoding='utf-8'))
            json.dump({'target': T, 'commit': 'abc', 'mutants': []}, open(os.path.join(d, 's900_m.json'), 'w', encoding='utf-8'))
            ec = types.ModuleType('engine_cards')
            ec.add_kills, ec.GOAL_TARGET = (lambda **k: 0), 'engines/e.py'
            was = sys.modules.get('engine_cards')
            sys.modules['engine_cards'] = ec
            try:
                st = {'files': {}, 'batches': []}
                going, msg = finish(cur(run='777'), st, True)
            finally:
                if was is None:
                    sys.modules.pop('engine_cards', None)
                else:
                    sys.modules['engine_cards'] = was
            return going, msg, st
        case("supply collect: survivors the moved snapshot no longer holds keep the batch's faults for the next gen",
             lambda: (lambda r: not r[0] and r[2]['batches'][0].get('stale') and 'snapshot' in r[1]
                      and tried_files(T, r[2]) == [])(stale(False)))
        case('supply collect: 0 cards with the snapshot unmoved is done and its faults stay tried',
             lambda: (lambda r: not r[0] and not r[2]['batches'][0].get('stale')
                      and tried_files(T, r[2]) == [os.path.join(d, 's900_m.json')])(stale(True)))

        def skip_failed():
            g['OLD_BATCHES'] = os.path.join(d, 'no_such_batch*.json')
            p1, p2 = os.path.join(d, 'k1.json'), os.path.join(d, 'k2.json')
            for p in (p1, p2):
                json.dump({'target': T, 'mutants': []}, open(p, 'w', encoding='utf-8'))
            st = {'batches': [{'mutants': p1, 'done': 'x'}, {'mutants': p2, 'failed': 'failed: conclusion: failure'}]}
            return tried_files(T, st) == [p1]
        case("supply tried_files: a failed batch's faults are made again", skip_failed)
        case("supply poll_cmd: the box read checks the batch's fleet_offload (the started pid or its child) and greps die() and timeout lines",
             lambda: '/proc/$p/cmdline' in poll_cmd('s900') and 'pgrep -P "$p" -f fleet_offload' in poll_cmd('s900')
             and 's900.start' in poll_cmd('s900')
             and '^fleet_offload: ' in POLL_END and 'timeout' in POLL_END)
        case('supply send: the kit holds only the files the batch commit holds (an uncommitted test here stops the box job)',
             lambda: at_commit(['tools/card_supply.py', 'tools/__no_such_kit_file__.py'], 'HEAD') == ['tools/card_supply.py'])

        def lost_in_a_row():
            g['collect'] = lambda c, run, st, dry=False: 's9xx: 10 tried, 1 survived (score 90 %), 1 cards queued'
            st = {'files': {}, 'batches': []}
            said = []
            for i in range(2):
                g['ssh'] = box(['  in_progress 2/4 jobs'], alive=False)
                said.append(finish(cur(name='s91%d' % i), st, True)[1])
            two = st['files'][T].get('state') != 'failed' and st['files'][T]['losts'] == 2
            finish(cur(name='s920', run='777'), st, True)                      # one lands: the run of lost batches is over
            g['ssh'] = box(['  in_progress 2/4 jobs'], alive=False)
            finish(cur(name='s921'), st, True)
            reset_ok = st['files'][T].get('state') != 'failed' and st['files'][T]['losts'] == 1
            finish(cur(name='s922'), st, True)
            g['collect'] = lambda c, run, st, dry=False: 'ERR merge: x'        # a merge lost after ERR_TRIES counts too
            going, msg = finish(cur(name='s923', run='778', errs=ERR_TRIES - 1, err_at=time.time() - 2 * 3600), st, True)
            g1 = {'files': {}, 'batches': []}
            for i in range(LOST_RUN):
                g['ssh'] = box(['  in_progress 2/4 jobs'], alive=False)
                finish(cur(name='s93%d' % i, kind='g1', target=G1_TARGET), g1, True)
            return (two and reset_ok and not going and st['files'][T].get('state') == 'failed'
                    and '%s marked failed: 3 batches on it in a row lost' % T in msg and 'marked failed' not in ''.join(said)
                    and (g1['files'].get(G1_TARGET) or {}).get('state') != 'failed')
        case('supply finish: 3 lost batches on a file in a row (none landed between) mark it failed, with a news line', lost_in_a_row)

        def overdue():
            g['ssh'] = box(['  in_progress 2/4 jobs (14400s)'], alive=True)
            st = {'files': {}, 'batches': []}
            c = cur(t=time.time() - (MAX_HOURS + 1) * 3600)
            going, msg = finish(c, st, True)
            going2, msg2 = finish(c, st, True)
            g['ssh'] = box(['  in_progress 2/4 jobs (14400s)'])                # no pid line (an old batch): aged out as before
            old = poll(cur(t=time.time() - (MAX_HOURS + 1) * 3600))
            lp, sp = os.path.join(d, 'overdue.log'), os.path.join(d, 'overdue.seen')
            with open(lp, 'w', encoding='utf-8') as f:     # the line as the loop writes it, read back by news() itself
                f.write('2026-11-05T23:00:00Z open 3: %s; GitHub runs 40 jobs (room 70): 6 in flight (2 s)\n' % msg)
                f.write('2026-11-05T23:01:30Z open 3: %s; GitHub runs 40 jobs (room 70): 6 in flight (2 s)\n' % msg2)
            said = news(lp, sp)
            return (going and going2 and not st['batches'] and 'overdue' in msg and len(said) == 1 and 's900 overdue' in said[0]
                    and 'overdue' not in msg2 and 'on the runners' in msg2 and old.startswith('lost: no result after'))
        case('supply poll: a job past MAX_HOURS whose fleet_offload is alive stays running (said once), never lost', overdue)

        def hang():
            def run(*a, **k):
                raise keep['subprocess'].TimeoutExpired(a[0] if a else 'ssh', k.get('timeout'))
            g['subprocess'] = types.SimpleNamespace(run=run, TimeoutExpired=keep['subprocess'].TimeoutExpired)
            g['ssh'] = keep['ssh']
            try:
                rc = ssh('true')
                p = poll(cur())
                m = keep['collect'](cur(name='s9h%d' % os.getpid()), '777', {'files': {}, 'batches': []}, True)
            finally:
                g['subprocess'] = keep['subprocess']
            return rc == (255, 'ssh: timeout') and p == 'running' and m.startswith('ERR the box is unreachable')
        case('supply ssh: a box that hangs past the timeout is unreachable (rc 255), never a raise out of the step', hang)

        NS = types.SimpleNamespace
        Hung = keep['subprocess'].TimeoutExpired

        def scp_hang():
            def run(args, **k):
                if args[0] == 'scp':
                    raise Hung(args, k.get('timeout'))
                return NS(returncode=0, stdout=b'', stderr=b'')
            g['subprocess'] = NS(run=run, TimeoutExpired=Hung)
            g['ssh'] = lambda cmd, timeout=120, inp=None: (0, 'merged 10 of 10')
            g['DIR'] = d
            g['git'] = lambda *a: (0, 'abc123def456')
            g['kit_for'] = lambda target, tests, sha: (['tools/x.py'], [])
            name = 's9s%d' % os.getpid()
            m1 = collect(cur(name=name), '777', {'files': {}, 'batches': []}, True)
            m2 = collect_g1(cur(name=name, sha='abc123def456'), '777', set(), True)
            m3 = send(T, 'tools/test_x*.py', os.path.join(d, 'k.json'), name)
            return (m1 == 'ERR the box is unreachable; the merge waits' and m2 == (False, 'ERR the box is unreachable; the merge waits')
                    and isinstance(m3, str) and erred(cur(), {'batches': []}, m1)[0])     # ONE-CONNECT: send has no scp
        case('supply scp: a box that hangs during scp (send, collect, collect_g1) is an ERR line, never a raise out of the step', scp_hang)

        def start_hang():
            hang_start, calls = [True], []

            def run(args, **k):
                cmd = args[-1] if args[0] == 'ssh' else ''
                calls.append(cmd)
                if 'bash ~/engine_loop/supply/' in cmd:
                    if hang_start[0]:                  # the box ran `nohup ... &`, then the ssh hung: the job may run
                        raise Hung(args, k.get('timeout'))
                    return NS(returncode=0, stdout=b'started 4242\n', stderr=b'')
                if 'echo BOX_OK' in cmd:                   # the box answers; no started pid read yet
                    return NS(returncode=0, stdout=b'BOX_OK\nLAST:\nTAIL:\n', stderr=b'')
                return NS(returncode=0, stdout=b'', stderr=b'')
            g['subprocess'] = NS(run=run, TimeoutExpired=Hung)
            g['ssh'], g['DIR'], g['STATE'] = keep['ssh'], d, os.path.join(d, 'hang_state.json')
            g['git'] = lambda *a: (0, 'abc123def456')
            g['candidates'] = lambda: [(T, 'tools/test_x*.py'), ('tools/y.py', 'tools/test_y*.py')]
            g['ready'], g['snap_same'] = (lambda target: False), (lambda target: True)
            g['tests_for'] = lambda target, tests: tests
            g['kit_for'] = lambda target, tests, sha: (['tools/x.py'], [])
            g['gen'] = lambda target, tests, n, st, out: (open(out, 'w').write('{"mutants": []}'), 5)[1]
            g['follow_head'] = lambda *a, **k: ''
            g['g1_due'] = lambda *a, **k: 'not due'
            msg1 = step(0, inflight=2, starved=(False, False))
            hang_start[0] = False
            msg2 = step(0, inflight=2, starved=(False, False))
            st = load()
            lp, sp = os.path.join(d, 'hang.log'), os.path.join(d, 'hang.seen')
            with open(lp, 'w', encoding='utf-8') as f:
                f.write('2026-11-05T23:00:00Z open 0: %s (2 s)\n' % msg1)
            said = news(lp, sp)
            names = [c['name'] for c in st['inflight']]
            starts = [c for c in calls if 'bash ~/engine_loop/supply/s001.sh' in c]
            g1 = send_g1('s9g')
            hang_start[0] = True
            g1_hung = send_g1('s9g')
            g['STATE'], g['candidates'], g['g1_due'] = os.path.join(d, 'hang_g1_state.json'), (lambda: []), (lambda *a, **k: '')
            msg3 = step(0, inflight=2, starved=(False, False))   # the G1 measure's start hangs the same way
            fly3 = load()['inflight']
            return (msg1.startswith('s001: %s' % UNCONFIRMED) and len(said) == 1 and UNCONFIRMED in said[0]
                    and names == ['s001', 's002'] and all(c.get('unconfirmed') for c in st['inflight']) and len(starts) == 1
                    and 's002: %s' % UNCONFIRMED in msg1 and 'sent' not in msg2 and g1.startswith('started 4242')
                    and g1_hung.startswith(UNCONFIRMED) and msg3.startswith('s001 G1: %s' % UNCONFIRMED)
                    and [(c['name'], c.get('kind'), c.get('unconfirmed')) for c in fly3] == [('s001', 'g1', True)])
        # SEND-PARALLEL (11-09): both batches of the group meet the hanging box at once, so both are held unconfirmed, each
        # started once, and the next step sends neither again (before, s002 waited for the next step and was sent then)
        case('supply send: a start whose ssh hangs is ERR news, held in flight as unconfirmed; its name is never sent again '
             '(SEND-PARALLEL: the whole group is held, none sent twice)', start_hang)

        def unconfirmed():
            st = {'files': {}, 'batches': []}
            g['ssh'] = box(['  in_progress 1/4 jobs'], alive=True)
            c = cur(unconfirmed=True)
            going, _ = finish(c, st, True)
            g['ssh'] = box([])                                                  # the box answers: no started pid
            young = poll(cur(unconfirmed=True, t=time.time() - 60))
            going2, msg = finish(cur(unconfirmed=True, t=time.time() - (UNCONFIRMED_MIN + 1) * 60), st, True)
            g['ssh'] = box([], reach=False)
            gone = poll(cur(unconfirmed=True, t=time.time() - 9 * 3600))
            return (going and 'unconfirmed' not in c and young == 'running' and not going2 and 'never confirmed' in msg
                    and any(w in msg for w in NEWS) and not (st['files'].get(T) or {}).get('losts') and gone == 'running')
        case('supply poll: an unconfirmed start is confirmed by its pid, lost (not counted) when the box shows none after %d min'
             % UNCONFIRMED_MIN, unconfirmed)

        def start_live():
            st = {'files': {}, 'batches': []}
            old = time.time() - (UNCONFIRMED_MIN + 5) * 60                      # its start timed out 25 min ago
            g['ssh'] = box([], start='running')                                 # bash s900.sh still runs (a slow fetch): no pid yet
            c = cur(unconfirmed=True, t=old)
            going, msg = finish(c, st, True)
            late = poll(cur(unconfirmed=True, t=time.time() - 9 * 3600))
            held = not st['batches']
            g['ssh'] = box([], start='ended')                                   # it ended with no job: lost, its slot freed
            going2, msg2 = finish(cur(unconfirmed=True, t=old), st, True)
            g['ssh'] = box(['fetched 4 shard(s) of study run 4321'])            # launched, its echo never ran: its log has the end
            got = poll(cur(unconfirmed=True, t=old))
            g['ssh'] = lambda cmd, timeout=120, inp=None: (0, 'begun 77')       # the script said only its first line
            said = start_on_box('s9b', 'true')
            pc = poll_cmd('s900')
            return (going and 'on the runners' in msg and c.get('unconfirmed') and held and late == 'running'
                    and not going2 and 'never confirmed' in msg2 and got == 'fetched 4321' and said.startswith('ERR no answer')
                    and "s/^begun " in pc and "cat /proc/$b/cmdline 2>/dev/null | grep -qa 'supply/s900.sh'" in pc and 'START:ended' in pc
                    and 'readlink /proc/$q/cwd' in pc and '= /tmp/g2wt_s900 ]' in pc)
        case('supply poll: an unconfirmed batch whose start script still runs (or whose job the box lists) is held, never lost '
             'and made again', start_live)

        def kit():
            r = os.path.join(d, 'kitrepo')
            os.makedirs(os.path.join(r, 'tools'))
            for p, s in {'tools/t.py': 'import u\n', 'tools/u.py': 'x = 1\n', 'tools/test_t.py': 'import t\n',
                         'tools/test_new.py': 'import t\nimport helper_new\n', 'tools/helper_new.py': ''}.items():
                open(os.path.join(r, *p.split('/')), 'w').write(s)
            g['ROOT'] = r
            real = keep['git']
            run = lambda *a: real(*a)[1]
            run('init', '-q')
            run('add', 'tools/t.py', 'tools/u.py', 'tools/test_t.py')
            full = run('write-tree')                      # a tree stands in for the batch commit (ls-tree reads either)
            run('rm', '-q', '--cached', 'tools/u.py')
            lack = run('write-tree')
            tests = 'tools/test_t*.py,tools/test_new.py'
            a = kit_for('tools/t.py', tests, full)
            b = kit_for('tools/t.py', tests, lack)
            g['git'] = lambda *x: (0, lack) if x[:2] == ('rev-parse', 'HEAD') else real(*x)
            sent = send('tools/t.py', tests, os.path.join(d, 'k.json'), 's9k', dry=True)
            g['git'] = lambda *x: (0, full) if x[:2] == ('rev-parse', 'HEAD') else real(*x)
            ok = send('tools/t.py', tests, os.path.join(d, 'k.json'), 's9k', dry=True)
            return (a == (['tools/t.py', 'tools/test_t.py', 'tools/u.py'], []) and b[1] == ['tools/u.py']
                    and sent.startswith('ERR kit: tools/t.py imports tools/u.py') and ok.startswith('dry: would send s9k (4 kit files)'))
        case("supply send: an uncommitted test (and what only it imports) is dropped; an import of the target the commit lacks refuses the send", kit)
    finally:
        g.update(keep)


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if argv[:1] == ['status']:
        return status()
    low = int(argv[argv.index('--low') + 1]) if '--low' in argv else None      # None = two per live seat (supply_low)
    n = int(argv[argv.index('--max') + 1]) if '--max' in argv else 400
    if argv[:1] == ['loop']:
        return loop(int(argv[argv.index('--minutes') + 1]) if '--minutes' in argv else LOOP_MIN, low, n)
    if argv[:1] == ['step'] and '--fg' not in argv and '--dry' not in argv:
        print('card supply: %s' % kick(low, n))         # --open is the loop's own reading now (open_now)
        return 0
    if argv[:1] == ['step']:
        if loop_alive():
            print('card supply: the loop runs (pid %d); a step by hand would race its state' % loop_alive())
            return 1
        opened = int(argv[argv.index('--open') + 1]) if '--open' in argv else 0
        print('card supply: %s' % step(opened, low, n, '--dry' in argv))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
