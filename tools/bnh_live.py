"""BNH-LIVE: a survival-harness run of one shipped cfg -> the gate's arm log (one period per curve step). (forge 12-02)

The settings the bot runs are WT configs (`kind: wt`, 80+ settings keys), and the engine that replays a WT config is
the survival harness with its `--curve-days N` account path (`studies/multistart_survival.py`), not the sweep runner
behind `tools/bnh_series.py` (`sweep_core.build_cfg` takes the 16 sweep knobs, never a WT settings dict). So a LIVE
arm's per-period series comes from the run's own equity curve, and `tools/bnh_gate.py` still derives the coin's
buy-and-hold from the same candles: this file is the join, nothing else.

A period is one step of the curve (the day's own return of the account), the same one-day period bnh_series cuts from
its banked individuals, so a live arm and a banked arm land in one `--arms-dir` and the gate scores them the same way.

Three doors: `--store/--key/--tag/--catalog` writes the catalog the harness reads for one shipped cfg, `--run/--out`
turns the harness' output into the gate's arm logs, `--selftest` proves both (the plants are the row's own: a cfg that
holds the coin row for row must be VETOED).
"""
import argparse
import datetime as dt
import io
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import bnh_series as B                                    # its arm-log writer: one shape for both tools
import bnh_gate as G                                      # the verdicts come from the gate, never from this file


class InputError(ValueError):
    """a run this tool will not turn into a series: refused, never answered with a guessed one"""


def _num(x):
    try:
        f = float(x)
    except (TypeError, ValueError, OverflowError):    # 10**400 overflows float(): not a number, not a crash
        return None
    return f if math.isfinite(f) else None


def _shown(x, cap=60):
    """a value as short text for a refusal line

    CODEX-VERIFY 19:07 on aa2b4ee2: `%r` of a huge int raises ValueError under Python's int-to-str limit
    (10**5000), so the refusal itself crashed; this never does."""
    try:
        s = repr(x)
    except (ValueError, OverflowError, RecursionError):     # a 10000-deep nest recurses in repr too
        return '<%s, too large to print>' % type(x).__name__
    return s if len(s) <= cap else s[:cap - 3] + '...'


def read_run(path):
    """{'asset','tf','mode','label': [...rows]} from one multi-start output of the survival harness

    The harness writes `multistart_<tag>.json`: `{tag, asset, tf, mode, arms: {<arm label>: [row]}, ...}` and each row
    carries `start` (the account's start moment) and `curve` (`[[day offset, equity, low], ...]`)."""
    try:
        with io.open(path, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError) as e:
        raise InputError('cannot read the run %s: %s' % (path, e))
    arms = d.get('arms') if isinstance(d, dict) else None
    if not isinstance(arms, dict) or not any(isinstance(v, list) and v for v in arms.values()):
        raise InputError('the run %s carries no usable arm rows (no `arms`, or every arm ran no start)' % (path,))
    for k in ('asset', 'tf', 'mode'):
        if not d.get(k):
            raise InputError('the run %s carries no %s' % (path, k))
    out = dict(d)                                     # the documented shape: each arm label beside asset/tf/mode
    for lab, rows in arms.items():                    # ('arms' itself is kept: switch_off and write_run read it)
        out.setdefault(lab, rows)
    return out


def start_of(row, path=''):
    """the account's start moment as an aware UTC datetime; a run that does not say is refused"""
    raw = row.get('start')
    if not raw:
        raise InputError('a row of %s carries no `start`: its day offsets have no anchor' % (path,))
    return G.parse_ts(raw)


