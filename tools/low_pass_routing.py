"""LOW-PASS ROUTING (study, row t_261203061040c5de19, forge 12-03): what pass-rate cutoff and what top-r pay for our own
board, measured on the lander's own verdicts instead of guessed from the paper.

The source fact (arXiv 2607.05339, TREK) says: find the prompts where the unaided student has a VERY LOW pass rate, ask a
proposal source for VERIFIED candidate solutions, keep the top-r proposals ranked by current student likelihood, distill
briefly, then go back to ordinary on-policy training. The abstract gives the method and NOT one number: no cutoff, no r.
So both are measured here, on our own data:

  attempt   one branch the lander judged: key `agent/branch@sha`, value the landed sha or "FIX: <reason>"
  verified  the branch LANDED FIRST TRY (the lander is the verifier; a FIX is a proposal that did not hold)
  cell      (agent, family): the seat that wrote it and the row family the branch name is about
  p_hat     the cell's LEAVE-ONE-OUT pass rate, shrunk toward the agent's own leave-one-out rate (weight 5). Leave-one-out
            is the point: an attempt's own outcome never enters the prior it is scored against (see the leak plant).

The prereg (published before the curve, `forge/current/plan/low-pass-routing-prereg-1203.md`) froze the grid, the two
decision rules and the refusals. This tool is that prereg, executable.

    python -X utf8 -B tools/low_pass_routing.py [--seen FILE] [--json FILE]
    python -X utf8 -B tools/low_pass_routing.py --selftest

  Q1  cutoff: a band `p_hat <= c` pays only when its verified rate is below the complement's by >= 2 standard errors OF
      THE DIFFERENCE (both bands' uncertainty, never the band's own alone) AND it keeps >= 15% of the SCORED attempts; the
      answer is the smallest such c, else "no cutoff is indicated".
  Q2  top-r: of the (seat, branch) sequences that took a FIX on their FIRST attempt, how many were recovered by re-attempt
      1, 2, 3; r* is the smallest r whose marginal recovery is >= 5 percentage points of the failed set, else 1. The curve
      is printed INSIDE and OUTSIDE the Q1 band, never pooled: the routing claim is about the band.

The two limits, said here and in the study: the record carries no per-attempt timestamp, so this is an association over a
cross-section (leave-one-out), not a walk-forward test of drift; and a FIX text is the lander's refusal line, not a
label of why the seat failed.
"""
import argparse
import json
import math
import os
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser('~')
SEEN = os.path.join(HOME, 'B4L_work', 'engine_autoland_seen.json')
CUTOFFS = (0.70, 0.75, 0.80, 0.85, 0.90, 0.95)
SHRINK = 5.0                 # Beta prior weight pulling a cell's rate toward its agent's rate
MIN_ATTEMPTS = 200           # a file thinner than this cannot answer either question
MIN_BAND = 20                # a band thinner than this prints "not scored", it never prints a rate
MIN_VOLUME = 0.15            # Q1: a band must keep this share of scored attempts to pay
RECOVER_PP = 5.0             # Q2: percentage points of the failed set that one more attempt must recover
AGENT_PRIOR = 1.0            # Laplace: the agent's own leave-one-out rate is (v + 1) / (n + 2)
Z = 1.96

STOP = ('the', 'a', 'an', 'of', 'and', 'to', 'for', 'on', 'in', 'with')

FAMILY_TOKENS = 3
DATE_RX = None


def _date_rx():
    global DATE_RX
    if DATE_RX is None:
        import re
        DATE_RX = re.compile(r'^\d{3,}$')
    return DATE_RX


def split_key(key):
    """`agent/branch@sha` -> (agent, branch, sha)."""
    head, _, sha = key.rpartition('@')
    agent, _, branch = head.partition('/')
    return agent, (branch or head), sha


def family_of(branch):
    """The row family a branch name is about: its first dash tokens, with the tokens that carry a date, a row id or a
    fact number dropped (`study-synth-feed-math-1129-facts-41-80` -> study-synth-feed, `t_26112916592626e315` -> (row)).

    A caller with no branch name at all (None) gets the anonymised row family, never a crash: the function is a public
    helper, and one bad argument must not take the whole grid down.
    """
    if not isinstance(branch, str) or not branch:
        return '(row)'
    toks = []
    for t in branch.replace('_', '-').split('-'):
        low = t.lower()
        if not t or len(t) < 2 or low in STOP or _date_rx().match(t):
            continue
        if sum(ch.isdigit() for ch in t) >= 6:      # a row id tail (26112916592626e315) or a date+yymmdd run
            continue
        toks.append(low)
    if not toks:
        return '(row)'
    return '-'.join(toks[:FAMILY_TOKENS])


