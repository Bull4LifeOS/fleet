# SL-GOAL study: git11 claimed-to-land cycle time wave27 - eight rows, zero fast: the first one-band pass, a 359.50-minute record, and the claim clock that now blocks every threshold

Slug: `git11-claimed-to-land-cycle-time-wave27-1214` · Seat: git11 · Row: t_261214182111dd07d4 (SL-GOAL fill8 cycle432) · Wave-27 cohort: rows t_2612141214002419f6, t_2612141213522ba007, t_2612141540377b13bb, t_2612141422306a73d6, t_261214131120813b49, t_26121413403841392c, t_261214144037d55930, t_26121416354964cd14

Study date: 2026-12-14.

FILES: studies/git11-claimed-to-land-cycle-time-wave27-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering, for the wave-27 cohort the brief records as emptied when 8 rows landed git at 2026-12-14T18:16:10-31Z (git11,20,24,26,32,43,46,49; proofs PASS): what did those eight rows' claim-to-LANDED cycle actually measure, what does a pass whose every row outruns every carried re-route constant do to the two-band recipe the prior six waves carried, and which rule sizes a wave row's cycle when the claim clock is still not in clone. Deliverable is one new file `studies/git11-claimed-to-land-cycle-time-wave27-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time per wave: wave-8, the wave-12 absence, wave-16 (landed inside this very batch) and now wave-27; git37 (wave-11) and git39 (wave-15) landed post-probe and are cited, not pooled.
- BEST: reuse-after-audit. The three-clock split and the -05:00 committer trap are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (2026-12-14); the per-pass zone cut and "never carry a cut" by `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:154-160` (2026-12-14) and this seat's `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:135,145` (2026-12-14); the 170-min floor and 60-min cut by `studies/git5-claimed-to-land-cycle-time-wave6-1214.md:40,127` (2026-12-14); the filing-cohort rejection by `studies/git12-claimed-to-land-cycle-time-wave7-1214.md:131,147` (2026-12-14); the claim-instant NIC debt and the notes_of drop by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14) verified in-clone this run; the zone-width refutation and the "first zero-open constant 256 min, a number this row recommends not storing" by this seat's `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:247-248,332-336` (2026-12-14). Gap owned here: none of them measures a pass with an empty fast band - wave-16 still had 3 fast rows - and none tests the recipe when the zone it reads its cut from does not exist.
- DATA: measured 2026-12-14 in this checkout. Landed times are the git committer times of the 8 landing merges (`ef1298b3`, `39d72505`, `b751c51a`, `425f6209`, `981e4d90`, `2b3f437d`, `97e30670`, `e572c233`) converted to UTC (tier C; `%cI` shows 13:13:21-05:00, so the unconverted reading is 5 h wrong); filed times are row-id decodes of the 8 cohort ids, first 12 digits as YYMMDDHHMMSS UTC (tier D); the hub landing window 2026-12-14T18:16:10-31Z and the probe counts (claimed7 / todo40 / blocked13, doubles, zero-open, scoped landed >=1786, 8 new since 18:11:38Z) are the brief's own (tier B), quoted never re-derived. Claim instants are NIC in this clone: `burst/supervisor.py:102-106` `notes_of` keeps `by` and `note` and drops event `at` (verified this run at lines 102-106); the board is read only over the supervisor's HTTP API (`burst/supervisor.py:80-94`), so there is no local export to join.
- PLAN: (1) reconstruct the wave-27 pass from UTC-normalized `git log --all` and match it to the brief's 8 emptied seats and hub window; (2) decode the 8 filing stamps and compute board ages; (3) re-key the six published cohorts (waves 6,7,8,9,16,25) row-for-row and pool n=57, verifying each published summary to <=0.01 min; (4) run the carried-constant test (60 / 75 / 170 / 201) and the record-max test against the cohort; (5) test the two-band and zone-cut recipe against a pass with no fast row; (6) derive the ranked recipe with deciding numbers; (7) limits stated; (8) checker runs the brief CHECK, the freshness check and the full suite.
- DONE-10/10: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >=5 dated citations; `git status --porcelain` shows only this file (the pre-existing harness `opencode.json` edit is restored and never committed); brief CHECK, freshness check and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`), so the house substitute is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

The wave-27 pass emptied eight seats at once - git11,20,24,26,32,43,46,49, all landing within 13 s of each other (18:13:21-34Z) with the hub window 18:16:10-31Z and proofs PASS - the widest single-pass cohort this facet has measured since wave-8, and the only one where **not one row sits in the fast band**. **What did those eight rows' claim-to-LANDED cycle actually measure - 97.75 to 359.50 min from filing to commit, every one of them above every re-route number the prior six waves left behind - and which rule still sizes a wave row's cycle when the pass has one band, the zone the cut is read from does not exist, and the claim clock is still not in clone?**

Claim-to-LANDED is not conflatable with filed-to-LANDED. Claim instants are NIC in this clone (`burst/supervisor.py:102-106`, verified this run), and filed <= claimed <= landed, so filed->commit is reported as the measured upper bound on claim->landed and labelled as such; the filing-to-claim lag is bounded by one agent loop (`NAP_S = 60` s idle, up to one full row busy, `burst/supervisor.py:33`) and is small next to a 359.50-min cycle only if the claim was prompt - which is exactly what no in-clone clock can show.

## Method

Row sets (all times UTC, recomputed this run from `TZ=UTC git log --all --date=format-local`):

- **Wave-27 cohort (primary, n=8):** the 8 study landing merges in 2026-12-14T18:13:21Z-18:13:34Z, one per seat, one study file per commit - `ef1298b3` (git46, row t_2612141214002419f6), `39d72505` (git24, t_2612141213522ba007), `b751c51a` (git26, t_2612141540377b13bb), `425f6209` (git11, t_2612141422306a73d6), `981e4d90` (git49, t_261214131120813b49), `2b3f437d` (git32, t_26121413403841392c), `97e30670` (git43, t_261214144037d55930), `e572c233` (git20, t_26121416354964cd14). Exactly the 8 seats the brief records as emptied, exactly the "8 new since 18:11:38Z" its probe counts (window-bounded `git log` returns these 8 and no other study merge before 18:16:10Z), and exactly the +10 the scoped-landed move needs (>=1776 at the wave-25 probe 17:06:08Z, +2 inter-probe merges at 17:58:21/23Z, +8 = >=1786, the brief's own floor). The cohort is a reconstruction from git plus the brief's hub window, not a hub join.
- **Comparison cohorts:** their published per-row board ages are re-keyed here row-for-row from `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (n=13, 2026-12-14), `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (n=15, 2026-12-14), `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (n=8, 2026-12-14), `studies/git22-claimed-to-land-cycle-time-wave9-1214.md` (n=6, 2026-12-14), this seat's `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (n=6, 2026-12-14 - it landed as `425f6209` inside this very batch) and `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (n=1, 2026-12-14); every summary statistic below is recomputed from those per-row values, so the pool is verified, not relayed. The rekey reproduces each published summary to <=0.01 min (wave-16's p75 recomputes 247.84 vs published 247.85 - exclusive-quantile rounding).
- **Excluded:** the post-probe second wave (18 merges at 18:28:41-18:29:30Z, dated below), the blocked-13 rows (git1,2,9,10,13,14,16,19,21,24,27,40,42 as quoted by the brief - cited, never edited), and this row itself (t_261214182111dd07d4, filed 18:21:11Z, unlanded at writing; its cycle belongs to a future wave).

Time fields and their tiers (git4's mapping, kept):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time converted to UTC. The 8 merges' committer offset is -05:00, so an unconverted reading (13:13:21-34) is 5 h wrong; converted they are 18:13:21-34Z.
- **Hub landing window (tier B):** the brief's 2026-12-14T18:16:10-31Z, 21 s wide, quoted as such.
- **Claim instant:** NIC in this clone (`burst/supervisor.py:102-106` drops event `at`, verified this run; no first-claim reducer exists, the debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95`, 2026-12-14).
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4)` (exclusive method) on the per-row values published in this file, so every p25/p75 is reproducible.

Bands:

- **Board age** = landed commit - filed stamp, in minutes; the measured upper bound on claim-to-landed, and the same quantity a leader reads live as `now - filed`.
- **Fast/slow bands:** fast = board age <= 60 min (git5's cut, re-used as the separator by waves 8/9/16/25), slow = > 60 min, pooled over all seven cohorts.
- **Zone:** the empty interval between a pass's fast max and its slow min - the cut wave-9's rule 1 reads the slow edge from. Wave-27 has no fast row, so the zone has no fast edge; its widest interior gap and a naive min->second reading are both reported.
- **Carried constants:** every re-route number a prior wave published - git5's 170-min floor (2026-12-14), wave-8's 201-min threshold (2026-12-14), the pooled 75-min mid-zone and the 60-min cut - tested against the cohort's own ages, with the early-fire window each would have opened.
- **Pass shape:** commit count, commit window, inter-commit gaps, and the commit order vs board-age order (the age-blind test wave-16 ran), read off the same UTC log.

## Results

### Per-row table (wave-27 cohort, n=8, board age = commit - filed, tiers D/C)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | Band | Work snapshot -> merge |
|---|---|---|---|---:|---|---:|
| git24 | t_2612141213522ba007 | 12:13:52 | 18:13:22 (39d72505) | 359.50 | slow | 108.78 min (16:24:35Z) |
| git46 | t_2612141214002419f6 | 12:14:00 | 18:13:21 (ef1298b3) | 359.35 | slow | not in clone |
| git49 | t_261214131120813b49 | 13:11:20 | 18:13:29 (981e4d90) | 302.15 | slow | not in clone |
| git32 | t_26121413403841392c | 13:40:38 | 18:13:30 (2b3f437d) | 272.87 | slow | not in clone |
| git11 | t_2612141422306a73d6 | 14:22:30 | 18:13:26 (425f6209) | 230.93 | slow | 639 s (18:02:47Z) |
| git43 | t_261214144037d55930 | 14:40:37 | 18:13:32 (97e30670) | 212.92 | slow | not in clone |
| git26 | t_2612141540377b13bb | 15:40:37 | 18:13:24 (b751c51a) | 152.78 | slow | not in clone |
| git20 | t_26121416354964cd14 | 16:35:49 | 18:13:34 (e572c233) | 97.75 | slow | 517 s (18:04:57Z) |

(Table sorted by board age; commit order is git46, git24, git26, git11, git49, git32, git43, git20.) Every filed stamp was re-derived from its row id in this run; every landing time is the merge commit's committer time in UTC.

### Distribution: wave-27 against every prior cohort (all recomputed from the cited per-row values)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wave-6 (`git5`, 2026-12-14) | 13 | 20.90 | 24.90 | 111.10 | 130.30 | 169.10 | 89.50 |
| Wave-7 (`git12`, 2026-12-14) | 15 | 23.27 | 23.92 | 24.18 | 158.63 | 214.53 | 88.22 |
| Wave-8 (`git11`, 2026-12-14) | 8 | 20.60 | 38.92 | 126.00 | 170.05 | 200.40 | 111.36 |
| Wave-9 (`git22`, 2026-12-14) | 6 | 20.50 | 45.25 | 53.65 | 152.62 | 188.70 | 85.10 |
| Wave-16 (`git11`, 2026-12-14) | 6 | 22.68 | 44.92 | 148.85 | 247.84 | 255.03 | 145.53 |
| Wave-25 (`git6`, 2026-12-14) | 1 | 275.68 | 275.68 | 275.68 | 275.68 | 275.68 | 275.68 |
| **Wave-27 (this study)** | **8** | **97.75** | **167.82** | **251.90** | **345.05** | **359.50** | **248.53** |
| Pooled (waves 6+7+8+9+16+25+27) | 57 | 20.50 | 24.90 | 111.20 | 179.40 | 359.50 | 123.25 |
| Prior pool (waves 6-25, n=49) | 49 | 20.50 | 24.90 | 111.00 | 179.40 | 275.68 | 102.80 |

Wave-27's median (251.90 min) is 2.27x the prior pool median (111.00, n=49) and second only to wave-25's single-row 275.68; its minimum (97.75) is the highest minimum of any multi-row cohort (+74.48 over wave-7's 23.27, +77.25 over the pool minimum 20.50), and its maximum (359.50) breaks wave-25's record by +83.82 min - the largest record step on record (the sequence of cohort maxima 169.10 / 214.53 / 200.40 / 188.70 / 255.03 / 275.68 / 359.50 has steps +45.43 / -14.13 / -11.70 / +66.33 / +20.65 / +83.82). Three of the eight rows (git24, git46, git49) exceed the prior record outright, and four exceed wave-16's 255.03. The pool moves only at the top: adding 8 slow rows leaves the fast band untouched (n=23), moves the pooled median +0.20 min, the mean +20.45 min (+19.9%) and the max +83.82 min.

### Bands: pooled n=57 (fast <= 60 min, slow > 60 min)

| Band | n | Range (min) | Median (min) | Members |
|---|---:|---|---:|---|
| Fast (<= 60) | 23 | 20.50-53.70 | 24.18 | waves 6/7/8/9/16 only; wave-25 and wave-27 contribute none |
| Slow (> 60) | 34 | 95.60-359.50 | 169.00 | all seven waves; all 8 wave-27 rows |
| Empty in between | - | 53.70-95.60 | - | 41.90 min, unchanged from the prior pool - wave-27 moved no band edge |

Rates: the wave-27 cohort landed 8 of 8 rows (100%) with proofs PASS (tier B, the brief's own); the re-route rate is 0 by construction because no re-route rule was applied, and 6 of 8 would have been re-routed by the carried 170/201 constants (below). Six of the eight rows sit above the slow band's own pooled median (169.00 min), so wave-27 is not a slow tail on a fast pass - it is a wholly slow pass.

### The carried-constant test: four numbers, and the early-fire window each would have opened

| Carried constant | Source (dated) | Constant (min) | Rows it fires on | Fired this early before landing | Those rows' fate |
|---|---|---:|---:|---|---|
| 60-min slow cut | `git5` wave-6, 2026-12-14 | 60 | 8/8 | +37.75 .. +299.50 min | all landed, proof PASS |
| 75-min pooled mid-zone | `git11` wave-8, 2026-12-14 | 75 | 8/8 | +22.75 .. +284.50 min | all landed, proof PASS |
| 170-min re-route floor | `git5` wave-6 rule 1, 2026-12-14 | 170 | 6/8 | +42.92 .. +189.50 min | all landed, proof PASS |
| 201-min re-route threshold | `git11` wave-8 F5, 2026-12-14 | 201 | 6/8 | +11.92 .. +158.50 min | all landed, proof PASS |

The earliest any constant fires is +11.92 min (the 201-min threshold on git43, whose row landed at 18:13:32Z, 2.6 min before the hub window even opened). This is the sixth independent falsification of a carried constant by this facet's cohorts (wave-8 falsified 170; wave-9 falsified 126 and 60; wave-12's absence blocked its test; wave-25 falsified 170/201/75/60 at n=1; wave-16 falsified 170 and 201 on 3 of 6 rows; wave-27 falsifies 170/201 on 6 of 8 and 75/60 on 8 of 8). The bound caveat cuts the same way, not against: with claim stamps NIC, a rule that fires on an unverifiable upper bound cannot even claim it fired on the true cycle.

### The recipe's own structure fails: no fast row, so no zone to cut

| Quantity | Wave-6 | Wave-8 | Wave-9 | Wave-16 | Wave-27 |
|---|---:|---:|---:|---:|---:|
| Fast rows (n) | 5 | 3 | 1 | 3 | **0** |
| Zone width (slow floor - fast max, min) | 85.8 | 87.0 | 86.9 | 192.97 | **none** |
| Widest interior gap (min) | 85.8 | 87.0 | 86.9 | 192.96 | **60.13** (152.78->212.92) |
| Naive min->second reading (min) | 3.7 | 18.3 | 33.0 | 29.65 | 55.03 |

(Gaps and min->second readings for waves 6/8/9/16 are computed from those studies' published per-row ages, so they inherit published rounding; wave-27's are stamp-exact. For waves 6/8/9/16 the widest interior gap equals the zone, because each had one interior gap larger than the rest.)

Wave-16 already refuted the stable zone width (85.8 / 87.0 / 86.9 -> 192.97). Wave-27 removes the quantity itself: with zero fast rows there is no fast max to subtract, the zone-cut recipe has nothing to read a cut from, and its forced reading (min->second value, 55.03 min) is the narrowest number the recipe has ever produced - a spurious precision from a one-band pass. The two-band shape that waves 6-16 all showed is absent for the first time in a multi-row cohort (wave-25, n=1, was the first cohort of any size without a fast row).

### Pass shape and probe regime (tier B probe, quoted; arithmetic labelled derived)

| Quantity | Wave-16 probe (14:15Z, 2026-12-14) | Wave-25 probe (17:06Z, 2026-12-14) | Wave-27 probe (18:16Z, 2026-12-14) |
|---|---|---|---|
| claimed / todo | 16 / 31 | 3 / 47 | 7 / 40 |
| blocked | 13 | 13 | 13 (git1,2,9,10,13,14,16,19,21,24,27,40,42) |
| zero-open seats | 6 | 1 (git6) | 8 (the cohort seats) |
| scoped landed | in-flight | >= 1776 | >= 1786 (8 new since 18:11:38Z) |
| Cohort commit window | 12.0 s / 6 commits (2.00 s each) | 0 s / 1 commit | **13.0 s / 8 commits (1.62 s each)** |
| Hub window width | 11 s | point (17:00:37Z) | 21 s |
| Commit->note lag | 124-147 s (n=6) | 123 s (n=1) | **156-190 s (bracket, n=8)** |

Derived: the inter-probe interval 17:06:08Z -> 18:16:10Z is 70.03 min and carries 10 landing merges (2 inter-probe at 17:58:21/23Z + the 8 batch commits, all verified in the window-bounded log) = 0.143/min, against wave-25's 15 landings / 50.03 min = 0.30/min - a 2.1x fall in rate with the same burst structure, the third backlog-heavy probe in a row. The batch itself is the tightest on record (1.62 s/commit vs wave-8's 3.25, wave-9's 3.00, wave-16's 2.00) and is age-blind in wave-16's sense - commit order (git46, git24, git26, git11, git49, git32, git43, git20) is not board-age order (git24, git46, git49, git32, git11, git43, git26, git20) - but end-anchored: the two oldest-filed rows land first and the newest-filed row lands last. The refill latency from the hub window opening (18:16:10Z) to this row's filing stamp (18:21:11Z) is 5.02 min. The 156-190 s commit->note bracket is the fifth dated anchor and sits inside the 115-212 s union bracket from waves 1/5/8 (115-121 s n=2; 139-181 s n=4; 136-212 s n=8) plus wave-16's 124-147 s and wave-25's 123 s.

## Findings

F1. **Wave-27 is the first multi-row cohort with an empty fast band, and it shifts the whole distribution up, not just its tail.** All 8 rows are slow (> 60 min): minimum 97.75 (the highest multi-row minimum on record, +74.48 over the prior best), median 251.90 (2.27x the prior pool median), maximum 359.50 (a +83.82 record step, the largest on record). Six of 8 rows exceed the slow band's own pooled median (169.00), so this is a level shift of the pass, not a long tail on a normal one.

F2. **Every carried re-route number would have fired on rows that landed PASS, and the earliest fire is +11.92 min.** The 201-min threshold fires on 6/8 rows, the 170-min floor on the same 6, the 75-min and 60-min cuts on 8/8; the earliest (git43 at 201 min) is 11.92 min before a landing that happened 3 min before the hub window opened. With claim stamps NIC the fire cannot even be checked against the true cycle - the rule would have acted on a bound it could not verify, on rows that all passed.

F3. **The zone-cut recipe degenerates at one band.** Wave-27 has no fast row, so no fast max, so no zone (prior widths 85.8 / 87.0 / 86.9 / 192.97 have nothing to attach to); the forced min->second reading (55.03 min) is the narrowest the recipe has produced and is pure artifact. The first cohort where the recipe's input quantity does not exist.

F4. **Batch tightness is a merge artifact and carries no seat-speed information.** The 8 merges land in 13.0 s (1.62 s/commit, the tightest on record) while the three seats whose work snapshots are in-clone had finished 517 s (git20, 18:04:57Z), 639 s (git11, 18:02:47Z) and 6527 s (git24, 16:24:35Z) earlier. A 6-hour board age is not a stall: git11's own cohort row sat 230.93 min on the upper bound and its work snapshot preceded the merge by 639 s.

F5. **Board age is a seat/pulse property, not a row property.** git24 and git46 were filed 8 s apart and landed 1 s apart, their ages within 0.15 min after a ~6 h wait; git32's cohort row (filed 13:40:38Z) landed in wave-27 at 272.87 min while its sibling filed 3 s earlier (git4, t_26121413403512e445, 13:40:35Z) landed 15.23 min later in the next wave at 288.10 min - same filing batch, different pass, both PASS. Filing proximity is preserved through the wait; the pass a row lands in is not a property of its filing minute.

F6. **The regime is backlog-heavy and the rate fell, but the batch structure did not change.** claimed7/todo40 at 18:16Z follows claimed3/todo47 at 17:06Z and claimed16/todo31 at 14:15Z; the landing rate fell 2.1x (0.30 -> 0.143/min) while the burst shape (8 merges in 13 s, a 21-s hub window, a 156-190 s note bracket) is the same artifact the earlier waves show. Refill latency from hub window to this row's filing is 5.02 min.

F7. **The claim clock is now the blocking measurement, not a refinement.** Every number in this file is an upper bound; the todo40 backlog at probe is exactly the pool a late-claimed row waits in, so the true claim->land cycles of the four morning rows could be far below their 212.92-359.50-min bounds. Until a first-claim reducer lands (`notes_of` drops event `at`, verified this run at `burst/supervisor.py:102-106`; the debt is owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95`, 2026-12-14), no re-route threshold - carried or re-read - can be validated against a true cycle, only against a bound.

## Ranked recipe: sizing a cycle and calling a row slow on a one-band pass (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read the cycle off the pass's own observed max and re-route nothing until past max + hub window + observed lag with no landing - and on a one-band pass, do not re-route at all inside the pass. Instrument the first-claim stamp now: with claims NIC, no threshold is validatable, so the claim reducer outranks every number this facet could tune.** | Wave-27 n=8: observed max 359.50 min (git24, 39d72505, PASS); hub window 21 s + note bracket 156-190 s => nothing before ~18:20Z; 0/8 fast; the 201-min constant would have fired 6/8 rows +11.92..+158.50 min early, all PASS; claims NIC verified this run at `burst/supervisor.py:102-106`; todo40 waiting at probe. |
| 2 | **Pool bands per pass, never constants: bands come from the pooled per-row values of all measured waves and are re-read at each pass; a slow cut is that pass's own observation, never an import.** | Pool n=57: fast n=23 (20.50-53.70), slow n=34 (95.60-359.50), the 41.90-min empty interval above the fast band unchanged across the pool; wave-27 moved no band edge - only the slow top (+83.82) and the mean (+20.45). |
| 3 | **Keep the three-clock split and the bound label at any n: quote filed->commit (D/C) and commit->note (B/C) as separate clocks and label claim->landed a bound while claim instants are NIC. Never quote one point.** | Wave-27: filed->commit 97.75-359.50 min; filed->hub-note 100.35-362.30 min (the honest filed->LANDED bound); commit->note 156-190 s, the 5th anchor inside the 115-212 s union. |
| 4 | **Read batch tightness as a merge artifact, never as seat speed or as evidence a row was worked the whole time.** | 13.0 s / 8 commits = 1.62 s/commit (tightest on record) while work snapshots preceded the merge by 517 s / 639 s / 6527 s for the three seats measurable in-clone; age-blind commit order (not board-age order) with the two oldest rows first and the newest last. |
| 5 (REJECTED) | **Re-route at 201 min (wave-8's F5 threshold), 170 min (git5's floor), 75 min, or 60 min.** | Each fires on rows that landed PASS: 6/8 at 201 (+11.92..+158.50 early) and 170 (+42.92..+189.50), 8/8 at 75 (+22.75..+284.50) and 60 (+37.75..+299.50); the earliest fire precedes the hub window itself. Rejected on the cohort's own numbers. |
| 6 (REJECTED) | **Read the slow cut from the zone (slow floor - fast max) as waves 6/8/9/16 did.** | Wave-27 has no fast row, so no fast max and no zone; the forced min->second reading (55.03 min) is the narrowest the recipe has produced and is artifact. The recipe's input quantity does not exist on a one-band pass. |
| 7 (REJECTED) | **Classify by filing batch or by seat (wave-7's rejected filing-cohort rule), or treat a multi-hour board age as a stall without a live read.** | Wave-27's 8 rows have 8 distinct filing minutes - zero batch structure to classify by; and the filed-pair/landed-pair (8 s apart -> 1 s apart, ages within 0.15 min) plus git32/git4's 3-s-apart siblings landing in different passes 15.23 min apart show filing minute predicts neither band nor pass. The three measurable seats had live work 517-6527 s before their merges. |

Winner: rule 1. It is the only rule that classifies a one-band cohort without importing a number from another wave and without pretending the zone exists, and wave-27 is its cleanest proof: every imported number (170/201/75/60) fires on rows that landed PASS while the per-pass rule ("nothing before the pass's own observed max") matches what happened - the pass closed at 18:13:34Z, 13 s after it opened. Rules 2-4 sequence and instrument it; the claim reducer in rule 1 is the piece that makes every future threshold measurable instead of argued. Rules 5-7 are rejected on this cohort's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next pass, no row is re-routed before (that pass's observed max + hub window + observed note lag) elapses without a landing, and the first-claim reducer ships (`notes_of` keeps event `at`) so the next wave measures claim->land directly - wave-27's 0/8 fast band and its +11.92-min earliest false fire are the standing counter-example to every carried floor.

## Limits / unscanned scope (stated honestly)

- Claims are NIC in this clone; `burst/supervisor.py:102-106` `notes_of` drops event `at` (verified this run, lines 102-106), so every cycle here is filed->commit, an upper bound on claim->landed. The four morning rows (filed 12:13:52-14:22:30Z) carry the loose bounds (212.92-359.50 min) and the todo40 backlog at probe is exactly where a late-claimed row waits, so their true cycles could be far smaller. Only the banding, not the slow point values, survives the missing claim leg (wave-16's F7 phrasing, kept).
- The cohort is reconstructed from git (8 merge commits, 8 seats, one study file each) plus row-id decodes, matched to the brief's emptied seats and hub window; it is labelled a reconstruction, not a hub join. No board export exists in this clone - the board is read only over the supervisor's HTTP API (`burst/supervisor.py:80-94`). A row claimed in the 18:13Z pass that landed later, a seat whose row landed without a carrier merge here, or a landing on a non-git seat would be invisible; non-git seats are unscanned. The brief's "8 new since 18:11:38Z" bounds the in-scope cohort to 8 rows; the window-bounded log agrees (exactly 8 study merges before 18:16:10Z).
- The hub landing window 18:16:10-31Z is 21 s wide and the brief's own (tier B), quoted verbatim; the commit->note lag is a window-to-window bracket (156-190 s), not a per-row exact value. The probe counts (claimed7 / todo40 / blocked13, the doubles list, zero-open, scoped landed >=1786) are the brief's own and never re-derived; the claimed7 seats are not identifiable in-clone.
- The brief's blocked-13 list (git1,2,9,10,13,14,16,19,21,24,27,40,42) is byte-identical to wave-25's list and disagrees with the same brief's zero-open list on git24 (emptied by this very pass) and with its doubles list on git24<->git41. Both lists are quoted as context, never re-derived; git24's work snapshot at 16:24:35Z against an 18:13:22Z merge (108.78 min) has no in-clone cause and is left unscanned.
- Post-probe second wave, excluded from cohort and pool, dated: 18 study merges at 18:28:41-18:29:30Z (49 s, 2.72 s/commit), including git4's sibling row t_26121413403512e445 (288.10 min), git37's wave-11 row t_2612141311176c78d6 (317.48 min), git39's wave-15 row t_261214141059608313 (258.47 min) and git12's wave-22 row t_261214162555c49ada (112.68 min, own commit 18:18:36Z); git13's blocked-seat-recovery wave-22 row t_26121416255744ba65 landed 18:18:29Z (112.53 min). All are > 60 min, continuing the one-band regime; that pass had not closed at this row's probe and is not pooled.
- The work-snapshot->merge leg is measurable for 3 of 8 rows (git20 517 s, git11 639 s, git24 6527 s); the other five seats' own commits are not in this clone, so the leg is an observation, not a cohort statistic.
- All seven pooled waves landed on 2026-12-14; the pool (n=57) is one day of evidence plus this file's rekeying of six published cohorts (waves 6/7/8/9/16/25). My rekey reproduces each published summary to <=0.01 min. Zone widths and band edges are those cohorts' observation and must be re-read at each pass, never carried (F2/F3).
- Sibling overlap, bounded: claimed->land cycle time is owned per wave by git4 (2026-12-14T04:13Z, n=50), git5 (wave-6), git12 (wave-7), this seat (wave-8, the wave-12 absence, wave-16 - which landed inside this batch - and wave-27 here), git22 (wave-9), git6 (wave-25), and post-probe git37 (wave-11) and git39 (wave-15), cited not pooled. git13 owns claim->SEEN latency by score band and the notes_of debt; git18 owns seat claim age at probe; git26 owns READY->LAND speed; git38 owns double-landing rework; git21 owns blocked recovery; git22 owns the zero-open detector. Blocked-13 rows are cited as context only, never edited.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | Brief of row t_261214182111dd07d4 (SL-GOAL fill8 cycle432): wave-27 emptied 8 seats when 8 rows landed git 2026-12-14T18:16:10-31Z, proofs PASS; probe claimed7/todo40/blocked13, doubles list, zero-open git11,20,24,26,32,43,46,49; scoped landed >=1786, 8 new since 18:11:38Z | 2026-12-14 | tool | Cohort definition, hub landing window (tier B), probe state |
| 2 | `TZ=UTC git log --all --date=format-local` : landing merges `ef1298b3` 18:13:21Z, `39d72505` 18:13:22Z, `b751c51a` 18:13:24Z, `425f6209` 18:13:26Z, `981e4d90` 18:13:29Z, `2b3f437d` 18:13:30Z, `97e30670` 18:13:32Z, `e572c233` 18:13:34Z (committer offset -05:00; unconverted reading 5 h wrong), one study file each; window-bounded count = 8 study merges since 18:11:38Z, 2 more at 17:58:21/23Z since the wave-25 probe | 2026-12-14 | tool | Wave-27 landed commits (tier C), board ages, pass shape, probe arithmetic |
| 3 | Row-id decodes `t_2612141213522ba007` = 12:13:52Z, `t_2612141214002419f6` = 12:14:00Z, `t_261214131120813b49` = 13:11:20Z, `t_26121413403841392c` = 13:40:38Z, `t_2612141422306a73d6` = 14:22:30Z, `t_261214144037d55930` = 14:40:37Z, `t_2612141540377b13bb` = 15:40:37Z, `t_26121416354964cd14` = 16:35:49Z (first 12 digits, YYMMDDHHMMSS UTC) | 2026-12-14 | tool | Filed stamps (tier D), filed->commit upper bounds |
| 4 | Claim instants NIC: `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at`; board read over `/api/v2/tasks` only, no local export - `burst/supervisor.py:80-94` (both verified this run) | 2026-12-14 | tool | The claim-leg limit (F7), rule 1's instrumentation priority |
| 5 | Claimed-to-land cycle time wave16 (this seat, n=6, landed inside this batch as `425f6209`; pooled n=27; zone width 192.97; 170/201 falsified on 3/6; "first zero-open constant 256 min, a number this row recommends not storing") - `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:149-152,200-222,240-248,285-292,332-336` | 2026-12-14 | method | Comparison cohort; the age-blind pass test; the recipe wave-27 degenerates |
| 6 | Claimed-to-land cycle time wave9 (n=6, "never carry a cut", zone widths 85.8 / 87.0 / 86.9) - `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:94-101,154-160` | 2026-12-14 | method | Rule 2's per-pass banding; F2/F3's rejected constants |
| 7 | Claimed-to-land cycle time wave6 (n=13 per-row ages; 60-min cut at :40; 170-min floor at :127) - `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` | 2026-12-14 | method | Comparison cohort; F2's rejected floor and cut |
| 8 | Claimed-to-land cycle time wave7 (n=15 per-row ages; filing-cohort rule rejected at :131,:147) - `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` | 2026-12-14 | method | Comparison cohort; F7-rejected batch/seat classification |
| 9 | Claimed-to-land cycle time wave8 (this seat; n=8 per-row ages; 201-min threshold F5 at :135; 136-212 s lag n=8; 26.0-s commit window) - `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` | 2026-12-14 | method | Comparison cohort; F2's rejected threshold; lag union; batch comparison |
| 10 | Claimed-to-land cycle time wave25 (n=1, 275.68-min record max, 123-s lag, pooled n=43 medians) - `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` | 2026-12-14 | method | The prior record wave-27 breaks by +83.82; probe-regime comparison |
| 11 | Three-clock split and the -05:00 committer-offset trap - `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` | 2026-12-14 | method | Time-field tiers; the unconverted-reading trap in this cohort's commits |
| 12 | Claim-latency scoreband (claim instant NIC, first-claim reducer debt) - `studies/git13-claim-latency-scoreband-1214.md:38,86,95` | 2026-12-14 | method | F7 and rule 1's instrumentation priority; cited, not re-claimed |
| 13 | Seat work-state snapshots in this clone: git20 18:04:57Z (`51025b7`), git11 18:02:47Z (`70d9568`), git24 16:24:35Z (`9931dc2`); post-probe second wave merges 18:28:41-18:29:30Z incl. git4 `t_26121413403512e445` 18:28:41Z, git37 `t_2612141311176c78d6` 18:28:46Z, git39 `t_261214141059608313` 18:29:27Z, git12 `t_261214162555c49ada` 18:28:48Z (own commit 18:18:36Z), git13 `t_26121416255744ba65` 18:18:29Z | 2026-12-14 | tool | F4/F5's snapshot->merge legs; the dated post-probe context excluded from the cohort |

In-threshold tally: 13 dated sources, all 2026-12-14, every one inside the 60-day tool threshold at the 2026-12-14 reference date; no source outside 60 days is relied on for any number.

## CHECK

Brief CHECK: `test -f studies/git11-claimed-to-land-cycle-time-wave27-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-claimed-to-land-cycle-time-wave27-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git11-claimed-to-land-cycle-time-wave27-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

Arithmetic: every statistic in this file was recomputed in-run from the per-row values published in it (board ages from UTC-normalized committer times and row-id decodes; quantiles by `statistics.quantiles(n=4)` exclusive; the rekeyed waves 6/7/8/9/16/25 reproduce their published summaries to <=0.01 min).

## FILES

studies/git11-claimed-to-land-cycle-time-wave27-1214.md (new, this file only)