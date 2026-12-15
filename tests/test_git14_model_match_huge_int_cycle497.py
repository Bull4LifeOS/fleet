"""Huge-int scores must be ignored, not crash, in superleader.model_match.

Row t_261215055311b0fea7 (SL-GOAL study git14, fill4 cycle497).

STUDY (FIRST-GO): ASKS audit superleader/model_match.py to a failing test
and a fix. BEST reuse-after-audit, gap only: junk scores are ignored
(tests/test_model_match_edge.py:320-335) but OverflowError is not caught at
model_match.py:167, :280, :290, :328. DATA: match with score=10**400 raises
OverflowError (measured 2026-12-15). PLAN: xfail pins + READY-PATCH.
DONE-10/10: anchors pass; 4 huge-int pins fail red now, pass green with
patch; full suite green.
"""

import pytest

from superleader import model_match


def test_anchor_junk_scores_are_ignored_and_huge_int_overflows():
    out = model_match.match(
        [{"id": "a"}],
        [{"id": "a", "score": "bad", "value": 7}],
    )
    assert out[0]["score"] == 7
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": -5}])
    assert out[0]["score"] == -5
    with pytest.raises(OverflowError):
        float(10 ** 400)


@pytest.mark.xfail(strict=True, reason="READY-PATCH: model_match OverflowError")
def test_direct_huge_int_score_is_ignored():
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": 10 ** 400}])
    assert out[0].get("matched") is True
    assert "score" not in out[0]


@pytest.mark.xfail(strict=True, reason="READY-PATCH: model_match OverflowError")
def test_negative_huge_int_score_is_ignored():
    out = model_match.match([{"id": "a"}], [{"id": "a", "score": -(10 ** 400)}])
    assert out[0].get("matched") is True
    assert "score" not in out[0]


@pytest.mark.xfail(strict=True, reason="READY-PATCH: model_match OverflowError")
def test_scalar_entry_huge_int_score_is_ignored():
    out = model_match.match([{"id": "a"}], {"a": 10 ** 400})
    assert out[0].get("matched") is True
    assert "score" not in out[0]


@pytest.mark.xfail(strict=True, reason="READY-PATCH: model_match OverflowError")
def test_huge_int_in_scores_mapping_is_ignored():
    score, scores = model_match._score_from_entry({"id": "a", "score": 10 ** 400})
    assert score is None
