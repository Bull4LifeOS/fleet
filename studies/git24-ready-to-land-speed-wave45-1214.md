# SL-GOAL study: git24 ready-to-land speed wave45 - twelve rows in one 61-second train, exactly one provably fast, and the ~15-minute pass cadence re-read on the landing line

Slug: `git24-ready-to-land-speed-wave45-1214` · Seat: git24 · Row: `t_26121423271513bdc6` (SL-GOAL fill11, cycle461; filed 2026-12-14T23:27:15Z by row-id decode, tier D) ·
Study date: 2026-12-14 · Cohort: the wave-45 landings - 12 rows by 12 seats (git23, git14, git25, git11, git13, git40, git24, git12, git49, git16, git15, git47),
git commits 2026-12-14T23:13:45Z-23:14:46Z, relayed hub LANDED window 2026-12-14T23:17:13Z-23:17:45Z, probe at that window (tier B) ·
Scoped landed >=1881 (12 new since 2026-12-14T23:12:50Z, this row's brief).

FILES: studies/git24-ready-to-land-speed-wave45-1214.md (new, this study only)

## STUDY note (FIRST-GO, 5 parts, written before the first body line; this row edits no code)

- **ASKS:** For the wave-45 cohort the brief records as emptying 11 seats (12 seats landed, git11 still covered) when
  12 rows landed git at 2026-12-14T23:17:13-45Z (git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS), how fast is
  READY->LAND: with per-row READY stamps NIC 12/12, which brackets are provable per row, is any row *provably* inside
  the 1800-s READY-wait threshold, what does the landing line's pass cadence say the leg's wait must be, and does my
  wave-27 winner rule ("flag only when age crosses 30 min AND the next pass has already run with no land") survive a
  cohort with exactly one provably fast row? Deliverable: one new file, this study; no code, no other study, no
  engine/bot edits, no cap added (C10/C11). This seat (git24, blocked at probe, study only) owns READY->LAND speed
  on wave-45 only.
- **BEST:** Reuse-after-audit, gap-only. Predecessors for this exact facet: my own
  `studies/git24-ready-to-land-speed-wave27-1214.md` (2026-12-14, n=8, one 13-s pass, 0/8 provably fast, pass cadence
  median 913.5 s n=12, lag bracket [156, 190] s, the AND-next-pass winner) and
  `studies/git24-ready-to-land-speed-wave7-1214.md` (2026-12-14, n=15, one 47-s pass, 8/15 provably fast under 1800 s),
  plus `studies/git26-ready-to-land-speed-wave6-1214.md` (2026-12-14, n=13, 0/13 provable); bounds discipline of
  `studies/ready-to-landed-latency-1210.md` (2026-12-10, n=21, support [864 s, 2874 s], never a fabricated median) and
  the two-clock discipline plus the only two exact pairs (912 s, 397 s, 2026-12-11) of
  `studies/ready-verdict-latency-1212.md` (2026-12-12). Gap owned here: nobody has read READY->LAND for wave-45;
  wave-45 is the first cohort on this facet since wave-7 with a provably fast row (exactly 1/12), its window lag
  [147, 240] s is wider than wave-27's ordered-pairing bracket and must not be replaced by it, and its cadence must
  be re-read (median 903 s, n=23) rather than imported (913.5 s). Sibling facets on this same cohort are cited,
  never re-derived: git12 claimed->land cycle time, git13/git14/git16/git40 blocked+HELP on this wave, git15 claim
  age, git23 verdict ordering, git25 seat pace, git47/git49 verdict clusters.
- **DATA:** Tier B (this row's brief, 2026-12-14): 12 rows landed git 2026-12-14T23:17:13-45Z; seats
  git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered; probe claimed27/todo17/blocked15
  (blocked seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 - cite, do not edit; git24 is in that list and this row
  is study-only); doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49;
  scoped landed >=1881, 12 new since 23:12:50Z. Tier M (measured this run, this checkout, stdlib `datetime`): the
  12 landing commits `510e0d8b` 23:13:45Z, `82125c1a` 23:13:49Z, `7755b45b` 23:13:52Z, `43fccae6` 23:13:55Z,
  `666d5a36` 23:13:58Z, `44bee34f` 23:14:04Z, `71abc325` 23:14:08Z, `ca43a473` 23:14:15Z, `8a26d5f7` 23:14:21Z,
  `b36861ff` 23:14:31Z, `973f0090` 23:14:44Z, `8c1347a6` 23:14:46Z (committer offset -05:00; an unconverted reading
  is 5 h wrong), all ancestors of `main` and of HEAD `6a29207e` (committer 2026-12-14T19:13:48-05:00); 0 commits
  inside the hub window itself, in a 516-s quiet span 23:14:46Z-23:23:22Z; the landing line on `main`
  2026-12-14T18:13:21Z-2026-12-15T00:13:48Z (24 passes, 148 landed rows, intervals n=23). Tier D: filing stamps
  decoded from row ids (first 12 digits YYMMDDHHMMSS UTC; method `studies/git32-pulse-claim-lag-1214.md:29-34`,
  2026-12-14); this row's own stamp 23:27:15Z. NIC: every row's READY/claimed/LANDED per-row note epoch -
  `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops event `at` (verified this run), no
  board export and no events/queue file in this worktree.
- **PLAN:** (1) stand-down: slug free, no prior wave-45 READY->LAND file, `tools/test_study_door.py` absent (house
  substitute = this note + brief CHECK + freshness tool); (2) reconstruct the wave-45 cohort from UTC-normalized
  `git log main` and verify it against the brief's 12 seats and the hub window, reproducing git12's published board
  ages for the same cohort exactly; (3) bound READY->LAND per row by the chain filed <= claimed <= READY <= LAND
  with a per-row window bracket [hub-start minus commit, hub-end minus filed]; (4) band by provability against
  1800 s; (5) measure the lander pass cadence on the landing line (pass = maximal run, gap <= 300 s; intervals,
  median, tight share, outliers) and test the threshold and the AND-next-pass clause against it; (6) rank the
  recipe with deciding numbers; (7) limits; (8) checker runs brief CHECK, freshness and the full suite.
- **DONE-10/10:** file exists with question, method (row sets + time fields + bands), results tables (n +
  medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >=5 dated
  citations; per-row brackets and cadence recomputed in-run from values published in this file; `git status
  --porcelain` shows only this file (the pre-existing harness `opencode.json` edit is restored before commit and
  never staged); brief CHECK, freshness check and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in
this clone (`ls tools/` shows only `study_freshness_check.py`, verified 2026-12-14), so the house substitute is this
embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

The wave-45 pass landed twelve seats at once - git23,14,25,11,13,40,24,12,49,16,15,47, all inside one 61-s commit
train (23:13:45-46Z) with the hub window 23:17:13-45Z and proofs PASS - and every one of the twelve rows sat
20.47-292.88 min on the board before it landed (median 212.98 min, git12's read, reproduced below).
**How fast was READY->LAND for those twelve rows: which brackets are provable, is any row provably inside the
1800-s READY-wait threshold, what does the landing line's cadence say the leg's wait must be, and does the wave-27
winner rule - flag only when age crosses 30 min AND the next pass has already run with no land - survive a cohort
whose only provably fast row is a 20.47-min fresh singleton?**

READY->LAND must not be conflated with filed->LANDED (git12's facet on this cohort) or with either batch instant:
filed <= claimed <= READY <= LAND, so filed->LAND is an *upper bound* whose slack is the queue wait, the claim lag
and the build time; the shortest possible READY->LAND is bounded below only by the commit->hub-note lag; and the
hub LANDED notes trail the merge commits by an unassigned per-row amount inside the window. All twelve per-row
pairs are NIC in this clone (verified below), so this facet's wave-45 answer is a set of brackets and a cadence,
never a median.

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime`; `TZ`-free reads are 5 h wrong, the -05:00
committer trap):

- **Wave-45 cohort (primary, n=12 rows, 12 seats):** the 12 landing merges in 2026-12-14T23:13:45Z-23:14:46Z, one
  per seat, one study/plan file per commit - `510e0d8b` (git23, `t_2612141906501108b4`), `82125c1a` (git14,
  `t_2612141941297fc0a5`), `7755b45b` (git25, `t_2612141843334fbcda`), `43fccae6` (git11,
  `t_26121422532797e30e`), `666d5a36` (git13, `t_261214185631a6c92e`), `44bee34f` (git40,
  `t_261214184342966aea`), `71abc325` (git24, `t_261214182115983cf9`), `ca43a473` (git12,
  `t_2612141941287a2a84`), `8a26d5f7` (git49, `t_261214194137da0bae`), `b36861ff` (git16,
  `t_261214204129ef27d0`), `973f0090` (git15, `t_2612141951252bee66`), `8c1347a6` (git47,
  `t_261214194136f32f7f`). Exactly the 12 seats the brief records; every commit is an ancestor of `main` in this
  clone; the window-bounded `git log` returns these 12 and no other landing merge in that train. The board ages
  below reproduce git12's published wave-45 values (20.47 / 153.03 / 203.32 / 212.33 / 212.73 / 212.78 / 213.17 /
  246.92 / 257.45 / 270.32 / 270.37 / 292.88 min, median 212.98) exactly - the cohort is verified, not relayed.
  Five of the twelve seats (git13,14,16,24,40) also appear in the brief's blocked15 list at probe - tier B: those
  seats landed a replacement row in this batch while a HELP row still stood on them (git13/git14 siblings, cited);
  the blocked rows' own READY->LAND is censored and is not this cohort.
