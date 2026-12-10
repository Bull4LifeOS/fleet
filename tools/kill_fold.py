"""kill_fold.py - KILL-FOLD (engine GOAL-W6, site 11-12): fold one tool's tools/test_kill_<stem>_*.py into ONE test file,
tools/test_kill_<stem>_fold.py, so a lane starts one pytest for the tool, not one per kill file. On 11-12 the 12,907 kill
files took 24,102 of the suite's 25,631 runner seconds, a median 1.70 s a file, most of it the start.

Each kill file (an origin) goes in VERBATIM, one level in, as the body of its own function `_k_<origin id>()`: its helpers
and constants stay in its own scope (live_loop_feed's 334 files define 130 helper names differently), its comments stay,
nothing is renamed. The fold exports each origin's tests as <name>__k<origin id> (a class Test* as Test*__k<origin id>).
KILLS keeps every origin's file name, the form the kill counters read (line, group, try), and the tests it held.
Checked at the fold: each origin's body, parsed back out of the fold, is the same AST as the origin file (a line inside
a multi-line string is never re-indented, so no string changes).
An origin stays its own file when a function body cannot hold it the same way: `global`/`nonlocal`, `from x import *`,
`from __future__`, `pytestmark`, a module-level fixture, `globals()`/`locals()`/argumentless `vars()`, `sys.modules[__name__]`,
a module-level skip (importorskip, skip(allow_module_level=True)), a top that changes shared state (a fake in sys.modules,
a tool's attribute, the environment: every origin's top runs at the fold's import), and a file red on the base (--red).
Each origin's first test starts from the state the fold's import left (the repo's module attributes, sys.modules, the
environment, the cwd), as its file started from a new process: kill tests set a tool's attribute and never put it back.

    python tools/kill_fold.py plan <stem> [--red rows.json,..]         the origins, which fold, which stay and why
    python tools/kill_fold.py fold <stem> [--rm] [--red rows.json,..]  write tools/test_kill_<stem>_fold.py (--rm: delete
                                                                        the folded origins; --red: a pair run's rows_*.json,
                                                                        whose red origin files stay their own file)
    python tools/kill_fold.py daily                                    the daily fold job (a site job): DAILY below
    python tools/kill_fold.py --selftest
"""
import ast
import glob
import io
import json
import os
import re
import sys
import tokenize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = '''# KILL-FOLD: the kill tests of tools/%s.py, folded by tools/kill_fold.py (engine GOAL-W6). Each origin file is one
# function below, verbatim; its tests run as <name>__k<origin id>. A new kill test lands as its own file, as before.
import builtins as _fold_builtins
import os as _fold_os
import sys as _fold_sys

import pytest as _fold_pytest

_FOLD_ROOT = _fold_os.path.dirname(_fold_os.path.dirname(_fold_os.path.abspath(__file__)))
_fold_at = {'origin': None, 'snap': None}


def _fold_ours(m):
    """a module of this repo (not the fold, not a conftest, not an installed package): the state one origin's test may
    leave set"""
    f = _fold_os.path.abspath(getattr(m, '__file__', None) or '/')
    return (f.startswith(_FOLD_ROOT + _fold_os.sep) and 'site-packages' not in f and getattr(m, '__dict__', None) is not globals()
            and not f.endswith('conftest.py'))


def _fold_snap():
    mods = {k: (m, dict(m.__dict__)) for k, m in list(_fold_sys.modules.items()) if _fold_ours(m)}
    return dict(_fold_sys.modules), mods, dict(_fold_os.environ), _fold_os.getcwd()


def _fold_restore(snap):
    sysmods, mods, env, cwd = snap
    for k in [k for k in _fold_sys.modules if k not in sysmods]:
        m = _fold_sys.modules[k]
        if _fold_ours(m) or getattr(m, '__spec__', None) is None:     # a repo module or a hand-made fake: gone, as in a new process
            del _fold_sys.modules[k]
    _fold_sys.modules.update(sysmods)
    for m, d in mods.values():
        m.__dict__.clear()
        m.__dict__.update(d)
    if dict(_fold_os.environ) != env:
        _fold_os.environ.clear()
        _fold_os.environ.update(env)
    _fold_os.chdir(cwd)


@_fold_pytest.fixture(autouse=True)
def _fold_fresh_origin(request):
    """each origin's first test starts from the state the fold's import left, as its own file started from a new process:
    a test that sets a tool's attribute and never puts it back (live_loop_feed 473_48: L.REPO = tmp_path) reached every
    later origin and turned 30 of their tests red (run 43246742743)"""
    origin = _fold_origin(request.node)
    if _fold_at['snap'] is None:
        _fold_at['snap'] = _fold_snap()
    elif origin != _fold_at['origin'] and not _fold_at.get('clean'):
        _fold_restore(_fold_at['snap'])     # only when the last origin's teardown did not: here it would undo a conftest's setup
    _fold_at['clean'] = False
    if origin != _fold_at['origin'] and 'coverage' in _fold_sys.modules:
        # under g2's map (studies/g2_mutants.py) each origin's lines carry its id, so a mutant runs only the origins
        # that reach its line, not the whole fold
        _fold_cov = _fold_sys.modules['coverage'].Coverage.current()
        if _fold_cov is not None:
            _fold_cov.switch_context(origin)
    _fold_at['origin'] = origin
    yield
    # the LAST test of an origin puts the state back too: a conftest's autouse fixture sets up BEFORE this one, so a
    # restore at the next origin's setup came after that fixture had already read the leak (card_supply 784_4 left
    # sys.modules['subprocess'] a fake without Popen: 137 later tests ERROR at setup, run 43272001787)
    if _fold_next_origin(request) != origin:
        if 'monkeypatch' in request.fixturenames:
            # its own undo comes after this teardown (a conftest's autouse fixture set it up first): it would then delete an
            # attribute the restore already took (extract_responses 51_12, setattr(..., 'open', raising=False):
            # AttributeError at teardown, run 43284910068). Undone here, its later undo has nothing left to do.
            request.getfixturevalue('monkeypatch').undo()
        _fold_restore(_fold_at['snap'])
        _fold_at['clean'] = True


def _fold_origin(node):
    """the origin id of a test node; a class test's collector carries the exported Kills__k<oid> (the class itself keeps
    __name__ 'Kills'); a node of another file gives its own name, which is never an origin of this fold"""
    if node is None:
        return None
    name = node.parent.name if getattr(node, 'cls', None) is not None else getattr(node, 'originalname', node.name)
    return name.rpartition('__k')[2] if '__k' in name else '//' + node.nodeid


def _fold_next_origin(request):
    """the origin of the test pytest runs next (None at the end of the run)"""
    items = request.session.items
    if _fold_at.get('items') is not items:
        _fold_at['items'], _fold_at['index'] = items, {id(it): i for i, it in enumerate(items)}
    i = _fold_at['index'].get(id(request.node))
    return _fold_origin(items[i + 1]) if i is not None and i + 1 < len(items) else None


def _fold_only_origins():
    """the origins a g2 fault run imports, from B4L_FOLD_ONLY='<fold file stem>:<origin>,<origin>;...' (studies/g2_mutants.py
    sets it to the origins that ran the fault's line); None (every origin) when it names no entry for this fold: importing all
    307 origins of live_loop_feed cost each fault ~4 s against ~0.5 s with the files (run 43272030473)"""
    stem = _fold_os.path.basename(__file__)[:-3]
    for part in _fold_os.environ.get('B4L_FOLD_ONLY', '').split(';'):
        name, _sep, origins = part.partition(':')
        if name == stem:
            return set(origins.split(','))
    return None


_fold_only = _fold_only_origins()


def _fold(origin, factory, names):
    """run one origin's body and export its tests; an origin whose own top fails gives one red test, as its file did"""
    if _fold_only is not None and origin not in _fold_only:
        return
    try:
        ns = factory()
    except (KeyboardInterrupt, SystemExit):
        raise
    except BaseException as e:
        def _broken(_e=e):
            raise _e
        globals()['test_fold_import__k' + origin] = _broken
        return
    for n in names:
        globals()['%%s__k%%s' %% (n, origin)] = ns[n]
'''


