"""skill_ci.py - does a strategy BEAT its baseline, or is the edge noise? (STUDY-SYNTH feed-math-1129, fact 38,
arXiv 2509.26468.)

The fact: forecasting and strategy comparisons are usually reported as one number (a win rate, a mean return, an IC) with
no interval, so noise reads as skill. The source's procedure is a principled aggregation with bootstrapped confidence
intervals and a skill score, and it is exactly what our own backtests lack: every claim here that "the indicator is
better" is a single number with nothing around it.

This tool compares a strategy to its baseline PER PERIOD, the only honest pairing: it reports the mean EDGE, a percentile
bootstrap interval of that edge, a one-sided bootstrap p (the share of resamples whose edge is <= 0), the win rate, and a
scale-free skill score (the edge divided by the baseline's own average absolute move). `beats` is the verdict: the whole
interval above zero.

    python tools/skill_ci.py --strategy s.json --baseline b.json [--boots 2000] [--seed 0] [--alpha 0.05] [--json]
    python tools/skill_ci.py --selftest

Exit: 0 the edge's interval is above zero (it beats), 2 measured and it does not (a VETO on the claim), 3 an input is not
readable. Pure stdlib, a seeded RNG, so the same input answers the same numbers on every machine.

SKILL-CI-BLOCK (t_2612031351345352c7, 12-03): the per-period edges of two strategies run on ONE market path are
serially dependent while positions are held (the production reader is tools/recent_hunt.py, RECENT-GATE: D = R - L
per paired day), and the iid single-value draw pretended otherwise: measured on AR(1) plants, 600 trials per cell,
it read 12.2-15.7% false beats at rho 0.5 and 22.7-27.7% at rho 0.8 against a 6% bar. A moving-block PERCENTILE
fixes the draw but not the length: measured on the rho 0.8 n 60 plant its sd read 0.235 against the true SE 0.387,
and the gap GREW with the block length (the block resample cuts the between-block correlation the mean keeps).
So the interval and the one-sided p are now the STUDENTISED t of the block variance - n_eff = n / L independent
days with L from the series' own lag-correlation run (floor n ** (1 / 3) AND sqrt(n), cap n / 2: the same estimator
family the gate uses), SE = sd / sqrt(n_eff), df = n_eff - 1, and the exact Student tail shared verbatim with
studies/stage2_ab (HOLDS-BOOT-FIX). The worst zero-edge cell then reads 1.65% over 2000 trials; a clear-edge plant
still beats. bootstrap_ci still resamples MOVING BLOCKS (the shape of studies/stage2_ab.block_boot_means) for its
generic stat callers, block=1 reproducing the old iid draw there value for value. CLI, exit codes, JSON keys and
seeded determinism are unchanged (the analytic path draws nothing, so same input answers same numbers every seed).

VERIFY-FIX (t_2612031658007fb1ef, 12-03): six CODEX plants on the landed estimator, all pinned in
tools/test_skill_ci.py (red on c936ea9dbdc1, green here): a custom stat on nonnumeric values crashed in the block
estimator; an oversized block reported beats=True WITH p_le_zero=1.0; /n (biased) variance understated SE and
shipped a constructed 5% plant; finite 1e200 edges raised OverflowError; 1e-200 dust underflowed to a FALSE BEAT
p 0.0; and the critical-value bisection capped at 1e6, so alpha 1e-8 got a CI ~60x too narrow. The answers:
numeric-safe block fallback, L clamped to n // 2, df = FLOOR(n_eff) - 1 with no votes meaning no evidence
(beats False, p None for a gain / 1.0 for a loss), scale-free UNBIASED sd, and a 1e12 cap that vetoes instead of
claiming. The 2000-trial zero-edge sweep was re-run after (worst cell measured on the branch, never above the
pre-fix 2.20%).
"""
import argparse
import json
import math
import random
import sys

EXIT_OK, EXIT_VETO, EXIT_UNREADABLE = 0, 2, 3
BOOTS = 2000


class InputError(ValueError):
    """the pair is not measurable: main answers exit 2"""


