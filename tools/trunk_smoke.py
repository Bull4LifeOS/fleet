#!/usr/bin/env python3
"""trunk_smoke.py - R-06 (RELEASE-1209): the stage 2 trunk reads once before a land.

The live loop's stage 2 judges every arm against the TRUNK: studies/stage2_ab.py builds the trunk's env and
runs it on engines/bull4life_backtest_alt_v1.py. On 12-08 19:30Z-23:4xZ an AUDIT-FIX refusal in _wt_extra
refused the _hi split the trunk carried, so every trunk run raised and stage 2 judged nothing for 4 h
(fixed in 40fe02e9c). tools/land.py and tools/engine_autoland.py run this smoke on the landed tree first:
a change under engines/, the loop or tools/ that breaks the trunk read is refused at the gate, not found hours
later.

    python tools/trunk_smoke.py             exit 0 = the trunk read the frame and returned rows; 1 = it raised
    python tools/trunk_smoke.py --selftest  the plants: HEAD reads, and the pre-40fe02e9c engine is refused

The frame is built in-process (seeded, no candle files, no network), so the smoke runs in any clean worktree in
about a second. The judged one-sided split is replayed by its exact name: the exemption in _wt_extra is by
basename (WT-XL-ONE-SIDED), and that is the read that broke. The smoke also imports studies/stage2_ab.py and
tools/loop_v2.py from the landed tree: a stage-2 file that raises at import is the same class of break.
"""
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BARS = 420                                        # the engine's own tests read a 420-bar walk in 0.05 s
TRUNK = {'B4L_WT_N3': '4'}                        # loop_v2.FIRST_TRUNK: the repo's trunk when no live state answers
JUDGED = 'rs906431_m5_found_088d51_hi.csv'        # the split the live trunk carried on 12-08 (40fe02e9c)
ONE_SIDED = "_WT_XL_ONE_SIDED = frozenset({'rs906431_m5_found_088d51_hi.csv'})"


def frame(n=BARS, seed=7):
    """a seeded random walk: enough bars for the WT core, no files and no network."""
    import numpy as np
    import pandas as pd
    close = 100.0 * np.exp(np.cumsum(np.random.default_rng(seed).normal(0.0, 0.004, n)))
    open_ = np.r_[close[0], close[:-1]]
    idx = pd.date_range('2025-01-01', periods=n, freq='6min')
    return pd.DataFrame({'open': open_, 'high': np.maximum(open_, close) + 0.20,
                         'low': np.minimum(open_, close) - 0.20, 'close': close,
                         'volume': np.full(n, 1000.0)}, index=idx)


def cfg(E):
    """the engine's own test config: lengths the 420-bar walk can carry, so the trunk run is seconds, not minutes."""
    c = dict(E.CFG)
    c.update(n1=20, n2=1, n3=1, n4=20, start_usdt=2500.0, lot_size=1)
    return c


def split_fixture(df, folder):
    """the shape layer_values.split_hi_lo writes under the judged name: only the bars above 0.8 carry a rank."""
    import pandas as pd
    p = os.path.join(folder, JUDGED)
    pd.DataFrame({'ts': pd.Series(df.index[[1, 3, 5]]).astype(str), 'rank': [0.85, 0.95, 0.99]}).to_csv(p, index=False)
    return p


def read_trunk(E, df, env):
    """one stage-2 trunk read: the trunk's env set for the call only. Raises on the trunk's own refusal."""
    saved = {k: os.environ.get(k) for k in env}
    try:
        os.environ.update(env)
        eq, _trades = E.run_backtest(df, cfg(E))
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    if len(eq) != len(df):
        raise AssertionError('%d equity rows for %d bars' % (len(eq), len(df)))
    return len(eq)


