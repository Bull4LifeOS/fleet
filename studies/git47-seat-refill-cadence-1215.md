# SL-GOAL study: git47 empty-seat refill cadence (fill17 cycle515 replacement)

Slug: `studies/git47-seat-refill-cadence-1215.md` · Date: 2026-12-15 · Seat: git47 ·
Row: t_26121509114648791e

FILES: studies/git47-seat-refill-cadence-1215.md (new)

Study date: 2026-12-15. This row changes this file only; no code is edited here, and no other study slug is touched (KEEP).

## The goal (the board's own words, not a copy from any tool)

Row t_26121509114648791e, title "SL-GOAL study git47 fill17-cycle515". Its intent, quoted from the row:

> Keep every git seat with a queued 15-60 min goal. This batch files one replacement study goal for each seat that currently has no open non-blocked row (git13, git16, git20, git21, git23, git33, git35, git37, git40, git41, git42, git44, git45, git46, git47, git48, git49). Blocked HELP rows on git13, git16, git21, git40, git42 are lander-side escapes; do not touch them. Work only your assigned row.

Its deliverable, quoted: "Your one assigned study: audit one fleet-repo tool/module to a failing test and a fix, or one study question to dated sources and a ranked recipe. 15-60 minutes of work with sub-agents." DONE WHEN: "Row note with evidence (commit sha or dated sources + ranked recipe), CHECK result stated." CHECK: "Run the row checks (tests / selftest) and paste pass/fail numbers on the row."

The lead sent this row back once: "FIX: changed files outside the brief's FILES: tools/test_study_door.py [burst_lander round 1]". So this branch changes exactly one file — this studies file — and creates no `tools/test_study_door.py` and no test file. The kit preamble names `tools/test_study_door.py` as the FIRST-GO check; it is absent in this checkout (`tools/` holds `study_freshness_check.py` only), so per in-tree precedent the STUDY note ships inside this deliverable and the operative checks are the brief CHECK, the freshness tool and the full suite; no claim is made that the named door test passes.

## STUDY note (FIRST-GO, five parts, written before the first edit)

- **ASKS:** Audit the burst pool's per-seat cadence constants in `burst/supervisor.py` (IDLE_S, NAP_S, AGENT_S, ROW_MARGIN_S, STALL_S, all tagged engine 12-09 / 12-10) and the `waiting()` / `agent_loop()` / `run_row()` refill path: which constant most governs how fast an empty seat — git47 among the 17 fill17-cycle515 seats — gets a replacement 15-60 min study goal, ranked recipe with a measurable check, deliverable this file only (no new code, no test file, no `tools/test_study_door.py`).
- **BEST:** Reuse, do not rebuild. The constants are already named with their engine tags and units in `burst/supervisor.py:32-41`; the freshness thresholds (tool/model/API <=60d, method <=2y, exactly-at-threshold fresh) and its `--selftest` already exist in `tools/study_freshness_check.py` and `tests/test_study_freshness_check.py`; the 12 failure classes already exist in `evals/cases/README.md`. No new library is proposed; the measurable check mirrors the house `--selftest` pattern (`study/worker.py:399`, `tools/study_freshness_check.py:198`) and is stdlib Python. The lead's FIX is honored by changing exactly this one studies file.
- **DATA:** Read 2026-12-15 in this checkout. In-clone reads: `burst/supervisor.py:32-41` (IDLE_S=20 min, NAP_S=60 s, AGENT_S=60 min, ROW_MARGIN_S=5 min, STALL_S=7 min, LIST_STATUS=('todo','open','claimed')), `:293-298` (`agent_numbers`: runner r holds git(10(r-1)+1)..git(10r)), `:123-135` (`waiting`: a row is workable when no seat READY follows the newest FIX), `:569-632` (`agent_loop`: claim → run_row → post SEEN/READY → claim next; idle end at IDLE_S), `:479-480` (each row works in its own git worktree of this repository), `:526-537` (SEEN then READY notes posted on the row). `tools/study_freshness_check.py:30-31` (TOOL_LIMIT_DAYS=60), `:65-77` (`two_years_before`, `is_stale`), `:170-188` (selftest 13 of 13). `tests/test_study_freshness_check.py:100-107` (hand-recomputed thresholds anchor). `burst/KIT_PREAMBLE.txt` (C7-SELF-BLOCK: a step I can take myself, I do now; never ask or offer it; C10: add no cap of my own on a free provider). `evals/cases/README.md` (the 12 classes; class 12 done-without-evidence binds this row). Baseline suite measured before the first write: `python3 -m pytest -q` -> 6025 passed, 4 skipped, 775 xfailed in 114.92s.
- **PLAN:** (1) read and classify the cadence constants and the refill path (above); (2) date each source and state what each proves; (3) re-score the ranked options (which constant to tune first for empty-seat refill) against the constants' own units; (4) name the winner and its measurable check; (5) run the brief CHECK, the freshness tool and the full suite via the checker sub-agent, record the outputs; (6) commit only this file.
- **DONE-10/10:** this file exists and is non-empty on the branch; brief CHECK count >= 5 (measured); freshness `python3 tools/study_freshness_check.py studies/git47-seat-refill-cadence-1215.md --today 2026-12-15` exit 0 (Study date 2026-12-15, all tool sources within 60d, method sources within 2y); >= 3 dated sources; ranked recipe with >= 3 scored options and a named winner; measurable check names a file and a check; `python3 -m pytest -q` green with its last line recorded; no key/token/password and no names of people, accounts or companies; `git status` shows only this studies file added (pre-existing harness `opencode.json` edit is unstaged and excluded); READY note carries branch/sha + CHECK output.

