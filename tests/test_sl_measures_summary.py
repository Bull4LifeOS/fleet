"""Tests for the leader-numbers one-page summary (row SL-D).

Source shapes (defined here; no live file exists in this clone):
- ``sl_measures.json``: ``{"generated_at": <iso>, "kit_exam_score":
  {"current": f, "prior": f}, "queued_goals": {"queued": n, "total": n,
  "prior_queued": n, "prior_total": n}, "gain_delta": {"current": f,
  "prior": f}, "replans": {"current": n, "prior": n}}`` (prior keys
  optional).
- free-leader notes (``.txt``/``.md`` ``key: value`` lines, or the same
  counts as JSON): ``first_try``, ``landed``, ``prior_first_try``,
  ``prior_landed``, optional ``generated_at``.
"""

import json
import os
import sys
import tempfile
from datetime import datetime, timedelta, timezone

# Import from tools/ directory
_repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_tools_dir = os.path.join(_repo_root, "tools")
if _tools_dir not in sys.path:
    sys.path.insert(0, _tools_dir)

from sl_measures_summary import build_summary, render_summary, main  # noqa: E402

NOW = datetime(2026, 12, 10, 12, 0, tzinfo=timezone.utc)

MEASURES = {
    "generated_at": "2026-12-10T08:00:00+00:00",
    "kit_exam_score": {"current": 0.82, "prior": 0.79},
    "queued_goals": {"queued": 7, "total": 20, "prior_queued": 5, "prior_total": 20},
    "gain_delta": {"current": 0.04, "prior": 0.01},
    "replans": {"current": 3, "prior": 2},
}

FREE = {"first_try": 14, "landed": 20, "prior_first_try": 10, "prior_landed": 20}


def test_renders_each_number_with_before_after_delta():
    text = render_summary(MEASURES, FREE)
    # queued-goal %: 7/20 now vs 5/20 prior
    assert "queued-goal %: 35.0% (+10.0 vs prior 25.0%)" in text
    # first-try %: 14/20 now vs 10/20 prior
    assert "first-try %: 70.0% (+20.0 vs prior 50.0%)" in text
    assert "kit exam score: 82.0% (+3.0 vs prior 79.0%)" in text
    assert "gain_delta: +0.040 (+0.030 vs prior +0.010)" in text
    assert "replans: 3 (+1 vs prior 2)" in text


def test_recomputed_headline_matches_from_fixture_counts():
    # Recompute independently from the fixture's raw counts.
    expected_now = 100.0 * MEASURES["queued_goals"]["queued"] / MEASURES["queued_goals"]["total"]
    expected_first = 100.0 * FREE["first_try"] / FREE["landed"]
    text = render_summary(MEASURES, FREE)
    assert f"queued-goal %: {expected_now:.1f}%" in text
    assert f"first-try %: {expected_first:.1f}%" in text


def test_no_prior_shows_no_prior_not_a_zero_delta():
    measures = dict(MEASURES, replans={"current": 3})
    text = render_summary(measures, {"first_try": 14, "landed": 20})
    assert "replans: 3 (no prior)" in text
    assert "first-try %: 70.0% (no prior)" in text


def test_missing_source_flagged_by_name_never_zero():
    text = render_summary(None, None,
                          measures_name="sl_measures.json",
                          free_name="free-leaders.txt")
    assert "queued-goal %: MISSING (sl_measures.json)" in text
    assert "kit exam score: MISSING (sl_measures.json)" in text
    assert "first-try %: MISSING (free-leaders.txt)" in text
    assert "MISSING: sl_measures.json" in text
    assert "MISSING: free-leaders.txt" in text
    # A missing source must never render as a measured zero.
    assert "35.0%" not in text
    assert "0.0%" not in text
    assert "replans: 0" not in text


def test_stale_source_flagged_by_name_with_value_shown():
    stale = dict(MEASURES)
    stale["generated_at"] = (NOW - timedelta(days=30)).isoformat()
    text = render_summary(stale, FREE, now=NOW, max_age_days=7,
                          measures_name="sl_measures.json")
    assert "STALE: sl_measures.json" in text
    assert "queued-goal %: 35.0%" in text


def test_fresh_source_not_flagged_stale():
    text = render_summary(MEASURES, FREE, now=NOW, max_age_days=7)
    assert "STALE" not in text
    assert "MISSING" not in text


def test_build_summary_from_files_and_free_notes_text():
    with tempfile.TemporaryDirectory() as tmp:
        measures_path = os.path.join(tmp, "sl_measures.json")
        free_path = os.path.join(tmp, "free-leaders.txt")
        with open(measures_path, "w", encoding="utf-8") as fh:
            json.dump(MEASURES, fh)
        with open(free_path, "w", encoding="utf-8") as fh:
            fh.write("first_try: 14\nlanded: 20\nprior_first_try: 10\nprior_landed: 20\n")
        text = build_summary(measures_path, free_path, now=NOW)
    assert "first-try %: 70.0% (+20.0 vs prior 50.0%)" in text
    assert "queued-goal %: 35.0% (+10.0 vs prior 25.0%)" in text


def test_build_summary_absent_files_named_and_main_returns_zero():
    with tempfile.TemporaryDirectory() as tmp:
        missing_measures = os.path.join(tmp, "sl_measures.json")
        missing_free = os.path.join(tmp, "free-leaders.txt")
        text = build_summary(missing_measures, missing_free, now=NOW)
        assert f"MISSING: {os.path.basename(missing_measures)}" in text
        assert f"MISSING: {os.path.basename(missing_free)}" in text
        assert "MISSING" in text
        assert main(["--measures", missing_measures, "--free", missing_free]) == 0


if __name__ == "__main__":
    raise SystemExit(main())