- **Landing line (new this run, extended past wave-27):** every commit on `main` with the landing subject form
  "burst agent gitN, row t_..." in 2026-12-14T18:13:21Z-2026-12-15T00:13:48Z (24 passes, 148 landed rows). The
  statistic is restricted to ancestors of `main` in this clone (tip `6a29207e`); burst-branch-visible commits
  after the tip are quoted as dated context only, never pooled.
- **Comparison cohorts (dated, cited, never pooled):** my wave-7 (n=15, one 47-s pass, 8/15 provably fast at
  <=24.18 min), my wave-27 (n=8, one 13-s pass, 0/8 provably fast, cadence median 913.5 s), git26's wave-6
  (n=13, 29-min window ~2 passes, 0/13 provable), the 2026-12-10 wave (n=21, 151-s burst, W support [864 s,
  2874 s]), ready-verdict-latency's two exact pairs (2026-12-11: 912 s and 397 s).

Time fields and their tiers (house mapping, kept):

- **t(LAND commit), tier M:** the row's landing merge, committer `%cI` converted to UTC (offset -05:00).
- **t(LAND hub note), tier B window:** the brief's window 23:17:13-45Z only; per-row hub instants are NIC and hub
  order inside the batch is unassigned. Per-row lag is therefore a window bracket, never a point: for a row whose
  commit sits at `c`, its hub lag lies in [23:17:13Z - c, 23:17:45Z - c]; across the cohort that is [147, 240] s
  window-to-window, with per-row floors 147-208 s and per-row ceiling lags 179-240 s. Under an (unproven)
  order-preservation assumption the endpoint lags would be 208 s (first commit -> hub start) and 179 s (last
  commit -> hub end), inside the four-wave prior union [136, 212] s (git12 sibling, 2026-12-12/14 reads) - quoted
  as context, never used for a per-row claim here.
