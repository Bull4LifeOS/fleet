#!/usr/bin/env python3
"""result_ledger - ONE shared notebook of check results, filed under a fingerprint of exactly the code a step reads
(RESULT-LEDGER, engine 12-06, row t_26120613362589588f; the walks recipe's rank 1, hub site/current/plan/walks-recipe-1206.md;
the admin 12-06 12:45Z: "cant we build a tool that can save our agents from doing those stupid walks?").

Measured 12-01 21:41Z..12-06 12:58Z in ~/B4L/run_gate/runs.jsonl: ready_post ran 439 times on 265 rows, and the 174
second-or-later runs on a row took 36.3 h - more than the first runs. Each run re-ran steps whose code had not moved.

WEEK ONE IS LOG-ONLY. ready_post files every step's verdict here and, when the same key already holds a green verdict, logs
'LEDGER would skip' - and runs the step anyway. Two meters decide whether skipping may begin (python tools/result_ledger.py
--report [--days 7]):
  would_skip  the steps (and their seconds) a skip would have saved;
  split       keys that hold a green AND a red verdict: the key missed something the step reads (a data file, the clock,
              the machine), so a skip there would have lied; false_skip counts the would-skips whose real run was red.
Skipping starts only on step kinds with no split.

THE KEY: sha256 over the step's argv as written, the Python version, and the git blob id at HEAD of every file the step
reads as code - the .py/.sh files the argv names, every module they import that resolves to a file of the repository
(followed through the imports, an ast scan: import, from-import, importlib.import_module('x') and __import__('x')), each
folder's conftest.py, and the root's pytest.ini / pyproject.toml / setup.cfg / conftest.py and tools/conftest.py. A file not
at HEAD is keyed 'absent'. A timeout (rc 124) is never a verdict. A step that reads the live machine is filed cacheable False.
Never raises into its caller: every door returns None or False on a fault.

REUSE-CHECKED: engine_autoland.step_sig (LANDER-THROUGHPUT) keys a step on the (mtime, size) of the files it names, for a
memo inside ONE lander batch in ONE worktree - mtimes differ across worktrees and processes, and it follows no import, so it
cannot carry a verdict from one run to the next; fleet_results*.py, engine_lab_feed.py, g2_mutants.py, hunt_watch.py and
overload_watchdog.py share words only (results of fleets, hunts and mutants, not check verdicts). The lander can key its
memo on fingerprint() later."""
from __future__ import annotations

import ast
import hashlib
import json
import os
import re
import subprocess
import sys
import time

LEDGER = os.environ.get('B4L_RESULT_LEDGER') or os.path.join(os.path.expanduser('~'), 'B4L', 'run_gate', 'ledger.jsonl')
SEARCH = ('', 'tools', 'studies', 'engines', 'compute', 'liquidity_sweep_test', 'portfolio_sim')
ROOT_FILES = ('pytest.ini', 'pyproject.toml', 'setup.cfg', 'conftest.py', 'tools/conftest.py')
LIVE_RX = re.compile(r'--live\b|\blive\b|vitals|jobs\.json|site_jobs|state walk|\bwalk\b', re.I)
TIMED_OUT_RC = 124
TAIL_BYTES = 16 * 1024 * 1024        # lookups read this much of the file's end: newest verdicts first
MAX_FILES = 4000                     # a closure past this is keyed on what it reached, marked 'capped'
NOWIN = {'creationflags': 0x08000000} if os.name == 'nt' else {}


def _sh(argv, cwd, timeout=60):
    try:
        p = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=timeout, **NOWIN)
        return p.returncode, p.stdout or ''
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, str(e)


def named_files(argv):
    """the repository files an argv names: tokens ending .py or .sh (a pytest node id's '::...' cut), never an option or
    the interpreter"""
    out = []
    for a in argv or []:
        a = str(a).split('::', 1)[0]
        if a.startswith('-') or not a.endswith(('.py', '.sh')):
            continue
        if os.path.isabs(a):
            continue
        out.append(a.replace('\\', '/'))
    return out


def imports_of(text):
    """{(module dotted name, level)} a Python source imports, read without running it; unparsable source -> empty"""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return set()
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            out.update((a.name, 0) for a in n.names)
        elif isinstance(n, ast.ImportFrom):
            base = n.module or ''
            out.add((base, n.level or 0))
            out.update(((base + '.' if base else '') + a.name, n.level or 0) for a in n.names if a.name != '*')
        elif isinstance(n, ast.Call) and n.args and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str):
            f = n.func
            name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else '')
            if name in ('import_module', '__import__'):
                out.add((n.args[0].value, 0))
    return out


def resolve(mod, level, from_dir, exists):
    """the repository paths (posix, relative) a module name can be: a level-0 name in the importing file's folder or one of
    SEARCH, a relative one from the importing folder up"""
    if not mod and not level:
        return []
    parts = [p for p in mod.split('.') if p]
    if level:
        d = from_dir
        for _ in range(level - 1):
            d = os.path.dirname(d)
        roots = [d]
    else:
        roots = [from_dir] + [s for s in SEARCH if s != from_dir]
    for r in roots:
        for k in range(len(parts), 0, -1):          # 'a.b.c' -> a/b/c.py, a/b/c/__init__.py, a/b.py, ... a.py
            stem = '/'.join(([r] if r else []) + parts[:k])
            for cand in (stem + '.py', stem + '/__init__.py'):
                if exists(cand):
                    return [cand]
    return []


_IMPORTS = {}       # LEDGER-FAST: (file, its text's hash) -> its imports, for every step of this process (12-06: 9 s a step
                    # without it, ~287 files parsed again for each of a READY's steps)


def imports_cached(path, text):
    """imports_of(text), parsed once per (path, text) in this process"""
    k = (path, hashlib.sha1(text.encode('utf-8', 'replace')).hexdigest())
    got = _IMPORTS.get(k)
    if got is None:
        got = _IMPORTS[k] = imports_of(text)
    return got


def closure(files, read, exists):
    """(every repository file the given files reach through their imports and their folders' conftest.py, capped?)"""
    seen, todo, capped = set(), list(files), False
    while todo:
        f = todo.pop()
        if f in seen:
            continue
        if len(seen) >= MAX_FILES:
            capped = True
            break
        seen.add(f)
        if not f.endswith('.py'):
            continue
        text = read(f)
        if text is None:
            continue
        d = os.path.dirname(f)
        for mod, level in imports_cached(f, text):
            todo.extend(p for p in resolve(mod, level, d, exists) if p not in seen)
        conf = (d + '/conftest.py') if d else 'conftest.py'
        if conf not in seen and exists(conf):
            todo.append(conf)
    return seen, capped


def head_blobs(wt, paths, sh_=_sh):
    """{path: blob id at HEAD} for the paths HEAD holds (git ls-tree, 200 paths a call)"""
    out = {}
    paths = sorted(paths)
    for i in range(0, len(paths), 200):
        rc, text = sh_(['git', 'ls-tree', 'HEAD', '--'] + paths[i:i + 200], wt)
        if rc != 0:
            raise RuntimeError('git ls-tree failed: %s' % text.strip()[:120])
        for ln in text.splitlines():
            meta, _, p = ln.partition('\t')
            bits = meta.split()
            if len(bits) == 3 and bits[1] == 'blob':
                out[p] = bits[2]
    return out


def fingerprint(argv, wt, sh_=_sh):
    """{key, files, capped, cacheable} of one step in the worktree wt, or None on any fault (never raises)"""
    try:
        if not os.path.isdir(wt):
            return None

        def exists(p):
            return os.path.isfile(os.path.join(wt, p))

        def read(p):
            try:
                with open(os.path.join(wt, p), encoding='utf-8', errors='replace') as f:
                    return f.read()
            except OSError:
                return None
        named = named_files(argv)
        files, capped = closure(named, read, exists)
        files |= {p for p in ROOT_FILES if exists(p)}
        blobs = head_blobs(wt, files, sh_)
        h = hashlib.sha256()
        h.update(json.dumps([str(a).replace('\\', '/') for a in argv[1:]] if argv and os.path.isabs(str(argv[0]))
                            else [str(a).replace('\\', '/') for a in argv]).encode('utf-8'))
        h.update(('py %d.%d' % sys.version_info[:2]).encode('utf-8'))
        for p in sorted(files):
            h.update(('\n%s %s' % (p, blobs.get(p, 'absent'))).encode('utf-8'))
        joined = ' '.join(str(a) for a in argv)
        return {'key': h.hexdigest()[:32], 'files': len(files), 'capped': capped,
                'cacheable': bool(named) and not LIVE_RX.search(joined)}
    except Exception:                                   # noqa: BLE001 - the ledger never fails a READY
        return None


def _tail(path, nbytes=TAIL_BYTES):
    try:
        with open(path, 'rb') as f:
            f.seek(0, 2)
            size = f.tell()
            f.seek(max(0, size - nbytes))
            raw = f.read()
    except OSError:
        return []
    lines = raw.decode('utf-8', errors='replace').splitlines()
    if size > nbytes and lines:
        lines = lines[1:]                               # the first line may be cut
    out = []
    for ln in lines:
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if isinstance(d, dict):
            out.append(d)
    return out


def is_verdict(e):
    """a filed run that says something about the code: not a timeout"""
    try:
        return isinstance(e, dict) and e.get('rc') is not None and int(e['rc']) != TIMED_OUT_RC and not e.get('timed_out')
    except (TypeError, ValueError):
        return False


def lookup(fp, path=None):
    """the newest filed verdict for this fingerprint when it is GREEN and cacheable -> that entry, else None"""
    try:
        if not fp or not fp.get('cacheable'):
            return None
        last = None
        for e in _tail(path or LEDGER):
            if e.get('key') == fp['key'] and is_verdict(e):
                last = e
        return last if last is not None and int(last['rc']) == 0 else None
    except Exception:                                   # noqa: BLE001
        return None


def file_step(fp, row, branch, sha, step, rc, secs, hit=None, path=None, now=None):
    """append one verdict (one JSON line); a fault is swallowed -> True when written"""
    try:
        if not fp:
            return False
        e = {'t': round(now if now is not None else time.time(), 1), 'key': fp['key'], 'step': str(step)[:300],
             'rc': int(rc), 'timed_out': int(rc) == TIMED_OUT_RC, 'secs': round(float(secs), 1),
             'cacheable': bool(fp.get('cacheable')), 'files': fp.get('files'), 'capped': bool(fp.get('capped')),
             'row': row, 'branch': branch, 'sha': sha, 'by': 'ready_post'}
        if hit:
            e['would_skip'] = {'t': hit.get('t'), 'sha': hit.get('sha'), 'row': hit.get('row')}
        p = path or LEDGER
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'a', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(e) + '\n')
        return True
    except Exception:                                   # noqa: BLE001
        return False


def report(days=7, path=None, now=None):
    """the week-one meters -> dict"""
    now = now if now is not None else time.time()
    es = [e for e in _tail(path or LEDGER, nbytes=1 << 30) if float(e.get('t') or 0) >= now - days * 86400]
    hits = [e for e in es if e.get('would_skip')]
    by_key = {}
    for e in es:
        if is_verdict(e):
            by_key.setdefault(e.get('key'), set()).add(int(e['rc']) == 0)
    split = sorted({str(e.get('step', ''))[:80] for e in es if by_key.get(e.get('key')) == {True, False}})
    return {'days': days, 'steps': len(es), 'would_skip': len(hits),
            'would_skip_h': round(sum(float(e.get('secs') or 0) for e in hits) / 3600.0, 2),
            'split_keys': sum(1 for v in by_key.values() if v == {True, False}), 'split_steps': split[:10],
            'false_skip': sum(1 for e in hits if is_verdict(e) and int(e['rc']) != 0)}


def selftest():
    """the key and the meters on a temporary repository"""
    import shutil
    import tempfile
    fails, n = [], [0]

    def t(ok, what):
        n[0] += 1
        print(('ok   ' if ok else 'FAIL ') + what)
        if not ok:
            fails.append(what)
    d = tempfile.mkdtemp(prefix='b4l_ledger_')
    try:
        os.makedirs(os.path.join(d, 'tools'))

        def put(p, text):
            with open(os.path.join(d, p), 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
            _sh(['git', 'add', p], d)
            _sh(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', p], d)
        _sh(['git', 'init', '-q'], d)
        put('tools/b.py', 'X = 1\n')
        put('tools/a.py', 'import b\n')
        put('tools/c.py', 'Y = 1\n')
        put('tools/test_a.py', 'import a\ndef test_x():\n    assert a\n')
        argv = [sys.executable, '-m', 'pytest', '-q', 'tools/test_a.py']
        k1 = fingerprint(argv, d)
        t(k1 is not None and k1['files'] == 3 and k1['cacheable'], 'a test reaches its module and that module\'s import (3 files)')
        put('tools/c.py', 'Y = 2\n')
        t(fingerprint(argv, d)['key'] == k1['key'], 'a file it never imports moves nothing')
        put('tools/b.py', 'X = 2\n')
        k2 = fingerprint(argv, d)
        t(k2['key'] != k1['key'], 'an imported module two steps away changes the key')
        t(fingerprint(argv + ['-x'], d)['key'] != k2['key'], 'another argv is another key')
        t(fingerprint(['C:/other/python.exe'] + argv[1:], d)['key'] == k2['key'], 'the interpreter\'s path is not the key')
        led = os.path.join(d, 'ledger.jsonl')
        t(lookup(k2, led) is None, 'an empty ledger holds no hit')
        file_step(k2, 't_r', 'br', 's1', 'pytest tools/test_a.py', 124, 900, path=led)
        t(lookup(k2, led) is None, 'a timeout is never a verdict')
        file_step(k2, 't_r', 'br', 's1', 'pytest tools/test_a.py', 0, 12, path=led)
        h = lookup(k2, led)
        t(h is not None and h['sha'] == 's1', 'a green verdict is a hit')
        file_step(k2, 't_r', 'br', 's2', 'pytest tools/test_a.py', 1, 12, hit=h, path=led)
        t(lookup(k2, led) is None, 'the newest verdict decides: a red after a green is no hit')
        r = report(7, led)
        t(r['would_skip'] == 1 and r['split_keys'] == 1 and r['false_skip'] == 1,
          'the report counts the would-skip, the split key and the false skip (%s)' % json.dumps(r))
        t(fingerprint([sys.executable, 'tools/x.py', '--live'], d)['cacheable'] is False, 'a live step is filed, never cacheable')
        t(fingerprint(argv, os.path.join(d, 'nowhere')) is None, 'a fault is None, never an exception')
    finally:
        shutil.rmtree(d, ignore_errors=True)
    print('SELFTEST: %d of %d' % (n[0] - len(fails), n[0]))
    return 1 if fails else 0


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description='the shared result ledger (RESULT-LEDGER): its week-one meters')
    ap.add_argument('--report', action='store_true')
    ap.add_argument('--days', type=float, default=7)
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    print(json.dumps(report(a.days), indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
