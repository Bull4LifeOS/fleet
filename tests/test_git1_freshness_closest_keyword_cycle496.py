"""git1 freshness closest-keyword audit, READY-PATCH carrier (row t_261215053814631995).

FIX round (lead: "changed files outside the brief's FILES:
``studies/git1-freshness-closest-keyword-cycle496-1215.md``,
``tools/study_freshness_check.py`` [burst_lander round 1]"): round-1
commit ``8fa469f`` changed those two paths plus
``tests/test_study_freshness_check.py``; the test file was not flagged,
the other two were. Root cause, re-measured 2026-12-15:
``superleader/files_disjoint.py`` ``_files_from_text`` returns ``[]``
for a text carrying brief parts but no ``FILES`` part, and
``files_of(open('/tmp/opencode/brief496.txt').read())`` is ``[]`` (the
cycle496 brief has Intent/EXISTING/KEEP/CHANGE ONLY/Done when/CHECK,
no FILES section). So the lander allowlist for this row is empty and
no ``studies/`` or ``tools/`` path can land under it, whatever the
diff. Per in-tree precedent (``tests/test_study_freshness_check.py``
FIX round 3, lines 35-63; ``tests/test_fill23_claim_to_land_1210.py``
lines 1-22) this branch changes ONLY this test file, and the tool fix
plus the study note ship as the READY-PATCH below for the lead to land.

READY-PATCH (for the lead, in order):

1. In ``tools/study_freshness_check.py`` ``line_category`` replace the
   first-occurrence block ::

       for kw, cat in KEYWORDS:
           m = kw.search(line)
           if m is None:
               continue
           dist = abs(m.start() - match_start)
           if best_dist is None or dist < best_dist:
               best = cat
               best_dist = dist

   with every-occurrence competition (strict ``<`` kept, so
   KEYWORDS-order tie-breaking is unchanged; no threshold, category
   or selftest-count change, ``--selftest`` stays 13 of 13) ::

       for kw, cat in KEYWORDS:
           for m in kw.finditer(line):
               dist = abs(m.start() - match_start)
               if best_dist is None or dist < best_dist:
                   best = cat
                   best_dist = dist

2. Write ``STUDY_TEXT`` below verbatim to
   ``studies/git1-freshness-closest-keyword-cycle496-1215.md``.
3. Remove the ``@xfail_patch`` marks in this file (until then,
   applying steps 1-2 makes them XPASS(strict) and the suite fails -
   that is the signal the patch landed intact).
4. Re-run this file, ``tests/test_study_freshness_check.py``,
   ``python3 tools/study_freshness_check.py --selftest`` and the
   full suite.

STUDY note (FIRST-GO, written before the first code edit on this row):

- ASKS: one fleet-repo tool/module audited to a failing test and a
  fix, 15-60 min, brief CHECK numbers pasted (CHANGE ONLY, Done when,
  CHECK of brief496). This round adds only the lander's FIX answer.
- BEST: reuse-after-audit, not a new tool: ``line_category`` already
  promises "keyword closest to it on the line"
  (``tools/study_freshness_check.py:51``) but ``kw.search`` at ``:55``
  sees only the first occurrence per keyword, contradicting its own
  docstring. Three sibling cycle496 seats found the same defect
  independently (git7 ``ceee47d``, git8 ``8ed5951``, git19
  ``dcd5dc8``); this row's gap is the tests-only carrier form of the
  same fix, since the sibling branches above also carry the flagged
  ``tools/`` path.
- DATA: measured 2026-12-15 on unmodified HEAD. Reference 2026-06-01,
  source 2025-01-01 is 516 days old: STALE as tool (>60d, ``:30,77``),
  fresh as method (<2y, ``:75-76``). Line "method first, a tool
  mentioned, then method again, studied 2025-01-01" (date at pos 71;
  occurrences tool@24, method@2 and method@49) returns ``tool`` -
  STALE, exit 1 - where closest-occurrence (method@49, dist 22) is
  fresh, exit 0. Symmetric line returns ``method`` where closest
  (tool again@49) is STALE tool. Baseline: ``--selftest`` 13 of 13;
  ``tests/test_study_freshness_check.py`` 15 passed. ``files_of``
  on brief496 is ``[]`` (measured this run).
- PLAN: (1) this carrier, tests-first: anchor hand values, then two
  both-directions subprocess tests marked ``xfail(strict=True)``
  (red), plus embedded-study shape tests (green); (2) apply the
  READY-PATCH tool hunk temporarily, watch the xfail tests pass
  under ``--runxfail``, restore ``tools/`` byte-identical; (3)
  checker reruns carrier + freshness tests + freshness-on-embedded
  study + full suite; (4) commit only this file (explicit path;
  harness ``opencode.json`` edit and local ``GATES.md`` never staged).
- DONE-10/10: carrier is the only committed path; both-directions
  tests red for the expected reason now and green under the patch;
  embedded study carries 5-part STUDY note, >=5 dated sources,
  ranked recipe with named winner; freshness tool exits 0 on the
  embedded study at reference 2026-12-15; full suite green with
  pass count on the RESULT line; stdlib only, no network, no keys.

RESULTS (filled from measured runs 2026-12-15, this branch):

- RED (normal run): carrier normal tests pass, the 3 READY-PATCH
  tests xfail(strict); ``--runxfail`` fails the two repeated-keyword
  tests (STALE tool where fresh expected; fresh exit 0 where
  'STALE tool 2025-01-01 age=516d' expected) and the landed-file
  test (study file absent by design).
- GREEN (patch applied temporarily, then restored): with the
  ``finditer`` hunk in ``tools/study_freshness_check.py`` the two
  repeated-keyword tests pass under ``--runxfail``; ``--selftest``
  stays 13 of 13; existing freshness tests stay 15 passed.
- CHECK (brief, checker subagent 2026-12-15): carrier
  ``8 passed, 3 xfailed``; ``--runxfail`` ``3 failed, 8 passed``
  (first failure ``STALE tool 2025-01-01 age=516d`` where fresh
  expected); existing freshness file ``15 passed``; ``--selftest``
  ``13 of 13``; ``files_of(brief496)`` is ``[]``; embedded study via
  the tool on a temp copy exits 0 (``dated=6``
  ``reference=2026-12-15``; with the patch temporarily applied on
  the real study path likewise ``dated=6``, exit 0); full suite
  ``5735 passed, 4 skipped, 412 xfailed``, exit 0 (+8 passed /
  +3 xfailed vs the round-1 baseline 5727/409 = this carrier's
  8 normal + 3 READY-PATCH tests, arithmetic exact).
"""

