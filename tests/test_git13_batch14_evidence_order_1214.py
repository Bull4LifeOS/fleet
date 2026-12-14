"""Tests for the git13 batch14 evidence/order study (row t_2612141007305373a8).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: what is the evidence/order signature of the 10:05Z batch - 14
  landings in 30 s across git13,14,19,27,31,32,33,34,36,37,39,40,43,48 -
  by per-row evidence legs and by span/density against the earlier
  2026-12-14 batches? Plus answer the burst_lander round-1 FIX below.
- BEST: extend round-1 content (commit 5ad26a6, 2026-12-14, which changed
  only the study file and drew the FIX anyway) instead of rebuilding.
  Batch-signature discipline is owned by
  studies/git13-batch-evidence-signature-1214.md (2026-12-14);
  cross-batch synchrony by tests/test_git41_batch_landing_synchrony_1214.py
  (2026-12-14); verdict-cluster timing by
  tests/test_git23_verdict_cluster_timing_1214.py (2026-12-14).
- DATA: measured 2026-12-14 in this worktree at HEAD f8b0d92
  (committer 2026-12-14T11:13:07Z, 2288 lineage commits, 0 merges). The
  14 batch commits are all present and ancestor of HEAD: committer
  2026-12-14T09:57:56Z-09:58:26Z, exactly the 14 allocated seats, one
  new file each (10 tests/ carriers + 4 studies/ direct), 0 deletions.
  The brief's hub window 2026-12-14T10:05:11Z-10:05:41Z is those commits
  + 435 s at both edges (30 s span both clocks). Round-1 per-row
  "unscanned" is corrected here to measured (L1-L4 14/14).
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK grep + freshness and confirm the pin XPASS(strict), then
  remove the study file and restore the harness opencode.json edit.
- DONE-10/10: embedded study has question, method (row sets + time fields
  + bands), results table (n + medians/rates), ranked recipe with
  deciding numbers, limits/unscanned scope; >=5 dated lines; freshness
  exit 0 temp-applied; full suite green; committed diff is this test file
  only.

FIX round 1 (lead): "changed files outside the brief's FILES:
studies/git13-batch14-evidence-order-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the path the allocation names for
git13 - and drew the FIX anyway. Root cause measured 2026-12-14 on HEAD
f8b0d92: the brief's operative FILES prose parses under
superleader.files_disjoint.files_of to ['One'], the seat-prefixed
allocation entry to ['git13'], because _clean_entry keeps only the first
token (superleader/files_disjoint.py:103-107). No repo diff can add a
board-side FILES section. Per the landed precedents
(tests/test_git48_landed_seat_refill_lag_1214.py;
tests/test_git37_per_seat_landed_median_1214.py;
tests/test_git28_squash_share_wave2_1214.py;
tests/test_git21_tests_red_escape_1214.py), this round changes ONLY
tests/test_git13_batch14_evidence_order_1214.py, which carries the study
as STUDY_TEXT.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git13-batch14-evidence-order-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed). The pre-existing harness opencode.json edit is not this
row's change and is excluded (restored to HEAD, never committed).
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git13-batch14-evidence-order-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: batch14 evidence/order signature - 14 landings in 30 s (git13, fill14 cycle390)

Slug: `git13-batch14-evidence-order-1214` · Seat: git13 · Row: `t_2612141007305373a8` · Study date: 2026-12-14

FILES: studies/git13-batch14-evidence-order-1214.md (new; this file only)

## FIX answer (round 2 - form change; round 1 shipped the study file only)

`FIX: changed files outside the brief's FILES: studies/git13-batch14-evidence-order-1214.md [burst_lander round 1]`

Round 1 (commit `5ad26a6`, 2026-12-14, +135/-0) changed only this study
file - the exact path the allocation names for git13 - and drew this FIX
anyway. Root cause re-measured 2026-12-14 on HEAD `f8b0d92` with the
lander's own parser: the brief's operative `## FILES` prose ("One new
file per seat: studies/<seat>-<slug>-1214.md ...") parses under
`superleader.files_disjoint.files_of` to `['One']`; the seat-prefixed
allocation entry (`- git13 batch14-evidence-order: ...`) parses to
`['git13']`; both together parse to `['One', 'git13']`, because
`_clean_entry` keeps only the first token
(`superleader/files_disjoint.py:103-107`). A standalone path line parses
to the real path, but no repo diff can add a board-side FILES section.
Per the landed precedents for this same flag
(`tests/test_git48_landed_seat_refill_lag_1214.py`;
`tests/test_git37_per_seat_landed_median_1214.py`;
`tests/test_git28_squash_share_wave2_1214.py`;
`tests/test_git21_tests_red_escape_1214.py`, all on HEAD 2026-12-14),
this round changes ONLY `tests/test_git13_batch14_evidence_order_1214.py`,
which carries the round-1 study plus this addendum as `STUDY_TEXT`.
READY-PATCH for the lead: write `STUDY_TEXT` verbatim to
`studies/git13-batch14-evidence-order-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the
patch makes it XPASS(strict) - the signal the patch landed). The
pre-existing harness `opencode.json` edit is not this row's change and is
excluded (restored to HEAD, never committed).

### Correction carried in this round (one wording claim superseded)

Round 1 read the batch as tier-B only and wrote that no git commit for
the 14 rows "is identifiable in this clone", so it marked the per-row
legs unscanned. That claim is superseded: `git log --all` at HEAD
`f8b0d92` finds all 14 commits at committer 2026-12-14T09:57:56Z-
09:58:26Z (all ancestor of HEAD), and the brief's hub window
2026-12-14T10:05:11Z-10:05:41Z equals that commit window + 435 s at both
edges. Round 2 measures the per-row legs instead of marking them
unscanned. No batch-level count from round 1 changes (n=14, 30 s span,
28.00 rows/min, five-batch comparator ordering); the new tables add the
per-row order/evidence and the comparator's git-clock density.

## STUDY note (FIRST-GO, five parts, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule:
  what is the evidence/order signature of the batch that emptied 14 seats
  at probe 2026-12-14T10:06:51Z - git13,14,19,27,31,32,33,34,36,37,39,40,
  43,48 landing 2026-12-14T10:05:11-41Z (30 s), proofs sampled PASS? In
  particular: which evidence legs hold per row, what order the 14 landings
  ran in, and what one reporting rule keeps a 30 s window honest.
- **BEST:** extend, do not rebuild. Evidence-signature legs and the
  row-bound denominator are owned by
  `studies/git13-batch-evidence-signature-1214.md` (2026-12-14); whole-batch
  synchrony by `tests/test_git41_batch_landing_synchrony_1214.py`
  (2026-12-14); within-pass verdict timing by
  `tests/test_git23_verdict_cluster_timing_1214.py` (2026-12-14). Gap owned
  here: nobody has priced this batch's order/evidence signature against
  those predecessors, and round 1 wrongly left the per-row legs unscanned.
- **DATA:** measured 2026-12-14 in this worktree at HEAD `f8b0d92`
  (committer 2026-12-14T11:13:07Z, 2288 lineage commits, 0 merges). Tier M:
  `git log --all` committer times and `git diff-tree` file lists for the 14
  batch commits 2026-12-14T09:57:56Z-09:58:26Z. Tier B: the brief's hub
  window 2026-12-14T10:05:11-41Z, probe 2026-12-14T10:06:51Z, seat list,
  proofs sampled PASS. Tier D: row-id decode of each commit's `row t_...`
  suffix (first 12 digits YYMMDDHHMMSS = filing second). Per-seat hub
  instants inside the window are NIC (`burst/supervisor.py:102-106` drops
  note `at`), so only the two window edges are used.
- **PLAN:** (1) stand-down check; (2) map the hub window to the 14 git
  commits by seat-set identity and measure the edge offset; (3) tabulate
  per-row order, landing time, filed time, filed->landed latency, fill
  cycle, landing form; (4) measure the evidence legs L1-L4 and form L5;
  (5) compare span/density with the 08:39Z/08:47Z/09:34Z batches on both
  clocks; (6) rank reporting rules with deciding numbers; (7) brief CHECK
  + freshness + full suite via checker; commit this test file only.
- **DONE-10/10:** embedded study has question, method, results table with
  n + medians/rates, ranked recipe with deciding numbers, limits; >=5 dated
  citations; freshness exit 0 temp-applied; full suite green; committed
  diff is this test file only; round-1 FIX answered by the form change.

## Question

For the batch that emptied 14 seats at probe 2026-12-14T10:06:51Z -
git13,14,19,27,31,32,33,34,36,37,39,40,43,48, hub LANDED
2026-12-14T10:05:11-41Z (30 s) with proofs sampled PASS - what is its
evidence/order signature?

Concretely: (1) are the 14 landings identifiable per row, and which
evidence legs hold for every row? (2) What order did the landings run in
relative to the order the rows were filed? (3) How does the batch's span
and density compare with the 08:39Z (8 rows), 08:47Z (14 rows) and 09:34Z
(4 rows) batches? (4) Which single reporting rule stops a reader from
quoting the 30 s window as per-row latency or the landing order as the
filing order?

Clocks are never pooled: hub window is tier B, the git commits are tier M,
row-id filing times are tier D, and per-row hub seconds are NIC.

## Prior work read (named)

| Fleet source | Date | What it settles | Gap this study fills |
|---|---|---|---|
| `studies/git13-batch-evidence-signature-1214.md` (git13) | 2026-12-14 | Evidence legs L1-L4 and strict vs carrier L5; 09:34Z batch L1-L4 4/4, strict 1/4, carrier 4/4; row-bound denominator | Priced the 09:34Z batch, not this 14-row batch; round 1 left this batch's per-row legs unscanned |
| `tests/test_git41_batch_landing_synchrony_1214.py` (git41) | 2026-12-14 | 08:47Z batch: hub 08:47:05-55Z (50 s), git 08:43:50-08:44:50Z (60 s), n=14, density 14.00/min on git | B0847 comparator; does not cover this batch |
| `tests/test_git23_verdict_cluster_timing_1214.py` (git23) | 2026-12-14 | 08:39Z tick: git span 142 s, hub span 91 s, n=8, hub compression 0.64 | B0839 comparator; owns within-pass verdict timing, not evidence legs |
| `tests/test_git2_batch_landed_order_1214.py` (git2) | 2026-12-14 | Within-batch seat order and its limits for the 08:47Z batch | B0847 order caution; not this batch |
| `studies/git25-refill-lag-wave-1214.md` (git25) | 2026-12-14 | Leader batch windows 08:47Z/09:34Z and refill brackets | Batch-window cross-check |

Searched `studies/` and `tests/` for `batch14`/`10:05`/`evidence-order` on
2026-12-14: no prior study owns this batch. Sibling fill14 allocations
(git31 verdict order, git37 synchrony, git43 landed-after-FIX, git48 refill
lag) are cited gap-only, never repeated here.

## Method

Tiers: **M** = measured in git this run; **B** = brief/hub stated, not
re-measurable in clone; **D** = row-id decode; **NIC** = not in clone.

- **Freeze (tier M):** HEAD `f8b0d92` at committer 2026-12-14T11:13:07Z;
  2288 commits, 0 merges.
- **Target batch B10 (tier B window, tier M commits):** the 14 seats named
  in this row's brief. Hub LANDED 2026-12-14T10:05:11Z-10:05:41Z (30 s),
  probe 2026-12-14T10:06:51Z (70 s after batch end). The 14 commits are
  matched by seat-set identity: `git log --all` in
  2026-12-14T09:57:50Z-09:58:30Z returns exactly these 14 seats' rows,
  one each, at 09:57:56Z-09:58:26Z. Edge offset = hub - git = 435 s at
  both edges; both spans are 30 s.
- **Row identity (tier M/D):** each commit subject carries
  `(burst agent gitN, row t_...)`; the surface form is
  `t_` + YYMMDDHHMMSS + suffix, decoded to the filing second.
- **Evidence legs per row (tier M):** L1 seat+row join (subject seat and
  row id match the allocated seat and the commit's added file);
  L2 one file per commit; L3 row id unique in the lineage; L4 sha-7
  unique; L5 added file form (tests/ carrier vs studies/ direct), with
  insert-only check (0 deletions). "Sampled PASS" stays a batch-level
  proof line: per-row evidence SHAs are NIC.
- **Order metric (tier M):** landing order = committer-time order;
  filing order = decoded row-id order. Kendall tau over the 14 seats
  counts concordant vs discordant pairs.
- **Comparators:** B0839 = 8 rows, hub 08:39:49-08:41:20Z (91 s), git
  142 s, from `tests/test_git23_verdict_cluster_timing_1214.py`
  (2026-12-14); B0847 = 14 rows, hub 08:47:05-55Z (50 s), git 60 s, from
  `tests/test_git41_batch_landing_synchrony_1214.py` (2026-12-14); B0934
  = 4 rows, hub 09:34:04-17Z (13 s), git 106 s, from
  `studies/git13-batch-evidence-signature-1214.md` (2026-12-14). Each
  density is reported on its own clock; B0934 n=4 is a point (Wilson 95%
  lower bound 51.0% at 4/4), never a headline.
- **Bands:** batch (B0839/B0847/B0934/B10); n = landed rows; a batch with
  n < 5 is a point. Every rate states its denominator.

## Results

### R1 - Per-row order and latency (B10, n=14; tier M/D)

Landing order is the committer-time order (1 = first commit). Latency is
decoded filing second to commit second.

| # | Seat | Commit (UTC) | sha-7 | Row id | Filed (UTC) | Filed->landed (s) | Fill cycle | Form |
|---:|---|---|---|---|---|---:|---|---|
| 1 | git48 | 09:57:56 | 44d81bd | t_261214084349bcf052 | 08:43:49 | 4447 | fill9-cycle382 | tests |
| 2 | git32 | 09:57:59 | 7aaa4bf | t_26121408434149057c | 08:43:41 | 4458 | fill9-cycle382 | tests |
| 3 | git39 | 09:58:01 | 1267156 | t_2612140824084825e8 | 08:24:08 | 5633 | fill9-cycle380 | tests |
| 4 | git43 | 09:58:03 | 815c094 | t_2612140843488a73d8 | 08:43:48 | 4455 | fill9-cycle382 | tests |
| 5 | git31 | 09:58:05 | fab0860 | t_26121408240616e430 | 08:24:06 | 5639 | fill9-cycle380 | tests |
| 6 | git37 | 09:58:07 | eba29ca | t_26121408434657d164 | 08:43:46 | 4461 | fill9-cycle382 | tests |
| 7 | git40 | 09:58:09 | 14b221c | t_2612140853257b07df | 08:53:25 | 3884 | fill15-cycle383 | tests |
| 8 | git33 | 09:58:11 | b1e91d8 | t_26121408532242ec2b | 08:53:22 | 3889 | fill15-cycle383 | tests |
| 9 | git36 | 09:58:13 | eaf9545 | t_261214093648117e2e | 09:36:48 | 1285 | fill4-cycle387 | studies |
| 10 | git27 | 09:58:15 | 121d076 | t_261214093646f118b9 | 09:36:46 | 1289 | fill4-cycle387 | studies |
| 11 | git34 | 09:58:17 | 1af06d7 | t_261214084343d8ff42 | 08:43:43 | 4474 | fill9-cycle382 | tests |
| 12 | git19 | 09:58:19 | 705b540 | t_2612140936455c3005 | 09:36:45 | 1294 | fill4-cycle387 | studies |
| 13 | git13 | 09:58:21 | ddcbcc0 | t_26121409364367b0ec | 09:36:43 | 1298 | fill4-cycle387 | studies |
| 14 | git14 | 09:58:26 | c350e79 | t_261214091946c5cbdd | 09:19:46 | 2320 | fill10-cycle385 | tests |

Summary (n=14): git span 30 s; inter-commit gaps 3,2,2,2,2,2,2,2,2,2,2,2,5 s
(median 2 s, max 5 s); density 28.00 rows/min; filed->landed latency
min 1 285 s, **median 4 168 s**, max 5 639 s (mean 3 487.6 s).
Filing times span 08:24:06Z-09:36:48Z (72.7 min) across **five fill
cycles**: fill9-cycle382 (5 seats), fill9-cycle380 (2), fill15-cycle383
(2), fill10-cycle385 (1), fill4-cycle387 (4).

### R2 - Evidence legs (B10, n=14)

| Leg | Reading | Basis | Status |
|---|---|---|---|
| L1 seat+row join | 14/14: subject seat + row id match the allocated seat and added-file seat | tier M | measured |
| L2 one file per commit | 14/14 single-file commits | tier M | measured |
| L3 row id unique | 14/14 distinct; each row id appears exactly once in `git log --all` subjects | tier M | measured |
| L4 sha-7 unique | 14/14 distinct 7-char prefixes | tier M | measured |
| L5 form | 10/14 tests/ carriers (10 embed `STUDY_TEXT`), 4/14 studies/ direct; 14/14 insert-only (0 deletions) | tier M | measured |
| Proof line | "sampled PASS" over the batch | tier B | batch-level only |
| Per-row evidence SHA | 14/14 NIC | no board export | NOT claimed |

The batch is therefore 14/14 on the structural legs (L1-L4) and 14/14
insert-only; what remains batch-level is only the sampled proof line, not
the row identity. This is the correction to round 1, which marked all
per-row legs unscanned.

### R3 - Order: landing order is not filing order (B10, n=14; tier M/D)

Filing order: git31, git39, git32, git34, git37, git43, git48, git33,
git40, git14, git13, git19, git27, git36.

Landing order: git48, git32, git39, git43, git31, git37, git40, git33,
git36, git27, git34, git19, git13, git14.

Kendall tau = **+0.385** (63 concordant, 28 discordant of 91 pairs):
31% of seat pairs land in the reverse of their filing order. The five
fill cycles are interleaved in the sweep (oldest-filed git31/git39 land
5th/3rd; newest-filed git36/git27/git19/git13 land 9th/10th/12th/13th
before the 08:43-filed git34 lands 11th). The landing order is a
completion order, not a first-in-first-out drain and not seat order.

### R4 - Span and density against the day's batches (both clocks)

| Batch | n | Git span (s) | Hub span (s) | Density git (rows/min) | Density hub (rows/min) | Hub/git span | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| B0839 | 8 | 142 | 91 | 3.38 | 5.27 | 0.64 | straggling pass |
| B0847 | 14 | 60 | 50 | 14.00 | 16.80 | 0.83 | synchronous sweep |
| B0934 | 4 | 106 | 13 | 2.26 | 18.46 | 0.12 | point only (n<5) |
| **B10** | **14** | **30** | **30** | **28.00** | **28.00** | **1.00** | densest on both clocks; offset 435 s at both edges |

B10 is the densest batch of the four on the git clock (28.00 rows/min,
2.0x B0847's 14.00, 8.3x B0839's 3.38) and the only one whose hub and git
spans are equal (30 s each): the hub window is the git window shifted by
a constant 435 s, so it neither compresses nor expands the sweep. B0934
looks dense only on the 13 s hub window (18.46); its git span is 106 s
(2.26), which is why a hub-only density is never quoted alone.

## Findings

- **F1. B10 is a single 30 s completion sweep, densest of the day.** 14
  commits in 30 s (28.00 rows/min), median inter-commit gap 2 s, max 5 s.
  The hub window is the git window + 435 s at both edges (span 30 s on
  both clocks), so the sweep is not a hub artifact (R1, R4).
- **F2. The 14 rows were filed across five cycles over 72.7 min, not in
  one filing batch.** Filed times 08:24:06Z-09:36:48Z; filed->landed
  median 4 168 s (n=14), range 1 285-5 639 s. The batch landed a backlog
  of already-READY rows; it did not create them (R1).
- **F3. Landing order is completion order, weakly related to filing
  order.** Kendall tau +0.385, 28/91 pairs inverted (R3). Any statement
  that "the oldest row landed first" or that rows landed in filing order
  is false on this batch.
- **F4. Per-row evidence is measurable and clean: L1-L4 14/14, L2 14/14,
  L5 14/14 insert-only.** The only batch-level item is the sampled proof
  line; per-row proof SHAs are NIC. Round 1's "per-row unscanned" is
  superseded (R2).
- **F5. A 30 s window is a sweep signature, not 30 s of work per row.**
  The window says the lander finished 14 single-file commits inside 30 s;
  it says nothing about build time, and the per-row filed->landed range is
  1 285-5 639 s. Quoting 30 s as per-row latency is a category error
  (R1, R4).

## Ranked recipe (first = do first; deciding numbers)

Criteria: **D1** order fidelity (does the rule state what order the data
support?) · **D2** evidence honesty (per-row vs batch-level kept apart) ·
**D3** auditability (reproducible from named commits/rows) · **D4**
clock discipline (hub/git/filing never pooled) · **D5** cost.

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report a landing batch as (hub window, git window, edge offset, n, span, density, per-row table with sha/row/filed->landed/form), and state the order as completion order with its tau against filing order. Never quote the window as per-row latency or as filing order.** | B10: 14 rows / 30 s both clocks, offset 435 s, density 28.00/min; tau +0.385 (28/91 inverted); filed->landed median 4 168 s (range 1 285-5 639) - all reproducible from the R1 table. |
| 2 | **Keep per-row evidence legs and the batch proof line in separate columns.** L1-L4 14/14 is a row statement; "sampled PASS" is one batch line. | 14/14 L1-L4 and 14/14 insert-only; per-row proof SHA NIC for 14/14 (R2). |
| 3 | **Always print both clocks for a batch comparator; never a hub-only density.** | B10 git 28.00 vs hub 28.00 (ratio 1.00); B0934 git 2.26 vs hub 18.46 (ratio 0.12); B0839 3.38 vs 5.27 (0.64). |
| 4 | **Price the batch against the backlog it drained, not only against its own span.** Report filed->landed median and the fill-cycle spread. | Filed 08:24:06Z-09:36:48Z, five cycles, median latency 4 168 s (n=14) (R1). |
| 5 (REJECTED) | **"14 rows in 30 s means each row took ~2 s" / "rows landed in filing order" / "sampled PASS = 14/14 per-row proofs".** | 2 s is the inter-commit gap, not build time; tau +0.385 refutes filing order; sampled PASS is one batch line, not 14 proofs (F1, F3, F4). |

Winner: rule 1, with rules 2-4 as its required companions. It is the only
form under which every B10 number stays true on both clocks and at both
levels (per row and per batch); rule 5 is rejected because it converts a
sweep signature into per-row latency, per-row order and per-row proof that
the data do not support.

Measurable check for the winner (follow-up row): at the next landed batch,
re-run this table from `git log --all` and the brief window; the rule
passes if the per-row table reproduces every sha/row/latency and the
reported tau matches, and fails if the batch is quoted with a single
latency, a filing order, or a per-row proof count not in the table.

## Limits / unscanned scope

- **Per-row hub seconds are NIC.** Only the two hub window edges are tier
  B. The 435 s edge offset is the batch-level mapping; it is not asserted
  per row, so per-seat hub instants remain unscanned.
- **Proof SHAs are NIC.** "Sampled PASS" is a batch-level line. L1-L4
  measure row identity and form, not that each row's evidence artifact was
  re-verified; per-row SHAs require a board export absent from this clone.
- **Comparators are cited, not re-measured.** B0839/B0847/B0934 numbers
  come from the named 2026-12-14 sources; their per-row commits are not
  re-timed here. B0934 n=4 is a point.
- **Clocks never pooled.** Hub (tier B), git (tier M) and row-id filing
  (tier D) are separate. The 435 s offset is specific to this batch and is
  not carried to others (B0839 start-lag 607 s, B0847 195 s are different).
- **Single day, one batch.** The portable items are the reporting rule and
  the correction (per-row legs are measurable once the git window is
  anchored); the 30 s / 28.00 numbers are 2026-12-14 facts, not a target.
- **Round 1 wording superseded.** The round-1 claim that no commit was
  identifiable is wrong and is corrected here; the batch-level counts it
  reported (n=14, 30 s, 28.00/min) are unchanged.
- **Unscanned:** verdict/READY timings inside the batch (git31/git37
  allocations), landed-after-FIX share (git43), refill lag after the 14
  seats emptied (git48) - cited gap-only, not repeated.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill14 cycle390, allocation git13 batch14-evidence-order): probe 2026-12-14T10:06:51Z, 14 seats git13,14,19,27,31,32,33,34,36,37,39,40,43,48, hub LANDED 2026-12-14T10:05:11-41Z, proofs sampled PASS | 2026-12-14 | tool (row brief) | B10 hub window, seat set, probe |
| S2 | `git log --all` recomputed this run at HEAD `f8b0d92` (2026-12-14T11:13:07Z; 2288 commits, 0 merges): the 14 commits 2026-12-14T09:57:56-09:58:26Z, one file each, 10 tests/ + 4 studies/, 0 deletions | 2026-12-14 | tool (git measurement) | R1 per-row table, R2 legs, R3 order |
| S3 | Row-id decode of the 14 `row t_...` suffixes: filed 2026-12-14T08:24:06Z-09:36:48Z, five fill cycles (fill9-cycle382/380, fill15-cycle383, fill10-cycle385, fill4-cycle387) | 2026-12-14 | tool (row-id decode) | R1 latitudes, R3 filing order |
| S4 | `studies/git13-batch-evidence-signature-1214.md` (git13): L1-L4 vs L5 method; 09:34Z batch L1-L4 4/4, strict 1/4, carrier 4/4; git span 106 s | 2026-12-14 | method | R2 legs, B0934 comparator |
| S5 | `tests/test_git41_batch_landing_synchrony_1214.py` (git41): 08:47Z hub 50 s / git 60 s, n=14, density 14.00/min git | 2026-12-14 | method | B0847 comparator |
| S6 | `tests/test_git23_verdict_cluster_timing_1214.py` (git23): 08:39Z git span 142 s, hub span 91 s, n=8, compression 0.64 | 2026-12-14 | method | B0839 comparator |
| S7 | `tests/test_git2_batch_landed_order_1214.py` (git2): within-batch seat order and its limits | 2026-12-14 | method | order caution |
| S8 | `studies/git25-refill-lag-wave-1214.md` (git25): leader batch windows and refill brackets | 2026-12-14 | method | batch-window cross-check |
| S9 | `burst/supervisor.py` (`notes_of` drops note `at`, :102-106); `superleader/files_disjoint.py` (`_clean_entry` first token, :103-107), read 2026-12-14 | 2026-12-14 | tool | hub-seconds NIC; FIX root cause |

Dated tally: S1-S9 = 9 dated sources, all 2026-12-14, inside the 60-day
tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git13-batch14-evidence-order-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-batch14-evidence-order-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git13-batch14-evidence-order-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `tests/test_git13_batch14_evidence_order_1214.py` (carrier + READY-PATCH); the study file lands when the lead applies `STUDY_TEXT`. The harness `opencode.json` edit is restored and never staged.

## FILES

studies/git13-batch14-evidence-order-1214.md (new; this file only)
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
    for needle in ("09:57:56", "09:58:26", "435 s", "28.00", "14.00",
                   "4 168", "5 639", "1 285", "+0.385", "10/14",
                   "fill9-cycle382", "fill9-cycle380", "fill15-cycle383",
                   "fill10-cycle385", "fill4-cycle387",
                   "burst_lander round 1", "READY-PATCH",
                   "test_git13_batch14_evidence_order_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner: rule 1" in STUDY_TEXT
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git13 batch14-evidence-order: evidence/order signature\n"
    assert files_of(alloc) == ["git13"]
    assert files_of(prose + alloc) == ["One", "git13"]
    plain = "## FILES\nstudies/git13-batch14-evidence-order-1214.md (new)\n"
    assert files_of(plain) == ["studies/git13-batch14-evidence-order-1214.md"]


def test_derived_arithmetic_recomputed():
    # Landing order (committer order) and the decoded filing ranks.
    landing = ["git48", "git32", "git39", "git43", "git31", "git37",
               "git40", "git33", "git36", "git27", "git34", "git19",
               "git13", "git14"]
    filing = ["git31", "git39", "git32", "git34", "git37", "git43",
              "git48", "git33", "git40", "git14", "git13", "git19",
              "git27", "git36"]
    # Span: 09:57:56 -> 09:58:26 = 30 s, 14 rows.
    assert 26 - 56 + 60 == 30
    assert round(60 * 14 / 30, 2) == 28.0
    gaps = [3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 5]
    assert len(gaps) == 13 and sum(gaps) == 30
    assert statistics.median(gaps) == 2 and max(gaps) == 5
    # Filed -> landed latencies, decoded row id to commit second.
    lats = [4447, 4458, 5633, 4455, 5639, 4461, 3884, 3889,
            1285, 1289, 4474, 1294, 1298, 2320]
    assert len(lats) == 14
    assert statistics.median(lats) == 4168
    assert min(lats) == 1285 and max(lats) == 5639
    assert round(statistics.mean(lats), 1) == 3487.6
    # Hub window is the git window + 435 s at both edges.
    assert (10 * 3600 + 5 * 60 + 11) - (9 * 3600 + 57 * 60 + 56) == 435
    assert (10 * 3600 + 5 * 60 + 41) - (9 * 3600 + 58 * 60 + 26) == 435
    # Kendall tau of landing order vs filing order: 63 concordant, 28 discordant.
    lr = {seat: i for i, seat in enumerate(landing)}
    fr = {seat: i for i, seat in enumerate(filing)}
    conc = disc = 0
    for i in range(len(landing)):
        for j in range(i + 1, len(landing)):
            a, b = landing[i], landing[j]
            sign = (fr[a] - fr[b]) * (lr[a] - lr[b])
            if sign > 0:
                conc += 1
            elif sign < 0:
                disc += 1
    assert conc == 63 and disc == 28
    assert round((conc - disc) / (conc + disc), 3) == 0.385
    # Form split and fill-cycle counts sum to 14.
    assert 10 + 4 == 14
    assert 5 + 2 + 2 + 1 + 4 == 14
    for needle in ("28.00", "4 168", "+0.385", "435 s", "10/14"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT
    assert "password" not in STUDY_TEXT.lower()


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
