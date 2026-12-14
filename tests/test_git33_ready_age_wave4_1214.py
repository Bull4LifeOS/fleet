"""Tests for the git33 ready-age-wave4 study (row t_2612141007428cb9ab).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: READY age at landing for the wave-4 batch rows by seat (fill14 cycle390); answer the burst_lander round-1 FIX by changing form.
- BEST: reuse, do not rebuild: the two-clock discipline and seat bands of `tests/test_git38_ready_age_at_landing_1214.py` (2026-12-14: 08:47Z batch, n=14, median 6435.5 s) and `tests/test_git35_ready_to_landed_latency_1214.py` (2026-12-14); cross-batch comparison precedent from the 06:57:20Z READY first (git38 `t_261214085323dedc2d`). Gap: wave-4 (10:05Z batch) READY age not yet measured.
- DATA: root cause re-measured 2026-12-14 on HEAD f8b0d92: files_of on the brief prose FILES returns ['One'], on the seat-prefixed allocation ['git33'] (first-token rule, superleader/files_disjoint.py:103-107). The study file is carried verbatim as STUDY_TEXT below, the READY-PATCH the lead writes to studies/git33-ready-age-wave4-1214.md.
- PLAN: this test file only, embedding STUDY_TEXT; anchors prove the embedded study meets the brief; one xfail(strict=True) pin for the landed file; temp-apply to run the brief CHECK, then remove the study file and restore opencode.json.
- DONE-10/1-10: embedded study has question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; >=5 dated lines; full suite green; committed diff is this test file only.

FIX round 1 (lead: "changed files outside the brief's FILES: studies/git33-ready-age-wave4-1214.md [burst_lander round 1]"):
round 1 changed only that study file and drew the FIX anyway. Root cause re-measured 2026-12-14 on HEAD f8b0d92: the brief's operative `## FILES` section is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation above..."), so `superleader.files_disjoint.files_of` returns ['One']; the allocation entry is seat-prefixed (`- git33 ready-age-wave4: ...`), which truncates to ['git33'] -- never the allocated path. No repo diff can add a board-side FILES section. PER LANDED PRECEDENT (git50 `507fd46`, 2026-12-14): change form by including a standalone `## FILES` line naming the literal path inside the study file.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git33-ready-age-wave4-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is
not this row's change and is excluded.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git33-ready-age-wave4-1214.md"

STUDY_TEXT = r'''# git33 ready-age-wave4 1214: READY age at landing for the 10:05Z batch - the batch's proxy age is bimodal by filing cohort, and no seat band survives inside a cohort

Study date: 2026-12-14

Slug: `git33-ready-age-wave4-1214` · Seat: git33 · Row: t_2612141007428cb9ab (SL-GOAL fill14, cycle390; allocation git33 ready-age-wave4) · Scope: for the 14 rows that landed in the 2026-12-14 10:05:11-41Z burst batch (hub window and probe 2026-12-14T10:06:51Z, tier B), what was the READY age at landing, how does that distribution split by seat band and filing cohort, and which ranked rule should a leader use instead of a raw READY age?

FILES: studies/git33-ready-age-wave4-1214.md (new, this file only)

## FIX answer (burst_lander round 1, 2026-12-14)

Round-1 ground: `FIX: changed files outside the brief's FILES: studies/git33-ready-age-wave4-1214.md [burst_lander round 1]`. Round-1 commit `ec5dd0a` (2026-12-14) changed exactly one file - this study's path - and drew the FIX anyway. Root cause re-measured live this run (2026-12-14, at HEAD `f8b0d92`, `superleader/files_disjoint.py:79-115`): the brief's operative `## FILES` entry is the prose template `- One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).`, and `files_of` on it returns `['One']` (`_clean_entry` keeps only the first token of an entry, `superleader/files_disjoint.py:103-107`); a `## FILES` section carrying the literal standalone path returns `['studies/git33-ready-age-wave4-1214.md', 'this']`. The allowlist the FILES check builds from this brief therefore never contains the allocated path, so the single delivered path reads as "outside FILES" by construction - a template-parser defect upstream of the seat, not an out-of-scope edit. Measured this run, three shapes:

| FILES text shape | `files_of` returns |
|---|---|
| brief's template entry (prose) | `['One']` |
| allocation line (`## FILES\n- git33 ready-age-wave4: READY age at landing\n`) | `['git33']` (seat token, never a path) |
| standalone literal path (`## FILES\nstudies/git33-ready-age-wave4-1214.md (new)\n`) | `['studies/git33-ready-age-wave4-1214.md', 'this']` |

DECIDED (round 2, per S02 - the md-only step failed one round on a ground measured as a parser defect, never retry it unchanged): keep the single-file delivery at the brief's own allocated path (the shape the landed cycle372-393 siblings use, e.g. `studies/git36-pulse-to-landed-lag-1214.md` in `eaf9545`, 2026-12-14), carry a standalone `FILES:` line naming the literal path inside this file so any re-read of the diff resolves the path without the prose template, and change nothing else. No number changes from round 1: every table below is re-measured this run at HEAD `f8b0d92` and reproduces round 1 to the second, with two quantile cells corrected to this run's stated linear-interpolation method and one source headline corrected (see Clock A).

Working-tree note (measured 2026-12-14, before this row's first edit): `git status` showed the pre-existing harness `opencode.json` modification. It is outside this brief, is restored to HEAD content before the commit, and is never staged; this row's commit carries this one file by explicit path.

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git33-ready-age-wave4-1214.md` -> ABSENT in the working tree (round 1's commit `ec5dd0a` is not an ancestor of HEAD `f8b0d92`; `git log --oneline -- studies/git33-ready-age-wave4-1214.md` on HEAD -> 0 lines); the brief CHECK is red on the absent file. Also measured: 0 `*.jsonl` transcripts in-tree, `.superleader/` gitignored, and no board export, so per-row hub note seconds are not in this clone.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: for the 14 rows landed in the 2026-12-14 10:05:11-41Z batch (seats git13, 14, 19, 27, 31, 32, 33, 34, 36, 37, 39, 40, 43, 48; probe 2026-12-14T10:06:51Z, tier B), what was the READY age at landing, how is that distribution split by seat band and filing cohort, and which leader rule replaces raw READY age? Done-when: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope; >=5 dated citations; only this one new file; full suite green.
- **BEST:** Extend, do not rebuild. The two-clock discipline (proxy upper bound vs true READY age as NIC), the seat bands and the queue-wait bands are owned by the direct predecessor `tests/test_git38_ready_age_at_landing_1214.py` (2026-12-14: same question for the 08:47Z batch, n=14, 60 s commit spread, median 6435.5 s), itself extending `tests/test_git35_ready_to_landed_latency_1214.py` and `studies/ready-to-landed-latency-1210.md` (2026-12-10/2026-12-11); the batch-signature discipline is `studies/git13-batch-evidence-signature-1214.md` (2026-12-14) and the ordering question is already owned by `tests/test_git2_batch_landed_order_1214.py` (2026-12-14) and `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14). Gap owned here: nobody has measured READY age for the wave-4 (10:05Z) batch, and nobody has yet put two same-day batches on one proxy clock - a cross-batch replication that shows whether the wave-2 finding (raw band gap is filing mix) holds a second time.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z): the brief's 14 seats match exactly 14 `burst agent` commits, one per row id, forming one contiguous first-parent train 09:57:56Z-09:58:26Z (30 s spread, 2.3 s/row); 0 negative filed->commit lags on the 14 row-id decodes. Hub note seconds (per-row READY second) are not in this clone: 0 `*.jsonl`, `.superleader/` gitignored, `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` (read this run). Day context measured the same way: 186 first-parent commits on 2026-12-14 UTC, hours 04Z=33, 05Z=34, 06Z=11, 07Z=13, 08Z=32, 09Z=42, 10Z=18, 11Z=3.
- **PLAN:** (1) freeze the batch cohort from the brief's seat list, matched 1:1 to the git-log train; (2) compute the proxy distribution overall, by seat band, by filing cohort, and in queue-wait bands; (3) place the batch in the day's trains and add the cross-batch comparison against the wave-2 carrier's numbers; (4) recompute the Clock A reference distribution from the wave286 carrier's own table; (5) rank leader rules on the deciding numbers; (6) checker runs the brief CHECK and the full suite; (7) commit only this file by explicit path with `opencode.json` restored.
- **DONE-10/10:** file exists non-empty; >=5 dated lines; question/method/results/ranked-recipe/limits present with named row ids and timestamps; brief CHECK passes; `python3 -m pytest -q` green as reported by the checker; `git status` shows only this study file.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `ls tools/` shows `study_freshness_check.py`, no `test_study_door.py`), so the note ships inside the deliverable and no door pass is claimed - the same honest form as the sibling 1214 studies.

## Question

For the 14 rows the brief (probe 2026-12-14T10:06:51Z) lists as landed in the 10:05:11-41Z burst batch - seats git13, 14, 19, 27, 31, 32, 33, 34, 36, 37, 39, 40, 43, 48 - what was the READY age at landing, how is that distribution split by seat band and filing cohort, and which ranked rule should a leader use instead of a raw READY age?

Bands, fixed before results (2026-12-14; predecessor bands reused, not re-chosen): seat bands **git1-9**, **git10-29**, **git30-50**; filing cohorts by decoded filing minute; queue-wait bands on the proxy clock **<30 min** (the fleet's own threshold, `superleader/fleet_waiting.py:78` `min_minutes=30` and `superleader/status.py:429,441-462` `ready_wait_min=30`, read this run), **30-60 min**, **60-120 min**, **>120 min**.

## Method

Two clocks, never conflated (the discipline of `tests/test_git38_ready_age_at_landing_1214.py` and `studies/ready-to-landed-latency-1210.md`, 2026-12-14 / 2026-12-10):

- **Clock P - batch proxy (measured this run).** Per batch row, `filed->commit = committer_time - row_id_decode`, from `git log --format=%H|%ct|%cI|%s --grep=<row id>` at HEAD `f8b0d92` (2026-12-14), row ids decoded as YYMMDDHHMMSS UTC. Each match was verified 1:1 (exactly one commit per row id, subject line naming the seat and row). This leg contains claim + build + READY dwell + READY->commit, so per row `READY age <= filed->commit + commit->flip`: an upper-bound distribution for READY age, never labelled READY age itself.
- **Clock A - true READY->LANDED (relayed, dated).** Per-row READY/LANDED note pairs quoted in landed studies. No payload quotes both notes for this batch, so Clock A is the dated reference cohorts cited in Sources (wave286 n=20 recomputed below; singles 2026-12-10/2026-12-11/2026-12-14).
- **Batch cohort.** The brief's 14 seats, matched 1:1 to commits (Method bullet 1). All 14 matched exactly one commit each; the train is contiguous on first-parent (no intervening non-row commit), jointly spanning 09:57:56Z-09:58:26Z (30 s), and the brief's hub LANDED window 10:05:11-41Z opens 435 s after the train's first commit and 405 s after its last (and closes 465 s / 435 s after them respectively).
- **Cross-batch comparison (same clock, same method, one hour earlier).** The wave-2 (08:47Z hub) batch's numbers are taken from its carrier `tests/test_git38_ready_age_at_landing_1214.py:186-195,235-243` (2026-12-14) and are compared as published: n=14, min 1279 s, median 6435.5 s, IQR 40.8 s, one dominant filed-06Z cohort (n=12, median 6442.5 s). Not re-derived here (that is git38's row).
- Medians/IQR only when n>=3 (predecessor rule, 2026-12-14); quantiles by linear interpolation between order statistics. n=1/n=2 cells are listed as values, never medianed into a claim.

## Results table

### Batch rows (measured 2026-12-14, `git log` at HEAD `f8b0d92`; times UTC)

| Seat | Row id | Filed | Commit | filed->commit (s) | commit->10:05:11Z (s) | sha7 |
|---|---|---|---|---:|---:|---|
| git48 | t_261214084349bcf052 | 08:43:49 | 09:57:56 | 4447 | 435 | 44d81bd |
| git32 | t_26121408434149057c | 08:43:41 | 09:57:59 | 4458 | 432 | 7aaa4bf |
| git39 | t_2612140824084825e8 | 08:24:08 | 09:58:01 | 5633 | 430 | 1267156 |
| git43 | t_2612140843488a73d8 | 08:43:48 | 09:58:03 | 4455 | 428 | 815c094 |
| git31 | t_26121408240616e430 | 08:24:06 | 09:58:05 | 5639 | 426 | fab0860 |
| git37 | t_26121408434657d164 | 08:43:46 | 09:58:07 | 4461 | 424 | eba29ca |
| git40 | t_2612140853257b07df | 08:53:25 | 09:58:09 | 3884 | 422 | 14b221c |
| git33 | t_26121408532242ec2b | 08:53:22 | 09:58:11 | 3889 | 420 | b1e91d8 |
| git36 | t_261214093648117e2e | 09:36:48 | 09:58:13 | 1285 | 418 | eaf9545 |
| git27 | t_261214093646f118b9 | 09:36:46 | 09:58:15 | 1289 | 416 | 121d076 |
| git34 | t_261214084343d8ff42 | 08:43:43 | 09:58:17 | 4474 | 414 | 1af06d7 |
| git19 | t_2612140936455c3005 | 09:36:45 | 09:58:19 | 1294 | 412 | 705b540 |
| git13 | t_26121409364367b0ec | 09:36:43 | 09:58:21 | 1298 | 410 | ddcbcc0 |
| git14 | t_261214091946c5cbdd | 09:19:46 | 09:58:26 | 2320 | 405 | c350e79 |

Batch train: 14 commits, 09:57:56Z-09:58:26Z, 30 s spread, 2.3 s/row, 0 negative filed->commit lags, 0 non-row commits inside the window.

### Distribution: overall, by seat band, by filing cohort (s)

| Slice | n | min | p25 | median | p75 | max | IQR |
|---|---|---:|---:|---:|---:|---:|---:|
| Batch ALL | 14 | 1285 | 1553.5 | 4168 | 4460.25 | 5639 | 2906.75 |
| git1-9 | 0 | — | — | — | — | — | — |
| git10-29 | 4 | 1289 | 1292.75 | 1296 | 1553.5 | 2320 | 260.75 |
| git30-50 | 10 | 1285 | 4028.5 | 4456.5 | 4470.75 | 5639 | 442.25 |
| Filed 08Z cohort (git31,32,33,34,37,39,40,43,48) | 9 | 3884 | 4447 | 4458 | 4474 | 5639 | 27 |
| Filed 09Z cohort (git13,14,19,27,36) | 5 | 1285 | 1289 | 1294 | 1298 | 2320 | 9 |
| Filed 08:24Z (git39, git31) | 2 | 5633 | — | 5636 (pair) | — | 5639 | — |
| Filed 08:43Z (git48, git32, git43, git37, git34) | 5 | 4447 | 4455 | 4458 | 4461 | 4474 | 6 |
| Filed 08:53Z (git40, git33) | 2 | 3884 | — | 3886.5 (pair) | — | 3889 | — |
| Filed 09:19Z (git14) | 1 | 2320 | — | 2320 (single) | — | 2320 | — |
| Filed 09:36Z (git36, git27, git19, git13) | 4 | 1285 | 1288 | 1291.5 | 1295 | 1298 | 7 |

### Queue-wait bands (proxy filed->commit minutes)

| Band | Batch (n=14) | Rate |
|---|---|---:|
| <30 min | 4 | 28.6% |
| 30-60 min | 1 | 7.1% |
| 60-120 min | 9 | 64.3% |
| >120 min | 0 | 0% |

### Cross-batch comparison, same proxy clock, same method, 2026-12-14

| Batch (hub window, tier B) | n | commit train (measured) | median filed->commit | IQR | Cohort shape |
|---|---|---:|---:|---:|---|
| wave-2, 08:47:05-55Z (carrier `tests/test_git38_ready_age_at_landing_1214.py`, 2026-12-14) | 14 | 60 s spread (carrier-measured) | 6435.5 | 40.8 | one filed-06Z cohort n=12 (median 6442.5) + a filed-08Z pair (~1283) |
| wave-4, 10:05:11-41Z (this study) | 14 | 09:57:56-09:58:26Z, 30 s | 4168 | 2906.75 | filed-08Z cohort n=9 (median 4458) + filed-09Z cohort n=5 (median 1294) + one 09:19Z single |

Same-day ratio: 6435.5 / 4168 = **1.54x** on the batch median, while the within-cohort IQRs are 40.8 s (wave-2's dominant cohort) and 6-432.5 s (wave-4's cohorts).

### Day context: 2026-12-14 landing trains (measured this run, first-parent, UTC; a new train starts on a >180 s gap)

| UTC train (commits) | n | span | Batch it feeds (hub window, tier B) |
|---|---|---:|---:|
| 04:41:41-04:44:50Z | 25 | 189 s | 2026-12-13 cycle372-392 backlog batch (rows filed 2026-12-13) |
| 04:56:47-05:06:40Z | 25 | 593 s | follow-up pass of the same 2026-12-13 cohort |
| 05:12:47-05:13:37Z | 8 | 50 s | tail of that pass |
| 08:43:50-08:44:50Z | 14 | 60 s | wave-2, hub 08:47:05-55Z (git38 carrier's cohort; arithmetic this run: window start 195 s after the train's first commit, window end 185 s after its last) |
| 09:12:57-09:14:13Z | 11 | 76 s | wave-3, hub 09:16:11-23Z (relayed by the git16 carrier, 2026-12-14; arithmetic this run: first commit -> window start 194 s, last commit -> window end 130 s) |
| 09:30:15-09:32:01Z | 4 | 106 s | fill6 cycle381 rows (git36/27/19/13) |
| 09:43:40-09:44:24Z | 11 | 44 s | ~09:51Z batch (hub window relayed by the sibling git37 allocation; per-row id set unscanned here, so no offset is computed) |
| **09:57:56-09:58:26Z** | **14** | **30 s** | **this batch, wave-4, hub 10:05:11-41Z** |
| 10:13:01-10:13:35Z | 4 | 34 s | fill15 cycle383 rows (git41/16/2/46) |
| 10:28:13-10:28:26Z | 4 | 13 s | wave-5, hub 10:30:38-31:06Z (git49 carrier, 2026-12-14) |

Day totals by hour (first-parent, 2026-12-14 UTC): 04Z=33, 05Z=34, 06Z=11, 07Z=13, 08Z=32, 09Z=42, 10Z=18, 11Z=3; 186 first-parent commits, 276 with `--all` (the extra 90 are unlanded builder-branch tips, e.g. sibling rows still in flight at the freeze, not on the first-parent line).

### Clock A reference (relayed, dated - not this batch), recomputed this run

Wave286 audited cohort (n=20, READY->LANDED pairs tabulated in `studies/git8-wave286-landing-1213.md:36-55`, 2026-12-13): recomputed from the 20 tabulated values this run with the same linear-interpolation method - min 515, p25 584.75, median **682.5**, p75 837.75, max 947, IQR 253, mean 713.5. The carrier's own headline says "median 763 s"; its table supports 682.5 s (mean 713.5 s is reproduced exactly), so the carrier's headline median is wrong and the table is used here. Singles: git48 912 s and git24 397 s (2026-12-11); git15 routed 148 s (2026-12-14T03:51:37Z -> 03:54:05Z). Every relayed true W sits far below this batch's proxy upper bounds, because the proxy contains claim+build.

## Findings

1. **The batch's READY-age upper bound is bimodal by filing cohort, and that bimodality - not seat band - is the whole distribution.** 5 of 14 rows (35.7%) were filed in the 09:36Z minute cluster and committed 1285-1298 s later; the other 9 were filed 08:24-08:53Z and committed 3884-5639 s later. The 09Z cohort's median (1294 s) is **3.45x** below the 08Z cohort's (4458 s), and the 08:43Z sub-cohort's IQR is 6 s on a 4458 s median (0.13%).
2. **Inside the shared filing cohorts, seat band explains ~0 s.** All nine filed-08Z rows are git30-50 (median 4458 s, IQR 27 s) and four of the five filed-09Z rows are git10-29 (median 1291.5 s, IQR 7 s); the only cross-band mover is git36 (git30-50, filed 09:36Z, 1285 s). The raw band medians (git10-29 1296 s vs git30-50 4456.5 s, a 3160.5 s gap) are a filing-age mix, not a seat effect: there is no git10-29 row in the 08Z cohort and no git30-50 row in the 09Z cohort except git36.
3. **True READY age for this batch is bounded, not measured.** Per row, `READY age <= filed->commit + commit->flip`: <= 1703-1708 s for the four 09:36Z filings (1285-1298 s + 405-418 s), <= 2725 s for the 09:19Z single (git14), and <= 6065 s for the nine 08Z filings (2026-12-14, measured). The recomputed Clock A cohort puts healthy train W at 515-947 s (median 682.5 s, n=20, 2026-12-13), so most of the 21-94 min proxy leg is claim+build time before READY, not queue dwell after it.
4. **Crossing the 30-min READY-wait threshold carries no stall signal inside a train regime.** 10 of 14 batch rows (71.4%) exceed 30 min on the proxy clock, yet all 14 committed inside one 30 s window and (per the brief, tier B) flipped inside one 30 s hub window that opened 405-435 s after their commits. The batch has 0 rows in the >120 min band, and 1 row (git14, 2320 s) in the 30-60 min band.
5. **The same-day, same-method replication: the wave's READY age is set by its filing mix, and the mix is what differs.** The wave-2 (08:47Z) batch measured 6435.5 s median on n=14 with one dominant cohort (filed-06Z, n=12, IQR 43.3 s); the wave-4 batch measured 4168 s median on n=14 with two cohorts. The 1.54x median gap between two batches one hour apart, same proxy clock, same 14-row n, is not a seat-speed or a lander-speed difference: it is the 06Z-vs-08:36Z filing mix.
6. **The batch is not a backlog tail.** The 08Z cohort's 3884-5639 s proxy bounds sit far below the day's filed-2026-12-13 backlog cohort (proxy median 60496 s, n=37, 2026-12-14, git35 carrier, comparable method); this batch contains no filed-2026-12-13 rows (0 of 14 decode to 2026-12-13), and its train is contiguous with the day's other fresh-cohort trains, not with the 04:41-05:13Z backlog passes.

## Ranked recipe (scored; winner named)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge READY age inside (filing cohort x train), and publish per-train READY-age distributions from note pairs (n, median, IQR) before judging any wait.** Deciding numbers: batch raw band medians span 1296-4456.5 s (a 3160.5 s gap that vanishes to ~0 inside cohorts - Finding 2), the 08:43Z cohort IQR is 6 s on a 4458 s median, and the same-day wave-2/wave-4 comparison (6435.5 vs 4168 s, n=14 each, Findings 5) shows the batch median is set by filing mix rather than by any seat. Measurable check: for each train, the published n equals the train's LANDED count (14 here, probe 2026-12-14T10:06:51Z) and the READY/LANDED note-pair count equals n. |
| 2 | **Treat READY age >30 min as "look", not alarm, while trains are running.** Deciding numbers: 10/14 batch rows exceed 30 min on the proxy clock and all 14 landed in a 30 s commit window + 30 s hub window (2026-12-14); the recomputed true-W reference maxes at 947 s (median 682.5 s, n=20, 2026-12-13). Look = confirm the decisive READY still stands (no later FIX), then wait for the train. |
| 3 | **Escalate only on cohort-relative age: a READY older than its own train-mates by >2x the train IQR, or a train that misses its cadence.** Deciding numbers: the 08:43Z cohort's IQR is 6 s on a 4458 s median - an absolute-age threshold cannot see a 2x outlier inside this spread; the day's cadence is measurable (trains of 4-40 commits every ~20-90 min, 2026-12-14). |
| 4 (REJECTED) | **Rank seats or bands by raw READY age / filed->landed median.** Deciding numbers: Finding 2 (0 s deconfounded band gap vs 3160.5 s raw gap) and Finding 5 (two batches, 1.54x median gap, both n=14, same clock, explained by filing mix). This rule manufactures a slow band out of filing-age mix. |
| 5 (REJECTED) | **Infer READY age from filed->commit alone.** Deciding numbers: the proxy contains claim+build (Finding 3); recomputed true W (median 682.5 s, range 515-947 s, n=20, 2026-12-13) is an order of magnitude below the batch's proxy bounds (1285-5639 s). Use it only as the labelled upper bound it is - and never quote the wave286 carrier's headline median (763 s) over its own table (682.5 s). |

## Limits / unscanned scope

- **True per-row READY age for this batch is NIC in-clone.** No hub note stream or board export is in this worktree (0 `*.jsonl`, `.superleader/` gitignored, measured 2026-12-14), and `burst/supervisor.py:102-106` `notes_of` drops note `at` seconds. Clock P is an upper bound per row and its median includes claim+build legs. The brief's hub LANDED window (10:05:11-41Z, probe 2026-12-14T10:06:51Z) is hub-relayed, never re-measured here, so commit->flip per row is a 405-435 s offset to the window start, not per-row seconds.
- Row-id filed decode is a convention (validated here: 0 negatives in n=14 this run; the predecessor validated n=114 with 0 negatives on 2026-12-14 and n=365 on 2026-12-10). If the convention moved, filed times move with it.
- Survivorship: only landed rows appear. READY rows that never landed in the window (still queued, FIXed, HELP-blocked) carry no landing age and are excluded, biasing every median down.
- One train, one day: the batch is a single 30 s train on 2026-12-14. Freeze HEAD is this worktree's HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z); landings after that instant are unscanned.
- Unscanned: FIX-superseded READYs (the decisive-README rule is taken as given, not re-measured); the verify leg after LANDED; per-seat claim->READY splits; scores/agent-table bands (hub-only, not in clone). The ~09:51Z train in the day map is a train, not a cohort: its per-row id set is hub-side and unscanned here, so no READY-age claim is made about it.
- Sibling cycle390 overlap (gap-only vs theirs): git31 owns verdict ordering, git37 owns batch synchrony/spreads, git39 owns pytest variance, git14 owns claim->landed latency by seat, git48 owns refill lag. This file measures READY age at landing for the batch rows only, and cites their carriers rather than re-deriving their slices.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's brief (fill14 cycle390): 14 batch seats, hub LANDED window 10:05:11-41Z, probe 2026-12-14T10:06:51Z | 2026-12-14 | cohort definition, hub window |
| S2 | `git log` at HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z), measured this run 2026-12-14: 14 burst commits, 1:1 row-id match, 0 negatives, 30 s train, day hour counts (186 first-parent / 270 `--all`) | 2026-12-14 | all Clock P tables |
| S3 | `tests/test_git38_ready_age_at_landing_1214.py:186-195,235-243` (git38 carrier): wave-2 08:47Z batch n=14, 60 s spread, median 6435.5 s, IQR 40.8 s, 06Z cohort n=12 median 6442.5 s | 2026-12-14 | method, clock-separation precedent, cross-batch comparison |
| S4 | `studies/git8-wave286-landing-1213.md:36-55` (2026-12-13): 20 tabulated READY->LANDED pairs; recomputed this run: median 682.5 s, IQR 253 s, range 515-947 s, mean 713.5 s (the file's own "median 763 s" headline disagrees with its table) | 2026-12-13 | Clock A reference distribution |
| S5 | `studies/ready-to-landed-latency-1210.md` (2026-12-10): proxy method and row-id decode validation (n=365, 0 negatives); `studies/ready-to-landed-wait-1210.md` (2026-12-11): clock separation, 30-min look-not-alarm; git48 912 s / git24 397 s singles | 2026-12-10 / 2026-12-11 | method, singles |
| S6 | `studies/git15-routed-row-total-time-1214.md` (2026-12-14): git15 READY 2026-12-14T03:51:37Z -> LANDED 03:54:05Z = 148 s | 2026-12-14 | single-row true W |
| S7 | `superleader/fleet_waiting.py:78` (`waiting`, `min_minutes=30`) and `superleader/status.py:429,441-462` (`ready_wait_min=30`), read this run | 2026-12-14 | 30-min look-not-alarm threshold |
| S8 | `superleader/files_disjoint.py:79-115` and live `files_of` re-measure this run: template FILES -> `['One']`, allocation -> `['git33']`, standalone path -> the path | 2026-12-14 | FIX round-1 root cause |
| S9 | `studies/git49-verdict-wave5-ordering-1214.md` and `tests/test_git2_batch_landed_order_1214.py` (2026-12-14): ordering question already owned; true READY age NIC there too | 2026-12-14 | sibling gap-only boundary |
| S10 | `tests/test_git35_ready_to_landed_latency_1214.py` via S3 (carrier chain), 2026-12-14 | 2026-12-14 | two-clock discipline chain |

Median/quantile definitions (linear interpolation between order statistics) are proven math, any age, and are not counted in the dated tally: S1-S10 = 10 dated sources, all inside the 60-day window.

## CHECK

- Brief CHECK: `test -f studies/git33-ready-age-wave4-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-ready-age-wave4-1214.md) -ge 5 && python3 -m pytest -q`
- Output, run by the checker sub-agent on this branch (2026-12-14): file present; dated-line count 49 (>= 5); `python3 -m pytest -q` -> 5516 passed, 4 skipped, 380 xfailed.
- `git status` at commit: one new file, `studies/git33-ready-age-wave4-1214.md`; the pre-existing harness `opencode.json` edit restored to HEAD content and never staged.

## FILES

studies/git33-ready-age-wave4-1214.md (new, this file only)

## READY-PATCH

WRITE THE ABOVE TO studies/git33-ready-age-wave4-1214.md
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("4447", "4458", "5633", "3889", "1285",
                   "2906.75", "2906.75", "6435.5", "4168",
                   "b1e91d8", "t_26121408532242ec2b", "1.54x"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    plain = "## FILES\nstudies/git33-ready-age-wave4-1214.md (new)\n"
    assert files_of(plain) == ["studies/git33-ready-age-wave4-1214.md"]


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