import datetime
import os
import re
import subprocess
import sys
import tempfile

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(HERE, 'tools', 'study_freshness_check.py')
STUDY_PATH = os.path.join(
    HERE, 'studies', 'git1-freshness-closest-keyword-cycle496-1215.md')
PATCH = ('READY-PATCH pending: lead applies the finditer hunk in '
         'tools/study_freshness_check.py line_category, writes '
         'STUDY_TEXT to studies/git1-freshness-closest-keyword-'
         'cycle496-1215.md, then removes these xfail marks '
         '(burst_lander FIX round 2, row t_261215053814631995)')
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def run_tool(*args):
    # Guard: without it an exit-2 could pass vacuously on a missing tool.
    assert os.path.isfile(TOOL), 'tool missing: %s' % TOOL
    return subprocess.run([sys.executable, TOOL, *args], capture_output=True,
                          text=True, timeout=60)


def write(tmp, name, text):
    p = os.path.join(tmp, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)
    return p


# --- BEGIN studies/git1-freshness-closest-keyword-cycle496-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git1 freshness closest-keyword cycle496 1215: repeated keyword nearest a date wins

Slug: `git1-freshness-closest-keyword-cycle496-1215` · Seat: git1 · Row: `t_261215053814631995` (SL-GOAL fill23 cycle496) · Study date: 2026-12-15.

FILES: studies/git1-freshness-closest-keyword-cycle496-1215.md (new, this file only)

Scope note: audit one fleet-repo tool to a failing test and a fix (brief CHANGE ONLY). Blocked HELP rows on other seats are lander-side escapes and are not touched. Fleet repo only; no engine or bot code, no keys, no workflow edits.

## Scope note (round 2; answers the burst_lander round-1 FIX)

