"""route_calibration.py - UNCERTAINTY CALIBRATION AND VERIFICATION for one routed task (fact 77, arXiv 2611.34112:
the conditional-computation survey finds orchestration leaning on confidence thresholds and budget rules while
miscalibration and cascading errors eat the gain).

The router ranks seats by a point score (agent_table.wilson_low of held/pushed per area). A point score hides how little
the board can tell two seats apart: 12/13 and 10/10 differ by far less than their names suggest. This helper reads the
SAME interval the router's score comes from and answers one question before a row is handed over:

    is the top seat's 95 % interval ABOVE every other supported seat's interval?

  - yes  -> the route is SEPARATED: hand the row over as the ranking says.
  - no   -> the route is NOT SEPARATED (or no seat has enough pushes to judge): verify before handing over - a second,
             independent seat does the check, never the seat that would take the row.

It never changes WHO the ranking prefers (that is agent_table's job and its tests pin it): it says whether the
preference is readable off the board at all, and names an independent verifier when it is not.

    import route_calibration as RC
    RC.decide([('orion', 12, 13), ('lyra', 10, 10), ('vega', 2, 6)])
      -> {'pick': 'orion', 'verify': True, 'why': 'not separated: orion 0.68 vs lyra 0.72 ...'}
    RC.verify_plan('orion', [...])   -> who checks it instead (never orion)

    python tools/route_calibration.py --selftest
    python tools/route_calibration.py --decide 12:13 10:10 2:6 [--names orion,lyra,vega]

Pure stdlib, no model, no board read: the caller passes the held/pushed counts it already has (agent_table's
per-agent `expertise` entry for the row's area).
"""
import math
import sys

Z = 1.96          # the 95 % interval, the same family as agent_table.wilson_low's z
MIN_PUSHES = 3    # agent_table.EXPERT_MIN: a seat with fewer pushes on the area is not a supported candidate
LEADS = ('engine', 'site', 'bot')


def wilson(k, n, z=Z):
    """(low, high) of the 95 % interval of k held out of n; (0.0, 1.0) for no evidence. The low bound is exactly
    agent_table.wilson_low's number, so the router's score and this calibration never disagree about a seat."""
    if n <= 0:
        return 0.0, 1.0
    p = k / float(n)
    d = 1.0 + z * z / n
    centre = p + z * z / (2.0 * n)
    half = z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)
    return max(0.0, (centre - half) / d), min(1.0, (centre + half) / d)


def candidates(counts, names=None, min_pushes=MIN_PUSHES):
    """[(name, held, pushed)] from [(held, pushed)] (or [(name, held, pushed)]) -> the supported ones with their
    interval, best first: [{'seat', 'held', 'pushed', 'low', 'high'}], and the unknown ones named apart."""
    rows = []
    for i, c in enumerate(counts or []):
        if len(c) == 3:
            name, held, pushed = str(c[0]), int(c[1]), int(c[2])
        else:
            held, pushed = int(c[0]), int(c[1])
            name = str((names or [])[i]) if names and i < len(names) else 'seat%d' % i
        low, high = wilson(held, pushed)
        rows.append({'seat': name, 'held': held, 'pushed': pushed, 'low': low, 'high': high})
    supported = [r for r in rows if r['pushed'] >= min_pushes]
    supported.sort(key=lambda r: (-r['low'], -r['pushed'], r['seat']))
    unknown = [r for r in rows if r['pushed'] < min_pushes]
    return supported, unknown


def _margin_ok(margin):
    """a negative margin lowers the bar the top seat must clear, so overlapping intervals would read as separated: refused,
    never clamped (a caller that passes one has a mistake to see)"""
    if margin < 0:
        raise ValueError('margin must be 0 or more (got %r): a negative margin lets overlapping intervals pass as separated'
                         % (margin,))