- **t(filed), tier D:** row-id decode, first 12 digits as YYMMDDHHMMSS UTC; exact to the second.
- **t(READY), tier NIC 12/12:** hub-only. `burst/supervisor.py:102-106` `notes_of` returns `{by, note}` and drops
  the event `at` even though the board keeps `[{'by','at','data':{'note'}}]` (its own docstring, `:103`); no board
  export and no events/queue file exists in this worktree; the kit side *can* read the instant
  (`superleader/status.py:306-361` preserves and sorts note `at`; `superleader/fleet_waiting.py:78-84` ages the
  READY note; `superleader/landing_events.py:128-130` writes `row_done` epochs) - the debt is exactly the
  burst-side reducer, verified this run.
- **Gate (why the floor exists):** `superleader/landing_process.py:730-743` merges only on a land decision whose
  gate "requires SEEN before READY and no later FIX"; so for every landed row t(READY note) <= t(merge commit).
  Combined with the hub window, every row's READY->LAND >= its per-row floor (147-208 s, below).

Bands (decided by *provability*, as in wave-7/wave-27; the threshold is the code's, unchanged by this study):

- **Provably fast:** READY->LAND upper bound (hub-end minus filed) < 1800 s, the READY-wait threshold
  (`superleader/fleet_waiting.py:78-84` `waiting(rows, now, min_minutes=30)`, strictly-more-than;
  `superleader/status.py:429-462` `report(..., ready_wait_min=30)`).
- **Bounded-only:** upper bound >= 1800 s - the true delta lies in [the per-row floor, the upper bound]; no rate
  claimed for the leg itself.
- **Waiting at probe:** newest note READY with age > threshold at the probe instant; here countable at wave level
  only (the probe window opens after the cohort's last commit, so 0/12 cohort rows were waiting).
- **Pass (tier M):** a maximal run of landing merges with successive committer gaps <= 300 s (intra-pass gaps
  measured <= 13 s in this window except the two wide trains; inter-pass gaps >= 844 s except one 1802-s skip; any
  break threshold between them yields the same 24 passes). Cadence = pass-start to pass-start interval.

## Results

### Per-row table (wave-45 cohort, n=12; READY->LAND is bracketed, never point-valued)

| Seat | Row id | Filed (D, UTC) | Landed commit (M, UTC) | Age (min) | READY->LAND bracket (s): floor .. ceiling | Band |
|---|---|---|---|---:|---|---|
| git11 | t_26121422532797e30e | 22:53:27 | 23:13:55 (`43fccae6`) | 20.47 | 198 .. 1458 (3.30 .. 24.30 min) | **provably fast** |
| git16 | t_261214204129ef27d0 | 20:41:29 | 23:14:31 (`b36861ff`) | 153.03 | 162 .. 9376 (2.70 .. 156.27 min) | bounded-only |
| git15 | t_2612141951252bee66 | 19:51:25 | 23:14:44 (`973f0090`) | 203.32 | 149 .. 12380 (2.48 .. 206.33 min) | bounded-only |
| git14 | t_2612141941297fc0a5 | 19:41:29 | 23:13:49 (`82125c1a`) | 212.33 | 204 .. 12976 (3.40 .. 216.27 min) | bounded-only |
| git49 | t_261214194137da0bae | 19:41:37 | 23:14:21 (`8a26d5f7`) | 212.73 | 172 .. 12968 (2.87 .. 216.13 min) | bounded-only |
| git12 | t_2612141941287a2a84 | 19:41:28 | 23:14:15 (`ca43a473`) | 212.78 | 178 .. 12977 (2.97 .. 216.28 min) | bounded-only |
| git47 | t_261214194136f32f7f | 19:41:36 | 23:14:46 (`8c1347a6`) | 213.17 | 147 .. 12969 (2.45 .. 216.15 min) | bounded-only |
| git23 | t_2612141906501108b4 | 19:06:50 | 23:13:45 (`510e0d8b`) | 246.92 | 208 .. 15055 (3.47 .. 250.92 min) | bounded-only |
| git13 | t_261214185631a6c92e | 18:56:31 | 23:13:58 (`666d5a36`) | 257.45 | 195 .. 15674 (3.25 .. 261.23 min) | bounded-only |
| git25 | t_2612141843334fbcda | 18:43:33 | 23:13:52 (`7755b45b`) | 270.32 | 201 .. 16452 (3.35 .. 274.20 min) | bounded-only |
| git40 | t_261214184342966aea | 18:43:42 | 23:14:04 (`44bee34f`) | 270.37 | 189 .. 16443 (3.15 .. 274.05 min) | bounded-only |
| git24 | t_261214182115983cf9 | 18:21:15 | 23:14:08 (`71abc325`) | 292.88 | 185 .. 17790 (3.08 .. 296.50 min) | bounded-only |

(Table sorted by board age; commit order is git23, git14, git25, git11, git13, git40, git24, git12, git49, git16,
git15, git47 - age-blind. Floor = hub-start 23:17:13Z minus commit; ceiling = hub-end 23:17:45Z minus filed.
Age = commit minus filed, median 212.98 min, min 20.47, max 292.88. The cohort floors span [147, 208] s and the
ceiling lags span [179, 240] s, so the cohort window bracket is [147, 240] s - wider than wave-27's ordered-pairing
[156, 190] s, and not replaceable by it: the wave-45 per-row floor for the last commit (git47) is 147 s < 156 s.)

### Bands: provability against the 1800-s threshold (n=12)

| Band | n | Rate | Reading |
|---|---:|---:|---|
| Provably fast (upper bound < 1800 s) | 1 | 1/12 (8.3%) | only git11: ceiling 1458 s = 24.30 min < 1800 s, even with the widest lag reading of its window |
| Bounded-only | 11 | 11/12 (91.7%) | true READY->LAND lies in [147, 208] s .. [156.27, 296.50] min per row; unscanned |
| Waiting at probe | 0 | 0/12 | the probe window opens after the last cohort commit; every cohort row had merged |

The second-smallest ceiling is git16's 9376 s (156.27 min), 5.2x the threshold - no other row is close to
provable. Wave-45 therefore sits between its two predecessors: wave-7 proved 8/15, wave-27 proved 0/8, wave-45
proves exactly 1/12, and the one is the cohort's sole fresh singleton (filed 22:53:27Z, 20.47 min before its
commit; the next filing is 132.57 min older, git12's widest empty interval).

### The pass cadence on the landing line (tier M, 2026-12-14T18:13:21Z-2026-12-15T00:13:48Z; pass = run, gap <= 300 s)

| # | Pass start (UTC) | Landed rows n | Span (s) | Interval from previous pass (s) |
|---:|---|---:|---:|---:|
| 1 | 18:13:21 | 8 | 13 | - (wave-27) |
| 2 | 18:28:38 | 16 | 52 | 917 |
| 3 | 18:43:57 | 6 | 83 | 919 |
| 4 | 18:58:45 | 7 | 22 | 888 |
| 5 | 19:14:05 | 8 | 21 | 920 |
| 6 | 19:29:15 | 8 | 23 | 910 |
| 7 | 19:43:30 | 4 | 9 | 855 |
| 8 | 19:58:27 | 3 | 4 | 897 |
| 9 | 20:13:30 | 3 | 3 | 903 |
| 10 | 20:28:49 | 1 | 0 | 919 |
| 11 | 20:43:35 | 3 | 5 | 886 |
| 12 | 21:13:37 | 5 | 12 | **1802** |
| 13 | 21:29:23 | 1 | 0 | 946 |
| 14 | 21:43:50 | 4 | 8 | 867 |
| 15 | 21:58:41 | 3 | 7 | 891 |
| 16 | 22:13:38 | 3 | 10 | 897 |
| 17 | 22:28:35 | 2 | 3 | 897 |
| 18 | 22:44:21 | 15 | 62 | 946 |
| 19 | 22:58:34 | 9 | 21 | 853 |
| 20 | **23:13:45** | **12** | **61** | **911** |
| 21 | 23:28:52 | 11 | 31 | 907 |
| 22 | 23:44:35 | 4 | 12 | 943 |
| 23 | 23:58:39 | 5 | 15 | 844 |
| 24 | 00:13:39 | 7 | 9 | 900 |

Intervals (n=23, start-to-start): 844, 853, 855, 867, 886, 888, 891, 897, 897, 897, 900, 903, 907, 910, 911, 917,
919, 919, 920, 943, 946, 946, 1802 s. **Median 903 s (15.05 min); 22/23 in the tight band [844, 946] s (mean of
the tight 22 = 900.7 s); one interval 1802 s = 2.00x the tight mean - exactly one skipped pass** (pass 11 ->
pass 12, 20:43:35Z -> 21:13:37Z, the same skip wave-27 measured). Pass sizes 1-16 (median 5, mean 6.17); pass spans
0-83 s (median 12 s); 148 landed rows in 24 passes. The local window around wave-45 (passes 18-24, intervals into
passes 18-24: 946, 853, 911, 907, 943, 844, 900 s) has median 907 s, range [844, 946] s - wave-45's own incoming
interval is 911 s and its outgoing interval is 907 s, both ordinary. Wave-45's 61-s span is the third-widest of
the 24 passes (83 s and 62 s are wider) and its hub window (32 s) is narrower than its commit train - a relay
artifact, never a speed read. Passes 1-13 reproduce wave-27's table exactly (same 13 passes, same median
913.5 s over its n=12 subset); the extension to pass 24 moves the median only to 903 s.

### The threshold against the measured cadence (1800 s, strictly-more-than, unchanged code)

| Quantity | Value | Reading |
|---|---:|---|
| Code threshold | 1800 s (`fleet_waiting.py:78-84`, `status.py:429-462`) | kept exactly; no new cap (C10/C11) |
| Threshold in cadences | 1800 / 903 = **1.99** median cadences (local median 907 s: 1.98) | the threshold is two passes, re-measured - not assumed and not carried from wave-27's 1.97 |
| One missed pass costs | 2 x 903 + [147, 240] s = **[1953, 2046] s = 32.55-34.10 min** | a healthy READY row that misses one pass is over 30 min |
| The observed skipped pass | 1802 s interval (20:43:35Z -> 21:13:37Z) | a row READY just after 20:43:40Z waited 1802 + [147, 240] s = 1949-2042 s = 32.5-34.0 min |
| Expected READY->LAND at the median cadence | wait [0, 903] + wave-45 offset [0, 61] + lag [147, 240] s = **<= 1204 s = 20.1 min** | the leg's typical magnitude, per the measured line (local median 907 s: <= 1208 s) |
| Worst tight interval in window | 946 + 83 + 240 s = 1269 s = 21.2 min | bound for a row meeting the worst measured pass (946 s) at the widest span (83 s) |

Cross-validation against the only exact pairs in the clone's literature (2026-12-11,
`studies/ready-verdict-latency-1212.md`): git48 READY 00:28:47Z -> LANDED 00:43:59Z = 912 s and git24
`t_261210204728fb3bd1` READY 00:37:35Z -> LANDED 00:44:12Z = 397 s - **both inside the wave-45 bracket envelope
[147, 1204] s**. git50's n=21 support [864 s, 2874 s] (2026-12-10) is consistent with, not tighter than, the
model: its 2874-s maximum needed more than two median cadences of this window.

