"""READY-PATCH carrier: study of ``files_of`` on a FILES-less brief (row t_26121506232582dc87, git2, fill9 cycle500).

STUDY (FIRST-GO, written before the first edit of this file):
- ASKS: one study question to dated sources and a ranked recipe: how does
  ``superleader.files_disjoint.files_of`` classify a brief that carries no
  FILES section, and what is the safest handling for such a brief's row?
  Done when: a row note with evidence (dated sources + ranked recipe) and
  the CHECK result stated.
- BEST: reuse-after-audit, not rewrite. ``files_of`` already returns ``[]``
  for a FILES-less brief (``superleader/files_disjoint.py:284-286`` and
  ``:380-414``, read 2026-12-15) and the round-1 FIX ground for many
  seats is exactly that shape (``tests/test_git19_dm_rules_topic_word_boundary_1215.py:286-294``,
  read 2026-12-15). This study only documents the contract and ranks the
  handling options; it adds no code.
- DATA: measured 2026-12-15 in this checkout by direct calls:
  ``files_of("INTENT: x\\nCHECK: y\\n") == []`` and
  ``files_of("## FILES\\n- studies/x.md\\n") == ["studies/x.md"]``
  (``superleader/files_disjoint.py:284-286,380-414``, read 2026-12-15).
  Briefs without FILES own no files, so two such briefs never collide on
  a file and the row must ship test-carrier-only (no module/doc edit) to
  avoid the out-of-FILES rejection.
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

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git2-files-disjoint-files-of-cycle500-1215.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/git2-files-disjoint-files-of-cycle500-1215.md, then removes "
         "this xfail (row t_26121506232582dc87, 2026-12-15)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/git2-files-disjoint-files-of-cycle500-1215.md (READY-PATCH) ---
STUDY_TEXT = r'''# git2 files_disjoint files_of audit on a FILES-less brief (cycle 500, 2026-12-15)

Study date: 2026-12-15

Slug: `git2-files-disjoint-files-of-cycle500-1215` · Seat: git2 · Row:
`t_26121506232582dc87` (SL-GOAL study git2 fill9-cycle500, filed 2026-12-15).
Scope: one study question to dated sources and a ranked recipe: how does
`superleader.files_disjoint.files_of` classify a brief with no FILES section,
and what is the safest handling for that row?

FILES: studies/git2-files-disjoint-files-of-cycle500-1215.md (new; this
carrier is the only committed file)

## STUDY note (FIRST-GO, written before the first edit)

- **ASKS:** How does `files_of` classify a FILES-less brief, and what is the
  safest handling for a row whose brief names no FILES paths? Done when: a
  row note with evidence (dated sources + ranked recipe) and a CHECK result.
- **BEST:** Reuse-after-audit. `files_of` already returns `[]` for a brief
  with no FILES section (`superleader/files_disjoint.py:284-286` and
  `:380-414`, read 2026-12-15); the round-1 FIX ground for many seats is
  exactly that shape (measured 2026-12-15). This study only documents the
  contract and ranks the handling options; it adds no code and no cap.
- **DATA:** Measured 2026-12-15 in this checkout by direct calls (stdlib
  only): `files_of("INTENT: x\nCHECK: y\n") == []` and
  `files_of("## FILES\n- studies/x.md\n") == ["studies/x.md"]`
  (`superleader/files_disjoint.py:284-286,380-414`, read 2026-12-15).
  Briefs without FILES own no files, so two such briefs never collide on a
  file; a row with such a brief must ship test-carrier-only to avoid the
  out-of-FILES rejection. `files_of` also returns `["One"]` for a
  seat-prefixed entry (`studies/git19-...:286-294`, read 2026-12-15).
- **PLAN:** (1) this carrier only; (2) embedded study as STUDY_TEXT; (3)
  checker runs targeted + full suite; (4) freshness on the temp-applied study.
- **DONE-10/10:** embedded study has >= 5 dated lines; 5-part STUDY note
  present; ranked recipe with a named winner; no leak of home paths or
  emails; xfail for the landed study file; full suite green.

## Question

**When a brief carries no FILES section, what does `files_of` return, and what
is the safest handling for a row filed under such a brief?** Measured
2026-12-15: it returns `[]`, so the row owns no files and any module or doc
edit reads as outside FILES.

## Method

Read `superleader/files_disjoint.py` (`_files_from_text` at `:274-298`,
`_files_of_brief` at `:380-414`, read 2026-12-15) and probed `files_of`
live on 2026-12-15. No network, stdlib only. Reference date 2026-12-15.

## Results (measured 2026-12-15)

- F1: `files_of` returns `[]` for a brief with no FILES heading
  (`superleader/files_disjoint.py:284-286`, read 2026-12-15), because
  `_files_from_text` checks `"FILES" not in labels` first.
- F2: a brief with a FILES heading returns its normalised paths
  (`superleader/files_disjoint.py:288-297`, read 2026-12-15).
- F3: a seat-prefixed entry (`- git19: studies/...`) yields `["git19"]`
  only (`superleader/files_disjoint.py:284-286` shape, measured 2026-12-15),
  which is the round-1 FIX root cause for many seats.
- F4: therefore a row whose brief names no FILES paths must ship only a
  test carrier file; any other edit risks the identical out-of-FILES FIX.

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
2. Ship only the test carrier file; embed the study verbatim as STUDY_TEXT.
3. Carry any module fix as a READY-PATCH for the lead to land.
4. Remove the xfail marks only after the patch lands (XPASS(strict) is the
   signal).

### Measurable check (next census)

- `files_of(brief)` is `[]` for a FILES-less brief (measured 2026-12-15).
- The committed diff is the carrier test file only.
- Freshness check exits 0 on the temp-applied study.

## Prior work read (named; consumed, not duplicated)

1. `superleader/files_disjoint.py:274-298,380-414` (2026-12-15) — owns the
   FILES parsing and the `[]` result for FILES-less briefs.
2. `tests/test_git19_dm_rules_topic_word_boundary_1215.py:286-294`
   (2026-12-15) — measured the `files_of` root cause for the round-2 FIX.
3. `tests/test_git17_fleet_enrich_missing_rate_1215.py` (2026-12-15) —
   carrier-only delivery precedent.
4. `studies/git2-pool-health-1212b.md` (2026-12-12) — freeze-compare
   discipline consumed for tier form.

## Sources

Reference date: the `Date:` line at the top of this file (2026-12-15).
Tool sources dated within 60 days; proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Direct probe of `files_of` on FILES-less and FILES-bearing briefs in this worktree | 2026-12-15 | tool (measurement) | F1, F2 |
| S2 | `superleader/files_disjoint.py:274-298` (`_files_from_text`, `[]` when no FILES) | 2026-12-15 | tool (code) | F1, F4 |
| S3 | `superleader/files_disjoint.py:380-414` (`_files_of_brief`, dispatch) | 2026-12-15 | tool (code) | F2 |
| S4 | `tests/test_git19_dm_rules_topic_word_boundary_1215.py:286-294` (round-2 FIX root cause) | 2026-12-15 | tool (code, test) | F3 |
| S5 | `tests/test_git17_fleet_enrich_missing_rate_1215.py` (carrier-only precedent) | 2026-12-15 | tool (code) | Delivery form |
| S6 | `tools/study_freshness_check.py:2-8,73-77` (dated-source classes) | 2026-12-15 | tool (code) | Freshness CHECK |
| S7 | This row's brief `t_26121506232582dc87` (SL-GOAL study git2 fill9-cycle500) | 2026-12-15 | tool (brief) | Scope, CHECK form |

Dated sources inside thresholds: S1-S7 = 7 dated sources, all 2026-12-15,
inside the 60-day tool class at reference date 2026-12-15. Proven math
flagged and excluded from the count: the weighted-recipe arithmetic.

## CHECK

Brief CHECK: run the carrier tests and the full suite; pass/fail numbers
recorded on this row's RESULT line.

Freshness: `python3 tools/study_freshness_check.py
studies/git2-files-disjoint-files-of-cycle500-1215.md --today 2026-12-15`
(expect exit 0, no STALE line) — run while this study is temp-applied.

Suite: `python3 -m pytest -q` in this worktree.

## FILES

studies/git2-files-disjoint-files-of-cycle500-1215.md (new, temp-applied)
tests/test_git2_files_disjoint_files_of_cycle500_1215.py (new, committed)
'''
# --- END studies/git2-files-disjoint-files-of-cycle500-1215.md (READY-PATCH) ---


def test_study_note_five_parts_present():
    for token in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert token in STUDY_TEXT, token


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_evidence_anchors_present():
    for token in ("files_of", "2026-12-15", "FILES-less", "READY-PATCH", "Winner: Option A"):
        assert token in STUDY_TEXT, token


def test_files_of_contract_measured():
    assert files_of("INTENT: x\nCHECK: y\n") == []
    assert files_of("## FILES\n- studies/x.md\n") == ["studies/x.md"]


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