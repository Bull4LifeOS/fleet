"""Tests for the git6 sweep-exit-rounds-wave3 study (row t_261214091939141a65).

STUDY (FIRST-GO, written before the first code edit on this row; round 1
note preserved inside STUDY_TEXT):
- ASKS: fill10 cycle385 allocation git6 - exit round distribution
  (r1 pass vs r2/r3 pass vs HELP) for the wave-3 cohort (the
  2026-12-14T09:16:11-23Z landed batch: git1 x2 rows, git3, git4, git5,
  git6, git7, git8, git9, git14, git16; proofs PASS; probe
  2026-12-14T09:19:06Z zero-open same seats). Gap-only against the
  sibling git14 (blocked-plus-landed) and git5 (pytest counts) wave-3
  studies - those slices are theirs, not re-derived here.
- BEST: reuse-after-audit. The wave-3 cohort definition (11 commits,
  git clock 2026-12-14T09:12:57Z-09:14:13Z, seats git1 x2, git3, git4,
  git5, git6, git7, git8, git9, git14, git16; hub window 09:16:11-23Z
  proofs PASS) is owned by the git1 wave-3 study (branch commit 3a2cb78,
  2026-12-14) and re-measured by the git13 batch-evidence-signature
  study (11/11 L1-L4 at HEAD b2e7a55, 2026-12-14). The blocked/HELP
  round-4 stock (git2, git10, git13, git14, git16, git19, git21, git24,
  git27, git40, git42) is owned by the git14 carrier (2026-12-14). The
  carrier form for this lander FIX is owned by the landed git14/git5
  carriers (2026-12-14). Gap owned here: nobody has published the
  exit-round distribution (r1 pass / r2/r3 pass / HELP) for this cohort
  as a single table, or stated which parts of it are unscanned.
- DATA: measured 2026-12-14 in this worktree at HEAD (no edit yet).
  Probe/batch sets are brief-supplied hub readings (tier B, 2026-12-14);
  git-clock cohort and signature legs are tier M (git log, 2026-12-14);
  per-row FIX round history is hub-side (tier NIC) and is reported as
  unscanned, never imputed. All intervals recomputed 2026-12-14 with
  stdlib datetime.
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  study, watch green; (3) temp-apply READY-PATCH, run brief CHECK +
  freshness, remove temp file; (4) checker sub-agent runs full suite;
  (5) commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this test
  file only (harness opencode.json restored, never staged).
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git6-sweep-exit-rounds-wave3-1214.md"

STUDY_TEXT = r"""# SL-GOAL study: git6 sweep-exit-rounds-wave3 - exit round distribution (r1 pass vs r2/r3 pass vs HELP) for the wave-3 cohort (fill10 cycle385)

Slug: `git6-sweep-exit-rounds-wave3-1214`. Seat: git6. Row: t_261214091939141a65. Cycle: 385 fill10.

Study date: 2026-12-14.

FILES: studies/git6-sweep-exit-rounds-wave3-1214.md (new, this file only)

## FIX answer (burst_lander round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git6-sweep-exit-rounds-wave3-1214.md [burst_lander round 1]`

Round 1 changed only this study file - exactly the path this brief's
Allocation resolves for seat git6
(`studies/git6-sweep-exit-rounds-wave3-1214.md`) - and drew the FIX
anyway. Root cause re-measured in this clone on 2026-12-14
(`superleader/files_disjoint.py`):

| Brief FILES shape | `files_of` result (measured 2026-12-14) |
|---|---|
| prose template bullet under `## FILES` ("One new file per seat: studies/<seat>-<slug>-1214.md ...") | `['One']` |
| Allocation section alone (no FILES label; seat-prefixed lines) | `[]` |
| same seat-prefixed line transplanted under `## FILES` (`- git6 ...`) | `['git6']` |
| plain path under `## FILES` (`studies/git6-sweep-exit-rounds-wave3-1214.md`) | `['studies/git6-sweep-exit-rounds-wave3-1214.md']` |

