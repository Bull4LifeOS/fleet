# git33 fix-landed-recovery-wave33 1214: FIX->LANDED recovery on the wave-33 batch (the four rows landed 2026-12-14T19:45:45-52Z)

Study date: 2026-12-14

Slug: `git33-fix-landed-recovery-wave33-1214` · Seat: git33 · This row: `t_2612141951301b3abb`
(SL-GOAL fill4 cycle440; filed 2026-12-14 by row-id prefix decode) · Scope: for the 4 rows that
landed in the wave-33 batch on 2026-12-14T19:45:45-52Z (seats git15,16,20,33; proofs PASS, brief
tier B), what FIX->LANDED recovery path did each take — how many FIX rounds are evidenced, where
the time went queue-leg vs land-leg — and which single rule should a lead apply next wave?

Gap-only vs siblings of this same fill (cycle440) and of the landed batch: git15 owns seat claim
age (`studies/git15-seat-claim-age-distribution-wave33-1214.md`, 2026-12-14); git16 owns
blocked-seat recovery (`studies/git16-blocked-seat-recovery-wave33-1214.md`, 2026-12-14); git20
owns AGENT-PULSE claimed->todo releases (`studies/git20-pulse-release-outcomes-wave33-1214.md`,
2026-12-14). The four landed rows' own studies — `studies/git33-fix-landed-recovery-wave30-1214.md`,
`studies/git15-seat-claim-age-distribution-wave30-1214.md`,
`studies/git16-blocked-seat-recovery-wave30-1214.md` (all 2026-12-14) and
`studies/git20-pulse-release-outcomes-wave27-1214.md` (2026-12-14) — own their cohort content and
are cited, not repeated. This file owns the FIX->LANDED recovery read on the wave-33 landed batch
only. The brief's `do_not_repeat: no veto` is respected: no row is vetoed here, evidence only.

FILES: studies/git33-fix-landed-recovery-wave33-1214.md (new, this file only)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row — the row is a study row, so the note lives on its only file)

- **ASKS:** One new file `studies/git33-fix-landed-recovery-wave33-1214.md` answering the fill4
  cycle440 git33 allocation: FIX->LANDED recovery on the wave-33 batch. Done-when: question;
  method (row sets + time fields, bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this file
  in the committed diff.
- **BEST:** Reuse, do not rebuild. The wave-33 batch's four carrier commits are already on
  `origin/main` (measured 2026-12-14, `git log origin/main`); the cross-wave FIX-recovery medians
  and the 08:47Z-batch FIX share are already audited in landed carriers
  (`studies/git50-fix-to-landed-wave7b-1214.md`, `studies/git32-fix-landed-recovery-wave27-1214.md`,
  `tests/test_git33_landed_after_fix_share_1214.py`, all 2026-12-14). Gap this file fills: joining
  the wave-33 landed batch (4 rows, one commit each, measured) to the FIX-recovery benchmarks to
  read the batch's recovery path. Per-row hub FIX/READY/LANDED note instants are NIC in this
  clone (`burst/supervisor.py:102-106` drops note epochs), so every leg is quoted as a bracket or
  marked NIC — no leg is estimated.
- **DATA:** Measured 2026-12-14 in this worktree. Set A (wave-33 batch): four carrier commits
  `4c225bfe` 19:43:30Z (git33, row `t_261214190653ed1e84`), `3877e404` 19:43:33Z (git15,
  `t_26121419064576373e`), `50e1d8d4` 19:43:36Z (git16, `t_2612141906465fe7f1`), `a7ef140e`
  19:43:39Z (git20, `t_2612141821137a01ce`); land window 2026-12-14T19:45:45-52Z and probe mix
  (claimed26/todo24/blocked15; zero-open git15,16,20,33; scoped landed >=1819, 4 new since
  19:41:38Z; proofs PASS) from the brief (tier B); one commit per row id in `git log --all`;
  exactly 1 file per landed diff (236/203/222/198 lines). Context sets B-F: dated 2026-12-14
  quoted carriers, never pooled with Set A.
- **PLAN:** (1) tabulate the wave-33 batch as landed (n=4 rows) with measured commit times, the
  brief's land window and the commit->LANDED bracket; (2) state which fields are computable vs
  NIC; (3) carry the FIX-recovery and zero-FIX benchmarks as context bounds; (4) score a ranked
  recipe; (5) run the brief CHECK + freshness + full suite — the checker sub-agent seat failed to
  return, so the checks were run directly on this row and their real outputs pasted below
  (S02 re-route, no retry of the dead seat); (6) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets +
  time fields + bands) present; results table with n + medians/rates (NIC stated where a median
  cannot be computed); ranked recipe with deciding numbers; limits/unscanned scope stated;
  freshness exit 0; only this file in the committed diff; full suite green with the pass count on
  the RESULT line.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and
