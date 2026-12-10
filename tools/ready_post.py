#!/usr/bin/env python3
"""ready_post.py - run the lander's own test plan on a worktree BEFORE the READY, then post the READY with git's sha.

Measured 11-22 (engine, RETRO-2): two of engine's READYs came back as a lander FIX that a local run would have caught -
SWEEP-FRESH-VENV (red at the tool's own --selftest: pytest was run, the selftest was not; the FIX sat 15 min) and
close_live (a READY sha written before the commit returned, f2cf0e0a for 50cac4bc). Each round trip costs 15-30 min of
the row's life. This tool closes both: it plans the steps with engine_autoland's own planner (touched_tools + test_jobs:
each touched tool's selftest, its importers' selftests, its kill tests), runs them in the worktree, and only when all
are green posts `READY <branch> <sha>` - the branch and sha read from git after the push, never typed.

    python -X utf8 -B tools/ready_post.py <row id> [--wt <worktree>] [--dry] [--await <minutes>]
    python -X utf8 -B tools/ready_post.py - --new "<title>" [--note "<why>"] [--difficulty N] [--await <minutes>]
        --line "PROBLEM t_<row>" --line "METER fail:<key> before=<n> want=<=<m>": a FREE-FIX READY's lines for PLANT-GATE,
                                  posted in the READY note after its line (READY-EXTRA-LINES); no other --line is taken
        every READY needs --seen "<what was checked on the real thing>" (DONE-GATE, ENGINE-RSI 11-24)
        --await: after a posted READY, wait for LANDED or the lander's FIX (tools/await_land.py), same exit codes
        --no-evidence: skip the EVID-ADMIT tier below for this READY (an emergency escape; --seen is still required)
        exit 0 READY posted (or --dry: would post), 2 refused (dirty tree / push failed / contradicted evidence),
             3 a step is red (no READY)
    python -X utf8 -B tools/ready_post.py --selftest

EVID-ADMIT-1 (row t_261202005759e97edf): before the READY is posted, the row's own evidence AND the READY line itself
(branch + sha) are tiered by tools/evidence_backing.py against the records on this laptop. A contradicted item refuses
the post (exit 2, one line per bad item with its reason); an unverifiable item only warns and the READY still posts -
never a second wall, because a gate that only blocks makes seats write prose instead of evidence.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}
CATALOG = os.environ.get('B4L_CATALOG') or os.path.join('C:' + os.sep, 'B4L', 'catalog.json')
NO_EVIDENCE = [False]       # EVID-ADMIT-1: --no-evidence (main sets it; a test may too)
# READY-STEP-ENV (engine_helper 12-04, row t_261203231911e78029): on a saturated laptop the 40-file vitals pytest step ran out its 900 s
# (run 7df526189789: 13 of 14 steps green, the 14th 'timed out after 900 s', not one test red). B4L_READY_STEP_S raises it for one run.
# READY-STEP-GUARD (engine 12-04, row t_261204102309a18e50, review of 68b23e66): int(env or 900) took 0 or -1 as a limit, and a
# step with a limit of 0 or less was posted as READY while red; a value that is not a positive whole number keeps the default.


def _env_secs(name, default):
    """the positive whole number of seconds in the variable name, else default (pure on os.environ)"""
    try:
        n = int(os.environ.get(name) or default)
    except ValueError:
        return default
    return n if n > 0 else default


STEP_TIMEOUT_S = _env_secs('B4L_READY_STEP_S', 900)
# ... and the git calls (fetch, merge of master into the branch) ran out their 180 s the same way (run 001784c9218e: 'origin/master does not merge cleanly: timed out after 180 s'
# after 1474 s in the queue). B4L_READY_GIT_S raises them for one run.
GIT_TIMEOUT_S = _env_secs('B4L_READY_GIT_S', 180)
# DEPENDENT-BOUND (forge 12-08 00:1xZ, measured on THIS laptop while four agents ran: 120 s -> retry 360 s turned
# tools/test_kill_fleet_orchestrator_fold.py and the 186_g2..fold bundle red, while each of them passed ALONE in 27-33 s;
# the step was not hanging, the box was busy). 300 s -> retry 900 s clears a saturated box and still kills a hung step.
DEPENDENT_TIMEOUT_S = 300
OWN_KILL_CHUNK = 50         # own kill files a pytest, each chunk its own DEPENDENT_TIMEOUT_S: 40 fleet_queue kill files ran
                            # 13.8 s in one process at BELOW_NORMAL with the CPU 67 % busy (11-28), so 50 sit far inside 120 s
CATALOG_PATH = 'C:/B4L/catalog.json'
# READY-RETRY (engine 11-29 1:0x AM local, measured): nothing landed for an hour after midnight. ready_post refused
# engine/desk-gpu-live on 2 of 35 dependent steps that were faults of this gate, not of the branch: (1) pytest
# tools/test_app_hunter_p2.py 'timed out after 120 s' with the laptop CPU at 96 %, while alone it ran 48 passed in 9 s;
# (2) tools/test_shard_claim.py is a plain script test (no def test_, its docstring says run it with python), so pytest
# collects nothing and exits 5 - red on master too. A dependent that times out is now run once more with RETRY_X times its
# time before it counts red, and a test file with no def test_ that has a __main__ runs as `python <file>` (its exit code
# is its verdict).
RETRY_X = 3
TIMED_OUT_RC = 124
# CONE-GAP (engine 12-04, row t_26120416320171d51d): wt_make's sparse cone is the row's dir + tools, and a tool that imports
# studies/ or engines/ dies there with "No module named 'stage2_ab'" - a gap of the worktree, not of the branch (TRUNK-HELD's
# READY run 488: loop_v2 --selftest and its vitals chunk, so the whole run was queued again). Such a step gets
# `git sparse-checkout add <the module's top dir>` and one more run - only when HEAD tracks that module outside the cone.
NO_MODULE_RX = re.compile(r"No module named '([A-Za-z_][\w.]*)'")


def script_test(path):
    """True when a tools/test_*.py is a plain script test: no name pytest would collect at module level (a test_* function,
    an imported test_* name, a Test* class) and a real `if __name__ == '__main__':` block (pure read).
    READY-SCRIPT-AST (the verifier of fbe6208d): a text search read 'def test_' inside a docstring as a test (a script ran
    under pytest, exit 5) and '__main__' inside a comment as a script block (a pytest file ran as a script and passed
    without running its tests); the file's own syntax tree decides now"""
    import ast
    try:
        with open(path, encoding='utf-8', errors='replace') as fh:
            tree = ast.parse(fh.read())
    except (OSError, SyntaxError, ValueError):
        return False
    collects, main = False, False
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith('test'):
            collects = True
        elif isinstance(node, ast.ClassDef) and (node.name.startswith('Test') or any(
                str(getattr(b, 'attr', None) or getattr(b, 'id', None) or '').endswith('TestCase') for b in node.bases)):
            collects = True                              # pytest collects a unittest.TestCase subclass whatever its name
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            if any((a.asname or a.name).split('.')[-1].startswith('test_') for a in node.names):
                collects = True
        elif isinstance(node, ast.If):
            t = node.test
            if (isinstance(t, ast.Compare) and isinstance(t.left, ast.Name) and t.left.id == '__name__'
                    and any(isinstance(c, ast.Constant) and c.value == '__main__' for c in t.comparators)):
                main = True
    return main and not collects


def sh(argv, cwd, timeout=GIT_TIMEOUT_S):
    try:
        p = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=timeout, **NOWIN)
        return p.returncode, (p.stdout or '') + (p.stderr or '')
    except subprocess.TimeoutExpired:
        return 124, 'timed out after %d s' % timeout


def cone_gap(wt, out, sh_=sh):
    """the top dirs a SPARSE worktree lacks for out's "No module named 'X'" -> sorted [dir]; [] when the worktree is not
    sparse, out names no module, or HEAD tracks no such module (X.py or X/__init__.py) outside the cone"""
    leaves = {n.split('.')[0] for n in NO_MODULE_RX.findall(str(out or ''))}
    if not leaves:
        return []
    rc, cone = sh_(['git', 'sparse-checkout', 'list'], wt)
    if rc != 0 or not str(cone).strip():
        return []
    have = {ln.strip().strip('/') for ln in str(cone).splitlines() if ln.strip()}
    rc, tree = sh_(['git', 'ls-tree', '-r', '--name-only', 'HEAD'], wt)
    if rc != 0:
        return []
    want = set()
    for p in str(tree).splitlines():
        p = p.strip()
        if '/' not in p:
            continue
        for leaf in leaves:
            if p.endswith('/%s.py' % leaf) or p.endswith('/%s/__init__.py' % leaf):
                if not any(p == h or p.startswith(h + '/') for h in have):
                    want.add(p.split('/', 1)[0])
    return sorted(want)


SPARSE_WIDEN_MAX_S = 180     # a cone off the whole tree cost 30 s on this disk (23,648 files from a 6,495-file cone, 12-06)


def widen_sparse(wt, sh_=sh, log=None, max_s=SPARSE_WIDEN_MAX_S):
    """-> the one SPARSE-WIDEN line when the worktree was widened, else ''.

    A worktree made with `wt_make --dirs` holds only the row's dirs; a step that reads anything outside them is a FALSE
    RED. MEASURED 12-06 16:40Z (engine's row t_261206162050747a88): ready_post answered "2 of 6 steps red" - forge_feed
    --selftest IndexError and 15 of 335 pytest failed - on a sparse worktree, and the same steps were all green after
    `git sparse-checkout add studies` (READY cffd21a4 17:14Z). The lander grades a full checkout, so this widens to that
    view BEFORE the steps run: one shell call, 30 s measured here, instead of a red step per missing module. CONE-GAP
    stays for what only a step's own output can name."""
    rc, cone = sh_(['git', 'sparse-checkout', 'list'], wt)
    if rc != 0:
        return ''                       # not sparse: already the lander's view
    dirs = [ln.strip().strip('/') for ln in str(cone).splitlines() if ln.strip()]
    t0 = time.time()
    drc, dout = sh_(['git', 'sparse-checkout', 'disable'], wt, timeout=max_s)
    took = time.time() - t0
    if drc != 0:
        line = ('SPARSE-WIDEN failed (%.0f s): %s - the steps run on the sparse view and may read a false red'
                % (took, str(dout).strip()[:160]))
    else:
        said = ', '.join(dirs[:4]) + (', +%d more' % (len(dirs) - 4) if len(dirs) > 4 else '')
        line = ('SPARSE-WIDEN: the worktree held only %s (a sparse cone); widened to the lander\'s full checkout in %.0f s'
                % (said or 'no dirs', took))
    if log:
        log('  ' + line)
    return line


def dirty(porcelain):
    """the TRACKED files with changes (untracked '??' lines are not the branch's business) (pure)"""
    return [ln[3:].strip() for ln in (porcelain or '').splitlines() if ln.strip() and not ln.startswith('??')]


def red_lines(results):
    """[name: last line] of every step that is not green (pure): rc != 0, or a selftest that printed a FAIL line"""
    out = []
    for r in results:
        tail = [ln for ln in (r.get('out') or '').splitlines() if ln.strip()]
        fail = [ln for ln in tail if ln.startswith('FAIL ')]
        if r.get('rc') != 0 or fail:
            out.append('%s: %s' % (r['name'], (fail or tail or ['rc %s' % r.get('rc')])[-1][:200]))
    return out


def plan(wt, base='origin/master', cat_path=None):
    """[(name, argv)] from the lander's own planner, so the local run is the landing's run. `base` is the master sha the
    branch was merged with (READY-POST-PIN): worktrees share remote refs, so another checkout's fetch can move
    origin/master while the steps run, and a two-dot diff against the moved ref plans master's new files as this branch's
    (05:1xZ: HERO-RENDER landed mid-run and its strategies_weekly + test_hero_render showed up red in INDICATOR-TREE)."""
    sys.path.insert(0, HERE)
    import engine_autoland as EA
    EA.jlog = lambda msg: None                    # the lander's lifecycle log is the lander's own: never write to it here
    scan = EA.tools_scan(wt)
    touched = EA.touched_tools(wt, base=base)
    jobs = [job for tool in touched for job in EA.test_jobs(wt, tool, scan)]
    _, out = sh(['git', 'diff', '--name-only', base, 'HEAD'], wt)
    deps = dependent_tests(touched, wt=wt, py=EA.PY, cat_path=cat_path, seen_jobs=jobs,
                           importers=EA._imports_by_file(wt, scan))      # cached: test_jobs read it already
    return jobs + own_tests(out, jobs + deps, EA.PY, wt=wt) + deps


def own_kill(name, stem, tool_stems=()):
    """True when a test file is the changed tool's OWN kill test (test_kill_<stem>_*), the set the lander's KILL-SELECT
    picks from by the functions the diff changes; a kill test of a longer tool's name (test_kill_app_floor_apply_* for
    app_floor, 5 such files importing the shorter tool, measured 11-28) is a dependent like any other. It orders the plan
    only: own kill tests run AFTER the other dependents, in chunks - never dropped (pure)"""
    n = name.rsplit('/', 1)[-1]
    n = n[:-3] if n.endswith('.py') else n
    if not n.startswith('test_kill_%s_' % stem):
        return False
    return not any(t != stem and t.startswith(stem + '_') and n.startswith('test_kill_%s_' % t) for t in tool_stems)