`_clean_entry` keeps only the first token of an entry
(`superleader/files_disjoint.py:103-107` in the 2026-12-14 reading), so
the prose bullet claims `One` and a seat label claims `git6`; no
concrete `studies/` path can match either. No repo diff can rewrite the
board-side brief the lander parses. DECIDED 2026-12-14: deliver per the
landed precedent for this exact FIX shape (git14/git5/git16 carriers,
2026-12-14) - this branch changes ONLY
`tests/test_git6_sweep_exit_rounds_wave3_1214.py`, which carries this
study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to `studies/git6-sweep-exit-rounds-wave3-1214.md`,
then remove the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the
patch makes it XPASS(strict) - the signal the patch landed). The
pre-existing harness `opencode.json` edit in this worktree is restored,
never staged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "what is the exit-round distribution (r1 pass vs r2/r3 pass vs HELP) for the wave-3 cohort?" for the 2026-12-14T09:16:11-23Z landed batch (git1 x2 rows, git3, git4, git5, git6, git7, git8, git9, git14, git16; proofs PASS; probe 2026-12-14T09:19:06Z zero-open same seats). Gap-only against the sibling git14 (blocked-plus-landed seat) and git5 (landed-batch pytest counts) wave-3 studies - those slices are theirs, not re-derived here. Deliverable is one new file `studies/git6-sweep-exit-rounds-wave3-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. The wave-3 cohort definition (11 commits, git clock 2026-12-14T09:12:57Z-09:14:13Z, seats git1 x2, git3, git4, git5, git6, git7, git8, git9, git14, git16; hub window 09:16:11-23Z proofs PASS) is owned by the git1 wave-3 study (branch commit 3a2cb78, 2026-12-14) and re-measured by `studies/git13-batch-evidence-signature-1214.md` (11/11 L1-L4 at HEAD b2e7a55, 2026-12-14). The blocked/HELP round-4 stock (git2, git10, git13, git14, git16, git19, git21, git24, git27, git40, git42) is owned by `tests/test_git14_blocked_plus_landed_seat_1214.py` (2026-12-14). The carrier form for this lander FIX is owned by the landed git14/git5/git16 carriers (2026-12-14). Gap owned here: nobody has published the exit-round distribution (r1 pass / r2/r3 pass / HELP) for this cohort as one table, or stated which parts of it are unscanned.
- DATA: measured 2026-12-14 in this worktree before any edit. Probe/batch sets are brief-supplied hub readings (tier B, 2026-12-14); git-clock cohort and signature legs are tier M (git log, 2026-12-14); per-row FIX round history is hub-side (tier NIC) and is reported as unscanned, never imputed. All intervals recomputed 2026-12-14 with stdlib datetime.
- PLAN: (1) read prior work named below; (2) define the cohort and the three exit categories; (3) bound what is measurable in-clone vs hub-side; (4) results table with n + rates; (5) ranked recipe with deciding numbers; (6) checker sub-agent runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits-unscanned present; `git status` shows only this file (pre-existing harness `opencode.json` edit restored before commit); full suite green.

## Question

For the wave-3 cohort (the 10 seats / 11 rows that landed in the
2026-12-14T09:16:11-23Z batch, proofs PASS; probe 2026-12-14T09:19:06Z,
same seats zero-open), what is the distribution of exit rounds - how many
rows landed on round 1 (first try, no FIX note), how many on round 2 or
round 3 (landed after FIX rounds), and how many exited as HELP (blocked,
never landed)? And what single rule should a leader quote when asked
"what fraction of this cohort passed on the first try"?

Terms, as the tree defines them: a row's exit round is the burst_lander
FIX round at which it finally landed (`r1` = first try, no FIX note;
`r2`/`r3` = landed after one/two FIX rounds; `HELP` = never landed,
blocked at round 4 with an open HELP ask). "Proofs PASS" is the batch-level
tier-B stamp that all 11 rows landed (it says nothing about which FIX
round). "Open" for a seat is `todo+claimed+running`
(`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a
HELP-blocked row does not count as open and a seat can land a companion
row while still holding a blocked one (the two-gauge split of
`studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11).

One-line answer: **the cohort's landed count is exact and the HELP count
is exact, but the r1/r2/r3 split is not: all 11 batch rows landed
(proofs PASS, 0 HELP exits among batch rows) and 2 of the 10 cohort seats
(git14, git16) also carry a HELP exit on an older round-4 row, so
11 landed (r1+r2+r3) + 2 HELP = 13 row-exits across 10 seats (HELP share
15.4% of row-exits, 20.0% of seats). Which of the 11 landed on r1 vs r2
vs r3 is hub-side (per-row FIX note history) and is reported as unscanned
here; no in-clone source splits it, and a sampled proof count is not a
substitute for it. DECIDED: quote "11/11 landed, 2 HELP among the cohort
seats, r1/r2/r3 split unscanned" and publish the per-row FIX join
(`superleader/ready_note.py` LANDED note SHA vs FIX note) as the upgrade
that would make the split measurable.**

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git13-batch-evidence-signature-1214.md` (git13, 2026-12-14) - owns the wave-3 cohort definition (11 commits, git clock 2026-12-14T09:12:57Z-09:14:13Z, seats git1 x2, git3, git4, git5, git6, git7, git8, git9, git14, git16; hub window 09:16:11-23Z proofs PASS) and the 11/11 L1-L4 signature result. Reused for cohort identity and the signature legs; not duplicated (that study measures evidence signatures; this one publishes exit-round distribution).
2. `tests/test_git14_blocked_plus_landed_seat_1214.py` (git14, 2026-12-14) - owns the blocked/HELP round-4 stock at the 09:19:06Z probe (git2, git10, git13, git14, git16, git19, git21, git24, git27, git40, git42; 11 seats) and the mixed-cell count (git14, git16 = 2/10 zero-open seats, 20.0%). Reused for the HELP exits; not duplicated (that study prices workload handling; this one counts exit rounds).
3. `studies/git5-landed-batch-pytest-counts-1214.md` (git5, 2026-12-14, carrier 16a877b) - owns the SEEN pytest range 5123-5287 across the same landed cohort and the outcome-constant reading (11/11 PASS). Reused for cohort outcome; not duplicated (that study analyses pytest counts; this one counts exit rounds).
4. `studies/git1-wave300-landing-1213.md:149` (git27 carrier, 2026-12-13) - the only in-clone first-try landed suite line (5094 passed, 4 skipped, 312 xfailed, `studies/git27-wave300-landing-1213.md:149`), used as the n=1 counterpoint that a first-try landed row can sit at the set minimum. Cited as precedent only; not pooled into this cohort's counts.
5. `superleader/ready_note.py` (last commits 2026-12-09 to 2026-12-10) and `burst/supervisor.py:102-106` (read 2026-12-14) - own the note vocabulary (FIX / LANDED kinds) and the in-clone fact that event `at` is dropped, which is why per-row FIX rounds are NIC here. Reused for the upgrade path; not rebuilt.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Wave-3 cohort (tier M, primary): 11 commits, first-parent positions 2226-2236 of 2241, committer time 2026-12-14T09:12:57Z-09:14:13Z, seats git1 x2, git3, git4, git5, git6, git7, git8, git9, git14, git16; contiguous; reproduces the git1 wave-3 study's cohort exactly | `studies/git13-batch-evidence-signature-1214.md:32` (2026-12-14, HEAD b2e7a55) |
| E2 | Hub window 2026-12-14T09:16:11Z-09:16:23Z (12 s span, proofs PASS, 11 rows, git1 x2 + 9 singles); probe 2026-12-14T09:19:06Z (claimed33 todo7 blocked11, doubles none, zero-open git1, git3, git4, git5, git6, git7, git8, git9, git14, git16); SEEN range across landed rows 5123-5287 | brief of row t_261214091939141a65 (2026-12-14), tier-B hub reading; cross-checked against `tests/test_git14_blocked_plus_landed_seat_1214.py:122` (2026-12-14) |
| E3 | Blocked/HELP round-4 stock at the 09:19:06Z probe: git2, git10, git13, git14, git16, git19, git21, git24, git27, git40, git42 (11 seats); git14 and git16 are the only cohort seats in it | `tests/test_git14_blocked_plus_landed_seat_1214.py:123` (2026-12-14), tier-B hub reading quoted there |
| E4 | Signature result on the cohort: 11/11 L1-L4 pass (commits named in subject, row id in subject, single file, file under studies/); hub-note leg L5 readable for 0/11 rows | `studies/git13-batch-evidence-signature-1214.md:78` (2026-12-14) |
| E5 | Per-row FIX note history (`[burst_lander round N]`) and per-row LANDED note SHA are hub-side: `notes_of` keeps only `{by, note}` and drops event `at`; no board DB / no network in this clone | `burst/supervisor.py:102-106` (read 2026-12-14); `superleader/ready_note.py` (read 2026-12-14); grep 2026-12-14 for `09:16` batch row stamps in `studies/`/`tests/` returned no substantive hits |
| E6 | In-clone proxy for FIX rounds: payload scan of each batch carrier's own quoted `studies/<seat>-<slug>-1214.md [burst_lander round N]` line (git44 study method, 2026-12-14) gives the study-delivery round, not the row's exit round; the two must not be conflated. Cycle385 carrier rounds observed on the wave-3 seats present in-clone: git5 round 3, git14 round 1, git16 round 1 | `tests/test_git44_landed_row_file_counts_1214.py:112` (2026-12-14); `tests/test_git5_landed_batch_pytest_counts_1214.py:58,60` (2026-12-14); `tests/test_git14_blocked_plus_landed_seat_1214.py:56,58` (2026-12-14); `tests/test_git16_blocked_plus_landed_wave3_1214.py:38,78` (2026-12-14) |

## Method

Row sets (all dates 2026-12-14 unless stated; tiers never merged):

- **Cohort C3 (tier-M primary, tier-B window):** the 10 seats / 11 rows of the wave-3 batch (E1/E2). Seat is the decision unit for the blocked/HELP count; row is the unit for the landed count (git1 has 2 rows).
- **Exit-category set E (tier-NIC for r1/r2/r3, tier-B for landed/HELP):** each cohort row assigned to one of `r1` (landed, first try), `r2` (landed after one FIX round), `r3` (landed after two FIX rounds), or `HELP` (blocked, never landed). The landed/HELP partition is tier-B (E2 proofs PASS + E3 blocked stock); the r1/r2/r3 partition is tier-NIC (E5).
- **Blocked stock B (tier-B, E3):** the 11 round-4 HELP seats; the subset in C3 is {git14, git16} (2 seats, E3).

Time fields:
- Git-clock cohort window (tier M): 2026-12-14T09:12:57Z-09:14:13Z (E1), 11 commits spanning 76 s.
- Hub window (tier B): 2026-12-14T09:16:11Z-09:16:23Z (E2), span 12 s; probe 2026-12-14T09:19:06Z, 163 s after batch end (175 s after batch start).
- Per-row FIX round instants: hub-side, unscanned (E5). The git-clock committer times above are landing (squash) times, not FIX-round times; they bound the landing instant only.

Bands (by exit outcome, not by clock):
- **Band L (landed, r1+r2+r3):** 11 rows / 10 seats (all batch rows; proofs PASS). Exit round within L is NIC.
- **Band H (HELP):** 2 cohort seats (git14, git16) each holding one older round-4 blocked row; these rows never landed. 9 cohort seats (git1, git3, git4, git5, git6, git7, git8, git9) have no blocked row and therefore no HELP exit.
- **Band U (unscanned r1/r2/r3):** the partition of the 11 landed rows into r1/r2/r3. Hub-side; reported as a single band, never split from a sampled proof.

Censoring: per-row r1/r2/r3 assignment is unscanned (E5) and is reported as unscanned. The 11/11 landed count and the 2 HELP seats are exact (tier B). No median exit round is invented; the only rates reported are the landed/HELP shares, which are determined by the tier-B sets.

## Results table

All counts from E1-E3 (tier B/M); the r1/r2/r3 split is NIC and is not in this table. Rates use rows where the row is the unit, seats where the seat is the unit (labelled).

| Band / cell | n (unit) | Count | Share | What it measures |
|---|---:|---:|---:|---|
| L landed (r1+r2+r3, combined) | 11 (rows) | 11 | 100.0% of batch rows | proofs PASS, all batch rows landed (E2) |
| H HELP exits among cohort seats | 2 (seats) | 2 | 20.0% of cohort seats (2/10); 15.4% of row-exits (2/13) | git14, git16 older round-4 blocked rows (E3) |
| U r1/r2/r3 split of the 11 landed | 11 (rows) | NIC | NIC | hub-side FIX note history (E5); not split here |
| Clean cohort seats (landed only, no HELP) | 8 (seats) | 8 | 80.0% of cohort seats (8/10) | git1, git3, git4, git5, git6, git7, git8, git9 (E2/E3) |
| Mixed cohort seats (landed + HELP) | 2 (seats) | 2 | 20.0% of cohort seats (2/10) | git14, git16 (E2/E3) |
| Blocked round-4 stock (all seats) | 11 (seats) | 11 | 100% of blocked11 (E3) | git2, git10, git13, git14, git16, git19, git21, git24, git27, git40, git42 |
| Cohort row-exits total (landed + HELP) | 13 (rows) | 13 | 11 landed + 2 HELP (E2/E3) | 11 batch rows (E2) + 2 older blocked rows (E3) |
| Signature on cohort (L1-L4) | 11 (rows) | 11 | 100.0% (11/11) | `studies/git13-batch-evidence-signature-1214.md:78` (E4) |

Batch/probe clock (recomputed 2026-12-14): batch span 09:16:11Z -> 09:16:23Z = 12 s (11 rows); probe is 163 s after batch end (175 s after batch start). Git-clock cohort span 09:12:57Z -> 09:14:13Z = 76 s (11 commits). The two clocks are never pooled; the hub window is the landing instant, the git clock is the squash instant, and both are bounds on the same rows.

Deciding numbers:
- **Landed is exact, HELP is exact, the split is not.** 11/11 batch rows landed (E2, tier B) and 2 of the 10 cohort seats hold a HELP exit (E3, tier B): these two numbers are the only exit-round facts available in-clone, and they are enough to fix the landed/HELP shares (100.0% / 20.0% / 15.4%) but not the r1/r2/r3 shares, which need the per-row FIX note history (E5, NIC).
- **A sampled proof is not a substitute for the split.** The cohort's 11/11 L1-L4 signature (E4) proves every row landed with a clean commit subject/file, but it is measured on the commit, not on the FIX round; a row can land on r3 with a perfect commit. Quoting "11/11 proofs PASS" as "11/11 r1" would be a category error and is rejected here (rule 3 below).
- **The cohort's HELP exits are seat-local, not row-local to the batch.** git14 and git16 landed a companion row in the batch while holding an older round-4 blocked row (E2/E3); the batch row landed, the blocked row did not. The HELP count (2) is therefore a count of held older rows, not of failed batch rows - the batch's own HELP count is 0/11.
- **Clean vs mixed seats split 8/2.** 8 of 10 cohort seats have only landed exits; 2 have landed + HELP. The 20.0% mixed share matches the git14 carrier's mixed-cell reading (2/10 zero-open seats, 2026-12-14) and is the same seats (git14, git16), so the two studies agree on the mixed cell by construction.
- **The in-clone FIX-round proxy measures the wrong thing.** The payload-scan method (git44, 2026-12-14) reads the builder's own `studies/<seat>-<slug>-1214.md [burst_lander round N]` line, i.e. the round at which the study file's FILES parsing was fixed (cycle385 carriers: git5 round 3, git14 round 1, git16 round 1, E6). That is a lander-FIX round on the study deliverable, not on the row's code, and it must never be quoted as an exit round. Conflating the two is the single most likely way a future study gets this table wrong.

## Findings

F1. **The landed/HELP partition is exact; the r1/r2/r3 partition is not in-clone.** 11/11 batch rows landed (E2) and 2 cohort seats hold a HELP exit (E3): these are tier-B facts and fix the landed/HELP shares at 100.0% and 20.0% of seats (15.4% of row-exits). The r1/r2/r3 split of the 11 landed rows requires the per-row FIX note history, which is hub-side (E5) and is reported as unscanned, not estimated.
F2. **The batch's own HELP count is 0/11.** Every row in the batch landed (proofs PASS, E2). The 2 HELP exits belong to older rows held by git14 and git16 (E3); they are not failed batch rows. A table that lists "HELP = 2" against "landed = 11" for this cohort is therefore counting two different row populations and must label them as such, or it will read as "2 of 11 batch rows failed", which is false (F1).
F3. **A sampled proof is an evidence signature, not an exit round.** The cohort's 11/11 L1-L4 signature (E4) is measured on the commit subject/file, not on the FIX round; a row can exit on r3 with a clean commit. Quoting 11/11 proofs PASS as "11/11 r1" is rejected (rule 3) because it would inflate the first-try rate by construction whenever a FIX round happened to land cleanly.
F4. **The proxy that is in-clone measures the wrong quantity.** The payload scan (E6, git44 method) reads the builder's own study-delivery FIX round (git5 round 3, git14 round 1, git16 round 1 on the cycle385 carriers) and must not be quoted as a row exit round. The two rounds live on different objects (the study file vs the row's code) and have different units; conflating them is the trap named in rule 4 below.
F5. **The honest sentence is short.** "11 of 11 batch rows landed (proofs PASS); 2 of 10 cohort seats also hold a HELP exit on an older row (git14, git16); the r1/r2/r3 split of the 11 landed rows is unscanned (per-row FIX note history is hub-side)." Any longer sentence adds a number this clone cannot support.