> their own agents, and a lead agent plans, hands out, checks and lands work without a person in
> the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the leader's FIX->LANDED rule: the cheapest recovery is no
recovery — a row that never draws a FIX lands at the batch cadence (126-142 s commit->LANDED,
wave-33), while every measured FIX-recovery family costs a median 10616.5-13405 s filed->squash
(row spans 9518-14938 s).

## Question

When the wave-33 batch rows landed (2026-12-14T19:45:45-52Z), what recovery path did each take:
how many FIX rounds are evidenced per row, how was the elapsed time split between the seat leg
(filed->commit) and the land leg (commit->LANDED), and what does wave-33 add against the measured
FIX-recovery benchmarks (the 08:47Z batch's 12/14 = 85.7% FIX-evidenced carriers and the
wave-7/wave-13 recovery medians)? Which path feature — not file count, not age — decides whether
the next wave's row enters recovery at all?

One-line answer: **wave-33 landed 4 rows with 0 FIX rounds evidenced per row (0/4): one carrier
commit each, exactly 1 file each, commit->LANDED bracket 126-142 s (midpoint median 134 s, n=4),
so the batch never entered recovery; the feature that keeps a study row on that path is the
zero-FIX delivery form — the exact allocated FILES path, one file, checks green before READY —
and against every measured benchmark the FIX itself is the dominant cost (recovery median
10616.5 s filed->squash vs no-FIX 2579 s / 1437 s).** DECIDED: hold the zero-FIX delivery form
next wave (exact FILES path, one file, green pre-READY); if a FIX lands anyway, classify the
ground at round 1 — in-diff grounds repair same-form, brief-parse grounds change form that same
round; use the carried deciding numbers below.

## Method

Row sets and time fields (all timestamps UTC; tiers M = measured in git this run,
B = brief/hub-relayed, D = derived, NIC = not in clone):

- **Set A — wave-33 landed batch (tier M+B, n=4 rows, 2026-12-14).** The 4 rows the brief names
  as landed at 19:45:45-52Z, identified by their carrier commits on `origin/main` (measured):
  git33 `4c225bfe` (19:43:30Z), git15 `3877e404` (19:43:33Z), git16 `50e1d8d4` (19:43:36Z),
  git20 `a7ef140e` (19:43:39Z). Time fields: `t(commit)` (M), `t(LANDED)` window
  19:45:45-52Z (B — per-row land instants are not given), `t(filed)` row-id prefix decode (D,
  minute precision), hub `t(FIX)` / `t(READY)` note instants (NIC). `git log --all` shows exactly
  one commit per row id, so no second (post-FIX) commit exists in this clone.
- **Set B — context only, never pooled (08:47Z batch, tier M quoted in carrier, n=14 rows,
  2026-12-14).** `tests/test_git33_landed_after_fix_share_1214.py` (2026-12-14): 12/14 = 85.7%
  FIX-evidenced, all 12 landed at lander marker 3; extended set n=30 with per-marker medians.
