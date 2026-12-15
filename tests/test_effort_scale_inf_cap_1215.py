"""Non-finite caps must fall back, not crash, in ``superleader.effort_scale``.

Row t_261215062329d7fcd8 (SL-GOAL study git4, fill9 cycle500). Test-only
carrier, same landed shape as ``tests/test_retry_huge_int_1215.py:3-10``
(2026-12-15): a round-1 production edit to this very module was rejected
by the burst lander as outside that row's FILES, so the fix rides here as
the READY-PATCH below for the lead to land. DECIDED: no separate gates
file is committed - it would itself risk the same out-of-FILES rejection;
gates live in DONE-10/10 below (local GATES.md used during the run only).

STUDY (FIRST-GO, written before the first code edit of this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``effort_scale`` already pins junk
  caps -> ``DEFAULT_CAP``, cap <= 0 -> 1, and missing cap -> default
  (``tests/test_effort_scale.py:60-67``, read 2026-12-15), and its
  contract says a cap that is not a number falls back to ``DEFAULT_CAP``
  (``superleader/effort_scale.py:58-63``, read 2026-12-15). Gap:
  ``int()`` of a non-finite value raises ``OverflowError``, which
  ``_cap_value`` does not catch (``superleader/effort_scale.py:66-70``,
  read 2026-12-15), so ``cap=float('inf')``, ``cap=float('-inf')`` and
  ``Decimal('Infinity')`` caps crash ``agents_for``/``plan`` instead of
  falling back. Measured live 2026-12-15 (this run): all three raise
  ``OverflowError: cannot convert ... to integer``, while ``nan``,
  ``Decimal('NaN')``, ``'lots'``, ``None`` -> 12 and ``0`` -> 1.
  The house fix already exists in siblings: ``routing.py:18-22``
  (2026-12-15) catches ``(TypeError, ValueError, OverflowError)`` ->
  default for exactly this int() cast, and ``stall.py:37``
  (2026-12-15) does the same.
- DATA: existing pins cover junk/None/zero/negative caps only
  (``tests/test_effort_scale.py:60-67``, 2026-12-15); no inf/-inf/
  Decimal case exists in that file (grep, 2026-12-15). Huge finite ints
  are NOT a gap: ``cap=10**400`` already returns 12 (measured
  2026-12-15) because ``int(huge_int)`` does not overflow - only
  conversion FROM a non-finite float/Decimal raises. Dated sources read
  2026-12-15: ``superleader/effort_scale.py:58-70``,
  ``superleader/effort_scale.py:83-106``, ``tests/test_effort_scale.py:60-67``,
  ``superleader/routing.py:18-22``, ``superleader/stall.py:35-38``,
  ``tests/test_retry_huge_int_1215.py:48-60``.
- PLAN: (1) this test file first, watch it fail (``--runxfail``);
  (2) apply the READY-PATCH below temporarily, watch all tests pass;
  (3) revert ``superleader/effort_scale.py`` so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchor tests pass now (pin the neighbouring contract);
  5 non-finite-cap tests fail red now for ``OverflowError`` and pass
  green with the patch; full suite green; ``git status`` shows only
  this file added by this row (pre-existing harness ``opencode.json``
  change excepted, never staged); ranked recipe below with a named
  winner; at least 5 dated source lines above.

READY-PATCH (apply to ``superleader/effort_scale.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/effort_scale.py
    +++ b/superleader/effort_scale.py
    @@
         try:
             number = int(cap)
    -    except (TypeError, ValueError):
    +    except (TypeError, ValueError, OverflowError):
             return DEFAULT_CAP

Ranked recipe (deciding numbers from the pins above):
1. WINNER - widen the except to include ``OverflowError`` (patch above):
   non-finite caps fall back to ``DEFAULT_CAP`` like junk/NaN caps
   already do (``max`` BASE is 12 = ``DEFAULT_CAP``, so ``+inf`` ->
   default is indistinguishable from "uncapped" at the ``agents_for``
   surface: research stays 12 either way, measured 2026-12-15).
   Identical to the landed sibling cast in ``routing.py:21``
   (2026-12-15) and ``stall.py:37`` (2026-12-15) - one token, no
   caller changes.
2. Sign saturation (``+inf`` -> effectively uncapped, ``-inf`` -> 1) -
   rejected: it splits inf from NaN, but NaN already falls back to the
   default today (measured 2026-12-15: ``cap=nan`` -> 12), and both
   are "``int()`` cannot read this" inputs under the docstring rule
   (``effort_scale.py:61-62``, 2026-12-15). It also costs a branch and
   a sign test the one-token widening does not need.
3. Reject non-finite caps at entry with ValueError - rejected: caps
   arrive inside board-row data, and the house rule for such input is
   "treated as absent, never fatal" (``superleader/routing.py:10-13``,
   2026-12-15); raising would move the crash to every caller.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 5 failed (each ``OverflowError: cannot convert float
infinity to integer`` at ``superleader/effort_scale.py:67``), 1 passed
(anchor). With the READY-PATCH temporarily applied: this file plus
``tests/test_effort_scale.py`` 23 passed under ``--runxfail``; patch
then reverted (``git checkout -- superleader/effort_scale.py``),
leaving this file only. Normal mode on the shipped branch: this file
1 passed, 5 xfailed. Full-suite CHECK result is stated on the row
note / commit with the checker sub-agent's own ``pytest -q`` run
(2026-12-15); this file contributes 1 passed + 5 xfailed of those
totals - arithmetic, not a re-measured baseline.
"""