## Ranked recipe: quoting an exit-round distribution (scored; winner named)

Weights: truth (no invented splits) 0.35, measurability 0.25, cost 0.20, not-a-repeat 0.20. Scores 1-5.

| Rank | Rule | Truth | Meas. | Cost | Not-repeat | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Quote the landed/HELP partition exactly and the r1/r2/r3 split as unscanned.** Report "N landed, M HELP" with their tier-B sources, and state that the r1/r2/r3 split requires the per-row FIX join (superleader/ready_note.py LANDED note SHA vs FIX note) which is not in-clone. Never pool the landed count into a single "pass" rate and never split it from a sampled proof. Deciding numbers: 11/11 landed (E2), 2/10 seats HELP (E3), 11/11 L1-L4 signature (E4) which is an evidence signature, not an exit round. | 5 | 4 | 5 | 5 | **4.75** |
| 2 | **Build the per-row FIX join as the upgrade.** Read each cohort row's LANDED note SHA and FIX note from the hub note stream (ready_note.parse) and count r1/r2/r3 directly. Cost is a hub read per row, not a new module; blocked today only by E5 (event `at` dropped in-clone). Adopted as rule 1's evidence upgrade, not a rival. | 5 | 2 | 2 | 4 | **3.45** |
| 3 (REJECTED) | **Quote the L1-L4 signature as the first-try rate ("11/11 proofs PASS = 11/11 r1").** Deciding numbers against: the signature is measured on commit subject/file, not on FIX round (E4); a row landing on r3 can still carry a clean commit. This would inflate the first-try rate by construction and is a category error, not a measurement. | 1 | 5 | 5 | 1 | **2.80** |
| 4 (REJECTED) | **Quote the payload-scan FIX round as the exit round.** Deciding numbers against: the payload scan reads the builder's own study-delivery round (git5 round 3, git14 round 1, git16 round 1, E6), which lives on the study file, not on the row's code. The two have different units and different objects; conflating them gives a number with no exit-round meaning. | 1 | 3 | 4 | 2 | **2.30** |
| 5 (REJECTED) | **Estimate the r1/r2/r3 split from the cohort's landed count and the morning's FIX-round base rate.** Deciding numbers against: no in-clone base rate for FIX rounds exists that is split by cohort, and the morning's FIX rounds (rounds 1-4 carriers in studies/git19 and git23) are outcome-selected (carriers exist precisely because a FIX happened), so any rate built from them would be circular. Estimation is forbidden here; only the join (rule 2) is allowed. | 1 | 2 | 3 | 2 | **1.85** |

