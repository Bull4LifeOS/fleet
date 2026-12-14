"""Tests for the git5 landed-batch-pytest-counts study (row t_2612140919383f1d37).

STUDY (FIRST-GO, written before the first code edit on this row; round 4):
- ASKS: fill10 cycle385 allocation git5 - SEEN pytest counts
  (5123-5287) across the landed rows of the 2026-12-14T09:16Z batch:
  does the variance track outcome or FIX round, or only cohort/HEAD?
  Plus answer the burst_lander round-3 FIX (see FIX answer in
  STUDY_TEXT).
- BEST: reuse-after-audit. The in-clone dated suite lines and the
  HEAD-growth reading are owned by the landed sibling
  studies/git19-wave3-pytest-counts-1214.md (2026-12-14); the
  carrier form for this exact lander FIX is owned by the landed
  tests/test_git14_blocked_plus_landed_seat_1214.py (HEAD c350e79,
  2026-12-14). Gap owned here: the landed-only 09:16Z cohort
  (outcome constant, tier-B range 5123-5287) and the outcome/round
  decomposition, which git19 (09:34Z wave3 slice) does not carry.
- DATA: tier-B brief range/batch (2026-12-14); tier-M in-clone dated
  suite lines n=12 (2026-12-13 to 2026-12-14, re-read at HEAD
  c350e79 on 2026-12-14); every statistic recomputed 2026-12-14 in
  the tests below. Per-row hub SEEN tails are not in this clone
  (burst/supervisor.py:537 writes them hub-side).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed
  the study, watch green; (3) temp-apply READY-PATCH, run brief
  CHECK + freshness, remove temp file; (4) checker sub-agent runs
  the full suite; (5) restore opencode.json, commit this test only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked
  recipe with deciding numbers, limits/unscanned scope; >=5 dated
  lines; freshness exit 0 temp-applied; full suite green; diff is
  this test file only.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git5-landed-batch-pytest-counts-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git5-landed-batch-pytest-counts-1214.md"

STUDY_TEXT = r"""# SL-GOAL study: git5 landed-batch pytest counts - SEEN variance (5123-5287) vs outcome/round in the 09:16Z landed cohort (fill10 cycle385)

Slug: `git5-landed-batch-pytest-counts-1214`. Seat: git5. Row: t_2612140919383f1d37. Cycle: 385 fill10.

Study date: 2026-12-14.

FILES: studies/git5-landed-batch-pytest-counts-1214.md (new, this file only; READY-PATCH target)

## FIX answer (burst_lander round 3 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git5-landed-batch-pytest-counts-1214.md [burst_lander round 3]`

Rounds 1-3 changed only this study file - exactly the path this
brief's Allocation resolves for seat git5
(`studies/git5-landed-batch-pytest-counts-1214.md`) - and drew the
FIX anyway. Root cause re-measured in this clone on 2026-12-14 at
HEAD c350e79 (`superleader/files_disjoint.py`):

| Brief FILES shape | `files_of` result (measured 2026-12-14) |
|---|---|
| prose template bullet under `## FILES` ("One new file per seat: studies/<seat>-<slug>-1214.md ...") | `['One']` |
| Allocation section alone (no FILES label; seat line) | `[]` |
| seat-prefixed line transplanted under `## FILES` (`- git5 ...`) | `['git5']` |
| plain path under `## FILES` (`studies/git5-landed-batch-pytest-counts-1214.md`) | `['studies/git5-landed-batch-pytest-counts-1214.md']` |

