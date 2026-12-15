"""A NaN cost must sort last, not win by input order, in ``superleader.routing``.

Row t_261215062345e190cf (SL-GOAL study git9, fill9 cycle500). Test-only
carrier, same landed shape as ``tests/test_effort_scale_inf_cap_1215.py:3-9``
(2026-12-15): the round-1 branch changed ``studies/git9-routing-nan-cost-1215.md``
and ``superleader/routing.py`` and was rejected by the burst lander as
outside that row's FILES (``[burst_lander round 1]``), so the fix rides
here as the READY-PATCH below for the lead to land. DECIDED: no separate
gates or study file is committed - either would itself risk the same
out-of-FILES rejection; gates live in DONE-10/10 below (local GATES.md
used during the run only).

STUDY (FIRST-GO, written before the first code edit of this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``routing`` already pins junk cost
  (``"cheap!"``, a list) -> sorts last, never wins over a known cost, but
  a lone junk-cost seat is still used
  (``tests/test_routing_edge.py:71-80``, read 2026-12-15), missing/None
  cost -> free (``tests/test_routing_edge.py:83-87``, 2026-12-15), and
  infinite need/rating degrade to 0 via ``_as_int``
  (``tests/test_routing_edge.py:90-96``, 2026-12-15). Gap: NaN is a
  readable float, so ``_as_float`` returns it unchanged
  (``superleader/routing.py:25-30``, read 2026-12-15) and ``_seat_key``
  puts it straight into the ranking tuple
  (``superleader/routing.py:60-72``, 2026-12-15); ``route`` then picks
  ``min(candidates, key=_seat_key)`` (``superleader/routing.py:112``,
  2026-12-15) and every comparison with NaN is False, so the winner is
  input-order-dependent - a NaN-cost seat listed first beats a known
  2.0-cost seat, listed second it loses. Measured live 2026-12-15 (this
  run): nan-first -> ``nanseat``, known-first -> ``known`` (same board,
  two orders, two winners); ``cost='nan'`` and ``cost=Decimal('NaN')``
  behave the same; ``cost=float('-inf')`` also wins as cheapest. The
  house fix already exists in siblings: ``model_pick.py:418-421``
  (2026-12-15) maps NaN and -inf ranking values to +inf ("without this,
  NaN comparisons make the order depend on input order"), and
  ``model_score.py:570-576`` (2026-12-15) does the same.
- DATA: existing pins cover junk/None/missing/+inf-adjacent behaviour
  only (``tests/test_routing.py:1-62`` and
  ``tests/test_routing_edge.py:71-96``, read 2026-12-15); no NaN-cost
  case exists in either file (grep, 2026-12-15). Baseline measured
  2026-12-15 (this run): ``tests/test_routing.py`` +
  ``tests/test_routing_edge.py`` = 26 passed. Dated sources read
  2026-12-15: ``superleader/routing.py:11-13`` (messy input treated as
  absent, never fatal), ``superleader/routing.py:25-30``,
  ``superleader/routing.py:60-72``, ``superleader/routing.py:112``,
  ``tests/test_routing_edge.py:71-96``,
  ``superleader/model_pick.py:418-421``,
  ``superleader/model_score.py:562-578``,
  ``superleader/model_filter.py:85-102``.
- PLAN: (1) this test file first, watch it fail (``--runxfail``);
  (2) apply the READY-PATCH below temporarily, watch it and the routing
  pins pass; (3) revert ``superleader/routing.py`` so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchor test passes now (pins the neighbouring contract,
  incl. a lone NaN-cost seat still routing); 4 NaN/-inf-cost tests fail
  red now for the order-dependent winner and pass green with the patch;
  full suite green; ``git status`` shows only this file added by this
  row (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe below with a named winner; at least 5 dated
  source lines above.

READY-PATCH (apply to ``superleader/routing.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/routing.py
    +++ b/superleader/routing.py
    @@ after the module docstring
    +import math
    +
     def _as_int(value, default=0):
    @@ _seat_key, after the cost line routing.py:69
             cost = 0.0 if raw is None else _as_float(raw, default=float('inf'))
    +        if math.isnan(cost) or cost == float('-inf'):
    +            cost = float('inf')
             return (cost, _as_int(seat.get('rating', 0)), str(seat.get('name', '')))

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - sink NaN/-inf costs to +inf inside ``_seat_key`` (patch
   above): a NaN or -inf "cost" is not a readable price, so the seat
   joins the junk-cost class that already sorts last
   (``tests/test_routing_edge.py:71-80``, 2026-12-15), in either board
   order, while a lone such seat still routes (same pin, line 80).
   Identical to the landed sibling rule in ``model_pick.py:418-421``
   (2026-12-15) and ``model_score.py:570-576`` (2026-12-15) - one
   branch, no caller changes, ``_as_float`` contract untouched.
2. Return the default from ``_as_float`` for every non-finite value -
   rejected: ``_as_float`` is a generic cast whose only caller today is
   the cost line (``routing.py:69``, 2026-12-15); a blanket
   non-finite->default rule would silently turn a legitimate +inf
   (which sorts last correctly today) into whatever default a future
   caller passes, and it still needs a separate -inf decision. The
   ranking site is where the ordering rule lives (both siblings fix it
   there).
3. Exclude NaN-cost seats from candidacy - rejected: it breaks the
   pinned lone-junk-seat behaviour (only seat on the board is still
   used, ``tests/test_routing_edge.py:80``, 2026-12-15) and the module
   rule "must route (or route no one) instead of crashing"
   (``routing.py:11-13``, 2026-12-15) - an unknown price is not an
   unfit seat.
4. Treat NaN cost as free (0.0), like missing/None - rejected:
   missing means "no price recorded" (pinned free,
   ``tests/test_routing_edge.py:83-87``, 2026-12-15); NaN means a price
   field held garbage, the junk class - rewarding it as cheapest is
   exactly the accident the junk-cost pin forbids.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 4 failed (NaN-cost seat wins when listed first but not
second; -inf cost wins cheapest), 1 passed (anchor). With the
READY-PATCH temporarily applied: this file plus
``tests/test_routing.py`` + ``tests/test_routing_edge.py`` all passed
under ``--runxfail``; patch then reverted
(``git checkout -- superleader/routing.py``), leaving this file only.
Normal mode on the shipped branch: this file 1 passed, 4 xfailed.
Full-suite CHECK result is stated on the row note / commit with the
checker sub-agent's own ``pytest -q`` run (2026-12-15); this file
contributes 1 passed + 4 xfailed of those totals - arithmetic, not a
re-measured baseline.
"""