- **Set C — context only, never pooled (zero-FIX refill cohort, tier B/M quoted, n=8 rows,
  2026-12-14).** `studies/git50-fix-to-landed-wave7b-1214.md` (2026-12-14): fill18 refills
  0/8 FIX legs, filed->squash 1396-1451 s, median 1437 s.
- **Set D — context only, never pooled (FIX-recovery families, tier B/M quoted, n=6 rows,
  2026-12-14).** `studies/git32-fix-landed-recovery-wave27-1214.md` (2026-12-14) cross-band
  table: wave-7 FIX recoveries median 10616.5 s (n=4, 9518-12872); wave-13 median 13405 s
  (n=2, 12052-14938); no-FIX median 2579 s (n=2, 1221-3937); FIX->LANDED post-FIX passers
  median 1603 s (n=4, 1134-2010).
- **Set E — context only, never pooled (lander quality denominators, tier B/M, 2026-12-14).**
  `studies/git35-verify-fix-rate-1214.md` (2026-12-14): first-try 139/182 = 76.4%; send-back
  43/182 = 23.6%; G1 (files outside FILES) 19/43 = 44.2% of send-backs; in-clone proxy
  24/1963 = 1.2% FIX-message commits and 106/1998 = 5.3% row-id renewal. Plus
  `tests/test_git30_file_outside_fixes_wave_1214.py` (2026-12-14): outside-FILES observable
  0/70 = 0% across 70 wave landings, 95% upper bound 4.3%, study-file cohorts 0/37.
- **Bands.** Recovery path: 0 FIX rounds (in-clone evidenced) vs >=1 FIX round. Leg bands:
  commit->LANDED in seconds (bracket because per-row land instants are NIC); filed->commit in
  minutes (D, minute-prefix decode, +/-60 s). Landed-only sets throughout: every rate is
  conditional on landing (see Limits).

## Results table (n + medians/rates)

### Set A — wave-33 landed batch (tier M commits + tier B land window; hub instants NIC)

| Seat · row | Carrier commit (UTC, M) | Filed prefix (D) | Land window (UTC, B) | FIX rounds evidenced (M) | commit->LANDED bracket (s) | Files · lines (M) |
|---|---|---|---|---:|---:|---:|
| git33 · `t_261214190653ed1e84` | `4c225bfe` 2026-12-14T19:43:30Z | 2026-12-14T19:06Z | 2026-12-14T19:45:45-52Z | 0 | 135-142 | 1 · 236 |
| git15 · `t_26121419064576373e` | `3877e404` 2026-12-14T19:43:33Z | 2026-12-14T19:06Z | 2026-12-14T19:45:45-52Z | 0 | 132-139 | 1 · 203 |
| git16 · `t_2612141906465fe7f1` | `50e1d8d4` 2026-12-14T19:43:36Z | 2026-12-14T19:06Z | 2026-12-14T19:45:45-52Z | 0 | 129-136 | 1 · 222 |
| git20 · `t_2612141821137a01ce` | `a7ef140e` 2026-12-14T19:43:39Z | 2026-12-14T18:21Z | 2026-12-14T19:45:45-52Z | 0 | 126-133 | 1 · 198 |

Set A aggregates (n=4 rows): FIX rounds evidenced 0/4 = 0% (M, in-clone); one commit per row id
4/4 (M); one file per landed diff 4/4 (M); commit span 9 s (19:43:30-39Z) and land span 7 s
(19:45:45-52Z) (M+B); commit->LANDED bracket 126-142 s, midpoint median 134.0 s (D); seat leg
filed->commit 36m31s-37m36s for the three cycle436 rows and 81m40s-82m39s for git20's cycle432
row (D, minute-prefix decode); claim->land 38m46s-39m52s (cycle436 rows) and 83m46s-84m52s
(git20) (D). Hub FIX/READY/LANDED note instants are NIC for all four rows, so FIX rounds hidden
before the visible commit cannot be ruled out — the honest read is "0 FIX rounds evidenced in
this clone", never "0 FIX rounds occurred".

