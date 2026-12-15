"""model_match huge-int score handling audit (row t_261215053302a9e2e7, SL-GOAL study git25, fill18 cycle495).

Test-only carrier, same landed shape as
``tests/test_git20_zombie_huge_int_cycle509.py`` (2026-12-15): this brief
has no FILES section, so a ``superleader/`` edit risks the out-of-FILES
rejection that seat drew last cycle - the fix rides here as the READY-PATCH
below for the lead to land. DECIDED: no separate gates or study file is
committed (local ``GATES.md`` used during the run only, deleted before
commit); ``tools/test_study_door.py`` does not exist in this checkout
(2026-12-15, ``tools/`` holds only ``study_freshness_check.py``), so no
door pass is claimed - the STUDY note below is the house substitute.

STUDY (FIRST-GO, written before the first body line of code this row):
- ASKS: audit one fleet-repo tool/module to a failing test and a fix.
  Done when: a row note with evidence (failing test here, commit sha of
  this file on landing) and the CHECK result stated.
- BEST: reuse-after-audit, gap only. ``superleader/model_match.py``
  ``_score_from_entry`` (model_match.py:274-330, read 2026-12-15)
  converts scores with ``float(...)`` and catches only ``(TypeError,
  ValueError)``; ``_coerce_container`` (model_match.py:129-181,
  2026-12-15) does the same at line 167 for a scalar leaderboard value.
  Sibling modules already handle the overflow case:
  ``superleader/model_pick.py:66-70`` (2026-12-15) and
  ``superleader/zombie.py`` (2026-12-15) both catch ``OverflowError``.
  Gap: a huge-int score (``10**400``) raises ``OverflowError`` instead of
  being treated as an unusable score, so ``match`` crashes on a leaderboard
  that contains one.
- DATA: measured live 2026-12-15 in this checkout (stdlib, direct calls):
  ``_score_from_entry(10**400)`` raises
  ``OverflowError: int too large to convert to float`` (2026-12-15);
  ``_score_from_entry({'score': 10**400})`` raises the same
  (2026-12-15); ``_coerce_leaderboard({'m1': 10**400})`` raises the same
  (2026-12-15); ``match([{'id':'m1'}], {'m1': 10**400})`` raises the
  same (2026-12-15). Controls green 2026-12-15:
  ``_score_from_entry(10)`` == ``(10.0, None)``;
  ``_score_from_entry({'score': 10})`` == ``(10.0, None)``;
  ``_coerce_leaderboard({'m1': 10})`` yields one entry carrying
  ``score == 10``; ``match([{'id':'m1'}], {'m1': 10})`` attaches
  ``score == 10.0``. Baseline 2026-12-15:
  ``tests/test_model_match.py`` = 6 passed, no huge-int case anywhere in it
  (2026-12-15).
- PLAN: (1) this test file first, watch the defect pins fail red (xfail)
  while anchors pass; (2) apply the READY-PATCH below temporarily, watch
  this file and ``tests/test_model_match.py`` pass; (3) revert
  ``superleader/model_match.py`` byte-identical so the branch stays
  test-only and the ``xfail(strict=True)`` marks keep the suite green;
  (4) checker sub-agent runs the full suite.
- DONE-10/10: anchors pass now; the five huge-int pins fail red now and
  pass green with the patch; full suite green; committed diff is this
  file only (pre-existing harness ``opencode.json`` change excepted, never
  staged); ranked recipe below with a named winner; >= 5 dated lines.

READY-PATCH (apply to ``superleader/model_match.py``, then remove the
``xfail(strict=True)`` marks below - XPASS(strict) is the signal it
landed):

    --- a/superleader/model_match.py
    +++ b/superleader/model_match.py
    @@ _coerce_container, model_match.py:166-168
             if not isinstance(val, dict) and val is not None \\
                     and not isinstance(val, bool):
                 if "score" not in entry:
                     try:
                         float(val)
                         entry["score"] = val
    -                except (TypeError, ValueError):
    +                except (TypeError, ValueError, OverflowError):
                         pass
    @@ _score_from_entry, model_match.py:278-281
             if not isinstance(entry, dict):
                 if isinstance(entry, bool):
                     return None, None
                 try:
                     f = float(entry)
                     return f, None
    -            except (TypeError, ValueError):
    +            except (TypeError, ValueError, OverflowError):
                     return None, None
    @@ _score_from_entry, model_match.py:288-291
                 if key in entry and entry[key] is not None \\
                         and not isinstance(entry[key], bool):
                     try:
                         score = float(entry[key])
                         break
    -                except (TypeError, ValueError):
    +                except (TypeError, ValueError, OverflowError):
                         pass
    @@ _score_from_entry, model_match.py:326-330
             if not isinstance(only, bool):
                 try:
                     score = float(only)
    -            except (TypeError, ValueError):
    +            except (TypeError, ValueError, OverflowError):
                     pass
    return score, scores

Ranked recipe (2026-12-15): winner = add ``OverflowError`` to the four
``except (TypeError, ValueError)`` clauses in ``superleader/model_match.py``
(lines 167, 280, 290, 328) so a huge-int score is treated as an unusable
score (``None``) instead of crashing ``match``. Rejected alternatives:
(1) saturate huge ints to ``+inf`` like ``model_score._to_float`` -
rejected because model_match has no "cost" context and an ``inf`` score
would falsely win ranking; (2) pre-filter huge ints before ``float()`` -
rejected as a second code path duplicating the conversion; (3) widen to
``except Exception`` - rejected because it would also swallow programming
errors such as ``KeyboardInterrupt``-adjacent bugs. Date sources: this
repository's own modules ``superleader/model_pick.py`` (2026-12-15) and
``superleader/zombie.py`` (2026-12-15) already use the narrower
``OverflowError`` catch; Python 3 stdlib ``float()`` documents
``OverflowError`` for out-of-range integers.
"""