def dependent_tests(touched_tools, wt=None, py=sys.executable, cat_path=None, seen_jobs=None, importers=None):
    """READY-DEPENDENTS: hop-1 dependent tests of every tools/*.py changed against origin/master - the test files that
    import it, from the catalog's code map AND this worktree's own import scan (`importers`: {rel path: {modules}}, the
    lander's _imports_by_file, which also sees a test added after the catalog's last 30-min build). Hop 1 by the brief: the
    lander's plan already runs the selftest of every tool that imports the changed one.
    CV-READY-POST (CODEX-VERIFY of 5e5fa1a7, 11-28):
    - a missing or unreadable catalog planned NO dependent and said nothing; the worktree scan now answers (as the lander's
      PLANT-GATE falls back to it) and the log names the catalog's fault;
    - the 40-file cap was filled with the changed tool's own kill tests (KILL-SELECT's set: the lander runs the ones whose
      function the diff changes; "a test of an untouched function proves nothing about this branch") and dropped the real
      dependents - measured: a live_loop_feed change skipped 17 (test_live_true_providers among them), a fleet_queue change
      test_project_cards and test_proving_day. No count cap: every other dependent runs first, one file a step
      (DEPENDENT_TIMEOUT_S each: 43 files at most on 11-28, about 3 s each);
    - then EVERY own kill test the lander's plan does not already run (its KILL-SELECT picks by changed function, so a
      module-level change picks none: ed35fc08 dropped them and a tools/burn_modes.py change planned 1 dependent without
      test_kill_burn_modes_fold, master 2), sorted, OWN_KILL_CHUNK files a pytest, one DEPENDENT_TIMEOUT_S per chunk."""
    import json
    if not touched_tools:
        return []
    path = cat_path or CATALOG_PATH
    code = {}
    try:
        with open(path, encoding='utf-8') as fh:
            code = json.load(fh).get('code') or {}
    except Exception as e:                               # noqa: BLE001 - the worktree's own scan below still answers
        print('  READY-DEPENDENTS: the catalog %s is unreadable (%s); this worktree\'s own import scan is used'
              % (path, (str(e) or type(e).__name__)[:100]), flush=True)
    if importers is not None:
        stems = {r.rsplit('/', 1)[-1][:-3] for r in importers}
    else:
        try:
            stems = {n[:-3] for n in os.listdir(os.path.join(wt, 'tools')) if n.endswith('.py')} if wt else set()
        except OSError:
            stems = set()
    tool_stems = {s for s in stems if not s.startswith('test_')}
    seen = {x for _, a in (seen_jobs or []) for x in a}
    deps, kills = [], {}                                 # kills: {tool path: [its own kill files]}, planned last
    for tool_path in (touched_tools or []):
        f = tool_path.replace('\\', '/')
        stem = f.split('/')[-1]
        if stem.endswith('.py'):
            stem = stem[:-3]
        found = []                                       # (rel, in this repo)
        for imp in (code.get(stem) or {}).get('imported_by') or []:
            imp_name = imp[3:] if imp.startswith('cc:') else imp
            if imp_name.split('/')[-1].startswith('test_') or imp_name.startswith('tests/'):
                rel = ('tools/%s' % imp) if not imp.startswith('cc:') else imp[3:]
                if not rel.endswith('.py'):
                    rel += '.py'
                found.append((rel, not imp.startswith('cc:')))
        for rel, mods in sorted((importers or {}).items()):
            if stem in mods and rel.rsplit('/', 1)[-1].startswith('test_'):
                found.append((rel, True))
        for rel, here in found:
            if wt is not None and here and not os.path.isfile(os.path.join(wt, rel)):
                continue
            if rel not in seen:
                seen.add(rel)
                if here and own_kill(rel, stem, tool_stems):
                    kills.setdefault(tool_path, []).append(rel)
                else:
                    deps.append((tool_path, rel))
    pytest = [py, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider']
    out = []
    for tool_path, rel in deps:                          # READY-RETRY: a plain script test runs as the script it is
        if wt is not None and script_test(os.path.join(wt, rel)):
            out.append(('python %s (depends on %s: a script test)' % (rel, tool_path), [py, '-X', 'utf8', '-B', rel]))
        else:
            out.append(('pytest %s (depends on %s)' % (rel, tool_path), pytest + [rel]))
    for tool_path, files in kills.items():
        files = sorted(files)
        for i in range(0, len(files), OWN_KILL_CHUNK):
            part = files[i:i + OWN_KILL_CHUNK]
            shown = part[0] if len(part) == 1 else '%s .. %s' % (part[0], part[-1])
            out.append(('pytest %s (depends on %s: its own kill tests %d-%d of %d)'
                        % (shown, tool_path, i + 1, i + len(part), len(files)), pytest + part))
    return out


def own_tests(names, jobs, py=sys.executable, wt=None):
    """READY-POST-TESTS (engine 11-22): the branch's own touched test files, each run once. The lander's plan starts from
    the touched TOOLS, so a branch that adds or edits only a test (TREE-SPARK-NAME's test_live_page_names.py, 03:4xZ) ran
    0 steps and its new test was never run before the READY (pure). DELETED-TESTS (engine 11-23 04:5xZ, measured): a
    branch that DELETES tests (RETIRE-TEST-ONLY, 1,351 files) planned one pytest per deleted file and ran out its 900 s;
    with `wt` given, a file the worktree no longer holds is not a step."""
    seen = {x for _, a in jobs for x in a}
    out = []
    for f in (names or '').split():
        f = f.strip().replace('\\', '/')
        if wt is not None and not os.path.isfile(os.path.join(wt, f)):
            continue
        if f.startswith(('tools/', 'engines/', 'studies/', 'liquidity_sweep_test/')) and f.rsplit('/', 1)[-1].startswith('test_') and f.endswith('.py') and f not in seen:   # LAND-ENGINES-PLAN: engines/ too; LAND-STUDIES-PLAN: the two study folders
            seen.add(f)
            out.append(('pytest %s (the branch\'s own test)' % f, [py, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', f]))
    return out


def lander_build_check(wt, sha, base):
    """READY-BUILD-CHECK (engine 11-23): the lander's own BUILD rule (engine_autoland.build_check: a diff touching an
    area's paths must add an entry to the area's BUILD file) before the READY goes up. 11-23: LAND-EVENTS came back as
    a FIX 34 s after its READY for a missing docs/build/lander.md entry - a round trip the poster can catch. '' = fine."""
    try:
        sys.path.insert(0, HERE)
        import engine_autoland
        return engine_autoland.build_check(wt, sha, base) or ''
    except Exception:                                    # noqa: BLE001 - the lander still checks it after the post
        return ''


# DONE-GATE (ENGINE-RSI P2, the admin 11-24: "how it pass.. non of the the s7 and the honor 7 both not working.. and it
# pass?"): engine called work done from its own tests or one log line while the admin's screen showed it broken. A READY
# now carries what was checked on the REAL thing - a screenshot that exists, a URL that was fetched, or a measured line with
# its number - or says why nothing a person sees changes ("none-visible: <why>"). It goes on the row as a SEEN note just
# before the READY line (READY stays the newest note, the lander's rule).
SEEN_MIN = 25


IMAGE_EXT = ('.png', '.jpg', '.jpeg', '.webp', '.gif')
# COUNT-ONLY (engine 12-08, TEAM-GATES d; the admin ~9:29 AM local: "the phones finished 62 rows, about 1,500 an hour ... you
# count rows instead of gain"; 16 of his 95 corrections since 12-04 were a 'done' that was a count: wf_d036c913-216). A seen
# line whose numbers count work (rows, cards, calls, studies) and carry no measure of a result is refused: it needs a gain
# (before -> after, %, $, pp, a time), a test line (N passed, N/N, selftest) or a ratio of the real thing (5 of 13); a picture
# or a fetched URL still passes before this check. Narrow on purpose: a line with any measure passes, a gate that only blocks
# makes seats write prose instead of evidence.
_COUNT_RX = re.compile(r'\b\d[\d,.]*\s+(?:[A-Za-z-]+\s+){0,2}?(?:rows?|tasks?|cards?|items?|files?|commits?|calls?|jobs?|seats?|'
                       r'answers?|prompts?|messages?|msgs|lines?|entries|arms?|batches|asks?|notes?|steps?|pages?|agents?|'
                       r'workflows?|studies|study|designs?|ideas?|rounds?|branches|insertions?|deletions?)\b', re.I)
_MEASURE_RX = re.compile(r'(\d\s*%|\d\s*pp\b|\d\s*bps?\b|\$\s*\d|\d\s*[x\u00d7]\b|->|\u2192|=>|\bfrom\s+[-+$\d.,%]+\s+to\b|'
                         r'\bbefore\b|\bafter\b|\bvs\.?\s|\bsharpe\b|\broe\b|\bpnl\b|\bdrawdown\b|'
                         r'\d\s*(?:ms|s|sec|min|h|gb|mb|kb)\b|\bpass(?:ed|es)?\b|\bgreen\b|\bselftest\b|\bfail(?:ed|s)?\b|'
                         r'\d+\s*/\s*\d+|\d+\s+of\s+\d+)', re.I)


def count_only(s):
    """True when the line counts work done and measures nothing (pure)"""
    return bool(_COUNT_RX.search(s)) and not _MEASURE_RX.search(s)


def fetch_ok(url, timeout=20):
    """GATES-V2 (mira's review 11-24: an unfetched URL passed): the URL answers 2xx now"""
    import urllib.request
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'b4l-ready-post'})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return 200 <= r.status < 300
    except Exception:                                    # noqa: BLE001 - no answer is no evidence
        return False


def _seen_base(seen, exists=os.path.exists, fetch=None):
    """(ok, why) for a --seen value (pure but for `exists` and `fetch`)"""
    fetch = fetch or fetch_ok
    s = str(seen or '').strip()
    if not s:
        return False, ('DONE-GATE: name what you checked on the REAL thing: --seen "<screenshot path | the URL you fetched | '
                       'the measured line with its number>", or --seen "none-visible: <why no person sees a change>"')
    if s.lower().startswith('none-visible:'):
        why = s.split(':', 1)[1].strip()
        return (len(why) >= 20, 'DONE-GATE: none-visible needs its reason (20+ characters): %r' % why)
    # GATES-V2 (mira): a text file passed as a screenshot, a quoted path with a space failed, an unfetched URL passed
    for a, b in re.findall(r'"([^"]+)"|(\S+)', s):
        w = (a or b).strip(',;')
        if w.lower().endswith(IMAGE_EXT) and exists(w):
            return True, ''
    for url in re.findall(r'https?://\S+', s):
        if fetch(url.rstrip('.,;)')):
            return True, ''
        return False, 'DONE-GATE: %s does not answer now - fetch it before you name it' % url[:80]
    if count_only(s):
        return False, ('DONE-GATE COUNT-ONLY: %r counts work done (rows, cards, calls, studies) and shows no result. Name the '
                       'gain (before -> after, %%, $, a time), the test line (N passed, N/N) or a picture of the real thing'
                       % s[:80])
    if len(s) >= SEEN_MIN and any(c.isdigit() for c in s):
        return True, ''
    return False, ('DONE-GATE: %r is no evidence - a screenshot file that exists, a fetched URL, or a measured line with '
                   'its number (%d+ characters)' % (s[:80], SEEN_MIN))

# UI-LIVE (forge 12-09, [KIT] DONE-GATE row t_26120908480028e4a6, brief brief-kit-done-gate.md): site's R-18 posted its
# READY on the PREVIEW 12-08 while the installed app drew 11 agents where the source carries 29 - every check we had passed
# and the admin's screen showed it broken. A page or feed change is now judged on the INSTALLED app (its versionName and its
# own reading) or the LIVE page: a preview address (127.0.0.1, localhost) or a screenshot alone can be the preview.
UI_PATH_RX = re.compile(r'(?i)(^|/)(apps/ui|apps/cc|web|looks|tools/live_page)(/|$)|\.svelte$|live\.html$')
INSTALLED_RX = re.compile(r'(?i)(INSTALLED-WALK|walk_record|installed app|installed build|installed read|versionName)')
LIVE_HOST_RX = re.compile(r'(?i)https?://(?!127\.0\.0\.1|localhost|0\.0\.0\.0)[a-z0-9.-]+')
PREVIEW_RX = re.compile(r'(?i)https?://(?:127\.0\.0\.1|localhost|0\.0\.0\.0)(?::\d+)?')
UI_WHY = ('DONE-GATE UI-LIVE: a page or feed change is read on the INSTALLED app (its versionName and its own count or '
          'label) or on the LIVE page; a preview read or a screenshot alone can be the preview (site 12-08: the preview drew '
          '11 agents where the source carries 29)')


def ui_paths(names):
    """the UI/feed paths of a `git diff --name-only` (pure): the diff a --seen pre-check cannot see yet"""
    return [n.strip() for n in str(names or '').splitlines() if n.strip() and UI_PATH_RX.search(n.strip())]


def ui_seen_ok(s):
    """(ok, why) for a --seen line about a page or feed change (pure)"""
    s = str(s or '').strip()
    if s.lower().startswith('none-visible:'):
        return False, UI_WHY + ' - and a change a person sees cannot be "none-visible"'
    if INSTALLED_RX.search(s) or LIVE_HOST_RX.search(s):
        return True, ''
    if PREVIEW_RX.search(s):
        return False, '%s: %r is a PREVIEW address' % (UI_WHY, s[:80])
    return False, '%s: %r names no installed read' % (UI_WHY, s[:80])


def seen_ok(seen, exists=os.path.exists, fetch=None, ui=False):
    """(ok, why) for a --seen value; `ui` adds the INSTALLED-app rule for a page or feed change"""
    ok, why = _seen_base(seen, exists=exists, fetch=fetch)
    if ok and ui:
        return ui_seen_ok(seen)
    return ok, why


MASTER_WT = os.path.join(os.path.expanduser('~'), 'B4L_work', 'ready_post_master')
LOCK_STALE_S = 600          # MASTER-WT-HEAL: an index.lock this old is a dead git's, never a running one's
MASTER_WHY = ['']           # NO-MASTER-READING: why the newest master_run gave no reading (run() logs it per red step)


def heal_master_wt(mwt, sh_=sh, now=None):
    """MASTER-WT-HEAL (engine 12-04, row t_261204082223f06a58, measured): this tool's master worktree held a 0-byte
    index.lock from 01:19Z and 3 files of a checkout a killed process left half done (equal to origin/master byte for
    byte); every later `git checkout --detach <base>` was refused, master_run answered None, and for 7 h no READY of any
    agent got a master reading (WT-P2-ON's 11 master-red steps all stayed 'the branch's', silently). The worktree is this
    tool's own scratch - nobody's work lives in it - so a lock older than LOCK_STALE_S goes (and master_run forces its
    checkout). -> a note of what was done, '' when nothing was."""
    rc, gd = sh_(['git', 'rev-parse', '--git-dir'], mwt)
    if rc != 0 or not str(gd or '').strip():
        return ''
    gd = str(gd).strip().splitlines()[-1].strip()
    lock = os.path.join(gd if os.path.isabs(gd) else os.path.join(mwt, gd), 'index.lock')
    try:
        age = (time.time() if now is None else now) - os.path.getmtime(lock)
    except OSError:
        return ''
    if age < LOCK_STALE_S:
        return ''
    try:
        os.remove(lock)
    except OSError as e:
        return 'a stale index.lock (%.0f s old) could not be removed: %s' % (age, e)
    return 'removed a stale index.lock (%.0f s old)' % age


def master_run(argv, base, wt, sh_=sh, timeout=STEP_TIMEOUT_S):
    """READY-MASTER-RED: (rc, out) of one plan step on the base sha alone, in a detached worktree of this repo kept at
    MASTER_WT (made once, moved to the base each time); None when that worktree cannot be made or moved.
    CV-READY-POST: a test or tool the branch ADDS is red on master only as "not found", which is no baseline - it is the
    branch's own, as the lander's hopeless_on_master treats a file master lacks. A step whose every file master lacks
    (a new tool's selftest, a new test) has no master reading (None); a pytest chunk runs on master without the files
    master lacks, and its output names them (NOT_ON_MASTER) so a red in them stays the branch's (master_shares_red)."""
    MASTER_WHY[0] = ''
    if not os.path.isdir(MASTER_WT):
        sh_(['git', 'worktree', 'prune'], wt)            # the sweep removes an idle worktree's folder; git still lists it
        rc, out = sh_(['git', 'worktree', 'add', '-q', '--detach', MASTER_WT, base], wt)
    else:
        healed = heal_master_wt(MASTER_WT, sh_=sh_)      # MASTER-WT-HEAL: a dead git's lock, then a forced checkout
        rc, out = sh_(['git', 'checkout', '-q', '--detach', '--force', base], MASTER_WT)
        if healed:
            out = '%s; %s' % (healed, out or '')
    if rc != 0:
        MASTER_WHY[0] = 'git could not put %s at %s: %s' % (MASTER_WT, str(base)[:12],
                                                           ' '.join(str(out or '').split())[-200:])
        return None
    files = step_files(argv)
    gone = [f for f in files if not os.path.isfile(os.path.join(MASTER_WT, f))]
    if not gone:
        return sh_(argv, MASTER_WT, timeout=timeout)
    if not is_pytest(argv) or len(gone) == len(files):
        MASTER_WHY[0] = 'master lacks %s (new on this branch: no baseline)' % ', '.join(gone[:3])
        return None
    kept = list(argv[:1]) + [a for a in list(argv)[1:] if str(a).split('::')[0] not in gone]
    mrc, mout = sh_(kept, MASTER_WT, timeout=timeout)
    return mrc, '%s\n%s %s' % (mout or '', NOT_ON_MASTER, ' '.join(gone))


NOT_ON_MASTER = 'READY-POST NOT-ON-MASTER:'


def is_pytest(argv):
    """the step runs pytest (`-m pytest` in its argv) (pure)"""
    return any(str(a) == 'pytest' for a in argv)


def step_files(argv):
    """the repo-relative .py files a step runs (its argv after the interpreter; a node id's file part) (pure)"""
    out = []
    for a in list(argv)[1:]:
        f = str(a).split('::')[0]
        if f.endswith('.py') and not os.path.isabs(f) and not f.startswith('-'):
            out.append(f)
    return out


PYTEST_ID = re.compile(r'(?m)^(?:FAILED|ERROR) (\S+)')


def master_shares_red(argv, branch_out, m):
    """READY-MASTER-RED, judged (CV-READY-POST, CODEX-VERIFY of 5e5fa1a7 11-28): True when master's reading m = (rc, out) of
    the same step is red for the same tests, so the step's red is not this branch's (pure).
    - no master reading (None) excuses nothing;
    - a pytest step master answers 4 (a file or node not found) or 5 (no test collected) has no such tests on master: the
      branch's own (engine_autoland.master_says_red);
    - a pytest step is master's only when every test the branch fails (its FAILED/ERROR ids) is red on master too, BY ID:
      a file red on master for test_a excuses nothing in a branch that breaks test_b in it, and one master-red file of a
      chunk excuses no other file (a bare file id excuses only that same bare id);
    - a branch red with no test id to compare (a timeout, a crash) is the branch's in a chunk that holds files master lacks,
      and when master's red names test ids (master failed those tests, the branch failed some other way)"""
    if m is None or not red_lines([{'name': 'master', 'rc': m[0], 'out': m[1]}]):
        return False
    if is_pytest(argv):
        if m[0] in (4, 5):
            return False
        mine = set(PYTEST_ID.findall(branch_out or ''))
        theirs = set(PYTEST_ID.findall(m[1] or ''))
        if not mine and (theirs or NOT_ON_MASTER in (m[1] or '')):
            return False
        # CODEX-VERIFY 12-06 on 7d16b513: master's red excuses only the same id. A bare file id in master's reading (a
        # file master cannot collect) no longer excuses a named test of that file - that hid a test this branch broke.
        if any(i not in theirs for i in mine):
            return False
    return True


ALONE_MAX_FILES = 8             # READY-ALONE: the red files of one step run alone (a chunk red names its own quickly)
ALONE_TIMEOUT_S = _env_secs('B4L_READY_ALONE_TIMEOUT_S', 600)


def alone_runs(argv, branch_out):
    """READY-ALONE: [(file, [node id, ...]), ...] - the tests a red pytest step failed, grouped by the file that step runs
    (pure). Only the step's own files count (a FAILED id from elsewhere is no part of this step). A BARE file id (an ERROR
    that names no test) is the file's own red and is kept: `pytest <file>` reproduces the error, so it is judged like a
    test - CODEX-VERIFY 12-06 on 7d16b513, where dropping it cleared a chunk while one file never collected. A file with
    both a bare error and failed ids runs as the FILE alone (ids add nothing to a file that cannot collect)."""
    files = step_files(argv)
    groups, seen = [], {}
    for i in PYTEST_ID.findall(branch_out or ''):
        f = i.split('::')[0]
        if f not in files:
            continue
        if f not in seen:
            seen[f] = []
            groups.append((f, seen[f]))
        key = i if '::' in i else f                   # a bare ERROR names the file: run the file
        if key not in seen[f]:
            seen[f].append(key)
    return [(f, [f] if f in ids else ids) for f, ids in groups if ids]


def alone_argv(ids, py='python'):
    """one pytest process for one file's failed tests, run as the chunk ran them (pure)"""
    return [py, '-m', 'pytest', '-q', '-p', 'no:cacheprovider'] + list(ids)


def alone_classify(argv, branch_out, wt, sh_=sh, mr=None, timeout=None, log=print, master_ok=True):
    """READY-ALONE (engine 12-06 06:1xZ, row t_261206061713346dd2, measured on TICK-SIDE t_261205213231095d8e): a step red
    on the branch whose reading on master shares nothing is judged again by its FAILING TESTS RUN ALONE - one pytest
    process per file, on the branch and on the base sha. That READY was refused twice for reds that were not the branch's:
    the branch's own engines/ test file shifted the 200-file chunk, so two kill tests landed after different neighbours
    (test_kill_4586_74 passed ALONE on the branch - an order leak; test_kill_5197_49 failed ALONE on master too - a hidden
    master red, row TEST-ORDER-5197).
    -> (verdict, master_files, order_files): 'master' red alone on master too (master-red, not this branch); 'order' green
    alone on the branch (an order leak: the chunk's neighbours are the red); 'branch' red alone on the branch and green
    alone on master, or master has no such file or test (a new test's red is its own); '' no pytest step, or no test id to
    run alone (a bare file error, a timeout, a crash: nothing is cleared).
    master_ok=False (the step got no master reading at all) still lets the branch's alone run prove an order leak, and can
    never claim master-red: a red is only called master's when master was read."""
    if not is_pytest(argv):
        return '', [], []
    all_groups = alone_runs(argv, branch_out)
    if not all_groups:
        return '', [], []
    groups = all_groups[:ALONE_MAX_FILES]
    overflow = len(all_groups) - len(groups)          # CV-READY-POST 12-06: an unexamined red file is never cleared
    to = ALONE_TIMEOUT_S if timeout is None else timeout
    py = str(argv[0]) if argv else 'python'
    verdict, mfiles, ofiles = '', [], []
    for f, ids in groups:
        a = alone_argv(ids, py)
        brc, bout = sh_(a, wt, timeout=to)                  # the same tests, alone, on the branch
        if brc == 0:
            ofiles.append(f)
            log('  %s: green alone on this branch - order-dependent, not this branch' % f)
            continue
        if not master_ok:                                   # no master reading: only the order leak is provable
            verdict = 'branch'
            log('  %s: red alone on this branch, no master reading: this branch\'s own' % f)
            continue
        m = None
        try:
            try:
                m = mr(a, to=to) if mr is not None else None
            except TypeError:
                m = mr(a)
        except Exception as e:                              # noqa: BLE001 - no master reading is no excuse
            MASTER_WHY[0] = 'the alone run on master raised %s' % type(e).__name__
            m = None
        if m is not None and master_shares_red(a, bout, m):
            mfiles.append(f)
            log('  %s: red alone on master too - master-red, not this branch' % f)
        else:
            verdict = 'branch'                              # red alone here and green (or absent) alone on master
            log('  %s: red alone on this branch%s - this branch\'s own' % (
                f, '' if m is not None else ' (master has no such test)'))
    if overflow:                                        # more red files than the cap: the unexamined ones stay red
        log('  %d of %d red file(s) were not run alone (cap %d): the step stays red'
            % (overflow, len(all_groups), ALONE_MAX_FILES))
        return 'branch', mfiles, ofiles
    if verdict == 'branch':
        return 'branch', mfiles, ofiles
    if mfiles:
        return 'master', mfiles, ofiles
    return ('order' if ofiles else ''), mfiles, ofiles


REEXEC_ENV = 'B4L_READY_REEXEC'      # HOW MANY hand-overs this invocation has done (a count, not a one-shot flag)
REEXEC_MAX = 3                        # a bound, so a merge that keeps moving the script cannot loop for ever


def _file_hash(path):
    import hashlib
    try:
        with open(path, 'rb') as fh:
            return hashlib.sha1(fh.read()).hexdigest()
    except OSError:
        return ''


SELF_PATH = os.path.abspath(__file__)
SELF_HASH = _file_hash(SELF_PATH)                       # this program as it was loaded


def target_self(wt):
    """the ready_post.py the TARGET worktree runs (pure). CODEX-VERIFY finding 1 on bf03b1db: the merge happens in `--wt`,
    and ready_post.py invoked from one checkout with `--wt` pointing at another merged the other worktree and then graded
    it with the CALLING checkout's code - its own file, of course, had not changed. The file to watch, and the file to run
    again, is the target worktree's."""
    return os.path.join(str(wt or os.getcwd()), 'tools', 'ready_post.py')


def wt_from_argv(argv):
    """the --wt value of an argument list (pure): '--wt X' or '--wt=X', '' when it carries none"""
    args = list(argv or [])
    for i, a in enumerate(args):
        s = str(a)
        if s == '--wt' and i + 1 < len(args):
            return str(args[i + 1])
        if s.startswith('--wt='):
            return s.split('=', 1)[1]
    return ''


def reexec_needed(path=None, loaded=None, env=None):
    """READY-REEXEC: True when the script the plan would RUN is not the copy this process loaded (the merge changed it).
    `path` is the file compared - the TARGET worktree's copy (target_self(wt)); this process's own path is only the default.
    The count in REEXEC_ENV bounds the loop and answers CODEX-VERIFY finding 2 on bf03b1db: "already re-ran once" is not
    "now current" - the re-run does its own merge, origin/master can advance in between, and if that merge moves the script
    again the re-run must hand over again. Past REEXEC_MAX the last copy grades: a bounded hand-over beats an endless one.
    (pure but for one file read)"""
    env = os.environ if env is None else env
    try:
        done = int(str(env.get(REEXEC_ENV) or 0))
    except (TypeError, ValueError):
        done = 0
    if done >= REEXEC_MAX:
        return False
    now = _file_hash(path or SELF_PATH)
    return bool(now) and now != (SELF_HASH if loaded is None else loaded)


def stale_refusal(path=None, loaded=None, env=None):
    """a REASON to refuse to grade with this copy, or '' - CODEX-VERIFY findings 1 and 2 on d2049a05 (row t_26112911193884717e).
    Both are ways this program used to keep grading with code the merge had already replaced:
    - the target worktree has NO tools/ready_post.py (the merge deleted it): an empty hash read as "unchanged", so the
      loaded copy graded a branch whose own plan file is gone;
    - the file still differs from the loaded copy after REEXEC_MAX hand-overs: grading now would grade with stale code, and
      a READY whose own gate ran other code is not a gate, so it REFUSES instead of posting (the name says why).
    (pure but for one file read)"""
    env = os.environ if env is None else env
    path = path or SELF_PATH
    now = _file_hash(path)
    if not now:
        return 'the target worktree has no %s to grade with (the merge deleted it)' % path
    loaded = SELF_HASH if loaded is None else loaded
    if now == loaded:
        return ''
    try:
        done = int(str(env.get(REEXEC_ENV) or 0))
    except (TypeError, ValueError):
        done = 0
    if done >= REEXEC_MAX:
        return ('this program\'s own file changed again after %d hand-over(s), so this copy would grade with stale code'
                % done)
    return ''


def reexec_argv(argv, row):
    """the re-run's arguments (pure): the same, with the row the first run already has in place of '-', and --new / --note /
    --difficulty dropped, so the re-run never creates a second row"""
    out, skip = [row], False
    for a in argv[1:]:
        if skip:
            skip = False
            continue
        if a in ('--new', '--note', '--difficulty'):
            skip = True
            continue
        out.append(a)
    return out


def _own_streams():
    """READY-REEXEC-OUTPUT (row t_26120404460781bafd, measured 12-04 on this laptop): a child started with no stdout/stderr
    argument wrote NOTHING to a parent whose stdout was a file or a pipe (even a flushed line), so a re-run's step lines and its
    'no READY: N step(s) red' never reached the log and JLT's rc=3 could not be read. The parent's own streams, flushed first,
    bring them back; a stream with no file descriptor (a test's StringIO) is left out and the child inherits as before."""
    out = {}
    for key, stream in (('stdout', sys.stdout), ('stderr', sys.stderr)):
        try:
            stream.flush()
            stream.fileno()
        except (AttributeError, OSError, ValueError):       # io.UnsupportedOperation is both OSError and ValueError
            continue
        out[key] = stream
    return out


def _reexec(row):
    """run this program again from the merged file IN THE TARGET WORKTREE -> its exit code (the count in REEXEC_ENV says
    how many hand-overs this invocation has already made, so a re-run whose own merge moves the script hands over again)"""
    argv = reexec_argv(sys.argv[1:], row)
    script = target_self(wt_from_argv(argv) or os.getcwd())
    try:
        done = int(str(os.environ.get(REEXEC_ENV) or 0))
    except ValueError:
        done = 0
    return subprocess.call([sys.executable, script] + argv,
                           env=dict(os.environ, **{REEXEC_ENV: str(done + 1)}), **_own_streams())


REEXEC = _reexec                                        # (a test replaces it)
REEXEC_DONE = 'graded by the merged ready_post.py (its lines are above)'


def keyscan_line(wt, base='origin/master', which=shutil.which, sub=subprocess.run, timeout=120):
    """Run redacted gitleaks on origin/master..HEAD; warn only, never block."""
    if not which('gitleaks'):
        return 'KEYSCAN: skipped (gitleaks not installed here)'
    argv = ['gitleaks', 'git', '--redact', '--no-banner',
            '--log-opts', '%s..HEAD' % base, '--report-format', 'json', '--report-path', '-']
    try:
        r = sub(argv, cwd=wt, capture_output=True, text=True,
                encoding='utf-8', errors='replace', timeout=timeout, **NOWIN)
    except Exception as e:                               # noqa: BLE001 - warning only, never blocks READY
        return 'KEYSCAN: skipped (gitleaks error: %s)' % str(e)[:80]
    if r.returncode not in (0, 1):
        return 'KEYSCAN: skipped (gitleaks exit %d)' % r.returncode
    try:
        findings = json.loads(r.stdout or '[]')
    except Exception as e:                               # noqa: BLE001
        return 'KEYSCAN: skipped (gitleaks parse error: %s)' % str(e)[:60]
    if not isinstance(findings, list) or any(not isinstance(f, dict) for f in findings):
        return 'KEYSCAN: skipped (gitleaks unexpected json: %s)' % type(findings).__name__
    if not findings:
        return 'KEYSCAN: 0 findings'
    locs = ', '.join('%s:%s' % (f.get('File', '?'), f.get('StartLine', '?')) for f in findings[:5])
    more = ' (+%d more)' % (len(findings) - 5) if len(findings) > 5 else ''
    return 'KEYSCAN: %d findings (redacted) - see %s%s' % (len(findings), locs, more)


def cap_of(name, argv):
    """the seconds one plan step may take: a dependent's, else B4L_READY_STEP_S, and for the one-process conftest step the
    lander's own file-count cap (engine_autoland.step_cap, row t_261205081030f8685f)"""
    base = DEPENDENT_TIMEOUT_S if '(depends on ' in name else STEP_TIMEOUT_S
    if not str(name).startswith('conftest names'):
        return base
    import engine_autoland
    return engine_autoland.step_cap(name, argv, base)


FLEET = [None]      # TESTS-TO-RUNNERS: main() sets the lane factory (_fleet_lane); a test hands in a fake, so run() reaches no
                    # GitHub from a test


def _fleet_lane(wt, steps, log=print):
    """tools/runner_tests.lane_for from THIS tree: the steps of fleet code start on a GitHub runner; None = all here"""
    sys.path.insert(0, HERE)
    import runner_tests
    return runner_tests.lane_for(wt, steps, log=log, cap=cap_of)


def _live_ledger():
    """RESULT-LEDGER: tools/result_ledger.py, or None when it cannot load (the ledger never fails a READY)"""
    try:
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        import result_ledger
        return result_ledger
    except Exception:                                    # noqa: BLE001
        return None


# READ-WHY-AT-READY (engine 12-08, the admin: agents break each other's work because they change things without knowing why
# they are so; measured: 30 of 89 FIXES lines in 7 days fixed another author's commit). Every removed or changed line of the
# branch is blamed on its merge base; a commit younger than READ_WHY_DAYS days that the branch does not carry must be
# acknowledged by a line 'READ-WHY: <sha7+> - keeps|reverses: <reason>' in a commit message of the branch. A slow check only
# prints a NOTICE: it is never a lock that holds a landing.
READ_WHY_DAYS = 14
READ_WHY_CAP = 15
READ_WHY_BUDGET_S = 20
READ_WHY_RE = re.compile(r'^\s*READ-WHY:\s*([0-9a-fA-F]{7,40})\s*-\s*(?:keeps|reverses)\s*:\s*\S', re.M)
_HUNK_RE = re.compile(r'^@@ -(\d+)(?:,(\d+))? \+')
_WHY_LINE_RE = re.compile(r'^\s*(?:Why|DECIDED|FIXES)\b|\bt_[0-9a-f]{8,}', re.I)


def removed_ranges(diff):
    """{old path: [(first, last)]} of the lines a -U0 diff (no renames) removes or changes (pure); a new file has none"""
    out, path = {}, None
    for ln in diff.splitlines():
        if ln.startswith('--- '):
            path = None if ln[4:].strip() == '/dev/null' else ln[4:].strip().split('\t')[0]
            path = path[2:] if path and path.startswith('a/') else path
        elif ln.startswith('@@') and path:
            m = _HUNK_RE.match(ln)
            if m:
                n = int(m.group(2)) if m.group(2) is not None else 1
                if n > 0:
                    a = int(m.group(1))
                    out.setdefault(path, []).append((a, a + n - 1))
    return out


def blamed_shas(blame):
    """{sha: committer time} from git blame --line-porcelain output (pure)"""
    out, cur = {}, None
    for ln in blame.splitlines():
        m = re.match(r'^([0-9a-f]{40}) \d+ \d+', ln)
        if m:
            cur = m.group(1)
        elif ln.startswith('committer-time ') and cur:
            try:
                out[cur] = int(ln.split()[1])
            except ValueError:
                pass
    return out


def read_why_check(wt, base='origin/master', sh_=sh, log=print, now=None, budget_s=READ_WHY_BUDGET_S):
    """'' when the branch may be posted, else the refusal text (the young foreign commits it changes without a READ-WHY line)"""
    from concurrent.futures import ThreadPoolExecutor, as_completed, TimeoutError as FTimeout
    t0 = time.time()
    try:
        rc, mb = sh_(['git', 'merge-base', base, 'HEAD'], wt)
        mb = mb.strip()
        if rc != 0 or len(mb) != 40:
            return ''
        rc, diff = sh_(['git', 'diff', '-U0', '--no-renames', '--no-color', mb, 'HEAD'], wt, timeout=budget_s + 5)
        if rc != 0:
            return ''
        jobs = [(p, a, b) for p, rs in removed_ranges(diff).items() for a, b in rs]
        if not jobs:
            return ''
        pool = ThreadPoolExecutor(max_workers=4)
        young = {}
        try:
            futs = [pool.submit(sh_, ['git', 'blame', '--line-porcelain', '-w', '-L', '%d,%d' % (a, b), mb, '--', p], wt,
                                budget_s + 5) for p, a, b in jobs]
            for f in as_completed(futs, timeout=max(0.0, budget_s - (time.time() - t0))):
                brc, bout = f.result()
                if brc == 0:
                    young.update(blamed_shas(bout))
        except FTimeout:
            log('  NOTICE: READ-WHY check ran over %d s and was skipped (no refusal)' % budget_s)
            return ''
        finally:
            pool.shutdown(wait=False, cancel_futures=True)
        cutoff = (now if now is not None else time.time()) - READ_WHY_DAYS * 86400
        young = [s for s, t in young.items() if t >= cutoff]
        if not young:
            return ''
        _, own = sh_(['git', 'rev-list', mb + '..HEAD'], wt)
        own = set(own.split())
        young = [s for s in young if s not in own]
        _, msgs = sh_(['git', 'log', mb + '..HEAD', '--format=%B'], wt)
        acked = [m.group(1).lower() for m in READ_WHY_RE.finditer(msgs)]
        missing = [s for s in young if not any(s.startswith(a) for a in acked)]
        if not missing:
            return ''
        info = []
        for s in missing:
            _, o = sh_(['git', 'show', '-s', '--format=%h%x1f%cs%x1f%an%x1f%s%x1f%b', s], wt)
            h, d, an, subj, body = (o.split('\x1f') + ['', '', '', '', ''])[:5]
            why = [l.strip()[:160] for l in body.splitlines() if _WHY_LINE_RE.search(l)][:2]
            info.append((d, '%s %s %s %s' % (h.strip(), d, an, subj[:90]), why))
        info.sort(key=lambda x: x[0], reverse=True)
        lines = ['refused: this branch changes or removes lines of %d commit(s) under %d days old that no commit of the branch '
                 'acknowledges (the admin 12-08: agents break each other\'s work by changing what they did not read):' % (
                     len(info), READ_WHY_DAYS)]
        for _, head, why in info[:READ_WHY_CAP]:
            lines.append('  ' + head)
            lines.extend('      ' + w for w in why)
        if len(info) > READ_WHY_CAP:
            lines.append('  ... and %d more' % (len(info) - READ_WHY_CAP))
        lines.append('Read why each was set. Then add READ-WHY: <sha> - keeps: ... or reverses: ... to a commit on your branch '
                     'and run ready_post again.')
        return '\n'.join(lines)
    except Exception as e:                                # noqa: BLE001 - the check never locks a landing
        log('  NOTICE: READ-WHY check failed (%s: %s), skipped' % (type(e).__name__, str(e)[:100]))
        return ''


# CAP-GUARD-DOOR (engine_helper 12-09, row t_26120916024589a766, kit case C10): a branch that ADDS a cap, a limit or a hook with no admin quote and
# no test that names it is refused here, next to READ-WHY (tools/cap_guard_door.py says what and why). The import is tolerant: a missing or
# broken module costs a landing nothing.
def cap_guard_check(wt, base='origin/master', sh_=sh, log=print):
    """'' when the branch may be posted, else the refusal text"""
    try:
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        import cap_guard_door
        return cap_guard_door.check_branch(wt, base, sh_)
    except Exception as e:                                # noqa: BLE001 - the check never locks a landing
        log('  NOTICE: CAP-GUARD-DOOR check failed (%s: %s), skipped' % (type(e).__name__, str(e)[:100]))
        return ''


# READY-LIVE-PROOF: the summary lines a green step ends with; no other output goes to the board
RESULT_LINE = re.compile(r'\d+ passed|selftest\b.*\bok\b|^PASS\b', re.I)


def proof_line(results, env=None):
    """READY-LIVE-PROOF (engine 12-10, t_261210084223d855e9): the READY note's line naming the run that proved it. Line 1
    stays 'READY <branch> <sha>', which every reader parses; the lander runs the row's check for a note without proof."""
    if not results:
        return 'PROOF none: no test step for these files'
    rid = str((os.environ if env is None else env).get('B4L_RUN_ID') or '')
    last = ''
    for r in reversed(results):
        found = [ln.strip() for ln in str(r.get('out') or '').splitlines() if RESULT_LINE.search(ln.strip())]
        if r['rc'] == 0 and found:
            last = '; ' + found[-1][:120]
            break
    return 'PROOF %s%d of %d step(s) green%s' % ('run %s: ' % rid if rid else '', sum(r['rc'] == 0 for r in results),
                                              len(results), last)


def run(row, wt, dry=False, sh_=sh, plan_=plan, post=None, log=print, row_ok=None, build_=None, master_=None,
        evidence=None, keyscan=None, widen=None, ledger=None, read_why=None, seen=None, cap_guard=None):
    """-> (exit code, the READY line or the reason)"""
    # READY-POST-ROW (engine 11-22 03:5xZ): a mistyped row id ran all 14 steps, then the post failed with 404 - the row is
    # checked first (live only; a test that hands in its own post checks nothing unless it hands in row_ok)
    check = row_ok or (hub_row_ok if post is None and not dry else None)
    if check is not None and not check(row):
        return 2, 'refused: the board holds no row %s' % row
    rc, out = sh_(['git', 'status', '--porcelain'], wt)
    d = dirty(out) if rc == 0 else ['(git status failed: %s)' % out.strip()[:120]]
    if d:
        return 2, 'refused: tracked changes not committed: %s' % ', '.join(d[:6])
    # READY-POST-MERGE (engine 11-22 03:5xZ): a branch behind master planned from a two-dot diff, so files master changed
    # looked touched (14 steps, research_feed red on its own master change). Merge master first, as the lander does.
    sh_(['git', 'fetch', '-q', 'origin'], wt)
    _, base = sh_(['git', 'rev-parse', 'origin/master'], wt)       # READY-POST-PIN: this master sha, fixed for the run
    base = base.strip() if len(base.strip()) == 40 else 'origin/master'
    if sh_(['git', 'merge-base', '--is-ancestor', base, 'HEAD'], wt)[0] != 0:
        mrc, mout = sh_(['git', 'merge', '-q', '--no-edit', base], wt)
        if mrc != 0:
            sh_(['git', 'merge', '--abort'], wt)
            return 2, 'refused: origin/master does not merge cleanly into this branch: %s' % mout.strip()[:160]
        log('  merged origin/master into the branch first (as the lander does)')
        # READY-REEXEC (forge 11-29 07:4xZ, row t_2611290751572bbf16, measured): run from a branch's own copy, this program
        # merged master and then graded the branch with the BRANCH's old rules - fbe6208d's script-test rule was missing, so
        # a stale branch went red on test_shard_claim.py ('no tests ran') that master's ready_post runs green. When the merge
        # changed this very file, the merged file grades the branch: it runs once more (an env marker stops a second time).
        _stale = stale_refusal(target_self(wt))     # CODEX-VERIFY: never grade with code the merge replaced
        if _stale:
            return 2, 'refused: %s - nothing posted' % _stale
        if reexec_needed(target_self(wt)):          # the TARGET worktree's copy, never this process's own path
            log('  ready_post.py changed with the merge in %s: the merged copy grades the branch' % wt)
            return REEXEC(row), REEXEC_DONE
    _, branch = sh_(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], wt)
    _, sha = sh_(['git', 'rev-parse', 'HEAD'], wt)
    branch, sha = branch.strip(), sha.strip()
    if not branch or branch == 'HEAD' or len(sha) != 40:
        return 2, 'refused: no branch or sha (%r %r)' % (branch, sha)
    rw = (read_why or (lambda w, b: read_why_check(w, b, sh_=sh_, log=log)))(wt, base)
    if rw:
        return 2, rw
    cg = (cap_guard or (lambda w, b: cap_guard_check(w, b, sh_=sh_, log=log)))(wt, base)
    if cg:
        return 2, cg
    fix = (build_ or (lander_build_check if post is None else (lambda *a: '')))(wt, sha, base)
    if fix:
        return 2, 'refused: %s (the lander would answer this as a FIX)' % fix
    _, remote = sh_(['git', 'ls-remote', 'origin', 'refs/heads/' + branch], wt)
    if not remote.startswith(sha):
        prc, pout = sh_(['git', 'push', '-q', '-u', 'origin', branch], wt)
        _, remote = sh_(['git', 'ls-remote', 'origin', 'refs/heads/' + branch], wt)
        if prc != 0 or not remote.startswith(sha):
            return 2, 'refused: origin does not hold %s at %s (push: %s)' % (branch, sha[:8], pout.strip()[:160])
    # UI-LIVE (forge 12-09, [KIT] DONE-GATE): the --seen pre-check in main cannot see the diff - a page or feed change is
    # judged here, before any step runs, on the INSTALLED app or the live page (a preview read is site's 12-08 fault)
    _uip = ui_paths(sh_(['git', 'diff', '--name-only', base, 'HEAD'], wt)[1])
    if _uip:
        _uok, _uwhy = ui_seen_ok(SEEN.get(row, '') if seen is None else seen)
        if not _uok:
            return 2, 'refused: %s (this branch changes %s)' % (_uwhy, ', '.join(_uip[:3]))
    # SPARSE-WIDEN: to the lander's view BEFORE the steps, so a dir off the cone is not a false red
    (widen or widen_sparse)(wt, sh_=sh_, log=log)
    results = []
    try:
        steps = plan_(wt, base)
    except TypeError:                                    # a test's plan that takes the worktree only
        steps = plan_(wt)
    # RESULT-LEDGER (engine 12-06, row t_26120613362589588f; walks recipe rank 1): every step's verdict is filed under a
    # fingerprint of the code it reads (tools/result_ledger.py). WEEK ONE IS LOG-ONLY: a green hit is said, the step still
    # runs, and result_ledger.py --report counts would-skip hours and split keys before any skip is allowed.
    led = ledger if ledger is not None else (_live_ledger() if post is None and not dry else None)
    # TESTS-TO-RUNNERS (engine 12-10, row t_261210121444c40d60; the admin 12-10: "are you doing tests on the laptop that
    # could be done on github runner?"): the steps whose files are fleet code start on a GitHub runner NOW, the rest run
    # here meanwhile; a runner GREEN stands for the step, anything else (red, no answer, lane off) runs it here as before.
    # Results keep the plan's order (READY-MASTER-RED zips them with the steps).
    _lane = None
    if FLEET[0] is not None and steps:
        try:
            _lane = FLEET[0](wt, steps, log)
        except Exception as e:                           # noqa: BLE001 - the lane never fails a READY
            log('  fleet runners: %s: %s; every step runs here' % (type(e).__name__, str(e)[:160]))
            _lane = None
    by_i = {}

    def _one(i, name, argv):
        t0 = time.time()
        fp = hit = None
        if led is not None:
            try:
                fp = led.fingerprint(argv, wt)
                hit = led.lookup(fp)
            except Exception:                            # noqa: BLE001 - the ledger never fails a READY
                fp = hit = None
            if hit:
                log('  LEDGER would skip (log-only week): green %s on %s (row %s): %s' % (
                    time.strftime('%m-%d %H:%MZ', time.gmtime(float(hit.get('t') or 0))), str(hit.get('sha') or '?')[:8],
                    hit.get('row') or '?', str(name)[:80]))
        timeout = cap_of(name, argv)
        src, sout = sh_(argv, wt, timeout=timeout)
        # READY-RETRY: a busy CPU's timeout gets one longer run. Only sh()'s own timeout ('timed out after N s') is one: a
        # test that EXITS 124 is a red, never retried (READY-SCRIPT-AST, the verifier of fbe6208d's 3rd finding)
        if src == TIMED_OUT_RC and str(sout).startswith('timed out after') and '(depends on ' in name:
            log('  timed out at %d s, run once more with %d s: %s' % (timeout, timeout * RETRY_X, name))
            src, sout = sh_(argv, wt, timeout=timeout * RETRY_X)
        if src != 0:                                     # CONE-GAP: a module the sparse worktree lacks, once
            gap = cone_gap(wt, sout, sh_=sh_)
            if gap:
                arc, aout = sh_(['git', 'sparse-checkout', 'add'] + gap, wt)
                log('  %s: No module named ... outside the sparse cone - added %s, run once more%s' % (
                    name, ', '.join(gap), '' if arc == 0 else ' (the add failed: %s)' % str(aout).strip()[:120]))
                if arc == 0:
                    src, sout = sh_(argv, wt, timeout=timeout)
        by_i[i] = {'name': name, 'rc': src, 'out': sout}
        if led is not None and fp:
            try:
                led.file_step(fp, row, branch, sha, name, src, time.time() - t0, hit=hit)
            except Exception:                            # noqa: BLE001
                pass
        cap = ', cap %d s' % timeout if name.startswith('conftest names') else ''
        log('  %s %s (%.0f s%s)' % ('green' if src == 0 else 'RED  ', name, time.time() - t0, cap))

    try:
        _later = []
        for i, (name, argv) in enumerate(steps):
            if _lane is not None and i in _lane.picked:
                _later.append(i)
                continue
            _one(i, name, argv)
        if _later:
            _lane.wait()
            for i in _later:
                name, argv = steps[i]
                a = (_lane.answers or {}).get(i)
                if a is not None and a.get('rc') == 0:
                    by_i[i] = {'name': name, 'rc': 0, 'where': 'fleet',
                               'out': 'green on a GitHub runner (fleet run %s)\n%s' % (_lane.run_id, str(a.get('tail') or '')[-1500:])}
                    log('  green %s (fleet runner run %s, %.0f s there)' % (name, _lane.run_id, a.get('secs') or 0))
                else:
                    log('  runner: %s - runs here (%s)' % (str(name)[:80], ('rc %s there' % a.get('rc')) if a is not None
                                                             else (_lane.why or 'no answer')))
                    _one(i, name, argv)
    finally:
        if _lane is not None:
            _lane.close()
    results = [by_i[i] for i in range(len(steps))]
    named = []
    ordered = []                                         # READY-ALONE: steps green alone on the branch (an order leak)
    if red_lines(results):
        # READY-MASTER-RED (engine 11-26): the lander lands past a test red on master too and names it (engine_autoland
        # 'named'); the same rule here - a red step is run again on the base sha alone, and only a red master does not
        # share is this branch's. A master run that cannot be made keeps the step red.
        mr = master_ or (lambda argv, to=STEP_TIMEOUT_S: master_run(argv, base, wt, sh_=sh_, timeout=to))
        keep = []
        for r, (name, argv) in zip(results, steps):
            if not red_lines([r]):
                keep.append(r)
                continue
            to = cap_of(name, argv)
            try:
                try:
                    m = mr(argv, to=to)
                except TypeError:
                    m = mr(argv)
            except Exception as e:                       # noqa: BLE001 - no master reading: the step stays red
                MASTER_WHY[0] = 'the master run raised %s' % type(e).__name__
                m = None
            if m is None:                                # NO-MASTER-READING (12-04): say it, never keep a red silently
                log('  no master reading (the step stays red): %s - %s' % (str(name)[:80], MASTER_WHY[0] or 'none given'))
                MASTER_WHY[0] = ''
            if master_shares_red(argv, r.get('out'), m):  # CV-READY-POST: master red for the SAME tests, in files it has
                named.append(name)
                log('  master-red (not this branch): %s' % name)
            else:                                        # READY-ALONE: the red's own tests, run alone, decide
                av, _am, _ao = alone_classify(argv, r.get('out'), wt, sh_=sh_, mr=mr, timeout=to, log=log,
                                              master_ok=m is not None)
                if av in ('master', 'order') and (_am or _ao):
                    if _am:
                        named.append(name)
                    if _ao:
                        ordered.append(name)
                else:
                    if av == 'branch' and (_am or _ao):   # PHONE-REVIEW 12:21Z: a mixed chunk keeps every file named
                        log('  the step stays red for its own file(s); also found: master-red %s, order-dependent %s' % (
                            ', '.join(x[:80] for x in _am[:3]) or 'none',
                            ', '.join(x[:80] for x in _ao[:3]) or 'none'))
                    keep.append(r)
        results_judged = keep
    else:
        results_judged = results
    red = red_lines(results_judged)
    if red:
        return 3, 'no READY: %d of %d step(s) red - %s' % (len(red), len(results), ' | '.join(red[:3]))
    line = 'READY %s %s' % (branch, sha)
    # EVID-ADMIT-1: the row's own evidence and this READY line are tiered against the records before anything is posted.
    # A contradicted item refuses (exit 2) and NOTHING is posted; an unverifiable one is a warning and the post goes on.
    ev = None if dry else (evidence if evidence is not None else (
        evidence_tier if (post is None and not NO_EVIDENCE[0]) else None))
    if ev is not None:
        bad, warn = ev(row, line, wt)
        for w in warn[:5]:
            log('  evidence: unverifiable (%s): %s' % (str(w.get('type') or '?'), str(w.get('why') or '')[:120]))
        if bad:
            return 2, 'refused: %d contradicted evidence item(s) - %s' % (
                len(bad), ' | '.join('%s %s: %s' % (str(b.get('type') or '?'), str(b.get('ref') or '')[:48],
                                                    str(b.get('why') or '')[:150]) for b in bad[:4]))
    ks = keyscan(wt) if keyscan is not None else (keyscan_line(wt, base=base) if post is None else None)
    if ks:
        log('  ' + ks)
    if not dry:
        if named:                                        # READY-MASTER-RED: said on the row, before the READY
            (post or hub_post)(row, 'MASTER-RED (red on master %s too, not this branch): %s'
                               % (base[:8], ', '.join(n[:120] for n in named[:3])))
        if ordered:                                      # READY-ALONE: an order leak, said on the row too
            (post or hub_post)(row, 'ORDER-DEPENDENT (green alone on this branch, red only beside the chunk\'s '
                                    'neighbours): %s' % ', '.join(n[:120] for n in ordered[:3]))
        if SEEN.get(row):                                # DONE-GATE: the evidence first, the READY last (the newest note)
            (post or hub_post)(row, 'SEEN: ' + SEEN[row])
        # READY-EXTRA-LINES (engine 11-28): a FREE-FIX READY carries its PROBLEM and METER lines for PLANT-GATE, in the
        # same note, after the READY line (hand-posted ones lacked the SEEN before them and the lander skipped them)
        extra = list(EXTRA.get(row, [])) + ([ks] if ks else []) + [proof_line(results)]
        (post or hub_post)(row, line + ''.join('\n' + x for x in extra))
    return 0, '%s%s (%d step(s) green, the lander\'s plan)' % ('(dry) ' if dry else '', line, len(results))


def handoff_line(seen):
    """HANDOFF-ON-READY (engine 11-29; the admin: the waves' work must be used): wave 7's handoff_schema (cbfd8be5, the
    credited STUDY agent-handoff fact: fixed fields for changed files, validation, uncertainty, rollback and verification)
    ran nowhere. Each READY now prints which of the five its SEEN evidence carries, to the author, before the steps run.
    A meter, never a gate: nothing is refused and nothing is posted. -> the line, or '' when the checker cannot load"""
    try:
        import handoff_schema as HS
        got = HS.fields(seen or '')
        # HANDOFF-ON-READY-3 (CODEX-VERIFY :587): a checker with no FIELDS or a non-mapping answer is read here too
        fields = list(HS.FIELDS)
        if not isinstance(got, dict):
            raise TypeError('fields() answered %s, not a mapping' % type(got).__name__)
        miss = [f for f in fields if not got.get(f)]
    except Exception as e:                               # noqa: BLE001 - a meter that cannot load says so (CODEX-VERIFY 7106258c)
        return 'HANDOFF not read: tools/handoff_schema.py did not load (%s: %s); a meter, never a gate' % (
            type(e).__name__, str(e)[:80])
    return 'HANDOFF %d of %d fields in the SEEN evidence%s (tools/handoff_schema.py; a meter, never a gate)' % (
        len(fields) - len(miss), len(fields), (' - missing: ' + ', '.join(miss)) if miss else '')


def start_verify(row, sha, wt, popen=subprocess.Popen, env=None):
    """CODEX-VERIFY (engine 11-24, row t_261124090425073afb): after a posted READY, tools/codex_verify.py runs in the
    background - a verdict from the ChatGPT Plus plan's Codex (a note on the row and a line in records/codex_verify.jsonl).
    It never holds the READY or the lander: a detached process, its output dropped, every fault swallowed. B4L_CODEX_VERIFY=0
    turns it off. -> True when it was started"""
    env = os.environ if env is None else env
    if env.get('B4L_CODEX_VERIFY') == '0' or not sha or not row or row == '-':
        return False
    try:
        popen([sys.executable, '-X', 'utf8', '-B', os.path.join(HERE, 'codex_verify.py'), sha, '--row', row, '--repo', wt],
              stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True,
              creationflags=(0x08000000 | 0x00000200) if os.name == 'nt' else 0)       # no window, own group (NO-DETACHED 12-01)
        return True
    except Exception:                                    # noqa: BLE001 - advisory: the READY already stands
        return False


def hub_task(row):
    """the row as the hub answers it (its task dict), or {} - the one hub read the evidence tier needs"""
    sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
    import cc
    try:
        return ((cc.Hub(_WHO[0]).call('/api/v2/tasks/%s' % row) or {}).get('task') or {})
    except Exception:                                            # noqa: BLE001 - an unknown row answers 404
        return {}


def hub_row_ok(row):
    return bool(hub_task(row).get('id'))


def evidence_tier(row, line, wt, task=None, catalog=None, log=print):
    """EVID-ADMIT-1 (row t_261202005759e97edf): (bad, warn) from tools/evidence_backing.py over the row's own evidence
    AND the READY line itself. `bad` are contradicted items (the READY must not post); `warn` are unverifiable ones (it
    may). Never raises: a gate that crashes would block every post, so an unreadable record is a warning, not a refusal."""
    try:
        sys.path.insert(0, HERE)
        import evidence_backing as EB
    except Exception as e:                                       # noqa: BLE001 - the record reader is missing
        log('  evidence: gate unavailable (%s) - the READY is not gated' % type(e).__name__)
        return [], []
    try:
        items = list((task if task is not None else hub_task(row)).get('evidence') or [])
        items.append({'type': 'commit', 'ref': str(line)})       # the READY line is a claim of its own
        stores = [('worktree', wt)] + EB.load_stores(catalog or CATALOG)   # the branch's own repo answers first
        aud = EB.audit_row({'id': row, 'evidence': items}, EB.Ctx(stores=stores, repo=wt, artifacts=None))
    except Exception as e:                                       # noqa: BLE001 - never take the post down
        log('  evidence: the tiering failed (%s) - the READY is not gated' % type(e).__name__)
        return [], []
    return ([i for i in aud['items'] if i['tier'] == EB.CONTRADICTED],
            [i for i in aud['items'] if i['tier'] == EB.UNVERIFIABLE])


ENGINE_GOAL = 'g_engine'   # ROWS-GOAL: the goal a row filed by --new serves


def new_row(title, note=None, difficulty=1, hub=None):
    """create an engine-lane build row, claim it, add its note -> the board's id, or None"""
    if hub is None:
        sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
        import cc
        hub = cc.Hub(_WHO[0])
    if not title:
        return None
    # NEW-REUSE (engine 11-22 10:3xZ, measured): the row is made before the checks run, so a red check and a second
    # --new with the same title made a second row (SCOUT-FIT t_261122091411dd662f, SHIP-READ-FRESH reused by hand).
    # An open engine-lane row with the same title is taken again instead.
    want = str(title)[:120]

    def reuse():
        for status in ('claimed', 'todo'):
            open_rows = (hub.call('/api/v2/tasks?status=%s&lane=engine&limit=300' % status) or {}).get('tasks') or []
            same = [t for t in open_rows if str(t.get('title') or '') == want]
            if same:
                rid = same[0]['id']
                hub.call('/api/v2/tasks/%s/claim' % rid, {'lease_s': 3600})
                return rid
        return None
    got = reuse()
    if got:
        return got
    # ROWS-GOAL (engine 11-23): a row engine files names its goal, so the roadmap (work_tree.roadmap_rows) places it by
    # goal_id, never by its fleet's guess
    # NEW-ROW-ONCE (engine 11-25 14:0xZ, measured: on the slow uplink one --new made THREE rows with one title - the
    # client retried a POST whose answer timed out after the hub had made the row): the create is one try with a long
    # wait; when its answer is lost, the row it may have made is looked up by title before anything else
    try:
        r = hub.call('/api/v2/tasks', {'title': want, 'lane': 'engine', 'fleet': 'engine', 'kind': 'build',
                                       'difficulty': int(difficulty), 'goal_id': ENGINE_GOAL}, tries=1, timeout=60)
    except Exception:                                  # noqa: BLE001 - a lost answer: did the row get made?
        got = reuse()
        if got:
            return got
        raise
    rid = (r or {}).get('id') or ((r or {}).get('task') or {}).get('id')   # the board answers {'ok', 'task': {...}}
    if rid:
        hub.call('/api/v2/tasks/%s/claim' % rid, {'lease_s': 3600})
        if note:
            hub.call('/api/v2/tasks/%s/update' % rid, {'note': str(note)})
    return rid


def ready_body(status, note):
    """READY-REOPEN (engine 11-26 16:4xZ, measured: engine_autoland.py reads only OPEN_STATUS rows, so a READY posted on a
    row AUTO-CLOSE had already closed on the branch's first sha - TODAY-READING's second commit 88f3aa28 - is never
    landed): a READY on a done or void row reopens it in the same update, and says so"""
    if str(status or '') in ('done', 'void'):
        return {'note': '%s (READY-REOPEN: the row was %s - a READY on a closed row is never landed)' % (note, status),
                'status': 'todo'}
    return {'note': note}


def hub_post(row, note):
    sys.path.insert(0, os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter'))
    import cc
    h = cc.Hub(_WHO[0])
    try:
        r = h.call('/api/v2/tasks/%s' % row) or {}
        status = str((r.get('task') or r).get('status') or '')
    except Exception:                                  # noqa: BLE001 - an unread status posts the note as before
        status = ''
    h.call('/api/v2/tasks/%s/update' % row, ready_body(status, note))


def selftest():
    # DONE-GATE (ENGINE-RSI P2): no evidence, no READY; a screenshot, a URL or a measured line passes
    assert not seen_ok('')[0] and not seen_ok('tests pass')[0] and not seen_ok('none-visible: x')[0]
    assert seen_ok('https://bull4life.com/live.html fetched, the panel reads 15/15 seats', fetch=lambda u: True)[0]
    assert not seen_ok('https://bull4life.com/missing.html', fetch=lambda u: False)[0]         # GATES-V2: not fetched
    assert seen_ok('"C:/x/my shots/s23 175.png"', exists=lambda p: p == 'C:/x/my shots/s23 175.png')[0]   # a space
    assert not seen_ok('C:/x/n.txt', exists=lambda p: True)[0]                                 # a text file is no screenshot
    assert seen_ok('C:/x/s23_175.png', exists=lambda p: p == 'C:/x/s23_175.png')[0]
    assert not seen_ok('C:/x/missing.png', exists=lambda p: False)[0]
    assert seen_ok('door answers 5 of 13 since 18:30Z (llm_door.log)')[0]
    assert seen_ok('none-visible: an internal parser, no page, screen or route changes')[0]
    # COUNT-ONLY (engine 12-08, the admin ~9:29 AM local: "you count rows instead of gain"): work counted is no result
    assert not seen_ok('the phones finished 62 rows, about 1,500 an hour')[0]
    assert not seen_ok('10 large strategy studies are filed and 18 designs went into the vault')[0]
    assert 'COUNT-ONLY' in seen_ok('the phones finished 62 rows, about 1,500 an hour')[1]
    assert seen_ok('stage-2 judged 40 arms: 3 beat BASE on 4/4 coins, median +0.8% a week')[0]
    assert seen_ok('last_words.py --selftest 20/20, 3 rows closed with proof')[0]
    assert seen_ok('35 passed in 1.07s; goal.json admin_asks reads 10 open of 14')[0]
    assert seen_ok('card duty 23 -> 41 over 6 h, 120 cards judged')[0]
    # UI-LIVE (forge 12-09, [KIT] DONE-GATE): a page or feed change is read installed or live, never on the preview
    assert ui_paths('tools/ready_post.py\nweb/live.html\napps/ui/src/x.svelte') == ['web/live.html', 'apps/ui/src/x.svelte']
    assert not ui_seen_ok('http://127.0.0.1:5173 read 29 agents')[0]                  # site's R-18 preview READY, 12-08
    assert 'PREVIEW' in ui_seen_ok('http://127.0.0.1:5173 read 29 agents')[1]
    assert not ui_seen_ok('C:/x/shot.png, the draw shows 29 agents')[0]               # a screenshot alone
    assert not ui_seen_ok('none-visible: an internal parser')[0]                      # a change a person sees
    assert ui_seen_ok('installed app versionName 1.4.2 reads 29 agents of 29')[0]      # the installed read
    assert ui_seen_ok('https://bull4life.com/live.html fetched, 15/15 seats')[0]      # the live page
    assert seen_ok('C:/x/shot.png', exists=lambda p: True)[0]
    assert not seen_ok('C:/x/shot.png', exists=lambda p: True, ui=True)[0]            # the same line, a ui change
    assert main(['t_x', '--dry']) == 2                   # main refuses before any step without --seen
    ok, n = 0, 0

    def t(cond, what):
        nonlocal ok, n
        n += 1
        ok += 1 if cond else 0
        print(('ok   ' if cond else 'FAIL ') + what)
    sha = 'a' * 40

    def fake(answers):
        def sh_(argv, cwd, timeout=180):
            key = ' '.join(argv[:3])
            for k, v in answers.items():
                if key.startswith(k):
                    return v
            return 0, ''
        return sh_
    base = {'git status --porcelain': (0, '?? scratch.txt\n'), 'git rev-parse --abbrev-ref': (0, 'engine/x\n'),
            'git rev-parse HEAD': (0, sha + '\n'), 'git ls-remote origin': (0, sha + '\trefs/heads/engine/x\n')}
    posted = []
    rc, why = run('t_x', '.', sh_=fake(dict(base, **{'python': (0, 'SELFTEST: 6 of 6')})),
                  plan_=lambda wt: [('tools/x.py --selftest', ['python', 'tools/x.py', '--selftest'])],
                  post=lambda row, line: posted.append((row, line)), log=lambda m: None)
    t(rc == 0 and [(r, l.split('\n')[0]) for r, l in posted] == [('t_x', 'READY engine/x ' + sha)]
      and posted[0][1].split('\n')[1].startswith('PROOF '), 'all green: the READY is posted with git\'s branch and sha, then its PROOF line')
    posted.clear()
    EXTRA['t_x'] = ['PROBLEM t_p', 'METER fail:tools/x.py before=3 want=<=1']
    rc, why = run('t_x', '.', sh_=fake(dict(base, **{'python': (0, 'SELFTEST: 6 of 6')})),
                  plan_=lambda wt: [('tools/x.py --selftest', ['python', 'tools/x.py', '--selftest'])],
                  post=lambda row, line: posted.append(line), log=lambda m: None)
    EXTRA.pop('t_x', None)
    t(rc == 0 and len(posted) == 1 and posted[0].split('\n')[:3] == ['READY engine/x ' + sha, 'PROBLEM t_p', 'METER fail:tools/x.py before=3 want=<=1']
      and posted[0].split('\n')[3].startswith('PROOF ')
      and why.startswith('READY engine/x %s ' % sha) and extra_lines(['--line', 'PROBLEM t_a', '--line', 'METER x before=1 want=<=0'])
      == (['PROBLEM t_a', 'METER x before=1 want=<=0'], '') and extra_lines(['--line', 'rm -rf /'])[1],
      "READY-EXTRA-LINES: --line 'PROBLEM ...' and --line 'METER ...' go in the READY note after its line (the returned "
      "line stays 'READY <branch> <sha>'); any other --line is refused")
    posted.clear()
    rc, why = run('t_x', '.', sh_=fake(dict(base, **{'python': (0, 'ok   a\nFAIL b\nX SELFTEST: 1 of 2')})),
                  plan_=lambda wt: [('tools/x.py --selftest', ['python', 'tools/x.py', '--selftest'])],
                  post=lambda row, line: posted.append(line), log=lambda m: None,
                  master_=lambda argv: (0, 'X SELFTEST: 2 of 2'))          # master green: the FAIL is this branch's
    t(rc == 3 and not posted and 'FAIL b' in why, 'a selftest that prints a FAIL line (rc 0) is red: no READY (the 01:43Z FIX)')
    # READY-MASTER-RED (engine 11-26 01:2xZ, measured): 70 kill tests of router_build are red on master since d6af54f8 (11-24),
    # and the lander lands past a test red on master too (engine_autoland 'named'); ready_post refused the READY on them.
    _red = {'python': (1, 'FAILED tools/test_k.py::t - AssertionError')}
    _pl = lambda wt: [('pytest tools/test_k.py', ['python', '-m', 'pytest', 'tools/test_k.py'])]   # noqa: E731
    posted.clear()
    rc, why = run('t_x', '.', sh_=fake(dict(base, **_red)), plan_=_pl, post=lambda row, line: posted.append(line),
                  log=lambda m: None, master_=lambda argv: (1, 'FAILED tools/test_k.py::t - AssertionError'))
    t(rc == 0 and posted[-1].split('\n')[0] == 'READY engine/x ' + sha and any(p.startswith('MASTER-RED') and 'test_k' in p for p in posted),
      'READY-MASTER-RED: a step red on master too posts the READY and names the step on the row first')
    posted.clear()
    rc, why = run('t_x', '.', sh_=fake(dict(base, **_red)), plan_=_pl, post=lambda row, line: posted.append(line),
                  log=lambda m: None, master_=lambda argv: (0, '3 passed'))
    t(rc == 3 and not posted, 'READY-MASTER-RED: a step green on master is the branch\'s own red: no READY')
    rc, why = run('t_x', '.', sh_=fake(dict(base, **_red)), plan_=_pl, post=lambda row, line: posted.append(line),
                  log=lambda m: None, master_=lambda argv: None)
    t(rc == 3 and not posted, 'READY-MASTER-RED: a master run that cannot be made is no excuse: no READY')
    _logged = []
    MASTER_WHY[0] = 'git could not put the master worktree at abc: index.lock exists'
    rc, why = run('t_x', '.', sh_=fake(dict(base, **_red)), plan_=_pl, post=lambda row, line: posted.append(line),
                  log=_logged.append, master_=lambda argv: None)
    t(rc == 3 and not posted and any('no master reading' in m and 'index.lock' in m for m in _logged),
      'NO-MASTER-READING: a red step with no master reading says so on the log, with why (12-04: 7 h of silent reds)')
    import tempfile as _tf
    _mw = _tf.mkdtemp(prefix='rp_heal_')
    try:
        _gd = os.path.join(_mw, 'gitdir')
        os.makedirs(_gd)
        _lk = os.path.join(_gd, 'index.lock')
        open(_lk, 'w').close()
        _gsh = lambda argv, cwd, timeout=None: (0, _gd + '\n')     # noqa: E731 - git rev-parse --git-dir answers the plant
        _fresh = heal_master_wt(_mw, sh_=_gsh, now=os.path.getmtime(_lk) + 5)
        _old = heal_master_wt(_mw, sh_=_gsh, now=os.path.getmtime(_lk) + LOCK_STALE_S + 60)
        t(_fresh == '' and _old.startswith('removed a stale index.lock') and not os.path.exists(_lk)
          and heal_master_wt(_mw, sh_=_gsh) == '',
          'MASTER-WT-HEAL: a lock 5 s old stays (a live git), one past LOCK_STALE_S goes, and no lock is no note')
    finally:
        shutil.rmtree(_mw, ignore_errors=True)
    # READY-ALONE (engine 12-06 06:1xZ, row t_261206061713346dd2, measured: the TICK-SIDE READY t_261205213231095d8e was
    # refused twice for reds that were not the branch's - the branch's own engines/ test file shifted the 200-file chunk,
    # so two kill tests landed after different neighbours: test_kill_4586_74 passed ALONE on the branch, test_kill_5197_49
    # failed ALONE on master too). A step red here whose master chunk shares nothing is judged by its failing tests run
    # alone, one process per file, on the branch and on master.
    _chunk = lambda wt: [('pytest tools/test_k.py tools/test_m.py',                         # noqa: E731
                          ['python', '-m', 'pytest', 'tools/test_k.py', 'tools/test_m.py'])]

    def _alone_sh(chunk_out, alone_answer):
        """the chunk red; an argv carrying a node id (`::`) is an alone run; every other argv is fake(base)'s"""
        def sh_(argv, cwd, timeout=180):
            a = [str(x) for x in argv]
            if any('::' in x for x in a):
                return alone_answer(a)
            if a[:1] == ['python'] and 'pytest' in a:
                return 1, chunk_out
            return fake(base)(argv, cwd, timeout)
        return sh_

    def _alone_mr(alone_master):
        """master's own chunk (other neighbours) is GREEN - the TICK-SIDE reading; an alone argv goes to alone_master"""
        def mr(argv, to=None):
            a = [str(x) for x in argv]
            if any('::' in x for x in a):
                return alone_master(a)
            return 0, '2 passed'
        return mr
    # (1) master-red alone: the branch's chunk is red, master's chunk green, and the test is red alone on master too
    posted.clear()
    rc, why = run('t_x', '.', sh_=_alone_sh('FAILED tools/test_k.py::t_red - AssertionError',
                                            lambda a: (1, 'FAILED tools/test_k.py::t_red - AssertionError')),
                  plan_=_chunk, post=lambda row, line: posted.append(line), log=lambda m: None,
                  master_=_alone_mr(lambda a: (1, 'FAILED tools/test_k.py::t_red - AssertionError')))
    t(rc == 0 and posted[-1].split('\n')[0] == 'READY engine/x ' + sha
      and any(p.startswith('MASTER-RED') and 'test_k' in p for p in posted),
      'READY-ALONE: red alone on master too is master-red (not this branch): the READY is posted and the step is named')
    # (2) order-dependent: green alone on the branch, so the chunk's neighbours were the red
    posted.clear()
    rc, why = run('t_x', '.', sh_=_alone_sh('FAILED tools/test_m.py::t_order - AssertionError',
                                            lambda a: (0, '1 passed')),
                  plan_=_chunk, post=lambda row, line: posted.append(line), log=lambda m: None,
                  master_=_alone_mr(lambda a: (1, 'FAILED tools/test_m.py::t_order - AssertionError')))
    t(rc == 0 and posted[-1].split('\n')[0] == 'READY engine/x ' + sha
      and any(p.startswith('ORDER-DEPENDENT') and 'test_m' in p for p in posted)
      and not any(p.startswith('MASTER-RED') for p in posted),
      'READY-ALONE: green alone on this branch is order-dependent (not this branch): READY, named, never MASTER-RED')
    # (3) the branch's own red: red alone here and green alone on master
    posted.clear()
    rc, why = run('t_x', '.', sh_=_alone_sh('FAILED tools/test_k.py::t_mine - AssertionError',
                                            lambda a: (1, 'FAILED tools/test_k.py::t_mine - AssertionError')),
                  plan_=_chunk, post=lambda row, line: posted.append(line), log=lambda m: None,
                  master_=_alone_mr(lambda a: (0, '1 passed')))
    t(rc == 3 and not posted and 'test' in why,
      'READY-ALONE: red alone on this branch and green alone on master is the branch\'s own red: no READY, as today')
    # (4) master has no such file (the branch's NEW test): its red is its own, never excused by the alone reading
    posted.clear()
    rc, why = run('t_x', '.', sh_=_alone_sh('FAILED tools/test_k.py::t_new - AssertionError',
                                            lambda a: (1, 'FAILED tools/test_k.py::t_new - AssertionError')),
                  plan_=_chunk, post=lambda row, line: posted.append(line), log=lambda m: None,
                  master_=_alone_mr(lambda a: None))
    t(rc == 3 and not posted,
      'READY-ALONE: master cannot run the test (a file it lacks) is no excuse: the branch\'s own red stays red')
    # (5) a step that names no test id (a crash, a timeout) clears nothing, and a selftest is no alone reading
    t(alone_classify(['python', 'tools/x.py', '--selftest'], 'FAILED tools/test_k.py::t', '.',
                     sh_=lambda a, c, timeout=None: (1, 'x'), mr=lambda a, to=None: (1, 'x')) == ('', [], [])
      and alone_runs(['python', '-m', 'pytest', 'tools/test_k.py'],
                     'FAILED tools/other.py::t\nFAILED tools/test_k.py::a::b')
      == [('tools/test_k.py', ['tools/test_k.py::a::b'])],
      'READY-ALONE: no test id in a non-pytest step and an id from outside the step clear nothing; only the step\'s own '
      'files, grouped with their node ids, are run alone')
    # (5b) CODEX-VERIFY 12-06 (finding on 7d16b513): a BARE collection error is a red of its own - the file runs alone and
    # is judged - and a file with both a bare error and failed ids runs as the file
    t(alone_runs(['python', '-m', 'pytest', 'tools/test_k.py'],
                 'ERROR tools/test_k.py - collection failed') == [('tools/test_k.py', ['tools/test_k.py'])]
      and alone_runs(['python', '-m', 'pytest', 'tools/test_k.py'],
                     'FAILED tools/test_k.py::a - X\nERROR tools/test_k.py - boom')
      == [('tools/test_k.py', ['tools/test_k.py'])]
      and alone_classify(['python', '-m', 'pytest', 'tools/test_k.py'], 'ERROR tools/test_k.py - collection failed',
                         '.', sh_=lambda a, c, timeout=None: (2, 'ERROR tools/test_k.py - ImportError'),
                         mr=lambda a, to=None: (0, '3 passed'))[0] == 'branch'
      and alone_classify(['python', '-m', 'pytest', 'tools/test_k.py'], 'ERROR tools/test_k.py - collection failed',
                         '.', sh_=lambda a, c, timeout=None: (2, 'ERROR tools/test_k.py - ImportError'),
                         mr=lambda a, to=None: (2, 'ERROR tools/test_k.py - ImportError'))[0] == 'master',
      'READY-ALONE: a bare collection ERROR is judged as the file alone - red here and collectable on master is this '
      'branch\'s, uncollectable on master too is master-red')
    # (5c) CODEX-VERIFY 12-06 (finding on 7d16b513): master excuses a red BY ID, never by its file - a file master cannot
# collect hides no NAMED test this branch broke. Every expectation below was measured on the branch (4 of 4).
    _argv1 = ['python', '-m', 'pytest', 'tools/test_k.py']
    t(master_shares_red(_argv1, 'ERROR tools/test_k.py - boom',
                        (1, 'ERROR tools/test_k.py - boom' + chr(10) + 'FAILED tools/test_k.py::t_a - AssertionError')) is True
      and master_shares_red(_argv1, 'FAILED tools/test_k.py::t_a - AssertionError',
                            (1, 'FAILED tools/test_k.py::t_a - AssertionError')) is True
      and master_shares_red(_argv1, 'ERROR tools/test_k.py - boom', (1, 'ERROR tools/test_k.py - boom')) is True
      and master_shares_red(_argv1, 'FAILED tools/test_k.py::t_b - AssertionError',
                            (1, 'ERROR tools/test_k.py - boom')) is False
      and master_shares_red(_argv1, 'FAILED tools/test_k.py::t_b - AssertionError',
                            (1, 'ERROR tools/test_k.py - boom' + chr(10) + 'FAILED tools/test_k.py::t_a - AssertionError')) is False,
      'READY-ALONE: master excuses a red test by test only - a file it cannot collect excuses no NAMED test in it, while'
      ' the same bare file or the same test on both sides is master-red')

    # (5) PHONE-REVIEW 12:21Z (engine): a step with BOTH a master-red file and the branch's own red keeps the step red (the
    # branch's red is real), and the master-red file is still named in the log - never silently dropped
    posted.clear()
    _mixed_log = []

    def _mixed_sh(a):
        return (1, 'FAILED %s - AssertionError' % a[-1])
    rc, why = run('t_x', '.',
                  sh_=_alone_sh('FAILED tools/test_k.py::t_fine - AssertionError\n'
                                'FAILED tools/test_m.py::t_mine - AssertionError', _mixed_sh),
                  plan_=_chunk, post=lambda row, line: posted.append(line), log=_mixed_log.append,
                  master_=_alone_mr(lambda a: (1, 'FAILED %s - AssertionError' % a[-1])
                                    if 'test_k.py::' in ' '.join(a) else (0, '1 passed')))
    t(rc == 3 and not posted and any('master-red tools/test_k.py' in str(m) for m in _mixed_log),
      'READY-ALONE: a chunk with a master-red file AND the branch\'s own red stays red, and names the master-red file')
    # (6) CODEX-VERIFY 12-06 (finding on 43097322): the cap never excuses a red it did not examine
    _many = '\n'.join('FAILED tools/test_f%d.py::t_bad - AssertionError' % i for i in range(ALONE_MAX_FILES + 2))
    posted.clear()
    rc, why = run('t_x', '.', sh_=_alone_sh(_many, lambda a: (0, '1 passed')),
                  plan_=lambda wt: [('pytest many', ['python', '-m', 'pytest', '-q', '-p', 'no:cacheprovider']
                                     + ['tools/test_f%d.py' % i for i in range(ALONE_MAX_FILES + 2)])],
                  post=lambda row, line: posted.append(line), log=lambda m: None,
                  master_=_alone_mr(lambda a: (1, 'FAILED x - AssertionError')))
    t(rc == 3 and not posted,
      'READY-ALONE: more red files than the alone cap is no excuse: the unexamined red keeps the step red (no READY)')
    rc, why = run('t_x', '.', sh_=fake(dict(base, **{'git status --porcelain': (0, ' M tools/x.py\n')})),
                  plan_=lambda wt: [], post=lambda row, line: posted.append(line), log=lambda m: None)
    t(rc == 2 and 'tools/x.py' in why and not posted, 'a tracked change not committed: refused (the sha would not be the tested code)')
    pushes = []

    def sh_push(argv, cwd, timeout=180):
        if argv[:2] == ['git', 'push']:
            pushes.append(argv)
            return 0, ''
        if argv[:2] == ['git', 'ls-remote']:
            return 0, (sha + '\trefs/heads/engine/x\n') if pushes else ''
        return fake(base)(argv, cwd, timeout)
    rc, why = run('t_x', '.', sh_=sh_push, plan_=lambda wt: [], post=lambda row, line: posted.append(line), log=lambda m: None)
    t(rc == 0 and pushes, 'a branch origin does not hold is pushed, then checked again before the READY')
    rc, why = run('t_x', '.', sh_=fake(dict(base, **{'git ls-remote origin': (0, 'b' * 40 + '\trefs/heads/engine/x\n'),
                                                    'git push -q': (1, 'rejected')})),
                  plan_=lambda wt: [], post=lambda row, line: posted.append(line), log=lambda m: None)
    t(rc == 2 and 'origin does not hold' in why, 'origin holds another sha and the push fails: refused')
    t(dirty('?? a\n M b\nA  c\n') == ['b', 'c'], 'untracked files are not the branch\'s business; tracked ones are')
    ot = own_tests('tools/live_page/LIVE.html\ntools/test_live_page_names.py\ntools/x.py\ntools/test_x.py\n',
                   [('pytest tools/test_x.py', ['py', '-m', 'pytest', 'tools/test_x.py'])], 'py')
    t([n for n, _ in ot] == ["pytest tools/test_live_page_names.py (the branch's own test)"],
      'a branch\'s own touched test runs even when it touches no tool; one the plan already runs is not run twice')
    t(len(own_tests('tools/test_a.py tools/test_a.py tools/b.py', [], 'py')) == 1, 'a test file named twice runs once')
    t([n for n, _ in own_tests('engines/test_alt_x.py\nengines/eng.py\nengines/sub/readme.md\n', [], 'py')]
      == ["pytest engines/test_alt_x.py (the branch's own test)"],
      'LAND-ENGINES-PLAN: a branch\'s own touched engines/test_*.py runs like a tools/ one; the engine file itself is no test')
    import tempfile as _tf
    _w = _tf.mkdtemp(prefix='rp_wt_')
    os.makedirs(os.path.join(_w, 'tools'))
    open(os.path.join(_w, 'tools', 'test_kept.py'), 'w').write('')
    t([n for n, _ in own_tests('tools/test_kept.py tools/test_gone.py', [], 'py', wt=_w)]
      == ["pytest tools/test_kept.py (the branch's own test)"],
      'DELETED-TESTS: a test the branch deleted is not a step; one it keeps still runs')
    bases = []
    run('t_x', '.', sh_=fake(dict(base, **{'git rev-parse origin/master': (0, 'c' * 40 + '\n')})),
        plan_=lambda wt, b: bases.append(b) or [], post=lambda r, l: None, log=lambda m: None)
    t(bases == ['c' * 40], 'READY-POST-PIN: the plan diffs against the master sha fetched at the start, not a moving ref')
    ran = []
    rc, why = run('t_typo', '.', sh_=lambda a, c, timeout=180: ran.append(a) or (0, ''), plan_=lambda wt: [],
                  post=lambda r, l: None, log=lambda m: None, row_ok=lambda r: False)
    t(rc == 2 and 'no row t_typo' in why and not ran, 'a row the board does not hold is refused before any git call or step')
    calls = []

    def sh_behind(argv, cwd, timeout=180):
        calls.append(' '.join(argv[:3]))
        if argv[:2] == ['git', 'merge-base']:
            return 1, ''
        if argv[:3] == ['git', 'merge', '-q']:
            return 1, 'CONFLICT (content): Merge conflict in tools/x.py'
        return fake(base)(argv, cwd, timeout)
    rc, why = run('t_x', '.', sh_=sh_behind, plan_=lambda wt: [], post=lambda r, l: None, log=lambda m: None)
    t(rc == 2 and 'does not merge cleanly' in why and 'git merge --abort' in calls,
      'a branch behind master is merged first; a conflict is aborted and refused')
    calls = []

    class _H:
        def call(self, path, payload=None, **kw):
            calls.append((path, payload))
            return {'ok': True, 'task': {'id': 't_new1', 'status': 'todo'}} if path == '/api/v2/tasks' else {'ok': True}   # the board's real shape
    t(new_row('[D1] X: y', 'the why', 1, hub=_H()) == 't_new1' and [c[0] for c in calls if not c[0].startswith('/api/v2/tasks?')] == [
        '/api/v2/tasks', '/api/v2/tasks/t_new1/claim', '/api/v2/tasks/t_new1/update'],
      'READY-POST-NEW: the row is created, claimed and noted, and its id comes from the board')
    t(next(p for c, p in calls if c == '/api/v2/tasks').get('goal_id') == 'g_engine',
      'ROWS-GOAL: a row filed by --new names engine\'s goal, so the roadmap places it by goal_id')
    t(new_row('', hub=_H()) is None, 'READY-POST-NEW: no title, no row')

    class _Slow:                                        # NEW-ROW-ONCE: the hub makes the row, its answer is lost
        def __init__(self):
            self.rows, self.posts = [], []

        def call(self, path, payload=None, tries=3, timeout=15):
            if path == '/api/v2/tasks':
                self.posts.append(tries)
                self.rows.append({'id': 't_made', 'title': payload['title'], 'status': 'todo'})
                raise OSError('timed out')
            if path.startswith('/api/v2/tasks?status=todo'):
                return {'tasks': list(self.rows)}
            return {'tasks': []} if path.startswith('/api/v2/tasks?') else {'ok': True}
    _s = _Slow()
    t(new_row('[D1] X: a row', hub=_s) == 't_made' and _s.posts == [1] and len(_s.rows) == 1,
      'NEW-ROW-ONCE: the create is one try; when its answer is lost the row it made is found by title, never made twice')
    calls = []

    class _Open(_H):
        def call(self, path, payload=None):
            calls.append((path, payload))
            if path.startswith('/api/v2/tasks?status=todo'):
                return {'tasks': [{'id': 't_old', 'title': '[D1] X: y'}, {'id': 't_other', 'title': '[D1] X: z'}]}
            if path.startswith('/api/v2/tasks?'):
                return {'tasks': []}
            return _H.call(self, path, payload)
    t(new_row('[D1] X: y', 'the why', 1, hub=_Open()) == 't_old' and not any(c[0] == '/api/v2/tasks' for c in calls)
      and ('/api/v2/tasks/t_old/claim', {'lease_s': 3600}) in calls,
      'NEW-REUSE: a second --new after a red check takes the open row of the same title again, no second row')
    posted = []
    rc, why = run('t_x', '.', sh_=fake(base), plan_=lambda wt: [], post=lambda r, l: posted.append(l), log=lambda m: None,
                  build_=lambda wt, sha, b: 'BUILD lander: update docs/build/lander.md (an entry at the end) in the same branch')
    t(rc == 2 and 'docs/build/lander.md' in why and 'FIX' in why and not posted,
      "READY-BUILD-CHECK: a diff the lander's BUILD rule would FIX is refused before the post (11-23 LAND-EVENTS)")
    rc2, _ = run('t_x', '.', sh_=fake(base), plan_=lambda wt: [], post=lambda r, l: posted.append(l), log=lambda m: None,
                 build_=lambda wt, sha, b: '')
    t(rc2 == 0 and posted, 'READY-BUILD-CHECK: a clean diff posts as before')
    started = []
    sv = start_verify('t_x', sha, '/wt', popen=lambda argv, **kw: started.append((argv, kw)))
    t(sv and started and started[0][0][-5:] == [sha, '--row', 't_x', '--repo', '/wt'] and 'codex_verify.py' in started[0][0][4]
      and started[0][1]['stdout'] == subprocess.DEVNULL, 'CODEX-VERIFY: a posted READY starts the verifier detached, output dropped')
    started.clear()
    t(not start_verify('t_x', sha, '/wt', popen=lambda a, **k: started.append(a), env={'B4L_CODEX_VERIFY': '0'}) and not started
      and not start_verify('-', sha, '/wt', popen=lambda a, **k: started.append(a)), 'B4L_CODEX_VERIFY=0 and a row-less READY start nothing')

    def boom(argv, **kw):
        raise OSError('no process')
    t(start_verify('t_x', sha, '/wt', popen=boom) is False, 'a verifier that cannot start never fails the READY')
    t(ready_body('done', 'READY b s').get('status') == 'todo' and ready_body('void', 'R').get('status') == 'todo'
      and 'READY-REOPEN' in ready_body('done', 'R')['note'] and ready_body('claimed', 'R') == {'note': 'R'}
      and ready_body('', 'R') == {'note': 'R'},
      'READY-REOPEN: a READY on a done or void row reopens it (the lander reads open rows only); an open row is left as is')
    # READY-DEPENDENTS plants:
    # 1. A branch that changes a tool whose dependent test fails is refused, and the test is named.
    # 2. A dependent test that is red on master too is named as baseline red and does not block.
    # 3. No changed tool means no extra tests.
    import json as _json
    _cat_dir = _tf.mkdtemp(prefix='rp_cat_')
    _cat_file = os.path.join(_cat_dir, 'catalog.json')
    _cat_data = {'code': {
        'tool_a': {'imported_by': ['test_dep_a']},
        'tool_b': {'imported_by': ['test_master_red']},
    }}
    with open(_cat_file, 'w', encoding='utf-8') as fh:
        _json.dump(_cat_data, fh)
    
    # Plant 1: tool_a changed, test_dep_a fails -> refused, test and tool named
    _pl_dep = lambda wt, b: [('pytest tools/test_dep_a.py (depends on tools/tool_a.py)', ['py', 'tools/test_dep_a.py'])]
    _fail_dep = {'py tools/test_dep_a.py': (1, 'FAILED tools/test_dep_a.py - AssertionError')}
    posted.clear()
    rc, why = run('t_x', '.', sh_=fake(dict(base, **_fail_dep)), plan_=_pl_dep, post=lambda r, l: posted.append(l),
                  log=lambda m: None, master_=lambda argv, to=120: (0, '1 passed'))
    t(rc == 3 and not posted and 'test_dep_a' in why and 'tools/tool_a.py' in why,
      'READY-DEPENDENTS: a branch that changes a tool whose dependent test fails is refused, and the test and tool are named')

    # Plant 2: dependent test red on master too -> named as baseline red, does not block
    _pl_mred = lambda wt, b: [('pytest tools/test_master_red.py (depends on tools/tool_b.py)', ['py', 'tools/test_master_red.py'])]
    _fail_mred = {'py tools/test_master_red.py': (1, 'FAILED tools/test_master_red.py - AssertionError')}
    posted.clear()
    rc, why = run('t_x', '.', sh_=fake(dict(base, **_fail_mred)), plan_=_pl_mred, post=lambda r, l: posted.append(l),
                  log=lambda m: None, master_=lambda argv, to=120: (1, 'FAILED tools/test_master_red.py - AssertionError'))
    t(rc == 0 and posted[-1].split('\n')[0] == 'READY engine/x ' + sha and any(p.startswith('MASTER-RED') and 'test_master_red' in p for p in posted),
      'READY-DEPENDENTS: a dependent test that is red on master too is named as baseline red and does not block')

    # Plant 3: no changed tool means no extra tests
    t(dependent_tests([], wt='.', cat_path=_cat_file) == [] and dependent_tests(None, wt='.', cat_path=_cat_file) == [],
      'READY-DEPENDENTS: no changed tool means no extra tests')

    # Also test dependent_tests function logic directly:
    _wt_tmp = _tf.mkdtemp(prefix='rp_dep_wt_')
    os.makedirs(os.path.join(_wt_tmp, 'tools'))
    open(os.path.join(_wt_tmp, 'tools', 'test_dep_a.py'), 'w').write('')
    _d_steps = dependent_tests(['tools/tool_a.py'], wt=_wt_tmp, cat_path=_cat_file, py='py')
    t(len(_d_steps) == 1 and _d_steps[0][0] == 'pytest tools/test_dep_a.py (depends on tools/tool_a.py)',
      'READY-DEPENDENTS: dependent_tests finds hop-1 test and formats step name')
    # CV-READY-POST (CODEX-VERIFY of 5e5fa1a7): no count cap; the tool's own kill tests run last, in chunks, never dropped
    _big_cat_file = os.path.join(_cat_dir, 'big_cat.json')
    _big_data = {'code': {'tool_big': {'imported_by': ['test_%d' % i for i in range(50)]
                                       + ['test_kill_tool_big_%d_g2' % i for i in range(5)]}}}
    with open(_big_cat_file, 'w', encoding='utf-8') as fh:
        _json.dump(_big_data, fh)
    for i in range(50):
        open(os.path.join(_wt_tmp, 'tools', 'test_%d.py' % i), 'w').write('')
    for i in range(5):
        open(os.path.join(_wt_tmp, 'tools', 'test_kill_tool_big_%d_g2.py' % i), 'w').write('')
    _all = dependent_tests(['tools/tool_big.py'], wt=_wt_tmp, cat_path=_big_cat_file, py='py')
    _kill_files = ['tools/test_kill_tool_big_%d_g2.py' % i for i in range(5)]
    t(len(_all) == 51 and not any('test_kill_' in a[-1] for _, a in _all[:50])
      and _all[50][1][-5:] == _kill_files and 'its own kill tests 1-5 of 5' in _all[50][0],
      'READY-DEPENDENTS: every dependent runs, no count cap (50 of 50), then the tool\'s own 5 kill tests in one chunk')
    _cat_dotpy = os.path.join(_cat_dir, 'cat_dotpy.json')
    with open(_cat_dotpy, 'w', encoding='utf-8') as fh:
        _json.dump({'code': {'tool_a': {'imported_by': ['test_dep_a.py']}}}, fh)
    _d_dotpy = dependent_tests(['tools/tool_a.py'], wt=_wt_tmp, cat_path=_cat_dotpy, py='py')
    t(len(_d_dotpy) == 1 and _d_dotpy[0][0] == 'pytest tools/test_dep_a.py (depends on tools/tool_a.py)'
      and _d_dotpy[0][1][-1] == 'tools/test_dep_a.py',
      'READY-DEPENDENTS: importer with .py suffix constructs clean path')
    t(own_kill('tools/test_kill_x_12_g2.py', 'x') and not own_kill('tools/test_kill_x_y_12_g2.py', 'x', {'x', 'x_y'})
      and not own_kill('tools/test_x.py', 'x'), 'CV-READY-POST: a kill test of a longer tool name is not the short tool\'s own')
    # READY-GITLEAKS: absent gitleaks -> skipped; non-list JSON -> skipped; clean diff -> 0 findings; planted secret -> redacted warning, exit 0
    t(keyscan_line(_wt_tmp, which=lambda _: None) == 'KEYSCAN: skipped (gitleaks not installed here)',
      'READY-GITLEAKS: machine without gitleaks reports skipped')
    _bad_json_r = type('R', (), {'returncode': 0, 'stdout': '{"error":"failed"}'})()
    t(keyscan_line(_wt_tmp, which=lambda _: 'gitleaks', sub=lambda *a, **kw: _bad_json_r)
      == 'KEYSCAN: skipped (gitleaks unexpected json: dict)',
      'READY-GITLEAKS: valid non-list JSON warns skipped without raising')
    _bad_elem_r = type('R', (), {'returncode': 0, 'stdout': '[null]'})()
    t(keyscan_line(_wt_tmp, which=lambda _: 'gitleaks', sub=lambda *a, **kw: _bad_elem_r)
      == 'KEYSCAN: skipped (gitleaks unexpected json: list)',
      'READY-GITLEAKS: malformed list entry ([null]) warns skipped instead of reporting finding')
    if shutil.which('gitleaks'):
        import tempfile as _tf
        _ks_repo = _tf.mkdtemp(prefix='rp_ks_')
        try:
            for _cmd in (['git', 'init'], ['git', 'config', 'user.email', 'a@b.c'], ['git', 'config', 'user.name', 'a']):
                subprocess.run(_cmd, cwd=_ks_repo, check=True, capture_output=True)
            with open(os.path.join(_ks_repo, 'clean.txt'), 'w', encoding='utf-8') as _fh:
                _fh.write('hello\n')
            subprocess.run(['git', 'add', '.'], cwd=_ks_repo, check=True, capture_output=True)
            subprocess.run(['git', 'commit', '-m', 'init'], cwd=_ks_repo, check=True, capture_output=True)
            subprocess.run(['git', 'branch', '-M', 'master'], cwd=_ks_repo, check=True, capture_output=True)
            subprocess.run(['git', 'checkout', '-b', 'feat'], cwd=_ks_repo, check=True, capture_output=True)
            with open(os.path.join(_ks_repo, 'ok.txt'), 'w', encoding='utf-8') as _fh:
                _fh.write('clean change\n')
            subprocess.run(['git', 'add', '.'], cwd=_ks_repo, check=True, capture_output=True)
            subprocess.run(['git', 'commit', '-m', 'clean'], cwd=_ks_repo, check=True, capture_output=True)
            t(keyscan_line(_ks_repo, base='master') == 'KEYSCAN: 0 findings',
              'READY-GITLEAKS: clean diff reports 0 findings')
            _fake = 'ghp_' + 'a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8'
            with open(os.path.join(_ks_repo, 'secret.txt'), 'w', encoding='utf-8') as _fh:
                _fh.write('token = "%s"\n' % _fake)
            subprocess.run(['git', 'add', '.'], cwd=_ks_repo, check=True, capture_output=True)
            subprocess.run(['git', 'commit', '-m', 'secret'], cwd=_ks_repo, check=True, capture_output=True)
            _ks_hit = keyscan_line(_ks_repo, base='master')
            _ks_posts = []
            _ks_sh = lambda a, c, timeout=180: (0, 'b\n') if 'abbrev-ref' in a else ((0, 'a' * 40 + '\trefs/heads/b\n') if 'ls-remote' in a else ((0, 'a' * 40) if 'HEAD' in a else (0, '')))
            _ks_rc, _ = run('t_ks', _w, sh_=_ks_sh, plan_=lambda *a, **kw: [],
                            post=lambda r, m: _ks_posts.append(m), log=lambda *_: None,
                            build_=lambda *a: None, keyscan=lambda _: _ks_hit)
            t(_ks_hit.startswith('KEYSCAN: 1 findings (redacted) - see secret.txt:1') and _fake not in _ks_hit
              and _ks_rc == 0 and any(_ks_hit in p for p in _ks_posts),
              'READY-GITLEAKS: planted secret warns redacted without blocking')
        finally:
            shutil.rmtree(_ks_repo, ignore_errors=True)
    # SPARSE-WIDEN (row t_261206171731b28c60): a step reading a dir off a sparse cone is a false red, so the cone is
    # turned off before the first step - and a full worktree is left alone. RED FIRST: on master no disable call is made
    # at all, so the order check below fails there.
    def _sw_sh(answers, calls):
        def sh_(argv, cwd, timeout=180):
            key = ' '.join(argv[:3])
            calls.append(key)
            for k, v in answers.items():
                if key.startswith(k):
                    return v
            return 0, ''
        return sh_

    _sw_calls, _sw_logs = [], []
    _sw_rc, _ = run('t_sw', '.', sh_=_sw_sh(dict(base, **{'git sparse-checkout list': (0, 'tools\n'),
                                                          'git sparse-checkout disable': (0, ''),
                                                          'python steps/read_studies.py': (1, "No module named 'studies'")}),
                                           _sw_calls),
                    plan_=lambda wt: [('python steps/read_studies.py', ['python', 'steps/read_studies.py'])],
                    post=lambda r, m: None, log=_sw_logs.append, master_=lambda argv, **kw: (0, 'ok'))
    t('git sparse-checkout disable' in _sw_calls
      and _sw_calls.index('git sparse-checkout disable') < _sw_calls.index('python steps/read_studies.py')
      and any('SPARSE-WIDEN' in m and 'tools' in m for m in _sw_logs),
      'SPARSE-WIDEN: a sparse worktree is widened BEFORE the first step, and the line names the cone')

    _sw_calls2, _sw_logs2 = [], []
    run('t_sw2', '.', sh_=_sw_sh(dict(base, **{'git sparse-checkout list': (1, 'fatal: this worktree is not sparse'),
                                               'python steps/x.py': (0, 'ok')}), _sw_calls2),
        plan_=lambda wt: [('python steps/x.py', ['python', 'steps/x.py'])],
        post=lambda r, m: None, log=_sw_logs2.append, master_=lambda argv, **kw: (0, 'ok'))
    t(not any('sparse-checkout disable' in c for c in _sw_calls2) and not any('SPARSE-WIDEN' in m for m in _sw_logs2),
      'SPARSE-WIDEN: a full worktree is left alone and says nothing')

    import shutil as _sh
    for _d in (_w, _cat_dir, _wt_tmp):                   # Rule 1: the plants' scratch goes with them
        _sh.rmtree(_d, ignore_errors=True)

    print('READY POST SELFTEST: %d of %d' % (ok, n))
    return 0 if ok == n else 1


SEEN = {}
EXTRA = {}                                               # READY-EXTRA-LINES: row -> the PROBLEM / METER lines


def extra_lines(argv):
    """the --line values -> (lines, refusal or ''): only the FREE-FIX contract's own lines (PROBLEM t_..., METER ...)"""
    lines = [argv[i + 1] for i, a in enumerate(argv) if a == '--line' and i + 1 < len(argv)]
    line_rx = r'^(PROBLEM t_[0-9a-z]+|METER:?\s+(?:fail:[\w:./+@~%()=#,;!$&\'`\[\]^-]+(?: +[\w:./+@~%()=#,;!$&\'`\[\]^-]+)*|\S+)\s+before=\S+\s+want=\S+)\s*$'
    bad = [x for x in lines if not re.match(line_rx, x)]
    return lines, ('only PROBLEM t_<row> and METER <meter> before=<x> want=<y> lines may follow a READY: %r' % bad[:2]
                   if bad else '')


def caller(argv):
    """READY-CALLER (engine 11-30; capella's DECIDED on t_261130235010a466b5: ready_post read and posted as the hub client of 'engine', so a
    seat whose token proves only itself posted its READY by hand): who posts - `--as <agent>`, else the seat's own CC_AGENT (the
    MCP server's env), else B4L_SEAT, else engine (vault.caller_of's order; 'auto' names nobody)"""
    if '--as' in argv:
        i = argv.index('--as')
        if i + 1 < len(argv) and str(argv[i + 1]).strip() and not str(argv[i + 1]).startswith('--'):
            return str(argv[i + 1]).strip()
    for k in ('CC_AGENT', 'B4L_SEAT'):
        v = str(os.environ.get(k) or '').strip()
        if v and v.lower() != 'auto':
            return v
    return 'engine'


_WHO = ['engine']                                    # READY-CALLER: set once per run by main


def main(argv):
    if '--help' in argv or '-h' in argv:
        print(__doc__)
        return 0
    if '--selftest' in argv:
        return selftest()
    if '--no-evidence' in argv:                          # EVID-ADMIT-1: the emergency escape, said in the doc above
        NO_EVIDENCE[0] = True
        argv = [a for a in argv if a != '--no-evidence']
    if not argv:
        print(__doc__)
        return 2
    _WHO[0] = caller(argv)
    wt = argv[argv.index('--wt') + 1] if '--wt' in argv else os.getcwd()
    row = argv[0]
    # GATES-V2 (mira's review): --new created the row before a missing --seen was refused, even with --dry
    _pre = argv[argv.index('--seen') + 1] if '--seen' in argv and len(argv) > argv.index('--seen') + 1 else ''
    if not seen_ok(_pre)[0]:
        print('refused: ' + seen_ok(_pre)[1])
        return 2
    if '--new' in argv:
        # READY-POST-NEW (engine 11-22 05:2xZ): twice a row id was copied by hand from one call into the next and mistyped
        # (t_26112203520c5c8f0f, t_2611220518003ee8a0). --new "<title>" [--note "<text>"] [--difficulty N] creates the
        # row, claims it and notes it, and the READY goes on the id the board returned.
        a = lambda k, d=None: argv[argv.index(k) + 1] if k in argv and len(argv) > argv.index(k) + 1 else d  # noqa: E731
        row = new_row(a('--new'), a('--note'), int(a('--difficulty', '1')))
        if not row:
            print('refused: the board did not create the row')
            return 2
        print('row %s' % row, flush=True)
    seen = argv[argv.index('--seen') + 1] if '--seen' in argv and len(argv) > argv.index('--seen') + 1 else ''
    sok, swhy = seen_ok(seen)
    if not sok:                                          # DONE-GATE: before any step runs
        print('refused: ' + swhy)
        return 2
    SEEN[row] = seen
    hl = handoff_line(seen)
    if hl:
        print(hl, flush=True)
    _lines, _bad = extra_lines(argv)
    if _bad:
        print('refused: ' + _bad)
        return 2
    EXTRA[row] = _lines
    rc, why = run(row, os.path.abspath(wt), dry='--dry' in argv)
    print(why, flush=True)
    if why == REEXEC_DONE:                               # READY-REEXEC: the re-run posted, verified and waited itself
        return rc
    if rc == 0 and '--dry' not in argv and why.startswith('READY '):
        if start_verify(row, why.split()[2], os.path.abspath(wt)):
            print('CODEX-VERIFY started in the background (a note on %s follows)' % row, flush=True)
    if rc != 0 or '--await' not in argv or '--dry' in argv:
        return rc
    # READY-POST-AWAIT (engine 11-22 04:4xZ): '... ready_post | tail && await_land' ran the wait twice after a REFUSED
    # READY (a pipe's status is tail's). The wait now follows only a posted READY, in the same process: exit 0 LANDED,
    # 3 the lander's FIX (printed), 4 still waiting when the minutes run out.
    sys.path.insert(0, HERE)
    import await_land as AL
    sha = why.split()[2] if why.startswith('READY ') else ''
    return AL.main([row, sha, '--minutes', argv[argv.index('--await') + 1] if len(argv) > argv.index('--await') + 1 else '9'])


if __name__ == '__main__':
    if not {'--dry', '--selftest'} & set(sys.argv[1:]):
        FLEET[0] = _fleet_lane                           # TESTS-TO-RUNNERS: a live READY only - never main() called by a
    sys.exit(main(sys.argv[1:]))                         # test, whose process would keep the lane on for later tests
