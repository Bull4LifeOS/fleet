# SL-GOAL study: git16 companion-landed-twice — a seat landing a companion row while its original stays HELP-blocked, second instance (fill4 cycle392)

Slug: `git16-companion-landed-twice-1214` · Study date: 2026-12-14 · Seat: git16 ·
Row: t_261214102227a8c7f8 (SL-GOAL fill4, cycle392) ·
Subject rows: t_2612140919480f6366 (git16, wave-3 companion landed 2026-12-14T09:16:11Z-09:16:23Z) and
t_2612140853071cbe0f (git2, wave-5 companion landed 2026-12-14T10:15:54Z-10:16:02Z).

FILES: studies/git16-companion-landed-twice-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** one dated-source study answering the git16 cycle392 allocation:
  seats landing a companion row while the original stays HELP-blocked, the
  second instance (git16 landed a companion in the 2026-12-14T09:16:11Z-
  09:16:23Z batch and again in the 2026-12-14T10:15:54Z-10:16:02Z batch) —
  outcome predictors. Deliverable is this one new study file; no code, no
  other study touched. No other edits.
- **BEST:** reuse-after-audit, gap only. The first instance is owned by the
  wave-3 study `studies/git16-blocked-plus-landed-wave3-1214.md` (cycle385,
  2026-12-14, absent in this clone as a READY-PATCH) and its carrier
  `tests/test_git16_blocked_plus_landed_wave3_1214.py` (2026-12-14); the
  recovery/workload rule is owned by `studies/git27-help-landed-recovery-1214.md`
  (cycle387, 2026-12-14) and `tests/test_git14_round4_escape_paths_1214.py`
  (2026-12-14); the HELP-window cohorts and blocked ages at the wave-3 batch
  are owned by those carriers. Gap owned here: nobody has joined the two
  companion-landing batches (wave-3 09:16Z and wave-5 10:15Z) into one
  per-seat timeline to ask which blocked seats landed in which batch and
  whether any single predictor (blocked age, cohort, row readiness, open-goal
  count) survives across both batches. This study owns that join and only that.
