# SL-GOAL study: git37 claimed-to-land cycle time wave28 - the second one-band pass, a 375.22-minute record, and the no-land zone that was only a pool artifact

Slug: `git37-claimed-to-land-cycle-time-wave28-1214` · Seat: git37 · Row: t_261214184339f200a1 (SL-GOAL fill8 cycle434) · Wave-28 cohort: rows t_261214162600f57636 (git25), t_26121414223901a1cf (git35), t_261214142244e54f2e (git48), t_261214141100335d2d (git40), t_261214141059608313 (git39), t_261214132047922b22 (git31), t_2612141311176c78d6 (git37), t_261214121402f077e5 (git50)

Study date: 2026-12-14.

FILES: studies/git37-claimed-to-land-cycle-time-wave28-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line)

- ASKS: one dated-source study answering, for the wave-28 cohort the brief records as the eight seats emptied with no git landing since BASE (git25,31,35,37,39,40,48,50; verified limit100 at probe): what did claim-to-LANDED actually measure on those rows, what is the distribution (not one number), does the fast band and the no-land zone survive a second consecutive one-band pass, which carried constant survives contact with this cohort, and which rule sizes a wave row's cycle when the claim clock is still not in clone. Deliverable is one new file `studies/git37-claimed-to-land-cycle-time-wave28-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time per wave: wave-11 and now wave-28; git31 owns verdict cluster timing on the same pass (landed, cited, cross-checked, never pooled); git25/git35/git39/git40/git48/git50 own the other wave-28 facets - none of those are duplicated here.
- BEST: reuse-after-audit. The three-clock split (filed D / landed-commit M / hub B) and the -05:00 committer trap are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (2026-12-14); the per-pass zone cut and "never carry a cut" by `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:154-160` (2026-12-14) and this seat's `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:135,145` (2026-12-14); the 60-min cut and the 170-min floor by `studies/git5-claimed-to-land-cycle-time-wave6-1214.md:40,127` (2026-12-14); the claim-instant NIC debt and the `notes_of` drop by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), re-verified in-clone this run. Gap owned here: wave-28 is the second consecutive all-slow pass, it carries the cohort record (375.22 min), and it is the first wave in this family whose brief relays **no hub window** - so the cycle can only be read as an upper bound with no note anchor at all.
- DATA: measured 2026-12-14 in this worktree at HEAD `606b1c16` (committer 2026-12-14T16:29:23-05:00 = 21:29:23Z) with stdlib `datetime`/`statistics` over `git log --first-parent --format=%h|%cI|%s` (every figure recomputed this run). The wave-28 pass = first-parent positions 53-68: 16 board-row landings 18:28:38Z-18:29:30Z, 0 merges since 12Z, author == committer "B4L Fleet" 16/16, no Feed or non-row commit inside the span. Filed stamps are row-id decodes (tier D, chars 2-13 YYMMDDHHMMSS UTC); landing instants are the squash commits' committer times converted to UTC (tier M; the clone's offset is -05:00, so an unconverted reading is 5 h wrong). Pool: every one of the 89 per-row ages in the fourteen measured waves (6,7,8,9,11,12,13,15,16,21,22,25,27,28) re-derived this run from its landing squash in the first-parent log and compared with its owner study's published value. Claim instants are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` keeps `by` and `note` and drops event `at`, verified at lines 102-106 this run), so filed->commit is the measured upper bound on claim->landed. Brief facts (tier B, probe ~18:43Z): claimed20/todo26/blocked13, doubles git1,2,9,10,13,14,16,19,21,24,27,41,42, zero-open on the eight, limit100-verified, scoped landed >=1786. No wave-28 hub window is relayed by this brief, so per-row hub seconds are NIC for 16/16.
- PLAN: (1) reproduce the wave-28 pass from the UTC-normalized first-parent log and prove contiguity, no merges, and that each of the eight brief seats' last landing sits in it (post-pass seat scan); (2) decode the eight filing stamps and compute board ages; (3) tabulate the pass (n=16) with the boundary set separated; (4) recompute the distribution for cohort E, the pass and the boundary set; (5) rekey the 89-row pool row-for-row and verify it against every owner study's published value; (6) test the empty-zone and fast-band claims against the full pool; (7) run the carried-constant test (60/75/170/201) with the early-fire window each would have opened; (8) test land order vs age; (9) ranked recipe with deciding numbers; (10) limits stated; (11) checker sub-agent runs the brief CHECK, the freshness check and the full suite; (12) commit only this file by explicit path.
- DONE-10/10: file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and measured timestamps; results carry n + medians/rates per table; every pooled age traces to a landing squash resolved in-clone this run; `git status` shows only this study file; full suite green with the pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`ls tools/` lists only `study_freshness_check.py`, corroborated at `studies/git49-verdict-cluster-timing-wave27-1214.md:19`, 2026-12-14), so the house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