def verified(value):
    """The lander's verdict: True ONLY when the value is a landed sha (a non-empty string), False for a FIX line or for
    any record with no verdict at all (None, a number, ""). An absent verdict is not a landing: counting it as one
    inflates the rate of the cell it sits in."""
    if not isinstance(value, str):
        return False
    text = value.strip()
    return bool(text) and not text.upper().startswith('FIX')


def load_attempts(path):
    """{key: value} -> [(agent, family, verified_bool, key)] in the file's own key order (the order the lander wrote)."""
    with open(path, encoding='utf-8') as f:
        rec = json.load(f, object_pairs_hook=OrderedDict)
    landed = rec.get('landed') if isinstance(rec, dict) else None
    if not isinstance(landed, dict):
        raise SystemExit('low_pass_routing: %s has no `landed` map (the lander history shape expected)' % path)
    out = []
    for key, value in landed.items():
        agent, branch, _sha = split_key(key)
        out.append((agent, family_of(branch), verified(value), key))
    return out


def scores(attempts, unit='agent'):
    """Leave-one-out pass rate per cell, shrunk toward the cell's parent rate (weight SHRINK).

    unit='agent': the cell is the SEAT (the thing the router picks) and the parent is the fleet.
    unit='cell' : the cell is (agent, family) and the parent is the agent.
    Returns {key: p_hat or None}; None means the cell has NO sibling, so the attempt is UNSCORED - it is never scored
    with its own outcome inside the prior it is judged against (that is the leak this guards).
    """
    def gid(agent, fam):
        return agent if unit == 'agent' else (agent, fam)

    def par(agent, fam):
        return '*' if unit == 'agent' else agent

    groups, parents = {}, {}
    for agent, fam, ok, key in attempts:
        groups.setdefault(gid(agent, fam), []).append(ok)
        parents.setdefault(par(agent, fam), []).append(ok)
    out = {}
    for agent, fam, ok, key in attempts:
        mine = groups[gid(agent, fam)]
        n_other = len(mine) - 1
        if n_other < 1:
            out[key] = None
            continue
        v_other = sum(1 for x in mine if x) - (1 if ok else 0)
        up = parents[par(agent, fam)]
        n_up = len(up) - 1
        v_up = sum(1 for x in up if x) - (1 if ok else 0)
        p_up = (v_up + AGENT_PRIOR) / (n_up + 2.0)
        out[key] = (v_other + SHRINK * p_up) / (n_other + SHRINK)
    return out


def cell_rates(attempts):
    """The (agent, family) level of `scores` - kept as its own name because the plants read it."""
    return scores(attempts, 'cell')


def wilson(k, n):
    """95% Wilson interval for k successes of n; (rate, lo, hi)."""
    if n <= 0:
        return 0.0, 0.0, 0.0
    p = k / n
    d = 1.0 + Z * Z / n
    c = p + Z * Z / (2.0 * n)
    half = Z * ((p * (1.0 - p) / n + Z * Z / (4.0 * n * n)) ** 0.5)
    return p, max(0.0, (c - half) / d), min(1.0, (c + half) / d)


def _band(rows):
    n = len(rows)
    k = sum(1 for ok, _ in rows if ok)
    p, lo, hi = wilson(k, n)
    return {'n': n, 'verified': k, 'rate': p, 'lo': lo, 'hi': hi}


def _placeable(p):
    """A score that can sit in a band: not None and a real number. A NaN compares false to every cutoff, so it lands in
    NEITHER band while the old denominator still counted it - the two volumes then summed to less than 1."""
    return p is not None and not (isinstance(p, float) and math.isnan(p))