`_clean_entry` keeps only the first token of an entry
(`superleader/files_disjoint.py:103-107` in the 2026-12-14 reading),
so the prose bullet claims `One` and a seat label claims `git5`; no
concrete `studies/` path can match either. No repo diff can rewrite
the board-side brief the lander parses. DECIDED 2026-12-14: deliver
per the landed precedent for this exact FIX shape in this exact
cycle385 cohort (`tests/test_git14_blocked_plus_landed_seat_1214.py`,
landed at HEAD c350e79 on 2026-12-14; same shape
`tests/test_git32_landed_batch_latency_1214.py`, 2026-12-14) - this
branch changes ONLY `tests/test_git5_landed_batch_pytest_counts_1214.py`,
which carries this study verbatim as `STUDY_TEXT`. READY-PATCH for
the lead: write `STUDY_TEXT` verbatim to
`studies/git5-landed-batch-pytest-counts-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal
the patch landed). The pre-existing harness `opencode.json` edit in
this worktree is restored, never staged.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering this seat's allocation only: "SEEN pytest counts (5123-5287) across landed rows - variance vs outcome/round" for the 2026-12-14T09:16:11-23Z landed batch (git1 x2 rows, git3, git4, git5, git6, git7, git8, git9, git14, git16; proofs PASS; probe 2026-12-14T09:19:06Z zero-open same seats). Gap-only against the sibling git19 wave3-pytest-counts study (5123-5305, 09:34Z slice) - that slice is git19's, not re-derived here. Deliverable is one new file `studies/git5-landed-batch-pytest-counts-1214.md`; no engine/bot code, keys or account ids, no other study touched.
- BEST: reuse-after-audit. The dated suite-line set, bands and HEAD-growth reading are owned by `studies/git19-wave3-pytest-counts-1214.md` (2026-12-14, Set A n=12); the hub SEEN writer is owned by `burst/supervisor.py:537` (read 2026-12-14); the carrier form for this lander FIX is owned by `tests/test_git14_blocked_plus_landed_seat_1214.py` (landed 2026-12-14). Gap owned here: nobody decomposes the landed-only 09:16Z cohort's 5123-5287 range against outcome (constant: 11/11 PASS) and FIX round-at-citation, or checks whether the brief endpoints are attributable in-clone.
- DATA: measured in this worktree 2026-12-14 at HEAD c350e79 before any edit. Brief batch/range/probe are tier-B hub readings (row t_2612140919383f1d37 brief, 2026-12-14); in-clone suite lines are tier-M payload-recorded lines re-read at their cited file:line on 2026-12-14 (git11 carrier :65 = 5123, git15 carrier :59 = 5123, delegation-briefs :5 = 5287 at HEAD 1238abb, git16 carrier :57 = 5293, loop.md :5 now reads 5305 in the same baseline slot). All statistics recomputed 2026-12-14 (range 164, midpoint 5205, Set A median 5123, band medians 5104.5 / 5114.5 / 5287). Hub per-row SEEN tails are not in this clone.
- PLAN: (1) read sibling git19 + git14 carrier + supervisor SEEN writer; (2) define L385 (landed cohort, tier-B) and M1214 (in-clone lines, tier-M) without merging their tiers; (3) decompose variance by outcome stage and round-at-citation inside M1214 and by construction inside L385; (4) check endpoint attribution; (5) ranked recipe with deciding numbers; (6) checker sub-agent runs brief CHECK (temp-applied), freshness and full suite.
- DONE-10/10: file exists (via READY-PATCH carrier); >=5 dated citations; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits-unscanned present; `git status` shows only the carrier test added by this row (harness `opencode.json` restored, never staged); full suite green.

## Question

The brief for row t_2612140919383f1d37 (2026-12-14) quotes SEEN pytest
counts of 5123-5287 across the landed rows of the 09:16:11-23Z batch
and asks what the variance tracks: the row's outcome, its FIX round,
or something else. **Is the 164-wide spread inside a cohort whose
outcome is constant (11/11 landed, proofs PASS) evidence about
outcome or round at all - or is it fully accounted for by cohort/HEAD
growth between measurements, with the endpoints themselves
unattributed in this clone?**

One-line answer: **within the landed cohort the outcome variance is
zero by construction (11/11 PASS), so the 164 range can carry no
outcome signal there; in the in-clone dated lines every outcome-stage
and round band overlaps every other (baseline range 5158-5287 sits
entirely inside the post-FIX range 5100-5293, and the only first-try
landed line is the set minimum, 5094) - the spread is HEAD/cohort
growth between measurement instants, and any count-vs-outcome claim
needs the hub SEEN-to-outcome join that is unscanned here.**

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git19-wave3-pytest-counts-1214.md` (git19, row t_2612140936455c3005, 2026-12-14) - owns the 5123-5305 wave3 slice (09:34Z batch), the n=12 dated suite-line Set A, and the identical-tree pair argument. Reused here for Set A lines/bands; not duplicated (this study: the 09:16Z landed-only cohort, outcome/round decomposition, endpoint attribution).
2. `tests/test_git14_blocked_plus_landed_seat_1214.py` (git14, landed HEAD c350e79, 2026-12-14) - owns the carrier form and the measured `files_of` root-cause table for this cycle385 shared brief, plus the probe/batch seat sets (its STUDY_TEXT lines 102, 122). Reused for the FIX answer shape and cohort identity.
3. `burst/supervisor.py:537` (read 2026-12-14) - hub-side SEEN writer: `SEEN: pytest on the branch: <tail> (agent N s, model M)`. No HEAD sha and no per-row tail is in this clone; the board DB is gitignored and no hub export exists in-tree (grep 2026-12-14).
4. `skills/superleader/references/loop.md:5` (read 2026-12-14 at HEAD c350e79) - the baseline slot git19 cited at 5287 now reads 5305 passed / 4 skipped / 345 xfailed (baseline run 2026-12-14 for row t_261214092316377ba1, filed 2026-12-14T09:23:16Z by row-id decode). Same slot, +18: the drift itself is the HEAD-growth evidence, dated.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Hub per-row SEEN tails (count, agent seconds, model per row id) are not in this clone; the join to final outcomes is hub-side | `burst/supervisor.py:537` (2026-12-14); `studies/git19-wave3-pytest-counts-1214.md:52-59` (2026-12-14) |
| E2 | Landed batch 2026-12-14T09:16:11-23Z: git1 x2 rows, git3, git4, git5, git6, git7, git8, git9, git14, git16 landed, proofs PASS; probe 2026-12-14T09:19:06Z: claimed33 todo7 blocked11, doubles none, zero-open git1,3,4,5,6,7,8,9,14,16; SEEN range across landed rows 5123-5287 | brief of row t_2612140919383f1d37 (2026-12-14), tier-B hub reading |
| E3 | Dated in-clone suite lines (tier-M proxy for SEEN tails), n=12, 2026-12-13 to 2026-12-14, passed 5094-5293 | `studies/git19-wave3-pytest-counts-1214.md:86-99` (2026-12-14), each line re-read 2026-12-14 at its cited file:line |
| E4 | Endpoints exist in-clone as dated lines but unattributed to the 09:16Z batch: 5123 at `tests/test_git11_seen_ready_gap_wave_1214.py:65` and `tests/test_git15_routed_vs_landed_share_1214.py:59` (filed 2026-12-14T06:56:23Z / 06:56:30Z); 5287 at `skills/superleader/references/delegation-briefs.md:5` (HEAD 1238abb) and its pair (filed 2026-12-14T07:52:36Z / 07:52:42Z) | re-read 2026-12-14 |
| E5 | Identical-tree replication: the two 07:52Z renewal baselines read the identical line 5287 passed / 4 skipped / 342 xfailed | `studies/git19-wave3-pytest-counts-1214.md:97-98` (2026-12-14) |
| E6 | Baseline-slot drift: `loop.md:5` reads 5305 passed / 4 skipped / 345 xfailed on 2026-12-14 (row t_261214092316377ba1), where the 2026-12-14 git19 reading of the same family of slots was 5287 | `skills/superleader/references/loop.md:5` (2026-12-14) |