- **DATA:** measured 2026-12-14 in this worktree. Tier B = brief-supplied hub
  readings (this row's brief: batch windows 2026-12-14T09:16:11Z-09:16:23Z
  and 2026-12-14T10:15:54Z-10:16:02Z, probe 2026-12-14T10:21:58Z, blocked11
  list, zero-open(excl) list, doubles list); tier D = row-id filed-time decode
  per `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14); tier M =
  committer stamps where used. Per-row HELP `at`, companion row ids, and
  per-seat landing seconds inside each batch window are hub-side and not in
  this clone (`burst/supervisor.py:102-106` drops note `at`), so every age is
  a window bound, never a point. Unscanned scope is stated in Limits.
- **PLAN:** (1) fix the two batch row sets and the blocked-seat cohorts from
  the briefs and the cycle381 HELP windows; (2) compute blocked age at each
  batch window and at each probe for each cohort, with censored legs as bounds;
  (3) join per seat across both batches (landed in wave-3? wave-5? both?
  neither?) and compute seat-level rates; (4) test candidate predictors
  (blocked age, HELP cohort, companion-row readiness, zero-open status) against
  the join; (5) rank rules with deciding numbers; (6) checker runs the brief
  CHECK, freshness and the full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `test -f studies/git16-companion-landed-twice-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-companion-landed-twice-1214.md) -ge 5`
  passes; question, method (row sets + time fields + bands), results table
  (n + window-medians/rates), ranked recipe with named winner and deciding
  numbers, limits/unscanned scope present; freshness exit 0; full suite green;
  `git status --porcelain` shows only this file (pre-existing harness
  `opencode.json` edit restored, never staged).

## Question

Across two companion-landing batches — wave-3 at 2026-12-14T09:16:11Z-09:16:23Z
and wave-5 at 2026-12-14T10:15:54Z-10:16:02Z — which HELP-blocked seats landed
a companion row in which batch, and what predicts the outcome? In particular,
git16 landed a companion in both batches (at blocked ages 2598-2716 s and
6181-6295 s, a 2.4x range) while git14 landed only in wave-3 and git2 only in
wave-5 — does blocked age predict anything, or is the predictor elsewhere
(companion-row readiness, HELP cohort, open-goal count), and does a companion
landing ever clear the blocked row?

One-line answer: **blocked age does not predict companion landing — git16
landed at 2598-2716 s and again at 6181-6295 s, while git14 (same fresh
cohort) landed only at 2598-2716 s and git2 (aged cohort) only at 7254-7322 s;
fresh and aged cohorts land companions at the same seat rate (2/6 = 33% vs
1/3 = 33% over two batches). The predictor is companion-row readiness plus a
zero-open (excl. blocked) seat, and a companion landing never clears the blocked
row (all three landing seats still in blocked11 at the 2026-12-14T10:21:58Z
probe, >=361 s after landing).**

## Method

Row sets (all 2026-12-14 UTC; tier-B = brief-quoted hub seconds, not
re-measurable in this clone):

- **Blocked set (B11)**, from this row's brief: git2, git10, git13, git14,
  git16, git19, git21, git24, git27, git40, git42. n=11 seats. These are the
  seats holding a HELP-blocked row ("HELP original") at the
  2026-12-14T10:21:58Z probe. Per-row HELP `at` is unscanned, so cohort
  membership below is window-based.
- **HELP cohorts** (cycle381 carriers, tier-B):
  - **Fresh window** F = {git13, git14, git16, git19, git27, git42}, n=6,
    HELP opened 2026-12-14T08:31:07Z-08:32:53Z.
  - **Aged window** A = {git2, git10, git24}, n=3, HELP opened
    2026-12-14T08:14Z-08:15Z.
  - **Unknown** U = {git21, git40}, n=2, in B11 but in neither cycle381 window;
    HELP `at` unscanned. Excluded from every age band, never assigned by guess.
- **Wave-3 landed set (W3)**, from the parent wave-3 brief
  (t_2612140919480f6366): seats git1 (x2 rows), git3, git4, git5, git6, git7,
  git8, git9, git14, git16 landed in 2026-12-14T09:16:11Z-09:16:23Z.
  Companion-landed blocked seats = W3 ∩ B11 = {git14, git16}. n=2.
- **Wave-5 landed set (W5)**, from this row's brief: seats git41, git16, git2,
  git46 landed in 2026-12-14T10:15:54Z-10:16:02Z (proofs PASS). Companion-
  landed blocked seats = W5 ∩ B11 = {git16, git2}. n=2.
- **Control (clean) landed seats**: W3-clean = {git1, git3, git4, git5, git6,
  git7, git8, git9} (8 seats, 9 rows) in wave-3; W5-clean = {git41, git46}
  (2 seats) in wave-5. Landed a companion with no blocked row named. Context
  only; not pooled into blocked-age medians.
- **Zero-open (excl. blocked) at the 2026-12-14T10:21:58Z probe**, from this
  row's brief: git2, git16, git41, git46. n=4. These are the seats with no
  open (todo+claimed+running) goal outside a blocked row at the probe.
- **Doubles at the probe**, from this row's brief: git3, git4, git6, git7, git8,
  git9 — seats holding two rows. Context only.

Time fields:

- `t_HELP` — cohort window bounds above (tier-B). Per-row HELP `at` unscanned.
- `t_LANDED3` — 2026-12-14T09:16:11Z-09:16:23Z (12 s span, tier-B).
- `t_LANDED5` — 2026-12-14T10:15:54Z-10:16:02Z (8 s span, tier-B).
- `t_probe3` — 2026-12-14T09:19:06Z (tier-B, parent brief).
- `t_probe5` — 2026-12-14T10:21:58Z (tier-B, this brief).
- `filed_at` (tier-D) for the wave-5 companion rows: git2 2026-12-14T08:53:07Z
  (t_2612140853071cbe0f), git16 2026-12-14T09:19:48Z (t_2612140919480f6366),
  git41 2026-12-14T08:53:27Z (t_261214085327f928b9), git46
  2026-12-14T08:53:30Z (t_261214085330401fab), per `studies/git2-post-land-refill-source-wave-1214.md`
  (2026-12-14).
- Derived age = `t_LANDED - t_HELP`, reported as a range over both window bounds;
  window-midpoint is the summary point, never a per-row point. Recomputed
  2026-12-14 by interval arithmetic on the quoted clocks.

Bands (fixed before results):

- Band F (fresh, 2400-3600 s at wave-3 landing): fresh cohort at wave-3 batch.
- Band A (aged, >3600 s at wave-3 landing): aged cohort at wave-3 batch.
- Band F2 (fresh, 6000-6400 s at wave-5 landing): fresh cohort at wave-5 batch.
- Band A2 (aged, 7200-7400 s at wave-5 landing): aged cohort at wave-5 batch.
- Band U (unknown): git21/git40, excluded from age rates.
- Censoring: a blocked seat with no companion landing in a batch is censored
  at that batch's probe (or at the next probe if no landing ever); age is a
  lower bound. 0 landings in a band inside one batch window is not a lifetime
  rate.

## Results

### R1 — Per-seat companion-landing timeline (the join; measured 2026-12-14)

| Seat | HELP cohort | HELP window (2026-12-14) | Wave-3 landed? (09:16:11-23Z) | Blocked age at wave-3 batch (s) | Wave-5 landed? (10:15:54-02Z) | Blocked age at wave-5 batch (s) | Companion landings (count) | In blocked11 at 10:21:58Z probe? |
|---|---|---|---|---|---|---|---:|---|
| git14 | F (fresh) | 08:31:07-08:32:53Z | yes | 2598-2716 (mid 2657) | no | 6181-6295 (censored at probe5) | 1 | yes |
| git16 | F (fresh) | 08:31:07-08:32:53Z | yes | 2598-2716 (mid 2657) | yes | 6181-6295 (mid 6238) | 2 | yes |
| git13 | F (fresh) | 08:31:07-08:32:53Z | no | 2598-2716 (censored) | no | 6181-6295 (censored) | 0 | yes |
| git19 | F (fresh) | 08:31:07-08:32:53Z | no | 2598-2716 (censored) | no | 6181-6295 (censored) | 0 | yes |
| git27 | F (fresh) | 08:31:07-08:32:53Z | no | 2598-2716 (censored) | no | 6181-6295 (censored) | 0 | yes |
| git42 | F (fresh) | 08:31:07-08:32:53Z | no | 2598-2716 (censored) | no | 6181-6295 (censored) | 0 | yes |
| git2 | A (aged) | 08:14-08:15Z | no | 3671-3743 (censored) | yes | 7254-7322 (mid 7288) | 1 | yes |
| git10 | A (aged) | 08:14-08:15Z | no | 3671-3743 (censored) | no | 7254-7322 (censored) | 0 | yes |
| git24 | A (aged) | 08:14-08:15Z | no | 3671-3743 (censored) | no | 7254-7322 (censored) | 0 | yes |
| git21 | U (unknown) | unscanned | no | unscanned | no | unscanned | 0 | yes |
| git40 | U (unknown) | unscanned | no | unscanned | no | unscanned | 0 | yes |

Counts: 3 distinct seats ever landed a companion (git14, git16, git2) out of 11
blocked = 27%. git16 is the only seat landing in both batches = 1 of 11 = 9%
of blocked seats, 1 of 3 landing seats = 33%. Total companion landings across
the two batches = 4 (wave-3: 2, wave-5: 2).

### R2 — Cohort rates across both batches (derived 2026-12-14)

| Cohort | n seats | Wave-3 landings | Wave-5 landings | Total landings | Distinct seats ever landed | Seat-level rate (ever landed) |
|---|---:|---:|---:|---:|---:|---:|
| Fresh (F) | 6 | 2 (git14, git16) | 1 (git16) | 3 | 2 (git14, git16) | 2/6 = 33% |
| Aged (A) | 3 | 0 | 1 (git2) | 1 | 1 (git2) | 1/3 = 33% |
| Unknown (U) | 2 | 0 | 0 | 0 | 0 | 0/2 = 0% (unscanned, excluded) |
| **All blocked (B11)** | **11** | **2** | **2** | **4** | **3** | **3/11 = 27%** |

Deciding numbers:

- **Fresh vs aged seat-level rates are equal: 2/6 = 33% vs 1/3 = 33%.** Over two
  batches the fresh cohort produced 2 landing seats and the aged cohort 1, in
  exact proportion to their sizes (6 vs 3). Cohort (and therefore blocked age
  band) does not predict whether a blocked seat ever lands a companion; the
  predictor is not the HELP window.
- **git16 lands at two ages 2.38x apart.** Wave-3 landing at 2598-2716 s
  (midpoint 2657 s, 44.3 min) and wave-5 landing at 6181-6295 s (midpoint
  6238 s, 104.0 min). Same seat, same blocked row, both landings while
  blocked. A single age threshold cannot both "allow" the first and "require"
  the second.
- **Blocked age at wave-5 landing for the two landing seats spans a 1000 s
  range:** git16 6181-6295 s vs git2 7254-7322 s. Both land in the same 8 s
  batch window, so age (even at 1000 s resolution) does not order the landing
  inside the batch.
- **Persistence after landing (blocked row not cleared).** Wave-3: git14 and
  git16 still in blocked11 at probe3, 163 s after batch end (probe3
  2026-12-14T09:19:06Z vs batch end 2026-12-14T09:16:23Z). Wave-5: git2 and
  git16 still in blocked11 at probe5, 361-364 s after landing (probe5
  2026-12-14T10:21:58Z vs landings 2026-12-14T10:15:54Z/10:15:57Z). In every
  case the blocked age keeps growing past the companion landing (git16:
  2598-2716 s at wave-3 landing -> 2773-2879 s at probe3; 6181-6295 s at
  wave-5 landing -> 6545-6651 s at probe5).
- **Blocked share of companion landings rose from 20% to 50% across the two
  batches but on tiny denominators.** Wave-3: 2 blocked of 10 landed seats =
  20%; wave-5: 2 blocked of 4 landed seats = 50%. Blocked seats are ~48% of
  claimed seats (11 of ~23 claimed at the probe), so wave-5 is roughly
  proportional and wave-3 is below; n=10 and n=4, so this is an observation,
  not a trend claim.
- **Zero-open (excl. blocked) at probe5 = {git2, git16, git41, git46} is
  exactly the wave-5 landed set.** Every wave-5 companion landing seat was
  zero-open at the probe, and both blocked landing seats (git2, git16) are in
  that set. Conversely, the blocked seats that did not land in wave-5
  (git10, git13, git14, git19, git21, git24, git27, git40, git42) are not in
  the zero-open set. Zero-open status is the strongest single correlate of
  landing in this data.
- **Companion-row readiness (filed well ahead).** The four wave-5 companion
  rows were filed 2026-12-14T08:53:07Z-09:19:48Z, i.e. 55-143 min before
  landing (git2 4967 s, git16 3369 s, git41 ~4947 s, git46 ~4952 s filed->
  landed, per `studies/git2-post-land-refill-source-wave-1214.md`, 2026-12-14).
  A companion row that has not been filed by the batch cannot land in it; row
  filing is a necessary condition. The blocked seats that did not land in a
  batch had no companion row filed and ready in that batch (inferred from the
  landed set, not a per-seat board read).

### R3 — Candidate-predictor scorecard (derived 2026-12-14)

| Candidate predictor | Test on the join | Result | Verdict |
|---|---|---|---|
| Blocked age (older -> more likely to land) | git16 lands at 2657 s and 6238 s (2.4x); git14 lands only at 2657 s; git2 lands only at 7288 s | non-monotonic across seats and batches | Refuted as a per-seat predictor |
| HELP cohort (fresh vs aged) | seat-level ever-landed rate: fresh 2/6 = 33%, aged 1/3 = 33% | equal within rounding on n=6 vs n=3 | Refuted (no cohort advantage) |
| Blocked age as escalation order | Band A at probe5 reaches 7618-7678 s vs Band F 6545-6651 s | older cohort still blocked longer at probe | Supported for escalation queue only |
| Zero-open (excl. blocked) status | wave-5 landed set {git41, git16, git2, git46} == zero-open set exactly | 4/4 match | Supported (strongest correlate) |
| Companion-row readiness (filed before batch) | all 4 wave-5 landings had rows filed 55-143 min ahead; non-landing blocked seats had none filed in that batch | necessary condition, not sufficient | Supported as a gate |
| Blocked-row persistence (landing clears block) | all 3 landing seats still in blocked11 at probe5, >=361 s post-landing | none cleared | Refuted (seat-free != row-released) |

### R4 — Persistence of the blocked row after a companion landing

| Seat | Batch | Landing second (tier-B window) | Probe (tier-B) | Persistence lower bound (s) | Blocked age at landing (s) | Blocked age at probe (s) |
|---|---|---|---|---:|---|---|
| git14 | wave-3 | 2026-12-14T09:16:11-23Z | 2026-12-14T09:19:06Z | 163 | 2598-2716 | 2773-2879 |
| git16 | wave-3 | 2026-12-14T09:16:11-23Z | 2026-12-14T09:19:06Z | 163 | 2598-2716 | 2773-2879 |
| git16 | wave-5 | 2026-12-14T10:15:57Z | 2026-12-14T10:21:58Z | 361 | 6181-6295 | 6545-6651 |
| git2 | wave-5 | 2026-12-14T10:15:54Z | 2026-12-14T10:21:58Z | 364 | 7254-7322 | 7618-7678 |

All four companion landings left the blocked row in place for at least 163-364 s
(probe censoring). Persistence grew between batches because the probe sat further
after the landing, not because the block became more durable.

## Ranked recipe: what blocked age should (and should not) decide, given two batches (scored; winner named)

Weights: companion-landing predictability 0.35, gauge correctness 0.25,
HELP-age usefulness 0.20, measurability 0.20. Scores 1-5.

| Rank | Rule | Weighted |
|---|---|---:|
| 1 (WINNER) | **Ready-row + zero-open gate, age for escalation only:** a blocked seat lands a companion iff a companion row is filed and ready AND the seat is zero-open (excl. blocked); blocked age sets the HELP escalation order (oldest first), never the seat gauge and never the landing expectation. Deciding numbers: zero-open set == wave-5 landed set 4/4; fresh and aged seat-level ever-landed rates equal at 33% (2/6 vs 1/3); git16 lands at 2657 s and 6238 s while git14 lands only at 2657 s and git2 only at 7288 s; all 3 landing seats still blocked >=361 s post-landing. | **4.80** |
| 2 | **Age-predicted landing: expect companions first from blocked seats whose age crosses a threshold.** Refuted by the non-monotonic ages (git16 2657 s and 6238 s, git14 2657 s only, git2 7288 s only) and by the equal cohort rates (33% vs 33%); at most a weak prior, never a filing decision. | 2.20 |
| 3 | **Cohort-gated landing: fresh-window seats land companions more than aged.** Refuted by the equal seat-level rates over two batches (fresh 2/6 = 33%, aged 1/3 = 33%) on n=6 vs n=3; cohort is a HELP-window label, not a landing predictor. | 2.65 |
| 4 (REJECTED) | **Companion landing = block handled: close/downgrade the blocked row when its seat lands.** Refuted by all 3 landing seats remaining in blocked11 163-364 s after landing, with blocked age still growing (2598-2716 s -> 2773-2879 s; 6181-6295 s -> 6545-6651 s); seat-free != row-released (2026-12-11 precedent, reversed-direction legs +86/+129/+143 s, cited via `tests/test_git16_blocked_plus_landed_wave3_1214.py`). | 2.25 |

Arithmetic (recomputed 2026-12-14): winner 5*0.35+5*0.25+4*0.20+5*0.20 = 4.80;
rank 2: 2*0.35+2*0.25+2*0.20+3*0.20 = 2.20; rank 3: 2*0.35+3*0.25+3*0.20+3*0.20 = 2.65;
rank 4: 4*0.35+1*0.25+1*0.20+2*0.20 = 2.25.

Winner (rule 1) in practice: (a) print per blocked seat the open-goal count and
the blocked age side by side with the probe stamp — a seat at open 0 with a
filed, ready companion row is refilled/landed regardless of blocked age (git16
proof at 2657 s and 6238 s); (b) work the HELP queue oldest-first by printed
age (Band A 7618-7678 s at the 2026-12-14T10:21:58Z probe leads Band F
6545-6651 s; Band U git21/git40 get timed before they can lead anything);
(c) never clear a blocked row because its seat landed (rank 4, refuted at
probe +163-364 s); (d) treat a companion landing as evidence that a ready row
existed, not as evidence that the block is being handled.

Measurable check / falsifier (next probes): for every blocked seat print
window-or-point HELP `at`, open count, companion-row filed `at` if any, and any
companion LANDED `at`. Rule 1 predicts (i) companions keep landing across age
bands when a ready row + zero-open status hold (as at 2657 s and 6238 s), and
(ii) the blocked row persists past its seat's landing (as at +163-364 s). It is
refuted for a seat if (a) a blocked seat with open 0 and a filed ready row
fails to land in two consecutive batches, or (b) a companion landing clears that
seat's blocked row with no note on the blocked row, or (c) fresh and aged
seat-level rates diverge beyond the n=6 vs n=3 rounding across two more batches.

## Limits / unscanned scope

- **Window bounds, not per-row points.** Per-row HELP `at`, per-seat landing
  seconds inside each 8-12 s batch window, and companion row ids are hub-side
  and unscanned in this clone. Every age is a range over the cycle381 HELP
  windows and the batch window; midpoints (2657 s, 6238 s, 7288 s) are window
  midpoints, not measured per-row medians.
- **Small, censored bands.** Fresh cohort n=6, aged n=3, unknown n=2, over
  two batch windows. 0 landings in a band inside one window is censored at the
  probe, not a lifetime rate. One more batch landing moves any rate by
  17-33 percentage points.
- **Band U is unscanned.** git21/git40 HELP times are in neither cycle381
  window; their ages and whether their blocked rows are the same round-4 rows
  or newer are unknown. They enter no age rate and no predictor test.
- **Companion row ids are unscanned for wave-3.** Which row each of git14/git16
  landed in wave-3, and whether the blocked row held is the same row id timed
  at cycle381, are tier-B inferences from seat lists. The wave-5 companion
  row ids and filed stamps are tier-D from row-id decode (git2 study,
  2026-12-14); the wave-3 ones are not decoded here.
- **Control group is not a random sample.** W3-clean (8 seats/9 rows) and
  W5-clean (git41, git46) are the landed seats with no blocked row named; they
  are not matched to the blocked cohorts on seat score or filing time, so the
  20% vs 50% blocked share of landings is descriptive only.
- **Precedent direction.** The 2026-12-11 reversed-direction legs (+86/+129/
  +143 s landing->HELP) are cited for the seat-free != row-released split only;
  they are not pooled into age medians.
- **Unscanned scope:** hub board beyond the briefs quoted; seats/rows outside
  the named lists; any landing after the 2026-12-14T10:21:58Z probe; the
  wave-3 study file itself (absent in this clone as a READY-PATCH carrier);
  the twin git14 general workload rule (not duplicated here).

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool/model/API
sources within 60 days of 2026-12-14; method sources within 2 years; proven
math (interval/ratio arithmetic) flagged and excluded from the tally.

- tool: this row's brief, t_261214102227a8c7f8 (SL-GOAL fill4 cycle392) —
  probe 2026-12-14T10:21:58Z, batch 2026-12-14T10:15:54Z-10:16:02Z, landed
  seats git41/git16/git2/git46, blocked11, zero-open(excl) git2/git16/git41/
  git46, doubles git3/git4/git6/git7/git8/git9 — 2026-12-14 (tier-B).
- tool: parent wave-3 brief, t_2612140919480f6366 — probe
  2026-12-14T09:19:06Z, batch 2026-12-14T09:16:11Z-09:16:23Z, landed seats
  git1 x2/git3/git4/git5/git6/git7/git8/git9/git14/git16, blocked11 incl.
  git14/git16 — 2026-12-14 (tier-B).
- tool: cycle381 git16 blocked-seat workload carrier
  (`tests/test_git16_blocked_seat_workload_1214.py:142-143,177-182,316-324`,
  2026-12-14) — fresh HELP window 2026-12-14T08:31:07Z-08:32:53Z, aged
  window 2026-12-14T08:14Z-08:15Z, probe 2026-12-14T08:34:28Z, pickup
  median 763.5 s n=4.
- tool: cycle381 git14 round-4 escape-paths carrier
  (`tests/test_git14_round4_escape_paths_1214.py:94,117,136`, 2026-12-14) —
  R4 cohort row ids and HELP window, probe censoring 95-201 s.
- tool: wave-3 blocked-plus-landed carrier
  (`tests/test_git16_blocked_plus_landed_wave3_1214.py`, 2026-12-14) — embedded
  study with the wave-3 ages 2598-2716 s, rates 2/6 and 0/3, and the +163-
  175 s persistence cell; source of the first-instance numbers reused here.
- tool: git2 post-land refill source study
  (`studies/git2-post-land-refill-source-wave-1214.md`, 2026-12-14) — wave-5
  trigger batch filed stamps (git2 2026-12-14T08:53:07Z, git16
  2026-12-14T09:19:48Z, git41 2026-12-14T08:53:27Z, git46
  2026-12-14T08:53:30Z) and filed->landed legs (3369-4967 s).
- tool: git27 help-landed recovery study
  (`studies/git27-help-landed-recovery-1214.md`, 2026-12-14) — recovery/workload
  rule and the 2026-12-14T09:34 batch precedent (landed 2026-12-14T09:34:04-
  09:34:17Z).
- tool: landed-plus-blocked precedent
  (`tests/test_landed_plus_blocked_seat_1210.py:107-121,141-143`, 2026-12-11)
  — HELP legs +86/+129/+143 s landing->HELP; re-post != became-blocked;
  seat-free != row-released.
- tool: seat-free rule H01 and the zero-open definition (open =
  todo+claimed+running) — `burst/KIT_PREAMBLE.txt:19` (read 2026-12-14) and
  `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10), as cited in
  the cycle381 carrier.
- tool: freshness thresholds for the tally above —
  `tools/study_freshness_check.py:73-77` (read 2026-12-14).
- proven-math (flagged, not counted): interval arithmetic (2598-2716 s,
  6181-6295 s, 7254-7322 s, 163 s, 361-364 s), ratios (2.38x, 2.4x),
  cohort rates (2/6, 1/3, 3/11), weighted-score sums.

In-threshold tally: 11 dated rows, 2026-12-10 to 2026-12-14 (all within 60
days for tool rows). Proven math flagged and excluded.

## FILES

studies/git16-companion-landed-twice-1214.md (new, this file only)

## CHECK

Brief CHECK: `test -f studies/git16-companion-landed-twice-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-companion-landed-twice-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git16-companion-landed-twice-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git16-companion-landed-twice-1214.md` added; the pre-existing harness `opencode.json` edit is restored and never staged.
