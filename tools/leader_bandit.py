#!/usr/bin/env python3
"""leader_bandit.py - Thompson sampling over the fleet's seat models (engine, 2026-10-30; the free fleet's SI000035 methods 1, 2 and 4).

The seat roster is a fixed list, picked by hand from noisy yields (useful tasks per 100 seat-minutes, 0 to 13, few samples for most models).
A model's useful tasks arrive at a rate per seat-minute, so useful ~ Poisson(rate x minutes). The rates of all models share one Gamma prior
(empirical Bayes: fitted to the pooled models by moments), the posterior of each model is Gamma(a0 + useful, b0 + minutes), and a draw of
every posterior says how often each model is the best: that share, smoothed by a floor, is the model's proposed share of the seats. A model
with little data keeps a wide posterior and so keeps a share (it is explored), a model that is clearly worse loses its seats.

    python tools/leader_bandit.py              the proposal from the newest GAUGE.jsonl snapshot: model, seats now, seats proposed, P(best)
    python tools/leader_bandit.py --selftest

Advice only: nothing here edits a roster. The leader applies a change, benches it and reads gauge --diff later. The seats of a provider
cannot all move at once (a key's daily cap is shared), so --per-provider caps the proposed seats of one provider at its seats now + 25 %.
"""
import json
import math
import os
import random
import sys

HOME = os.path.expanduser('~/B4L/agents/engine')
GAUGE = os.path.join(HOME, 'GAUGE.jsonl')
FLOOR = 0.02            # every model with data keeps at least this share of the P(best) mass (exploration)
MIN_SEATS_SHARE = 0.0


def prior(models):
    """(a0, b0): the Gamma prior of a rate per seat-minute fitted by moments to the models with at least 60 seat-minutes (strength capped at
    300 seat-minutes so a new model is not drowned by the prior); a fleet-wide fallback when fewer than three models qualify"""
    rates = [m['useful'] / m['minutes'] for m in models if m.get('minutes', 0) >= 60]
    if len(rates) < 3:
        return 1.0, 100.0
    mean = sum(rates) / len(rates)
    var = sum((x - mean) ** 2 for x in rates) / (len(rates) - 1)
    if mean <= 0 or var <= 0:
        return 1.0, 1.0 / max(mean, 1e-3)
    b0 = min(mean / var, 300.0)
    return mean * b0, b0


def gamma_draw(rng, shape, rate):
    return rng.gammavariate(shape, 1.0 / rate)


def p_best(models, draws=4000, seed=7):
    """{key: share of draws in which the model has the highest sampled rate}"""
    rng = random.Random(seed)
    a0, b0 = prior(models)
    wins = {m['key']: 0 for m in models}
    for _ in range(draws):
        best, bv = None, -1.0
        for m in models:
            v = gamma_draw(rng, a0 + m['useful'], b0 + m['minutes'])
            if v > bv:
                best, bv = m['key'], v
        wins[best] += 1
    return {k: w / draws for k, w in wins.items()}


def propose(models, total_seats=None, draws=4000, per_provider_cap=0.25):
    """one row per model: seats now, P(best), proposed seats (largest-remainder rounding of the floored share), the posterior mean yield per
    100 seat-minutes and its 90 % interval. Models with no minutes are left out."""
    models = [m for m in models if (m.get('minutes') or 0) > 0]
    if not models:
        return []
    now_sum = sum(m.get('seats') or 0 for m in models) or 1
    total = total_seats if total_seats is not None else now_sum
    models = [dict(m, seats=int(round((m.get('seats') or 0) * total / now_sum))) for m in models]      # seats now, scaled to the roster's total
    pb = p_best(models, draws)
    w = {k: FLOOR / len(pb) + (1 - FLOOR) * v for k, v in pb.items()}
    s = sum(w.values())
    raw = {k: total * v / s for k, v in w.items()}
    seats = {k: int(math.floor(v)) for k, v in raw.items()}
    for k in sorted(raw, key=lambda k: raw[k] - seats[k], reverse=True)[:total - sum(seats.values())]:
        seats[k] += 1
    prov = {}
    for m in models:
        prov.setdefault(m['provider'], []).append(m)
    spare = 0
    for p, ms in prov.items():                         # a provider's seats may grow by a quarter at most per step (its keys' caps are shared)
        now = sum(m.get('seats') or 0 for m in ms)
        cap = int(math.ceil(now * (1 + per_provider_cap)))
        extra = sum(seats[m['key']] for m in ms) - cap
        for m in sorted(ms, key=lambda m: pb[m['key']]):
            if extra <= 0:
                break
            cut = min(extra, seats[m['key']])
            seats[m['key']] -= cut
            extra -= cut
            spare += cut
    for k in sorted(pb, key=lambda k: -pb[k]):         # the seats the caps held back go to the next models by P(best), within their own caps
        for _ in range(spare):
            m = next((x for x in models if x['key'] == k), None)
            cap = int(math.ceil(sum((y.get('seats') or 0) for y in prov[m['provider']]) * (1 + per_provider_cap)))
            if sum(seats[y['key']] for y in prov[m['provider']]) < cap:
                seats[k] += 1
                spare -= 1
                break
    a0, b0 = prior(models)
    rng = random.Random(11)
    out = []
    for m in models:
        d = sorted(100.0 * gamma_draw(rng, a0 + m['useful'], b0 + m['minutes']) for _ in range(400))
        out.append({'key': m['key'], 'provider': m['provider'], 'model': m['model'], 'seats_now': m.get('seats') or 0, 'seats_proposed': seats[m['key']],
                    'p_best': round(pb[m['key']], 3), 'yield_mean': round(sum(d) / len(d), 1), 'yield_lo': round(d[20], 1), 'yield_hi': round(d[379], 1),
                    'minutes': round(m['minutes'])})
    return sorted(out, key=lambda r: -r['p_best'])