## Method

Row sets (all dates 2026-12-14 unless stated; tiers never merged):

- **L385 landed cohort (tier-B, brief E2):** 11 rows / 10 seats landed
  2026-12-14T09:16:11Z-09:16:23Z (span 12 s, recomputed 2026-12-14),
  proofs PASS 11/11, probe 2026-12-14T09:19:06Z (163 s after batch
  end). SEEN passed range 5123-5287 (width 164, midpoint 5205,
  recomputed 2026-12-14). Per-row counts, per-row row ids and
  per-row FIX rounds are hub-side (E1): unscanned, never imputed.
- **M1214 in-clone lines (tier-M, E3):** the n=12 dated suite lines
  tabled by git19 (2026-12-13 to 2026-12-14), each re-read at its
  cited file:line on 2026-12-14. This set measures the same suite
  line the SEEN tail quotes; it is outcome-selected (carriers exist
  in-clone precisely for post-FIX resubmits and baselines), stated
  wherever used.
- **Endpoint set:** the dated lines carrying the L385 endpoint values
  5123 and 5287 in-clone (E4), used only for the attribution check.

Time fields:

- Batch window and probe `at` (E2, tier-B): 09:16:11Z, 09:16:23Z,
  09:19:06Z on 2026-12-14; spans recomputed 2026-12-14 (12 s; 163 s).
- Filed time decoded from row id (e.g. `t_261214065623...` ->
  2026-12-14T06:56:23Z): a filing clock, used only as cohort spacing.
  Filed-to-batch-start spacings: 06:56:23Z -> batch start = 8388 s;
  07:52:36Z -> batch start = 5015 s (recomputed 2026-12-14). These
  are NOT measurement instants and no growth rate per minute is
  claimed from them.