The wave-28 pass emptied eight seats at once - git25, git31, git35, git37, git39, git40, git48, git50, all landing inside a 52 s window at 2026-12-14T18:28:38Z-18:29:30Z on the git clock, with this brief's probe at ~18:43Z recording zero-open on those eight (limit100-verified) and no git landing for any of them since the pass (verified this run: 0 of 8 appear in the 52 first-parent commits newer than the pass). **What did those eight rows' claim-to-LANDED cycle actually measure - 123.18 to 375.22 min from filing to commit, every one of them above the 60-min slow cut - and which rule still sizes a wave row's cycle when the pass is one-band for the second consecutive wave, the "no-land zone" no longer holds under a wider pool, the cohort maximum breaks the record a second wave running, and the hub window that anchored every prior cohort's note leg is not relayed at all?**

Claim-to-LANDED is not conflatable with filed-to-LANDED. Claim instants are NIC in this clone (`burst/supervisor.py:102-106`, verified this run), and filed <= claimed <= landed, so filed->commit is the measured upper bound on claim->landed; the filing-to-claim lag is bounded by one agent loop (`NAP_S = 60` s idle, up to one full row busy, `burst/supervisor.py:33`) and is small next to a 375-min cycle, but with no hub window relayed for wave-28 it cannot even be bracketed against a note anchor this wave.

## Method

Row sets (all times UTC, recomputed this run from `TZ=UTC git log --first-parent` at HEAD `606b1c16`):