def imports(tree):
    """the stage-2 files must at least import: studies/stage2_ab.py (the runner the loop sends) and tools/loop_v2.py (the
    loop). A raise at import in either is the class this gate is for; the read itself is the engine above. Imported by
    path, so the check runs against the LANDED tree and touches no live state."""
    old = list(sys.path)
    try:
        sys.path[:0] = [os.path.join(tree, 'tools'), os.path.join(tree, 'studies'),
                        os.path.join(tree, 'engines'), tree]
        for rel, name in (('studies/stage2_ab.py', 'trunk_smoke_stage2_ab'),
                          ('tools/loop_v2.py', 'trunk_smoke_loop_v2')):
            path = os.path.join(tree, rel)
            if not os.path.isfile(path):
                continue                               # an older tree without the file: nothing to import
            spec = importlib.util.spec_from_file_location(name, path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
    finally:
        sys.path[:] = old


def main(argv):
    if '--selftest' in argv:
        return selftest()
    sys.path[:0] = [os.path.join(ROOT, 'engines'), ROOT]
    import bull4life_backtest_alt_v1 as E
    df = frame()
    folder = tempfile.mkdtemp(prefix='b4l_trunk_smoke_')
    try:
        runs = [('repo trunk', dict(TRUNK)),
                ('judged one-sided split', dict(TRUNK, B4L_WT_XL=split_fixture(df, folder)))]
        for label, env in runs:
            try:
                read_trunk(E, df, env)
            except Exception as e:                     # noqa: BLE001 - the refusal is the answer, never a crash
                print('TRUNK SMOKE FAIL: %s: %s: %s' % (label, type(e).__name__, str(e)[:600]))
                return 1
        try:
            imports(ROOT)
        except Exception as e:                         # noqa: BLE001 - a stage-2 file that does not import is the break
            print('TRUNK SMOKE FAIL: stage 2 imports: %s: %s' % (type(e).__name__, str(e)[:600]))
            return 1
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    print('TRUNK SMOKE OK: %d read(s), %d rows each (%s), stage 2 imports'
          % (len(runs), len(df), ', '.join(r[0] for r in runs)))
    return 0


def selftest():
    """red first against the real regression: the same tree with the one-sided exemption removed must be refused."""
    n = ok = 0

    def plant(label, tree, want_ok):
        nonlocal n, ok
        n += 1
        p = subprocess.run([sys.executable, '-X', 'utf8', '-B', os.path.join(tree, 'tools', 'trunk_smoke.py')],
                           cwd=tree, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300)
        text = ((p.stdout or '') + (p.stderr or '')).strip()
        good = (p.returncode == 0) == want_ok and ('TRUNK SMOKE OK' in text if want_ok
                                                  else 'TRUNK SMOKE FAIL' in text and 'hi/lo split' in text)
        ok += good
        print('%s %s (%s)' % ('ok  ' if good else 'FAIL', label, text[-200:]))

    plant('the trunk reads at HEAD', ROOT, True)
    tree = tempfile.mkdtemp(prefix='b4l_trunk_smoke_pre_fix_')
    try:
        os.makedirs(os.path.join(tree, 'tools'))
        os.makedirs(os.path.join(tree, 'engines'))
        shutil.copy2(os.path.join(HERE, 'trunk_smoke.py'), os.path.join(tree, 'tools', 'trunk_smoke.py'))
        src = open(os.path.join(ROOT, 'engines', 'bull4life_backtest_alt_v1.py'), encoding='utf-8')
        with src:
            text = src.read()
        if ONE_SIDED not in text:
            n += 1
            print('FAIL the pre-40fe02e9c replay: the engine no longer carries %s' % ONE_SIDED)
        else:
            with open(os.path.join(tree, 'engines', 'bull4life_backtest_alt_v1.py'), 'w', encoding='utf-8') as f:
                f.write(text.replace(ONE_SIDED, '_WT_XL_ONE_SIDED = frozenset()'))
            plant('the pre-40fe02e9c engine is refused', tree, False)
    finally:
        shutil.rmtree(tree, ignore_errors=True)
    print('TRUNK SMOKE SELFTEST: %d of %d' % (ok, n))
    return 0 if ok == n else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