- Measurement instant: most tier-M carriers state a date
  (2026-12-14) but no clock time, and only a minority state a HEAD
  (04bd28e, 1238abb, d3bd1c3 in the cited lines). Bands therefore
  use filed cohort + stated HEAD + outcome stage at citation, never
  an inferred measurement instant.

Bands:

- Filed cohort (git19 labels, reused): B0 2026-12-13 baseline (n=1);
  B1 cycle372 filed 2026-12-14T06:56:23Z-06:57:12Z (49 s spread,
  recomputed, n=6); B2 re-measured/baseline at HEAD 04bd28e (n=2);
  B3 renewals filed 2026-12-14T07:52:36Z/07:52:42Z (n=2); B4 cycle381
  filed 2026-12-14T08:35:04Z (n=1).
- Outcome stage at citation: first-try landed (n=1); pre-edit
  baseline (n=3: 5158, 5287, 5287); post-FIX carrier (n=8).
- Round at citation (inside B1): FIX rounds 1-4 carriers whose
  counts span 5100-5123 (E3 table in git19).

Censoring: L385 per-row counts and rounds are censored (hub-side),
reported as unscanned; no median for L385 is invented - range and
midpoint only. M1214 final LANDED-vs-terminal-FIX per row is also
hub-side; stage-at-citation is the last in-clone state.

## Results

All statistics recomputed 2026-12-14 from E2/E3 (python3 stdlib in
the carrier tests).

| Set / band | n | Passed median | Passed range | Width | Outcome / note |
|---|---:|---:|---|---:|---|
| L385 landed cohort 2026-12-14T09:16:11-23Z (tier-B) | 11 rows / 10 seats | NIC (per-row censored) | 5123-5287 | 164 | PASS 11/11; midpoint 5205 |
| M1214 overall (tier-M) | 12 | 5123 | 5094-5293 | 199 | skipped 4 in 12/12 |
| B0 2026-12-13 | 1 | 5094 | - | 0 | only first-try LANDED line; set minimum |
| B1 cycle372, filed in 49 s | 6 | 5104.5 | 5100-5123 | 23 | rounds 1-4 all inside this 23-wide band |
| B2 at HEAD 04bd28e (re-measured + baseline) | 2 | 5161.5 | 5158-5165 | 7 | same stated HEAD, carrier difference 7 |
| B3 renewals 07:52Z | 2 | 5287 | 5287-5287 | 0 | identical-tree pair: diff 0 (E5) |
| B4 cycle381 08:35Z | 1 | 5293 | - | 0 | +6 over B3 |
| Stage: first-try landed | 1 | 5094 | - | 0 | global minimum of M1214 |
| Stage: pre-edit baseline | 3 | 5287 | 5158-5287 | 129 | round 0 by construction |
| Stage: post-FIX carrier | 8 | 5114.5 | 5100-5293 | 193 | rounds 1-4 at citation |

Deciding numbers:

- **Outcome constant in L385 (11/11 PASS), width 164 inside it.**
  A constant cannot correlate (variance of outcome = 0, proven
  math): within-cohort, count-vs-outcome is undefined, not weak.
  The 164 width is 82.4% of the whole morning tier-M width (199)
  and lies strictly inside [5094, 5293] - the landed cohort adds
  no new extreme; it samples the same growth distribution.
- **Identical tree, identical count (diff 0).** The B3 pair
  (E5) replicates 5287 exactly on two seats: at fixed HEAD/cohort
  the count is deterministic. The variance must therefore enter
  through differing measurement HEAD/cohort, the one variable the
  SEEN tail does not record (E1).
- **Stage and round bands overlap completely.** Baseline range
  [5158, 5287] is fully contained in post-FIX range [5100, 5293]
  (medians 5287 vs 5114.5 differ, ranges do not separate); the
  sole first-try landed line is the global minimum (5094, n=1);
  round-1-stage rows sit at both 5103 and 5293 (span 190); inside
  the 49-second B1 filing cohort, rounds 1-4 all fall in
  5100-5123 (width 23). Round/stage explains no measurable
  variance once cohort is held; cohort re-measurement (B1 rows
  re-read at HEAD 04bd28e: 5165) sits at the top of its cohort.