- **Wave-28 cohort E (primary, n=8):** the eight study-row landings on the brief's emptied seats inside the pass - `4f5bc34` (git25, t_261214162600f57636), `beb2b85` (git35, t_26121414223901a1cf), `6c2254c` (git48, t_261214142244e54f2e), `ecca11e` (git40, t_261214141100335d2d), `3e755ce` (git39, t_261214141059608313), `c84ab13` (git31, t_261214132047922b22), `7786e4f` (git37, t_2612141311176c78d6), `7835cc3` (git50, t_261214121402f077e5) - exactly the brief's eight seats, exactly its "no git landing since BASE" (post-pass seat scan: 0/8 in the newer commits), a git+brief reconstruction, not a hub join.
- **Pass cohort A (context, n=16):** cohort E plus the eight boundary rows that share the pass - `51fb1f8` (git2, SL-PLAN round 52, t_2612141222537eb7cb), `74b0814` (git4, seat-wave13-pace), `9d63638` (git21, help-escape-resolution-rate-wave21), `fcf0b93` (git12, claimed-to-land-cycle-time-wave22), `8785635` (git17, verdict-cluster-timing-wave7), `edd74de` (git15, seat-claim-age-distribution-wave23), `d0e3856` (git8, double-landing-wave7-rework), `2c82f97` (git16, blocked-seat-recovery-wave24). The pass is one contiguous run (first-parent positions 53-68, gaps 3,2,3,2,5,6,4,3,2,3,2,2,9,3,3 s; span 52.0 s), with no merge, Feed or non-row commit inside and author == committer on all 16. Cohort A's row set and card reproduce the sibling study `studies/git31-verdict-cluster-timing-wave28-1214.md` (2026-12-14) row for row - its table is the cross-check, not the source.
- **Pool (n=89, per-row rekey):** every board age published by the cycle-time family's wave studies - wave-6 n=13 (`studies/git5-claimed-to-land-cycle-time-wave6-1214.md`), wave-7 n=15 (`git12-...wave7`), wave-8 n=8 (`git11-...wave8`), wave-9 n=6 (`git22-...wave9`), wave-11 n=3 (this seat's `git37-...wave11`), wave-12 n=7 (`git39-...wave15`, its Table 3 - the first cycle-time reading of that cohort, `git11`'s wave-12 had found its commits absent), wave-13 n=4 (`git7-...wave13`), wave-15 n=3 (`git39-...wave15`), wave-16 n=6 (`git11-...wave16`), wave-21 n=3 (`git22-...wave21`), wave-22 n=4 (`git12-...wave22`), wave-25 n=1 (`git6-...wave25`), wave-27 n=8 (`git11-...wave27`) and this study's cohort E n=8 - each row's landing squash resolved in the first-parent log this run and its age recomputed from the squash's committer time minus the row-id filed stamp. 89/89 resolved; 85 rows reproduce the published value to <=0.01 min and 4 differ by <=0.05 min (published tables round to 0.1 min: wave-6 25.05->25.1, 24.55->24.6; wave-9 53.65->53.7; wave-21 345.25->345.2). The wave-27 cohort recomputes min 97.75 / p25 167.81 / median 251.90 / p75 345.05 / max 359.50 / mean 248.53 against `git11`'s published 97.75 / 167.82 / 251.90 / 345.05 / 359.50 / 248.53 - the same <=0.01 exclusive-quantile rounding it reported for wave-16.
- **Excluded:** the day's other 310 board-row commits (only the fourteen study-wave cohorts are pooled); the blocked-13 rows (git1,2,9,10,13,14,16,19,21,24,27,40,42 as the brief quotes - cited as context, never edited); and this row itself (filed 18:43:39Z, unlanded at writing; its cycle belongs to a future wave).

Time fields and their tiers (git4's mapping, kept):

- **Filed (tier D):** row-id decode, chars 2-13 as YYMMDDHHMMSS UTC. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier M):** the landing squash's committer time, `-05:00` converted to UTC. The wave-28 pass reads 13:28:38-13:29:30 unconverted; converted it is 18:28:38-29:30Z.
- **Hub landing window (tier B/NIC):** relayed by briefs for waves 6-27; **not relayed for wave-28** - the first cohort in this family with no hub bracket. Per-row hub note lags are therefore NIC for 16/16 and no note-anchored estimate is made anywhere in this study.
- **Claim instant:** NIC in this clone (`burst/supervisor.py:102-106` drops event `at`, verified this run; no first-claim reducer exists, the debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95`, 2026-12-14).
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')` on the per-row values printed in this file, so every p25/p75 is reproducible.

Bands (fixed before results):

- **Board age** = landed commit - filed stamp, in minutes; the measured upper bound on claim-to-landed and the quantity a leader reads live as `now - filed`.
- **Fast/slow bands:** fast = board age <= 60 min (git5's cut, carried by waves 8/9/16/25), slow = > 60 min, over the pooled n=89.
- **Zone:** the empty interval between the pooled fast max and the pooled slow min - the quantity wave-9's rule 1 read its cut from. Tested here at two pool compositions: `git11`'s n=57 (waves 6,7,8,9,16,25,27) and this study's n=89.
- **Carried constants:** 60 min (wave-6 slow cut), 75 min (pooled mid-zone), 170 min (wave-6 rule-1 re-route floor), 201 min (wave-8 F5 re-route threshold) - each tested with the early-fire window it would have opened.
- **Pass shape:** commit count, span, gaps, inter-pass idle (previous pass end to this pass start), and commit order vs board-age order (the age-blind test wave-16 ran).

## Results

### Per-row table (wave-28 cohort E, n=8, board age = commit - filed, tiers D/M; sorted by board age)

| Seat | Row id | Filed (D, UTC) | Landed commit (M, UTC) | Board age (min) | Land order in pass |
|---|---|---|---|---:|---:|
| git25 | t_261214162600f57636 | 16:26:00 | 18:29:11 (`4f5bc34`) | 123.18 | 11th |
| git35 | t_26121414223901a1cf | 14:22:39 | 18:28:59 (`beb2b85`) | 246.33 | 7th |
| git48 | t_261214142244e54f2e | 14:22:44 | 18:29:13 (`6c2254c`) | 246.48 | 12th |
| git40 | t_261214141100335d2d | 14:11:00 | 18:28:53 (`ecca11e`) | 257.88 | 6th |
| git39 | t_261214141059608313 | 14:10:59 | 18:29:27 (`3e755ce`) | 258.47 | 15th |
| git31 | t_261214132047922b22 | 13:20:47 | 18:29:30 (`c84ab13`) | 308.72 | 16th |
| git37 | t_2612141311176c78d6 | 13:11:17 | 18:28:46 (`7786e4f`) | 317.48 | 4th |
| git50 | t_261214121402f077e5 | 12:14:02 | 18:29:15 (`7835cc3`) | 375.22 | 13th |

Every filed stamp re-derived from its row id this run; every landing time is the squash's committer time in UTC. Cohort E's filing spread is 12:14:02-16:26:00Z = 15 118 s (4 h 11 m 58 s); the full pass's filing spread (n=16) is 12:13:38Z-16:58:01Z = 17 063 s (4 h 44 m 23 s), matching the sibling study's independently measured queue drain.

### Distribution: wave-28 against every pooled cohort (all recomputed this run from the per-row values cited in Method)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wave-6 (`git5`, 2026-12-14) | 13 | 20.93 | 24.88 | 111.08 | 130.31 | 169.07 | 89.49 |
| Wave-7 (`git12`, 2026-12-14) | 15 | 23.27 | 23.92 | 24.18 | 158.63 | 214.53 | 88.22 |
| Wave-8 (`git11`, 2026-12-14) | 8 | 20.60 | 38.92 | 126.00 | 170.05 | 200.40 | 111.36 |
| Wave-9 (`git22`, 2026-12-14) | 6 | 20.50 | 45.25 | 53.62 | 152.62 | 188.70 | 85.09 |
| Wave-11 (`git37`, 2026-12-14) | 3 | 83.30 | 83.30 | 170.28 | 179.87 | 179.87 | 144.48 |
| Wave-12 (`git39`, 2026-12-14) | 7 | 52.65 | 52.87 | 185.52 | 195.33 | 233.97 | 155.93 |
| Wave-13 (`git7`, 2026-12-14) | 4 | 20.35 | 31.67 | 133.25 | 236.94 | 248.97 | 133.95 |
| Wave-15 (`git39`, 2026-12-14) | 3 | 37.35 | 37.35 | 97.55 | 230.28 | 230.28 | 121.73 |
| Wave-16 (`git11`, 2026-12-14) | 6 | 22.68 | 44.92 | 148.85 | 247.84 | 255.03 | 145.53 |
| Wave-21 (`git22`, 2026-12-14) | 3 | 180.70 | 180.70 | 209.40 | 345.25 | 345.25 | 245.12 |
| Wave-22 (`git12`, 2026-12-14) | 4 | 110.80 | 113.74 | 166.69 | 232.47 | 239.70 | 170.97 |
| Wave-25 (`git6`, 2026-12-14) | 1 | 275.68 | 275.68 | 275.68 | 275.68 | 275.68 | 275.68 |
| Wave-27 (`git11`, 2026-12-14) | 8 | 97.75 | 167.81 | 251.90 | 345.05 | 359.50 | 248.53 |
| **Wave-28 E (this study)** | **8** | **123.18** | **246.37** | **258.18** | **315.29** | **375.22** | **266.72** |
| Pooled (all fourteen waves) | 89 | 20.35 | 52.51 | 152.78 | 213.72 | 375.22 | 146.11 |
| Pooled without wave-28 (n=81) | 81 | 20.35 | 45.66 | 126.00 | 197.87 | 359.50 | 134.20 |

Wave-28 E's median (258.18 min) is 1.69x the pooled median; its minimum (123.18) is the second-highest minimum of any multi-row cohort (wave-21's 180.70 is the highest); its maximum (375.22) breaks wave-27's record by +15.72 min and the pass's own boundary row `d0e3856` (git8, 375.50) breaks it by +16.00. The cohort-maxima record sequence is 169.07 / 214.53 / 233.97 / 248.97 / 255.03 / 345.25 / 359.50 / 375.22 (waves 6,7,12,13,16,21,27,28): wave-28 is the second consecutive record-setting wave, after two non-record waves (wave-22 239.70, wave-25 275.68) sat between wave-21's record and wave-27's. The pool moves at the top and the middle, not the fast edge: adding these 8 slow rows leaves the fast band untouched (n=27, 20.35-53.65), moves the pooled max +15.72 (359.50 -> 375.22), the pooled median +26.78 (126.00 -> 152.78), the pooled p25 +6.85 (45.66 -> 52.51) and the pooled mean +11.91 min over the n=81 pool (134.20 -> 146.11), i.e. +8.9%.

### The pass card and its rates (tier M, measured this run)

| Measure | Value (UTC, 2026-12-14) |
|---|---|
| Pass (16 commits, 16 seats, contiguous, 0 merges, no Feed inside) | 18:28:38Z-18:29:30Z, span 52.0 s |
| Gaps (s, ordered) | 3,2,3,2,5,6,4,3,2,3,2,2,9,3,3 (median 3, max 9 at position 13/14) |
| Inter-pass idle (wave-27's last commit 18:13:34Z -> this pass) | 904.0 s (15.07 min) |
| Post-pass gap (pass end -> Feed commit `3324257` 18:39:35Z) | 605.0 s |
| Pass filed spread (n=16) | 12:13:38Z-16:58:01Z = 17 063 s (4 h 44 m 23 s) |
| Cohort E filed spread (n=8) | 12:14:02Z-16:26:00Z = 15 118 s (4 h 11 m 58 s) |
| Cohort E land order in pass | positions 4, 6, 7, 11, 12, 13, 15, 16 |
| Landed in the same pass | 16/16 rows = 100% |
| Fast (<= 60 min) | 0/16 rows = 0% (E: 0/8) |
| Inside the pooled fast band's old upper edge | oldest fast band member on record is 53.65 min - not reached |

### Bands and the no-land zone, at two pool compositions (n + edges, this run's rekey)

| Pool | n | Fast <= 60 (n, range) | Slow > 60 (n, range) | Empty interval | Width |
|---|---:|---|---|---|---:|
| `git11`'s wave-27 pool (waves 6,7,8,9,16,25,27) | 57 | 23 (20.50-53.70) | 34 (95.60-359.50) | 53.70-95.60 | 41.90 |
| **This study's pool (+waves 11,12,13,15,21,22,28)** | **89** | **27 (20.35-53.65)** | **62 (65.62-375.22)** | **53.65-65.62** | **11.97** |

The two cohorts that `git11`'s pool could not rekey contain rows inside its "empty" interval: wave-13's git3 at 65.62 min and wave-11's git49 at 83.30 min (both verified against their landing squashes this run). The 41.90-min no-land zone was a property of which cohorts a pool happened to contain, not of the fleet's cycle time; with all fourteen measured waves pooled the empty interval is 11.97 min wide. The zone width's published history - 85.8 / 71.42 / 87.0 / 86.9 (waves 6,7,8,9), 192.97 (wave-16), 41.90 (wave-27's pool), 11.97 (this pool) - is a sequence of pool compositions, never a fleet constant.

### One-band waves (zero rows <= 60 min), the regime

| Wave | n | Fast rows | Min (min) | Max (min) |
|---|---:|---:|---:|---:|
| wave-11 | 3 | 0 | 83.30 | 179.87 |
| wave-21 | 3 | 0 | 180.70 | 345.25 |
| wave-22 | 4 | 0 | 110.80 | 239.70 |
| wave-25 | 1 | 0 | 275.68 | 275.68 |
| wave-27 | 8 | 0 | 97.75 | 359.50 |
| **wave-28 E** | **8** | **0** | **123.18** | **375.22** |

Six of the fourteen measured waves are one-band, and **every measured wave since wave-21 (pass 15:43Z) is one-band** - the fast band is a pooled statistic (n=27, from waves 6-16 only), not a quantity any single recent pass exhibits. Wave-28 is the largest one-band cohort on record (tied with wave-27's n=8).

### The carried-constant test (early-fire window each would have opened)

| Carried constant | Source (dated) | Constant (min) | Fires on (E, n=8) | Fires on (A, n=16) | Max early-fire (E / A) | Those rows' fate |
|---|---|---:|---:|---:|---|---|
| 60-min slow cut | `git5` wave-6, 2026-12-14 | 60 | 8/8 | 16/16 | 315.22 / 315.50 | all landed, contiguous pass |
| 75-min pooled mid-zone | `git11` wave-8, 2026-12-14 | 75 | 8/8 | 16/16 | 300.22 / 300.50 | all landed |
| 170-min re-route floor | `git5` wave-6 rule 1, 2026-12-14 | 170 | 7/8 | 11/16 | 205.22 / 205.50 | all landed |
| 201-min re-route threshold | `git11` wave-8 F5, 2026-12-14 | 201 | 7/8 | 11/16 | 174.22 / 174.50 | all landed |

The earliest any constant fires is at 60/75 min, i.e. it would have called every row in the pass stale 5 h 15 m before the pass that landed them. This is another independent falsification of carried constants on a cohort's own numbers (the eighth counting wave-22's fresh-ceiling refutation as the seventh, `studies/git12-claimed-to-land-cycle-time-wave22-1214.md`, 2026-12-14; wave-28 falsifies 60/75 on 16/16 and 170/201 on 11/16).

### Pass shape: age-blind order and the interior gaps

| Measure | Wave-28 (this run) | Comparator |
|---|---:|---|
| Spearman rho, land rank vs board age (n=16) | -0.0647 | wave-7 +0.101 (n=15), wave-11 +0.200 (n=4) - noise at these n |
| Kendall tau, land rank vs board age (n=16) | -0.05 | - |
| Oldest row's land rank / newest row's land rank | 10th (git8, 375.50) / 14th (git16, 91.38) | - |
| Widest interior gap, pass (A) | 88.45 min (157.88 -> 246.33), position 4/14 | history: 85.8 / 71.42 / 87.0 / 86.9 / 192.97 / 60.13 |
| Widest interior gap, cohort E | 123.15 min (123.18 -> 246.33), position 0/6 | - |
| Median age describes how many rows | 258.18 min (the average of git40's 257.88 and git39's 258.47) describes 0 of 8 cohort rows | same property in waves 6/8/11/13/16 |

The pass takes whatever is READY: rows from fill cycles 396-424, filed across a 4 h 44 m window, landed in one 52 s sweep in an order uncorrelated with age. Cycle time tracks filing vintage inside the pass (the oldest-filed rows waited longest), not land position, not seat: cohort E's eight seats span 123.18-375.22 min with no seat-level ordering visible.

## Findings

F1. **Wave-28 is the second consecutive one-band pass, and the fast band is now a pooled statistic rather than a per-pass quantity.** 0 of 16 pass rows and 0 of 8 cohort-E rows are <= 60 min; the pooled fast band (n=27, 20.35-53.65) is fed entirely by waves 6-16, and every measured wave since wave-21 is one-band. A recipe that reads a "fast edge" off the current pass has had nothing to read in any of the five measured waves since wave-21.

F2. **The cohort record broke a second wave running, and the slow floor climbed again.** Cohort E's max 375.22 min (git50, filed 12:14:02Z, waited 6 h 15 m) and the pass's boundary max 375.50 min (git8) exceed wave-27's 359.50 by +15.72/+16.00. The cohort minimum rose from 97.75 (wave-27) to 123.18 while the median moved only +6.28 (251.90 -> 258.18) - the pass is not drifting slower at the centre, it is losing its fresh edge entirely.

F3. **The no-land zone was a pool artifact; the wider pool collapses it.** `git11`'s n=57 pool showed a 41.90-min empty interval (53.70-95.60) and wave-27 "moved no band edge" - true inside that pool. The six cohorts that pool excluded (waves 11,12,13,15,21,22) put rows at 65.62 and 83.30 min inside it, and the n=89 empty interval is 11.97 min (53.65-65.62). Zone width has been published at 85.8/71.42/87.0/86.9/192.97/41.90/11.97 across successive pools - a sequence of compositions, never a constant. Any rule that names a zone must name its pool's n and date with it.

F4. **Every carried constant misclassifies this cohort; none survives contact.** 60 and 75 fire on 16/16 pass rows (all landed); 170 and 201 fire on 11/16 (all landed). The 60-min cut's fire point is 5 h 15 m before the pass that landed the cohort (315.22 min of early-fire on git50, over wave-27's 299.50) - the largest early-fire window this facet has measured. The per-pass reading (E's widest interior gap 123.15 min; the pass's 88.45 min) is the only cut this cohort's own numbers support, and even it is a distribution property, not an action threshold.

F5. **The pass is age-blind; cycle time is filing vintage plus queue depth.** Land rank vs age: rho -0.0647, tau -0.05 (n=16); the oldest row landed 10th, the newest 14th. Rows filed 12:13-12:14 (all fill23-cycle396) waited 6 h 15 m; rows filed 16:26-16:58 (fill cycles 421-424) waited 91-123 min. The 52 s sweep is the release unit at every cohort size, and board age - the only clock readable live (`now - filed`) - is the classifying clock, not seat, filing hour or pass position.

F6. **The hub anchor is gone for this wave: the cycle can only be an upper bound.** This row's brief relays no wave-28 hub window (the first in this family), so per-row READY/FIX/LANDED note seconds are NIC for 16/16 and the note-anchored estimates every prior cohort published (115-226 s anchors) cannot be reproduced for wave-28. Filed->commit 123.18-375.22 min (E) bounds claim->landed from above; the slack is the filing-to-claim lag, bounded by one agent loop (`NAP_S = 60` s) but unmeasurable in-clone until the hub export carries event `at` (`burst/supervisor.py:102-106`).

F7. **The refill that this row belongs to is itself a cycle measurement.** The eight seats emptied at 18:28:38-29:30Z and this row was filed 18:43:39Z (tier D) - a refill lag of 849-901 s (14 m 09 s-15 m 01 s), inside the 904 s inter-pass cadence. The next pass (~15 min out) must be read on the same upper-bound clock: this row's own cycle will be filed->commit in a future wave, and it starts from a probe that already knew the seats were empty.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read the cycle off the pass's own row set - its own median (E 258.18 / A 258.18 min) and its own widest interior gap (A 88.45 min at 157.88-246.33; E 123.15 min at 123.18-246.33) - and quote fast/slow/zone only as pooled statistics with n and date. The endpoints of a pass's own interior gap are queued rows, not stuck ones: all 16 landed in the same 52 s sweep.** | 0/16 fast in wave-28 (second consecutive one-band pass; 6/14 pooled waves one-band, every wave since wave-21); the 41.90-min no-land zone collapses to 11.97 when the excluded cohorts join the pool (n=89); the pass's 88.45-min widest interior gap spans the 5th and 6th slowest rows (157.88 and 246.33 min), both landed in the sweep; cohort E's median is the average of two rows (257.88, 258.47) and describes 0 of 8 rows; every carried constant fires on rows that all landed (60/75 on 16/16, 170/201 on 11/16). |
| 2 | **Count passes, not minutes, for staleness: the sweep cadence is 904 s idle (18:13:34Z -> 18:28:38Z) and git50's 375.22-min row still landed - no re-route rule on record has ever saved a row that landed, and a row missing one pass is not stale.** | Cadence 904.0 s measured this run; wave-28's cohort max is +15.72 over wave-27's record and the third record in sequence (345.25 -> 359.50 -> 375.22); the post-pass gap to the next non-row commit was 605 s, so the queue was still draining when the probe read zero-open. |
| 3 | **Require the hub window (or per-row claim/LANDED stamps) in the relay before the next wave row files: wave-28 is the first cycle-time cohort with hub NIC, and its bound slack is unmeasurable.** (Debt: `notes_of` drops event `at`, `burst/supervisor.py:102-106`; no first-claim reducer - `studies/git13-claim-latency-scoreband-1214.md:38,86,95`, `studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14.) | Waves 6-27 all carried a hub bracket (e.g. wave-27's 21-s window 18:16:10-31Z); wave-28 has none, so filed->commit is the only measurable leg; prior waves' note lags (112-226 s) are anchors from other cohorts, not measurements of this one. |
| 4 (REJECTED) | **Carry the 60-min slow cut, the 75-min mid-zone cut, the 170-min floor or the 201-min threshold into wave-28's rows.** | Fire counts 8/8, 8/8, 7/8, 7/8 on cohort E (16/16, 16/16, 11/16, 11/16 on the pass); every fired row landed in the same 52 s sweep; the earliest fire is 3 h 15 m before the landing pass. |
| 5 (REJECTED) | **Predict cycle time from land order, seat or filing hour.** | rho -0.0647, tau -0.05 (n=16): the oldest row landed 10th of 16 and the newest 14th; cohort E's seats span 123.18-375.22 min with no seat ordering; rows filed 4 h 44 m apart (fill cycles 396-424) landed in one sweep. |

Winner: rule 1. It is the only rule that needs nothing beyond the filing stamp already in the row id plus that pass's own commits, it was right on this cohort's own numbers (a row inside the pass's 88.45-min interior gap is exactly the git21 row at 157.88 min that landed in the sweep), and its action - wait through the pass's own widest interior gap, re-read at the next pass ~15 min later - is checkable. Rule 2 is sequenced under it as the staleness companion. Rules 4-5 are rejected on this cohort's own numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next measured wave, no row inside that pass's own widest interior gap is re-routed, every row re-routed by the 60/75/170/201 constants lands anyway, the one-band streak is either confirmed (a seventh consecutive one-band wave) or broken by a named fast row with its board age, and the hub window is relayed so the bound slack can be measured.

## Limits / unscanned scope (stated honestly)

- L1. **Claim->landed is an upper bound, not a measurement.** Claim instants are NIC (`burst/supervisor.py:102-106`, verified this run); filed->commit 123.18-375.22 min (E) bounds it from above. The slack is the filing-to-claim lag, bounded by one agent loop (`NAP_S = 60` s) but unmeasured, and with wave-28's hub window absent it cannot even be bracketed against a note anchor this wave.
- L2. **Wave-28 is the first cohort in this family with no hub window relayed.** Per-row READY/FIX/LANDED note seconds, the per-row hub lag and the window width are NIC for 16/16; every hub second in this study is a comparator citation with a date, never a wave-28 measurement.
- L3. **n=8 is tied for the smallest cohort on record** (wave-8 and wave-27 also n=8). Cohort E's p25/p75 are two-point readings of an 8-row set, and its median (258.18) is the average of git40's 257.88 and git39's 258.47 - a number no row had, the same median-is-not-a-row property waves 6/8/11/13/16 reported.
- L4. **The eight boundary rows are reported, never pooled into cohort E.** They are in the same 52 s pass (tier M) but are not the brief's emptied seats: the SL-PLAN head row `51fb1f8` (365.75 min) plus seven study rows (git4 288.10, git21 157.88, git12 122.88, git17 375.30, git15 113.33, git8 375.50, git16 91.38). Cohort A (n=16) is the pass-level distribution; cohort E (n=8) is the brief's cohort. The pass's absolute record holder (git8, 375.50) is a boundary row, so the cohort record is quoted separately (375.22) to keep the record sequence comparable across waves.
- L5. **The pool is 89 rows across fourteen waves, not the day.** The day's other ~310 board-row commits (non-study-wave rows, Feed commits, other slugs) are unscanned; the pool covers only the cycle-time family's wave cohorts, and its band edges are pool-relative by construction (F3). Waves 1-5 and any wave whose brief never allocated a cycle-time row are unscanned.
- L6. **This seat's own wave-11 study row (`t_2612141311176c78d6`) landed inside this very pass at 317.48 min** (position 4) - counted once as a cohort-E row. Its wave-11 cohort age (170.28 min, measured in `studies/git37-claimed-to-land-cycle-time-wave11-1214.md`) belongs to the earlier pass; the two instants are different landings of different rows and no row is double-counted in the pool. Double-landing of one row's repeats is git1's facet (`studies/git1-double-landing-wave29-rework-1214.md`, 2026-12-14) and is cited, not re-analysed.
- L7. **This row's own cycle is unmeasured at writing.** Filed 18:43:39Z (tier D), unlanded at HEAD `606b1c16`; its board age belongs to a future wave and is excluded from every table above.
- L8. **Single date (2026-12-14), single wave line.** Every median, edge, gap and record here is this day's reading and must be re-read per pass; the pool rekey carries published rounding of <=0.05 min on 4 of 89 rows.
- L9. **Scope not scanned:** per-row READY/FIX verdict clocks, hub claim stamps, seat scores, second claims per seat inside the window, and the blocked-13 rows' recovery paths (git1,2,9,10,13,14,16,19,21,24,27,40,42 - cited as context only and never edited). Sibling wave-28 facets (git25 pace, git31 verdict cluster timing, git35 verdict ordering, git39 claim-age distribution, git40 blocked-seat recovery, git48 FIX->LANDED, git50 FIX->READY->LANDED) own their own questions on this same pass; this file shares only the verified pass card with them.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214184339f200a1 (SL-GOAL fill8 cycle434): wave-28 seats git25,31,35,37,39,40,48,50 emptied with no git landing since BASE, limit100-verified at probe; probe claimed20/todo26/blocked13; doubles git1,2,9,10,13,14,16,19,21,24,27,41,42; scoped landed >=1786; KEEP/CHANGE scope (one new study file only) — 2026-12-14 — this row's brief (tier B), quoted in Method and Limits.
- tool: `git log --first-parent` at HEAD `606b1c16` (committer 2026-12-14T16:29:23-05:00 = 21:29:23Z): wave-28 pass positions 53-68, 16 squashes 18:28:38Z-18:29:30Z, gaps 3,2,3,2,5,6,4,3,2,3,2,2,9,3,3 s, 0 merges since 12Z, author == committer 16/16; wave-27's last commit `e572c23` 18:13:34Z; Feed commit `3324257` 18:39:35Z; post-pass seat scan 0/8 — 2026-12-14 — this repo, recomputed this run with stdlib datetime.
- tool: row-id filing decode (chars 2-13 YYMMDDHHMMSS UTC) for the 16 pass rows and the 89-row pool — 2026-12-14 — this repo, recomputed this run.
- method: supervisor claim loop (`notes_of` drops event `at` at lines 102-106, `NAP_S = 60` at line 33) — 2026-12-10 — `burst/supervisor.py` (this repo), engine 12-10, verified in-clone this run.
- method: claimed-to-land cycle-time study for wave-27 (n=8, empty interval 53.70-95.60 = 41.90 min at its n=57 pool, record 359.50 min, fast band n=23 20.50-53.70, the four carried constants 60/75/170/201, its hub window 18:16:10-31Z) — 2026-12-14 — `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (this repo), row t_261214182111dd07d4.
- method: claimed-to-land cycle-time study for wave-11 (n=3, 12:58:03-12:58:09Z pass, empty interval 83.30-170.28 min, the two-clock trap, no-land zone at its fifth reading) — 2026-12-14 — `studies/git37-claimed-to-land-cycle-time-wave11-1214.md` (this repo), row t_2612141311176c78d6.
- method: claimed-to-land cycle-time study for wave-16 (n=6, the 192.97-min zone-width refutation, 170/201 falsified on 3 of 6 rows) — 2026-12-14 — `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (this repo), row t_2612141422306a73d6.
- method: claimed-to-land cycle-time study for wave-9 (n=6, the pooled 53.7-111.0 zone at n=27, the per-pass zone cut, land-order rho) — 2026-12-14 — `studies/git22-claimed-to-land-cycle-time-wave9-1214.md` (this repo), row t_261214124235a79d47.
- method: claimed-to-land cycle-time study for wave-6 (n=13, the 60-min slow cut, the 170-min re-route floor rule 1) — 2026-12-14 — `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (this repo), row t_2612141134295e4e91.
- method: claimed-to-land cycle-time study for wave-8 (n=8, the 201-min re-route threshold at F5, zone width 87.0 min, the age-blind pass rule rejection) — 2026-12-14 — `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (this repo), row t_261214122039922eb7.
- method: claimed-to-land cycle-time study for wave-12 plus its own wave-15 cohort (n=7 wave-12 per-row ages 52.65-233.97 - the first cycle-time reading of that cohort - and n=3 wave-15 ages 37.35-230.28) — 2026-12-14 — `studies/git39-claimed-to-land-cycle-time-wave15-1214.md` (this repo), row t_261214141059608313.
- method: claimed-to-land cycle-time study for wave-13 (n=4, board age as the classifying clock, per-row ages 20.35-248.97 verified against the git4/git32 studies) — 2026-12-14 — `studies/git7-claimed-to-land-cycle-time-wave13-1214.md` (this repo), row t_26121413403706674a.
- method: claimed-to-land cycle-time study for wave-22 (n=4, the 42.30-min fresh ceiling refuted at 0/4, ages 110.80-239.70) — 2026-12-14 — `studies/git12-claimed-to-land-cycle-time-wave22-1214.md` (this repo), row t_261214162555c49ada.
- method: claimed-to-land cycle-time study for wave-21 (n=3, ages 180.70-345.25, the day census) — 2026-12-14 — `studies/git22-claimed-to-land-cycle-time-wave21-1214.md` (this repo), row t_26121415505282f54c.
- method: claimed-to-land cycle-time study for wave-25 (n=1, 275.68 min, the 115-212 s note-lag anchor union) — 2026-12-14 — `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (this repo), row t_261214122253aaa8c1.
- method: claim-to-landed study for the 04:13Z wave (three-clock split, -05:00 committer trap, seat score unmeasurable) — 2026-12-14 — `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50.
- method: verdict cluster timing study for the same wave-28 pass (16 landings 18:28:38-29:30Z, cluster card, builder tips 0/16, hub NIC - independently cross-checked against this run's own pass table row for row) — 2026-12-14 — `studies/git31-verdict-cluster-timing-wave28-1214.md` (this repo), row t_2612141843346b5b47.
- method: double-landing rework study for wave-29 (cited for the double-landing facet boundary) — 2026-12-14 — `studies/git1-double-landing-wave29-rework-1214.md` (this repo), row t_2612141856288b8c31.
- tool: study freshness checker — 2026-12-14 — `tools/study_freshness_check.py` (this repo), run in CHECK.

In-threshold tally: 19 dated sources, all 2026-12-10 to 2026-12-14 (tool rows inside 60 days; method rows inside 2 years).

## CHECK

Brief CHECK: `test -f studies/git37-claimed-to-land-cycle-time-wave28-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-claimed-to-land-cycle-time-wave28-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git37-claimed-to-land-cycle-time-wave28-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git37-claimed-to-land-cycle-time-wave28-1214.md` added (the pre-existing harness `opencode.json` modification is restored and never staged).

## FILES

studies/git37-claimed-to-land-cycle-time-wave28-1214.md (new, this file only)

## READY

READY: branch `burst/t_261214184339f200a1` — this row adds only `studies/git37-claimed-to-land-cycle-time-wave28-1214.md` (one new study file); no engine, bot or test code changed; full suite green at this commit.

---

*Study conducted 2026-12-14, reference date 2026-12-14.*