class Unreadable(InputError):
    """a file is missing or not numbers: main answers exit 3"""


def _num(v):
    try:
        x = float(v)
    except (TypeError, ValueError, OverflowError):
        return None
    return x if math.isfinite(x) else None


def edges(strategy, baseline):
    """the per-period differences strategy - baseline; a PAIRED comparison needs the same length and finite numbers"""
    s, b = list(strategy), list(baseline)
    if len(s) != len(b):
        raise InputError('the two series hold %d and %d periods: an edge is a PAIRED difference' % (len(s), len(b)))
    if not s:
        raise InputError('no period to compare')
    out = []
    for i, (x, y) in enumerate(zip(s, b)):
        fx, fy = _num(x), _num(y)
        if fx is None or fy is None:
            raise InputError('period %d is not a finite pair (%r, %r)' % (i, x, y))
        out.append(fx - fy)
    return out


def _mean(xs):
    return sum(xs) / len(xs)


def _betacf(a, b, x):
    """the continued fraction of the incomplete beta integral (Numerical Recipes betacf, hand-rolled: no scipy in this repo)."""
    import math
    MAXIT, EPS, FPMIN = 200, 3e-9, 1e-30
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, dd = 1.0, 1.0 - qab * x / qap
    if abs(dd) < FPMIN:
        dd = FPMIN
    dd = 1.0 / dd
    h = dd
    for m in range(1, MAXIT + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        dd = 1.0 + aa * dd
        if abs(dd) < FPMIN:
            dd = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        dd = 1.0 / dd
        h *= dd * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        dd = 1.0 + aa * dd
        if abs(dd) < FPMIN:
            dd = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        dd = 1.0 / dd
        de = dd * c
        h *= de
        if abs(de - 1.0) < EPS:
            break
    return h


def _t_sf(t, df):
    """the ONE-SIDED upper tail of Student's t: P(T_df > t) = 0.5 * I_x(df/2, 1/2), x = df / (df + t^2), and for t < 0
    it is 1 - that (a negative mean is a FAIL, never a pass). Unit-checked against tables: (2.060,25)=0.025,
    (1.734,20)=0.050, (4.303,2)=0.025, (1.833,9)=0.050, (2.132,15)=0.025, (0,5)=0.5, (-2.06,25)=0.975.
    Verbatim from studies/stage2_ab.py (HOLDS-BOOT-FIX), so the two gates share one tested tail."""
    import math
    if math.isnan(t) or math.isnan(df):
        return 1.0          # a NaN statistic is never a pass (AUDIT-FIX #22)
    if df <= 0:
        return 1.0
    x = df / (df + t * t)
    if x <= 0.0:
        ib = 0.0                                              # t = +/-inf: I_0(df/2,1/2) = 0, so t>0 gives p 0.0, t<0 gives 1.0
    elif x >= 1.0:
        ib = 1.0                                              # t == 0: I_1(df/2,1/2) = 1, so P = 0.5
    else:
        a, b = df / 2.0, 0.5
        front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x))
        if x < (a + 1.0) / (a + b + 2.0):
            ib = front * _betacf(a, b, x) / a
        else:
            ib = 1.0 - front * _betacf(b, a, 1.0 - x) / b
    ab = 0.5 * ib
    return ab if t >= 0 else 1.0 - ab