### Cohorts side by side (dated, cited, never pooled)

| Cohort (dated) | n | Resolution shape | Provably fast under 1800 s | Exact pairs in clone | READY stamps |
|---|---:|---|---|---|---|
| 2026-12-10 wave (`ready-to-landed-latency-1210.md`) | 21 | 151-s burst, windows only | not computable per row (aggregate W support [864, 2874] s) | 0 | aggregate windows |
| Wave-6, 2026-12-14 (`git26-ready-to-land-speed-wave6-1214.md`) | 13 | 29-min window ~2 passes | 0/13 (hard bound 31 min) | 0 | NIC 13/13 |
| Wave-7, 2026-12-14 (this seat, predecessor) | 15 | one 47-s pass | **8/15 (53.3%, bound <= 24.18 min)** | 0 | NIC 15/15 |
| Wave-27, 2026-12-14 (this seat, predecessor) | 8 | one 13-s pass | 0/8 (smallest ceiling 100.35 min) | 0 | NIC 8/8 |
| **Wave-45, 2026-12-14 (this study)** | **12** | **one 61-s train, 32-s hub window** | **1/12 (8.3%, git11 ceiling 24.30 min)** | **0** | **NIC 12/12** |

## Findings

F1. **Wave-45 is 1/12 provably fast - the first cohort since wave-7 with any provable row under the 1800-s
threshold, and the provable one is a singleton by a wide margin.** git11 (filed 22:53:27Z, committed 23:13:55Z)
has ceiling hub-end minus filed = 1458 s = 24.30 min < 1800 s even at the widest window lag; the next ceiling
(git16) is 9376 s = 156.27 min. The 132.57-min empty interval between git11's age (20.47) and git16's (153.03)
(git12's read) is exactly the gap that makes the provable count 1 and not 2. Wave-27 proved 0/8, wave-7 proved
8/15; wave-45 proves 1/12 because exactly one row was filed inside the pass's own shadow.

F2. **The LAND-side floor for wave-45 is a measured window bracket [147, 240] s, and wave-27's [156, 190] s does
not transfer.** Because the landing gate requires the READY note before the merge
(`superleader/landing_process.py:730-743`) and the hub window trails the train by 147-240 s window-to-window
(per-row floors 147-208 s), no wave-45 READY->LAND could be under 147 s, and the last commit's floor (git47,
147 s) is *below* wave-27's floor (156 s). Carrying wave-27's bracket here would misstate both ends. The
order-preserved endpoint lags (208 s / 179 s) sit inside the four-wave prior union [136, 212] s, but that
assumption is unproven and is not used for any per-row claim (git12 sibling E6, same cohort).