def decide(counts, names=None, min_pushes=MIN_PUSHES, margin=0.0):
    """{'pick', 'verify', 'separated', 'why', 'supported', 'unknown'} - 'pick' is None and 'verify' True when no seat
    has min_pushes pushes: the board cannot say, so the route is verified rather than guessed."""
    _margin_ok(margin)
    supported, unknown = candidates(counts, names, min_pushes)
    if not supported:
        return {'pick': None, 'verify': True, 'separated': False, 'supported': supported, 'unknown': unknown,
                'why': 'no seat has %d pushes on this area: the route is unknown, verify it' % min_pushes}
    pick = supported[0]
    rest = supported[1:]
    if not rest:
        return {'pick': pick['seat'], 'verify': False, 'separated': True, 'supported': supported, 'unknown': unknown,
                'why': 'only %s is supported (%d/%d): no second seat to doubt it' % (pick['seat'], pick['held'],
                                                                                     pick['pushed'])}
    rival = max(rest, key=lambda r: (r['high'], r['low'], r['seat']))
    separated = pick['low'] >= rival['high'] + margin
    why = ('%s %s above %s %s' % (pick['seat'], _ci(pick), rival['seat'], _ci(rival)) if separated else
           'not separated: %s %s vs %s %s - the board cannot tell them apart'
           % (pick['seat'], _ci(pick), rival['seat'], _ci(rival)))
    return {'pick': pick['seat'], 'verify': not separated, 'separated': separated, 'supported': supported,
            'unknown': unknown, 'rival': rival['seat'], 'why': why}


def _ci(row):
    return '[%.2f, %.2f] (%d/%d)' % (row['low'], row['high'], row['held'], row['pushed'])


def separates(pick, counts, names=None, min_pushes=MIN_PUSHES, margin=0.0):
    """(ok, why) for the ROUTER's own pick: does its 95 % interval sit above every other supported seat's? A pick that
    the board does not support at all is not separated either - it is unknown."""
    _margin_ok(margin)
    pick = None if pick is None else str(pick)       # seats are str (candidates): compare like with like, never 0 against '0'
    supported, unknown = candidates(counts, names, min_pushes)
    me = next((r for r in supported if r['seat'] == pick), None)
    if me is None:
        thin = next((r for r in unknown if r['seat'] == pick), None)
        return False, '%s has %s pushes on this area (under %d): the route is unknown' % (
            pick, thin['pushed'] if thin else 0, min_pushes)
    others = [r for r in supported if r['seat'] != pick]
    if not others:
        return True, 'only %s is supported %s' % (pick, _ci(me))
    rival = max(others, key=lambda r: (r['high'], r['low'], r['seat']))
    if me['low'] >= rival['high'] + margin:
        return True, '%s %s above %s %s' % (pick, _ci(me), rival['seat'], _ci(rival))
    return False, 'not separated: %s %s vs %s %s - the board cannot tell them apart' % (
        pick, _ci(me), rival['seat'], _ci(rival))


def verify_plan(pick, counts, names=None, min_pushes=MIN_PUSHES, leads=LEADS):
    """who checks the route when it is not separated: an INDEPENDENT seat, never the pick - a lead on the board if one
    is not the pick, else the strongest other supported seat (the router's own order: low bound first), else, when no
    other seat is supported, the one with the most pushes among the rest."""
    pick = None if pick is None else str(pick)       # seats are str (candidates): a pick of 0 or nan still excludes its own seat
    supported, unknown = candidates(counts, names, min_pushes)
    others = [r for r in supported if r['seat'] != pick] + [r for r in unknown if r['seat'] != pick]
    for lead in leads:
        if lead != pick and any(r['seat'] == lead for r in others):
            return {'verifier': lead, 'why': 'a lead (%s) checks the route, never the seat that would take it' % lead}
    strong = [r for r in supported if r['seat'] != pick]         # candidates() already sorts these best first
    if strong:
        best = strong[0]
        return {'verifier': best['seat'],
                'why': '%s checks it (the strongest independent seat, %d/%d)' % (best['seat'], best['held'],
                                                                                best['pushed'])}
    if others:
        best = max(others, key=lambda r: (r['pushed'], r['high'], r['seat']))
        return {'verifier': best['seat'],
                'why': '%s checks it (no other seat is supported: the most pushes among the rest, %d/%d)'
                       % (best['seat'], best['held'], best['pushed'])}
    return {'verifier': None, 'why': 'no independent seat is on the board: a lead must verify before the hand-over'}


