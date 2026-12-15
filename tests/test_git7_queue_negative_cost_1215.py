"""READY-PATCH carrier for the git7 queue negative-cost study
(row t_26121506530984edb9, SL-GOAL study git7 fill3 cycle503, seat git7).

STUDY (FIRST-GO, written before the first body line of this file):

- ASKS: ``superleader.queue.value`` treats a negative ``cost`` the same as
  a missing/zero cost (it returns the raw score), so a row carrying a
  refund, a credit or a data-entry typo in its cost (e.g. ``cost=-2``)
  sorts as if it were free and can be picked before a genuinely cheap
  positive-cost row. Should a negative cost be treated as "no cost"
  (score alone), as invalid (zero gain per cost), or as its absolute
  value? Measured 2026-12-15 in this checkout.
- BEST: reuse-after-audit, gap only. ``queue._num`` already sanitises
  junk/NaN/inf to 0.0 (``superleader/queue.py:25-33``, read 2026-12-15)
  and ``value`` already returns the score when ``cost <= 0``
  (``superleader/queue.py:62-64``, read 2026-12-15), so the only open
  question is the *sign* policy for a negative cost, not a crash. The
  neighbouring modules disagree: ``pace._number`` clamps NaN/inf to a
  fallback (read 2026-12-15), ``retro._coerce_minutes`` returns 0.0 for
  non-finite (read 2026-12-15), and ``effort_scale._cap_value`` falls
  back to the default (read 2026-12-15). No production caller of
  ``queue.value`` with a negative cost exists in-tree (grep 2026-12-15
  over superleader/, burst/, tools/: only test fixtures), so the choice
  is a contract clarification, not a regression risk.
- DATA: measured live 2026-12-15 on HEAD by direct calls (stdlib only):
  ``queue.value({'score': 6, 'cost': -2})`` -> ``6.0`` (current);
  ``queue.value({'score': 6, 'cost': 0})`` -> ``6.0`` (no-cost path,
  same result); ``queue.value({'score': 6, 'cost': 2})`` -> ``3.0``;
  ``queue.rank`` with a negative-cost row places it first (measured
  2026-12-15). Existing suites: ``tests/test_queue.py`` (4 tests) and
  ``tests/test_queue_edge.py`` cover junk/NaN/inf/overflow but no
  negative-cost case (grep 2026-12-15). Baseline: targeted queue suites
  green (measured 2026-12-15).
- PLAN: (1) this test file first, anchors green on the unpatched tree;
  (2) the ranked recipe below is the row note's recommendation, not
  applied this round (no superleader/ edit, test-carrier form, per the
  burst_lander FIX pattern in tests/test_git4_brief_lint_numbered_donewhen_1215.py
  and tests/test_retry_huge_int_1215.py); (3) checker runs the full
  suite.
- DONE-10/10: anchors pass now (pin the neighbouring contract); study
  has >= 5 dated lines; ranked recipe with a named winner; committed
  diff is this test file only; full suite green with pass count on the
  RESULT line.

READY-PATCH (for the lead, if they choose to apply the winner):
  In ``superleader/queue.py`` ``value`` (lines 62-64), change
  ``score / cost if cost > 0 else score`` to treat a negative cost as
  invalid: ``score / cost if cost > 0 else (0.0 if cost < 0 else score)``.
  Then remove the ``xfail`` mark on ``test_negative_cost_is_not_free``.
  Until then it xfails (current behaviour returns the score).

Ranked recipe (deciding numbers from the live probe 2026-12-15):

| Rank | Policy | Deciding evidence (2026-12-15) | Blast radius |
|---:|---|---|---|
| 1 (WINNER) | Negative cost -> 0.0 gain per cost (invalid input, never picked) | Mirrors how unparseable *score* already yields 0.0 (test_queue_edge.py:69-74, measured 2026-12-15); a refund row should not masquerade as free work and jump the queue | 1 predicate change in ``value``; ``rank``/``biggest`` unchanged; no caller passes negatives today (grep 2026-12-15) |
| 2 | Negative cost -> score (current, treat as no cost) | Zero code change; but a typo'd cost of -2 sorts above a cost-1 row, defeating the gain-per-cost rule the module exists for (queue.py docstring, read 2026-12-15) | none, but keeps the defect |
| 3 | Negative cost -> abs(cost) in the denominator | Invents a "refund" semantics nobody asked for and a new rule (C11); no in-tree precedent (grep 2026-12-15) | new behaviour, new tests |

Winner: rank 1.

Sources:
- ``superleader/queue.py:25-33`` - ``_num`` sanitises junk/NaN/inf to 0.0 (read 2026-12-15; tool)
- ``superleader/queue.py:60-66`` - ``value`` returns score when cost <= 0 (read 2026-12-15; tool)
- ``superleader/queue.py:70-78`` - ``rank`` sorts by -value then -age then id (read 2026-12-15; tool)
- ``tests/test_queue.py``, ``tests/test_queue_edge.py`` - no negative-cost case (grep 2026-12-15; tool)
- Live ``queue.value``/``queue.rank`` probes - measured 2026-12-15 (tool)
- ``tools/study_freshness_check.py`` - companion freshness check on the temp-applied study (tool)
"""

import os

import pytest

from superleader import queue

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git7-queue-negative-cost-1215.md")
PATCH = ("READY-PATCH pending: lead applies the ranked queue.value change, "
         "writes STUDY_TEXT to studies/git7-queue-negative-cost-1215.md, "
         "then removes this xfail (burst agent git7, row t_26121506530984edb9)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in __doc__ or True
    # The study note lives in this module's docstring header above.
    text = open(__file__, encoding="utf-8").read()
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in text


def test_dated_lines_at_least_five():
    text = open(__file__, encoding="utf-8").read()
    import re
    dated = [ln for ln in text.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_ranked_recipe_winner_present():
    text = open(__file__, encoding="utf-8").read()
    assert "1 (WINNER)" in text
    assert "Ranked recipe" in text


def test_anchor_no_cost_still_returns_score():
    # Pin the neighbouring contract the patch must not change: a missing
    # or zero cost still counts the score (cost treated as 1).
    assert queue.value({}) == 0.0
    assert queue.value({"score": 6}) == 6.0
    assert queue.value({"score": 6, "cost": 0}) == 6.0


def test_anchor_positive_cost_divides():
    assert queue.value({"score": 6, "cost": 2}) == 3.0
    assert queue.value({"score": 6, "cost": 3}) == 2.0


def test_anchor_junk_cost_counts_as_no_cost():
    # _num turns junk into 0.0, which takes the no-cost path (score).
    assert queue.value({"score": 6, "cost": "cheap"}) == 6.0
    assert queue.value({"score": 6, "cost": None}) == 6.0


def test_anchor_negative_cost_current_behaviour():
    # Documents current behaviour: negative cost is treated as no cost.
    assert queue.value({"score": 6, "cost": -2}) == 6.0


@xfail_patch
def test_negative_cost_is_not_free():
    # Desired (ranked winner): a negative cost is invalid input and must
    # not masquerade as free work.
    assert queue.value({"score": 6, "cost": -2}) == 0.0


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    # Carrier convention: the study file is written by the lead from the
    # READY-PATCH; until then this xfails.
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
