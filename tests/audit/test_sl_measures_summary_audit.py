"""SL-GOAL audit tests for ``tools/sl_measures_summary.py`` (row t_261210141928ecd74f, git46).

Module audited: the SL-D tool. In this clone it has NOT landed as
``tools/sl_measures_summary.py`` (no ``tools/`` directory exists); it
exists only as the READY-PATCH block in
``tests/test_sl_measures_summary.py:76-273`` (landed at commit
``4011015d65f1002da40aa75340c36054d99f0f50``, on main). This audit
therefore loads that embedded copy when the tool file is absent, and
the real ``tools/sl_measures_summary.py`` when the lead lands it.

STUDY note (written before the first code edit, per FIRST-GO):
- ASKS: audit ``tools/sl_measures_summary.py`` end to end; prove each
  defect with a test that is RED on the unmodified module; fix the
  module minimally, each fix tied to its red test; full suite green
  after. Files: this new audit file + fixes in
  ``tools/sl_measures_summary.py`` only where red tests prove defects.
- BEST: keep the module's own invariants - a missing or unreadable
  source is flagged by name and never shown as 0, absence is reported
  not fatal (``main`` returns 0), percentages are recomputed from raw
  counts (``tests/test_sl_measures_summary.py:10-14,47-55``). Damaged
  input degrades to MISSING/UNREADABLE, never a crash - the same
  house rule as the landed meter/notify audits. Invent no new shape.
- DATA: baseline before edits ``python3 -m pytest -q`` ->
  3650 passed, 6 skipped, 100 xfailed (Python 3.14.4). Existing
  coverage: ``tests/test_sl_measures_summary.py`` (8 tests over the
  embedded copy). All defect hypotheses below were probed by
  execution against the embedded copy first (crashes and wrong
  output quoted in each test's docstring); no live
  ``sl_measures.json``/free-leader notes exist in this clone.
- PLAN: probe bad-input classes by execution -> write these tests ->
  watch the defect tests go red on the unmodified module -> write
  the fixed tool at ``tools/sl_measures_summary.py`` temporarily,
  watch every test pass -> remove the temporary tool, leaving this
  test-only branch green via ``xfail(strict=True)`` marks (see
  READY-PATCH below) -> checker re-runs the brief CHECK + full suite.
- DONE-10/10: baseline recorded; red tests named below; each fix
  names its test; full suite green after; probed classes listed
  (including honest negatives).

READY-PATCH (for the lead; this branch changes this file only,
matching the landed disposition of the sibling audits
``tests/audit/test_meter_audit.py`` and ``tests/audit/test_notify_audit.py``
and of SL-D itself: the burst lander rejects ``tools/`` paths, so the
tool lands by patch, not by commit from a burst branch):

1. Create ``tools/sl_measures_summary.py`` from the block at
   ``tests/test_sl_measures_summary.py:76-273``, with a real module
   docstring (the text quoted at ``:77-82``), the imports the block
   uses but never imports (``argparse`` is there; add ``json``,
   ``math``, ``os`` and ``from datetime import datetime, timezone``;
   verbatim extraction NameErrors on first run - defect D14), and
   ``if __name__ == "__main__": raise SystemExit(main())`` at the end
   (the guard sits outside the block today, so the verbatim tool
   silently prints nothing - defect D14). Delete the block from the
   old test file and import from ``tools/`` there, per its own note
   at ``:37-45``.
2. Apply these fixes, each tied to its test (guard tests below pin
   the unchanged rendering):
   - numeric guard (``test_zero_total_as_string_is_missing_not_crash``,
     ``test_non_numeric_and_nonfinite_values_are_missing_not_crash``):
     ``_num(value)`` returns a finite ``float`` or None (None, bool,
     non-numeric string/list, nan/inf all -> None); ``_pct`` uses it
     (a truthy ``"0"`` total no longer divides by zero) and
     ``_as_pct`` uses it.
   - replans counts (``test_replans_float_counts_render``): route
     current/prior through ``_num``; render integral values without
     a decimal point and others with ``%g``; delta with ``%+g`` - so
     JSON ``3.0`` renders ``replans: 3 (+1 vs prior 2)`` instead of
     raising ``ValueError`` on ``%+d``.
   - gain (in ``test_non_numeric_and_nonfinite_values_are_missing_not_crash``):
     route through ``_num``; an unusable current renders MISSING.
   - free-notes loading (``test_free_notes_invalid_utf8_unreadable``,
     ``test_free_notes_accept_path_objects``,
     ``test_uppercase_json_extension_parsed_as_json``,
     ``test_bom_json_and_bom_free_notes_are_read``): decode the path
     with ``os.fsdecode`` first (``Path`` no longer dies on
     ``.endswith``), match the ``.json`` suffix case-insensitively,
     read with ``encoding="utf-8-sig"`` (BOM tolerated both loaders),
     and catch ``ValueError`` besides ``OSError`` on the text read
     (invalid UTF-8 -> UNREADABLE, not ``UnicodeDecodeError``).
   - empty present source (``test_empty_present_source_is_empty_not_ok``):
     ``_stale_flag`` returns ``EMPTY: <name>`` for a present ``{}``
     instead of None, so a source measuring nothing no longer prints
     ``OK``.
   - non-dict input (``test_non_dict_sources_render_missing_not_crash``):
     ``_stale_flag`` returns ``UNREADABLE: <name>`` for a non-dict
     source; ``render_summary`` reads sub-objects through
     ``_as_dict(value)`` (dict or ``{}``), so damaged shapes render
     MISSING lines instead of ``AttributeError``.
   - staleness arguments (``test_naive_now_is_treated_as_utc``,
     ``test_bad_max_age_days_does_not_crash``,
     ``test_lowercase_z_timestamp_staleness``): a naive ``now`` is
     assumed UTC (mirroring ``_parse_ts``); the limit goes through
     ``_num`` (``"7"`` works, None disables the flag instead of
     raising); ``_parse_ts`` also accepts a trailing lowercase ``z``.
   - one-line names (``test_newline_in_source_name_cannot_forge_lines``):
     source names and flags pass through ``_one_line`` (CR/LF ->
     space) where they are formatted, so a name cannot forge an
     extra summary line (the summary is a fixed 8 lines).
3. Remove the ``xfail(strict=True)`` marks below (each then passes;
   with the marks still on, the patched tool XPASSes and fails the
   suite until the marks go - that is the signal the patch landed).

RESULTS (this branch, tool not landed): baseline before edits
3650 passed, 6 skipped, 100 xfailed. On the unmodified embedded
module: this file 8 passed, 14 xfailed, and under ``--runxfail``
14 failed, 8 passed (the RED proof). With the fixed tool from the
READY-PATCH above temporarily created at
``tools/sl_measures_summary.py``: ``--runxfail`` 22 passed; with
the marks still on, 14 XPASS(strict) failures + 8 passed (the
patch-landed signal); the existing SL-D suite stayed 8 passed;
``python3 tools/sl_measures_summary.py`` on absent paths exited 0
printing the MISSING lines; and the full probe set re-run against
the fixed tool raised nothing and rendered no ``nan%``/``inf%``.
The temporary ``tools/`` file was then removed, restoring the
test-only branch: this file 8 passed, 14 xfailed; full suite
3658 passed, 6 skipped, 114 xfailed.

Defects proven RED on the unmodified module (probed by execution):
1. ``_pct`` crashes on a truthy zero-string total and on
   non-numeric counts; whole summary dies with it.
2. Non-numeric / non-finite / bool metric values crash
   (``_as_pct``, gain) or render ``nan%``/``inf%``.
3. Replans ``3.0``/``"3"`` crash the ``%+d`` formatting.
4. Free notes: invalid UTF-8 crashes; ``Path`` inputs crash on
   ``.endswith``; ``.JSON`` uppercase is silently parsed as text.
5. A UTF-8 BOM makes JSON UNREADABLE and hides the first
   free-notes key.
6. A present-but-empty source (``{}`` / blank notes) prints ``OK``.
7. Non-dict sources/sub-objects crash ``render_summary``.
8. A naive ``now`` or a non-numeric ``max_age_days`` crashes
   staleness; a lowercase-``z`` timestamp is never stale-checked.
9. A newline in a source name forges extra summary lines.
10. Verbatim extraction is not runnable: missing imports and no
    ``__main__`` guard inside the block.

Classes probed with NO defect found (honest negatives, pinned by
the guard tests below or left unpinned as deliberate/ambiguous):
an integer zero total already renders MISSING; corrupt, non-dict
and directory JSON already render UNREADABLE; a directory as free
notes already renders UNREADABLE; missing sources already render
MISSING-by-name and never 0; stale/fresh and no-prior rendering;
``generated_at`` values containing colons survive the free-text
split; ``main`` returns 0 on absent files (pinned). Probed and
deliberately NOT claimed: a future ``generated_at`` renders OK
(no spec for clock skew in the module), date-only timestamps parse
as midnight UTC, negative/bool exam scores convert arithmetically,
``--max-age-days`` nan/inf/negative do not crash, and ``gain_delta``
of ``-0.0001`` renders ``-0.000`` (formatting, not correctness).
"""