def decorate(counts, names=None, min_pushes=MIN_PUSHES, pick=None):
    """the one line a route note carries after the router's own reason: '' when the ROUTER's pick is separated (nothing
    to add), else the verification line. `pick` defaults to the conservative best of decide(); it never changes a pick."""
    if pick is None:
        pick = decide(counts, names, min_pushes)['pick']
    if pick is None:
        return ''
    ok, said = separates(pick, counts, names, min_pushes)
    if ok:
        return ''
    plan = verify_plan(pick, counts, names, min_pushes)
    return '; CALIBRATION: %s - verify (%s)' % (said, plan['why'])


def _selftest():
    n = 0
    # the interval is the router's own number
    low, high = wilson(12, 13)
    assert 0.0 < low < high <= 1.0 and low == max(0.0, low)
    assert wilson(0, 0) == (0.0, 1.0)
    n += 1
    # a clean separation: 60/60 against 3/10
    got = decide([('strong', 60, 60), ('weak', 3, 10)])
    assert got['pick'] == 'strong' and got['separated'] is True and got['verify'] is False, got
    n += 1
    # overlapping intervals: 12/13 and 10/10. The conservative low bound prefers the small perfect record (10/10,
    # low 0.72) over the large near-perfect one (12/13, low 0.67); what matters is that it says they are not separated.
    got = decide([('a', 12, 13), ('b', 10, 10)])
    assert got['pick'] == 'b' and got['rival'] == 'a', got
    assert got['verify'] is True and got['separated'] is False
    assert 'not separated' in got['why']
    n += 1
    # no supported seat: the route is unknown, never guessed
    got = decide([('a', 1, 1), ('b', 2, 2)])
    assert got['pick'] is None and got['verify'] is True and 'unknown' in got['why'], got
    n += 1
    # a thin seat cannot win on a lucky 1/1
    got = decide([('thin', 1, 1), ('solid', 5, 9)])
    assert got['pick'] == 'solid', got
    n += 1
    # the verifier is never the pick
    counts = [('orion', 12, 13), ('lyra', 10, 10), ('engine', 30, 40)]
    plan = verify_plan('orion', counts)
    assert plan['verifier'] != 'orion' and plan['verifier'] is not None, plan
    n += 1
    # a verifier with real evidence beats a seat with one lucky push, whatever its optimistic bound
    plan = verify_plan('P', [('P', 30, 30), ('S', 20, 30), ('U', 1, 1)])
    assert plan['verifier'] == 'S', plan
    n += 1
    # separates() judges the ROUTER's own pick, not a hypothetical one
    ok, said = separates('strong', [('strong', 60, 60), ('weak', 3, 10)])
    assert ok and 'above' in said, said
    ok, said = separates('orion', counts)
    assert not ok and 'not separated' in said, said
    ok, said = separates('thin', [('thin', 1, 1), ('solid', 5, 9)])
    assert not ok and 'unknown' in said, said
    n += 1
    # a separated route adds nothing to the note; an unseparated one adds the verification line
    assert decorate([('strong', 60, 60), ('weak', 3, 10)], pick='strong') == ''
    line = decorate(counts, pick='orion')
    assert line.startswith('; CALIBRATION: not separated') and 'verify' in line, line
    n += 1
    # determinism
    assert decide([('a', 12, 13), ('b', 10, 10)]) == decide([('a', 12, 13), ('b', 10, 10)])
    n += 1
    print('ROUTE_CALIBRATION SELFTEST: %d of %d' % (n, n))
    return True


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if '--selftest' in args:
        return 0 if _selftest() else 1
    if '--decide' not in args:
        print(__doc__)
        return 2
    names = None
    if '--names' in args:
        names = args[args.index('--names') + 1].split(',')
    pairs = []
    for a in args[args.index('--decide') + 1:]:
        if a.startswith('--'):
            break
        held, _, pushed = a.partition(':')
        pairs.append((int(held), int(pushed)))
    got = decide(pairs, names)
    print('%s: %s' % (got['pick'] or '-', got['why']))
    if got['verify']:
        print('verify: %s' % verify_plan(got['pick'], pairs, names)['why'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
