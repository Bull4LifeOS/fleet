"""BNH-SERIES: replay a banked hunter arm on the real candles and write its per-period series.

Row t_261202092141fcc358 (BNH-BASELINE).  A banked arm is a row of
strategies/sweep/<coin>/<tf>_<mode>/optimizer/results.csv: it carries the sweep family's full individual (the settings
sweep_core.build_cfg reads) and the score the optimizer gave it.  What the bank does NOT carry is a per-period series -
hoff.csv, hunter_seed_persist.csv and hunter/hof.csv are header-only on this laptop (measured 12-02: 213 of 213 hof.csv
files hold no row but one, and 36 of the ~200 dirs hold results.csv rows) - so tools/bnh_gate.py has nothing to read.

This tool makes that series exist: it builds each individual's cfg, runs liquidity_sweep_test/sweep_core.run_backtest
on the coin's own candle file, and cuts the resulting equity path into fixed bar spans (one day of bars by default),
written in the shape the gate reads:

    <out>/<coin>_<tf>_<mode>_<n>/arm_log.csv      entry_ts,exit_ts,ret

`ret` is the arm's OWN equity change over the span as a fraction (0.02 = +2 %).  The coin's buy-and-hold over the same
spans is not supplied here at all: the gate derives it from the same candles, so the pairing cannot be faked.

WHY IT REPLAYS `optimizer/results.csv`: that file is the run's own record of the individuals it scored, settings and
score both, so a row IS a complete individual of the sweep family (the wavetrend family's build_cfg is a different one
and its 40+ params do not exist here - do not mix the two).

READ-ONLY: the candles and the bank are read where they live (the engine checkout); nothing is copied or linked.  A dir
with no banked individual (no results.csv, or a header-only one) is refused by name, never silently skipped.

    py -X utf8 -B tools/bnh_series.py --arm ada/9m_wide --top 20 --out <a tmp folder>
    python tools/bnh_gate.py --arms-dir <that folder> --candles-dir <engine>/candles --cut <the fresh block's start>

exit 0 wrote at least one arm's series, 3 nothing was written (no banked individual in every name given), 2 a bad
argument (an --arm that is not <coin>/<tf>_<mode>).
"""
import argparse
import csv
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # the engine checkout this tool sits in
SETTINGS = ('wt_n1', 'wt_n4', 'sp3_hi', 'tp_pct', 'order_usd_t0', 'max_adds', 'limit_offset_pct',
            'cooldown_bars', 'set_off_pct', 'ss_off_pct', 'set_mult', 'ss_mult')
ARM_LOG = 'arm_log.csv'


def arm_dir(bank, rel):
    """the folder of one banked coin/tf/mode arm"""
    return os.path.join(bank, rel.replace('/', os.sep), 'optimizer')


def arms_of(results_csv, top):
    """[(score, {setting: float})] - the banked individuals of one coin/tf dir, best score first

    A file with no row, no `score` column or an unreadable score is an empty answer, never an invented arm."""
    if not os.path.isfile(results_csv):
        return []
    with open(results_csv, encoding='utf-8') as f:
        rows = [r for r in csv.DictReader(f) if (r.get('score') or '').strip()]
    good = []
    for r in rows:
        try:
            good.append((float(r['score']), r))
        except (TypeError, ValueError):
            continue
    good.sort(key=lambda t: t[0], reverse=True)
    out = []
    for score, r in good[:top]:
        p = {}
        for k in SETTINGS:
            v = (r.get(k) or '').strip()
            if v:
                try:
                    p[k] = float(v)
                except ValueError:
                    pass
        out.append((score, p))
    return out


def bar_minutes(tf):
    """'9m' -> 9, '1440m' -> 1440, '3m' -> 3"""
    digits = ''.join(c for c in str(tf) if c.isdigit())
    return int(digits) if digits else 0


def periods(eq_ts, eq_value, tf, bars_per_period=None):
    """[(entry_ts, exit_ts, ret)] - the equity path in fixed bar spans, the arm's fraction per span

    One period is one day of bars unless `bars_per_period` says otherwise (9m -> 160 bars).
    RUIN FIRST (engine 12-02, the same rule as bnh_live.periods_of after forge's 12e79dd6): a span whose END equity is
    not positive is the whole stake gone - a -1.0 period, never a skipped one, or a liquidated arm would drop exactly
    the span that ruined it and could pass. A span whose START equity is not a positive finite number is SKIPPED (a dead
    account has no stake left to lose), and so is a span whose end is missing or not finite: no reading is not a ruin."""
    minutes = bar_minutes(tf)
    if bars_per_period is None:
        if not minutes:
            raise ValueError('cannot cut periods for timeframe %r' % (tf,))
        bars_per_period = max(1, int(round(1440.0 / minutes)))
    ts = [_ms(t) for t in eq_ts]
    out = []
    i = 0
    while i + bars_per_period < len(ts):
        a, b = _num(eq_value[i]), _num(eq_value[i + bars_per_period])
        if a is not None and a > 0 and b is not None:
            out.append((ts[i], ts[i + bars_per_period], -1.0 if b <= 0 else b / a - 1.0))
        i += bars_per_period
    return out


