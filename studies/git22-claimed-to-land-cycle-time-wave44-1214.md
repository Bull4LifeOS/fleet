# SL-GOAL study: git22 claimed-to-land cycle time wave44 - a nine-row debt pass at 22:58Z, 1 fast row, median 205.05 min, and every carried constant firing early again

Slug: `git22-claimed-to-land-cycle-time-wave44-1214` · Seat: git22 · Row: `t_2612142312380b352f` (SL-GOAL fill9 cycle460, filed 2026-12-14T23:12:38Z, tier D) · Study date: 2026-12-14 (scan clock 2026-12-15T00:13:48Z, HEAD `6a29207` committer 2026-12-14T19:13:48-05:00, tier M).

FILES: studies/git22-claimed-to-land-cycle-time-wave44-1214.md (new, this file only).

## STUDY note (FIRST-GO, written before the first body line)

- ASKS: the wave-44 cohort - the 9 seats this fill9-cycle460 brief records as emptied with no git landing since BASE (git2, git22, git29, git36, git37, git38, git42, git43, git50; limit100-verified; probe claimed27/todo20/blocked15; doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; zero-open exactly those 9 seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42 cited, never edited; scoped landed >=1869 - all tier B from this row's brief, 2026-12-14) - asks: how long from claim to LANDED did the wave-44 rows take, what is the distribution (not one mean), does the two-band/zone recipe survive, and what did the pass's own refill batch (this row among the nine) measure? Deliverable: this one new file; no code, no other study touched. This seat owns claimed->land cycle time per wave (waves 9, 21, 29 already filed by git22); the other eight cycle460 seats own refill latency (git2), FIX paths (git29, git50), FIX recovery (git36), verdict timing/ordering (git37, git38, git43) and HELP escape (git42) - cited here, never duplicated.
- BEST: reuse-after-audit. The three-clock split (filed tier D / landed-commit tier C / hub window tier B / claim NIC), the -05:00 committer trap, the band bins (A<20, B 20-60, C 60-120, D 120-200, E>=200 min), the zone-cut discipline and the carried-constant test form are owned by `studies/git22-claimed-to-land-cycle-time-wave29-1214.md` (2026-12-14, this seat's predecessor) and `studies/git22-claimed-to-land-cycle-time-wave21-1214.md` (2026-12-14), reused unchanged. Gap owned here: wave-44's brief carries no hub window and no row ids, so the cohort must be identified in git by seat-set match - validated this run against the two neighbouring brief-named passes (wave-43 and wave-46, below), neither of which the wave-29 form had to identify this way.
- DATA: measured this run at scan clock 2026-12-15T00:13:48Z from `git log --first-parent --format=%ct|%cI|%h|%s main` (tier C/M: committer epoch, clone offset -05:00, converted to UTC) joined seat-first with row-id filing decode (tier D: first 12 digits as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py`, 2026-12-10). Wave-44 candidate = exactly 9 commits 2026-12-14T22:58:34Z-22:58:55Z on exactly the brief's 9 seats, one per seat (table below). Claim instants are NIC for the cohort (`burst/supervisor.py:102-106` drops event `at`, re-read this run) - filed->commit is the labelled upper bound on claim->land. Day context = first-parent row commits filed and committed 2026-12-14 (UTC both) recomputed at this scan clock. DECIDED: label the 22:58:34-55Z cluster wave-44 - the seat-set match is exact (9/9, one commit each), the same seat-set method reproduces the brief-named wave-43 seats on the 22:44:21-45:23Z cluster (15/15, `studies/git4-fix-to-landed-wave43-1214.md`, 2026-12-14) and the brief-named wave-46 seats on the 23:28:52-29:23Z cluster (11/11, `studies/git5-claimed-to-land-cycle-time-wave46-1214.md`, 2026-12-14), and the four clusters sit one ~14-min cadence apart - because no hub window for wave-44 exists in this brief and the seat match is the only in-clone carrier.
- PLAN: (1) identify the wave-44 cluster by seat set and validate the identification on wave-43/wave-46; (2) decode the 9 filing stamps and compute board ages, bands, quantiles; (3) run the carried-constant test (60/75/170/201) and the age-blindness test; (4) place the pass against waves 43/45/46 recomputed the same way and the day distribution at this scan clock; (5) measure the refill leg available in-clone (this row's filing lag and censoring); (6) ranked recipe with deciding numbers; (7) limits; (8) checker runs the brief CHECK, the freshness tool and the full suite before close.
- DONE-10/10: file exists; question/method/results/recipe/limits all present; >=5 dated citations; every number carries tier and source; committed diff shows only this studies file (the pre-existing harness `opencode.json` edit, present before this row's first edit, is neither staged nor committed); brief CHECK, freshness exit 0 and full suite green before any claim.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured this run), so the house substitute used by every sibling 1214 study is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

The wave-44 pass emptied the 9 seats this brief was filed to refill (tier B): 9 git commits inside one 21 s window (2026-12-14T22:58:34Z `ab90245` to 22:58:55Z `a57b216`), one per seat (git43, git42, git29, git50, git37, git36, git2, git38, git22), rows filed between 18:43:39Z and 22:11:53Z. **How long from claim to LANDED did those 9 rows take - what is the distribution, not one mean - did a fast (<=60 min) row exist to re-read a zone cut from, and how long did the pass's own refill batch then wait?**

Claim-to-LANDED is not conflatable with filed-to-LANDED: filed <= claimed <= landed, so filed->commit is the measured upper bound whose slack is the claim lag. For the wave-44 cohort that slack is unknown per row (claim instants NIC, `burst/supervisor.py:102-106` `notes_of` drops event `at`; the idle loop bound is NAP_S=60 s, `burst/supervisor.py:33`). No hub LANDED window for wave-44 is carried in this row's brief, so no commit->note bracket is quoted for this cohort - the neighbour brackets below are context, never assigned to wave-44 rows.

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log --first-parent`):

- **Wave identity (tier B+M, DECIDED above):** the brief's 9 zero-open seats matched seat-first against first-parent commits gives exactly one cluster: 2026-12-14T22:58:34Z-22:58:55Z, 9 commits, seats git43/42/29/50/37/36/2/38/22 in commit order. Validation by the same method: the 22:44:21Z-22:45:23Z cluster's seats are exactly wave-43's brief seats (git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48 - `studies/git4-fix-to-landed-wave43-1214.md:34`, hub window 2026-12-14T22:47:40Z-48:12Z), and the 23:28:52Z-23:29:23Z cluster's seats are exactly wave-46's brief seats (git1,5,7,10,17,28,31,32,33,34,44 - `studies/git5-claimed-to-land-cycle-time-wave46-1214.md:28`, hub window 2026-12-14T23:31:55Z-23:32:20Z). The intervening 23:13:45Z-23:14:46Z cluster (12 commits) is wave-45 by the same cadence inference, tier M-inferred, context only. Note the wave-46 study's own freeze searched the hub window (23:31:55-32:20Z) and found no commits there - the git cluster lands ~3 min before the hub notes, which is why this study keys on seat set + git cluster, never on the hub window.
- **Wave-44 cohort (primary, n=9 rows / 9 seats):** the 9 commits above, one per row: `ab90245` git43, `76d44b7` git42, `320f550` git29, `f58f86b` git50, `4a7237b` git37, `510d8fe` git36, `fe25e2b` git2, `c6df5cc` git38, `a57b216` git22. Every brief seat has exactly one commit; the previous row commit is 22:45:23Z and the next is 23:13:45Z, so the window is commit-complete.
- **Comparison cohorts (recomputed this run, same method):** wave-43 git cluster (n=15, 22:44:21Z-22:45:23Z) and wave-46 git cluster (n=11, 23:28:52Z-23:29:23Z); wave-45 inferred cluster (n=12, 23:13:45Z-23:14:46Z) as context. Published evening cohorts waves 21/22/27/29 are cited as published summaries from `studies/git22-claimed-to-land-cycle-time-wave29-1214.md:62-69` (2026-12-14), never pooled with the recomputed clusters.
- **Day context set:** first-parent row commits with a decodable row id, filed and committed on 2026-12-14 (UTC both), prefixes SL-GOAL/SL-X/SL-PLAN (the wave-21 definition), recomputed at this scan clock; the all-prefix variant is stated beside it. Rows filed before 2026-12-14 and landed on it are outside both sets and neither set is a board census.
- **Refill batch (n=9 rows, this row among them):** the nine fill9-cycle460 rows allocated to the probed seats. Only this row's id is in-clone (`t_2612142312380b352f`, filed 2026-12-14T23:12:38Z, tier D); no cycle460 commit exists in `git log --all` at this scan clock, so the other eight refill legs are NIC here.
- **Excluded:** the blocked-15 HELP originals (cited as boundary, never edited), the eight unlanded refill rows (cycles censored, unscanned here), and `studies/git11-claimed-to-land-cycle-time-wave43-1214.md`'s earlier hub window (2026-12-14T17:15:44Z-17:16:22Z) - superseded for identification purposes by git4's wave-43 brief window above; the discrepancy is stated in Limits, not hidden.

Time fields (tiers fixed before results):

| Field | Tier | How read | Note |
|---|---|---|---|
| Filed | D | row-id `t_YYMMDDHHMMSS...` -> UTC second | exact; encoding `tests/test_fill23_claim_to_land_1210.py` (2026-12-10) |
| Landed-commit | C | git committer epoch -> UTC | clone offset -05:00; unconverted reads are 5 h wrong |
| Hub LANDED window | B | brief carries none for wave-44 | neighbour brackets quoted as context only |
| Claim instant | NIC (9/9 cohort) | `burst/supervisor.py:102-106` drops event `at` | one proxy: this row's worktree `.git` mtime 2026-12-15T00:24:12Z (tier M, caveated in Limits) |

Bands (fixed before results, the wave-21/29 bins): A <20, B 20-60, C 60-120, D 120-200, E >=200 min on board age = landed-commit - filed. Fast/slow cut 60 min; zone = empty interval between a pass's fast max and slow min; carried constants = every re-route number a prior wave published (60, 75, 170, 201 min), each tested against the cohort's own ages with the early-fire window it would have opened. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')` on the recomputed per-row values.

## Results

### Per-row table (wave-44 cohort, n=9, board age = commit - filed, tiers D/C)

| # | Seat | Row id | Filed (D, UTC) | Landed commit (C, sha) | Board age (min) | Band |
|---:|---|---|---|---|---:|---|
| 1 | git43 | t_261214201152e2fc7c | 20:11:52 | 22:58:34 `ab90245` | 166.70 (10002 s) | D |
| 2 | git42 | t_261214185634a2649a | 18:56:34 | 22:58:36 `76d44b7` | 242.03 (14522 s) | E |
| 3 | git29 | t_2612141933353ecb27 | 19:33:35 | 22:58:38 `320f550` | 205.05 (12303 s) | E |
| 4 | git50 | t_2612141843450a7883 | 18:43:45 | 22:58:40 `f58f86b` | 254.92 (15295 s) | E |
| 5 | git37 | t_261214184339f200a1 | 18:43:39 | 22:58:42 `4a7237b` | 255.05 (15303 s) | E |
| 6 | git36 | t_261214215146076a12 | 21:51:46 | 22:58:44 `510d8fe` | 66.97 (4018 s) | C |
| 7 | git2 | t_2612142121409a366f | 21:21:40 | 22:58:47 `fe25e2b` | 97.12 (5827 s) | C |
| 8 | git38 | t_261214221153bbac95 | 22:11:53 | 22:58:52 `c6df5cc` | 46.98 (2819 s) | B |
| 9 | git22 | t_26121418563361f354 | 18:56:33 | 22:58:55 `a57b216` | 242.37 (14542 s) | E |

Derived, n=9: median 205.05 min (12303 s), mean 175.24, min 46.98, max 255.05, p25 82.04, p75 248.64 (exclusive quantiles). Band counts: A 0, B 1, C 2, D 1, E 5 - **1/9 fast (<=60 min), 8/9 slow**. Interior gaps (sorted ages 46.98 / 66.97 / 97.12 / 166.70 / 205.05 / 242.03 / 242.37 / 254.92 / 255.05): 19.98, 30.15, 69.58, 38.35, 36.98, 0.33, 12.55, 0.13 min; widest interior gap 69.58 min (between git2 97.12 and git43 166.70). The two oldest rows (git37 255.05, git50 254.92, filed 6 s apart at 18:43:39Z/18:43:45Z, landed 2 s apart) and git43's D-band 166.70 sit above the gap; the single fast row is git38 (46.98, filed 22:11:53Z, the cohort's youngest filing). Unlike wave-29 (0/6 fast), wave-44 does contain a fast row, so a zone exists on paper: fast max 46.98, slow min 66.97 (git36), zone width 19.98 min.

### Distribution: wave-44 against the neighbouring passes (all recomputed this run)

| Cohort (2026-12-14) | n | Min (min) | p25 | Median | p75 | Max | Mean | Fast rows (<=60) | Bands A/B/C/D/E |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Wave-43 git cluster 22:44:21-45:23Z | 15 | 53.23 | 83.02 | 173.15 | 240.92 | 273.40 | 163.29 | 1/15 | 0/1/5/4/5 |
| **Wave-44 git cluster 22:58:34-55Z (this study)** | **9** | **46.98** | **82.04** | **205.05** | **248.64** | **255.05** | **175.24** | **1/9** | **0/1/2/1/5** |
| Wave-45 git cluster 23:13:45-14:46Z (inferred, context) | 12 | 20.47 | 205.57 | 212.97 | 267.10 | 292.88 | 213.81 | 1/12 | 0/1/0/1/10 |
| Wave-46 git cluster 23:28:52-29:23Z | 11 | 35.42 | 67.47 | 97.28 | 235.65 | 272.75 | 139.85 | 2/11 | 0/2/4/1/4 |
| Pool waves 43+44+46 (recomputed clusters) | 35 | 35.42 | 82.87 | 173.15 | 240.92 | 273.40 | 159.00 | 4/35 | - |
| Published evening pool waves 21+22+27+29 (cited, `studies/git22-...-wave29-1214.md:68`, 2026-12-14) | 21 | 97.75 | - | 230.93 | - | 390.65 | 244.74 | 0/21 | - |

Wave-44's median (205.05) is the second-highest of the four recomputed late passes (wave-45 inferred 212.97 is higher) and above wave-43's 173.15 by +31.90 min; its max (255.05) does not break wave-29's 390.65 record (2026-12-14). Fast rows stay rare across the late evening: 1/15, 1/9, 1/12, 2/11 - 5/47 across the four clusters - against the day set's 26.5% at <=60 min below.

### Pass shape (tier M) and the day at this scan clock

| Measure | Wave-44 (this run) |
|---|---|
| Commit window | 22:58:34Z-22:58:55Z (21 s), n=9 |
| Inter-commit gaps (s, ordered) | 2, 2, 2, 2, 2, 3, 5, 3 (median 2) |
| Hub LANDED window (tier B) | NIC in this brief - no bracket claimed for wave-44 |
| Neighbour brackets (context only) | wave-43 hub 22:47:40-48:12Z vs git 22:44:21-45:23Z = [137, 231] s; wave-46 hub 23:31:55-32:20Z vs git 23:28:52-29:23Z = [152, 208] s |
| Sweep cadence | wave-43 close 22:45:23Z -> wave-44 open 22:58:34Z: 13.18 min; wave-44 close -> wave-45 open 23:13:45Z: 14.83 min; wave-45 close -> wave-46 open 23:28:52Z: 14.10 min |
| Age-blindness | commit order is not filing order: Spearman commit-rank vs filing-rank rho = +0.217 (n=9) |

| Day set (filed + committed 2026-12-14) | n | Min | p25 | Median | p75 | Max | Share <=60 min | Bands A/B/C/D/E |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Wave-21 definition, scan 2026-12-14T22:34:44Z (cited, `studies/git22-...-wave29-1214.md:87`) | 273 | 19.27 | 53.06 | 97.12 | 187.16 | 600.27 | 28.9% | 4/75/84/51/59 |
| Wave-21 definition, this scan 2026-12-15T00:13:48Z | 339 | 19.27 | 54.68 | 107.20 | 200.87 | 600.27 | 26.5% | 4/86/99/64/86 |
| All prefixes, this scan 2026-12-15T00:13:48Z | 366 | 19.27 | 53.27 | 97.83 | 197.88 | 600.27 | 27.9% | 4/98/107/68/89 |

The same-definition day set drifted +10.08 min slow at the median between the two scans (97.12 -> 107.20) as the late passes landed; the <=60 min share fell 28.9% -> 26.5%. Wave-44's placement: median 205.05 = 1.9x the day median (107.20), and 5/9 rows inside the day's slowest band E (>=200 min). Day max unchanged at 600.27 min (`158c30f`, git45, filed 2026-12-14T09:58:15Z, landed 19:58:31Z).

### Predictors (wave-44 cohort; tests fixed before results)

| Test | Result | Reading |
|---|---|---|
| Filing batch vs board age | Spearman filing-rank vs age-rank rho = -1.00 (n=9) | An identity, not a predictor: all 9 landed inside 21 s, so board age is the filing stamp re-expressed. |
| Land position (rank of 9 in the 21 s pass) | rho = +0.217 vs filing order | The pass is age-blind at this n: position inside the sweep carries no claim information (wave-29's rho was -0.086; neither is distinguishable from no ordering). |
| Seat identity | no repeats (9 seats, 1 row each) | Seat adds nothing to cycle time beyond the debt sweep; the fast row (git38) is the youngest filing, not a seat trait. |
| Fast/slow zone | (46.98, 66.97), width 19.98 min, but fast n=1 | A zone exists where wave-29 had none - but it rests on a single fast row. Candidate only; not adopted until a second fast row confirms an edge (ranked rule 1). |

### The carried-constant test (four numbers, and the early-fire window each would have opened)

| Carried constant | Source (dated) | Fires on | Earliest early-fire before land | Those rows' fate |
|---|---|---|---|---|
| 60-min slow cut | git5 wave-6, 2026-12-14 | 8/9 | +6.97 min (git36, 66.97) | all 8 landed (commit on main) |
| 75-min pooled mid-zone | git11 wave-8, 2026-12-14 | 7/9 | +22.12 min (git2, 97.12) | all 7 landed |
| 170-min re-route floor | git5 wave-6 rule 1, 2026-12-14 | 5/9 | +35.05 min (git29, 205.05) | all 5 landed |
| 201-min re-route threshold | git11 wave-8 F5, 2026-12-14 | 5/9 | **+4.05 min (git29, 205.05)** | all 5 landed |

This is the eighth independent falsification of a carried constant by this facet's cohorts (wave-29 counted seven, `studies/git22-claimed-to-land-cycle-time-wave29-1214.md:110`, 2026-12-14; the recomputed wave-43 cluster adds a ninth data point on the same constants - 60 fires 14/15 at +22.87 min earliest, 201 fires 5/15 at +39.68 - counted as corroboration, not a separate falsification). The 201-min threshold's +4.05 min early-fire on git29 (205.05) is within 0.10 min of wave-29's tightest-ever +4.15 min (git22's own predecessor row): a leader re-routing on 201 would have pulled git29's fix-to-landed study off its seat 4 minutes before it landed. With claim stamps NIC, a rule firing on an unverifiable upper bound cannot even claim it fired on the true cycle.

### The refill legs (tier D/B measured x1, NIC x8)

| Leg | Value | Carriers |
|---|---|---|
| Wave-44 commit close -> this row's filing | 823 s (close 22:58:55Z -> filed 23:12:38Z, tier D); 844 s from commit open | row-id decode `t_2612142312380b352f` + git cluster close |
| Sibling refill row ids (git2,29,36,37,38,42,43,50) | NIC in-clone: no cycle460 or wave44 commit in `git log --all` at scan clock 2026-12-15T00:13:48Z | git, this run |
| This row's censoring | 61.17 min at HEAD scan clock; 71.57 min at worktree `.git` mtime 2026-12-15T00:24:12Z (proxy only, see Limits) | tier D/M, this run |
| Next pass after filing | wave-45 git cluster opens 23:13:45Z, 67 s after this row's filing - 0/9 cycle460 rows are in it (no cycle460 commits exist in-clone) | window-bounded `git log`, this run |

The refill filing lag (823 s after commit close) sits inside one sweep cadence (13.18-14.83 min, table above) and is longer than wave-29's refill filings (525-598 s after its hub window closed, `studies/git22-...-wave29-1214.md:116`, 2026-12-14) - but the hub close for wave-44 is NIC, so the two lags are not measured from the same anchor and are not pooled.

## Findings

F1. **Wave-44 is a nine-row debt pass with one fast row: median 205.05 min, 1/9 fast, 5/9 in band E.** The fast row is the youngest filing (git38, filed 22:11:53Z, 46.98 min); the two oldest (git37 255.05, git50 254.92, filed 18:43:39Z/18:43:45Z) land 2 s apart at the top. Against wave-43 (median 173.15, 1/15 fast) the pass ran +31.90 min slower at the median; against wave-46 (97.28, 2/11) it is the deep-debt end of the late evening. Wave-29's record max (390.65) stands.

F2. **A zone exists on paper for the first time since wave-27, but it is a single-point zone.** Fast max 46.98 (git38 only), slow min 66.97 (git36), width 19.98 min. Wave-29 had no fast row and no zone; wave-44's zone rests on n_fast=1, so treating 46.98-66.97 as a re-read cut would be carrying a one-row edge - the recipe below reads it as a candidate to confirm, not a cut to fire on.

F3. **Every carried constant fires early again, twice at the razor's edge.** 60 fires 8/9 (+6.97 min at best), 75 fires 7/9 (+22.12), 170 fires 5/9 (+35.05), 201 fires 5/9 (+4.05 on git29, within 0.10 min of the all-time tightest +4.15). All fired rows landed. Eighth falsification of the carried-constant form by this facet; the numbers keep landing within minutes of the thresholds, which is exactly the misclassification a standing threshold buys.

F4. **Inside a 21 s pass, board age is the filing stamp re-expressed (rho = -1.00) and commit order is age-blind (rho = +0.217, n=9).** Neither forecasts a wait. What distinguishes wave-44 is debt depth (filings span 18:43:39Z-22:11:53Z, seven fill cycles cycle434/435/438/442/449/452/454 by subject), not any row property - the same reading as waves 27/29, now on a cohort identified without a hub window.

F5. **The late-evening pass sequence is one cadence (~14 min) with a persistent slow majority.** Clusters at 22:44Z (15), 22:58Z (9), 23:13Z (12, inferred wave-45), 23:28Z (11) - fast shares 1/15, 1/9, 1/12, 2/11 (5/47 pooled) against a day share of 26.5% <=60 min. The surge is the day's old debt clearing in sweeps, not fresh work: at the 00:13:48Z scan the day median itself had drifted 97.12 -> 107.20 min since the 22:34:44Z scan (n=273 -> 339).

F6. **The wave-44 refill batch is filed but its legs are unmeasurable in-clone - the zero-open probe is a filing, not a dispatch.** This row filed 823 s after the wave-44 commit close and 67 s before the next pass opened, yet 0/9 cycle460 rows appear in any commit at the scan clock and 8/9 refill row ids are NIC here. Whether the other eight were claimed promptly cannot be read from git; per-row claim order stays NIC until the hub exports the claim instant (`burst/supervisor.py:102-106`).

F7. **The cohort count (9 landed) is not the cycle.** The same 21 s window that reads as 9 successes carries 46.98-255.05 min of board age with 5 rows in the slowest band - the C14 failure this kit stops, priced once more: a count without the band turns a deep-debt sweep into a green tick.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read a wave pass's cycle by band, never by the cohort median or a carried constant: publish n, min, median, max, band counts and the fast count at sweep close; classify against the previous pass's bands; when a pass contains both a fast and a slow row, quote its zone as a candidate cut only - adopt a re-read cut only after a second pass confirms an edge with >=2 fast rows; re-route only after the pass's hub window plus the commit->note lag closes with no landing.** First executable step: the wave-44 note carries 1/9 fast, median 205.05, max 255.05, candidate zone (46.98, 66.97) unadopted, no hub window in the brief - and no re-route was issuable on the measured evidence. | 1/9 fast (zone is single-point); median 205.05 = 1.9x day median 107.20 (n=339, this scan); constants fire +4.05 to +35.05 min early at their tightest; all fired rows landed. |
| 2 | **Identify a wave pass in git by seat set + tight commit cluster, never by subject name or hub window: the git cluster precedes the hub notes by ~2-3 min (wave-46: git 23:28:52-29:23Z vs hub 23:31:55-32:20Z) and its subjects name older waves.** | Seat-set match 9/9 (wave-44), 15/15 (wave-43 vs git4's brief seats), 11/11 (wave-46 vs git5's brief seats), all 2026-12-14; cadence 13.18/14.83/14.10 min between the four clusters. |
| 3 | **Treat a zero-open probe as a queue claim, not a dispatch promise: measure the refill batch's own legs (filing lag from commit close, landed board ages once they exist, and at least one claim instant) before believing a seat is free; export the claim instant on the start event so the leg stops being NIC.** | Refill filing 823 s after commit close; 0/8 sibling refill row ids in-clone at scan; this row censored at 61.17 min (HEAD clock). Debt: `burst/supervisor.py:102-106` drops event `at`. |
| 4 | **Quote the day distribution at its scan clock, and re-state it when a later study scans later: the day median moved 97.12 -> 107.20 min between the 22:34:44Z (n=273) and 00:13:48Z (n=339) scans on the same-definition set.** | <=60 min share 28.9% -> 26.5%; day max 600.27 min unchanged (`158c30f`, 2026-12-14). |
| 5 (REJECTED) | **Re-route on the 60/75/170/201-min constants (or on seat identity, or on land position inside the pass) as a standing rule.** | Fires 5/9-8/9 with tightest early-fires +4.05/+6.97 min on rows that then landed; land-position rho +0.217 (n=9) and one row per seat leave nothing for seat/position to predict; eighth falsification. |

Winner: rule 1. It is the only rule that stays discriminating when the pass's rows barely discriminate (1 fast row), it needs no hub data beyond the filing stamp already encoded in the row id, and its confirmation condition (>=2 fast rows) is checkable at the next sweep, ~14 min later. Rule 2 makes the cohort identifiable at all when the brief carries no window; rules 3-4 instrument and sequence it; rule 5 fails on this cohort's own numbers.

Measurable check for the follow-up row: at the next pass reusing this identification (seat set + cluster), that pass's fast count, zone and median are re-read from it (not carried); the wave-44 candidate zone (46.98, 66.97) is adopted only if a second pass puts >=2 fast rows below 46.98 and its slow min above 66.97, and the wave-29 record max (390.65, 2026-12-14) is either broken with its row id or stands with the pass that stands.

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC for 9/9 cohort rows** (`burst/supervisor.py:102-106` drops event `at`, re-read this run); 46.98-255.05 min are upper bounds on claimed->landed. Only git38's fast classification is robust to any claim dwell (its upper bound 46.98 is already <=60); every other row's point value, and git36's slow classification (66.97, margin 6.97 min over the cut), would move by the unknown claim lag. No per-row claimed->landed is claimed anywhere in this file.
- **Wave identity is an inference, labelled DECIDED.** This brief carries no hub window and no cohort row ids for wave-44; the 22:58:34-55Z cluster is identified by exact seat-set match to the brief's zero-open list, validated by the same method on wave-43 (15/15 vs `studies/git4-fix-to-landed-wave43-1214.md`, hub 2026-12-14T22:47:40Z-48:12Z) and wave-46 (11/11 vs `studies/git5-claimed-to-land-cycle-time-wave46-1214.md`, hub 2026-12-14T23:31:55Z-23:32:20Z). If the hub's wave-44 window later surfaces with different seats, the seat-match reading stands as the git-side pass and the hub join is unscanned here. The 23:13:45Z cluster labelled wave-45 is the same inference one cadence later, context only, never pooled into any wave-44 number.
- **Landing times are git commits, not LANDED notes.** No commit->note bracket is quoted for wave-44 (hub window NIC in this brief); the [137, 231] s and [152, 208] s neighbour brackets are context, not wave-44 measurements.
- **Discrepancy flagged, not adjudicated:** `studies/git11-claimed-to-land-cycle-time-wave43-1214.md` (2026-12-14) quotes a wave-43 hub window of 17:15:44-17:16:22Z and reports no wave-43 data at its freeze, while git4's wave-43 study (same date) quotes 22:47:40-48:12Z with the 15 seats that match the 22:44Z git cluster recomputed here. This file uses git4's window/seats for the identification validation and recomputes wave-43 ages from git; git11's window is cited as superseded-by-recompute, not silently dropped.
- **The refill batch is mostly unmeasured.** Eight of nine cycle460 row ids are NIC in-clone; their filing stamps, claim instants and cycles are unscanned. This row's worktree `.git` mtime (2026-12-15T00:24:12Z, 71.57 min after filing) is a creation proxy, not a hub claim stamp - it is quoted only as a censoring bound beside the HEAD-clock censoring (61.17 min), never as a claimed->landed leg.
- **Unscanned scope:** per-row hub READY/FIX/LANDED seconds for wave-44 (no board export in-clone); the eight sibling cycle460 studies' facets (git2 refill latency, git29/git50 FIX paths, git36 FIX recovery, git37/git38/git43 verdict timing/ordering, git42 HELP escape - all in flight at scan, cited by allocation, none pooled); non-git seats and later re-claims per seat; landings after the scan clock (HEAD `6a29207`, 2026-12-15T00:13:48Z). The day sets are not board censuses (filed-and-committed-on-2026-12-14 rows only).
- **Single evening, four clusters.** All band edges, the 19.98-min candidate zone and the 255.05 max are this cohort's observation at 2026-12-15T00:13:48Z; the filing-cohort/debt reading must be re-read per sweep, never carried as constant.
- **Sibling overlap, bounded:** git2 owns wave-44 refill-claim latency; git29/git50 FIX->READY->LANDED paths; git36 FIX->LANDED recovery; git37 verdict-cluster timing; git38/git43 verdict ordering; git42 HELP escape; git11/git12/git5 prior claimed-to-land waves; git4 wave-43 FIX paths; git1/git10 wave-43 rework/HELP - cited here, never re-pooled or duplicated. Their dated parts supersede this file's quotes when they land.
- This fill's own row (cycle460, filed 2026-12-14T23:12:38Z) is the refill batch measured in the legs table, not part of the wave-44 cohort; its cycle is censored at 61.17+ min (HEAD clock) and belongs to a future wave.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612142312380b352f` (fill9 cycle460): seats git2,22,29,36,37,38,42,43,50 emptied, no git landing since BASE, limit100-verified; probe claimed27/todo20/blocked15; doubles git1,3,4,8,9,10,11,13,14,16,19,21,24,27,34,40; zero-open the 9 seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1869 | 2026-12-14 | tool | Refill seat set, probe, allocation; wave-44 identification key |
| S2 | `git log --first-parent --format=%ct\|%cI\|%h\|%s main` (this checkout, recomputed this run): wave-44 cluster `ab90245` 22:58:34Z … `a57b216` 22:58:55Z (-05:00 converted); wave-43 cluster 22:44:21-45:23Z; wave-45 cluster 23:13:45-14:46Z; wave-46 cluster 23:28:52-29:23Z; HEAD `6a29207` 2026-12-15T00:13:48Z | 2026-12-15 | tool | Cohort instants, board ages, day set, pass shape, refill absence |
| S3 | Row-id filing decodes (tier D) for the 9 cohort ids, the 15 wave-43 cluster ids, the 11 wave-46 cluster ids and this row `t_2612142312380b352f` (filed 2026-12-14T23:12:38Z); this row's worktree `.git` mtime 2026-12-15T00:24:12Z | 2026-12-14 | tool | Filing bands, refill lag, censoring proxy |
| S4 | `studies/git22-claimed-to-land-cycle-time-wave29-1214.md` (this seat, commit `a57b216` 2026-12-14T22:58:55Z - itself a wave-44 cohort row) | 2026-12-14 | tool | Bands, tiers, carried-constant form (seven falsifications), day set at 22:34:44Z (n=273, median 97.12), evening pool 0/21 fast |
| S5 | `studies/git4-fix-to-landed-wave43-1214.md` (commit `965de41` 2026-12-14T23:58:51Z) | 2026-12-14 | tool | Wave-43 seat set + hub window 22:47:40-48:12Z used to validate seat-set identification |
| S6 | `studies/git5-claimed-to-land-cycle-time-wave46-1214.md` (commit `474225f` 2026-12-15T00:13:39Z) | 2026-12-14 | tool | Wave-46 seat set + hub window 23:31:55-32:20Z; commit-cluster-precedes-hub trap |
| S7 | `studies/git11-claimed-to-land-cycle-time-wave43-1214.md` (commit `4da38c0` 2026-12-14T23:58:42Z) | 2026-12-14 | tool | Earlier wave-43 window 17:15:44-16:22Z - discrepancy flagged in Limits |
| S8 | `studies/git22-claimed-to-land-cycle-time-wave21-1214.md` (2026-12-14) and `burst/supervisor.py:33,102-106` (NAP_S=60; `notes_of` drops event `at`, re-read 2026-12-14) | 2026-12-14 | method/code | Band bins, day-set definition, claim-instant NIC debt |
| S9 | `tests/test_fill23_claim_to_land_1210.py` (filed 2026-12-10/11) | 2026-12-11 | method | Tier-D row-id decode encoding |
| S10 | Sibling cycle460 allocation in this row's brief (git2 refill-claim-latency-wave44, git29 fix-to-landed-wave44, git36 fix-landed-recovery-wave44, git37 verdict-cluster-timing-wave44, git38 verdict-wave44-ordering, git42 help-escape-resolution-rate-wave44, git43 verdict-wave44b-ordering, git50 fix-to-landed-wave44b) | 2026-12-14 | tool | Sibling-overlap boundary, cited not duplicated |

Dated tally: 10 dated sources (S1, S3-S10 on 2026-12-14, S2 scan clock 2026-12-15, S9 method 2026-12-11), all inside the 60-day tool threshold at the 2026-12-14 reference date; the file itself carries 2026-12-14 dates on 20+ lines.

## CHECK

Brief CHECK: `test -f studies/git22-claimed-to-land-cycle-time-wave44-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave44-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave44-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` added as row work; the pre-existing harness `opencode.json` edit (present before this row's first edit, seat runtime config) is left untouched, never staged and never committed.

## FILES

studies/git22-claimed-to-land-cycle-time-wave44-1214.md (new, this file only)

## READY line

READY burst/t_2612142312380b352f - branch above; sha and CHECK output on the board note for this row (t_2612142312380b352f).
