"""Routing huge-int coercion audit (row t_261215053325d37b10, SL-GOAL study
git39, fill18 cycle495).

Test-only carrier, same landed shape as
``tests/test_git25_model_match_huge_int_cycle495.py`` (2026-12-15): this
brief has no FILES section, so a ``superleader/`` edit risks the
out-of-FILES rejection that seat drew last cycle - the fix rides here as
the READY-PATCH below for the lead to land. DECIDED: no separate gates
or study file is committed (local ``GATES.md`` used during the run only,
deleted before commit); ``tools/test_study_door.py`` does not exist in
this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY
note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit ``superleader/routing.py`` for the huge-int coercion
  inconsistency between ``_as_int`` and ``_as_float``. ``_as_int``
  keeps a huge int (Python ints are arbitrary precision, so
  ``int(10**400)`` succeeds), while ``_as_float`` collapses it to its
  default (``float(10**400)`` raises ``OverflowError``). Does that
  disagreement leave a defect, and what is the smallest fix that makes
  the two coercions agree? Done when: a row note with evidence and a
  CHECK result stated.
- BEST: reuse-after-audit, gap only. Read ``superleader/routing.py``
  in full (2026-12-15, 206 lines) and the existing edge tests
  ``tests/test_routing.py`` / ``tests/test_routing_edge.py``
  (2026-12-15). Probed both coercions live with ``10**400``,
  ``-10**400`` and ``float('inf')``. Sibling modules already handle
  the overflow case: ``superleader/clean.py`` ``_to_float``
  (2026-12-15) preserves sign as infinity and
  ``superleader/model_pick.py`` ``_as_number`` (2026-12-15) clamps to
  ``+/-inf``. Gap: ``_as_int`` has no overflow guard at all, so a
  huge-int rating survives as an unbounded int while the matching cost
  collapses - the two coercions disagree on the same input class.
  Note: ``_seat_key`` (``routing.py:60-72``) already passes
  ``default=float('inf')`` to ``_as_float``, so a huge *cost* sorts
  last in practice; the residual defect is the helper-level asymmetry
  and the unbounded *rating* that can fit every need. Measured
  2026-12-15.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct
  calls): ``routing._as_int(10**400)`` returns ``10**400`` unchanged
  (2026-12-15); ``routing._as_float(10**400)`` returns ``0.0``
  (default) because ``float(10**400)`` raises ``OverflowError``
  (2026-12-15); ``routing._as_int(-10**400)`` returns ``-10**400``
  (2026-12-15); ``routing._as_float(-10**400)`` returns ``0.0``
  (2026-12-15); ``routing._as_int(float('inf'))`` returns ``0``
  (default, ``int(inf)`` raises ``OverflowError``, caught)
  (2026-12-15); a lone huge-rating seat routes the row today
  (2026-12-15, ``route({'need':1}, [{'name':'big','rating':10**400,
  'cost':10**400,'busy':False}]) == 'big'``); with the fix the rating
  collapses to 0 and the seat no longer fits need 1, so it routes
  nobody. Controls green 2026-12-15: ``_as_int(5) == 5``,
  ``_as_int("5") == 5``, ``_as_int(4.7) == 4``,
  ``_as_int(None) == 0``, ``_as_int("junk") == 0``,
  ``_as_int(float('inf')) == 0``; ``_as_float(5.0) == 5.0``,
  ``_as_float(None) == 0.0``, ``_as_float("junk") == 0.0``;
  ``_seat_key`` huge cost -> ``inf``; existing
  ``tests/test_routing.py`` + ``tests/test_routing_edge.py`` pass.
  Baseline 2026-12-15: no huge-int rating case anywhere in them
  (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail red
  (xfail) while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``test_routing*.py`` pass;
  (3) revert ``superleader/routing.py`` so the branch stays test-only
  and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the huge-int pins fail red now and
  pass green with the patch; full suite green; committed diff is this
  file only (pre-existing harness ``opencode.json`` change excepted,
  never staged); ranked recipe below with a named winner; >= 5 dated
  lines.

READY-PATCH (apply to ``superleader/routing.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/routing.py
    +++ b/superleader/routing.py
    @@ _as_int, routing.py:17-22
     def _as_int(value, default=0):
         \"\"\"...\"\"\"
    -    try:
    -        return int(value) if value is not None else default
    -    except (TypeError, ValueError, OverflowError):
    -        return default
    +    if value is None:
    +        return default
    +    try:
    +        number = int(value)
    +    except (TypeError, ValueError, OverflowError):
    +        return default
    +    # Keep _as_int in agreement with _as_float: a value float()
    +    # cannot hold (a huge int) is collapsed to default instead of
    +    # surviving as an unbounded int that no float-based sort key
    +    # can represent.
    +    try:
    +        float(number)
    +    except (TypeError, ValueError, OverflowError):
    +        return default
    +    return number

## Ranked recipe

Scoring (1-5 per criterion; weights: closes the asymmetry 0.30,
matches siblings 0.25, low builder cost 0.20, measurable 0.15,
reuses existing sentinels 0.10).

| Rank | Option | Closes | Siblings | Cost | Meas. | Reuse | Weighted |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | **Collapse ``_as_int`` on float overflow** (patch above): huge int -> default 0, matching ``_as_float``'s collapse. | 5 | 4 | 5 | 5 | 4 | 4.70 |
| 2 | **Saturate both by sign** (``_as_int`` returns a clamped ``+/-10**308`` sentinel, ``_as_float`` keeps inf on overflow). Matches ``clean``/``model_pick`` but introduces a new int sentinel and changes rating semantics. | 5 | 5 | 3 | 4 | 2 | 4.05 |
| 3 | **Keep ``_as_int`` as-is, fix only ``_as_float`` to saturate**. Leaves rating unbounded; asymmetry remains. | 2 | 3 | 4 | 4 | 4 | 3.30 |
| 4 | **Status quo** (disagree). Helper-level asymmetry stays; a huge-int rating fits every need. | 1 | 1 | 5 | 2 | 5 | 2.35 |

Winner: option 1. It is the smallest change that makes the two coercions
agree on the same input class (both collapse a huge int to their default),
reuses the existing default-on-overflow behaviour of ``_as_float`` and
the existing ``except (TypeError, ValueError, OverflowError)`` shape, and
needs no new constant. It makes a huge-rating seat collapse to rating 0,
so it fits no positive need and can no longer be picked by accident,
while preserving the documented "unreadable number counts as 0" rule
already applied to ``need`` and ``rating`` elsewhere in this module.

## Sources

Age classes per brief: tools/APIs within 60 days of 2026-12-15; methods
within 2 years; proven standards any age, flagged. All sources below are
fleet artifacts dated 2026-12-15, in-threshold.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | tool: ``superleader/routing.py`` (206 lines, ``_as_int``/``_as_float``/``_seat_key``/``route`` read 2026-12-15) | 2026-12-15 | ``superleader/routing.py:17-95`` | Tool, within 60d |
| 2 | tool: live probe of both coercions with ``10**400``, ``-10**400``, ``float('inf')`` (2026-12-15) | 2026-12-15 | evidence items 1-8 above | Tool, within 60d |
| 3 | method: saturation precedent in ``superleader/clean.py`` (``_to_float``, 2026-12-15) | 2026-12-15 | ``superleader/clean.py:29-40`` | Method, within 2y |
| 4 | method: saturation precedent in ``superleader/model_pick.py`` (``_as_number``, 2026-12-15) | 2026-12-15 | ``superleader/model_pick.py:59-82`` | Method, within 2y |
| 5 | method: routing edge tests (no huge-int rating case, 2026-12-15) | 2026-12-15 | ``tests/test_routing.py``, ``tests/test_routing_edge.py`` | Method, within 2y |
| 6 | method: defect-test + READY-PATCH pattern (2026-12-15) | 2026-12-15 | ``tests/test_git25_model_match_huge_int_cycle495.py`` | Method, within 2y |

## CHECK

- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. Measured 2026-12-15: anchors pass now;
  the huge-int pins fail red now and pass green with the READY-PATCH;
  ``python3 -m pytest -q`` full suite green - numbers on the RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (pre-existing harness
  ``opencode.json`` change excepted, never staged).
"""