def _t_crit(quant, df):
    """the critical t whose upper tail is 1 - quant (bisection on the exact _t_sf, so no table: quant .975 reads
    df 1 -> 12.706, df 5 -> 2.571, df 30 -> 2.042). VERIFY-FIX (t_2612031658007fb1ef, CODEX plant 6): the bracket
    used to stop doubling at 1e6, so a tail deeper than that (alpha 1e-8 needs 6.37e7 at df 1) got the cap value -
    a critical value BELOW the true quantile, i.e. a CI too narrow exactly where the gate claims certainty. The cap
    is 1e12 (quantile ~3e11 at alpha 1e-12, df 1); if the tail is still deeper, the bisection sits at the cap, the
    CI goes hugely wide, and the tool vetoes instead of beating."""
    target = 1.0 - quant
    lo, hi = 0.0, 1.0
    while _t_sf(hi, df) > target and hi < 1e12:
        hi *= 2.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if _t_sf(mid, df) > target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _block_len(xs):
    """the moving-block length: 1 + 2 * the positive initial run of the lag correlations (the estimator
    studies/stage2_ab.overlap_p uses for the gate's own accounts, capped at lag n // 3), floored by the n ** (1 / 3)
    rule of thumb AND by sqrt(n) (SKILL-CI-BLOCK, t_2612031351345352c7: the floor is what sets the honest n_eff
    for the studentised t at short series - theory needs (1+rho)/(1-rho) ~= 9 for rho 0.8, sqrt(60) = 8 lands
    there), capped at n // 2. VERIFY-FIX (t_2612031658007fb1ef, CODEX plants 4/5 kin): the sums run over
    deviations NORMALIZED by their max abs value - the ratios are scale-free, so +/-1e200 series neither overflow
    the squares nor lose the correlations of +/-1e-200 ones; numeric values only (callers check)."""
    n = len(xs)
    if n == 0:
        return 1
    m = math.fsum(xs) / n
    dev = [x - m for x in xs]
    sc = max((abs(d) for d in dev), default=0.0)
    s = 0.0
    if sc > 0.0:
        nd = [d / sc for d in dev]
        var = math.fsum(d * d for d in nd)
        for k in range(1, n // 3 + 1):
            num = math.fsum(nd[i] * nd[i + k] for i in range(n - k))
            if num <= 0.0:
                break
            s += num / var
    floor = max(2, math.ceil(n ** (1.0 / 3.0)), math.ceil(math.sqrt(n)))
    return max(1, min(max(int(round(1.0 + 2.0 * s)), floor), n // 2 or 1))


def _iid_draw(xs, rng):
    """the OLD one-value-at-a-time resample, one rng.randrange per element (what block=1 asks for)"""
    n = len(xs)
    return [xs[rng.randrange(n)] for _ in range(n)]


def _block_draw(xs, block, rng):
    """one moving-block resample: ceil(n / b) blocks of b consecutive values starting anywhere in the series, drawn
    with replacement and cut to n (the shape of studies/stage2_ab.block_boot_means, non-circular; block=1 selects the
    iid draw, so a caller that KNOWS its values are independent keeps the old answer)"""
    n = len(xs)
    b = max(1, min(int(block), n // 2 or 1))
    if b == 1:
        return _iid_draw(xs, rng)
    out = []
    for _ in range(-(-n // b)):
        st = rng.randrange(n - b + 1)
        out.extend(xs[st:st + b])
    return out[:n]


def _all_numeric(xs):
    """True when every value can take the arithmetic the lag/blocked math needs"""
    seen = False
    for v in xs:
        seen = True
        try:
            x = float(v)
        except (TypeError, ValueError, OverflowError):
            return False
        if not math.isfinite(x):
            return False
    return seen


def bootstrap_ci(values, stat=_mean, n_boot=BOOTS, seed=0, alpha=0.05, block=None):
    """(low, high): the percentile bootstrap interval of `stat` over MOVING-BLOCK resamples of values (a seeded RNG).
    block=None takes the series' own length (SKILL-CI-BLOCK); block=1 resamples iid like the old tool did, for a
    caller whose values are genuinely independent (short iid windows, the test pins). VERIFY-FIX
    (t_2612031658007fb1ef, CODEX plant 1): a custom stat may legitimately run on NONnumeric values - the auto block
    length then cannot read the series and falls back to the rule-of-thumb floor instead of crashing in the sum, and
    a stat that ANSWERS nonnumeric gets (None, None), not a sort TypeError and not a fake numeric interval; the same
    shape covers n_boot=0."""
    xs = list(values)
    if not xs:
        return None, None
    n = len(xs)
    rng = random.Random(seed)
    if block is not None:
        b = int(block)
    elif _all_numeric(xs):
        b = _block_len(xs)
    else:
        floor = max(2, math.ceil(n ** (1.0 / 3.0)), math.ceil(math.sqrt(n)))
        b = max(1, min(floor, n // 2 or 1))
    stats = []
    for _ in range(int(n_boot)):
        stats.append(stat(_block_draw(xs, b, rng)))
    if not stats or not _all_numeric(stats):
        return None, None
    # VERIFY-FIX(t_2612031729102a1593, CODEX-CONFIRM on 57d86286): _all_numeric CONVERTS (float('2') is fine), so a
    # stat answering numeric-looking strings passed validation and stats.sort() then crashed comparing str to int.
    # The interval is numbers by contract: sort the converted values, never the raw answers.
    stats = sorted(float(v) for v in stats)
    lo = stats[max(0, int(alpha / 2.0 * len(stats)))]
    hi = stats[min(len(stats) - 1, int((1.0 - alpha / 2.0) * len(stats)))]
    return lo, hi


def skill_ci(strategy, baseline, n_boot=BOOTS, seed=0, alpha=0.05, block=None):
    """{n, edge, edge_ci, p_le_zero, win_rate, skill, beats}: the paired edge of a strategy over its baseline.
    SKILL-CI-BLOCK: a moving-block PERCENTILE is provably too narrow at gate lengths (measured on the zero-edge
    AR(1) plant rho 0.8 n 60: bootstrap sd 0.235 against the true SE 0.387, and the gap GREW with the block
    length - the block resample cuts the between-block correlation the mean actually keeps), so the interval and
    the one-sided p are the STUDENTISED t of the block variance - the same shape studies/stage2_ab.overlap_p
    landed in HOLDS-BOOT-FIX: L from the lag run (floored, and clamped to n // 2), SE = sd / sqrt(n_eff) with the
    UNBIASED sd (/(n - 1)) and n_eff = n / L, df = FLOOR(n_eff) - 1 (whole block votes only - the VERIFY-FIX
    doctrine that fractional credit is leniency), p_le_zero = P(T_df <= -m/SE) exactly. The sd is taken
    scale-free (deviations normalized by their max abs), so finite inputs of ANY magnitude answer a number
    instead of OverflowError or an underflowed zero (VERIFY-FIX t_2612031658007fb1ef, CODEX plants 2-5: block=60
    reported beats=True with p 1.0; /n understated SE and shipped the [-0.741, 1.259]*30 plant; 1e200 crashed;
    1e-200 underflowed to a FALSE BEAT p 0.0). No complete block vote (df <= 0) is NO EVIDENCE: beats False,
    p None for a gain, 1.0 for a loss, edge_ci [None, None] - beats and p can never disagree. Deterministic by
    construction: same input, same answer, every seed (n_boot/seed stay accepted so the CLI and the importers do
    not move). block=1 reads df = n - 1."""
    e = edges(strategy, baseline)
    b = [float(v) for v in baseline]
    n = len(e)
    m = math.fsum(e) / n
    L = int(block) if block else _block_len(e)
    L = max(1, min(L, n // 2 or 1))
    n_eff = n / float(L)
    df = int(math.floor(n_eff)) - 1
    dev = [x - m for x in e]
    sc = max(abs(d) for d in dev)
    ci = None
    if df <= 0:
        # whole votes exhausted: no interval exists to claim - a definite loss still reads 1.0, never None.
        p_le = 1.0 if m <= 0.0 else None
    elif sc == 0.0:
        ci = (m, m)
        p_le = 0.0 if m > 0.0 else 1.0
    else:
        sd = sc * math.sqrt(math.fsum((d / sc) ** 2 for d in dev) / (n - 1))
        se = sd / math.sqrt(n_eff)
        if se == 0.0 or not math.isfinite(se):
            # the magnitude reached float64's dust or ceiling (plants 4/5 family): the ratio math cannot answer an
            # interval here, so the read is no evidence, never a beat and never a ZeroDivisionError.
            p_le = 1.0 if m <= 0.0 else None
        else:
            tc = _t_crit(1.0 - alpha / 2.0, df)
            lo, hi = m - tc * se, m + tc * se
            ci = (lo, hi) if (math.isfinite(lo) and math.isfinite(hi)) else None
            p_le = _t_sf(m / se, df)
    scale = math.fsum(abs(x) for x in b) / n
    return {'n': n, 'edge': round(m, 8),
            'edge_ci': [round(ci[0], 8), round(ci[1], 8)] if ci is not None else [None, None],
            'p_le_zero': None if p_le is None else round(p_le, 4),
            'win_rate': round(sum(1 for x in e if x > 0) / float(n), 4),
            'skill': round(m / scale, 6) if scale else None, 'beats': ci is not None and ci[0] > 0.0}


def load_values(path):
    """[floats] from a JSON list, a {'values': [...]} wrapper, or one number per line"""
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            text = f.read()
    except OSError as e:
        raise Unreadable('cannot read %s (%s)' % (path, e.strerror or e))
    if not text.strip():
        raise Unreadable('%s is empty' % path)
    try:
        doc = json.loads(text)
    except ValueError:
        values = []
        for ln in text.splitlines():
            if ln.strip():
                x = _num(ln.strip())
                if x is None:
                    raise Unreadable('%s is not a list of numbers' % path)
                values.append(x)
        return values
    if isinstance(doc, dict):
        doc = doc.get('values')
    if isinstance(doc, bool):
        raise Unreadable('%s does not hold a list of numbers' % path)
    if isinstance(doc, (int, float)):
        x = _num(doc)
        if x is None:
            raise Unreadable('%s does not hold a list of numbers' % path)
        return [x]
    if not isinstance(doc, list):
        raise Unreadable('%s does not hold a list of numbers' % path)
    out = []
    for v in doc:
        if isinstance(v, bool):
            raise Unreadable('%s does not hold a list of numbers' % path)
        x = _num(v)
        if x is None:
            raise Unreadable('%s does not hold a list of numbers' % path)
        out.append(x)
    return out


def selftest():
    """the plants: an identical pair has no edge, a constant edge is certain, a noisy null is not a win, and the same seed
    answers the same interval"""
    ok = []

    def check(cond, what):
        assert cond, what
        ok.append(what)

    same = [0.01, -0.02, 0.03, 0.0] * 25
    st = skill_ci(same, same, n_boot=200)
    check(st['edge'] == 0.0 and st['edge_ci'] == [0.0, 0.0] and st['beats'] is False and st['skill'] == 0.0,
          'PLANT-1: a strategy identical to its baseline has no edge')
    edge = [0.01] * 100
    zero = [0.0] * 100
    st = skill_ci(edge, zero, n_boot=200)
    check(st['beats'] is True and st['edge'] == 0.01 and st['p_le_zero'] == 0.0,
          'PLANT-2: a constant edge beats with certainty')
    check(st['skill'] is None, 'PLANT-3: a baseline that never moves has no scale, so no skill score')
    rng = random.Random(7)
    noisy_s = [rng.gauss(0.0002, 0.01) for _ in range(200)]
    noisy_b = [rng.gauss(0.0, 0.01) for _ in range(200)]
    st = skill_ci(noisy_s, noisy_b, n_boot=300)
    check(st['beats'] is False and st['edge_ci'][0] < 0 < st['edge_ci'][1],
          'PLANT-4: a small edge inside the noise is not a win')
    a = bootstrap_ci([1.0, 2.0, 3.0, 4.0], n_boot=100, seed=3)
    b = bootstrap_ci([1.0, 2.0, 3.0, 4.0], n_boot=100, seed=3)
    check(a == b and a[0] <= 2.5 <= a[1], 'PLANT-5: the same seed answers the same interval, and it covers the mean')
    try:
        edges([1.0], [1.0, 2.0])
        raise AssertionError('a mismatched pair must be refused')
    except InputError:
        pass
    check(True, 'PLANT-6: an unpaired comparison is refused, not truncated')
    # the six CODEX plants of VERIFY-FIX (t_2612031658007fb1ef) run inside the tool itself:
    st = skill_ci([1.0], [0.0])
    check(st['beats'] is False and st['p_le_zero'] is None and st['edge_ci'] == [None, None],
          'PLANT-7: one period is no block vote - no evidence, never a beat')
    st = skill_ci([1.0, 1.000001] * 30, [0.0] * 60, block=60)
    check(not (st['beats'] and st['p_le_zero'] is not None and st['p_le_zero'] >= 0.5),
          'PLANT-8: beats and p never disagree, whatever the block')
    st = skill_ci([-0.741, 1.259] * 30, [0.0] * 60, block=1)
    check(st['beats'] is False, 'PLANT-9: the unbiased SE refuses the plant that /n shipped')
    st = skill_ci([1e200, -1e200] * 30, [0.0] * 60, block=1)
    check(st['beats'] is False and st['p_le_zero'] == 0.5, 'PLANT-10: +/-1e200 answers a number, not an OverflowError')
    st = skill_ci([1e-200, -9e-201] * 30, [0.0] * 60, block=1)
    check(st['beats'] is False and st['p_le_zero'] > 0.05, 'PLANT-11: arithmetic dust vetoes, it is not a false beat')
    check(_t_crit(1.0 - 0.5e-8, 1) > 1e7, 'PLANT-12: the critical value reaches the deep tail, not the old 1e6 cap')
    _calls = iter([1, '2'])
    _mix = bootstrap_ci([1, 2, 3, 4], stat=lambda xs: next(_calls), n_boot=2)
    check(_mix == (1.0, 2.0), 'PLANT-13: numeric-looking string answers sort as numbers, no str/int crash')
    print('skill_ci selftest: %d plants passed' % len(ok))
    return 0


def render(st, out=None):
    """the human line. VERIFY-FIX (t_2612031658007fb1ef): edge_ci and p_le_zero answer None honestly when the
    series holds no complete block vote - a dash, not a crash"""
    out = out or sys.stdout
    lo, hi = st.get('edge_ci') or [None, None]
    ci = '[%+.6f, %+.6f]' % (lo, hi) if lo is not None and hi is not None else '[-]'
    p = 'n/a' if st['p_le_zero'] is None else '%.4f' % st['p_le_zero']
    print('n %d: edge %+.6f per period, block-t interval %s, p(edge <= 0) = %s'
          % (st['n'], st['edge'], ci, p), file=out)
    print('win rate %.1f %%, skill %s' % (100.0 * st['win_rate'], 'n/a' if st['skill'] is None else '%+.4f' % st['skill']),
          file=out)
    print('%s: %s' % ('BEATS' if st['beats'] else 'VETO ', 'the interval is above zero' if st['beats']
                      else 'the edge is not separable from zero - report it as noise'), file=out)


def main(argv=None):
    ap = argparse.ArgumentParser(description='a strategy\'s paired edge over a baseline, with a bootstrap interval and a '
                                             'skill score')
    ap.add_argument('--strategy', default='', help='per-period returns of the strategy (JSON list)')
    ap.add_argument('--baseline', default='', help='the same periods of the baseline (JSON list, same length)')
    ap.add_argument('--boots', type=int, default=BOOTS)
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--alpha', type=float, default=0.05)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not (a.strategy and a.baseline):
        ap.error('--strategy and --baseline go together')
        return EXIT_VETO
    try:
        s, b = load_values(a.strategy), load_values(a.baseline)
    except Unreadable as e:
        print('skill_ci: %s' % e)
        return EXIT_UNREADABLE
    except InputError as e:
        print('skill_ci: %s' % e)
        return EXIT_VETO
    try:
        st = skill_ci(s, b, a.boots, a.seed, a.alpha)
    except InputError as e:
        print('skill_ci: %s' % e)
        return EXIT_VETO
    if a.json:
        print(json.dumps(st, sort_keys=True, allow_nan=False))
    else:
        render(st)
    return EXIT_OK if st['beats'] else EXIT_VETO


if __name__ == '__main__':
    sys.exit(main())