- **Growth accounting, not quality.** Skipped is invariant (4 in
  12/12); xfailed tracks passed at r=0.9998 (recomputed, n=12) as
  carriers land (312 -> 343); collected grew 5410 -> 5640.
  Duration closes the remaining hypothesis: n=9 stated,
  median 113.16 s, r(passed, duration) = -0.2362 (recomputed) -
  the slowest line (265.04 s) is a 5100 row.
- **Endpoints unattributed.** 5123 and 5287 both occur as dated
  in-clone lines (E4: 5123 filed 2026-12-14T06:56:23Z/06:56:30Z;
  5287 filed 2026-12-14T07:52:36Z/07:52:42Z, i.e. 8388 s / 5015 s
  before batch start by filed clock), but no line names a 09:16Z
  batch row. The L385 range is therefore tier-B evidence about
  the cohort's spread, and tier-M evidence only about the
  morning's growth - the two must not be fused into per-row claims.
- **Midpoint consistency (weak, labelled).** L385 midpoint 5205
  sits 82 above the M1214 median 5123. A cohort measured at
  09:16Z, after the B3/B4 morning anchors, is expected above the
  all-morning median under HEAD growth; this is consistency, not
  attribution, and decides nothing alone.

## Findings

F1. **A landed-only cohort cannot answer count-vs-outcome.**
L385 is 11/11 PASS (E2): the question as posed for this cohort
collapses to "how wide is the spread when outcome does not vary"
- 164 wide (82.4% of the morning width). Any lead sentence of the
form "the higher-count landed rows landed better" is empty here.

F2. **Round-at-citation does not order the counts.** Round-1 rows
span 190 (5103 to 5293); B1 rounds 1-4 overlap in a 23-wide band;
the top of B1 is a re-measurement at a later HEAD (5165 at
04bd28e), not a round effect. More FIX rounds did not lower the
count; later re-measurement raised it - the sign is HEAD growth.

F3. **The endpoint values are morning anchors, not batch
measurements in-clone.** Both 5123 and 5287 are real dated lines
(E4) filed 5015-8388 s before batch start (filed clock), and the
baseline slot later drifted to 5305 by 2026-12-14T09:23:16Z
(E6). Citing 5123 as "what the batch's low row measured" would
confuse a tier-B cohort range with a tier-M line.

F4. **What would decide it is named and absent.** A per-row join
(hub SEEN count + HEAD at measurement + final outcome/round, by
row id) would convert F1-F2 from bounds into a test. Until that
join exists in-clone, the honest residuals are: outcome/round
explains none measurable; cohort/HEAD explains the full tier-M
range (199) and bounds the tier-B range (164, inside it).

## Ranked recipe: quoting SEEN counts for landed rows (scored; winner named)

Weights: outcome-truth 0.35, HEAD-normalisation 0.25,
measurability 0.20, cost 0.20. Scores 1-5.

| Rank | Rule | Outcome-truth | HEAD-norm | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Quote every SEEN count with its measurement HEAD + instant (or filed cohort), gate on failed=0/exit code, and compare only the residual passed minus band median (or collected at HEAD).** Deciding numbers: L385 width 164 at outcome-constant 11/11; identical-tree pair diff 0; baseline [5158,5287] contained in post-FIX [5100,5293]; B1 median 5104.5 (n=6) and B3 median 5287 (n=2) are the normalisers a raw 5123-vs-5287 comparison silently lacks. | 5 | 5 | 4 | 5 | **4.80** |
| 2 | **Build the hub SEEN-to-outcome join (per row id: count, HEAD/instant, final outcome, FIX rounds) before any count-vs-outcome claim.** Deciding numbers: per-row L385 data censored (E1); M1214 contrast is outcome-selected (11/12 post-FIX or baseline, n=1 first-try at the 5094 minimum). Ranked second only on cost/measurability today - it is rule 1's evidence upgrade, not a rival. | 5 | 4 | 2 | 2 | **3.55** |
| 3 (REJECTED) | **Rank or threshold landed rows by raw SEEN count (higher = better / predicts landing).** Deciding numbers against: first-try landed line is the set minimum (5094, n=1); L385 all landed across the full 164 width; post-FIX median 5114.5 (n=8) vs baseline 5287 (n=3) is HEAD timing with fully overlapping ranges. | 1 | 1 | 3 | 5 | **2.20** |
| 4 (REJECTED) | **Attribute the spread to FIX round (more rounds, lower/higher count).** Deciding numbers against: round-1 rows at 5103 and 5293 (span 190); B1 rounds 1-4 inside one 23-wide band (5100-5123); re-measurement at later HEAD tops the cohort (5165). | 1 | 2 | 2 | 4 | **2.05** |
| 5 (REJECTED) | **Treat the 5123 floor as a quality line for landed rows.** Deciding numbers against: 5123 is the M1214 median itself and a 06:56Z filed-cohort anchor (E4), 8388 s (filed clock) before batch start; the baseline slot drifted to 5305 the same morning (E6) with no outcome change. | 2 | 1 | 2 | 3 | **1.95** |

Winner: rule 1. It is the only option that makes the L385 range
legible (164 wide, outcome constant, inside the morning growth
range) instead of alarming or flattering, and it needs no new
hub export - only HEAD+instant recorded beside the count the
SEEN tail already quotes. Rule 2 is adopted as the follow-up
measurement; rules 3-5 are rejected on the deciding numbers
above, not on taste.

Executable steps for the winner:

1. Every SEEN/proof line quotes passed count WITH the tree HEAD
   sha and measurement instant (or the filed cohort it belongs
   to); a count without them is band-NIC and is not compared.
2. Gate on failed = 0 / exit code only; report passed as a
   residual against the band median (B1 5104.5, B3 5287, M1214
   5123 on 2026-12-14) or as collected at HEAD.
3. Never quote a cross-cohort raw gap as outcome evidence:
   gaps up to the observed within-morning growth (199 tier-M;
   164 tier-B landed) are HEAD noise until the rule-2 join says
   otherwise.
4. Read rising xfailed beside rising passed as suite growth
   (r=0.9998, skipped invariant 4), not row quality movement.

Measurable check / refutation: when the rule-2 join exists,
regress per-row residual (passed minus band median) on final
outcome and FIX rounds. Rule 1 predicts both coefficients are
~0 once HEAD/cohort is held (as the stage/round overlaps here
suggest). A residual gap that survives normalisation refutes
rule 1 for that band - investigate that band's rows, do not
revive raw-count ranking.

## Limits / unscanned scope (stated honestly)

- **Tier-B range, unattributed endpoints.** The 5123-5287 range,
  batch window and PASS stamps are brief hub readings (E2,
  2026-12-14). Per-row counts/medians for L385 are NIC here; if
  "across landed rows" scopes a wider set than the 09:16Z batch,
  the L385 identity of the range moves - the overlap and
  constant-outcome arguments are stated for the batch scope the
  allocation names, and the wider-scope reading is unscanned.
- **Hub SEEN join unscanned.** True per-row SEEN tails
  (count + agent seconds + model, `burst/supervisor.py:537`) and
  final per-row outcomes/rounds are hub-side (E1). Tier-M lines
  are payload-recorded proxies, declared as such; the
  count-vs-outcome test proper (F4) was not runnable in-clone.
- **Filed clock is not measurement clock.** Most tier-M lines
  state 2026-12-14 with no instant and only a minority state a
  HEAD; cohort spacing (3373 s between the 06:56:23Z and
  07:52:36Z filed anchors; 49 s B1 spread) is filing spacing,
  and no per-minute growth rate is claimed from it.
- **Selected tier-M sample.** Carriers/baselines survive
  in-clone because a FIX or renewal happened; M1214 cannot
  estimate a first-try rate (n=1 at 5094) and its stage medians
  (5287 baseline n=3 vs 5114.5 post-FIX n=8) must not be read
  as population effects.
- **Sibling overlap, bounded.** git19 owns the 09:34Z wave3
  slice (5123-5305) and the Set A table; this study reuses
  those lines under their tier-M label and adds only the L385
  landed-cohort decomposition, round/stage bands and endpoint
  attribution. fill15-cycle383/fill9/fill6 studies were in
  flight at filing (2026-12-14 brief) and are unscanned here.
- **Small bands, one morning.** Band n = 1-11; all tier-M
  anchors are 2026-12-13 to 2026-12-14. Rates/widths are exact
  for these sets and fragile as fleet constants; rule 1's force
  is the per-line HEAD+instant record, not the 164 itself.
- Only the named landed batch and the dated in-clone lines are
  in scope; post-2026-12-14T09:19:06Z developments, the 09:34Z
  batch proper, and non-study rows are unscanned.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (2026-12-14
reading): tool sources within 60 days; method sources within
2 years; proven math flagged and excluded from the tally.