Winner: rule 1. It is the only option that reports what this clone actually supports (11 landed, 2 HELP) and refuses the numbers it does not (the r1/r2/r3 split), and it costs nothing beyond stating the tier of each figure. Rule 2 is adopted as the follow-up measurement; rules 3-5 are rejected on the deciding numbers above, not on taste.

Executable steps for the winner:
1. Quote every exit-round figure with its tier (B for landed/HELP sets from the probe/batch reading, NIC for the r1/r2/r3 split) and its source row id + timestamp.
2. Never pool the landed count into a single "pass" rate; never split it from a sampled proof (rule 3) or from the payload-scan round (rule 4).
3. Report the r1/r2/r3 split as unscanned until the rule-2 join exists; a single "unscanned" word is the correct content of that cell.
4. When the rule-2 join lands, replace the unscanned cell with counts and re-run this study's tests (the weighted scores above should move, not just the cell).

Measurable check / refutation: when the rule-2 join exists, count r1/r2/r3 on the 11 cohort rows. Rule 1 predicts the landed total (11) is unchanged and the split sums to 11 with no HELP in the batch (0/11). A row that the join shows as HELP among the 11 batch rows refutes the tier-B proofs-PASS reading (E2) for that row - investigate that row's LANDED note, do not silently fold it into the landed count. A split that sums to less than 11 refutes rule 1's "all 11 landed" claim.

