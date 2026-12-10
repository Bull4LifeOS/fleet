"""SL-GOAL audit tests for ``tools/study_freshness_check.py`` (row t_2612101501511005de, git48).

STUDY (written before the first code edit, per FIRST-GO):
- ASKS: audit ``tools/study_freshness_check.py`` end to end -- read it
  fully, hunt edge cases and bad input, prove each defect with a test
  that is RED on the unmodified tool, then fix the tool minimally so
  new tests and the whole suite pass. Files: this new audit file +
  fixes in ``tools/study_freshness_check.py`` only where red tests
  prove defects (plus the two mechanical consequences of landing the
  tool: the brief CHECK's ``tools/test_study_freshness_check.py`` copy
  and removing the ``xfail(strict=True)`` marks in
  ``tests/test_study_freshness_check.py``, per that file's own
  READY-PATCH step 2).
- BEST: the tool's own contract as landed in the spec test at
  ``tests/test_study_freshness_check.py:44-56`` -- dated source = valid
  YYYY-MM-DD on a non-heading line; Date:/Study date:/Updated: lines
  give the reference and are not sources; reference = stated, else
  ``--today``, else today; category = keyword closest to the date,
  else enclosing heading (level-aware), else tool; a Sources heading
  restricts counting to under it; tool/model/api >60d or method >2y
  is STALE; exit 1 if any STALE else 0, usage/missing/empty input 2.
  Damaged input (invalid date, unreadable encoding) degrades to a
  clean rc=2 naming the file, never a traceback -- the same house
  rule as the invalid ``--today`` rc=2 already pinned there.
- DATA: the brief says "landed round-1 tool, audit on main", but on
  main (HEAD ``19a1a18``) there is no ``tools/`` directory and no tool
  file -- only the spec test (commit ``77a391d``, git44 round 3). The
  original tool at commit ``d2b3be7`` is not in this clone and its
  remote branch is gone (``git fetch``: "couldn't find remote ref"),
  so the unmodified baseline here is a faithful reconstruction from
  the spec at ``tests/test_study_freshness_check.py:44-56``: it passes
  all 15 spec tests (``--runxfail``) and ``--selftest`` 13 of 13,
  matching git44's recorded result for the original. Defects below
  are proven RED against that reconstruction by execution; where the
  spec is silent the behavior is listed as not claimed, not fixed.
  Baseline before edits: ``python3 -m pytest -q`` -> 3750 passed,
  6 skipped, 139 xfailed (Python 3.14). Hand values (recomputed in
  the anchor test): 2023-03-01 is exactly 2 calendar years before
  2025-03-01 but 731 days; 2022-02-28 is exactly 2 calendar years
  before 2024-02-29 (Feb-29 clamped to Feb-28) but 731 days;
  2025-12-15 is 168 days before 2026-06-01.
- PLAN: probe bad-input classes by execution against the
  reconstruction -> write these tests -> watch defect tests go RED
  -> minimal fixes in ``tools/study_freshness_check.py``, each tied
  to its named red test -> brief CHECK (this file +
  ``tools/test_study_freshness_check.py``) + full suite green ->
  checker sub-agent re-runs both.
- DONE-10/10: baseline recorded; red names + failures recorded in
  RESULTS below; each fix names its test; full suite green after;
  probed classes listed including honest negatives.

Defects proven RED on the unmodified (reconstructed) tool:
1. Invalid calendar dates in sources (``2026-02-30``, ``2026-02-29``)
   crash with an uncaught ValueError traceback (rc=1) instead of a
   clean rc=2 -- ``test_invalid_calendar_source_date_is_error_not_traceback``,
   ``test_invalid_leap_day_source_date_is_error``.
2. Method 2-year limit counted as 730 days: a source exactly 2
   calendar years old across a leap span (731 days) is wrongly STALE
   -- ``test_method_exactly_two_calendar_years_across_leap_span_fresh``,
   ``test_method_two_years_from_feb29_reference`` (the companion
   ``test_method_leap_day_before_threshold_is_stale`` pins the
   threshold direction and passes before and after: 823d > 730d).
3. The date regex has no digit boundaries: ``12026-01-01`` captures
   ``2026-01-01`` (and ``2026-01-011`` would too) --
   ``test_five_digit_year_token_is_not_a_dated_source``.
4. An invalid stated reference date (``Date: 2026-02-30``) silently
   falls back to ``--today``/today instead of erroring --
   ``test_invalid_stated_reference_date_is_error``.
5. Reference-date lines in ordinary markdown shapes (bold
   ``**Study date:**``, bullet+lowercase ``- date:``) are missed:
   counted as sources and the reference falls back to the wall
   clock -- ``test_bold_study_date_line_is_reference``,
   ``test_bullet_lowercase_date_line_is_reference``.
6. Keyword categories match substrings: "methodology" classifies as
   method (source passes fresh) and "rapid" as api (wrong STALE
   label) -- ``test_methodology_is_not_the_method_keyword``,
   ``test_rapid_is_not_the_api_keyword``.
7. Any heading containing the substring "source" (e.g.
   ``## Resourceful notes``) is treated as the Sources section and
   hides later dated lines -- ``test_resourceful_heading_is_not_a_sources_section``.
8. Non-UTF-8 bytes crash with a traceback, and a UTF-8 BOM hides a
   first-line ``Date:`` reference -- ``test_invalid_utf8_is_error_not_traceback``,
   ``test_bom_date_line_is_reference``.

Honest negatives (probed, correct as-is or deliberately not claimed):
per-date categories on mixed lines, shallower-heading category reset,
prose before a Sources heading, stated-date precedence over
``--today``, cross-file state isolation, no-paths rc=2, non-empty
directory expansion, missing-file rc=2 dominance (all pinned by
guards below). Not claimed (no spec): future-dated sources pass
fresh (2026 is not after the 2026-12-10 wall clock only by luck --
age is simply negative, unpinned), an empty file passes as
``dated=0`` like any no-date file, non-ISO shapes (``2026-1-1``,
``2026/01/01``) are not counted, dates in code fences are counted,
duplicate stale lines print per occurrence, and error text goes to
stderr (only rc and absence of traceback are pinned).

RESULTS (this branch): baseline before edits 3750 passed, 6 skipped,
139 xfailed. The reconstruction passed all 15 spec tests
(``--runxfail``) and selftest 13 of 13, matching git44's recorded
result for the original tool. RED on the unmodified reconstruction:
this file 13 failed, 10 passed (every defect test above except the
leap-day pin). GREEN after the fixes: this file 23 passed; spec
suite 15 passed in both ``tests/`` and ``tools/`` copies (xfail
marks removed per git44's READY-PATCH step 2 now that the tool
lands); ``--selftest`` 13 of 13; script mode 23 of 23 and 15 of 15.
Red/green re-verified by swapping the saved baseline back in
(13 failed, 10 passed) and restoring the fixed tool (23 passed).

Fixes (each tied to its red test): digit boundaries on the date
regex (``..._five_digit_year...``); tolerant reference-line regex
(optional bullet/heading/bold markers, case-insensitive label) plus
``FreshnessError`` -> clean rc=2 for an invalid stated reference
date (``..._bold...``, ``..._bullet_lowercase...``,
``..._invalid_stated...``); invalid source dates raise the same
clean rc=2 naming the token (``..._invalid_calendar...``,
``..._invalid_leap_day...``); calendar 2-year method threshold via
``two_years_before`` with Feb-29 clamped to Feb-28
(``..._exactly_two_calendar_years...``, ``..._feb29_reference``,
``..._leap_day_before_threshold...``); word-boundary keywords for
line and heading categories (``..._methodology...``, ``..._rapid...``);
Sources heading matched as a word (``..._resourceful...``);
``utf-8-sig`` reads with decode failure as clean rc=2
(``..._invalid_utf8...``, ``..._bom...``).
"""

