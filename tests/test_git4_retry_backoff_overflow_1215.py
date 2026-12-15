"""Exponential backoff in ``superleader.retry.call`` must not crash on overflow.

Row t_261215073317fb5dcf (SL-GOAL study git4, fill1 cycle507). Test-only
carrier, same landed shape as ``tests/test_retry_huge_int_1215.py`` (2026-12-15):
this round changes ONLY this new test file; the production fix ships as the
READY-PATCH below for the lead to land, because module paths sit outside a
burst seat's FILES. DECIDED: no committed GATES.md - the gates live in
DONE-10/10 below; a temporary local GATES.md is deleted before commit and
the harness ``opencode.json`` edit stays unstaged, never committed.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``retry._clamp_delay`` already pins
  junk -> fallback, negatives/NaN -> 0, over-cap -> ``MAX_DELAY`` (30.0),
  and its contract says no argument a user passes can crash or hang the
  retry loop (``superleader/retry.py:47-49``, read 2026-12-15). The
  sibling study ``tests/test_retry_huge_int_1215.py`` (2026-12-15) already
  pins ``retry_after=10**400`` and ``base=10**400`` crashing
  ``_clamp_delay`` via ``OverflowError`` (``retry.py:22-25``). Gap found
  this round: even after that sibling's patch lands, the backoff itself is
  computed as ``base * (2 ** i)`` *before* ``_clamp_delay`` sees it
  (``superleader/retry.py:75``, read 2026-12-15), so an ``attempts`` large
  enough to push the exponent past the float range raises
  ``OverflowError: int too large to convert to float`` out of ``call`` and
  masks the original exception. Measured live 2026-12-15 (this run):
  ``retry.call(boom, attempts=2000, base=0.5, retry_if=lambda e: True,
  sleep=lambda d: None)`` crashes at i=1025 with that OverflowError after
  1025 calls, instead of completing all 2000 and re-raising ``ValueError``.
  A second, defensive gap: ``_clamp_delay`` catches only
  ``(TypeError, ValueError)`` (``retry.py:22-23``, read 2026-12-15), so a
  ``retry_after`` whose ``__float__`` raises ``OverflowError`` escapes the
  handler too - the same defect class the sibling already accepts as a bug.
- DATA: dated sources read 2026-12-15: ``superleader/retry.py:14-30``
  (``_clamp_delay``), ``superleader/retry.py:47-49`` (contract), ``:66-80``
  (``call`` loop, backoff line :75), ``tests/test_retry.py:146-160``
  (backoff sequence pin ``[0.5, 1.0]``), ``tests/test_retry_huge_int_1215.py``
  (sibling study, 2026-12-15). Measured live 2026-12-15 (this run):
  crash at attempts=2000 (i=1025); attempts=100 completes (no overflow);
  ``_clamp_delay`` with an OverflowError-raising object escapes unpatched.
- PLAN: (1) this test file first, watch the bug tests fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file plus ``tests/test_retry.py`` and
  ``tests/test_retry_edge.py`` pass; (3) revert ``superleader/retry.py`` so
  the branch stays test-only and the ``xfail(strict=True)`` marks keep the
  suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: anchor tests pass now (pin the neighbouring contract); 2
  bug tests fail red now (OverflowError escapes) and pass green with the
  patch; full suite green; committed diff is this file only (pre-existing
  harness ``opencode.json`` change excepted, never staged); ranked recipe
  below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/retry.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/retry.py
    +++ b/superleader/retry.py
    @@ _clamp_delay, retry.py:20-26
         try:
             value = float(value)
    -    except (TypeError, ValueError):
    +    except (TypeError, ValueError, OverflowError):
             return fallback
    +    # float() of an overflowing int/value never reaches here, but a
    +    # value that converts to inf is already capped below; nothing else.
    @@ call, retry.py:74-76
    -            fallback = _clamp_delay(base * (2 ** i), 0.0)
    +            try:
    +                raw_fallback = base * (2 ** i)
    +            except (OverflowError, ValueError):
    +                raw_fallback = None
    +            fallback = (MAX_DELAY if raw_fallback is None
    +                        else _clamp_delay(raw_fallback, 0.0))

Ranked recipe (deciding evidence from the pins above):
1. WINNER - wrap the backoff multiplication in try/except and saturate to
   ``MAX_DELAY`` (patch above): once ``base * 2**i`` overflows, the true
   backoff is already far above the 30 s cap (``retry.py:12-13``,
   2026-12-15), so capping at ``MAX_DELAY`` matches the cap the module
   already applies to every other oversized delay, with no caller changes
   and no change to the ``[0.5, 1.0]`` sequence pinned at
   ``tests/test_retry.py:158`` (2026-12-15). Widening ``_clamp_delay``'s
   except to ``(TypeError, ValueError, OverflowError)`` closes the sibling
   defensive gap in the same one-token edit (``retry.py:22-23``,
   2026-12-15).
2. Cap the exponent instead (``2 ** min(i, 1023)``) - rejected: it still
   overflows when ``base`` itself is huge (``base=1e200``), and it bakes a
   magic number into the backoff that the try/except avoids; the cap at
   ``MAX_DELAY`` is the single source of truth.
3. Validate ``attempts`` up front and reject huge values - rejected: the
   module validates ``attempts`` as an int >= 1 (``retry.py:52-56``,
   2026-12-15) but deliberately sets no upper bound, and adding one would be
   a new cap the brief did not ask for (class 11); the contract is "no
   argument a user passes can crash", not "no large attempt count".
4. Catch ``OverflowError`` only at the top of ``call`` - rejected: it would
   swallow the overflow and re-raise the original exception early, losing
   the retry attempts the caller asked for; the try/except keeps retrying up
   to ``attempts`` with a saturated delay instead.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 2 failed (backoff overflow at attempts=2000; _clamp_delay
OverflowError-raising object escapes). With the READY-PATCH temporarily
applied: both pass, plus ``tests/test_retry.py`` and ``tests/test_retry_edge.py``
stay green. Normal mode on the shipped branch: this file 2 xfailed (its
anchor tests pass). Full-suite CHECK result is stated on the row note /
commit from the checker sub-agent's own ``pytest -q`` run (2026-12-15).
"""

