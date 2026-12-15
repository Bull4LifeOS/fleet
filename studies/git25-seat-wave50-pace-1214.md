# SL-GOAL study: git25 seat wave-50 pace — one 10-seat 19 s train at 00:43:57Z priced as points (not censored); lag is pickup-index linear at R2 = 0.9935 (n = 10); git25's 90.35 min seat gap is ordinary, and 1/10 refills (git6) are still-covered overlaps, not waits

Slug: `git25-seat-wave50-pace-1214` · Seat: git25 · Row: `t_261215010219e94a17` · Fill 10, cycle469

Study date: 2026-12-15. Reference date for freshness: 2026-12-15. Freeze (HEAD in `git log --all` read this run): `a2009ec` 2026-12-14T20:00:15-05:00 = 2026-12-15T01:00:15Z, the latest of 3101 commit objects. Cohort: the wave-50 probe relayed in this row's brief (tier B, 2026-12-15), which emptied 10 seats (git4,6,21,22,23,24,25,26,29,30; zero-open at probe; claimed34/todo8/blocked15; scoped landed >=1914). No hub LANDED window timestamps are given in the brief, so hub clocks are NIC here; the commit clocks are fully measurable.

FILES: studies/git25-seat-wave50-pace-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit present before this row's first edit (made by the harness to configure this session). It is not row work, is restored before staging, and is never committed by this row (same handling as `studies/git25-seat-wave45-pace-1214.md`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one study for seat git25 in fill10 cycle469. git25's seat was emptied at the wave-50 probe (this row's brief, tier B, 2026-12-15) among 10 zero-open seats (git4,6,21,22,23,24,25,26,29,30). What was git25's wave-50 pace on the three clocks — row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch it joined) — with refill lag reported separately, git25's own seat history re-priced at the new point, a ranked recipe with deciding numbers, and an honest statement of what is censored? Constraint: per-row claim/SEEN/READY/hub-LANDED instants are NIC in this clone, so filed->commit is an upper bound on claim->commit and no claim point is reported. Deliverable: this one file; no code, no other study touched, no engine/bot edit. This seat owns seat wave-50 pace; git4, git6, git21, git22, git23, git24, git26, git29 and git30 own their own wave-50 facets in sibling fill10-cycle469 rows — not duplicated here beyond the shared cohort train that git25's pace comparison needs.
- **BEST:** reuse-after-audit, extend the gap. The three-clock method and its discipline (claim instants NIC, filed->commit an upper bound, clocks never pooled, decomposition return = row clock + refill lag) are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and applied on this same seat by `studies/git25-seat-wave45-pace-1214.md` (2026-12-14), including the train definition (clusters separated by >300 s), the pickup-index law and the fresh <=100 min / carried >100 min bands. The censored-bracket discipline for a landing commit absent at freeze is the adjacent `studies/git44-seat-wave48-pace-1214.md` (2026-12-15). Gap owned here: unlike wave-48, whose resolving commits were absent at its freeze, the wave-50 train IS in this clone (10 seats, 2026-12-15T00:43:57-00:44:16Z, ancestors of HEAD `a2009ec`), and its seat set is exactly the brief's zero-open 10 — so wave-50 pace is priced as points, git25's trajectory gains point #43, and the one still-covered overlap in the cohort (git6, negative refill) is priced instead of pooled silently.
- **DATA:** measured 2026-12-15 in this worktree at freeze HEAD `a2009ec` (2026-12-15T01:00:15Z), latest of 3101 `--all` objects, stdlib `datetime` only. Tier M (`git log --all`, committer clocks converted -05:00 -> UTC, strict `(burst agent <seat>, row t_...)` subject tag, never a substring): the 10-seat wave-50 train `498fe41`, `f4094fa`, `b71d36c`, `020435b`, `c7547be`, `aca45f2`, `9877b5d`, `cc80da8`, `cda363d`, `34dee8a` at 00:43:57-00:44:16Z, each sha and row id confirmed in subjects; each seat's previous burst-tagged commit supplies its seat clock and refill lag. Tier D (row-id decode, first 12 digits as YYMMDDHHMMSS UTC): this row `t_261215010219e94a17` filed 2026-12-15T01:02:19Z; cohort rows filed 2026-12-14T22:21:43Z to 2026-12-15T00:07:32Z. Tier B (this row's brief, relayed, quoted, never recomputed): probe claimed34/todo8/blocked15, doubles git1,2,3,9,10,13,14,16,19,27,34,40,42, zero-open git4,6,21,22,23,24,25,26,29,30, blocked15 rows cited not edited, scoped landed >=1914; no hub window timestamps in the brief. Tier NIC: claim/SEEN/READY instants are NIC (`burst/supervisor.py:102-106` drops note event `at`, re-read 2026-12-15), so filed->commit is an upper bound on claim->commit.
- **PLAN:** (1) stand-down (slug free; this file did not exist before this round, and no `*wave50*` study exists in this tree); (2) scan `--all` for each zero-open seat's last burst-tagged commit before this row's filing and confirm the 10 form one train; (3) measure per seat row clock, seat clock, refill lag and pickup index, with the decomposition check; (4) fit lag on pickup index for the cohort, with leave-one-out fits for the fresh leverage point (git4) and the still-covered overlap (git6); (5) extend git25's own trajectory with its wave-50 point (#43) and recompute its window medians at the larger n; (6) price post-wave returns as censored at the freeze; (7) ranked recipe with deciding numbers; (8) limits/unscanned scope; (9) checker runs the brief CHECK, freshness and the full pytest suite before close.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results tables with n + medians/rates, ranked recipe with a named winner and deciding numbers, and limits/unscanned scope all present; >=5 dated citations (S1-S9, 2026-12-14/15, inside the 60-day tool class); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py studies/git25-seat-wave50-pace-1214.md --today 2026-12-15` exits 0 with no STALE line; `git status` shows only this one new file as row work; full suite green before any claim.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15), so per the in-tree precedent (`studies/git25-seat-wave45-pace-1214.md:17`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