F3. **The lander cadence re-reads at median 903 s over 23 intervals - wave-27's 913.5 s was a subset read, not a
constant.** 24 passes, 148 rows, 2026-12-14T18:13:21Z-2026-12-15T00:13:48Z on `main`; 22/23 intervals in
[844, 946] s (tight mean 900.7 s), one 1802-s skip (the same skip wave-27 measured, now confirmed as the only
skip in 23). Locally around wave-45 the median is 907 s (n=7, range [844, 946] s); wave-45's incoming interval
(911 s) and outgoing interval (907 s) are both ordinary. The cadence is stable on this line and still work-gated
(pass sizes 1-16), so it is re-read per window, never carried.

F4. **The 1800-s threshold equals 1.99 measured cadences - and one missed pass still puts a healthy row over
it.** 2 x 903 + [147, 240] = [1953, 2046] s = 32.55-34.10 min > 30; the observed 1802-s interval is exactly that
case (32.5-34.0 min for a row READY just after its start). So the wave-7/wave-27 winner's AND-next-pass clause
remains load-bearing on wave-45: without the pass read, the claimed27/todo17 regime at probe makes false alarms
cheap. The code threshold itself is unchanged - this study adds no cap (C10/C11).

F5. **Board age is not READY->LAND, and wave-45's ceiling spread proves it again.** The 12 rows sat
20.47-292.88 min (median 212.98) while the leg their READY waits actually experienced is bounded by
<= 1204 s (20.1 min) at the measured median cadence - an order of magnitude under the median board age. The
pre-READY leg (queue wait, claim, build) dominates every ceiling in the per-row table; git11's 24.30-min
ceiling is the only one tight enough to classify the leg at all, and git11's seat was the one seat the brief
lists as still covered (not zero-open) - a fresh row landing fast and its seat not emptying are compatible
readings of two different gauges (git14 sibling: landed != zero-open for git11 on this wave).

