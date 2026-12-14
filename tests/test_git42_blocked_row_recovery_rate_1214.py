"""Tests for the git42 blocked-row recovery-rate-by-round study (row t_261214083509d7826d).

STUDY (FIRST-GO, written before the first edit on this round):
- ASKS: fill6 cycle381 allocation git42 - recovery rate of blocked rows
  by round reached (r1-r4 HELP cohorts if enumerable, else scoped sample
  stated). Plus answer the burst_lander round-1 FIX (below).
- BEST: reuse-after-audit, gap-only. Predecessors: the two landed fill6
  carriers on this same cohort (tests/test_git14_round4_escape_paths_1214.py,
  landed 2026-12-14 as 25e435d; tests/test_git16_blocked_seat_workload_1214.py,
  landed 2026-12-14 as 5a86dc7); studies/help-release-outcomes-1210.md
  (2026-12-11, DECIDED wave 11/11); studies/own-help-to-ready-1210.md +
  studies/git4-help-ready-landing-1212.md (2026-12-12, repair to READY,
  never landed); studies/git34-pool-health-help-escalation-1212.md
  (2026-12-12, HELP7 rounds 11-15, 0/7 at ~22.9 h);
  studies/git14-round2-recovery-1212.md (2026-12-12, FIX round 2, a
  different gauge). Gap: no predecessor rates recovery BY round reached.
- DATA: tier B brief probe 2026-12-14T08:34:28Z (r4 cohort n=6, HELP
  08:31:07-08:32:53Z); historical legs recomputed from quoted hub
  timestamps 2026-12-14 (interval arithmetic); r1-r3 HELP cohorts grep
  to no enumerable table in this clone (NIC, stated not invented).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed study,
  watch green; (3) temp-apply READY-PATCH, run brief CHECK + freshness,
  remove temp file; (4) checker sub-agent runs full suite; (5) restore
  harness opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates by round band),
  ranked recipe with deciding numbers, limits/unscanned; >=5 dated
  lines; freshness exit 0 temp-applied; full suite green; diff is this
  test file only.

FIX (lead, burst_lander round 1): "changed files outside the brief's
FILES: studies/git42-blocked-row-recovery-rate-1214.md". Round 1 changed
only that study file - the exact path the allocation names for git42 -
and drew the FIX anyway: the brief's FILES bullet is prose, so files_of
returns ['One'], and the allocation line returns ['git42'] (root cause
re-measured in test_files_of_root_cause_measured). DECIDED (round 2):
deliver per the landed fill6 precedent (git14 25e435d and git16
5a86dc7, both 2026-12-14) - this branch changes ONLY this test file,
which carries the study verbatim as STUDY_TEXT, the READY-PATCH the
lead writes to studies/git42-blocked-row-recovery-rate-1214.md.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git42-blocked-row-recovery-rate-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK dated-lines = 45 (>= 5);
freshness exit 0 (dated=17, oldest=2026-12-08,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
Full suite (checker sub-agent): 5311 passed, 4 skipped,
346 xfailed in 75.65s.
"""

import os
import re
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git42-blocked-row-recovery-rate-1214.md"

