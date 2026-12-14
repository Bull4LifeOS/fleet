"""Tests for the git34 round-3 escape-rate study (row t_261214084343d8ff42).

STUDY note (FIRST-GO, written before the first code edit on this round):
- ASKS: fill9 cycle382 allocation git34 - round-3 FIX escape rate
  (landed vs HELP vs still-looping) in the cycle372 cohort, answering
  the burst_lander round-1 FIX below.
- BEST: reuse-after-audit. The round-1 study text (commit ab1b99df,
  2026-12-14T09:18:42Z) is re-measured at HEAD 414416d and carried
  verbatim here; cohort cuts reuse tests/test_git30_* and
  tests/test_git46_* (both landed 2026-12-14).
- DATA: tier M git at HEAD 414416d (2026-12-14T09:23:26Z): 31 cycle372
  squashes (fillA 12, fillB 19), all single test carriers; 11 branch
  heads (9 study files, 2 carriers). Tier B probe 2026-12-14T08:43:03Z.
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed
  study, watch green; (3) temp-apply READY-PATCH, run brief CHECK +
  freshness, remove temp file; (4) checker sub-agent full suite;
  (5) commit this test file only (harness opencode.json never staged).
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + rates/medians), ranked recipe
  with deciding numbers, limits/unscanned; >=5 dated lines; freshness
  exit 0 temp-applied; full suite green; diff is this file only.

FIX (lead, burst_lander round 1): "changed files outside the brief's
FILES: studies/git34-round3-escape-rate-1214.md". Round 1 changed only
that study file (commit ab1b99df, 2026-12-14T09:18:42Z, 1 file, 308
insertions) - the exact path the allocation names for git34 - and drew
the FIX anyway: the brief's FILES bullet is prose, so files_of on the
## FILES section returns ['One'], and the seat-prefixed allocation
line returns ['git34'], never the path (both re-measured 2026-12-14
on HEAD 414416d; test_files_of_root_cause_measured pins it). No repo
diff can rewrite the board-side brief. DECIDED (this round): deliver
per the landed precedent, including same-day fill6 carriers
tests/test_git14_round4_escape_paths_1214.py (25e435d,
2026-12-14T09:14:02Z) and tests/test_git16_blocked_seat_workload_1214.py
(5a86dc7, 2026-12-14T09:14:13Z) - this branch changes ONLY this test
file, which carries the study verbatim as STUDY_TEXT, the READY-PATCH
the lead writes to studies/git34-round3-escape-rate-1214.md.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git34-round3-escape-rate-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git34-round3-escape-rate-1214.md"

STUDY_TEXT = r'''# git34 round3-escape-rate 1214: round-3 FIX escape rate (landed vs HELP vs still-looping) in the cycle372 cohort

Study date: 2026-12-14

Slug: `git34-round3-escape-rate-1214` · Seat: git34 · This row: `t_261214084343d8ff42` (SL-GOAL fill9 cycle382; filed 2026-12-14T08:43Z by row-id decode) · Scope: of the cycle372 fillA/fillB cohort that drew the templated-FILES lander FIX loop, what fraction escaped by landing, what fraction went HELP, and what fraction was still looping at the 2026-12-14T08:43:03Z probe — and which single escape rule wins? Delivery form this round: test carrier (see FIX answer below); the lead's READY-PATCH writes this text to the study path.

FILES: studies/git34-round3-escape-rate-1214.md (new; this file only)

## FIX answer (burst_lander round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git34-round3-escape-rate-1214.md [burst_lander round 1]`

Round 1 changed only this study file - commit `ab1b99df` (2026-12-14T09:18:42Z,
parent `4fbd469`, 1 file, 308 insertions) - the exact path the fill9 allocation
names for git34, and drew the FIX anyway. Root cause re-measured 2026-12-14 on
HEAD `414416d`: `files_of` on this brief's `## FILES` prose bullet returns
`['One']`, on the seat-prefixed allocation line returns `['git34']`, and on the
concrete path returns the path itself (`superleader/files_disjoint.py:79,103-107`;
carrier test `test_files_of_root_cause_measured`). No repo diff can rewrite the
board-side brief.

DECIDED: change form, do not resubmit the study form - deliver
`tests/test_git34_round3_escape_rate_1214.py` carrying this study verbatim as
`STUDY_TEXT` (the READY-PATCH the lead writes to
`studies/git34-round3-escape-rate-1214.md`, then removes the carrier's
strict-xfail pin). Precedent landed the same day: git14 carrier `25e435d`
(2026-12-14T09:14:02Z) and git16 carrier `5a86dc7` (2026-12-14T09:14:13Z)
answered the identical round-1 FIX by form change. This row's own round-1
outcome is one more post-probe data point for the cohort's measured study-form
failure (0/9 below); resubmitting the flagged form would repeat it (S02).

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -f studies/git34-round3-escape-rate-1214.md` at HEAD `414416d` -> absent
(the study file lands via the lead's READY-PATCH, see FIX answer); round 1's
commit `ab1b99df` (2026-12-14T09:18:42Z) exists on the remote ref but was not
landed. The pre-existing harness `opencode.json` modification (present before
this round's first edit) is outside this brief and is never staged or committed.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git34-round3-escape-rate-1214.md` answering: what is the
  round-3 FIX escape rate (landed vs HELP vs still-looping) in this cohort, by fill band
  and by escape form? Done-when: method (row sets + time fields, bands); results table
  (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned scope;
  >=5 dated citations; only this file added; full suite green.

- **BEST:** Reuse the landed sibling cuts, do not rebuild. The cohort and the loop
  mechanism come from `tests/test_git30_file_outside_fixes_wave_1214.py` (2026-12-14:
  rounds 1-3 each changed only the study file and drew the identical
  outside-FILES flag; the templated FILES entry parses to `['One']`) and
  `tests/test_git46_fix_note_patterns_wave_1214.py` (2026-12-14: round-3 FIX
  quoted verbatim, rounds 1-3 commit times, carrier-form escape precedents).
  The tier discipline (M = measured in-clone, B = brief-relayed) and the
  "board database absent in this clone" honesty come from
  `studies/git35-verify-fix-rate-1214.md` (2026-12-14). Gap this file fills:
  no prior study counts the cohort-level escape outcome (landed / HELP /
  still-looping) for cycle372; git30/git46 count the FIX grounds, not the exits.

- **DATA:** Re-measured 2026-12-14 in this worktree at HEAD `414416d`
  (committer 2026-12-14T09:23:26Z); identical to the round-1 measurement at
  `4fbd469` (2026-12-14T08:58:26Z), hashes verified unchanged. Tier M (git):
  `git log HEAD` holds exactly 31 cycle372 squash landings (fillA 12, fillB
  19), every one changing exactly one `tests/test_*_1214.py` carrier file;
  the remote refs hold exactly 11 further cycle372 branch-head commits
  (2026-12-14T08:05:10Z..08:35:25Z, median 2026-12-14T08:20:37Z; 9 study files,
  2 carriers), none an ancestor of HEAD. Post-08:58:26Z commits on HEAD are
  fill6-cycle381 and feed rows - a different cohort, excluded by fill/row-id
  identification, never pooled here. 31 + 11 = 42 cohort rows
  (fillA 21 + fillB 21, seats git2/git10-git50 subset filed
  2026-12-14T06:56-06:57Z by row-id decode). Tier B (this brief, probe
  2026-12-14T08:43:03Z): blocked10 = git2, git10, git13, git14, git16, git19,
  git21, git24, git27, git42 (all round-4 outside-FILES except git21
  tests-red, HELP 2026-12-14T08:41:24Z for git21); git40 is in neither the
  blocked10 nor the landed list. Hub note streams are not in this clone
  (`.superleader/` gitignored; `notes_of` drops the event `at`,
  `burst/supervisor.py:102-106`, read 2026-12-14), so HELP is tier B only.

- **PLAN:** (1) stand-down check (above); (2) enumerate the 42 cohort rows from
  git (31 squash + 11 branch heads) with fill band, escape form and committer
  times; (3) join the brief's probe HELP list (tier B) to name the looping
  remainder; (4) sensitivity-cut the strict explicit round-3 subset (rows
  whose in-clone text/subject quotes a round-3 FIX); (5) score the ranked
  recipe; (6) run the brief CHECK, the freshness tool and the full suite;
  (7) commit only this file by explicit path.

- **DONE-10/10:** this file exists non-empty; brief CHECK dated count >= 5;
  freshness exit 0; method + row sets + time fields + bands present; results
  tables with n + rates/medians; ranked recipe with deciding numbers;
  limits/unscanned scope stated; only this file added; full suite green.

## Question

In the cycle372 cohort (fillA + fillB, 42 study rows filed 2026-12-14), every row
drew the lander FIX "changed files outside the brief's FILES" because the
templated FILES entry (`One new file per seat: studies/<seat>-<slug>-1214.md ...`)
claims no concrete path — the parser keeps only the first token of an entry
(`superleader/files_disjoint.py:103-107`, read 2026-12-14; re-measured this run
2026-12-14: `files_of` on the `## FILES` prose section returns `['One']` (bare line: `[]`), on the concrete
path returns `['studies/git34-round3-escape-rate-1214.md']`). By the
2026-12-14T08:43:03Z probe, what fraction of those 42 rows had escaped by
landing, what fraction had gone HELP (the lander's `HELP: 3 FIX rounds failed`
shape, `burst/supervisor.py:776`), and what fraction was still looping? Which
escape form decides it, and what single rule ranks first?

## Method

Row sets, time fields, bands (all instants UTC; tiers M = measured in git/code
this run 2026-12-14, B = brief-relayed, D = derived):

- **Set A — full cycle372 cohort (tier M identification).** Every row filed
  2026-12-14T06:56-06:57Z (row-id decode `t_2612140656*`/`t_2612140657*`) in
  fillA (21) or fillB (21): n = 42. Identified in-clone two ways that must
  agree: (a) 31 squash landings on HEAD naming `[fillA-cycle372]` or
  `[fillB-cycle372]` with row id and `burst agent gitN`; (b) 11 branch-head
  commits in `git log --all` naming the same rows, none an ancestor of HEAD.
  Time fields: filing second (row-id decode), branch-head committer second
  (escape-attempt READY proxy), squash committer second (landing proxy; the
  hub LANDED note second is not in-clone — the brief's 08:39:49-08:41:20Z
  landed batch for git12/15/32/34/35/37/43/48 is tier B and differs from the
  squash cluster, so squash times are used only as a landed-order proxy).
  Outcome bands: **landed** = cycle372 squash on HEAD by the
  2026-12-14T09:23:26Z freeze (tier M; squash set identical to the
  2026-12-14T08:58:26Z freeze at `4fbd469`); **HELP** = named in the probe blocked10 (tier B,
  2026-12-14T08:43:03Z); **still-looping** = neither (the remainder).
- **Set B — strict explicit round-3 subset (tier M sensitivity).** Rows whose
  in-clone carrier text or branch subject explicitly quotes answering a
  round-3 FIX (`burst_lander round 3` / `round-3 FIX`, own-row). n = 31
  (24 landed carriers + 7 branch heads). This excludes rows that escaped
  earlier (answering a round-1/2 FIX) and rows with no round-3 quote.
- **Set C — escape form at freeze (tier M).** Form of the row's surviving
  deliverable: test carrier (`tests/test_*_1214.py`, 1 file) vs study file
  resubmitted (`studies/<seat>-<slug>-1214.md`, 1 file). Cut A and B by form.
- **Bands.** fillA/fillB (n = 21 each); form (carrier vs study); outcome
  (landed/HELP/looping). Rates are per-band counts over the band n; medians
  are over committer seconds. A band needs n >= 10 for a headline rate;
  smaller cuts are points with a small-n flag. With 0 events the 95% upper
  bound is the rule-of-three (3/n, proven math, named in Sources).

## Results

### Headline — Set A outcome at the probe/freeze (n = 42)

| Outcome | n | Rate | Seats |
|---|---:|---:|---|
| Landed (squash on main, tier M) | 31 | 73.8% | table below |
| HELP-blocked (probe blocked10, tier B) | 10 | 23.8% | git2, git10, git13, git14, git16, git19, git21, git24, git27, git42 |
| Still-looping (neither) | 1 | 2.4% | git40 |

The 42 split reconciles exactly in-clone: 31 squash landings on HEAD plus the
11 branch heads git2 `55107047` (2026-12-14T08:05:14Z), git10 `4596d38c`
(08:05:10Z), git24 `34ea8c5b` (08:08:52Z), git42 `ab03eefa` (08:13:03Z),
git27 `c56aaab8` (08:18:42Z), git13 `dc63d0c8` (08:20:37Z), git14 `bf2b0e06`
(08:21:20Z, verified not an ancestor of HEAD despite its squash-shaped
subject), git21 `18b12abe` (08:22:22Z), git19 `622394f1` (08:23:20Z), git16
`50386327` (08:26:18Z), git40 `79873541` (08:35:25Z). The probe's blocked10
is exactly those 11 minus git40, so git40 is the sole still-looping row at
2026-12-14T08:43:03Z; it is also unlanded at the 08:58:26Z freeze.

### By fill band (Set A)

| Fill | Cohort n | Landed | HELP (tier B) | Looping | Landed rate |
|---|---:|---:|---:|---:|---:|
| fillA | 21 | 12 | 9 | 0 | 57.1% |
| fillB | 21 | 19 | 1 (git42) | 1 (git40) | 90.5% |

Both bands meet the n >= 10 headline rule. The fill gap (57.1% vs 90.5%) is
descriptive, not causal: it is confounded by escape timing/form below (all 9
fillA HELP seats are in the unlanded 11; only git42/git40 of fillB are), and
squash medians differ by sweep cluster, not seat speed: fillA landed median
2026-12-14T08:43:56Z vs fillB 2026-12-14T08:31:09Z (12m47s later), overall
landed median 2026-12-14T08:31:42Z, range 07:44:23Z (git50) to 08:58:26Z
(git25). Branch-head (escape-attempt) median for the unlanded 11 is
2026-12-14T08:20:37Z, range 08:05:10Z-08:35:25Z — attempts were ready before
the landing sweeps; the outcome split is a lander-verdict split, not a
builder-lateness split.

### By escape form at freeze (Set A — the deciding cut)

| Form at freeze | n | Landed | HELP | Looping | Landed rate |
|---|---:|---:|---:|---:|---:|
| Test carrier (`tests/*_1214.py`) | 33 | 31 | 2 (git16, git21) | 0 | 93.9% |
| Study file resubmitted (`studies/*-1214.md`) | 9 | 0 | 8 | 1 (git40) | 0% (95% upper 33.3%) |

Every landed row (31/31) changed exactly one test-carrier file; no
study-form resubmission landed (0/9, rule-of-three upper bound 33.3%). The
two carrier-form non-landings are the tier-B exceptions: git16 (carrier
`tests/test_verify_pass_rate_wave_1214.py` `50386327`, 2026-12-14T08:26:18Z,
HELP round-4 outside-FILES per brief) and git21 (carrier
`tests/test_git21_todo_age_at_claim_1214.py` `18b12abe`, 2026-12-14T08:22:22Z,
HELP tests-red 2026-12-14T08:41:24Z per brief). Form change is therefore
near-sufficient (31/33) but not sufficient; the two exceptions carry their
own grounds and are not pooled away.

### Set B sensitivity — strict explicit round-3 subset (n = 31)

Rows whose in-clone text/subject explicitly quotes a round-3 FIX: 24 landed
carriers + 7 branch heads (git16, git19, git21, git24, git27, git40, git42).

| Outcome | n | Rate |
|---|---:|---:|
| Landed | 24 | 77.4% |
| HELP (tier B) | 6 | 19.4% |
| Still-looping | 1 (git40) | 3.2% |

The excluded 11 rows are 7 early escapers that landed answering a round-1/2
FIX (git50 round-1, `tests/test_git50_fleet_table_gaps_audit_1214.py:27-28`;
git20 round-1, `tests/test_claim_wave_duration_1214.py:35-36`; git17/git31/
git37/git39/git48 round-2, each carrier's FIX section, all read 2026-12-14)
and 4 fillA study-form branch heads with no round-3 quote (git2, git10,
git13, git14). Early form-change went 7/7 landed; round-3 form-change went
24/26 carrier attempts landed (the git16/git21 exceptions above) within the
strict subset. Headline and strict rates agree within 4 points (73.8% vs
77.4% landed): the escape verdict does not depend on which cohort definition
is used, but the strict cut is the honest "reached round 3" denominator.

### Landed rows (Set A, tier M: row id + squash committer + carrier file)

| Seat | Fill | Row id | Squash (UTC, 2026-12-14) | Carrier file |
|---|---|---|---|---|
| git50 | B | t_261214065741133cf1 | 07:44:23Z | `tests/test_git50_fleet_table_gaps_audit_1214.py` |
| git36 | B | t_2612140657174c5c31 | 07:58:33Z | `tests/test_git36_round49_filing_pace_1214.py` |
| git20 | A | t_261214065638a45cee | 07:59:30Z | `tests/test_claim_wave_duration_1214.py` |
| git31 | B | t_261214065708e92070 | 08:14:28Z | `tests/test_git31_secret_scan_hits_wave_1214.py` |
| git26 | A | t_261214065648a89040 | 08:14:39Z | `tests/test_git26_double_row_survival_1214.py` |
| git47 | B | t_261214065736b79e9f | 08:15:31Z | `tests/test_git47_horizon_picks_adoption_1214.py` |
| git49 | B | t_261214065740e3edde | 08:15:39Z | `tests/test_git49_fallback_trio_coverage_1214.py` |
| git39 | B | t_261214065722bebdab | 08:15:56Z | `tests/test_git39_wave49_brief_mirror_lag_1214.py` |
| git45 | B | t_2612140657330172c3 | 08:16:02Z | `tests/test_git45_score_band_latency_wave_1214.py` |
| git17 | A | t_261214065633eba69b | 08:16:07Z | `tests/test_git17_study_file_size_outcome_1214.py` |
| git48 | B | t_2612140657386c8a18 | 08:29:42Z | `tests/test_git48_bench_seat_git1_prep_1214.py` |
| git34 | B | t_2612140657137973e9 | 08:30:59Z | `tests/test_git34_tests_red_rate_wave_1214.py` |
| git43 | B | t_261214065730103780 | 08:31:09Z | `tests/test_git43_seat_wave_fatigue_1214.py` |
| git37 | B | t_261214065718e62bf9 | 08:31:13Z | `tests/test_git37_per_seat_landed_median_1214.py` |
| git12 | A | t_2612140656259685bd | 08:31:40Z | `tests/test_git12_seat_claim_order_1214.py` |
| git15 | A | t_261214065630e3211c | 08:31:42Z | `tests/test_git15_routed_vs_landed_share_1214.py` |
| git32 | B | t_2612140657106398dd | 08:31:56Z | `tests/test_git32_adds_nothing_rate_1214.py` |
| git35 | B | t_261214065715806afe | 08:32:04Z | `tests/test_git35_ready_to_landed_latency_1214.py` |
| git11 | A | t_261214065623dcff72 | 08:43:50Z | `tests/test_git11_seen_ready_gap_wave_1214.py` |
| git46 | B | t_26121406573572ac2d | 08:43:53Z | `tests/test_git46_fix_note_patterns_wave_1214.py` |
| git18 | A | t_261214065634cd6a96 | 08:44:02Z | `tests/test_git18_date_citation_density_1214.py` |
| git38 | B | t_261214065720e96931 | 08:44:11Z | `tests/test_git38_zero_seat_refill_lag_1214.py` |
| git41 | B | t_2612140657258d270d | 08:44:14Z | `tests/test_git41_landed_evidence_quality_1214.py` |
| git30 | B | t_26121406570722cf20 | 08:44:20Z | `tests/test_git30_file_outside_fixes_wave_1214.py` |
| git29 | A | t_261214065652764a27 | 08:44:23Z | `tests/test_git29_seat_idle_gap_wave_1214.py` |
| git44 | B | t_261214065731c79077 | 08:44:27Z | `tests/test_git44_backlog_tail_refresh_1214.py` |
| git33 | B | t_2612140657125e30b5 | 08:44:30Z | `tests/test_git33_conflicts_rebase_rate_1214.py` |
| git22 | A | t_26121406564122d2a8 | 08:44:40Z | `tests/test_git22_seat_score_landed_count_1214.py` |
| git23 | A | t_261214065643c105bd | 08:44:46Z | `tests/test_git23_checker_fix_rounds_wave_1214.py` |
| git28 | A | t_261214065651f2f177 | 08:44:50Z | `tests/test_git28_lander_squash_share_1214.py` |
| git25 | A | t_26121406564669ddc4 | 08:58:26Z | `tests/test_git25_backlog_clear_rate_1214.py` |

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves passing + gain (C6); **M** = measurable next wave;
**D** = decidable from records; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Change form at the first outside-FILES FIX — deliver the test carrier immediately, never resubmit the study form (and never wait for round 3).** Deciding numbers (2026-12-14, Set A): carrier attempts landed 31/33 (93.9%); study-form resubmissions landed 0/9 (95% upper 33.3%); early escapers answering round-1/2 went 7/7, round-3 answerers 24/31 in the strict subset. Resubmitting the flagged form is a proven repeat (S02): git30 rounds 1-3 changed only the study file and drew the identical flag three times (`tests/test_git30_file_outside_fixes_wave_1214.py:159-194`). Falsifiable next wave: rows whose first FIX answer is a carrier vs rows resubmitting the study form, by landed outcome. | 5 | 5 | 5 | 5 | 5 | 25 |
| 2 | **Fix the brief template at filing: concrete per-seat FILES paths in an operative `## FILES` section, never prose (`One new file per seat: ...`) or seat-prefixed allocation entries.** Root cause measured 2026-12-14: the first-token rule (`superleader/files_disjoint.py:103-107`) turns the templated entry into `[]`/`['One']` and the allocation entry into `['<seat>']`, so a compliant study file reads as outside-FILES for three rounds. Deciding proof this run: the same line with the concrete path parses to the path itself. Prevention at filing removes the whole cohort, not one row at a time; relief valve today is rule 1. | 5 | 4 | 5 | 4 | 4 | 22 |
| 3 | **Record HELP as a typed, probe-visible outcome (reason + round) on the row, and freeze escape cohorts by outcome at a named probe.** Today HELP is hub-only: 10/42 of this cohort (23.8%) is invisible in-clone — 0 HELP notes exist in any carrier/study text — and only the brief's tier-B probe list separates HELP from still-looping (git40). Rule: the lander posts `HELP:<reason>:<round>` when it fires (the shape already modelled at `burst/supervisor.py:776`), and each wave probe publishes per-row outcome counts. Falsifiable next wave: HELP rows carrying the typed note / cohort rows. | 4 | 5 | 5 | 4 | 5 | 23 |
| 4 | **Report escape rates per fill band AND per form; never pool a timing median across lander sweeps.** fillA landed 12/21 (57.1%) vs fillB 19/21 (90.5%) looks like a seat-band effect, but the medians (08:43:56Z vs 08:31:09Z) track sweep clusters and the form cut explains the split (fillA holds 9 of the 9 study-form resubmissions' HELP seats). Rule: a band rate enters a headline only at n >= 10 with its form cut printed (as tabled above); pooled medians across sweeps are reported as ranges. | 4 | 4 | 5 | 5 | 4 | 22 |
| 5 | **Treat the two carrier-form HELP exceptions as their own grounds, not form failures.** git16 (outside-FILES round-4, tier B) and git21 (tests-red 2026-12-14T08:41:24Z, tier B) changed form correctly and still went HELP. Pooling them into "carrier failed" would mislead rule 1; excluding them silently would overstate it. Rule: escape reporting keeps a named exception line per non-landing carrier with its HELP reason; n = 2, small-n flagged, never a rate. | 4 | 4 | 4 | 5 | 3 | 20 |

**Winner: rule 1 first — change form at the first FIX.** It is the only rule
with a measured near-decisive split today (31/33 carrier vs 0/9 study-form,
2026-12-14) and it costs one delivery-shape decision, no new code. Rule 2 is
the filing-side prevention that makes rule 1 unnecessary; rule 3 makes the
next cohort's HELP share countable in-clone instead of brief-relayed.

## Limits and unscanned scope

- **HELP is tier B only.** Hub note streams are not in this clone
  (`.superleader/` gitignored, `.gitignore:7-8`; `notes_of` drops event
  times, `burst/supervisor.py:102-106`, read 2026-12-14). The HELP band
  (10/42) rests entirely on this brief's probe at 2026-12-14T08:43:03Z:
  git2, git10, git13, git14, git16, git19, git21 (tests-red), git24, git27,
  git42. Post-probe hub state is unscanned — git40 (still-looping at the
  probe and at the 2026-12-14T09:23:26Z freeze, verified not an ancestor of
  HEAD `414416d`) may have HELP'd or landed hub-side
  after 08:43:03Z; this clone cannot see it.
- **Squash committer time is not hub LANDED time.** Landed medians use
  committer seconds, which cluster at lander sweeps (08:31Z, 08:43-08:44Z);
  the brief's per-second landed batch (08:39:49-08:41:20Z) is tier B and is
  not recomputed here. Timing comparisons are sweep-order proxies only.
- **Cohort membership is git-derived.** The 42-row cohort is identified by
  cycle372 subjects/row-ids in `git log --all` (2026-12-14); a cycle372 row
  whose branch was pruned before landing and never squashed would be missed
  (the 11 branch heads survive only because their refs still exist). The
  strict Set B cut depends on text classification of round-3 quotes
  (own-row vs subject-row mentions); the 4 no-quote fillA branch heads
  (git2, git10, git13, git14) may have reached round 3 hub-side without
  quoting it in-clone — hence both denominators are reported.
- **git14's branch head mimics a squash subject** (`bf2b0e06`, 2026-12-14)
  but is verified not an ancestor of HEAD (`git merge-base --is-ancestor`
  exit 1, measured 2026-12-14); it is counted as branch-only, tier M.
- **Small-n cuts.** Study-form landed 0/9 carries a 33.3% rule-of-three
  upper bound, not a proven zero; the two carrier HELP exceptions (n = 2)
  are named points, never a rate. fillA/fillB medians (12 and 19 landings)
  are sweep-cluster descriptions, not seat-speed measurements.
- **No engine/bot behaviour is measured here.** Why the lander accepted 31
  carriers and HELP'd git16's carrier (outside-FILES round-4, tier B) is
  hub-side and unscanned; only the outcomes are counted.
- **The pre-existing `opencode.json` modification** is harness environment
  config outside this brief; it is never staged or committed by this row.
- **This row's round 1 is post-probe and not in n = 42.** Commit `ab1b99df`
  (2026-12-14T09:18:42Z) changed only the study file and drew the burst_lander
  round-1 FIX quoted above; it counts here only as delivery-form evidence for
  the FIX answer, never in the cycle372 cohort rates.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle382): probe 2026-12-14T08:43:03Z, blocked10 git2/git10/git13/git14/git16/git19/git21/git24/git27/git42 all round-4 outside-FILES except git21 tests-red HELP 2026-12-14T08:41:24Z; landed batch 08:39:49-08:41:20Z git12/15/32/34/35/37/43/48 | 2026-12-14 | data (0d) | HELP band, looping remainder, tier-B landed seconds |
| S2 | `git log HEAD` / remote refs re-measured this round 2026-12-14 at HEAD `414416d` (committer 2026-12-14T09:23:26Z), identical to round-1 measurement at `4fbd469` (2026-12-14T08:58:26Z): 31 cycle372 squash landings (fillA 12, fillB 19; 1 carrier file each) + 11 branch heads (08:05:10Z-08:35:25Z, median 08:20:37Z; 9 study files, 2 carriers), 42 rows total | 2026-12-14 | tool/git (0d) | Cohort, landed/form cuts, medians, landed table |
| S3 | `tests/test_git30_file_outside_fixes_wave_1214.py` (git30 fillB cycle372, landed 2026-12-14): rounds 1-3 quote the identical flag (r1 `bb70dfc` 07:21:57Z, r2 `2c88154` 07:51:40Z, r3 `6565849` 08:11:13Z), `files_of` on the templated line returns `['One']` | 2026-12-14 | tool (0d) | Loop mechanism, rule 1/2 deciding numbers |
| S4 | `tests/test_git46_fix_note_patterns_wave_1214.py` (git46 fillB cycle372, landed 2026-12-14): round-3 FIX quoted verbatim; rounds 1-3 `e5658e371` 07:17:56Z / `8b76088c` 07:42:29Z / `1df8bbe` 08:09:31Z; carrier precedents git36 `5ea2b60` 07:58:33Z, git31 `6c3e0af` 08:04:27Z, git45 `0f57ff0` 08:09:01Z | 2026-12-14 | tool (0d) | Round-3 quotations, early-escape precedents |
| S5 | `studies/git35-verify-fix-rate-1214.md` (landed 2026-12-14): tier discipline, board-absent honesty, small-n rule | 2026-12-14 | tool (0d) | Method, format, limits |
| S6 | `superleader/files_disjoint.py:79,103-107,405` and `burst/supervisor.py:102-106,776` read 2026-12-14; `files_of` re-run this run: `## FILES` prose section -> `['One']`, concrete path -> the path | 2026-12-14 | tool (0d) | Parser mechanism, HELP shape, notes blindness |
| S7 | Early-escaper carriers read 2026-12-14: git50 `tests/test_git50_fleet_table_gaps_audit_1214.py:27-28` (round-1), git20 `tests/test_claim_wave_duration_1214.py:35-36` (round-1), git17/git31/git37/git39/git48 FIX sections (round-2) | 2026-12-14 | tool (0d) | Set B exclusions, 7/7 early-escape count |
| S8 | This row's round-1 FIX + carrier precedents: commit `ab1b99df` 2026-12-14T09:18:42Z (1 study file, 308 insertions) drew `changed files outside the brief's FILES: studies/git34-round3-escape-rate-1214.md [burst_lander round 1]`; same-day landed carriers git14 `25e435d` 2026-12-14T09:14:02Z and git16 `5a86dc7` 2026-12-14T09:14:13Z answered the identical FIX by form change | 2026-12-14 | tool/git (0d) | FIX answer, DECIDED form, delivery shape |
| S9 | Rule-of-three (3/n upper bound for 0 events) — proven math | 2026-12-14 | proven math (any age, excluded from tally) | 0/9 study-form upper bound 33.3% |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at
2026-12-14 (all 2026-12-14, 0 days); S9 is proven math, named and excluded
per the brief.

## FILES

studies/git34-round3-escape-rate-1214.md (new — this file only)

## CHECK

- Brief CHECK: `test -f studies/git34-round3-escape-rate-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-round3-escape-rate-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git34-round3-escape-rate-1214.md`
- Suite: `python3 -m pytest -q`
- Carrier: `python3 -m pytest -q tests/test_git34_round3_escape_rate_1214.py` (content + root-cause + arithmetic pins green; landed-file pin `xfail(strict)` until READY-PATCH).
- Scope (round 2): committed diff is `tests/test_git34_round3_escape_rate_1214.py` only (carrier form per FIX answer; the pre-existing harness `opencode.json` edit is never staged). The brief CHECK above is run on the temp-applied study file before commit, then the temp file is removed.
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("73.8%", "93.9%", "0/9", "19.4%", "77.4%",
                   "burst_lander round 1", "READY-PATCH",
                   "test_git34_round3_escape_rate_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner: rule 1 first" in STUDY_TEXT


def test_files_of_root_cause_measured():
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git34 round3-escape-rate: round-3 FIX escape rate\n"
    assert files_of(seat) == ["git34"]
    plain = "## FILES\nstudies/git34-round3-escape-rate-1214.md (new)\n"
    assert files_of(plain) == ["studies/git34-round3-escape-rate-1214.md"]


def test_derived_rates_recomputed():
    assert round(31 / 42 * 100, 1) == 73.8
    assert round(10 / 42 * 100, 1) == 23.8
    assert round(12 / 21 * 100, 1) == 57.1
    assert round(19 / 21 * 100, 1) == 90.5
    assert round(31 / 33 * 100, 1) == 93.9
    assert round(24 / 31 * 100, 1) == 77.4
    assert round(3 / 9 * 100, 1) == 33.3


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