### Context (not pooled): the FIX-cost benchmarks against which wave-33 reads

| Measure | n | Median | Range | Source (all 2026-12-14) |
|---|---:|---:|---:|---|
| FIX->LANDED, post-FIX passers | 4 rows | 1603 s | 1134-2010 s | git32-wave27 cross-band (git47 carrier) |
| Filed->squash, wave-7 FIX recoveries | 4 rows | 10616.5 s | 9518-12872 s | git32-wave27 cross-band |
| Filed->squash, wave-13 FIX recoveries | 2 rows | 13405 s | 12052-14938 s | git32-wave27 cross-band |
| Filed->squash, no-FIX (wave-13) | 2 rows | 2579 s | 1221-3937 s | git32-wave27 cross-band |
| Filed->squash, zero-FIX refills (wave-7b) | 8 rows | 1437 s | 1396-1451 s | git50-fix-to-landed-wave7b |
| FIX->re-READY (git47 carrier) | 4 rows | 911 s | — | quoted in git50-wave7b / git32-wave27 |
| FIX->READY (git39 carrier) | 13 rows | 1274 s | outside-FILES 548 s (n=6); main-conflict 1597.5 s (n=4) | quoted in git50-wave7b |
| 08:47Z batch, >=1 FIX evidenced | 12/14 rows | — | 12/12 = 100% landed at marker 3 | tests/test_git33_landed_after_fix_share_1214 |
| 08:47Z extended, all rows | 30/30 rows | filed->landed 94.8 min | marker medians 61.3 / 78.5 / 106.9 min | same carrier |
| First-try baseline | 139/182 = 76.4% | — | send-back 43/182 = 23.6% | git35-verify-fix-rate |
| G1 outside-FILES share of send-backs | 19/43 = 44.2% | — | G2 17/43 = 39.5% | git35-verify-fix-rate |
| Outside-FILES observable | 0/70 = 0% | — | 95% upper bound 4.3% | tests/test_git30_file_outside_fixes_wave_1214 |
| Form change PASS vs identical-form repeat | 7/7 vs 0/8 | interval 1622 s (n=5) | — | git47 carrier, quoted in git32-wave27 |

### Deciding contrasts (the path, joined)

1. **Wave-33 is the zero-FIX shape, and that is the finding.** 0/4 rows evidence a FIX round;
   4/4 carried one commit of exactly one allocated file; the batch's whole land leg is 126-142 s.
   The two prior zero-FIX batches read the same way (wave-7b refills 8/8, median 1437 s; wave-30
   study cohort 1-round brackets 120-123 s, n=5, 2026-12-14) — the band is stable across waves
   for rows that never draw a FIX.
2. **The FIX, not the queue, is the dominant cost.** Every measured recovery family costs a
   median 10616.5 s (wave-7, n=4) / 13405 s (wave-13, n=2) filed->squash against no-FIX medians
   of 2579 s (wave-13, n=2) and 1437 s (wave-7b, n=8) — a 4.1x-9.3x multiple on the medians
   (proven math on the quoted medians, any age). Wave-33's claim->land (D) stayed under ~85 min
   for all four rows.
3. **Round-1 ground classification still decides the recovery path (carried).** G1 files-outside-
   FILES is 44.2% of all send-backs (19/43, 2026-12-14); form-change rounds PASS 7/7 while
   identical-form repeats PASS 0/8 at median interval 1622 s (n=5, 2026-12-14); same-form repeat
   legs cost r1->r2 median 1619 s + r2->r3 median 1208.5 s (n=4) with 0/5 landings
   (git33-wave30 Set D, 2026-12-14). No wave-33 evidence contradicts the split; wave-33 simply
   never entered it.