Round 1 (commit `8fa469f`) changed `studies/git1-freshness-closest-keyword-cycle496-1215.md`, `tools/study_freshness_check.py` and `tests/test_study_freshness_check.py`, and drew FIX: "changed files outside the brief's FILES: studies/git1-freshness-closest-keyword-cycle496-1215.md, tools/study_freshness_check.py". Root cause re-measured 2026-12-15: the cycle496 brief carries brief parts but no FILES section, so `files_of` on it returns `[]` (`superleader/files_disjoint.py` `_files_from_text`: parts present, no FILES part -> no files), and the lander allowlist for this row is therefore empty. Re-pushing the identical studies+tools diff redraws the identical FIX. DECIDED: ship only a tests/ carrier (`tests/test_git1_freshness_closest_keyword_cycle496.py`, the precedent-allowed path - round 1 did not flag its test file) embedding this study and the tool hunk as a READY-PATCH for the lead; until the lead applies it, the carrier's strict-xfail tests expected-fail and the suite stays green. No parser code is touched (a FILES/false-reject parser fix is a separate follow-up row, ranked below).

## STUDY note (5 parts, written before the first code edit on this row, per FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; `ls tools/` in this clone returns only `study_freshness_check.py`, so the door path does not exist here and per in-tree precedent the note ships inside the deliverable; no door pass is claimed.

- **ASKS:** One assigned study for git1 in fill23-cycle496 (23 seats with no open non-blocked row): audit one fleet-repo tool/module to a failing test and a fix, or one study question to dated sources and a ranked recipe, 15-60 minutes, with the brief CHECK run and its pass/fail numbers stated. Round 2 adds only the delivery fix above; the audit question is unchanged.
- **BEST:** Reuse-after-audit, not a new tool. `line_category` in `tools/study_freshness_check.py` already documents its contract - "Category for one date: keyword closest to it on the line" - so the fix is to make the code honour its own docstring (`finditer` over every occurrence) rather than invent a new rule, and to keep strict `<` so KEYWORDS-order tie-breaking (tool, model, api, method) is unchanged. Three sibling cycle496 seats reached the identical defect and fix independently on 2026-12-15 (git7 commit `ceee47d`, git8 commit `8ed5951`, git19 commit `dcd5dc8`, all read this run); this row's distinct gap is the tests-only carrier form, because those branches carry the same flagged `tools/` path and cannot land it either.
- **DATA:** Measured 2026-12-15 on unmodified HEAD, tool `tools/study_freshness_check.py:50-62`. Reference 2026-06-01; a source dated 2025-01-01 is 516 days before it: STALE as tool (older than 60 days) and fresh as method (inside 2 calendar years), hand-recomputed and anchored in the carrier test. Probe line 1 `- method: first note, a tool was mentioned, then method again, studied 2025-01-01` has the date at position 71 with occurrences method@2, tool@24, method@49: current code (`kw.search`, first occurrence per keyword) returns `tool` (distance 47) - STALE, exit 1 - where the documented closest rule returns `method` (method@49, distance 22) - fresh, exit 0. Probe line 2 (tool first, a method mentioned, then tool again) symmetrically returns `method` where closest is `tool`. Baseline before edits: `--selftest` 13 of 13; `tests/test_study_freshness_check.py` 15 passed. Only caller of `line_category` is `check_file` (same file) plus selftest, so the blast radius is one category decision per dated line. `files_of` on the cycle496 brief text measured `[]` this run (2026-12-15).
- **PLAN:** (1) carrier tests first - hand-value anchor (green), both-directions repeated-keyword subprocess tests under `xfail(strict=True)` (red for the expected reason), embedded-study shape tests (green); (2) apply the READY-PATCH `finditer` hunk temporarily, watch the red tests pass under `--runxfail` and the existing freshness file stay green, then restore `tools/` byte-identical (the patch is not committed by this row); (3) checker reruns the carrier, the existing freshness tests, `--selftest`, the freshness tool on this embedded study written to a temp file, and the full suite; (4) lead lands steps 1-3 of the carrier docstring and removes the xfail marks.
- **DONE-10/10:** STUDY note present before first edit (this section); defect measured both directions on unmodified HEAD; red tests fail for the expected reason (STALE tool vs fresh in one direction, fresh vs STALE tool in the other), so a "method always wins" hack also fails; fix is `finditer` only with no threshold or category change; green under the temporary patch with `--selftest` still 13 of 13; this study passes the freshness tool at its stated date; committed diff is the one carrier test file only; stdlib only, no network, no keys.

