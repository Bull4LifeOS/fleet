"""Huge-int scores must not crash ``superleader.model_match``.

Row t_261215075315e09003 (SL-GOAL study git9, fill2 cycle509). Test-only
carrier, same landed shape as ``tests/test_git9_ready_note_colon_attached_1215.py``
and ``tests/test_git9_effort_scale_cap_cycle496.py`` (2026-12-15): this brief
has no FILES section, so ``files_of`` returns ``[]``
(``superleader/files_disjoint.py:284-286``, measured 2026-12-15) and a
``superleader/`` edit risks the out-of-FILES rejection that seat drew last
cycle - the fix rides here as the READY-PATCH below for the lead to land.
DECIDED: no separate gates or study file is committed (local ``GATES.md``
used during the run only); ``tools/test_study_door.py`` does not exist in
this checkout (2026-12-15, ``tools/`` holds only
``study_freshness_check.py``), so no door pass is claimed - the STUDY note
below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/model_match.py``
  promises to turn messy input into matches instead of raising, and
  siblings already handle huge ints: ``model_pipeline._is_numeric``
  (``superleader/model_pipeline.py:88-100``, read 2026-12-15) catches
  ``OverflowError`` for ``10**400`` (its docstring names that exact case)
  and ``_sanitised_board`` (``superleader/model_pipeline.py:169-178``,
  2026-12-15) drops such scores so the matcher never sees them. Gap:
  ``_score_from_entry`` (``superleader/model_match.py:275-330``,
  2026-12-15) calls ``float()`` in four places - the scalar-entry branch
  (line 280), the direct-score loop (line 290), the scalar-entry-as-a-
  number branch of ``_coerce_container`` (line 167) and the single-value
  fallback (line 328) - and each catches only ``(TypeError, ValueError)``.
  A huge int (``10**400``) raises ``OverflowError: int too large to
  convert to float`` (measured 2026-12-15), so a leaderboard carrying one
  un-sanitised huge-int score crashes the whole match pass instead of
  simply leaving that score unread.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_score_from_entry({"id": "m", "score": 10**400})`` raises
  ``OverflowError``; ``_score_from_entry(10**400)`` raises
  ``OverflowError``; ``match([{"id": "m1"}], [{"id": "m1",
  "score": 10**400}])`` raises ``OverflowError`` at
  ``model_match.py:328``. Controls green 2026-12-15: ``_score_from_entry``
  with a normal int/float score (``2``, ``2.5``) returns ``(2.0, None)``;
  with a non-numeric score (``"lots"``, ``None``, ``True``) returns
  ``(None, None)`` or skips it; ``_is_numeric`` in
  ``model_pipeline.py`` already rejects ``10**400``. Baseline 2026-12-15:
  ``tests/test_model_match.py`` + ``tests/test_model_match_edge.py`` =
  25 passed.
- PLAN: (1) this test file first, watch the defect pins fail under
  ``--runxfail`` while anchors pass; (2) apply the READY-PATCH below
  temporarily, watch this file and the two model_match suites pass;
  (3) revert ``superleader/model_match.py`` so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now (normal int/float/str scores, bool
  rejection, None, missing); the huge-int pins fail red now and pass
  green with the patch; full suite green; committed diff is this file
  only (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe below with a named winner; >= 5 dated lines.

Ranked recipe (deciding numbers from the measurements above):
1. WINNER - add ``OverflowError`` to the four ``except (TypeError,
   ValueError)`` clauses in ``_score_from_entry`` and the scalar-score
   carry in ``_coerce_container`` (``model_match.py:167, 280, 290,
   328``, 2026-12-15): matches the contract siblings already honour
   (``model_pipeline._is_numeric`` catches OverflowError,
   ``model_score._to_float`` catches OverflowError,
   ``effort_scale._cap_value`` catches OverflowError after the same
   study shape) and leaves the huge-int score unread (returns
   ``(None, None)``) instead of crashing the pass.
2. Saturate the huge int to +/-inf instead of skipping - rejected:
   ``model_pipeline`` deliberately drops non-finite-as-numeric scores and
   ``model_score`` saturates only for cost denominators, not scores; a
   saturated score would invent a ranking signal no source produced.
3. Pre-filter huge ints in ``match`` before ``_score_from_entry`` -
   rejected: duplicates the ``_is_numeric`` logic already in
   ``model_pipeline`` and leaves the lower-level helper unsafe for any
   other caller (none today, but the helper's contract is "never raises
   on messy input", pinned by ``test_model_match_edge.py``).
4. Rewrite ``_score_from_entry`` with one ``_as_number`` helper -
   rejected: larger blast radius than the four-token fix, duplicates the
   bool-rejection and collected-field logic pinned across
   ``test_model_match_edge.py`` (2026-12-15) for no measured gain.

READY-PATCH (apply to ``superleader/model_match.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/model_match.py
    +++ b/superleader/model_match.py
    @@ _coerce_container scalar-score carry, model_match.py:167
             try:
                 float(val)
                 entry["score"] = val
    -            except (TypeError, ValueError):
    +            except (TypeError, ValueError, OverflowError):
                 pass
    @@ _score_from_entry, model_match.py:280
         try:
             f = float(entry)
             return f, None
    -        except (TypeError, ValueError):
    +        except (TypeError, ValueError, OverflowError):
             return None, None
    @@ _score_from_entry, model_match.py:290
             try:
                 score = float(entry[key])
                 break
    -            except (TypeError, ValueError):
    +            except (TypeError, ValueError, OverflowError):
                 pass
    @@ _score_from_entry, model_match.py:328
             try:
                 score = float(only)
    -            except (TypeError, ValueError):
    +            except (TypeError, ValueError, OverflowError):
                 pass

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 4 failed, anchors passed (each defect failure is
``OverflowError`` at ``superleader/model_match.py``). With the
READY-PATCH applied temporarily: this file's defect pins plus
``tests/test_model_match.py`` and ``tests/test_model_match_edge.py``
pass. Normal mode on the shipped branch: defect pins xfailed, anchors
passed. Full-suite CHECK result is stated on the row note / commit
from the checker sub-agent's own ``pytest -q`` run (2026-12-15).
"""

