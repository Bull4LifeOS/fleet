"""Model-match audit: huge ints overflow float() in _score_from_entry.

Row t_261215055322e1e84c (SL-GOAL study git15, fill4 cycle497). Test-only
carrier, same landed shape as ``tests/test_git20_zombie_huge_int_cycle509.py``
(2026-12-15): this brief has no FILES section, so a ``superleader/`` edit
risks the out-of-FILES rejection that seat drew last cycle - the fix rides
here as the READY-PATCH below for the lead to land. DECIDED: no separate
gates or study file is committed (local ``GATES.md`` used during the run
only, deleted before commit); ``tools/test_study_door.py`` does not exist
in this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY note
below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/model_match.py``
  promises ``_score_from_entry`` returns ``(score, scores)`` with ``score``
  a float or None (model_match.py:274-331, read 2026-12-15); every float
  cast inside it is guarded by ``except (TypeError, ValueError)`` only
  (model_match.py:169, 282, 292, 329, 2026-12-15). Gap: a huge int
  (``10**400``) raises ``OverflowError`` instead of being treated as a
  non-numeric score, so a model record carrying a huge score crashes
  matching instead of being left unscored. The same unguarded probe in
  ``_coerce_container`` (model_match.py:164-169, 2026-12-15) carries a
  huge scalar leaderboard value as a score and crashes the same way.
  ``superleader/model_score.py:73-84`` (2026-12-15) already guards
  ``OverflowError`` for the same cast, and ``superleader/board.py:59-63``
  (2026-12-15) does too; the gap is local to model_match.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_score_from_entry(10**400)`` raises
  ``OverflowError: int too large to convert to float``
  (2026-12-15); ``_score_from_entry({"score": 10**400})`` raises the
  same (2026-12-15); ``_score_from_entry({"foo": 10**400})`` raises the
  same via the single-value fallback (2026-12-15);
  ``_coerce_container({"a": 10**400})`` raises the same (2026-12-15).
  Controls green 2026-12-15: ``_score_from_entry(3) == (3.0, None)``,
  ``_score_from_entry(True) == (None, None)``,
  ``_score_from_entry({"score": 2.5}) == (2.5, None)``,
  ``_score_from_entry({"score": "abc"}) == (None, None)``. Baseline
  2026-12-15: ``tests/test_model_match_edge.py`` has no huge-int case
  (grep 2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and ``tests/test_model_match_edge.py``
  pass (verified 2026-12-15: 4 xpass(strict) on patched tree); (3) revert
  ``superleader/model_match.py`` byte-identical so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (finite conversions, bool rejection, junk
  string); the four huge-int pins fail red now and pass green with the
  patch; full suite green; committed diff is this file only (pre-existing
  harness ``opencode.json`` change excepted, never staged); ranked recipe
  below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/model_match.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/model_match.py
    +++ b/superleader/model_match.py
    @@ four guarded sites
    -    except (TypeError, ValueError):
    +    except (TypeError, ValueError, OverflowError):

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - add ``OverflowError`` to the four ``except (TypeError,
   ValueError)`` clauses in ``superleader/model_match.py`` (lines 169,
   282, 292, 329, 2026-12-15): a huge int score is treated like any
   other non-numeric value and left unscored, matching the (TypeError,
   ValueError) -> None contract already used for junk strings, and
   matching ``model_score.py:73-84`` and ``board.py:59-63`` (2026-12-15).
   Zero change for finite scores; no saturation, since model_match has no
   score-magnitude semantics to preserve.
2. Saturate huge ints to +/-inf, as ``model_score.py:78-82``
   (2026-12-15) does - rejected: model_match carries the raw value only
   when ``float()`` succeeds (model_match.py:164-169, 2026-12-15); a
   saturated inf score would leak into matching/ranking and is not a
   measured score, contradicting the "unmatched models kept unscored"
   contract (model_match.py:15-18, 2026-12-15).
3. Widen to ``except Exception`` - rejected: that would hide genuine
   programming errors (e.g. a broken ``__float__``) behind a silent
   None, and the module deliberately narrows to (TypeError, ValueError)
   (model_match.py:169, 2026-12-15); OverflowError is the one extra
   conversion failure float() can raise on stdlib ints.
4. Reject huge ints at ingestion - rejected: model_match has no ingestion
   layer; ``_coerce_container`` and ``_score_from_entry`` are the trust
   boundary every caller funnels through (model_match.py:235-331,
   2026-12-15).
"""

import pytest

from superleader import model_match

HUGE = 10**400


# --- anchors: pass now, must keep passing after the patch -------------------

def test_anchor_score_from_entry_scalar_and_bool():
    assert model_match._score_from_entry(3) == (3.0, None)
    assert model_match._score_from_entry(True) == (None, None)


def test_anchor_score_from_entry_score_key():
    assert model_match._score_from_entry({"score": 2.5}) == (2.5, None)
    assert model_match._score_from_entry({"score": "abc"}) == (None, None)


def test_anchor_score_from_entry_junk_and_none():
    assert model_match._score_from_entry(None) == (None, None)
    assert model_match._score_from_entry("nope") == (None, None)


# --- defects: red now, green with the READY-PATCH ---------------------------

@pytest.mark.xfail(strict=True, reason="huge int overflows _score_from_entry scalar cast")
def test_score_from_entry_huge_int_scalar():
    assert model_match._score_from_entry(HUGE) == (None, None)
    assert model_match._score_from_entry(-HUGE) == (None, None)


@pytest.mark.xfail(strict=True, reason="huge int overflows _score_from_entry score key cast")
def test_score_from_entry_huge_int_score_key():
    assert model_match._score_from_entry({"score": HUGE}) == (None, None)
    assert model_match._score_from_entry({"score": -HUGE}) == (None, None)


@pytest.mark.xfail(strict=True, reason="huge int overflows _score_from_entry single-value fallback")
def test_score_from_entry_huge_int_single_value_fallback():
    assert model_match._score_from_entry({"foo": HUGE}) == (None, {"foo": HUGE})


@pytest.mark.xfail(strict=True, reason="huge int overflows _coerce_container carried score cast")
def test_coerce_container_huge_int_carried_score():
    result = model_match._coerce_container({"a": HUGE})
    assert isinstance(result, list) and len(result) == 1
    assert "score" not in result[0]