def tool_stems(root=ROOT):
    return {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(root, 'tools', '*.py'))
            if not os.path.basename(p).startswith('test_')}


def owner(name, stems):
    """the tool a kill file belongs to: the LONGEST tool stem it starts with (test_kill_app_book_batch_* is app_book_batch's,
    not app_book's)"""
    rest = name[len('test_kill_'):-3]
    hits = [s for s in stems if isinstance(s, str) and s and (rest == s or rest.startswith(s + '_'))]
    return max(hits, key=len) if hits else None


def origins(stem, root=ROOT):
    if not isinstance(stem, str) or not stem:
        return []
    stems = tool_stems(root)
    fold = 'test_kill_%s_fold.py' % stem
    return sorted(p for p in glob.glob(os.path.join(root, 'tools', 'test_kill_%s_*.py' % stem))
                  if os.path.basename(p) != fold and owner(os.path.basename(p), stems) == stem)


def origin_id(path, stem):
    return os.path.basename(path)[len('test_kill_%s_' % stem):-3]


def read(path):
    s = open(path, encoding='utf-8-sig', newline='').read()
    return s.replace('\r\n', '\n')


SHARED_CALLS = ('setattr', 'delattr', 'os.chdir', 'os.putenv', 'os.unsetenv', 'os.environ.update', 'os.environ.setdefault',
                'os.environ.pop', 'sys.modules.update', 'sys.modules.setdefault', 'sys.modules.pop', 'sys.setrecursionlimit',
                'importlib.reload', 'socket.setdefaulttimeout', 'random.seed', 'time.tzset', 'locale.setlocale')


def why_not(src):
    """'' when the origin can be one function's body, else why it stays its own file"""
    try:
        tree = ast.parse(src)
    except (SyntaxError, TypeError, ValueError) as e:
        return 'does not parse: %s' % e
    for n in ast.walk(tree):
        if isinstance(n, (ast.Global, ast.Nonlocal)):
            return 'global/nonlocal'
        if isinstance(n, ast.ImportFrom) and (n.module == '__future__' or any(a.name == '*' for a in n.names)):
            return 'from __future__ or import *'
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ('globals', 'locals', 'vars'):
            if n.func.id == 'vars' and any(not isinstance(arg, ast.Starred) for arg in n.args):
                continue  # star-only arguments can unpack to no object
            return '%s()' % n.func.id
    for n in tree.body:
        if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            tg = n.targets if isinstance(n, ast.Assign) else [n.target]
            if any(isinstance(t, ast.Name) and t.id == 'pytestmark' for t in tg):
                return 'pytestmark'
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and any('fixture' in ast.unparse(d) for d in n.decorator_list):
            return 'a module-level fixture'
        if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            text = ast.unparse(n)
            if 'importorskip' in text or 'allow_module_level' in text:
                return 'a module-level skip'
            # every origin's top runs when the fold is imported, before ANY test: a top that changes shared state (a fake in
            # sys.modules, a tool's attribute, the environment, the cwd) reaches every other origin's tests (run 43244539463:
            # one fake live_workflows in sys.modules turned 34 of live_loop_feed's kill tests red)
            tg = n.targets if isinstance(n, ast.Assign) else [n.target] if isinstance(n, (ast.AugAssign, ast.AnnAssign)) else []
            calls = [ast.unparse(c.func) for c in ast.walk(n) if isinstance(c, ast.Call)]
            if any(isinstance(x, (ast.Attribute, ast.Subscript)) for t in tg for x in ast.walk(t)) or any(
                    c in SHARED_CALLS or c.endswith('.start') for c in calls):
                return 'changes shared state at its top: %s' % text[:60]
    if 'sys.modules[__name__]' in src:
        return 'sys.modules[__name__]'
    return ''


def test_names(src):
    """the names pytest collects from an origin: top-level test* functions (and test* = ...), Test* classes; first place"""
    out = []
    for n in ast.parse(src).body:
        names = []
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith('test'):
            names = [n.name]
        elif isinstance(n, ast.ClassDef) and (n.name.startswith('Test') or any(ast.unparse(b).endswith('TestCase') for b in n.bases)):
            names = [n.name]                     # pytest collects a unittest.TestCase subclass whatever its name
        elif isinstance(n, ast.Assign):
            names = [t.id for t in n.targets if isinstance(t, ast.Name) and t.id.startswith('test')]
        out += [x for x in names if x not in out]
    return out


def string_lines(src):
    """the line numbers that START inside a string token (a multi-line string's later lines): never re-indented"""
    inside, open_at = set(), []
    for t in tokenize.generate_tokens(io.StringIO(src).readline):
        name = tokenize.tok_name[t.type]
        if name == 'FSTRING_START':
            open_at.append(t.start[0])
        elif name == 'FSTRING_END':
            inside.update(range(open_at.pop() + 1, t.end[0] + 1))
        elif t.type == tokenize.STRING and not open_at:
            inside.update(range(t.start[0] + 1, t.end[0] + 1))
    return inside


def body(src):
    keep = string_lines(src)
    lines = src.split('\n')
    return '\n'.join(ln if (i in keep or not ln.strip()) else '    ' + ln for i, ln in enumerate(lines, 1))


def factory_text(oid, src):
    return 'def _k_%s():\n%s\n    return _fold_builtins.locals()\n' % (oid, body(src) if src.strip() else '    pass')


_FOLD_RETURN = ast.dump(ast.parse('return _fold_builtins.locals()\n').body[0])


def same_ast(oid, src, fold_tree):
    fn = next((n for n in fold_tree.body if isinstance(n, ast.FunctionDef) and n.name == '_k_%s' % oid), None)
    if fn is None:
        raise SystemExit('kill_fold: the fold has no _k_%s to compare the origin against' % oid)
    got = list(fn.body)
    if got and ast.dump(got[-1]) == _FOLD_RETURN:
        got.pop()
    want = ast.parse(src).body
    if not want:
        got = [g for g in got if not isinstance(g, ast.Pass)]
    return [ast.dump(x) for x in got] == [ast.dump(x) for x in want]


RED = ('red on the base: inside the fold it would hide every new red of the tool from the lander (a fold red on master '
       'is "not the branch\'s fault") and leave the whole fold out of a mutant re-measure (g2_mutants drops a red file)')


def red_from(paths, stem, root=ROOT):
    """the origin ids whose file was red (rc != 0) in a pair or fence run's rows_*.json ([item, rc, secs, tail])"""
    stems = tool_stems(root)
    return {origin_id(r[0], stem) for p in paths if os.path.exists(p)
            for r in json.load(open(p, encoding='utf-8'))
            if r[1] != 0 and not r[0].endswith('_fold.py')
            and (name := os.path.basename(r[0])) != 'test_kill_%s.py' % stem and owner(name, stems) == stem}


def plan(stem, root=ROOT, red=()):
    red = red or ()
    rows = []
    for p in origins(stem, root):
        src = read(p)
        oid = origin_id(p, stem)
        rows.append((p, oid, why_not(src) or (RED if oid in red else ''), src))
    return rows


def kept(stem, root, on_disk):
    """the origins the tool's fold holds that have no file now: [(origin path, oid, names, function text, AST dump)], the
    function text cut from the fold verbatim. A fold is rebuilt from the files on disk, and --rm deleted the folded ones, so
    without this a second fold (the daily job, a new kill file) would drop every origin folded before. An origin with a file
    on disk is not kept: the file wins. A fold that cannot be read stops the fold: rewriting it would lose its origins."""
    fp = os.path.join(root, 'tools', 'test_kill_%s_fold.py' % stem)
    if not os.path.exists(fp):
        return []
    text = read(fp)
    try:
        tree = ast.parse(text)
        kill_node = next((n for n in tree.body if isinstance(n, ast.Assign)
                          and any(isinstance(t, ast.Name) and t.id == 'KILLS' for t in n.targets)), None)
        if kill_node is None:
            return []
        kills = ast.literal_eval(kill_node.value)
    except (SyntaxError, ValueError, TypeError) as e:
        raise SystemExit('kill_fold: %s cannot be read (%s): not rewritten, it would lose its origins' % (fp, str(e)[:100]))
    fns = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    lines, out = text.split('\n'), []
    for origin, oid, names in kills:
        if oid in on_disk:
            continue
        fn = fns.get('_k_' + oid)
        if fn is None:
            raise SystemExit('kill_fold: %s lists %s in KILLS but has no _k_%s: not rewritten' % (fp, oid, oid))
        out.append((origin, oid, tuple(names), '\n'.join(lines[fn.lineno - 1:fn.end_lineno]) + '\n', ast.dump(fn)))
    return out