F6. **The measurement gap is still exactly one reducer.** The hub keeps note instants (board events
`[{'by','at','data':{'note'}}]`, `burst/supervisor.py:103` docstring); the kit reads them
(`superleader/status.py:306-361`); but the burst-side reducer `notes_of` (`burst/supervisor.py:102-106`) returns
only `{by, note}` and drops `at`, and no board/events file exists in this worktree. READY stays NIC 12/12 on
wave-45, so every leg statement above is a bracket. Note the sibling split on reconstructability, measured this
run: git12 (same cohort) reconstructs the train from these same ancestors of `main`, while git13/git14/git15
(searched for commits *inside* the hub window, where there are indeed 0, in the 516-s quiet span
23:14:46Z-23:23:22Z) label the cohort tier-B-only - both readings are true of their searches; the train precedes
the hub window by the measured lag, which is the join this facet uses.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report READY->LAND per row as the window bracket [hub-start minus commit, hub-end minus filed] - never a point - and read the leg's magnitude off the pass's own measured cadence: expect <= 1 median interval (903 s) + in-pass offset (wave-45 span 61 s) + lag bracket [147, 240] s = <= 1204 s = 20.1 min, and flag nothing until age > 1800 s AND the next measured pass has run with no land for that row.** | 1/12 provably fast (git11 ceiling 1458 s; next ceiling 9376 s); per-row floors 147-208 s, ceiling lags 179-240 s; cadence median 903 s (n=23, 22/23 in [844, 946] s, one 1802-s skip); 1800/903 = 1.99; one missed pass = [1953, 2046] s = 32.55-34.10 min; exact pairs 397 s / 912 s (2026-12-11) both inside [147, 1204] s. |
| 2 | **Publish the pass with the facet - median interval, n, tight share, skipped-pass count - so the next wave reads its own cadence instead of importing mine.** | 24 passes, 148 rows; median 903 s (wave-27's 913.5 s was its n=12 subset); tight 22/23 in [844, 946] s; one 1802-s skip; local median around wave-45 907 s (n=7); pass sizes 1-16 = work-gated, spans 0-83 s. |
| 3 | **Keep the 1800-s READY-wait rule exactly as it is: at 1.99 measured cadences it is the right discriminator and it is not this study's to change.** | Code: `superleader/fleet_waiting.py:78-84` strictly-more-than; `superleader/status.py:429-462` `ready_wait_min=30`. No new cap (C10/C11). |
| 4 | **Price a wave row's total wait from its board age, not its READY wait: the pre-READY leg is the budget (median 212.98 min on wave-45), of which READY->LAND is <= ~20.1 min at the measured cadence.** | Ages 20.47-292.88 min, median 212.98 (git12, reproduced); only git11's ceiling (24.30 min) classifies the leg; the other 11 ceilings are 156.27-296.50 min of mostly pre-READY time. |
| 5 | **Keep the bounds discipline at any n: state the support, label the chain filed <= claimed <= READY <= LAND, and re-read cadence and lag brackets per pass - never carry a prior wave's bracket.** | READY NIC 12/12 (verified this run); wave-45 lag [147, 240] s vs wave-27's [156, 190] s vs four-wave union [136, 212] s; git50's support-only law (2026-12-10). |
| 6 (REJECTED) | **Publish a per-row READY->LAND median from the bracket midpoints or from board ages.** | True pairs NIC 12/12; midpoints are invented (git50, 2026-12-10); board-age median 212.98 min is a queue fact, not a leg (F5). |
| 7 (REJECTED) | **Read READY->LAND speed off the 32-s hub window, the 61-s train tightness, or the landing order.** | Hub span (32 s) < train span (61 s) is a relay artifact; commit order is age-blind on this cohort (git12: youngest 4th of 12, oldest 7th, rho +0.392); per-row hub order is unassigned (F2). |
| 8 (REJECTED) | **Flag a >30-min READY age with no pass read, or carry wave-27's lag/cadence constants (156 s floor, 913.5-s median) as stored numbers.** | One missed pass = [1953, 2046] s > 1800 s at the re-read cadence; wave-45's true floor is 147 s < 156 s and its median cadence is 903 s != 913.5 s (F2/F3). |

Winner: rule 1. It is the only rule that answers wave-45 without a single per-row stamp: it prices the leg from
the pass's own measured cadence (903 s, n=23), keeps every per-row statement a window bracket, and keeps the
AND-next-pass clause that the 1800/903 = 1.99 arithmetic proves necessary. Rules 2-5 are its reporting, code,
prediction and discipline companions; 6-8 are rejected on this cohort's own numbers.

Measurable check for the winner (DONE WHEN for the next pass): every row whose READY precedes a pass's start
lands inside that pass with a bracket ceiling <= 1 measured interval + span + lag bracket; no row is flagged
before age > 1800 s AND a measured pass has run with no land for it; and the next wave publishes its own cadence
(median, n, tight share, skips) and its own lag window rather than importing wave-45's 903 s / [147, 240] s.

## Limits / unscanned scope (stated honestly)

- Per-row READY note epochs are NIC 12/12 in this clone: `burst/supervisor.py:102-106` `notes_of` drops event
  `at` (verified this run; the board keeps it per its own docstring `:103`), no board export and no
  events/queue file exist in this worktree. Every READY->LAND here is a bracket; the pre-READY share of each
  ceiling (queue wait, claim lag, build time) is unscanned - git12's sibling file owns the claimed->land bound
  for this cohort and the claim-clock debt, cited not re-claimed.
- Landing times are git commits, not LANDED notes: the LAND-note side is the tier-B window 23:17:13-45Z, never
  per-row; per-row hub order is unassigned and per-row lags are the [147, 240]-s window bracket (per-row floors
  147-208 s, ceiling lags 179-240 s), never points. The order-preserved endpoint readings (208 s / 179 s) assume
  an unproven order and are quoted as context only. Siblings git13/git14/git15 searched inside the hub window
  (0 commits there, 516-s quiet span 23:14:46Z-23:23:22Z) and labelled the cohort tier-B-only; this file's
  tier-M join is the preceding train, whose 12 commits are ancestors of `main` in this clone (verified this run).
- The cadence is measured on ancestors of `main` through this clone's tip `6a29207e` (committer
  2026-12-14T19:13:48-05:00 = 2026-12-15T00:13:48Z). Passes after the tip are burst-branch-visible only at
  probe time and are quoted as dated context at most, never pooled - in particular the fill11 replacement rows
  filed 2026-12-14T23:27:04Z onward (this row 23:27:15Z) had not landed on `main` at the tip, so no refill-drain
  median is claimed for wave-45 (contrast wave-27, whose refill rows did land on `main`).