from __future__ import annotations

import pytest

from superleader import model_match


# ---------------------------------------------------------------- anchors (green now)
def test_anchor_score_from_entry_scalar():
    assert model_match._score_from_entry(10) == (10.0, None)


def test_anchor_score_from_entry_dict():
    assert model_match._score_from_entry({"score": 10}) == (10.0, None)


def test_anchor_coerce_leaderboard_scalar():
    entries = model_match._coerce_leaderboard({"m1": 10})
    assert len(entries) == 1
    assert entries[0].get("score") == 10


def test_anchor_match_attaches_score():
    out = model_match.match([{"id": "m1"}], {"m1": 10})
    assert len(out) == 1
    assert out[0].get("score") == 10.0


# ---------------------------------------------------------------- defect pins (xfail until READY-PATCH lands)
@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_score_from_entry_huge_int():
    assert model_match._score_from_entry(10 ** 400) == (None, None)


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_score_from_entry_dict_huge_int():
    assert model_match._score_from_entry({"score": 10 ** 400}) == (None, None)


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_coerce_leaderboard_huge_int():
    entries = model_match._coerce_leaderboard({"m1": 10 ** 400})
    assert len(entries) == 1
    # unusable scalar score is dropped rather than crashing
    assert "score" not in entries[0]


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_match_huge_int_leaderboard():
    out = model_match.match([{"id": "m1"}], {"m1": 10 ** 400})
    assert len(out) == 1
    assert "score" not in out[0]


@pytest.mark.xfail(strict=True, reason="READY-PATCH not applied: OverflowError")
def test_pin_score_from_entry_huge_int_in_scores_dict():
    # a huge int nested as a task score must not crash _score_from_entry
    res = model_match._score_from_entry({"scores": {"coding": 10 ** 400}})
    assert res[0] is None
    assert res[1] == {"coding": 10 ** 400}