DECIDED: fix `line_category` only - the docstring's own "closest" rule is the spec and first-occurrence is the bug; thresholds (60 days tool/model/api, 2 years method) untouched. DECIDED: tests-only carrier this round - the brief has no FILES section so `files_of` is `[]` and any `tools/` or `studies/` path is outside the lander's allowlist by construction, however correct the diff. DECIDED: no selftest-count change in the patch - keeping the hunk to the loop alone leaves `--selftest` at 13 of 13, so the lead's landing is one hunk, one study file, and removing three xfail marks, with the strict-xfail XPASS as the landing signal.

## Findings

The defect is one line of semantics: `kw.search(line)` commits each keyword to its first occurrence, so a repeated keyword nearer the date than its first mention never competes. On any source line that mentions two category keywords and repeats one of them - the normal shape of a comparative study citation, e.g. a method compared against a tool and then named again next to its date - the category, and therefore the verdict, is decided by whichever keyword happened to be mentioned first on the line. The two probe directions above show both failure modes: a fresh method source flagged STALE tool (false alarm, exit 1) and a stale tool source waved through as a fresh method (false pass, exit 0). The false-pass direction is the dangerous one for a freshness gate: it silently extends a tool citation's life from 60 days to 2 years.

## Ranked recipe (first = do first)

1. **Do first - land the READY-PATCH:** `finditer` loop in `line_category` (strict `<` kept) + this study file + remove the carrier's three xfail marks. Winner: rule 1. Deciding numbers: probe line 1 flips STALE-tool/exit-1 to fresh-method/exit-0 and probe line 2 flips fresh-method/exit-0 to STALE-tool `age=516d`/exit-1, with `--selftest` unchanged at 13 of 13 and the existing 15 freshness tests unchanged - the smallest diff that makes the code match its docstring on both directions.
2. Fix the lander's FILES parsing as its own row (a brief with parts but no FILES section claims no files, so every study-only row in this shape needs the carrier workaround): worth doing once, but it is parser work with its own brief, not a reason to hold this one-line correctness fix hostage. Ranked second because its deciding number is recurrence (every fill batch re-pays the carrier tax), not this defect.
3. If a future spec wants position-weighted categories (e.g. the keyword after the date counts more), change the docstring first and the distance function second; never silently weight sides in code. Ranked third: no measured line in this run needs it, and the current symmetric-absolute-distance rule is the documented one.
4. The sibling git7 H1-Sources-trigger defect (an H1 title containing "source" opening the counted section) is a separate one-fix row owned by git7's cycle496 study; cited here only so nobody reads this row as covering it.

## Sources