import datetime
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
TOOL = os.path.join(ROOT, 'tools', 'study_freshness_check.py')


def run_tool(*args):
    """Run the tool CLI; guard so a missing tool cannot pass vacuously."""
    assert os.path.isfile(TOOL), 'tool missing: %s' % TOOL
    return subprocess.run([sys.executable, TOOL, *args], capture_output=True, text=True, timeout=60)


def write(tmp, name, text):
    """Write a UTF-8 fixture file and return its path."""
    p = os.path.join(tmp, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)
    return p


def write_bytes(tmp, name, data):
    """Write a binary fixture file and return its path."""
    p = os.path.join(tmp, name)
    with open(p, 'wb') as f:
        f.write(data)
    return p


# --------------------------------------------------------------------------- #
# Guards -- established spec behavior, correct before and after the fixes
# --------------------------------------------------------------------------- #


def test_hand_calendar_thresholds_anchor():
    """Anchor (passes without the tool): the calendar hand values the
    defect tests assert, recomputed with plain datetime arithmetic."""
    # Exactly 2 calendar years across a leap span is 731 days, not 730.
    assert (datetime.date(2025, 3, 1) - datetime.date(2023, 3, 1)).days == 731
    assert (datetime.date(2024, 2, 29) - datetime.date(2022, 2, 28)).days == 731
    assert (datetime.date(2026, 6, 1) - datetime.date(2025, 12, 15)).days == 168
    # Calendar threshold for 2024-02-29 minus 2 years clamps to 2022-02-28.
    try:
        threshold = datetime.date(2024, 2, 29).replace(year=2022)
    except ValueError:
        threshold = datetime.date(2022, 2, 28)
    assert threshold == datetime.date(2022, 2, 28)


