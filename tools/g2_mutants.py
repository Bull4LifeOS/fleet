#!/usr/bin/env python3
"""g2_mutants.py - FLEET GOAL G2: the engine's tests must CATCH a fault, not only run the line (engine, 2026-11-04).

G1 (every line that can place or size an order runs under a test) reached 93 %. A line that runs is not a line that is
checked: a test that calls run_backtest and asserts nothing passes whatever the line computes. G2 measures that: it makes
one small fault at a time in engines/bull4life_backtest_alt_v1.py (a mutant: `<` for `<=`, `-` for `+`, `max` for `min`,
`or` for `and`, a constant moved), runs the tests that run that line, and records whether any test FAILS (the fault is
caught) or all pass (the fault SURVIVES). Each survivor becomes one fleet card: "write the test that catches this fault",
judged by code (project_judge MODE kill: the new test passes on the real engine and fails with the fault). The mutation
score (caught / tried) is G2's number. Every landed card raises it, and the supply is as large as the engine.

    python tools/g2_mutants.py gen [--max 800] [--out studies/g2_mutants.json]   mutants on lines G1 measured as run
    python tools/g2_mutants.py merge <run dir> [--out FILE]                      the shards' results -> score + survivors
    python tools/g2_mutants.py --selftest

The shards run studies/g2_mutants.py on the GitHub runners (tools/fleet_offload.py study), never on the laptop.
"""
import ast
import glob
import io
import json
import os
import re
import subprocess
import sys
import time
import tokenize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = 'engines/bull4life_backtest_alt_v1.py'
COV = os.path.expanduser('~/B4L/agents/engine/engine_cov_1104.json')
LIST = os.path.join(ROOT, 'studies', 'g2_mutants.json')
RESULT = os.path.expanduser('~/B4L/agents/engine/g2_result.json')
MAX = 800
# operator -> its fault. Comparisons and arithmetic first: those are the ones that size or place an order wrongly.
SWAP = {'<': '<=', '<=': '<', '>': '>=', '>=': '>', '==': '!=', '!=': '==',
        '+': '-', '-': '+', '*': '/', '/': '*', 'and': 'or', 'or': 'and', 'min': 'max', 'max': 'min'}
RANK = {'<': 0, '<=': 0, '>': 0, '>=': 0, '==': 1, '!=': 1, 'min': 1, 'max': 1, '+': 2, '-': 2, '*': 2, '/': 2,
        'and': 3, 'or': 3, 'NUM': 4, 'NEG': 0, 'IS': 1, 'NOT': 1, 'AUG': 2, 'BOOL': 3, 'RET': 1, 'BRK': 1, 'ANY': 1, 'IN': 1}
# wave 3 (11-09, engine: 640 of 740 files stood done on waves 1-2 and the fleet ran out of kill cards, 24 of 113 seats at
# work): a returned value dropped (`return x` -> `return None and x`), continue <-> break, any <-> all, `in` -> `not in` in
# a comparison. One text change at one column as before; a wave-3 fault that does not compile is left out. card_supply
# measures every file done on an older wave once more, and the faults earlier batches tried are skipped, so that batch
# holds only the new kinds.
# wave 4 (11-09 05:0xZ, engine): wave 3 gave about 1 card a batch on the small files (3-4 cards a minute, the fleet takes
# 20): a deleted statement, `x = f(y)` -> `pass`, the classic mutation that a test reading only the return value misses.
# Single-line assignments and call statements inside a function, never a docstring, a ';' line or a module constant.
# wave 5 (11-09 05:4xZ, engine): wave 4 gave 2-3 cards a batch and the fleet still stood at 2 of 113: the statements wave 4
# leaves (a name assigned over several lines -> `_`, a call over several lines -> a no-op call) and a raise that raises
# nothing (`raise X` -> `_ = X`, a bare `raise` -> `pass`): the error paths a test that reads only the happy path misses.
WAVE = 5
WAVE3 = ('RET', 'BRK', 'ANY', 'IN', 'DEL', 'RAISE')
RANK['DEL'] = 0
RANK['RAISE'] = 0
# wave 2 (11-05: batch 7 used the last of the swaps above): a negated branch, a dropped `not`, `is` <-> `is not`, an
# in-place + - * / swapped, True <-> False. Each is still one text change at one column, so apply_mutant and the
# judge's put_fault take it as they are (the card escapes a space in MUTANT as %20)
AUG = {'+=': '-=', '-=': '+=', '*=': '/=', '/=': '*='}
SKIP_LINE = ('print(', 'log(', '_log(', 'warn(', 'raise ', 'assert ', 'def ', 'class ', 'import ', 'os.environ.get(', 'environ[')