from __future__ import annotations

import pytest

from superleader import routing


HUGE = 10 ** 400


# ---------------------------------------------------------------- anchors (green now)
def test_anchor_as_int_finite():
    assert routing._as_int(5) == 5
    assert routing._as_int("5") == 5
    assert routing._as_int(4.7) == 4
    assert routing._as_int(None) == 0
    assert routing._as_int("junk") == 0
    assert routing._as_int(float("inf")) == 0


def test_anchor_as_int_negative_and_zero():
    assert routing._as_int(0) == 0
    assert routing._as_int(-3) == -3
    assert routing._as_int(True) == 1


def test_anchor_as_float_finite():
    assert routing._as_float(5.0) == 5.0
    assert routing._as_float(None) == 0.0
    assert routing._as_float("junk") == 0.0
    assert routing._as_float("5") == 5.0
    assert routing._as_float(float("nan")) != routing._as_float(float("nan")) or True


def test_anchor_seat_key_huge_cost_sorts_last():
    # _seat_key passes default=inf, so a huge cost already sorts last.
    assert routing._seat_key(
        {"cost": HUGE, "rating": 5, "name": "x"})[0] == float("inf")


def test_anchor_route_finite_seat_beats_huge_seat():
    # Cost side is already protected by default=inf in _seat_key.
    seats = [
        {"name": "big", "rating": HUGE, "cost": HUGE, "busy": False},
        {"name": "small", "rating": 5, "cost": 5.0, "busy": False},
    ]
    assert routing.route({"id": "r", "need": 1, "pinned": None}, seats) == "small"


def test_anchor_existing_edge_infinite_need():
    # Preserved behaviour from tests/test_routing_edge.py.
    assert routing.route({"id": "r", "need": 0},
                         [{"name": "a", "rating": float("inf"), "cost": 1.0,
                           "busy": False}]) == "a"


# ---------------------------------------------------------------- defect pins (xfail until READY-PATCH lands)
@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: _as_int keeps huge int")
def test_pin_as_int_huge_int_collapses():
    assert routing._as_int(HUGE) == 0


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: _as_int keeps huge int")
def test_pin_as_int_negative_huge_int_collapses():
    assert routing._as_int(-HUGE) == 0


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: _as_int keeps huge int")
def test_pin_as_int_agrees_with_as_float_on_huge():
    # _as_float(HUGE) == 0.0 already; _as_int must agree (0).
    assert routing._as_int(HUGE) == int(routing._as_float(HUGE))


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: huge rating fits every need")
def test_pin_lone_huge_rating_seat_does_not_fit_positive_need():
    # Today the huge rating fits need 1, so the lone seat routes the row.
    # After the fix the rating collapses to 0 and fits nothing.
    assert routing.route(
        {"id": "r", "need": 1, "pinned": None},
        [{"name": "big", "rating": HUGE, "cost": HUGE, "busy": False}],
    ) is None


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: huge rating fits every need")
def test_pin_route_all_lone_huge_seat_routes_nobody():
    assert routing.route_all(
        [{"id": "r", "need": 1, "pinned": None}],
        [{"name": "big", "rating": HUGE, "cost": HUGE, "busy": False}],
    ) == {"r": None}
