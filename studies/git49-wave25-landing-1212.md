# git49 wave-25 landing: row t_261212015040e99078 committed 2026-12-12T02:10:13Z, LANDED 2026-12-12T02:13:31Z (198 s lag), 19th of 25 on the git clock, 18th of 24 enumerated hub seconds

Slug: `git49-wave25-landing-1212` · Seat: git49 · Row: t_261212015040e99078 (fill21 subject, landed in the wave; this file is the fill24 follow-up study)
Date: 2026-12-12
Freeze: git clocks measured 2026-12-12 at HEAD `a6c08562fa2b758de345c1724e3ec9a5197e8ae5`
(committer 2026-12-11T21:53:28-05:00 = 2026-12-12T02:53:28Z); hub clocks are the
fill24 brief's values (leader probe 2026-12-12T02:24:04Z, OPEN=0 per seat).
Every number names its clock and provenance tier: **B** brief-supplied (hub
relayed), **G** measured in git this run, **C** code read this run, **D**
derived by stdlib `datetime` from quoted clocks, **NIC** not in this clone.
Thresholds: a tool/API/model source within 60 days and a method within 2 years
of 2026-12-12; proven math any age, named and not counted in the dated tally.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds only
`study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY note lives
on this, the row's only file, as the landed study rows do
(`studies/git49-throughput-landing-1212.md:12-15`, read 2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit git49's own landed row t_261212015040e99078 (LANDED
  2026-12-12T02:13:31Z, brief clock): full note chain filed -> claim -> READY
  -> commit -> LANDED with timestamps, READY -> LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources and a ranked fleet lesson. One new study
  file only; cite row ids and note timestamps; state freeze times; invent
  nothing; verify squash equivalence myself, do not assume it.
- **BEST**: The landed commit is in this clone's history (E2), so the git legs
  are measured, not relayed; the hub legs (claim, READY, LANDED note) are not
  in the clone (`notes_of` drops note `at` epochs, E8), so they are reported
  as Tier B values or explicit brackets. This wave adds one measured wrinkle
  the predecessor wave (2026-12-12T01:42Z) did not show: the commit -> LANDED
  lag steps down ~12 s mid-wave across a single 17 s git-side pause (E9, F3).
- **DATA**: Brief clocks (B): LANDED 2026-12-12T02:13:31Z for this row, wave
  flips 2026-12-12T02:12:49Z-02:13:47Z (25 rows), zero-seat census
  2026-12-12T02:24:04Z, 30 READY rows still awaiting verdicts at freeze. Git
  clocks (G): commit `9b686e2a19b7` (committer 2026-12-12T02:10:13Z, parent
  `8722803c43eb`), full 25-commit chain replay `73d19559f212..02e686ebcb7e`
  at HEAD `a6c08562fa2b`. Code (C): `burst/supervisor.py:101-105`,
  `superleader/land_gate.py:110-159`, read 2026-12-12. No board export with
  this row's SEEN/BURST/READY note timestamps is in this checkout: those legs
  are brackets, never point values.
- **PLAN**: (1) stand-down check: slug absent from `studies/` (brief CHECK red
  first: grep exit 2, measured 2026-12-12), so write it; (2) verify the landed
  commit by `git show`, parent/child chain, blob identity and ancestry, and
  replay the whole 25-commit wave against the 24 brief seconds; (3) compute
  every leg with stdlib `datetime`; (4) rank fleet lessons, first = do first;
  (5) run the brief CHECK, the freshness tool, and the suite.
- **DONE-10/10**: evidence table (row id + at-time + provenance per leg);
  READY -> LANDED stated as a bracket with the provable commit -> LANDED leg
  measured; first-try verdict evidenced; >=5 dated sources inventoried;
  ranked conclusion with winner and first executable step; CHECK output
  measured, not claimed; `git status` shows only this one studies file.

## Question

git49's fill21 study row `t_261212015040e99078` (`git49-throughput-landing-1212`)
landed in the burst_lander wave of 2026-12-12T02:12:49Z-02:13:47Z: 25 rows
flipped LANDED (brief clock), zeroing the twenty-four seats named in the
allocation. What does git49's own chain measure — legs, latency, first-try or
retry — and what does its position inside that wave add to the lead's landing
rules?

## Evidence table

| # | Evidence | Row / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed, from row-id digits `261212015040` parsed YYMMDDHHMMSS (encoding validated in `tests/test_dispatch_order_effects_1210.py:158`, read 2026-12-12) | t_261212015040e99078 | 2026-12-12T01:50:40Z | G (encoding) | filing instant; left bracket for claim and READY |
| E2 | Landed commit `9b686e2a19b77e73dee70210bd85f19230a26801`, subject "SL-GOAL study git49-throughput-landing-1212 [fill21] (burst agent git49, row t_261212015040e99078)", adds `studies/git49-throughput-landing-1212.md` only (254 insertions, 1 file); author time equals committer time | subject row | 2026-12-12T02:10:13Z (`2026-12-11T21:10:13-05:00` in git) | G (`git show`, `git diff-tree` this run) | commit instant; the landed output is the predecessor throughput study itself |
| E3 | Squash equivalence, verified not assumed: commit resolves in this clone, is an ancestor of HEAD `a6c08562fa2b` (`git merge-base --is-ancestor` exits 0), its parent is `8722803c43eb` (git46, E5) and its child is `9bea0b464db5` (git20); blob `da21bd79f310` of the landed file at this commit equals the blob at HEAD exactly, and `git log --all -- <file>` shows only this one commit | subject row | measured 2026-12-12 | G | the landed content on main is byte-identical to the landed commit's content; no later edit in this clone |
| E4 | LANDED note for the subject row ("LANDED ... by burst_lander", engine note text per brief; the brief allocation names no sha for this row) | subject row | 2026-12-12T02:13:31Z | B (fill24 allocation, git49 line) | commit -> LANDED leg = 198 s (D); 18th of the 24 enumerated flips, 19th of 25 git-side (E10) |
| E5 | Parent commit `8722803c43eb2979fd4d040e492867ac7122b82a` (git46, row t_26121201333145ff32), brief LANDED 2026-12-12T02:13:29Z | git46 row | commit 2026-12-12T02:10:11Z; LANDED 2026-12-12T02:13:29Z | G commit; B LANDED | git49 sits 2 s behind git46 on both clocks |
| E6 | First-try evidence: exactly one commit in `git log --all --grep=t_261212015040e99078` (E2/E3); the brief names FIX -> round-2 recoveries only for git14 and git41 in this wave, not git49 | subject row | measured 2026-12-12; brief 2026-12-12 | G + B | no FIX round evidenced for this row: first-try landing (the absence claim is Tier B + git grep) |
| E7 | The 25th wave commit is git2's SL-PLAN r28 `fcef317fe36b` (row t_261212015250a40174), sitting between git14 and git47 on the git clock; the brief enumerates 24 LANDED seconds and gives git2 none | git2 row | commit 2026-12-12T02:09:23Z; hub second NIC | G commit; B absence | full-wave position counts differ by clock basis (E10); git2's hub second is never invented here |
| E8 | Claim/SEEN/READY note instants for this row are absent from this checkout: board events carry `at` epochs but `notes_of` keeps only `by`+`note` and drops `at` | `burst/supervisor.py:101-105` | code read 2026-12-12 | C | READY -> LANDED cannot be a point value here; bracket only (see Stage table) |
| E9 | Wave replay: `git rev-list --count 73d19559f212..02e686ebcb7e` = 25 commits (G); git span 2026-12-12T02:09:18Z-02:10:27Z = 69 s; brief hub span 02:12:49Z-02:13:47Z = 58 s; per-row commit -> LANDED lags form two clusters, 209-212 s (positions 1-12 git-side) and 197-200 s (13-25 git-side), stepping down across one 17 s git gap; git order and brief order agree on all 24 enumerated rows | 25 rows, table below | 2026-12-12 | G shas/times; B LANDED clocks; D lags | the wave is one ordered batch on both clocks with a near-uniform lag inside each sub-batch |
| E10 | Census: this seat at zero open goals after the wave (OPEN=0 for all 24 allocated seats) | git49 seat | 2026-12-12T02:24:04Z | B (fill24 brief, leader probe) | LANDED -> census leg = 633 s (D); this fill24 row is the refill |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E10)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T01:50:40Z -> unknown, inside [filed, commit] | provable bracket 0-1173 s | D (E1/E2/E8) |
| claim -> commit (work leg) | unknown -> 2026-12-12T02:10:13Z | provable bracket 0-1173 s, sharing the same 1173 s with the leg above | D (E1/E2/E8) |
| filed -> commit | 2026-12-12T01:50:40Z -> 2026-12-12T02:10:13Z | **1173 s = 19m33s** | D (E1/E2) |
| READY -> LANDED | READY unknown, inside (commit, LANDED] (a READY note carries the branch/sha, so it follows the commit it names) | provable bracket 0-198 s | D (E2/E4/E8) |
| commit -> LANDED | 2026-12-12T02:10:13Z -> 2026-12-12T02:13:31Z | **198 s = 3m18s** | D (E2/E4) |
| **filed -> LANDED (total)** | 2026-12-12T01:50:40Z -> 2026-12-12T02:13:31Z | **1371 s = 22m51s** | D (E1/E4) |
| LANDED -> zero-seat census | 2026-12-12T02:13:31Z -> 2026-12-12T02:24:04Z | 633 s = 10m33s | D (E4/E10) |

85.6% of this row's filed -> LANDED life is pre-commit (1173/1371 s, D); the
provable post-commit leg is 198 s, and READY -> LANDED is at most that. Any
split of the 1173 s between queue-wait and work is unknowable from this
checkout (E8) and none is picked here.

## Cohort table: the 25-commit wave (git replay + brief LANDED clocks, 2026-12-12)

| Pos (git) | Seat | Commit (git, UTC) | LANDED (brief, UTC) | Lag (s) |
|---|---|---|---|---|
| 1 | git42 | 02:09:18Z | 02:12:49Z | 211 |
| 2 | git14 | 02:09:21Z | 02:12:51Z | 210 |
| 3 | git2 | 02:09:23Z | NIC | NIC |
| 4 | git47 | 02:09:26Z | 02:12:55Z | 209 |
| 5 | git37 | 02:09:28Z | 02:12:58Z | 210 |
| 6 | git35 | 02:09:30Z | 02:13:00Z | 210 |
| 7 | git41 | 02:09:31Z | 02:13:02Z | 211 |
| 8 | git11 | 02:09:33Z | 02:13:04Z | 211 |
| 9 | git48 | 02:09:35Z | 02:13:07Z | 212 |
| 10 | git16 | 02:09:38Z | 02:13:10Z | 212 |
| 11 | git33 | 02:09:40Z | 02:13:12Z | 212 |
| 12 | git44 | 02:09:42Z | 02:13:14Z | 212 |
| 13 | git18 | 02:09:59Z | 02:13:17Z | 198 |
| 14 | git45 | 02:10:02Z | 02:13:20Z | 198 |
| 15 | git17 | 02:10:04Z | 02:13:22Z | 198 |
| 16 | git43 | 02:10:06Z | 02:13:24Z | 198 |
| 17 | git36 | 02:10:09Z | 02:13:26Z | 197 |
| 18 | git46 | 02:10:11Z | 02:13:29Z | 198 |
| **19** | **git49 (subject)** | **02:10:13Z** | **02:13:31Z** | **198** |
| 20 | git20 | 02:10:15Z | 02:13:33Z | 198 |
| 21 | git50 | 02:10:18Z | 02:13:35Z | 197 |
| 22 | git7 | 02:10:20Z | 02:13:38Z | 198 |
| 23 | git34 | 02:10:22Z | 02:13:40Z | 198 |
| 24 | git38 | 02:10:24Z | 02:13:42Z | 198 |
| 25 | git32 | 02:10:27Z | 02:13:47Z | 200 |

Wave arithmetic (D, 2026-12-12): git span 69 s (25 commits = 21.74/min
git-side), hub span 58 s (25 flips per brief = 25.86/min hub-side; the 24
enumerated seconds span the same 58 s). Git gaps are 1-3 s (median 2 s)
except one 17 s gap between git44 (pos 12) and git18 (pos 13); hub gaps are
2-3 s (median 2 s) with no pause. Lags: 209-212 s for positions 1-12
git-side (git2 NIC), 197-200 s for positions 13-25 — the ~12 s step lands
exactly on the 17 s git gap (E9). Order is identical on both clocks for all
24 enumerated rows (24/24 positions agree, E9).

## Findings

**F1 - First-try, mid-wave.** One commit naming this row (E2/E6), no FIX
round evidenced, position 19/25 git-side and 18/24 enumerated hub-side (E9,
cohort table). git49's landing measures the batch's second sub-batch head
region: the step-down from the 209-212 s cluster to the 197-200 s cluster
already happened six positions earlier (pos 13), so git49's 198 s lag is the
second cluster's norm, not an outlier.

**F2 - READY -> LANDED is bounded at 198 s and is a batch offset, not service.**
The provable legs are commit -> LANDED = 198 s here and 197-212 s across the
wave (E9): a near-constant stamp lag inside each sub-batch, not per-row
service time. READY -> LANDED inherits the bracket 0-198 s (Stage table).
Quoting the 2 s median git gap as "landing latency" would understate the
hub-visible wait by ~196 s.

**F3 - The lag is bimodal; the step sits on a git-side pause.** Lags hold
209-212 s through pos 12, then 197-200 s from pos 13 (E9). The git clock
shows one 17 s gap (git44 -> git18) where every other gap is 1-3 s; the hub
clock shows no pause (3 s gap there). Cause labelling: the step and the gap
are measured (E9); any mechanism (lander batch split, two apply passes) is a
ranked hypothesis fitting the numbers, not asserted fact. A single median
lag (199 s, D) would hide the step entirely.

**F4 - Both clocks agree on order, disagree on shape.** Order matches 24/24
(E9), but spans differ: 69 s git vs 58 s hub, the difference being exactly
the pos-12/13 git pause, which the hub flips smooth over. This wave is a
stamped copy of an already-sequenced git batch (~200 s later, F3) whose hub
stamps do not reproduce the one git-side pause — hub cadence is not git
cadence replayed.

**F5 - Pre-commit time dominates, but this wave's commit stamps are the
lander's.** Filed -> commit is 1173 s of 1371 s (85.6%, Stage table), yet the
commit stamps sit 1-3 s apart across 25 different seats — builders do not
commit in 2 s lockstep, so the git committer clock here reads as the lander's
apply pace (hypothesis, F4), and filed -> commit must not be read as builder
work time for wave rows.

**F6 - The seat emptied and refilled by census.** LANDED 02:13:31Z (B) to
zero-open census 02:24:04Z (B) is 633 s (E10); this fill24 study is the
refill row. At freeze the brief also reports 30 READY rows still awaiting
verdicts and lists git15's PAUSED/FIX row as evidence-only (B) — neither is
touched by this study.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill24 row brief t_2612120224528a2980: git49 allocation (done 02:13:31Z), 25-flip wave 02:12:49Z-02:13:47Z, FIX recoveries for git14/git41, census 02:24:04Z | 2026-12-12 | data (board relay), 0d | E4, E6, E9 hub clocks, E10 |
| S2 | Commit `9b686e2a19b77e73dee70210bd85f19230a26801` (subject row), 1 file 254 insertions, parent `8722803c43eb` | 2026-12-12T02:10:13Z | tool/git, 0d | E2, E3, stage legs |
| S3 | Wave replay: `git rev-list 73d19559f212..02e686ebcb7e` = 25 commits at HEAD `a6c08562fa2b`, order/gaps/lags recomputed this run | 2026-12-12 | tool/git, 0d | E7, E9, cohort table, F3/F4 |
| S4 | `studies/git49-throughput-landing-1212.md` (the landed subject file): predecessor wave lags 177-182 s, both-clocks method, `notes_of` bracket | 2026-12-12 | tool/study, 0d | E2 subject identity, F2/F5 framing |
| S5 | `superleader/land_gate.py:110-159` (`decide()`: newest READY decides; SEEN-in-window, no later FIX, sha prefix-match; committer 2026-12-09) | 2026-12-09 | tool/code, 3d | E8-adjacent gate legs, R1 |
| S6 | `burst/supervisor.py:101-105` (`notes_of` drops `at`); committer 2026-12-10 | 2026-12-10 | tool/code, 2d | E8, R1 |
| S7 | `tests/test_dispatch_order_effects_1210.py:158` (row-id YYMMDDHHMMSS encoding); committer 2026-12-10 | 2026-12-10 | tool/test, 2d | E1 filing instant |
| S8 | `studies/git37-wave25-landing-1212.md` (git37: tier grading, pair-by-row-id rule, enumerated-position discipline) | 2026-12-12 | method/study, 0d | evidence format, E7/E10 framing |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule); committer 2026-12-10 | 2026-12-10 | tool, 2d | dated tally below |

Dated tally: S1-S9 = 9 dated sources, all within the 60-day tool/data class.
Proven math (not counted): duration arithmetic, span/gap/lag ratios (any age).
Nearest predecessors and the gap each leaves: S4 prices the 2026-12-12T01:42Z
23-wave to its freeze but predates this wave and reports one lag cluster;
S8 grades one subject row's gate legs at 2026-12-12T01:27Z but not a 25-wave
replay. Neither reconstructs this row's landing inside the
2026-12-12T02:12Z flush with the lag step measured — that is this file's
contribution (Stage + Cohort tables, 2026-12-12).

## Ranked fleet lessons (first = do first)

1. **R1 - Publish READY and claim clocks beside done_at.** Export `claimed_at`
   and note `at` epochs (`burst/supervisor.py:101-105` drops them, E8) so
   READY -> LANDED becomes a measurement instead of the 0-198 s bracket above.
   Winner: highest information per cost; the board already writes the epochs.
2. **R2 - Quote (n, git span, hub span, lag range) together, always.** This
   wave: n=25, 69 s git span, 58 s hub span, lags 197-212 s in two clusters
   (E9). A lone "25.86/min" hides which clock ran; a lone median lag (199 s,
   D) hides the sub-batch step at pos 13 (F3). Four numbers, no exceptions.
3. **R3 - State enumerated vs full-wave position separately.** git49 is 18th
   of 24 enumerated hub seconds and 19th of 25 git commits (E7/E9); the 25th
   row (git2) is in the git chain but absent from the allocation. Writing
   "18th of 25" would invent git2's hub second.
4. **R4 - Read burst-wave committer gaps as lander apply pace, not builder
   pace.** 25 seats cannot commit 2 s apart (F5); the one 17 s gap is the
   exception that proves the stamps are the lander's batching, and
   filed -> commit for wave rows is pickup+work+queue smeared into lander
   stamps — replays must say so.
5. **R5 - Refill on the LANDED clock.** Seat free at 02:13:31Z, zero at the
   02:24:04Z census (633 s, E10/F6). Assign the refill when the LANDED note
   posts; census-time refills price minutes of idle fleet per seat.

First executable step: **R1** as one plumbing row — done lists carry
`claimed_at` + note `at` epochs; `notes_of` keeps `at`
(`burst/supervisor.py:101-105`, read 2026-12-12).

## What would refute this study

Any replay of this clone showing (a) `9b686e2a19b7` not an ancestor of HEAD
`a6c08562fa2b` or its parent not `8722803c43eb`, (b) the 25-commit chain
`73d19559f212..02e686ebcb7e` with a different count, order, or the git2
commit `fcef317fe36b` elsewhere, (c) a measured READY timestamp for
t_261212015040e99078 outside (02:10:13Z, 02:13:31Z], or (d) a git49 FIX note
for this row — each kills the leg it touches; (b) also kills F3/F4.

## Risks and open questions

- Hub clocks (E4, E10, cohort LANDED column) are Tier B: no in-tree artifact
  carries them. If the hub clock differed, lags move together; every git leg
  (1173 s filed -> commit, 69 s span, 2 s median gaps) is unaffected.
- The lag step mechanism (F3) and apply-pace reading (F5) are ranked
  hypotheses fitting measured spacings, not evidenced causes; the clone holds
  no lander run log for this wave.
- git2's hub LANDED second is NIC (E7); if it later surfaces outside
  (02:12:51Z, 02:12:55Z], the order-agreement claim (E9) needs re-grading.
- READY -> LANDED stays a 0-198 s bracket until R1 lands; nothing in this
  checkout settles it retrospectively.

## Row handoff note

One file only: studies/git49-wave25-landing-1212.md (this file). No code
changed. Subject row t_261212015040e99078 landed as commit
9b686e2a19b77e73dee70210bd85f19230a26801 at 2026-12-12T02:10:13Z (G), LANDED
note 2026-12-12T02:13:31Z (B), 19th of 25 git-side / 18th of 24 enumerated,
first-try. Follow-up that decides the READY leg is R1 (export `claimed_at` +
note `at`).

## FILES

- studies/git49-wave25-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave25-landing-1212.md`
  returned **57** dated lines (threshold: at least 5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/git49-wave25-landing-1212.md`
  returned exit 0: `dated=17 oldest=2026-12-09 reference=2026-12-12`
  (measured 2026-12-12).
- `python3 -m pytest -q`: see the row's RESULT line for the measured pass
  count (whole suite, run fresh 2026-12-12; this study-only file adds no code).
- `git status --porcelain` shows this study file as the only addition by this
  row (a pre-existing harness edit to opencode.json was present at row start
  and restored, not committed, measured 2026-12-12).