import importlib.util
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
TOOL = os.path.join(ROOT, "tools", "sl_measures_summary.py")
EMBEDDED = os.path.join(ROOT, "tests", "test_sl_measures_summary.py")


def _load_module():
    """Load the tool if landed, else the embedded READY-PATCH copy."""
    path = TOOL if os.path.isfile(TOOL) else EMBEDDED
    spec = importlib.util.spec_from_file_location(
        "sl_measures_summary_candidate", path
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


m = _load_module()

NOW = datetime(2026, 12, 10, 12, 0, tzinfo=timezone.utc)
MEASURES = {
    "generated_at": "2026-12-10T08:00:00+00:00",
    "kit_exam_score": {"current": 0.82, "prior": 0.75},
    "queued_goals": {"queued": 3, "total": 12, "prior_queued": 2, "prior_total": 12},
    "gain_delta": {"current": 0.2, "prior": 0.1},
    "replans": {"current": 4, "prior": 1},
}
FREE = {"first_try": 5, "landed": 20, "prior_first_try": 2, "prior_landed": 20}
xfail_patch = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH: tools/sl_measures_summary.py not yet landed with audit fixes",
)


# --------------------------------------------------------------------------- #
# Guards - established behavior, unchanged by the fixes
# --------------------------------------------------------------------------- #


