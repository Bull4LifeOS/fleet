"""Huge-int timeouts must not crash ``landing_runner._coerce_timeout``.

Row t_261215053846310e92 (SL-GOAL study git44, fill23 cycle496). Test-only
carrier: this brief carries no ``FILES:`` heading, so ``files_of`` returns
``[]`` (measured 2026-12-15, ``superleader/files_disjoint.py``) and a
``superleader/`` edit risks the out-of-FILES rejection that sibling seats
drew this cycle; the fix rides here as the READY-PATCH below for the lead
to land. DECIDED: no committed ``GATES.md`` (a local one was used during
the run and deleted before commit) and the harness ``opencode.json`` edit
stays unstaged, never committed.

STUDY (FIRST-GO, written before the first body line of this file):

- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated (pass/fail numbers).
- BEST: reuse-after-audit, gap only. ``superleader/landing_runner.py``
  promises ``_coerce_timeout`` "Return *value* as a finite float timeout,
  or ``None``" (``landing_runner.py:311-335``, read 2026-12-15) and
  rejects non-finite values (NaN/inf, including the string ``"1e999"``)
  so a lander never crashes on a bad timeout. The existing edge tests pin
  those cases (``tests/test_landing_runner_edge.py:150-163``, read
  2026-12-15). Gap: the ``int``/``float`` branch calls ``float(value)``
  unguarded (``landing_runner.py:328``, read 2026-12-15), so a huge
  integer (``10**400``) raises ``OverflowError: int too large to convert
  to float`` instead of returning ``None``. The same hole propagates
  through ``_parse_call`` (``landing_runner.py:374-444``, read 2026-12-15),
  which builds the timeout for every ``run_tests`` call, so a row whose
  recorded timeout is a huge int crashes the lander instead of falling back
  to the 300s default. Sibling coercion helpers already handle this:
  ``_to_float`` in ``superleader/clean.py:29-45`` and ``_finite_number``
  in ``superleader/fleet_rate.py`` (read 2026-12-15) catch the overflow.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls,
  no network):
    * ``landing_runner._coerce_timeout(10**400)`` -> raises
      ``OverflowError: int too large to convert to float``.
    * ``landing_runner._coerce_timeout(-10**400)`` -> same raise.
    * ``landing_runner._parse_call((tmp,), {"timeout": 10**400})`` ->
      raises the same ``OverflowError`` (no fallback to the default).
    * Controls (already green, 2026-12-15): ``_coerce_timeout(10**308)``
      returns a finite float (no overflow); ``_coerce_timeout(100) == 100.0``;
      ``_coerce_timeout(float("nan")) is None``;
      ``_coerce_timeout("1e999") is None``; ``_coerce_timeout(True) is None``.
    * Baseline 2026-12-15: ``tests/test_landing_runner.py`` +
      ``tests/test_landing_runner_edge.py`` = 55 passed (measured).
- PLAN: (1) this test file first, watch the defect pins fail red under
  ``--runxfail`` while the anchors pass; (2) apply the READY-PATCH below
  temporarily, watch every pin pass; (3) revert
  ``superleader/landing_runner.py`` so the branch stays test-only and the
  ``xfail(strict=True)`` marks keep the suite green (XPASS(strict) is the
  signal the patch landed); (4) checker sub-agent runs the full suite and
  records its numbers.
- DONE-10/10: anchors pass now and after the patch; the three huge-int
  pins fail red now for the named reason and pass green with the patch;
  ``_parse_call`` falls back to the 300s default instead of raising; full
  suite green with its count recorded below; committed diff is this test
  file only (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe with a named winner; no new cap, config or
  dependency; >= 5 dated lines (2026-12-15).

READY-PATCH (apply to ``superleader/landing_runner.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/landing_runner.py
    +++ b/superleader/landing_runner.py
    @@ _coerce_timeout, landing_runner.py:326-330
         if isinstance(value, (int, float)):
    -        result = float(value)
    +        try:
    +            result = float(value)
    +        except (TypeError, ValueError, OverflowError):
    +            return None
         elif isinstance(value, str) and value.strip():

Ranked recipe (deciding numbers measured 2026-12-15):
1. WINNER - guard ``float(value)`` in the ``int``/``float`` branch of
   ``_coerce_timeout`` with ``except (TypeError, ValueError, OverflowError)``
   returning ``None`` (patch above). One hunk, mirrors ``_to_float``
   (``superleader/clean.py:29-45``) and ``_finite_number``
   (``superleader/fleet_rate.py``), both of which already swallow the
   overflow. ``_parse_call`` then falls back to the 300s default
   (``landing_runner.py:440-441``), so a lander with a huge recorded
   timeout keeps running instead of crashing. Verified RED->GREEN on
   this checkout before reverting.
2. Reject huge ints at the ``run_tests`` entry point instead - rejected:
   ``_coerce_timeout`` is the single choke point shared by keyword,
   positional and string timeouts; fixing only ``run_tests`` would leave
   ``_parse_call`` callers (and any direct caller) crashing, and would
   duplicate the guard.
3. Widen the ``except`` in the ``str`` branch too - rejected: ``float()``
   of a numeric string never raises ``OverflowError`` in CPython (it
   returns ``inf``, which ``math.isfinite`` already rejects), so the
   extra clause buys nothing and would only obscure the real fix.
4. Coerce via ``_to_float`` from ``clean`` - rejected: importing a
   sibling module's private helper couples two unrelated surfaces and
   changes the saturation semantics (``_to_float`` returns ``+inf`` for a
   huge positive int, which ``isfinite`` would then reject anyway, but
   only after the wrong intermediate value); the local guard is clearer.

CHECK (2026-12-15): python3 -m pytest -q -> 5819 passed, 4 skipped,
516 xfailed in 115.04s. This file alone: 2 passed, 3 xfailed.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from superleader import landing_runner


def test_coerce_timeout_moderate_int_is_finite():
    assert landing_runner._coerce_timeout(100) == 100.0
    assert landing_runner._coerce_timeout(0) == 0.0
    assert landing_runner._coerce_timeout(-5) == -5.0


def test_coerce_timeout_nonfinite_and_bad_inputs_are_none():
    assert landing_runner._coerce_timeout(float("nan")) is None
    assert landing_runner._coerce_timeout(float("inf")) is None
    assert landing_runner._coerce_timeout(float("-inf")) is None
    assert landing_runner._coerce_timeout("nan") is None
    assert landing_runner._coerce_timeout("inf") is None
    assert landing_runner._coerce_timeout("1e999") is None
    assert landing_runner._coerce_timeout(True) is None
    assert landing_runner._coerce_timeout(None) is None
    assert landing_runner._coerce_timeout("bogus") is None


@pytest.mark.xfail(strict=True, reason="huge int raises OverflowError until patched")
def test_coerce_timeout_huge_int_returns_none():
    assert landing_runner._coerce_timeout(10 ** 400) is None


@pytest.mark.xfail(strict=True, reason="huge int raises OverflowError until patched")
def test_coerce_timeout_huge_negative_int_returns_none():
    assert landing_runner._coerce_timeout(-(10 ** 400)) is None


@pytest.mark.xfail(strict=True, reason="huge int raises OverflowError until patched")
def test_parse_call_huge_int_timeout_falls_back_to_default(tmp_path):
    _path, timeout, _argv, _env = landing_runner._parse_call(
        (str(tmp_path),), {"timeout": 10 ** 400})
    assert timeout == landing_runner._DEFAULT_TIMEOUT
    assert timeout == 300.0