def periods_of(row, path=''):
    """[(entry_ms, exit_ms, ret)] - one period per curve step, the account's own fraction over that span

    The day offsets come from the curve itself, so `--curve-days 7` gives 7-day periods and `1` gives days.
    RUIN FIRST (engine 12-02, CODEX-VERIFY 13:51 on 541ee6e0): a span whose END equity is not positive is the whole
    stake gone, a -100 % period - not a skipped one, or a liquidated arm would drop exactly the period that ruined it
    and could pass. Our arms do liquidate (the bank's best xrp/9m_tight replay ends at 0.0031x, worst day -94.9 %).
    A span that STARTS at or below 0 is skipped: a dead account has no stake left to lose, so no return can be measured
    on it. Every point must be [day, equity, ...] and every point is checked, the LAST one included (PHONE-REVIEW
    14:22 on t_2612021252541eb68c: the loop stopped one short, so a malformed last point crashed instead of being
    refused; CODEX-VERIFY 18:55 on dc1e0005: a length check alone let `["bad", 0]` through to float()). The DAY must be
    a finite number that is a real date, because it becomes the entry stamp: nan, inf, 10**400 and a day past the
    calendar are refused by name (CODEX-VERIFY 18:59 on 0d0f02a9: a non-finite day passed and 10**400 escaped as
    OverflowError). The equity must merely be a number: nan or inf is SKIPPED, never turned into a return."""
    curve = row.get('curve') or []
    if len(curve) < 2:
        raise InputError('a row of %s carries %d curve points: no period can be cut' % (path, len(curve)))
    start = start_of(row, path)
    for i in range(len(curve)):
        if not isinstance(curve[i], (list, tuple)) or len(curve[i]) < 2:
            raise InputError('the curve point %d of %s is not [day, equity, ...]' % (i, path))
        day = _num(curve[i][0])                           # the day must be a finite number: it becomes the entry stamp
        if day is None:
            raise InputError('the curve point %d of %s has no finite day (%s)' % (i, path, _shown(curve[i][0])))
        try:
            start + dt.timedelta(days=day)                # and it has to be a real date, not just a number
        except (OverflowError, ValueError):
            raise InputError('the curve point %d of %s has a day outside the calendar (%s)'
                             % (i, path, _shown(curve[i][0])))
        try:                                              # the equity only has to be a number; nan/inf is skipped below
            float(curve[i][1])
        except (TypeError, ValueError, OverflowError):
            raise InputError('the curve point %d of %s is not two numbers (%s, %s)'
                             % (i, path, _shown(curve[i][0]), _shown(curve[i][1])))
    out = []
    for i in range(len(curve) - 1):
        a, b = _num(curve[i][1]), _num(curve[i + 1][1])
        if a is None or b is None or a <= 0:
            continue
        t_in = start + dt.timedelta(days=float(curve[i][0]))
        t_out = start + dt.timedelta(days=float(curve[i + 1][0]))
        ret = -1.0 if b <= 0 else b / a - 1.0
        out.append((int(t_in.timestamp() * 1000), int(t_out.timestamp() * 1000), ret))
    return out


def arm_name(asset, tf, mode, label):
    """`<coin>_<tf>m_<mode>_<label>`: the gate reads the first two fields of a folder name, bnh_series writes three"""
    tf = str(tf).strip()
    tfx = tf if tf.endswith('m') else tf + 'm'
    lab = ''.join(c for c in str(label or 'live').lower() if c.isalnum() or c in '-_') or 'live'
    coin = ''.join(c for c in str(asset or '').lower() if c.isalnum() or c == '-')   # field 1 is the coin: no '_' in it
    mod = ''.join(c for c in str(mode or '').lower() if c.isalnum() or c in '-_')
    return '%s_%s_%s_%s' % (coin, tfx, mod, lab)