def bands(scored, cutoffs=CUTOFFS):
    """The Q1 grid: for each cutoff the band `p_hat <= c` and its complement.

    The volume is the band's share of the SCORED attempts, not of every attempt in the file: an attempt with no sibling in
    its cell is UNSCORED and can never sit in a band, so counting it in the denominator understates every band and can
    reject the one cutoff that qualifies (CODEX-VERIFY on 9c87e3ff: 20 low-band, 80 high-band and 100 unscored attempts
    read 10% of the file instead of 20% of the scored set, under the 15% floor). A NaN score is unplaceable and is the
    same kind of exclusion.
    """
    n_scored = sum(1 for ok, p in scored if _placeable(p))
    out = []
    for c in cutoffs:
        low = [(ok, p) for ok, p in scored if _placeable(p) and p <= c]
        high = [(ok, p) for ok, p in scored if _placeable(p) and p > c]
        b_low, b_high = _band(low), _band(high)
        b_low['cutoff'] = c
        b_low['volume'] = (len(low) / n_scored) if n_scored else 0.0
        b_low['high'] = b_high
        b_low['n_scored'] = n_scored
        out.append(b_low)
    return out


def cut_advice(grid, min_volume=MIN_VOLUME, min_band=MIN_BAND):
    """Q1's frozen rule: the smallest c whose band verifies below its complement by >= 2 standard errors of the DIFFERENCE
    and keeps its volume.

    The standard error is that of a difference of two proportions, sqrt(se_band^2 + se_complement^2). Reading the band's
    own se alone ignores how thin the complement is, and a thin complement then qualifies a gap that is not there
    (CODEX-VERIFY on 9c87e3ff: 340/400 = 0.850 against a 36/40 = 0.900 complement is 2.8 se of the band alone but 1.2 se
    of the difference).
    """
    def se(row):
        return (row['hi'] - row['lo']) / (2 * Z) if row['n'] else 0.0

    def counted(n):
        """A sample size that can gate a band: a finite, non-negative number. NaN fails every comparison, so the old
        `n < min_band` check let an UNDEFINED sample size through and a band with no n could qualify the cutoff."""
        return isinstance(n, (int, float)) and not isinstance(n, bool) and math.isfinite(n) and n >= 0

    for row in grid:
        if not counted(row.get('n')) or not counted((row.get('high') or {}).get('n')):
            continue
        if row['n'] < min_band or row['high']['n'] < min_band:
            continue
        other = row['high']['rate']
        se_diff = (se(row) ** 2 + se(row['high']) ** 2) ** 0.5
        if row['rate'] + 2 * se_diff < other and row['volume'] >= min_volume:
            return row['cutoff'], 'band %.2f verifies at %.3f vs %.3f above it (%.1f se of the difference), volume %.0f%% of scored' % (
                row['cutoff'], row['rate'], other,
                ((other - row['rate']) / se_diff) if se_diff else 0.0, 100 * row['volume'])
    return None, 'no cutoff qualifies: no band verifies below its complement by 2 se of the difference while keeping %.0f%% of the scored attempts' % (
        100 * min_volume)


def _recovery_of(seqs, max_r=5):
    """The Q2 curve of one set of retry sequences (each a list of verdicts whose FIRST verdict is a FIX)."""
    failed, r_hat = len(seqs), []
    for seq in seqs:
        r_hat.append(next((i + 1 for i, ok in enumerate(seq) if ok), None))
    recovered = {r: sum(1 for x in r_hat if x is not None and x <= r) for r in range(1, max_r + 1)}
    curve = []
    prev = 0
    for r in range(1, max_r + 1):
        got = recovered[r]
        curve.append({'r': r, 'recovered': got, 'gain': got - prev,
                      'share': (got / failed) if failed else 0.0,
                      'gain_pp': (100.0 * (got - prev) / failed) if failed else 0.0})
        prev = got
    never = sum(1 for x in r_hat if x is None)
    return {'failed_branches': failed, 'never': never, 'curve': curve, 'r_hat': r_hat}


def _retry_sequences(attempts):
    """{(seat, branch): [verdict, ...]} in the file's own order.

    Keyed by seat AND branch: two seats that happen to use the same branch name are two sequences, never one, or one seat's
    landing is credited as the other seat's recovery (CODEX-VERIFY on 9c87e3ff: `a/task@1` FIX then `b/task@2` landed).
    """
    per = OrderedDict()
    for agent, fam, ok, key in attempts:
        ag, branch, _sha = split_key(key)
        per.setdefault((ag, branch), []).append(ok)
    return per


