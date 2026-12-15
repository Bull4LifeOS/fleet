# SL-GOAL study: git44 seat wave-51b pace — one 25-seat 92 s train at 2026-12-15T00:58:43Z; row clock is pickup-index linear at R2 = 0.9984 (n = 25), git44's own leg is ordinary (31.75 row / 45.43 seat min, fit deviation -3.63), and its medians are subset-fragile (32.72 -> 83.22 min on the landed-23 subset)

Slug: `git44-seat-wave51b-pace-1214` · Seat: git44 · Row: `t_26121501123827c595` · Fill25, cycle470

Study date: 2026-12-15. Reference date for freshness: 2026-12-15. Freeze (HEAD in this worktree): `0497e03` 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z, which is also the latest burst-tagged committer stamp in the `--all` scan this run (2438 strict-tag commits, 292 trains at the >300 s split). Cohort: the wave-51 probe relayed in this row's brief (tier B, 2026-12-15), which emptied 25 seats (git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; hub window 2026-12-15T01:02:25-01:03:16Z, 23 rows landed plus git11,git28 routing-out, proofs PASS; claimed19/todo8/blocked15; scoped landed >=1937, 23 new since 2026-12-15T01:02:24Z).

FILES: studies/git44-seat-wave51b-pace-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit present before this row's first edit; it is not row work, is restored before staging, and is never committed by this row (same handling as `studies/git25-seat-wave50-pace-1214.md`, 2026-12-15).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one study for seat git44 in fill25 cycle470, allocation `git44-seat-wave51b-pace`: seat wave-51 second-cohort pace. git44's seat emptied at the wave-51 probe (tier B, this brief, 2026-12-15) among 25 zero-open seats. What was git44's wave-51 pace on three clocks — row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit train it joined) — with refill lag kept separate, is wave-51 one sweep or 25 independent paces, what do the second-cohort sensitivities (brief landed-23 subset, second half of train order) do to the medians, and what is censored? Constraint: per-row claim/SEEN/READY/hub-LANDED instants are NIC in this clone, so filed->commit is an upper bound on claim->commit and no claim point is reported. Deliverable: this one file; no code, no other study touched, no engine/bot edit. DECIDED: "second cohort" (51b) follows the `studies/git28-seat-claim-age-distribution-wave51b-1214.md` precedent (2026-12-15) — the second-cohort read of the one wave-51 event from this seat, pricing the full in-clone train with the brief's landed-23 subset as a stated sensitivity; no new cohort partition is invented. git41 (wave-51 first) and git45 (wave-51c third) own their own-seat reads in sibling cycle470 rows — absent from this clone at filing, cited gap-only, not duplicated beyond the shared train git44's pace comparison needs.
- **BEST:** reuse-after-audit, extend the gap. The three-clock method and discipline (claim instants NIC, filed->commit an upper bound, clocks never pooled, return = row clock + refill lag, train split >300 s, pickup index = train starts survived) are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and applied on this seat by `studies/git44-seat-wave48-pace-1214.md` (2026-12-15), on the wave-50 train by `studies/git25-seat-wave50-pace-1214.md` (2026-12-15). The wave-48 study left this seat censored (resolving commits absent at its freeze); they are since landed. Gap owned here: wave-51 is the largest priced train to date (n = 25, eight filing fills in one train — priced on the pace clocks, not only on claim-age bands as in `studies/git28-seat-claim-age-distribution-wave51b-1214.md`, 2026-12-15), git44's trajectory gains its wave-51 point (#40 all-era strict-tag this run = windowed point #7 on the wave-48 study's counting), and the refill-lag-by-filing-fill split (cycle466 trio ~13.68 min vs cycle467 ten ~8.55 min) is priced on this fleet's first 25-seat train.
- **DATA:** measured 2026-12-15 in this worktree at freeze HEAD `0497e03` (2026-12-15T01:43:42Z), stdlib `datetime`/`statistics` over `git log --all` (2438 commits matching the strict `(burst agent <seat>, row t_...)` subject tag, committer clocks converted to UTC; seat attribution by exact tag, never substring). Tier M: the 25-commit wave-51 train `f6dfc33^..a2009ec`, 2026-12-15T00:58:43-01:00:15Z (92 s), seats exactly the brief's zero-open 25; each seat's previous strict-tag landing supplies seat clock and refill lag; train starts from the >300 s clustering of all 2438. Tier D (row-id decode, first 12 digits YYMMDDHHMMSS UTC): cohort rows filed 2026-12-14T22:11:50Z (git9) to 2026-12-15T00:37:34Z (git31); this row `t_26121501123827c595` filed 2026-12-15T01:12:38Z. Tier B (this brief, relayed, never recomputed): hub window 01:02:25-01:03:16Z, 23 landed + git11,28 routing-out, claimed19/todo8/blocked15, doubles git1,2,3,10,21,24,27, blocked15/14 seats cited not edited, scoped >=1937. Tier NIC: claim/SEEN/READY instants (`burst/supervisor.py:102-106` drops note event `at`, re-read 2026-12-15).
- **PLAN:** (1) confirm slug free and this file absent; (2) scan `--all` strict-tag commits, cluster trains at >300 s, confirm the wave-51 train and its seat set; (3) per seat measure row clock, seat clock, refill lag, pickup index, decomposition check; (4) fit row clock on pickup (all-25, landed-23 sensitivity, leave-git44-out, second-half-train-order sensitivity); (5) extend git44's trajectory and price its refill-cluster split; (6) price post-wave returns as censored at the freeze; (7) ranked recipe with deciding numbers; (8) limits/unscanned scope; (9) checker sub-agent runs the brief CHECK and full suite before close.
- **DONE-10/10:** file exists non-empty; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; >= 5 dated citations; brief CHECK `test -f studies/git44-seat-wave51b-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-seat-wave51b-pace-1214.md) -ge 5 && python3 -m pytest -q` passes; `python3 tools/study_freshness_check.py studies/git44-seat-wave51b-pace-1214.md --today 2026-12-15` exits 0 with no STALE line; `git status` shows only this one new file as row work; full suite pass count pasted with the result.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15; same absence recorded by `studies/git28-seat-claim-age-distribution-wave51b-1214.md:11`, 2026-12-15), so per in-tree precedent the note ships inside the deliverable ahead of the body and no door pass is claimed.

