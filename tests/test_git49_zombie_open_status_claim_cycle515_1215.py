"""A claim field beside an open status still classes a dead record as zombie.

Row t_261215091149eebd5c (SL-GOAL study git49 fill17 cycle515, 2026-12-15).
This branch changes ONLY this new test file; the production fix ships as the
READY-PATCH below for the lead to land, because module paths sit outside a
burst seat's FILES (round-1 FIX precedent: the FIX file is named in the study,
out of this seat's FILES, so only the tests/ carrier is committed). DECIDED:
no separate gates file and no studies/ md - the STUDY note lives in DONE-10/10
below and the harness opencode.json edit stays unstaged, never committed.
``tools/`` holds only ``study_freshness_check.py`` (no ``test_study_door.py``),
so no door pass is claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix; 15-60
  min; row note with evidence and a stated CHECK result. Blocked HELP rows on
  other seats are lander-side escapes: not touched. This seat's round-1 lead
  send-back was "changed files outside the brief's FILES: superleader/zombie.py
  [burst_lander round 1]", so this round changes only this carrier test file
  and leaves superleader/zombie.py untouched.
- BEST: reuse-after-audit, gap only. ``superleader/zombie.py`` (read in full
  2026-12-15) classifies an agent from its record. Its ``_CLAIMED_BY_EXCLUDED_STATUS``
  (zombie.py:80-82) already treats a ``claimed_by`` name as history when the
  row's own status says open/unclaimed/available/pending/queued
  (zombie.py:406-407). The same exclusion is NOT applied to the claim-field
  family (``claim``, ``claimed``, ``current_row`` and the rest of ``_CLAIM_KEYS``,
  zombie.py:70-75), so ``{"claim": "r1", "status": "open"}`` still classes as
  zombie although the row is open again and holds no claim. Gap: the open-row
  exclusion covers ``claimed_by`` but not the claim fields.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``{"claim": "r1", "status": "open"}`` -> zombie (FAULT, should be idle);
  ``{"claimed": "r1", "status": "open"}`` -> zombie (FAULT);
  ``{"current_row": "r1", "status": "open"}`` -> zombie (FAULT);
  ``{"claim": "r1", "status": "unclaimed"}`` -> zombie (FAULT);
  controls green: ``{"claim": "r1"}`` -> zombie, ``{"claim": "r1", "status": "claimed"}``
  -> zombie, ``{"status": "open"}`` -> idle,
  ``{"claimed_by": "a", "status": "open"}`` -> idle (already correct).
- PLAN: (1) this test file first, watch the open-status pins fail red under
  ``--runxfail`` while anchors pass (red proof); (2) temp-apply the READY-PATCH
  below, watch this file plus ``tests/test_zombie.py`` pass; (3) revert
  ``superleader/zombie.py`` so the branch stays test-only and the
  ``xfail(strict=True)`` marks keep the suite green; (4) checker sub-agent runs
  the row CHECK plus the full suite.
- DONE-10/10: anchors pass now; open-status pins fail red now and pass green
  with the patch; full suite green with its count on the RESULT line; committed
  diff is this test file only; ranked recipe with a named winner and exact patch;
  no new cap, config or dependency; stdlib only; >= 5 dated lines.

READY-PATCH (apply to ``superleader/zombie.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/zombie.py
    +++ b/superleader/zombie.py
    @@ _has_claim, zombie.py:382-408
     def _has_claim(record):
         # True when the record shows work being held for someone.
     ...
         # An owner/agent name alone is identity or assignment, not a claim:
         # an open row naming a dead agent has stranded nobody, so it must not
         # class as zombie.
     #
+    # A row whose own status says it is open again holds no claim: any
+    # claim/claimed/current-row field is history, not a held claim, exactly
+    # as ``claimed_by`` is already treated below (zombie.py:406-407).
+    if _status_word(record) in _CLAIMED_BY_EXCLUDED_STATUS:
+        return False
     for key in _CLAIM_BOOL_KEYS:

Ranked recipe (deciding evidence from the live probe 2026-12-15):
1. WINNER - return False at the top of ``_has_claim`` when the record's
   status is in ``_CLAIMED_BY_EXCLUDED_STATUS`` (patch above): the claim
   field is then history, matching the existing ``claimed_by`` exclusion and
   the documented "open row strands nobody" rule. One ``if``, no caller
   besides ``classify``/``gate``, and every pinned control keeps its output.
2. Apply the exclusion only to ``claim``/``claimed`` but not ``current_row`` -
   rejected: ``current_row`` is the same "row this agent is on" claim field
   (zombie.py:73) and the open-row rule should cover all claim fields alike.
3. Docs-only "open status means no claim" - rejected: zero code risk but the
   measured fault (claim + open still classes as zombie) stays unfixed.

Limits
- Only the claim-field + excluded-status interaction was probed; the
  dead-session zombie rule and the live-session stall rule are untouched
  (all existing ``tests/test_zombie.py`` anchors keep their output).
- A live session on an open row with no held claim classes as idle (the
  session is free between rows), consistent with the ``claimed_by`` rule.
- No live board or session was touched; this audit prices the classifier's
  record reading, not runtime state.

Sources
- superleader/zombie.py:70-75 - ``_CLAIM_KEYS`` claim fields (read 2026-12-15; tool)
- superleader/zombie.py:80-82 - ``_CLAIMED_BY_EXCLUDED_STATUS`` (read 2026-12-15; tool)
- superleader/zombie.py:382-408 - ``_has_claim`` (read 2026-12-15; tool)
- superleader/zombie.py:406-407 - ``claimed_by`` open-status exclusion (read 2026-12-15; tool)
- Live open-status probe matrix - measured this run, 2026-12-15 (tool)

CHECK
- Brief CHECK (row): run the row checks (tests / selftest) and paste
  pass/fail numbers on the row. The open-status pins are red under
  ``--runxfail`` on unpatched code (xfail(strict) holds), green with the
  READY-PATCH temp-applied, then reverted; full suite green with its count
  on the RESULT line.
- Dated lines in this study: >= 5 (reference 2026-12-15).
- Committed diff this round: this test file only (2026-12-15; harness
  opencode.json edit never staged).
"""