def write_run(path, out, label=None, log=print, taken=None):
    """every arm of one run written into its own folder; [(arm, periods)] back, refusals printed not invented

    `taken` is the set of arm names this CLI call has already written: two --run files of the same base name (or two
    arms of one run) would otherwise land on one folder and the second would silently overwrite the first's log
    (CODEX-VERIFY 13:51, point 4), so the later one is written under a numbered name and says so. An arm whose curve
    yields NO period is refused by name before anything is written - it used to crash on `per[-1]` after the log was
    already on disk (CODEX-VERIFY 13:51, point 2)."""
    d = read_run(path)
    wrote = []
    arms = d.get('arms') or {}
    if not arms:
        log('  REFUSED  %s carries no arm' % (os.path.basename(path),))
        return wrote
    for arm_label, rows in sorted(arms.items()):
        if not rows:
            log('  REFUSED  %s arm %s ran no start (the harness skipped it)' % (os.path.basename(path), arm_label))
            continue
        for n, row in enumerate(rows):
            name = arm_name(d['asset'], d['tf'], d['mode'], label or arm_label)
            if len(rows) > 1:
                name += '_%d' % (n + 1)
            try:
                per = periods_of(row, path)
            except InputError as e:
                log('  REFUSED  %s: %s' % (name, e))
                continue
            if not per:
                log('  REFUSED  %s: its %d curve points cut no period (the account is at 0 from the start)'
                    % (name, len(row.get('curve') or [])))
                continue
            if taken is not None:
                base, k = name, 2
                while name in taken:
                    name = '%s_%d' % (base, k)
                    k += 1
                if name != base:
                    log('  note     %s is written as %s: this call already wrote that name' % (base, name))
                taken.add(name)
            log_path = os.path.join(out, name, B.ARM_LOG)
            B.write_arm_log(log_path, per)
            days = (per[-1][1] - per[0][0]) / 86400000.0

            def day(ms):
                return dt.datetime.fromtimestamp(ms / 1000.0, dt.timezone.utc).strftime('%Y-%m-%d')

            ruins = sum(1 for _, _, r in per if r <= -1.0)
            log('  %-24s %5d periods over %6.0f days  %s .. %s%s' % (
                name, len(per), days, day(per[0][0]), day(per[-1][1]),
                '' if not ruins else '  RUINED %d' % ruins))
            wrote.append((name, log_path, len(per)))
    return wrote


def catalog_of(store, key, tag):
    """{tag: cfg} for one store snapshot's store_key, in the shape the survival harness' --catalog takes

    `store` is a ship store folder (its `bc_after.json` holds `configs[<store_key>]`); the harness reads a catalog as
    `{'tags': {<label>: {'tf': .., 'settings': {..}}}}`, so the shipped cfg is the tag and the label is the caller's.
    A key the snapshot does not carry is REFUSED with the keys it does carry, never a guessed neighbour."""
    path = os.path.join(store, 'bc_after.json')
    try:
        with io.open(path, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError) as e:
        raise InputError('cannot read the store snapshot %s: %s' % (path, e))
    cfgs = (d or {}).get('configs') or {}
    if key not in cfgs:
        near = [k for k in sorted(cfgs) if key.split('_')[0] in k][:8]
        raise InputError('the snapshot %s carries no `%s` (it carries %d configs%s)' % (
            path, key, len(cfgs), '' if not near else '; %s...' % ', '.join(near)))
    e = dict(cfgs[key])
    e['tag'] = tag
    e.setdefault('name', key)
    if not e.get('tf'):
        raise InputError('the cfg `%s` of %s carries no tf' % (key, path))
    return {tag: e}


def write_catalog(store, key, tag, out):
    """write {tag: cfg} where the survival harness' --catalog reads it; the tag back"""
    cat = catalog_of(store, key, tag)
    parent = os.path.dirname(os.path.abspath(out))
    try:                                                    # AUDIT-FIX +1 (t_26120409475932001f): the read side refuses an OSError by name
        if parent and not os.path.isdir(parent):
            os.makedirs(parent)
        with io.open(out, 'w', encoding='utf-8') as f:
            json.dump({'tags': cat}, f, ensure_ascii=False, default=str)
    except OSError as e:
        raise InputError('cannot write the catalog %s: %s' % (out, e))
    e = cat[tag]
    return tag, e.get('tf'), len(e.get('settings') or {})