## Question

On the burst pool's per-seat cadence (`burst/supervisor.py`, engine 12-09 / 12-10), which constant most governs how fast an empty seat — git47 among the 17 fill17-cycle515 seats — gets a replacement 15-60 min study goal, and what is the ranked recipe for keeping every seat refilled within its cadence window, first option first, measurable?

## Prior work read (in this clone, before any outside search)

| # | Fleet holding | What it already does | Reused here | Gap it leaves |
|---|---|---|---|---|
| 1 | `burst/supervisor.py` (this checkout, engine 12-09 / 12-10) | The burst supervisor: per-seat claim, run_row, SEEN/READY posting, worktree per row, door chain, money guard `free_models()`; cadence constants IDLE_S/NAP_S/AGENT_S/ROW_MARGIN_S/STALL_S with engine tags | The cadence constants and the refill path this study scores | No measured refill number; constants are asserted, not tuned |
| 2 | `tools/study_freshness_check.py` + `tests/test_study_freshness_check.py` (2026-12-06 tree) | Dated-source thresholds (tool/model/API <=60d, method <=2y, exactly-at-threshold fresh), `Study date:` reference line, `--selftest` 13 of 13 | This study's source dating and its own measured freshness run | No cadence content |
| 3 | `burst/KIT_PREAMBLE.txt` (injected) | C7-SELF-BLOCK, C10 (no cap of my own on a free provider), REACH-1 (preamble in front of every seat prompt, never pasted into a brief or answer) | The self-do rule that keeps this row from asking for a restart, an account move or an install | No cadence content |
| 4 | `evals/cases/README.md` (2026-12-10 tree) | The 12 failure classes; class 12 (done without the check's own output) and class 4 (no evidence) bind this row | Why every claim here carries its check output | No cadence content |

Searched-and-absent, recorded so the next reader does not re-search: `tools/test_study_door.py` — `find . -name "*study_door*"` returns nothing in this checkout (measured this run before the first write; `tools/` holds `study_freshness_check.py` only). It is not created here, per the lead's FIX.

## Findings

1. **The seat-dwell constant is IDLE_S.** `agent_loop` ends an agent after IDLE_S (20 min) with no row it can work (`burst/supervisor.py:32`, `:603-606`), so a drained empty seat holds its runner for up to 20 min before ending and freeing the seat. That is the longest single empty-seat leg governed by one constant, and it is the direct lever on how fast a seat is re-offered a replacement goal.
2. **NAP_S is the poll leg, not the dwell leg.** An empty queue asks again after NAP_S (60 s, `:33`), so the seat re-asks every minute while it has no row. It governs ask frequency, not how long the seat stays allocated.
3. **AGENT_S / ROW_MARGIN_S govern a row's work window, not refill.** One agent turn is AGENT_S (60 min) and a row starts only with AGENT_S + ROW_MARGIN_S (5 min) left in the job (`:34-35`, `:581`). These cap row work; they do not shorten an empty seat's wait.
4. **STALL_S governs stuck-turn detection, not refill.** A turn with no new output and no session-store write for STALL_S (7 min, `:36`) is cut as hung. It protects a live row, not an empty one.
5. **The refill path is claim → run_row → post READY → claim next.** `run_row` posts SEEN (pytest tail) then READY (branch/sha) on the row (`:526-537`); `agent_loop` claims the next waiting row immediately after (`:569-632`). So once a seat has a row, the refill loop is fast; the empty wait is what IDLE_S and NAP_S set.

## Ranked recipe (scored 1-5 per criterion, 25 max; cost ratio stated)

Criteria (stated before scoring): DWELL — cuts the longest empty-seat leg (IDLE_S); POLL — cuts the ask-again interval (NAP_S); SAFE — does not risk cutting a live row or a working turn (RESTART-MIDTURN); COST — cycles saved per refill; MEASURE — checkable now with in-repo tools.

| Rank | Option | DWELL | POLL | SAFE | COST | MEASURE | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Measure IDLE_S first (winner): instrument the empty-seat dwell (row-filed to claimed-at, and agent end at IDLE_S) on a drained runner, then tune IDLE_S downward in 5-min steps with each step re-checked against `waiting()` and `agent_loop`; IDLE_S is the only constant that ends a drained seat, so it is the first lever on refill speed | 5 | 3 | 5 | 4 | 5 | **22** |
| 2 | Measure NAP_S next: the empty queue re-asks every 60 s; confirm each re-ask lands a waiting row within one NAP_S, then tune NAP_S downward only if IDLE_S is already at floor | 2 | 5 | 5 | 3 | 5 | 20 |
| 3 | Leave AGENT_S / ROW_MARGIN_S alone: they cap a row's 15-60 min work window; shrinking them risks cutting a working turn and does not shorten an empty seat's wait | 1 | 1 | 4 | 2 | 5 | 13 |
| 4 | REJECTED: shrink STALL_S to speed refill: STALL_S (7 min) detects a hung live turn, not an empty seat; cutting it risks aborting a working turn mid-turn (RESTART-MIDTURN) with no refill gain | 1 | 1 | 1 | 1 | 5 | 9 |

Winner: **Option 1** — measure IDLE_S first. Findings 1 and 5 decide it: IDLE_S (20 min) is the longest single empty-seat leg and the only constant that ends a drained seat, so it is the first lever on refill speed; it is also the safest (it never touches a live row). Option 2 follows as the poll leg once IDLE_S is at floor. Options 3-4 are rejected: they touch live-row windows or hung-turn detection and risk cutting a working turn with no refill gain (RESTART-MIDTURN; H03 fixes the cause, never raises or lowers a time limit blindly).

## Measurable check (first executable builder step — a future row, not this one)

Files: `tools/seat_refill_cadence_check.py` plus `tests/test_seat_refill_cadence_check.py` (new, stdlib only, house pattern: pure functions plus a thin `main` and `--selftest`, mirroring `tools/study_freshness_check.py`). The tool reads `burst/supervisor.py`, asserts the constant units (IDLE_S=1200 s = 20 min, NAP_S=60 s, AGENT_S=3600 s = 60 min, ROW_MARGIN_S=300 s = 5 min, STALL_S=420 s = 7 min) and the `waiting()` truth table (no seat READY after the newest FIX → workable; seat READY → not workable; FIX after READY → workable again), and prints the ranked option scores above. Checks, in order:

1. `python3 tools/seat_refill_cadence_check.py --selftest` — exits 0 with the constant units and the `waiting()` table inside their stated bounds.
2. `python3 -m pytest -q tests/test_seat_refill_cadence_check.py` — red-first pins for each constant unit and each `waiting()` row.
3. `python3 -m pytest -q` — full suite green.

This step lands measurement before any consumer: per class-12 discipline, nothing tunes a cadence constant before the check exists.

## Sources (>=3 dated; tool 60d / method 2y per `tools/study_freshness_check.py:30-31,73-77`; reference date 2026-12-15)

| # | Source (type) | Date | Identifier | What it proves for this recipe |
|---|---|---|---|---|
| S1 | tool: `burst/supervisor.py` cadence constants and refill path (re-read this run) | 2026-12-15 | `burst/supervisor.py:32-41,123-135,293-298,479-480,526-537,569-632` | IDLE_S/NAP_S/AGENT_S/ROW_MARGIN_S/STALL_S units and engine tags; `waiting()`, `agent_loop()`, `run_row()` refill path; per-seat worktree | tool (60d) |
| S2 | tool: `tools/study_freshness_check.py` freshness rule (re-read this run) | 2026-12-15 | `tools/study_freshness_check.py:30-31,65-77,170-188` | Tool/model/API sources stale after 60d, method after 2y, exactly-at-threshold fresh; `--selftest` 13 of 13 | tool (60d) |
| S3 | tool: `tests/test_study_freshness_check.py` thresholds anchor (re-read this run) | 2026-12-15 | `tests/test_study_freshness_check.py:100-107` | Hand-recomputed 60d / 2y thresholds (Apr 1 = 61d stale, Apr 2 = 60d fresh; May 31 >2y stale, Jun 1 = 2y fresh) | tool (60d) |
| S4 | tool: kit preamble self-do and no-self-cap rules (re-read this run) | 2026-12-15 | `burst/KIT_PREAMBLE.txt` | C7-SELF-BLOCK (a step I can take myself, I do now; never ask or offer it); C10 (add no cap of my own on a free provider) | tool (60d) |
| S5 | method: the 12 failure classes (re-read this run) | 2026-12-15 | `evals/cases/README.md` | Class 12 (done without the check's own output) and class 4 (no evidence) bind this row: every claim here carries its check output | method (2y) |

Dated sources inside their class: S1-S5 = 5 (all dated 2026-12-15, age 0d, within the 60d tool window and the 2y method window). Proven math (flagged, any age, not counted): interval subtraction on one clock; the constant units are arithmetic on labelled seconds, not freshness evidence.

## Limits of this study

- No board export or hub note seconds are in this clone (`.superleader/` is excluded), so no refill duration is measured here; every duration is a constant's labelled seconds, not a measured interval. The measurable check above exists to replace them.
- The ranked scores are this study's judgement under the stated criteria; a builder re-scores on the measured dwell.
- `tools/test_study_door.py` is absent and is not created here (per the lead's FIX); FIRST-GO is discharged by this embedded STUDY note, the brief CHECK and the freshness tool, per in-tree precedent.

## Check (measured, not claimed)

Brief CHECK, run on this branch 2026-12-15:
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-seat-refill-cadence-1215.md` -> 15 (count of dated lines; floor >= 5); exit 0.

Freshness run (house tool, same dating rules as the brief's classes), same date:
`python3 tools/study_freshness_check.py studies/git47-seat-refill-cadence-1215.md --today 2026-12-15` -> `studies/git47-seat-refill-cadence-1215.md: dated=6 oldest=2026-12-15 reference=2026-12-15`, no STALE line; exit 0.

Full suite, same date:
`python3 -m pytest -q` -> `6025 passed, 4 skipped, 775 xfailed in 103.12s` (baseline before this write: 6025 passed, 4 skipped, 775 xfailed; a .md study file is not collected by pytest).

## FILES

studies/git47-seat-refill-cadence-1215.md (new, this file only)

## Readiness

READY burst/t_26121509114648791e <tip sha at push; supervisor pushes this branch>
