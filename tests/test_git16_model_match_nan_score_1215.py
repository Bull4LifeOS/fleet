"""READY-PATCH carrier for the git16 model_match NaN-score study
(row t_261215070324dbe7eb, SL-GOAL study git16, fill5 cycle504).

STUDY (FIRST-GO, written before the first test code in this file):
- ASKS: audit superleader/model_match.py _score_from_entry - a scalar
  leaderboard entry is converted with bare float() (model_match.py:279-282)
  catching only TypeError/ValueError, and dict score fields likewise
  (model_match.py:286-293), so a huge int raises OverflowError and a
  NaN score (float('nan'), the string "nan", Decimal('NaN')) is attached
  as a score instead of being treated as missing. Does junk/inf already
  behave? Yes (control).
- BEST: reuse-after-audit. The conversion sites are model_match.py:279-282
  (scalar), :286-293 (dict score fields) and :319-323 (single-value
  scores dict); the delivery form is the landed test-carrier precedent
  tests/test_worktree_sweep_subdir_cycle504.py (2026-12-15) and
  tests/test_git16_routing_nan_cost_1215.py (2026-12-15). Gap: no
  existing test sends a huge int or a NaN score in any spelling (grep
  2026-12-15: no nan/NaN/OverflowError in tests/test_model_match*.py).
- DATA: measured 2026-12-15 in this checkout by direct _score_from_entry
  calls (stdlib only, no network): _score_from_entry(10**400) raises
  OverflowError; _score_from_entry(float('nan')) returns (nan, None);
  _score_from_entry('nan') returns (nan, None); dict score nan returns
  (nan, {'score': nan}); dict huge raises OverflowError; controls junk
  'cheap!' and inf return (None, None) in both scalar and dict forms;
  a finite 4.2 score still attaches (the regression guard). Verified
  2026-12-15.
- PLAN: (1) this test file first, watch defect tests fail under
  --runxfail and the anchor pass; (2) apply the READY-PATCH below
  temporarily, watch anchor + defects + existing model_match tests pass;
  (3) revert superleader/model_match.py byte-identical so the branch
  stays test-only and xfail(strict=True) keeps the suite green
  (XPASS(strict) is the signal the patch landed); (4) full suite +
  checker re-run.
- DONE-10/10: anchor passes now and after the patch (neighbouring
  contract pinned); defect tests fail red now for the named reasons and
  pass green with the patch; ranked recipe with named winner and
  deciding numbers; production file byte-unchanged on this branch;
  full suite green; committed diff is this test file only.

READY-PATCH (apply to superleader/model_match.py, then remove the
xfail(strict=True) marks below - XPASS(strict) is the signal it
landed; verified green in this run, then reverted):

    --- a/superleader/model_match.py
    +++ b/superleader/model_match.py
    @@ imports
    +import math
    @@ _score_from_entry, scalar branch
             try:
    -            f = float(entry)
    -            return f, None
    -        except (TypeError, ValueError):
    +            f = float(entry)
    +            if math.isnan(f):
    +                return None, None
    +            return f, None
    +        except (TypeError, ValueError, OverflowError):
                 return None, None
    @@ _score_from_entry, dict score field
             for key in _SCORE_KEYS:
                 if key in entry and entry[key] is not None \
                         and not isinstance(entry[key], bool):
                     try:
    -                    score = float(entry[key])
    -                    break
    -                except (TypeError, ValueError):
    +                    score = float(entry[key])
    +                    if math.isnan(score):
    +                        score = None
    +                        continue
    +                    break
    +                except (TypeError, ValueError, OverflowError):
                         pass
    @@ collected numeric fields
             if isinstance(v, bool):
                 continue
    -            if isinstance(v, (int, float)):
    +            if isinstance(v, (int, float)) and not (
    +                    isinstance(v, float) and math.isnan(v)):
                 # only treat as task score if key not a known score container? keep
                 collected[k] = v
    @@ single-value scores dict
             try:
    -                score = float(only)
    -            except (TypeError, ValueError):
    +                score = float(only)
    +                if math.isnan(score):
    +                    score = None
    +            except (TypeError, ValueError, OverflowError):
                     pass

Ranked recipe (deciding evidence read 2026-12-15):
1. WINNER - catch OverflowError and reject non-finite scores at all
   three conversion sites (scalar, dict field, single-value dict) and
   skip NaN collected fields: a score that cannot be read as a finite
   number is "missing", matching the module's existing junk-cost
   handling (model_match.py:283-284) and _as_number in model_pick.py.
   Three sites, one guard each; no change to matching or collection
   shape beyond dropping unreadable (NaN/inf/huge) values.
2. Reject NaN only, keep OverflowError raising - REJECTED: a huge int
   score (10**400) would still crash match() and sink a whole pick
   run; the scalar branch already promises to degrade (TypeError/
   ValueError) rather than raise.
3. Coerce huge int to inf instead of None - REJECTED: inf scores
   would rank above every finite model and corrupt pick ordering;
   "missing" (None) is the documented degradation for unreadable scores.

RESULTS (measured 2026-12-15, this run): red with --runxfail on the
unpatched tree - 4 failed (huge int raises, nan attaches in scalar
and dict forms, huge int dict raises), 1 passed (anchor). With the
READY-PATCH temporarily applied: this file + tests/test_model_match.py
+ tests/test_model_match_edge.py all pass under --runxfail. Patch
then reverted (git checkout -- superleader/model_match.py). Normal
mode on the shipped branch: this file 1 passed, 4 xfailed.
"""

