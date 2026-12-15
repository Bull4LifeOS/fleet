"""Huge-int delays must saturate, not crash, in ``superleader.retry``.

Row t_261215053823f2d320 (SL-GOAL study git10, fill23 cycle496). Round 2:
round 1 edited ``superleader/effort_scale.py``, which the burst lander
rejected as outside the brief's FILES; that commit was reset off this
branch. This round changes ONLY this new test file, and carries the
production fix as the READY-PATCH below for the lead to land - the same
test-only pattern as ``tests/test_study_freshness_check.py:35-63``
(2026-12-15). DECIDED: no separate gates file - an extra file would itself
risk the same out-of-FILES rejection, so the gates live in DONE-10/10.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet tool/module to a failing test and a fix. Scope
  narrowed by the round-1 FIX: audit ``superleader/retry.py`` instead.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``retry.py`` already pins junk ->
  fallback, negatives/NaN -> 0, over-cap -> ``MAX_DELAY`` (30.0), and its
  contract states no argument a user passes can crash or hang the retry
  loop (``superleader/retry.py:47-49``, read 2026-12-15). Gap: ``float()``
  of a huge int raises ``OverflowError``, which ``_clamp_delay`` does not
  catch (``superleader/retry.py:22-25``, read 2026-12-15), so a hostile
  ``retry_after`` or a huge ``base`` crashes out of the handler and masks
  the original exception. Measured live 2026-12-15 (this run):
  ``retry_after=10**400`` and ``base=10**400`` both ->
  ``OverflowError: int too large to convert to float``, sleeps ``[]``.
  The same defect class was already accepted as a bug, and fixed, in the
  siblings ``tests/test_pace_edge.py:283-293`` (2026-12-15) and
  ``tests/test_model_score_edge.py:100-112`` (2026-12-15).
- DATA: existing pins cover huge-but-finite values only -
  ``tests/test_retry_edge.py:232`` (2026-12-15) uses ``10**12`` -> sleeps
  ``[30.0]``; ``:283-293`` (2026-12-15) covers ``base=1e9``/``inf`` floats;
  ``:330`` (2026-12-15) covers the string ``'9'*400`` (-> inf -> 30.0).
  No ``10**400`` int case exists anywhere (grep, 2026-12-15). Dated
  sources read 2026-12-15: ``superleader/retry.py:14-30``,
  ``superleader/retry.py:47-49``, ``superleader/retry.py:75-77``,
  ``tests/test_retry_edge.py:218-257``, ``tests/test_retry_edge.py:283-293``.
- PLAN: (1) this test file first, watch it fail (``--runxfail``);
  (2) apply the READY-PATCH below temporarily, watch all tests pass;
  (3) revert ``superleader/retry.py`` so the branch stays test-only and
  the ``xfail(strict=True)`` marks keep the suite green; (4) full suite.
- DONE-10/10: anchor test passes now (pins the neighbouring contract);
  4 huge-int tests fail red now for ``OverflowError`` and pass green
  with the patch; full suite green; ``git status`` shows only this file
  added by this row (pre-existing harness ``opencode.json`` change
  excepted, never staged); ranked recipe below with a named winner.

READY-PATCH (apply to ``superleader/retry.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/retry.py
    +++ b/superleader/retry.py
    @@
         try:
             value = float(value)
    +    except OverflowError:
    +        # float(10**400) overflows; saturate by sign like inf/-inf do.
    +        return MAX_DELAY if value > 0 else 0.0
         except (TypeError, ValueError):
             return fallback

Ranked recipe (deciding numbers from the pins above):
1. WINNER - saturate by sign in ``_clamp_delay`` (patch above): huge
   positive -> 30.0, matching the pinned ``10**12`` -> ``[30.0]`` case
   (``tests/test_retry_edge.py:249-257``, 2026-12-15); huge negative ->
   0.0, matching pinned negative handling; junk still -> fallback.
2. Return ``fallback`` on ``OverflowError`` - rejected: a huge
   ``retry_after`` would then sleep the backoff (0.5) instead of the
   capped 30.0 the existing pins require for large values.
3. Reject huge ints at entry with TypeError/ValueError - rejected:
   ``retry_after`` arrives from a hostile server header
   (``superleader/retry.py:76``, 2026-12-15), not from our caller, so
   entry validation cannot cover it; saturation at the clamp covers both
   reachable paths (``base * 2**i`` at :75 and ``retry_after`` at :76).

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 4 failed (each ``OverflowError: int too large to convert
to float`` at ``superleader/retry.py:23``), 1 passed (anchor). With the
READY-PATCH temporarily applied: this file 5 passed under ``--runxfail``,
and ``tests/test_retry.py`` + ``tests/test_retry_edge.py`` + this file
49 passed under ``--runxfail``; patch then reverted
(``git checkout -- superleader/retry.py``), leaving this file only.
Normal mode on the shipped branch: this file 1 passed, 4 xfailed; full
suite 5728 passed, 4 skipped, 413 xfailed (this file contributes
1 passed + 4 xfailed of those totals - arithmetic, not a re-measured
baseline).
"""

