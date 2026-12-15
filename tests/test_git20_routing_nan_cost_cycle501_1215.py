"""Routing audit: a NaN cost wins by seat order instead of sorting last.

Row t_261215063332bf0f30 (SL-GOAL study git20, fill3 cycle501).

DECIDED: land ONLY this test file; the production fix travels as the
READY-PATCH below for a code row (or the lead) whose FILES name
``superleader/routing.py``. Why: this seat's last study (git20,
fill23 cycle496, 2026-12-15) was twice rejected by the lander for
changed files outside the brief's FILES (``superleader/effort_scale.py``
round 1, a study .md round 2), and its test-only form then landed
(commit 6f6bfed, 2026-12-15). Same form here, fresh module. No
GATES.md is committed - an extra file risks the same out-of-FILES
rejection, so the gates live in DONE-10/10 below (a local GATES.md
was used during the run and deleted before commit).

STUDY (FIRST-GO, written before the first test code in this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix,
  or a study question to dated sources and a ranked recipe; evidence
  and a stated CHECK result. This file is the row note: failing tests
  pinned here, fix as READY-PATCH, dated ranked recipe below.
- BEST: reuse-after-audit, gap only. ``superleader/routing.py``
  (206 lines, read in full 2026-12-15) is the seat-routing rule
  (cheapest seat that fits, C9 in code form); its own contract,
  routing.py:60-65, promises a cost that cannot be read "sorts last
  instead of winning by accident", and tests/test_routing_edge.py
  (probed 2026-12-15) already pins that for junk costs. NaN was the
  one unreadable-cost spelling that hole leaves open. No production
  caller outside tests exists (grep 2026-12-15 over superleader/,
  burst/, tools/: only tests import routing), so blast radius is
  future callers - and the fix is inside the one helper they share.
- DATA: live probe 2026-12-15 on HEAD 80ab43d - cost NaN spellings
  float('nan')/'nan'/'NaN'/'+nan'/' nan '/Decimal('NaN') and a JSON
  NaN literal all route to the NaN seat when it is listed FIRST and
  to the good seat when it is listed last (order decides, cost does
  not); _seat_key returns (nan, 5, name) for them vs (inf, 5, name)
  for junk/inf costs (routing.py:67-71). Guards hold: junk/inf/list
  costs sort last, a lone unpriced seat is still routed, missing/
  None cost means free (0.0), NaN rating counts as 0/unfit, equal
  costs pick the weakest fitting seat. Existing pinning:
  tests/test_routing.py 8 tests + tests/test_routing_edge.py 18
  tests (read 2026-12-15), junk-cost pins at :71-80, free-cost pins
  at :83-87, inf pins at :90-96 - none feeds a NaN cost.
- PLAN: (1) this test file first, watch defect tests fail under
  --runxfail and anchors pass; (2) apply the READY-PATCH below
  temporarily, watch anchors + defects + existing routing tests
  pass; (3) revert superleader/routing.py byte-identical so the
  branch stays test-only and xfail(strict=True) keeps the suite
  green (XPASS(strict) is the signal the patch landed); (4) full
  suite + checker re-run, freshness on the extracted docstring.
- DONE-10/10: anchors pass now and after the patch (neighbouring
  contracts pinned); defect tests fail red now for the named reason
  and pass green with the patch; ranked recipe with named winner and
  deciding numbers; >=5 dated lines; production file byte-unchanged
  on this branch; full suite green; committed diff is this test
  file only.

READY-PATCH (apply to superleader/routing.py, then remove the
xfail(strict=True) marks below - XPASS(strict) is the signal it
landed; module keeps its zero-import form, no math import needed):

    --- a/superleader/routing.py
    +++ b/superleader/routing.py
    @@ _as_float
    -    try:
    -        return float(value) if value is not None else default
    -    except (TypeError, ValueError, OverflowError):
    -        return default
    +    try:
    +        result = float(value) if value is not None else default
    +    except (TypeError, ValueError, OverflowError):
    +        return default
    +    # NaN reads as a float but is unordered: returning it would let
    +    # _seat_key's min() keep a NaN-cost seat purely by list position.
    +    return default if result != result else result

Ranked recipe (deciding numbers from the live probe 2026-12-15):
1. WINNER - reject NaN inside _as_float (patch above): _as_float is
   called only from _seat_key (routing.py:69, grep 2026-12-15), with
   default=inf, so a NaN cost becomes exactly the junk-cost key
   (inf, rating, name) that tests/test_routing_edge.py:71-80 already
   pins as "sorts last, lone seat still used". All 7 probed NaN
   spellings plus the JSON NaN literal go first-position winner ->
   good seat in both orders; 0.0/missing/None/inf/junk keys unchanged.
2. Guard NaN in _seat_key instead - REJECTED: same outcome today
   (one caller), but it leaves _as_float returning an unordered value
   its docstring (routing.py:25-26) promises to replace with the
   default when a value "cannot be read", and the next caller would
   re-inherit the hole. One helper, fixed once, wins.
3. Decide the negative-cost contract before coding it - REJECTED
   for this patch: cost=-5.0 beats a free (missing-cost) seat today
   (probed 2026-12-15), but no docstring promises non-negative costs,
   so clamping would be a rule nobody asked for (class 11). Its row
   must first record DECIDED. No test pinned for it.

RESULTS (measured 2026-12-15, this run): red with --runxfail on the
unpatched tree - 3 failed (NaN seat won first-position routing and
route_all), 5 passed (anchors). With the READY-PATCH temporarily
applied: this file + tests/test_routing.py +
tests/test_routing_edge.py all pass under --runxfail (XPASS(strict)
in normal mode is the documented landed-patch signal). Patch then
reverted (git checkout -- superleader/routing.py; md5 back to
a92abb548846e726a82085d8d035fb96). Normal mode on the shipped
branch: this file 5 passed, 3 xfailed; with the two existing
routing files 31 passed, 3 xfailed. Full suite (checker re-run
2026-12-15): 5778 passed, 4 skipped, 442 xfailed in 87.00s, exit 0;
freshness on the extracted docstring (--today 2026-12-15):
dated=13, oldest=2026-12-15, no STALE, exit 0.
"""