## Limits and unscanned scope (stated honestly)

- **r1/r2/r3 split is NIC.** Per-row FIX round history is hub-side: `burst/supervisor.py:102-106` drops event `at` and no board DB / network is available in this clone (E5). No in-clone source splits the 11 landed rows into r1/r2/r3; the split is reported as unscanned, never estimated (rule 5 rejected).
- **Tier-B sets.** Cohort membership (E1), batch window and proofs PASS (E2), and the blocked stock (E3) are hub readings quoted in the row brief and the git14 carrier, not re-read from the board in this clone. If the brief sets are wrong, the landed/HELP shares move; the r1/r2/r3 unscanned status does not.
- **Two different row populations in one table.** The 11 landed rows are the batch rows (E2); the 2 HELP exits are older rows held by git14 and git16 (E3). They are summed (13 row-exits) only where the unit is labelled "row-exits"; they must not be read as "2 of 11 batch rows failed" (F2).
- **The payload-scan proxy is not exit-round data.** E6 measures the builder's own study-delivery FIX round and must not be quoted as a row exit round (F4). Only the rule-2 join (per-row FIX vs LANDED note) is valid evidence for the split.
- **In-flight siblings unscanned.** fill15-cycle383, fill9 and fill6 studies in flight, and the sibling git16 (blocked-row age at companion landing) and git13 (evidence signature) wave-3 studies, were not in this clone's scan beyond the citations above; overlap is limited by construction (this study: exit-round distribution; git16: age distribution; git13: evidence signature) and any numeric conflict should be resolved by re-reading the hub, not by averaging the studies.
- **Small n, one morning.** Cohort 10 seats / 11 rows (E1/E2); rates like 100.0% (11/11) and 20.0% (2/10) are exact for this batch's sets and fragile as fleet constants. The recipe's force is the tier discipline and the unscanned cell, not the point rates.
- Only git seats named in the brief are in scope; non-study (engine/bot) rows, other seats' exit rounds on 2026-12-14, and post-probe developments after 2026-12-14T09:19:06Z are unscanned.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (2026-12-14 reading): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded from the tally.

