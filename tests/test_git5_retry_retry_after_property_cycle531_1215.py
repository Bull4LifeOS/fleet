"""``superleader.retry.call`` must not let a raising ``retry_after`` accessor
mask the exception it is retrying (row t_261215114956abc35d, SL-GOAL study
git5, fill 5 empty burst seats cycle531).

Test-only carrier, the same landed shape as this cycle's siblings
``tests/test_git48_review_raising_str_cycle531_1215.py`` and
``tests/test_git45_review_env_bypass_conditional_cycle531_1215.py``
(2026-12-15): the brief names no FILES entry under ``superleader/``, so the
production fix rides below as the READY-PATCH for the lead to land and this
commit is this test file only.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing pins here plus the commit sha
  of this file on landing) and the CHECK result stated below.
- BEST: reuse-after-audit, gap only. ``retry.call`` reads a caller-supplied
  delay hint with ``getattr(exc, 'retry_after', None)`` at
  ``superleader/retry.py:76`` (read 2026-12-15). The loop's own contract says
  "no argument a user passes can crash or hang the retry loop"
  (``superleader/retry.py:47-49``) and the line's comment promises "junk
  values fall back" (``superleader/retry.py:74``). ``getattr``'s default
  only covers a *missing* attribute: when ``retry_after`` is a computed
  property (a wrapper parsing a Retry-After header) or a ``__getattr__``
  hook that itself raises, the raised error escapes the ``except`` block,
  the retry loop aborts after ONE attempt with no sleep, and the original
  exception is masked by the accessor's error. The three sibling studies
  (``tests/test_retry_huge_int_1215.py``,
  ``tests/test_git4_retry_backoff_overflow_1215.py``, and
  ``tests/test_retry_edge.py``) pin only *values* of ``retry_after``
  (missing, None, 0, 30, junk, huge ints) - never an accessor that raises.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  an exception whose ``retry_after`` property raises ``RuntimeError`` makes
  ``retry.call(fn, attempts=3, retry_if=..., sleep=rec)`` raise
  ``RuntimeError`` after exactly 1 call and 0 sleeps, masking the original
  ``Boom`` - the loop's documented "re-raise the last exception once the
  attempts are exhausted" never runs. A ``__getattr__`` that raises
  ``TypeError`` behaves the same. Controls green 2026-12-15: missing
  ``retry_after`` -> sleeps ``[0.5, 1.0]``; ``retry_after=None`` -> ``[0.5]``;
  ``retry_after=7`` -> ``[7.0]``; ``retry_after='junk'`` -> ``[0.5]``.
- PLAN: (1) this carrier first: anchors pass, the three defect pins fail red
  under ``--runxfail``; (2) apply the READY-PATCH below temporarily, watch
  this file plus ``tests/test_retry.py``, ``tests/test_retry_edge.py`` and
  the two cycle carriers pass; (3) revert ``superleader/retry.py``
  byte-identical so the branch stays test-only and the ``xfail(strict=True)``
  marks keep the suite green; (4) checker sub-agent runs the full suite.
- DONE-10/10: all 5 anchors pass now; the 3 defect pins fail red now and
  pass green with the patch; full suite green; committed diff is this file
  only (the pre-existing harness ``opencode.json`` edit stays unstaged);
  every function this file adds has a test; the docstring states what and
  why; >= 5 dated lines (reference 2026-12-15).

READY-PATCH (apply to ``superleader/retry.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/retry.py
    +++ b/superleader/retry.py
    @@ call, retry.py:74-77
    -            # retry_after (seconds) wins over backoff; junk values fall back.
    -            fallback = _clamp_delay(base * (2 ** i), 0.0)
    -            delay = _clamp_delay(getattr(exc, 'retry_after', None), fallback)
    +            # retry_after (seconds) wins over backoff; junk values fall back.
    +            # getattr's default covers only a MISSING attribute, so read the
    +            # hint through the same fail-back guard the rest of this module
    +            # uses: an accessor that raises must not mask the retried error.
    +            try:
    +                retry_after = getattr(exc, 'retry_after', None)
    +            except Exception:
    +                retry_after = None
    +            fallback = _clamp_delay(base * (2 ** i), 0.0)
    +            delay = _clamp_delay(retry_after, fallback)

Ranked recipe (2026-12-15): winner = guard the ``retry_after`` read with
``try/except Exception`` and treat an unreadable hint as missing, so the
loop keeps its backoff and re-raises the original exception. Rejected
alternatives: (1) let the accessor's error propagate - rejected because the
module's contract forbids any caller-passed value crashing the loop and the
accessor error masks the real failure; (2) fall back to ``repr(exc)``
parsing - rejected because scraping a header out of a repr re-implements the
coercion ``_clamp_delay`` already does; (3) drop ``retry_after`` support -
rejected because ``tests/test_retry.py`` pins a server-sent delay being
honoured (``tests/test_retry.py:76+``, the 429 -> sleep 7 pin). Existing
in-tree precedent for the guard style: ``superleader/pace.py:_readings``
(``try`` around a hostile iterable), ``superleader/dm_rules.py:_coerce_text``
and ``superleader/model_pick.py:_safe_str`` (str coercion guarded,
2026-12-15).

## Limits

- Only the ``retry_after`` access in ``call`` was probed; ``_clamp_delay``'s
  own coercion gaps (huge ints) are already pinned by the two cycle
  carriers named above and stay out of scope here.
- The pins use local raising property / ``__getattr__`` classes standing in
  for a real HTTP wrapper; this audit prices the code path, not traffic.

## Sources

- `superleader/retry.py:14-30` - ``_clamp_delay`` and its junk-fallback contract.
- `superleader/retry.py:33-49` - ``call`` and its "no argument can crash or
  hang the retry loop" contract.
- `superleader/retry.py:74-77` - the unguarded ``getattr(exc, 'retry_after')``.
- `tests/test_retry_edge.py:59-73` - pins missing and ``None`` retry_after
  only (values, never a raising accessor).
- `tests/test_retry_edge.py:218-260` - pins retry_after value boundaries.
- `tests/test_retry_huge_int_1215.py` - pins huge-int delays (sibling study).
- `tests/test_git4_retry_backoff_overflow_1215.py` - pins backoff overflow
  (sibling study).
- Live probe - measured this run, 2026-12-15.

## CHECK

- Brief CHECK (row): run the row checks and paste pass/fail numbers here.
  Measured 2026-12-15, this row, unpatched HEAD: this file alone ->
  ``python3 -m pytest -q tests/test_git5_retry_retry_after_property_cycle531_1215.py``
  -> 5 passed, 3 xfailed; the same file under ``--runxfail`` -> 3 failed,
  5 passed (the three defect pins fail live, ``RuntimeError: retry_after
  property boom`` escaping ``call``). With the READY-PATCH temp-applied:
  this file under ``--runxfail`` -> 8 passed, and the retry siblings
  (``tests/test_retry.py``, ``tests/test_retry_edge.py``,
  ``tests/test_retry_huge_int_1215.py``,
  ``tests/test_git4_retry_backoff_overflow_1215.py``,
  ``tests/test_webhook_retry.py``, ``tests/test_webhook_retry_edge.py``) ->
  120 passed, 11 xfailed, all still green; the module was then reverted
  byte-identical (``git diff superleader/retry.py`` -> 0 lines) and the
  strict marks restored, so the branch is test-only. Full suite on this
  worktree at that commit: ``python3 -m pytest -q`` -> 6104 passed,
  4 skipped, 817 xfailed (baseline before this row: 6099 passed,
  4 skipped, 814 xfailed; the delta is exactly this file's 5 passes and
  3 xfails). Study worker selftest: ``python3 study/worker.py --selftest``
  -> ``study worker selftest: 14 of 14``.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15; the harness
  ``opencode.json`` edit stays unstaged, never committed).
"""

import pytest

from superleader import retry


def _record_sleeps():
    """Return (slept_list, sleep_fn): sleep_fn records instead of sleeping."""
    slept = []

    def sleep(delay):
        slept.append(delay)

    return slept, sleep


def _flaky(fail_times, exc, result="ok"):
    """Return (fn, calls): fn raises exc the first fail_times calls, then
    returns result; calls records each invocation."""
    calls = []

    def fn():
        calls.append(1)
        if len(calls) <= fail_times:
            raise exc
        return result

    return fn, calls


# An exception whose delay hint is a computed property that raises while it
# computes: the shape of a real Retry-After header parser that breaks.
class _RaisingPropertyAfter(Exception):
    @property
    def retry_after(self):
        raise RuntimeError("retry_after property boom")


# An exception whose hint lives behind __getattr__ and raises a non-Attribute
# error: getattr's default only rescues AttributeError.
class _RaisingGetattrAfter(Exception):
    def __getattr__(self, name):
        if name == "retry_after":
            raise TypeError("retry_after getattr boom")
        raise AttributeError(name)


# A class whose property raises on the first failure and yields a real value
# on the second: the hint must be read per failure, never cached poisoned.
class _MixedAfter(Exception):
    def __init__(self, value):
        super().__init__("rate limited")
        self._value = value

    @property
    def retry_after(self):
        if self._value is None:
            raise RuntimeError("retry_after property boom")
        return self._value


PATCH = ("READY-PATCH pending: guard the ``getattr(exc, 'retry_after', None)`` "
         "read in superleader/retry.py:call with try/except Exception and fall "
         "back to the backoff delay (fill 5 empty burst seats cycle531, git5)")
xfail_raising_after = pytest.mark.xfail(strict=True, reason=PATCH)


# ---------------------------------------------------------------- anchors (green now)
def test_anchor_missing_retry_after_uses_backoff():
    """With no retry_after attribute the delays are base, 2*base, ..."""
    slept, sleep = _record_sleeps()
    fn, calls = _flaky(2, ValueError("boom"))
    assert retry.call(fn, attempts=3, base=0.5,
                      retry_if=lambda e: True, sleep=sleep) == "ok"
    assert slept == [0.5, 1.0]
    assert len(calls) == 3


def test_anchor_retry_after_none_falls_back():
    """A retry_after of None falls back to the backoff delay."""
    class Err(Exception):
        retry_after = None

    slept, sleep = _record_sleeps()
    fn, calls = _flaky(1, Err("boom"))
    assert retry.call(fn, attempts=2, base=0.5,
                      retry_if=lambda e: True, sleep=sleep) == "ok"
    assert slept == [0.5]


def test_anchor_retry_after_value_is_honoured():
    """A usable retry_after (7) is slept as-is, well under the 30s cap."""
    class Err(Exception):
        retry_after = 7

    slept, sleep = _record_sleeps()
    fn, calls = _flaky(1, Err("boom"))
    assert retry.call(fn, attempts=2, base=0.5,
                      retry_if=lambda e: True, sleep=sleep) == "ok"
    assert slept == [7.0]


def test_anchor_retry_after_junk_value_falls_back():
    """A junk retry_after value ('soon') falls back to the backoff delay."""
    class Err(Exception):
        retry_after = "soon"

    slept, sleep = _record_sleeps()
    fn, calls = _flaky(1, Err("boom"))
    assert retry.call(fn, attempts=2, base=0.5,
                      retry_if=lambda e: True, sleep=sleep) == "ok"
    assert slept == [0.5]


def test_anchor_last_exception_reraised_when_attempts_exhausted():
    """The original exception is re-raised once attempts are exhausted."""
    fn, calls = _flaky(9, ValueError("original boom"))
    slept, sleep = _record_sleeps()
    with pytest.raises(ValueError, match="original boom"):
        retry.call(fn, attempts=3, base=0.5,
                   retry_if=lambda e: True, sleep=sleep)
    assert len(calls) == 3
    assert slept == [0.5, 1.0]


# ---------------------------------------------------------------- defect pins (xfail until READY-PATCH lands)
@xfail_raising_after
def test_pin_raising_property_retry_after_keeps_retrying():
    """A raising retry_after property must not abort the loop or mask the error.

    Why: ``getattr(exc, 'retry_after', None)`` (retry.py:76) only defaults
    when the attribute is missing; a property that raises propagates out of
    the handler, so the loop stops after one attempt with no sleep and the
    caller sees the property's RuntimeError instead of the retried one.
    """
    slept, sleep = _record_sleeps()
    fn, calls = _flaky(2, _RaisingPropertyAfter("rate limited"))
    assert retry.call(fn, attempts=3, base=0.5,
                      retry_if=lambda e: True, sleep=sleep) == "ok"
    assert len(calls) == 3
    assert slept == [0.5, 1.0]


@xfail_raising_after
def test_pin_raising_getattr_retry_after_reraises_original():
    """A raising __getattr__ hint must leave the original exception intact.

    Why: same unguarded read; ``getattr``'s default rescues AttributeError
    only, so a __getattr__ raising TypeError escapes ``call`` after one
    attempt and masks the exception the loop must re-raise.
    """
    fn, calls = _flaky(9, _RaisingGetattrAfter("rate limited"))
    slept, sleep = _record_sleeps()
    with pytest.raises(_RaisingGetattrAfter):
        retry.call(fn, attempts=3, base=0.5,
                   retry_if=lambda e: True, sleep=sleep)
    assert len(calls) == 3
    assert slept == [0.5, 1.0]


@xfail_raising_after
def test_pin_hint_is_read_per_failure_not_cached_poisoned():
    """Each failure reads the hint fresh: raise, then 9, gives [0.5, 9.0].

    Why: with the guard, an unreadable first hint falls back for that
    attempt only; a later readable value must still be honoured.
    """
    hints = [None, 9]
    state = {"n": 0}
    calls = []

    def fn():
        calls.append(1)
        state["n"] += 1
        if len(calls) <= 2:
            raise _MixedAfter(hints[state["n"] - 1])
        return "ok"

    slept, sleep = _record_sleeps()
    assert retry.call(fn, attempts=3, base=0.5,
                      retry_if=lambda e: True, sleep=sleep) == "ok"
    assert slept == [0.5, 9.0]