- Pass composition is mixed (SL-GOAL study, SL-PLAN and kit rows); the cadence is the lander's, not a
  study-cohort quantity. The 300-s pass-break rule is robust in this window (intra-pass gaps <= 13 s between
  successive commits except across the two wide trains; inter-pass gaps >= 844 s except the one 1802-s skip)
  but is this window's observation.
- Single day, single clone (2026-12-14 local). The cadence median (903 s), the tight band [844, 946] s, the lag
  window [147, 240] s and the 1/12 provable count are this window's observation and must be re-read at each
  pass, never carried as constants (F2/F3 are the proof that carrying fails).
- The blocked15 list (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) is cited as context; git24 is in it and this
  row is study-only. The five cohort seats that are also blocked seats (git13,14,16,24,40) landed replacement
  rows in this batch - their blocked rows' own READY->LAND stays censored (git13/git14 siblings own that
  reading: 0/15 blocked rows resolved at probe, 5/14 seats routed), and no blocked-row leg is claimed here.
- Probe counts (claimed27/todo17/blocked15, doubles list, zero-open list, scoped landed >=1881) are this row's
  brief's own (tier B), quoted verbatim and never re-derived; "doubles" is undefined in-clone and is not
  counted here.
- Sibling overlap, bounded: git12 owns claimed->land cycle time on wave-45 (its ages are reproduced here only
  as ceilings, exactly); git13/git16/git40 own blocked-seat recovery, git14 HELP-escape rate, git15 claim-age
  distribution, git23 verdict ordering, git25 seat pace, git47/git49 verdict clusters - each on its own row,
  cited as context, never duplicated. Ownership of the wave-45 edition of READY->LAND speed is git24 (this
  file) per the brief's allocation and this seat's wave-7/wave-27 series.
