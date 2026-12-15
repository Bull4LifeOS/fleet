"""Effort-scale audit: separator spellings mis-size, infinite caps crash.

Row t_261215053834fcfd16 (SL-GOAL study git20, fill23 cycle496). This is
the round after two burst_lander FIXes on this row, quoted verbatim:

- round 1: "FIX: changed files outside the brief's FILES:
  superleader/effort_scale.py [burst_lander round 1]" (relayed 2026-12-15)
- round 2: "FIX: changed files outside the brief's FILES:
  studies/git20-effort-scale-audit-cycle496-1215.md [burst_lander
  round 2]" (relayed 2026-12-15; that study file is commit 1194b12 on
  origin/burst/t_261215053834fcfd16, withdrawn here, never landed)

DECIDED: change form, keep scope - land ONLY this test file. The module
fix travels as the READY-PATCH below for a code row (or the lead) whose
FILES name ``superleader/effort_scale.py``; the same test-only pattern
landed for this cohort at tests/test_retry_huge_int_1215.py:1-63
(2026-12-15, git10) and tests/test_git38_verdict_cluster_timing_1214.py
(2026-12-14). No GATES.md is committed: an extra file risks the same
out-of-FILES rejection, so the gates live in DONE-10/10 below (a local
GATES.md was used during the run and deleted before commit).

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet tool/module to a failing test and a fix, or one
  study question to dated sources and a ranked recipe; evidence and a
  stated CHECK result. Round-2 FIX narrows it: the study-file form is
  out, so this file is the row note - failing tests pinned here, fix as
  READY-PATCH, dated ranked recipe below.
- BEST: reuse-after-audit, gap only. Same module rounds 1-2 audited
  (``superleader/effort_scale.py``, 106 lines, read in full 2026-12-15),
  so no new search cost; every claim re-probed live this run (S02: new
  base 4b50ac6 vs round-2 base 70ba9f6, module md5 identical,
  9ab32804330761776c894c4723a1232b both, measured 2026-12-15, plus a
  Decimal-infinity probe round 2 left unscanned). No production caller
  outside tests exists (grep 2026-12-15 over superleader/, burst/,
  tools/: zero non-test hits), so blast radius is future callers.
- DATA: live probe 2026-12-15 on HEAD 4b50ac6 - 'trade-off'/'trade_off'/
  'trade off' -> 1 (want 3); 'deep  dive'/'deep TAB dive'/'deep--dive'/
  'deep - dive'/'_research_' -> 1 (want 12); cap=+inf/-inf/Decimal-inf
  -> OverflowError (want fallback 12 per :61-62); guards hold: 'deep-
  dive'/'DEEP DIVE' -> 12, 'tradeoff' -> 3, cap=nan/'lots'/'3.5'/None
  -> 12, cap=0/-3/True -> 1, cap=3.9 truncation holds. Existing suite
  tests/test_effort_scale.py: 17 tests, pins only single-separator
  spelling (:28-31) and 'lots'/0/-3 caps (:64-67), read 2026-12-15.
- PLAN: (1) this test file first, watch defect tests fail (--runxfail);
  (2) apply the READY-PATCH below temporarily, watch all tests pass;
  (3) revert superleader/effort_scale.py so the branch stays test-only
  and the xfail(strict=True) marks keep the suite green (XPASS(strict)
  is the signal the patch landed); (4) full suite + checker re-run.
- DONE-10/10: anchors pass now (pin neighbouring contracts); 3 defect
  tests fail red now for the named reasons and pass green with the
  patch; ranked recipe with named winner and deciding numbers; >=5
  dated lines; production file byte-unchanged on this branch; full
  suite green; committed diff is this test file only.

READY-PATCH (apply to superleader/effort_scale.py, then remove the
xfail(strict=True) marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/effort_scale.py
    +++ b/superleader/effort_scale.py
    @@ (module imports) add:  import re
         'tradeoff': 'compare',
    +    'trade_off': 'compare',
         'research': 'research',
    @@ _kind_of
    -    text = str(kind).strip().lower().replace('-', '_').replace(' ', '_')
    +    text = re.sub(r'[\\s\\-_]+', '_', str(kind).strip().lower()).strip('_')
    @@ _cap_value
    -    except (TypeError, ValueError):
    +    except (TypeError, ValueError, OverflowError):
             return DEFAULT_CAP

Ranked recipe (deciding numbers from the live probe 2026-12-15):
1. WINNER - catch OverflowError in _cap_value (patch above): cap=inf,
   -inf and Decimal('Infinity') crash today ("cannot convert float
   infinity to integer", superleader/effort_scale.py:67-68) instead of
   the documented fall-back to DEFAULT_CAP (:61-62) that nan/'lots'
   already get. One tuple entry, zero change for passing caps.
2. Collapse separator runs in _kind_of + add the 'trade_off' alias
   (patch above): 8 spellings mis-size today (3 compare spellings and
   5 research spellings all return 1 instead of 3/12) because :52
   turns runs into '__' and ALIASES has 'tradeoff' but no 'trade_off'
   (:36). Falsifiable: each spelling in the defect tests goes 1 -> 3
   or 1 -> 12.
3. Decide the plan() messy-row contract before coding it - REJECTED
   for this patch: plan() with id-less rows returns {None: 12} (counts
   collide, :104-105) and an unhashable id raises TypeError (:105),
   both probed 2026-12-15. No production caller exists to honour, so
   any behaviour picked here would be a rule nobody asked for; its
   row must first record DECIDED. No test pinned for it.

RESULTS (measured 2026-12-15, this run): red with --runxfail on the
unpatched tree - 3 failed (assert 1 == 12 / 1 == 3 mis-sizes, and
OverflowError on inf caps), 3 passed (anchors). With the READY-PATCH
temporarily applied: this file + tests/test_effort_scale.py 23 passed
under --runxfail; in normal mode the 3 defect tests XPASS(strict) =
FAILED, which is the documented landed-patch signal. Patch then
reverted (git checkout -- superleader/effort_scale.py; md5 back to
9ab32804330761776c894c4723a1232b). Normal mode on the shipped branch:
this file 3 passed, 3 xfailed; targeted with tests/test_effort_scale.py
20 passed, 3 xfailed. Full suite (checker re-run 2026-12-15): 5730 passed, 4 skipped, 412
xfailed in 88.90s, exit 0; freshness on the extracted docstring
(--today 2026-12-15): dated=12, oldest=2026-12-14, no STALE, exit 0.
"""

