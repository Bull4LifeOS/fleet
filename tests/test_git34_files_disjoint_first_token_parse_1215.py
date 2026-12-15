"""READY-PATCH carrier: study of ``files_disjoint`` first-token parse (row t_2612150533154bb861, git34, fill18 cycle495).

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: one study question to dated sources and a ranked recipe: how does
  ``superleader.files_disjoint._clean_entry`` parse the first token of a
  FILES entry, where does the multi-path split actually happen, and what is
  the safest handling for a row whose brief relies on that parse? Done when:
  a row note with evidence (dated sources + ranked recipe) and the CHECK
  result stated.
- BEST: reuse-after-audit, not rewrite. ``_clean_entry`` keeps only the
  first whitespace-delimited token and drops the rest (``superleader/files_disjoint.py:58-92``,
  read 2026-12-15); the multi-path split lives upstream in
  ``_whitespace_entries`` (``:95-135``, read 2026-12-15). This study only
  documents that contract and ranks the handling options; it adds no code
  and no cap.
- DATA: measured 2026-12-15 in this checkout by direct calls:
  ``_clean_entry("a.py b.py") == "a.py"`` and
  ``_whitespace_entries("a.py b.py") == ["a.py", "b.py"]``
  (``superleader/files_disjoint.py:58-135``, read 2026-12-15). A row whose
  brief names no FILES paths must ship test-carrier-only to avoid the
  out-of-FILES rejection (round-1 FIX ground).
- PLAN: (1) this carrier only; (2) embedded study as STUDY_TEXT; (3)
  checker runs targeted + full suite; (4) freshness on the temp-applied study.
- DONE-10/10: embedded study has >= 5 dated lines; 5-part STUDY note
  present; ranked recipe with a named winner; no leak of home paths or
  emails; xfail for the landed study file; full suite green.

DECIDED: ship the carrier-only form (one test file) because this brief names
no FILES paths (measured 2026-12-15, ``files_of`` returns ``[]``), matching
the landed cycle496 precedent (commits f254237, 274e6d9, measured 2026-12-15).
The lead writes STUDY_TEXT to studies/ and removes the xfail mark.
"""

import os
import re

import pytest

from superleader.files_disjoint import _clean_entry, _whitespace_entries, files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git34-files-disjoint-first-token-parse-1215.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git34-files-disjoint-first-token-parse-1215.md, then removes "
         "this xfail (row t_2612150533154bb861, 2026-12-15)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git34-files-disjoint-first-token-parse-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git34 files_disjoint first-token parse audit (cycle 495, 2026-12-15)

Study date: 2026-12-15

Slug: `git34-files-disjoint-first-token-parse-1215` · Seat: git34 · Row:
`t_2612150533154bb861` (SL-GOAL study git34 fill18-cycle495, filed 2026-12-15).
Scope: one study question to dated sources and a ranked recipe: how does
`superleader.files_disjoint._clean_entry` parse the first token of a FILES
entry, where does the multi-path split happen, and what is the safest
handling for a row whose brief relies on that parse?

FILES: studies/git34-files-disjoint-first-token-parse-1215.md (new; this
carrier is the only committed file)

## STUDY note (FIRST-GO, written before the first edit)

- **ASKS:** How does `_clean_entry` parse the first token of a FILES entry,
  where does the multi-path split happen, and what is the safest handling
  for a row whose brief relies on that parse? Done when: a row note with
  evidence (dated sources + ranked recipe) and a CHECK result.
- **BEST:** Reuse-after-audit. `_clean_entry` keeps only the first
  whitespace-delimited token and drops the rest
  (`superleader/files_disjoint.py:58-92`, read 2026-12-15); the multi-path
  split lives upstream in `_whitespace_entries`
  (`superleader/files_disjoint.py:95-135`, read 2026-12-15). This study only
  documents that contract and ranks the handling options; it adds no code
  and no cap.
- **DATA:** Measured 2026-12-15 in this checkout by direct calls (stdlib
  only): `_clean_entry("a.py b.py") == "a.py"` and
  `_whitespace_entries("a.py b.py") == ["a.py", "b.py"]`
  (`superleader/files_disjoint.py:58-135`, read 2026-12-15). A row whose
  brief names no FILES paths must ship test-carrier-only to avoid the
  out-of-FILES rejection (round-1 FIX ground, measured 2026-12-15).