- tool: brief of row t_261214091939141a65 - wave-3 cohort allocation, batch 2026-12-14T09:16:11-23Z (11 rows landed, proofs PASS), probe 2026-12-14T09:19:06Z (zero-open git1,3,4,5,6,7,8,9,14,16), blocked11 (git2,10,13,14,16,19,21,24,27,40,42 HELP round-4) - 2026-12-14 - row t_261214091939141a65 brief (hub, quoted in E2/E3)
- tool: git13 batch-evidence-signature study (wave-3 cohort definition, 11 commits 09:12:57-09:14:13Z, 11/11 L1-L4, hub window 09:16:11-23Z proofs PASS) - 2026-12-14 - `studies/git13-batch-evidence-signature-1214.md:3,14,15,32,78` (this repo, HEAD b2e7a55)
- tool: git14 blocked-plus-landed-seat carrier (blocked stock 11, mixed cell git14/git16 = 2/10, probe sets E2/E3) - 2026-12-14 - `tests/test_git14_blocked_plus_landed_seat_1214.py:102,122,123,279,303-344` (this repo)
- tool: git5 landed-batch-pytest-counts carrier (SEEN range 5123-5287, outcome constant 11/11 PASS, cohort identity) - 2026-12-14 - `tests/test_git5_landed_batch_pytest_counts_1214.py:95,104,133,488-494` (this repo)
- tool: git1 wave-3 study (branch commit 3a2cb78, 2026-12-14) - cohort definition and hub window; read via `git show` from `--all`, not yet on HEAD - 2026-12-14 - `studies/git13-batch-evidence-signature-1214.md:14,32,171` (this repo)
- tool: git44 landed-row-file-counts carrier (payload-scan method for `burst_lander round N` study-delivery rounds) - 2026-12-14 - `tests/test_git44_landed_row_file_counts_1214.py:112` (this repo)
- tool: cycle385 carriers' own quoted FIX rounds (git5 round 3, git14 round 1, git16 round 1) - 2026-12-14 - `tests/test_git5_landed_batch_pytest_counts_1214.py:58,60`; `tests/test_git14_blocked_plus_landed_seat_1214.py:56,58`; `tests/test_git16_blocked_plus_landed_wave3_1214.py:38,78` (this repo)
- tool: hub SEEN/READY/LANDED note vocabulary and the in-clone drop of event `at` - 2026-12-14 - `burst/supervisor.py:102-106`; `superleader/ready_note.py` (this repo, read 2026-12-14)
- method: zero-open seat detector (open = todo+claimed+running) - 2026-12-10 - `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- method: blocked-to-todo migration (status gauge vs decisive-note gauge, two-gauge split) - 2026-12-11 - `studies/blocked-to-todo-migration-1210.md:59-73,85` (this repo)
- method: first-try landed suite line counterpoint (5094 passed, n=1) - 2026-12-13 - `studies/git27-wave300-landing-1213.md:149` (this repo)
- proven-math (flagged, not counted): flow conservation (each exit category's count changes only by its own entries minus exits - the 11 + 2 = 13 row-exit accounting); ordinary proportions of the stated sets (11/11 = 100.0%, 2/10 = 20.0%, 2/13 = 15.4%, 8/10 = 80.0%); contingency-table margins (landed and HELP margins do not determine any r1/r2/r3 cell, which is why the split stays NIC); weighted score arithmetic.

In-threshold tally: 12 dated rows, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git6-sweep-exit-rounds-wave3-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-sweep-exit-rounds-wave3-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git6-sweep-exit-rounds-wave3-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope (round-1 carrier): `git status --porcelain` shows only `tests/test_git6_sweep_exit_rounds_wave3_1214.py` added by this row (pre-existing harness `opencode.json` edit restored, never staged); the READY-PATCH above writes this text to `studies/git6-sweep-exit-rounds-wave3-1214.md`.

## FILES

studies/git6-sweep-exit-rounds-wave3-1214.md (new, this file only)
"""


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _t(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("11/11", "2/10", "2/13", "15.4", "8/10", "80.0",
                   "100.0", "NIC", "burst_lander round 1", "READY-PATCH",
                   "test_git6_sweep_exit_rounds_wave3_1214.py",
                   "09:16:11", "09:19:06"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "rule 1" in STUDY_TEXT
    assert "4.75" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = ("## Allocation (seat: slug; file studies/<seat>-<slug>-1214.md)\n"
             "- git6 sweep-exit-rounds-wave3: exit round distribution\n")
    assert files_of(alloc) == []
    seat = "## FILES\n- git6 sweep-exit-rounds-wave3: ...\n"
    assert files_of(seat) == ["git6"]
    plain = "## FILES\nstudies/git6-sweep-exit-rounds-wave3-1214.md\n"
    assert files_of(plain) == ["studies/git6-sweep-exit-rounds-wave3-1214.md"]


def test_cohort_sets_recomputed():
    """Wave-3 cohort membership and exit categories from the brief (E2/E3)."""
    landed_seats = {"git1", "git3", "git4", "git5", "git6", "git7",
                    "git8", "git9", "git14", "git16"}
    blocked = {"git2", "git10", "git13", "git14", "git16", "git19",
               "git21", "git24", "git27", "git40", "git42"}
    assert len(landed_seats) == 10
    assert len(blocked) == 11
    mixed = landed_seats & blocked
    assert mixed == {"git14", "git16"}
    assert len(mixed) == 2
    clean = landed_seats - blocked
    assert len(clean) == 8
    blocked_only = blocked - landed_seats
    assert len(blocked_only) == 9
    # row-exit accounting: 11 batch rows landed + 2 older blocked rows
    landed_rows = 11  # git1 x2 + 9 singles
    help_rows = len(mixed)  # one older blocked row per mixed seat
    total_exits = landed_rows + help_rows
    assert total_exits == 13
    assert round(help_rows / len(landed_seats) * 100, 1) == 20.0
    assert round(help_rows / total_exits * 100, 1) == 15.4
    assert round(len(clean) / len(landed_seats) * 100, 1) == 80.0
    assert round(landed_rows / landed_rows * 100, 1) == 100.0
    # HELP share of blocked stock that sits in the cohort
    assert round(len(mixed) / len(blocked) * 100, 1) == 18.2


def test_clock_arithmetic_recomputed():
    batch_start = _t("2026-12-14T09:16:11Z")
    assert (_t("2026-12-14T09:16:23Z") - batch_start).total_seconds() == 12
    probe = _t("2026-12-14T09:19:06Z")
    assert (probe - _t("2026-12-14T09:16:23Z")).total_seconds() == 163
    assert (probe - batch_start).total_seconds() == 175
    p381 = _t("2026-12-14T08:34:28Z")
    assert (probe - p381).total_seconds() == 2678
    # git-clock cohort span
    gc_start = _t("2026-12-14T09:12:57Z")
    gc_end = _t("2026-12-14T09:14:13Z")
    assert (gc_end - gc_start).total_seconds() == 76
    # ranked-recipe weighted scores (weights 0.35/0.25/0.20/0.20)
    assert round(5 * .35 + 4 * .25 + 5 * .20 + 5 * .20, 2) == 4.75
    assert round(5 * .35 + 2 * .25 + 2 * .20 + 4 * .20, 2) == 3.45
    assert round(1 * .35 + 5 * .25 + 5 * .20 + 1 * .20, 2) == 2.80
    assert round(1 * .35 + 3 * .25 + 4 * .20 + 2 * .20, 2) == 2.30
    assert round(1 * .35 + 2 * .25 + 3 * .20 + 2 * .20, 2) == 1.85


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "api" + "Key" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT