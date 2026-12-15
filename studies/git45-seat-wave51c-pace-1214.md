# SL-GOAL study: git45 seat wave-51c pace — one 25-seat 92 s train at 00:58:43Z priced as points; lag is pickup-index linear at R2 = 0.9984 (n = 25); git45's 134.17 min seat gap is ordinary, and 0/25 refills are still-covered overlaps

Slug: `git45-seat-wave51c-pace-1214` · Seat: git45 · Row: `t_261215011240ac4eee` · Fill25, cycle470 (third-cohort allocation; seat-wave51c-pace)

Study date: 2026-12-15. Reference date for freshness: 2026-12-15. Freeze (HEAD read this run): `0497e03` 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z, the git28 cycle470 landing. Cohort: the wave-51 probe relayed in this row's brief (tier B, 2026-12-15), which emptied 25 seats (git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50; 23 rows landed git at hub 2026-12-15T01:02:25-01:03:16Z, proofs PASS, plus git11,28 routing-out; claimed19/todo8/blocked15; scoped landed >=1937, 23 new since 2026-12-15T01:02:24Z).

FILES: studies/git45-seat-wave51c-pace-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit present before this row's first edit. It is not row work, is restored before staging, and is never committed by this row (same handling as `studies/git25-seat-wave50-pace-1214.md`, 2026-12-15).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15), so per the in-tree precedent (`studies/git25-seat-wave50-pace-1214.md:19`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed.

- **ASKS:** one study for seat git45 in fill25 cycle470, third-cohort allocation `seat-wave51c-pace`. git45's seat was emptied at the wave-51 probe (this row's brief, tier B, 2026-12-15) among 25 zero-open seats. What was git45's wave-51 pace on the three clocks — row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch it joined) — with refill lag reported separately, git45's own seat history re-priced at the new point, is wave-51 one sweep or 25 independent paces, and what is censored? Constraint: per-row claim/SEEN/READY/hub-LANDED instants are NIC in this clone, so filed->commit is an upper bound on claim->commit and no claim point is reported. Deliverable: this one file; no code, no other study touched, no engine/bot edit. git41 (first cohort) and git44 (second cohort) own their wave-51 pace reads in sibling fill25-cycle470 rows — absent from this clone at measurement (verified 2026-12-15), cited gap-only, not duplicated beyond the shared cohort train git45's comparison needs.
- **BEST:** reuse-after-audit, extend the gap. The three-clock method, train definition (clusters separated by >300 s), pickup-index law and fresh <=100 min / carried >100 min row bands are owned by `studies/git25-seat-wave50-pace-1214.md` (2026-12-15) and `studies/git45-seat-wave43b-pace-1214.md` (2026-12-14, this seat). The wave-51 train itself and its n=25 vs landed-23 subset sensitivity are priced in-clone by `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15, in HEAD ancestry as `0497e03`), whose facet is claim age, not pace. Gap owned here: wave-51 pace priced as points on all three clocks for the full 25-seat drain train (eight filing fills, 2026-12-14T22:11:50Z to 2026-12-15T00:37:34Z), the pickup fit at n=25, git45's trajectory extended to point #37, and the all-positive refill distribution (no still-covered overlap, unlike wave-50's 1/10).
- **DATA:** measured 2026-12-15 in this worktree at freeze HEAD `0497e03` (2026-12-15T01:43:42Z), stdlib `datetime`/`statistics` only, no network. Tier M (`git log`, committer clocks converted -05:00 -> UTC, strict `(burst agent <seat>, row t_...)` subject tag, never a substring): the 25-seat wave-51 train `f6dfc33^..a2009ec`, 2026-12-15T00:58:43-01:00:15Z, one single-file studies commit per seat; each seat's previous burst-tagged commit supplies its seat clock and refill lag. Tier D (row-id decode, first 12 digits as YYMMDDHHMMSS UTC): this row `t_261215011240ac4eee` filed 2026-12-15T01:12:40Z; cohort rows filed 2026-12-14T22:11:50Z (git9) to 2026-12-15T00:37:34Z (git31). Tier B (this row's brief, relayed, quoted, never recomputed): hub window 01:02:25-01:03:16Z, 23 landed + git11,28 routing-out, claimed19/todo8/blocked15, doubles git1,2,3,10,21,24,27, blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (HELP originals, cited not edited), scoped landed >=1937. Tier NIC: claim instants (`burst/supervisor.py:102-106` drops note event `at`, re-read 2026-12-15).
- **PLAN:** (1) confirm slug free and door test absent; reader sub-agent finds prior pace studies; (2) brief CHECK red on the absent file; (3) freeze the wave-51 train from git ancestry and match the brief's zero-open 25; (4) measure per seat row clock, seat clock, refill lag and pickup index with the decomposition check, on HEAD ancestry and cross-checked on `--all` (identical train and pickup series this run); (5) fit row clock on pickup index for n=25 and the n=23 sensitivity, with leave-one-out; (6) extend git45's trajectory with point #37 and recompute its gap medians; (7) price post-wave returns as censored at the freeze; (8) ranked recipe with deciding numbers; (9) limits/unscanned scope; (10) checker sub-agent runs the brief CHECK, freshness and the full suite before close.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results tables with n + medians/rates, ranked recipe with a named winner and deciding numbers, and limits/unscanned scope all present; >=5 dated citations (S1-S10, 2026-12-14/15, inside the 60-day tool class); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py studies/git45-seat-wave51c-pace-1214.md --today 2026-12-15` exits 0 with no STALE line; `git status` shows only this one new file as row work; full suite green before any claim.