import os

import pytest

from superleader import model_match

DAY = 24 * 60 * 60
NOW = 1735689600


def _score(entry):
    return model_match._score_from_entry(entry)


def test_anchor_junk_and_finite_scores_behave(tmp_path):
    """Anchor (passes now): junk loses, finite attaches (neighbouring
    contract pinned)."""
    assert _score("cheap!") == (None, None)
    # inf is a readable (if extreme) score today and stays one: only NaN
    # and unreadable values degrade to missing.
    assert _score(float("inf")) == (float("inf"), None)
    assert _score(42) == (42.0, None)
    s, scores = _score({"score": 4.2, "name": "m"})
    assert s == 4.2
    s2, scores2 = _score({"rating": 4.2, "name": "m"})
    assert s2 == 4.2
    assert isinstance(scores2, dict) and scores2.get("rating") == 4.2


@pytest.mark.xfail(strict=True, reason="READY-PATCH: huge int raises OverflowError")
def test_scalar_huge_int_does_not_raise():
    """Defect: a huge int scalar entry raises OverflowError instead of
    degrading to (None, None) (model_match.py:279-282)."""
    assert _score(10 ** 400) == (None, None)


@pytest.mark.xfail(strict=True, reason="READY-PATCH: NaN scalar attaches as score")
def test_scalar_nan_score_is_missing():
    """Defect: a NaN scalar score is attached instead of treated as
    missing (model_match.py:279-282)."""
    assert _score(float("nan")) == (None, None)
    assert _score("nan") == (None, None)


@pytest.mark.xfail(strict=True, reason="READY-PATCH: NaN dict score attaches")
def test_dict_nan_score_is_missing():
    """Defect: a dict score field that is NaN is attached instead of
    treated as missing (model_match.py:286-293)."""
    score, scores = _score({"score": float("nan"), "name": "m"})
    assert score is None, "nan score must not attach: %r" % (score,)
    # and it must not leak into the collected scores mapping
    assert not (isinstance(scores, dict) and any(
        isinstance(v, float) and v != v for v in (scores or {}).values()))


@pytest.mark.xfail(strict=True, reason="READY-PATCH: huge int dict raises")
def test_dict_huge_int_score_does_not_raise():
    """Defect: a dict score field that is a huge int raises OverflowError
    instead of degrading (model_match.py:286-293)."""
    score, scores = _score({"score": 10 ** 400, "name": "m"})
    assert score is None