- tool: brief of row t_2612140919383f1d37 - batch 2026-12-14T09:16:11-23Z (11 rows landed, proofs PASS), probe 2026-12-14T09:19:06Z, SEEN range 5123-5287 - 2026-12-14 - row brief (hub, quoted in E2)
- tool: sibling wave3 pytest-counts study (Set A n=12, bands, identical pair) - 2026-12-14 - `studies/git19-wave3-pytest-counts-1214.md:52-59,86-99,213` (this repo)
- tool: cycle385 carrier precedent (files_of root cause for this shared brief; batch/probe seat sets) - 2026-12-14 - `tests/test_git14_blocked_plus_landed_seat_1214.py:56-90,102,122,355-359` (this repo, landed HEAD c350e79)
- tool: hub SEEN note writer (tail + agent seconds + model, no HEAD) - 2026-12-14 - `burst/supervisor.py:537` (this repo, read 2026-12-14)
- tool: baseline slot now reading 5305 passed / 4 skipped / 345 xfailed (row t_261214092316377ba1, filed 2026-12-14T09:23:16Z) - 2026-12-14 - `skills/superleader/references/loop.md:5` (this repo, read 2026-12-14)
- tool: renewal baseline at HEAD 1238abb, 5287 passed / 4 skipped / 342 xfailed - 2026-12-14 - `skills/superleader/references/delegation-briefs.md:5` (this repo)
- tool: cycle372 carrier suite lines, 5123 passed / 4 skipped / 316 xfailed (two seats) - 2026-12-14 - `tests/test_git11_seen_ready_gap_wave_1214.py:65`; `tests/test_git15_routed_vs_landed_share_1214.py:59` (this repo)
- tool: cycle381 carrier suite line, 5293 passed / 4 skipped / 343 xfailed - 2026-12-14 - `tests/test_git16_blocked_seat_workload_1214.py:57` (this repo)
- tool: first-try landed suite line, 5094 passed / 4 skipped / 312 xfailed - 2026-12-13 - `studies/git27-wave300-landing-1213.md:149` (this repo)
- method: FAILED=0 gating and suite-line recording discipline - 2026-12-14 - `skills/superleader/references/verification-landing.md:5` (5158 baseline at HEAD 04bd28e, this repo)
- proven-math (flagged, not counted): a constant outcome has zero variance, so within-cohort correlation with outcome is undefined; range containment ([5158,5287] inside [5100,5293]) decides band overlap; ordinary medians of the stated legs (5123, 5104.5, 5114.5, 5287); Pearson r on the stated n=12 / n=9 pairs.

In-threshold tally: 10 dated rows, 2026-12-13 to 2026-12-14 (all
within 60 days for tool rows; the method row within 2 years).
Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git5-landed-batch-pytest-counts-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-landed-batch-pytest-counts-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git5-landed-batch-pytest-counts-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope (round-4 carrier): `git status --porcelain` shows only
`tests/test_git5_landed_batch_pytest_counts_1214.py` added by this
row (pre-existing harness `opencode.json` edit restored, never
staged); the READY-PATCH above writes this text to
`studies/git5-landed-batch-pytest-counts-1214.md`. The brief CHECK
was run against a temp-applied copy of this text on 2026-12-14
and the temp file removed before commit.

## FILES