from decimal import Decimal

import pytest

from superleader import routing

_XFAIL = pytest.mark.xfail(
    strict=True, reason="READY-PATCH: routing.py _seat_key NaN/-inf cost must sort last"
)


def _seat(name, rating, cost, busy=False):
    return {"name": name, "rating": rating, "cost": cost, "busy": busy}


def test_anchor_neighbouring_cost_contract_still_holds():
    """Anchor (passes now): the cost rules around the gap, kept by the patch.

    Junk cost sorts last in either order yet a lone junk-cost seat still
    routes; missing/None cost is free; +inf cost sorts last; a NaN rating
    counts as 0 (unfit for need 5) and a NaN need counts as 0, both
    without crashing (``_as_int`` catches the ValueError ``int(nan)``
    raises). A lone NaN-cost seat routes today and must keep routing
    after the patch sinks its key to +inf.
    """
    row = {"id": "r", "need": 5, "pinned": None}
    assert routing.route(row, [_seat("junk", 5, "cheap!"), _seat("known", 5, 2.0)]) == "known"
    assert routing.route(row, [_seat("known", 5, 2.0), _seat("junk", 5, "cheap!")]) == "known"
    assert routing.route(row, [_seat("only", 5, "cheap!")]) == "only"
    assert routing.route(row, [_seat("none", 5, None), _seat("priced", 5, 2.0)]) == "none"
    assert routing.route(row, [{"name": "absent", "rating": 5, "busy": False}, _seat("priced", 5, 2.0)]) == "absent"
    assert routing.route(row, [_seat("posinf", 5, float("inf")), _seat("known", 5, 2.0)]) == "known"
    assert routing.route(row, [_seat("known", 5, 2.0), _seat("posinf", 5, float("inf"))]) == "known"
    assert routing.route(row, [_seat("only-nan", 5, float("nan"))]) == "only-nan"
    assert routing.route(row, [_seat("nan-rating", float("nan"), 1.0)]) is None
    assert routing.route({"id": "r", "need": float("nan")}, [_seat("a", 5, 1.0)]) == "a"


@_XFAIL
def test_nan_cost_never_beats_a_known_cost_in_either_order():
    """FOUND BUG: a NaN cost wins or loses by board position, not by price.

    ``min`` with a NaN key compares False against everything, so the
    NaN-cost seat wins exactly when listed first. An unreadable price
    must sort last in both orders, like the pinned junk-cost seat.
    """
    row = {"id": "r", "need": 5, "pinned": None}
    nan_seat = _seat("nanseat", 5, float("nan"))
    known = _seat("known", 5, 2.0)
    assert routing.route(row, [dict(nan_seat), dict(known)]) == "known"
    assert routing.route(row, [dict(known), dict(nan_seat)]) == "known"


@_XFAIL
def test_nan_cost_spellings_all_sort_last():
    """FOUND BUG: every NaN spelling reaches the key as NaN.

    ``float('nan')``, the string ``'nan'`` and ``Decimal('NaN')`` all
    survive ``float()`` as NaN, so each must sink behind a known cost.
    """
    row = {"id": "r", "need": 5, "pinned": None}
    for bad_cost in (float("nan"), "nan", Decimal("NaN")):
        seats = [_seat("bad", 5, bad_cost), _seat("known", 5, 2.0)]
        assert routing.route(row, seats) == "known", bad_cost


@_XFAIL
def test_negative_inf_cost_never_beats_a_known_cost():
    """FOUND BUG: ``cost=float('-inf')`` is the cheapest key on the board.

    A per-hour price of -inf is garbage, not a bargain; the house rule
    sinks -inf with NaN (``model_pick.py:418``, 2026-12-15).
    """
    row = {"id": "r", "need": 5, "pinned": None}
    assert routing.route(row, [_seat("neginf", 5, float("-inf")), _seat("known", 5, 2.0)]) == "known"
    assert routing.route(row, [_seat("known", 5, 2.0), _seat("neginf", 5, float("-inf"))]) == "known"


@_XFAIL
def test_route_all_gives_the_known_cost_seat_the_first_row():
    """FOUND BUG: ``route_all`` inherits the order-dependent winner.

    With a NaN-cost seat listed first, the first row goes to the seat
    whose price nobody could read; the known-cost seat must take the
    first row and the unknown-cost seat only the leftover second row.
    """
    rows = [{"id": "r1", "need": 5}, {"id": "r2", "need": 5}]
    seats = [_seat("nanseat", 5, float("nan")), _seat("known", 5, 2.0)]
    assert routing.route_all(rows, seats) == {"r1": "known", "r2": "nanseat"}