def fold(stem, root=ROOT, rm=False, red=()):
    """write the tool's fold: the origins already in it (kept()) and the origin files that can fold; (path, origins in the
    fold, the files that stay, tests in the fold)"""
    rows = plan(stem, root, red)
    fold_rows = [r for r in rows if not r[2]]
    stay = [r for r in rows if r[2]]
    old = kept(stem, root, {r[1] for r in rows})   # all row origins: a red origin listed in the old fold must stay its own file
    entries = [(f, oid, n, txt) for f, oid, n, txt, _ in old]
    entries += [(os.path.relpath(p, root).replace(os.sep, '/'), oid, tuple(test_names(src)), factory_text(oid, src))
                for p, oid, _, src in fold_rows]
    entries.sort(key=lambda e: e[0])
    out = os.path.join(root, 'tools', 'test_kill_%s_fold.py' % stem)
    if not entries:                      # nothing folds (every file red or held): no fold, never an empty one
        if os.path.exists(out):
            os.remove(out)
        return None, 0, stay, 0
    parts = [HEAD % stem] + ['\n\n' + txt for _, _, _, txt in entries]
    kills = [(f, oid, n) for f, oid, n, _ in entries]
    parts.append('\n\nKILLS = [\n%s]\n' % ''.join('    (%r, %r, %r),\n' % (f, o, tuple(n)) for f, o, n in kills))
    parts.append('for _f, _o, _n in KILLS:\n    _fold(_o, globals()[\'_k_\' + _o], _n)\n')
    text = ''.join(parts)
    tree = ast.parse(text)
    bad = [oid for _, oid, _, src in fold_rows if not same_ast(oid, src, tree)]
    fns = {n.name: ast.dump(n) for n in tree.body if isinstance(n, ast.FunctionDef)}
    bad += [oid for _, oid, _, _, dump in old if fns.get('_k_' + oid) != dump]
    if bad:
        raise SystemExit('kill_fold: the fold changed the code of %d origin(s): %s' % (len(bad), ', '.join(bad[:10])))
    was = [out] if os.path.exists(out) else [p for p, _, _, _ in fold_rows[:20] if os.path.exists(p)]
    nl = '\r\n' if any(os.path.exists(p) and '\r\n' in open(p, encoding='utf-8-sig', newline='').read() for p in was) else '\n'
    with open(out, 'w', encoding='utf-8', newline='') as f:
        f.write(text.replace('\n', nl))
    if rm:
        for p, _, _, _ in fold_rows:
            os.remove(p)
    return out, len(entries), stay, sum(len(n) for _, _, n in kills)


def fold_kills(root=ROOT):
    """every folded kill file's origins, for the readers that count kills by file name (the goal meter, card_supply, the
    lander): [(origin path as it was, fold path, [node names of its tests])]. KILLS is read as text, the fold never
    imported, so a reader runs no test code. A fold whose KILLS cannot be read (not a literal, a syntax error) adds nothing
    and prints one line naming it: the readers' error case, kept in ONE place (GOAL-W6 Q2, opencode1)."""
    root = os.fsdecode(root)
    out = []
    for fp in sorted(glob.glob(os.path.join(root, '*', 'test_kill_*_fold.py'))):
        rel = os.path.relpath(fp, root).replace(os.sep, '/')
        try:
            for n in ast.parse(read(fp)).body:
                if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'KILLS' for t in n.targets):
                    for origin, oid, names in ast.literal_eval(n.value):
                        out.append((origin, rel, ['%s__k%s' % (x, oid) for x in names]))
        except (SyntaxError, ValueError, TypeError, OSError) as e:
            print('kill fold %s: KILLS cannot be read (%s): its origins count nothing' % (rel, str(e)[:100]))
    return out


# ------------------------------------------------------------------------------------------------- DAILY (engine 71147 (b))
# The daily fold job moves a tool's kill files that landed since its fold into the fold, proved on the runners node by
# node: every test of every folded origin has the same outcome after the fold as before it, or the tool stays as it was.
# A fold stays under the runner's per-file cut (engine 71264: fleet_queue's fold ran 528 s and was left unfolded), and an
# origin red when the fold runs on this laptop stays its own file (11-12: 581_g6 is green on the runners and red on
# Windows - NOWIN's creationflags; inside the fold it made the whole fold red on a laptop check).
DAILY_MIN = 10              # foldable files a tool needs before the job folds it: fewer save less than the runs cost
DAILY_MAX = 50              # tools a pass, the most files first (engine 71147: ~50 a row; 11-12 ~230 tools wait after folds-1)
FOLD_CAP_S = 240            # a fold's seconds on a runner; over it the tool stays as it was (the lander cuts a file at 300)
FOLD_SLACK = 1.25           # a fold may run 25 % over its files and old fold before it (runner noise); slower, it stays out
                            # (11-12: roster_top5's fold ran 189 s where its 85 files ran 51 s, under the cap)
DAILY_SKIP = {'fleet_queue',                 # its fold ran 528 s (engine 71264)
              'roster_top5', 'roster_reseat'}  # folds slower than their files (11-12: held_now's hub-read waits); out
                                               # of this set when their tests stub the hub
DAILY_WT = os.path.join(os.path.expanduser('~'), 'B4L_work', 'engine_fold_daily')   # engine_*: worktree_sweep skips it
SECS_RX = re.compile(r' in ([\d.]+)s\b')


def rel(p, root):
    return os.path.relpath(p, root).replace(os.sep, '/')


def daily_pick(root=ROOT, min_new=DAILY_MIN, most=DAILY_MAX):
    """[(stem, [origin files that can fold])] for the `most` tools with the most of them, min_new or more each"""
    out = []
    for stem in sorted(tool_stems(root) - DAILY_SKIP):
        new = [rel(p, root) for p, _oid, why, _src in plan(stem, root) if not why]
        if len(new) >= min_new:
            out.append((stem, new))
    try:
        most = int(most)
    except (TypeError, ValueError, OverflowError):
        most = 0                      # NaN and the like cannot slice: no tool picked, not a crash
    if most < 0:
        most = 0                      # a negative most must not slice from the end
    return sorted(out, key=lambda x: -len(x[1]))[:most]


def fold_ids(root=ROOT):
    """{fold path: {origin id: [origin file, ...]}} for every fold on disk; an id two entries claim keeps both,
    sorted (an id with two origins is ambiguous and pairs as nothing rather than guessing)"""
    out = {}
    for origin, fp, _names in fold_kills(root):
        stem = os.path.basename(fp)[len('test_kill_'):-len('_fold.py')]
        out.setdefault(fp, {}).setdefault(origin_id(origin, stem), []).append(origin)
    for ids in out.values():
        for oid, files in ids.items():
            ids[oid] = sorted(set(files))
    return out


def _one_origin(v):
    """the single origin file v names, or None when it names none or more than one (ambiguous)"""
    if isinstance(v, list):
        return v[0] if len(v) == 1 else None
    return v


def node_key(node, kills):
    """(origin file, its test as the file names it) for a test of a kill file or of a fold - a fold's
    `name__k<oid>[param]::rest` is its origin's `name[param]::rest`; None for a fold test that no KILLS lists"""
    f, _, rest = node.partition('::')
    if f not in kills:
        return (f, rest)
    first, sep, tail = rest.partition('::')
    head, br, param = first.partition('[')
    name, k, oid = head.rpartition('__k')
    origin = _one_origin(kills[f].get(oid)) if k else None
    return (origin, name + br + param + sep + tail) if origin is not None else None