## Question

git45's seat emptied at the wave-51 probe (tier B, this row's brief, 2026-12-15) among 25 zero-open seats (23 hub-landed in 2026-12-15T01:02:25-01:03:16Z plus git11, git28 routing-out; claimed19/todo8/blocked15; scoped landed >=1937). In git the same 25 seats are one landing train of 25 commits at 2026-12-15T00:58:43-01:00:15Z (tier M, measured this run). **What was git45's wave-51 pace — row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch it joined) — with refill lag reported separately, is wave-51 one sweep or 25 independent paces, what does the third-cohort read add over the first/second-cohort reads (git41, git44, in flight), and what is censored?** This replacement row (`t_261215011240ac4eee`) was filed 2026-12-15T01:12:40Z, 800 s after git45's wave-51 commit on the commit clock. End in a ranked rule with deciding numbers.

Pace is defined on three clocks, never pooled (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14): (a) **row clock** — filed->commit; (b) **seat clock** — the same seat's previous landing->this landing; (c) **wave clock** — which commit batch the landing joined. A fourth quantity is kept separate: **(d) refill lag** — the row's filed stamp minus the same seat's previous landing commit. Claim instants are NIC in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-15); filed->commit is an upper bound on claim->commit.

## Method

Row sets and time fields (all UTC; tiers: M = measured in git, D = row-id decode, B = brief/hub relayed, NIC = not in clone):