4. **The 08:47Z batch is the counterfactual for this same board.** 12/14 = 85.7% of that batch's
   rows drew >=1 FIX and every one of the 12 landed only at marker 3 (median 106.9 min
   filed->landed); the distinguishing feature is delivery form (deferred test-carrier round vs
   direct single-file study delivery), and the observable outside-FILES rate across 70 wave
   landings is 0/70 = 0% for study-file cohorts (0/37).
5. **Refill tracked the land inside the same wake.** The 4 seats read zero-open at the probe
   (git15,16,20,33) were refilled in this same fill: the two replacement rows decodable here
   filed 2026-12-14T19:51:27-31Z, 342-345 s after the land window opened (335-338 s after it
   closed; D, n=2 of 4 — the other two replacement row ids are NIC).

## Findings

F1. **Wave-33's recovery rate is 0/4 evidenced FIX rounds, and the batch cadence is fast.** One
    commit, one allocated file per row; commit->LANDED bracket 126-142 s (n=4). Hub-side FIX
    notes before the visible commit are NIC, so the claim is bounded by evidence, not asserted
    fleet-wide.
F2. **Queue legs, not FIX legs, consumed this batch's time.** Seat leg 36m31s-37m36s (three
    cycle436 rows) / 81m40s-82m39s (git20's cycle432 row) (D) against a 126-142 s land leg
    (M+B) — the land leg is ~8-16x smaller than the smallest measured FIX recovery leg
    (FIX->LANDED 1134-2010 s, n=4) and ~67-119x smaller than the filed->squash recovery
    families (9518-14938 s).
F3. **The deciding feature is delivery form, and it is measurable before the READY.** Exact
    FILES path, one file, checks green: 0/70 observable outside-FILES FIX on study-file cohorts
    (2026-12-14) vs G1 = 44.2% of send-backs fleet-wide (43/182 send-backs, 2026-12-14).
F4. **The wave-33 batch matches the zero-FIX refill family, not the carrier family.** Wave-7b's
    8 fill18 refills (0/8 FIX, median 1437 s, 2026-12-14) and wave-33's 4 study rows (0/4
    evidenced) share the shape; the 08:47Z batch's 12/14 FIX-evidenced test carriers do not.
F5. **A READY left behind a same-file land ages into an extra round (K05 exposure, carried).**
    git5's READY2 stood 1508 s, took FIX2, and only the post-FIX2 READY was landable (+3400 s
    for the cycle, 2026-12-12, quoted in git33-wave30, 2026-12-14). Wave-33's four carrier
    commits all landed within 142 s (M+B), so the exposure did not fire — the bracket, not the
    rule, is what changed (the READY instants themselves stay NIC).