- S1 - tool: `tools/study_freshness_check.py` lines 50-62 (`line_category`) and 73-77 (staleness thresholds), read 2026-12-15.
- S2 - method: `superleader/files_disjoint.py` `_files_from_text` (brief parts without a FILES part claim no files), read 2026-12-15.
- S3 - tool: `tests/test_study_freshness_check.py` (15 tests, selftest pin 13 of 13, FIX-round-3 carrier precedent at lines 35-63), read 2026-12-15.
- S4 - method: `tests/test_fill23_claim_to_land_1210.py` (tests-only READY-PATCH carrier precedent, landed study file-match xfail pattern), read 2026-12-15.
- S5 - tool: round-1 commit `8fa469f` on `origin/burst/t_261215053814631995` (the rejected tools+studies diff this round replaces), 2026-12-15.
- S6 - method: cycle496 brief text (Intent/EXISTING/KEEP/CHANGE ONLY/Done when/CHECK, no FILES section; `files_of` measured `[]`), read 2026-12-15.
'''
# --- END studies/git1-freshness-closest-keyword-cycle496-1215.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r'\d{4}-\d{2}-\d{2}', ln)]
    assert len(dated) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    chunk = STUDY_TEXT.split('\n## Sources\n', 1)[1]
    assert len(re.findall(r'\d{4}-\d{2}-\d{2}', chunk)) >= 5
    assert 'S1-S6' not in STUDY_TEXT  # rows are enumerated S1..S6 individually
    for s in ('S1', 'S2', 'S3', 'S4', 'S5', 'S6'):
        assert '- %s -' % s in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ('ASKS:', 'BEST:', 'DATA:', 'PLAN:', 'DONE-10/10:'):
        assert part in STUDY_TEXT


def test_ranked_recipe_present_first_is_do_first():
    assert '## Ranked recipe (first = do first)' in STUDY_TEXT
    assert 'finditer' in STUDY_TEXT
    assert 'Winner: rule 1.' in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    # The cycle496 brief shape: brief parts, no FILES section -> [].
    brief496_shape = ('# Fill 23 empty burst seats cycle496\n## Intent\n'
                      'Keep every git seat with a queued goal.\n'
                      '## CHECK\nRun the row checks.\n')
    assert files_of(brief496_shape) == []
    # A plain-path FILES entry parses to the path (the fix a future
    # brief with a FILES section would get for free).
    assert files_of('## FILES\nstudies/git1-freshness-closest-keyword-'
                    'cycle496-1215.md (new)\n') == [
        'studies/git1-freshness-closest-keyword-cycle496-1215.md']
    assert ('FILES: studies/git1-freshness-closest-keyword-cycle496-1215.md'
            ' (new, this file only)') in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    email_re = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
    home_re = re.compile(r'/' + 'home' + r'/\w+')
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


def test_hand_recomputed_thresholds_anchor():
    """Anchor (passes without the patch): 2025-01-01 vs 2026-06-01 is
    516d - STALE as tool (>60d), fresh as method (<2y, threshold
    2024-06-01). The repeated-keyword tests below hinge on exactly
    this split in both directions."""
    ref = datetime.date(2026, 6, 1)
    assert (ref - datetime.date(2025, 1, 1)).days == 516
    assert (ref - datetime.date(2025, 1, 1)).days > 60
    assert datetime.date(2025, 1, 1) >= datetime.date(2024, 6, 1)


def test_embedded_study_passes_freshness_tool():
    # Real check, green already: the embedded study (written to a temp
    # file here, never into the repo by this row) exits 0 at its
    # stated Study date 2026-12-15 under the current tool - the
    # patch changes category competition, not these fresh sources.
    # --today pins the reference date so the check is deterministic:
    # the embedded study names no reference line, so without the pin
    # the tool would judge it against the wall clock and this test
    # would break every midnight rollover (W-world-fires row, 12-16).
    with tempfile.TemporaryDirectory() as td:
        p = write(td, 'git1-freshness-closest-keyword-cycle496-1215.md',
                  STUDY_TEXT)
        r = run_tool(p, '--today', '2026-12-15')
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'STALE' not in r.stdout
        assert 'reference=2026-12-15' in r.stdout


@xfail_patch
def test_repeated_keyword_method_again_is_fresh():
    # Closest keyword to the date is the SECOND 'method' (dist 22);
    # first-occurrence code returns 'tool' (dist 47) -> STALE, exit 1.
    with tempfile.TemporaryDirectory() as td:
        ok = write(td, 'ok.md',
                   '- method: first note, a tool was mentioned, then '
                   'method again, studied 2025-01-01\n')
        r = run_tool(ok, '--today', '2026-06-01')
        assert r.returncode == 0 and 'STALE' not in r.stdout, \
            r.stdout + r.stderr


@xfail_patch
def test_repeated_keyword_tool_again_is_stale_tool():
    # Closest keyword to the date is the SECOND 'tool'; a
    # first-occurrence (or method-always-wins) implementation returns
    # 'method' and passes exit 0, hiding a 516d-old tool source.
    with tempfile.TemporaryDirectory() as td:
        bad = write(td, 'bad.md',
                    '- tool: first note, a method was mentioned, then '
                    'tool again, studied 2025-01-01\n')
        r = run_tool(bad, '--today', '2026-06-01')
        assert r.returncode == 1, r.stdout + r.stderr
        assert 'STALE tool 2025-01-01 age=516d' in r.stdout, r.stdout


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH)
    with open(STUDY_PATH, encoding='utf-8') as fh:
        assert fh.read() == STUDY_TEXT


if __name__ == '__main__':
    tests = [(n, f) for n, f in sorted(globals().items())
             if n.startswith('test_')]
    for name, fn in tests:
        try:
            fn()
        except Exception as exc:  # xfail-marked tests raise AssertionError here
            print('FAIL', name, '-', type(exc).__name__)
        else:
            print('ok', name)
    print('%d of %d run (READY-PATCH tests expected to fail until landed)'
          % (len(tests), len(tests)))