def _num_fault(text):
    """a moved constant: an int n -> n + 1, a float x -> x * 2 (0 -> 1); None for what is not a plain decimal"""
    t = text.replace('_', '')
    try:
        if t.isdigit():
            return str(int(t) + 1)
        v = float(t)
    except ValueError:
        return None
    if 'e' in t.lower() or 'x' in t.lower() or 'j' in t.lower():
        return None
    return repr(v * 2) if v else '1.0'


def _ok(text):
    try:
        compile(text, '<g2>', 'exec')
        return True
    except (SyntaxError, ValueError):
        return False


def _compiles(src, m, spans=None):
    """True when src with the fault in place is still Python (`None and lambda: x` is not, so that fault is left out).
    spans (stmt_spans): compile only the smallest statement that holds the fault, inside `def` + `while` so a return,
    break or continue stays legal. A one-line change breaks only its own statement, so the answer is the whole file's;
    when the statement does not compile alone even unchanged (it needs more around it), the whole file is compiled.
    11-10 (G4): the engine's 3,040 whole-file compiles took 495 s, past gen's 300 s, and the timeout stopped every send."""
    try:
        bad = apply_mutant(src, m)
    except ValueError:
        return False
    hit = (spans or {}).get(m['line'])
    # a line that names a `nonlocal` name: deleting its binding breaks the nested function's `nonlocal` (the engine's
    # `total_fees = 0.0` as `pass`), which only the whole file shows
    if hit and not (set(re.findall(r'\w+', m.get('text') or '')) & spans.get('nonlocal', set())):
        a, b, c = hit

        def wrap(text):
            body = [ln[c:] if not ln[:c].strip() else ln for ln in text.split('\n')[a - 1:b]]
            return 'def _g2():\n while 1:\n' + '\n'.join('  ' + ln for ln in body)
        if _ok(wrap(src)):
            return _ok(wrap(bad))
    return _ok(bad)


def stmt_spans(src):
    """{line: (first, last, col)}: the smallest statement holding each line (1-based lines, its column); {} when src does
    not parse"""
    try:
        tree = ast.parse(src)
    except (SyntaxError, ValueError):
        return {}
    best = {'nonlocal': set()}
    for n in ast.walk(tree):
        if isinstance(n, ast.Nonlocal):
            best['nonlocal'] |= set(n.names)
        if isinstance(n, ast.stmt):
            a, b = n.lineno, n.end_lineno
            for ln in range(a, b + 1):
                if ln not in best or b - a < best[ln][1] - best[ln][0]:
                    best[ln] = (a, b, n.col_offset)
    return best


def _deleted(src, want, src_lines):
    """wave 4: each single-line statement inside a function (an assignment, an in-place op, a call) written as `pass`"""
    try:
        tree = ast.parse(src)
    except (SyntaxError, ValueError):
        return []
    out = []
    for fn in ast.walk(tree):
        if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for n in ast.walk(fn):
            if not isinstance(n, (ast.Assign, ast.AugAssign, ast.AnnAssign, ast.Expr)) or n.lineno != getattr(n, 'end_lineno', None):
                continue
            if isinstance(n, ast.Expr) and not isinstance(n.value, ast.Call):
                continue                                              # a docstring or a bare name: nothing to delete
            ln, col = n.lineno, n.col_offset
            if ln not in want:
                continue
            code = src_lines[ln - 1]
            seg = code[col:n.end_col_offset]
            if (not seg or ';' in code or code.lstrip().startswith('#') or any(x in code for x in SKIP_LINE)
                    or col != len(code) - len(code.lstrip())):
                continue
            out.append({'line': ln, 'col': col, 'from': seg, 'to': 'pass', 'op': 'DEL', 'text': code.strip()[:160]})
    return sorted({(m['line'], m['col']): m for m in out}.values(), key=lambda m: (m['line'], m['col']))


NOOP = '(lambda *a, **k: None)'


def _wave5(src, want, src_lines):
    """wave 5: what wave 4 cannot write as `pass`, broken at its first line. A name assigned over several lines is assigned
    to `_` instead; a call statement over several lines calls a no-op; `raise X` builds X and raises nothing (`_ = X`);
    a bare `raise` is `pass`. Inside a function only, the statement first on its line."""
    try:
        tree = ast.parse(src)
    except (SyntaxError, ValueError):
        return []
    out = []

    def add(n, col, frm, to, op):
        ln = n.lineno
        code = src_lines[ln - 1]
        skip = [x for x in SKIP_LINE if not (op == 'RAISE' and x == 'raise ')]   # the raise itself is the fault
        if (ln not in want or ';' in code or code.lstrip().startswith('#') or any(x in code for x in skip)
                or n.col_offset != len(code) - len(code.lstrip()) or code[col:col + len(frm)] != frm):
            return
        out.append({'line': ln, 'col': col, 'from': frm, 'to': to, 'op': op, 'text': code.strip()[:160]})
    for fn in ast.walk(tree):
        if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for n in ast.walk(fn):
            many = n.lineno != getattr(n, 'end_lineno', n.lineno) if hasattr(n, 'lineno') else False
            if isinstance(n, ast.Assign) and many and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
                add(n, n.col_offset, n.targets[0].id, '_', 'DEL')
            elif (isinstance(n, ast.Expr) and many and isinstance(n.value, ast.Call)
                    and isinstance(n.value.func, (ast.Name, ast.Attribute)) and n.value.func.end_lineno == n.lineno):
                code = src_lines[n.lineno - 1]
                add(n, n.col_offset, code[n.col_offset:n.value.func.end_col_offset], NOOP, 'DEL')
            elif isinstance(n, ast.Raise) and n.exc is not None and n.cause is None:
                add(n, n.col_offset, 'raise ', '_ = ', 'RAISE')
            elif isinstance(n, ast.Raise) and n.exc is None:
                add(n, n.col_offset, 'raise', 'pass', 'RAISE')
    return sorted({(m['line'], m['col']): m for m in out}.values(), key=lambda m: (m['line'], m['col']))


def mutants(src, lines):
    """[{id, line, col, from, to, op, text}] for every fault on the given 1-based lines of src (tokens only: no fault in a
    string, a comment or an f-string). Binary + and - only (a unary minus is left alone), * and / never as ** or *args."""
    want = set(lines)
    out = []
    toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    src_lines = src.split('\n')
    for i, tk in enumerate(toks):
        ln, col = tk.start
        if ln not in want or tk.start[0] != tk.end[0]:
            continue
        code = src_lines[ln - 1]
        if code.lstrip().startswith('#') or any(s in code for s in SKIP_LINE):
            continue
        prev = toks[i - 1] if i else None
        nxt = toks[i + 1] if i + 1 < len(toks) else None
        op, to = None, None
        if tk.type == tokenize.OP and tk.string in SWAP:
            if tk.string in ('+', '-', '*', '/'):
                if prev is None or not (prev.type in (tokenize.NAME, tokenize.NUMBER) or prev.string in (')', ']')):
                    continue                                          # unary, or *args / **kw
                if prev.type == tokenize.NAME and prev.string in ('and', 'or', 'not', 'in', 'is', 'return', 'if', 'else', 'lambda'):
                    continue
            op, to = tk.string, SWAP[tk.string]
        elif tk.type == tokenize.NAME and tk.string in ('and', 'or'):
            op, to = tk.string, SWAP[tk.string]
        elif tk.type == tokenize.NAME and tk.string in ('min', 'max') and nxt is not None and nxt.string == '(' \
                and not (prev is not None and prev.string == '.') and not (prev is not None and prev.string == 'def'):
            op, to = tk.string, SWAP[tk.string]
        elif tk.type == tokenize.NAME and tk.string in ('if', 'elif', 'while') and col == len(code) - len(code.lstrip()):
            op, to = 'NEG', tk.string + ' not'                        # the branch statement only, never `a if c else b`
        elif tk.type == tokenize.NAME and tk.string == 'is':
            if nxt is not None and nxt.string == 'not':
                if code[col:col + 6] != 'is not':
                    continue
                out.append({'line': ln, 'col': col, 'from': 'is not', 'to': 'is', 'op': 'IS', 'text': code.strip()[:160]})
                continue
            op, to = 'IS', 'is not'
        elif tk.type == tokenize.NAME and tk.string == 'not' and not (prev is not None and prev.string == 'is'):
            if nxt is not None and nxt.string == 'in':
                if code[col:col + 6] != 'not in':
                    continue
                out.append({'line': ln, 'col': col, 'from': 'not in', 'to': 'in', 'op': 'NOT', 'text': code.strip()[:160]})
                continue
            if code[col:col + 4] != 'not ':
                continue
            out.append({'line': ln, 'col': col, 'from': 'not ', 'to': '', 'op': 'NOT', 'text': code.strip()[:160]})
            continue
        elif tk.type == tokenize.NAME and tk.string == 'return' and col == len(code) - len(code.lstrip()):
            if nxt is None or nxt.type in (tokenize.NEWLINE, tokenize.NL, tokenize.COMMENT) or nxt.string in ('None', ';') \
                    or code[col:col + 7] != 'return ':
                continue                                              # a bare return, or one that returns None already
            out.append({'line': ln, 'col': col, 'from': 'return ', 'to': 'return None and ', 'op': 'RET', 'text': code.strip()[:160]})
            continue
        elif tk.type == tokenize.NAME and tk.string in ('continue', 'break'):
            op, to = 'BRK', 'break' if tk.string == 'continue' else 'continue'
        elif tk.type == tokenize.NAME and tk.string in ('any', 'all') and nxt is not None and nxt.string == '(' \
                and not (prev is not None and prev.string in ('.', 'def')):
            op, to = 'ANY', 'all' if tk.string == 'any' else 'any'
        elif tk.type == tokenize.NAME and tk.string == 'in' and not (prev is not None and prev.string == 'not') \
                and ' for ' not in ' ' + code[:col] and not code.lstrip().startswith('for '):
            op, to = 'IN', 'not in'                                   # a membership test, never a for loop or a comprehension
        elif tk.type == tokenize.OP and tk.string in AUG:
            op, to = 'AUG', AUG[tk.string]
        elif tk.type == tokenize.NAME and tk.string in ('True', 'False'):
            op, to = 'BOOL', 'False' if tk.string == 'True' else 'True'
        elif tk.type == tokenize.NUMBER:
            if prev is not None and prev.string in ('[', ':'):
                continue                                              # an index or a slice: an IndexError, not a wrong order
            f = _num_fault(tk.string)
            if f is None:
                continue
            op, to = 'NUM', f
        if op is None:
            continue
        frm = tk.string
        if code[col:col + len(frm)] != frm:
            continue
        out.append({'line': ln, 'col': col, 'from': frm, 'to': to, 'op': op, 'text': code.strip()[:160]})
    out += _deleted(src, want, src_lines) + _wave5(src, want, src_lines)
    spans = stmt_spans(src)
    out = [m for m in out if m['op'] not in WAVE3 or _compiles(src, m, spans)]
    for k, m in enumerate(out):
        m['id'] = 'M%05d' % k
    return out


def pick(ms, n=MAX):
    """n mutants spread over the whole file: one per line first (the best-ranked operator), then a second per line, ..."""
    by_line = {}
    for m in sorted(ms, key=lambda m: (m['line'], RANK.get(m['op'], 9), m['col'])):
        by_line.setdefault(m['line'], []).append(m)
    rows, depth = [], 0
    while len(rows) < n and any(len(v) > depth for v in by_line.values()):
        layer = [v[depth] for _, v in sorted(by_line.items()) if len(v) > depth]
        need = n - len(rows)
        if len(layer) > need:
            step = len(layer) / float(need)
            layer = [layer[int(i * step)] for i in range(need)]
        rows += layer
        depth += 1
    return sorted(rows, key=lambda m: (m['line'], m['col']))