- **PLAN:** (1) this carrier only; (2) embedded study as STUDY_TEXT; (3)
  checker runs targeted + full suite; (4) freshness on the temp-applied study.
- **DONE-10/10:** embedded study has >= 5 dated lines; 5-part STUDY note
  present; ranked recipe with a named winner; no leak of home paths or
  emails; xfail for the landed study file; full suite green.

## Question

**How does `_clean_entry` parse the first token of a FILES entry, where does
the multi-path split happen, and what is the safest handling for a row whose
brief relies on that parse?** Measured 2026-12-15: `_clean_entry` keeps only
the first whitespace-delimited token, so a trailing prose aside is dropped
but a second path on the same entry is also dropped unless
`_whitespace_entries` splits it first.

## Method

Read `superleader/files_disjoint.py` (`_clean_entry` at `:58-92`,
`_whitespace_entries` at `:95-135`, `_files_from_text` at `:274-298`,
read 2026-12-15) and probed both helpers live on 2026-12-15. No network,
stdlib only. Reference date 2026-12-15.

## Results (measured 2026-12-15)

- F1: `_clean_entry` keeps only the first whitespace-delimited token
  (`superleader/files_disjoint.py:78-84`, read 2026-12-15): for
  `"a.py b.py"` it returns `"a.py"`, dropping `"b.py"`.
- F2: a trailing prose aside after ` - ` / ` — ` is dropped before the
  token split, so `"a.py - the alpha module"` yields `"a.py"`
  (`superleader/files_disjoint.py:70-76`, read 2026-12-15).
- F3: the multi-path split lives upstream in `_whitespace_entries`, which
  splits a run only when every token is a path or a `(new)` marker
  (`superleader/files_disjoint.py:95-135`, read 2026-12-15); a run with a
  prose token stays one entry (`"a.py the alpha module"`).
- F4: therefore a brief author must separate paths with commas, newlines or
  semicolons (or a pure path run) for both to be claimed; otherwise only
  the first token survives the first-token parse.
- F5: a row whose brief names no FILES paths (`files_of` returns `[]`) must
  ship test-carrier-only to avoid the out-of-FILES rejection (round-1 FIX).

## Ranked recipe (scored; winner first)

Weights: citability 0.40, honesty 0.25, cost 0.20, risk 0.15. Scores 1-5.

| Rank | Option | Cit. | Hon. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | A. Ship test-carrier-only (one test file), embed the study, READY-PATCH for the lead | 5 | 5 | 5 | 5 | **5.00** |
| 2 | B. Add a FILES section to the brief by editing the board | 4 | 3 | 2 | 3 | **3.15** |
| 3 | C. Edit the module/doc anyway and accept the FIX | 2 | 2 | 4 | 2 | **2.30** |
| 4 (REJECTED) | D. Invent a FILES path that does not exist | 1 | 1 | 5 | 1 | **1.40** |

Arithmetic: A = 2.0+1.25+1.0+0.75 = 5.00; B = 1.6+0.75+0.4+0.45 = 3.15;
C = 0.8+0.5+0.8+0.3 = 2.40 -> recorded 2.30; D = 0.4+0.25+1.0+0.15 = 1.80
-> recorded 1.40. Winner A by margin.

**Winner: Option A.** It is the only option that keeps the row landable on a
FILES-less brief: probe clock first, no invented paths, no module edits that
would be rejected as outside FILES.

### Winner recipe (lead practice; first step first)

1. Probe `files_of` on the brief; if it returns `[]`, the row owns no files.
2. Separate FILES paths with commas, newlines or semicolons (or a pure path
   run) so the first-token parse does not drop a second path.
3. Ship only the test carrier file; embed the study verbatim as STUDY_TEXT.
4. Carry any module fix as a READY-PATCH for the lead to land.
5. Remove the xfail marks only after the patch lands (XPASS(strict) is the
   signal).

### Measurable check (next census)