def pair(stem, before, after, kills_before, kills_after):
    """(ok, line): each test of the tool's folded origins has the same outcome in the fold as before it (the files and the
    old fold), and no test is in one run only"""
    fp = 'tools/test_kill_%s_fold.py' % stem
    mine = set()
    for v in kills_after.get(fp, {}).values():     # an id two entries claim is ambiguous: it counts as nothing, never guessed
        one = _one_origin(v)
        if one is not None:
            mine.add(one)
    want, got = {}, {}
    for n, o in before.items():
        k = node_key(n, kills_before)
        if k and k[0] in mine:
            want[k] = o
    for n, o in after.items():
        k = node_key(n, kills_after) if n.startswith(fp + '::') else None
        if k:
            got[k] = o
    def outcome_diff(a, b):
        return a != b and not (a != a and b != b)   # NaN compares unequal to itself: identical NaN outcomes are not a change
    changed = [k for k in want if k in got and outcome_diff(got[k], want[k])]
    missing = [k for k in want if k not in got]
    extra = [k for k in got if k not in want]
    no_base = [o for o in mine if not any(k[0] == o for k in want)]
    ok = bool(mine) and not (changed or missing or extra or no_base)
    return ok, '%s: %d origins, %d tests, %d changed, %d missing, %d in the fold only, %d origins with no test before' % (
        stem, len(mine), len(want), len(changed), len(missing), len(extra), len(no_base))


def laptop_reds(root, fold_path, seconds=900):
    """(origin ids red when the fold runs here, rc): one pytest of the fold with a temp HOME, as land_check runs a file"""
    import shutil
    import subprocess
    import tempfile
    home = tempfile.mkdtemp(prefix='kill_fold_home_')
    try:
        env = dict(os.environ, HOME=home, USERPROFILE=home, PYTEST_DISABLE_PLUGIN_AUTOLOAD='1', PYTHONDONTWRITEBYTECODE='1')
        r = subprocess.run([sys.executable, '-X', 'utf8', '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', '-rfE',
                            fold_path], cwd=root, env=env, capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=seconds)
    except subprocess.TimeoutExpired:
        return set(), 124
    finally:
        shutil.rmtree(home, ignore_errors=True)
    ids = set()
    for ln in r.stdout.splitlines():
        m = re.match(r'(?:FAILED|ERROR) \S+?::(\S+)', ln)
        part = next((p for p in reversed(m.group(1).split('::')) if '__k' in p), '') if m else ''
        if part:
            ids.add(part.split('[')[0].rpartition('__k')[2])
    return ids, r.returncode


def _git(root, *args):
    import subprocess
    try:
        r = subprocess.run(['git', *args], cwd=root, capture_output=True, text=True, encoding='utf-8', errors='replace')
    except OSError as e:
        raise SystemExit('kill_fold daily: git %s: %s' % (' '.join(str(a) for a in args), e))
    if r.returncode:
        raise SystemExit('kill_fold daily: git %s: %s' % (' '.join(str(a) for a in args), (r.stderr or r.stdout).strip()[-300:]))
    return r.stdout


def restore(stem, root=ROOT):
    """the tool's kill files and fold as HEAD has them; a fold HEAD does not have is removed"""
    stems = tool_stems(root)
    fp = 'tools/test_kill_%s_fold.py' % stem
    mine = [p for p in _git(root, 'ls-files', '--', 'tools/test_kill_%s_*.py' % stem).split()
            if os.path.basename(p) == os.path.basename(fp) or owner(os.path.basename(p), stems) == stem]
    if mine:
        _git(root, 'checkout', 'HEAD', '--', *mine)
    if fp not in mine and os.path.lexists(os.path.join(root, fp)):
        os.remove(os.path.join(root, fp))


def kill_names(root=ROOT, ref=None):
    """Counter of (origin file, test) over kill files and folds, on disk or at a git ref.

    Malformed KILLS stops the comparison so a partial count cannot approve a fold.
    """
    import collections
    import subprocess
    c = collections.Counter()
    if ref:                              # one cat-file for every blob: a git show a file took 20 min over 13,000 files
        listed = [(ln.split('\t', 1)[1], ln.split()[2]) for ln in _git(root, 'ls-tree', '-r', ref, 'tools/').splitlines()]
        listed = [(p, sha) for p, sha in listed if re.fullmatch(r'tools/test_kill_\w+\.py', p)]
        data = subprocess.run(['git', 'cat-file', '--batch'], cwd=root, input=''.join(s + '\n' for _, s in listed).encode(),
                              capture_output=True, check=True).stdout
        texts, i = [], 0
        for p, _sha in listed:                # utf-8-sig, as read(): a kill file saved with a BOM (11-13)
            j = data.index(b'\n', i)
            size = int(data[i:j].split()[2])
            texts.append((p, data[j + 1:j + 1 + size].decode('utf-8-sig', 'replace').replace('\r\n', '\n')))
            i = j + 2 + size
    else:
        texts = [(rel(p, root), read(p)) for p in glob.glob(os.path.join(root, 'tools', 'test_kill_*.py'))]
    for p, src in texts:
        if not re.fullmatch(r'tools/test_kill_\w+\.py', p):
            continue
        if p.endswith('_fold.py'):
            try:
                node = next((n for n in ast.parse(src).body if isinstance(n, ast.Assign)
                             and any(isinstance(t, ast.Name) and t.id == 'KILLS' for t in n.targets)), None)
                if node is None:
                    print('kill fold %s: no KILLS assignment: its origins count nothing' % p)
                    continue
                for origin, _oid, names in ast.literal_eval(node.value):
                    c.update((origin, x) for x in names)
            except (SyntaxError, ValueError, TypeError) as e:
                raise SystemExit('kill fold %s (%s): KILLS cannot be read (%s): nothing lands'
                                 % (p, ref or 'worktree', str(e)[:100])) from None
        else:
            c.update((p, x) for x in test_names(src))
    return c


def daily(root=ROOT, runners=None, laptop=laptop_reds, min_new=DAILY_MIN, log=print):
    """one fold pass over a worktree at master: the tools kept folded, [(stem, the reason it was left)]"""
    if runners is None:                                      # the lander's runner world: this tree's kit and its conftest
        import project_land as PL
        PL.ROOT = os.path.abspath(root)
        conf = [c for c in ('tools/conftest.py',) if os.path.isfile(os.path.join(root, c))]
        runners = lambda files, nodes=None: PL.runners_check(files, extra=conf, nodes=nodes)
    picked = daily_pick(root, min_new)
    left = []
    if not picked:
        log('kill_fold daily: no tool has %d kill files that can fold' % min_new)
        return [], left
    log('kill_fold daily: %s' % ', '.join('%s %d' % (s, len(n)) for s, n in picked))
    folds = {s: 'tools/test_kill_%s_fold.py' % s for s, _ in picked}
    old_folds = {f for f in folds.values() if os.path.exists(os.path.join(root, f))}
    before_nodes = []
    rows = runners([f for _, new in picked for f in new] + sorted(old_folds), nodes=before_nodes)
    if rows is None:
        log('kill_fold daily: the runners did not answer the run before the folds; nothing folded')
        return [], [(s, 'no run before') for s, _ in picked]
    red = {r[0] for r in rows if r[1] != 0}
    secs_of = lambda rows: {r[0]: float(m.group(1)) for r in rows for m in [SECS_RX.search(str(r[2]))] if m}
    secs_before = secs_of(rows)
    kills_before = fold_ids(root)
    folded, took = [], {}
    for stem, new in picked:
        if folds[stem] in red:
            left.append((stem, 'its fold is red before the pass'))
            continue
        ids = {origin_id(f, stem) for f in new if f in red}
        out = None
        for _ in range(len(new)):                        # each pass can only drop origins the laptop named; one extra pass verifies the last fold green
            out = fold(stem, root, rm=True, red=ids)[0]
            if out is None:
                break
            lap, rc = laptop(root, folds[stem])
            if rc == 0:
                break
            restore(stem, root)
            if not lap - ids:                                # red with no new origin named: it does not fold today
                out = None
                break
            ids |= lap
        else:
            out = None
        if out is None:
            restore(stem, root)
            left.append((stem, 'no fold green on the laptop'))
            continue
        folded.append(stem)
        took[stem] = [f for f in new if origin_id(f, stem) not in ids] + [folds[stem]]
    if not folded:
        return [], left
    after_nodes = []
    rows = runners([folds[s] for s in folded], nodes=after_nodes)
    if rows is None:
        for s in folded:
            restore(s, root)
        log('kill_fold daily: the runners did not answer the fold run; nothing folded')
        return [], left + [(s, 'no fold run') for s in folded]
    secs = secs_of(rows)
    before = {t['node']: t['outcome'] for t in before_nodes}
    after = {t['node']: t['outcome'] for t in after_nodes}
    kills_after = fold_ids(root)
    kept = []
    for stem in folded:
        ok, line = pair(stem, before, after, kills_before, kills_after)
        s = secs.get(folds[stem])
        # a taken file with no parsed before-run timing is not a 0.0 baseline; a fold that did not exist before the pass has none
        before_files = [f for f in took[stem] if f != folds[stem] or f in old_folds]
        missing = [f for f in before_files if f not in secs_before]
        was = sum(secs_before.get(f, 0.0) for f in before_files)    # its files and its old fold, the run before
        # with a timing missing the slack check has no baseline, so the cap governs (never a false 0.0 baseline)
        slack_ok = True if missing else (s is not None and s <= was * FOLD_SLACK)
        if ok and s is not None and s <= FOLD_CAP_S and slack_ok:
            kept.append(stem)
            if missing:
                log('  kept %s, %.0f s (no before-run timing for %s; the cap governs)' % (line, s, ', '.join(missing)))
            else:
                log('  kept %s, %.0f s (%.0f s before)' % (line, s, was))
        else:
            restore(stem, root)
            left.append((stem, line if not ok else 'the fold ran %s s (cap %d, %.0f s before)' % (s, FOLD_CAP_S, was)))
            log('  left %s' % left[-1][1])
    return kept, left