- **Wave-51 cohort (tier M + D, primary):** the 25 burst-tagged commits `f6dfc33^..a2009ec` at 2026-12-15T00:58:43-01:00:15Z, seats in train order git11,28,13,14,19,17,18,16,20,47,41,44,43,42,45,50,46,31,48,49,12,9,34,40,33 — exactly the brief's zero-open 25 (tier B list vs tier M train agree 25/25), each seat's landing for its wave-51 row. Seat attribution uses the exact `(burst agent <seat>,` subject tag, never a substring. Each commit's row id is decoded (tier D) for its filed stamp; each seat's previous burst-tagged commit supplies its seat clock and refill lag. Cross-check: the same computation on `git log --all` (2438 strict-tag commits) vs HEAD ancestry (2436) gives the identical train, pickup series and fit this run; results are quoted from the HEAD-ancestry pass, the reproducible in-clone set.
- **Brief landed subset (sensitivity, n=23):** the brief counts 23 hub-landed flips plus git11, git28 routing-out, yet both seats carry train commits (`f6dfc33`, `58b0371`). Following `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15), primary = in-clone train n=25; n=23 (minus git11, git28) is priced as a sensitivity wherever it differs.
- **Time fields:** `filed` = row-id decode (D); `landed_commit` = committer stamp -> UTC (M); `seat gap` = landed_commit minus this seat's own previous landing commit (M); `refill lag` = filed minus previous landing commit (D - M, so seat gap = refill lag + row clock exactly, including a negative, still-covered, case); `hub LANDED` is tier B at cohort level only (window 01:02:25-01:03:16Z), giving a commit->hub bracket of [130, 273] s (measured in the git28 wave-51b study, 2026-12-15, recomputed from its stamps: window start minus last commit 01:00:15Z = 130 s; window end minus first commit 00:58:43Z = 273 s). Hub clocks are never relabelled as commit clocks.
- **Bands (named before computing, carried from `studies/git25-seat-wave50-pace-1214.md`, 2026-12-15):**
  - **Commit batch / train:** cluster burst-tagged commits sorted by committer time; split on gaps >5 min (>300 s).
  - **Row clock:** fresh-band <=100 min; carried-band >100 min; long band >=240 min reported alongside. (Row-clock bands, distinct from filing-fill fresh/carried in the claim-age studies.)
  - **Pickup index:** number of train starts `s` (all-era strict-tag clustering, >300 s split) with `filed <= s <= landed_commit` — trains survived.
  - **Censor:** a leg with no resolving commit by the freeze is reported as "> X s" and never pooled.
- **Statistics:** median, p25/p75 by linear interpolation between closest ranks, OLS of row clock on pickup index with its R2, computed this run with stdlib arithmetic on unrounded seconds; table values rounded to 2 dp after fitting.
- **Freeze / censoring:** HEAD `0497e03` at 2026-12-15T01:43:42Z. Returns are priced between each seat's wave-51 commit and this freeze; this row's own git45 leg (no git45 landing after `0ebc5e6` in `--all`) is censored at the freeze.

## Results

### R1 — wave-51 cohort, the 25 seat commits in one train (tier M stamps, tier D filings)

| idx | Seat | Commit | Filed (D) | Landed commit (M) | Row clock (min) | Seat gap (min) | Refill lag (s) | Pickup idx |
|---:|---|---|---|---|---:|---:|---:|---:|
| 0 | git11 | `f6dfc33` | 2026-12-15T00:37:18 | 2026-12-15T00:58:43 | 21.42 | 29.58 | 490 | 2 |
| 1 | git28 | `58b0371` | 2026-12-15T00:27:23 | 2026-12-15T00:58:47 | 31.40 | 45.08 | 821 | 3 |
| 2 | git13 | `48f8ac5` | 2026-12-15T00:37:21 | 2026-12-15T00:58:50 | 21.48 | 30.05 | 514 | 2 |
| 3 | git14 | `5ec2126` | 2026-12-15T00:37:23 | 2026-12-15T00:58:53 | 21.50 | 29.97 | 508 | 2 |
| 4 | git19 | `d6922bf` | 2026-12-15T00:37:31 | 2026-12-15T00:58:58 | 21.45 | 30.02 | 514 | 2 |
| 5 | git17 | `85cc970` | 2026-12-15T00:37:28 | 2026-12-15T00:59:01 | 21.55 | 30.18 | 518 | 2 |
| 6 | git18 | `c7e7b33` | 2026-12-15T00:37:29 | 2026-12-15T00:59:04 | 21.58 | 30.20 | 517 | 2 |
| 7 | git16 | `8f2214c` | 2026-12-15T00:37:26 | 2026-12-15T00:59:06 | 21.67 | 30.20 | 512 | 2 |
| 8 | git20 | `aca5cf2` | 2026-12-15T00:37:32 | 2026-12-15T00:59:07 | 21.58 | 30.08 | 510 | 2 |
| 9 | git47 | `745d7ce` | 2026-12-14T23:27:19 | 2026-12-15T00:59:09 | 91.83 | 104.38 | 753 | 7 |
| 10 | git41 | `f3b4461` | 2026-12-14T22:41:46 | 2026-12-15T00:59:11 | 137.42 | 150.60 | 791 | 10 |
| 11 | git44 | `339b88a` | 2026-12-15T00:27:28 | 2026-12-15T00:59:13 | 31.75 | 45.43 | 821 | 3 |
| 12 | git43 | `c869ea9` | 2026-12-14T23:12:48 | 2026-12-15T00:59:16 | 106.47 | 120.70 | 854 | 8 |
| 13 | git42 | `750f24c` | 2026-12-14T23:12:46 | 2026-12-15T00:59:18 | 106.53 | 120.70 | 850 | 8 |
| 14 | **git45** | **`0ebc5e6`** | **2026-12-14T22:54:08** | **2026-12-15T00:59:20** | **125.20** | **134.17** | **538** | **9** |
| 15 | git50 | `80eb215` | 2026-12-14T23:12:49 | 2026-12-15T00:59:23 | 106.57 | 120.72 | 849 | 8 |
| 16 | git46 | `75501aa` | 2026-12-14T22:41:48 | 2026-12-15T00:59:40 | 137.87 | 151.03 | 790 | 10 |
| 17 | git31 | `f742805` | 2026-12-15T00:37:34 | 2026-12-15T00:59:51 | 22.28 | 31.20 | 535 | 2 |
| 18 | git48 | `bbac840` | 2026-12-14T22:54:09 | 2026-12-15T00:59:58 | 125.82 | 135.32 | 570 | 9 |
| 19 | git49 | `1b2efb3` | 2026-12-14T23:27:21 | 2026-12-15T01:00:01 | 92.67 | 105.67 | 780 | 7 |
| 20 | git12 | `0649f6c` | 2026-12-15T00:37:19 | 2026-12-15T01:00:06 | 22.78 | 31.10 | 499 | 2 |
| 21 | git9 | `4156c46` | 2026-12-14T22:11:50 | 2026-12-15T01:00:08 | 168.30 | 181.45 | 789 | 12 |
| 22 | git34 | `69fdced` | 2026-12-15T00:27:27 | 2026-12-15T01:00:10 | 32.72 | 46.37 | 819 | 3 |
| 23 | git40 | `615dfcf` | 2026-12-14T23:27:18 | 2026-12-15T01:00:13 | 92.92 | 106.15 | 794 | 7 |
| 24 | git33 | `a2009ec` | 2026-12-14T23:37:02 | 2026-12-15T01:00:15 | 83.22 | 91.27 | 483 | 6 |

git45's wave-51 row is `t_26121422540849c5fb` (tier D filed stamp above; row ids for the other 24 seats are in the commit subjects and tabulated in `studies/git28-seat-claim-age-distribution-wave51b-1214.md:41-65`, 2026-12-15). Filing clusters (gap >5 min): 2026-12-14T22:11:50Z git9 (1), 22:41:46-48 git41,git46 (2), 22:54:08-09 git45,git48 (2), 23:12:46-49 git42,git43,git50 (3), 23:27:18-21 git40,git47,git49 (3), 23:37:02 git33 (1), 2026-12-15T00:27:23-28 git28,git34,git44 (3), 00:37:18-34 ten seats — eight fills drained in one train (cluster detail from the git28 wave-51b study above, recomputed filing stamps agree).

Pass shape (n=25): batch span 92 s (00:58:43Z->01:00:15Z), internal gaps 1-17 s (median 3 s) — one train at the >5 min split (train starts on 2026-12-15 to the freeze: 00:13:39Z, 00:28:39Z, 00:43:57Z, 00:58:43Z, 01:13:43Z, 01:28:40Z, 01:43:42Z; the previous start precedes this train by 886 s, the next follows it by 900 s — an ordinary ~15 min cadence boundary on both sides). Row clocks median 32.72 min, range 21.42-168.30 min. Seat gaps median 46.37 min, range 29.58-181.45 min. Refill lags are **all positive**: 483-854 s (median 570 s), 0/25 still-covered overlaps — every wave-51 row was filed after its seat's previous landing. Decomposition seat gap = refill + row clock holds on 25/25 seats with 0 s deviation each.

### R2 — clock distributions (n = 25 primary; n = 23 sensitivity)

| Clock | n | min | p25 | median | p75 | max |
|---|---:|---:|---:|---:|---:|---:|
| Row clock, filed->landed commit (min) | 25 | 21.42 | 21.58 | **32.72** | 106.53 | 168.30 |
| Seat clock, gap from own previous landing (min) | 25 | 29.58 | 30.20 | **46.37** | 120.70 | 181.45 |
| Refill lag, filed - previous landing (s) | 25 | 483 | 514 | **570** | 794 | 854 |
| Pickup index (train starts survived) | 25 | 2 | 2 | **3** | 8 | 12 |
| Previous-leg row clock of same seats (min) | 25 | 21.02 | 36.78 | **77.12** | 212.73 | 270.37 |

Subset rates (n=25): fresh-band (row <=100 min) 17/25 = 68%; carried-band 8/25 = 32% (git9, git41, git42, git43, git45, git46, git48, git50); long band (>=240 min) 0/25. Cohort row-clock seat-minutes sum to 1687.97 min = 28.13 seat-hours. Sensitivity (n=23, minus git11+git28): row median 83.22 min (range 21.45-168.30), seat-gap median 91.27 min, pickup median 6, fresh-band 15/23, previous-leg median 94.93 min — removing two young-cluster rows moves both clock medians by ~45-50 min while the pickup fit below is unchanged, so any single unlabelled "wave-51 median pace" is rejected in the recipe.

The previous-leg collapse is real but softer than wave-50's: the same seats' immediately previous legs had row clocks of 21.02-270.37 min (median 77.12, p75 212.73), and the longest previous legs all land mid-train here (git40 270.37 -> 92.92, git50 254.92 -> 106.57, git46 247.27 -> 137.87, git48 240.92 -> 125.82, git47 213.17 -> 91.83), while a short previous leg can still land carried when its row was filed early (git41 36.78 -> 137.42, pickup 10). What orders this leg is trains survived, not the seat's last leg (R3).

### R3 — lag is a linear function of trains survived, inside one wave (n = 25, R2 = 0.9984)

| Fit | Slope (min/train) | Intercept (min) | R2 | n |
|---|---:|---:|---:|---:|
| **This study, wave-51 cohort (2026-12-15)** | **14.61** | **-8.46** | **0.9984** | **25** |
| This study, landed-23 subset (minus git11, git28) | 14.58 | -8.15 | 0.9986 | 23 |
| This study, leave-one-out range | — | — | 0.9981-0.9987 | 24 each |
| git25 wave-50 cohort, same form (2026-12-15, cited) | 15.30 | -13.26 | 0.9935 | 10 |
| git25 wave-45 cohort, same seat family (2026-12-14, cited) | 15.67 | -6.87 | 0.9976 | 12 |
| git42 pooled reference, fill rows (2026-12-14, cited) | 15.69 | -14.35 | 0.989 | 58 |

Wave-51's slope (14.61 min/train) sits within 1.08 min/train of the pooled reference (15.69), 0.69 of wave-50's (15.30) and 1.06 of wave-45's (15.67), and the fit is insensitive to the subset choice (n=23 slope 14.58) and to any single row (leave-one-out R2 >= 0.9981). git45 itself: pickup 9 predicts 123.04 min vs measured 125.20 min (deviation +2.16 min, 1.7% of its lag) — its row clock is priced by trains survived, not by seat behaviour. The ends of the same law: git11/git31 filed in the freshest fill (pickup 2, lags 21.42/22.28 min) and git9 filed earliest (pickup 12, lag 168.30 min). Cadence check (tier M, 2026-12-15): train-start gaps around wave-51 are 886 s (previous start 00:43:57Z) and 900 s (next start 01:13:43Z), i.e. 14.8-15.0 min — the ordinary cadence, not an early or late sweep.

### R4 — git45's own seat pace, extended trajectory (tier M; points #1-#36 on HEAD ancestry, point #37 measured this run)

| # | Commit | Time (Z) | Row clock (min) | Seat gap (min) | Refill lag (min) |
|---|---|---|---:|---:|---:|
| 31 | `f2d599c` | 2026-12-13T11:55:43 | 24.05 | 29.22 | 5.17 |
| 32 | `104499b` | 2026-12-14T04:43:27 | 992.60 | 1007.73 | 15.13 |
| 33 | `e1ee7f0` | 2026-12-14T08:16:02 | 78.48 | 212.58 | 134.10 |
| 34 | `a8b4c52` | 2026-12-14T09:44:10 | 80.02 | 88.13 | 8.12 |
| 35 | `158c30f` | 2026-12-14T19:58:31 | 600.27 | 614.35 | 14.08 |
| 36 | `c50419e` | 2026-12-14T22:45:10 | 153.27 | 166.65 | 13.38 |
| 37 | `0ebc5e6` | 2026-12-15T00:59:20 | **125.20** | **134.17** | **8.97** |

| Metric | Value | n | Basis |
|---|---|---:|---|
| git45 landings, burst era (strict tag, HEAD ancestry) | 37 | 37 | 2026-12-06T23:20:52Z -> 2026-12-15T00:59:20Z |
| All-era inter-landing gap, median | 8085.5 s (~134.76 min) | 36 gaps | consecutive landings, min 590 s, max 139845 s |
| Dec 10-15 inter-landing gap, median | 6363 s (~106.05 min) | 33 gaps | 34 landings from 2026-12-10 |
| 2x Dec-10 median trigger | 12726 s (~212.10 min) | — | 2 x 6363 s |
| Wave-51 row clock (git45's own) | 125.20 min = 7512 s | 1 | filed 2026-12-14T22:54:08Z -> committed 2026-12-15T00:59:20Z (`0ebc5e6`) |
| Wave-51 seat gap (git45's own) | 134.17 min = 8050 s | 1 | previous git45 landing `c50419e` 2026-12-14T22:45:10Z (wave-43b train) |
| Decomposition of that seat gap | 538 s refill + 7512 s row clock = 8050 s | 1 | 0 s deviation (identity) |
| Seat gap vs own medians | 0.996x all-era median; 1.27x Dec-10 median; 0.63x the 2x trigger | 1 | ordinary, not a stall and not fast |

Read against its own history, git45's wave-51 leg is unremarkable on every clock: the same seat whose point #32 row clock was 992.60 min and whose wave-34 leg (#35, 2026-12-14) was 600.27 min (`studies/git45-seat-wave34-pace-1214.md`, 2026-12-14, cited) now returns in 134.17 min, decomposed as 538 s refill + 7512 s row clock, with the pickup fit pricing the row clock to 2.16 min. Points #31-#37 row clocks span 24.05-992.60 min (41.3x); a seat trait read from any one leg would be noise. Point #36 is the wave-43b landing (`c50419e`, row `t_2612142011549cf91a`, row clock 153.27 min, `studies/git45-seat-wave43b-pace-1214.md`, 2026-12-14) and point #37 is the landing of the very row that study was filed on (`t_26121422540849c5fb`), so the chain wave-34 -> wave-43b -> wave-51 on this seat is now closed at points.

### R5 — returns after wave-51, to the freeze (tier M + censor at 2026-12-15T01:43:42Z)

- **1/25 cohort seats returned** to a new burst-tagged landing between their wave-51 commits (00:58:43-01:00:15Z) and the freeze HEAD `0497e03` (01:43:42Z): git28, whose cycle470 wave-51b study committed as `0497e03` itself. The other 24/25 are censored at >2607 s (>43.45 min) each — a lower bound, never a point. In-flight sibling cycle470 branches not in this clone's HEAD ancestry are unscanned (Limits), so this is a HEAD-ancestry return count, stated as such.
- **This replacement row** (`t_261215011240ac4eee`, filed 2026-12-15T01:12:40Z) sits 800 s (13.33 min) after git45's wave-51 commit `0ebc5e6` (00:59:20Z) on the commit clock, 564 s after the hub window end (01:03:16Z) and 615 s after its start — inside the family's ~5-14 min refill scale measured in R1-R2 (cohort refill median 570 s). Its own refill-landed leg is censored at the freeze: git45 has no burst-tagged landing after `0ebc5e6` in `--all`, so the row clock is >1862 s (>31.03 min) and the seat gap is >2602 s at 2026-12-15T01:43:42Z.

### Deciding numbers (all recomputed 2026-12-15 unless cited)

- **Wave-51 is one sweep.** n=25, span 92 s, internal gaps 1-17 s (median 3 s), train start 886 s after the previous start and 900 s before the next — an ordinary cadence boundary; hub flips inside the 51 s tier-B window [130, 273] s after the commits.
- **Lag is pickup-index linear inside the wave.** `row = -8.46 + 14.61 x pickup`, R2 = 0.9984 (n=25); n=23 sensitivity slope 14.58, R2 = 0.9986; leave-one-out R2 0.9981-0.9987; slope within 1.08 min/train of the pooled (15.69, n=58) and wave-45 (15.67, n=12) references, both cited.
- **Decomposition holds exactly, with no overlap this wave.** 0 s deviation on 25/25 seats; refills all positive, 483-854 s (median 570 s) — contrast wave-50's git6 still-covered overlap at -1293 s (1/10, cited). No seat gap is shorter than its row clock here.
- **Batch form, not seat history, set this leg.** Previous-leg row clocks median 77.12 min (p75 212.73) against wave-51 row-clock median 32.72 min (p75 106.53); git45: 600.27 min at point #35 and 153.27 min at #36, then 125.20 min at #37, fit deviation +2.16 min. Fresh-band 17/25 here vs 6/10 in wave-50 (cited) — the mix follows the filing stagger (eight fills), not a portable rate.
- **git45's own wave-51 leg is ordinary.** Row 125.20 min (fit deviation +2.16 min), seat gap 8050 s = 538 s refill + 7512 s row clock = 0.996x its all-era median gap (8085.5 s, n=36) and 0.63x its 2x Dec-10 trigger. No stall trigger, no fast-seat call.
- **Medians are subset-fragile; the slope is not.** Excluding git11+git28 (n=23) moves the row median 32.72 -> 83.22 min and the seat-gap median 46.37 -> 91.27 min, while the pickup slope moves 14.61 -> 14.58. Quote the subset or do not quote the median.

## Findings

**F1. Wave-51 is one 92 s sweep draining eight fills.** 25 landings in 92 s with gaps of 1-17 s (median 3 s) and hub flips in a 51 s window 130-273 s later; row clocks disagree by up to 146.88 min (21.42-168.30) while the wave clock is identical for all 25 seats. As in waves 45 and 50, the train, not the seat, is the unit of pace.

**F2. Lag is pickup-index linear inside the wave at R2 = 0.9984 (n = 25).** `row = -8.46 + 14.61 x pickup_idx`; the n=23 sensitivity and every leave-one-out stay at R2 >= 0.9981. A row's rank in wave-51 was fixed by how many train starts it survived, which its filing second already determined: the ten cycle467 rows (pickup 2) land fresh-band at 21.42-22.78 min; git9 filed 2026-12-14T22:11:50Z (pickup 12) lands carried at 168.30 min. Same law, both ends, at the largest single-train n in this pace family to date.

**F3. Refills are short, tight, and positive for 25/25 seats.** Refills span 483-854 s (median 570 s): every seat had its wave-51 row filed 8.05-14.23 min after its previous landing. Unlike wave-50 (git6, -1293 s still-covered overlap, 2026-12-15 cited), no wave-51 seat was still covered when its row was filed, so no overlap correction is needed and the pooled refill median is a true wait median this wave.

**F4. git45 is neither fast nor slow; its filing stagger is.** Same-seat row clocks span 24.05-992.60 min over points #31-#37 (41.3x); its wave-34 leg (600.27 min, point #35) and wave-43b leg (153.27 min, #36) are followed by an ordinary 125.20 min wave-51 leg (#37) on the same seat, with a 538 s refill in the family's normal scale. The seat clock tracks trains survived (pickup 9 here), not seat behaviour.

**F5. Hub and git clocks stay separate, and the subset discrepancy is priced, not resolved.** The brief's 23 hub-landed flips plus git11,git28 routing-out vs the 25 in-clone train commits is the same discrepancy priced in `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15): it moves the cohort medians by ~45-50 min (Deciding numbers) but moves the pace law by 0.03 min/train. Post-wave returns are censored at >43 min for 24/25 seats (1/25 returned in HEAD ancestry by the freeze), so this study prices the wave-51 landing itself, not the refill returns it caused.