## Question

git44's seat emptied at the wave-51 probe (tier B, 2026-12-15T01:02:25-01:03:16Z) among 25 zero-open seats; in git the same 25 seats are one landing train of 25 commits at 2026-12-15T00:58:43-01:00:15Z (tier M, measured this run). **What was git44's wave-51 pace — row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the train it joined) — with refill lag reported separately; is wave-51 one sweep or 25 independent paces; what do the second-cohort sensitivities (landed-23 subset, second half of train order) do to the medians; and what is censored?** This replacement row (`t_26121501123827c595`) was filed 2026-12-15T01:12:38Z, 805 s after git44's wave-51 commit on the commit clock. End in a ranked rule with deciding numbers.

Pace is defined on three clocks, never pooled (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14): (a) **row clock** — filed->commit; (b) **seat clock** — the same seat's previous landing->this landing; (c) **wave clock** — which commit train the landing joined. A fourth quantity, kept separate: **(d) refill lag** — filed minus the same seat's previous landing commit, so seat clock = refill lag + row clock exactly. Claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-15); filed->commit is an upper bound on claim->commit.

## Method

Row sets and time fields (all UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub relayed, NIC = not in clone):

- **Wave-51 cohort (primary, n = 25):** the 25 contiguous commits `f6dfc33^..a2009ec` at 2026-12-15T00:58:43-01:00:15Z, one single-file studies commit per seat, seats exactly the brief's zero-open list (tier B list vs tier M train agree 25/25), each seat's previous strict-tag landing supplying its seat clock and refill lag. Seat attribution uses the exact `(burst agent <seat>,` subject tag, never a substring (git4 must not match git40).
- **Sensitivities (stated, never pooled into the primary):** (i) **landed-23** = train minus git11, git28 (the brief's two routing-out seats, both of which carry train commits in-clone — priced, not assumed away, per `studies/git28-seat-claim-age-distribution-wave51b-1214.md`, 2026-12-15); (ii) **second half of train order** = commits 13-24 of the train (n = 12, exploratory partition of this second-cohort file; train order is commit order, never quoted as hub order); (iii) leave-git44-out for the own-seat fit.
- **Prior-wave comparators (cited):** wave-50 train n = 10, 19 s (`studies/git25-seat-wave50-pace-1214.md`, 2026-12-15); wave-48 predecessor batch n = 6, 9 s, this seat's point #6 there (`studies/git44-seat-wave48-pace-1214.md`, 2026-12-15); pooled pickup slope 15.69 min/train, n = 58 (cited via the wave-50 study, 2026-12-15).
- **Time fields:** `filed` = row-id decode (D); `landed_commit` = committer stamp -> UTC (M); `seat clock` = landed_commit minus this seat's own previous landing commit (M); `refill lag` = filed minus previous landing commit (D - M, identity seat clock = refill lag + row clock, signed); `hub LANDED` per row is NIC — the brief gives a cohort hub window only, so the commit->hub bracket is cohort-level ([130, 273] s, recomputed below).
- **Bands (named before computing, carried from the wave-50 study, 2026-12-15):** train split on gaps > 300 s; row clock fresh <= 100 min, carried > 100 min, long >= 240 min reported alongside; pickup index = burst-tagged train starts `s` (all-era `--all` clustering, >300 s split) with `filed <= s <= landed_commit`; a leg with no resolving commit by the freeze is censored ("> X s"), never pooled.
- **Statistics:** median, p25/p75 (inclusive linear interpolation), OLS of row clock on pickup index with R2, stdlib arithmetic on unrounded seconds; table values rounded to 2 dp after fitting.
- **Freeze / censoring:** HEAD `0497e03` at 2026-12-15T01:43:42Z = latest burst-tagged stamp in the `--all` scan; legs after the wave-51 train are priced against it, not against HEAD ancestry alone, and labelled tier M (`--all`).

## Results

### R1 — wave-51 cohort, the 25 seat commits in one train (tier M stamps, tier D filings)

| idx | Seat | Commit | Filed (D) | Landed commit (M) | Row clock (min) | Seat clock (min) | Refill lag (min) | Pickup |
|---:|---|---|---|---|---:|---:|---:|---:|
| 0 | git11 | `f6dfc33` | 2026-12-15T00:37:18 | 2026-12-15T00:58:43 | 21.42 | 29.58 | 8.17 | 2 |
| 1 | git28 | `58b0371` | 2026-12-15T00:27:23 | 2026-12-15T00:58:47 | 31.40 | 45.08 | 13.68 | 3 |
| 2 | git13 | `48f8ac5` | 2026-12-15T00:37:21 | 2026-12-15T00:58:50 | 21.48 | 30.05 | 8.57 | 2 |
| 3 | git14 | `5ec2126` | 2026-12-15T00:37:23 | 2026-12-15T00:58:53 | 21.50 | 29.97 | 8.47 | 2 |
| 4 | git19 | `d6922bf` | 2026-12-15T00:37:31 | 2026-12-15T00:58:58 | 21.45 | 30.02 | 8.57 | 2 |
| 5 | git17 | `85cc970` | 2026-12-15T00:37:28 | 2026-12-15T00:59:01 | 21.55 | 30.18 | 8.63 | 2 |
| 6 | git18 | `c7e7b33` | 2026-12-15T00:37:29 | 2026-12-15T00:59:04 | 21.58 | 30.20 | 8.62 | 2 |
| 7 | git16 | `8f2214c` | 2026-12-15T00:37:26 | 2026-12-15T00:59:06 | 21.67 | 30.20 | 8.53 | 2 |
| 8 | git20 | `aca5cf2` | 2026-12-15T00:37:32 | 2026-12-15T00:59:07 | 21.58 | 30.08 | 8.50 | 2 |
| 9 | git47 | `745d7ce` | 2026-12-14T23:27:19 | 2026-12-15T00:59:09 | 91.83 | 104.38 | 12.55 | 7 |
| 10 | git41 | `f3b4461` | 2026-12-14T22:41:46 | 2026-12-15T00:59:11 | 137.42 | 150.60 | 13.18 | 10 |
| 11 | **git44** | **`339b88a`** | **2026-12-15T00:27:28** | **2026-12-15T00:59:13** | **31.75** | **45.43** | **13.68** | **3** |
| 12 | git43 | `c869ea9` | 2026-12-14T23:12:48 | 2026-12-15T00:59:16 | 106.47 | 120.70 | 14.23 | 8 |
| 13 | git42 | `750f24c` | 2026-12-14T23:12:46 | 2026-12-15T00:59:18 | 106.53 | 120.70 | 14.17 | 8 |
| 14 | git45 | `0ebc5e6` | 2026-12-14T22:54:08 | 2026-12-15T00:59:20 | 125.20 | 134.17 | 8.97 | 9 |
| 15 | git50 | `80eb215` | 2026-12-14T23:12:49 | 2026-12-15T00:59:23 | 106.57 | 120.72 | 14.15 | 8 |
| 16 | git46 | `75501aa` | 2026-12-14T22:41:48 | 2026-12-15T00:59:40 | 137.87 | 151.03 | 13.17 | 10 |
| 17 | git31 | `f742805` | 2026-12-15T00:37:34 | 2026-12-15T00:59:51 | 22.28 | 31.20 | 8.92 | 2 |
| 18 | git48 | `bbac840` | 2026-12-14T22:54:09 | 2026-12-15T00:59:58 | 125.82 | 135.32 | 9.50 | 9 |
| 19 | git49 | `1b2efb3` | 2026-12-14T23:27:21 | 2026-12-15T01:00:01 | 92.67 | 105.67 | 13.00 | 7 |
| 20 | git12 | `0649f6c` | 2026-12-15T00:37:19 | 2026-12-15T01:00:06 | 22.78 | 31.10 | 8.32 | 2 |
| 21 | git9 | `4156c46` | 2026-12-14T22:11:50 | 2026-12-15T01:00:08 | 168.30 | 181.45 | 13.15 | 12 |
| 22 | git34 | `69fdced` | 2026-12-15T00:27:27 | 2026-12-15T01:00:10 | 32.72 | 46.37 | 13.65 | 3 |
| 23 | git40 | `615dfcf` | 2026-12-14T23:27:18 | 2026-12-15T01:00:13 | 92.92 | 106.15 | 13.23 | 7 |
| 24 | git33 | `a2009ec` | 2026-12-14T23:37:02 | 2026-12-15T01:00:15 | 83.22 | 91.27 | 8.05 | 6 |

Row ids (tier D): git11 `t_2612150037185f5859`, git28 `t_261215002723052c7a`, git13 `t_2612150037211745cf`, git14 `t_2612150037238b1c81`, git19 `t_261215003731adebea`, git17 `t_261215003728e7ed1c`, git18 `t_2612150037290b1199`, git16 `t_261215003726e4f76a`, git20 `t_261215003732687676`, git47 `t_26121423271997031f`, git41 `t_2612142241469b245b`, git44 `t_2612150027280b9d1c`, git43 `t_261214231248a7133f`, git42 `t_2612142312465fcfab`, git45 `t_26121422540849c5fb`, git50 `t_261214231249dd17e0`, git46 `t_26121422414833a36f`, git31 `t_261215003734384648`, git48 `t_261214225409896a34`, git49 `t_261214232721c470ef`, git12 `t_2612150037191f1c4d`, git9 `t_261214221150cf6670`, git34 `t_2612150027278d565b`, git40 `t_261214232718df9c3b`, git33 `t_261214233702a798a0`.

Pass shape (n = 25): train span 92 s (00:58:43Z->01:00:15Z), internal gaps 1-17 s (median 3 s; the one 17 s gap sits between git50 idx15 and git46 idx16) — one train at the >300 s split (292 trains all-era to the freeze; the previous train is wave-50 at 2026-12-15T00:43:57Z, n = 10, train-start gap 886 s; the next trains are 2026-12-15T01:13:43Z n = 6 and 01:28:40Z n = 8, start-start gaps 900 s and 897 s — the ~15 min cadence holds across three intervals). Row clocks median 32.72 min, range 21.42-168.30 min. Seat clocks median 46.37 min, range 29.58-181.45 min. Refill lags all positive: 8.05-14.23 min, median 9.50 min (25/25 >= 0 — no still-covered overlap in this train, unlike wave-50's git6). Decomposition seat = refill + row holds on 25/25 seats with 0 s deviation (git44: 821 + 1905 = 2726 s). Hub bracket [130, 273] s (window start 01:02:25Z minus last commit 01:00:15Z = 130 s; window end 01:03:16Z minus first commit 00:58:43Z = 273 s; tier B window vs tier M commits, cohort-level only). git44's own commit (`339b88a` 00:59:13Z) sits 192-243 s before the hub window — inside the cohort bracket, not a per-row hub lag.

### R2 — clock distributions and subset sensitivities (n stated on every row)

| Clock / subset | n | min | p25 | median | p75 | max |
|---|---:|---:|---:|---:|---:|---:|
| Row clock, all-25 (min) | 25 | 21.42 | 21.58 | **32.72** | 106.53 | 168.30 |
| Row clock, landed-23 sensitivity (min) | 23 | 21.45 | — | **83.22** | — | 168.30 |
| Row clock, second half of train order (min) | 12 | 22.28 | — | **99.72** | — | 168.30 |
| Row clock, first half of train order (min) | 13 | 21.42 | — | **21.58** | — | 137.42 |
| Seat clock, all-25 (min) | 25 | 29.58 | 30.20 | **46.37** | 120.70 | 181.45 |
| Seat clock, landed-23 (min) | 23 | 29.97 | — | **91.27** | — | 181.45 |
| Seat clock, second half of train order (min) | 12 | 31.10 | — | **113.43** | — | 181.45 |
| Refill lag, all-25 (min) | 25 | 8.05 | 8.57 | **9.50** | 13.23 | 14.23 |
| Refill lag, cycle467 fill only (min) | 10 | 8.17 | — | **8.55** | — | 8.92 |
| Refill lag, cycle466 fill only (min) | 3 | 13.65 | — | **13.68** | — | 13.68 |
| Refill lag, pre-2026-12-15 fills (min) | 12 | 8.05 | — | **13.16** | — | 14.23 |
| Pickup index, all-25 (trains survived) | 25 | 2 | 2 | **3** | 8 | 12 |
| Train internals: 24 inter-landing gaps (s) | 24 | 1 | — | **3** | — | 17 |

Subset rates: row clock fresh (<=100 min) 17/25 = 68.0% all-25 (15/23 = 65.2% landed-23; 11/13 first half vs 6/12 second half); carried 8/25; long band (>=240 min) 0/25 on every subset. Cohort row-clock seat-minutes sum to 1687.97 min = 28.13 seat-hours (1635.15 min on landed-23). The same seats' immediately previous legs had row clocks of 21.02-270.37 min, median 77.12 min (n = 25) — the wave-51 collapse is milder than wave-50's (243.56 -> 91.42 min medians, cited) because several previous legs were themselves recent short trains; batch form still dominates, but the previous-leg median is not quoted as a pace predictor (Limit L6).

Median fragility is the second-cohort deciding fact: removing the brief's two routing-out seats (git11 row 21.42, git28 row 31.40 — both in the young cluster) moves the row median 32.72 -> 83.22 min (+50.50) and the seat median 46.37 -> 91.27 min, with no change to the pickup fit (R3). Quoting any one of {32.72, 83.22, 99.72, 21.58} as "the wave-51 median" without its subset is a false statement about the same train.

### R3 — row clock is pickup-index linear inside the wave (n = 25, R2 = 0.9984)

| Fit | Slope (min/train) | Intercept (min) | R2 | n |
|---|---:|---:|---:|---:|
| **This study, wave-51 all-25 (2026-12-15)** | **14.61** | **-8.46** | **0.9984** | **25** |
| Landed-23 sensitivity (minus git11, git28) | 14.58 | -8.15 | 0.9986 | 23 |
| Leave-git44-out | 14.58 | -8.14 | 0.9986 | 24 |
| Second half of train order only | 14.64 | -8.19 | 0.9979 | 12 |
| First half of train order only | 14.37 | -8.04 | 0.9982 | 13 |
| Wave-50 cohort, cited (2026-12-15) | 15.30 | -13.26 | 0.9935 | 10 |
| Pooled reference, cited via wave-50 study | 15.69 | -14.35 | 0.989 | 58 |

Wave-51's slope (14.61 min/train) sits within 1.08 min/train of the pooled reference (15.69) and 0.69 below wave-50's single-train slope (15.30); the fit is invariant to subset (slopes 14.37-14.64 across all five cuts) even though the medians are not. git44 itself: pickup 3 predicts 35.38 min vs measured 31.75 min (deviation -3.63 min, -10.3% of its leg) — ordinary, in the same band as git28 (-3.98, same pickup, same cycle466 fill) and git33 (+4.01, pickup 6; the largest absolute deviation in the train). The two ends of the law: git11 (pickup 2, deviation +0.65) and git9 (pickup 12, predicted 166.87 vs 168.30, deviation +1.43). A row's wave-51 pace was fixed by how many train starts it survived — its filing cluster — not by its seat: the eight filing clusters (2026-12-14T22:11:50Z git9 alone; 22:41:46-48Z git41,git46; 22:54:08-09Z git45,git48; 23:12:46-49Z git42,git43,git50; 23:27:18-21Z git40,git47,git49; 23:37:02Z git33; 2026-12-15T00:27:23-28Z git28,git34,git44; 00:37:18-34Z ten cycle467 seats) span 145.73 min of filing time and resolve inside one 92 s train.

### R4 — git44's own seat pace, extended trajectory (tier M; shas shared with the wave-48 study)

The wave-48 study's windowed points #1-#6 (`studies/git44-seat-wave48-pace-1214.md`, 2026-12-15) are all-era strict-tag points #34-#39 recomputed this run; the wave-51 leg is windowed #7 = all-era #40 of 40 git44 landings to the freeze.

| Windowed # (= all-era #) | Commit | Time (UTC) | Row clock (min) | Seat clock (min) | Refill lag (min) |
|---|---|---|---:|---:|---:|
| 1 (=34) | `079345f` | 2026-12-14T08:44:27 | 106.93 | — | — |
| 2 (=35) | `810ee57` | 2026-12-14T09:44:24 | 50.92 | 59.95 | 9.03 |
| 3 (=36) | `3f4e5b6` | 2026-12-14T14:13:16 | 255.03 | 268.87 | 13.83 |
| 4 (=37) | `7a04b72` | 2026-12-14T18:45:11 | 262.50 | 271.92 | 9.42 |
| 5 (=38) | `f996f5a` | 2026-12-14T23:29:21 | 272.75 | 284.17 | 11.42 |
| 6 (=39) | `15098ca` | 2026-12-15T00:13:47 | 36.70 | 44.43 | 7.73 |
| 7 (=40) | `339b88a` | 2026-12-15T00:59:13 | **31.75** | **45.43** | **13.68** |

| Metric | Value | n | Basis |
|---|---|---:|---|
| git44 wave-51 row clock | 1905 s (31.75 min) | 1 | filed 2026-12-15T00:27:28Z (`t_2612150027280b9d1c`) -> `339b88a` 00:59:13Z |
| git44 wave-51 seat clock | 2726 s (45.43 min) | 1 | previous landing `15098ca` 2026-12-15T00:13:47Z; decomposition 821 + 1905 = 2726 s, 0 s deviation |
| git44 pickup deviation | -3.63 min (-10.3%) | 1 | fit predicts 35.38 min at pickup 3 |
| git44 active-window seat-gap median, Dec 10-15 | 5735 s (95.58 min) | 37 gaps | recomputed this run, strict-tag |
| Wave-51 seat clock vs own median | 0.48x median; 0.24x the 2x trigger (11470 s) | 1 | ordinary, not a stall and not fast |

Read against its own history, git44's wave-51 leg repeats its wave-48-leg shape (row 36.70 -> 31.75 min, seat 44.43 -> 45.43 min, both pickup 3) immediately after three consecutive long legs (255.03, 262.50, 272.75 min rows; seat clocks 268.87-284.17 min). The seat did not get faster; its filing fill landed it three train-starts from the sweep instead of eighteen. Windowed row clocks #1-#7 span 31.75-272.75 min (8.59x), fresh (<=100 min) 3/7, long (>=240 min) 3/7 — at this n no seat trait is readable, exactly as the wave-48 study warned at n = 6 and as the wave-50 study found on git25 (2026-12-15).

### R5 — returns after wave-51, to the freeze (tier M `--all`, censored at 2026-12-15T01:43:42Z)

- **1/25 cohort seats returned** to a new strict-tag landing between their wave-51 commits and the freeze: git28 (`58b0371` 00:58:47Z -> `0497e03` 01:43:42Z, seat clock 44.92 min). The other 24 seats are censored at >2607 s (>= 43.45 min; the latest wave-51 commit is 2607 s before the freeze stamp), a lower bound never pooled as a point.
- **This replacement row** (`t_26121501123827c595`, filed 2026-12-15T01:12:38Z) sits 805 s (13.42 min) after git44's wave-51 commit `339b88a` (00:59:13Z) on the commit clock — inside git44's own refill range (7.73-13.83 min over windowed points #2-#7) and almost identical to its cycle466 refill of 821 s. Its own refill-landed leg is censored: no git44 strict-tag landing after `339b88a` exists to the freeze (censored >1864 s from filing). Cycle470 refill landings for other seats do appear in the 01:13:43Z (n = 6) and 01:28:40Z (n = 8) trains in `--all`; git44 is in neither.

### Deciding numbers (all recomputed 2026-12-15 unless cited)

- **Wave-51 is one sweep.** n = 25, span 92 s, internal gaps 1-17 s (median 3 s), flanked by ordinary ~15 min cadence gaps (886 s before, 900 s after, train-start to train-start).
- **Pace is pickup-index linear and subset-invariant.** `row = -8.46 + 14.61 x pickup`, R2 = 0.9984 (n = 25); slopes 14.37-14.64 across landed-23, leave-git44-out and both train-order halves. Medians are not subset-invariant (R2 table): the fit is the portable number, the median is not.
- **Refill lag is set by the previous train, not the seat.** Cycle467 seats (previous landing in the 00:28:39Z train) refill in 8.17-8.92 min (median 8.55, n = 10); cycle466 seats (previous landing in the 00:13:47Z train) refill in 13.65-13.68 min (n = 3); pre-2026-12-15 fills refill at median 13.16 min (n = 12). All 25 refills positive (8.05-14.23 min) — no still-covered overlap to flag in this train.
- **Decomposition exact.** 0 s deviation on 25/25 seats; git44: 821 + 1905 = 2726 s.
- **git44's own leg is ordinary on every clock.** Row 31.75 min (fit deviation -3.63), seat 45.43 min = 0.48x its Dec 10-15 active median (5735 s, n = 37), refill 821 s. No stall trigger, no fast-seat call.
- **Returns are censored except one.** 1/25 returned by the freeze (git28, 44.92 min seat clock); 24/25 censored >2607 s. This row's refill lag (805 s) is priced; its landed leg is not.

## Findings

**F1. Wave-51 is one 92 s sweep of 25 seats, and its clock ranks every row.** 25 landings in 92 s with gaps of 1-17 s (median 3 s); row clocks disagree by up to 146.88 min (21.42-168.30) while the wave clock is identical for all 25 seats. The train, not the seat, is the unit of pace — now on the largest priced train to date (wave-50 n = 10, wave-48 predecessor batch n = 6, both cited).

**F2. Lag is pickup-index linear inside the wave at R2 = 0.9984 (n = 25), invariant to subset.** `row = -8.46 + 14.61 x pickup`; every sensitivity cut keeps the slope inside 14.37-14.64 min/train. A row's rank in wave-51 was fixed by how many train starts it survived, which its filing cluster already determined: cycle467 rows (pickup 2) land at 21.42-22.78 min; git9 (pickup 12, filed 2026-12-14T22:11:50Z) lands at 168.30 min. Same law, both ends, on 25 rows instead of 10.

**F3. The medians are subset-fragile even when the fit is not.** Row median 32.72 min (all-25) vs 83.22 min (landed-23) vs 21.58/99.72 min (train-order halves) — a 78.14 min spread of "medians" describing one train. Removing two young-cluster routing-out rows moves the median across the fresh/carried band edge. Any wave-level pace claim for wave-51 must name its subset or quote the pickup fit instead.

**F4. Refill lag clusters by filing fill (previous train), not by seat.** Cycle467 refills are tight (8.17-8.92 min, n = 10, median 8.55); the cycle466 trio refills at 13.65-13.68 min; older fills at median 13.16 min. git44's refill (821 s) is its fill's refill, and this row's refill for git44 (805 s after its wave-51 commit) repeats it. Budget a returning seat from its fill's clock, not its seat history.

**F5. git44 is neither fast nor slow; its filing fill is.** Windowed row clocks span 31.75-272.75 min (8.59x) over points #1-#7; its three long legs (255.03-272.75 min) are followed by two pickup-3 legs at 36.70 and 31.75 min with near-identical seat clocks (44.43, 45.43 min). The seat clock tracks trains survived, not seat behaviour — the same verdict this seat reached at wave-48 (2026-12-15) and git25 reached at wave-50 (2026-12-15), now with the censored wave-48 leg resolved as points.

**F6. Hub and git clocks stay separate; returns are mostly censored.** The cohort commit->hub bracket is [130, 273] s (tier B window vs tier M commits); no per-row hub lag is quoted. Post-wave returns: 1/25 by the freeze (git28 at 01:43:42Z), 24/25 censored >2607 s, so this study prices the wave-51 landing itself, not the cycle470 returns it caused — git44's own return is among the censored.

## Ranked recipe: judging git44's wave-51 pace (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Fill a zero-open seat by queue order at the next train boundary, priced by pickup index (trains survived) — never by the seat clock, a 2x-median gap alone, or any single-subset median. Budget a returning seat as row clock + its fill's refill lag.** | Wave-51: `row = -8.46 + 14.61 x pickup`, R2 = 0.9984 (n = 25), slopes 14.37-14.64 on all subset cuts (landed-23 R2 = 0.9986; second-half R2 = 0.9979); medians move 32.72 -> 83.22 min on the landed-23 cut while the fit does not move; git44 fit deviation -3.63 min on a 31.75 min leg; decomposition 0 s on 25/25; refill by fill 8.55 min (cycle467, n = 10) vs 13.68 min (cycle466, n = 3). |
| 2 | **Name the subset beside every wave median (all-train, hub-landed, train-order half); if subsets disagree, quote the pickup fit and say the median is fragile.** | Row medians: 32.72 (n = 25) / 83.22 (n = 23) / 21.58 (first half, n = 13) / 99.72 (second half, n = 12) min — same 92 s train; the landed-23 move (+50.50 min) is caused by excluding git11 (21.42) and git28 (31.40), both train commits in-clone. |
| 3 | **Price refill lag from the filing fill / previous train, separately from row clock; flag negative refills as still-covered overlaps before pooling (none in this train).** | Fill medians 8.55 min (cycle467, n = 10, range 8.17-8.92) vs 13.68 min (cycle466, n = 3) vs 13.16 min (older, n = 12); pooled median 9.50 min hides the bimodality; 25/25 positive here, contrast wave-50 git6 at -1293 s (cited, 2026-12-15). |
| 4 | **Never quote claim->landed for this cohort or this row; claim instants are NIC.** Filed->commit is an upper bound shortened by the unknown claim delay; no claim point is reported anywhere in this study. | `burst/supervisor.py:102-106` drops note event `at` (re-read 2026-12-15); git44 filed->commit bound = 1905 s. |
| 5 (REJECTED) | **Rank or stall-flag a seat by its seat-gap ratio to its own median, or predict its next leg from its previous leg.** | git44: three legs at 255.03-272.75 min rows (seat clocks 268.87-284.17 min, 2.8-3.0x its then-median) followed by two legs at 36.70/31.75 min rows (seat 44.43/45.43 min, 0.48x median) — same seat, pickup 18 -> pickup 3; wave-51 seat clock 45.43 min triggers no stall call on its own median (5735 s, n = 37). |
| 6 (REJECTED) | **Carry a prior wave's median, fresh rate or hub bracket into wave-51 as a measured fact, or quote post-wave returns as points before the freeze.** | Fresh rate: 17/25 here vs 6/10 wave-50 vs 2/6 git44 windowed (all cited) — the mix follows the filing stagger; hub bracket here is [130, 273] s, wider than wave-45's 179-208 s (cited) because train span + hub window widen it; returns 1/25 by freeze, 24/25 censored >2607 s. |

Winner: rule 1. It spends the fill from the one clock that ordered all 25 wave-51 rows identically (the train clock, 1-17 s gaps, 92 s span), priced by the pickup index that fits the cohort at R2 = 0.9984 and survives every subset cut this second-cohort file prices — including the cuts that destroy the medians (rule 2 exists because rule 1's fit is the only subset-invariant pace number in the wave). Rule 3 prices the refill term from its own clock (the fill's previous train), which is where the 8.55 vs 13.68 min split actually lives. It refuses the two wrong moves this wave invites: no stall-flagging git44 (seat clock 0.48x its own median, fit deviation -3.63 min, F5) and no quoting a single wave-51 median (F3). Rule 4 keeps the two clocks honest; rules 5-6 are rejected on this cohort's own numbers — not on taste.

Measurable check for the winner (follow-up row): when the cycle470 refill rows filed after this probe land (git44's included), measure row clock, seat clock and refill lag per seat for these 25 seats. Rule 1 predicts return = row clock + refill lag with 0 s deviation again (allowing a flagged negative refill for any still-covered seat), row clocks ordered by pickup index, and refill lags clustered by filing fill; if instead seat history reasserts (previous-leg order preserved) or a single unlabelled median proves subset-stable, rule 1 fails on its own deciding numbers.

## Limits / unscanned scope (stated honestly)

- **L1. Hub legs NIC per row.** No board DB and no network in this clone; per-row claim, SEEN, READY, FIX and hub-LANDED instants are not stored (`burst/supervisor.py:102-106` drops the note event `at`; re-read 2026-12-15), so filed->landed commit is the upper bound on claim->landed and only the cohort commit->hub bracket [130, 273] s is quoted. The landed_commit convention (committer stamp as landing instant) is a commit-clock reading; a push-batch artefact (commit time = push time for a whole train) cannot be excluded in-clone, as the 1-17 s internal gaps suggest batching. The lander/queue implementation behind the train is unscanned.
- **L2. Probe counts and routing-out are tier B.** claimed19/todo8/blocked15, the doubles list, the zero-open list, the 23-landed + git11,28 routing-out count, the blocked15 citation list, and scoped landed >=1937 are from this row's brief (2026-12-15) and were not re-read from a live board this run. The in-clone check is that the 25 train seats match the brief's zero-open list exactly; the hub classification that makes git11/git28 "routing-out" while both carry train commits (`f6dfc33`, `58b0371`) is unscanned and stated, not resolved (same discrepancy priced by `studies/git28-seat-claim-age-distribution-wave51b-1214.md`, 2026-12-15).
- **L3. Strict-tag measuring, manual-format commits unscanned.** All tier-M numbers use only subjects matching `(burst agent <seat>, row t_...)`. Commits in `--all` with manual subjects (present in this clone's later history) are excluded from trains, cadence and pickup counts; the pickup index and train counts would shift if they were counted as train starts.
- **L4. Freeze is `--all`, not HEAD ancestry, for post-wave returns.** The freeze stamp 2026-12-15T01:43:42Z is HEAD `0497e03`'s committer time and the latest strict-tag stamp in `--all`; the 01:13:43Z and 01:28:40Z refill trains are visible via `--all` branch objects, not in HEAD ancestry. Return counts (1/25) are therefore `--all` readings at that stamp; a later push could add returns not visible here, and no return is quoted as a point beyond git28's measured 44.92 min seat clock.
- **L5. Second-half-of-train-order is an exploratory partition.** Commit order in the train is a proxy for landing order (hub order inside the 51 s window is unassigned, L1); the first/second-half medians (21.58/99.72 min) price subset fragility, they are not a claimed cohort. The primary cohort remains the full dated train (n = 25) with the landed-23 sensitivity.
- **L6. Previous-leg and trajectory medians are window-relative.** git44's active median (5735 s, n = 37 gaps) and all-era point numbering (wave-51 = #40) are recomputed this run under the strict-tag rule; the wave-48 study's windowed #1-#6 mapping to #34-#39 is stated in R4. Train counts (292 all-era) are freeze-relative: later-pushed branches add trains, as prior studies recorded (2026-12-14/15, cited). No median or slope here is a fleet rate.
- **L7. Sibling wave-51 facets are gap-only, not pooled.** git41 (seat-wave51-pace, first cohort) and git45 (seat-wave51c-pace, third cohort) own their own-seat wave-51 reads in sibling cycle470 rows; their files are absent from this clone at filing and their numbers are not quoted here. The other 22 cycle470 facets (blocked-seat recovery, HELP escape, claimed-to-land, verdict timing, FIX paths, pulse-release — named in the brief, 2026-12-15) are cited gap-only from the allocation. `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15) owns the claim-age distribution of this same train on Bases A/B; this file owns the three pace clocks, refill-by-fill and the subset-fragility of pace medians, and reuses its train identification only as cited context.
- **L8. Immediate-predecessor assumption is tier M only.** Seat clocks and refills start at each seat's previous *strict-tag* landing commit. A hub landing for a seat between that commit and its wave-51 row would shorten the true seat clock and refill; hub per-row stamps are NIC in this clone, so seat clocks are labelled commit-clock readings everywhere they are used, and this row's 805 s refill inherits the same caveat.

## Sources (dated; reference date 2026-12-15; all tool-class sources inside 60 days)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_26121501123827c595`, SL-GOAL fill25 cycle470, allocation git44 seat-wave51b-pace): 25 seats emptied git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50 (proofs PASS); hub 2026-12-15T01:02:25-01:03:16Z, 23 landed + git11,28 routing-out; probe claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; blocked15/14 seats cited not edited; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | 2026-12-15 | tool (60 d) | Wave, cohort, probe, scope |
| S2 | `git log --all` measured this run at freeze HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z): 2438 strict-tag commits, 292 trains; wave-51 train `f6dfc33^..a2009ec` 00:58:43-01:00:15Z, 25 commits with subjects and row ids; per-seat previous landings; 40 git44 landings; refill trains 01:13:43Z n = 6, 01:28:40Z n = 8; git28 return `0497e03` 01:43:42Z | 2026-12-15 | tool (60 d) | All tier-M instants, train shape, censor stamps |
| S3 | Row-id decodes (tier D) computed this run: this row `t_26121501123827c595` filed 2026-12-15T01:12:38Z; cohort rows filed 2026-12-14T22:11:50Z (git9) to 2026-12-15T00:37:34Z (git31) | 2026-12-15 | tool (60 d) | Filing stamps, refill lags, pickup indices |
| S4 | Medians/quartiles/OLS recomputed this run (stdlib `datetime`/`statistics`): row median 32.72 (n = 25) / 83.22 (n = 23) / 99.72 (second half, n = 12) min; `row = -8.46 + 14.61 x pickup`, R2 = 0.9984; refill-by-fill medians 8.55 / 13.68 / 13.16 min; bracket [130, 273] s | 2026-12-15 | tool (60 d) | All Results numbers |
| S5 | `studies/git44-seat-wave48-pace-1214.md` (this repo, row `t_2612150027280b9d1c`): this seat's censored wave-48 clocks; predecessor batch n = 6 span 9 s row median 36.75 min; git44 point `15098ca` row 36.70 / seat 44.43 / refill 7.73 min; probe claimed26/todo20/blocked15, scoped >=1901 | 2026-12-15 | tool (60 d) | Direct predecessor, git44 points, censored contrast |
| S6 | `studies/git25-seat-wave50-pace-1214.md` (this repo): wave-50 train n = 10 span 19 s; fit `lag = -13.26 + 15.30 x idx`, R2 = 0.9935; pooled slope 15.69 (n = 58); git6 still-covered overlap -1293 s; fresh 6/10 | 2026-12-15 | tool (60 d) | Method template, fit comparator, overlap contrast |
| S7 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (this repo): wave-51 train identification, Bases A/B medians 35.88/32.72 (n = 25) and 86.23/83.22 (n = 23) min, bracket [130, 273] s, filing clusters, git11/git28 routing-out discrepancy | 2026-12-15 | tool (60 d) | Train ID, subset sensitivity precedent, bracket |
| S8 | `studies/git4-claim-to-landed-wave-1214.md` (this repo): the three-clock trap (claim-to-LANDED is not filed-to-LANDED), clocks never pooled | 2026-12-14 | tool (60 d) | Clock discipline |
| S9 | `burst/supervisor.py:32,34` (`IDLE_S`, `AGENT_S`) and `:102-106` (`notes_of` drops note event `at`), re-read 2026-12-15; `ls tools/` = `study_freshness_check.py` only this run | 2026-12-15 | tool (60 d) | Why claim instants are NIC (L1); door-test absence |

In-threshold tally: 9 dated sources, 2026-12-14/15 (0-1 days old at reference date 2026-12-15, inside the 60-day tool class; no method or math source counted as a dated tool row). Proven math, flagged and not counted as a dated source: the decomposition identity return = (commit - filed) + (filed - previous landing); medians, quartiles, ranges and spreads of a stated n; 821 + 1905 = 2726 s and the other per-seat sums in Table R1; 01:12:38 - 00:59:13 = 805 s; the OLS fits in R3.

## CHECK

- Brief CHECK: `test -f studies/git44-seat-wave51b-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-seat-wave51b-pace-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git44-seat-wave51b-pace-1214.md --today 2026-12-15` (expect exit 0, no STALE line).
- Scope: `git status --porcelain` shows only `?? studies/git44-seat-wave51b-pace-1214.md` as row work before staging (the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git44-seat-wave51b-pace-1214.md (new, this file only)
