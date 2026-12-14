# SL-GOAL study: git22 claimed-to-land cycle time wave29 - a six-row debt sweep, 0 fast rows, a 390.65-min record, and a refill batch that no fresh band fits

Slug: `git22-claimed-to-land-cycle-time-wave29-1214` · Seat: git22 · Row: `t_26121418563361f354` (SL-GOAL fill6 cycle435, filed 2026-12-14T18:56:33Z, tier D) · Study date: 2026-12-14 (scan clock 2026-12-14T22:34:44Z, HEAD `606b1c1` committer 2026-12-14T21:29:23Z, tier M).

FILES: studies/git22-claimed-to-land-cycle-time-wave29-1214.md (new, this file only).

## STUDY note (FIRST-GO, written before the first body line)

- ASKS: the wave-29 cohort - the 6 rows whose git landings emptied seats at 2026-12-14T18:47:26-43Z (git1x2, git13, git22, git42, git44; proofs PASS; brief tier B) - asks: how long from claim to LANDED did those 6 rows take, what is the distribution (not one mean), does the two-band/zone recipe survive a second consecutive one-band pass, and what did the pass's own refill batch (this row among the six) measure? Deliverable: this one new file; no code, no other study touched. This seat owns claimed->land cycle time per wave (waves 9 and 21 already filed by git22); git1 owns wave-29 double-landing rework, git10 refill-claim latency, git13 blocked-seat recovery, git42 HELP escape, git44 seat pace - cited here, never duplicated.
- BEST: reuse-after-audit. The three-clock split (filed tier D / landed-commit tier C / hub window tier B / claim NIC), the -05:00 committer trap, the band bins (A<20, B 20-60, C 60-120, D 120-200, E>=200 min), the zone-cut rejection and the carried-constant test form are owned by `studies/git22-claimed-to-land-cycle-time-wave21-1214.md:29-41,85-99` (2026-12-14), `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (2026-12-14) and `studies/git12-claimed-to-land-cycle-time-wave7-1214.md:11-33` (2026-12-14), and are reused unchanged. Gap owned here: wave-29 is the first pass whose cohort is 100% blocked-debt (five filing eras, zero fresh rows) AND whose refill batch measured a claim lag hours long - neither the wave-21 nor the wave-27 study had the refill rows' own clocks to bound.
- DATA: measured this run at 2026-12-14T22:34:44Z from `git log --first-parent --format=%ct|%cI|%s` (tier C: committer epoch, clone offset -05:00, converted to UTC) joined seat-first with row-id filing decode (tier D: first 12 digits as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py`, 2026-12-10). Wave-29 = exactly 6 commits 2026-12-14T18:43:57Z-18:45:20Z on exactly the brief's 6 rows / 5 seats; window-bounded log returns no other row commit between 18:43:46Z (the brief's BASE) and the 18:47:26Z hub window. Claim instants are NIC for the cohort (`burst/supervisor.py:102-106` drops event `at`, verified this run) - with one exception measured this run: this row's own worktree was created 2026-12-14T21:43:27Z (`.git` file mtime, agreeing with branch base `606b1c1` = main HEAD 21:29:23Z), the only directly read claim instant in the refill batch. Hub LANDED window 18:47:26-43Z, probe counts (claimed23/todo24/blocked14; doubles git2,9,10,14,16,19,21,24,27,40,41; zero-open git1,10,13,22,42,44 with git10's lease-expiry double-count caveat) and scoped landed >=1792 (6 new since 18:43:46Z) are tier B from this row's brief, quoted never re-derived. Day context = the 273 first-parent row commits filed and committed 2026-12-14 (SL-GOAL/SL-X/SL-PLAN prefixes, the wave-21 definition), recomputed this run; the 298-row all-prefix variant is stated beside it.
- PLAN: (1) freeze the wave-29 pass from git and match it to the brief's window/seats/count; (2) decode the 6 filing stamps and compute board ages; (3) re-verify the three published evening cohorts (waves 21/22/27) row-for-row this run and pool them with wave-29; (4) run the carried-constant test (60/75/170/201) and the age-blindness test; (5) place the pass against the day distribution at this scan clock and the 18:14Z scan; (6) measure the refill legs (filing lag, the two landed refill cycles, this row's claim instant); (7) ranked recipe with deciding numbers; (8) limits; (9) checker runs the brief CHECK, the freshness tool and the full suite before close.
- DONE-10/10: file exists; question/method/results/recipe/limits all present; >=5 dated citations; every number carries tier and source; `git status` shows only this studies file as row work (the pre-existing harness `opencode.json` edit, present before this row's first edit, is neither staged nor committed); brief CHECK, freshness exit 0 and full suite green before any claim.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured this run), so the house substitute used by every sibling 1214 study is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

The wave-29 pass emptied 6 seats at 2026-12-14T18:47:26-43Z (brief, tier B): 6 git commits inside one 83 s window (18:43:57Z `06b82e9` to 18:45:20Z `05412e1`) on 5 seats, rows filed across five fill eras between 12:13:59Z and 16:25:57Z, proofs PASS. **How long from claim to LANDED did those 6 rows take - what is the distribution, not one mean - and does the two-band/zone recipe survive a pass with zero fast rows and the oldest debt on record, when the pass's own refill batch (six rows including this one) then waited hours for its seats?**

Claim-to-LANDED is not conflatable with filed-to-LANDED: filed <= claimed <= landed, so filed->commit is the measured upper bound whose slack is the claim lag. For the wave-29 cohort that slack is unknown per row (claim instants NIC); for the refill batch this row measures one claim instant directly and bounds two more by their landings - and both bounds sit hours outside the "idle seat claims within one loop" assumption that makes fresh rows' bounds tight (NAP_S=60 s idle, `burst/supervisor.py`, engine 12-10; the three-clock trap of `studies/filing-claim-latency-1210.md`, 2026-12-11, and `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14).

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log --first-parent`):

- **Wave-29 cohort (primary, n=6 rows / 5 seats):** the 6 row commits in 2026-12-14T18:43:57Z-18:45:20Z, one per row, git1 twice: `06b82e9` git13 18:43:57Z (row `t_26121416255744ba65`, blocked-seat-recovery-wave22), `12a43de` git42 18:44:38Z (`t_2612141213597ee03c`, refill-claim-latency-wave7), `c6380c8` git1 18:44:44Z (`t_2612141220378a37ec`, double-landing-wave8-rework), `9d7287d` git22 18:45:01Z (`t_26121415505282f54c`, claimed-to-land-cycle-time-wave21 - this seat's own predecessor), `7a04b72` git44 18:45:11Z (`t_261214142241250f48`, seat-wave16-pace), `05412e1` git1 18:45:20Z (`t_261214122247cafd4e`, SL-A A-c12). Every brief row has exactly one commit; the next row commit on main is 18:58:45Z, so the window is commit-complete.
- **Wave identity cross-check (tier M/D):** the wave-30 facet studies (`studies/git15-seat-claim-age-distribution-wave30-1214.md`, `studies/git16-blocked-seat-recovery-wave30-1214.md`, `studies/git17-verdict-cluster-timing-wave30-1214.md`, `studies/git33-fix-landed-recovery-wave30-1214.md`, commits at 19:29:38Z/19:43:30-36Z, rows filed 19:06:5xZ) study the 18:58:45Z pass; therefore the 18:43:57-45:20Z pass is wave-29, matching this brief, git10's and git1's fill6-cycle435 studies.
- **Refill batch (n=6 rows, this row among them):** the six fill6-cycle435 rows allocated to the probed seats. Three row ids are in-clone (git1 `t_2612141856288b8c31`, git10 `t_261214185629c6aef7`, this row `t_26121418563361f354`); git13/git42/git44's refill row ids are NIC here (tier B stamps from the sibling's table, `studies/git10-refill-claim-latency-wave29-1214.md:60-67`, 2026-12-14).
- **Comparison cohorts:** published per-row board ages of waves 21 (`studies/git22-claimed-to-land-cycle-time-wave21-1214.md`, 2026-12-14), 22 (`studies/git12-claimed-to-land-cycle-time-wave22-1214.md`, 2026-12-14) and 27 (`studies/git11-claimed-to-land-cycle-time-wave27-1214.md`, 2026-12-14) - every one of their rows re-verified this run from git (row id -> exactly one commit each, landing times `%cI` -> UTC), so the evening pool is measured, not relayed. Waves 6/7/8/9/16/25 are cited as published summaries, never pooled.
- **Day context set:** first-parent row commits with a decodable row id, filed and committed on 2026-12-14 (UTC both), prefixes SL-GOAL/SL-X/SL-PLAN (the wave-21 definition, n=273 this run); the all-prefix variant (n=298) is stated beside it. Rows filed before 2026-12-14 and landed on it are outside both sets and neither set is a board census.
- **Excluded:** the wave-28 pass (16 row commits 18:28:38-29:30Z - unstudied by this facet, context only), the blocked-14 rows (cited as boundary, never edited), and the three unlanded refill rows (unlanded at scan clock, cycles censored at 218.18+ min for this row).

Time fields (tiers fixed before results):

| Field | Tier | How read | Note |
|---|---|---|---|
| Filed | D | row-id `t_YYMMDDHHMMSS...` -> UTC second | exact; encoding `tests/test_fill23_claim_to_land_1210.py` (2026-12-10) |
| Landed-commit | C | git committer epoch -> UTC | clone offset -05:00; unconverted reads are 5 h wrong |
| Hub LANDED window | B | brief: 18:47:26-43Z, 17 s wide | quoted as a bracket only |
| Claim instant | NIC (5/6 cohort) | `burst/supervisor.py:102-106` drops event `at` | one exception: this row's worktree creation 21:43:27Z (measured, tier M) |

Bands (fixed before results, the wave-21 bins): A <20, B 20-60, C 60-120, D 120-200, E >=200 min on board age = landed-commit - filed. Fast/slow cut 60 min (git5's, re-used by waves 8/9/16/25/27); zone = empty interval between a pass's fast max and slow min; carried constants = every re-route number a prior wave published (60, 75, 170, 201 min), each tested against the cohort's own ages with the early-fire window it would have opened. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')` on the published per-row values.

## Results

### Per-row table (wave-29 cohort, n=6, board age = commit - filed, tiers D/C)

| # | Seat | Row id | Fill / cycle | Slug of the landed row | Filed (D, UTC) | Landed commit (C, sha) | Board age (min) | Band |
|---:|---|---|---|---|---|---|---:|---|
| 1 | git13 | t_26121416255744ba65 | fill4 cycle421 | blocked-seat-recovery-wave22 | 16:25:57 | 18:43:57 `06b82e9` | 138.00 (8280 s) | D |
| 2 | git42 | t_2612141213597ee03c | fill23 cycle396 | refill-claim-latency-wave7 | 12:13:59 | 18:44:38 `12a43de` | 390.65 (23439 s) | E |
| 3 | git1 (pair A) | t_2612141220378a37ec | fill6 cycle397 | double-landing-wave8-rework | 12:20:37 | 18:44:44 `c6380c8` | 384.12 (23047 s) | E |
| 4 | git22 | t_26121415505282f54c | fill3 cycle418 | claimed-to-land-cycle-time-wave21 | 15:50:52 | 18:45:01 `9d7287d` | 174.15 (10449 s) | D |
| 5 | git44 | t_261214142241250f48 | fill6 cycle409 | seat-wave16-pace | 14:22:41 | 18:45:11 `7a04b72` | 262.50 (15750 s) | E |
| 6 | git1 (pair B) | t_261214122247cafd4e | SL-A (kit rule) | A-c12 free-model-price-check | 12:22:47 | 18:45:20 `05412e1` | 382.55 (22953 s) | E |

Derived, n=6: median 322.52 min (19351 s), mean 288.66, min 138.00, max 390.65, p25 165.11, p75 385.75 (exclusive quantiles). Band counts: A 0, B 0, C 0, D 2, E 4 - **6/6 slow, 0 fast**. Interior gaps (sorted ages 138.00 / 174.15 / 262.50 / 382.55 / 384.12 / 390.65): 36.15, 88.35, 120.05, 1.57, 6.53 min; widest interior gap 120.05 min. The git1 pair (384.12 / 382.55) forms the top cluster with a 1.57 min gap; its mechanics (filed 130 s apart, landed 36 s apart, distinct patch-ids, 0 FIX rounds in-clone) are git1's facet (`studies/git1-double-landing-wave29-rework-1214.md`, 2026-12-14) - cited, not re-derived. The six rows span five fill eras (cycle396/397, cycle409, cycle418, cycle421 and the SL-A kit row): wave-29 is a blocked-debt sweep, not a batch release - the same reading git1's study states, reached here from the cycle-time side.

### Distribution: wave-29 against the evening cohorts (all recomputed this run; published summaries where marked)

| Cohort (dated) | n | Min (min) | p25 | Median | p75 | Max | Mean | Fast rows (<=60) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Wave-21, 2026-12-14 (git22 study) | 3 | 174.15 | - | 209.45 | - | 345.25 | 245.12 | 0/3 |
| Wave-22, 2026-12-14 (git12 study) | 4 | 110.80 | - | 166.69 | - | 239.70 | 170.97 | 0/4 |
| Wave-27, 2026-12-14 (git11 study) | 8 | 97.75 | 167.82 | 251.90 | 345.05 | 359.50 | 248.53 | 0/8 |
| **Wave-29, 2026-12-14 (this study)** | **6** | **138.00** | **165.11** | **322.52** | **385.75** | **390.65** | **288.66** | **0/6** |
| Evening pool (waves 21+22+27+29) | 21 | 97.75 | - | 230.93 | - | 390.65 | 244.74 | 0/21 |
| Prior published pool (waves 6-25, n=49) | 49 | 20.50 | 24.90 | 111.00 | 179.40 | 275.68 | 102.80 | 23/49 |

Waves 21/22/27 medians recompute to 209.45 / 166.69 / 251.90 min - matching their published 209.4 / 166.69 / 251.90 to published rounding (wave-21's re-verified rows: 180.73, 209.45, 345.25 min). Every evening cohort since 15:43Z has had zero fast rows (0/21 pooled); the prior published pool (waves 6-25) still held 23 fast rows of 49.

### Pass shape (tier M) and the day at two scan clocks

| Measure | Wave-29 (this run) |
|---|---|
| Commit window | 18:43:57Z-18:45:20Z (83 s), n=6 |
| Inter-commit gaps (s, ordered) | 41, 6, 17, 10, 9 (median 10) |
| Hub LANDED window (tier B) | 18:47:26Z-18:47:43Z (17 s wide) |
| Commit->note bracket | 126-226 s (18:47:26-18:45:20 min leg; 18:47:43-18:43:57 max leg) - matches git1's independent [126,226] s and sits inside the 115-233 s union of dated anchors |
| Sweep cadence | wave-27 18:13:21Z -> wave-28 18:28:38Z -> wave-29 18:43:57Z: 15.28 and 15.32 min apart |
| Age-blindness | commit order is not board-age order (git13, the youngest-filed row, landed 1st) and not filing order: Spearman filing-rank vs commit-rank rho = -0.086 (n=6) |

| Day set (filed + committed 2026-12-14) | n | Min | p25 | Median | p75 | Max | Share <=60 min | Bands A/B/C/D/E |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Wave-21 definition, scan 18:14Z (`studies/git22-...-wave21-1214.md`, 2026-12-14) | 222 | 19.9 | 52.8 | 80.2 | 140.6 | 345.2 | 35% | 1/76/81/39/25 |
| Wave-21 definition, this scan 22:34:44Z | 273 | 19.27 | 53.06 | 97.12 | 187.16 | 600.27 | 28.9% | 4/75/84/51/59 |
| All prefixes, this scan 22:34:44Z | 298 | 19.27 | 52.31 | 94.38 | 183.00 | 600.27 | 30.2% | 4/86/92/55/61 |

The same-definition day set drifted +16.9 min slow at the median between the two scans (80.2 -> 97.12) as the evening debt sweeps landed; the share of rows inside 60 min fell 35% -> 28.9%. Wave-29's placement: median 322.52 = 3.3x the day median (97.12), and 6/6 rows inside the day's slowest 40.3% (D+E, 110/273). The day maximum is 600.27 min (`158c30f`, git45 batch-pytest-variance-wave4, filed 09:58:15Z, landed 19:58:31Z) - a row that landed in a later pass than the pass its study names.

### Predictors (wave-29 cohort; tests fixed before results)

| Test | Result | Reading |
|---|---|---|
| Filing batch vs board age | Spearman filing-rank vs age-rank rho = -1.00 (n=6) | An identity, not a predictor: all 6 landed inside 83 s, so board age is the filing stamp re-expressed. It says nothing about which pass claims a row. |
| Land position (rank of 6 in the 83 s pass) | rho = -0.086 vs filing order | The pass is age-blind (wave-27's reading reconfirmed): position inside the sweep carries no claim information. |
| Seat identity | git1 only repeat (2 rows, 1.57 min apart at land) | Two rows from one seat in one pass is git1's double-landing facet; seat adds nothing to cycle time beyond the debt sweep. |
| Fast/slow zone | none - 0 fast rows | Second consecutive one-band cohort (wave-27 also 0/8): the zone-cut recipe has no fast edge to read a cut from, exactly as in wave-27. |

### The carried-constant test (four numbers, and the early-fire window each would have opened)

| Carried constant | Source (dated) | Fires on | Earliest early-fire before land | Those rows' fate |
|---|---|---|---|---|
| 60-min slow cut | git5 wave-6, 2026-12-14 | 6/6 | +78.00 min (git13, 138.00) | all landed, proofs PASS |
| 75-min pooled mid-zone | git11 wave-8, 2026-12-14 | 6/6 | +63.00 min | all landed, proofs PASS |
| 170-min re-route floor | git5 wave-6 rule 1, 2026-12-14 | 5/6 (misses git13) | **+4.15 min (git22, 174.15)** | all landed, proofs PASS |
| 201-min re-route threshold | git11 wave-8 F5, 2026-12-14 | 4/6 | +61.50 min (git44, 262.50) | all landed, proofs PASS |

This is the seventh independent falsification of a carried constant by this facet's cohorts (wave-8 falsified 170; wave-9 falsified 126 and 60; wave-16 falsified 170/201 on 3/6; wave-25 falsified 170/201/75/60 at n=1; wave-27 falsified 170/201 on 6/8 and 75/60 on 8/8, where git11 counted six). The 170-min floor firing on git22's row at **+4.15 min before it landed** is the tightest early-fire any constant has produced (wave-27's tightest was +11.92 min): a leader re-routing on the 170 floor would have re-routed this seat's own wave-21 study 4 minutes before its proof PASS. With claim stamps NIC, a rule that fires on an unverifiable upper bound cannot even claim it fired on the true cycle.

### The refill legs (tier D/M measured x3, tier B x3)

| Leg | Value | Carriers |
|---|---|---|
| Hub window close -> refill filings | 525 s (git1 18:56:28Z), 526 s (git10 18:56:29Z), 530 s (this row 18:56:33Z); tier B: 547 s (git13 18:56:30Z), 558 s (git42 18:57:01Z), 598 s (git44 18:57:41Z) | row-id decodes + `studies/git10-refill-claim-latency-wave29-1214.md:60-67` (2026-12-14) |
| Refill rows' board ages (landed) | git1 107.20 min (`16bcf3d` 20:43:40Z), git10 137.33 min (`2d36206` 21:13:49Z) | git, this run |
| Refill rows in the next six passes | 0/6 - the 18:58:45Z, 19:14:05Z, 19:29:15Z, 19:43:30Z, 19:58:27Z and 20:13:30Z passes contain none of the six fill6-cycle435 rows | window-bounded `git log`, this run |
| This row's claim instant | 2026-12-14T21:43:27Z (worktree creation) = 166.90 min (10014 s) after filing; board age at scan 218.18 min, unlanded | `.git` mtime (tier M), agreeing with branch base `606b1c1` 21:29:23Z |
| Fresh-band comparison | every refill cycle so far (107.20 / 137.33 / 218.18+) is outside every published fresh band (20.5-42.3 min, waves 6-8) | cited cohorts |

Two relay corrections, both by row-id decode against the sibling's tier-B table: git22's refill filing reads 18:56:33Z here (the sibling table carries 18:56:31Z), and git1's reads 18:56:28Z (the sibling's narrative line carries 18:47:26Z, which is the hub window's first note, not a filing). The decode is the in-clone carrier and is used; the sibling table is cited only where no row id is in-clone.

## Findings

F1. **Wave-29 is the oldest pass on record and the widest one-band cohort: 6/6 slow, median 322.52 min, max 390.65 min.** The max breaks wave-27's 359.50 by +31.15 min (git42, filed 12:13:59Z); the min (138.00, git13, filed 16:25:57Z) is +40.25 over wave-27's min. The cohort median (322.52) is 2.9x the evening-pool median (230.93, n=21) and 2.9x wave-27's 251.90 - the pass swept the deepest debt of the day, across five fill eras, with zero fresh rows.

F2. **The two-band recipe has nothing to cut for a second consecutive pass.** 0 fast rows means no fast max, no zone, no re-read cut - widest interior gap 120.05 min is the only interior structure, and it is not a zone (wave-16 refuted stable widths at 192.97). The usable rule stays the previous pass's bands plus "re-route only after the window + note lag closes with no landing" - wave-29's own 126-226 s bracket confirms the pass identity without per-row notes.

F3. **Every carried constant fires early, and the 170-min floor's near-miss is the razor's edge.** 60 fires 6/6 (+78.0 min at best), 75 fires 6/6 (+63.0), 170 fires 5/6 with the tightest early-fire on record (+4.15 min on git22), 201 fires 4/6 (+61.5). All fired rows landed with proofs PASS. A leader holding any of these numbers re-routes working rows - the seventh falsification, and the first where the near-miss lands on the studying seat's own predecessor row.

F4. **Inside an 83 s pass, board age is the filing stamp re-expressed (rho = -1.00) and commit order is age-blind (rho = -0.086).** Neither can forecast a wait; the sweep is the release unit (15.3 min cadence all evening). What actually distinguished wave-29 from its neighbours is the debt depth it swept, not any row property: wave-28, the unstudied pass 15.28 min earlier, ran 91.38-375.50 min (median 258.17, n=16) - nearly as old, still unowned by this facet.

F5. **The day distribution drifted slow while the evening swept, so a pass must be placed against its own scan clock.** Same-definition day set: median 80.2 at 18:14Z (n=222) -> 97.12 at 22:34Z (n=273), <=60 min share 35% -> 28.9%. Wave-29's "3.3x the day median" is partly the day's own drift; both scans are quoted, neither is pooled.

F6. **The wave-29 refill batch is the first measured falsification of the tight-fresh-bound assumption.** The six seats' replacement rows filed 525-598 s after the hub window closed (tier D x3), yet 0/6 landed in the next six passes; the one directly measured claim instant (this row's worktree creation, 21:43:27Z) is 166.90 min after filing, and both landed refill rows ran 107.20 / 137.33 min. The probe's zero-open reading (tier B, with git10's lease-expiry double-count caveat) did not translate into prompt dispatch - consistent with the todo24 queue depth at the probe (24 waiting rows against ~13 claimable seats) draining at the observed 3-8 lands per 15-min pass. The per-row claim order is NIC; the candidate causes (queue depth; the 6-from-5 probe double-count; blocked-14 lease states) are unscanned here and belong to the refill-claim / seat-claim facets (git10, git15), cited not adjudicated.

F7. **The cohort count (6 landed, proofs PASS) is not the cycle.** The same commit window that reads as 6 successes carries 138.00-390.65 min of board age with 0 fast rows - the C14 failure this kit stops, priced once more. The record max belongs to a row filed 6.5 h before its pass; a count without the band turns the oldest pass on record into a green tick.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read a wave pass's cycle by band, never by the cohort median or a carried constant: publish n, min, median, max, band counts and the 0-fast flag at sweep close; classify against the previous pass's bands; re-route only after the pass's hub window plus the commit->note lag closes with no landing; re-read any cut only on a pass that contains both a fast and a slow row.** First executable step: the wave-29 note carries 6/6 slow, median 322.52, max 390.65 (new record, +31.15), widest interior gap 120.05, bracket 126-226 s - and no re-route was issuable on the measured evidence. | 0/6 fast (second consecutive one-band pass); median 322.52 = 3.3x day median 97.12; constants fire +4.15 to +330.65 min early (170's near-miss on git22); all fired rows landed PASS. |
| 2 | **When a pass is one-band, size by the debt, not by the row: a debt sweep (five filing eras, 0 fresh) resolves in one tight pass and its age spread is the filing spread; do not read its interior gaps as zones and do not re-route inside them.** | Wave-29 ages 138.00-390.65 min over filings 12:13:59-16:25:57Z; 83 s commit window; wave-27's 97.75-359.50 the pass before. |
| 3 | **Treat a zero-open probe as a queue claim, not a dispatch promise: measure the refill batch's own legs (filing lag, landed board ages, and at least one claim instant) before believing a seat is free; export the claim instant on the start event so the leg stops being NIC.** | Refill filings 525-598 s after window close; 0/6 refill rows in the next six passes; claim instant 166.90 min after filing (measured, this row); git1/git10 refill cycles 107.20/137.33 min vs fresh bands 20.5-42.3. Debt: `burst/supervisor.py:102-106` drops event `at`; the write point is the claim loop (`superleader/loop.py`, owned as debt by `studies/git13-claim-latency-scoreband-1214.md:38,86,95`, 2026-12-14). |
| 4 | **Quote the day distribution at its scan clock, and re-state it when a later study scans later: the day median moved 80.2 -> 97.12 min between the 18:14Z and 22:34Z scans on the same-definition set.** | n=222 -> n=273; <=60 min share 35% -> 28.9%; day max 600.27 min landed 19:58:31Z, after the pass its study names. |
| 5 (REJECTED) | **Re-route on the 170-min floor (or 60/75/201) as a standing rule.** | Fires 5/6 (170) with a +4.15 min early-fire on a row that then landed proof PASS; seventh falsification, and the near-miss is the misclassification it buys. |

Winner: rule 1. It is the only rule that stays discriminating when the pass's own rows cannot discriminate (0 fast rows), it needs no hub data beyond the filing stamp already encoded in the row id, and its action set is checkable at the next sweep, 15.3 min later. Rules 2-4 instrument and sequence it; rule 5 fails on this cohort's own numbers.

Measurable check for the follow-up row: at the next pass containing at least one row with board age <=60 min, that pass's own fast/slow zone is re-read from it (not carried), no re-route issues inside the zone, the first re-route after a window+lag close lands only past that pass's observed max, and the wave-29 record max (390.65) is either broken with its row id or stands with the pass that stands.

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC for 5/6 cohort rows** (`burst/supervisor.py:102-106` drops event `at`, verified this run); 138.00-390.65 min are upper bounds on claimed->landed. The one measured claim instant belongs to this row's refill batch (166.90 min after filing), not to the cohort. Band membership is robust to any claim dwell shorter than 78.00 min (the smallest constant margin); the point values are not, and no per-row claimed->landed is claimed anywhere in this file.
- **Landing times are git commits, not LANDED notes.** The hub window is 17 s wide against an 83 s commit window, so per-row note anchoring is impossible from the brief; 126-226 s is a bracket. The window itself is tier B.
- **The cohort is a first-parent git reconstruction on `main`, not a hub join.** 6 commits / 5 seats commit-complete for the window and matched to the brief's 6 rows; the probe nonetheless counted 6 zero-open seats (git10's lease-expiry double-count caveat) - the probe/git divergence is flagged, not adjudicated, and the blocked-14 list is cited as boundary only.
- **The refill batch is half-measured.** Three refill row ids (git13, git42, git44) are NIC here; their filing stamps are tier B from the sibling's table and their cycles are censored at the scan clock. The 0/6-next-six-passes reading is commit evidence about landings, not about claims: the per-turn dispatch order is unscanned.
- **Unscanned scope:** wave-28 (16 row commits 18:28:38-29:30Z, min 91.38, median 258.17, max 375.50) has no cycle-time study in this clone - adjacent context, not re-owned here (git11's `--all` reading counts 18 merges there). Waves 11, 13, 15, 17, 19, 20, 23, 24, 26, 28, 30+ have no cycle-time roster in this clone. Landings after the scan clock (main HEAD `606b1c1` 21:29:23Z; scan 22:34:44Z) are outside this scan. Non-git seats and later re-claims per seat are unscanned.
- **Single day, single scan clock.** All band edges, the 120.05 min interior gap and the 390.65 record are this cohort's observation at 2026-12-14T22:34:44Z; the filing-cohort/debt reading must be re-read per sweep, never carried as constant.
- **Sibling overlap, bounded:** git1 owns the wave-29 double landing (pair mechanics, rework paths); git10 owns refill-claim latency; git13 blocked-seat recovery; git42 HELP escape; git44 seat pace; git11 wave-27, git12 wave-7/wave-22, git5 wave-6, git18 seat-claim age - cited here, never re-pooled or duplicated. Their tier-B parts supersede this file's quotes when they land.
- This fill's own rows (fill6-cycle435, filed 18:56:28-41Z) are the refill batch measured in the legs table, not part of the wave-29 cohort; this row's cycle is censored at 218.18+ min and belongs to a future wave.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121418563361f354` (fill6 cycle435): 6 rows landed git 2026-12-14T18:47:26-43Z, seats git1x2/13/22/42/44, proofs PASS; probe claimed23/todo24/blocked14; doubles git2,9,10,14,16,19,21,24,27,40,41; zero-open git1,10,13,22,42,44 (git10 lease-expiry double-count caveat); blocked-14 cited; scoped landed >=1792, 6 new since 18:43:46Z | 2026-12-14 | tool | Cohort definition, hub window, probe, refill allocation |
| S2 | `git log --first-parent --format=%ct\|%cI\|%s` (this checkout): the 6 wave-29 commits `06b82e9` 18:43:57Z, `12a43de` 18:44:38Z, `c6380c8` 18:44:44Z, `9d7287d` 18:45:01Z, `7a04b72` 18:45:11Z, `05412e1` 18:45:20Z (-05:00 converted); HEAD `606b1c1` 21:29:23Z; scan clock 2026-12-14T22:34:44Z | 2026-12-14 | tool | Cohort instants, board ages, day set, pass shape, refill cycles |
| S3 | Row-id filing decodes (tier D) for the 6 cohort ids and the 3 in-clone refill ids (`t_2612141856288b8c31`, `t_261214185629c6aef7`, `t_26121418563361f354`); this row's worktree creation 2026-12-14T21:43:27Z (`.git` mtime) | 2026-12-14 | tool | Filing bands, refill legs, the one measured claim instant |
| S4 | `studies/git1-double-landing-wave29-rework-1214.md` (this repo, commit `16bcf3d` 2026-12-14T20:43:40Z) | 2026-12-14 | tool | Pass reconstruction cross-check, pair mechanics, [126,226] s bracket, probe readings; cited, not duplicated |
| S5 | `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (commit `021b961` 2026-12-14T19:14:26Z) | 2026-12-14 | tool | Wave-27 per-row ages, pooled bands, carried-constant form, wave-28 reading; cited, not re-pooled |
| S6 | `studies/git12-claimed-to-land-cycle-time-wave22-1214.md` (commit `fcf0b93` 2026-12-14T18:28:48Z) and `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (2026-12-14) | 2026-12-14 | tool | Wave-22 per-row ages, tier discipline, note-lag anchor |
| S7 | `studies/git22-claimed-to-land-cycle-time-wave21-1214.md` (commit `9d7287d` 2026-12-14T18:45:01Z - a wave-29 cohort row itself) | 2026-12-14 | tool | Band bins, day set at 18:14Z (n=222, median 80.2), zone rejection, refill 315 s |
| S8 | `studies/git10-refill-claim-latency-wave29-1214.md` (commit `2d36206` 2026-12-14T21:13:49Z - a wave-29 refill row) | 2026-12-14 | tool | Refill filing stamps tier B (git13/git42/git44), cohort seat list; two relay corrections noted in results |
| S9 | `burst/supervisor.py:102-106` and claim loop NAP_S=60 (read 2026-12-14) | 2026-12-14 | code | Claim instants NIC, the refill-leg debt |
| S10 | Wave-30 facet studies `studies/git15-seat-claim-age-distribution-wave30-1214.md`, `studies/git16-blocked-seat-recovery-wave30-1214.md`, `studies/git17-verdict-cluster-timing-wave30-1214.md`, `studies/git33-fix-landed-recovery-wave30-1214.md` (commits 19:29:38Z/19:43:30-36Z, 2026-12-14) | 2026-12-14 | tool | Wave-numbering cross-check (they study the 18:58:45Z pass, so the 18:43:57-45:20Z pass is wave-29) |
| S11 | `tests/test_fill23_claim_to_land_1210.py` (filed 2026-12-10/11) | 2026-12-11 | method | Tier-D row-id decode encoding |

Dated tally: 11 dated sources (S1-S10 on 2026-12-14, S11 on 2026-12-11), all inside the 60-day tool threshold at the 2026-12-14 reference date; the file itself carries 2026-12-14 dates on 20+ lines.

## CHECK

Brief CHECK: `test -f studies/git22-claimed-to-land-cycle-time-wave29-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave29-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave29-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git22-claimed-to-land-cycle-time-wave29-1214.md` added as row work; the pre-existing harness `opencode.json` edit (present before this row's first edit, seat runtime config) is left untouched, never staged and never committed.

## FILES

studies/git22-claimed-to-land-cycle-time-wave29-1214.md (new, this file only)

## READY line

READY burst/t_26121418563361f354 - branch above; sha and CHECK output on the board note for this row (t_26121418563361f354).