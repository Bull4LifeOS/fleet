"""Tests for the git39 wave49 brief-mirror lag study (row t_261214065722bebdab).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: BRIEF-MIRROR lag (filed -> first BRIEF-MIRROR note) for the
  round-49 filings of 2026-12-14, compared with the fill19 lags;
  answer the burst_lander round-2 FIX on this row.
- BEST: test-only READY-PATCH carrier per the landed precedents
  tests/test_git50_fleet_table_gaps_audit_1214.py (git50, commit
  507fd46, 2026-12-14), tests/test_signal_calibration_1210.py
  (git32), tests/test_drain12_composition_1210.py (git10) and
  tests/test_lander_census_refresh.py (git4) -- same root cause,
  same brief family (fillB cycle372 prose FILES).
- DATA: re-measured 2026-12-14 on HEAD d3bd1c3. fill19g stamps
  studies/git8-wave286-landing-1213.md:69-76 (2026-12-13) plus the
  git32 point studies/git32-pulse-claim-lag-1214.md:5 (2026-12-14);
  general quantiles studies/git16-mirror-lag-quantiles-1214.md:93-110
  (2026-12-14); round-49 rows decoded from their ids and commits
  98b53d8/de939a0/83c700f/a71188a/efb72ec plus brief commits
  4af5a48/5f890b9/0e091bc/ca5fbf3 (all 2026-12-14). Mirror instants
  for round-49: 0/5 quoted in-clone (grep studies/tests/docs,
  2026-12-14); notes_of drops the event 'at'
  (burst/supervisor.py:102-106).
- PLAN: this test file only, embedding STUDY_TEXT as the
  READY-PATCH; anchors recompute every median from the raw stamps;
  one xfail(strict=True) pin for the landed file; temp-apply to run
  the brief CHECK and the freshness tool, then remove the temp file.
- DONE-10/10: embedded study has question, method, results table
  (n + medians/rates), ranked recipe winner 4.25, limits; >=5 dated
  lines; full suite green; committed diff is this test file only
  (harness opencode.json reverted, never committed).

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git39-wave49-brief-mirror-lag-1214.md [burst_lander round 2]"):
the round-1 study-file-only diff drew this FIX because files_of on
the brief's prose FILES returns ['One'] and on the seat-prefixed
allocation entry ['git39'] (superleader/files_disjoint.py:103 keeps
only the first token). No repo diff can add a board-side FILES
section, so this round changes form, not content.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git39-wave49-brief-mirror-lag-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is
not this row's change and is excluded.
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git39-wave49-brief-mirror-lag-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git39 wave49 brief-mirror lag (cycle372 fillB)

Slug: `git39-wave49-brief-mirror-lag-1214` . Seat: git39 . Row: t_261214065722bebdab . Cycle: 372 fillB

Study date: 2026-12-14.

FILES: studies/git39-wave49-brief-mirror-lag-1214.md (new, this file only)

## FIX answer (round 2 -- changes form; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git39-wave49-brief-mirror-lag-1214.md [burst_lander round 2]`

Root cause re-measured 2026-12-14 on HEAD `d3bd1c3`: this row's brief operative `## FILES` section reads "One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row)", so `files_of` returns `['One']`; the allocation entry is seat-prefixed (`- git39 wave49-brief-mirror-lag: ...`), which `_clean_entry` truncates to `['git39']` -- it keeps only the first token (`superleader/files_disjoint.py:103`, read 2026-12-14). A standalone `## FILES` line returns the real path. No repo diff can add a board-side FILES section. Per the precedent landed today for the sister fillB row (`tests/test_git50_fleet_table_gaps_audit_1214.py`, git50, commit `507fd46`, 2026-12-14; also `tests/test_signal_calibration_1210.py` git32, `tests/test_drain12_composition_1210.py` git10, `tests/test_lander_census_refresh.py` git4), this round changes ONLY `tests/test_git39_wave49_brief_mirror_lag_1214.py`, which carries the study as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git39-wave49-brief-mirror-lag-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) -- the signal the patch landed). The pre-existing harness `opencode.json` edit is not this row's change and is excluded (reverted before commit, 2026-12-14).

## STUDY note (FIRST-GO, written before the first edit on this round)

- ASKS: one dated-evidence study answering "what is the BRIEF-MIRROR lag (filed -> first BRIEF-MIRROR note) for the round-49 filings, against the fill19 lags?" Deliverable is one new file `studies/git39-wave49-brief-mirror-lag-1214.md`; measure only, no engine/bot code, per the brief KEEP rules (2026-12-14).
- BEST: reuse-after-audit. The lag definition and the general fast-batch distribution are owned by `studies/git16-mirror-lag-quantiles-1214.md` (git16, 2026-12-14), which explicitly EXCLUDES fill19+ (only BURST->READY bounds, line 158-161 there) -- that exclusion is this study's gap. The fill19g per-row stamps are owned by `studies/git8-wave286-landing-1213.md` (git8, 2026-12-13); the fifth fill19g point by `studies/git32-pulse-claim-lag-1214.md` (git32, 2026-12-14). No prior study quotes a round-49 mirror instant (glob `studies/*wave49*` = 0, grep 2026-12-14); `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14) measures the same era filed->commit only, never the mirror leg.
- DATA: measured 2026-12-14 in this checkout (HEAD `d3bd1c3`). Round-49 cohort = the 5 SL-PLAN rows filed 2026-12-14T06:37:56-58Z (git5 t_261214063756bf7d2c, git6 t_2612140637571ea650, git7 t_2612140637570013ea, git8 t_261214063757f83bb1, git9 t_261214063758dc1ce3; filed decoded from row-id prefix, the convention used throughout `studies/`). Plan commits `98b53d8` (A B), `de939a0` (I), `83c700f` (C D), `a71188a` (E F), `efb72ec` (G H) and brief commits `4af5a48`, `5f890b9`, `0e091bc`, `ca5fbf3` give first-commit upper bounds. Mirror instants live hub-side in row `events[].at`, but `notes_of` drops `at`, keeping only `{by, note}` (`burst/supervisor.py:102-106`, read 2026-12-14) -- the standing defect that makes round-49 mirror lag NIC in-clone (0/5 quoted, grep of `studies/ tests/ docs/` 2026-12-14).
- PLAN: (1) fix the lag definition from the two owning studies; (2) recompute fill19g filed->mirror and 404->mirror from the quoted stamps; (3) decode round-49 filed times and first-commit bounds from git; (4) state the round-49 mirror lag as a bound, never an imputed point; (5) rank the measurement recipe through the hub export path, no table hand-edits; (6) checker runs the brief CHECK, the freshness tool and the full suite.
- DONE-10/10: file exists (via READY-PATCH, see FIX answer); >=5 dated citations; results table with n + medians per cohort; ranked recipe with named winner + deciding numbers; limits/unscanned stated; committed diff is the test carrier only; full suite green.

## Question

For a row filed by the leader, the BRIEF-MIRROR lag is `first BRIEF-MIRROR note at - filed_at` -- the time until the board-visible sign that the brief is readable lands (`studies/mirror-note-cadence-1210.md:96-99` definition, restated `studies/git16-mirror-lag-quantiles-1214.md:47-50`). Two questions: (a) what were the fill19 lags on this clock, and (b) what can be said -- measured, not inferred -- about the round-49 filings of 2026-12-14T06:37:56-58Z? A trap in both directions: quoting filed->commit as if it were filed->mirror, and reporting round-49 mirror lag as "about the same as fill19" when no round-49 mirror instant is quoted anywhere in this clone.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git16-mirror-lag-quantiles-1214.md` (git16, 2026-12-14) -- owns the definition, the general uncensored distribution (n=12, median 626 s), the fill8 2 s batch-spread signature, and the exclusion of fill19+ that this study fills.
2. `studies/git8-wave286-landing-1213.md` (git8, 2026-12-13) -- owns the four fill19g rows' full stamp chains (filed, BURST-404, BRIEF-MIRROR, pulse, SEEN), lines 69-76.
3. `studies/git32-pulse-claim-lag-1214.md` (git32, 2026-12-14) -- owns the fifth fill19g mirror instant (git32 row BRIEF-MIRROR 2026-12-13T11:01:41Z, line 5) and the mirror->pulse leg.
4. `studies/fill19-fill27-landed-rate-1212.md` (2026-12-12) -- the OTHER "fill19" (cycle114): no mirror stamps at all; owned clocks are filed->commit 2136-2165 s (n=9) and commit->flip, lines 126 and 165-166. Disambiguated below, never merged with fill19g.
5. `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14) -- same-day cohort P (git1-9, filed >= 2026-12-14T04:08:51Z, n=19, filed->commit median 2120 s, lines 64-66): confirms round-49 rows are inside cohort P and that Dec-14 studies quote filed->commit, not mirror instants.
6. `studies/mirror-note-cadence-1210.md` (2026-12-10) -- owns the three-timestamp definition and the fill8 batch evidence.
7. Brief of this row (2026-12-14) -- allocation line for git39, zero-open probe 2026-12-14T06:55:57Z, and the round-49 filing window (git1-9 seen 06:22-06:38Z per the git36 allocation line).

## Method

Lag definition: filed->mirror = (first BRIEF-MIRROR note `at`) - `filed_at` (`studies/mirror-note-cadence-1210.md:96-99`, 2026-12-10). Repair leg: BURST-404->mirror, never conflated with filed->mirror. Filed times: quoted stamps where a study gives them, else row-id prefix decode `t_YYMMDDHHMMSS` (labelled derived; the convention every Dec-14 `studies/` file uses, e.g. `studies/git8-prefill-row-outcomes-1214.md:35`, 2026-12-14). Mirror times: hub row `events[].at` -- in-clone only where a landed study quotes the stamp; otherwise the row is reported as a bound (filed < mirror <= first claim <= first commit) or NIC, never imputed.

Cohorts:
- C-GEN: general sample owned by git16 (2026-12-14): fill8 wave (8 rows) + 4 single-row points, uncensored n=12, plus 1 right-censored.
- C-F19G: fill19g wave286 (2026-12-13): 4 rows with full quoted chains + git32's quoted mirror instant with derived filed. n=5 filed->mirror, n=4 for the 404 leg.
- C-F19: fill19 cycle114 (2026-12-12): mirror NIC (0 stamps); filed->commit clock only. Included because the brief says "fill19 lags" and this cohort is the other bearer of that name.
- C-R49: round-49 SL-PLAN rows (2026-12-14): 5 rows filed 06:37:56-58Z; mirror NIC in-clone (0/5 quoted, grep 2026-12-14); filed->first-commit upper bound per row from git.

Bands (same band edges as git16, 2026-12-14): B1 fast batch filed->mirror <= 743 s; B2 slow tail 743 s < lag < 14455 s; B3 censored >= 14455 s. Medians are ordinary sample medians recomputed from the raw stamps quoted below -- every derived number in this study is recomputed in the carrier test (`tests/test_git39_wave49_brief_mirror_lag_1214.py`, 2026-12-14).

## Results table (measured in-clone 2026-12-14; raw stamps named per cohort)

| Cohort (filed window) | Clock | n | Median | Range | Band |
|---|---|---:|---:|---|---|
| C-GEN general, 2026-12-10 to 2026-12-12 (`git16:93-110`) | filed->mirror | 12 (+1 censored >=14455 s) | **626 s** (p25 626, p75 627, p90 731) | 299-1780 s | B1: 11/12; B2: 1/12; B3: 1/13 censored |
| C-F19G fill19g, 2026-12-13 10:47:51-10:48:09Z (`git8-wave286:69-76`, `git32:5`) | filed->mirror | 5 | **814 s** | 812-829 s | B2: 5/5 (all just above the B1 edge) |
| C-F19G repair leg (same rows) | BURST-404->mirror | 4 | **779 s** | 752-793 s | -- |
| C-F19 cycle114, 2026-12-12 (`fill19-fill27:165-166`) | filed->mirror | 0 of 19 quoted | NIC | -- | unscanned |
| C-F19 cycle114 (same cohort) | filed->commit | 9 | mean 2153.4 s | 2136-2165 s | different clock -- not a mirror lag |
| C-R49 round-49, 2026-12-14 06:37:56-58Z (this study, from git) | filed->mirror | 0 of 5 quoted | NIC; median upper bound **2141 s** (filed->first commit) | bound range 1195-2195 s | unscanned |

C-F19G raw stamps (all 2026-12-13, `studies/git8-wave286-landing-1213.md:71-74` and `studies/git32-pulse-claim-lag-1214.md:5`): git8 filed 10:47:51 -> mirror 11:01:40 = 829 s; git23 10:48:04 -> 11:01:37 = 813 s; git26 10:48:05 -> 11:01:39 = 814 s; git29 10:48:07 -> 11:01:41 = 814 s; git32 filed 10:48:09 (derived) -> 11:01:41 = 812 s. Sorted [812, 813, 814, 814, 829], median 814 s. Repair leg 404->mirror: [784, 752, 774, 793], median 779 s. Mirror batch spread: 11:01:37 -> 11:01:41 = **4 s across 5 rows** -- one batched writer pass, the same signature as fill8's 2 s spread over 8 rows (`studies/git16-mirror-lag-quantiles-1214.md:112-117`, 2026-12-14).

C-R49 raw rows (filed decoded from row id; first commit from `git log --all`, re-run 2026-12-14): git5 t_261214063756bf7d2c filed 06:37:56Z, first commit `5f890b9` 07:13:08Z = 2112 s; git6 t_2612140637571ea650 filed 06:37:57Z, first commit `4af5a48` 07:14:32Z = 2195 s; git7 t_2612140637570013ea filed 06:37:57Z, first commit `0e091bc` 07:14:17Z = 2180 s; git8 t_261214063757f83bb1 filed 06:37:57Z, first commit `a71188a` 06:57:52Z = 1195 s; git9 t_261214063758dc1ce3 filed 06:37:58Z, first commit `ca5fbf3` 07:13:39Z = 2141 s. Sorted [1195, 2112, 2141, 2180, 2195], median 2141 s. Filing spread 06:37:56 -> 06:37:58 = **2 s across 5 rows**. Mirror instants quoted in `studies/ tests/ docs/` for these 5 row ids on 2026-12-14: **0/5** (grep, this study). The two Dec-14 studies that name these rows quote filed/commit/LANDED stamps only (`studies/git8-prefill-row-outcomes-1214.md:37-39,81-82`; `studies/git4-claim-to-landed-wave-1214.md:42,204`, both 2026-12-14).

Deciding numbers:

- **fill19g vs general:** median 814 s vs 626 s = **+188 s (+30.0%)**, and the whole fill19g cohort sits in B2 while 11/12 of C-GEN sits in B1. The repair leg explains it: filed->404 is short (stamps above: 21-61 s), so 779 s of the 814 s median is 404->mirror -- fill19g paid for an unreadable `brief_rel` at filing (`studies/git8-wave286-landing-1213.md:76,84`, 2026-12-13).
- **Batch signature is cohort-invariant:** mirror spread 2 s (fill8, 8 rows) and 4 s (fill19g, 5 rows); round-49 filing spread is also 2 s. A mirror lag is therefore a pass-cadence number, not a per-row service time -- comparing round medians across cohorts compares when the writer pass ran, not how fast rows were served.
- **Round-49 bound is too loose to rank:** median upper bound 2141 s is **2.6x** the fill19g filed->mirror median (2141/814 = 2.63). filed->first-commit contains claim + agent work + commit batching; a bound 2.6x the comparator seconds proves nothing about the mirror leg's position inside it.
- **Clock-conflation trap, measured:** C-F19's filed->commit mean is 2153.4 s (n=9, range 2136-2165) while its mirror leg is NIC, and C-R49's filed->first-commit median is 2141 s while its mirror leg is NIC. Two cohorts with near-identical observable commit clocks and zero mirror stamps: the commit clock carries no information about the mirror leg. Any study quoting round-49 "mirror lag ~2141 s" would be fabricating the leg.
- **Coverage is the round-49 result:** mirror stamps quoted in-clone -- C-GEN 12 self-selected points (2026-12-10 to 2026-12-12), C-F19G 5/5 measured rows (2026-12-13), C-R49 **0/5 (0%)** (2026-12-14). The lag did not become unmeasurable because it changed; it became unmeasurable because no Dec-14 study quoted the hub `events[].at` stamps, and `notes_of` (`burst/supervisor.py:102-106`) structurally drops them.

## Findings

F1. **The fill19 filed->mirror lag is 814 s median (n=5, 812-829 s), 30% above the general 626 s median, because fill19g rows were filed with an unreadable brief and paid a 779 s repair leg** (`studies/git8-wave286-landing-1213.md:69-76`, 2026-12-13). The other "fill19" (cycle114, 2026-12-12) has no mirror stamps at all -- "the fill19 lag" is ambiguous until the cohort is named, and only fill19g carries a mirror measurement.

F2. **Round-49 mirror lag is NIC in-clone (0/5 quoted on 2026-12-14), bounded above by filed->first-commit: median bound 2141 s, range 1195-2195 s.** Reporting a point value for round-49 would require hub `events[].at` (or a study quoting them); neither exists in this checkout. The honest round-49 sentence is the bound plus the coverage failure (F3).

F3. **The measurement gap is structural, not accidental:** `notes_of` discards the event timestamp (`burst/supervisor.py:102-106`, read 2026-12-14), no board export is committed (glob `**/*.jsonl` / `**/*.sqlite*` = 0, re-measured 2026-12-14), and the BRIEF-MIRROR writer itself is not in-tree (`studies/git16-mirror-lag-quantiles-1214.md:167-168`, 2026-12-14). Every future round repeats this NIC unless the export or the reducer lands first.

F4. **Mirror lag is a batch-pass cadence (2-4 s spread within a cohort), so cross-round comparisons shorter than one pass interval are noise.** fill8 median 626 s and fill19g median 814 s differ mainly by when the pass ran relative to filing plus, for fill19g, the 404 repair leg -- not by per-row handling.

## Ranked recipe: measure round-49 exactly, then keep it measurable (scored; winner named)

Weights: measurability 0.35, lag reduction 0.25, cheapness 0.25, safety 0.15. Scores 1-5 (5 best; cheapness scored as cheapness).

| Rank | Rule | Meas. | Lag | Cheap | Safe | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Export the 5 round-49 rows with events intact, then compute filed->mirror per row.** `export_rows(board, path)` writes "every row ... as the backend reports them, notes included" (`superleader/board_transfer.py:139-145`, read 2026-12-14); `Board.row(id)` reads one row (`superleader/board.py:360-368` per the 2026-12-14 reader pass). From `events[].at` take filed_at and the first BRIEF-MIRROR note per row t_261214063756bf7d2c / ...571ea650 / ...570013ea / ...57f83bb1 / ...58dc1ce3, and stamp the 5 lags into a follow-up note. Deciding numbers: it is the only step that converts the 0/5 NIC into a measured median for the actual round-49 rows, and it needs no code change. | 5 | 3 | 4 | 5 | **4.25** |
| 2 | **Quote mirror stamps in the round's own landing study, as fill19g's study did** (`studies/git8-wave286-landing-1213.md:71-74`, 2026-12-13). Zero code; the next round's stamps are readable in-clone the day they land. Scores below the export because it only helps future rounds -- round-49's stamps are already unquoted and ageing. | 4 | 1 | 5 | 5 | **3.65** |
| 3 | **Fix the reducer: keep `at` in `notes_of` and add a first-BRIEF-MIRROR reducer** (defect at `burst/supervisor.py:102-106`, read 2026-12-14; reducer debt named at `studies/mirror-note-cadence-1210.md:208-213`). Durable for every future round, but it is a code row with tests, sequenced after the one-shot export defines the target shape. | 5 | 1 | 3 | 4 | **3.35** |
| 4 (REJECTED) | **Publish a round-49 mirror lag imputed from filed->commit (median bound 2141 s).** Fabricates the leg: C-F19 measured filed->commit mean 2153.4 s with mirror NIC (`studies/fill19-fill27-landed-rate-1212.md:165-166`, 2026-12-12), proving the commit clock carries no mirror information. Rejected on measurability alone. | 1 | 1 | 5 | 1 | **2.00** |

Winner: rule 1. It is the only candidate that both measures the actual round-49 rows (turning the 2141 s bound into 5 exact lags) and requires no code change or new convention. Rule 2 is its zero-cost sequel for future rounds; rule 3 makes the measurement durable in-tree once the export proves the shape. Rule 4 is rejected: 2141 s is a filed->first-commit median, and quoting it as a mirror lag would repeat the clock-conflation F1/F2 warn against.

Measurable check for the winner (DONE WHEN for its follow-up row): a dated note lists, per round-49 row id, filed_at, first BRIEF-MIRROR `at`, and the derived lag in seconds; the 5 lags' median is recomputed from those stamps; any row with no BRIEF-MIRROR event is named by id as censored, never dropped silently.

## Limits / unscanned scope (stated honestly)

- Round-49 mirror instants were **not read** in this worktree (no hub fetch, no export run): the NIC verdict is "0/5 quoted in this clone on 2026-12-14", measured by grep, not "the hub has no stamps". Rule 1 above is exactly the unscanned step.
- C-R49 covers only the 5 SL-PLAN rows (areas A B / C D / E F / G H / I). The 5 briefs those plans filed (Feed commit `d3bd1c3`, 2026-12-14, deleting the 5 `docs/next_rows/` plan files) are a second round-49 cohort whose mirror stamps are equally unscanned here; their filed times are not decoded in this study.
- Filed times are row-id decodes (derived), not board stamps; if the id convention differs from `created_at`, every derived filed->mirror point (git32 in C-F19G, all of C-R49's bounds) shifts by the same offset. The 4 full-chain fill19g rows use quoted created stamps and are immune.
- C-GEN's median 626 s is dominated by fill8 (8 of 12 points, `studies/git16-mirror-lag-quantiles-1214.md:93-106`, 2026-12-14); the +30% fill19g comparison inherits that small-sample fragility.
- The mirror writer is not in-tree (`studies/git16-mirror-lag-quantiles-1214.md:167-168`): this study measures cadence and coverage from quoted stamps, not the writer's cause or schedule.
- No code, hub row, or other study was changed by this row; the carrier test and this embedded text are the whole diff (READY-PATCH applies the study file).

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days of the reference date (after 2026-10-15); method sources within 2 years (after 2024-12-14).

- tool: brief of row t_261214065722bebdab (git39 allocation, zero-open probe 2026-12-14T06:55:57Z, git36 round-49 window 06:22-06:38Z) -- 2026-12-14 -- row t_261214065722bebdab brief (hub)
- tool: `burst/supervisor.py` `notes_of` drops event `at` (lines 102-106); brief fetch and unreadable-brief seal (lines 96-99, 470-476 per the 2026-12-14 reader pass) -- 2026-12-14 -- `burst/supervisor.py:96-99,102-106` (this repo, re-read 2026-12-14)
- tool: `superleader/board_transfer.py` `export_rows` writes full rows notes included (lines 139-145) -- 2026-12-14 -- `superleader/board_transfer.py:139-145` (this repo, re-read 2026-12-14)
- tool: `superleader/files_disjoint.py` `_clean_entry` keeps only the first token (line 103) -- the FIX root cause -- 2026-12-14 -- `superleader/files_disjoint.py:95-110` (this repo, re-read 2026-12-14)
- tool: git round-49 plan commits `98b53d8` A B, `de939a0` I, `83c700f` C D, `a71188a` E F, `efb72ec` G H and brief commits `4af5a48`, `5f890b9`, `0e091bc`, `ca5fbf3`, Feed `d3bd1c3` -- 2026-12-14 -- this worktree, `git log --all` re-run 2026-12-14
- tool: git50 test-carrier precedent for this brief family, commit `507fd46` -- 2026-12-14 -- `tests/test_git50_fleet_table_gaps_audit_1214.py:1-39,49-63` (this repo)
- method: mirror-lag quantiles study (definition, C-GEN n=12 median 626 s, fill8 2 s spread, fill19+ exclusion) -- 2026-12-14 -- `studies/git16-mirror-lag-quantiles-1214.md:47-50,91-117,158-168` (this repo), row t_261214 (git16 cycle355/fill4)
- method: wave286 landing study (fill19g full stamp chains, lines 69-76; batch state line 78) -- 2026-12-13 -- `studies/git8-wave286-landing-1213.md:65-78,82-84` (this repo)
- method: pulse-claim-lag study (git32 mirror instant 2026-12-13T11:01:41Z, line 5; mirror-before-pulse lines 139-142) -- 2026-12-14 -- `studies/git32-pulse-claim-lag-1214.md:5,139-142` (this repo), row t_2612140235159d8121
- method: fill19/fill27 landed-rate study (cycle114: filed->commit 2136-2165 s mean 2153.4 s n=9, line 165-166; board-flipped 3/19 line 126) -- 2026-12-12 -- `studies/fill19-fill27-landed-rate-1212.md:126,165-166` (this repo)
- method: prefill row-outcomes study (cohort P n=19 filed->commit median 2120 s, lines 64-66; named round-49 rows lines 37-39, 81-82) -- 2026-12-14 -- `studies/git8-prefill-row-outcomes-1214.md:35-40,64-66,81-82` (this repo)
- method: mirror note cadence study (three-timestamp definition lines 96-99; fill8 batch lines 129-135; reducer debt lines 208-213) -- 2026-12-10 -- `studies/mirror-note-cadence-1210.md:96-101,129-135,208-213` (this repo)
- method: claim-to-landed wave study (named rows t_261214063757f83bb1 / t_2612140637431a8f4e LANDED stamps 2026-12-14T06:59:50-53Z, lines 42 and 204) -- 2026-12-14 -- `studies/git4-claim-to-landed-wave-1214.md:42,204` (this repo)

In-threshold tally: 13 dated rows, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git39-wave49-brief-mirror-lag-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-wave49-brief-mirror-lag-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git39-wave49-brief-mirror-lag-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git39-wave49-brief-mirror-lag-1214.md (new, this file only)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _secs(hhmmss):
    return datetime.strptime(hhmmss, "%H:%M:%S").replace(
        tzinfo=timezone.utc).timestamp()


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("**814 s**", "**626 s**", "median upper bound **2141 s**",
                   "0/5", "NIC", "d3bd1c3"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.25**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT
    assert "export_rows" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git39 wave49-brief-mirror-lag: BRIEF-MIRROR lag\n"
    assert files_of(alloc) == ["git39"]
    plain = "## FILES\nstudies/git39-wave49-brief-mirror-lag-1214.md (new)\n"
    assert files_of(plain) == ["studies/git39-wave49-brief-mirror-lag-1214.md"]


def test_fill19g_lags_recomputed_from_raw_stamps():
    # Filed -> mirror, 2026-12-13 (git8-wave286:71-74 + git32:5).
    pairs = [("10:47:51", "11:01:40"), ("10:48:04", "11:01:37"),
             ("10:48:05", "11:01:39"), ("10:48:07", "11:01:41"),
             ("10:48:09", "11:01:41")]
    lags = [int(_secs(m) - _secs(f)) for f, m in pairs]
    assert lags == [829, 813, 814, 814, 812]
    assert statistics.median(lags) == 814
    assert max(lags) - min(lags) == 17
    # Mirror batch spread: 11:01:37 -> 11:01:41 across the 5 rows.
    assert int(_secs("11:01:41") - _secs("11:01:37")) == 4
    # Repair leg BURST-404 -> mirror.
    leg = [int(_secs(m) - _secs(b)) for b, m in
           [("10:48:36", "11:01:40"), ("10:49:05", "11:01:37"),
            ("10:48:45", "11:01:39"), ("10:48:28", "11:01:41")]]
    assert leg == [784, 752, 774, 793]
    assert statistics.median(leg) == 779


def test_round49_bounds_recomputed():
    # Filed (row-id decode, 2026-12-14) -> first commit, in seconds.
    lags = [2112, 2195, 2180, 1195, 2141]
    assert statistics.median(lags) == 2141
    assert min(lags) == 1195 and max(lags) == 2195
    # Filing spread 06:37:56 -> 06:37:58 across the 5 rows.
    assert int(_secs("06:37:58") - _secs("06:37:56")) == 2
    # Bound vs fill19g comparator: 2141 / 814 = 2.63x (study says 2.6x).
    assert round(2141 / 814, 2) == 2.63
    # fill19g vs general: 814 vs 626 = +188 s = +30.0%.
    assert 814 - 626 == 188
    assert round((814 - 626) / 626 * 100, 1) == 30.0


def test_derived_arithmetic_recomputed():
    # Winner: 5*.35 + 3*.25 + 4*.25 + 5*.15.
    assert round(5 * 0.35 + 3 * 0.25 + 4 * 0.25 + 5 * 0.15, 2) == 4.25
    # Rank 2 (quote stamps): 4*.35 + 1*.25 + 5*.25 + 5*.15.
    assert round(4 * 0.35 + 1 * 0.25 + 5 * 0.25 + 5 * 0.15, 2) == 3.65
    # Rank 3 (reducer fix): 5*.35 + 1*.25 + 3*.25 + 4*.15.
    assert round(5 * 0.35 + 1 * 0.25 + 3 * 0.25 + 4 * 0.15, 2) == 3.35
    # Rank 4 (rejected imputation): 1*.35 + 1*.25 + 5*.25 + 1*.15.
    assert round(1 * 0.35 + 1 * 0.25 + 5 * 0.25 + 1 * 0.15, 2) == 2.00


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