import pytest

from superleader import retry


def record_sleeps():
    """Return a (list, sleep) pair that records delays instead of waiting."""
    sleeps = []
    return sleeps, sleeps.append


def flaky(fail_times, exc, result='ok'):
    """Build a callable failing ``fail_times`` times with ``exc`` then succeeding."""
    calls = []

    def fn():
        calls.append(1)
        if len(calls) <= fail_times:
            raise exc
        return result

    return fn, calls


def test_anchor_finite_huge_values_still_cap_at_max_delay():
    """Anchor (passes now): values float() can hold already cap/fall back.

    Pins the neighbouring contract the patch must not change: a large
    finite ``retry_after`` caps at 30.0, and ``float(10**400)`` is the
    one input class that overflows instead of saturating.
    """
    class Err(Exception):
        retry_after = 10**12

    sleeps, sleep = record_sleeps()
    fn, _calls = flaky(1, Err('boom'))
    assert retry.call(fn, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [30.0]
    with pytest.raises(OverflowError):
        float(10**400)  # the gap: _clamp_delay lets this escape today


@pytest.mark.xfail(strict=True, reason='READY-PATCH: retry.py _clamp_delay OverflowError')
def test_huge_positive_retry_after_saturates_to_max_delay():
    """FOUND BUG: ``retry_after=10**400`` crashes with OverflowError.

    A hostile server header carrying a huge int must saturate to the
    30.0 cap (like ``10**12`` does), never mask the original error.
    """
    class Err(Exception):
        retry_after = 10**400

    sleeps, sleep = record_sleeps()
    fn, calls = flaky(1, Err('boom'))
    assert retry.call(fn, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [30.0]
    assert len(calls) == 2


@pytest.mark.xfail(strict=True, reason='READY-PATCH: retry.py _clamp_delay OverflowError')
def test_huge_negative_retry_after_saturates_to_zero():
    """FOUND BUG: ``retry_after=-(10**400)`` crashes with OverflowError.

    Negative delays become 0 (sleep rejects negatives); a huge negative
    int must do the same, by sign saturation.
    """
    class Err(Exception):
        retry_after = -(10**400)

    sleeps, sleep = record_sleeps()
    fn, _calls = flaky(1, Err('boom'))
    assert retry.call(fn, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [0.0]


@pytest.mark.xfail(strict=True, reason='READY-PATCH: retry.py _clamp_delay OverflowError')
def test_huge_positive_base_saturates_to_max_delay():
    """FOUND BUG: ``base=10**400`` crashes on the first backoff computation.

    ``base * (2 ** i)`` stays a huge int, so the clamp itself overflows;
    every backoff must saturate to the 30.0 cap instead.
    """
    sleeps, sleep = record_sleeps()
    fn, calls = flaky(2, ValueError('boom'))
    assert retry.call(fn, base=10**400, retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [30.0, 30.0]
    assert len(calls) == 3


@pytest.mark.xfail(strict=True, reason='READY-PATCH: retry.py _clamp_delay OverflowError')
def test_huge_negative_base_saturates_to_zero():
    """FOUND BUG: ``base=-(10**400)`` crashes the same way, by sign -> 0.0."""
    sleeps, sleep = record_sleeps()
    fn, _calls = flaky(1, ValueError('boom'))
    assert retry.call(fn, base=-(10**400), retry_if=lambda e: True, sleep=sleep) == 'ok'
    assert sleeps == [0.0]