## Ranked recipe: judging git45's wave-51 pace (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Fill a zero-open seat by queue order at the next train boundary, priced by pickup index (trains survived) — never by the seat clock, a 2x-median gap alone, or the seat's previous leg. Budget a returning seat as row clock + refill lag, expecting the batch form to set the row clock.** | Wave-51 cohort: `row = -8.46 + 14.61 x idx`, R2 = 0.9984 (n = 25), robust leave-one-out R2 >= 0.9981, n=23 sensitivity slope 14.58; slope within 1.08 min/train of pooled 15.69 (n = 58, cited); previous-leg row clocks p75 212.73 min collapse to wave-51 p75 106.53 min in one 92 s train; git45 fit deviation +2.16 min on a 125.20 min leg; decomposition 0 s on 25/25. |
| 2 | **Flag still-covered overlaps before pooling refills: a negative refill (filed before the seat's previous landing) is a covered seat, not a fast refill.** Report the positive-subset refill median alongside the pooled one whenever an overlap is present. | Wave-51: 0/25 negative (refills 483-854 s, median 570 s) — no correction needed this wave; wave-50 contrast (cited, 2026-12-15): git6 refill -1293 s (1/10), pooled median 679 s vs positive-subset 787 s. |
| 3 | **Name the subset before quoting any wave median; price the pace law, not the median, when the brief subset and the in-clone train disagree.** | n=25 row median 32.72 min vs n=23 (minus git11, git28 routing-out per brief) 83.22 min; seat-gap median 46.37 vs 91.27 min; pickup slope 14.61 vs 14.58 min/train — the median flips bands, the law does not move. |
| 4 | **Never quote claim->landed for this cohort or this row; claim instants are NIC.** filed->commit is an upper bound shortened by the unknown claim delay; no claim->landed point is reported anywhere in this study. | `burst/supervisor.py:102-106` drops note event `at`; filed->commit git45 wave-51 = 7512 s is the bound. |
| 5 (REJECTED) | **Rank or stall-flag a seat by its seat-gap ratio to its own median, or predict its next leg from its previous leg (long-band seat stays long).** One seat, adjacent legs: git45 at 992.60 min (point #32), 600.27 (#35), 153.27 (#36), then 125.20 min (#37, seat gap 0.996x its all-era median); cohort previous legs of 213-270 min all land inside 91.83-137.87 min in this train. | git45 points #31-#37 row clocks 24.05 -> 992.60 min (41.3x spread); cohort previous->wave-51 row-clock p75 212.73 -> 106.53 min. |
| 6 (REJECTED) | **Carry wave-50's fresh mix (6/10 fresh-band, cited) or its hub bracket into wave-51 as measured facts, or pool the drain train's eight fills as one filing cohort.** Wave-51 fresh-band is 17/25 and follows its eight-fill stagger; its hub bracket is its own [130, 273] s. | Fresh-band 17/25 here vs 6/10 wave-50 (cited); filing span 145.73 min across 8 fills (22:11:50Z to 00:37:34Z) resolved in 92 s. |

Winner: rule 1. It spends the fill from the one clock that ordered all 25 wave-51 rows identically (the train clock, 1-17 s gaps, 92 s span), priced by the pickup index that fits the cohort at R2 = 0.9984 with a slope equal to within 1.08 min/train of both the pooled law and the wave-45/wave-50 fits, and robust to the subset choice and to removing any single row. It refuses the two wrong moves this wave invites: no stall-flagging git45 (its seat gap is 0.996x its own all-era median, F4) and no quoting a single wave-51 median pace (rule 3: the n=25/n=23 medians differ by ~50 min). Rule 2 prices refills honestly — clean this wave, flagged in wave-50; rule 4 keeps the clocks honest; rules 5-6 are rejected on this cohort's own numbers — not on taste.

Measurable check for the winner (follow-up row): when the refill rows filed after this probe land (this row `t_261215011240ac4eee` first among them for git45), measure row clock, seat gap and refill lag per seat for these 25 seats. Rule 1 predicts return = row clock + refill lag with 0 s deviation again (allowing a flagged negative refill for any still-covered seat), and row clocks ordered by pickup index; if instead seat history reasserts (previous-leg order preserved), rule 1 fails on its own deciding numbers.

## Limits / unscanned scope (stated honestly)

- **L1. Hub legs NIC per row.** No board DB and no network in this clone; per-row claim, SEEN, READY, FIX and hub-LANDED instants are not stored (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST stamps nothing), so filed->landed commit is the upper bound on claim->landed and hub instants are quoted only as the tier-B cohort window with its [130, 273] s bracket. The landed_commit convention (committer stamp as landing instant) is itself a commit-clock reading; a push-batch artefact (commit time = push time for a whole train) cannot be excluded in-clone, as the 1-17 s internal gaps suggest batching. The lander/queue implementation behind the train is unscanned.
- **L2. Probe counts are tier B.** claimed19/todo8/blocked15, the doubles list (git1,2,3,10,21,24,27), the zero-open list, the blocked15 citation list, and scoped landed >=1937 are from this row's brief (2026-12-15) and were not re-read from a live board this run; the in-clone check is only that the 25 train seats match the brief's zero-open list exactly. Seat-level emptiness vs row-level blocked originals are distinct tier-B statements (8 of the 25 seats also appear in the blocked14 list, per `studies/git28-seat-claim-age-distribution-wave51b-1214.md:108`, 2026-12-15); this study cites both and resolves neither — blocked originals are HELP rows, study only, cited not edited.
- **L3. Strict-tag measuring, manual-format commits unscanned.** All tier-M numbers use only subjects matching `(burst agent <seat>, row t_...)`. Commits with manual subjects are excluded from trains, cadence and pickup counts; the pickup index and train counts would shift if those commits were counted as train starts. HEAD ancestry (2436 strict-tag) vs `--all` (2438) give identical wave-51 results this run, but day-cadence medians from either set are freeze-relative readings, not constants.
- **L4. Third-cohort label is an allocation ordinal, not a time partition.** "Third cohort" names this read's place in the fill25 cycle470 allocation (git41 first, git44 second, git45 third), as the second-cohort claim-age study states for its own label (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:21`, 2026-12-15). All three reads price the same 2026-12-15T00:58:43-01:00:15Z train; no cohort number here depends on a time split.
- **L5. Returns after wave-51 are censored at >43 min for 24/25 seats, in HEAD ancestry only.** Freeze `0497e03` (2026-12-15T01:43:42Z) is >2607 s after each wave-51 commit; the single return (git28, that freeze commit itself) is a cycle470 sibling already in HEAD ancestry. Sibling cycle470 branches still in flight — including git41's and git44's first/second-cohort pace files, absent from this clone at measurement 2026-12-15 — are unscanned, so the 1/25 return count is a lower bound over HEAD ancestry, never a fleet rate. This row's own leg is likewise censored (row clock >1862 s at the freeze).
- **L6. The n=25 vs n=23 discrepancy is priced, not resolved.** The brief counts 23 hub-landed flips plus git11, git28 routing-out (tier B); in-clone both seats carry train commits (`f6dfc33` 00:58:43Z, `58b0371` 00:58:47Z) inside the 25-commit segment (tier M). Both subsets are quoted wherever they differ (medians, fresh counts); the fitted pace law is the same on both (slopes 14.61 vs 14.58). The hub classification mechanism is unscanned here.
- **L7. Small-family medians and one-wave fits are unstable by construction.** n=25 in one train on one day (2026-12-15); the pickup slope (14.61) is a Dec 15 reading whose portability rests only on its agreement with the cited pooled (15.69, n=58), wave-45 (15.67, n=12) and wave-50 (15.30, n=10) slopes. git45's all-era median gap is itself a moving reading (8085.5 s at n=36). No median or slope in this study is a fleet rate.
- **L8. Immediate-predecessor assumption is tier M only.** Seat clocks and refills start at each seat's previous *burst-tagged* landing commit. A hub landing for a seat between that commit and its wave-51 row would shorten the true seat clock and refill; hub per-row stamps are NIC in this clone, so seat gaps are labelled commit-clock readings everywhere they are used, and this row's 800 s refill bracket inherits the same caveat.
- **L9. No code changed.** This row ships one study file; the `notes_of` `at`-dropping debt is carried in ranked rule 4, not fixed here. Fleet repo only; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-15; all tool-class sources inside 60 days)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_261215011240ac4eee`, SL-GOAL fill25 cycle470, allocation git45 seat-wave51c-pace): 25 seats emptied git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50, 23 rows landed git at hub 2026-12-15T01:02:25-01:03:16Z (proofs PASS) plus git11,28 routing-out; probe claimed19/todo8/blocked15; doubles git1,2,3,10,21,24,27; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 cited not edited; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | 2026-12-15 | tool (60 d) | Wave, cohort, probe, scope |
| S2 | `git log` measured this run at freeze HEAD `0497e03` (committer 2026-12-14T20:43:42-05:00 = 2026-12-15T01:43:42Z): wave-51 train `f6dfc33^..a2009ec`, 25 commits 2026-12-15T00:58:43-01:00:15Z (`f6dfc33` git11 first, `a2009ec` git33 last, `0ebc5e6` git45 at idx 14), one studies file each; per-seat previous landings incl. git45 `c50419e` 2026-12-14T22:45:10Z; 37 git45 landings; Dec 15 train starts 00:13:39/00:28:39/00:43:57/00:58:43/01:13:43/01:28:40/01:43:42Z; HEAD-ancestry vs `--all` strict-tag counts 2436 vs 2438 with identical wave-51 series | 2026-12-15 | tool (60 d) | All tier-M instants, train shape, censor stamps |
| S3 | Row-id decodes (tier D) computed this run: this row `t_261215011240ac4eee` filed 2026-12-15T01:12:40Z; git45 wave-51 row `t_26121422540849c5fb` filed 2026-12-14T22:54:08Z; cohort rows filed 2026-12-14T22:11:50Z (git9) to 2026-12-15T00:37:34Z (git31) | 2026-12-15 | tool (60 d) | Filing stamps, refill lags, pickup indices |
| S4 | Medians/bands/fits recomputed this run (stdlib `datetime`/`statistics` on unrounded seconds): row median 32.72 (n=25) / 83.22 (n=23), seat-gap median 46.37 / 91.27, refill median 570 s range 483-854 s, pickup fit `row = -8.46 + 14.61 x idx` R2 = 0.9984 (n=25), 14.58 / R2 = 0.9986 (n=23), leave-one-out R2 0.9981-0.9987, git45 fit deviation +2.16 min, decomposition 0 s on 25/25 | 2026-12-15 | tool (60 d) | All Results numbers |
| S5 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (in HEAD ancestry as `0497e03`, 2026-12-15): same wave-51 train priced on claim-age bases (Basis A median 35.88 n=25 / 86.23 n=23; bands 0/13/7/5/0), commit->hub bracket [130, 273] s, eight filing clusters, emptied ∩ blocked = 8/25, git11/git28 routing-out discrepancy | 2026-12-15 | tool (60 d) | Train identification, subset sensitivity, hub bracket, overlap citation |
| S6 | `studies/git25-seat-wave50-pace-1214.md` (2026-12-15): same-seat-family three-clock form and pickup law at n=10 (`lag = -13.26 + 15.30 x idx`, R2 = 0.9935); git6 still-covered overlap -1293 s (1/10); fresh-band 6/10; previous-leg median 243.56 -> wave-50 median 91.42 min | 2026-12-15 | tool (60 d) | Method predecessor, fit comparator, overlap contrast |
| S7 | `studies/git45-seat-wave43b-pace-1214.md` (2026-12-14, this seat): git45 wave-43b leg row 153.27 min / seat gap 166.65 min / refill 803 s (point #36, commit `c50419e`); hub bracket [137, 231] s | 2026-12-14 | tool (60 d) | Same-seat predecessor, trajectory point #36 |
| S8 | `studies/git45-seat-wave34-pace-1214.md` (2026-12-14, this seat, cited via S7): git45 wave-34 leg row clock 600.27 min, seat gap 614.35 min (point #35, commit `158c30f`) | 2026-12-14 | tool (60 d) | Same-seat history, trajectory point #35 |
| S9 | `burst/supervisor.py:32-34` (`IDLE_S`, `AGENT_S`) and `:102-106` (`notes_of` drops the note event `at`), re-read 2026-12-15 | 2026-12-15 | tool (60 d) | Why claim instants are NIC (L1); board constants |
| S10 | `tools/study_freshness_check.py` (read 2026-12-15): dated-source definition, `TOOL_LIMIT_DAYS = 60` at line 30, 2-year method class; `ls tools/` this run = `study_freshness_check.py` only (`test_study_door.py` absent); `studies/git41-seat-wave51-pace-1214.md` and `studies/git44-seat-wave51b-pace-1214.md` absent this run | 2026-12-15 | tool (60 d) | Source classing, door-test absence, sibling gap-only status |

In-threshold tally: 10 dated sources, 2026-12-14/15 (0-1 days old at reference date 2026-12-15, inside the 60-day tool class; no method or math source counted as a dated tool row). Proven math, flagged and not counted as a dated source: the decomposition identity return = (commit - filed) + (filed - previous landing); medians, p25/p75, ranges and spreads of a stated n; 538 + 7512 = 8050 s and the other per-seat sums in Table R1; 01:12:40 - 00:59:20 = 800 s; the OLS fits in R3.

## CHECK

- Brief CHECK: `test -f studies/git45-seat-wave51c-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-seat-wave51c-pace-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git45-seat-wave51c-pace-1214.md --today 2026-12-15` (expect exit 0, no STALE line).
- Scope: `git status --porcelain` shows only `?? studies/git45-seat-wave51c-pace-1214.md` as row work before staging (the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git45-seat-wave51c-pace-1214.md (new, this file only)