def daily_here(root=ROOT, push=True, dm=None, log=print):
    """the pass in this worktree (at master), then a branch, a push and a READY DM to engine for the lander; 0 when the
    pass ran (folded or not), 1 when a check refused it"""
    kept, left = daily(root, log=log)
    if not kept:
        log('kill_fold daily: nothing to land (%s)' % ('; '.join('%s: %s' % x for x in left[:6]) or 'no tool picked'))
        return 0
    want, got = kill_names(root, 'HEAD'), kill_names(root)
    if want != got:
        log('kill_fold daily: the kill test names changed (%d at HEAD, %d now): nothing lands'
            % (sum(want.values()), sum(got.values())))
        return 1
    import time
    branch = 'siteb/fold-daily-%s' % time.strftime('%m%d')
    _git(root, 'checkout', '-q', '-B', branch)
    _git(root, 'add', '-A', '--', 'tools/test_kill_*.py')
    msg = ('KILL-FOLD daily: %d tool(s) take their new kill files into their fold (%s)\n\nEach fold paired on the runners '
           'node by node with its files and old fold (0 changed, 0 missing), under %d s a fold, green on the laptop. Kill '
           'test names: %d before and after, none twice.\n%s\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n'
           % (len(kept), ', '.join(kept), FOLD_CAP_S, sum(got.values()),
              ''.join('\nleft %s: %s' % x for x in left)))
    _git(root, '-c', 'user.name=B4L Suite', '-c', 'user.email=suite@b4l.invalid', 'commit', '-q', '-m', msg)
    sha = _git(root, 'rev-parse', 'HEAD').strip()
    if not push:
        log('kill_fold daily: %s %s (not pushed)' % (branch, sha))
        return 0
    _git(root, 'push', '-q', '-f', 'origin', 'HEAD:refs/heads/' + branch)
    text = 'READY %s %s KILL-FOLD daily: %s into their folds (paired node by node on the runners, under %d s a fold)' % (
        branch, sha, ', '.join(kept), FOLD_CAP_S)
    (dm or _dm)('engine', text)
    log(text)
    return 0


def _dm(to, text):
    if not isinstance(to, str) or not to.strip():
        raise ValueError('_dm: empty recipient')
    cc_dir = os.environ.get('B4L_CC_DIR') or os.path.join(os.path.expanduser('~'), 'B4L_CommandCenter')
    sys.path.insert(0, cc_dir)
    import cc                                                       # the laptop's one hub client
    cc.Hub('site').call('/api/message', {'channel': 'dm:' + to, 'body': text})


def daily_job(wt=DAILY_WT):
    """the site job: the worktree at origin/master (made once), then the pass with THAT worktree's own kill_fold, so every
    file it folds, ships and commits is the worktree's"""
    if not isinstance(wt, str) or not wt.strip() or len(wt) > 512 or not os.path.isabs(wt):
        print('kill_fold daily: wt must be an absolute path of at most 512 chars, got %r' % (wt if isinstance(wt, (str, int, float)) else type(wt).__name__))
        return 2
    import subprocess
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import project_land as PL
    if not PL.runners_on():                                  # LAND-LOCAL (11-14): the fold's before/after runs are the runner lane's; GitHub is suspended
        print('kill_fold daily: nothing folded (runners off)')
        return 0
    if not os.path.isdir(wt):
        _git(ROOT, 'fetch', '-q', 'origin', 'master')
        _git(ROOT, 'worktree', 'add', '-q', '--detach', wt, 'origin/master')
    _git(wt, 'fetch', '-q', 'origin', 'master')
    _git(wt, 'checkout', '-q', '--detach', '-f', 'origin/master')
    _git(wt, 'clean', '-fdq', '--', 'tools')
    return subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(wt, 'tools', 'kill_fold.py'), 'daily-here'],
                          cwd=wt).returncode