def test_normal_rendering_unchanged():
    """Guard: every metric renders with its delta, recomputed from counts."""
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
    text = m.render_summary(None, None)
    assert "queued-goal %: MISSING (sl_measures.json)" in text
    assert "first-try %: MISSING (free-leaders.txt)" in text
    assert "MISSING: sl_measures.json" in text
    assert "0.0%" not in text
    assert "replans: 0" not in text


def test_stale_and_fresh_unchanged():
    """Guard: an old timestamp is STALE-flagged with its value still shown."""
    stale = dict(MEASURES, generated_at=(NOW - timedelta(days=30)).isoformat())
    text = m.render_summary(stale, FREE, now=NOW)
    assert "STALE: sl_measures.json" in text
    assert "queued-goal %: 25.0%" in text
    fresh = m.render_summary(MEASURES, FREE, now=NOW)
    assert "STALE" not in fresh


def test_no_prior_unchanged():
    """Guard: a missing prior renders '(no prior)', not a zero delta."""
    text = m.render_summary(
        dict(MEASURES, replans={"current": 4}), {"first_try": 5, "landed": 20}
    )
    assert "replans: 4 (no prior)" in text
    assert "first-try %: 25.0% (no prior)" in text


def test_int_zero_total_is_missing_unchanged():
    """Guard: an integer zero total is unknowable, hence MISSING."""
    measures = dict(MEASURES, queued_goals={"queued": 3, "total": 0})
    assert "queued-goal %: MISSING" in m.render_summary(measures, FREE)


def test_corrupt_nondict_and_directory_json_unreadable_unchanged(tmp_path):
    """Guard: corrupt / non-dict / directory JSON is UNREADABLE, not a crash."""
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
    missing = tmp_path / "absent.json"
    assert m.main(["--measures", str(missing), "--free", str(missing)]) == 0


# --------------------------------------------------------------------------- #
# Defects - RED on the unmodified module
# --------------------------------------------------------------------------- #


@xfail_patch
def test_zero_total_as_string_is_missing_not_crash():
    """Bug found: total="0" is truthy, so _pct divides by float("0") and
    raises ZeroDivisionError; a non-numeric count raises ValueError."""
    measures = dict(MEASURES, queued_goals={"queued": 3, "total": "0"})
    assert "queued-goal %: MISSING" in m.render_summary(measures, FREE)
    assert m._pct("many", 20) is None
    assert m._pct(3, [20]) is None


@xfail_patch
def test_non_numeric_and_nonfinite_values_are_missing_not_crash():
    """Bug found: exam "82%" and gain "bogus" raise ValueError out of
    float(); nan/inf render literally as nan%/inf%; True reads as 100%."""
    bad_exam = dict(MEASURES, kit_exam_score={"current": "82%"})
    assert "kit exam score: MISSING" in m.render_summary(bad_exam, FREE)
    for value in (float("nan"), float("inf"), True):
        bad = dict(MEASURES, kit_exam_score={"current": value})
        assert "kit exam score: MISSING" in m.render_summary(bad, FREE)
    bad_gain = dict(MEASURES, gain_delta={"current": "bogus"})
    assert "gain_delta: MISSING" in m.render_summary(bad_gain, FREE)
    bad_replans = dict(MEASURES, replans={"current": "many", "prior": 1})
    assert "replans: MISSING" in m.render_summary(bad_replans, FREE)


@xfail_patch
def test_replans_float_counts_render():
    """Bug found: JSON 3.0 replans raise ValueError on the %+d format."""
    measures = dict(MEASURES, replans={"current": 3.0, "prior": 2.0})
    assert "replans: 3 (+1 vs prior 2)" in m.render_summary(measures, FREE)
    measures = dict(MEASURES, replans={"current": 3.5, "prior": 2})
    assert "replans: 3.5 (+1.5 vs prior 2)" in m.render_summary(measures, FREE)


