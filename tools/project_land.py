#!/usr/bin/env python3
"""project_land.py - bring the project room's PASS answers into the engine repo (engine, 2026-11-02).

A project card's answer is the diff of the agent's tree, judged by project_judge on the snapshot. This reads the PASS rows
of the done records on the hub (done-r0..2), keeps the new test files of each diff (tools/test_*.py, tests/...; a cover card
changes no target, and junk such as a scratch coverage script is left out), and checks each with `git apply --check`.
A diff cut short or one that no longer applies is reported, never patched by hand. Nothing is committed: `apply` writes the
files into the working tree for the leader to read, run and commit.

    python tools/project_land.py list           every PASS row: id, files, and whether it applies
    python tools/project_land.py apply [ID...]  write the test files of the rows that apply (all when no ID), mark them landed
    python tools/project_land.py land [ID...]   apply, then check each file alone in a clean worktree and commit the rows that pass
    python tools/project_land.py reland         a held row whose diff now gives its new module too is landed again
    python tools/project_land.py recover        answers failed only on a wiped tree (slimmed in land_cache) go through land's check
    python tools/project_land.py loop [--every S] [--once]   land, wait S seconds (120), land again, for good (see loop())
    python tools/project_land.py --selftest
State: ~/B4L/agents/engine/project_landed.json ({id: {"at", "files"}}).
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.expanduser('~/B4L/agents/engine/project_landed.json')
# 11-02: the long cards write tests beside their target (studies/, engines/, compute/): 25 PASSes were dropped as 'no new test file'
TEST_PATH = re.compile(r'^(?:(?:tools|studies|engines|compute|portfolio_sim)/(?:.+/)?test_[A-Za-z0-9_]+\.py|tests/.+\.py)$')
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}


ENGINE_KNOB = re.compile(r'(?:Branch )?(?:invent \w+|build B4L_\w+)[: ]')


def split_diff(text):
    """{path: the file's part of a git diff}, in order"""
    out, cur = {}, None
    for part in re.split(r'(?m)^(?=diff --git )', text if isinstance(text, str) else ''):     # AUDIT-23: -1 or NaN is truthy and no text
        m = re.match(r'diff --git a/(\S+) b/(\S+)', part)
        if m:
            cur = m.group(2)
            out[cur] = part
    return out


MODULE_PATH = re.compile(r'^(?:tools|studies)/([A-Za-z_][A-Za-z0-9_]*)\.py$')
KILL_TEST = re.compile(r'^(?:tools|studies|engines|portfolio_sim)/test_kill_[A-Za-z0-9_]+\.py$')


def _first_free_retry(stem, taken, start=2):
    """the first `<stem>_t<n>.py` whose name is free, n from 2, with NO ceiling: finding 19 raised the old 100 to 9,999,
    and CODEX-ANSWER 12-08 (finding 3) still called that a bound - a card whose 10,000 sibling retries exist was dropped.
    `taken(name)` is the caller's own test of a name (the diff's parts, the parts already written, the repo)."""
    n = start
    while True:
        q = '%s_t%d.py' % (stem, n)
        if not taken(q):
            return q
        n += 1


def edited_kill_tests(parts, root=None):
    """EDIT-TO-NEW (11-09, engine): a retry kill card named the SAME test file as the first card (engine_cards before TRY-3),
    so its agent EDITED that landed file. The judge passed it, but only new files land here: 281 PASS answers were dropped as
    'none'. Such an edit becomes a NEW file <name>_t<n>.py holding the edited file's whole text (the first n from 2 that is
    free, with no ceiling); the old file stays as it is, so none of its kills are lost. An edit that does not apply to the
    repo's file is left out. Returns {new path: its new-file diff part}."""
    root = root or ROOT
    out = {}
    for p, d in parts.items():
        head = d.split('@@', 1)[0]
        if not KILL_TEST.match(p) or 'new file mode' in head or 'deleted file mode' in head or 'rename ' in head:
            continue
        src = os.path.join(root, *p.split('/'))
        if not os.path.isfile(src):
            continue
        tmp = tempfile.mkdtemp(prefix='land_edit_')
        try:
            subprocess.run(['git', 'init', '-q', tmp], capture_output=True, **NOWIN)       # its own repo: paths stay inside tmp
            dst = os.path.join(tmp, *p.split('/'))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            # both sides LF, the patch as bytes: a checkout's CRLF file or Windows text stdin made every hunk miss
            open(dst, 'wb').write(open(src, 'rb').read().replace(b'\r\n', b'\n'))
            r = subprocess.run(['git', '-c', 'core.autocrlf=false', 'apply', '-'], cwd=tmp, capture_output=True,
                               input=d.replace('\r\n', '\n').encode('utf-8'), **NOWIN)
            body = open(dst, 'rb').read().decode('utf-8', 'replace') if r.returncode == 0 else ''
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        if not body.strip():
            continue
        stem = re.sub(r'_t\d+$', '', p[:-3])
        # the first free n from 2 with NO ceiling (finding 19 took it from 100 to 9,999, CODEX-ANSWER 12-08 finding 3 said
        # 9,999 is still a bound); the three things that can hold a name: the diff's own parts, the parts written so far, the repo
        free = _first_free_retry(stem, lambda q: (q in parts or q in out
                                                  or os.path.exists(os.path.join(root, *q.split('/')))))
        lines = body.splitlines()
        out[free] = 'diff --git a/%s b/%s\nnew file mode 100644\n--- /dev/null\n+++ b/%s\n@@ -0,0 +1,%d @@\n%s\n' % (
            free, free, free, len(lines), '\n'.join('+' + ln for ln in lines))
    return out


def test_parts(text):
    """the parts of a diff that add a NEW test file, and each NEW module of tools/ or studies/ one of those tests imports.
    11-03: a System One card writes studies/s1feat_hurst.py and its test; the test alone landed failed on the import (12 held).
    Only new files: an existing file is never changed here."""
    parts = split_diff(text)
    new = {p: d for p, d in parts.items() if 'new file mode' in d.split('@@', 1)[0]}
    new.update(edited_kill_tests(parts))                  # EDIT-TO-NEW: an edit of a landed kill test lands as its own new file
    tests = {p: d for p, d in new.items() if TEST_PATH.match(p)}
    names = set()
    for d in tests.values():
        for m in re.finditer(r'(?m)^\+\s*(?:import\s+([A-Za-z0-9_]+)|from\s+([A-Za-z0-9_]+)\s+import)', d):
            names.add(m.group(1) or m.group(2))
    mods = {p: d for p, d in new.items() if p not in tests and MODULE_PATH.match(p) and MODULE_PATH.match(p).group(1) in names}
    # 11-04: a derivation card (engine_cards DERIVS) keeps its acceptance test in the repo (KEEP) and asks only for the new
    # module; such an answer had no new test file and was dropped ('none'). A new module whose kept test sits beside it and
    # imports it lands with that test (an empty part: the file is HEAD's), so check() runs the kept test on it.
    for p, d in new.items():
        m = MODULE_PATH.match(p)
        if not m or p in tests or p in mods:
            continue
        kept = '%s/test_%s.py' % (os.path.dirname(p), m.group(1))
        path = os.path.join(ROOT, kept)
        if kept not in parts and os.path.isfile(path) and re.search(r'(?m)^\s*(?:import\s+%s\b|from\s+%s\s+import)' % (m.group(1), m.group(1)),
                                                                    open(path, encoding='utf-8', errors='replace').read()):
            mods[p] = d
            tests[kept] = ''
    return dict(tests, **mods)


def git_apply(patch, check=True):
    try:
        r = subprocess.run(['git', 'apply'] + (['--check'] if check else []) + ['-'], cwd=ROOT, input=patch, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', **NOWIN)
    except OSError as e:                                 # AUDIT-24: no git, or no ROOT folder: the (False, why) the callers read, not a crash
        return False, ('git apply could not run: %s' % e)[:300]
    err = [ln for ln in (r.stderr or r.stdout or '').splitlines() if ln.startswith(('error', 'fatal'))]   # git's whitespace warnings say nothing
    return r.returncode == 0, ' | '.join(err)[:300]


def pass_rows():
    """every PASS project row of the done records. 11-06: a done file the hub did not answer (cc_read has used its own tries) is
    skipped with a note, not fatal: one WinError 10060 at 02:04Z ended the whole land job and 266 PASS rows waited 100+ minutes.
    Its rows come with the next run. When no done file reads at all there is nothing to go on: that raises."""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import fleet_queue as FQ
    from fleet_kept import KEPT                            # 11-03: '012' was hard-coded, so runners 3-9's PASSes never landed
    kept = list(KEPT)                                     # AUDIT-FIX 12-06 (finding 13): read once - a one-shot KEPT read
    out, failed = {}, []                                  # twice answered 0 at the all-failed check and never raised
    for r in kept:
        try:
            body = FQ.cc_read('done-r%s' % r) or {}
        except Exception as e:                             # noqa: BLE001 (URLError, timeout: the hub or the wifi dropped)
            failed.append(r)
            print('project_land: done-r%s not read, skipped this run: %s' % (r, str(e)[:100]))
            continue
        for k, v in (FQ.FF.closed_rows(body) or {}).items():
            if v.get('room') == 'project' and v.get('verdict') == 'PASS':
                out[k] = dict(v, runner=r)
    if failed and len(failed) == len(kept):
        raise RuntimeError('no done file could be read (%s)' % ' '.join(map(str, failed)))
    return out


def room_answers(room):
    """{task id: the PASS answer's text} from a room folder (its ledger.jsonl and answers/<agent>/<file>)"""
    out = {}
    try:
        lines = open(os.path.join(room, 'ledger.jsonl'), encoding='utf-8', errors='replace').read().splitlines()
    except OSError:
        return out
    for ln in lines:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if r.get('verdict') == 'PASS' and r.get('task') and r.get('answer'):
            p = os.path.join(room, 'answers', str(r.get('agent') or ''), str(r['answer']))
            if os.path.exists(p):
                out[r['task']] = open(p, encoding='utf-8', errors='replace').read()
    return out


def run_answers(run, runner):
    """the PASS answers a finished window kept in its rooms-r<N> artifact. 11-02: the done file keeps only its newest rows
    whole (under 400,000 characters), so a project diff of up to 100,000 characters is slimmed away within a few closes;
    the run's own artifact still holds it. Cached in CACHE/<run>; {} while the run is still going or has no artifact."""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import free_limit_study as FLS                     # one cache for both: the small parts of each window's artifact
    top = FLS.fetch_run(run, runner)
    return room_answers(os.path.join(top, 'room_r%s_project' % runner)) if top else {}


FILL_BUDGET_S = 900        # the artifact downloads of one pass; the rows past it wait for the next pass (the cache keeps what came)
FILL_DEADLINE = [None]     # set by _main for its pass: the unix time after which fill_slim fetches no new run


def fill_slim(rows, fetch=run_answers, need=lambda v: not v.get('answer'), deadline=None, clock=time.time):
    """give each PASS row the done file slimmed (no answer), or that `need` names (a cut diff), its whole answer back from
    its run's artifact; returns how many. 11-06 23:1xZ (engine): the downloads ran one after another with no end (up to
    600 s each), so a pass never reached its commit: nothing landed from 14:32Z to 23:10Z. After `deadline` no new run is
    fetched; a row left without its answer is judged 'none', is not recorded, and comes back next pass."""
    deadline = FILL_DEADLINE[0] if deadline is None else deadline
    if deadline is None:
        deadline = clock() + FILL_BUDGET_S             # no pass set one (invent_screen): the budget still bounds the fetches
    got, n = {}, 0
    for k, v in rows.items():
        if not need(v) or not v.get('run'):
            continue
        key = (str(v['run']), str(v.get('runner')))
        if key not in got:
            if deadline is not None and clock() >= deadline:
                continue
            got[key] = fetch(*key)
        if got[key].get(k):
            v['answer'] = got[key][k]
            n += 1
    return n


def load():
    try:
        return json.load(open(STATE, encoding='utf-8'))
    except (OSError, ValueError):
        return {}


def judge(row):
    """(state, parts, why): state is 'ok', 'none' (no new test file), 'cut' (the record holds a cut diff) or 'conflict'"""
    parts = test_parts(row.get('answer') or '')
    if not parts:
        return 'none', {}, 'no new test file in the diff'
    # AUDIT-FIX 12-06 (finding 8): os.path.exists says yes for a DIRECTORY too, so a patch that writes a test file over one
    # was answered 'dup' and never applied; only a file is a landed file
    present = {p for p in parts if os.path.isfile(os.path.join(ROOT, p))}
    if present and len(present) == len(parts):       # a requeued card for files already landed
        return 'dup', parts, 'every test file is already in the repo'
    patch = ''.join(d for p, d in parts.items() if p not in present)   # mixed presence: apply only the missing parts
    good, why = git_apply(patch)
    if good:
        return 'ok', parts, ''
    return ('cut' if 'corrupt' in why or 'unexpected end' in why or 'truncated' in why else 'conflict'), parts, why


def laptop_check(files, deps='', seconds=300):
    """run each test file alone in a throwaway worktree of HEAD with a temp home, so a test that writes a real file (11-02:
    test_fleet_sizing wrote the live roster) or the home folder harms nothing here; [(file, rc, last line, tracked files it
    changed)]. The sandbox cannot show this: its tree holds only .py files and its HOME is /tmp, so such a test passes there.
    LAND-ON-RUNNERS (11-06): this is the FALLBACK; check() sends the same files to the GitHub fleet first."""
    import shutil
    import tempfile
    top = tempfile.mkdtemp(prefix='land_check_')
    wt, home = os.path.join(top, 'wt'), os.path.join(top, 'home')
    os.makedirs(home)
    out = []
    try:
        subprocess.run(['git', 'worktree', 'add', '--detach', wt, 'HEAD'], cwd=ROOT, capture_output=True, **NOWIN)
        missing = set()
        def copy_in(name):                                     # T42: a NEW folder of the diff is made first, never missing
            dst = os.path.join(wt, name)
            parent = os.path.dirname(dst)
            if parent:
                os.makedirs(parent, exist_ok=True)
            shutil.copyfile(os.path.join(ROOT, name), dst)
        for f in files:
            try:
                copy_in(f)
            except OSError:                                         # AUDIT-16: gone since the apply: held with its reason, not a crash
                missing.add(f)
        env = dict(os.environ, HOME=home, USERPROFILE=home, PYTEST_DISABLE_PLUGIN_AUTOLOAD='1', PYTHONDONTWRITEBYTECODE='1',
                   PYTHONPATH=os.pathsep.join(x for x in (deps, os.path.join(wt, 'tools')) if x))
        for f in files:
            if not TEST_PATH.match(f):                             # a new module rides along with its test; pytest runs the test
                continue
            if f in missing:
                out.append((f, 1, 'file not there at the check (it went since the apply)', []))
                continue
            try:
                r = subprocess.run([sys.executable, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', f], cwd=wt, env=env,
                                   capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=seconds, **NOWIN)
                lines = (r.stdout or '').strip().splitlines() or ['']
                rc, last = r.returncode, lines[-1]
                first = next((ln for ln in lines if ln.startswith('FAILED') or ln.startswith('ERROR')), '')
                if rc and first:
                    last += ' | ' + first[:160]
            except subprocess.TimeoutExpired:
                rc, last = 124, 'time limit'
            st = subprocess.run(['git', 'status', '--porcelain', '--untracked-files=no'], cwd=wt, capture_output=True, text=True, **NOWIN).stdout
            touched = [ln[3:] for ln in st.splitlines() if ln[3:] not in files]
            subprocess.run(['git', 'checkout', '--', '.'], cwd=wt, capture_output=True, **NOWIN)
            for g in files:                                        # the checkout put the copies back to HEAD's: copy them again
                if g not in missing:
                    try:
                        copy_in(g)
                    except OSError:                                # gone since the pytest runs: held as missing, never a crash
                        missing.add(g)
            out.append((f, rc, last, touched))
    finally:
        import wt_links                                          # CANDLES-GONE 11-17: links inside the tree are unlinked first
        wt_links.unlink_links(wt)
        subprocess.run(['git', 'worktree', 'remove', '--force', wt], cwd=ROOT, capture_output=True, **NOWIN)
        shutil.rmtree(top, ignore_errors=True)
    return out


# ---- LAND-ON-RUNNERS (engine 11-06) ------------------------------------------------------------------------------
# A landing of 300 new test files costs 300 x 6.5 s one after the other on this laptop (~33 min) while its run holds
# the writer lock, and landings come every ~5 h. check() now ships the same files (plus the repo's own files they
# import) to the fleet's study lane, one shard per runner, and reads back the same rows; the laptop only applies the
# files, reads the rows and commits. When the fleet does not answer (no gh, no network, a run that fails or runs long)
# the laptop check runs as it always did and says so in one line: a landing never waits on the fleet, and never lands
# an unchecked file.

FILES_PER_SHARD = 40          # ~4.5 min of pytest a runner (6.5 s a file): 300 files ride 8 runners
MAX_SHARDS = 12
RUN_WAIT_S = 20 * 60          # the whole fleet check's deadline (a landing's budget is 30 min)
RUN_MINUTES = 12              # the study script's own limit (a full shard is ~5 min)
# the study call's deadline: fleet_offload.study waits before it prints its run line - the kit push lock (up to 900 s),
# the push, the dispatch lock (up to 300 s), the run-id match (up to 90 s), the start check (150 s) - at least 1,440 s.
# 300 s cut every dispatch made while another landing held a lock (11-13 03:48Z: fold_daily folded nothing). With the
# run's wait and its fetch (600 s) the worst case is 3,300 s, inside engine_autoland's 3,600 s job limit.
STUDY_DISPATCH_S = 1500
JOIN_MAX_MB = 8               # KIT-WALK: a data file a tool joins (research_cards.json is 4.2 MB, 11-12); the kit cap still holds
KIT_MAX_MB = 90               # the fleet repo refuses a file over 100 MB; leave room for the tar
CODE_DIRS = ('tools', 'studies', 'engines', 'compute')
_IMPORTS = {}


def imports_of(path):
    """the module names a .py file imports (a test's bad escape is not ours to report)"""
    import ast
    import warnings
    if not isinstance(path, (str, bytes, os.PathLike)):          # AUDIT-1: 0 is a file descriptor (stdin), never a file to read
        return set()
    try:
        key = (path, os.path.getmtime(path))
    except OSError:
        return set()
    if key in _IMPORTS:
        return _IMPORTS[key]
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            tree = ast.parse(open(path, encoding='utf-8', errors='replace').read())
    except (OSError, SyntaxError, ValueError):
        _IMPORTS[key] = set()
        return set()
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            names |= {a.name for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
            names.add(n.module)
            names |= {'%s.%s' % (n.module, a.name) for a in n.names}
    _IMPORTS[key] = names
    return names


KIT_CAP = 10 ** 6       # 11-07 01:5xZ (engine): was 1200, so a pass of ~1,100 tests (queued first in the walk) left most of their
                        # imports out of the runner kit: 1,004 rows held on 'rc 2 ... error' (collection errors), 1,282 held on
                        # 11-06. KIT_MAX_MB still bounds the kit; the walk ends with the repo's own files.


PATH_LIT = re.compile(r'''['"]([A-Za-z0-9_./\\-]+\.py)['"]''')


def _no_comments(src):
    """`src` with every comment blanked to spaces (the same length, so a match keeps its column): a .py name in prose names a
    file to nobody (AUDIT-FIX 12-06, finding 10 - this file's own comment names tools/engine_cards.py, which the walk then
    shipped as a dependency of every landing that asked for project_land.py)"""
    import io
    import tokenize
    lines = io.StringIO(src).readlines()              # tokenize splits on '\n' only; splitlines would desync on a formfeed
    try:
        for tok in tokenize.generate_tokens(io.StringIO(src).readline):
            if tok.type == tokenize.COMMENT:
                r, c = tok.start
                ln, end = lines[r - 1], tok.end[1]
                lines[r - 1] = ln[:c] + '#' + ' ' * max(0, end - c - 1) + ln[end:]
    except Exception:                  # noqa: BLE001 (a file tokenize cannot read as it stands: keep the blanking done so far)
        return ''.join(lines)
    return ''.join(lines)


def path_literals(src):
    """the .py names a file's CODE quotes: a comment's example path is no path-load (finding 10). Only a file that names one
    at all pays for the tokenize pass"""
    if not PATH_LIT.search(src):
        return []
    return PATH_LIT.findall(_no_comments(src))


def deps_of(files, cap=KIT_CAP, root=None):
    """the repo's own .py files the given files import, closed over their imports (the runner kit needs them).
    The same walk as tools/card_supply.deps, kept here so a landing imports no supply tool. A module found in none of
    the code dirs is looked up beside the importing file, then by its path tail among the repo's .py files, taken when
    one file matches: a tool that puts compute/fleet_kit/room_lane on sys.path imports need_route bare (KIT-WALK 11-12:
    test_engine_cards and test_conftest were red only on the runners, so the lander landed them unchecked)."""
    root = root or ROOT
    seen, todo = set(), list(files)
    while todo and len(seen) < cap:
        f = todo.pop(0)
        if f in seen:
            continue
        seen.add(f)
        here = os.path.dirname(f)
        # PATH-LOAD (SUPPLY-SPIN, engine's FIX on this branch): a test may load a module by its PATH -
        # importlib.util.spec_from_file_location('engine_cards', HERE / 'engine_cards.py') - and an import walk never sees
        # that name. The runners' kit then lacked tools/engine_cards.py and tools/test_engine_cards.py errored at
        # collection there (rc 2, alone, 0.14 s) while green on the laptop. Take a sibling .py the file names.
        try:
            src_here = open(os.path.join(root, *f.split('/')), encoding='utf-8', errors='replace').read()
        except OSError:
            src_here = ''
        for lit in path_literals(src_here):
            lit = lit.replace('\\', '/')
            for raw in (((here + '/' + lit) if here else lit), lit):
                cand = os.path.normpath(raw).replace('\\', '/')
                if cand.startswith('../') or os.path.isabs(cand) or cand in seen:
                    continue
                if os.path.isfile(os.path.join(root, *cand.split('/'))):
                    todo.append(cand)
                    break
        for name in imports_of(os.path.join(root, *f.split('/'))):
            rel = name.replace('.', '/') + '.py'
            p = None
            for d in ('',) + CODE_DIRS + ((here,) if here else ()):
                c = (d + '/' + rel) if d else rel
                if os.path.isfile(os.path.join(root, *c.split('/'))):
                    p = c
                    break
            if p is None:
                hits = py_index(root).get(rel.rsplit('/', 1)[-1], ())
                hits = [h for h in hits if h == rel or h.endswith('/' + rel)]
                if len(hits) > 1:                # two copies (room_swap): the one whose folder the importer names
                    try:
                        src = open(os.path.join(root, *f.split('/')), encoding='utf-8', errors='replace').read()
                    except OSError:
                        src = ''
                    hits = [h for h in hits if re.search(r'''['"](?:[^'"\n]*[/\\])?%s(?:[/\\][^'"\n]*)?['"]''' % re.escape(h.rsplit('/', 2)[-2]), src)]
                p = hits[0] if len(hits) == 1 else None
            if p and p not in seen:
                todo.append(p)
    return sorted(seen)


_PY_INDEX = {}
_RUN = subprocess.run   # the real one, taken at import: tests that fake subprocess.run for check() must not feed the index
INDEX_SKIP = {'.git', 'node_modules', '__pycache__', '.venv', 'venv', 'archive', 'worktrees'}


def py_index(root=None):
    """{file name: [repo paths]} of the repo's .py files (git's list, else a walk that skips the heavy dirs), once a run"""
    root = root or ROOT
    if root in _PY_INDEX:
        return _PY_INDEX[root]
    paths = []
    try:
        r = _RUN(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard', '--', '*.py'], cwd=root, capture_output=True, timeout=60, **NOWIN)
        if getattr(r, 'returncode', 1) == 0 and isinstance(getattr(r, 'stdout', None), bytes):
            paths = [x for x in r.stdout.decode('utf-8', 'replace').split('\x00') if x]
    except Exception:                            # no index from git only means the walk below
        paths = []
    if not paths:
        for d, subs, names in os.walk(root):
            subs[:] = [x for x in subs if x not in INDEX_SKIP]
            rd = os.path.relpath(d, root).replace(os.sep, '/')
            paths += [(n if rd == '.' else rd + '/' + n) for n in names if n.endswith('.py')]
    idx = {}
    for x in paths:
        idx.setdefault(x.rsplit('/', 1)[-1], []).append(x)
    _PY_INDEX[root] = idx
    return idx


def joined_paths(path):
    """the repo paths a .py file builds as os.path.join(<anything>, 'a', 'b.json'): every argument after the first a
    string constant (KIT-WALK: research_feed reads master_builds/research_cards.json, ship_route master_builds/VERSIONS.md,
    so the runners' copies of those tests failed on FileNotFoundError)"""
    import ast
    try:
        tree = ast.parse(open(path, encoding='utf-8', errors='replace').read())
    except (OSError, SyntaxError, ValueError):
        return []
    out = []
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'join'
                and len(n.args) >= 2):
            continue
        rest = n.args[1:]
        if not all(isinstance(a, ast.Constant) and isinstance(a.value, str) for a in rest):
            continue
        parts = [a.value for a in rest]
        if isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str):
            parts = [n.args[0].value] + parts
        rel = '/'.join(p.strip('/').replace('\\', '/') for p in parts if p)
        if rel and re.search(r'\.(?:py|json|jsonl|md|txt|csv|html|tmpl|yml|yaml|ini|cfg)$', rel):
            out.append(rel)
    return out


def _file_within(path, cap):
    """True when `path` is a file of at most `cap` bytes; False when it is no file, or went between the isfile and the size read (AUDIT-7)"""
    try:
        return os.path.isfile(path) and os.path.getsize(path) <= cap
    except OSError:
        return False


def ship_for(tests, cap=KIT_CAP, root=None):
    """the files the runner's kit needs for these tests: the tests, the repo's .py files they import (closed over
    their imports), and the repo files they name as a string literal - a test that loads tools/agent_cards.py by
    path or reads a fixture the import walk cannot see (measured 11-06: two of three files failed on the fleet on
    exactly that). `root` is the repo, for the selftest."""
    import ast
    root = root or ROOT
    seen = set(deps_of(tests, cap=cap, root=root))
    for f in sorted(seen):                      # KIT-WALK: the data files the tests' tools build by os.path.join
        if not f.endswith('.py'):
            continue
        for rel in joined_paths(os.path.join(root, *f.split('/'))):
            if rel.startswith('../'):                 # join(dirname(file), '..', ...): resolve against the file's folder
                rel = os.path.normpath(os.path.join(os.path.dirname(f), *rel.split('/'))).replace(os.sep, '/')
            full = os.path.join(root, *rel.split('/'))
            if rel not in seen and not rel.startswith('..') and _file_within(full, JOIN_MAX_MB * 1024 * 1024):
                seen.add(rel)
    for f in tests:
        try:
            tree = ast.parse(open(os.path.join(root, *f.split('/')), encoding='utf-8', errors='replace').read())
        except (OSError, SyntaxError, ValueError):
            continue
        for node in ast.walk(tree):
            # AUDIT-FIX 12-06 (finding 21): >= 200 dropped a literal of exactly 200 characters (a real path in this repo's tree)
            if not (isinstance(node, ast.Constant) and isinstance(node.value, str)) or len(node.value) > 200:
                continue
            lit = node.value
            if not re.search(r'\.(?:py|json|jsonl|md|txt|csv|html|tmpl|yml|yaml|ini|cfg|toml|xml|rst|sql|sh|js|css|tsv|png|jpg|jpeg|gif|svg|npy|npz|pkl|parquet)$', lit):    # AUDIT-5: a data or image file a test names too; .bin and no-extension names stay out (pinned)
                continue
            for base in (os.path.dirname(f), ''):
                rel = os.path.normpath(os.path.join(base, lit.replace('/', os.sep))).replace(os.sep, '/')
                # a rooted or drive literal ('/tools/x.py', a test's fake path) is no repo path: fleet_offload refuses it
                if rel.startswith(('..', '/')) or os.path.splitdrive(rel)[0] or rel in seen:
                    continue
                full = os.path.join(root, *rel.split('/'))
                if _file_within(full, 1024 * 1024):
                    seen.add(rel)
                    break
    return sorted(seen)


def _fleet(cmd, timeout=600):
    """(rc, output) of one tools/fleet_offload.py call"""
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(ROOT, 'tools', 'fleet_offload.py')] + cmd,
                           cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=timeout, **NOWIN)
        return r.returncode, (r.stdout or '') + (r.stderr or '')
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, fault_text(e, 'fleet_offload ' + (cmd[0] if cmd else ''))


def fault_text(e, what):
    """one line for a failed call: the class, what was called and how it ended, then the tail of what it printed (str(e)
    of a TimeoutExpired starts with the whole argv, so a cut at the head kept only the path of python.exe - 11-12)"""
    def _s(b):
        return (b.decode('utf-8', 'replace') if isinstance(b, bytes) else b or '').strip()
    if isinstance(e, subprocess.TimeoutExpired):
        t = e.timeout if isinstance(e.timeout, (int, float)) and not isinstance(e.timeout, bool) else 0
        # AUDIT-6: NaN is truthy and int(NaN) raises (inf too). AUDIT-FIX 12-06 (finding 3): '%.1f' said 1.2 s for a 1.234 s
        # limit, so a run that timed out close to its bound could not be told from one that timed out just past it
        secs = str(t) if not math.isfinite(t) else ('%d' % t if t == int(t) else str(t))
        head = 'TimeoutExpired: %s gave no answer in %s s' % (what, secs)
    elif isinstance(e, subprocess.CalledProcessError):
        head = 'CalledProcessError: %s exit %s' % (what, e.returncode)
    else:
        head = '%s: %s %s' % (type(e).__name__, what, str(e)[-200:])
    tail = ' | '.join((_s(getattr(e, 'stdout', None)) + '\n' + _s(getattr(e, 'stderr', None))).strip().splitlines()[-3:])
    return head + ('; its last output: ' + tail[-300:] if tail else '')


def _gh_env():
    """RUNNER-LANE-GH (engine 12-06 21:1xZ, measured): plain gh acts as this machine's default login, suspended since 11-14,
    so runners_check's `gh run view` never read run 47700245001 (done in 81 s) and waited its 1200 s out. With
    B4L_FLEET_TOKEN_FILE set (the fleet account fleet_offload already pushes and dispatches as), gh acts as that account:
    the token goes in the child's env only, never in argv or output. None = the default env, as before."""
    f = os.environ.get('B4L_FLEET_TOKEN_FILE', '').strip()
    if not f:
        return None
    try:
        with open(os.path.expanduser(f), encoding='utf-8') as fh:
            tok = fh.read().strip()
    except OSError:
        return None
    return dict(os.environ, GH_TOKEN=tok, GH_PROMPT_DISABLED='1') if tok else None


def _gh(args, timeout=120):
    env = _gh_env()
    try:
        r = subprocess.run(['gh'] + args, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=timeout, env=env, stdin=subprocess.DEVNULL, **NOWIN)
        out = (r.stdout or '') + (r.stderr or '')
        tok = (env or {}).get('GH_TOKEN')
        return r.returncode, out.replace(tok, '<token>') if tok else out
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, str(e)


def runners_on():
    """LAND-LOCAL (engine 11-14): the runner lane pushes a kit to GitHub and dispatches a workflow; both accounts are suspended since 11-14 00:00Z.
    It is OFF unless B4L_LAND_RUNNERS is 1, true, on or yes: every caller (engine_autoland, kill_fold daily, project_land's own check) is covered."""
    return os.environ.get('B4L_LAND_RUNNERS', '').strip().lower() in ('1', 'true', 'on', 'yes')


def runners_check(files, seconds=300, fleet=None, gh=None, extra=(), nodes=None):
    """[(file, rc, last, touched)] from the fleet's per-file pytest, sharded; None when the fleet does not answer, and None AT ONCE when the lane
    is off (runners_on: the default since 11-14): before any gh, git or subprocess call, with one line.
    The rows are the laptop check's rows: one per test file, in the order given. The kit carries the files and the
    repo's own files they import, and `extra` (engine_autoland ships tools/conftest.py); the script is
    studies/land_check.py. A list given as `nodes` gets every test's {node, outcome} (land_check's tests_<shard>.jsonl;
    KILL-FOLD's daily job pairs a tool's tests before and after its fold)."""
    if not runners_on():
        print('runners: off (GitHub suspended 11-14)')
        return None
    fleet, gh = fleet or _fleet, gh or _gh
    tests = [f for f in files if TEST_PATH.match(f)]
    if not tests:
        return []
    if not shutil.which('gh'):
        return None
    ship = ship_for(tests + [f for f in extra if f not in tests])
    size = 0
    for f in ship:
        try:
            size += os.path.getsize(os.path.join(ROOT, *f.split('/')))
        except OSError:
            return None
    if size > KIT_MAX_MB * 1024 * 1024:
        print('  runners: the kit would be %.0f MB > %d; the laptop check runs' % (size / 1048576.0, KIT_MAX_MB))
        return None
    shards = max(1, min(MAX_SHARDS, (len(tests) + FILES_PER_SHARD - 1) // FILES_PER_SHARD))
    import tempfile
    fdir = tempfile.mkdtemp(prefix='land_check_args_')
    af, ff = os.path.join(fdir, 'args.json'), os.path.join(fdir, 'files.txt')
    with open(af, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump([json.dumps(tests), str(seconds)], fh)      # the workflow stringifies each arg: a list would arrive as a repr
    with open(ff, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(','.join(ship))                             # @file: a 1,000-file landing is over Windows' 32 K command line
    try:
        rc, out = fleet(['study', '--script', 'studies/land_check.py', '--args', '@' + af, '--files', '@' + ff,
                         '--shards', str(shards), '--timeout', str(RUN_MINUTES), '--python', '3.12'], timeout=STUDY_DISPATCH_S)
    finally:
        shutil.rmtree(fdir, ignore_errors=True)
    m = re.search(r'study run (\d+):.*?https://github\.com/([^/\s]+/[^/\s]+)/actions/runs/\d+', out)
    if rc or not m:
        print('  runners: the study did not dispatch (rc %s: %s); the laptop check runs'
              % (rc, ' | '.join(out.strip().splitlines()[-2:])[-400:]))
        return None
    rid, repo = m.group(1), m.group(2)
    print('  runners: %d files on %d shard(s), run %s' % (len(tests), shards, rid))
    deadline = time.time() + RUN_WAIT_S
    while time.time() < deadline:
        rc, out = gh(['run', 'view', rid, '-R', repo, '--json', 'status,conclusion'])
        try:
            got = json.loads(out)
        except ValueError:
            got = {}
        if got.get('status') == 'completed':
            if got.get('conclusion') != 'success':
                print('  runners: run %s ended %s; the laptop check runs' % (rid, got.get('conclusion')))
                return None
            break
        time.sleep(15)
    else:
        print('  runners: run %s did not finish in %d s; the laptop check runs' % (rid, RUN_WAIT_S))
        try:                       # RUNNER-ABANDON (engine 12-08): a queued run nobody reads would take a runner slot later; best-effort
            crc, cout = gh(['run', 'cancel', rid, '-R', repo])
            if crc:
                print('  runners: the cancel of run %s failed (rc %s: %s)' % (rid, crc, str(cout).strip()[-200:]))
        except Exception as e:
            print('  runners: the cancel of run %s failed (%s)' % (rid, e))
        return None
    rc, out = fleet(['study-fetch', '--run', rid], timeout=600)
    if rc:
        print('  runners: the fetch of run %s failed; the laptop check runs' % rid)
        return None
    base = os.path.join(ROOT, 'studies', 'out', 'fleet', rid)
    rows, got_nodes = {}, []
    for sh in range(shards):
        p = os.path.join(base, str(sh), 'files', 'rows_%d.json' % sh)
        if not os.path.isfile(p):
            print('  runners: shard %d of run %s came back without rows; the laptop check runs' % (sh, rid))
            return None
        try:
            got = json.load(open(p, encoding='utf-8'))
        except ValueError:
            return None
        for f, r, last, touched in got:
            rows[f] = (f, r, last, touched)
        tp = os.path.join(base, str(sh), 'files', 'tests_%d.jsonl' % sh)
        if nodes is not None:
            if not os.path.isfile(tp):                       # AUDIT-8: rows without their outcomes would pair a fold against a partial list
                print('  runners: shard %d of run %s came back without its test outcomes; the laptop check runs' % (sh, rid))
                return None
            try:
                shard_nodes = [json.loads(ln) for ln in open(tp, encoding='utf-8') if ln.strip()]
            except (OSError, ValueError):
                print('  runners: shard %d of run %s came back with unreadable test outcomes; the laptop check runs' % (sh, rid))
                return None
            if not shard_nodes:
                print('  runners: shard %d of run %s came back without its test outcomes; the laptop check runs' % (sh, rid))
                return None
            got_nodes.extend(shard_nodes)
    if any(f not in rows for f in tests):
        print('  runners: run %s answered %d of %d files; the laptop check runs' % (rid, len(rows), len(tests)))
        return None
    if nodes is not None:
        nodes.extend(got_nodes)                          # whole or not at all
    return [rows[f] for f in tests]


def check(files, deps='', seconds=300, runners=None):
    """[(file, rc, last, touched)] for every test file: the fleet's rows when it answers, else the laptop's own
    check (one line says the fleet did not). `runners` is the fleet path, injected by the selftest."""
    rows = (runners or runners_check)(files, seconds=seconds)
    if rows is None:
        return laptop_check(files, deps, seconds)
    return [tuple(r) for r in rows]


def live_cmdline(pid):
    """the command line of the live process `pid`, or None when there is none. psutil where it is installed; /proc
    where it is not (the Ubuntu runners have no psutil: 11-13 the lock check took a live holder's lock over there)"""
    if not isinstance(pid, int) or isinstance(pid, bool) or pid <= 0:      # AUDIT-10: NaN, inf, None or text is no process
        return None
    try:
        import psutil
    except ImportError:
        try:
            return open('/proc/%d/cmdline' % pid, 'rb').read().replace(b'\0', b' ').decode('utf-8', 'replace')
        except OSError:
            return None
    return ' '.join(psutil.Process(pid).cmdline()) if psutil.pid_exists(pid) else None


def take_lock(lock, needle=''):
    """0 once `lock` is ours; else the pid of the live process that holds it. A lock left by a dead process is taken over
    (with a needle, a live pid whose command line lacks it is a reused pid: dead too)"""
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
        return 0
    except FileExistsError:
        try:
            old = int(open(lock).read().strip() or 0)
            cmd = live_cmdline(old) if old else None
            if cmd is not None and needle in cmd:
                return old
        except Exception:                                   # noqa: BLE001 (an unreadable lock, a process gone while we looked)
            pass
        open(lock, 'w').write(str(os.getpid()))
        return 0


LOOP_EVERY = 120          # seconds between two land runs
LOOP_RUN_SECONDS = 3600   # one land run's limit (a run checks every new file alone, 300 s each at most)


def land_once(seconds=LOOP_RUN_SECONDS):
    """one `land` in its own process (so each run reads the code as it is now); (rc, its output lines)"""
    try:
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.abspath(__file__), 'land'], cwd=ROOT, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=seconds, **NOWIN)
        return r.returncode, ((r.stdout or '') + (r.stderr or '')).splitlines()
    except subprocess.TimeoutExpired:
        return 124, ['time limit %d s' % seconds]


def loop(every=LOOP_EVERY, once=False, run=None, sleep=time.sleep, lock=None, max_runs=0):
    """11-06: landing ran only as the orchestrator's background job, started once per orchestrator cycle (50-107 min apart, and a
    cycle that fails never gets to it): at 03:10Z 266 PASS rows had waited since 01:17Z, the job having died once on a hub
    timeout. This keeps `land` running as the PASS answers arrive: a run, `every` seconds, a run. A run that fails or times out
    is noted and the next one follows; the loop ends only when stopped (or after one run with once, or max_runs). One loop at
    a time; `land` itself still takes the writer lock, so the orchestrator's job and this loop never write together.
        python tools/project_land.py loop [--every 120] [--once]          (start it detached: output is one line per run)"""
    lock = lock or STATE + '.loop'
    old = take_lock(lock, 'project_land')
    if old:
        print('project_land loop: already running (pid %d)' % old)
        return 0
    runs = 0
    try:
        while True:
            t0 = time.time()
            try:
                rc, lines = (run or land_once)()
            except Exception as e:                          # noqa: BLE001 (the loop must outlive any one run)
                rc, lines = 1, ['ERR %s' % str(e)[:200]]
            runs += 1
            key = [x.strip() for x in lines if x.strip().startswith(('landed', 'held', 'HOLD', 'project_land', 'ERR', 'time limit')) or 'Error' in x]
            print('%s land rc %s %.0f s%s' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), rc, time.time() - t0,
                                              (': ' + ' | '.join(key)[:400]) if key else ''), flush=True)
            if once or (max_runs and max_runs > 0 and runs >= max_runs):          # AUDIT-11: a negative or NaN count is no limit
                return 0 if rc == 0 else 1
            sleep(every)
    finally:
        try:
            os.remove(lock)
        except OSError:
            pass


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['loop']:
        rest = argv[1:]
        every = LOOP_EVERY
        if '--every' in rest:
            i = rest.index('--every') + 1
            try:
                every = int(rest[i])                    # AUDIT-FIX 12-06 (finding 6): '--every' last in argv indexed past its end
            except (IndexError, ValueError):
                print('project_land loop: --every needs a number of seconds; using %d' % LOOP_EVERY)
            if every < 0:
                print('project_land loop: --every must not be negative', file=sys.stderr)
                return 3
        return loop(every, once='--once' in rest)
    if argv[:1] == ['check']:                                  # check [--deps DIR] FILE...: each alone, in a worktree, a temp home
        rest = argv[1:]
        deps = ''
        if rest[:1] == ['--deps']:
            if len(rest) < 2:
                print('project_land check: --deps needs a DIR', file=sys.stderr)
                return 3
            deps, rest = rest[1], rest[2:]
        bad = 0
        for f, rc, last, touched in check(rest, deps):
            bad += rc != 0 or bool(touched)
            print('%-44s rc %s  %s%s' % (f, rc, last[:240],('  WROTE ' + ', '.join(touched)) if touched else ''))
        return 1 if bad else 0
    cmd = argv[0] if argv else 'list'
    if cmd == 'prune':                  # 11-08: the hourly job; a quiet stretch with no land let held files age past 3 days
        # 2 h before the stop hook's 3-day line: an hourly job at exactly 3 days left an hour in which aged files sat there
        print('pruned %d held row folder(s)' % len(prune_held(days=HELD_DAYS - 2 / 24)))
        return 0
    if cmd in ('land', 'apply'):
        # 11-08: files age past 3 days between holds too; every land run sweeps them. AUDIT-FIX 12-06 (finding 11): the sweep
        # removes files of held rows, so it takes the one-writer lock like every other writer - two land commands used to
        # prune the same folder at once, one of them inside its commit section
        sweep = STATE + '.lock'
        holder = take_lock(sweep)
        if holder:
            print('project_land: another writer runs (pid %d); the held sweep waits for the next run' % holder)
        else:
            try:
                print('pruned %d held row folder(s)' % len(prune_held()))
            finally:
                try:
                    os.remove(sweep)
                except OSError:
                    pass
    if cmd in ('apply', 'reland', 'recover'):
        # 11-03: two writers of the state file (the orchestrator's land job and a reland by hand) overwrote each other and
        # four released rows came back held. One writer at a time: a second one leaves at once.
        # LAND-ON-RUNNERS (11-06): `land` is not here - its check runs on the fleet and takes minutes, so only its commit
        # takes this lock (land() -> commit_lock()); the state write belongs to that same held section.
        lock = STATE + '.lock'
        old = take_lock(lock)
        if old:
            print('project_land: another writer runs (pid %d)' % old)
            return 0
        try:
            return _main(cmd, argv)
        finally:
            try:
                os.remove(lock)
            except OSError:
                pass
    return _main(cmd, argv)


CACHE = os.path.expanduser('~/B4L/agents/engine/land_cache')


def recover_rows(st, cache=CACHE):
    """RECOVER (11-03): answers judged FAIL only because their diff did not apply. A run that wiped the agent's tree made the
    diff 'delete' ~1,877 files around a real change (room_ws.diff leaves lost files out since kit 1a776354); the cached
    diffs were slimmed to their real sections. Each task's newest try whose judge said 'does not apply' and that changes no
    existing file (an engine edit belongs to invent_screen) comes back as a row, through the same check as a PASS."""
    import glob
    best = {}
    for p in glob.glob(os.path.join(cache, '*', 'room_r*_project', 'answers', '*', 'PJ*.diff')):
        m = re.match(r'(PJ\d+)\.(\d+)\.diff$', os.path.basename(p))
        if not m or m.group(1) in st:
            continue
        try:
            jw = json.dumps(json.load(open(p + '.judge.json', encoding='utf-8')).get('why') or '')
        except (OSError, ValueError):
            continue
        if 'does not apply' not in jw and 'patch failed' not in jw:
            continue
        try:
            text = open(p, encoding='utf-8', errors='replace').read()
        except OSError:                                    # AUDIT-12: the diff went between the glob and the read
            continue
        parts = split_diff(text)
        if not parts or any('new file mode' not in d.split('@@', 1)[0] for d in parts.values()):
            continue                                       # it edits an existing file: not a cover card
        if len(parts) > 10:
            continue                                       # PJ1440 copied the whole tree under compute/compute/: never a cover answer
        if m.group(1) not in best or int(m.group(2)) > best[m.group(1)][0]:
            runner = re.search(r'room_r(\d+)_project', p).group(1)
            best[m.group(1)] = (int(m.group(2)), {'answer': text, 'runner': runner, 'title': 'recovered ' + os.path.basename(p)})
    return {k: v for k, (_n, v) in best.items()}


def clear_leftovers(parts, before, root=None, tracked=None):
    """the part files an EARLIER pass of this tool applied and never committed: untracked, older than this pass (`before`), so
    removed and applied again by this row's own diff. 11-07 00:2xZ (engine): two landing passes that hung or were stopped left
    953 applied test files (20-21Z); each made its row 'conflict: already exists in working directory' on every later pass,
    so it never landed. A file this pass wrote (newer) or one git tracks is never touched (reland's rule, applied here)."""
    root = root or ROOT
    tracked = tracked or (lambda f: subprocess.run(['git', 'ls-files', '--error-unmatch', f], cwd=root, capture_output=True,
                                                   **NOWIN).returncode == 0)
    gone = []
    for f in parts:
        full = os.path.join(root, f)
        try:
            if os.path.isfile(full) and os.path.getmtime(full) < before and not tracked(f):
                os.remove(full)
                gone.append(f)
        except OSError:
            continue
    return gone


def _main(cmd, argv):
    if cmd == 'recover':
        st = load()
        rows = recover_rows(st)
        print('recover: %d answers failed only on a wiped tree come back for the check' % len(rows))
        cmd = 'land'
    elif cmd == 'recommit':                                     # it needs the state only: never the hub's answers (that read took 10 min)
        rows, st = {}, load()
    else:
        rows, st = pass_rows(), load()
    if cmd == 'recommit':                                       # rows recorded as landed whose commit failed (their files untracked)
        lost = stranded(st)
        if not lost:
            print('recommit: no stranded row')
            return 0
        lock = commit_lock()
        if lock is None:
            print('recommit: the state is held by another writer')
            return 0
        try:
            ids = sorted(lost)
            ok, err = commit_paths(ids, [f for k in ids for f in lost[k]])
        finally:
            try:
                os.remove(lock)
            except OSError:
                pass
        print('recommit: %d rows (%d files)%s' % (len(lost), sum(len(v) for v in lost.values()), '' if ok else ': commit failed ' + err))
        if ok:
            print('  push: %s' % push_head())
        return 0 if ok else 1
    if cmd == 'reland':                                         # a held row whose diff now lands more files (its module): again
        n = 0
        fill_slim({k: rows[k] for k, e in st.items() if e.get('held') and k in rows})   # a slimmed answer is read back from its run
        for k, e in list(st.items()):
            if e.get('held') and k in rows and set(test_parts(rows[k].get('answer') or '')) - set(e.get('files') or []):
                for f in e.get('files') or []:
                    q = subprocess.run(['git', 'ls-files', '--error-unmatch', f], cwd=ROOT, capture_output=True, **NOWIN)
                    if q.returncode and os.path.isfile(os.path.join(ROOT, f)):     # untracked: this tool wrote it, the diff writes it again
                        os.remove(os.path.join(ROOT, f))
                del st[k]
                n += 1
        json.dump(st, open(STATE, 'w', encoding='utf-8'), indent=1)
        print('reland: %d held rows will be landed again with their modules' % n)
        return 0
    # 11-03: an invent or build card's test needs its engine edit, which this tool never lands, so every one was held after a
    # clean-worktree run (172 held, the orchestrator's cycle at 34+ minutes). tools/invent_screen.py owns those rows.
    rows = {k: v for k, v in rows.items() if not ENGINE_KNOB.match(str(v.get('title') or ''))}
    want = set(argv[1:]) if argv[:1] == [cmd] else set(argv)   # argv may carry the cmd (main) or only the ids (a direct call)
    todo = {k: v for k, v in rows.items() if k not in st and (not want or k in want)}
    FILL_DEADLINE[0] = time.time() + FILL_BUDGET_S
    filled = fill_slim(todo)
    applied, dup_recorded = {}, False
    filled += fill_slim(todo, need=lambda v: judge(v)[0] == 'cut')       # a diff cut at the old 4,000 cap: whole in the artifact
    if filled:
        print('%d answer(s) the done file had slimmed or cut, read back from their runs\' artifacts' % filled)
    t0 = time.time()
    for k in sorted(rows):
        if k in st or (want and k not in want):
            continue
        if cmd in ('apply', 'land'):
            gone = clear_leftovers(test_parts(rows[k].get('answer') or ''), t0)
            if gone:
                print('%s: %d file(s) an earlier pass applied and never committed, removed before the check: %s' % (k, len(gone), ','.join(gone)))
        state, parts, why = judge(rows[k])
        if state == 'ok':
            parts = {p: d for p, d in parts.items() if re.search(r'(?m)^\+\s*def test_', d) or not TEST_PATH.match(p)}   # a scratch file with no test is left out; a module a test imports stays (test_parts chose it)
            if not any(TEST_PATH.match(p) for p in parts):
                parts = {}
            if not parts:
                state, why = 'none', 'no test function in the new files'
        print('%s r%s %-8s %s %s' % (k, rows[k].get('runner', '?'), state, ','.join(parts), why))     # AUDIT-13
        for w in risks(parts):
            print('  CHECK before commit: %s' % w)
        if cmd in ('apply', 'land') and state == 'dup':                              # recorded once, never listed again
            st[k] = {'at': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'files': [], 'dup_of_landed': ','.join(parts)}
            dup_recorded = True
        if cmd in ('apply', 'land') and state == 'ok':
            good, why = git_apply(''.join(parts.values()), check=False)
            if good:
                st[k] = {'at': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'files': list(parts)}
                applied[k] = parts
                _wrote_now(k, [f for f in parts if TEST_PATH.match(f)])
            else:
                print('  apply failed: %s' % why)
    if cmd == 'apply':
        json.dump(st, open(STATE, 'w', encoding='utf-8'), indent=1)      # `land` writes it in its held commit section
    if cmd == 'land' and applied:
        return land(applied, st)
    if cmd == 'land' and dup_recorded:                     # nothing to commit, but the dup record must reach STATE
        lock = commit_lock()
        if lock is None:
            print('project_land: the state stayed held by another writer; no commit this run')
            return 0
        try:
            json.dump(st, open(STATE, 'w', encoding='utf-8'), indent=1)
        finally:
            try:
                os.remove(lock)
            except OSError:
                pass
    return 0


HOME_SET = re.compile(r'''^(\s*)monkeypatch\.setenv\((['"])HOME\2,\s*(.+)\)\s*$''')


def win_home(text):
    """(text, n): after each monkeypatch.setenv('HOME', X) line, the same for USERPROFILE (Windows reads it, not HOME).
    11-02: nine held tests in one day set HOME only; on this laptop one of them would have written the real scoreboard."""
    lines, out, n = text.split('\n'), [], 0
    for i, ln in enumerate(lines):
        out.append(ln)
        m = HOME_SET.match(ln)
        if m and not (i + 1 < len(lines) and 'USERPROFILE' in lines[i + 1]):
            out.append('%smonkeypatch.setenv(%sUSERPROFILE%s, %s)' % (m.group(1), m.group(2), m.group(2), m.group(3)))
            n += 1
    return '\n'.join(out), n


def commit_lock(wait=120, lock=None):
    """the state file's one-writer lock, taken for the COMMIT ONLY (LAND-ON-RUNNERS: the check used to hold it for the
    whole landing, hours). The lock path when ours, None when another writer held it past `wait`."""
    lock = lock or (STATE + '.lock')
    if wait != wait:                                    # AUDIT-14: a NaN wait made `end` NaN, so the loop below never ended
        wait = 120
    end = time.time() + wait
    while True:
        old = take_lock(lock)
        if not old:
            return lock
        if time.time() >= end:
            return None
        time.sleep(2)


def _text_now(f):
    """the file as it stands now, every line prefixed '+' (risks reads added lines); '' when it is not there any more.
    AUDIT-FIX 12-06 (finding 1): a file the apply never wrote - or one that went since - risks nothing, and reading the
    stale diff as if it were the file both invents a risk from text nobody wrote and hides the real state."""
    try:
        return ''.join('+' + ln for ln in open(os.path.join(ROOT, f), encoding='utf-8', errors='replace'))
    except OSError:
        return ''


_WROTE = {}          # (row id) -> {root: the applied paths that were on disk right after git_apply wrote them}


def _wrote_now(k, files, root=None):
    """"remember which of a row's applied paths exist right after the apply (root-aware: a fixture's root differs)."""
    root = root or ROOT
    _WROTE.setdefault(k, {})[root] = set(f for f in files if os.path.exists(os.path.join(root, *str(f).split('/'))))


def _applied_gone(files, root=None, wrote=None):
    """the files this landing applied that are not on disk now: a landing wrote a file and it went before verdicts ran.
    CODEX-ANSWER 12-08 (finding 2) held only what git TRACKS, which is the wrong half: a landing's NEW test file is
    untracked until the commit, so a checked one deleted before the verdicts still landed good with the file absent
    (CODEX-VERIFY 12-09 on this function, line 1068). Every name here is a row of `applied`, which land() fills only
    after git_apply answered good (project_land.py:1000-1002), so a path a brief merely names - a synthetic one - never
    reaches this list and is never a hold."""
    root = root or ROOT
    wrote = set(wrote or ())        # a path the apply did not write is not 'gone': it was never here
    return set(f for f in files if f in wrote and not os.path.exists(os.path.join(root, *str(f).split('/'))))


def verdicts(applied, res):
    """(the row ids that land, {row id: [why it is held]}) from the check's rows; the risks read the files as they
    stand now. One decision for both paths: the fleet's rows and the laptop's are the same shape."""
    good, why = [], {}
    for k, parts in sorted(applied.items()):
        w = ['%s rc %s %s' % (f, res[f][0] if f in res else 1, res[f][1][:160] if f in res else 'no check result')
             for f in parts if TEST_PATH.match(f) and res.get(f, (1,))[0] != 0]       # AUDIT-30: a file with no row is held, not a KeyError
        # CODEX-ANSWER 12-08 (finding 2), tightened by CODEX-VERIFY 12-09: a test file checked green and gone at verdict
        # time was 'risk-free' and its row landed good with the file absent. Hold it, tracked or written by this apply:
        # a green that a missing file cannot back is not a green.
        gone = _applied_gone([f for f in parts if TEST_PATH.match(f) and f in res and res[f][0] == 0],
                               wrote=(_WROTE.get(k) or {}).get(ROOT) or set())
        w += ['%s checked (rc 0) and gone now: the row is held until the file is back' % f for f in parts if f in gone]
        w += ['%s wrote %s' % (f, ', '.join(res[f][2])) for f in parts if res.get(f) and len(res[f]) > 2 and res[f][2]]
        w += risks({f: _text_now(f) for f in parts})   # the files as they stand now (win_home above): a vanished one is empty
        if w:
            why[k] = w
        else:
            good.append(k)
    return good, why


def land(applied, st, runners=None):
    """check every applied test file alone (check(): the fleet first, the laptop when it does not answer) and commit the
    rows whose files all pass, write no tracked file and carry no flagged risk; a held row's files stay untracked here
    for the leader, with the reason. The writer lock is taken for the commit only, so a landing no longer holds it while
    the files are checked."""
    files = [f for parts in applied.values() for f in parts]
    for f in files:                                       # the one fix that is always safe: the Windows home next to HOME
        path = os.path.join(ROOT, f)
        try:
            text, n = win_home(open(path, encoding='utf-8').read())
            if n:
                open(path, 'w', encoding='utf-8', newline='\n').write(text)
                print('  %s: USERPROFILE set next to HOME (%d)' % (f, n))
        except OSError as e:                                  # AUDIT-16: said, not silent (a file gone since the apply is held by the check)
            print('  %s: not read for the USERPROFILE fix (%s)' % (f, type(e).__name__))
    res = {f: (rc, last, touched) for f, rc, last, touched in (check(files) if runners is None else check(files, runners=runners))}
    good, why = verdicts(applied, res)
    for k in sorted(why):
        for w in why[k]:
            print('  HOLD %s: %s' % (k, w))
    lock = commit_lock()
    if lock is None:
        print('project_land: the state stayed held by another writer; no commit this run')
        return 0
    rc = 0
    try:
        for k, ws in why.items():
            st[k]['held'] = '; '.join(ws)[:400]
            st[k]['held_dir'] = hold_out(k, applied[k], ws)
        json.dump(st, open(STATE, 'w', encoding='utf-8'), indent=1)
        if good:
            paths = [f for k in good for f in applied[k]]
            ok, err = commit_paths(good, paths)
            print('landed %d rows (%d files)%s' % (len(good), len(paths), '' if ok else ': commit failed ' + err))
            if ok:
                print('  push: %s' % push_head())
            else:
                rc = 1                     # AUDIT-FIX 12-06 (finding 14): a commit that failed was reported as a landed run
    finally:
        try:
            os.remove(lock)
        except OSError:
            pass
    print('held %d rows: %s' % (len(why), ' '.join(sorted(why)) or '-'))
    return rc


def commit_msg(ids, n_files, why='project room cover cards'):
    """the landing commit's message: at most 60 row ids named, the rest counted (a pass of 1,100 rows named them all)"""
    ids = list(ids)
    head = ' '.join(ids[:60]) + (' and %d more' % (len(ids) - 60) if len(ids) > 60 else '')
    return ('Land %s (%s): %d test files, each passed alone in a clean worktree (project_land land)\n\n'
            'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>' % (head, why, n_files))


def commit_paths(ids, paths, run=None):
    """(ok, error): add and commit exactly these paths, the list on stdin (--pathspec-from-file), never on the command line.
    11-07 00:4xZ (engine): a pass of about 1,100 rows put every path on the command line and Windows refused it ([WinError
    206] the filename or extension is too long) after the state file had already recorded the rows: nothing was committed."""
    run = run or subprocess.run
    if not paths:                                         # AUDIT-17: no pathspec would commit whatever else is staged
        return False, 'no paths to commit'
    spec = ''.join(f + chr(10) for f in paths)
    a = run(['git', 'add', '--pathspec-from-file=-'], cwd=ROOT, input=spec, capture_output=True, text=True, **NOWIN)
    if a.returncode:
        return False, (a.stderr or '')[-200:]
    pf = pathspec_file(spec)
    try:
        r = run(['git', 'commit', '-q', '-F', '-', '--pathspec-from-file=' + pf], cwd=ROOT,
                input=commit_msg(ids, len(paths)), capture_output=True, text=True, **NOWIN)
    finally:
        try:
            os.remove(pf)                                 # AUDIT-31: one land_paths_*.txt was left in the temp folder per landing
        except OSError:
            pass
    return r.returncode == 0, (r.stderr or '')[-200:]


def push_head(run=None):
    """push the landing commit to origin master: 'pushed', or why not. 11-08 (engine): a land commit stayed local, and while
    HEAD was ahead of origin card_supply sent no batch ('HEAD is not pushed') and the agents' snapshot could not be published
    ('not on any remote branch'), so the free fleet stood at 0-4 of 113 working for hours. A rejected push merges origin
    first (no rebase: other agents' merges stay as they are); a merge that conflicts is aborted and said, never forced."""
    run = run or subprocess.run
    git = lambda *a: run(['git'] + list(a), cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace',
                         timeout=180, **NOWIN)
    try:
        for attempt in range(2):
            p = git('push', '-q', 'origin', 'HEAD:master')
            if p.returncode == 0:
                return 'pushed' if attempt == 0 else 'pushed after merging origin'
            if attempt:
                return 'push refused: ' + (p.stderr or '').strip()[-160:]
            m = git('pull', '-q', '--no-rebase', '--no-edit', 'origin', 'master')
            if m.returncode:
                git('merge', '--abort')
                return 'merge with origin refused, aborted: ' + ((m.stderr or '') + (m.stdout or '')).strip()[-160:]
    except subprocess.TimeoutExpired:
        return 'push timed out'
    return 'push refused'


def pathspec_file(spec):
    """the path list in a temp file (git commit reads its message from stdin, so the paths need a file of their own)"""
    import tempfile
    fd, path = tempfile.mkstemp(prefix='land_paths_', suffix='.txt')
    with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as f:
        f.write(spec)
    return path


def stranded(st, root=None, tracked=None):
    """{row id: [files]}: rows the state records as landed (files, no hold, no dup) whose files all exist untracked - a pass
    that recorded them and then failed to commit (11-07: 1,100 rows after the WinError 206 crash)"""
    root = root or ROOT
    if tracked is None:                                   # ONE git read: a call per file took over 10 min over 5,000 rows (11-07)
        # T40: plain `git ls-files` C-quotes a non-ASCII name ("caf\303\251.txt"), so a TRACKED file read as untracked and
        # its row was reported stranded. -z never quotes: the listing is NUL-separated names, as they are on disk.
        try:
            r = subprocess.run(['git', 'ls-files', '-z'], cwd=root, capture_output=True, text=True,
                               encoding='utf-8', errors='replace', **NOWIN)
        except OSError:
            return {}
        if r.returncode:
            return {}                                    # no tracked set to read: strand nothing, never everything
        names = set(n for n in (r.stdout or '').split('\0') if n)
        tracked = names.__contains__
    out = {}
    for k, e in st.items():
        fs = (e or {}).get('files') or []
        if not fs or e.get('held') or e.get('dup_of_landed'):
            continue
        if all(os.path.isfile(os.path.join(root, f)) for f in fs) and not any(tracked(f) for f in fs):
            out[k] = fs
    return out


HELD_DIR = os.path.join(os.path.expanduser('~'), 'B4L', 'agents', 'engine', 'tmp', 'held')


HELD_DAYS = 3


def prune_held(held_dir=None, days=HELD_DAYS, now=None):
    """remove held rows' files older than `days`, and the folders that empties (11-08: no sweep ever removed them, so 98 files
    of held rows sat in engine's tmp and the stop hook held every turn). The row's diff stays in its answer, so `reland`
    never needs this folder. -> the folders removed"""
    held_dir, cut = held_dir or HELD_DIR, (time.time() if now is None else now) - days * 86400      # AUDIT-20: now=0 is the epoch
    gone = []
    try:
        rows = os.listdir(held_dir)
    except OSError:
        return gone
    for k in rows:
        d = os.path.join(held_dir, k)
        if not os.path.isdir(d):
            continue
        # file by file: a row held again keeps a newer WHY.txt beside a moved file of days ago (shutil.move keeps its mtime)
        for dp, _ds, fs in os.walk(d):
            for f in fs:
                q = os.path.join(dp, f)
                try:
                    if os.path.getmtime(q) < cut:
                        os.remove(q)
                except OSError:
                    pass
        for dp, _ds, _fs in sorted(os.walk(d), key=lambda w: -len(w[0])):
            try:
                os.rmdir(dp)                    # only an emptied folder goes
            except OSError:
                pass
        if not os.path.isdir(d):
            gone.append(k)
    return gone


def hold_out(k, parts, why, root=None, held_dir=None):
    """a held row's untracked files leave the checkout (Rule 1, 11-03: 112 held engine tests sat untracked in engine_v9 for a
    day): each goes to <held_dir>/<row>/<its path>, with WHY.txt; the sweep's tmp rule removes them after 3 days. A file
    git tracks is never moved. Returns the row's folder."""
    root, held_dir = root or ROOT, held_dir or HELD_DIR
    d = os.path.join(held_dir, k)
    for f in parts:
        src = os.path.join(root, f)
        q = subprocess.run(['git', 'ls-files', '--error-unmatch', f], cwd=root, capture_output=True, **NOWIN)
        if q.returncode and os.path.isfile(src):
            os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
            shutil.move(src, os.path.join(d, f))
    os.makedirs(d, exist_ok=True)
    prune_held(held_dir)
    # again after the prune: a row held with no file moved has an empty folder, which the prune removes (11-12: the
    # WHY.txt write then raised FileNotFoundError, the first time a row was held with no file to move)
    os.makedirs(d, exist_ok=True)
    # 11-08: written only when the reason changes. Each pass re-holds the row, and rewriting the same WHY.txt made the
    # folder look new, so the sweep's 3-day rule never removed the held test inside it (5 tests of 11-04 still sat here)
    p, text = os.path.join(d, 'WHY.txt'), '\n'.join(why) + '\n'
    try:
        same = open(p, encoding='utf-8').read() == text
    except OSError:
        same = False
    if not same:
        open(p, 'w', encoding='utf-8').write(text)
    return d


RISKS = [(r'(?m)^.*(?:open\(|write|mkdir|makedirs|setattr|copy|rename|unlink|remove).*/tmp/.*$|^.*/tmp/.*(?:open\(|write|mkdir|makedirs|copy|rename).*$', 'writes under /tmp (a real folder here): use tmp_path'),   # a /tmp path only as text is fine
         (r'\bpsutil\b|\bos\.kill\(|\.terminate\(\)|\btaskkill\b|\bsignal\.(?:signal|alarm|setitimer|pthread_kill|raise_signal|SIG[A-Z]+)\b', 'touches processes: the sandbox has no psutil, here a real kill runs (11-02: test_cc_inbox_watch killed the shell)'),
         (r"""setenv\(\s*['"]HOME['"]|environ\[\s*['"]HOME['"]\s*\]\s*=""", "sets HOME only: on Windows expanduser reads USERPROFILE"),   # 11-02: os.environ['HOME'] = too (PJ1354 wrote into the real studies/out)
         # 11-02 PJ2008: test_coverage_shim wrote every engine line into the running coverage data to pass the judge
         (r'Coverage\.current|\.add_lines\(|\.add_arcs\(|sys\.settrace|sys\.setprofile|sys\.monitoring',
          'touches the coverage measurement (games the judge): take that test out, keep the real ones')]


# 11-02 (PJ1207 test_app_compute.py, held for a false alarm): a test that fakes psutil (sys.modules['psutil'] = a stub or
# None) never reaches the real one; a kill word (os.kill, terminate, taskkill, signal.) is still flagged on its own
FAKED_PSUTIL = re.compile(r'''sys\.modules\W+["']psutil["']|ModuleType\(\s*["']psutil["']''')


def risks(parts):
    """what a landed test may do on this laptop that the Linux sandbox never showed: run it with its name out of the command line first"""
    out = []
    for p, d in parts.items():
        # AUDIT-22, AUDIT-FIX 12-06 (finding 4): a diff header is a '+++ ' line right after its '--- ' line. Every other '+++'
        # line is added content: excluding all of them dropped an added line whose own text starts with '++' from the risk scan
        # CODEX-ANSWER 12-08 (finding 4): "right after its '--- ' line" is not enough - a hunk that REMOVES a line beginning
        # '-- ' (diff line '--- x') and ADDS one beginning '++ ' (diff line '+++ x') paired them and the added line was
        # dropped. A header lives BEFORE the first '@@'; from the first hunk on every '+++ ' line is content.
        lines = (d if isinstance(d, str) else '').splitlines()
        first_hunk = next((i for i, l in enumerate(lines) if l.startswith('@@')), len(lines))
        added = '\n'.join(l[1:] for i, l in enumerate(lines)
                          if l.startswith('+') and not (i < first_hunk and l.startswith('+++ ')))
        for pat, why in RISKS:
            m = [x.group(0) for x in re.finditer(pat, added)]
            if m and all(x == 'psutil' for x in m) and FAKED_PSUTIL.search(added):
                continue                         # every hit is psutil and the file puts its own psutil in sys.modules: nothing real runs
            if m and 'HOME only' in why and 'USERPROFILE' in added:
                continue                         # the file sets the Windows home too
            if m:
                out.append('%s %s' % (p, why))
    return out


def selftest():
    d = ('diff --git a/tools/_tmp.py b/tools/_tmp.py\nnew file mode 100644\n--- /dev/null\n+++ b/tools/_tmp.py\n@@ -0,0 +1 @@\n+x = 1\n'
         'diff --git a/tools/test_zz_land.py b/tools/test_zz_land.py\nnew file mode 100644\n--- /dev/null\n+++ b/tools/test_zz_land.py\n@@ -0,0 +1,2 @@\n+def test_x():\n+    assert 1\n'
         'diff --git a/tools/calc.py b/tools/calc.py\n--- a/tools/calc.py\n+++ b/tools/calc.py\n@@ -1 +1 @@\n-a\n+b\n')
    n = [0, 0]

    def ok(c, what):
        n[0] += 1
        n[1] += bool(c)
        print('%s %s' % ('ok  ' if c else 'FAIL', what))
    ok(list(split_diff(d)) == ['tools/_tmp.py', 'tools/test_zz_land.py', 'tools/calc.py'], 'a diff splits by file')
    ok(list(test_parts(d)) == ['tools/test_zz_land.py'], 'only the new test file is kept (no scratch script, no target change)')
    d2 = d.replace('+def test_x():', '+import _tmp\n+def test_x():').replace('@@ -0,0 +1,2 @@\n+import', '@@ -0,0 +1,3 @@\n+import')
    ok(sorted(test_parts(d2)) == ['tools/_tmp.py', 'tools/test_zz_land.py'], 'a new module the new test imports lands with it')
    dv = ('diff --git a/studies/deriv_reach.py b/studies/deriv_reach.py\nnew file mode 100644\n--- /dev/null\n'
          '+++ b/studies/deriv_reach.py\n@@ -0,0 +1 @@\n+X = 1\n')
    ok(test_parts(dv) == {'studies/test_deriv_reach.py': '', 'studies/deriv_reach.py': dv},
       'a derivation module lands with its kept acceptance test from the repo (the check runs that test)')
    ok(test_parts(dv.replace('deriv_reach', 'deriv_nokept')) == {}, 'a new module with no kept test beside it is still none')
    # PATH-LOAD (SUPPLY-SPIN, engine's FIX): a test that loads a module by path names it as a string literal; the walk must
    # ship that module too (test_engine_cards alone on the runners: rc 2, 1 error in 0.14 s, the kit had no engine_cards.py)
    import tempfile as _tf
    _pl = _tf.mkdtemp(prefix='pathload_')
    os.makedirs(os.path.join(_pl, 'tools'))
    open(os.path.join(_pl, 'tools', 'm.py'), 'w', encoding='utf-8').write('X = 1\n')
    open(os.path.join(_pl, 'tools', 'test_t.py'), 'w', encoding='utf-8').write(
        'import importlib.util\nfrom pathlib import Path\nHERE = Path(__file__).resolve().parent\n'
        'spec = importlib.util.spec_from_file_location("m", HERE / "m.py")\n')
    ok(deps_of(['tools/test_t.py'], root=_pl) == ['tools/m.py', 'tools/test_t.py'],
       'PATH-LOAD: a test that loads a module by path pulls that module into the runner kit')
    shutil.rmtree(_pl, ignore_errors=True)
    ok(judge({'answer': d})[0] == 'ok', 'a whole new test file applies')
    ok(judge({'answer': d[:d.index('+    assert')]})[0] in ('cut', 'conflict'), 'a cut diff is refused')
    ok(judge({'answer': 'notes only'})[0] == 'none', 'an answer with no test file is none')
    dup = d.replace('tools/test_zz_land.py', 'tools/test_cc_read.py')
    ok(judge({'answer': dup})[0] == 'dup', 'a diff whose files are all in the repo already is a duplicate, not a conflict')
    # FAULT-TEXT (engine 71224): a runner fault says its class, its seconds or rc, and the TAIL - 11-12's log kept only
    # the head of str(TimeoutExpired), i.e. the argv, and never said what timed out
    _argv = ['C:/Python312/python.exe', '-X', 'utf8', 'tools/fleet_offload.py', 'study', '--script', 'studies/land_check.py']
    _te = fault_text(subprocess.TimeoutExpired(_argv, 1500, output=b'kit: waiting for the kit lock\nkit lock held by pid 4242'),
                     'fleet_offload study')
    _ce = fault_text(subprocess.CalledProcessError(2, _argv, output='kit: 35 files', stderr='gh: HTTP 502\nfatal: push refused'),
                     'fleet_offload study')
    _oe = fault_text(OSError('x' * 300 + ' the last words'), 'the runner step')
    ok(_te == ('TimeoutExpired: fleet_offload study gave no answer in 1500 s; its last output: kit: waiting for the kit '
               'lock | kit lock held by pid 4242') and 'python.exe' not in _te
       and _ce == 'CalledProcessError: fleet_offload study exit 2; its last output: kit: 35 files | gh: HTTP 502 | fatal: push refused'
       and _oe.startswith('OSError: the runner step x') and _oe.endswith(' the last words') and len(_oe) < 250,
       'FAULT-TEXT: the class, the seconds or rc and the output\'s tail, never the argv head (%r | %r | %r)' % (_te, _ce, _oe[-40:]))
    # EDIT-TO-NEW (11-09): an edit of a landed kill test becomes a new _t2 file with the edited text; the old file stays
    import tempfile as _tf
    er = _tf.mkdtemp(prefix='land_er_')
    os.makedirs(os.path.join(er, 'tools'))
    open(os.path.join(er, 'tools', 'test_kill_zz_5_g2.py'), 'w', encoding='utf-8', newline='').write('def test_a():\n    assert 1\n')
    open(os.path.join(er, 'tools', 'test_kill_zz_7_g2.py'), 'w', encoding='utf-8', newline='').write('x = 1\n')
    open(os.path.join(er, 'tools', 'test_kill_zz_7_g2_t2.py'), 'w', encoding='utf-8', newline='').write('x = 2\n')
    ed = ('diff --git a/tools/test_kill_zz_5_g2.py b/tools/test_kill_zz_5_g2.py\n--- a/tools/test_kill_zz_5_g2.py\n'
          '+++ b/tools/test_kill_zz_5_g2.py\n@@ -1,2 +1,4 @@\n def test_a():\n     assert 1\n+def test_b():\n+    assert 2\n'
          'diff --git a/tools/test_kill_zz_7_g2.py b/tools/test_kill_zz_7_g2.py\n--- a/tools/test_kill_zz_7_g2.py\n'
          '+++ b/tools/test_kill_zz_7_g2.py\n@@ -1 +1 @@\n-x = 1\n+x = 3\n'
          'diff --git a/tools/test_kill_zz_9_g2.py b/tools/test_kill_zz_9_g2.py\n--- a/tools/test_kill_zz_9_g2.py\n'
          '+++ b/tools/test_kill_zz_9_g2.py\n@@ -1 +1 @@\n-y = 1\n+y = 3\n')
    eo = edited_kill_tests(split_diff(ed), root=er)
    ok(sorted(eo) == ['tools/test_kill_zz_5_g2_t2.py', 'tools/test_kill_zz_7_g2_t3.py']
       and eo['tools/test_kill_zz_5_g2_t2.py'].endswith('@@ -0,0 +1,4 @@\n+def test_a():\n+    assert 1\n+def test_b():\n+    assert 2\n')
       and eo['tools/test_kill_zz_7_g2_t3.py'].endswith('+x = 3\n')
       and open(os.path.join(er, 'tools', 'test_kill_zz_5_g2.py'), encoding='utf-8').read() == 'def test_a():\n    assert 1\n',
       'EDIT-TO-NEW: an edit of a landed kill test lands as the first free _t<n> file with the edited text; the old file '
       'is untouched; an edit of a file the repo lacks is left out (%s)' % sorted(eo))
    ok(subprocess.run(['git', 'apply', '--check', '-'], cwd=er, input=eo['tools/test_kill_zz_5_g2_t2.py'], capture_output=True,
                      text=True, **NOWIN).returncode == 0 or not shutil.which('git'), 'EDIT-TO-NEW: the new-file part applies')
    shutil.rmtree(er, ignore_errors=True)
    rk = risks({'tools/test_a.py': "+import psutil\n+monkeypatch.setattr(W, 'CURSOR', '/tmp/x.json')\n+room = '/tmp/room'\n+monkeypatch.setenv('HOME', d)\n", 'tools/test_b.py': '+def test_x():\n+    assert 1\n'})
    ok(len(rk) == 3 and all(x.startswith('tools/test_a.py') for x in rk), 'a test that touches processes, /tmp or HOME alone is flagged; a plain one is not')
    ok(not risks({'tools/test_c.py': "+p = '/c/signal.csv'\n"}) and risks({'tools/test_d.py': '+signal.alarm(3)\n'}), 'a file named signal.csv is not a process call; signal.alarm is (11-02: PJ2080 held for a csv name)')
    rf = risks({'tools/test_c.py': '+monkeypatch.setitem(sys.modules, "psutil", None)\n+import psutil\n',
                'tools/test_d.py': '+monkeypatch.setitem(sys.modules, "psutil", None)\n+os.kill(pid, 9)\n'})
    ok(len(rf) == 1 and rf[0].startswith('tools/test_d.py'), 'a test that fakes psutil is not flagged; a kill next to the fake still is')
    rh = risks({'tools/test_e.py': "+os.environ['HOME'] = d\n", 'tools/test_f.py': "+monkeypatch.setenv('HOME', d)\n+monkeypatch.setenv('USERPROFILE', d)\n"})
    ok(len(rh) == 1 and rh[0].startswith('tools/test_e.py'), "os.environ['HOME'] = alone is flagged; HOME set with USERPROFILE is not")
    wt, wn = win_home("def t(monkeypatch, d):\n    monkeypatch.setenv('HOME', str(d))\n    monkeypatch.setenv('HOME', d)\n    monkeypatch.setenv('USERPROFILE', d)\n")
    ok(wn == 1 and wt.count('USERPROFILE') == 2 and "    monkeypatch.setenv('USERPROFILE', str(d))" in wt,
       'win_home adds USERPROFILE once, after a HOME line that has none')
    import tempfile
    room = tempfile.mkdtemp(prefix='land_room_')
    os.makedirs(os.path.join(room, 'answers', 'a1'))
    open(os.path.join(room, 'answers', 'a1', 'PJ9.2.diff'), 'w', encoding='utf-8').write(d)
    open(os.path.join(room, 'ledger.jsonl'), 'w', encoding='utf-8').write(
        '{"task": "PJ9", "agent": "a1", "answer": "PJ9.1.diff", "verdict": "FAIL"}\n{"task": "PJ9", "agent": "a1", "answer": "PJ9.2.diff", "verdict": "PASS"}\n')
    ok(room_answers(room) == {'PJ9': d}, 'a room folder gives the PASS answer, not the failed one')
    rows = {'PJ9': {'run': 7, 'runner': '1'}, 'PJ8': {'run': 7, 'runner': '1', 'answer': 'kept'}}
    calls = []
    ok(fill_slim(rows, lambda run, r: calls.append(run) or {'PJ9': d}) == 1 and rows['PJ9']['answer'] == d and rows['PJ8']['answer'] == 'kept'
       and len(calls) == 1, 'a slimmed row gets its answer from its run, a whole row is left, one fetch a run')
    import tempfile
    tr = tempfile.mkdtemp()
    subprocess.run(['git', 'init', '-q', tr], capture_output=True, **NOWIN)
    os.makedirs(os.path.join(tr, 'engines'))
    open(os.path.join(tr, 'engines', 'test_h.py'), 'w').write('def test_x():\n    assert 0\n')
    hd = hold_out('PJ9', {'engines/test_h.py': ''}, ['engines/test_h.py rc 1'], root=tr, held_dir=os.path.join(tr, '_held'))
    ok(not os.path.exists(os.path.join(tr, 'engines', 'test_h.py')) and os.path.isfile(os.path.join(hd, 'engines', 'test_h.py'))
       and 'rc 1' in open(os.path.join(hd, 'WHY.txt')).read(), 'a held row\'s files leave the checkout, with the reason (Rule 1)')
    ok(prune_held(os.path.join(tr, '_held')) == [] and prune_held(os.path.join(tr, '_held'), now=time.time() + 4 * 86400) == ['PJ9']
       and not os.path.exists(hd), 'a held row\'s folder stays 3 days, then goes (11-08)')
    shutil.rmtree(tr, ignore_errors=True)
    # LAND-ON-RUNNERS (11-06): the fleet's rows ARE the check's rows, one shape for both paths, and its fallback
    fake = lambda files, seconds=300: [[f, 0, '3 passed', []] for f in files]                  # noqa: E731
    ok(check(['tools/test_a.py', 'tools/test_b.py'], runners=fake) == [('tools/test_a.py', 0, '3 passed', []),
                                                                      ('tools/test_b.py', 0, '3 passed', [])],
       'the fleet rows are the check rows, in the order given')
    real = globals()['laptop_check']
    globals()['laptop_check'] = lambda files, deps='', seconds=300: [('tools/test_a.py', 0, 'laptop', [])]   # noqa: E731
    try:
        ok(check(['tools/test_a.py'], runners=lambda files, seconds=300: None) == [('tools/test_a.py', 0, 'laptop', [])],
           'when the fleet does not answer the laptop check runs')
    finally:
        globals()['laptop_check'] = real
    # the two rows below are REAL files in their own root: `applied` holds only paths git_apply wrote (12-09), so a
    # fixture whose file was never on disk was testing a shape the lander cannot produce.
    _vr = tempfile.mkdtemp(prefix='verd_')
    os.makedirs(os.path.join(_vr, 'tools'))
    for _f in ('test_a.py', 'test_b.py', 'test_c.py'):
        open(os.path.join(_vr, 'tools', _f), 'w', encoding='utf-8').write('def test_x():\n    assert 1\n')
    _old_root = globals()['ROOT']
    try:
        globals()['ROOT'] = _vr
        g, w = verdicts({'PJ1': {'tools/test_a.py': ''}, 'PJ2': {'tools/test_b.py': ''}},
                        {'tools/test_a.py': (0, '1 passed', []), 'tools/test_b.py': (1, '1 failed', [])})
        g2, w2 = verdicts({'PJ3': {'tools/test_c.py': ''}}, {'tools/test_c.py': (0, '1 passed', ['tools/calc.py'])})
    finally:
        globals()['ROOT'] = _old_root
        shutil.rmtree(_vr, ignore_errors=True)
    ok(g == ['PJ1'] and list(w) == ['PJ2'] and 'rc 1' in w['PJ2'][0], 'a planted fleet row that fails is held; a passing one lands')
    ok(g2 == [] and 'wrote tools/calc.py' in w2['PJ3'][0], 'a fleet row that says the test wrote a tracked file is held')
    import tempfile as _tf
    tree = _tf.mkdtemp(prefix='land_ship_')
    os.makedirs(os.path.join(tree, 'tools'))
    open(os.path.join(tree, 'tools', 'test_a.py'), 'w', encoding='utf-8').write(
        'import calc\n_spec = "calc.py"\nDATA = "fixtures/n.json"\n')
    open(os.path.join(tree, 'tools', 'calc.py'), 'w', encoding='utf-8').write('x = 1\n')
    os.makedirs(os.path.join(tree, 'tools', 'fixtures'))
    open(os.path.join(tree, 'tools', 'fixtures', 'n.json'), 'w', encoding='utf-8').write('{}')
    ship = ship_for(['tools/test_a.py'], root=tree)
    ok(set(ship) == {'tools/test_a.py', 'tools/calc.py', 'tools/fixtures/n.json'},
       'the kit carries the imports AND the files a test names by path (11-06: agent_cards.py was missing on the fleet)')
    open(os.path.join(tree, 'tools', 'test_c.py'), 'w', encoding='utf-8').write('PACK = "/tools/fix_c.py"\n')
    open(os.path.join(tree, 'tools', 'fix_c.py'), 'w', encoding='utf-8').write('z = 1\n')
    ok(ship_for(['tools/test_c.py'], root=tree) == ['tools/test_c.py'],
       'a rooted literal is not a repo path (11-13: test_d3_check_p2 put "/tools/app_replay_pack.py" in the kit and '
       'fleet_offload refused the whole study)')
    os.makedirs(os.path.join(tree, 'compute', 'kit', 'lane'))
    os.makedirs(os.path.join(tree, 'master_builds'))
    open(os.path.join(tree, 'tools', 'test_b.py'), 'w', encoding='utf-8').write('import tool_b\n')
    open(os.path.join(tree, 'tools', 'tool_b.py'), 'w', encoding='utf-8').write(
        'import os, sys\nsys.path.insert(0, os.path.join(R, "compute", "kit", "lane"))\nimport routed\n'
        'CARDS = os.path.join(R, "master_builds", "cards.json")\nLIVE = os.path.join(R, "master_builds", x)\n')
    open(os.path.join(tree, 'compute', 'kit', 'lane', 'routed.py'), 'w', encoding='utf-8').write('y = 2\n')
    open(os.path.join(tree, 'master_builds', 'cards.json'), 'w', encoding='utf-8').write('{}')
    _PY_INDEX.pop(tree, None)
    ship_b = ship_for(['tools/test_b.py'], root=tree)
    ok(set(ship_b) == {'tools/test_b.py', 'tools/tool_b.py', 'compute/kit/lane/routed.py', 'master_builds/cards.json'},
       'KIT-WALK: a bare import of a sys.path dir and a data file its tool joins from constants ride in the kit '
       '(11-12: need_route, engine_mcp, research_cards.json, VERSIONS.md were missing on the runners)')
    open(os.path.join(tree, 'compute', 'routed.py'), 'w', encoding='utf-8').write('y = 3\n')
    _PY_INDEX.pop(tree, None)
    ok('compute/kit/lane/routed.py' not in ship_for(['tools/test_b.py'], root=tree),
       'a code dir match wins; the name lookup is taken only when one repo file matches')
    shutil.rmtree(tree, ignore_errors=True)
    lk = os.path.join(tempfile.mkdtemp(prefix='land_lock_'), 'state.lock')
    ok(commit_lock(wait=0, lock=lk) == lk and commit_lock(wait=0, lock=lk) is None,
       'the commit lock is taken once, for the commit, and refuses a second holder (LAND-ON-RUNNERS)')
    try:
        os.remove(lk)
    except OSError:
        pass

    def fake(answers):                                   # one CompletedProcess per git call, in order; the calls recorded
        calls = []

        def run(cmd, **k):
            calls.append(cmd[1])
            return subprocess.CompletedProcess(cmd, answers.pop(0), '', 'rejected')
        return run, calls
    r1, c1 = fake([0])
    r2, c2 = fake([1, 0, 0])
    r3, c3 = fake([1, 1, 0])
    ok(push_head(r1) == 'pushed' and c1 == ['push'] and push_head(r2) == 'pushed after merging origin' and c2 == ['push', 'pull', 'push']
       and push_head(r3).startswith('merge with origin refused') and c3 == ['push', 'pull', 'merge'],
       'a land commit is pushed; a rejected push merges origin once and pushes again; a conflicting merge is aborted, never forced (11-08)')
    # RUNNER-NODES (KILL-FOLD daily, site 11-12): a run's tests_<shard>.jsonl reaches a caller's `nodes`, and the rows are the
    # same with or without it
    global ROOT
    old_root, old_which, r0 = ROOT, shutil.which, tempfile.mkdtemp(prefix='pl_nodes_')
    ROOT, shutil.which = r0, lambda name: name
    old_sw = os.environ.get('B4L_LAND_RUNNERS')
    os.environ['B4L_LAND_RUNNERS'] = '1'                       # LAND-LOCAL: the lane is off by default; this plant tests the lane itself
    try:
        os.makedirs(os.path.join(r0, 'tools'))
        with open(os.path.join(r0, 'tools', 'test_zz_nodes.py'), 'w', encoding='utf-8') as fh:
            print('def test_a():', file=fh)
            print('    assert 1', file=fh)
        node = {'node': 'tools/test_zz_nodes.py::test_a', 'outcome': 'passed'}

        def fl(args, timeout=None):
            if args[0] == 'study':
                return 0, 'study run 7: queued https://github.com/o/r/actions/runs/7'
            fd = os.path.join(r0, 'studies', 'out', 'fleet', '7', '0', 'files')
            os.makedirs(fd, exist_ok=True)
            with open(os.path.join(fd, 'rows_0.json'), 'w', encoding='utf-8') as fh:
                json.dump([['tools/test_zz_nodes.py', 0, '1 passed in 0.01s', []]], fh)
            with open(os.path.join(fd, 'tests_0.jsonl'), 'w', encoding='utf-8') as fh:
                print(json.dumps(node), file=fh)
            return 0, 'fetched'
        done = lambda args: (0, '{"status": "completed", "conclusion": "success"}')
        got = []
        rows = runners_check(['tools/test_zz_nodes.py'], fleet=fl, gh=done, nodes=got)
        plain = runners_check(['tools/test_zz_nodes.py'], fleet=fl, gh=done)
        want = [('tools/test_zz_nodes.py', 0, '1 passed in 0.01s', [])]
        ok(rows == want == plain and got == [node],
           "a runner run's test outcomes reach `nodes` (%s), and its rows are the same without it" % got)
    finally:
        ROOT, shutil.which = old_root, old_which
        if old_sw is None:
            os.environ.pop('B4L_LAND_RUNNERS', None)
        else:
            os.environ['B4L_LAND_RUNNERS'] = old_sw
        shutil.rmtree(r0, ignore_errors=True)
    # LAND-LOCAL (engine 11-14): with the switch OFF (unset, 0, empty, junk) runners_check makes NO call at all - no subprocess, no gh, no which, no fleet,
    # no filesystem walk of the kit - and says one line; with it ON the same call reaches the fleet. A fake that records every call goes red if it is called.
    import io as _io
    from contextlib import redirect_stdout as _rs
    calls = []

    class _Boom:
        def __call__(self, *a, **k):
            calls.append(a[:1])
            raise AssertionError('called with the lane off: %r' % (a[:1],))
    real_run, real_popen, real_which, real_check_output = subprocess.run, subprocess.Popen, shutil.which, subprocess.check_output
    real_gh, real_fleet = globals()['_gh'], globals()['_fleet']
    old_sw2 = os.environ.get('B4L_LAND_RUNNERS')
    try:
        subprocess.run = subprocess.Popen = subprocess.check_output = _Boom()
        shutil.which = _Boom()
        globals()['_gh'] = globals()['_fleet'] = _Boom()
        got_lines = []
        for val in (None, '', '0', 'off', 'no', 'false', 'maybe'):
            if val is None:
                os.environ.pop('B4L_LAND_RUNNERS', None)
            else:
                os.environ['B4L_LAND_RUNNERS'] = val
            buf = _io.StringIO()
            with _rs(buf):
                got = runners_check(['tools/test_zz_nodes.py'], fleet=_Boom(), gh=_Boom())
            got_lines.append((got, buf.getvalue().strip()))
    finally:
        subprocess.run, subprocess.Popen, subprocess.check_output, shutil.which = real_run, real_popen, real_check_output, real_which
        globals()['_gh'], globals()['_fleet'] = real_gh, real_fleet
        if old_sw2 is None:
            os.environ.pop('B4L_LAND_RUNNERS', None)
        else:
            os.environ['B4L_LAND_RUNNERS'] = old_sw2
    ok(calls == [] and all(g == (None, 'runners: off (GitHub suspended 11-14)') for g in got_lines),
       'LAND-LOCAL: with B4L_LAND_RUNNERS unset, empty, 0, off, no, false or junk, runners_check makes 0 subprocess, gh, which or fleet calls, returns None at once '
       'and prints "runners: off (GitHub suspended 11-14)" (%d calls)' % len(calls))
    _on = [v for v in ('1', 'true', 'on', 'yes', 'YES') if (os.environ.__setitem__('B4L_LAND_RUNNERS', v) or True) and runners_on()]
    os.environ.pop('B4L_LAND_RUNNERS', None)
    ok(_on == ['1', 'true', 'on', 'yes', 'YES'] and not runners_on(), 'LAND-LOCAL: the lane is on only for 1, true, on or yes, and unset means off')
    # CODEX-ANSWER 12-08 (finding 3): the first free retry name has NO ceiling. The finding's input: _t2.._t9999 all taken.
    ok(_first_free_retry('tools/test_kill_zz_9_g2', lambda q: int(q.rsplit('_t', 1)[1][:-3]) < 9999) ==
       'tools/test_kill_zz_9_g2_t9999.py'
       and _first_free_retry('tools/test_kill_zz_9_g2', lambda q: int(q.rsplit('_t', 1)[1][:-3]) < 10001) ==
       'tools/test_kill_zz_9_g2_t10001.py',
       'CODEX-ANSWER 12-08 (finding 3): the first free retry name runs past _t9999 instead of dropping the edit')
    # finding 4: a hunk that REMOVES a line beginning '-- ' and ADDS one beginning '++ ' must still be scanned
    _hdr = ('diff --git a/tools/test_zz_risk.py b/tools/test_zz_risk.py\n--- a/tools/test_zz_risk.py\n'
            '+++ b/tools/test_zz_risk.py\n@@ -1,2 +1,2 @@\n--- a comment line\n+++ open("/tmp/leak.txt", "w")\n')
    ok(risks({'tools/test_zz_risk.py': _hdr}) == ['tools/test_zz_risk.py writes under /tmp (a real folder here): use tmp_path'],
       'CODEX-ANSWER 12-08 (finding 4): an added line beginning "++ " is content, not a diff header, and reaches the risk scan')
    # finding 2: a test file checked green and gone at verdict time holds its row instead of landing good with no file
    _gr = _tf.mkdtemp(prefix='gone_')
    os.makedirs(os.path.join(_gr, 'tools'))
    open(os.path.join(_gr, 'tools', 'test_gone.py'), 'w', encoding='utf-8').write('def test_a():\n    assert 1\n')
    _ri = subprocess.run(['git', 'init', '-q', _gr], capture_output=True, **NOWIN)
    # the path is absolute for the FLEET-FENCE: a bare 'tools/x.py' word would read as this repo's own tool
    _ra = subprocess.run(['git', '-C', _gr, 'add', os.path.join(_gr, 'tools', 'test_gone.py')], capture_output=True, **NOWIN)
    os.unlink(os.path.join(_gr, 'tools', 'test_gone.py'))            # tracked, then deleted: the finding's input
    # CODEX-VERIFY 12-09 on this file's line 1068: the file a landing ADDS is untracked until the commit, so the
    # tracked-only rule missed the landing's own new test - checked green, deleted before verdicts, and the row landed
    # with the file absent. The apply wrote it (a row of `applied`), so its absence is a hold like a tracked one.
    open(os.path.join(_gr, 'tools', 'test_new_gone.py'), 'w', encoding='utf-8').write('def test_b():\n    assert 1\n')
    os.unlink(os.path.join(_gr, 'tools', 'test_new_gone.py'))        # never in the index, gone: the second input
    _old_root = globals()['ROOT']
    try:
        globals()['ROOT'] = _gr
        for _g in ('test_gone.py', 'test_new_gone.py'):            # the apply wrote them, then they went (12-09)
            open(os.path.join(_gr, 'tools', _g), 'w', encoding='utf-8').write('x')
        _wrote_now('r1', ['tools/test_gone.py', 'tools/test_new_gone.py'], root=_gr)
        for _g in ('test_gone.py', 'test_new_gone.py'):
            os.unlink(os.path.join(_gr, 'tools', _g))
        _vg = verdicts({'r1': ['tools/test_gone.py', 'tools/test_new_gone.py']},
                       {'tools/test_gone.py': (0, 'passed', []), 'tools/test_new_gone.py': (0, 'passed', [])})
    finally:
        globals()['ROOT'] = _old_root
        shutil.rmtree(_gr, ignore_errors=True)
    ok(_vg == ([], {'r1': ['tools/test_gone.py checked (rc 0) and gone now: the row is held until the file is back',
                           'tools/test_new_gone.py checked (rc 0) and gone now: the row is held until the file is back']}),
       'CODEX-VERIFY 12-09 (tools/project_land.py:1068): a checked test file the apply WROTE and that is gone holds the'
       ' row; one it never wrote is not gone, it was never here (git init %s, add %s)' % (_ri.returncode, _ra.returncode))
    print('PROJECT LAND SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
