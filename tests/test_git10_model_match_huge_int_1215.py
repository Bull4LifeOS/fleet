"""Huge-int scores must not crash ``superleader.model_match``.

Row t_261215070322b16784 (SL-GOAL study git10, fill5 cycle504). Carrier-only
round: this brief has no FILES section, so ``files_of`` returns ``[]`` and a
``superleader/`` edit risks the out-of-FILES rejection; the production fix
rides here as the READY-PATCH below for the lead to land, per the landed
precedent ``tests/test_retry_huge_int_1215.py`` (2026-12-15). DECIDED: no
committed GATES.md - the gates live in DONE-10/10 below; a temporary local
GATES.md is deleted before commit and the harness ``opencode.json`` edit
stays unstaged, never committed.

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix,
  15-60 min of work (brief, this row). Done when: a row note with evidence
  (failing test here + commit sha of this file on landing) and the CHECK
  result stated.
- BEST: reuse-after-audit, gap only. ``model_match._score_from_entry``
  converts a leaderboard score with ``float()`` at two sites
  (``superleader/model_match.py:278`` scalar entry, ``:286`` score key) and
  ``_coerce_container`` carries a scalar mapping value through
  ``float(val)`` (``superleader/model_match.py:169``); a fourth site
  (``:330``, single-value scores dict) does the same. All four catch only
  ``(TypeError, ValueError)`` (measured 2026-12-15), so a huge-int score
  (``10**400``) raises ``OverflowError: int too large to convert to
  float`` and aborts the whole match, instead of being treated like the
  non-numeric scores the same clauses already skip. The same defect class
  was already accepted as a bug and fixed in the siblings
  ``tests/test_retry_huge_int_1215.py`` (2026-12-15, ``retry.py:22-25``)
  and ``tests/test_pace_edge.py:283-293`` (2026-12-15); ``model_score``
  already saturates at ``superleader/model_score.py:78-87`` (2026-12-15).
  Measured live 2026-12-15 (this run): ``match([{'id':'a'}],
  [{'id':'a','score':10**400}])``, the mapping form
  ``match([{'id':'a'}], {'a': 10**400})`` and the scalar form
  ``match([{'id':'a'}], [10**400])`` all raise ``OverflowError``.
- DATA: dated sources read 2026-12-15: ``superleader/model_match.py:164-171``
  (mapping scalar carry, ``float(val)``), ``:276-288`` (``_score_from_entry``,
  ``float(entry)`` and ``float(entry[key])``), ``:326-331`` (single-value
  scores dict, ``float(only)``); all four ``except (TypeError, ValueError)``
  clauses at ``:169``, ``:280``, ``:288``, ``:330``. Existing pins:
  ``tests/test_model_match.py`` + ``tests/test_model_match_edge.py`` treat
  non-numeric/None/bool scores as "no score attached" (2026-12-15); no
  ``10**400`` case exists anywhere (grep, 2026-12-15). Baseline 2026-12-15:
  ``test_model_match.py`` + ``test_model_match_edge.py`` green.
- PLAN: (1) this test file first, watch the bug tests fail under
  ``--runxfail``; (2) temp-apply the READY-PATCH below, watch this file
  plus the two model_match suites pass; (3) revert
  ``superleader/model_match.py`` so the branch stays carrier-only and the
  ``xfail(strict=True)`` marks keep the suite green; (4) checker sub-agent
  runs the full suite; (5) delete temp GATES.md, commit this file only.
- DONE-10/10: anchor tests pass now (a real score still attaches, a
  ``None``/non-numeric/bool score stays unattached, and ``float(10**400)``
  still raises so the gap is pinned); 2 huge-int tests fail red now with
  ``OverflowError`` and pass green with the patch (no crash, no score
  attached, matching the non-numeric contract); full suite green;
  ``git status`` shows only this file added by this row (harness
  ``opencode.json`` excepted, unstaged); ranked recipe below with a named
  winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/model_match.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it landed):

    --- a/superleader/model_match.py
    +++ b/superleader/model_match.py
    @@ _coerce_container mapping scalar
             try:
                 float(val)
                 entry["score"] = val
    -        except (TypeError, ValueError):
    +        except (TypeError, ValueError, OverflowError):
                 pass
    @@ _score_from_entry scalar entry
         try:
             f = float(entry)
             return f, None
    -    except (TypeError, ValueError):
    +    except (TypeError, ValueError, OverflowError):
             return None, None
    @@ _score_from_entry score key
             try:
                 score = float(entry[key])
                 break
    -            except (TypeError, ValueError):
    +            except (TypeError, ValueError, OverflowError):
                 pass
    @@ _score_from_entry single-value scores dict
             try:
                 score = float(only)
    -        except (TypeError, ValueError):
    +        except (TypeError, ValueError, OverflowError):
                 pass

Ranked recipe (deciding evidence from the pins above):
1. WINNER - widen each of the four ``except (TypeError, ValueError)``
   clauses to also catch ``OverflowError`` (patch above): a huge-int
   score then follows the same path as a non-numeric one and is simply
   not attached, matching the existing pins in
   ``tests/test_model_match_edge.py`` (2026-12-15) and the
   ``_score_from_entry`` contract that a non-number yields no score.
   Minimal blast radius: four tokens, no behaviour change for any value
   ``float()`` can already hold.
2. Saturate to ``+inf`` like ``model_score._to_float``
   (``superleader/model_score.py:78-87``, 2026-12-15) - rejected: a
   saturated score would dominate every ranking and contradict
   ``model_match``'s existing "non-numeric -> no score" contract pinned
   by ``tests/test_model_match_edge.py`` (2026-12-15); saturation is
   right for cost/quality magnitudes, wrong for a score that cannot be
   represented.
3. Reject huge ints at entry with a ``TypeError`` - rejected: scores
   arrive from untrusted leaderboard JSON (``model_match._coerce_container``,
   2026-12-15), not from our caller, so entry validation cannot cover
   the scalar/mapping paths; widening the four clauses covers every path.
4. Catch ``Exception`` broadly - rejected: hides real programming errors
   (e.g. a broken ``__float__``) behind a silent skip; the sibling
   studies deliberately catch the specific ``OverflowError`` class.

RESULTS (measured 2026-12-15, this run): red with ``--runxfail`` on the
unpatched tree - 2 failed (each ``OverflowError: int too large to
convert to float`` at ``superleader/model_match.py:169`` / ``:278`` /
``:286``), 4 passed (anchors). With the READY-PATCH temporarily
applied: this file 6 passed under ``--runxfail`` (2 bug + 4 anchor);
patch then reverted (``git checkout -- superleader/model_match.py``),
leaving this file only. Normal mode on the shipped branch: this file
4 passed, 2 xfailed. Full-suite CHECK result is stated on the row note
from the checker sub-agent's own ``pytest -q`` run (2026-12-15).
"""

