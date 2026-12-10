"""ruin_gate.py - SHIP-RUIN-GATE (row t_26120316371103564b): would a crash-adjacent account start wipe this setting?

The existing sweep gate's 'survived' is liquidation-only (sweep_round.score: not stats['liquidated']); with the safety
account a 99 % equity loss is no liquidation, and the fresh test starts never sat just before a crash. This check runs
the sweep CPU scorer from the FIXED crash-adjacent starts (tools/crash_starts.py) and calls a setting RUINED when any
start has a day under -50 % or ends below 10 % of its start.

    RUIN_DAY = -0.50, RUIN_END = 0.10; one start ~3-27 s on the laptop (1m the slowest).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import crash_starts as CS  # noqa: E402

RUIN_DAY = -0.50
RUIN_END = 0.10
SHIP_STARTS = CS.starts()           # the FULL fixed crash set: the 4 market starts alone missed NEAR9m/ENA6m's wipes;
                                     # fixed set is crash_starts.starts() and the standalone scan/table uses it


def curve_stats(curve):
    """{'worst_offset', 'worst_loss', 'end_ratio', 'max_dd', 'days'} of a score row's [[day, equity, low], ...], or None"""
    pts = []
    for p in curve or []:
        try:
            pts.append((float(p[0]), float(p[1]), float(p[2]) if len(p) > 2 else float(p[1])))
        except (TypeError, ValueError, IndexError):
            return None
    if len(pts) < 2 or pts[0][1] <= 0:
        return None
    worst_i, worst = 0, 0.0
    peak, mdd = pts[0][1], 0.0
    for i, (_d, eq, low) in enumerate(pts):
        peak = max(peak, eq)
        if peak > 0:
            mdd = max(mdd, 1.0 - low / peak)
        if i and pts[i - 1][1] > 0:
            r = eq / pts[i - 1][1] - 1.0
            if r < worst:
                worst_i, worst = i, r
    return {'worst_offset': int(pts[worst_i][0]), 'worst_loss': worst, 'end_ratio': pts[-1][1] / pts[0][1],
            'max_dd': mdd, 'days': len(pts)}


def check_curve(curve):
    """one curve's verdict: {'ruin', 'worst_offset', 'worst_loss', 'end_ratio', 'max_dd', 'days', 'why'}
    A curve with no usable points FAILS CLOSED (ruin=True): an unscorable start must never pass the gate."""
    s = curve_stats(curve)
    if s is None:
        return {'ruin': True, 'why': 'no usable curve'}
    return dict(s, ruin=bool(s['worst_loss'] < RUIN_DAY or s['end_ratio'] < RUIN_END))


def ruin_check(tag, params, starts=None, score=None, log=None):
    """run the scorer from every crash start -> {'tag', 'ruin', 'starts': [...], 'worst': {...}, 'n'}
    A skipped/erroring start is recorded, never counted as a pass."""
    import sweep_round as SR
    starts = list(SHIP_STARTS if starts is None else starts)
    if score is None:
        eng = SR.honest()
        eng.honest_env()
        os.environ.pop('B4L_SWEEP_TP_1M', None)     # __B4L_SWEEP_TP_1M__ the studies' switch; the ship gate's is a separate row
        SR.use_live_candles()
        score = eng.score
    kept = os.environ.get('B4L_SWEEP_TRADE_FROM')
    rows = []
    try:
        for st in starts:
            os.environ['B4L_SWEEP_TRADE_FROM'] = st
            try:
                row = score(tag, dict(params or {}), 'fresh', start=st, curve_days=1, min_months=0)
            except Exception as e:                                   # noqa: BLE001 - one bad start is a recorded error
                rows.append({'start': st, 'error': '%s: %s' % (type(e).__name__, str(e)[:120])})
                continue
            if not isinstance(row, dict) or row.get('error') or row.get('skipped'):
                rows.append({'start': st, 'skipped': str((row or {}).get('skipped') or (row or {}).get('error') or 'no row')[:160]})
                continue
            c = check_curve(row.get('curve') or [])
            c['start'] = st
            c['worst_day'] = CS.day_of(st, max(0, c['worst_offset'] - 1)) if c.get('worst_offset') is not None else None  # the day the return belongs to
            rows.append(c)
    finally:
        if kept is None:
            os.environ.pop('B4L_SWEEP_TRADE_FROM', None)
        else:
            os.environ['B4L_SWEEP_TRADE_FROM'] = kept
    # H1 (review 6b14a51e): a start that raised or was skipped is a REFUSAL, never a silent pass -
    # `bad` must see error/skipped rows as well as scored ruins, so a crash start that cannot be
    # scored (missing candles on the shipping laptop) blocks the ship instead of shipping.
    bad = [r for r in rows if r.get('ruin') or r.get('error') or r.get('skipped')]
    pool = bad or [r for r in rows if r.get('worst_loss') is not None] or [{}]
    worst = min(pool, key=lambda r: r.get('worst_loss') if r.get('worst_loss') is not None else 0.0)
    if log:
        log('%s: %s of %d starts%s' % (tag, 'RUIN' if bad else 'ok', len(rows), (' - ' + reason({'ruin': True, 'worst': worst})) if bad else ''))
    return {'tag': tag, 'ruin': bool(bad), 'starts': rows, 'worst': worst, 'n': len(rows)}


def reason(res):
    """the refusal line: the worst start, the day and the loss ('' when not ruined).
    A start that could not be scored (error/skipped/no usable curve) is named as such, never
    reported as a 0 % loss (H1, review 6b14a51e)."""
    if not (res or {}).get('ruin'):
        return ''
    w = (res or {}).get('worst') or {}
    if w.get('worst_loss') is None:
        why = w.get('error') or w.get('skipped') or w.get('why') or 'no usable curve'
        return 'start %s: could not be scored (%s)' % (w.get('start'), why)
    return ('start %s: day %s lost %.1f%% (ends at %.1f%% of its start, max DD %.1f%%)' % (
        w.get('start'), w.get('worst_day'), 100.0 * abs(float(w.get('worst_loss') or 0)),
        100.0 * float(w.get('end_ratio') or 0), 100.0 * float(w.get('max_dd') or 0)))


def block(plan):
    """the ship-path hook: '' when the candidate may ship, else the RUIN line (the candidate = live settings + fields)"""
    plan = plan or {}
    tag = str(plan.get('tag') or '')
    cand = dict(plan.get('settings') or {})
    for f, val in (plan.get('fields') or {}).items():
        try:
            cand[f] = val[0] if isinstance(val, (tuple, list)) else val
        except (TypeError, IndexError):
            cand[f] = val
    res = ruin_check(tag, cand)
    return ('RUIN %s: %s' % (tag, reason(res))) if res.get('ruin') else ''