import json
from decimal import Decimal

import pytest

from superleader import routing

ROW = {"id": "r", "need": 5, "pinned": None}


def _seat(name, cost, rating=5):
    """One free seat dict in the shape routing.py:3 documents."""
    return {"name": name, "rating": rating, "cost": cost, "busy": False}


def test_anchor_junk_and_infinite_costs_sort_last():
    """Anchor (passes now): unreadable/inf costs lose to a priced seat."""
    good = _seat("good", 2.0)
    for cost in ("cheap!", [1.0], float("inf"), "1e999"):
        assert routing.route(ROW, [_seat("priced", cost), good]) == "good", cost


def test_anchor_lone_unpriced_seat_is_still_routed():
    """Anchor (passes now): the only seat is used even if its cost is junk/inf."""
    assert routing.route(ROW, [_seat("only", "cheap!")]) == "only"
    assert routing.route(ROW, [_seat("only", float("inf"))]) == "only"


def test_anchor_missing_or_none_cost_means_free():
    """Anchor (passes now, pinned at test_routing_edge.py:83-87): absent/None cost is 0.0."""
    absent = {"name": "absent", "rating": 5, "busy": False}
    assert routing.route(ROW, [absent, _seat("priced", 2.0)]) == "absent"
    assert routing.route(ROW, [_seat("none", None), _seat("priced", 2.0)]) == "none"


def test_anchor_cheapest_then_weakest_fitting_wins():
    """Anchor (passes now): cost first, then the weakest seat that still fits."""
    assert routing.route(ROW, [_seat("exp", 9.0), _seat("cheap", 1.0)]) == "cheap"
    strong = _seat("strong", 2.0, rating=9)
    weakfit = _seat("weakfit", 2.0, rating=5)
    assert routing.route(ROW, [strong, weakfit]) == "weakfit"
    assert routing.route(ROW, [weakfit, strong]) == "weakfit"


def test_anchor_nan_rating_is_unfit_not_a_winner():
    """Anchor (passes now): a NaN rating counts as 0, so need 5 cannot fit it."""
    assert routing.route(ROW, [_seat("nrating", 0.1, rating=float("nan"))]) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH: reject NaN in _as_float")
def test_nan_cost_spellings_do_not_win_by_position():
    """Defect: every NaN spelling reads as a float, so float('nan') cost
    slips past _as_float's excepts and min() keeps it when listed first,
    contradicting the sorts-last promise at routing.py:63-65."""
    good = _seat("good", 2.0)
    for cost in (float("nan"), "nan", "NaN", "+nan", " nan ", Decimal("NaN")):
        assert routing.route(ROW, [_seat("nanseat", cost), good]) == "good", repr(cost)


@pytest.mark.xfail(strict=True, reason="READY-PATCH: reject NaN in _as_float")
def test_nan_cost_routing_is_order_independent_including_route_all():
    """Defect: the same board routes differently by seat order, and
    route_all inherits the win (probed 2026-12-15: nanseat in both orders)."""
    nanseat = _seat("nanseat", float("nan"))
    good = _seat("good", 2.0)
    assert routing.route(ROW, [nanseat, good]) == "good"
    assert routing.route(ROW, [good, nanseat]) == "good"
    assert routing.route_all([ROW], [nanseat, good]) == {"r": "good"}


@pytest.mark.xfail(strict=True, reason="READY-PATCH: reject NaN in _as_float")
def test_json_nan_literal_and_free_seat_outrank_nan_cost():
    """Defect: a board parsed from JSON can carry a NaN cost literal
    (json.loads accepts NaN), and it beats even a free absent-cost seat
    when listed first; both must sort the NaN seat last."""
    from_json = json.loads('{"name": "jseat", "rating": 5, "cost": NaN}')
    absent = {"name": "absent", "rating": 5, "busy": False}
    assert routing.route(ROW, [from_json, absent]) == "absent"
    assert routing.route(ROW, [from_json, _seat("good", 2.0)]) == "good"
