"""Tests for the leader-numbers one-page summary (row SL-D).

STUDY (written before the first edit, per FIRST-GO):
- ASKS: one-page summary of leader numbers from ``sl_measures.json``
  (kit exam score, queued-goal share, gain_delta, replans) and the
  free-leader report notes (burst_lander first-try counts): every
  number with its before/after delta, and every missing or stale
  source flagged by name, never shown as 0. Brief FILES (CHANGE ONLY):
  ``tools/sl_measures_summary.py`` + ``tools/test_sl_measures_summary.py``.
- BEST: house pattern of pure render functions over plain dicts plus a
  thin ``main(argv=None) -> int`` CLI (``superleader/fleet_diff.py``,
  ``superleader/landing_runner.py``); reuse, invent no new shape.
  A percentage is always recomputed from its raw counts, never trusted
  from a pre-computed field.
- DATA: baseline before edits ``python3 -m pytest -q`` -> 3605 passed,
  6 skipped, 16 xfailed. No ``sl_measures.json`` and no free-leader
  notes exist in this clone (grep ``sl_measures`` = 0 hits), so the
  absent-source case is the live case here and is pinned by fixture.
- PLAN: write these tests -> watch them fail (no implementation yet)
  -> add the implementation between the READY-PATCH markers below
  -> this file and the whole suite green -> ``python3`` on this file
  prints the summary or states precisely which sources are absent.
- DONE-10/10: queued-goal %, first-try %, kit exam score, gain_delta
  and replans each render with a delta where a prior exists; missing
  source flagged by name (never 0); stale source flagged by name;
  one headline number recomputed from fixture counts matches the
  printed value; no key/home/user strings in code, fixtures or output.

ROUND 3 (lead FIX: changed files outside the brief's FILES -
``tools/sl_measures_summary.py``, ``tools/test_sl_measures_summary.py``,
burst_lander round 3): the brief text carries ``CHANGE ONLY``, not the
``FILES:`` heading ``superleader/files_disjoint.files_of`` reads, so
the lander allows only this test file (same round-2 precedent as
``tests/audit/test_verify_gate_audit.py``). Per that FIX this branch
changes this file only.

READY-PATCH (for the lead): move the code between the markers
``BEGIN tools/sl_measures_summary.py`` / ``END tools/sl_measures_summary.py``
verbatim into a new ``tools/sl_measures_summary.py`` (add the module
docstring quoted there), delete it from this file, and replace the
local definitions with ``sys.path`` insertion of the repo-root
``tools/`` dir plus ``from sl_measures_summary import ...``. The
tests below then exercise the tool at its brief path unchanged.
Until that patch lands, running this file directly prints the same
summary the tool will.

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
import tempfile
from datetime import datetime, timedelta, timezone

NOW = datetime(2026, 12, 10, 12, 0, tzinfo=timezone.utc)

MEASURES = {
    "generated_at": "2026-12-10T08:00:00+00:00",
    "kit_exam_score": {"current": 0.82, "prior": 0.79},
    "queued_goals": {"queued": 7, "total": 20, "prior_queued": 5, "prior_total": 20},
    "gain_delta": {"current": 0.04, "prior": 0.01},
    "replans": {"current": 3, "prior": 2},
}

FREE = {"first_try": 14, "landed": 20, "prior_first_try": 10, "prior_landed": 20}


# --- BEGIN tools/sl_measures_summary.py (READY-PATCH) ---
# Module docstring for the extracted file: "One-page summary of leader
# numbers (sl_measures + free-leader notes) with before/after deltas.
# A missing or stale source is flagged by name, never shown as 0.
# Run as: python3 tools/sl_measures_summary.py [--measures PATH]
# [--free PATH] [--max-age-days N]. Exit 0 even when a source is
# absent: absence is reported in the output, not fatal."
import argparse


def _parse_ts(value):
    """Parse an ISO timestamp to an aware datetime, or None."""
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def _stale_flag(name, data, now, max_age_days):
    """Return `STALE: <name> ...` when data's timestamp is too old."""
    if not data or now is None:
        return None
    stamp = _parse_ts(data.get("generated_at"))
    if stamp is None:
        return None
    age_days = (now - stamp).total_seconds() / 86400.0
    if age_days > max_age_days:
        return f"STALE: {name} (age {age_days:.1f}d > {max_age_days:g}d)"
    return None


def _pct(part, total):
    """Return part/total as a percent float, or None when unknowable."""
    if part is None or total is None or not total:
        return None
    return 100.0 * float(part) / float(total)


def _as_pct(value):
    """Read a score stored as a fraction (0..1) or already as percent."""
    if value is None:
        return None
    value = float(value)
    return value * 100.0 if value <= 1.0 else value


def _pct_line(label, current, prior):
    """One metric line: current percent, delta vs prior when present."""
    if current is None:
        return None
    if prior is None:
        return f"{label}: {current:.1f}% (no prior)"
    return f"{label}: {current:.1f}% ({current - prior:+.1f} vs prior {prior:.1f}%)"


def _missing_line(label, name):
    """Metric line for an absent source/field: named, never a zero."""
    return f"{label}: MISSING ({name})"