def selftest():
    """PLANT-1 a cfg that holds the coin's path row for row is VETOED (the row's own plant);
    PLANT-2 a path that beats the hold by 1 pp a day passes; PLANT-3 a run with no curve or no start is refused;
    PLANT-4 the curve's own day offsets cut the period (7-day steps are 7-day periods);
    PLANT-5 a span that ends at 0 is a -100 % period (ruin first), only the span leaving 0 is dropped;
    PLANT-6 the log this tool writes is the gate's own shape;
    PLANT-7 a curve that runs past its candles is refused, never scored against a stale close;
    PLANT-8 a curve that ends at 0 makes the arm FAIL, never pass on the periods before the ruin;
    PLANT-9 an arm that cuts no period is refused by name, never crashed on;
    PLANT-10 a malformed LAST point is refused (the phone review's finding);
    PLANT-11 two runs that generate one arm name both survive, the second under a numbered name."""
    import tempfile
    ok, done = 0, 0

    def check(cond, what):
        nonlocal ok, done
        done += 1
        if not cond:
            raise AssertionError('BNH_LIVE SELFTEST FAILED: ' + what)
        ok += 1

    step = 0.0048                                              # 100 -> 121.4 over 41 days, a made-up close path
    t0 = dt.datetime(2024, 1, 1, tzinfo=dt.timezone.utc)
    closes = [100.0 * (1.0 + step) ** i for i in range(61)]
    d = tempfile.mkdtemp(prefix='bnhlive_')
    try:
        candles = os.path.join(d, 'xrp_9m_2024-01-01_current.csv')
        with io.open(candles, 'w', encoding='utf-8', newline='') as f:
            f.write('ts,open,high,low,close,volume\n')
            for i, c in enumerate(closes):
                t = (t0 + dt.timedelta(days=i)).isoformat()
                f.write('%s,%.6f,%.6f,%.6f,%.6f,1\n' % (t, c, c, c, c))
        cl = G.load_closes(candles)
        check(cl.at(t0)[0] == closes[0], 'PLANT-0: the fixture reads back its own first close')

        made = [0]

        def run(curve, step_days=1.0, start='2024-01-01T00:00:00Z', asset='xrp', tf=9, mode='tight'):
            made[0] += 1
            p = os.path.join(d, 'run_%d.json' % (made[0],))
            with io.open(p, 'w', encoding='utf-8') as f:
                json.dump({'tag': 'T', 'asset': asset, 'tf': tf, 'mode': mode,
                           'arms': {'LIVE': [{'start': start if start is not None else '',
                                              'curve': [[i * step_days, eq, eq] for i, eq in enumerate(curve)]}]}}, f)
            return p

        out = os.path.join(d, 'arms')
        # PLANT-1: the cfg holds the coin, row for row -> edge 0, vetoed
        wrote = write_run(run(closes), out, log=lambda *a: None)
        check(len(wrote) == 1 and wrote[0][2] == len(closes) - 1,
              'PLANT-1: %d periods cut from %d points' % (wrote[0][2] if wrote else -1, len(closes)))
        st = G.gate_arm(wrote[0][1], cl)
        check(st['status'] == 'vetoed', 'PLANT-1: a path that holds the coin is vetoed (got %r)' % (st['status'],))
        check(st['edge'] == 0.0 and st['beats'] is False,
              'PLANT-1: its edge is 0 and its interval spans 0 (edge %r)' % (st.get('edge'),))
        # PLANT-2: +1 pp a day over the hold -> passed
        beat = [c * (1.01 ** i) for i, c in enumerate(closes)]
        wrote = write_run(run(beat), out, log=lambda *a: None)
        st = G.gate_arm(wrote[0][1], cl)
        check(st['status'] == 'passed' and st['n'] == len(closes) - 1,
              'PLANT-2: +1 pp a day passes with every period kept (n=%r)' % (st.get('n'),))
        check(abs(st['edge'] - 0.01 * (1.0 + step)) < 1e-9,
              'PLANT-2: the edge is the given 1 pp a day, compounded on the hold (edge %r)' % (st.get('edge'),))
        # PLANT-3: no curve, no start -> refused (printed, never invented), and no arm folder written
        never = os.path.join(d, 'never')
        for bad, why, word in ((run([closes[0]]), 'one point', 'curve points'), (run(closes, start=None), 'no start', 'start')):
            with io.open(bad, encoding='utf-8') as f:
                row = json.load(f)['arms']['LIVE'][0]
            try:
                periods_of(row, bad)
                check(False, 'PLANT-3: %s must be refused by periods_of' % (why,))
            except InputError as e:
                check(word in str(e), 'PLANT-3: the refusal says why (%s)' % (e,))
            check(write_run(bad, never, log=lambda *a: None) == [], 'PLANT-3b: %s carries no arm' % (why,))
        check(not os.path.isdir(never), 'PLANT-3c: a refused run writes no arm folder')
        # PLANT-4: the curve's own offsets cut the period
        wrote = write_run(run(closes, step_days=7.0), os.path.join(d, 'arms7'), log=lambda *a: None)
        log_path = wrote[0][1]
        with io.open(log_path, encoding='utf-8') as f:
            rows = [r.split(',') for r in f.read().split()[1:]]
        check(rows and all(int(b) - int(a) == 7 * 86400000 for a, b, _ in rows),
              'PLANT-4: a 7-day curve step is a 7-day period')
        # PLANT-5: a span that ends at 0 is the whole stake (-100 %); only the span LEAVING 0 is dropped
        hole = list(closes)
        hole[10] = 0.0
        wrote = write_run(run(hole), os.path.join(d, 'armshole'), log=lambda *a: None)
        check(wrote[0][2] == len(closes) - 2,
              'PLANT-5: a zero point costs only the span that leaves it (got %d periods, wanted %d)'
              % (wrote[0][2], len(closes) - 2))
        with io.open(wrote[0][1], encoding='utf-8') as f:
            hole_rows = [r.split(',') for r in f.read().split()[1:]]
        check(sum(1 for r in hole_rows if float(r[2]) == -1.0) == 1,
              'PLANT-5b: the span into the zero is one -100 %% period')
        check(all(float(r[2]) > -1.0 for r in hole_rows if float(r[2]) != -1.0),
              'PLANT-5c: no invented ruin on the spans that touch nothing')
        # PLANT-6: the log is the gate's shape - int epoch ms in, the gate's own reader agrees
        first = rows[0] if rows else []
        check(len(first) == 3 and first[0].isdigit() and len(first[0]) >= 13,
              'PLANT-6: entry_ts is epoch ms (%r)' % (first[:1],))
        check(G.parse_ts(first[0]).timestamp() == int(first[0]) / 1000.0, 'PLANT-6b: the gate parses that stamp')
        # PLANT-7: a curve past its candles is refused
        beyond = [closes[-1]] * 40
        wrote = write_run(run(closes + beyond), os.path.join(d, 'armsbeyond'), log=lambda *a: None)
        st = G.gate_arm(wrote[0][1], cl)
        check(st['status'] == 'refused' and 'stale' in str(st['why']),
              'PLANT-7: a period with no candle behind it is refused, never scored (got %r)' % (st['status'],))
        # PLANT-8: a curve that ends at 0 is a liquidated arm and it FAILS - never a pass on the periods before ruin
        ruin = list(closes)
        ruin[-1] = 0.0
        wrote = write_run(run(ruin), os.path.join(d, 'armsruin'), log=lambda *a: None)
        check(len(wrote) == 1, 'PLANT-8: a liquidated curve still writes its arm (%d)' % (len(wrote),))
        st = G.gate_arm(wrote[0][1], cl)
        check(st['status'] != 'passed' and st.get('beats') is False,
              'PLANT-8: an arm that ends at 0 must not pass (got %r)' % (st['status'],))
        with io.open(wrote[0][1], encoding='utf-8') as f:
            ruin_rows = [r.split(',') for r in f.read().split()[1:]]
        check(ruin_rows and float(ruin_rows[-1][2]) == -1.0,
              'PLANT-8b: the last period is the -100 %% ruin (%r)' % (ruin_rows[-1:] or None,))
        # PLANT-9: an arm whose curve cuts no period is refused by name, never crashed on
        dead = run([0.0, 0.0, 0.0])
        said = []
        check(write_run(dead, os.path.join(d, 'armsdead'), log=said.append) == [],
              'PLANT-9: a dead curve writes no arm')
        check(any('cut no period' in s for s in said), 'PLANT-9b: and it says why by name (%r)' % (said,))
        # PLANT-10: a malformed LAST point is refused, not crashed on (the phone review's finding)
        bad = run(closes)
        with io.open(bad, encoding='utf-8') as f:
            rowd = json.load(f)
        rowd['arms']['LIVE'][0]['curve'].append([])             # a last point that is not [day, equity, ...]
        with io.open(bad, 'w', encoding='utf-8') as f:
            json.dump(rowd, f)
        try:
            periods_of(rowd['arms']['LIVE'][0], bad)
            check(False, 'PLANT-10: a malformed last point must be refused')
        except InputError as e:
            check('curve point' in str(e), 'PLANT-10: the refusal names the point (%s)' % (e,))
        # PLANT-11: two runs that generate one arm name both survive
        taken = set()
        one = write_run(run(closes), os.path.join(d, 'armssame'), log=lambda *a: None, taken=taken)
        two = write_run(run(closes), os.path.join(d, 'armssame'), log=lambda *a: None, taken=taken)
        check(len(one) == 1 and len(two) == 1 and one[0][0] != two[0][0],
              'PLANT-11: the second run gets its own name (%r vs %r)' % (one[0][0], two[0][0]))
        check(os.path.isfile(two[0][1]), 'PLANT-11b: and its log is on disk beside the first')
    finally:
        for root, dirs, files in os.walk(d, topdown=False):
            for name in files:
                os.remove(os.path.join(root, name))
            for name in dirs:
                os.rmdir(os.path.join(root, name))
        os.rmdir(d)
    print('BNH_LIVE SELFTEST: %d of %d' % (ok, done))


