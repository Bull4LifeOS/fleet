#!/usr/bin/env python3
"""seat_confidence.py - a calibrated P(pass) per (seat, row kind) from the board's own history (SEAT-CONFIDENCE,
row t_2612030342258e315a, fact 277; site's brief).

What it answers: given a seat and a row kind, how likely is this seat to land the row - as ONE number in [0, 1] that
`confidence_gate.decide` turns into act / review / escalate. The number is a Beta-Binomial posterior, never the seat's
own opinion of itself:

  * seat rate:      (passes + 0.5) / (n + 1)                     - Jeffreys prior, so no history = 0.5
  * a (seat, kind): (passes + SHRINK * seat_rate) / (n + SHRINK)  - the cell shrinks toward the seat's own rate,
                                                                   so one row cannot swing a kind
  * no history at all -> 0.5, which is BELOW act_at 0.80: a new seat is reviewed, never acted on.

The history is one JSON object per line: {"seat": ..., "kind": ..., "pass": 0|1, "at": ISO}. `--verdicts` also reads
agent_scorecard's own file (result pass/fail; a void is not the seat's failure, it is skipped and counted). The real
read is a TIME holdout: the oldest (1 - --holdout) of the rows fit the posterior, the newest ones are predicted, and
Brier + ECE are printed.

    python -X utf8 -B tools/seat_confidence.py --history h.jsonl --seat capella --kind FREE-REVIEW
    python -X utf8 -B tools/seat_confidence.py --verdicts studies/out/agent_verdicts.jsonl --evaluate
    python -X utf8 -B tools/seat_confidence.py --selftest

Read-only: no file written, no router touched, stdlib only. The gate itself is tools/confidence_gate.py (fact 124).
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import confidence_gate as G  # noqa: E402

PRIOR = (0.5, 0.5)      # Jeffreys: no history = 0.5, and 0.5 is below act_at
SHRINK = 3.0            # pseudo-observations pulling a (seat, kind) cell toward the seat's own rate
HOLD = 0.30             # the newest 30% of the rows are the holdout
BINS = 10
VERDICTS = os.path.join(ROOT, 'studies', 'out', 'agent_verdicts.jsonl')


def _rate(k, n):
    """Beta-Binomial posterior mean with the Jeffreys prior (0.5, 0.5): a seat with no rows is 0.5."""
    return (float(k) + PRIOR[0]) / (float(n) + PRIOR[0] + PRIOR[1])


def fit(rows):
    """{'seat': {seat: [passes, n]}, 'cell': {(seat, kind): [passes, n]}, 'n': int} from a clean row list."""
    seat, cell = {}, {}
    for r in rows or []:
        sk, sn = seat.get(r['seat'], [0, 0])
        seat[r['seat']] = [sk + r['pass'], sn + 1]
        key = (r['seat'], r['kind'])
        ck, cn = cell.get(key, [0, 0])
        cell[key] = [ck + r['pass'], cn + 1]
    return {'seat': seat, 'cell': cell, 'n': len(rows or [])}


def _score(fitted, seat, kind):
    """the posterior score and its sample sizes from a fitted history (pure)."""
    sk, sn = fitted['seat'].get(seat, [0, 0])
    srate = _rate(sk, sn)
    ck, cn = fitted['cell'].get((seat, kind), [0, 0])
    p = (float(ck) + SHRINK * srate) / (float(cn) + SHRINK)
    return {'score': p, 'n': cn, 'passes': ck, 'seat_n': sn, 'seat_passes': sk, 'seat_rate': srate}


def score(seat, kind, rows, act_at=None, lead_below=None):
    """one seat+kind's score and route from the rows (pure): {score, n, seat_n, seat_rate, route}."""
    got = _score(fit(rows), str(seat), str(kind))
    got['seat'], got['kind'] = str(seat), str(kind)
    kw = {}
    if act_at is not None:
        kw['act_at'] = act_at
    if lead_below is not None:
        kw['lead_below'] = lead_below
    got['route'] = G.decide(got['score'], **kw)
    return got