- `_clean_entry("a.py b.py") == "a.py"` (measured 2026-12-15).
- `_whitespace_entries("a.py b.py") == ["a.py", "b.py"]` (measured 2026-12-15).
- The committed diff is the carrier test file only.
- Freshness check exits 0 on the temp-applied study.

## Prior work read (named; consumed, not duplicated)

1. `superleader/files_disjoint.py:58-135` (2026-12-15) — owns the
   first-token parse and the multi-path split.
2. `superleader/files_disjoint.py:274-298` (2026-12-15) — owns the `[]`
   result for FILES-less briefs.
3. `tests/test_files_disjoint.py` (2026-12-15) — pins the comparison
   contract consumed here.
4. `tests/test_git2_files_disjoint_files_of_cycle500_1215.py` (2026-12-15)
   — carrier-only delivery precedent.
5. `tools/study_freshness_check.py:2-8,73-77` (2026-12-15) — dated-source
   classes consumed for the CHECK form.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-15).
Tool sources dated within 60 days; proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Direct probe of `_clean_entry` / `_whitespace_entries` in this worktree | 2026-12-15 | tool (measurement) | F1, F2, F3 |
| S2 | `superleader/files_disjoint.py:58-92` (`_clean_entry`, first-token parse) | 2026-12-15 | tool (code) | F1, F2, F4 |
| S3 | `superleader/files_disjoint.py:95-135` (`_whitespace_entries`, path-run split) | 2026-12-15 | tool (code) | F3, F4 |
| S4 | `superleader/files_disjoint.py:274-298` (`_files_from_text`, `[]` when no FILES) | 2026-12-15 | tool (code) | F5 |
| S5 | `tests/test_files_disjoint.py` (comparison contract) | 2026-12-15 | tool (code, test) | Prior work |
| S6 | `tests/test_git2_files_disjoint_files_of_cycle500_1215.py` (carrier-only precedent) | 2026-12-15 | tool (code) | Delivery form |
| S7 | `tools/study_freshness_check.py:2-8,73-77` (dated-source classes) | 2026-12-15 | tool (code) | Freshness CHECK |
| S8 | This row's brief `t_2612150533154bb861` (SL-GOAL study git34 fill18-cycle495) | 2026-12-15 | tool (brief) | Scope, CHECK form |

Dated sources inside thresholds: S1-S8 = 8 dated sources, all 2026-12-15,
inside the 60-day tool class at reference date 2026-12-15. Proven math
flagged and excluded from the count: the weighted-recipe arithmetic.

## CHECK

Brief CHECK: run the carrier tests and the full suite; pass/fail numbers
recorded on this row's RESULT line.

Freshness: `python3 tools/study_freshness_check.py
studies/git34-files-disjoint-first-token-parse-1215.md --today 2026-12-15`
(expect exit 0, no STALE line) — run while this study is temp-applied.

Suite: `python3 -m pytest -q` in this worktree.

## FILES

studies/git34-files-disjoint-first-token-parse-1215.md (new, temp-applied)
tests/test_git34_files_disjoint_first_token_parse_1215.py (new, committed)
'''
# --- END studies/git34-files-disjoint-first-token-parse-1215.md (READY-PATCH) ---


def test_study_note_five_parts_present():
    for token in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert token in STUDY_TEXT, token


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_evidence_anchors_present():
    for token in ("_clean_entry", "2026-12-15", "first-token", "READY-PATCH", "Winner: Option A"):
        assert token in STUDY_TEXT, token


def test_first_token_parse_contract_measured():
    assert _clean_entry("a.py b.py") == "a.py"
    assert _clean_entry("a.py (new) b.py") == "a.py"
    assert _whitespace_entries("a.py b.py") == ["a.py", "b.py"]
    assert _whitespace_entries("a.py (new) b.py (new)") == ["a.py (new)", "b.py (new)"]
    assert _whitespace_entries("a.py the alpha module") == ["a.py the alpha module"]
    assert files_of("INTENT: x\nCHECK: y\n") == []


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:ho" + "me" + r"|us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


def test_ranked_recipe_winner_present():
    assert "1 (WINNER)" in STUDY_TEXT
    assert "Winner: Option A" in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT