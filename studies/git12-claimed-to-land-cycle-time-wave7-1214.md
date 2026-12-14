# SL-GOAL study: git12 claimed-to-land cycle time wave7 - claim-to-LANDED latency on the wave-7 cohort (15 rows, 14 seats, one 47 s landing pass)

Slug: `git12-claimed-to-land-cycle-time-wave7-1214` · Seat: git12 · Row: `t_2612141213408b3191` · Cycle: fill23 cycle396 (allocation git12 claimed-to-land-cycle-time-wave7)

Study date: 2026-12-14.

FILES: studies/git12-claimed-to-land-cycle-time-wave7-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line)

- ASKS: the wave-7 cohort - the 15 rows whose git landings emptied 14 seats at 2026-12-14T12:01:09-43Z (git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50, incl. 8 fill18 rows, git50 `a05660b`) - asks: how long from claim to LANDED did those rows take, what is the distribution (not just a mean), and which filing cohort predicts the slow ones? Deliverable: one new file, this study; no code, no other study touched. This seat owns claimed->land cycle time; git8 owns double-landing rework, git15 seat-claim age, git17 verdict cluster timing, git2 refill latency, git26 READY->LAND speed, git30/git50 FIX legs, git21/git24 blocked-seat and HELP escape, git23/git49 verdict ordering, git41 seat pace, git42 refill-claim latency, git46 fix-to-landed paths - none duplicated here.
- BEST: reuse-after-audit. The predecessor for this exact facet is `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14, wave-6 cohort n=13): its tier discipline (filed=D decode, landed=M git committer, claim=NIC), its three-clock split (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14; `studies/filing-claim-latency-1210.md`, 2026-12-11), its censoring rules, and its note-lag anchor 115-226 s are reused unchanged. Gap owned here: none of those measures the wave-7 cohort, which is the first cohort that resolves in ONE 47 s pass instead of wave-6's three batches, and the first with a double landing inside the sweep (git6). Wave-6 is cited as the predecessor cohort, its numbers never re-pooled into wave-7 bands.
- DATA: measured 2026-12-14 in this checkout with stdlib only. Landing instants are git committer times `%cI` converted to UTC (tier M; committer offset -05:00, an unconverted reading is 5 h wrong, caught by the wave-6 study's two anchor rows). Filing instants are row-id decodes, first 12 digits YYMMDDHHMMSS UTC (tier D). Claim instants are not in this clone: hub claim timestamps are HTTP-only and `burst/supervisor.py:102-106` `notes_of` drops event `at`; so filed->commit is reported as the measurable upper bound on claim->landed and labelled as such. The hub LANDED-note window is relayed in this row's brief (tier B), quoted, never recomputed. Cohort reconstruction: all commits in the 2026-12-14T11:58:01Z-11:58:48Z window, seat-first per subject; commit-complete for that window (15 rows / 14 seats, git6 twice).
- PLAN: (1) list every commit in the 11:58Z window, verify the 15-row cohort against the brief's seat list and git50 sha; (2) decode filing stamps; (3) compute filed->commit per row and band it; (4) test predictors (filing batch vs land order vs seat) with the confounding check; (5) sensitivity to the note lag; (6) ranked recipe with deciding numbers; (7) limits; (8) checker runs the brief CHECK and the full suite before close.
- DONE-10/10: file exists; >=5 dated citations; results table with n + medians/rates and a per-row table; ranked recipe with a named winner and deciding numbers; limits/unscanned scope stated; `git status` shows only this file committed; full suite green before any claim.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; sibling 1214 studies record that path does not exist in this clone, so the house substitute is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

The wave-7 cohort emptied 14 seats at 2026-12-14T12:01:09Z-12:01:43Z: 15 rows landed by git commits inside one 47 s window (11:58:01Z `23bcb00` to 11:58:48Z `9634ba6`) - 8 fresh fill18-cycle394 rows filed at 11:34:28Z-11:34:49Z, 6 carried rows filed 08:24:01Z-09:23:33Z, and 1 row filed 10:22:28Z; git6 landed twice ( `9ce9007`, `02c982e` ). How long from claim to LANDED did those rows take - what is the distribution, not just a mean - and which claim-time field predicts the slow landings? From that: when should a leader call a wave-7 row slow (and risk re-routing it) instead of waiting for the landing pass that is coming?

Claim-to-LANDED must not be conflated with filed-to-LANDED, and neither with the sweep instant. A row filed on 08:24:01Z and landed at 11:58:33Z was not claimed 3.6 h in the queue - filed <= claimed <= landed, so filed->landed is an upper bound whose slack is the agent claim lag (bounded by one agent loop, NAP_S=60 s idle, up to a full row busy, `burst/supervisor.py` engine 12-10; the three-clock trap of `studies/filing-claim-latency-1210.md`, 2026-12-11, and `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14).

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log --all`):

- **Wave-7 instant (tier B, relayed):** this row's brief: 15 rows landed git at 2026-12-14T12:01:09-43Z, probe claimed35 todo3 blocked12, doubles git1,2,3,4,7,10,13,14,19,27,40, zero-open git8,12,15,16,17,20,21,23,24,26,30,41,42,46,50; blocked-12 (cite, do not edit) git1,2,10,13,14,16,19,21,24,27,42; scoped landed >=1715, 15 new since BASE 2026-12-14T11:52:33Z; proofs PASS sampled git50 `a05660b`. The relayed window trails the commits by 175-188 s at both ends, consistent with the 115-226 s commit->LANDED-note anchor below.
- **Wave-7 commit burst (tier M):** 15 commits, 2026-12-14T11:58:01Z-11:58:48Z, 47 s span, one landing per seat except git6 twice: `23bcb00` 11:58:01Z git9, `423cf9b` 11:58:04Z git41, `a05660b` 11:58:05Z git50, `f7e85c2` 11:58:15Z git5, `9ce9007` 11:58:17Z git6, `dbbd9a9` 11:58:27Z git2, `664e676` 11:58:29Z git15, `e223182` 11:58:31Z git30, `5b9d886` 11:58:33Z git17, `547a293` 11:58:35Z git26, `02c982e` 11:58:37Z git6, `4c23860` 11:58:39Z git21, `d5c86de` 11:58:42Z git23, `06362ae` 11:58:45Z git8, `9634ba6` 11:58:48Z git24. Every seat in the brief's list has exactly this one landing; git50's short sha matches the brief's sampled proof.
- **Filed (tier D):** row-id decode, first 12 digits YYMMDDHHMMSS UTC (`studies/git32-pulse-claim-lag-1214.md:29-34`, 2026-12-14, for the tier discipline). Filing stamps: 08:24:01Z (git17 `t_26121408240197b49c`), 08:43:38Z (git15 `t_2612140843380624d6`), 09:19:39Z (git6 `t_261214091939141a65`), 09:19:43Z (git8 `t_261214091943e44c84`), 09:23:33Z (git9 `t_26121409233367b5c8`), 09:23:33Z (git6 `t_261214092333d1b88a`), 10:22:28Z (git41 `t_2612141022289f38e1`), 11:34:28Z-11:34:49Z (the 8 fill18 cycle394 rows: git2 `t_261214113428799680`, git5 `t_2612141134295e4e91`, git21 `t_261214113431eb534f`, git23 `t_261214113434658719`, git24 `t_26121411343729bf0d`, git26 `t_26121411344015f7f8`, git30 `t_26121411344549c20c`, git50 `t_261214113449509e6b`).
- **Claimed (tier NIC):** hub claim timestamps are not in this clone (`burst/supervisor.py:102-106` drops event `at`); filed->commit is the measurable upper bound on claim->landed. For the 8 fresh rows the bound is tight (an idle seat claims within one loop of filing, so claim-to-landed <= 24.18 min and ~>= 23.3 - loop); for the 7 carried rows the bound is loose (a busy seat may claim long after filing), so their filed->commit overstates claim->landed.
- **LANDED note (tier B, anchor only):** commits 06:57:52Z/06:57:55Z vs LANDED notes 06:59:50Z-53Z give a 115-226 s commit->note lag (n=2 anchors, git8 `t_261214063757f83bb1` and git4 `t_2612140637431a8f4e`, `studies/git4-claim-to-landed-wave-1214.md:42-46`, 2026-12-14). Wave-7 note-anchored latencies are therefore commit + 115..226 s; brackets only, never points.

Cohorts and bands:

- **Wave-7 cohort (primary, n=15 rows, 14 seats):** commit-complete for the 11:58:01Z-11:58:48Z window; seat-first equals the full cohort because only git6 repeats (its second row `t_261214092333d1b88a` joins the same sweep). This matches the brief's 15-row/14-seat list exactly.
- **Filing-batch bands (the claim-time field):** 08:24Z (git17), 08:43Z (git15), 09:19Z (git6, git8), 09:23Z (git9, git6), 10:22Z (git41), 11:34Z (the 8 fill18 rows). The last batch is the pre-sweep refill: filed 11:34:28Z-11:34:49Z, 24 min before the sweep opens.
- **Fresh vs carried (definition):** fresh = filed in the pre-sweep refill batch (11:34Z, n=8); carried = everything filed earlier (n=7). Slow/carried is separated from fast/fresh by a 71.42 min empty interval in this cohort.
- **Land order (position inside the 47 s pass):** ranks 1-15 by commit instant; tested against filing order (Spearman rho, ties averaged) as the confounding check.

## Results

### Distribution (wave-7 cohort, n=15, filed->commit, upper bound on claim->landed)

| Measure | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Filed->commit (all) | 15 | 23.27 | 23.95 | 24.18 | 156.85 | 214.53 | 88.22 |
| Fresh (11:34Z batch) | 8 | 23.27 | 23.77 | 23.95 | 24.13 | 24.18 | 23.89 |
| Carried (filed 08:24-10:22Z) | 7 | 95.60 | 154.77 | 158.63 | 176.94 | 214.53 | 161.74 |

The cohort is bimodal, so the overall median (24.18) and mean (88.22) describe almost no actual row: 8 rows sit inside a 0.92 min band (55 s) and 7 rows span 95.60-214.53 min, with a 71.42 min empty interval (24.18-95.60 min, i.e. 1451-5736 s) between the modes. Note-anchored estimate (commit + 115..226 s): fresh 25.2-28.0 min, carried 97.5-218.3 min, overall median 26.1-28.0 min; the two modes stay 69.5 min apart at the worst anchor, so banding is insensitive to the note lag. The fresh band is the true in-seat cycle: claim follows filing within one loop, so claim-to-landed ~= 23-24 min of work; the carried band overstates claim-to-landed by the unknown claim lag.

### Per-row table (wave-7 cohort, n=15)

| # | Seat | Row id | Filed (D, UTC) | Landed commit (M, UTC) | Filed->commit (min) | Band | Filing batch |
|---:|---|---|---|---|---:|---|---|
| 1 | git9 | t_26121409233367b5c8 | 09:23:33 | 11:58:01 | 154.47 | carried | 09:23Z |
| 2 | git41 | t_2612141022289f38e1 | 10:22:28 | 11:58:04 | 95.60 | carried | 10:22Z |
| 3 | git50 | t_261214113449509e6b | 11:34:49 | 11:58:05 | 23.27 | fresh | 11:34Z |
| 4 | git5 | t_2612141134295e4e91 | 11:34:29 | 11:58:15 | 23.77 | fresh | 11:34Z |
| 5 | git6 | t_261214091939141a65 | 09:19:39 | 11:58:17 | 158.63 | carried | 09:19Z |
| 6 | git2 | t_261214113428799680 | 11:34:28 | 11:58:27 | 23.98 | fresh | 11:34Z |
| 7 | git15 | t_2612140843380624d6 | 08:43:38 | 11:58:29 | 194.85 | carried | 08:43Z |
| 8 | git30 | t_26121411344549c20c | 11:34:45 | 11:58:31 | 23.77 | fresh | 11:34Z |
| 9 | git17 | t_26121408240197b49c | 08:24:01 | 11:58:33 | 214.53 | carried | 08:24Z |
| 10 | git26 | t_26121411344015f7f8 | 11:34:40 | 11:58:35 | 23.92 | fresh | 11:34Z |
| 11 | git6 | t_261214092333d1b88a | 09:23:33 | 11:58:37 | 155.07 | carried | 09:23Z |
| 12 | git21 | t_261214113431eb534f | 11:34:31 | 11:58:39 | 24.13 | fresh | 11:34Z |
| 13 | git23 | t_261214113434658719 | 11:34:34 | 11:58:42 | 24.13 | fresh | 11:34Z |
| 14 | git8 | t_261214091943e44c84 | 09:19:43 | 11:58:45 | 159.03 | carried | 09:19Z |
| 15 | git24 | t_26121411343729bf0d | 11:34:37 | 11:58:48 | 24.18 | fresh | 11:34Z |

git6 is the only repeat seat: its two rows were filed 234 s apart (09:19:39Z / 09:23:33Z) and landed 20 s apart (11:58:17Z / 11:58:37Z), i.e. the seat released both carried rows inside the same 47 s pass (double-landing recovery discipline is git8's facet, `studies/git1-double-landing-wave3-rework-1214.md`, 2026-12-14; cited, not duplicated).

### Pass shape (tier M)

| Measure | Value (UTC, 2026-12-14) |
|---|---|
| First / last commit | 11:58:01Z / 11:58:48Z |
| Span (n=15 commits) | 47 s |
| Gaps (s, ordered) | 3, 1, 10, 2, 10, 2, 2, 2, 2, 2, 2, 3, 3, 3 |
| Median / max gap | 2 s / 10 s |
| Hub LANDED window (tier B, relayed) | 12:01:09Z-12:01:43Z (175-188 s after the first/last commit) |

The wave-7 cohort resolves in ONE pass: 15 commits inside 47 s, median gap 2 s. Wave-6 by contrast landed in three batches (6/4/3) over 29 m 46 s with 13.4 and 14.2 min empty gaps between them (`studies/git5-claimed-to-land-cycle-time-wave6-1214.md`, 2026-12-14), and the next sweep opened 14.4 min later (wave-8 commits 12:13:12Z-12:13:38Z; `studies/git18-seat-claim-age-distribution-wave8-1214.md`, 2026-12-14). The sweep, not the individual row, is the release unit.

### Predictors (wave-7 cohort; fresh vs carried separated by the 24.18-95.60 min empty interval)

| Predictor band | n | Filed->commit median (min) | Range (min) | Carried (slow) |
|---|---:|---:|---|---:|
| Filing batch 11:34Z (fill18 rows) | 8 | 23.95 | 23.27-24.18 | 0/8 |
| Filing batch 10:22Z (git41) | 1 | 95.60 | 95.60 | 1/1 |
| Filing batch 09:23Z (git9, git6) | 2 | 154.77 | 154.47-155.07 | 2/2 |
| Filing batch 09:19Z (git6, git8) | 2 | 158.83 | 158.63-159.03 | 2/2 |
| Filing batch 08:43Z (git15) | 1 | 194.85 | 194.85 | 1/1 |
| Filing batch 08:24Z (git17) | 1 | 214.53 | 214.53 | 1/1 |
| Land position (rank of 15 in the 47 s pass) | 15 | - | - | rho=+0.101 vs filing order |
| Seat identity | git6 only repeat | - | - | no band explained by seat alone |

Filing batch separates this cohort exactly (0/8 vs 7/7 at a 71.42 min empty interval) and is fixed at filing, so it is knowable before the pass. Land position is not a predictor: the tabular Spearman rho between filing order and landing order is +0.101 (n=15, ties averaged) - git17, the oldest row, landed 9th of 15 and git24, the youngest, landed 15th; the pass order carries no claim information. Within-band spreads are 0.92 min (fresh) and at most 0.60 min (09:23Z / 09:19Z carried pairs), so the bands are tight and the empty interval is a property of the cohort, not a banding artifact.

### Confounding check and predecessor cohorts (tier M/B, dated, never pooled)

| Cohort (dated) | n | Pass shape | Fresh leg | Carried leg | Empty interval |
|---|---:|---|---|---|---|
| Wave-6, 2026-12-14 (git5 study, `t_2612141134295e4e91`) | 13 | 3 batches, 29 m 46 s | 20.93-25.2 (5 rows) | 111.0-169.07 (8 rows) | 25.2-111.0 min |
| **Wave-7, 2026-12-14 (this study)** | **15** | **1 pass, 47 s** | **23.27-24.18 (8 rows)** | **95.60-214.53 (7 rows)** | **24.18-95.60 min** |
| Wave-8, 2026-12-14 (git18 study, `t_261214122044c4784a`) | 8 | 1 pass, 26 s | 20.57-42.30 (3 rows) | 125.97-200.37 (5 rows) | 42.30-125.97 min |

Across three cohorts on 2026-12-14 the law is identical: resolution age is set by the filing cohort and release by the sweep (`studies/git18-seat-claim-age-distribution-wave8-1214.md`, 2026-12-14). Wave-7 is the tightest measurement of it: the fresh band is 0.92 min wide (n=8). The same 11:58Z sweep was read independently by git18 as 13 commits / 12 seats with fresh 23.27-24.18 (8 rows) and carried floored at 154.47: git18's filter used study commits only, so this brief's two SL-PLAN round-51 rows (git9 `t_26121409233367b5c8`, git6 `t_261214092333d1b88a`) and git41's 10:22Z filing sit outside its carried floor; counted commit-complete for the window, the carried band is 7 rows from 95.60 min. Its cadence numbers (44.9 min wave-6->wave-7 gap, 14.4 min wave-7->wave-8) are reused as tier B context.

## Findings

F1. **A claimed wave's claim-to-LANDED is bimodal, and the sweep is one short pass.** 15 rows landed inside 47 s (median gap 2 s) with the overall median at 24.18 min and mean at 88.22 min: the mean describes no row. Usable numbers are the band medians 23.95 min (fresh, n=8) and 158.63 min (carried, n=7).

F2. **Filing batch predicts the claim-to-LANDED lag exactly in this cohort.** All 8 rows filed in the pre-sweep refill batch (11:34:28Z-11:34:49Z) are fresh at 23.27-24.18 min; all 7 rows filed 08:24:01Z-10:22:28Z are carried at 95.60-214.53 min; the empty interval is 71.42 min (24.18-95.60). git17's 214.53 min (filed 08:24:01Z) is the cohort maximum.

F3. **Land order inside the pass carries no claim information.** Spearman rho of filing order vs landing order is +0.101 (n=15): the oldest row landed 9th, the newest 15th, git6's two rows landed 20 s apart with 2.4 min different ages. Commit order cannot be read as claim order or READY order.

F4. **Claim instant is NIC; filed->landed is an upper bound whose tightness depends on the band.** For fresh rows the bound is tight (idle seat claims within one loop, so claim->landed ~= 23-24 min); for carried rows it is loose (a busy seat may claim long after its 08:24Z-10:22Z filing). The banding and the recipe hold under the bound because the 71.42 min empty interval dwarfs the claim-lag slack; only the carried band's point values are upper bounds.

F5. **Wave-7 is the first single-pass cohort, and the sweep cadence is the queue's clock.** Wave-6 resolved in 3 batches over 29 m 46 s; wave-7 and wave-8 each resolved in one pass (47 s and 26 s). Two fill18 rows that missed this sweep (git1 filed 11:34:26Z and git29 filed 11:34:44Z, one sweep later at 38.90-38.95 min; `studies/git18-seat-claim-age-distribution-wave8-1214.md`, 2026-12-14) landed 14.4 min later than the identical-filing fresh rows - a missed sweep costs ~14.4 min, it is not stalled work.

F6. **The cohort's own fill is 53.3% fill18-cycle394.** 8 of 15 rows are fill18 rows (the entire fresh band); the other 7 are carried from fills cycle380 (git17), cycle382 (git15), cycle385 (git6, git8), cycle392 (git41, fill4) and the cycle383 SL-PLAN round-51 rows (git9, git6).

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge claim-to-LANDED by the filing cohort at the sweep, never by the sweep clock: rows filed inside the pre-sweep refill batch are fresh (expect 23-24 min; measured 23.27-24.18, spread 0.92 min, n=8) and rows filed earlier are carried (95.60-214.53 min, n=7). Action: at sweep close, re-route or CHECK only rows still open whose filing batch was fresh (>30 min past sweep close, past the note-anchored fresh max of 28.0 min); for carried rows wait through the observed maximum of 214.53 min from filing. Never re-route inside the 24.18-95.60 min empty interval.** | Exact separation 0/8 vs 7/7; empty interval 71.42 min (1451-5736 s); fresh spread 0.92 min (55 s); carried max 214.53 min (git17, filed 08:24:01Z); next sweep only 14.4 min away (wave-8 commits 12:13:12Z). |
| 2 | **Treat the sweep as the release unit and count sweeps, not minutes: a fresh row that misses one sweep lands ~14.4 min later, not stalled; two sweeps missed is the first staleness signal.** | git1 (filed 11:34:26Z) and git29 (filed 11:34:44Z) resolved at 38.90-38.95 min, one sweep after wave-7's 23.27-24.18 min fresh rows (`studies/git18-...wave8-1214.md`, 2026-12-14); sweep cadence 14.4 and 44.9 min the same hour. |
| 3 | **Keep per-row claim and LANDED-note clocks in the hub export so the next wave study joins claim->LANDED directly instead of bounding it by filing.** (Debt: `notes_of` drops event `at`, `burst/supervisor.py:102-106`; no first-claim reducer - `studies/git4-claim-to-landed-wave-1214.md:185`, `studies/git13-claim-latency-scoreband-1214.md:38,86`, 2026-12-14.) | This study's claim->landed is an upper bound (filed->commit 23.27-214.53 min); direct clocks would remove the claim-lag slack (bounded by one agent loop for fresh rows, unbounded in-clone for carried) and the 1.9-3.8 min note lag. |
| 4 (REJECTED) | **Predict slow from the land pass itself (order or position inside the 47 s pass).** | Spearman rho filing order vs land order = +0.101 (n=15); the oldest row landed 9th and the newest 15th. The pass is a release, so pass position cannot trigger a re-route 2-3 h before it happens. |
| 5 (REJECTED) | **Predict slow from seat identity.** | Only git6 is a repeat seat and its two rows land 20 s apart with ages 154.47/155.07 min - seat identity adds nothing beyond filing batch. Seat score is unmeasurable in-clone (same debt as `studies/git4-claim-to-landed-wave-1214.md:169-173`, 2026-12-14). |

Winner: rule 1. It is the only predictor that separates this cohort exactly (0/8 vs 7/7 over a 71.42 min empty interval), it needs no hub data beyond the filing stamp already encoded in the row id, and its action set (wait carried rows through 214.53 min from filing; CHECK fresh rows past 30 min after sweep close) is checkable at the next sweep, 14.4 min later. Rule 2 is sequenced under it as the sweep-counting companion. Rules 4-5 are rejected on this cohort's own numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next sweep, every row filed inside that sweep's pre-pass refill batch lands within 28.0 min of filing, every carried row lands inside 214.53 min of its own filing, and no re-route issued inside the 24.18-95.60 min-style empty interval fires for a row that then lands in the same or the next sweep.

## Limits / unscanned scope (stated honestly)

- Claim instants are NIC in this clone; filed->commit is an upper bound on claim->commit, and its tightness differs by band (tight for the 8 fresh rows, loose for the 7 carried rows whose seats may have been busy). Bands and the recipe are unaffected; carried point values are upper bounds.
- Landing times are git commits, not LANDED notes. The 115-226 s commit->note lag is anchored on n=2 rows outside this cohort (git8/git4, 2026-12-14T06:57:52Z/06:57:55Z commits vs 06:59:50Z-53Z notes); per-row note lags inside wave-7 are unscanned, so note-anchored values are brackets.
- The hub LANDED window 2026-12-14T12:01:09-43Z is relayed in the brief (tier B) and quoted; per-row flip instants are unscanned. The brief's probe snapshot (claimed35, todo3, blocked12) is tier B; this study recomputes no hub state.
- The cohort is reconstructed from git: commit-complete for the 11:58:01Z-11:58:48Z window, verified seat-by-seat against the brief's list. A row claimed in the wave that never landed by 2026-12-14T12:06:00Z would be invisible; non-git seats and later re-claims per seat are unscanned. The blocked-12 HELP rows (git1,2,10,13,14,16,19,21,24,27,42) are cited as boundary only and never edited; git2, git21 and git24 appear in the cohort as landed study rows while their blocked originals stand cited, not recounted.
- Single wave, single date (2026-12-14). Band edges (24.18 / 95.60 min), the 71.42 min empty interval and the 214.53 min carried max are this cohort's observation; the filing-cohort rule must be re-read per sweep, never carried as constant.
- Sibling overlap, bounded: git5 owns cycle time wave-6, git18 seat-claim age wave-8, git2 refill latency, git26 READY->LAND speed, git30/git50 FIX legs, git23/git49 verdict timing, git28 squash share, git21/git24 blocked-seat and HELP escape, git29 seat pace, git1/git8 double-landing - cited here, not duplicated; their numbers supersede the tier-B parts when they land.
- This fill's own rows (fill23 cycle396, filed 2026-12-14T12:13:4xZ, this study among them) land in later sweeps and are not part of the wave-7 cohort.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612141213408b3191` (wave-7: 15 rows landed git 2026-12-14T12:01:09-43Z; seats git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50; probe claimed35/todo3/blocked12; blocked-12; scoped landed >=1715 since 11:52:33Z BASE; proofs PASS sampled git50 `a05660b`) | 2026-12-14 | B | Cohort seats, hub window, probe, proof sample |
| S2 | `git log --all` committer times (`%cI` -> UTC) and subjects in this checkout; 15 wave-7 commits 11:58:01Z-11:58:48Z (`23bcb00` ... `9634ba6`) | 2026-12-14 | M | Land instants, pass shape, Spearman input, recomputed this run |
| S3 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) for the 15 wave-7 row ids | 2026-12-14 | D | Filing bands, filed->commit upper bounds |
| S4 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (this repo), row `t_2612141134295e4e91` | 2026-12-14 | M | Wave-6 predecessor cohort (n=13, 3 batches), tier discipline, note-lag anchor 115-226 s |
| S5 | `studies/git4-claim-to-landed-wave-1214.md` (this repo), row `t_2612140703374fdb50` | 2026-12-14 | M/B | Three-clock trap, commit->note anchors git8/git4, `:25-28`, `:42-46` |
| S6 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` (this repo), row `t_261214122044c4784a` | 2026-12-14 | M/B | Independent same-sweep reading (n=13), cadence 44.9/14.4 min, wave-8 bands, git1/git29 one-sweep-late |
| S7 | `studies/git32-pulse-claim-lag-1214.md` (this repo), row `t_2612140235159d8121` | 2026-12-14 | method | Tier-D row-id decode method, `:29-34` |
| S8 | `studies/filing-claim-latency-1210.md` (this repo) | 2026-12-11 | method | Three-clock split and censoring discipline (33 d, within 60 d) |
| S9 | `burst/supervisor.py` `notes_of` `:102-106` and claim loop NAP_S=60 (this repo), engine 12-10 | 2026-12-10 | code | Claim instants NIC, upper-bound slack |
| S10 | `studies/git1-double-landing-wave3-rework-1214.md` (this repo) | 2026-12-14 | method | git6 double-landing discipline (cited, git8 owns wave-7 rework) |

Dated tally: S1-S10 = 10 dated sources, 2026-12-10 to 2026-12-14, all inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git12-claimed-to-land-cycle-time-wave7-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-claimed-to-land-cycle-time-wave7-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git12-claimed-to-land-cycle-time-wave7-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git12-claimed-to-land-cycle-time-wave7-1214.md (new, this file only)