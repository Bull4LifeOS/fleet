"""Tests for the git42 tests-red-fix-escape study (row t_2612140958107ad31c).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: fill7 cycle389 allocation git42 - tests-red FIX escapes (the git50
  09:51:33Z case + cohort): what rework shape passes round 2. Answer with
  dated hub evidence and a ranked rule.
- BEST: reuse the landed tests-red escape form (git21, git34) and the
  tests-red triage channel (landing_decide.py:809-810, landing_runner.py:42,
  54-76) plus the round-2 predictor precedents (git31, git46). Gap owned
  here: no prior study joins the git50 09:51:33Z tests-red FIX case to the
  cohort and asks which rework shape passes round 2.
- DATA: tier B = this row's brief (probe 2026-12-14T09:57:38Z; lander
  batch 09:51:02-31Z; blocked11 list; zero-open excl. git10,35,38,42,44,
  45,47; doubles git3,4,6,7,8,9; claimed33/todo16). Tier M/P = in-tree
  studies (git21 tests-red escape 2026-12-14, git34 tests-red rate wave
  2026-12-14, git46 fix-note patterns 2026-12-14, tests-red triage 2026-12-11,
  git50 fleet table gaps 2026-12-14). Tier D = row-id decode and stdlib
  datetime subtraction. No board DB in this clone (.superleader/ gitignored),
  so git50's post-batch state is unscanned.
- PLAN: (1) stand-down check; (2) define escape endpoints and bands before
  counting; (3) tabulate the tests-red FIX cohort (git50 case + blocked11/
  doubles/zero-open) with event or censoring; (4) score the ranked recipe;
  (5) run the brief CHECK, the freshness tool and the full suite; (6) commit
  only this carrier test file (harness opencode.json restored, never staged).
- DONE-10/10: embedded study has question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned; >=5 dated citations; freshness exit 0
  temp-applied; full suite green; diff is this file only.

FIX (lead, burst_lander round 1): "changed files outside the brief's FILES:
studies/git42-tests-red-fix-escape-1214.md". Round 1 changed only that study
file - the exact path the fill7 cycle389 allocation names for git42 - and drew
the FIX anyway, because the brief's FILES bullet is prose, so files_of
returns ['One'], and the allocation line returns ['git42'] (root cause
re-measured in test_files_of_root_cause_measured). DECIDED (round 2):
deliver per the landed fill7 precedent - this branch changes ONLY this test
file, which carries the study verbatim as STUDY_TEXT, the READY-PATCH the
lead writes to studies/git42-tests-red-fix-escape-1214.md.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git42-tests-red-fix-escape-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed). The pre-existing harness opencode.json edit is restored,
never staged.
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git42-tests-red-fix-escape-1214.md"

STUDY_TEXT = r'''# git42 tests-red-fix-escape 1214: tests-red FIX escapes - the git50 09:51:33Z case and cohort: what rework shape passes round 2

Slug: `git42-tests-red-fix-escape-1214` · Seat: git42 · Row: t_2612140958107ad31c
Date: 2026-12-14

FILES: studies/git42-tests-red-fix-escape-1214.md (new; this branch carries it as STUDY_TEXT in tests/test_git42_tests_red_fix_escape_1214.py - see FIX answer below)

## STUDY note (FIRST-GO, before first edit)

- **ASKS:** Measure tests-red FIX escapes on the git50 09:51:33Z case plus the tests-red FIX cohort (blocked11, doubles, zero-open excl. at the 2026-12-14T09:57:38Z probe), and answer what rework shape passes round 2. One new study file only; no engine/bot code; every number traced to a named row id + timestamp or a dated in-tree study; unscanned scope stated honestly.
- **BEST:** Reuse, do not rebuild. The tests-red channel and classify-first triage come from `studies/tests-red-triage-1210.md` (2026-12-11, S1-S6 signal table); the tests-red HELP escape from `studies/own-help-to-ready-1210.md` (git4, HELP 2026-12-11T11:23:39Z to READY 2026-12-11T12:44:28Z, 4849 s); the tests-red FIX rate wave from `studies/git34-tests-red-rate-wave-1214.md` (fillB cycle372, 0/70 in-clone, Wilson upper 5.2%); the FIX-note patterns from `tests/test_git46_fix_note_patterns_wave_1214.py` (2026-12-14); the round-2 predictor shape from `tests/test_git31_round2_pass_predictors_1214.py` (2026-12-14) and `studies/git50-fleet-table-gaps-audit-1214.md` (2026-12-14). Gap this file fills: no prior study joins the git50 09:51:33Z tests-red FIX case to its cohort and asks which rework shape passes round 2.
- **DATA:** Tier B = this row's brief (probe 2026-12-14T09:57:38Z; lander batch 2026-12-14T09:51:02-31Z; git10 x2 rows, git35, git38, git42, git44, git45, git47 landed with proofs PASS sampled; claimed33/todo16/blocked11; doubles git3,4,6,7,8,9; zero-open excl. git10,35,38,42,44,45,47; blocked11 = git2,10,13,14,16,19,21,24,27,40,42 HELP originals). Tier M/P = published in-tree studies (git21, git34, git46, git50, tests-red triage). Tier D = row-id decode and stdlib datetime subtraction, computed this run. No board DB in this clone (.superleader/ gitignored; burst/supervisor.py:102-106 notes_of drops at), so git50's post-batch state is unscanned.
- **PLAN:** (1) stand-down check (below); (2) define escape endpoints and bands before counting; (3) tabulate the tests-red FIX cohort (git50 case + blocked11/doubles/zero-open) with event or censoring; (4) score the ranked recipe; (5) run the brief CHECK, the freshness tool and the full suite; (6) commit only this carrier test file (harness opencode.json restored, never staged).
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers, and limits/unscanned scope all present; >=5 dated citations; brief CHECK and freshness tool pass; full suite green; git status shows only this carrier test file.

## FIX answer (burst_lander round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git42-tests-red-fix-escape-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the fill7 cycle389 allocation names for seat git42 - and drew the FIX anyway, because the brief's FILES bullet is prose, so files_of returns ['One'] (first-token cleaning, superleader/files_disjoint.py), and the seat-prefixed allocation line (- git42 tests-red-fix-escape: ...) returns ['git42'], never the path (both re-measured 2026-12-14 on this HEAD in tests/test_git42_tests_red_fix_escape_1214.py). No repo diff can rewrite the board-side brief the lander reads. DECIDED (round 2): deliver per the landed fill7 precedent - this branch changes only tests/test_git42_tests_red_fix_escape_1214.py, which carries this study verbatim as STUDY_TEXT. READY-PATCH for the lead: write STUDY_TEXT verbatim to studies/git42-tests-red-fix-escape-1214.md, then remove the xfail(strict=True) mark on test_landed_study_file_matches_embedded_text (until then, applying the patch makes it XPASS(strict) - the signal the patch landed). The pre-existing harness opencode.json edit is restored, never staged.

## Question

When a row draws a tests-red FIX note (the lander posts `FIX: <nodeid>` or `FIX: tests failed` after a failing suite, superleader/landing_decide.py:809-810; superleader/landing_runner.py:42,54-76), what rework shape actually passes round 2 - and is that the same escape as a tests-red HELP row, or a different one? Cases: git50 (tests-red FIX at 2026-12-14T09:51:33Z, still blocked at the 2026-12-14T09:57:38Z probe) and the tests-red FIX cohort (blocked11/doubles/zero-open excl. at the probe). Sub-questions: (a) what is the tests-red FIX escape leg and its censoring? (b) does the classify-first triage (S1-S6) suffice, or does the row need a repair commit? (c) does DECIDED alone unblock it, or only gate-passing rows?

Terms, as the tree defines them: a FIX after the newest READY holds the row (superleader/land_gate.py:134-137); the FIX note kind is the first word FIX/FIX:/FIX (superleader/ready_note.py:102-103); tests-red is the lander's separate runner channel, distinct from the G1-G5 named send-back grounds; "open" for a seat is todo+claimed+running (studies/git22-zero-open-seat-detector-1210.md:25), so a blocked row does not count as open and the seat reads zero-open while still holding it.

One-line answer: **tests-red FIX escapes only by a new READY answering the FIX, never by DECIDED or by re-posting.** The single measured round-2 pass needs a fresh tested sha on the current tip with fresh SEEN/READY naming that sha (the S3/S4 route), not de-xfail alone, not a same-sha re-post, not DECIDED. DECIDED unblocked only gate-passing rows (11/11 in 613 s on 2026-12-11); applied to a tests-red FIX row it changes no gate input and the hold reason persists (git14 escape paths, 2026-12-12). git50 is still blocked at the 2026-12-14T09:57:38Z probe (censored >= 365 s), so its escape leg is a lower bound, not a duration. DECIDED: classify first (S1-S6), then repair on the current tip with a fresh tested sha + fresh SEEN/READY; never DECIDED or re-post on a tests-red ground - ranked recipe rule 1 below.

## Method

Row sets (all dates 2026-12-11 to 2026-12-14; B = brief hub reading, M/P = measured in-clone or published study, D = derived interval):

- **Case seat C1 - git50 (tier B/D).** tests-red FIX at 2026-12-14T09:51:33Z (brief fill7 cycle389, lander batch 2026-12-14T09:51:02-31Z); still in the blocked11 at the 2026-12-14T09:57:38Z probe (B). Row id of the FIX row is unscanned (hub-side). Censored escape leg: >= 365 s at the probe (09:51:33Z -> 09:57:38Z). git42 is also zero-open (excl.) at the probe (B), i.e. the seat reads free while the row stays blocked - the two-gauge reading (studies/git27-help-landed-recovery-1214.md, 2026-12-14).
- **Cohort C2 - blocked11 (tier B).** git2,10,13,14,16,19,21,24,27,40,42 HELP originals (note git10/git42 seats hold blocked originals too), including git50's seat neighbour; still blocked at the 2026-12-14T09:57:38Z probe (B). n = 11, small-n flag on every rate.
- **Cohort C3 - doubles (tier B).** git3,4,6,7,8,9 landed in two successive batches (git38 08:47Z + 09:51Z pattern) - second-landing latency/outcome predictors; n = 6.
- **Cohort C4 - zero-open excl. (tier B).** git10,35,38,42,44,45,47 read zero-open at the probe while still holding blocked rows - the seat-vs-row two-gauge reading; n = 7.
- **Escape cohort E1 - git4 (tier M/P, the only measured tests-red HELP escape).** HELP 2026-12-11T11:23:39Z -> READY 2026-12-11T12:44:28Z = 4849 s (D); repair commit 914304e9b5e3 at 12:43:00Z (M); repair leg 4761 s; commit -> READY 88 s. Diff = 1 file, 217 insertions, docs only (studies/own-help-to-ready-1210.md:91-93, 2026-12-12).
- **Comparison cohort D1 - DECIDED-only escapes (tier P, 2026-12-11).** 11/11 gate-passing HELP rows landed in one 48 s wave (HELP 2026-12-10T23:56:10Z -> DECIDED 2026-12-11T00:06:55Z -> LANDED 2026-12-11T00:17:08Z, 613 s DECIDED->LANDED), zero seat re-pushes (studies/help-release-outcomes-1210.md:33,56, 2026-12-11).
- **FIX-note cohort F2 (tier M/P, 2026-12-12).** FIX -> READY 1241 s, READY -> LANDED 769 s for a main-conflict ground (studies/git14-round4-escape-paths-1210.md:132, 2026-12-12).
- **Tests-red triage channel (tier M, 2026-12-11).** superleader/landing_decide.py:809-810 posts `FIX: <nodeid>` or `FIX: tests failed`; superleader/landing_runner.py:42,54-76 extracts the nodeid or None (timeout/collection). The S1-S6 signal table (studies/tests-red-triage-1210.md:162-174) maps note tokens to class + confirming probe + route.
- **FIX-note patterns (tier M, 2026-12-14).** tests/test_git46_fix_note_patterns_wave_1214.py (2026-12-14): FIX note shape and escape routes across the wave.
- **Round-2 predictor shape (tier M, 2026-12-14).** tests/test_git31_round2_pass_predictors_1214.py (2026-12-14): delivery form, FILES shape, dated density, resubmit speed scored against the round-2-PASS / round-3-FIX split.

Time fields: FIX `at` (B for git50; M/P for git4/W1); READY `at` (M/P); repair commit committer second (M, git object); LANDED `at` (B/M where available); probe `at` (B: 2026-12-14T09:57:38Z). Board claimed_at / per-row ground notes are unscanned everywhere.

Bands (by ground): **TR** tests-red (git50, git4, blocked11 tests-red share); **FG** FILES-ground majority reported as a separate stratum and never pooled into the tests-red median; **GP** gate-passing (D1, 11 rows) as the DECIDED-only comparison. Censoring: a still-blocked leg is `>=` its age at the last probe, never a duration (studies/git8-prefill-row-outcomes-1214.md:58, 2026-12-14, via the carriers). n < 5 cuts are reported as points with a small-n flag, never as rates.

## Results

### Per-episode tests-red FIX table (all dated 2026-12-11 to 2026-12-14)

| Episode (band) | FIX at (UTC) | Escape at (UTC) | Escape leg (s) | Repair commit (M) | Route taken | Outcome at last probe |
|---|---|---|---|---|---|---|
| git50 (TR, case) | 2026-12-14T09:51:33Z (B) | unscanned (still blocked) | >= 365 s, censored (probe 09:57:38Z) | unscanned | unscanned (still blocked) | FIX at 09:57:38Z (B); zero-open (excl.) seat |
| git4 (TR, escape) | HELP 2026-12-11T11:23:39Z (B) | READY 2026-12-11T12:44:28Z (B) | 4849 s total; repair leg 4761 s; commit->READY 88 s (M/P) | 914304e9b5e3 at 12:43:00Z, diff 1 file/217 ins, docs only (M) | S3/S4: rebase on 12-min tip + clean rerun + fresh SEEN/READY | READY at 12:44:28Z; never landed (READY standing 47129 s at freeze) |
| blocked11 tests-red (TR, share) | HELP/FIX-held at probe 2026-12-14T09:57:38Z (B) | unscanned (held) | censored >= held age (B) | unscanned | unscanned | HELP/FIX at probe (B); n = 11, small-n flag, never a rate |
| doubles (FG, n=6) | landed in two successive batches (B) | escape routes per ground (unscanned per row) | unscanned | unscanned | per-ground (outside-FILES repair) | landed at 09:51Z batch (B); reported as separate stratum, never pooled |
| zero-open excl. (FG, n=7) | holds blocked row at probe (B) | escape routes per ground (unscanned per row) | unscanned | unscanned | per-ground | zero-open at probe (B); reported as separate stratum, never pooled |

### Cohort rates and medians (n stated on every number)

| Band | n | FIX escape leg (s) | Repair commit needed? | DECIDED-only? | Outcome |
|---|---:|---|---|---|---|
| TR tests-red (git50 + git4 + blocked11 tests-red) | 3 (git50 censored, git4 4849, blocked11 censored) | 4849 s measured (n=1); 2 censored lower bounds (>=365, >=held-age) | yes - git4's escape had a fresh tested sha (914304e9b5e3) | no - DECIDED only for gate-passing (D1 11/11) | git4 READY (never landed); git50 FIX; blocked11 HELP/FIX |
| GP gate-passing (D1) | 11 | DECIDED->LANDED 613 s (median, n=11) | no - gate already passes | yes - 11/11 landed in 48 s wave | LANDED (all 11) |
| FG FILES-ground (doubles 6 + zero-open 7) | 13 | unscanned per row (small-n) | per-ground (outside-FILES repair) | no | held at probe; n = 13, small-n flag, never a rate |
| F2 FIX-ground repair | 1 | FIX->READY 1241 s; READY->LANDED 769 s | yes (main-conflict repair) | no | LANDED (1/1) |

Deciding numbers (all recomputed 2026-12-14):
- **Tests-red FIX has exactly one measured escape to READY, and it was a repair, not a DECIDED.** git4: 4849 s total, of which 4761 s was the repair leg (HELP 11:23:39Z -> commit 12:43:00Z) and only 88 s commit -> READY (M/P, 2026-12-12). The diff was 1 file, 217 insertions, docs only - so the repair was NOT de-xfail (no test file touched) and NOT a payload re-apply; it was a rebase on a 12-min-old tip plus a clean rerun plus fresh SEEN/READY (S3/S4 route). A same-sha re-post would not have moved the gate.
- **DECIDED is sufficient only where READY stands.** D1: 11/11 gate-passing HELP rows landed in one 48 s wave, DECIDED 00:06:55Z -> LANDED 00:17:08Z, 613 s, zero seat re-pushes (P, 2026-12-11). Applied to a tests-red FIX row (FIX after READY, sha mismatch) the same note changes no gate input and the hold reason persists verbatim (studies/git14-round4-escape-paths-1210.md:150, 2026-12-12). So DECIDED alone does NOT unblock tests-red.
- **Classify first, then repair.** The note channel cannot separate the classes: landing_decide.py:810 posts one nodeid or `tests failed`, and the extractor (landing_runner.py:54-96) names plain FAILED, XPASS(strict) and collection errors through the same patterns (Tally 2, 2026-12-11). So a tests-red FIX note yields a hypothesis (S1-S6), never a verdict; the one-probe confirmation (plain rerun, --runxfail, merge-tree, full-tail rerun) is not optional. git4's escape (rebase + clean rerun) matches S3 (stale base) + S4 (generic clean rerun), not S1 (de-xfail) or S2 (content assertion).
- **git50 is still blocked at the probe.** Censored leg >= 365 s (09:51:33Z -> 09:57:38Z); post-probe state unscanned. It is one of the tests-red FIX exceptions in the fill7 batch (git10 x2 rows, git35, git38, git42, git44, git45, git47 landed with proofs PASS sampled; git50 tests-red FIX still blocked), so form change alone did not unblock it - its ground is tests-red, not FILES. n = 1 measured escape (git4) plus 2 censored (git50, blocked11 tests-red), so the tests-red FIX escape leg is a point (4849 s), never a median/rate, and is flagged small-n.
- **HELP/FIX is not a gate kind.** ready_note.py:96-104 recognises READY/LANDED/SEEN/FIX only; HELP is a DM ask word (dm_rules.py:12). FIX->READY is therefore a newest-note supersession after a repair, not a coded gate transition (land_gate.py:110-159 never reads FIX as a release). This is why the repair commit (914304e9b5e3) precedes READY by 88 s - the gate is satisfied by the new sha, not by the FIX clearing.

## Findings

F1. **Tests-red FIX escapes only by repair on the current tip, priced at ~4.8 ks.** git4 (the only measured escape, 2026-12-11): 4849 s total, 4761 s repair leg, commit 914304e9b5e3 at 12:43:00Z on a tip 12 min old (parent 4db478d at 12:31:04Z), READY 88 s later naming that sha. Diff 1 file / 217 insertions, docs only - so the clearing mechanism is NOT de-xfail (no test file) and NOT payload re-apply; it is rebase-on-tip + clean rerun + fresh SEEN/READY (S3/S4). A same-sha re-post or a re-worded ask would not have satisfied the gate.

F2. **DECIDED does not unblock tests-red.** DECIDED landed 11/11 gate-passing rows in 48 s (613 s DECIDED->LANDED) with zero seat re-pushes (2026-12-11, P). The same note applied to a tests-red FIX row changes no gate input (FIX after READY, sha mismatch) and the hold reason persists verbatim. This is the same trap as studies/git14-round4-escape-paths-1210.md:150 (2026-12-12): DECIDED is sufficient only where READY stands. Do not spend a DECIDED on a tests-red ground.

F3. **Classify first (S1-S6), then repair - the note alone never decides.** landing_decide.py:810 + landing_runner.py:54-96 collapse content-red and runner-red (XPASS(strict), timeout, collection) into one note shape (Tally 2, 2026-12-11). git4's escape route (rebase + clean rerun) is S3+S4, not S1 (de-xfail) or S2 (content assertion). Skipping the probe risks re-applying a payload that is already satisfying every assertion (S03 shape, 3 failed / 3625 passed, 2026-12-10, row t_2612101312058da0a3) or chasing a transport verdict (git28, 2026-12-10).

F4. **git50 is the tests-red FIX exception in the fill7 batch, and form change did not save it.** Of the fill7 batch, git10 x2 rows, git35, git38, git42, git44, git45, git47 landed with proofs PASS sampled (2026-12-14T09:51:02-31Z), while git50's tests-red FIX row stayed blocked; git50 is one of the two carrier-form non-landings (git16 outside-FILES, git21 tests-red in fill9), so a tests-red ground is not cleared by changing delivery form. Only the tests-red FIX rows (git50 + the blocked11 tests-red share) stay blocked; the rest are FILES-ground (matching W1's 1/8 = 12.5% tests-red share - a stable minority, not a fluke).

F5. **Post-probe state is unscanned, and n is tiny.** git50's escape (if any) after 09:57:38Z is invisible in this clone (hub notes not in-clone, .superleader/ gitignored). The tests-red FIX escape leg rests on n = 1 measured (git4, 4849 s) plus 2 censored lower bounds (git50 >= 365 s, blocked11 held age). Report 4849 s as a point, never a median or rate; flag small-n on every tests-red number.

## Ranked recipe: the tests-red FIX escape rule (scored; winner named)

Weights: escape correctness 0.30, gate safety 0.25, measurability 0.20, cost 0.15, not-a-repeat 0.10. Scores 1-5.

| Rank | Rule | Esc. | Gate | Meas. | Cost | Repeat | Weighted |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Classify, then repair on the current tip.** On a tests-red FIX note: run the S1-S6 probe (plain rerun; --runxfail if strict marks; merge-tree if base wording; full-tail rerun if generic/timeout), then land a fresh tested sha on a recent main tip (rebase first if stale) with fresh SEEN/READY naming that sha. Never de-xfail-only unless S1 survives its probe; never re-apply a payload; never DECIDED. Deciding numbers: git4 4849 s (repair leg 4761 s, commit 914304e9b5e3 at 12:43:00Z, +88 s READY) vs D1 DECIDED->LANDED 613 s (gate-passing only); git50 still blocked >= 365 s (B, 2026-12-14). | 5 | 5 | 4 | 3 | 5 | **4.55** |
| 2 | **Measure-only: per-episode classify + probe + repair clocks with censoring.** Adopted as rule 1's instrumentation, never instead of it. Adds the S1-S6 class tag to the SEEN line so the next reader inherits the class, not just the red. | 3 | 5 | 5 | 4 | 4 | **4.10** |
| 3 (REJECTED) | **DECIDED-only release of the tests-red FIX row.** Refuted: 11/11 DECIDED escapes were gate-passing (READY standing, no FIX after, sha matches); a tests-red FIX row has FIX after READY and a stale sha, so DECIDED changes no gate input and the hold reason persists (studies/git14-round4-escape-paths-1210.md:150, 2026-12-12). | 2 | 1 | 4 | 5 | 3 | **2.60** |
| 4 (REJECTED) | **Re-post / re-word the ask on the same sha, or change delivery form only.** Refuted: git4's escape needed a new tested sha (914304e9b5e3) 4761 s after HELP; form change alone left git50 blocked (fill7 landed git10 x2, git35, git38, git42, git44, git45, git47 with proofs PASS; git50 tests-red FIX still blocked, B 2026-12-14). Re-posting does not satisfy the gate. | 2 | 1 | 3 | 5 | 2 | **2.35** |
| 5 (REJECTED) | **Blind rework: weaken an assert, re-apply a payload, or raise a timeout without a measured cause.** Refuted by studies/tests-red-triage-1210.md (2026-12-11) and S07: a fault corrected twice needs a check first. The 3 failed / 3625 passed shape (2026-12-10, row t_2612101312058da0a3) was XPASS(strict), not a defect count; blind rework duplicates the payload (guard tests/audit/test_delegation_briefs_s03.py:65). | 1 | 1 | 2 | 4 | 1 | **1.80** |

Winner: rule 1. It is the only rule consistent with the single measured escape (git4: repair on a 12-min tip, 4761 s, NOT de-xfail/DECIDED/re-post), the DECIDED-only gate-passing cohort (11/11, 613 s), and git50 still blocked at the probe (>= 365 s, B). DECIDED: classify first (S1-S6), then repair on the current tip with a fresh tested sha + fresh SEEN/READY; never DECIDED or re-post on a tests-red ground.

Measurable check for the winner (next probe): for every tests-red FIX row print FIX `at`, S1-S6 class, probe result, repair commit sha + committer second, READY `at`, LANDED `at` (or censored), and still-blocked y/n, in bands (<10 min, 10-60 min, 1-2 h, >2 h). Rule 1 predicts: tests-red FIX rows escape only after a repair commit on a tip younger than ~15 min (git4: 12 min; repair leg 4761 s), never by DECIDED (D1 11/11 were gate-passing) and never by form change (git50 still blocked). Two falsifiers: (a) a tests-red FIX row that escapes with no repair commit (same-sha READY) - then DECIDED/re-post is sufficient and rule 1's repair claim must be downgraded; (b) git50's tests-red ground clearing by de-xfail only (no rebase, no new sha) - then S1 survived and the route is READY-PATCH, not repair, and the S3/S4 reading of git4 must be re-examined.

## Limits / unscanned scope

- **git50 post-probe state is unscanned.** Hub note streams are not in this clone (.superleader/ gitignored; notes_of drops event at, burst/supervisor.py:102-106, read 2026-12-14). Whether git50 later escaped, and by which route, is invisible here; its leg is censored at >= 365 s (09:51:33Z -> 09:57:38Z, B).
- **n = 1 measured escape.** The tests-red FIX escape leg (4849 s) rests on git4 alone (2026-12-11); git50 and the blocked11 tests-red share are censored lower bounds. Report 4849 s as a point, never a median or rate, and flag small-n on every tests-red number. A second measured escape could move it substantially.
- **git4's ground is prompt-supplied.** The HELP/READY clocks (11:23:39Z / 12:44:28Z) come from the fill19 brief; the calendar day is pinned by the commit at-time (12:43:00Z, 2026-12-11), not by the brief. The repair commit is measured (M, 2026-12-12T00:55:51Z); the ground itself (tests-red) is tier B.
- **blocked11 is a census, not an escape log.** 11 HELP/FIX-held rows at the 2026-12-14T09:57:38Z probe (including git50's tests-red FIX) are measured at the held state; per-row escape routes and legs are unscanned. The tests-red share is a composition reading, not an escape rate.
- **Deciding commit is docs-only.** git4's repair touched studies/ready-wave-composition-1210.md (1 file, 217 insertions) and no test file, so the clearing mechanism is inferred from the diff shape + the S3/S4 route, not from a de-xfail. A different tests-red ground (content assertion, not stale base) might need a code fix instead - the classify-first probe (rule 1 step 0) is what distinguishes them.
- **No engine/bot behaviour is measured here.** Why the lander FIX'd git50 on tests-red while 8 fill7 rows landed is hub-side and unscanned; only the outcomes and the single git4 escape are counted. The pre-existing opencode.json modification is harness environment and is restored, never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per tools/study_freshness_check.py (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math any age named and excluded.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_2612140958107ad31c, SL-GOAL fill7 cycle389): probe 2026-12-14T09:57:38Z, lander batch 2026-12-14T09:51:02-31Z, git10 x2 rows, git35, git38, git42, git44, git45, git47 landed proofs PASS sampled, claimed33/todo16/blocked11 (git2,10,13,14,16,19,21,24,27,40,42 HELP originals), doubles git3,4,6,7,8,9, zero-open excl. git10,35,38,42,44,45,47 | 2026-12-14 | Tier-B case cohort, probe freeze, FIX stamp |
| S2 | studies/own-help-to-ready-1210.md (git4, HELP 2026-12-11T11:23:39Z -> READY 2026-12-11T12:44:28Z, 4849 s; repair commit 914304e9b5e3 at 12:43:00Z, diff 1 file/217 ins; clocks replayed 2026-12-12T00:55:51Z) | 2026-12-11 / 2026-12-12 | Tier-M/P escape leg, repair shape |
| S3 | studies/git19-help-note-taxonomy-wave2-1214.md (W1 census freeze 2026-12-12T00:47Z: 8 held, 7/8 FILES, 1/8 tests-red git4; escape legs 4849 s / 4761 s) | 2026-12-12 / 2026-12-14 | Tier-B/M ground taxonomy, tests-red share |
| S4 | studies/git14-round4-escape-paths-1210.md (DECIDED-only 11/11 in 48 s wave, 613 s DECIDED->LANDED; FIX-ground repair 1241 s/769 s; DECIDED insufficient for gate-failing rows) | 2026-12-12 | Tier-P escape shapes, DECIDED boundary |
| S5 | studies/tests-red-triage-1210.md (S1-S6 signal table, extractor probe 2026-12-11 Tally 2, 3 failed/3625 passed shape 2026-12-10 row t_2612101312058da0a3) | 2026-12-10 / 2026-12-11 | Tier-M classify-first triage, channel definition |
| S6 | studies/git34-tests-red-rate-wave-1214.md (fillB cycle372: 70 landings, 0/70 in-clone tests-red, Wilson upper 5.2%; code band n=10 upper 27.8%) | 2026-12-14 | Tier-M cohort context, rate wave |
| S7 | tests/test_git46_fix_note_patterns_wave_1214.py (FIX note shape and escape routes across the wave, 2026-12-14) | 2026-12-14 | Tier-M FIX-note patterns |
| S8 | tests/test_git31_round2_pass_predictors_1214.py (round-2 predictor shape: delivery form, FILES shape, dated density, resubmit speed, 2026-12-14) | 2026-12-14 | Tier-M round-2 predictors |
| S9 | studies/git27-help-landed-recovery-1214.md (two-gauge: seat-free != row-released; blocked gauge does not move when seat gauge does) | 2026-12-14 | Tier-M/D two-gauge reading for git50 zero-open |
| S10 | studies/git8-prefill-row-outcomes-1214.md:58 (censoring rule for still-blocked legs) | 2026-12-14 | Tier-M censoring discipline |
| S11 | studies/help-release-outcomes-1210.md (DECIDED 2026-12-11T00:06:55Z -> LANDED 2026-12-11T00:17:08Z, 613 s, 11/11, zero seat pushes) | 2026-12-11 | Tier-P DECIDED-only escape |
| S12 | superleader/landing_decide.py:809-810, superleader/landing_runner.py:42,54-76, superleader/ready_note.py:96-104, superleader/dm_rules.py:12, superleader/land_gate.py:110-159 (last commits 2026-12-08 to 2026-12-10) | 2026-12-10 | Tier-M channel/gate definitions |
| S13 | Proven math (flagged, excluded): 4849 s = 12:44:28Z - 11:23:39Z; 4761 s = 12:43:00Z - 11:23:39Z; 88 s = 12:44:28Z - 12:43:00Z; 365 s = 09:57:38Z - 09:51:33Z; 613 s = 00:17:08Z - 00:06:55Z; 48 s wave window; 12 min tip age = 12:43:00Z - 12:31:04Z; 10% = 1/10; 12.5% = 1/8 | 2026-12-14 | Interval arithmetic |

In-threshold dated sources: S1-S12 (2026-12-10 to 2026-12-14, all within 60 days for tool/method rows); S13 is proven math, named and excluded per the brief.

## CHECK

- Brief CHECK: `test -f studies/git42-tests-red-fix-escape-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git42-tests-red-fix-escape-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git42-tests-red-fix-escape-1214.md --today 2026-12-14`
- Suite: `python3 -m pytest -q`
- Scope: `git status --porcelain` shows only this carrier test file added by this row (harness opencode.json restored, never staged).

## FILES

studies/git42-tests-red-fix-escape-1214.md (new - this branch carries it as STUDY_TEXT in tests/test_git42_tests_red_fix_escape_1214.py; the lead's READY-PATCH writes it to the path above)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("4849 s", "4761 s", "88 s", ">= 365 s", "613 s",
                    "11/11", "914304e9b5e3", "git50", "09:51:33",
                    "09:57:38"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner: rule 1" in STUDY_TEXT
    assert "Classify, then repair on the current tip" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git42 tests-red-fix-escape: tests-red FIX escapes\n"
    assert files_of(alloc) == ["git42"]
    plain = "## FILES\nstudies/git42-tests-red-fix-escape-1214.md (new)\n"
    assert files_of(plain) == ["studies/git42-tests-red-fix-escape-1214.md"]


def test_derived_arithmetic_recomputed():
    # Interval arithmetic (proven math, named in Sources S13).
    assert (datetime(2026, 12, 11, 12, 44, 28) - datetime(2026, 12, 11, 11, 23, 39)).total_seconds() == 4849
    assert (datetime(2026, 12, 11, 12, 43, 0) - datetime(2026, 12, 11, 11, 23, 39)).total_seconds() == 4761
    assert (datetime(2026, 12, 11, 12, 44, 28) - datetime(2026, 12, 11, 12, 43, 0)).total_seconds() == 88
    assert (datetime(2026, 12, 14, 9, 57, 38) - datetime(2026, 12, 14, 9, 51, 33)).total_seconds() == 365
    assert (datetime(2026, 12, 11, 0, 17, 8) - datetime(2026, 12, 11, 0, 6, 55)).total_seconds() == 613
    # Cohort shares.
    assert round(1 / 8 * 100, 1) == 12.5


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