def load_rows(path):
    """(rows, malformed) from a JSONL of {seat, kind, pass 0|1, at}; a row without a usable seat/kind/pass is counted."""
    rows, malformed = [], 0
    with open(path, encoding='utf-8', errors='replace') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except ValueError:
                malformed += 1
                continue
            if not isinstance(r, dict):
                malformed += 1
                continue
            seat, kind, p = r.get('seat'), r.get('kind'), r.get('pass')
            if not seat or kind is None or p not in (0, 1, True, False):
                malformed += 1
                continue
            rows.append({'seat': str(seat), 'kind': str(kind), 'pass': int(bool(p)), 'at': str(r.get('at') or '')})
    return rows, malformed


def load_verdicts(path):
    """(rows, skipped) from agent_scorecard's verdicts: result pass=1, fail=0, a void is skipped (our fault, never the
    seat's) and counted; kind = the task name, at = the verdict's own time."""
    rows, skipped = [], 0
    with open(path, encoding='utf-8', errors='replace') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except ValueError:
                skipped += 1
                continue
            if not isinstance(r, dict):
                skipped += 1
                continue
            res = str(r.get('result') or '').lower()
            if res == 'void':
                skipped += 1
                continue
            if res not in ('pass', 'fail') or not r.get('agent') or not r.get('task'):
                skipped += 1
                continue
            rows.append({'seat': str(r['agent']), 'kind': str(r['task']), 'pass': 1 if res == 'pass' else 0,
                         'at': str(r.get('at') or '')})
    return rows, skipped


def _predict(fitted, seat, kind):
    return _score(fitted, seat, kind)['score']


def evaluate(rows, holdout=HOLD, bins=BINS):
    """time holdout: the oldest (1-holdout) rows fit, the newest are predicted -> Brier, ECE and the base-rate Brier."""
    if not rows:
        raise ValueError('no rows to evaluate')
    ordered = sorted(rows, key=lambda r: (r.get('at') or '', r['seat'], r['kind']))
    n = len(ordered)
    n_train = max(1, min(n - 1, int(round(n * (1.0 - float(holdout)))))) if n >= 2 else 0
    if n_train < 1:
        raise ValueError('need at least 2 rows for a holdout, got %d' % n)
    train, test = ordered[:n_train], ordered[n_train:]
    fitted = fit(train)
    pairs = [(_predict(fitted, r['seat'], r['kind']), r['pass']) for r in test]
    brier = sum((p - y) ** 2 for p, y in pairs) / len(pairs)
    base = _rate(sum(r['pass'] for r in train), len(train))
    base_brier = sum((base - y) ** 2 for _, y in pairs) / len(pairs)
    buckets = {}
    for p, y in pairs:
        i = min(int(p * bins), bins - 1)
        buckets.setdefault(i, []).append((p, y))
    ece = sum(abs(sum(p for p, _ in v) / len(v) - sum(y for _, y in v) / len(v)) * len(v) / len(pairs)
              for v in buckets.values())
    return {'rows': n, 'n_train': n_train, 'n_test': len(test), 'brier': brier, 'ece': ece,
            'base_rate': base, 'base_brier': base_brier}


def _fmt(v):
    return '-' if v is None else '%.4f' % v