import pytest

from superleader import model_match

HUGE = 10**400


def test_anchor_real_score_still_attaches():
    """Anchor (passes now): a normal score is attached unchanged."""
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": 5}])
    assert out[0]["score"] == 5.0
    assert out[0]["leaderboard_score"] == 5.0


def test_anchor_non_numeric_score_is_skipped():
    """Anchor (passes now): None / non-numeric / bool scores attach no score."""
    for score in (None, "nope", True):
        out = model_match.match([{"id": "a"}], [{"id": "a", "score": score}])
        assert "score" not in out[0], score


def test_anchor_float_huge_still_raises():
    """Anchor (passes now): pins the gap class the patch closes.

    ``float(10**400)`` is the one input that overflows instead of
    converting; the four clauses in model_match do not catch it today.
    """
    with pytest.raises(OverflowError):
        float(HUGE)


def test_anchor_mapping_and_scalar_forms_work():
    """Anchor (passes now): mapping (id -> score) and scalar entry forms."""
    out = model_match.match([{"id": "a"}], {"a": 7})
    assert out[0]["score"] == 7.0
    out = model_match.match([{"id": "a"}], [42])
    # scalar entries carry no id of their own, so they do not match by id;
    # the point of the anchor is only that the call does not crash.
    assert isinstance(out, list)


@pytest.mark.xfail(strict=True, reason="READY-PATCH: model_match huge-int score")
def test_huge_int_score_in_entry_is_skipped():
    """FOUND BUG: leaderboard entry score 10**400 crashes with OverflowError."""
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": HUGE}])
    assert isinstance(out, list)
    assert "score" not in out[0]


@pytest.mark.xfail(strict=True, reason="READY-PATCH: model_match huge-int score")
def test_huge_int_score_in_mapping_is_skipped():
    """FOUND BUG: mapping form id -> 10**400 crashes with OverflowError."""
    out = model_match.match([{"id": "a"}], {"a": HUGE})
    assert isinstance(out, list)
    assert "score" not in out[0]