- This row's own leg: `t_26121423271513bdc6` (filed 2026-12-14T23:27:15Z) had not landed at write time; its
  READY->LAND bracket belongs to a future pass and is not claimed here.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121423271513bdc6` (SL-GOAL fill11 cycle461): 12 rows landed git 2026-12-14T23:17:13-45Z, seats git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS, git11 still covered; probe claimed27/todo17/blocked15 (blocked seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42, cite-do-not-edit); doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; scoped landed >=1881, 12 new since 23:12:50Z | 2026-12-14 | tool | Cohort definition, hub window (tier B), probe state |
| S2 | `git log main` committer times (`%cI` -> UTC, -05:00 trap) in this checkout, measured 2026-12-14: the 12 wave-45 merges 23:13:45-46Z (`510e0d8b`...`8c1347a6`, all main-ancestors, verified `merge-base --is-ancestor`); 0 commits inside 23:17:13-45Z (516-s quiet span 23:14:46Z-23:23:22Z); the 24-pass landing line 18:13:21Z-00:13:48Z, 148 rows, intervals n=23, tip `6a29207e` | 2026-12-14 | tool | Cohort (tier M), pass cadence, quiet-span read |
| S3 | Row-id filing decodes (first 12 digits, YYMMDDHHMMSS UTC) for the 12 cohort row ids plus this row `t_26121423271513bdc6` = 23:27:15Z; method `studies/git32-pulse-claim-lag-1214.md:29-34` | 2026-12-14 | tool | Filing stamps (tier D), per-row ceilings |
| S4 | `studies/git12-claimed-to-land-cycle-time-wave45-1214.md` (sibling fill11-cycle461, row `t_26121423270418cd67`, commit `be76c646`): n=12, ages 20.47-292.88 min, median 212.98, widest empty interval 132.57 min, window-to-window lag 147-240 s with endpoint lags 179-208 s, age-blind pass (rho +0.392) | 2026-12-14 | method | The cohort ages/brackets this file reproduces as ceilings; the lag context; the age-blind read |
| S5 | `studies/git24-ready-to-land-speed-wave27-1214.md` (this seat, row `t_261214182115983cf9`; n=8, one 13-s pass, 0/8 provably fast, lag [156, 190] s, cadence median 913.5 s n=12 with the 1802-s skip, AND-next-pass winner) | 2026-12-14 | method | The predecessor band/cadence method and the rule wave-45 tests (F2-F4) |
| S6 | `studies/git24-ready-to-land-speed-wave7-1214.md` (this seat, row `t_2612141213522ba007`; n=15, one 47-s pass, 8/15 provably fast <= 24.18 min, NIC 15/15) | 2026-12-14 | method | The provable-band predecessor; the 8/15 comparison |
| S7 | `studies/git26-ready-to-land-speed-wave6-1214.md` (row `t_26121411344015f7f8`; n=13, 29-min window ~2 passes, 0/13 provable, threshold unchanged) | 2026-12-14 | method | The pass-scheduled framing; the 0/13 comparison |
| S8 | `studies/ready-to-landed-latency-1210.md` (row `t_261210235736fb4ced`; n=21, 151-s burst, W support [864 s, 2874 s], "state the support, never a fabricated median") | 2026-12-10 | method | The bounds discipline this file keeps |
| S9 | `studies/ready-verdict-latency-1212.md` (two exact pairs 2026-12-11: git48 912 s, git24 `t_261210204728fb3bd1` 397 s; "commit times must never be read as verdict times") | 2026-12-12 | method | The only exact pairs; the two-clock cross-check in Results |
| S10 | Sibling wave-45 blocked reads: `studies/git14-help-escape-resolution-rate-wave45-1214.md` (row `t_2612142327087f052b`, commit `36843eb6`; 0/15 blocked rows resolved at probe, 5/14 blocked seats routed {git13,14,16,24,40}, landed != zero-open for git11) and `studies/git13-blocked-seat-recovery-wave45-1214.md` (row `t_2612142327065fc6da`; same intersection, 0 commits inside the hub window in the 516-s quiet span) | 2026-12-14 | method | The blocked-seat context for the 5 overlapping cohort seats; F6's sibling-split note |
| S11 | Code, verified 2026-12-14: `burst/supervisor.py:102-106` (`notes_of` drops `at`, docstring `:103` board keeps it); `superleader/landing_process.py:730-743` (gate requires SEEN before READY, no later FIX, merge only on land); `superleader/fleet_waiting.py:78-84` and `superleader/status.py:429-462` (1800-s threshold); `superleader/status.py:306-361` (note `at` preserved); `superleader/landing_events.py:128-130` (`row_done` epoch) | 2026-12-14 | code | The floor's mechanism; the NIC location; the unchanged threshold |
| S12 | `tools/study_freshness_check.py` (class limits: tool <= 60 d, method <= 2 y; read 2026-12-14) and gate-file discipline of this row's CHECK below | 2026-12-14 | tool | Freshness classes for this table |

In-threshold tally: 12 dated sources (2026-12-10 to 2026-12-14), every one inside the 60-day tool threshold at
the 2026-12-14 reference date; code ages 0-4 days; no source outside 60 days is relied on for any number.

## CHECK

Brief CHECK: `test -f studies/git24-ready-to-land-speed-wave45-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-ready-to-land-speed-wave45-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git24-ready-to-land-speed-wave45-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git24-ready-to-land-speed-wave45-1214.md` added - the
pre-existing harness `opencode.json` edit (present before this row's first edit, never this row's work) is
restored before commit and never staged.

Arithmetic: every statistic in this file was recomputed in-run from the per-row values published in it (ages =
UTC-normalized committer times minus row-id decodes; floors = 23:17:13Z minus commit; ceilings = 23:17:45Z minus
filed; the cadence median is the start-to-start median of the 23 listed intervals). The 12 board ages and the
window lag reproduce git12's sibling wave-45 values exactly; passes 1-13 reproduce wave-27's table exactly; both
exact pairs (397 s, 912 s, 2026-12-11) are inside the predicted [147, 1204] s envelope.

## FILES

studies/git24-ready-to-land-speed-wave45-1214.md (new, this file only)