def selftest():
    """planted histories (the contract) + the real agent_scorecard verdicts (the read), printed."""
    checks = []

    def chk(name, ok):
        checks.append((name, bool(ok)))

    none = score('new', 'K', [])
    chk('no history is the prior 0.5', abs(none['score'] - 0.5) < 1e-9 and none['n'] == 0)
    chk('no history never acts', none['route']['route'] != 'act')

    good = [{'seat': 'a', 'kind': 'K', 'pass': 1, 'at': ''} for _ in range(10)]
    bad = [{'seat': 'a', 'kind': 'K', 'pass': 0, 'at': ''} for _ in range(10)]
    chk('all passes acts', score('a', 'K', good)['route']['route'] == 'act')
    chk('all fails escalates', score('a', 'K', bad)['route']['route'] == 'escalate')

    mixed = good[:9] + bad[:1] + [{'seat': 'a', 'kind': 'J', 'pass': 0, 'at': ''}]
    m = score('a', 'J', mixed)
    chk('a cell shrinks toward its seat', m['n'] == 1 and 0.0 < m['score'] < m['seat_rate'])

    bal = [{'seat': 's', 'kind': 'K', 'pass': 1, 'at': '2026-12-01T00:00:01Z'},
           {'seat': 's', 'kind': 'K', 'pass': 0, 'at': '2026-12-01T00:00:02Z'},
           {'seat': 's', 'kind': 'K', 'pass': 1, 'at': '2026-12-01T00:00:03Z'},
           {'seat': 's', 'kind': 'K', 'pass': 0, 'at': '2026-12-01T00:00:04Z'}]
    e = evaluate(bal, holdout=0.5)
    chk('a balanced holdout has Brier 0.25', abs(e['brier'] - 0.25) < 1e-9)
    chk('a balanced holdout has ECE 0', abs(e['ece']) < 1e-9)

    real = None
    if os.path.isfile(VERDICTS):
        try:
            rows, skipped = load_verdicts(VERDICTS)
            real = evaluate(rows, holdout=HOLD)
            real['skipped'] = skipped
            chk('the real verdicts fit the contract', 0.0 <= real['brier'] <= 1.0 and 0.0 <= real['ece'] <= 1.0)
        except (OSError, ValueError) as exc:
            real = {'error': str(exc)}
            chk('the real verdicts fit the contract', False)

    bad_names = [n for n, ok in checks if not ok]
    print('SEAT-CONFIDENCE SELFTEST: %d of %d' % (len(checks) - len(bad_names), len(checks)))
    for name in bad_names:
        print('  FAILED: %s' % name)
    if real and 'error' in real:
        print('  real: could not read %s: %s' % (VERDICTS, real['error']))
    elif real:
        print('  real (agent_scorecard verdicts): rows=%d train=%d test=%d Brier=%s ECE=%s base Brier=%s (skipped void %d)'
              % (real['rows'], real['n_train'], real['n_test'], _fmt(real['brier']), _fmt(real['ece']),
                 _fmt(real['base_brier']), real['skipped']))
    else:
        print('  real: skipped (no %s)' % os.path.relpath(VERDICTS, ROOT))
    return 1 if bad_names else 0


def _print_score(got):
    r = got['route']
    print('seat=%s kind=%s score=%s n_cell=%d seat_n=%d seat_rate=%s route=%s | %s'
          % (got['seat'], got['kind'], _fmt(got['score']), got['n'], got['seat_n'], _fmt(got['seat_rate']),
             r['route'], r['why']))


def main(argv=None):
    ap = argparse.ArgumentParser(description='a calibrated P(pass) per (seat, row kind) from the board history')
    ap.add_argument('--history', help='JSONL of {seat, kind, pass 0|1, at}')
    ap.add_argument('--verdicts', nargs='?', const=VERDICTS,
                    help='agent_scorecard verdicts JSONL (default: studies/out/agent_verdicts.jsonl)')
    ap.add_argument('--seat')
    ap.add_argument('--kind')
    ap.add_argument('--evaluate', action='store_true', help='print Brier and ECE on a time holdout')
    ap.add_argument('--holdout', type=float, default=HOLD)
    ap.add_argument('--bins', type=int, default=BINS)
    ap.add_argument('--act-at', type=float)
    ap.add_argument('--lead-below', type=float)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.verdicts:
        rows, skipped = load_verdicts(a.verdicts)
    elif a.history:
        rows, skipped = load_rows(a.history)
    else:
        ap.error('pass --history or --verdicts')
    if a.evaluate:
        got = evaluate(rows, holdout=a.holdout, bins=a.bins)
        got['skipped'] = skipped
        print(json.dumps(got, indent=1) if a.json else
              'rows=%d train=%d test=%d Brier=%s ECE=%s base Brier=%s (skipped void %d)'
              % (got['rows'], got['n_train'], got['n_test'], _fmt(got['brier']), _fmt(got['ece']),
                 _fmt(got['base_brier']), skipped))
        return 0
    if not a.seat or not a.kind:
        ap.error('--seat and --kind are needed for a route (or use --evaluate)')
    got = score(a.seat, a.kind, rows, act_at=a.act_at, lead_below=a.lead_below)
    if a.json:
        print(json.dumps(got, indent=1))
    else:
        _print_score(got)
    return 0


if __name__ == '__main__':
    sys.exit(main())
