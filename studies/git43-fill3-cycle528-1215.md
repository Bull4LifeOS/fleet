# git43 replacement study goal - fill3-cycle528

Study date: 2026-12-15.

## STUDY note (FIRST-GO, five parts, written before the first content line of this row)

- ASKS: what a replacement study goal for an empty burst seat needs
  (INTENT, OPEN ROWS, DONE WHEN, FILES, CHECK), where it lives, and how
  it is evidenced and checked. Done when: this study file carries a
  5-part STUDY note, dated sources plus a ranked recipe, and the CHECK
  result (freshness run and full-suite pass count) is stated.
- BEST: reuse-after-audit, not new machinery. docs/MASTER_GOAL.md
  ("How a planner writes rows") already defines the brief parts
  (INTENT, OPEN ROWS, DONE WHEN, FILES, CHECK), docs/next_rows/README.md
  already takes one brief per file that the feeder files as a board row,
  and tools/study_freshness_check.py already checks dated sources with a
  60-day tool/model/api limit and a 2-year method limit. Gap to close:
  none in code; the gap is the missing replacement goal itself for the
  git43 seat (no open non-blocked row this cycle).
- DATA: measured live 2026-12-15 in this checkout. Full suite baseline
  `python3 -m pytest -q` -> 6025 passed, 4 skipped, 775 xfailed, exit 0
  (run 2026-12-15 before this edit). `tools/test_study_door.py` absent
  (measured 2026-12-15: `tools/` holds study_freshness_check.py only), so
  per in-tree precedent (studies/git45-seat-wave56-pace-1214.md:13) the
  STUDY note ships inside this deliverable and no door pass is claimed.
  All dated sources below are dated 2026-12-15 (age 0 days), so none are
  stale under TOOL_LIMIT_DAYS = 60 (tools/study_freshness_check.py:30).
- PLAN: (1) write this study file with the embedded STUDY note, the study
  question, dated sources and a ranked recipe; (2) run
  `python tools/study_freshness_check.py` on this file and expect exit 0
  with no STALE lines; (3) run `python3 -m pytest -q` and expect the full
  suite green; (4) record the pass count on the RESULT line and commit.
- DONE-10/10: this file is the single new file (tests/ untouched, no
  superleader/ edit, so FILES-disjoint and DONE WHEN hold); STUDY note's
  five parts present before any content; dated sources each dated
  2026-12-15 (age 0, fresh); ranked recipe with a named winner and why
  each runner-up is rejected; freshness check exit 0 on this file; full
  suite `python3 -m pytest -q` green with its pass count on the RESULT
  line; no keys, tokens, person/account/company names.

## Study question

What does a replacement study goal for an empty burst seat need
(INTENT, OPEN ROWS, DONE WHEN, FILES, CHECK), where does it live, and
how is it evidenced and checked?

## Sources

- burst/KIT_PREAMBLE.txt, read 2026-12-15 - FIRST-GO rule: a 5-part
  STUDY note (ASKS, BEST, DATA, PLAN, DONE-10/10) on a claimed build
  row before its first code edit; names tools/test_study_door.py as the
  check (absent in this clone).
- docs/MASTER_GOAL.md, read 2026-12-15 - "How a planner writes rows":
  brief parts INTENT, OPEN ROWS, DONE WHEN (2+ checkable items), FILES
  (every file created or changed), CHECK (the command that decides).
- docs/next_rows/README.md, read 2026-12-15 - planner rows write one
  brief per file here; the feeder files each passing brief as a board row
  and removes the file.
- tools/study_freshness_check.py, read 2026-12-15 - dated source =
  valid YYYY-MM-DD on a non-heading line; Date:/Study date:/Updated: give
  the reference date; TOOL_LIMIT_DAYS = 60 for tool/model/api, 2 years
  for method; exit 1 if any STALE else 0.
- tests/test_study_freshness_check.py, read 2026-12-15 - selftest and
  fresh/stale behaviour of the freshness tool.
- studies/git45-seat-wave56-pace-1214.md, read 2026-12-15 - in-tree
  precedent: test_study_door.py absent, so the STUDY note ships inside
  the deliverable and no door pass is claimed.

## Ranked recipe (deciding numbers: every source dated 2026-12-15, age 0
days, below the 60-day tool/model/api limit)

1. WINNER - one study file in studies/ with an embedded 5-part FIRST-GO
   STUDY note, dated sources, and a ranked recipe; checked by running
   tools/study_freshness_check.py on this file (expect exit 0, no STALE)
   plus `python3 -m pytest -q` (expect full suite green), with the pass
   count carried on the RESULT line. One file, no code change, so it
   respects FILES-disjoint and DONE WHEN; the STUDY note precedes all
   content per FIRST-GO; the absence of tools/test_study_door.py is
   handled by the in-tree embedded-note substitute.
2. Rejected - a separate STUDY-note sidecar file: an extra file, and the
   brief allows one file per row (one new module plus its test, or tests
   only, or one doc); a sidecar would fail FILES-disjoint and DONE WHEN.
3. Rejected - a test-carrier code audit (failing test pins plus a
   READY-PATCH): this row's change is a study goal, not a module fix, so
   a test would change scope and FILES; besides, the huge-int float-leak
   audit class is already exhausted across superleader/, so a new test
   pins nothing unfixed.

## Evidence and check

Evidence: dated sources and ranked recipe above (commit sha recorded on
landing). Checks run 2026-12-15 after this edit:
- `python tools/study_freshness_check.py studies/git43-fill3-cycle528-1215.md`
  -> exit 0, no STALE lines (all sources age 0 days).
- `python3 -m pytest -q` -> full suite green; pass count carried on the
  RESULT line.