def apply_mutant(src, m):
    """src with the one fault in place; ValueError when the text at line/col is not m['from'] (the file moved)"""
    ls = src.split('\n')
    code = ls[m['line'] - 1]
    if code[m['col']:m['col'] + len(m['from'])] != m['from']:
        raise ValueError('line %d col %d holds %r, not %r' % (m['line'], m['col'], code[m['col']:m['col'] + len(m['from'])], m['from']))
    ls[m['line'] - 1] = code[:m['col']] + m['to'] + code[m['col'] + len(m['from']):]
    return '\n'.join(ls)


def head_commit():
    r = subprocess.run(['git', '-C', ROOT, 'rev-parse', 'HEAD'], capture_output=True, text=True)
    return r.stdout.strip()[:12]


def fault_key(m):
    return (m['line'], m['col'], m['from'], m['to'])


def fresh_pick(ms, n, tried=(), first_id=0):
    """pick n of the faults not in `tried` (earlier batches); ids go on from first_id so no two batches share an id"""
    seen = {fault_key(m) for m in tried}
    rows = pick([m for m in ms if fault_key(m) not in seen], n)
    for k, m in enumerate(rows):
        m['id'] = 'M%05d' % (first_id + k)
    return rows


def parse_lines(spec):
    """'136-186,190-221' -> [136..186, 190..221]"""
    out = []
    for part in (spec or '').split(','):
        if part.strip():
            a, _, b = part.partition('-')
            out += list(range(int(a), int(b or a) + 1))
    return out


def useful(ms, src):
    """the faults that can become a card (engine_cards.useful_faults): none inside a file's own selftest or test function,
    no changed module constant. 11-05: card_supply sent them to the runners and dropped them after: 90 of s009's 198
    survivors (studies/ci_mae.py) and 43 of s001's 59 were in selftests, runner minutes for no card."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from engine_cards import useful_faults
    except Exception:                                       # noqa: BLE001 (no engine_cards here: every fault goes)
        return ms
    return useful_faults(ms, src)


def gen(n=MAX, out=LIST, cov_path=COV, skip=(), target=TARGET, lines=None, tests=None):
    """skip: earlier batch files (g2_mutants.json copies); their faults are left out and the new ids follow theirs.
    target/lines/tests (11-05, G3 the ship gates): another file, its line ranges instead of G1's coverage file (the
    runner's map says which of them a test runs; the rest come back 'unrun'), and the test globs the runner maps"""
    if lines is None:
        cov = json.load(open(cov_path, encoding='utf-8'))
        f = next(v for k, v in cov['files'].items() if k.replace('\\', '/').endswith(target))
        lines = f['executed_lines']
    src = open(os.path.join(ROOT, *target.split('/')), encoding='utf-8').read().replace('\r\n', '\n')
    ms = useful(mutants(src, lines), src)
    tried = [m for p in skip for m in json.load(open(p, encoding='utf-8'))['mutants']]
    first = 1 + max([int(m['id'][1:]) for m in tried] or [-1])
    rows = fresh_pick(ms, n, tried, first)
    doc = {'target': target, 'commit': head_commit(), 'made': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           'pool': len(ms), 'tried_before': len(tried), 'lines_run': len(lines), 'mutants': rows}
    if tests:
        doc['tests'] = list(tests)
    json.dump(doc, open(out, 'w', encoding='utf-8'), indent=0)
    print('g2: %d faults possible on the %d lines of %s; %d picked over %d lines -> %s' % (
        len(ms), len(lines), target, len(rows), len({m['line'] for m in rows}), out))
    return doc


def merge(run_dir, out=RESULT):
    rows = []
    for p in sorted(glob.glob(os.path.join(run_dir, '**', 'g2_shard.json'), recursive=True)):
        rows += json.load(open(p, encoding='utf-8')).get('results') or []
    seen = {}
    for r in rows:
        seen[r['id']] = r
    rows = sorted(seen.values(), key=lambda r: r['id'])
    tried = [r for r in rows if r['status'] in ('killed', 'survived', 'timeout')]
    caught = [r for r in tried if r['status'] in ('killed', 'timeout')]
    surv = [r for r in tried if r['status'] == 'survived']
    doc = {'run_dir': run_dir, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'tried': len(tried),
           'caught': len(caught), 'survived': len(surv), 'score': round(100.0 * len(caught) / len(tried), 1) if tried else None,
           'other': len(rows) - len(tried), 'survivors': surv,
           # 11-08 (engine): the faults on lines no test runs. They were counted in 'other' only, so the fleet had no card for
           # the lines nothing tests; engine_cards.add_kills makes kill cards of them too
           'unrun': [{'id': r['id']} for r in rows if r['status'] == 'unrun']}
    json.dump(doc, open(out, 'w', encoding='utf-8'), indent=1)
    print('g2: %d tried, %d caught, %d survived: mutation score %s %% (%d not run) -> %s' % (
        len(tried), len(caught), len(surv), doc['score'], doc['other'], out))
    return doc


def selftest():
    n = [0, 0]

    def t(ok, what):
        n[0] += 1
        n[1] += bool(ok)
        print('%s %s' % ('ok  ' if ok else 'FAIL', what))
    src = ('def f(a, b):\n'
           '    x = a + b * 2\n'
           '    if a < b and b >= 0:\n'
           '        return max(a, -b)\n'
           '    s = "a < b"  # a < b\n'
           '    print(a < b)\n'
           '    return g(*a, **b)[1:3]\n')
    w2 = ('def g(a, b):\n'
          '    if a is None or b is not None:\n'
          '        a += 1\n'
          '    ok = True if not a else b not in a\n'
          '    while ok:\n'
          '        ok = False\n')
    m2 = mutants(w2, range(1, 7))
    g2 = {(m['line'], m['from'], m['to'], m['op']) for m in m2}
    t({(2, 'if', 'if not', 'NEG'), (2, 'is', 'is not', 'IS'), (2, 'is not', 'is', 'IS'), (3, '+=', '-=', 'AUG'),
       (4, 'True', 'False', 'BOOL'), (4, 'not ', '', 'NOT'), (4, 'not in', 'in', 'NOT'), (5, 'while', 'while not', 'NEG'),
       (6, 'False', 'True', 'BOOL')} <= g2 and not any(m['line'] == 4 and m['op'] == 'NEG' for m in m2),
      'wave 2: a negated branch, is / is not, +=, True / False, not and not in; never a ternary `if`')
    t(all(apply_mutant(w2, m).count('\n') == w2.count('\n') for m in m2) and
      apply_mutant(w2, next(m for m in m2 if m['from'] == 'not ')).split('\n')[3] == '    ok = True if a else b not in a',
      'wave 2: every fault applies at its column, a dropped `not` leaves the rest of the line')
    w3 = ('def h(xs, k):\n'
          '    for x in xs:\n'
          '        if k in x:\n'
          '            continue\n'
          '        break\n'
          '    ys = [y for y in xs if y in k]\n'
          '    if any(xs) and all(k):\n'
          '        return lambda: k\n'
          '    if not xs:\n'
          '        return\n'
          '    if xs:\n'
          '        return None\n'
          '    return len(xs)\n')
    m3 = mutants(w3, range(1, 14))
    g3 = {(m['line'], m['from'], m['to'], m['op']) for m in m3}
    t({(3, 'in', 'not in', 'IN'), (4, 'continue', 'break', 'BRK'), (5, 'break', 'continue', 'BRK'), (7, 'any', 'all', 'ANY'),
       (7, 'all', 'any', 'ANY'), (13, 'return ', 'return None and ', 'RET')} <= g3
      and not any(m['op'] == 'IN' and m['line'] in (2, 6) for m in m3)
      and not any(m['op'] == 'RET' and m['line'] in (8, 10, 12) for m in m3),
      'wave 3: in -> not in (never a for or a comprehension), continue <-> break, any <-> all, a returned value dropped; '
      'never a bare return, a return None, or one that would not compile (None and lambda)')
    t(all(compile(apply_mutant(w3, m), '<t>', 'exec') for m in m3) and WAVE == 5,
      'wave 3: every fault made compiles and applies at its column')
    w4 = ('X = 1\n'
          'def k(a, b):\n'
          '    """doc"""\n'
          '    a.append(b)\n'
          '    n = len(a); m = 2\n'
          '    n += 1\n'
          '    t = (a,\n'
          '         b)\n'
          '    print(n)\n'
          '    return n\n')
    m4 = [m for m in mutants(w4, range(1, 11)) if m['op'] == 'DEL' and m['to'] == 'pass']
    t([(m['line'], m['from']) for m in m4] == [(4, 'a.append(b)'), (6, 'n += 1')]
      and all(apply_mutant(w4, m).split('\n')[m['line'] - 1].strip() == 'pass' for m in m4),
      'wave 4: a call statement and an in-place op inside a function become pass; never a module constant, a docstring, '
      'a ; line, a statement over two lines or a print')
    w5 = ('Y = {1,\n'
          '     2}\n'
          'def q(a, b):\n'
          '    t = (a,\n'
          '         b)\n'
          '    a.extend(b,\n'
          '             t)\n'
          '    a.x, b.y = (1,\n'
          '                2)\n'
          '    if not a:\n'
          '        raise ValueError(\n'
          "            'no a')\n"
          '    try:\n'
          '        return t\n'
          '    except KeyError as e:\n'
          '        raise TypeError(b) from e\n'
          '    except OSError:\n'
          '        raise\n')
    m5 = [m for m in mutants(w5, range(1, 19)) if m['op'] in ('DEL', 'RAISE')]
    g5 = [(m['line'], m['from'], m['to']) for m in m5]
    t(g5 == [(4, 't', '_'), (6, 'a.extend', NOOP), (11, 'raise ', '_ = '), (18, 'raise', 'pass')]
      and all(compile(apply_mutant(w5, m), '<t>', 'exec') for m in m5),
      'wave 5: a name assigned over two lines -> _, a call over two lines -> a no-op, raise X -> _ = X, a bare raise -> '
      'pass; never a module constant, a tuple of targets or raise ... from (got %s)' % g5)
    ms = mutants(src, range(1, 8))
    got = {(m['line'], m['from'], m['to']) for m in ms}
    t((2, '+', '-') in got and (2, '*', '/') in got and (2, '2', '3') in got, 'binary + and * and a constant on line 2')
    t((3, '<', '<=') in got and (3, 'and', 'or') in got and (3, '>=', '>') in got and (3, '0', '1') in got, 'comparisons, and, a zero')
    t((4, 'max', 'min') in got and not any(m['line'] == 4 and m['from'] == '-' for m in ms), 'max swaps; the unary minus is left alone')
    t(not any(m['line'] in (1, 5, 6) and m['op'] != 'DEL' for m in ms), 'no token fault in a def, a string or a comment, or a print line')
    t(not any(m['line'] == 7 and m['from'] in ('*', '1', '3') for m in ms), 'no fault in *args, **kw or a slice')
    m = next(m for m in ms if m['line'] == 3 and m['from'] == '<')
    t(apply_mutant(src, m).split('\n')[2] == '    if a <= b and b >= 0:', 'apply_mutant puts the fault at its column')
    bad = dict(m, col=m['col'] + 1)
    try:
        apply_mutant(src, bad)
        t(False, 'a moved file is refused')
    except ValueError:
        t(True, 'a moved file is refused (the text at line/col is checked)')
    many = [{'line': L, 'col': c, 'op': '<', 'from': '<', 'to': '<='} for L in range(1, 101) for c in (0, 5)]
    p = pick(many, 50)
    t(len(p) == 50 and len({x['line'] for x in p}) == 50 and min(x['line'] for x in p) <= 2 and max(x['line'] for x in p) >= 98,
      'pick spreads one per line over the whole file before a second on any line')
    t(len(pick(many, 150)) == 150 and len(pick(many[:4], 10)) == 4, 'pick takes a second layer only when needed, never invents')
    b1 = fresh_pick([dict(x) for x in many], 50)
    b2 = fresh_pick([dict(x) for x in many], 50, b1, 50)
    t(not ({fault_key(x) for x in b1} & {fault_key(x) for x in b2}) and b2[0]['id'] == 'M00050' and len(b2) == 50,
      'a second batch skips the first batch faults and its ids go on from 50')
    t(skip_files(['gen', '--skip', 'a', 'b', '--max', '9', '--skip', 'c']) == ['a', 'b', 'c'],
      'every file after --skip is skipped, listed once or with --skip each')
    t(parse_lines('3-5,9') == [3, 4, 5, 9] and skip_files(['gen', '--target', 'tools/x.py', '--skip', 'a']) == ['a'],
      'a --lines spec is ranges and single lines; --target is no skip file')
    import tempfile                     # SELFTEST-LEAK (11-12): it left ~/B4L/agents/engine/tmp/g2_selftest behind
    tmp = tempfile.mkdtemp(prefix='g2_selftest_')
    os.makedirs(os.path.join(tmp, 's0'), exist_ok=True)
    json.dump({'results': [{'id': 'M1', 'status': 'killed'}, {'id': 'M2', 'status': 'survived'},
                           {'id': 'M3', 'status': 'timeout'}, {'id': 'M4', 'status': 'baseline_fail'},
                           {'id': 'M5', 'status': 'unrun', 'secs': 0, 'tests': []}]},
              open(os.path.join(tmp, 's0', 'g2_shard.json'), 'w'))
    d = merge(tmp, os.path.join(tmp, 'res.json'))
    t(d['tried'] == 3 and d['caught'] == 2 and d['survived'] == 1 and d['score'] == 66.7 and d['other'] == 2,
      'merge: a timeout counts as caught, a mutant on a line whose tests fail anyway is not tried')
    t(d['unrun'] == [{'id': 'M5'}], 'merge lists the faults on lines no test runs (11-08: they become kill cards too)')
    us = 'LIMIT = 3\n\n\ndef f(a):\n    return a < LIMIT\n\n\ndef selftest():\n    assert f(1) == (1 < 2)\n'
    um = mutants(us, list(range(1, 11)))
    kept = useful(um, us)
    t(kept and all(m['line'] == 5 for m in kept) and any(m['line'] in (1, 9) for m in um),
      'gen leaves out faults in a selftest and in a module constant: they never become a card (%s)' % sorted({m['line'] for m in um}))
    # STMT-COMPILE (11-10): the small compile gives the whole file's answer, a nonlocal binding and a lambda included
    pl = ('def run(xs):\n    total = 0.0\n    seen = 1\n\n    def add(v):\n        nonlocal total\n        total += v\n\n'
          '    for x in xs:\n        if x:\n            continue\n        add(x)\n    return lambda: total\n')
    pm = mutants(pl, list(range(1, 14)))
    sp = stmt_spans(pl)
    raw = {(m['line'], m['op']) for m in pm}
    t(all(_compiles(pl, m, sp) == _ok(apply_mutant(pl, m)) for m in pm)
      and _compiles(pl, {'line': 2, 'col': 4, 'from': 'total = 0.0', 'to': 'pass', 'text': 'total = 0.0'}, sp) is False
      and _compiles(pl, {'line': 3, 'col': 4, 'from': 'seen = 1', 'to': 'pass', 'text': 'seen = 1'}, sp) is True
      and _compiles(pl, {'line': 13, 'col': 4, 'from': 'return ', 'to': 'return None and ', 'text': 'return lambda: total'}, sp) is False
      and (11, 'BRK') in raw and (2, 'DEL') not in raw,
      'the statement compile drops a deleted nonlocal binding and `None and lambda`, and keeps break/continue in a loop')
    print('G2_MUTANTS SELFTEST: %d of %d' % (n[1], n[0]))
    return 0 if n[0] == n[1] else 1


def skip_files(argv):
    """every file after each --skip up to the next flag: `--skip a b c` and `--skip a --skip b` both skip all of them
    (11-05: `--skip a b c` once kept only a, and batch 6 came out equal to batch 2)"""
    out, on = [], False
    for x in argv:
        if x.startswith('--'):
            on = x == '--skip'
        elif on:
            out.append(x)
    return out


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['gen']:
        n = int(argv[argv.index('--max') + 1]) if '--max' in argv else MAX
        out = argv[argv.index('--out') + 1] if '--out' in argv else LIST
        skip = skip_files(argv)
        target = argv[argv.index('--target') + 1] if '--target' in argv else TARGET
        lines = parse_lines(argv[argv.index('--lines') + 1]) if '--lines' in argv else None
        tests = argv[argv.index('--tests') + 1].split(',') if '--tests' in argv else None
        gen(n, out, skip=skip, target=target, lines=lines, tests=tests)
        return 0
    if argv[:1] == ['merge'] and len(argv) > 1:
        out = argv[argv.index('--out') + 1] if '--out' in argv else RESULT
        merge(argv[1], out)
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