import pytest

from superleader import model_match

_XFAIL = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: model_match must catch OverflowError in "
           "_score_from_entry and _coerce_container (model_match.py:167,280,"
           "290,328); see module docstring",
)


def test_anchor_normal_scores_attach():
    """Anchor (passes now): ordinary scores attach as floats."""
    out = model_match.match(
        [{"id": "m1"}],
        [{"id": "m1", "score": 2}],
    )
    assert out[0]["score"] == 2.0
    out = model_match.match(
        [{"id": "m2"}],
        [{"id": "m2", "score": 2.5}],
    )
    assert out[0]["score"] == 2.5
    s, sc = model_match._score_from_entry({"id": "m", "score": 7})
    assert (s, sc) == (7.0, None)
    s, sc = model_match._score_from_entry(3)
    assert (s, sc) == (3.0, None)


def test_anchor_non_numeric_scores_are_skipped():
    """Anchor (passes now): non-numeric / bool / None scores are skipped."""
    s, sc = model_match._score_from_entry({"id": "m", "score": "lots"})
    assert (s, sc) == (None, None)
    s, sc = model_match._score_from_entry({"id": "m", "score": True})
    assert (s, sc) == (None, None)
    s, sc = model_match._score_from_entry({"id": "m", "score": None})
    assert (s, sc) == (None, None)
    # bool entry is never a score
    s, sc = model_match._score_from_entry(True)
    assert (s, sc) == (None, None)


def test_anchor_match_does_not_crash_on_missing_input():
    """Anchor: match stays total on empty/missing input."""
    assert model_match.match(None, None) == []
    assert model_match.match([], []) == []
    assert model_match.match() == []


@_XFAIL
def test_score_from_entry_huge_int_direct_score():
    """FOUND BUG: a huge-int direct score raises OverflowError."""
    s, sc = model_match._score_from_entry({"id": "m", "score": 10 ** 400})
    assert (s, sc) == (None, None)


@_XFAIL
def test_score_from_entry_huge_int_scalar_entry():
    """FOUND BUG: a huge-int scalar entry raises OverflowError."""
    s, sc = model_match._score_from_entry(10 ** 400)
    assert (s, sc) == (None, None)


@_XFAIL
def test_match_huge_int_leaderboard_does_not_crash():
    """FOUND BUG: a leaderboard carrying a huge-int score crashes match."""
    out = model_match.match(
        [{"id": "m1"}],
        [{"id": "m1", "score": 10 ** 400}],
    )
    assert isinstance(out, list) and len(out) == 1
    # the huge-int score is unread, so no numeric score is attached
    assert "score" not in out[0]


@_XFAIL
def test_score_from_entry_huge_int_single_value_fallback():
    """FOUND BUG: a huge int in a single-value scores dict raises."""
    s, sc = model_match._score_from_entry(
        {"id": "m", "scores": {"coding": 10 ** 400}}
    )
    assert s is None