def main(argv=None):
    ap = argparse.ArgumentParser(description='BNH-LIVE: a survival-harness run of a shipped cfg in the gate\'s periods')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--run', action='append', default=[], help='one multistart_<tag>.json of the survival harness')
    ap.add_argument('--out', help='the folder the arm folders are written into')
    ap.add_argument('--label', help='the arm name\'s last field (default: the run\'s own arm label, lowercased)')
    ap.add_argument('--store', help='with --key: a ship store folder, its bc_after.json holding the cfg the bot runs')
    ap.add_argument('--key', help='with --store: the store_key of that cfg')
    ap.add_argument('--tag', help='with --store: the label the catalog gives it (e.g. XRP9mT_C@ship)')
    ap.add_argument('--catalog', help='with --store: where to write the catalog the harness\' --catalog reads')
    a = ap.parse_args(argv)
    if a.selftest:
        selftest()
        return 0
    if a.store or a.key or a.catalog or a.tag:
        if not (a.store and a.key and a.tag and a.catalog):
            print('BNH-LIVE: --prep wants --store, --key, --tag and --catalog', file=sys.stderr)
            return 3
        try:
            tag, tf, keys = write_catalog(a.store, a.key, a.tag, a.catalog)
        except InputError as e:
            print('BNH-LIVE: REFUSED  %s' % (e,))
            return 2
        print('BNH-LIVE: %s -> %s  tf %s, %d settings keys' % (a.store, a.catalog, tf, keys))
        return 0
    if not a.run or not a.out:
        print('BNH-LIVE: give --run (a harness output) and --out (the arms folder)', file=sys.stderr)
        return 3
    if os.path.exists(a.out) and not os.path.isdir(a.out):
        print('BNH-LIVE: REFUSED --out %s is not a folder' % (a.out,), file=sys.stderr)
        return 3
    try:
        os.makedirs(a.out, exist_ok=True)
    except OSError as e:
        print('BNH-LIVE: REFUSED --out %s: %s' % (a.out, e), file=sys.stderr)
        return 3
    print('BNH-LIVE: a live cfg\'s own equity path, cut into the gate\'s periods')
    print('  the coin\'s buy-and-hold is NOT supplied here: tools/bnh_gate.py derives it from the same candles')
    wrote = []
    taken = set()                                               # two --run files may generate one arm name: keep both
    for path in a.run:
        try:
            wrote += write_run(path, a.out, a.label, taken=taken)
        except InputError as e:
            print('  REFUSED  %s' % (e,))
    if not wrote:
        print('BNH-LIVE: no run carried a series; nothing was written')
        return 2
    print('BNH-LIVE: %d arm(s) written under %s' % (len(wrote), a.out))
    return 0


if __name__ == '__main__':
    sys.exit(main())
