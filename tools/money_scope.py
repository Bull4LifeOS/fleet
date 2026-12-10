"""MONEY-SCOPE (11-11, engine): which lines of a fault-hunt file are money code.

The admin, 11-11: "narrow it down ... if it is importent and not junk you should finsh it". A sample of the engine
file's 1,812 surviving faults: 1,307 sit in run_backtest (take-profit compares, order sizes, band bounds), 118 in
plot_equity and print_report (chart axes, labels, the printed summary). A chart label nobody trades on is not a fault
worth a card. OFF_MONEY names the functions per file that never touch a trade; their lines get no new faults
(card_supply.gen), no kill card (engine_cards.add_kills) and no place in the meter (fleet_goal_feed).

The rule is by function name, read from the file's own source, so it follows the code when lines move."""
import ast
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# per file: functions that draw or print only (no trade, no size, no price), and whether the `if __name__` block is off
OFF_MONEY = {
    'engines/bull4life_backtest_alt_v1.py': {'funcs': ('print_report', 'plot_equity'), 'main': True},
}

# GOAL-S2 (11-12): the MONEY PATH - the directories whose code can place, size or price an order. A kill card is made
# only for a fault there (engine_cards.kill_gate): tools/ and studies/ are the fleet's own plumbing and card supply, and a
# card for one of them spends a seat that a money fault needs (197 kill cards landed, 0 measured use, 11-12).
MONEY_DIRS = ('engines', 'portfolio_sim')
# MONEY-REMEASURE (engine 11-13 09:25Z): the goal's own money_path (fleet_goal_feed) lists studies/stage2_ab.py among its
# seven money files - the stage-2 A/B planner that sizes and dispatches the live arms - but this scope answered only for the
# two directories, so kill_gate cut its past-3 faults ('not on the money path') and the route made 0 cards for it.
MONEY_FILES = ('studies/stage2_ab.py',)


def money_path(target):
    """True when the file is on the money path (engines/, portfolio_sim/), by its repo-relative path"""
    t = str(target or '').replace('\\', '/')
    while t.startswith('./'):
        t = t[2:]
    return t in MONEY_FILES or any(t == d or t.startswith(d + '/') for d in MONEY_DIRS)

_CACHE = {}


def off_lines(target, src=None, root=ROOT):
    """the line numbers of target that are not money code (empty for a file with no OFF_MONEY entry)"""
    spec = OFF_MONEY.get(target)
    if not spec:
        return frozenset()
    if src is None:
        try:
            src = open(os.path.join(root, *target.split('/')), encoding='utf-8', errors='replace').read()
        except OSError:
            return frozenset()
    src = src.replace('\r\n', '\n')
    key = (target, hash(src))
    if key in _CACHE:
        return _CACHE[key]
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return frozenset()
    out = set()
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name in spec['funcs']:
            start = min([d.lineno for d in n.decorator_list] + [n.lineno])
            out.update(range(start, n.end_lineno + 1))
        elif spec.get('main') and isinstance(n, ast.If) and 'name' in ast.dump(n.test) and '__main__' in ast.dump(n.test):
            out.update(range(n.lineno, n.end_lineno + 1))
    _CACHE[key] = frozenset(out)
    return _CACHE[key]


def is_money(target, line, src=None, root=ROOT):
    return int(line) not in off_lines(target, src, root)


def money_spec(target, n_lines, src=None, root=ROOT):
    """g2_mutants --lines spec for lines 1..n_lines with the off-money lines left out ('1-7615,7912-7913')"""
    off = off_lines(target, src, root)
    parts, a = [], None
    for i in range(1, n_lines + 2):
        on = i <= n_lines and i not in off
        if on and a is None:
            a = i
        elif not on and a is not None:
            parts.append('%d-%d' % (a, i - 1) if i - 1 > a else str(a))
            a = None
    return ','.join(parts)


def selftest():
    ok = [0, 0]

    def t(c, what):
        ok[0] += 1
        ok[1] += bool(c)
        print('%s %s' % ('ok  ' if c else 'FAIL', what))
    src = ('def run(a):\n'          # 1
           '    return a < 2\n'     # 2
           '\n'                     # 3
           'def plot_equity(e):\n'  # 4
           '    ax.set(e)\n'        # 5
           '\n'                     # 6
           'def print_report(e):\n'  # 7
           '    print(e)\n'         # 8
           "if __name__ == '__main__':\n"  # 9
           '    run(1)\n')          # 10
    tg = 'engines/bull4life_backtest_alt_v1.py'
    off = off_lines(tg, src)
    t(off == {4, 5, 7, 8, 9, 10}, 'the chart, the report and the __main__ block are off money: %s' % sorted(off))
    t(is_money(tg, 2, src) and not is_money(tg, 5, src), 'a trade compare is money, an axis call is not')
    t(money_spec(tg, 10, src) == '1-3,6', 'the gen spec keeps only money lines: %s' % money_spec(tg, 10, src))
    t(off_lines('tools/other.py', src) == frozenset() and money_spec('tools/other.py', 3, src) == '1-3',
      'a file with no entry is money in full')
    t(off_lines(tg, 'def (:\n') == frozenset(), 'a source that does not parse cuts nothing')
    real = off_lines(tg)
    t(len(real) > 200 and not (set(range(1100, 1110)) & real), 'the real engine: %d lines off, run_backtest not among them' % len(real))
    print('money_scope selftest %d/%d' % (ok[1], ok[0]))
    return 0 if ok[0] == ok[1] else 1


if __name__ == '__main__':
    if sys.argv[1:2] == ['--selftest']:
        sys.exit(selftest())
    t = sys.argv[1] if len(sys.argv) > 1 else 'engines/bull4life_backtest_alt_v1.py'
    print('%s: %d lines off money' % (t, len(off_lines(t))))
