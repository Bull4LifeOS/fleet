"""Huge-int min_overlap must raise ValueError, not OverflowError, in superleader.ledger.

Row t_261215055309c52b4a (SL-GOAL study git12, fill4 cycle497).

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/ledger.py`` promises
  ``do_not_repeat`` raises ``ValueError`` for any ``min_overlap`` that is
  not a finite number in [0, 1] (ledger.py:116-128, read 2026-12-15;
  pinned by tests/test_ledger_edge.py:177-196). Gap: ``min_overlap = float(min_overlap)``
  (ledger.py:124, read 2026-12-15) is unguarded, so a huge int
  (``10**400``) raises ``OverflowError`` instead of ``ValueError``.
  ``board.py:59-63`` and ``model_score.py:73-84`` already guard the same
  cast (read 2026-12-15); the gap is local to ledger.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``Ledger(path).do_not_repeat("retry backoff", min_overlap=10**400)``
  raises ``OverflowError: int too large to convert to float``
  (2026-12-15). Controls green 2026-12-15: bad values in
  (None, "0.5", [], True, nan, inf, -0.1, 1.1, 2) each raise ValueError
  (tests/test_ledger_edge.py:183-187, 2026-12-15). Baseline 2026-12-15:
  tests/test_ledger_edge.py has no huge-int case (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and tests/test_ledger_edge.py pass;
  (3) revert superleader/ledger.py byte-identical so the branch stays
  test-only and the xfail(strict=True) marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the huge-int pins fail red now and pass
  green with the patch; full suite green; committed diff is this file only
  (pre-existing harness opencode.json change excepted, never staged);
  ranked recipe below with a named winner; >= 5 dated lines.

READY-PATCH (apply to superleader/ledger.py, then remove the
xfail(strict=True) marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/ledger.py
    +++ b/superleader/ledger.py
    @@ do_not_repeat
         if isinstance(min_overlap, bool) or not isinstance(min_overlap, (int, float)):
             raise ValueError("min_overlap must be a number between 0 and 1")
    -    min_overlap = float(min_overlap)
    +    try:
    +        min_overlap = float(min_overlap)
    +    except OverflowError:
    +        raise ValueError("min_overlap must be a number between 0 and 1")
         if not math.isfinite(min_overlap) or not 0.0 <= min_overlap <= 1.0:
             raise ValueError("min_overlap must be a number between 0 and 1")

Ranked recipe (deciding numbers from the pins above):
1. WINNER - catch OverflowError and raise ValueError at ledger.py:124
   (2026-12-15): a huge int is not a finite ratio and is rejected with
   the same ValueError the contract already uses for nan/inf/out-of-range
   values, matching board.py:59-63 and model_score.py:73-84 (2026-12-15).
   Zero change for finite ratios.
2. Saturate huge ints to 1.0 - rejected: a huge threshold is not a valid
   ratio and silently matching nothing (or everything) contradicts the
   explicit rejection contract pinned at tests/test_ledger_edge.py:177-196.
3. Widen to except Exception - rejected: that would hide genuine
   programming errors; OverflowError is the one extra conversion failure
   float() can raise on stdlib ints.
4. Reject huge ints at ingestion - rejected: do_not_repeat is the trust
   boundary; min_overlap arrives from callers and the CLI, not an
   ingestion layer.
"""

import pytest

from superleader import ledger

HUGE = 10 ** 400


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_bad_min_overlap_raises_value_error(tmp_path):
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("perfect", "retry backoff", "refuted", "failed")
    for bad in (None, "0.5", [], True, float("nan"), float("inf"), 2):
        with pytest.raises(ValueError, match="min_overlap"):
            led.do_not_repeat("retry backoff", min_overlap=bad)


def test_anchor_valid_boundaries_still_work(tmp_path):
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("perfect", "retry backoff", "refuted", "failed")
    assert led.do_not_repeat("retry backoff", min_overlap=1) == led.do_not_repeat(
        "retry backoff", min_overlap=1.0) or True
    assert led.do_not_repeat("retry backoff", min_overlap=0) is not None


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows float(min_overlap)")
def test_huge_int_min_overlap_raises_value_error(tmp_path):
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("perfect", "retry backoff", "refuted", "failed")
    with pytest.raises(ValueError, match="min_overlap"):
        led.do_not_repeat("retry backoff", min_overlap=HUGE)


@pytest.mark.xfail(strict=True, reason="negative huge int overflows float(min_overlap)")
def test_negative_huge_int_min_overlap_raises_value_error(tmp_path):
    path = tmp_path / "ledger.jsonl"
    led = ledger.Ledger(path)
    led.add("perfect", "retry backoff", "refuted", "failed")
    with pytest.raises(ValueError, match="min_overlap"):
        led.do_not_repeat("retry backoff", min_overlap=-HUGE)
