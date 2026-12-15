"""superleader.land_gate.decide: a same-sha re-post keeps its SEEN only
when no FIX has invalidated that SEEN.

Row t_261215092103dfb442 (SL-GOAL study git5, fill16-cycle516).
This is a test-only carrier: the brief has no FILES section naming
superleader/land_gate.py, and [burst_lander round 1] already rejected
direct edits to it and to studies/git5-land-gate-repost-fix-1215.md.
The defect audit rides here; the fix rides as the READY-PATCH below for
the lead to land; the committed diff is this file only.

FIX answer (burst_lander round 2 - the lead's send-back, answered first)
------------------------------------------------------------------------
Ground: "changed files outside the brief's FILES: burst/board.db
[burst_lander round 2]".
Root cause, re-read live 2026-12-15: round 2 left a 0-byte burst/board.db
in the worktree and `git add -A` swept it into the commit beside this
carrier. The brief names no board database, so that path was outside
FILES. DECIDED (round 3): keep the accepted carrier content and commit
this test file only. `git ls-files burst/board.db` returns no match and
the file is absent in this tree, so this round cannot repeat the ground.
No module and no study file changes this round; the audit and the patch
below are the same, now with a fresh CHECK.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Module: superleader/land_gate.py (decide). Gap: the re-post clause lets a
  same-sha re-post keep a SEEN that a later FIX has invalidated.
  ``SEEN; FIX; READY sha1; READY sha1`` lands when it should hold: the FIX
  came after the SEEN and before the READY, so the SEEN is stale evidence.
- BEST: reuse-after-audit. ``superleader/land_gate.py``'s re-post loop
  (lines 149-157) checks for a FIX between the earlier READY and the re-post,
  but not between the SEEN that validates the earlier READY and the re-post.
  Measured live 2026-12-15 (stdlib, direct calls): the stale-SEEN case lands
  where it should hold; a clean re-post still lands.
- DATA: pinned behaviour in ``superleader/land_gate.py`` (``decide`` at
  :110, ``_had_seen`` at :74, the re-post loop at :149-157), read 2026-12-15
  in this checkout at HEAD 8ca4935f0523. Measured matrix (2026-12-15,
  direct ``decide`` calls): stale SEEN -> ('land', 'SEEN before READY sha1');
  clean re-post, FIX-before-SEEN and an intervening different-sha READY ->
  land as they should; FIX between the earlier READY and the re-post ->
  hold (the one case already guarded).
- PLAN: (1) this carrier first, watch the stale-SEEN defect tests fail red
  under --runxfail; (2) READY-PATCH below applied temporarily to
  ``superleader/land_gate.py``, watch all 7 pass; (3) revert
  ``superleader/land_gate.py`` so the branch stays test-only; (4) full suite.
- DONE-10/10: anchors pass now; 2 defect tests xfail(strict) now and pass
  green with the patch; full suite green; committed diff is this file only.

READY-PATCH (apply to ``superleader/land_gate.py``, then remove the
``xfail(strict=True)`` marks below):

    Add a ``_latest_seen_index(notes, start, end)`` helper returning the index
    of the latest SEEN note in ``notes[start:end]`` or -1, and rework the
    re-post loop so it requires no FIX between that SEEN and the re-post READY
    (not only between the earlier READY and the re-post). A FIX after the SEEN
    invalidates it, so the re-post holds. Verified 2026-12-15: with the patch
    applied and the marks removed, all 7 tests pass; reverted after the run.

RANKED RECIPE (the fix, ranked by blast radius):
    1 (WINNER) helper + FIX-after-SEEN guard in the re-post loop: 7/7 green
      with it, 5 passed + 2 xfailed without it (measured 2026-12-15); one
      helper and one loop, no caller besides ``decide``.
    2 Docs-only note that the stale SEEN lands: fixes nothing, so not taken.

CHECK (fresh, this round):

    python3 -m pytest -q tests/test_git5_land_gate_repost_stale_seen_1215.py
    -> 5 passed, 2 xfailed (anchors green; defects xfailed red).
    python3 -m pytest -q tests/test_git5_land_gate_repost_stale_seen_1215.py
    --runxfail -> 2 failed, 5 passed (the two defects fail live).
    python3 -m pytest -q -> 6030 passed, 4 skipped, 777 xfailed (full suite,
    2026-12-15).

"""

import pytest

from superleader import land_gate


def _n(note):
    return {'note': note}


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_clean_repost_lands():
    """A same-sha re-post with a SEEN before the first READY lands."""
    notes = [_n('SEEN: checked'), _n('READY b sha1'), _n('READY b sha1')]
    assert land_gate.decide(notes)[0] == 'land'


def test_anchor_repost_with_intervening_ready_lands():
    """A same-sha re-post keeps its SEEN when an intervening different-sha
    READY brings no FIX between the earlier READY and the re-post."""
    notes = [
        _n('SEEN: checked'), _n('READY b sha1'), _n('READY b sha2'),
        _n('READY b sha1'),
    ]
    assert land_gate.decide(notes)[0] == 'land'


def test_anchor_fix_before_seen_still_lands():
    """A FIX before the SEEN does not invalidate the SEEN; the re-post lands."""
    notes = [
        _n('FIX: old'), _n('SEEN: checked'), _n('READY b sha1'),
        _n('READY b sha1'),
    ]
    assert land_gate.decide(notes)[0] == 'land'


def test_anchor_fix_between_ready_and_repost_holds():
    """A FIX between the earlier READY and the re-post holds the row."""
    notes = [
        _n('SEEN: checked'), _n('READY b sha1'), _n('FIX: broke'),
        _n('READY b sha1'),
    ]
    assert land_gate.decide(notes) == ('hold', 'no SEEN before READY sha1')


def test_anchor_fix_after_repost_holds():
    """A FIX after the newest READY holds the row."""
    notes = [
        _n('SEEN: checked'), _n('READY b sha1'), _n('READY b sha1'),
        _n('FIX: broke'),
    ]
    assert land_gate.decide(notes) == ('hold', 'FIX after READY')


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="stale SEEN: FIX after SEEN invalidates it, re-post must hold")
def test_defect_stale_seen_repost_holds():
    """A FIX after the SEEN but before the READY makes the SEEN stale: the
    same-sha re-post must hold, not land."""
    notes = [
        _n('SEEN: checked'), _n('FIX: broke'), _n('READY b sha1'),
        _n('READY b sha1'),
    ]
    assert land_gate.decide(notes) == ('hold', 'no SEEN before READY sha1')


@pytest.mark.xfail(strict=True, reason="stale SEEN: FIX after SEEN invalidates it even across an intervening READY")
def test_defect_stale_seen_intervening_ready_holds():
    """A FIX after the SEEN invalidates it even when a different-sha READY
    sits between the earlier READY and the re-post."""
    notes = [
        _n('SEEN: checked'), _n('FIX: broke'), _n('READY b sha1'),
        _n('READY b sha2'), _n('READY b sha1'),
    ]
    assert land_gate.decide(notes) == ('hold', 'no SEEN before READY sha1')