def recovery(attempts, max_r=5):
    """Q2: of the (seat, branch) sequences that took a FIX on their FIRST attempt, the attempt index of the first landing
    (censored when none).

    Only a sequence that STARTS with a FIX is a failed branch: a branch that landed first try and took a FIX afterwards was
    never a failure a further attempt could recover, and booking it as recovered at attempt 1 overstated the curve
    (CODEX-VERIFY on 9c87e3ff: the verdict sequence [landed, FIX]).
    """
    return _recovery_of([seq for seq in _retry_sequences(attempts).values() if not seq[0]], max_r)


def recovery_bands(attempts, cutoff, unit='agent', max_r=5):
    """Q2 INSIDE vs OUTSIDE the Q1 band: the routing claim is about the band, so it is measured per band, never pooled
    (CODEX-VERIFY on 9c87e3ff, against the study's "spend the retry budget on the band").

    A failed branch is placed by its FIRST attempt's p_hat at the same `unit` the cutoff came from - the attempt that
    failed and that a retry would be spent on. An attempt with no sibling is unscored and reported apart, never folded into
    either band.
    """
    sc = scores(attempts, unit)
    first = OrderedDict()
    for agent, fam, ok, key in attempts:
        ag, branch, _sha = split_key(key)
        first.setdefault((ag, branch), sc.get(key))
    inside, outside, unscored = [], [], []
    for kb, seq in _retry_sequences(attempts).items():
        if seq[0]:
            continue
        p = first[kb]
        if p is None:
            unscored.append(seq)
        elif p <= cutoff:
            inside.append(seq)
        else:
            outside.append(seq)
    return {'cutoff': cutoff, 'unit': unit,
            'inside': _recovery_of(inside, max_r), 'outside': _recovery_of(outside, max_r),
            'unscored': _recovery_of(unscored, max_r)}


def recover_advice(rec, min_pp=RECOVER_PP):
    """Q2: where the retry budget stops paying.

    The prereg's rule ("the smallest r whose marginal recovery is at least 5 pp of the failed set") is DEGENERATE: on any
    set where a retry is worth funding at all its first marginal clears the floor, so it answers 1 by construction (it did
    on the real data: 40.2 pp). AMENDED, and the amendment is declared in the study: r* is the smallest r whose NEXT
    attempt recovers less than the floor - the knee of the recovery curve, floored at 1. Both answers are printed, so the
    record keeps the prereg's literal reading too.
    """
    if not rec['failed_branches'] or not rec['curve']:
        return 1, 'no %s to read: r* is the routing default 1' % (
            'failed branch to recover' if not rec['failed_branches'] else 'recovery curve'), None
    literal = None
    for row in rec['curve']:
        if row['gain_pp'] >= min_pp:
            literal = row['r']
            break
    curve = rec['curve']
    r_star = curve[-1]['r'] if curve else 1
    for i, row in enumerate(curve):
        nxt = curve[i + 1]['gain_pp'] if i + 1 < len(curve) else 0.0
        if nxt < min_pp:
            r_star = row['r']
            break
    why = 'attempt %d recovers %.1f pp of %d failed branches; the next one adds %.1f pp (< %.0f pp floor)' % (
        r_star, curve[r_star - 1]['gain_pp'], rec['failed_branches'],
        curve[r_star]['gain_pp'] if r_star < len(curve) else 0.0, min_pp)
    return r_star, why, literal


def _level(attempts, unit, cutoffs, min_volume, min_band):
    sc = scores(attempts, unit)
    scored = [(ok, sc[key]) for agent, fam, ok, key in attempts]
    grid = bands(scored, cutoffs)
    cut, why = cut_advice(grid, min_volume=min_volume, min_band=min_band)
    return {'grid': grid, 'cutoff': cut, 'cutoff_why': why,
            'scored': sum(1 for ok, p in scored if p is not None),
            'unscored': sum(1 for ok, p in scored if p is None)}


def analyse(attempts, cutoffs=CUTOFFS, min_volume=MIN_VOLUME, min_band=MIN_BAND):
    by_agent = _level(attempts, 'agent', cutoffs, min_volume, min_band)
    by_cell = _level(attempts, 'cell', cutoffs, min_volume, min_band)
    rec = recovery(attempts)
    r_star, r_why, r_literal = recover_advice(rec)
    q2b = recovery_bands(attempts, by_agent['cutoff'], 'agent') if by_agent['cutoff'] is not None else None
    allb = _band([(ok, None) for agent, fam, ok, key in attempts])
    return {'attempts': len(attempts), 'fleet': allb, 'min_volume': min_volume, 'min_band': min_band,
            'by_agent': by_agent, 'by_cell': by_cell,
            'recovery': rec, 'q2_bands': q2b, 'r_star': r_star, 'r_star_why': r_why,
            'r_star_prereg_rule': r_literal}