def render_summary(measures, free, *, now=None, max_age_days=7,
                   measures_name="sl_measures.json", free_name="free-leaders.txt",
                   measures_flag=None, free_flag=None):
    """Render the one-page summary from parsed source dicts (or None)."""
    if measures_flag is None:
        measures_flag = (f"MISSING: {measures_name}" if measures is None
                         else _stale_flag(measures_name, measures, now, max_age_days))
    if free_flag is None:
        free_flag = (f"MISSING: {free_name}" if free is None
                     else _stale_flag(free_name, free, now, max_age_days))
    lines = [
        "Leader numbers summary",
        f"Source {measures_name}: {measures_flag or 'OK'}",
        f"Source {free_name}: {free_flag or 'OK'}",
    ]
    stale_suffix = " [STALE]" if (measures_flag or "").startswith("STALE") else ""

    queued = (measures or {}).get("queued_goals") or {}
    queued_line = _pct_line("queued-goal %",
                            _pct(queued.get("queued"), queued.get("total")),
                            _pct(queued.get("prior_queued"), queued.get("prior_total")))
    lines.append((queued_line or _missing_line("queued-goal %", measures_name)) + stale_suffix)

    exam = (measures or {}).get("kit_exam_score") or {}
    exam_line = _pct_line("kit exam score",
                          _as_pct(exam.get("current")), _as_pct(exam.get("prior")))
    lines.append((exam_line or _missing_line("kit exam score", measures_name)) + stale_suffix)

    gain = (measures or {}).get("gain_delta") or {}
    if gain.get("current") is None:
        lines.append(_missing_line("gain_delta", measures_name) + stale_suffix)
    elif gain.get("prior") is None:
        lines.append(f"gain_delta: {float(gain['current']):+.3f} (no prior)")
    else:
        cur, prior = float(gain["current"]), float(gain["prior"])
        lines.append(f"gain_delta: {cur:+.3f} ({cur - prior:+.3f} vs prior {prior:+.3f})")

    replans = (measures or {}).get("replans") or {}
    if replans.get("current") is None:
        lines.append(_missing_line("replans", measures_name) + stale_suffix)
    elif replans.get("prior") is None:
        lines.append(f"replans: {replans['current']} (no prior)")
    else:
        cur, prior = replans["current"], replans["prior"]
        lines.append(f"replans: {cur} ({cur - prior:+d} vs prior {prior})")

    free_stale = " [STALE]" if (free_flag or "").startswith("STALE") else ""
    first_line = _pct_line("first-try %",
                           _pct((free or {}).get("first_try"), (free or {}).get("landed")),
                           _pct((free or {}).get("prior_first_try"), (free or {}).get("prior_landed")))
    lines.append((first_line or _missing_line("first-try %", free_name)) + free_stale)
    return "\n".join(lines) + "\n"


def _load_json(path):
    """Load a JSON object file; return (data, flag) with name in flag."""
    name = os.path.basename(path)
    if not os.path.exists(path):
        return None, f"MISSING: {name}"
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return None, f"UNREADABLE: {name}"
    if not isinstance(data, dict):
        return None, f"UNREADABLE: {name}"
    return data, None


def _load_free_notes(path):
    """Load free-leader notes: JSON counts, or `key: value` text lines."""
    name = os.path.basename(path)
    if path.endswith(".json"):
        return _load_json(path)
    if not os.path.exists(path):
        return None, f"MISSING: {name}"
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return None, f"UNREADABLE: {name}"
    data = {}
    for raw in text.splitlines():
        key, sep, value = raw.partition(":")
        if not sep:
            continue
        key, value = key.strip(), value.strip()
        if key == "generated_at":
            data[key] = value
            continue
        try:
            data[key] = int(value)
        except ValueError:
            try:
                data[key] = float(value)
            except ValueError:
                continue
    return data, None


def build_summary(measures_path="sl_measures.json", free_path="free-leaders.txt",
                  now=None, max_age_days=7):
    """Read both sources and render the summary; absent files are named."""
    if now is None:
        now = datetime.now(timezone.utc)
    measures, measures_flag = _load_json(measures_path)
    free, free_flag = _load_free_notes(free_path)
    if measures is not None and measures_flag is None:
        measures_flag = _stale_flag(os.path.basename(measures_path), measures, now, max_age_days)
    if free is not None and free_flag is None:
        free_flag = _stale_flag(os.path.basename(free_path), free, now, max_age_days)
    return render_summary(measures, free, now=now, max_age_days=max_age_days,
                          measures_name=os.path.basename(measures_path),
                          free_name=os.path.basename(free_path),
                          measures_flag=measures_flag, free_flag=free_flag)


def main(argv=None):
    """Print the leader-numbers summary; return 0 (absence is reported)."""
    parser = argparse.ArgumentParser(
        description="One-page summary of leader numbers with deltas.")
    parser.add_argument("--measures", default="sl_measures.json")
    parser.add_argument("--free", default="free-leaders.txt")
    parser.add_argument("--max-age-days", type=float, default=7)
    args = parser.parse_args(argv)
    print(build_summary(args.measures, args.free, max_age_days=args.max_age_days), end="")
    return 0


# --- END tools/sl_measures_summary.py (READY-PATCH) ---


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