F6. **Age cannot stand in for the FIX read (rejected screen, carried).** Wave-20's trap: 4/5
    filed->squash ages of 9944-11674 s sit inside wave-7's FIX band (9518-12872 s) with zero
    own-row FIX markers (git30-wave20, 2026-12-14); FIX-band dated-line median 76 exceeds
    PASS-band 54 (git31, quoted in git33-wave30, 2026-12-14).

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6/C14); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Hold the zero-FIX delivery form: deliver exactly the allocated FILES set (for study rows: one file), with checks green before the READY — never a deferred-carrier round that changes files after the READY.** Deciding numbers: wave-33 4/4 rows one file, one commit, 0/4 FIX rounds evidenced, commit->LANDED bracket 126-142 s (n=4, 2026-12-14); zero-FIX refills 8/8, median 1437 s (git50-wave7b, 2026-12-14); against FIX-recovery median 10616.5 s filed->squash (n=4) / 13405 s (n=2) vs no-FIX 2579 s (n=2) / 1437 s (n=8) — a 4.1x-9.3x multiple; study-file cohorts observable outside-FILES 0/37 (2026-12-14). Falsifiable next wave: any direct-delivery study row lands after >=1 FIX with an outside-FILES ground. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **At the first FIX, classify the ground's location before touching content: if the flagged path is absent from `files_of(brief FILES)` (brief-parse / G1 ground), change delivery form that same round; if the fault is in the diff (conflict/stray file), repair same-form.** Deciding numbers: G1 = 19/43 = 44.2% of send-backs (git35, 2026-12-14); form changes PASS 7/7 vs identical-form repeats PASS 0/8 at median interval 1622 s (n=5, git47 carrier quoted 2026-12-14); same-form repeat legs r1->r2 median 1619 s + r2->r3 median 1208.5 s (n=4) with 0/5 landings (git33-wave30 Set D, 2026-12-14); outside-FILES band FIX->READY 548 s (n=6) vs main-conflict 1597.5 s (n=4) (git39 carrier, quoted 2026-12-14). Carried from git33-wave30 rule 1; wave-33 adds no contradiction. | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Stop-loss at the second identical ground: a repeated verbatim FIX makes form change mandatory — never spend a third same-form round; round counters key on ground identity, not round number.** Deciding numbers: 0/5 same-form redraws landed across r1-r3 while the form-change round landed 5/5 (git33-wave30 Set D, 2026-12-14); identical-form PASS 0/8 vs form-change PASS 7/7 (git47 carrier, 2026-12-14). Caps a missed round-1 diagnosis at one repeat (~1619 s median) instead of two (~2982.5 s). | 5 | 5 | 4 | 4 | 4 | 22 |
| 4 | **Refresh a READY when main moves on the same file instead of letting it age in queue (K05); print recovery as rounds + two legs (FIX->re-READY, re-READY->LANDED), never one merged total.** Deciding numbers: git5 READY2 stood 1508 s and cost +3400 s for the extra cycle (2026-12-12, quoted in git33-wave30, 2026-12-14); FIX->re-READY 911 s (n=4) vs FIX->LANDED 1603 s (n=4) (git47 carrier) — the seat and queue legs differ by ~2x, so a merged total misattributes both ways. Wave-33's per-row land instants stay NIC, so next wave types the path at the source. | 4 | 5 | 4 | 4 | 4 | 21 |
| 5 (REJECTED) | **Screen recovery by filed age, dated-line density or file count.** Deciding numbers against: 4/5 filed->squash ages 9944-11674 s sit inside wave-7's FIX band 9518-12872 s with zero own-row FIX markers (git30-wave20, 2026-12-14); FIX-band dated-line median 76 exceeds PASS-band 54 (git31, quoted in git33-wave30, 2026-12-14); landed file count is constant 1 in Set A 4/4 and batch 14/14 (2026-12-14). None separates a landing round from a redraw. | 1 | 2 | 5 | 5 | 1 | 14 |

Arithmetic (G,M,D,C,N; max 25): rule 1 = 5+5+5+4+5 = 24. Rule 2 = 5+5+5+4+4 = 23.
Rule 3 = 5+5+4+4+4 = 22. Rule 4 = 4+5+4+4+4 = 21. Rule 5 = 1+2+5+5+1 = 14.

**Winner: rule 1 — hold the zero-FIX delivery form.** It is the only rule that keeps the row out
of recovery before any time is spent: wave-33's 4/4 single-file, one-commit, 0-FIX-evidenced
batch at a 126-142 s land leg is the cheapest observed path per row, and every measured entry
into recovery costs a median 10616.5-13405 s filed->squash (row spans 9518-14938 s). Rule 2 caps the cost of a missed
delivery form at one classified round; rule 3 caps a missed classification at one repeat; rule 4
stops READY ageing from silently adding a round; rule 5 is rejected on the numbers above, in all
three variants.

### First executable step (this wake, no code change)

This row's one-line answer carries the DECIDED line for rule 1 (H05). Next wave's landing print
should record per row: allocated FILES set, landed file count, FIX rounds evidenced (or NIC),
commit->LANDED bracket — the four fields that make rule 1 falsifiable without a board export.

### Measurable check (falsifier for wave-34)