def newest_models(path=None):
    rows = [json.loads(x) for x in open(path or GAUGE, encoding='utf-8').read().splitlines() if x.strip()]
    snap = rows[-1]
    out = []
    for k, v in snap['models'].items():
        prov, _, model = k.partition('|')
        out.append({'key': k, 'provider': prov, 'model': model, 'seats': v.get('seats') or 0, 'useful': v.get('useful') or 0,
                    'minutes': v.get('minutes') or 0.0})
    return out, snap['at']


def selftest():
    ms = [{'key': 'a', 'provider': 'p', 'model': 'a', 'seats': 10, 'useful': 120, 'minutes': 1000.0},       # 12 per 100 min, plenty of data
          {'key': 'b', 'provider': 'p', 'model': 'b', 'seats': 10, 'useful': 20, 'minutes': 1000.0},        # 2 per 100 min, plenty of data
          {'key': 'c', 'provider': 'q', 'model': 'c', 'seats': 10, 'useful': 3, 'minutes': 20.0},           # 15 per 100 min but only 20 minutes
          {'key': 'd', 'provider': 'q', 'model': 'd', 'seats': 10, 'useful': 40, 'minutes': 1000.0}]
    pb = p_best(ms, 3000)
    assert abs(sum(pb.values()) - 1.0) < 1e-9 and pb['a'] > 0.5 and pb['b'] < 0.02, pb
    assert pb['c'] > pb['b'], pb                                   # a thin sample keeps a chance: it is explored
    rows = propose(ms, 40, 3000)
    assert sum(r['seats_proposed'] for r in rows) <= 40 and rows[0]['key'] == 'a', rows
    pa = {r['key']: r for r in rows}
    assert pa['a']['seats_proposed'] + pa['b']['seats_proposed'] <= 25      # p holds 20 seats now: at most +25 % = 25 for a and b together
    assert pa['a']['seats_proposed'] > pa['b']['seats_proposed']
    assert pa['b']['yield_lo'] < pa['b']['yield_mean'] < pa['b']['yield_hi']
    assert propose([], 10) == [] and propose([{'key': 'z', 'provider': 'p', 'model': 'z', 'seats': 1, 'useful': 0, 'minutes': 0.0}], 1) == []
    a0, b0 = prior(ms)
    assert a0 > 0 and b0 > 0
    print('LEADER_BANDIT SELFTEST: 9 of 9')
    return 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    models, at = newest_models()
    rows = propose(models)
    print('SEAT BANDIT on the snapshot of %s (advice only; yields are useful tasks per 100 seat-minutes, 90 %% interval)' % at)
    for r in rows:
        mark = '' if r['seats_now'] == r['seats_proposed'] else ' <- %+d' % (r['seats_proposed'] - r['seats_now'])
        print('%-58s seats %3d -> %3d  P(best) %.3f  yield %5.1f [%5.1f, %5.1f]  %5d min%s' % (
            (r['provider'] + '|' + r['model'])[:58], r['seats_now'], r['seats_proposed'], r['p_best'], r['yield_mean'], r['yield_lo'], r['yield_hi'], r['minutes'], mark))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
