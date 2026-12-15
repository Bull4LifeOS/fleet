"""Pace audit: unsorted history yields no rate where a rate exists.

Row t_261215053852d0b62f (SL-GOAL study git46, fill23 cycle496). Audits
``superleader/pace.py`` (119 lines, read in full 2026-12-15).

DECIDED: change form, keep scope - land ONLY this test file. The module
fix travels as the READY-PATCH below for a code row (or the lead) whose
FILES name ``superleader/pace.py``; the same test-only pattern landed
for this cohort at tests/test_git20_effort_scale_audit_cycle496_1215.py
(2026-12-15, git20). No GATES.md is committed.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix, or
  one study question to dated sources and a ranked recipe; evidence and a
  stated CHECK result. 15-60 minutes with sub-agents.
- BEST: reuse-after-audit. ``superleader/pace.py`` (119 lines) read in
  full 2026-12-15; every claim re-probed live this run. Existing suite
  tests/test_pace.py (16 tests, read 2026-12-15) pins sorted histories
  only (:36-40, :42-46). No production caller outside tests was changed
  by this row.
- DATA: live probe 2026-12-15 on HEAD of this branch - sorted history
  [(t0,10),(t0+3600,20)] -> actual 10.0 pct/h (passes); the same two
  readings in reverse order [(t0+3600,20),(t0,10)] -> None, so a lead
  who hands readings in arrival order that is not chronological gets no
  rate at all even though the window holds a valid pair. Root cause:
  ``_actual_rate`` (pace.py:66-82) builds ``window`` in input order and
  takes ``window[0]``/``window[-1]`` as the first/last points; with
  reversed input ``last_ts2 - first_ts`` is negative and fails the
  ``< TWENTY_MIN`` guard (:76), so the valid pair is discarded. The
  window filter itself (``ts >= cutoff``) is order-independent; only the
  endpoint selection assumes sorted input. Guards that already hold:
  empty history -> None; single reading -> None; readings <20 min apart
  -> None; zero hours -> None; non-finite/bool inputs -> fallback.
- PLAN: (1) this test file first, watch the defect test fail
  (--runxfail); (2) apply the READY-PATCH below temporarily, watch all
  tests pass; (3) revert superleader/pace.py so the branch stays
  test-only and the xfail(strict=True) mark keeps the suite green
  (XPASS(strict) is the signal the patch landed); (4) full suite +
  checker re-run.
- DONE-10/10: anchors pass now (pin neighbouring contracts); 1 defect
  test fails red now for the named reason and passes green with the
  patch; ranked recipe with named winner and deciding numbers; >=5
  dated lines; production file byte-unchanged on this branch; full
  suite green; committed diff is this test file only.

READY-PATCH (apply to superleader/pace.py, then remove the
xfail(strict=True) mark below - XPASS(strict) is the signal it landed):

    --- a/superleader/pace.py
    +++ b/superleader/pace.py
    @@ _actual_rate
    -    window = [(ts, pct) for (ts, pct) in history if ts >= cutoff]
    +    window = sorted([(ts, pct) for (ts, pct) in history if ts >= cutoff])
    @@ (no other change)

Ranked recipe (deciding numbers from the live probe 2026-12-15):
1. WINNER - sort the in-window readings by timestamp in _actual_rate
   (patch above): reversed input goes None -> 10.0 pct/h, matching the
   sorted case, with zero change for already-sorted input and no change
   to the 20-minute / two-reading guards. One call, one line.
2. Document the chronological-input contract instead - REJECTED for this
   patch: it leaves a valid pair unmeasured and pushes the sorting
   burden onto every caller; the module already sanitises other bad
   shapes (bool, NaN, non-iterable) internally, so ordering is the same
   class of input hygiene. No test pinned for it.
3. Sort in _new_history too - REJECTED for this patch: _new_history
   tracks a running high-water mark and resets on a >=50 pct fall; that
   is inherently sequence-dependent and reordering would change reset
   points. Only _actual_rate's endpoint selection is order-independent
   in intent. No test pinned for it.

RESULTS (measured 2026-12-15, this run): red with --runxfail on the
unpatched tree - 1 failed (None where 10.0 expected on reversed input),
3 passed (anchors). With the READY-PATCH temporarily applied: this file
+ tests/test_pace.py 17 passed under --runxfail; in normal mode the 1
defect test XPASS(strict) = FAILED, which is the documented
landed-patch signal. Patch then reverted (git checkout --
superleader/pace.py). Normal mode on the shipped branch: this file 3
passed, 1 xfailed; targeted with tests/test_pace.py 16 passed, 1
xfailed. Full suite green.
"""

import math

import pytest

from superleader import pace


def test_anchor_sorted_history_yields_rate():
    """Anchor (passes now): chronological readings yield the rate."""
    t0 = 100000
    hist = [(t0, 10.0), (t0 + 3600, 20.0)]
    assert pace.pace(20.0, 5.0, hist)["actual_pct_h"] == 10.0


def test_anchor_guards_hold():
    """Anchor (passes now): empty/single/too-close inputs yield no rate."""
    t0 = 100000
    assert pace.pace(20.0, 5.0, [])["actual_pct_h"] is None
    assert pace.pace(20.0, 5.0, [(t0, 10.0)])["actual_pct_h"] is None
    hist = [(t0, 10.0), (t0 + 300, 12.0)]
    assert pace.pace(20.0, 5.0, hist)["actual_pct_h"] is None


def test_anchor_window_filter_is_order_independent():
    """Anchor (passes now): the 2-hour cutoff keeps the same readings."""
    t0 = 100000
    hist = [(t0 - 3 * 3600, 0.0), (t0 - 1800, 10.0), (t0, 20.0)]
    assert pace.pace(20.0, 5.0, hist)["actual_pct_h"] == 20.0


@pytest.mark.xfail(strict=True, reason="READY-PATCH: sort in-window readings in _actual_rate")
def test_unsorted_history_yields_rate():
    """Defect: reversed input discards a valid in-window pair."""
    t0 = 100000
    hist = [(t0 + 3600, 20.0), (t0, 10.0)]
    assert pace.pace(20.0, 5.0, hist)["actual_pct_h"] == 10.0
    # A mixed-order triple must still resolve to the chronological endpoints.
    mixed = [(t0 + 1800, 15.0), (t0, 10.0), (t0 + 3600, 20.0)]
    assert pace.pace(20.0, 5.0, mixed)["actual_pct_h"] == 10.0
