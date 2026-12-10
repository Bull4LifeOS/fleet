#!/usr/bin/env python3
"""leader_ab.py - an always-valid sequential test for paired differences (engine, 2026-10-30; free-fleet study SI000037 method 4, mSPRT).

A change of mine (a roster, a rule, a prompt, a loop gate) is judged on a stream of paired differences d_j = score_new - score_old
(per task pair, per time block, per start). Looking at the running p-value after every new pair and stopping when it dips under 0.05
inflates false positives with an ordinary t-test. The normal-mixture SPRT (Johari et al.) is valid at every look: with n differences,
mean m and variance s2, and a prior SD tau of the effect,

    Lambda_n = sqrt(s2 / (s2 + n tau^2)) * exp( n^2 tau^2 m^2 / (2 s2 (s2 + n tau^2)) )        p_n = min over k <= n of 1 / Lambda_k

and the change is called when p_n < alpha (the sign of m says better or worse). tau is the smallest effect worth acting on, so set it to
about a tenth of the old score.

    python tools/leader_ab.py D.json [--tau 0.5] [--alpha 0.05]    D.json = a list of paired differences, in the order they arrived
    python tools/leader_ab.py --selftest

The test needs s2 > 0 and at least 20 differences before it speaks. Nothing here edits anything.
"""
import json
import math
import random
import sys

MIN_N = 20        # measured: with the sample variance plugged in, 5 diffs called 8 % of null streams, 20 called 3.2 % (and still found a half-sd effect in a median of 33)


def step(n, mean, s2, tau):
    """Lambda for n differences with this mean and (sample) variance"""
    if n < MIN_N or s2 <= 0:
        return 1.0
    v = s2 + n * tau * tau
    z = n * n * tau * tau * mean * mean / (2.0 * s2 * v)
    return math.sqrt(s2 / v) * math.exp(min(z, 700.0))


def run(diffs, tau, alpha=0.05):
    """walk the differences in order; returns {'n', 'mean', 'p', 'call', 'stopped_at'}: call is 'better', 'worse' or 'open'; the p-value is
    the running minimum of 1 / Lambda (valid at every look)"""
    n, mean, m2, p, stop = 0, 0.0, 0.0, 1.0, None
    for d in diffs:
        n += 1
        delta = d - mean
        mean += delta / n
        m2 += delta * (d - mean)
        s2 = m2 / (n - 1) if n > 1 else 0.0
        p = min(p, 1.0 / max(step(n, mean, s2, tau), 1e-300))
        if stop is None and p < alpha:
            stop = n
            call = 'better' if mean > 0 else 'worse'
            return {'n': n, 'mean': mean, 'p': p, 'call': call, 'stopped_at': stop}
    return {'n': n, 'mean': mean, 'p': p, 'call': 'open', 'stopped_at': None}


def selftest():
    rng = random.Random(3)
    # no effect: peeking after every pair must call a change on at most about alpha of the streams (a t-test with peeking would call far more)
    calls = sum(run([rng.gauss(0, 1) for _ in range(200)], 0.3)['call'] != 'open' for _ in range(400))
    assert calls / 400 <= 0.05, calls
    # a real effect of half a standard deviation is called, and early
    runs = [run([rng.gauss(0.5, 1) for _ in range(400)], 0.3) for _ in range(100)]
    assert sum(r['call'] == 'better' for r in runs) >= 95 and sorted(r['n'] for r in runs)[50] < 150, runs[:2]
    # the sign: a loss is called worse
    assert run([rng.gauss(-0.6, 1) for _ in range(300)], 0.3)['call'] == 'worse'
    # too little data, and no variance, stay open
    assert run([1.0, -1.0, 1.0], 0.3)['call'] == 'open' and run([2.0] * 50, 0.3)['call'] == 'open'
    assert run([], 0.3) == {'n': 0, 'mean': 0.0, 'p': 1.0, 'call': 'open', 'stopped_at': None}
    print('LEADER_AB SELFTEST: 6 of 6')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if not argv:
        print(__doc__)
        return 2
    diffs = json.load(open(argv[0], encoding='utf-8'))
    tau = float(argv[argv.index('--tau') + 1]) if '--tau' in argv else 0.1 * (abs(sum(diffs) / len(diffs)) or 1.0)
    alpha = float(argv[argv.index('--alpha') + 1]) if '--alpha' in argv else 0.05
    r = run(diffs, tau, alpha)
    print(json.dumps(dict(r, tau=tau, alpha=alpha)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