Rule 1 predicts: (a) direct-delivery study rows land with 0 FIX rounds evidenced and a
commit->LANDED bracket inside 120-145 s; (b) any FIX round's ground is classifiable in-clone as
in-diff or brief-parse from the carrier's own FIX quote; (c) no wave-34 study row's landed diff
names a path outside its brief's FILES. Falsifiers: a direct-delivery study row lands only after
a form change (rule 1's form claim fails); a wave-34 row draws >=2 FIX rounds with the identical
ground (rule 3's stop-loss was not applied); the commit->LANDED bracket for zero-FIX rows drifts
past 145 s (the cadence changed — re-measure, do not assume).

## Limits and unscanned scope

- **No board export in this clone.** Hub note streams and their event `at` are NIC
  (`burst/supervisor.py:102-106` drops note epochs, read 2026-12-14); the wave-33 rows' hub
  FIX/READY/LANDED instants are therefore NIC, and this study never converts the brief's land
  window into per-row instants. A hidden pre-commit FIX would pass through; the read is
  "0 FIX rounds evidenced", bounded by in-clone commits only.
- **The land window is a batch window, not per-row instants.** 19:45:45-52Z spans 7 s for 4
  rows (tier B); the commit->LANDED brackets are therefore order-agnostic ranges and the
  midpoint median (134 s) is derived (D), not measured.
- **Filed times are minute-prefix decodes (D, +/-60 s).** Row-id prefixes read 2026-12-14T19:06Z
  (three cycle436 rows) and 2026-12-14T18:21Z (git20's cycle432 row); seat legs and claim->land
  bands inherit that slop and are quoted as bands only.
- **Row branches are gone.** The four landed rows' branches are deleted after landing
  (`git for-each-ref` lists none of the four row ids, read 2026-12-14), so pre-commit history on
  those branches is unscanned; only the landed single commit per row id is visible.
- **Context sets are not pooled.** Sets B-E describe their own cohorts (n = 14/30, 8, 6, and the
  182-landing denominator); their medians bound, they do not estimate, wave-33. Small-n bands
  (wave-13 n=2) are points, never rates.
- **Landed-only conditioning.** Rows that drew a FIX and had not landed at the freeze contribute
  no path; the brief's 15 blocked rows on 14 seats are cited (never edited) and owned by
  git16's wave-33 study (2026-12-14).
- **Refill read is partial.** Only 2 of the 4 replacement rows are decodable in this clone (n=2
  of 4, D); the other two replacement row ids are NIC, so the 342-345 s refill band is a lower
  bound on cadence, not a rate.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill4 cycle440): wave-33 land window, probe mix, zero-open seats, scoped landed, proofs PASS | 2026-12-14 | data (0d) | Set A row set, land window, probe reads |
| S2 | `git log origin/main`: commit `4c225bfe` (git33, row `t_261214190653ed1e84`, 1 file, 236 lines) at 2026-12-14T19:43:30Z | 2026-12-14 | tool (0d) | Set A measured commit, diff shape |
| S3 | `git log origin/main`: commit `3877e404` (git15, `t_26121419064576373e`, 1 file, 203 lines) at 2026-12-14T19:43:33Z | 2026-12-14 | tool (0d) | Set A measured commit |
| S4 | `git log origin/main`: commit `50e1d8d4` (git16, `t_2612141906465fe7f1`, 1 file, 222 lines) at 2026-12-14T19:43:36Z | 2026-12-14 | tool (0d) | Set A measured commit |
| S5 | `git log origin/main`: commit `a7ef140e` (git20, `t_2612141821137a01ce`, 1 file, 198 lines) at 2026-12-14T19:43:39Z | 2026-12-14 | tool (0d) | Set A measured commit |
| S6 | `studies/git50-fix-to-landed-wave7b-1214.md` (2026-12-14): fill18 refills 0/8 FIX legs, median 1437 s; git39/git47 quoted medians | 2026-12-14 | tool (0d) | Set C context, FIX-leg bounds |
| S7 | `studies/git32-fix-landed-recovery-wave27-1214.md` (2026-12-14): cross-band FIX-recovery medians 10616.5 / 13405 s vs no-FIX 2579 s; FIX->LANDED 1603 s | 2026-12-14 | tool (0d) | Set D context, deciding ratios |
| S8 | `tests/test_git33_landed_after_fix_share_1214.py` (2026-12-14): 08:47Z batch 12/14 = 85.7% FIX-evidenced; extended n=30 per-marker medians | 2026-12-14 | tool (0d) | Set B context, counterfactual |
| S9 | `studies/git35-verify-fix-rate-1214.md` (2026-12-14): first-try 139/182 = 76.4%; G1 19/43 = 44.2%; proxy 24/1963 = 1.2%, 106/1998 = 5.3% | 2026-12-14 | tool (0d) | Set E denominators |
| S10 | `tests/test_git30_file_outside_fixes_wave_1214.py` (2026-12-14): outside-FILES observable 0/70 = 0%, 95% upper bound 4.3%; study cohorts 0/37 | 2026-12-14 | tool (0d) | Delivery-form contrast |
| S11 | `studies/git33-fix-landed-recovery-wave30-1214.md` (2026-12-14): prior wave cohort read; ground-location rule; K05 git5 +3400 s; 120-123 s bracket | 2026-12-14 | tool (0d) | Carried rules, carried bounds |
| S12 | `studies/git16-blocked-seat-recovery-wave33-1214.md` (2026-12-14): sibling blocked-seat read of the same cycle440 fill | 2026-12-14 | tool (0d) | Gap boundary, blocked cohort cited not repeated |
| S13 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`); `git for-each-ref` (landed row branches absent); `tools/study_freshness_check.py` (60d/2y thresholds) | 2026-12-09 to 2026-12-14 | tool/method | NIC boundary, branch deletion, freshness |

Dated tally: S1-S13 = 13 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n, stdlib
`datetime` interval arithmetic, ratios of stated medians (medians vs medians: 10616.5/2579 ≈ 4.1,
13405/2579 ≈ 5.2, 10616.5/1437 ≈ 7.4, 13405/1437 ≈ 9.3; span ratios 9518/142 ≈ 67 to 14938/126 ≈
119) — all recomputed where quoted, and none computed for a wave-33 leg beyond the bracket
midpoints marked (D).

## FILES

studies/git33-fix-landed-recovery-wave33-1214.md (new, this file only)

## CHECK

`test -f studies/git33-fix-landed-recovery-wave33-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-fix-landed-recovery-wave33-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git33-fix-landed-recovery-wave33-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file.

## CHECK output

- `test -f studies/git33-fix-landed-recovery-wave33-1214.md` -> OK (file present, exit 0).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git33-fix-landed-recovery-wave33-1214.md` -> **68** (exit 0, >= 5 required; 13 dated source rows in the Sources table plus dated stamps throughout).
- `python3 tools/study_freshness_check.py studies/git33-fix-landed-recovery-wave33-1214.md --today 2026-12-14` -> exit 0: `studies/git33-fix-landed-recovery-wave33-1214.md: dated=28 oldest=2026-12-09 reference=2026-12-14`, no STALE line (all dated sources within 60 days).
- `python3 -m pytest -q` -> **5727 passed, 4 skipped, 409 xfailed in 68.54s (0:01:08)**, exit 0 (full suite green; this row touches no code).
- `git status --porcelain` -> only this new study file after the pre-existing harness
  `opencode.json` edit is restored to HEAD (never staged, never committed).

Base HEAD at write time: `0c06987` (SL-GOAL study git16 blocked-seat-recovery-wave33
[fill4-cycle440], 2026-12-14). Branch: `burst/t_2612141951301b3abb`.

## READY line

READY burst/t_2612141951301b3abb — branch above; sha and CHECK output on the board note for this
row (t_2612141951301b3abb).