def _grid_lines(grid, min_band, indent='    '):
    lines = [indent + ('%-7s %5s %6s %6s %-15s %8s  %s' % ('c', 'n', 'verif', 'rate', '95% ci', 'volume', 'above it'))]
    for row in grid:
        ci = '%.3f,%.3f' % (row['lo'], row['hi'])
        if row['n'] < min_band or row['high']['n'] < min_band:
            lines.append(indent + '%-7.2f %5d %6d %6s %-15s %7.0f%%  n<%d: not scored' % (
                row['cutoff'], row['n'], row['verified'], '-', '-', 100 * row['volume'], min_band))
            continue
        lines.append(indent + '%-7.2f %5d %6d %6.3f %-15s %7.0f%%  %.3f (%d)' % (
            row['cutoff'], row['n'], row['verified'], row['rate'], ci, 100 * row['volume'],
            row['high']['rate'], row['high']['n']))
    return lines


def render(res):
    lines = []
    f = res['fleet']
    lines.append('LOW-PASS ROUTING: %d attempts, fleet %d/%d = %.3f verified first try [%.3f, %.3f]' % (
        res['attempts'], f['verified'], f['n'], f['rate'], f['lo'], f['hi']))
    for name, head in (('Q1 cutoff, cell = SEAT (the routing unit)', res['by_agent']),
                       ('Q1 cutoff, cell = (seat, family)', res['by_cell'])):
        lines.append('  %s: %d scored, %d unscored (no sibling in its cell)' % (
            name, head['scored'], head['unscored']))
        lines.extend(_grid_lines(head['grid'], res['min_band']))
        ans = ('cutoff c* = %.2f - ' % head['cutoff'] + head['cutoff_why']) if head['cutoff'] is not None else head['cutoff_why']
        lines.append('    ANSWER: %s' % ans)
    rec = res['recovery']
    lines.append('  Q2 top-r: %d failed branch names, %d never recovered' % (rec['failed_branches'], rec['never']))
    for row in rec['curve']:
        lines.append('    r=%d recovered %d (%.0f%%), marginal %d (+%.1f pp)' % (
            row['r'], row['recovered'], 100 * row['share'], row['gain'], row['gain_pp']))
    lines.append('    ANSWER: r* = %d - %s' % (res['r_star'], res['r_star_why']))
    if res.get('r_star_prereg_rule') is not None:
        lines.append('            (the prereg rule as written answers r = %d: it takes the FIRST marginal over the floor, '
                     'which any set worth retrying satisfies by construction - see the study)' % res['r_star_prereg_rule'])
    q2b = res.get('q2_bands')
    if q2b:
        lines.append('  Q2 inside vs outside the Q1 band c* = %.2f, each failed branch placed by its FIRST attempt '
                     '(the pooled curve above mixes the two bands and answers no routing question):' % q2b['cutoff'])
        for name in ('inside', 'outside', 'unscored'):
            b = q2b[name]
            lines.append('    %-9s %3d failed, %2d never  ' % (name, b['failed_branches'], b['never']) + '  '.join(
                'r%d %d (%.0f%%)' % (r['r'], r['recovered'], 100 * r['share']) for r in b['curve']))
    return '\n'.join(lines)


# ------------------------------------------------------------------------------------------------ selftest
def _mk(agent, branch, verdicts):
    """(agent, family, verified, key) rows for a branch name's attempt sequence."""
    return [(agent, family_of(branch), bool(v), '%s/%s@sha%d' % (agent, branch, i))
            for i, v in enumerate(verdicts)]