import pytest

from superleader import zombie

_XFAIL = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: zombie._has_claim must treat a claim field beside an "
           "open/unclaimed/available/pending/queued status as history, not a "
           "held claim (zombie.py _has_claim); see module docstring",
)


# --- anchors: pass now, must keep passing after the patch ---------------------


def test_anchor_claim_alone_is_zombie():
    """Anchor: a bare claim with no live session is zombie (unchanged control)."""
    assert zombie.classify({"claim": "r1"}) == "zombie"


def test_anchor_claim_with_claimed_status_is_zombie():
    """Anchor: a claim on a claimed row is still zombie (unchanged control)."""
    assert zombie.classify({"claim": "r1", "status": "claimed"}) == "zombie"


def test_anchor_open_row_without_a_claim_is_idle():
    """Anchor: an open row with no claim field is idle (unchanged control)."""
    assert zombie.classify({"status": "open"}) == "idle"


def test_anchor_claimed_by_on_open_row_is_idle():
    """Anchor: claimed_by is already excluded on an open row (unchanged control)."""
    assert zombie.classify({"claimed_by": "a", "status": "open"}) == "idle"


# --- defects: red now, green with the READY-PATCH -----------------------------


@_XFAIL
def test_claim_field_plus_open_status_is_idle_not_zombie():
    """FOUND BUG: a claim field beside an open status classes zombie instead of idle.

    The row is open again, so the claim is history; no claim is held, and a
    dead/absent session means idle, not zombie.
    """
    assert zombie.classify({"claim": "r1", "status": "open"}) == "idle"


@_XFAIL
def test_claimed_field_plus_open_status_is_idle_not_zombie():
    """FOUND BUG: a ``claimed`` field beside an open status classes zombie instead of idle."""
    assert zombie.classify({"claimed": "r1", "status": "open"}) == "idle"


@_XFAIL
def test_current_row_field_plus_open_status_is_idle_not_zombie():
    """FOUND BUG: a ``current_row`` field beside an open status classes zombie instead of idle."""
    assert zombie.classify({"current_row": "r1", "status": "open"}) == "idle"


@_XFAIL
def test_claim_field_plus_unclaimed_status_is_idle_not_zombie():
    """FOUND BUG: a claim field beside an unclaimed status classes zombie instead of idle."""
    assert zombie.classify({"claim": "r1", "status": "unclaimed"}) == "idle"


@_XFAIL
def test_claim_field_plus_open_status_with_live_session_is_idle_not_zombie():
    """FOUND BUG: an open row with a live session but no held claim is idle, not working.

    The open status releases the claim, so the session is free between rows.
    """
    assert zombie.classify({"claim": "r1", "status": "open", "session_id": "s1"}) == "idle"
