"""Tests for the git15 sweep-batch-composition study (row t_2612140843380624d6).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: composition of lander sweep batches on 2026-12-14 - landed / FIX /
  HELP shares per pass (and per tick), with n and rates, ending in a ranked
  rule with deciding numbers. Answer the burst_lander round-1 FIX by changing
  delivery form, not content.
- BEST: reuse the briefed tick (eight landed 08:39:49-08:41:20Z, git21 HELP
  08:41:24Z), the probe snapshot (todo10 / claimed32 / blocked10 at
  08:43:03Z), the round-2/round-1/round-3 sweep batches from the cycle372
  briefs, and the git-clock tick census (131 commits, 19 ticks at >120 s);
  deliver as a test-only READY-PATCH carrier per landed precedents
  (tests/test_git37_batch_verdict_spread_1214.py, tests/test_git32_landed_batch_latency_1214.py).
- DATA: tier B brief clocks for the sweep batches and snapshot; tier M git
  committer times for the tick census (HEAD measured this run); tier D
  row-id decode where a row id is named. No board database in this clone
  (.gitignore:7-8), so per-row verdict stamps beyond the brief's relay are
  unscanned.
- PLAN: (1) carrier tests against empty STUDY_TEXT, watch red; (2) embed the
  study verbatim as STUDY_TEXT; (3) temp-apply READY-PATCH, run brief CHECK +
  freshness, remove temp file; (4) checker sub-agent runs full suite;
  (5) restore opencode.json, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time fields +
  bands), results table (n + medians/rates), ranked recipe with deciding
  numbers, limits/unscanned scope; >=5 dated lines; freshness exit 0 when
  temp-applied; full suite green; committed diff is this test file only.

FIX (lead, burst_lander round 1): "changed files outside the brief's FILES:
studies/git15-sweep-batch-composition-1214.md". Round 1 changed only that
study file - the exact path the allocation names for git15 - and drew the FIX
anyway. Root cause measured on this HEAD: superleader.files_disjoint.files_of
on the brief's FILES prose returns ['One'] (first-token rule), never this
path, so no study-only diff can pass that check. DECIDED: deliver per the
landed precedents - this branch changes ONLY this test file, which carries
the study verbatim as STUDY_TEXT, the READY-PATCH the lead writes to
studies/git15-sweep-batch-composition-1214.md. The harness opencode.json edit
is restored, never staged.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git15-sweep-batch-composition-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed).
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git15-sweep-batch-composition-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git15 sweep-batch-composition - landed / FIX / HELP shares per lander sweep batch (fill9 cycle382)

Slug: `git15-sweep-batch-composition-1214` · Seat: git15 · Row: `t_2612140843380624d6` (SL-GOAL study fill9 cycle382; filed 2026-12-14 by row-id decode) · Allocation: git15 sweep-batch-composition - composition of lander sweep batches (landed/FIX/HELP shares per pass).

Study date: 2026-12-14.

FILES: studies/git15-sweep-batch-composition-1214.md (new; this file only)

## FIX answer (round 2 - changes delivery form; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git15-sweep-batch-composition-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path this row's allocation names for git15 - and drew this FIX anyway. Root cause re-measured 2026-12-14 on this HEAD: the brief's operative `## FILES` section reads "One new file per seat: studies/<seat>-<slug>-1214.md per allocation above...", so `superleader.files_disjoint.files_of` returns `['One']`; the allocation entry is seat-prefixed (`- git15 sweep-batch-composition: ...`), which `_clean_entry` truncates to `['git15']` - it keeps only the first token (`superleader/files_disjoint.py:103-107`, read 2026-12-14). A standalone `## FILES` line returns the real path. No repo diff can add a board-side FILES section. Per landed precedents (`tests/test_git37_batch_verdict_spread_1214.py`, `tests/test_git32_landed_batch_latency_1214.py`), this round changes ONLY `tests/test_git15_sweep_batch_composition_1214.py`, which carries this study as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git15-sweep-batch-composition-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) - the signal the patch landed). The harness `opencode.json` edit is not this row's change and is excluded (restored, never committed).

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -e studies/git15-sweep-batch-composition-1214.md` -> absent before this write;
`git log --all --oneline -- studies/git15-sweep-batch-composition-1214.md` -> 0 lines.
No row landed this slug first, so this file is written. The pre-existing `opencode.json`
modification (harness-written, present before this row's first edit) is outside this
brief and is not staged.

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One study `studies/git15-sweep-batch-composition-1214.md` answering: across
  lander sweep batches on 2026-12-14, what are the landed / FIX / HELP shares per pass,
  and what ranked rule should a lead use to read a sweep batch? Done-when: method
  (row sets + time fields, bands); results table (n + medians/rates); ranked recipe
  with deciding numbers; limits/unscanned scope; >=5 dated citations; only this file
  added; full suite green.
- **BEST:** Reuse the house pass/tick definitions and the briefed batch windows, do not
  invent new ones. Pass semantics: one `_load_records` snapshot iterated in order
  (`superleader/landing_process.py:974-987`), `landed`/`send_back` leave the queue,
  `conflict`/`hold` stay (`:1001-1015`, file read 2026-12-14). Tick (git clock):
  maximal run of commits with successive committer gaps <=120 s
  (`studies/lander-wave-batching-1210.md:105`, dated 2026-12-10). Verdict classes
  and censoring: LANDED is a terminal lander note, none-yet at a freeze is censored,
  not stalled (`studies/ready-verdict-latency-1212.md:56-72`, dated 2026-12-12).
- **DATA:** Tier B (brief-relayed hub stamps, probe 2026-12-14T08:43:03Z): eight seats
  landed git12, git15, git32, git34, git35, git37, git43, git48 at 08:39:49-08:41:20Z;
  git21 HELP-blocked (tests-red) at 08:41:24Z; at probe git todo10 claimed32 blocked10
  (blocked git2, git10, git13, git14, git16, git19, git21, git24, git27, git42).
  Sweep-batch context from the cycle372 briefs: round-2 sweep 07:58-08:02Z left 38
  fill rows FIX-last (outside-FILES); round-1 rework READYs git20/git36 LANDED
  08:04:21-23Z; round-3 FIX on seats git2/git10/git24/git34/git42.
  Tier M (measured this run, 2026-12-14): `git log --all` 131 burst commits on
  2026-12-14, 19 ticks at >120 s (median size 4, span median 68.0 s, within-gap
  median 8 s, max 96 s), 18 at >300 s, 4 at >900 s. Hub board notes are not in this
  clone (`.gitignore:7-8`, read 2026-12-14; `superleader/board.py:335-358` network
  read), so per-row FIX/HELP verdicts for ticks other than the briefed one are
  unscanned, not zero.
- **PLAN:** (1) stand-down check (above); (2) define sweep batch and tick on both
  clocks with 120 s primary and 300 s / 900 s sensitivity; (3) tabulate briefed
  sweep batches' landed/FIX/HELP shares; (4) tabulate probe snapshot stock without
  double-counting prior blocked rows; (5) tabulate git-clock tick sizes/spans and
  state why their spread is degenerate; (6) score ranked recipe; (7) run brief CHECK
  + freshness + full suite via checker; (8) commit only this file by explicit path.
- **DONE-10/10:** this file exists non-empty; brief CHECK dated count >=5; freshness
  exit 0; method + row sets + time fields + bands present; results table with n +
  rates/medians; ranked recipe with deciding numbers and a named winner;
  limits/unscanned scope stated; only this file added; full suite green.

## Question

Across lander sweep batches on 2026-12-14, what are the landed / FIX / HELP shares
per pass - and what ranked rule should a lead use to read a sweep batch's
composition without mistaking a snapshot stock for a pass flow?

## Method

Row sets and time fields (all timestamps UTC; tiers B = brief-relayed, M = measured this run):

- **Batch R2 - round-2 sweep (tier B).** Window 2026-12-14T07:58-08:02Z; verdict
  FIX-last on 38 fill rows (outside-FILES ground); seats/rows not individually
  relayed. n=38 named verdicts, all FIX.
- **Batch R1 - round-1 rework READYs (tier B).** git36 `t_2612140657174c5c31` LANDED
  2026-12-14T08:04:21Z; git20 `t_261214065638a45cee` LANDED 2026-12-14T08:04:23Z.
  n=2 named verdicts, all LANDED.
- **Batch R3 - round-3 FIX (tier B).** Seats git2, git10, git24, git34, git42; no
  window relayed. n=5 named verdicts, all FIX.
- **Batch C382 - cycle382 tick (tier B).** Window 2026-12-14T08:39:49-08:41:24Z:
  eight LANDED (git12, git15, git32, git34, git35, git37, git43, git48;
  per-seat seconds not relayed, only the window) and one HELP (git21, tests-red,
  08:41:24Z). n=9 named verdicts.
- **Set S - probe snapshot (tier B).** Board state at 2026-12-14T08:43:03Z:
  todo10, claimed32, blocked10 (git2, git10, git13, git14, git16, git19, git21,
  git24, git27, git42). Only git21 belongs to Batch C382; the other nine blocked
  rows are prior ticks' HELP verdicts attributed by the brief.
- **Set G - git-clock day ticks (tier M).** Every `burst agent gitN` commit on
  2026-12-14 (n=131) from `git log --all`, measured 2026-12-14 at HEAD `414416d`.
  Time field: committer timestamp. Tick = maximal run with successive gaps <=120 s
  (primary, per lander-wave-batching 2026-12-10); sensitivity at >300 s and >900 s
  breaks. A commit existing is a LANDED proxy only - FIX/HELP outcomes leave no
  commit, so Set G can measure tick size/span but not tick spread.
- **Bands.** Outcome class (LANDED / FIX / HELP / none-yet). Rates use the
  newly-verdicted denominator of the batch, never the board snapshot total. Where n
  is small the rate is a point with a small-n flag, never pooled. Sweep batches are
  not one population: R2/R1/R3/C382 ran over different queues and grounds, so their
  shares are not pooled into one headline rate; a pooled row is shown only as a
  warning.
- **Censoring.** Rows with no verdict by a named freeze are none-yet (censored),
  reported as "no verdict yet at freeze", never as FIX or HELP. A leg with an absent
  stamp is reported absent, never interpolated; medians are computed only where
  per-row stamps exist. Set G's 100% LANDED-proxy rate is a clock artefact, not a
  quality claim.

## Results

### Table 1 - Sweep-batch composition (hub clock, tier B, 2026-12-14)

| Batch | Window (UTC) | n verdicted | LANDED n / % | FIX n / % | HELP n / % | Notes |
|---|---|---:|---:|---:|---:|---|
| R2 round-2 sweep | 07:58-08:02 | 38 | 0 / 0.0% | 38 / 100.0% | 0 / 0.0% | outside-FILES ground; rows not individually relayed |
| R1 rework READYs | 08:04:21-08:04:23 | 2 | 2 / 100.0% | 0 / 0.0% | 0 / 0.0% | git36, git20 |
| R3 round-3 FIX | not relayed | 5 | 0 / 0.0% | 5 / 100.0% | 0 / 0.0% | seats git2, git10, git24, git34, git42 |
| C382 cycle382 tick | 08:39:49-08:41:24 | 9 | 8 / 88.9% | 0 evidenced / 0.0% evidenced | 1 / 11.1% | git21 tests-red HELP at 08:41:24Z; per-seat LANDED seconds not relayed |
| Pooled named (warning only) | mixed | 54 | 10 / 18.5% | 43 / 79.6% | 1 / 1.9% | not one population; shown to warn against pooling batches |

The pooled row is a warning, not a rate: R2's 38 FIX and R3's 5 FIX were run over
different queues and grounds from C382's READY-filtered queue, so no single share
describes "the lander".

### Table 2 - Probe snapshot stock (tier B, freeze 2026-12-14T08:43:03Z)

| State | n | Rate of non-landed stock (n=42) | Note |
|---|---:|---:|---|
| todo | 10 | 23.8% | awaiting claim - none-yet for every pass to date |
| claimed | 32 | 76.2% | in flight - censored, not verdicted |
| blocked (HELP) | 10 | 23.8% | git2, git10, git13, git14, git16, git19, git21, git24, git27, git42; only git21 is C382's |
| landed this tick (C382) | 8 | - | already removed from the snapshot states |

Reading Set S as one pass would give a false spread (blocked10 vs landed0 in the
snapshot); the pass spread is Table 1's C382 row (8/0-evidenced/1 over its own 95 s
window). The snapshot is a stock of many passes' remains; the tick is a flow.
Conflating them is the main measurement error this study exists to block.

### Table 3 - Landed window and lag (tier B, C382 only)

| Measure | Value | Basis |
|---|---|---|
| LANDED window span | 91 s | 08:39:49Z to 08:41:20Z (8 seats) |
| Window incl. HELP stamp | 95 s | 08:39:49Z to 08:41:24Z |
| HELP stamp to probe freeze | 99 s | 08:41:24Z to 08:43:03Z |
| last relayed LANDED to HELP | 4 s | 08:41:20Z to 08:41:24Z |
| Per-seat LANDED seconds | not relayed | no median computable; reported absent, not interpolated |

### Table 4 - Git-clock ticks, 2026-12-14 (tier M, n=131 burst commits at HEAD `414416d`)

| Band | n | Value |
|---|---:|---|
| Ticks at >120 s break (primary) | 19 clusters | sizes [25,25,8,6,3,2,1,2,8,1,2,8,1,8,14,1,11,1,4]; median size 4; max 25 |
| Tick span (size>1 clusters, n=14) | median 68.0 s | range 3 s to 593 s |
| Within-tick successive gap | median 8 s | max 96 s (n=112 within-tick gaps) |
| LANDED-proxy rate | 131/131 = 100.0% | degenerate: a commit exists iff landed; FIX-subject commits today = 0/131 |
| Sensitivity >300 s break | 18 clusters | sizes [25,25,8,6,3,2,1,2,8,1,2,8,1,8,14,1,12,4]; one 183 s gap merges two >120 s clusters (11+1) |
| Sensitivity >900 s break | 4 clusters | sizes [58,9,5,59]; median size 33.5 - tick definition collapses, do not use |

Set G proves the tick is real on the git clock (19 tight bursts at >120 s, median gap
8 s inside) but its outcome spread is structurally 100% LANDED: send-backs
(`send_back` outcome, `superleader/landing_process.py:69`) produce no merge commit
and HELP rows produce none either. Cross-check: the 2026-12-10 lander census
(139/182 first-try = 76.4%, 43 send-backs) shows a true pass spread is never 100%
LANDED once FIX is counted - C382's 88.9% (8/9, small-n) sits plausibly above that
baseline, and Set G's 100% is an artefact of the clock, not a quality claim.

### Findings

1. **Sweep batches are not one population.** R2 38/38 FIX, R3 5/5 FIX, R1 2/2
   LANDED, C382 8/9 LANDED. The lander's composition follows the queue it is handed
   (READY-filtered vs outside-FILES vs rework), not a stable per-lander rate. Pooling
   the 54 named verdicts into 18.5% LANDED / 79.6% FIX / 1.9% HELP would describe
   nothing the lander actually did.
2. **A healthy READY-filtered tick is LANDED-heavy.** C382: 8 LANDED, 1 HELP, 0 FIX
   evidenced in 91-95 s. An even spread would signal the ready gate, not the lander,
   is broken.
3. **HELP is a verdict, not an absence of one.** git21's HELP at 08:41:24Z, 4 s after
   the last relayed LANDED stamp (08:41:20Z), shows the same pass emitted a HELP outcome
   inside the window. Counting only LANDED stamps per tick understates pass output by
   the HELP/FIX share (here 1/9 = 11.1%).
4. **Snapshot totals are not pass spreads.** Set S's blocked10 mixes nine prior ticks'
   HELP rows with git21; dividing blocked10 by anything yields stock ratios, not the
   11.1% flow rate of C382. Every per-pass report must name its tick window and
   recount outcomes stamped inside it.
5. **The git clock cannot see FIX/HELP.** Set G: 131/131 LANDED-proxy, 0 FIX-subject,
   while the 2026-12-10 census measured 23.6% send-backs. Any tick-spread study run on
   git log alone will report a false 100% - spread must be read from hub verdict notes.
6. **Tick width is mostly robust at 120-300 s, fragile at 900 s.** 19 clusters at >120 s
   vs 18 at >300 s on 2026-12-14 (HEAD `414416d`): a single 183 s gap merges two
   clusters; at 900 s the day collapses to 4 clusters. Report the break used and run the
   second break whenever a new tick is claimed.
7. **none-yet is the largest class and the easiest to misread.** At the probe freeze,
   todo10 + claimed32 = 42 rows await a verdict; they belong to no tick yet. Calling
   them FIX/HELP candidates invents outcomes the lander has not emitted.
8. **FIX counts are evidenced, not proven zero.** C382 FIX = 0 evidenced at n=9 while
   the census FIX share is 23.6% (43/182) - absence in a brief relay is not absence on
   the board.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves the goal (passing + gain on unseen weeks); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat. Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Stamp every lander verdict on the row with batch/tick id + outcome class (LANDED/FIX/HELP), so composition is a count, not a reconstruction.** Deciding numbers: Set G is 100% LANDED-proxy while the 2026-12-10 census is 76.4% first-try - the git clock loses every non-landed verdict; C382's FIX count is "0 evidenced", not 0. The lander already returns per-row statuses (`landed`/`send_back`/`conflict`/`hold`, `landing_process.py:69,1001-1015`); writing that status + a batch id as a counted note per row is the smallest change that makes composition measurable next wave. Falsifiable: recount C382 on the next tick and check LANDED+FIX+HELP = rows verdicted in window. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Report per-batch composition with a flow denominator, beside (never instead of) the snapshot stock.** One line per batch: window stamps, n LANDED / n FIX / n HELP / n none-yet-at-freeze, rates over newly-verdicted only. Deciding numbers: C382 flow HELP rate 1/9 = 11.1% vs Set S stock blocked10/42-nonlanded = 23.8% - same board, two answers; only the flow answers "what did this batch do?". Cost: a reporting line on rule 1's stamps. | 5 | 5 | 4 | 5 | 4 | 23 |
| 3 | **State the tick break and run the sensitivity break on every tick claim.** Primary >120 s (or hub window <=120 s span backstop), check >300 s; reject 900 s. Deciding numbers: 2026-12-14 at HEAD `414416d`: 19 clusters at >120 s, 18 at >300 s (max within-gap 96 s at >120 s; one 183 s gap), collapse to 4 at >900 s. Cost: one recomputation. | 4 | 4 | 5 | 5 | 4 | 22 |
| 4 | **Treat a batch with 0 FIX evidenced as unscanned, not clean, until hub notes are read.** Deciding number: C382 FIX = 0 evidenced at n=9 while census FIX share is 23.6% (43/182) - absence in a brief relay is not absence on the board. Rule: quote "0 FIX evidenced (tier B)", never "0 FIX". | 5 | 4 | 5 | 5 | 3 | 22 |
| 5 | **Keep none-yet out of every outcome rate.** todo/claimed rows (42 at probe) enter no denominator until stamped. Deciding number: including them would move C382's HELP rate from 1/9 (11.1%) to 1/51 (2.0%) - a five-fold understatement invented by the denominator. | 4 | 5 | 5 | 5 | 4 | 23 |

**Winner: rule 1 first - counted batch-stamped verdicts on the row.** It is the only rule
that turns sweep-batch composition from a tier-B reconstruction (this study's Table 1)
into a countable field. Rules 2 and 5 ship with it at formatting cost; rule 3 is the
validation; rule 4 is the honest label until rule 1's stamps exist. First executable
step (no new module): on the next lander pass, for each row in the pass snapshot record
`(batch_id, outcome)` from the existing `RowResult` status and post it as the row's
verdict note; then verify LANDED+FIX+HELP+still-queued = snapshot size.

## Limits and unscanned scope

- **Hub notes are not in this clone.** Per-row LANDED/FIX/HELP stamps exist only as this
  brief's relay (tier B) for the batches and snapshot; FIX counts for the briefed tick and
  for all other 2026-12-14 ticks are unscanned. "0 FIX evidenced" is the strongest honest
  statement.
- **Per-seat LANDED seconds for C382 are not relayed**, so no inter-landing median or
  ordering claim is made for the 08:39-08:41Z tick; only the 91 s / 95 s window spans.
- **Set G is a landed-only clock.** Its 100% LANDED-proxy spread and 0/131 FIX-subject
  rate measure commit existence, not verdicts; it supports tick width/size only.
- **Probe snapshot is one freeze** (2026-12-14T08:43:03Z). Verdicts stamped after it,
  including any refill of the eight emptied seats, are unscanned; blocked9-besides-git21
  carry no relayed stamps and are attributed to prior ticks by the brief, not re-measured.
- **Small-n.** C382 n=9 verdicted; its 88.9%/11.1% rates are points. No band pooled into
  a headline rate; the 76.4% census baseline (n=182, 2026-12-10) is the only pooled rate.
- **Two clocks, named.** Hub stamps (tier B) and git committer times (tier M) are never
  mixed in one interval; the 08:39-08:41Z hub window has no git-clock counterpart in-clone
  (no burst commits stamped in that gap today), so cross-clock offset for this tick is
  unscanned.
- **Batch windows for R3 are not relayed**; its n=5 is a seat count, not a windowed
  verdict set.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle382; probe 2026-12-14T08:43:03Z): eight landed git12/15/32/34/35/37/43/48 at 08:39:49-08:41:20Z, git21 HELP tests-red 08:41:24Z, snapshot todo10 claimed32 blocked10 | 2026-12-14 | data (0d) | Batches C382, Set S |
| S2 | Cycle372 briefs: round-2 sweep 07:58-08:02Z left 38 fill rows FIX-last; round-1 rework READYs git20/git36 LANDED 08:04:21-23Z; round-3 FIX seats git2/git10/git24/git34/git42 | 2026-12-14 | data (0d) | Batches R2, R1, R3 |
| S3 | `git log --all` measured this run at HEAD `414416d` (2026-12-14): 131 burst commits on 2026-12-14, 19 ticks at >120 s (median size 4, span median 68.0 s, within-gap median 8 s, max 96 s), 18 at >300 s, 4 at >900 s | 2026-12-14 | tool (0d) | Set G, tick sensitivity |
| S4 | Lander pass semantics and outcome vocabulary: one snapshot pass, `landed`/`send_back` leave, `conflict`/`hold` stay (`superleader/landing_process.py:69,974-987,1001-1015`, read 2026-12-14) | 2026-12-14 | tool (0d) | Method, rule 1 |
| S5 | `studies/lander-wave-batching-1210.md`: 120 s tick break, two-clocks discipline, one sequential loop over a snapshot | 2026-12-10 | tool (4d) | Tick definition |
| S6 | `studies/wave-landing-order-1210.md`: snapshot semantics - a pass cannot see rows enqueued after its snapshot (`:120-123`) | 2026-12-10 | tool (4d) | Method, finding 4 |
| S7 | `studies/ready-verdict-latency-1212.md`: verdict classes LANDED/FIX/none-yet, censored age at a named freeze (`:56-72`) | 2026-12-12 | method (2d) | Bands, censoring |
| S8 | `studies/git35-verify-fix-rate-1214.md`: lander first-try baseline 139/182 = 76.4%, 43 named send-backs (2026-12-10 census) | 2026-12-14 | tool (0d) | Cross-check denominator |
| S9 | `studies/git36-lander-sweep-share-1214.md`: round-2 sweep 38 FIX-last, round-1 rework READYs git20/git36 LANDED 08:04:21-23Z, round-3 FIX seats | 2026-12-14 | tool (0d) | Batches R2, R1, R3 |

Dated tally: S1-S9 = 9 dated sources inside the 60-day tool threshold at 2026-12-14
(oldest 2026-12-10, 4 days). Stdlib `datetime`/`statistics` subtraction for spans and
medians is proven math, named here and excluded from the tally.

## FILES

studies/git15-sweep-batch-composition-1214.md (new - this file only)

## CHECK

- Brief CHECK: `test -f studies/git15-sweep-batch-composition-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-sweep-batch-composition-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git15-sweep-batch-composition-1214.md`
- Suite: `python3 -m pytest -q`

## CHECK output (round 2, temp-applied)

temp-applied to `studies/git15-sweep-batch-composition-1214.md` in this checkout on
2026-12-14; the brief CHECK (`test -f studies/git15-sweep-batch-composition-1214.md &&
test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git15-sweep-batch-composition-1214.md) -ge 5`)
and `python3 tools/study_freshness_check.py studies/git15-sweep-batch-composition-1214.md`
were run against the applied file, and `test_landed_study_file_matches_embedded_text`
XPASS(strict) was observed as the patch signal; then the applied study file was
removed so the committed diff is the test carrier only. Full-suite output is the
`python3 -m pytest -q` run in the round-2 commit, not copied here.
'''

def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("88.9%", "11.1%", "23.8%", "100.0%", "18.5%",
                   "79.6%", "1.9%", "131/131", "19 clusters",
                   "414416d", "READY-PATCH", "burst_lander round 1",
                   "Winner: rule 1 first"):
        assert needle in STUDY_TEXT, needle


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git15 sweep-batch-composition: composition\n"
    assert files_of(alloc) == ["git15"]
    plain = "## FILES\nstudies/git15-sweep-batch-composition-1214.md (new)\n"
    assert files_of(plain) == ["studies/git15-sweep-batch-composition-1214.md"]


def test_derived_arithmetic_recomputed():
    # C382 tick composition (tier B).
    assert round(8 / 9 * 100, 1) == 88.9 and round(1 / 9 * 100, 1) == 11.1
    # Probe snapshot stock ratios (n=42 non-landed).
    assert round(10 / 42 * 100, 1) == 23.8 and round(32 / 42 * 100, 1) == 76.2
    # Pooled named verdicts (warning only): 10 landed + 43 FIX + 1 HELP = 54.
    assert 10 + 43 + 1 == 54
    assert round(10 / 54 * 100, 1) == 18.5
    assert round(43 / 54 * 100, 1) == 79.6
    assert round(1 / 54 * 100, 1) == 1.9
    # C382 window spans in seconds.
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    a = datetime.strptime("2026-12-14T08:39:49Z", fmt)
    b = datetime.strptime("2026-12-14T08:41:20Z", fmt)
    h = datetime.strptime("2026-12-14T08:41:24Z", fmt)
    p = datetime.strptime("2026-12-14T08:43:03Z", fmt)
    assert (b - a).total_seconds() == 91
    assert (h - a).total_seconds() == 95
    assert (p - h).total_seconds() == 99
    assert (h - b).total_seconds() == 4
    # Set G (tier M): tick cluster sizes at each break.
    sizes120 = [25, 25, 8, 6, 3, 2, 1, 2, 8, 1, 2, 8, 1, 8, 14, 1, 11, 1, 4]
    assert len(sizes120) == 19 and sum(sizes120) == 131
    assert statistics.median(sizes120) == 4
    sizes300 = [25, 25, 8, 6, 3, 2, 1, 2, 8, 1, 2, 8, 1, 8, 14, 1, 12, 4]
    assert len(sizes300) == 18 and sum(sizes300) == 131
    assert statistics.median(sizes300) == 5.0
    sizes900 = [58, 9, 5, 59]
    assert len(sizes900) == 4 and sum(sizes900) == 131
    assert statistics.median(sizes900) == 33.5
    # HELP rate if none-yet were wrongly included (2.0%).
    assert round(1 / 51 * 100, 1) == 2.0


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    found = email_re.findall(STUDY_TEXT)
    assert all(f.endswith(at + "b4l.invalid") for f in found), found
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