@xfail_patch
def test_free_notes_invalid_utf8_unreadable(tmp_path):
    """Bug found: invalid UTF-8 in free notes raises UnicodeDecodeError
    (only OSError is caught), unlike the JSON loader beside it."""
    notes = tmp_path / "free.txt"
    notes.write_bytes(b"first_try: 5\nlanded: \xff\xfe\n")
    data, flag = m._load_free_notes(str(notes))
    assert data is None
    assert flag == "UNREADABLE: free.txt"


@xfail_patch
def test_free_notes_accept_path_objects(tmp_path):
    """Bug found: a pathlib.Path free-notes path dies on .endswith, so
    build_summary(Path, Path) fails while _load_json accepts the Path."""
    notes = tmp_path / "free.txt"
    notes.write_text("first_try: 5\nlanded: 20\n", encoding="utf-8")
    data, flag = m._load_free_notes(notes)
    assert flag is None
    assert data["landed"] == 20
    text = m.build_summary(tmp_path / "absent.json", notes, now=NOW)
    assert "first-try %: 25.0% (no prior)" in text


@xfail_patch
def test_uppercase_json_extension_parsed_as_json(tmp_path):
    """Bug found: FREE.JSON misses the lowercase .json check and is
    parsed as key:value text, silently yielding no counts."""
    notes = tmp_path / "FREE.JSON"
    notes.write_text(json.dumps(FREE), encoding="utf-8")
    data, flag = m._load_free_notes(str(notes))
    assert flag is None
    assert data == FREE


@xfail_patch
def test_bom_json_and_bom_free_notes_are_read(tmp_path):
    """Bug found: a UTF-8 BOM makes the measures JSON UNREADABLE and
    corrupts the first free-notes key, hiding real counts."""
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


@xfail_patch
def test_empty_present_source_is_empty_not_ok(tmp_path):
    """Bug found: a present-but-empty source ({}/blank notes) prints
    Source OK while every metric under it is MISSING."""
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


@xfail_patch
def test_non_dict_sources_render_missing_not_crash():
    """Bug found: a non-dict source or sub-object raises AttributeError
    on .get instead of rendering flagged MISSING/UNREADABLE lines."""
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


@xfail_patch
def test_naive_now_is_treated_as_utc():
    """Bug found: a naive `now` raises TypeError against the aware
    parsed stamp; _parse_ts already treats naive stamps as UTC."""
    naive_now = datetime(2026, 12, 10, 12, 0)
    text = m.render_summary(MEASURES, FREE, now=naive_now)
    assert "STALE" not in text
    stale = dict(MEASURES, generated_at=(NOW - timedelta(days=30)).isoformat())
    text = m.render_summary(stale, FREE, now=naive_now)
    assert "STALE: sl_measures.json" in text


@xfail_patch
def test_bad_max_age_days_does_not_crash():
    """Bug found: max_age_days="7" or None raises TypeError when a
    timestamp parses; a numeric string should work like elsewhere."""
    stale = dict(MEASURES, generated_at=(NOW - timedelta(days=30)).isoformat())
    text = m.render_summary(stale, FREE, now=NOW, max_age_days="7")
    assert "STALE: sl_measures.json" in text
    text = m.render_summary(stale, FREE, now=NOW, max_age_days=None)
    assert "STALE:" not in text
    assert "queued-goal %: 25.0%" in text


@xfail_patch
def test_newline_in_source_name_cannot_forge_lines():
    """Bug found: a newline in a source name breaks the fixed 8-line
    page and can forge a fake metric line."""
    text = m.render_summary(
        MEASURES, FREE, measures_name="x\nFAKE: 999", free_name="y\rFAKE2"
    )
    lines = text.splitlines()
    assert len(lines) == 8
    assert not any(line.startswith("FAKE") for line in lines)


@xfail_patch
def test_lowercase_z_timestamp_staleness():
    """Bug found: a trailing lowercase z parses to None, so a stale
    source with that stamp is silently never flagged."""
    stale = dict(MEASURES, generated_at="2026-11-01T08:00:00z")
    text = m.render_summary(stale, FREE, now=NOW)
    assert "STALE: sl_measures.json" in text


@xfail_patch
def test_tool_script_runs_as_main(tmp_path):
    """Bug found: the READY-PATCH block lacks json/os/datetime imports
    and its __main__ guard, so the extracted script NameErrors or
    silently prints nothing instead of the summary."""
    assert os.path.isfile(TOOL), "tool missing: %s" % TOOL
    missing = str(tmp_path / "absent.json")
    run = subprocess.run(
        [sys.executable, TOOL, "--measures", missing, "--free", missing],
        capture_output=True, text=True, timeout=60,
    )
    assert run.returncode == 0, run.stderr
    assert "Leader numbers summary" in run.stdout
    assert "MISSING" in run.stdout