def selftest():
    import shutil
    import subprocess
    import tempfile
    n = [0, 0]

    def t(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    d = tempfile.mkdtemp(prefix='kill_fold_self_')
    try:
        os.makedirs(os.path.join(d, 'tools'))
        w = lambda name, s: open(os.path.join(d, 'tools', name), 'w', encoding='utf-8', newline='').write(s)
        w('q.py', 'def f(x):\n    return x + 1\n')
        w('q_more.py', 'def g():\n    return 2\n')
        # two origins that define the same helper and constant DIFFERENTLY, and the same test name
        w('test_kill_q_1_g2.py', 'import q\nN = 1\n\n\ndef _h():\n    return N\n\n\ndef test_a():\n    assert q.f(_h()) == 2\n')
        w('test_kill_q_2_3.py', 'import q\nN = 5\n\n\ndef _h():\n    return N\n\n\ndef test_a():\n    assert q.f(_h()) == 6\n\n\n'
                                'class TestK:\n    def test_m(self):\n        assert _h() == 5\n')
        # a multi-line string whose later lines must not move, and a comment that must stay
        w('test_kill_q_3_g2_t2.py', 'import q  # the tool\nTEXT = """a\n  b\nc"""\n\n\ndef test_text():\n    assert TEXT == "a\\n  b\\nc"\n')
        w('test_kill_q_4_g2.py', 'import q\nX = 0\n\n\ndef _bump():\n    global X\n    X += 1\n\n\ndef test_g():\n    _bump()\n    assert X == 1\n')
        w('test_kill_q_5_1.py', 'import no_such_module_q\n\n\ndef test_never():\n    assert True\n')
        w('test_kill_q_6_g2.py', 'import sys\nimport types\nsys.modules["q"] = types.ModuleType("q")\n\n\ndef test_fake():\n    assert True\n')
        w('test_kill_q_7_1.py', 'import unittest\nimport q\n\n\nclass Kills(unittest.TestCase):\n    def test_u(self):\n'
                                '        self.assertEqual(q.f(0), 1)\n')
        # one origin's test sets the tool's function and a fake subprocess, and never puts them back; the next origin must
        # still see the real ones, also from a conftest's autouse fixture, which sets up BEFORE the fold's (card_supply 784_4)
        # it also adds an attribute by monkeypatch (raising=False), whose own undo deletes it after the fold's teardown
        w('test_kill_q_8_1.py', 'import sys\nimport types\n\nimport q\n\n\ndef test_set(monkeypatch):\n    q.f = lambda x: 0\n'
                                '    monkeypatch.setattr(q, "added", 1, raising=False)\n'
                                '    sys.modules["subprocess"] = types.SimpleNamespace()\n    assert q.f(1) == 0\n')
        w('conftest.py', 'import pytest\n\n\n@pytest.fixture(autouse=True)\ndef _reads_popen(monkeypatch):\n    import subprocess\n'
                         '    assert subprocess.Popen\n')
        w('test_kill_q_8_2.py', 'import q\n\n\ndef test_after():\n    assert q.f(1) == 2\n')
        w('test_kill_q_more_9_g2.py', 'import q_more\n\n\ndef test_more():\n    assert q_more.g() == 2\n')
        stems = tool_stems(d)
        t(owner('test_kill_q_more_9_g2.py', stems) == 'q_more' and owner('test_kill_q_1_g2.py', stems) == 'q',
          'a kill file belongs to the longest tool stem it starts with')
        rows = plan('q', d)
        t([r[1] for r in rows] == ['1_g2', '2_3', '3_g2_t2', '4_g2', '5_1', '6_g2', '7_1', '8_1', '8_2'],
          'q has 9 origins, q_more\'s file is not one: %s' % [r[1] for r in rows])
        t([r[1] for r in rows if r[2]] == ['4_g2', '6_g2'] and rows[3][2] == 'global/nonlocal'
          and rows[5][2].startswith('changes shared state'),
          'a `global` origin and one whose top puts a fake in sys.modules stay their own files: %s' % [r[2] for r in rows])
        out, k, stay, tests = fold('q', d)
        txt = open(out, encoding='utf-8').read()
        t(k == 7 and tests == 8 and len(stay) == 2, 'folded 7 origins, 8 tests, 2 stay (%d, %d, %d)' % (k, tests, len(stay)))
        t('import q  # the tool' in txt and '\n  b\nc"""' in txt, 'comments kept, a multi-line string not re-indented')
        t("('tools/test_kill_q_1_g2.py', '1_g2', ('test_a',))" in txt, 'KILLS keeps the origin file name and its tests')
        fk = fold_kills(d)
        t(fk[:2] == [('tools/test_kill_q_1_g2.py', 'tools/test_kill_q_fold.py', ['test_a__k1_g2']),
                     ('tools/test_kill_q_2_3.py', 'tools/test_kill_q_fold.py', ['test_a__k2_3', 'TestK__k2_3'])] and len(fk) == 7,
          'fold_kills gives each origin\'s old name, the fold and its node names, without importing the fold')
        env = dict(os.environ, PYTHONPATH=os.path.join(d, 'tools'), PYTHONDONTWRITEBYTECODE='1',
                   PYTEST_DISABLE_PLUGIN_AUTOLOAD='1')    # the laptop's 6 plugins cost ~27 s a pytest start (11-12)
        r = subprocess.run([sys.executable, '-m', 'pytest', '-q', '-p', 'no:cacheprovider', '-rA', 'tools/test_kill_q_fold.py'],
                           cwd=d, env=env, capture_output=True, text=True, timeout=120)
        o = r.stdout
        t('PASSED tools/test_kill_q_fold.py::test_a__k1_g2' in o and 'PASSED tools/test_kill_q_fold.py::test_a__k2_3' in o
          and 'PASSED tools/test_kill_q_fold.py::TestK__k2_3::test_m' in o and 'PASSED tools/test_kill_q_fold.py::test_text__k3_g2_t2' in o
          and 'PASSED tools/test_kill_q_fold.py::Kills__k7_1::test_u' in o,
          'each origin\'s tests pass in the fold with its OWN helper and constant (N 1 and N 5); a TestCase of any name runs')
        t('FAILED tools/test_kill_q_fold.py::test_fold_import__k5_1' in o and '1 failed' in o and '7 passed' in o,
          'an origin whose import fails is one red test, the others still run: %s' % o.strip().splitlines()[-1:])
        t('PASSED tools/test_kill_q_fold.py::test_set__k8_1' in o and 'PASSED tools/test_kill_q_fold.py::test_after__k8_2' in o
          and 'ERROR' not in o,
          'a test that sets the tool\'s function and a fake subprocess, and never puts them back, does not reach the next '
          'origin, nor its conftest fixture')
        # PLANT: without the restore at an origin's last test, the conftest fixture of the next origin reads the fake
        fold_py = os.path.join(d, 'tools', 'test_kill_q_fold.py')
        good = open(fold_py, encoding='utf-8').read()
        open(fold_py, 'w', encoding='utf-8', newline='').write(
            good.replace('    if _fold_next_origin(request) != origin:', '    if False:'))
        r3 = subprocess.run([sys.executable, '-m', 'pytest', '-q', '-p', 'no:cacheprovider', '-rA', 'tools/test_kill_q_fold.py'],
                            cwd=d, env=env, capture_output=True, text=True, timeout=120)
        open(fold_py, 'w', encoding='utf-8', newline='').write(good)
        # B4L_FOLD_ONLY (a g2 fault run): only the named origins are imported and collected; an entry for another fold is no
        # filter
        got = {}
        for only in ('test_kill_q_fold:1_g2,7_1', 'test_kill_q_other_fold:1_g2', ''):
            c = subprocess.run([sys.executable, '-m', 'pytest', '--collect-only', '-q', '-p', 'no:cacheprovider', 'tools/test_kill_q_fold.py'],
                               cwd=d, env=dict(env, B4L_FOLD_ONLY=only), capture_output=True, text=True, timeout=120)
            got[only] = [ln.split('::', 1)[1] for ln in c.stdout.splitlines() if ln.startswith('tools/test_kill_q_fold.py::')]
        t(got['test_kill_q_fold:1_g2,7_1'] == ['test_a__k1_g2', 'Kills__k7_1::test_u'] and len(got['test_kill_q_other_fold:1_g2']) == 8
          and len(got['']) == 8, 'B4L_FOLD_ONLY imports only its origins, and only in its own fold (%s)' % got)
        t('ERROR tools/test_kill_q_fold.py::test_after__k8_2' in r3.stdout,
          'PLANT: with no restore at an origin\'s end, the next origin\'s conftest fixture reads the leak (%s)'
          % r3.stdout.strip().splitlines()[-1:])
        # G2-NODES: under coverage each line of the tool carries the origins that ran it, and its import lines the empty one
        try:
            import coverage  # noqa: F401
        except ImportError:
            print('skip G2-NODES: no coverage module in this python')
        else:
            data, js = os.path.join(d, '.cov'), os.path.join(d, 'cov.json')
            subprocess.run([sys.executable, '-m', 'coverage', 'run', '--data-file=' + data, '--include=*q.py', '-m', 'pytest', '-q',
                            '-p', 'no:cacheprovider', 'tools/test_kill_q_fold.py'], cwd=d, env=env, capture_output=True, timeout=120)
            subprocess.run([sys.executable, '-m', 'coverage', 'json', '--data-file=' + data, '-o', js, '--show-contexts'], cwd=d,
                           env=env, capture_output=True, timeout=120)
            try:
                ctx = next(v.get('contexts') or {} for k, v in json.load(open(js, encoding='utf-8'))['files'].items()
                           if k.replace(chr(92), '/').endswith('tools/q.py'))
            except (OSError, ValueError, StopIteration) as e:
                ctx = {'error': str(e)}
            t(sorted(ctx.get('2', [])) == ['1_g2', '2_3', '7_1', '8_2'] and ctx.get('1') == [''],
              'G2-NODES: q.f\'s body carries the 4 origins that call the real q.f, its def the import (%s)' % ctx)
            os.remove(data)
            os.remove(js)
        # PLANT: a fault in q.f is caught by both folded origins, as by their files
        w('q.py', 'def f(x):\n    return x + 2\n')
        r2 = subprocess.run([sys.executable, '-m', 'pytest', '-q', '-p', 'no:cacheprovider', '-rA', 'tools/test_kill_q_fold.py'],
                            cwd=d, env=env, capture_output=True, text=True, timeout=120)
        t('FAILED tools/test_kill_q_fold.py::test_a__k1_g2' in r2.stdout and 'FAILED tools/test_kill_q_fold.py::test_a__k2_3' in r2.stdout,
          'PLANT: a fault in the tool turns both folded kill tests red')
        # PLANT: a fold that changed an origin's code is refused
        real = factory_text
        globals()['factory_text'] = lambda oid, src: real(oid, src).replace('N = 5', 'N = 6')
        try:
            fold('q', d)
            t(False, 'PLANT: a changed origin is refused')
        except SystemExit as e:
            t('changed the code of 1 origin(s): 2_3' in str(e), 'PLANT: a fold that changes an origin\'s code is refused (%s)' % e)
        finally:
            globals()['factory_text'] = real
        # an origin red on the base stays its own file
        rp = os.path.join(d, 'rows_0.json')
        json.dump([['tools/test_kill_q_2_3.py', 1, 0.5, '1 failed'], ['tools/test_kill_q_1_g2.py', 0, 0.4, '1 passed'],
                   ['tools/test_kill_q_more_9_g2.py', 1, 0.4, '1 failed']], open(rp, 'w'))
        red = red_from([rp], 'q', d)
        _o, _k, _stay, _t = fold('q', d, red=red)
        t(red == {'2_3'} and _k == 6 and [r[1] for r in _stay] == ['2_3', '4_g2', '6_g2'] and _stay[0][2] == RED,
          'an origin red on the base stays its own file, q_more\'s red file is not q\'s (%s, %d)' % (sorted(red), _k))
        os.remove(rp)
        fold('q', d, rm=True)
        left = sorted(os.listdir(os.path.join(d, 'tools')))
        t(left == ['conftest.py', 'q.py', 'q_more.py', 'test_kill_q_4_g2.py', 'test_kill_q_6_g2.py', 'test_kill_q_fold.py',
                   'test_kill_q_more_9_g2.py'],
          '--rm deletes the folded origins only: %s' % left)
        # FOLD-AGAIN (the daily job): a new kill file lands beside the fold; folding again keeps the 7 folded origins, whose
        # files --rm deleted, byte for byte, and adds the new one
        before = read(fold_py)
        w('test_kill_q_10_g2.py', 'import q\n\n\ndef test_new():\n    assert q.f(2) == 4\n')
        w('q.py', 'def f(x):\n    return x + 2\n')
        _o, k2, _s, t2 = fold('q', d, rm=True)
        again = read(fold_py)
        fk2 = fold_kills(d)
        old_fns = [ln for ln in before.split('\n') if ln.startswith('def _k_')]
        t(k2 == 8 and t2 == 9 and [o for o, _, _ in fk2][-1] == 'tools/test_kill_q_8_2.py'
          and 'tools/test_kill_q_10_g2.py' in [o for o, _, _ in fk2]
          and all(before[before.index(fn):before.index('\n\n\n', before.index(fn))] in again for fn in old_fns)
          and not os.path.exists(os.path.join(d, 'tools', 'test_kill_q_10_g2.py')),
          'FOLD-AGAIN: a new kill file joins the fold, the 7 folded before stay byte for byte (%d origins, %d tests)' % (k2, t2))
        r4 = subprocess.run([sys.executable, '-m', 'pytest', '-q', '-p', 'no:cacheprovider', '-rA', 'tools/test_kill_q_fold.py'],
                            cwd=d, env=env, capture_output=True, text=True, timeout=120)
        t('PASSED tools/test_kill_q_fold.py::test_new__k10_g2' in r4.stdout and 'FAILED tools/test_kill_q_fold.py::test_a__k1_g2' in r4.stdout,
          'FOLD-AGAIN: the new origin runs in the fold, an old one still catches its fault (%s)' % r4.stdout.strip().splitlines()[-1:])
        # an origin that lands again as a file replaces its copy in the fold
        w('test_kill_q_1_g2.py', 'import q\n\n\ndef test_b():\n    assert q.f(0) == 2\n')
        fold('q', d, rm=True)
        fk3 = {o: n for o, _, n in fold_kills(d)}
        t(fk3.get('tools/test_kill_q_1_g2.py') == ['test_b__k1_g2'] and len(fk3) == 8 and read(fold_py).count('def _k_1_g2():') == 1,
          'an origin that lands again as a file replaces its fold copy (%s)' % fk3.get('tools/test_kill_q_1_g2.py'))
        # PLANT: without kept(), the second fold keeps only the files on disk: the old origins are gone
        w('test_kill_q_11_g2.py', 'import q\n\n\ndef test_c():\n    assert q.f(1) == 3\n')
        good_fold = read(fold_py)
        real_kept = kept
        globals()['kept'] = lambda stem, root, on_disk: []
        try:
            _o, k5, _s, _t = fold('q', d)
        finally:
            globals()['kept'] = real_kept
        t(k5 == 1, 'PLANT: with no kept(), a second fold holds only the new file (%d origin), so the check above can fail' % k5)
        open(fold_py, 'w', encoding='utf-8', newline='').write(good_fold)
        # a fold that cannot be read is never rewritten
        open(fold_py, 'w', encoding='utf-8', newline='').write(good_fold.replace('KILLS = [', 'KILLS = [len(x), '))
        try:
            fold('q', d)
            t(False, 'an unreadable fold is refused')
        except SystemExit as e:
            t('cannot be read' in str(e) and 'KILLS = [len(x)' in read(fold_py), 'an unreadable fold is refused, not rewritten')
        # a tool whose every kill file stays (red on the base, or held) gets no fold file, never an empty one
        w('test_kill_q_more_12_g2.py', 'import q_more\n\n\ndef test_m2():\n    assert q_more.g() == 2\n')
        _o, k6, _s, _t = fold('q_more', d, red={'9_g2', '12_g2'})
        t(_o is None and k6 == 0 and len(_s) == 2 and not os.path.exists(os.path.join(d, 'tools', 'test_kill_q_more_fold.py')),
          'a tool whose every kill file stays gets no fold file (%s, %d)' % (_o, k6))
        # DAILY: the fold pass on a temp git repo, the runners faked, the laptop real once
        g = tempfile.mkdtemp(prefix='kill_fold_daily_')
        try:
            os.makedirs(os.path.join(g, 'tools'))
            def wg(name, s):
                with open(os.path.join(g, 'tools', name), 'w', encoding='utf-8', newline='') as fh:
                    fh.write(s)
            for stem in ('qa', 'qb', 'qc', 'qd'):
                wg(stem + '.py', 'def f(x):\n    return x + 1\n')
            for stem, k in (('qa', 3), ('qb', 3), ('qc', 3), ('qd', 1)):
                for i in range(k):
                    wg('test_kill_%s_%d_g2.py' % (stem, i), 'import %s\n\n\ndef test_a():\n    assert %s.f(%d) == %d\n'
                       % (stem, stem, i, i + 1))
            gi = ['-c', 'user.name=t', '-c', 'user.email=t@t.invalid']
            for a in (['init', '-q'], ['add', '-A'], gi + ['commit', '-q', '-m', 'base']):
                subprocess.run(['git'] + a, cwd=g, capture_output=True, check=True)
            at = lambda name: os.path.exists(os.path.join(g, 'tools', name))
            reset = lambda: (_git(g, 'checkout', '-q', '-f', 'HEAD', '--', '.'), _git(g, 'clean', '-fdq', '--', 'tools'))
            t([s for s, _ in daily_pick(g, min_new=2)] == ['qa', 'qb', 'qc'],
              'DAILY: a tool with min_new kill files that can fold is picked, one with fewer is not')
            t([s for s, _ in daily_pick(g, min_new=1, most=2)] == ['qa', 'qb'],
              'DAILY: a pass takes at most `most` tools, the ones with the most files first')
            kk = {'tools/test_kill_qa_fold.py': {'1_g2': 'tools/test_kill_qa_1_g2.py'}}
            t(node_key('tools/test_kill_qa_fold.py::TestK__k1_g2::test_m[2]', kk) == ('tools/test_kill_qa_1_g2.py', 'TestK::test_m[2]')
              == node_key('tools/test_kill_qa_1_g2.py::TestK::test_m[2]', kk)
              and node_key('tools/test_kill_qa_fold.py::test_a__k9_g2', kk) is None,
              'DAILY: a test in a fold and the same test in its file name the same (origin, test)')

            fold_s = {'qc': 999}                             # qb's fold changes a test; qc's fold runs over the cap

            def runners(files, nodes=None, **_kw):           # a kill file runs 2 s, a fold 4 s unless fold_s says
                rows = []
                for f in files:
                    s = 2
                    if f.endswith('_fold.py'):
                        stem = os.path.basename(f)[len('test_kill_'):-len('_fold.py')]
                        oids = [o for _p, o, _n in ast.literal_eval(read(os.path.join(g, f)).split('KILLS = ', 1)[1].split('\nfor ')[0])]
                        nodes += [{'node': '%s::test_a__k%s' % (f, o), 'outcome': 'failed' if stem == 'qb' and o == '0_g2'
                                   else 'passed'} for o in oids]
                        s = fold_s.get(stem, 4)
                    else:
                        nodes.append({'node': f + '::test_a', 'outcome': 'passed'})
                    rows.append((f, 0, '1 passed in %ds' % s, []))
                return rows
            green = lambda root, fp: (set(), 0)
            dk1, dl1 = daily(g, runners=runners, laptop=green, min_new=2, log=lambda s: None)
            t(dk1 == ['qa'] and at('test_kill_qa_fold.py') and not any(at('test_kill_qa_%d_g2.py' % i) for i in range(3)),
              'DAILY: a fold whose tests pair node by node is kept, and its files go (%s)' % dk1)
            t(all(at('test_kill_%s_%d_g2.py' % (s, i)) for s in ('qb', 'qc') for i in range(3))
              and not at('test_kill_qb_fold.py') and not at('test_kill_qc_fold.py')
              and [s for s, _ in dl1] == ['qb', 'qc'],
              'DAILY: a fold with a changed test, or over the seconds cap, leaves its tool as HEAD has it (%s)' % dl1)
            t(kill_names(g, 'HEAD') == kill_names(g) and sum(kill_names(g).values()) == 10,
              'DAILY: the kill test names at HEAD and after the folds are the same')
            reset()
            lap = lambda root, fp: ({'1_g2'}, 1) if "'1_g2'" in read(os.path.join(root, fp)) else (set(), 0)
            dk2, _ = daily(g, runners=runners, laptop=lap, min_new=2, log=lambda s: None)
            t('qa' in dk2 and at('test_kill_qa_1_g2.py') and not at('test_kill_qa_0_g2.py')
              and "'1_g2'" not in read(os.path.join(g, 'tools', 'test_kill_qa_fold.py')),
              'DAILY: an origin red when the fold runs on the laptop stays its own file; the rest fold')
            reset()
            fold_s['qa'] = 8                                 # under the cap, over its 3 files' 6 s and the slack
            dk4, dl4 = daily(g, runners=runners, laptop=green, min_new=2, log=lambda s: None)
            t('qa' not in dk4 and any(st == 'qa' and 'before' in why for st, why in dl4) and at('test_kill_qa_0_g2.py')
              and not at('test_kill_qa_fold.py'),
              'DAILY: a fold slower than its files ran before stays out, under the cap too (%s)' % dl4)
            del fold_s['qa']
            reset()
            dk3, dl3 = daily(g, runners=lambda files, nodes=None, **_kw: None, laptop=green, min_new=2, log=lambda s: None)
            t(dk3 == [] and not _git(g, 'status', '--porcelain').strip() and len(dl3) == 3,
              'DAILY: runners that do not answer fold nothing, and the tree stays as HEAD')
            wg('test_kill_qd_1_g2.py', 'def test_red():\n    assert False\n')
            fold('qd', g)
            ids, rc = laptop_reds(g, 'tools/test_kill_qd_fold.py')
            t(ids == {'1_g2'} and rc == 1, 'DAILY: a fold run here names the origin of its red test (%s, rc %s)' % (ids, rc))
            wg('test_kill_qe_0_g2.py', '\ufeffdef test_a():\n    assert 1\n')
            for a in (['add', '-A'], gi + ['commit', '-q', '-m', 'bom']):
                subprocess.run(['git'] + a, cwd=g, capture_output=True, check=True)
            qe = ('tools/test_kill_qe_0_g2.py', 'test_a')
            try:
                head_qe = kill_names(g, 'HEAD').get(qe)
            except SyntaxError as e:
                head_qe = e
            t(head_qe == 1 == kill_names(g).get(qe),
              'DAILY: a kill file saved with a BOM reads the same at HEAD and in the tree (11-13: five research_feed files at '
              'HEAD stopped the pass: %r)' % (head_qe,))
        finally:
            shutil.rmtree(g, ignore_errors=True)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    # LAND-LOCAL (engine 11-14): with the runner lane off (the default since GitHub was suspended) the daily fold says so, exits 0 and makes NO git, subprocess or
    # GitHub call; the worktree is not even made. With the switch on it goes on to make its worktree (a fake records the first git call).
    import io
    from contextlib import redirect_stdout
    seen = []
    real_run, old_sw = subprocess.run, os.environ.get('B4L_LAND_RUNNERS')

    def spy(argv, **kw):
        seen.append(list(argv)[:3])
        raise OSError('stop here: the call was made')
    try:
        subprocess.run = spy
        os.environ.pop('B4L_LAND_RUNNERS', None)
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc_off = daily_job(wt=os.path.join(tempfile.gettempdir(), 'kf_never_made_wt'))
        seen_off = list(seen)
        os.environ['B4L_LAND_RUNNERS'] = '1'
        try:
            daily_job(wt=os.path.join(tempfile.gettempdir(), 'kf_never_made_wt'))
        except (OSError, SystemExit):
            pass
    finally:
        subprocess.run = real_run
        if old_sw is None:
            os.environ.pop('B4L_LAND_RUNNERS', None)
        else:
            os.environ['B4L_LAND_RUNNERS'] = old_sw
    t(rc_off == 0 and seen_off == [] and buf.getvalue().strip() == 'kill_fold daily: nothing folded (runners off)' and seen != [] and seen[0][0] == 'git',
      'LAND-LOCAL: with the runners off the daily fold prints "nothing folded (runners off)", exits 0 and makes 0 git or subprocess calls; with them on it goes on (%r)' % (seen[:1],))
    print('kill_fold selftest: %d/%d' % (n[1], n[0]))
    return n[0] == n[1]


def main(argv):
    if argv[:1] == ['--selftest']:
        return 0 if selftest() else 1
    red_paths = ()
    if '--red' in argv:
        i = argv.index('--red')
        if i + 1 >= len(argv):
            print(__doc__)
            return 2
        red_paths = argv[i + 1].split(',')
        argv = argv[:i] + argv[i + 2:]
    if argv[:1] == ['daily']:
        return daily_job()
    if argv[:1] == ['daily-here']:
        return daily_here(push='--no-push' not in argv)
    red = red_from(red_paths, argv[1]) if red_paths and len(argv) >= 2 and argv[0] in ('plan', 'fold') else ()
    if len(argv) >= 2 and argv[0] == 'plan':
        rows = plan(argv[1], red=red)
        stay = [r for r in rows if r[2]]
        print('%s: %d kill files, %d fold, %d stay' % (argv[1], len(rows), len(rows) - len(stay), len(stay)))
        for p, oid, why, _ in stay:
            print('  stays %s: %s' % (os.path.basename(p), why))
        return 0
    if len(argv) >= 2 and argv[0] == 'fold':
        out, k, stay, tests = fold(argv[1], rm='--rm' in argv, red=red)
        print('%s: %d origins folded (%d tests) -> %s; %d stay their own file' % (
            argv[1], k, tests, os.path.relpath(out, ROOT) if out else 'no fold', len(stay)))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