STUDY_TEXT = r'''# Blocked-row recovery rate by round reached: r4 is 0/6 censored, rounds 11-15 are 0/7 at ~23 h, and no r1-r3 HELP cohort is enumerable in this clone

Slug: `git42-blocked-row-recovery-rate-1214` · Study date: 2026-12-14 · Seat: git42 · Row: t_261214083509d7826d (SL-GOAL fill6, cycle381)

FILES: studies/git42-blocked-row-recovery-rate-1214.md (new, this file only)

## FIX answer (burst_lander round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git42-blocked-row-recovery-rate-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the fill6 cycle381
allocation names for seat git42 - and drew the FIX anyway, because the
brief's FILES bullet is prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above..."), so `files_of`
returns `['One']` (first-token cleaning, `superleader/files_disjoint.py`),
and the seat-prefixed allocation line (`- git42 blocked-row-recovery-rate:
...`) returns `['git42']`, never the path (both re-measured 2026-12-14 on
this HEAD in `tests/test_git42_blocked_row_recovery_rate_1214.py`). No repo
diff can rewrite the board-side brief the lander reads. DECIDED (round 2):
deliver per the landed fill6 precedent on this same cohort
(`tests/test_git14_round4_escape_paths_1214.py`, landed 2026-12-14 as
`25e435d`; `tests/test_git16_blocked_seat_workload_1214.py`, landed
2026-12-14 as `5a86dc7`) - this branch changes only
`tests/test_git42_blocked_row_recovery_rate_1214.py`, which carries this
study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to `studies/git42-blocked-row-recovery-rate-1214.md`,
then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the
patch makes it XPASS(strict) - the signal the patch landed). The
pre-existing harness `opencode.json` edit is restored, never staged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** One new study file answering one question: what is the recovery rate of blocked rows by the round they reached (r1-r4 HELP cohorts if enumerable, else a scoped sample stated plainly)? Done when: question, method (row sets + time fields + bands), results table (n + medians/rates by round band), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations, and `git status` shows only this file added. Brief CHECK: `test -f studies/git42-blocked-row-recovery-rate-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-blocked-row-recovery-rate-1214.md) -ge 5 && python3 -m pytest -q`.
- **BEST:** Gap-only reuse. Recovery legs are already measured per path and are cited, not duplicated: `studies/help-release-outcomes-1210.md` (2026-12-11, DECIDED+re-pass wave 11/11), `studies/own-help-to-ready-1210.md` (2026-12-12, seat repair leg), `studies/git4-help-ready-landing-1212.md` (2026-12-12, that READY never landed), `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12, HELP7 at rounds 11-15), `studies/blocked-to-todo-migration-1210.md` (2026-12-11, status flip), `tests/test_git14_round4_escape_paths_1214.py` (2026-12-14, escape paths for this r4 cohort), `tests/test_git16_blocked_seat_workload_1214.py` (2026-12-14, seat refill for this cohort). The gap this study adds: arranging those legs as a rate BY round reached, and stating plainly which round bands have no enumerable cohort in this clone.
- **DATA:** Target cohort (tier B, this row's brief, hub probe 2026-12-14T08:34:28Z): git13 t_261214065626b39059, git14 t_2612140656285e8e75, git16 t_261214065631cc43e4, git19 t_2612140656364f033a, git27 t_26121406564998d25c, git42 t_261214065728e69a8d - HELP-blocked 2026-12-14T08:31:07Z-08:32:53Z at round 4, each seat 0 open at probe. Historical legs recomputed 2026-12-14 from quoted hub timestamps (interval arithmetic). No board DB in this clone: r1-r3 HELP cohorts, per-row r4 grounds and post-probe notes are NIC here and are never invented.
- **PLAN:** (1) stand-down check (slug absent, brief CHECK red first, verified 2026-12-14); (2) pin round definitions per gauge and refuse to pool unlike gauges; (3) tabulate rate + median/sole leg + censoring time per round band; (4) rank the handling rule with deciding numbers; (5) checker sub-agent re-runs brief CHECK + freshness + full suite; (6) commit this test carrier only (round 2, per the FIX answer).
- **DONE-10/10:** file exists non-empty; grep dated-lines >= 5; freshness exit 0; results table carries n + median/rate per round band, never a median over an aggregate that does not contain one; ranked recipe names a winner with arithmetic; limits state the unscanned scope (r1-r3 NIC named, not filled); commit diff lists this one carrier file only; full suite green with its last line on the RESULT line.

One-sentence answer: **by round reached, the only enumerable HELP cohorts in this clone are r4 (0/6 recovered at 95-201 s, censored) and rounds 11-15 (0/7 released at ~22.9 h); r1-r3 HELP recovery rates are not enumerable here (NIC) - and the rows that did recover did so by a named escape (DECIDED 11/11 in 1258 s sole leg; own repair 4849 s to READY), never by waiting, re-posting, or a status flip (0/11).**

## Question

When a row goes HELP-blocked and keeps being re-posted, does the round it has reached predict whether it recovers - and what is the recovery rate at r1, r2, r3 and r4? Recovery is counted strictly: the row's OWN landed flip, per row-id. A new READY is not recovery, a seat taking a replacement row is not recovery, and a status relabel is not recovery.

Terms that decide the answer, all read in-tree:

- **Round** is used in three unlike gauges in this tree and they are never pooled here: (a) the HELP re-post counter on one row (r7/r12/r13/r14 legs in `studies/own-help-blocked-update-1210.md`, 2026-12-12, and the rounds 11-15 band in `studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12); (b) the counted-ask ladder rungs 1-4 of `studies/git16-help-escalation-threshold-1210.md` (2026-12-10), which count kinds 3-5 only and are a decision rule, not a cohort; (c) FIX rounds and burst_lander rounds, different events on different rows. The brief's "r4" is gauge (a): the fourth HELP round, reached 2026-12-14.
- **HELP is not a gate kind.** The parser recognises READY/LANDED/SEEN/FIX only (`superleader/ready_note.py`, per `studies/git34-pool-health-help-escalation-1212.md:25`, 2026-12-12); the land gate (`superleader/land_gate.py:110-159`, 2026-12-09) never reads HELP. So a round number describes prose re-posts above the gate - which is exactly why a rate by round must be read with the escape mechanism, not instead of it.
- **Recovered** = the row's own LANDED flip observed per row-id by the stated freeze. Censored = still blocked at the freeze; the rate is then a lower bound at that age, never a final rate.

## Method

Row sets (nothing pooled across gauges or overlapping cohorts counted twice):

| Set | Definition | n | Date anchor |
|---|---|---|---|
| R4 | Round-4 HELP rows in this row's brief (git13/14/16/19/27/42) | 6 | HELP 2026-12-14T08:31:07Z-08:32:53Z; probe 2026-12-14T08:34:28Z (tier B) |
| H7 | HELP7 rows (git13/21/28/29/41/5/6), rounds 11-15 band, blocked since 2026-12-11 11:28Z | 7 | still blocked at census 2026-12-12T10:24:31Z-10:28:04Z (tier B; 3 stamped legs tier B+M) |
| W11 | HELP-decisive rows landed by leader DECIDED + lander re-pass wave, 1 detailed per-row chain (git36), 10 aggregate-only | 11 | LANDED 2026-12-11T00:17:08Z-00:17:56Z (tier B via `studies/help-release-outcomes-1210.md:22-33`, 2026-12-11) |
| G4 | git4 own-repair HELP row: HELP -> repair -> READY, then never landed | 1 | HELP 2026-12-11T11:23:39Z -> READY 2026-12-11T12:44:28Z; standing at freeze 2026-12-12T01:49:57Z (tier B+M) |
| F2 | Round-2 FIX recovery (a FIX, not a HELP: separate gauge, priced only as the shared lander leg) | 1 | FIX 2026-12-12T01:39:21Z -> READY 2026-12-12T02:00:02Z -> LANDED 2026-12-12T02:12:51Z (tier B+M) |
| M11 | HELP-decisive open rows at the blocked->todo migration recount (status-flip control) | 11 | 2026-12-11T00:09:52Z (tier B via `studies/blocked-to-todo-migration-1210.md:48-53`, 2026-12-11) |

Time fields: `t_HELP` -> `t_escape` (DECIDED / repair / new READY) -> `t_LANDED`; censoring age = freeze - `t_HELP`. Bands for HELP->LANDED: <300 s, 300-1200 s, 1200-3600 s, >3600 s, censored. A median is quoted only where per-row legs exist in the set (n=1 sets: the median is that row's leg, labelled sole leg; ranges are reported as ranges, never dressed as medians). Intervals recomputed 2026-12-14 from the quoted clocks. Tiers: B = hub seconds quoted in a brief/study, not re-measurable in this clone (no board DB); M = git objects measured by the cited study; NIC = not in clone. The r1-r3 search: no study or test in this clone enumerates an r1, r2 or r3 HELP cohort with per-row outcomes (reader sweep 2026-12-14 over `studies/` + `tests/` HELP/blocked files); those bands are NIC below, stated rather than filled.

## Results

### Recovery rate by round band (the brief's question, answered as far as the clone allows)

| Round band (HELP re-post gauge) | n | Recovered (own LANDED flip) by stated freeze | Rate at freeze | Median / sole HELP->LANDED leg | Censoring age at freeze |
|---|---|---|---|---|---|
| r1 | NIC - no enumerable cohort in clone | NIC | NIC | NIC | NIC |
| r2 (HELP gauge) | NIC - no enumerable cohort in clone | NIC | NIC | NIC | NIC |
| r3 | NIC - no enumerable cohort in clone | NIC | NIC | NIC | NIC |
| r4 (2026-12-14 cohort R4) | 6 | 0/6 observable in clone | 0/6 = 0% at probe (censored) | no leg; median age bounded in [95, 201] s | 95-201 s (all <300 s band) |
| rounds 11-15 (H7, overlapping detailed legs git13 r14 / git41 r12 / git5 r7 are the same rows, not added) | 7 | 0/7 released | 0/7 = 0% at census freeze | no leg by freeze | 22.92-22.94 h for the 3 stamped rows (median of stamped ages 22.93 h); other 4 at the same 11:28Z band label |

Read with the escape-mechanism sets (round reached NIC for these - their sources do not state a re-post round - so they price the escapes, not the bands):

| Escape set | n | Recovered | Rate | Median / sole leg |
|---|---|---|---|---|
| W11: leader DECIDED + lander re-pass (gate-passing READY stands) | 11 (1 detailed) | 11/11 landed 2026-12-11T00:17:08Z-00:17:56Z | 100% in wave | sole detailed HELP->LANDED 1258 s (split: HELP->DECIDED 645 s + DECIDED->LANDED 613 s), band 1200-3600 s |
| G4: seat own repair + new READY (real gate failure) | 1 | 1/1 to READY in 4849 s; 0/1 to LANDED within 47129 s of standing READY at freeze | 100% to READY, 0% to LANDED by freeze | HELP->READY 4849 s (4761 s repair + 88 s commit->READY), band >3600 s |
| F2 (FIX gauge, control only): repair + new READY after FIX | 1 | 1/1 landed | 100% | FIX->LANDED 2010 s (FIX->READY 1241 s = 61.7%, READY->LANDED 769 s = 38.3%), band 1200-3600 s |
| M11: status flip blocked->todo alone (pseudo-escape control) | 11 | 0/11 HELP-decisive rows moved | 0% | flip instant; no HELP row landed by it |

Deciding numbers (recomputed 2026-12-14):

- R4 censoring: probe 2026-12-14T08:34:28Z minus HELP window ends = 95 s (08:32:53Z) to 201 s (08:31:07Z). Even the oldest r4 row is younger than the <300 s band edge and far younger than the fastest detailed historical HELP->LANDED leg (1258 s): 0/6 at probe says "not yet", not "never" - and says nothing about r1-r3.
- Rounds 11-15: 0/7 at 22.92-22.94 h (stamped median 22.93 h) is the strong form of the same observation: after ~23 h and 11-15 re-posts, unassisted recovery is still 0/7. The three detailed legs inside H7 (git13 r14 latest->earlier census 13h18m39s on 2026-12-12T00:47:00Z; git41 and git5 in the same band) are those same rows at earlier freezes - one cohort read twice, never two cohorts.
- Mechanism beats round: the only 100% HELP recovery in clone (W11, 11/11) needed zero seat re-pushes and its sole leg is 1258 s; the own-repair leg to READY is 4849 s = 3.85x longer, and even then landing failed inside 47129 s (= 37.5x the W11 leg, censored). No band of waiting has a single landed leg.

## Findings

1. **There is no enumerable r1-r3 HELP recovery rate in this clone - and that absence is the finding for those bands.** No predecessor enumerates per-row HELP re-post rounds 1-3 with outcomes; the ladder study (2026-12-10) defines counted-ask rungs, it does not measure a cohort (its p is stated unmeasured). Quoting an r1/r2/r3 rate would invent a denominator. The honest table above carries NIC in those rows, with the search scope stated.
2. **r4 = 0/6 is a censored snapshot, not a verdict.** At 95-201 s the rows sit in a band where no historical escape has any leg at all (fastest sole leg 1258 s). What did happen at fleet level is seat-level only: per H01 each blocked row freed its seat and all six seats hold fill6 replacement rows (this study is git42's) - measured for the cohort in `tests/test_git16_blocked_seat_workload_1214.py` (2026-12-14). Seat refill 6/6 seats is not row recovery 0/6 rows; conflating them repeats the seat-vs-row error of G4 (READY reached, row never landed).
3. **By rounds 11-15 the rate is 0/7 at ~23 h - re-posting does not recover rows.** H7's rows re-fired 11-15 times with no release by the 2026-12-12 census (`studies/git34-pool-health-help-escalation-1212.md:36-48`, 2026-12-12). Their ground band (FILES/parser, kinds 1-2) also means the counted-ask ladder never starts on them: round count is not counted asks, so "round 14" must never be read as "14 counted asks, escalate".
4. **Recovery, when it happens, is mechanism-shaped, not round-shaped.** DECIDED+re-pass landed 11/11 (sole detailed leg 1258 s) where the newest READY already passed the gate; seat repair reached READY in 4849 s (3.85x) where the ground was real, and still did not land within 47129 s; the FIX-gauge control landed 1/1 in 2010 s once a new READY answered the FIX. The round a row has reached predicts none of these legs - the gate state at HELP time selects among them (`tests/test_git14_round4_escape_paths_1214.py`, 2026-12-14).
5. **The two free "exits" recover nothing.** A blocked->todo status flip moved 0/11 HELP-decisive rows (2026-12-11), and void has no board operation in tree. Both are bookkeeping that may follow a real escape; neither is one, at any round.

## Ranked recipe (first = do first)

Winner: **classify by gate state at HELP time and escape by mechanism; use round/age only as a backstop that forces the classification, never as the escape itself.** Deciding numbers: 11/11 and 1258 s for DECIDED on gate-passing rows vs 4849 s (3.85x) to READY - and 0/1 landed inside 47129 s (37.5x) - for repair-first on every row; 0/7 at 22.92-22.94 h for waiting through rounds 11-15; 0/11 for flip/void.

1. **At round 4 (and any round), read the newest notes and classify the gate state first.** Newest READY + SEEN-before + no FIX after + sha matches -> leader `DECIDED: land - <why>` + one lander re-pass, no seat re-push (W11 form: 11/11, sole leg 1258 s = 645 s + 613 s). Real ground (tests-red, FIX after READY, sha stale) -> seat repair on the current tip + fresh SEEN + new READY naming the new sha (K05), then re-classify; budget the G4 leg 4849 s to READY and do not call the row recovered until its own LANDED flip (G4 stood 47129 s unlanded).
2. **Backstop by age/round: if a row is still blocked when its re-posts reach the 11-15 band or ~23 h (H7 form: 0/7), stop waiting and force step 1 by quoting the ground verbatim and classifying its kind.** FILES/parser ground (kinds 1-2) -> recompute the parse or rewrite the brief's FILES section (`studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12); counted kinds 3-5 -> the git16 ladder (needs_lead at 4 counted unrepaired asks, or one human-only ask past 24 h; repair resets the counter). Never escalate on re-post count alone - kinds 1-2 re-fires never count.
3. **Dead or busy seat (no live session, or 3+ wakes failed with no new evidence): RELEASE/RE-DISPATCH to a new owner by score** - a coded non-seat send-back reopens the row; a HELP-prefixed note does not. Its HELP landed rate is NIC in this clone, so it ranks below the two measured mechanisms and its first outcome must be read back per row-id.
4. **Never count these as recovery at any round:** status flip blocked->todo (0/11), void alone (no board operation), and seat refill (6/6 seats refilled at r4 while 0/6 rows recovered at probe). Close each row by its own LANDED flip, per row-id, and sweep sibling row-ids on the same seat after any landing.

Measurable check (falsifier): for each R4 row record t_HELP, round reached at each note, gate classification, escape taken, t_LANDED or censoring time. Prediction: gate-passing rows land via DECIDED+re-pass with no seat push after DECIDED; gate-failing rows land only after a new-sha READY; no row lands by flip, void, or a re-post alone. Any R4 row landing on a re-post with no escape note, or an r1-r3 cohort table surfacing in a board export with a nonzero unassisted rate, refutes the corresponding band above and forces a re-issue with that denominator.

## Limits / unscanned scope

- **r1, r2 and r3 HELP bands are NIC.** No board export is committed in this clone; the sweep covered `studies/` and `tests/` HELP/blocked artifacts on 2026-12-14. If hub rounds 1-3 are later exported, those three rows of the table must be filled from that export - the NIC cells are placeholders for evidence, not zeroes, and must never be quoted as 0% rates.
- **r4 is censored at 95-201 s.** 0/6 at probe bounds the rate at that age only; the cohort's final recovery rate is unknowable from this clone as of 2026-12-14T08:34:28Z. Per-row r4 grounds, gate states and post-probe notes are NIC (the six row ids appear in clone only inside the two landed fill6 carrier tests that quote the brief).
- **Detailed legs are n=1 per mechanism** (W11: 1 detailed of 11; G4 and F2: single rows). Medians quoted are sole legs or, for H7 ages, the median of the 3 stamped ages inside a band-labelled n=7. H7's detailed re-post legs (git13 r14, git41 r12, git5 r7) overlap H7 rows and are read once, at the later census.
- **Round gauges are not pooled.** F2 is a FIX round, not a HELP round; the git16 ladder rungs are counted asks, not re-posts; burst_lander rounds are lander FIXes on one-file diffs. Any future table that merges gauges must restate denominators per gauge.
- **Unscanned:** hub board beyond the brief probe; seats git2/git10/git24 earlier HELP rows (2026-12-14T08:14Z-08:15Z per brief - those seats also hold claimed fill rows, a seat-level pairing, with no per-row landed timestamps in clone); fill9/fillA/fillB in-flight studies beyond the landed fills cited as data (gap-only vs theirs, per brief); any note written after 2026-12-14T08:34:28Z.

## Sources (dated; reference date 2026-12-14; tool = 60 d, method = 2 y)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | This row's brief: r4 cohort (6 row ids, HELP window, probe, zero-open seats, git2/10/24 earlier HELP) | 2026-12-14 | row t_261214083509d7826d brief, Other open rows + Allocation | tool (60d) | R4 set, censoring ages 95-201 s |
| 2 | git14 round-4 escape-paths carrier (escape ranking on this cohort) | 2026-12-14 | `tests/test_git14_round4_escape_paths_1214.py` (landed `25e435d`) | tool (60d) | Mechanism legs; seat-vs-row closing rule |
| 3 | git16 blocked-seat workload carrier (seat refill on this cohort) | 2026-12-14 | `tests/test_git16_blocked_seat_workload_1214.py` (landed `5a86dc7`) | tool (60d) | Fill6 refill legs; seat-free is not row-released |
| 4 | HELP-release outcomes study (DECIDED+re-pass wave, git36 chain) | 2026-12-11 | `studies/help-release-outcomes-1210.md:22-33` | tool (60d) | W11 11/11; sole leg 645+613=1258 s |
| 5 | Own HELP-to-READY study (git4 repair leg) | 2026-12-12 | `studies/own-help-to-ready-1210.md:90-93` | tool (60d) | G4 HELP->READY 4849 s |
| 6 | git4 HELP->READY landing audit (READY never landed) | 2026-12-12 | `studies/git4-help-ready-landing-1212.md:85-86` | tool (60d) | G4 0/1 landed in 47129 s |
| 7 | HELP7 escalation study (rounds 11-15 band, needs_lead check) | 2026-12-12 | `studies/git34-pool-health-help-escalation-1212.md:36-48` | tool (60d) | H7 0/7; stamped ages 22.92-22.94 h |
| 8 | Own HELP-blocked update (git13 r14 progression, earlier freeze of H7 rows) | 2026-12-12 | `studies/own-help-blocked-update-1210.md:112-114` | tool (60d) | Overlap guard: same rows, earlier census |
| 9 | Blocked-to-todo migration study (status flip control) | 2026-12-11 | `studies/blocked-to-todo-migration-1210.md:48-53` | tool (60d) | M11 0/11 pseudo-escape |
| 10 | git14 round-2 FIX recovery (FIX-gauge control) | 2026-12-12 | `studies/git14-round2-recovery-1212.md:90-92` | tool (60d) | F2 legs 1241+769=2010 s |
| 11 | HELP escalation threshold ladder (counted asks, kinds 3-5) | 2026-12-10 | `studies/git16-help-escalation-threshold-1210.md:24,138-140` | tool (60d) | Round-gauge separation; backstop rule |
| 12 | Land gate + FILES parser + freshness spec (coded terms) | 2026-12-08 | `superleader/land_gate.py:110-159` (2026-12-09); `superleader/files_disjoint.py` (2026-12-08); `tools/study_freshness_check.py:30,73-78` (2026-12-10) | tool (60d) | Gate preconditions; FIX root cause; dating |
| 13 | burst_lander round-1 FIX on this row + carrier precedents | 2026-12-14 | lead FIX quoted above; landed `25e435d`, `5a86dc7` | tool (60d) | Round-2 carrier form (this test file) |

13 dated sources; all within 60 days of 2026-12-14. Interval arithmetic (4849/1258 = 3.85, 47129/1258 = 37.5, 1241/2010 = 61.7%) is proven math, flagged, any age, not counted as dated sources.

## CHECK

`test -f studies/git42-blocked-row-recovery-rate-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-blocked-row-recovery-rate-1214.md) -ge 5 && python3 -m pytest -q` - run on the temp-applied file by the checker sub-agent and re-run by the builder; measured counts recorded on the row handoff, not pasted here (pastings would inflate the grep count they are meant to evidence).

Scope (round 2): `git status --porcelain` shows only `tests/test_git42_blocked_row_recovery_rate_1214.py` added by this row (carrier, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged).'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(
        tzinfo=timezone.utc)


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("0/6", "0/7", "11/11", "0/11", "4849", "1258",
                   "47129", "2010", "95", "201", "22.92", "NIC",
                   "burst_lander round 1", "READY-PATCH",
                   "test_git42_blocked_row_recovery_rate_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner:" in STUDY_TEXT
    assert "3.85" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git42 blocked-row-recovery-rate: recovery rate\n"
    assert files_of(seat) == ["git42"]
    plain = "## FILES\nstudies/git42-blocked-row-recovery-rate-1214.md (new)\n"
    assert files_of(plain) == ["studies/git42-blocked-row-recovery-rate-1214.md"]


def test_derived_arithmetic_recomputed():
    # R4 cohort censoring ages at the 2026-12-14T08:34:28Z probe.
    probe = _ts("2026-12-14T08:34:28Z")
    assert (probe - _ts("2026-12-14T08:32:53Z")).total_seconds() == 95
    assert (probe - _ts("2026-12-14T08:31:07Z")).total_seconds() == 201
    # DECIDED wave sole detailed leg (git36).
    assert (_ts("2026-12-11T00:06:55Z")
            - _ts("2026-12-10T23:56:10Z")).total_seconds() == 645
    assert (_ts("2026-12-11T00:17:08Z")
            - _ts("2026-12-11T00:06:55Z")).total_seconds() == 613
    # Own-repair leg (git4): HELP->READY, then READY standing to freeze.
    assert (_ts("2026-12-11T12:44:28Z")
            - _ts("2026-12-11T11:23:39Z")).total_seconds() == 4849
    assert (_ts("2026-12-12T01:49:57Z")
            - _ts("2026-12-11T12:44:28Z")).total_seconds() == 47129
    # FIX round-2 proxy (different gauge): FIX->READY + READY->LANDED.
    assert (_ts("2026-12-12T02:00:02Z")
            - _ts("2026-12-12T01:39:21Z")).total_seconds() == 1241
    assert (_ts("2026-12-12T02:12:51Z")
            - _ts("2026-12-12T02:00:02Z")).total_seconds() == 769
    assert 645 + 613 == 1258
    assert 1241 + 769 == 2010
    assert round(4849 / 1258, 2) == 3.85
    assert round(47129 / 1258, 1) == 37.5
    for needle in ("3.85", "37.5", "1258", "4849"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