import math
from decimal import Decimal

import pytest

from superleader import effort_scale


def test_anchor_kinds_and_unknown_kind():
    """Anchor (passes now): known kinds size 1/3/12, unknown is one agent."""
    assert effort_scale.kinds() == ('fact', 'compare', 'research')
    assert effort_scale.agents_for('fact') == 1
    assert effort_scale.agents_for('compare') == 3
    assert effort_scale.agents_for('research') == 12
    assert effort_scale.agents_for('banana') == 1
    assert effort_scale.agents_for(None) == 1


def test_anchor_bad_caps_fall_back():
    """Anchor (passes now): nan/junk/None caps fall back, <=0 caps give one."""
    assert effort_scale.agents_for('research', cap=math.nan) == 12
    assert effort_scale.agents_for('research', cap='lots') == 12
    assert effort_scale.agents_for('research', cap='3.5') == 12
    assert effort_scale.agents_for('research', cap=None) == 12
    assert effort_scale.agents_for('research', cap=0) == 1
    assert effort_scale.agents_for('research', cap=-3) == 1
    assert effort_scale.agents_for('research', cap=True) == 1
    assert effort_scale.agents_for('compare', cap=3.9) == 3


def test_anchor_single_separator_spellings():
    """Anchor (passes now): single-separator spellings already size right."""
    assert effort_scale.agents_for('deep-dive') == 12
    assert effort_scale.agents_for('DEEP DIVE') == 12
    assert effort_scale.agents_for('tradeoff') == 3


@pytest.mark.xfail(strict=True, reason="READY-PATCH: catch OverflowError in _cap_value")
def test_cap_infinities_fall_back_to_default():
    """Defect: int(inf) raises OverflowError past the documented fallback."""
    assert effort_scale.agents_for('research', cap=math.inf) == 12
    assert effort_scale.agents_for('research', cap=-math.inf) == 12
    assert effort_scale.agents_for('research', cap=Decimal('Infinity')) == 12


@pytest.mark.xfail(strict=True, reason="READY-PATCH: trade_off alias in ALIASES")
def test_tradeoff_separator_spellings_size_as_compare():
    """Defect: 'trade-off'/'trade_off'/'trade off' normalise to an unaliased token."""
    for spelling in ('trade-off', 'trade_off', 'trade off'):
        assert effort_scale.agents_for(spelling) == 3, spelling


@pytest.mark.xfail(strict=True, reason="READY-PATCH: collapse separator runs in _kind_of")
def test_separator_runs_size_as_research():
    """Defect: separator runs/tabs/edge '_' become '__' and miss 'deep_dive'."""
    for spelling in ('deep  dive', 'deep\tdive', 'deep--dive', 'deep - dive', '_research_'):
        assert effort_scale.agents_for(spelling) == 12, spelling