import pytest

from superleader import retry
from superleader.files_disjoint import files_of

_XFAIL = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: retry.call must saturate backoff overflow at MAX_DELAY "
           "and _clamp_delay must catch OverflowError",
)


class _Overflowing:
    def __float__(self):
        raise OverflowError("boom")


def test_anchor_backoff_sequence_unchanged():
    calls = []

    def fn():
        calls.append(1)
        if len(calls) < 3:
            raise ValueError("boom")
        return "ok"

    sleeps = []
    assert retry.call(fn, retry_if=lambda e: True,
                      sleep=lambda d: sleeps.append(d)) == "ok"
    assert sleeps == [0.5, 1.0]


def test_anchor_clamp_delay_junk_returns_fallback():
    assert retry._clamp_delay("not-a-number", 2.0) == 2.0


def test_anchor_clamp_delay_negative_returns_zero():
    assert retry._clamp_delay(-5, 2.0) == 0.0


def test_anchor_clamp_delay_over_cap_returns_max():
    assert retry._clamp_delay(100, 2.0) == 30.0


@_XFAIL
def test_backoff_large_attempts_does_not_overflow():
    calls = {"n": 0}

    def boom():
        calls["n"] += 1
        raise ValueError("x")

    with pytest.raises(ValueError):
        retry.call(boom, attempts=2000, base=0.5,
                   retry_if=lambda e: True, sleep=lambda d: None)
    assert calls["n"] == 2000


@_XFAIL
def test_clamp_delay_overflowing_object_returns_fallback():
    assert retry._clamp_delay(_Overflowing(), 7.0) == 7.0