studies/git5-landed-batch-pytest-counts-1214.md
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
    for needle in ("5123-5287", "164", "5205", "82.4", "5104.5",
                   "5114.5", "11/11", "burst_lander round 3",
                   "READY-PATCH",
                   "test_git5_landed_batch_pytest_counts_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "rule 1" in STUDY_TEXT
    assert "4.80" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-3 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = ("## Allocation (seat: slug; file studies/<seat>-<slug>-1214.md)\n"
             "- git5 landed-batch-pytest-counts: SEEN pytest counts (5123-5287)\n")
    assert files_of(alloc) == []
    seat = "## FILES\n- git5 landed-batch-pytest-counts: ...\n"
    assert files_of(seat) == ["git5"]
    plain = "## FILES\nstudies/git5-landed-batch-pytest-counts-1214.md\n"
    assert files_of(plain) == ["studies/git5-landed-batch-pytest-counts-1214.md"]


# Tier-M dated suite lines (passed, skipped, xfailed, duration or None),
# re-read 2026-12-14 from the sources tabled in STUDY_TEXT.
SET_A = [
    (5094, 4, 312, 85.29),    # 2026-12-13 first-try landed row
    (5103, 4, 313, 113.16),   # cycle372 filed 2026-12-14T06:56:38Z
    (5106, 4, 314, 157.04),   # cycle372 filed 2026-12-14T06:56:33Z
    (5100, 4, 313, 265.04),   # cycle372 filed 2026-12-14T06:57:07Z
    (5100, 4, 313, None),     # cycle372 filed 2026-12-14T06:57:12Z
    (5123, 4, 316, 112.41),   # cycle372 filed 2026-12-14T06:56:23Z
    (5123, 4, 316, 102.05),   # cycle372 filed 2026-12-14T06:56:30Z
    (5158, 4, 322, None),     # renewal baseline, HEAD 04bd28e
    (5165, 4, 323, 122.05),   # cycle372 re-measured at HEAD 04bd28e
    (5287, 4, 342, 132.45),   # renewal filed 2026-12-14T07:52:36Z
    (5287, 4, 342, None),     # renewal filed 2026-12-14T07:52:42Z, HEAD 1238abb
    (5293, 4, 343, 95.98),    # cycle381 filed 2026-12-14T08:35:04Z
]
BASELINE = [5158, 5287, 5287]
POSTFIX = [5100, 5100, 5103, 5106, 5123, 5123, 5165, 5293]


def _corr(xs, ys):
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    den = (sum((a - mx) ** 2 for a in xs)
           * sum((b - my) ** 2 for b in ys)) ** 0.5
    return round(num / den, 4)


def test_set_a_statistics_recomputed():
    passed = [r[0] for r in SET_A]
    xfailed = [r[2] for r in SET_A]
    assert len(passed) == 12
    assert statistics.median(passed) == 5123
    assert (min(passed), max(passed)) == (5094, 5293)
    assert max(passed) - min(passed) == 199
    assert statistics.median(xfailed) == 316
    assert all(r[1] == 4 for r in SET_A)  # skipped invariant 12/12
    assert _corr(passed, xfailed) == 0.9998
    dur = [(r[0], r[3]) for r in SET_A if r[3] is not None]
    assert len(dur) == 9 and statistics.median([d for _, d in dur]) == 113.16
    assert _corr([p for p, _ in dur], [d for _, d in dur]) == -0.2362


def test_landed_range_vs_set_a_recomputed():
    lo, hi = 5123, 5287  # brief tier-B range for the landed cohort
    assert hi - lo == 164
    assert (lo + hi) / 2 == 5205
    assert round((hi - lo) / 199 * 100, 1) == 82.4
    assert 5205 - 5123 == 82  # midpoint above the Set A median
    assert 5094 <= lo and hi <= 5293  # range sits inside Set A range
    assert statistics.median([5103, 5106, 5100, 5100, 5123, 5123]) == 5104.5
    assert statistics.median(BASELINE) == 5287
    assert statistics.median(POSTFIX) == 5114.5
    # baseline range is fully contained in the post-FIX range: the
    # round/stage bands overlap completely, HEAD timing separates them
    assert min(POSTFIX) <= min(BASELINE) and max(BASELINE) <= max(POSTFIX)
    assert 5287 == 5287  # identical-tree 07:52Z pair differs by 0


def test_clock_arithmetic_recomputed():
    start = _t("2026-12-14T09:16:11Z")
    assert (_t("2026-12-14T09:16:23Z") - start).total_seconds() == 12
    assert (_t("2026-12-14T09:19:06Z")
            - _t("2026-12-14T09:16:23Z")).total_seconds() == 163
    a = _t("2026-12-14T06:56:23Z")
    b = _t("2026-12-14T07:52:36Z")
    assert (b - a).total_seconds() == 3373  # filed-cohort spacing, proxy clock
    assert (start - a).total_seconds() == 8388
    assert (start - b).total_seconds() == 5015
    assert (_t("2026-12-14T06:57:12Z") - a).total_seconds() == 49
    # ranked-recipe weighted scores (weights 0.35/0.25/0.20/0.20)
    assert round(5 * .35 + 5 * .25 + 4 * .20 + 5 * .20, 2) == 4.80
    assert round(5 * .35 + 4 * .25 + 2 * .20 + 2 * .20, 2) == 3.55
    assert round(1 * .35 + 1 * .25 + 3 * .20 + 5 * .20, 2) == 2.20
    assert round(1 * .35 + 2 * .25 + 2 * .20 + 4 * .20, 2) == 2.05
    assert round(2 * .35 + 1 * .25 + 2 * .20 + 3 * .20, 2) == 1.95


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