def _ms(t):
    """a bar stamp as epoch ms: run_backtest hands back an int, a pandas index hands back a Timestamp"""
    v = getattr(t, 'value', None)
    if v is not None:                                            # Timestamp: ns since epoch
        return int(v // 10 ** 6)
    return int(t)


def _num(x):
    try:
        f = float(x)
    except (TypeError, ValueError):
        return None
    return f if math.isfinite(f) else None


def write_arm_log(path, per):
    """write one arm's periods in the gate's shape; returns the folder written"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['entry_ts', 'exit_ts', 'ret'])
        for a, b, r in per:
            w.writerow([int(a), int(b), round(float(r), 8)])
    return os.path.dirname(path)


def engine(root=None):
    """the sweep's own modules, imported only when an arm is actually replayed (tests never compile numba)"""
    root = root or ROOT
    for p in (root, os.path.join(root, 'liquidity_sweep_test'), os.path.join(root, 'tools')):
        if p not in sys.path:
            sys.path.insert(0, p)
    import sweep_runner as R                                     # noqa: E402
    return R, R.S


def frame_refusal(df, coin, tf):
    """'' when the candle frame can be backed on, else the one line that says why it is refused

    sweep_runner.load_df answers None when no candle file for the coin/timeframe is where it looked (measured 12-02:
    btc, pbtc, xag's 9m/26m and bnb's 6m/9m/26m have no file on this laptop), so an arm cannot be replayed and its
    series is NOT invented from another coin's tape."""
    if df is None:
        return 'REFUSED  %s/%s has no candle file where sweep_runner.load_df looks' % (coin, tf)
    return ''


def one(R, S, rel, p, n, out, bars, df):
    """one banked individual replayed: its series written, (arm name, periods, trades, bars) back"""
    coin, tf_mode = rel.split('/')
    tf, mode = tf_mode.split('_')
    R._set_space_mode(mode)
    R._b4l_set_order_max(tf)
    cfg = S.build_cfg(p, tf=tf, asset=coin, mode=mode)
    eq, trades = S.run_backtest(df, cfg)
    per = periods(eq['ts'], eq['equity'], tf, bars)
    arm = '%s_%s_%s_%d' % (coin, tf, mode, n)
    write_arm_log(os.path.join(out, arm, ARM_LOG), per)
    return arm, len(per), len(trades), len(df)


def main(argv=None):
    ap = argparse.ArgumentParser(description='BNH-SERIES: a banked arm\'s per-period series, replayed on real candles')
    ap.add_argument('--arm', action='append', default=[], help='coin/tf_mode as the bank names it, e.g. ada/9m_wide')
    ap.add_argument('--bank', default=os.path.join(ROOT, 'strategies', 'sweep'), help='where strategies/sweep lives')
    ap.add_argument('--root', default=ROOT, help='the engine checkout the candles are read from (read-only)')
    ap.add_argument('--top', type=int, default=20, help='how many of its best-score individuals per arm dir')
    ap.add_argument('--bars', type=int, default=0, help='bars per period; 0 = one day of bars for the timeframe')
    ap.add_argument('--out', required=True, help='the folder the arm folders are written into')
    a = ap.parse_args(argv or sys.argv[1:])
    if a.top < 1:
        print('BNH-SERIES: --top must be at least 1')
        return 2
    todo = []
    for rel in a.arm:
        parts = rel.split('/')
        if (len(parts) != 2 or not parts[0] or '_' not in parts[1]
                or not bar_minutes(parts[1].split('_')[0])):
            print('BNH-SERIES: --arm wants <coin>/<tf>_<mode>, not %r' % (rel,))
            return 2
        todo.append(rel)
    if not todo:
        print('BNH-SERIES: name at least one --arm <coin>/<tf>_<mode>')
        return 2
    os.makedirs(a.out, exist_ok=True)
    R = S = None
    frame = {}
    wrote = 0
    t0 = time.time()
    print('BNH-SERIES: per-period series of banked arms, replayed on their own candles')
    print('  the coin\'s buy-and-hold is NOT supplied here: tools/bnh_gate.py derives it from the same candles')
    for rel in todo:
        d = arm_dir(a.bank, rel)
        arms = arms_of(os.path.join(d, 'results.csv'), a.top)
        if not arms:
            print('  REFUSED  %-16s no banked individual (%s)' % (rel, os.path.join(d, 'results.csv')))
            continue
        if R is None:
            R, S = engine(a.root)
        coin, tf_mode = rel.split('/')
        tf = tf_mode.split('_')[0]
        if (coin, tf) not in frame:
            frame[(coin, tf)] = R.load_df(coin, tf)                # the real candle file, read where it lives
        why = frame_refusal(frame[(coin, tf)], coin, tf)
        if why:
            print('  ' + why)
            continue
        for n, (score, p) in enumerate(arms, 1):
            arm, nper, ntr, nbar = one(R, S, rel, p, n, a.out, a.bars or None, frame[(coin, tf)])
            wrote += 1
            print('  %-24s score %9.3f  bars %7d  trades %6d  periods %5d  %s'
                  % (arm, score, nbar, ntr, nper, os.path.join(a.out, arm, ARM_LOG)))
    print('BNH-SERIES: %d arm(s) in %.1f s' % (wrote, time.time() - t0))
    return 0 if wrote else 3


if __name__ == '__main__':
    sys.exit(main())
