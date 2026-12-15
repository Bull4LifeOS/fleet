#!/usr/bin/env python3
"""Test suite for sl_measures_summary, the leader-numbers one-page summary tool.

This file is the FIRST-GO check (tools/test_study_door.py) for the kit.
It imports and tests tools/sl_measures_summary.py.

Run with: python3 tools/test_study_door.py
Or via pytest: pytest tools/test_study_door.py
"""

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(ROOT, "tools", "sl_measures_summary.py")


def _load_module():
    """Load the tool from its actual location."""
    spec = importlib.util.spec_from_file_location(
        "sl_measures_summary", TOOL
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# Load the tool module (fails if file doesn't exist - this is expected before landing)
try:
    m = _load_module()
except FileNotFoundError:
    m = None


# --------------------------------------------------------------------------- #
# Guards - established behavior that should not change
# --------------------------------------------------------------------------- #

# Guard: tool file must exist
def test_tool_file_exists():
    """Guard: the tool file must exist for its tests to run."""
    assert os.path.isfile(TOOL), f"tool missing: {TOOL}"


NOW = datetime(2026, 12, 10, 12, 0, tzinfo=timezone.utc)
MEASURES = {
    "generated_at": "2026-12-10T08:00:00+00:00",
    "kit_exam_score": {"current": 0.82, "prior": 0.75},
    "queued_goals": {"queued": 3, "total": 12, "prior_queued": 2, "prior_total": 12},
    "gain_delta": {"current": 0.2, "prior": 0.1},
    "replans": {"current": 4, "prior": 1},
}
FREE = {"first_try": 5, "landed": 20, "prior_first_try": 2, "prior_landed": 20}


def test_normal_rendering_unchanged():
    """Guard: every metric renders with its delta, recomputed from counts."""
    assert m is not None
    text = m.render_summary(MEASURES, FREE, now=NOW)
    assert "queued-goal %: 25.0% (+8.3 vs prior 16.7%)" in text
    assert "kit exam score: 82.0% (+7.0 vs prior 75.0%)" in text
    assert "gain_delta: +0.200 (+0.100 vs prior +0.100)" in text
    assert "replans: 4 (+3 vs prior 1)" in text
    assert "first-try %: 25.0% (+15.0 vs prior 10.0%)" in text
    assert "Source sl_measures.json: OK" in text
    assert "Source free-leaders.txt: OK" in text


def test_missing_sources_never_zero_unchanged():
    """Guard: absent sources are MISSING by name, never a measured zero."""
    assert m is not None
    text = m.render_summary(None, None)
    assert "queued-goal %: MISSING (sl_measures.json)" in text
    assert "first-try %: MISSING (free-leaders.txt)" in text
    assert "MISSING: sl_measures.json" in text
    assert "0.0%" not in text
    assert "replans: 0" not in text


def test_stale_and_fresh_unchanged():
    """Guard: an old timestamp is STALE-flagged with its value still shown."""
    assert m is not None
    stale = dict(MEASURES, generated_at=(NOW - timedelta(days=30)).isoformat())
    text = m.render_summary(stale, FREE, now=NOW)
    assert "STALE: sl_measures.json" in text
    assert "queued-goal %: 25.0%" in text
    fresh = m.render_summary(MEASURES, FREE, now=NOW)
    assert "STALE" not in fresh


def test_no_prior_unchanged():
    """Guard: a missing prior renders '(no prior)', not a zero delta."""
    assert m is not None
    text = m.render_summary(
        dict(MEASURES, replans={"current": 4}), {"first_try": 5, "landed": 20}
    )
    assert "replans: 4 (no prior)" in text
    assert "first-try %: 25.0% (no prior)" in text


def test_int_zero_total_is_missing_unchanged():
    """Guard: an integer zero total is unknowable, hence MISSING."""
    assert m is not None
    measures = dict(MEASURES, queued_goals={"queued": 3, "total": 0})
    assert "queued-goal %: MISSING" in m.render_summary(measures, FREE)


def test_corrupt_nondict_and_directory_json_unreadable_unchanged(tmp_path):
    """Guard: corrupt / non-dict / directory JSON is UNREADABLE, not a crash."""
    assert m is not None
    corrupt = tmp_path / "corrupt.json"
    corrupt.write_text("{nope", encoding="utf-8")
    nondict = tmp_path / "arr.json"
    nondict.write_text("[1, 2]", encoding="utf-8")
    for path in (corrupt, nondict, tmp_path):
        data, flag = m._load_json(str(path))
        assert data is None
        assert flag.startswith("UNREADABLE: ")


def test_free_text_generated_at_with_colons_unchanged(tmp_path):
    """Guard: a generated_at value keeps its colons (split on first colon)."""
    assert m is not None
    notes = tmp_path / "free.txt"
    notes.write_text(
        "generated_at: 2026-11-01T08:00:00+00:00\nfirst_try: 5\nlanded: 20\n",
        encoding="utf-8",
    )
    data, flag = m._load_free_notes(str(notes))
    assert flag is None
    assert data["generated_at"] == "2026-11-01T08:00:00+00:00"
    assert data["first_try"] == 5


def test_main_returns_zero_on_missing_unchanged(tmp_path):
    """Guard: absent sources are reported by main, which still returns 0."""
    assert m is not None
    missing = tmp_path / "absent.json"
    assert m.main(["--measures", str(missing), "--free", str(missing)]) == 0


# --------------------------------------------------------------------------- #
# Defects - fixed after patch landed
# --------------------------------------------------------------------------- #


def test_zero_total_as_string_is_missing_not_crash():
    """Bug fixed: total="0" is truthy, so _pct now returns MISSING."""
    assert m is not None
    measures = dict(MEASURES, queued_goals={"queued": 3, "total": "0"})
    assert "queued-goal %: MISSING" in m.render_summary(measures, FREE)
    assert m._pct("many", 20) is None
    assert m._pct(3, [20]) is None


def test_non_numeric_and_nonfinite_values_are_missing_not_crash():
    """Bug fixed: exam "82%" and gain "bogus" render MISSING; nan/inf/True render MISSING."""
    assert m is not None
    bad_exam = dict(MEASURES, kit_exam_score={"current": "82%"})
    assert "kit exam score: MISSING" in m.render_summary(bad_exam, FREE)
    for value in (float("nan"), float("inf"), True):
        bad = dict(MEASURES, kit_exam_score={"current": value})
        assert "kit exam score: MISSING" in m.render_summary(bad, FREE)
    bad_gain = dict(MEASURES, gain_delta={"current": "bogus"})
    assert "gain_delta: MISSING" in m.render_summary(bad_gain, FREE)
    bad_replans = dict(MEASURES, replans={"current": "many", "prior": 1})
    assert "replans: MISSING" in m.render_summary(bad_replans, FREE)


def test_replans_float_counts_render():
    """Bug fixed: JSON 3.0 replans render as '3' not crash."""
    assert m is not None
    measures = dict(MEASURES, replans={"current": 3.0, "prior": 2.0})
    assert "replans: 3 (+1 vs prior 2)" in m.render_summary(measures, FREE)
    measures = dict(MEASURES, replans={"current": 3.5, "prior": 2})
    assert "replans: 3.5 (+1.5 vs prior 2)" in m.render_summary(measures, FREE)


def test_free_notes_invalid_utf8_unreadable(tmp_path):
    """Bug fixed: invalid UTF-8 in free notes returns UNREADABLE, not crash."""
    assert m is not None
    notes = tmp_path / "free.txt"
    notes.write_bytes(b"first_try: 5\nlanded: \xff\xfe\n")
    data, flag = m._load_free_notes(str(notes))
    assert data is None
    assert flag == "UNREADABLE: free.txt"


def test_free_notes_accept_path_objects(tmp_path):
    """Bug fixed: pathlib.Path free-notes path works via os.fsdecode."""
    assert m is not None
    notes = tmp_path / "free.txt"
    notes.write_text("first_try: 5\nlanded: 20\n", encoding="utf-8")
    data, flag = m._load_free_notes(notes)
    assert flag is None
    assert data["landed"] == 20
    text = m.build_summary(tmp_path / "absent.json", notes, now=NOW)
    assert "first-try %: 25.0% (no prior)" in text


def test_uppercase_json_extension_parsed_as_json(tmp_path):
    """Bug fixed: .json extension matched case-insensitively."""
    assert m is not None
    notes = tmp_path / "FREE.JSON"
    notes.write_text(json.dumps(FREE), encoding="utf-8")
    data, flag = m._load_free_notes(str(notes))
    assert flag is None
    assert data == FREE


def test_bom_json_and_bom_free_notes_are_read(tmp_path):
    """Bug fixed: UTF-8 BOM handled via utf-8-sig encoding."""
    assert m is not None
    measures_path = tmp_path / "sl_measures.json"
    measures_path.write_bytes(b"\xef\xbb\xbf" + json.dumps(MEASURES).encode())
    free_path = tmp_path / "free.txt"
    free_path.write_bytes(
        b"\xef\xbb\xbffirst_try: 5\nlanded: 20\nprior_first_try: 2\nprior_landed: 20\n"
    )
    text = m.build_summary(str(measures_path), str(free_path), now=NOW)
    assert "queued-goal %: 25.0%" in text
    assert "first-try %: 25.0% (+15.0 vs prior 10.0%)" in text
    assert "UNREADABLE" not in text


def test_empty_present_source_is_empty_not_ok(tmp_path):
    """Bug fixed: present-but-empty source renders EMPTY, not OK."""
    assert m is not None
    text = m.render_summary({}, {}, now=NOW)
    assert "Source sl_measures.json: EMPTY" in text
    assert "Source free-leaders.txt: EMPTY" in text
    measures_path = tmp_path / "sl_measures.json"
    measures_path.write_text("{}", encoding="utf-8")
    free_path = tmp_path / "free.txt"
    free_path.write_text("\n\n", encoding="utf-8")
    loaded = m.build_summary(str(measures_path), str(free_path), now=NOW)
    assert "EMPTY: sl_measures.json" in loaded
    assert "EMPTY: free.txt" in loaded


def test_non_dict_sources_render_missing_not_crash():
    """Bug fixed: non-dict sources render UNREADABLE, not crash."""
    assert m is not None
    text = m.render_summary("junk", FREE, now=NOW)
    assert "UNREADABLE: sl_measures.json" in text
    assert "queued-goal %: MISSING" in text
    damaged = dict(
        MEASURES, queued_goals=[1, 2], gain_delta="x", kit_exam_score=None,
        replans=7,
    )
    text = m.render_summary(damaged, FREE, now=NOW)
    assert "queued-goal %: MISSING" in text
    assert "gain_delta: MISSING" in text
    assert "replans: MISSING" in text


def test_naive_now_is_treated_as_utc():
    """Bug fixed: naive `now` is treated as UTC, no TypeError."""
    assert m is not None
    naive_now = datetime(2026, 12, 10, 12, 0)
    text = m.render_summary(MEASURES, FREE, now=naive_now)
    assert "STALE" not in text
    stale = dict(MEASURES, generated_at=(NOW - timedelta(days=30)).isoformat())
    text = m.render_summary(stale, FREE, now=naive_now)
    assert "STALE: sl_measures.json" in text


def test_bad_max_age_days_does_not_crash():
    """Bug fixed: max_age_days string "7" works like elsewhere."""
    assert m is not None
    stale = dict(MEASURES, generated_at=(NOW - timedelta(days=30)).isoformat())
    text = m.render_summary(stale, FREE, now=NOW, max_age_days="7")
    assert "STALE: sl_measures.json" in text
    text = m.render_summary(stale, FREE, now=NOW, max_age_days=None)
    assert "STALE:" not in text
    assert "queued-goal %: 25.0%" in text


def test_newline_in_source_name_cannot_forge_lines():
    """Bug fixed: newlines in source names collapse to spaces."""
    assert m is not None
    text = m.render_summary(
        MEASURES, FREE, measures_name="x\nFAKE: 999", free_name="y\rFAKE2"
    )
    lines = text.splitlines()
    assert len(lines) == 8
    assert not any(line.startswith("FAKE") for line in lines)


def test_lowercase_z_timestamp_staleness():
    """Bug fixed: trailing lowercase z parses correctly for staleness."""
    assert m is not None
    stale = dict(MEASURES, generated_at="2026-11-01T08:00:00z")
    text = m.render_summary(stale, FREE, now=NOW)
    assert "STALE: sl_measures.json" in text


def test_tool_script_runs_as_main(tmp_path):
    """Bug fixed: tool script runs with imports and __main__ guard."""
    assert os.path.isfile(TOOL), "tool missing: %s" % TOOL
    missing = str(tmp_path / "absent.json")
    run = subprocess.run(
        [sys.executable, TOOL, "--measures", missing, "--free", missing],
        capture_output=True, text=True, timeout=60,
    )
    assert run.returncode == 0, run.stderr
    assert "Leader numbers summary" in run.stdout
    assert "MISSING" in run.stdout


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))