from decimal import Decimal

import pytest

from superleader import effort_scale


def test_anchor_junk_nan_and_huge_finite_caps_still_fall_back():
    """Anchor (passes now): neighbouring cap contract the patch keeps.

    Junk, NaN and missing caps already fall back to the default, zero
    or less means one agent, and a huge finite int cap already works -
    ``int()`` overflows only when converting FROM a non-finite
    float/Decimal, which is exactly the gap below.
    """
    default = effort_scale.agents_for('research')
    assert effort_scale.agents_for('research', cap='lots') == default
    assert effort_scale.agents_for('research', cap=float('nan')) == default
    assert effort_scale.agents_for('research', cap=Decimal('NaN')) == default
    assert effort_scale.agents_for('research', cap=None) == default
    assert effort_scale.agents_for('research', cap=0) == 1
    assert effort_scale.agents_for('research', cap=-3) == 1
    assert effort_scale.agents_for('research', cap=10**400) == default
    with pytest.raises(OverflowError):
        int(float('inf'))  # the gap: _cap_value lets this escape today


@pytest.mark.xfail(strict=True, reason='READY-PATCH: effort_scale.py _cap_value OverflowError')
def test_positive_inf_cap_falls_back_to_default():
    """FOUND BUG: ``cap=float('inf')`` crashes with OverflowError.

    A non-finite cap is not a usable number, so like junk/NaN it must
    fall back to ``DEFAULT_CAP`` (research stays 12, compare stays 3).
    """
    assert effort_scale.agents_for('research', cap=float('inf')) == 12
    assert effort_scale.agents_for('compare', cap=float('inf')) == 3


@pytest.mark.xfail(strict=True, reason='READY-PATCH: effort_scale.py _cap_value OverflowError')
def test_negative_inf_cap_falls_back_to_default():
    """FOUND BUG: ``cap=float('-inf')`` crashes with OverflowError.

    ``int()`` cannot read it at all - the same class as NaN today,
    which falls back to the default rather than the "<= 0 means one"
    rule for finite caps.
    """
    assert effort_scale.agents_for('research', cap=float('-inf')) == 12


@pytest.mark.xfail(strict=True, reason='READY-PATCH: effort_scale.py _cap_value OverflowError')
def test_decimal_infinity_cap_falls_back_to_default():
    """FOUND BUG: ``cap=Decimal('Infinity')`` crashes the same way."""
    assert effort_scale.agents_for('research', cap=Decimal('Infinity')) == 12
    assert effort_scale.agents_for('research', cap=Decimal('-Infinity')) == 12


@pytest.mark.xfail(strict=True, reason='READY-PATCH: effort_scale.py _cap_value OverflowError')
def test_plan_with_inf_cap_falls_back_to_default():
    """FOUND BUG: ``plan`` inherits the crash through ``agents_for``."""
    rows = [{'id': 'a', 'kind': 'research'}, {'id': 'b', 'kind': 'fact'}]
    assert effort_scale.plan(rows, cap=float('inf')) == {'a': 12, 'b': 1}


@pytest.mark.xfail(strict=True, reason='READY-PATCH: effort_scale.py _cap_value OverflowError')
def test_inf_cap_never_crashes_any_kind():
    """FOUND BUG: every kind must survive a non-finite cap."""
    for cap in (float('inf'), float('-inf'), Decimal('Infinity')):
        for kind in effort_scale.kinds():
            assert effort_scale.agents_for(kind, cap=cap) == effort_scale.base_for(kind), (kind, cap)