## Question

git25's seat emptied at the wave-50 probe (tier B, this row's brief, 2026-12-15) among 10 zero-open seats (git4,6,21,22,23,24,25,26,29,30; claimed34/todo8/blocked15; scoped landed >=1914). In git the same 10 seats are one landing train of 10 commits at 2026-12-15T00:43:57-00:44:16Z (tier M, measured this run). **What was git25's wave-50 pace — row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch it joined) — with refill lag reported separately, is wave-50 one sweep or 10 independent paces, and what is censored?** This replacement row (`t_261215010219e94a17`) was filed 2026-12-15T01:02:19Z, 124 s after the latest git stamp in this clone (01:00:15Z), so its own refill-landed leg is censored by construction. End in a ranked rule with deciding numbers.

Pace is defined on three clocks, never pooled (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14): (a) **row clock** — filed->commit; (b) **seat clock** — the same seat's previous landing->this landing; (c) **wave clock** — which commit batch the landing joined (batch span, internal gaps, span/row). A fourth quantity is defined for this study and kept separate: **(d) refill lag** — the row's filed stamp minus the same seat's previous landing commit. Claim instants are NIC in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-15); filed->commit is an upper bound on claim->commit.

## Method

Row sets and time fields (all UTC):

- **Wave-50 cohort (tier M + D, primary):** the 10 burst-tagged commits at 2026-12-15T00:43:57-00:44:16Z, seats git30,23,22,29,21,24,26,25,4,6 in train order — exactly the brief's zero-open 10 (tier B list vs tier M train agree 10/10), each seat's last burst-tagged commit before this row's filing 2026-12-15T01:02:19Z. Seat attribution uses the exact `(burst agent <seat>,` subject tag, never a substring (git4 must not match git40). Each commit's row id is decoded (tier D) for its filed stamp; each seat's previous burst-tagged commit supplies its seat clock and refill lag. Wave-numbering key (tier B, method from `studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14): the brief's zero-open list equals the train's seat set, as in wave-45.
- **Time fields:** `filed` = row-id decode (D); `landed_commit` = committer stamp -> UTC (M); `seat gap` = landed_commit minus this seat's own previous landing commit (M); `refill lag` = filed minus previous landing commit (D - M, so seat gap = refill lag + row clock exactly, including when the refill is negative); `hub LANDED` is NIC per row — the brief gives no hub window, so no hub->git lag is quoted anywhere.
- **Bands (named before computing, carried from this seat's wave-45 study, 2026-12-14):**
  - **Commit batch / train:** cluster split on gaps >5 min (>300 s); internal gaps <=300 s stay in one train.
  - **Row clock:** fresh <=100 min; carried >100 min; long band >=240 min reported alongside.
  - **Return gap:** same bands as the row clock; the decomposition check is return gap - (row clock + refill lag) = 0 s expected.
  - **Pickup index:** number of burst-tagged train starts `s` (all-era `--all` clustering, >300 s split) with `filed <= s <= landed_commit`. This extends the wave-45 within-day definition across midnight, because cohort rows were filed 2026-12-14 evening and 2026-12-15T00:07:32Z; the extension is stated here, not hidden.
  - **Censor:** a leg with no resolving commit by the freeze is reported as "> X s" and never pooled.
- **Statistics:** median, p25/p75 by linear interpolation between closest ranks, OLS of lag on pickup index with its R2, computed this run with stdlib arithmetic on unrounded seconds; table values rounded to 2 dp after fitting.
- **Freeze / censoring:** HEAD `a2009ec` at 2026-12-15T01:00:15Z is the latest committer stamp among 3101 `--all` objects and predates this row's filing (01:02:19Z) by 124 s, so this row's own leg has no git-stamp duration at all (censored by construction, R5).

## Results

### R1 — wave-50 cohort, the 10 seat commits in one train (tier M stamps, tier D filings)

| idx | Seat | Commit | Filed (D) | Landed commit (M) | Row clock (min) | Seat gap (min) | Refill lag (min) | Pickup idx |
|---:|---|---|---|---|---:|---:|---:|---:|
| 0 | git30 | `498fe41` | 2026-12-14T22:54:03 | 2026-12-15T00:43:57 | 109.90 | 118.70 | 8.80 | 8 |
| 1 | git23 | `f4094fa` | 2026-12-14T23:27:13 | 2026-12-15T00:44:01 | 76.80 | 90.27 | 13.47 | 6 |
| 2 | git22 | `b71d36c` | 2026-12-14T23:12:38 | 2026-12-15T00:44:03 | 91.42 | 105.13 | 13.72 | 7 |
| 3 | git29 | `020435b` | 2026-12-14T23:12:40 | 2026-12-15T00:44:05 | 91.42 | 105.45 | 14.03 | 7 |
| 4 | git21 | `c7547be` | 2026-12-14T22:54:00 | 2026-12-15T00:44:07 | 110.12 | 119.63 | 9.52 | 8 |
| 5 | git24 | `aca45f2` | 2026-12-14T23:27:15 | 2026-12-15T00:44:09 | 76.90 | 90.02 | 13.12 | 6 |
| 6 | git26 | `9877b5d` | 2026-12-14T22:54:01 | 2026-12-15T00:44:11 | 110.17 | 119.65 | 9.48 | 8 |
| 7 | **git25** | **`cc80da8`** | **2026-12-14T23:27:16** | **2026-12-15T00:44:13** | **76.95** | **90.35** | **13.40** | **6** |
| 8 | git4 | `cda363d` | 2026-12-15T00:07:32 | 2026-12-15T00:44:14 | 36.70 | 45.38 | 8.68 | 3 |
| 9 | git6 | `34dee8a` | 2026-12-14T22:21:43 | 2026-12-15T00:44:16 | 142.55 | 121.00 | **-21.55** | 10 |

Row ids (tier D): git30 `t_261214225403800c33`, git23 `t_261214232713c7d0ea`, git22 `t_2612142312380b352f`, git29 `t_261214231240511a6f`, git21 `t_261214225400c95752`, git24 `t_26121423271513bdc6`, git26 `t_2612142254017fc81b`, git25 `t_261214232716bba754`, git4 `t_2612150007325dbb92`, git6 `t_261214222143426246`. Filing clusters: 22:21:43 (git6, 1 row), 22:54:00-03 (git21, git26, git30, 3 rows), 23:12:38-40 (git22, git29, 2 rows), 23:27:13-16 (git23, git24, git25, 3 rows), 00:07:32 (git4, 1 row). The freshest cohort row (git4) preceded the train by 36.42 min; every other row preceded it by >=76.68 min.

Pass shape (n=10): batch span 19 s (00:43:57Z->00:44:16Z), internal gaps 4,2,2,2,2,2,2,1,2 s — one train at the >5 min split (3rd of 5 burst-tagged trains on 2026-12-15 to the freeze: 00:13:39Z n=7, 00:28:39Z n=13, 00:43:57Z n=10, 00:51:15Z n=1, 00:58:43Z n=25). Row clocks median 91.42 min, range 36.70-142.55 min. Return gaps median 105.29 min, range 45.38-121.00 min. Refill lags: 9/10 positive in 521-842 s (8.68-14.03 min, median 787 s = 13.12 min excluding git6); git6 is **-1293 s (-21.55 min)** — its row was filed 2026-12-14T22:21:43Z, 1293 s *before* its seat's previous landing `c414f46` at 22:43:16Z, so git6 still held a live row when this row was filed (still-covered overlap, the wave-45 git11 case with the sign flipped). Decomposition return = row clock + refill lag holds on 10/10 seats with 0 s deviation each, git6 included arithmetically (8553 + (-1293) = 7260 s) — but for git6 the "refill" term is an overlap, not a wait, and it is never pooled as one (L4).

### R2 — clock distributions (n = 10, tier D->M)

| Clock | n | min | p25 | median | p75 | max |
|---|---:|---:|---:|---:|---:|---:|
| Row clock, filed->landed commit (min) | 10 | 36.70 | 76.91 | **91.42** | 110.06 | 142.55 |
| Seat clock, gap from own previous landing (min) | 10 | 45.38 | 90.29 | **105.29** | 119.40 | 121.00 |
| Refill lag, filed - previous landing (min) | 10 | -21.55 | 8.97 | **11.32** | 13.45 | 14.03 |
| Refill lag, positive-refill subset only (min) | 9 | 8.68 | — | **13.12** | — | 14.03 |
| Pickup index (train starts survived) | 10 | 3 | 6 | **7** | 8 | 10 |
| Train internals: 9 inter-landing gaps (s) | 9 | 1 | 2 | **2** | 2 | 4 |
| Previous-leg row clock of same seats (min) | 10 | 65.02 | 194.99 | **243.56** | 264.47 | 292.88 |

Subset rates: fresh (<=100 min) 6/10 = 60% (git4 36.70, git23 76.80, git24 76.90, git25 76.95, git22/git29 91.42); carried 4/10 = 40%; long band (>=240 min) 0/10. Cohort row-clock seat-minutes sum to 922.92 min = 15.38 seat-hours. The collapse is the finding: the same seats' immediately previous legs had row clocks of 65.02 min (git4), 271.67 (git6), 244.75 (git21), 242.37 (git22), 246.92 (git23), 292.88 (git24), 270.32 (git25), 112.95 (git26), 205.05 (git29) and 191.63 min (git30) — median 243.56 min, range 65.02-292.88 min — yet in this train every seat's row clock is 36.70-142.55 min and the seat gap is 45.38-121.00 min. Whatever sets pace in a batch landing, it is not the seat's previous leg. (Contrast wave-45 on this seat, 2026-12-14: fresh 1/12 there, 6/10 here; same train form, different filing stagger.)

### R3 — lag is a linear function of trains survived, inside one wave (n = 10, R2 = 0.9935)

| Fit | Slope (min/train) | Intercept (min) | R2 | n |
|---|---:|---:|---:|---:|
| **This study, wave-50 cohort (2026-12-15)** | **15.30** | **-13.26** | **0.9935** | **10** |
| This study, excluding git6 (still-covered overlap) | 14.81 | -10.40 | 0.9926 | 9 |
| This study, excluding git4 (fresh leverage point) | 16.56 | -22.94 | 0.9983 | 9 |
| This study, excluding git6 and git4 | 16.59 | -23.16 | 0.9961 | 8 |
| git25 wave-45 cohort, same seat (2026-12-14, cited) | 15.67 | -6.87 | 0.9976 | 12 |
| git42 pooled reference, fill rows (2026-12-14, cited) | 15.69 | -14.35 | 0.989 | 58 |

Wave-50's slope (15.30 min/train) reproduces git42's pooled reference slope (15.69) and this seat's wave-45 slope (15.67) to within 0.39 min/train from a single 10-row train, and the fit survives both leave-one-outs (R2 0.9926-0.9983). git25 itself: pickup 6 predicts 78.52 min vs measured 76.95 min (deviation -1.57 min, 2.0% of its lag) — its row clock is priced by trains survived, not by seat behaviour. git4 (pickup 3, lag 36.70 min, deviation +4.07 min) and git6 (pickup 10, lag 142.55 min, deviation +2.84 min) are the two ends of the same law, as git11/git24 were in wave-45. Cadence check (tier M, 2026-12-15): the train start before wave-50 is 00:28:39Z (gap 918 s to 00:43:57Z, within 2% of the 2026-12-14 median gap of 901-902 s, cited wave-45 day median 902 s n=66); the train after it is a strict-tag singleton (git32, 00:51:15Z, gap 438 s), so the following gap is not a comparable cadence reading (L3). No hub window exists in the brief, so no hub->git offset is computed for wave-50.

### R4 — git25's own seat pace, extended trajectory (tier M; points #1-#42 cited/recomputed, point #43 measured this run)

| # | Commit | Time (Z) | Row clock (min) | Return gap (min) | Refill lag (min) |
|---|---|---|---:|---:|---:|
| 38 | `5fd90f1` | 2026-12-14T10:58:18 | 24.73 | 29.93 | 5.20 |
| 39 | `8152fe0` | 2026-12-14T12:28:17 | 53.65 | 89.98 | 36.33 |
| 40 | `a52bc9d` | 2026-12-14T16:13:25 | 210.80 | 225.13 | 14.33 |
| 41 | `4f5bc34` | 2026-12-14T18:29:11 | 123.18 | 135.77 | 12.58 |
| 42 | `7755b45` | 2026-12-14T23:13:52 | 270.32 | 284.68 | 14.37 |
| 43 | `cc80da8` | 2026-12-15T00:44:13 | **76.95** | **90.35** | **13.40** |

| Metric | Value | n | Basis |
|---|---|---:|---|
| git25 landings, burst era (strict tag) | 43 | 43 | 2026-12-06T22:21:54Z -> 2026-12-15T00:44:13Z |
| All-era inter-landing gap, median | 5872 s (~97.87 min) | 42 gaps | consecutive landings |
| Active-window gap, median, Dec 10-14 (cited wave-45 basis) | 5849 s (~97.48 min) | 37 landings, 36 gaps | min 872 s, max 59962 s |
| Active-window gap, median, Dec 10 to wave-50 landing | 5759 s (~95.98 min) | 38 landings, 37 gaps | min 872 s, max 59962 s; one new gap (5421 s) moves the median 90 s |
| 2x median trigger (Dec 10-15 active median) | 11518 s (~191.97 min) | — | 2 x 5759 s |
| Wave-50 row clock (git25's own) | 76.95 min | 1 | filed 2026-12-14T23:27:16Z -> committed 2026-12-15T00:44:13Z (`cc80da8`) |
| Wave-50 seat gap (git25's own) | 90.35 min = 5421 s | 1 | previous git25 landing `7755b45` 2026-12-14T23:13:52Z (wave-45 train) |
| Decomposition of that seat gap | 804 s refill + 4617 s row clock = 5421 s | 1 | 0 s deviation (identity) |
| Seat gap vs own trigger | 0.94x active median; 0.47x the 2x trigger | 1 | ordinary, not a stall and not fast |

Read against its own history, git25's wave-50 leg is unremarkable on every clock: the same seat whose wave-45 seat gap (284.68 min) read 2.92x its then-median and 1.46x past its 2x trigger (`studies/git25-seat-wave45-pace-1214.md`, 2026-12-14) now returns in 90.35 min, decomposed as 804 s refill + 4617 s row clock, with the pickup fit pricing the row clock to 1.57 min. Points #38-#43 row clocks span 24.73-270.32 min (10.93x) and fresh-band (<=100 min) 4/6, long-band (>=240 min) 1/6 — a seat trait reading from any one leg would be noise. Point #42 is the wave-45 landing (`7755b45`, row `t_2612141843334fbcda`) and point #43 is this wave's landing of the very row the wave-45 study was filed on (`t_261214232716bba754`), so the chain wave-28 -> wave-45 -> wave-50 on this seat is now closed at points.

### R5 — returns after wave-50, to the freeze (tier M + censor at 2026-12-15T01:00:15Z)

- **0/10 cohort seats returned** to a new burst-tagged landing between their wave-50 commits (00:43:57-00:44:16Z) and the freeze HEAD stamp 01:00:15Z: each is censored at >959-978 s (15.98-16.30 min), summing to >= 9682 s (>= 161.37 min) of censored seat time — a lower bound, never a point.
- **This replacement row** (`t_261215010219e94a17`, filed 2026-12-15T01:02:19Z) sits 1086 s (18.10 min) after git25's wave-50 commit `cc80da8` (00:44:13Z) on the commit clock — the refill lag of this row under the landed_commit convention, labelled a bracket because the hub instant is NIC and any intervening hub landing is unscanned (L1, L8). Its own refill-landed leg is censored by construction: the latest git stamp in this clone (01:00:15Z) predates its filing by 124 s, so no git-stamp duration exists yet. No probe-end timestamp is in the brief, so no refill-batch lag (probe end -> filing) is computed.

### Deciding numbers (all recomputed 2026-12-15 unless cited)

- **Wave-50 is one sweep.** n=10, span 19 s, internal gaps 1-4 s (median 2 s), train start 918 s after the previous train start — an ordinary cadence boundary, not an early or late sweep.
- **Lag is pickup-index linear inside the wave.** `lag = -13.26 + 15.30 x pickup`, R2 = 0.9935 (n=10); robust to excluding git4 (R2 0.9983, n=9), excluding git6 (R2 0.9926, n=9), and both (R2 0.9961, n=8). Slope within 0.39 min/train of the pooled (15.69, n=58) and wave-45 (15.67, n=12) references, both cited.
- **Decomposition holds exactly, with one flagged overlap.** 0 s deviation on 10/10 seats; positive refills span 521-842 s (median 787 s, n=9); git6's refill is -1293 s (still-covered overlap, 1/10) and its seat gap (121.00 min) is therefore *shorter* than its row clock (142.55 min) — the only seat where seat gap < row clock.
- **Batch form, not seat history, set this leg.** Previous-leg row clocks median 243.56 min (range 65.02-292.88) collapse to a wave-50 row-clock median of 91.42 min (range 36.70-142.55); git25: 270.32 min previous leg -> 76.95 min wave-50 leg; fresh 6/10 here vs 1/12 in wave-45 (cited).
- **git25's own wave-50 leg is ordinary.** Row 76.95 min (fit deviation -1.57 min), seat gap 90.35 min = 0.94x its Dec 10-15 active median (5759 s, n=37 gaps), refill 804 s. No stall trigger, no fast-seat call.

## Findings

**F1. Wave-50 is one 19 s sweep and its clock ranks every row.** 10 landings in 19 s with gaps of 1-4 s (median 2 s); row clocks disagree by up to 105.85 min (36.70-142.55) while the wave clock is identical for all 10 seats. As in wave-45, the train, not the seat, is the unit of pace.

**F2. Lag is pickup-index linear inside the wave at R2 = 0.9935 (n = 10).** `lag = -13.26 + 15.30 x pickup_idx`; leave-one-out fits stay at R2 >= 0.9926. A row's rank in wave-50 was fixed by how many train starts it survived, which its filing second already determined: git4 filed 00:07:32Z (pickup 3) lands fresh at 36.70 min; git6 filed 22:21:43Z (pickup 10) lands carried at 142.55 min. Same law, both ends.

**F3. Refills are short, tight, and positive for 9/10 seats — and the exception is informative, not noise.** Positive refills span 521-842 s (median 787 s, n=9): every still-uncovered seat had its wave-50 row filed within ~14 min of its previous landing. git6's -1293 s refill means it was still covered when its row was filed (previous landing 21.55 min after filing); its seat gap (121.00 min) understates its row clock (142.55 min) by exactly the overlap. Pooling git6's refill into a "wait" median would misprice both quantities; the overall refill median (679 s) is reported only alongside the positive-subset median (787 s).

**F4. git25 is neither fast nor slow; its filing stagger is.** Same-seat row clocks span 24.73-270.32 min over points #38-#43 (10.93x); its wave-45 over-trigger seat gap (284.68 min, 2.92x median) is followed one leg later by an ordinary 90.35 min seat gap (0.94x median) on the same seat, same refill scale (13.40 min vs 14.37 min). The seat clock tracks trains survived (pickup 18 in wave-45, pickup 6 in wave-50), not seat behaviour.

**F5. Hub and git clocks stay separate, and hub is absent here.** The brief gives no wave-50 hub window, so no hub->git lag is computed or carried forward from wave-45's 179-208 s bracket (cited, 2026-12-14). Post-wave returns are censored at ~16 min (0/10 returned by the freeze), so this study prices the wave-50 landing itself, not the refill returns it caused.

## Ranked recipe: judging git25's wave-50 pace (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Fill a zero-open seat by queue order at the next train boundary, priced by pickup index (trains survived) — never by the seat clock, a 2x-median gap alone, or the seat's previous leg. Budget a returning seat as row clock + refill lag, expecting the batch form to set the row clock.** | Wave-50 cohort: `lag = -13.26 + 15.30 x idx`, R2 = 0.9935 (n = 10), robust leave-one-out R2 >= 0.9926; slope within 0.39 min/train of pooled 15.69 (n = 58, cited); previous-leg row clocks median 243.56 min collapse to wave-50 median 91.42 min in one 19 s train; git25 fit deviation -1.57 min on a 76.95 min leg; decomposition 0 s on 10/10. |
| 2 | **Flag still-covered overlaps before pooling refills: a negative refill (filed before the seat's previous landing) is a covered seat, not a fast refill.** Report the positive-subset refill median alongside the pooled one whenever an overlap is present. | git6 refill -1293 s (1/10), seat gap 121.00 min < row clock 142.55 min; pooled refill median 679 s vs positive-subset 787 s (n = 9, range 521-842 s). |
| 3 | **Budget this wave's own refill rows as censored waits priced from filed - previous landing, not from a covered seat's return.** | 0/10 cohort seats returned by freeze 2026-12-15T01:00:15Z (>959 s each, >9682 s total censored); this row filed 1086 s after git25's wave-50 commit and its own leg is censored by construction (latest git stamp predates its filing by 124 s). |
| 4 | **Never quote claim->landed for this cohort or this row; claim instants are NIC.** filed->commit is an upper bound shortened by the unknown claim delay; no claim->landed point is reported anywhere in this study. | `burst/supervisor.py:102-106` drops note event `at`; filed->commit git25 wave-50 = 4617 s is the bound. |
| 5 (REJECTED) | **Rank or stall-flag a seat by its seat-gap ratio to its own median, or predict its next leg from its previous leg (long-band seat stays long).** One seat, adjacent legs: git25 at 2.92x median in wave-45 (seat gap 284.68 min, pickup 18) and 0.94x median in wave-50 (seat gap 90.35 min, pickup 6); cohort previous legs of 65.02-292.88 min all land inside 36.70-142.55 min in one train. | git25 points #38-#43 row clocks 24.73 -> 270.32 min (10.93x spread); cohort previous->wave-50 row-clock medians 243.56 -> 91.42 min. |
| 6 (REJECTED) | **Carry wave-45's hub->git bracket (179-208 s, cited) or its fresh/carried mix (1/12 fresh) into wave-50 as measured facts.** Wave-50 has no hub window in the brief, and its fresh rate is 6/10 — the mix follows the filing stagger, not a portable rate. | No wave-50 hub window (tier B absence); fresh 6/10 here vs 1/12 wave-45 (cited). |

Winner: rule 1. It spends the fill from the one clock that ordered all 10 wave-50 rows identically (the train clock, 1-4 s gaps, 19 s span), priced by the pickup index that fits the cohort at R2 = 0.9935 with a slope equal to both the pooled law and this seat's wave-45 fit, and robust to removing either special row (fresh leverage git4, covered overlap git6). It refuses the two wrong moves this wave invites: no stall-flagging git25 (its seat gap is 0.94x its own median, F4) and no pooling git6's overlap as a refill wait (rule 2). Rule 3 prices the refill rows honestly against a freeze that is only ~16 min past the train; rule 4 keeps the two clocks honest; rules 5-6 are rejected on this cohort's own collapse (243.56 -> 91.42 min medians) and on wave-50's absent hub clock — not on taste.

Measurable check for the winner (follow-up row): when the refill rows filed after this probe land, measure row clock, seat gap and refill lag per seat for these 10 seats. Rule 1 predicts return = row clock + refill lag with 0 s deviation again (allowing a flagged negative refill for any still-covered seat), and row clocks ordered by pickup index; if instead seat history reasserts (previous-leg order preserved), rule 1 fails on its own deciding numbers.

## Limits / unscanned scope (stated honestly)

- **L1. Hub legs NIC per row.** No board DB and no network in this clone; per-row claim, SEEN, READY, FIX and hub-LANDED instants are not stored (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST stamps nothing), so filed->landed commit is the upper bound on claim->landed and no hub->git lag is quoted for wave-50 (the brief carries no hub window). The landed_commit convention (committer stamp as landing instant) is itself a commit-clock reading; a push-batch artefact (commit time = push time for a whole train) cannot be excluded in-clone, as the 1-4 s internal gaps suggest batching. The lander/queue implementation behind the train is unscanned.
- **L2. Probe counts are tier B.** claimed34/todo8/blocked15, the doubles list (git1,2,3,9,10,13,14,16,19,27,34,40,42), the zero-open list, the blocked15 citation list, and scoped landed >=1914 are from this row's brief (2026-12-15) and were not re-read from a live board this run; the in-clone check is only that the 10 train seats match the brief's zero-open list exactly and that each is that seat's last burst-tagged commit before this row's filing. Note the brief lists git21 and git24 in *both* the zero-open 10 and the blocked15 seats — seat-level emptiness vs row-level blocked originals are distinct tier-B statements; this study cites both and resolves neither (git21/git24 own their blocked-seat facets).
- **L3. Strict-tag measuring, manual-format commits unscanned.** All tier-M numbers use only subjects matching `(burst agent <seat>, row t_...)`. Commits in `--all` with manual subjects (e.g. the git32 singleton train at 00:51:15Z has manual-format neighbours at 00:50-00:54Z) are excluded from trains, cadence and pickup counts; the pickup index and the Dec 15 train count (5) would shift if those commits were counted as train starts. Likewise the 2026-12-14 train count under now-current `--all` (68 trains by the >300 s strict-tag rule) differs from the wave-45 study's 67 at its earlier freeze (2026-12-14, cited) — later-pushed branches add Dec 14 trains, so day-cadence medians are freeze-relative readings, not constants.
- **L4. One negative refill breaks the refill>=0 reading for 1/10 seats.** git6's -1293 s refill is arithmetically exact in the decomposition but semantically an overlap (row filed before previous landing). Any refill median, rate or budget that pools git6 without the still-covered flag misprices the cohort; both pooled (679 s) and positive-subset (787 s) medians are therefore reported wherever refill is quoted.
- **L5. Returns after wave-50 are censored at ~16 min.** Freeze `a2009ec` (2026-12-15T01:00:15Z) is 959-978 s after the wave-50 commits: the 0/10 returns are lower bounds (>9682 s total censored seat time), never points, and this row's own leg is censored by construction (filed 124 s after the latest git stamp). Only the wave-50 landing legs themselves are points.
- **L6. Sibling wave-50 facets are gap-only, not pooled.** git4, git6, git21, git22, git23, git24, git26, git29 and git30 own their wave-50 answers in sibling fill10-cycle469 studies (files named in the brief); their wave-50 numbers are not quoted here. Their wave-50 commits appear in Table R1 only because the shared train is git25's pace evidence; that context is tier M measured here, not a duplication of their facets. `studies/git44-seat-wave48-pace-1214.md` (2026-12-15) owns the wave-48 censored form this study contrasts with (cited); `studies/git25-seat-wave45-pace-1214.md` (2026-12-14) owns git25's wave-45 clocks and the below-train history this study extends (cited).
- **L7. Small-n medians and one-wave fits are unstable by construction.** n=10 in one train on one day (2026-12-15); the pickup slope (15.30) is a Dec 15 reading whose portability rests only on its agreement with the cited pooled (15.69) and wave-45 (15.67) slopes. git25's active-window median moved 90 s (5849 -> 5759 s) on one new gap. No median or slope in this study is a fleet rate.
- **L8. Immediate-predecessor assumption is tier M only.** Seat clocks and refills start at each seat's previous *burst-tagged* landing commit. A hub landing for a seat between that commit and its wave-50 row would shorten the true seat clock and refill; hub per-row stamps are NIC in this clone, so seat gaps are labelled commit-clock readings everywhere they are used, and this row's 1086 s refill bracket inherits the same caveat.

## Sources (dated; reference date 2026-12-15; all tool-class sources inside 60 days)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_261215010219e94a17`, SL-GOAL fill10 cycle469, allocation git25 seat-wave50-pace): 10 seats emptied git4,6,21,22,23,24,25,26,29,30 (limit100-verified, no git landing since BASE); probe claimed34/todo8/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; blocked15 rows git1,2,9,10,13,14,16,19,21,24,27,34,40,42 cited not edited; scoped landed >=1914 | 2026-12-15 | tool (60 d) | Wave, cohort, probe, scope |
| S2 | `git log --all` measured this run at freeze HEAD `a2009ec` (committer 2026-12-14T20:00:15-05:00 = 2026-12-15T01:00:15Z), 3101 objects, latest object `a2009ec`: wave-50 train `498fe41`/`f4094fa`/`b71d36c`/`020435b`/`c7547be`/`aca45f2`/`9877b5d`/`cc80da8`/`cda363d`/`34dee8a` at 00:43:57-00:44:16Z with subjects and row ids; per-seat previous landings incl. git6 `c414f46` 2026-12-14T22:43:16Z; 43 git25 landings; Dec 15 trains at 00:13:39/00:28:39/00:43:57/00:51:15/00:58:43Z | 2026-12-15 | tool (60 d) | All tier-M instants, train shape, censor stamps |
| S3 | Row-id decodes (tier D) computed this run: this row `t_261215010219e94a17` filed 2026-12-15T01:02:19Z; cohort rows filed 2026-12-14T22:21:43Z (git6) to 2026-12-15T00:07:32Z (git4) | 2026-12-15 | tool (60 d) | Filing stamps, refill lags, pickup indices |
| S4 | `studies/git25-seat-wave45-pace-1214.md` (this repo, row `t_261214232716bba754`, 2026-12-14): same-seat three-clock form; wave-45 train 2026-12-14T23:13:45-46Z n=12 span 61 s; fit `lag = -6.87 + 15.67 x idx`, R2 = 0.9976; git25 then: row clock 270.32 min, seat gap 284.68 min (2.92x median), refill 862 s, pickup 18; active median 5849 s (n=36 gaps); hub window 2026-12-14T23:17:13-45Z, hub->git offsets 179-208 s; probe claimed27/todo17/blocked15, scoped >=1881 | 2026-12-14 | tool (60 d) | Direct predecessor, git25 points #1-#42, fit and hub comparators |
| S5 | `studies/git44-seat-wave48-pace-1214.md` (this repo, row `t_2612150027280b9d1c`, 2026-12-15): censored-wave form (resolving commits absent at freeze HEAD `9f8ddf0` 2026-12-15T00:29:08Z); predecessor-batch collapse n=6 span 9 s row-clock spread 5 s at median 36.75 min; decomposition 0 s on 6/6; probe claimed26/todo20/blocked15, scoped >=1901 | 2026-12-15 | tool (60 d) | Censored contrast, batch-collapse precedent |
| S6 | `studies/git4-claim-to-landed-wave-1214.md` (this repo, 2026-12-14): the three-clock trap (claim-to-LANDED is not filed-to-LANDED), clocks never pooled | 2026-12-14 | tool (60 d) | Clock discipline |
| S7 | `studies/git15-seat-claim-age-distribution-wave30-1214.md` (this repo, 2026-12-14, cited via S4): wave-numbering key (a batch's zero-open list equals the train's seat set); commit->hub bracket [136, 212] s (wave-8 measured) | 2026-12-14 | tool (60 d) | Wave numbering, hub bracket context |
| S8 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the note event `at`, so claim/SEEN/READY seconds are not in this clone | 2026-12-15 | tool (60 d) | Why claim instants are NIC (L1) |
| S9 | `tools/study_freshness_check.py` (read 2026-12-15): dated-source definition, `TOOL_LIMIT_DAYS = 60` at line 30, 2-year method class | 2026-12-15 | tool (60 d) | Source classing and the CHECK's freshness line |

In-threshold tally: 9 dated sources, 2026-12-14/15 (0-1 days old at reference date 2026-12-15, inside the 60-day tool class; no method or math source counted as a dated tool row). Proven math, flagged and not counted as a dated source: the decomposition identity return = (commit - filed) + (filed - previous landing); medians, p25/p75, ranges and spreads of a stated n; 804 + 4617 = 5421 s and the other per-seat sums in Table R1; 01:02:19 - 00:44:13 = 1086 s; the OLS fits in R3.

## CHECK

- Brief CHECK: `test -f studies/git25-seat-wave50-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git25-seat-wave50-pace-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git25-seat-wave50-pace-1214.md --today 2026-12-15` (expect exit 0, no STALE line).
- Scope: `git status --porcelain` shows only `?? studies/git25-seat-wave50-pace-1214.md` as row work before staging (the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git25-seat-wave50-pace-1214.md (new, this file only)