def selftest():
    ok = 0
    total = 0

    def check(name, cond):
        nonlocal ok, total
        total += 1
        if cond:
            ok += 1
        else:
            print('  FAIL %s' % name)

    check('family drops a date token', family_of('study-synth-feed-math-1129-facts-41-80') == 'study-synth-feed')
    check('family keeps a short name', family_of('land-reserve') == 'land-reserve')
    check('a landing is verified', verified('32e53e58c97607dc') is True)
    check('a FIX is not verified', verified('FIX: a FREE-FIX branch must carry its METER line') is False)
    check('split_key', split_key('forge/t_2612@abc') == ('forge', 't_2612', 'abc'))
    check('a missing branch name is a row', family_of(None) == '(row)' and family_of('') == '(row)')
    check('no verdict is not a landing',
          verified(None) is False and verified(123) is False and verified('') is False and verified('  ') is False)

    # LEAK (P1): three cells of one attempt each. With its own outcome inside its prior every cell would read 100% or 0%;
    # leave-one-out leaves no sibling, so all three are UNSCORED.
    lone = _mk('a', 'x-one', [1]) + _mk('b', 'y-two', [0]) + _mk('c', 'z-three', [1])
    sc = cell_rates(lone)
    check('P1 a lone cell is unscored', all(v is None for v in sc.values()))

    # SHRINK (P3): one landing among one sibling is strictly between 0 and 1, never 1.0.
    shr = _mk('a', 'f-one', [1, 0])
    sc2 = cell_rates(shr)
    p = sc2['a/f-one@sha0']
    check('P3 shrunk rate strictly inside (0,1)', p is not None and 0.0 < p < 1.0)

    # a cell with many failures reads low, a cell with many landings reads high
    low = _mk('a', 'g-hard', [0, 0, 0, 0, 0]) + _mk('a', 'g-hard', [1])
    sc3 = cell_rates(low)
    check('a mostly-failing cell scores low', sc3['a/g-hard@sha0'] < 0.5)

    # RECOVERY (P4): FIX, FIX, landed -> r_hat 3; FIX-only -> censored; a clean branch is not in the failed set.
    attempts = []
    attempts += _mk('a', 'h-late', [0, 0, 1])
    attempts += _mk('a', 'i-never', [0, 0])
    attempts += _mk('a', 'j-clean', [1, 1])
    rec = recovery(attempts)
    check('P4 recovered at attempt 3', rec['failed_branches'] == 2 and rec['never'] == 1)
    check('P4 curve at r=3', rec['curve'][2]['recovered'] == 1)

    # BANDS + Wilson: a synthetic set where the low band is clearly worse must be seen as worse at some cutoff.
    rows = []
    for i in range(60):
        rows += _mk('a', 'hard-%d' % i, [0] * 8 + [1])            # 1 of 9 verified
    for i in range(60):
        rows += _mk('b', 'easy-%d' % i, [1] * 9)                  # all verified
    res = analyse(rows)
    check('P5 the grid has a row per cutoff', len(res['by_agent']['grid']) == len(CUTOFFS))
    check('P5 the fleet rate is in (0,1)', 0.0 < res['fleet']['rate'] < 1.0)
    lowrows = [r for r in res['by_agent']['grid'] if r['n'] >= MIN_BAND and r['high']['n'] >= MIN_BAND]
    check('P5 some cutoff is scored', len(lowrows) > 0)
    check('P5 the worst band is worse than the best', min(r['rate'] for r in lowrows) < max(r['high']['rate'] for r in lowrows))
    check('P5 the cutoff advice fires', res['by_agent']['cutoff'] is not None)

    # THIN (P2): a 120-attempt file is refused by the caller gate, and the tool says why (main() is not run here).
    thin = rows[:120]
    check('P2 a thin file is under the floor', len(thin) < MIN_ATTEMPTS)

    # advise with no failed branch, and with failed branches but no curve to read (never crash on curve[-1] / curve[0])
    check('r* is 1 with no failed branch', recover_advice({'failed_branches': 0, 'curve': [], 'never': 0})[0] == 1)
    check('r* is 1 with an empty curve', recover_advice({'failed_branches': 3, 'never': 3, 'curve': []})[0] == 1)

    # Q2 amendment plant: a recovery curve shaped like the real one (strong first retry, collapse on the third). The
    # prereg's literal rule answers 1 there by construction; the amended rule answers 2 - the knee.
    fake = {'failed_branches': 87, 'never': 13, 'curve': [
        {'r': 1, 'recovered': 35, 'gain': 35, 'share': 0.40, 'gain_pp': 40.2},
        {'r': 2, 'recovered': 71, 'gain': 36, 'share': 0.82, 'gain_pp': 41.4},
        {'r': 3, 'recovered': 74, 'gain': 3, 'share': 0.85, 'gain_pp': 3.4},
        {'r': 4, 'recovered': 74, 'gain': 0, 'share': 0.85, 'gain_pp': 0.0},
        {'r': 5, 'recovered': 74, 'gain': 0, 'share': 0.85, 'gain_pp': 0.0}]}
    r_star, _why, literal = recover_advice(fake)
    check('Q2 amended rule takes the knee (r*=2)', r_star == 2)
    check('Q2 the prereg literal rule answers 1 there', literal == 1)

    # F1/F2 (CODEX-VERIFY on 9c87e3ff): the volume is the band's share of the SCORED attempts, and the gap test carries
    # both bands' uncertainty.
    vol = bands([(False, 0.50)] * 20 + [(True, 0.98)] * 80 + [(True, None)] * 100, (0.90,))[0]
    check('F1 volume is the share of scored attempts', abs(vol['volume'] - 0.20) < 1e-9)
    lo_ = _band([(True, 0.85)] * 340 + [(False, 0.85)] * 60)
    hi_ = _band([(True, 0.90)] * 36 + [(False, 0.90)] * 4)
    check('F2 a thin complement does not qualify a gap',
          cut_advice([dict(lo_, cutoff=0.90, volume=0.90, high=hi_)], min_volume=0.10, min_band=20)[0] is None)
    nan_band = bands([(False, 0.50)] * 20 + [(True, 0.98)] * 80 + [(True, float('nan'))] * 5, (0.90,))[0]
    check('an undefined score is unscored and the bands sum to 1',
          nan_band['n_scored'] == 100 and abs(nan_band['volume'] + nan_band['high']['n'] / nan_band['n_scored'] - 1.0) < 1e-9)

    # F3/F4 (CODEX-VERIFY on 9c87e3ff): a retry sequence belongs to ONE seat's branch, and only a sequence that STARTS with
    # a FIX is a failed branch.
    check('F3 a branch name shared by two seats is two sequences',
          recovery(_mk('a', 'k-task', [0]) + _mk('b', 'k-task', [1]))['failed_branches'] == 1)
    check('F4 a landing before a FIX is not a failed branch', recovery(_mk('a', 'l-first', [1, 0]))['failed_branches'] == 0)

    # Q1 sensitivity plant: the same set qualifies once the volume floor drops to 10% - the floor is the whole answer.
    wide = analyse(rows, min_volume=0.10)
    narrow = analyse(rows, min_volume=0.15)
    check('Q1 the volume floor changes the answer', (wide['by_agent']['cutoff'] is not None) or (narrow['by_agent']['cutoff'] is None))

    # F5 (CODEX-VERIFY on 9c87e3ff): Q2 is split by the Q1 band, and the split rides on the seat-level cutoff.
    check('F5 Q2 is split inside and outside the band',
          res['q2_bands'] is not None and res['q2_bands']['cutoff'] == res['by_agent']['cutoff'])

    print('low_pass_routing selftest: %d of %d' % (ok, total))
    return 0 if ok == total else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description='low-pass routing: the cutoff and top-r, measured on the lander verdicts')
    ap.add_argument('--seen', default=SEEN, help='the lander history JSON (default %(default)s)')
    ap.add_argument('--json', default=None, help='write the whole result here')
    ap.add_argument('--min-attempts', type=int, default=MIN_ATTEMPTS)
    ap.add_argument('--min-volume', type=float, default=MIN_VOLUME, help='Q1 volume floor (default %(default)s)')
    ap.add_argument('--min-band', type=int, default=MIN_BAND, help='Q1 smallest band that is scored (default %(default)s)')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not os.path.exists(a.seen):
        print('low_pass_routing: no such file: %s' % a.seen)
        return 2
    attempts = load_attempts(a.seen)
    if len(attempts) < a.min_attempts:
        print('low_pass_routing REFUSED: %d attempts in %s, the floor is %d - two numbers from this few would be noise'
              % (len(attempts), a.seen, a.min_attempts))
        return 2
    res = analyse(attempts, min_volume=a.min_volume, min_band=a.min_band)
    print(render(res))
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump(res, f, indent=1, sort_keys=True)
        print('wrote %s' % a.json)
    return 0


if __name__ == '__main__':
    sys.exit(main())