def test_mixed_line_categories_are_per_date():
    """One line, two dates: the method date is fresh, the tool date stale."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'mixed.md', '- method: M, 2025-01-01; tool: T, 2025-01-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'dated=2' in r.stdout
        assert 'STALE tool 2025-01-01' in r.stdout
        assert 'STALE method 2025-01-01' not in r.stdout


def test_shallower_heading_resets_category():
    """A shallower heading without a keyword resets to the tool default."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'reset.md', '## Methods\n\n- M, 2025-01-01\n\n# Appendix\n\n- X, 2025-01-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE tool 2025-01-01' in r.stdout
        assert 'STALE method 2025-01-01' not in r.stdout


def test_prose_before_sources_heading_not_counted():
    """With a Sources section, dated prose before it is not a source."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 's.md', '- tool: Old, 2020-01-01\n\n## Sources\n\n- tool: Foo, 2026-05-20\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=1' in r.stdout and 'oldest=2026-05-20' in r.stdout


def test_stated_date_wins_over_today_arg():
    """Spec precedence: stated date, else --today, else today."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 's.md', 'Study date: 2026-01-01.\n\n- tool: Foo, 2025-12-15\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'reference=2026-01-01' in r.stdout


def test_cross_file_state_does_not_leak():
    """File B must not inherit file A's stated date or heading category."""
    with tempfile.TemporaryDirectory() as td:
        a = write(td, 'a.md', 'Study date: 2026-01-01.\n\n## Methods\n\n- M, 2025-01-01\n')
        b = write(td, 'b.md', '- tool: Foo, 2025-12-15\n')
        r = run_tool(a, b, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE tool 2025-12-15 age=168d' in r.stdout
        assert 'STALE method 2025-12-15' not in r.stdout


def test_no_paths_is_usage_error():
    """No input paths at all is rc=2, not a silent pass."""
    r = run_tool('--today', '2026-06-01')
    assert r.returncode == 2, r.stdout + r.stderr


def test_nonempty_directory_expands_md_files():
    """A directory argument expands to its .md files."""
    with tempfile.TemporaryDirectory() as td:
        write(td, 'stale.md', '- tool: Foo, 2026-01-01\n')
        r = run_tool(td, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE tool 2026-01-01' in r.stdout


def test_missing_file_rc2_dominates_run():
    """A missing file makes the run rc=2 even beside a stale file."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'stale.md', '- tool: Foo, 2026-01-01\n')
        r = run_tool(p, os.path.join(td, 'missing.md'), '--today', '2026-06-01')
        assert r.returncode == 2, r.stdout + r.stderr


# --------------------------------------------------------------------------- #
# Defects -- RED on the unmodified tool, GREEN after its named fix
# --------------------------------------------------------------------------- #


def test_invalid_calendar_source_date_is_error_not_traceback():
    """Defect 1: 2026-02-30 is not a date; clean rc=2 naming it, no traceback."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'bad.md', '- tool: Foo, 2026-02-30\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 2, r.stdout + r.stderr
        assert 'Traceback' not in r.stdout + r.stderr
        assert '2026-02-30' in r.stdout + r.stderr


def test_invalid_leap_day_source_date_is_error():
    """Defect 1: 2026 is not a leap year, so 2026-02-29 is invalid (rc=2)."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'bad.md', '- tool: Foo, 2026-02-29\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 2, r.stdout + r.stderr
        assert 'Traceback' not in r.stdout + r.stderr


def test_method_exactly_two_calendar_years_across_leap_span_fresh():
    """Defect 2: exactly 2 calendar years old (731d over a leap span) is fresh."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'm.md', '## Methods\n\n- M, 2023-03-01\n')
        r = run_tool(p, '--today', '2025-03-01')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'STALE' not in r.stdout


def test_method_two_years_from_feb29_reference():
    """Defect 2: from a Feb-29 reference the threshold clamps to Feb-28."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'ok.md', '## Methods\n\n- M, 2022-02-28\n')
        r = run_tool(p, '--today', '2024-02-29')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'STALE' not in r.stdout
        q = write(td, 'bad.md', '## Methods\n\n- M, 2022-02-27\n')
        r = run_tool(q, '--today', '2024-02-29')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE method 2022-02-27' in r.stdout


def test_method_leap_day_before_threshold_is_stale():
    """Defect 2: 2024-02-29 is before the 2024-06-01 threshold, so STALE."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'm.md', '## Methods\n\n- M, 2024-02-29\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE method 2024-02-29' in r.stdout


def test_five_digit_year_token_is_not_a_dated_source():
    """Defect 3: 12026-01-01 and 2026-01-011 are not YYYY-MM-DD dates."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'a.md', '- tool: Foo, 12026-01-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=0' in r.stdout
        q = write(td, 'b.md', '- tool: Foo, 2026-01-011\n')
        r = run_tool(q, '--today', '2026-06-01')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=0' in r.stdout


def test_invalid_stated_reference_date_is_error():
    """Defect 4: Date: 2026-02-30 must error (rc=2), not fall back silently."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'a.md', 'Date: 2026-02-30\n\n- tool: Foo, 2026-04-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 2, r.stdout + r.stderr
        assert 'Traceback' not in r.stdout + r.stderr
        assert '2026-02-30' in r.stdout + r.stderr


def test_bold_study_date_line_is_reference():
    """Defect 5: **Study date:** is the reference line, not a source."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'a.md', '**Study date:** 2026-01-01.\n\n- tool: Foo, 2025-12-15\n')
        r = run_tool(p)
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=1' in r.stdout and 'reference=2026-01-01' in r.stdout


def test_bullet_lowercase_date_line_is_reference():
    """Defect 5: '- date:' (bullet, lowercase) is the reference line."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'a.md', '- date: 2026-01-01\n\n- tool: Foo, 2025-12-15\n')
        r = run_tool(p)
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'dated=1' in r.stdout and 'reference=2026-01-01' in r.stdout


def test_methodology_is_not_the_method_keyword():
    """Defect 6: 'methodology' must not classify its date as a method."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'a.md', '- tool: Foo (methodology study), 2025-01-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE tool 2025-01-01' in r.stdout


def test_rapid_is_not_the_api_keyword():
    """Defect 6: 'rapid' contains 'api' but is not the api keyword."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'a.md', '- Rapid vendor changelog, 2025-01-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE tool 2025-01-01' in r.stdout
        assert 'STALE api' not in r.stdout


def test_resourceful_heading_is_not_a_sources_section():
    """Defect 7: 'Resourceful' contains 'source' but is no Sources section."""
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'a.md',
                  '## Resourceful notes\n\n- tool: Foo, 2026-05-20\n\n'
                  '## Findings\n\n- tool: Bar, 2020-01-01\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'dated=2' in r.stdout
        assert 'STALE tool 2020-01-01' in r.stdout


def test_invalid_utf8_is_error_not_traceback():
    """Defect 8: non-UTF-8 bytes are a clean rc=2 naming the file."""
    with tempfile.TemporaryDirectory() as td:
        p = write_bytes(td, 'bad.md', b'- tool: Foo, 2026-01-01\n\xff\n')
        r = run_tool(p, '--today', '2026-06-01')
        assert r.returncode == 2, r.stdout + r.stderr
        assert 'Traceback' not in r.stdout + r.stderr
        assert 'bad.md' in r.stdout + r.stderr


def test_bom_date_line_is_reference():
    """Defect 8: a UTF-8 BOM must not hide a first-line Date: reference."""
    with tempfile.TemporaryDirectory() as td:
        p = write_bytes(td, 'a.md', b'\xef\xbb\xbfDate: 2026-06-01\n- tool: Foo, 2026-04-01\n')
        r = run_tool(p)
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'dated=1' in r.stdout and 'reference=2026-06-01' in r.stdout
        assert 'STALE tool 2026-04-01 age=61d' in r.stdout


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith('test_')]
    for name, fn in tests:
        fn()
        print('ok', name)
    print('%d of %d passed' % (len(tests), len(tests)))
