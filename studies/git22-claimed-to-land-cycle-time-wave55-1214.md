# SL-GOAL study: git22 claimed-to-land cycle time wave-55 — 8 rows in a 15-second pass, median filed->commit 21.38 min, spread only 0.27 min, widest empty interval 0.12 min (no no-land zone, second consecutive wave), all 8/8 fast (fill8 cycle475)

Slug: `git22-claimed-to-land-cycle-time-wave55-1214` · Seat: git22 · Row: `t_261215020712ebf4b7` (SL-GOAL fill8 cycle475; filed 2026-12-15T02:07:12Z by row-id decode, tier D)
Study date: 2026-12-15.

FILES: studies/git22-claimed-to-land-cycle-time-wave55-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, made by the harness to configure this session). It is not row work, is never staged or committed by this row, and is restored before the final status read (same handling as `studies/git22-claimed-to-land-cycle-time-wave53-1214.md:8`, 2026-12-15).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout 2026-12-15: `ls tools/` holds only `study_freshness_check.py`, so the door path does not exist here, per in-tree precedent (`studies/git22-claimed-to-land-cycle-time-wave53-1214.md:12`, 2026-12-15). The note ships inside the deliverable; no door pass is claimed, and no separate gates file is created in the repo because the brief allows only this one new study file.

- **ASKS**: one dated-source study answering the fill8-cycle475 git22 allocation: claimed->land cycle time on the wave-55 cohort — the 8 seats emptied when their rows landed git at 2026-12-15T02:00:49-01:15Z as written in the brief (git21,22,23,24,25,26,29,30; proofs PASS, brief tier B), read at probe claimed43/todo1/blocked15 with zero-open exactly those 8 seats and scoped landed >= 1960 (8 new since 2026-12-15T01:57:06Z). No still-covered exclusion is named in this brief, so the wave-55 slice is 8/8 = 100% of the cohort at probe. The other seven fill8-cycle475 facets (git21 blocked-seat recovery, git23 verdict ordering, git24 READY->LAND speed, git25 seat pace, git26 squash share, git29 FIX->READY->LANDED, git30 FIX->LANDED recovery) own their own legs — cited, never duplicated. Deliverable is this one new file; no engine/bot code, no other study touched.
- **BEST**: reuse-after-audit. This seat's house form (`studies/git22-claimed-to-land-cycle-time-wave53-1214.md`, 2026-12-15) owns the band bins (A<20, B 20-60, C 60-120, D 120-200, E>=200 min), the seat-set cluster identification, the widest-empty-interval read and the carried-constant test; the closest precedents are wave-53 (n=8, median 26.52 min, widest zone 0.10 min — the degenerate no-zone pass) and wave-50b (n=10, median 91.42 min, widest zone 40.10 min). Gap owned here: no wave-55 filed->commit distribution exists in-clone, and this cohort is the second consecutive single-filing-minute cohort in this chain — all 8 rows filed 2026-12-15T01:37:25-37Z — so whether its empty-interval read repeats wave-53's no-zone degenerate case (widest gap 0.12 min here: yes, no zone) and its hub-window bracket (filed->hub median in [23.29, 23.72] min) are unmeasured until this file. DECIDED: the brief hub window's closing token is read as 2026-12-15T02:01:15Z (the brief writes `02:00:49-01:15Z`); the git cluster it brackets is measured independently below, and every hub leg stays an interval under that reading, flagged as unscanned certainty in Limits.
- **DATA**: measured 2026-12-15 in this checkout, stdlib only, no network. HEAD is `871754b` (committer 2026-12-14T20:59:00-05:00 = 2026-12-15T01:59:00Z), and its first-parent ancestry carries the wave-55 carrier commits directly: the contiguous cluster 2026-12-15T01:58:45-01:59:00Z (15 s span), exactly the brief's 8 seats, one per seat, each subject carrying its row id (`6400631` git21, `6c1db5b` git30, `5639a63` git29, `f2b092e` git22, `7aa2e8a` git24, `d5ac083` git23, `551f72c` git25, `871754b` git26), author==committer 8/8; previous first-parent commit `0497e03` at 2026-12-15T01:43:42Z (903 s before the cluster opens). Filing times are tier-D row-id decodes; landed-commit times are tier-C committer times converted from -05:00 to UTC; the hub landing window 2026-12-15T02:00:49-02:01:15Z (DECIDED reading above) is tier B from the brief (E2). Claim instants and per-row hub seconds are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore:8` keeps `.superleader/` out of the repo), so filed->commit (tier D->C) is the primary measured quantity and filed->hub is reported only as a per-row interval from the tier-B window, labelled as such.
- **PLAN**: (1) stand-down, confirm slug free (measured 2026-12-15: `ls studies/ | grep -c wave55` = 0); (2) fix the wave-55 cohort from the brief and identify it by seat-set match in first-parent commits at HEAD; (3) decode filings, compute filed->commit per row; (4) band by A-E bins and <1h/1-4h/>4h, filing minute, empty intervals; (5) bracket filed->hub and commit->hub from the brief window; (6) carried-constant test (60/75/170/201) plus a wave-55-fitted constant tested backwards on neighbouring trains; (7) ranked recipe with deciding numbers; (8) limits/unscanned scope; (9) checker runs the brief CHECK + freshness + full suite; (10) commit only this file by explicit path.
- **DONE-10/10**: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads/gaps), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-15); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; `git status --porcelain` shows only this file added (pre-existing harness `opencode.json` edit never staged); full suite green with pass count on the RESULT line.

Stand-down: `studies/git22-claimed-to-land-cycle-time-wave55-1214.md` did not exist before this round and `ls studies/ | grep -c wave55` returns 0 (measured 2026-12-15), so no landed wave-55 predecessor exists in this clone to duplicate. This seat's prior claimed-to-land files own wave-9, wave-21, wave-29, wave-44, wave-50b and wave-53 only (`studies/git22-claimed-to-land-cycle-time-wave53-1214.md:20`, 2026-12-15). The sibling fill8 facets are in flight on their own rows at scan (their `burst/t_2612150207*` branches exist in-clone, all still at HEAD `871754b`, no cycle475 commits yet); their per-row legs are NIC here and are cited as owners, not duplicated. Gap-only against the prior fills: this file adds only wave-55's own distribution and its repeat-no-zone read; every earlier wave's number is quoted, not re-derived, except the neighbour trains recomputed for placement in E7.

## Question

The brief records that 8 seats were emptied when 8 rows landed git at 2026-12-15T02:00:49-01:15Z as written (git21,22,23,24,25,26,29,30; proofs PASS), triggering this fill8 cycle475 refill; at probe the board read claimed43/todo1/blocked15 and every cohort seat read zero-open. **Claim-to-landed** = claimed -> LANDED, the true cycle. Claim instants are hub-side and NIC in this clone, so this study measures **filed->commit** (tier D -> tier C) per row, brackets **filed->hub** (tier D -> tier B window) per row, and reports both distributions — not one mean. **What did the wave-55 rows' cycles actually measure (n + medians/rates), does this pass repeat wave-53's no-land zone (or lack of one), and what rule should a lead apply at the next pass?**

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the cycle-time rule: a lead who prices a wave row's wait from a carried constant or a carried no-land zone mis-states the wait — wave-55's pass, like wave-53's, has no zone at all — and mis-routes rows the next pass would have landed.

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git22-claimed-to-land-cycle-time-wave53-1214.md` (git22, 2026-12-15) — this seat's latest house form: n=8, median 26.52 min, 8/8 fast, widest empty interval 0.10 min (no zone), carried constants 60/75/170/201 firing 0/8, refill filing lag 514 s. Its cohort is the 2026-12-15T01:28:40-01:28:53Z train; the wave-55 cohort's rows are the cycle472 replacement studies that train triggered.
2. `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` (git22, 2026-12-15) — n=10, median 91.42 min, 1/10 fast, widest empty interval 40.10 min at the fresh edge on a single fast row, carried constants 60/75 firing 9/10. Its cohort is the 2026-12-15T00:43:57-00:44:16Z train.
3. `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (git12, 2026-12-15) — n=13, median 61.55 min, widest empty interval 33.00 min at the carried edge; filing-batch invariance <= 0.53 min.
4. `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` (git22, 2026-12-14) — n=9, median 205.05 min, 1/9 fast, candidate zone (46.98, 66.97) unadopted on a single fast row; the zone-adoption rule (second pass, >=2 fast rows) reused here.
5. `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md:21,51` (git7, 2026-12-14) — the zero-open-slice definition for this facet.
6. `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (git5, 2026-12-14) — the <1h / 1-4h / >4h filing-age banding shape quoted beside the A-E bins here.
7. `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14) — three-clock split; -05:00 committer-offset trap (5 h if unconverted).
8. `burst/supervisor.py:33,93-94,102-106` (re-read 2026-12-15) — `NAP_S=60`; claim POST stamps nothing; `notes_of` keeps only `{by, note}` and drops event `at`.
9. `tools/study_freshness_check.py` (read 2026-12-15) — dated-source age classes: tool/data sources within 60 days, method sources within 2 years of the reference date.

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore:8` excludes `.superleader/` (verified this run) |
| E2 | Wave-55 refill trigger: 8 rows landed git at 2026-12-15T02:00:49-01:15Z as written in the brief (git21,22,23,24,25,26,29,30; proofs PASS); at-probe claimed43/todo1/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open exactly those 8 seats; scoped landed >= 1960 (8 new since 2026-12-15T01:57:06Z); blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals | brief of row `t_261215020712ebf4b7` (fill8 cycle475, 2026-12-15), tier B; closing token read as 02:01:15Z, DECIDED above |
| E3 | The 8 wave-55 carrier commits: the contiguous first-parent cluster 2026-12-15T01:58:45Z (`6400631`, git21) … 01:59:00Z (`871754b`, git26) — 15 s span, one per brief seat, seats in commit order git21,30,29,22,24,23,25,26; previous first-parent commit `0497e03` at 01:43:42Z (903 s gap); author==committer 8/8; each commit subject carries its row id | `git log --first-parent HEAD`, measured 2026-12-15 in-clone, tier C/M |
| E4 | Row-id filing decodes (tier D): git21 2026-12-15T01:37:25Z, git22 01:37:27Z, git23 01:37:29Z, git24 01:37:31Z, git25 01:37:32Z, git26 01:37:34Z, git29 01:37:36Z, git30 01:37:37Z — one filing minute, 12 s window | row-id decode (first 12 digits YYMMDDHHMMSS UTC), measured 2026-12-15 |
| E5 | Per-row filed->commit deltas (this run, tier D->C): git30 1270 s / 21.17 min; git29 1273 / 21.22; git21 1280 / 21.33; git24 1282 / 21.37; git22 1284 / 21.40; git25 1285 / 21.42; git23 1286 / 21.43; git26 1286 / 21.43; median 21.38 min ((1282+1284)/2 = 1283 s); spread 16 s = 0.27 min | derived this run from E3+E4 |
| E6 | Filed->hub ages from the brief window (tier B, DECIDED reading): per row [02:00:49 − filed, 02:01:15 − filed], each interval 26 s wide; median bracketed [23.29, 23.72] min; commit->hub bracketed [109, 150] s overall (per row [124,150] s … [109,135] s, see per-row table) | brief window (E2) + E3/E4 stamps, derived this run |
| E7 | Neighbour trains validate the identification and the cadence: first-parent trains at 2026-12-15T01:13:43-01:14:04Z (n=6), 01:28:40-01:28:53Z (n=8, wave-53), a single commit at 01:43:42Z (`0497e03`, git28, board age 31.30 min), and this wave-55 train at 01:58:45-01:59:00Z (n=8), with inter-train gaps 876-903 s across the evening (01:14:04->01:28:40Z: 876 s; 01:28:53->01:43:42Z: 889 s; 01:43:42->01:58:45Z: 903 s) | `git log --first-parent HEAD`, measured 2026-12-15, tier C/M |
| E8 | This row's own filing stamp is 2026-12-15T02:07:12Z (tier D decode of `t_261215020712ebf4b7`) — 492 s after the wave-55 git close 01:59:00Z, 357 s after the DECIDED hub close 02:01:15Z. The 8 cycle475 refill branches in-clone (`burst/t_2612150207*`) decode to filings 2026-12-15T02:07:11-02:07:23Z; their seat assignment is NIC (branch tips still at HEAD `871754b`, no cycle475 commits yet) | row-id decode + `git for-each-ref`, measured 2026-12-15 |

## Method

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub-stated, NIC = not in clone):

- **Wave identity (tier B+M, DECIDED in STUDY note):** the brief's 8 landed seats matched seat-first against first-parent commits at HEAD gives exactly one cluster: 2026-12-15T01:58:45-01:59:00Z, 8 commits, seats git21,30,29,22,24,23,25,26 in commit order. The brief's hub window (read as 02:00:49-02:01:15Z, tier B) sits 109-150 s after this git cluster, the same shape as wave-53's [126, 157] s commit->hub bracket (`studies/git22-claimed-to-land-cycle-time-wave53-1214.md:60`, 2026-12-15). No hub per-row seconds exist in-clone, so the hub landing instant per row stays an interval, never a point.
- **Wave-55 cohort (primary, n=8 rows / 8 seats):** the 8 commits in E3, one per seat, each with its row id in the subject: `6400631` git21 `t_26121501372532a024`, `6c1db5b` git30 `t_26121501373738e144`, `5639a63` git29 `t_26121501373620bdb1`, `f2b092e` git22 `t_2612150137274a5731`, `7aa2e8a` git24 `t_261215013731550fdf`, `d5ac083` git23 `t_261215013729ddce68`, `551f72c` git25 `t_261215013732856a23`, `871754b` git26 `t_261215013734eb367e`. No seat has two commits in the cluster. These are the cycle472 fill8 replacement rows for the wave-53 cohort (`studies/git22-claimed-to-land-cycle-time-wave53-1214.md:61`, 2026-12-15).
- **Comparison cohorts (cited, not duplicated):** wave-53 (n=8, 26.27-26.62 min, median 26.52, widest empty interval 0.10 min, `studies/git22-claimed-to-land-cycle-time-wave53-1214.md:106,127`, 2026-12-15); wave-50b (n=10, 36.70-142.55 min, median 91.42, widest empty interval 40.10 min, `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md:111,135`, 2026-12-15); wave-49b (n=13, median 61.55, `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md`, 2026-12-15); wave-44 (n=9, median 205.05, `studies/git22-claimed-to-land-cycle-time-wave44-1214.md`, 2026-12-14). Two neighbouring trains are recomputed this run for placement only and left unlabelled (their hub wave numbers are unscanned, E7): the 01:13:43-01:14:04Z train (n=6) and the single 01:43:42Z commit (n=1, git28); the wave-53 train is recomputed as the backwards-test carrier (F7).
- **Replacement rows (outside the cohort):** the fill8-cycle475 rows, one per emptied seat (8 rows, this row at 2026-12-15T02:07:12Z, E8). They are the fill this cycle produced, not observations; their ages are not measurable at scan and are not reported as cycles.

Time fields and their tiers (fixed before results, per prior-work items 1 and 7):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second.
- **Landed-commit (tier C):** git committer time converted to UTC. Offsets here are -05:00, so an unconverted reading is 5 h wrong. Author==committer on 8/8 cluster commits, so the stamp is the lander's squash time on this cluster (E3).
- **Hub landing instant (tier B interval):** the brief window read as 2026-12-15T02:00:49-02:01:15Z (E2, DECIDED). Per-row hub instants are NIC; filed->hub and commit->hub are reported as intervals per row (E6), never pooled with the git clock as points.
- **Claim instant:** NIC in this clone (E1); filed->commit is reported as the measured upper bound on claim->commit, labelled as such.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')`, the wave-44/wave-49b/wave-50b/wave-53 method, reproducible from the per-row table below.

Bands, fixed before results:

- **Board age** = landing commit − filed stamp, minutes; the measured upper bound on claim->landed.
- **House bins (wave-44 form):** A <20, B 20-60, C 60-120, D 120-200, E >=200 min. Fast/slow cut 60 min; fast = <=60 min.
- **Filing-age bands (wave-35/wave-49b shape, quoted beside the bins):** <1 h / 1-4 h / >4 h.
- **Filing batch:** rows grouped by tier-D filing minute (wave-55 has exactly 1 minute-batch: 2026-12-15T01:37Z, n=8).
- **Empty intervals:** gaps between successive sorted board ages; the widest is this pass's no-land zone, re-read per wave, never carried. A zone is adoptable as a re-read cut only after a second pass confirms an edge with >=2 fast rows (wave-44 rule, prior-work item 4). Where the widest gap is sub-minute, there is no zone to adopt (this wave and wave-53, F4).
- **Carried constants:** every re-route number a prior wave published (60, 75, 170, 201 min), each tested against this cohort's own ages; plus a wave-55-fitted constant tested backwards against the neighbouring trains.
- **Cluster rule:** maximal run with successive commit gaps <=120 s; the 15 s train with gaps <=3 s is one land cluster.

Censoring: all 8 cohort rows landed inside the studied cluster, so no censoring applies to the cohort itself; claim legs stay censored at filing (bound, E1), never counted as zero. Board age is not pass membership: the pass is age-blind at this scale (F6), so this study claims only cycle length inside the pass a row actually entered.

## Results

### Per-row table (wave-55 cohort, n=8, board age = commit − filed, tiers D/C; hub legs tier B intervals)

| # (commit order) | Seat | Row id | Filed (D, UTC) | Landed commit (C, sha, UTC) | Board age (min) | Band | Filed->hub interval (min) | Commit->hub interval (s) |
|---:|---|---|---|---|---:|---|---:|---:|
| 1 | git21 | `t_26121501372532a024` | 2026-12-15 01:37:25 | 2026-12-15 01:58:45 `6400631` | 21.33 (1280 s) | B | [23.40, 23.83] | [124, 150] |
| 2 | git30 | `t_26121501373738e144` | 01:37:37 | 01:58:47 `6c1db5b` | 21.17 (1270 s) | B | [23.20, 23.63] | [122, 148] |
| 3 | git29 | `t_26121501373620bdb1` | 01:37:36 | 01:58:49 `5639a63` | 21.22 (1273 s) | B | [23.22, 23.65] | [120, 146] |
| 4 | git22 | `t_2612150137274a5731` | 01:37:27 | 01:58:51 `f2b092e` | 21.40 (1284 s) | B | [23.37, 23.80] | [118, 144] |
| 5 | git24 | `t_261215013731550fdf` | 01:37:31 | 01:58:53 `7aa2e8a` | 21.37 (1282 s) | B | [23.30, 23.73] | [116, 142] |
| 6 | git23 | `t_261215013729ddce68` | 01:37:29 | 01:58:55 `d5ac083` | 21.43 (1286 s) | B | [23.33, 23.77] | [114, 140] |
| 7 | git25 | `t_261215013732856a23` | 01:37:32 | 01:58:57 `551f72c` | 21.42 (1285 s) | B | [23.28, 23.72] | [112, 138] |
| 8 | git26 | `t_261215013734eb367e` | 01:37:34 | 01:59:00 `871754b` | 21.43 (1286 s) | B | [23.25, 23.68] | [109, 135] |

Git cluster window 15 s (01:58:45-01:59:00Z), inter-commit gaps 2,2,2,2,2,2,3 s (median 2 s); filing window 12 s (2026-12-15T01:37:25-01:37:37Z). Hub legs are intervals from the brief window read as 02:00:49-02:01:15Z (tier B, E2/E6); the per-row pairing inside the window is NIC, so no per-row hub point is quoted. The blocked15-at-probe seat list (tier B, E2) intersects this cohort in 2/8 seats (git21, git24, cite only); doubles intersect in 0/8. These are at-probe seat lists, not HELP-original markings on cohort rows.

### Distribution (wave-55, n=8; comparison cohorts quoted or recomputed and labelled)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) | Spread (min) | Fast (<=60) | Bands A/B/C/D/E |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **Wave-55 board age (this run)** | **8** | **21.17** | **21.25** | **21.38** | **21.43** | **21.43** | **21.35** | **0.27** | **8/8** | **0/8/0/0/0** |
| Wave-53 (`studies/git22-...wave53-1214.md:106`, 2026-12-15) | 8 | 26.27 | 26.37 | 26.52 | 26.57 | 26.62 | 26.48 | 0.35 | 8/8 | 0/8/0/0/0 |
| Wave-50b (`studies/git22-...wave50b-1214.md:111`, 2026-12-15) | 10 | 36.70 | 76.88 | 91.42 | 110.13 | 142.55 | 92.29 | 105.85 | 1/10 | 0/1/8/1/0 |
| Wave-49b (`studies/git12-...wave49b-1214.md`, 2026-12-15) | 13 | 20.30 | 21.26 | 61.55 | 61.86 | 95.07 | 50.46 | 74.77 | 6/13 | — |
| Wave-44 (`studies/git22-...wave44-1214.md`, 2026-12-14) | 9 | 46.98 | 82.04 | 205.05 | 248.64 | 255.05 | 175.24 | 208.07 | 1/9 | 0/1/2/1/5 |
| Train 2026-12-15T01:13Z, unlabelled (recomputed this run, context) | 6 | 46.55 | 102.39 | 121.25 | 139.75 | 139.98 | 114.95 | 93.43 | 1/6 | 0/1/0/5/0 |
| Single commit 2026-12-15T01:43Z, unlabelled (recomputed this run, context) | 1 | 31.30 | — | 31.30 | — | 31.30 | 31.30 | 0.00 | 1/1 | 0/1/0/0/0 |

Rates for wave-55: <1 h 8/8 = 100.0%; 1-4 h 0/8 = 0.0%; >4 h 0/8 = 0.0%. The median (21.38 min) is the mean of the git24 (1282 s) and git22 (1284 s) middle pair and sits 0.04 min above the mean (21.35 min) — at this spread the whole distribution is one point for routing purposes: every row's cycle is the pass time minus a filing stamp inside a 12 s window (next table). Against wave-53 (median 26.52 min, <1 h share 100.0%) the pass ran −5.13 min faster at the median with the fresh share unchanged at 100.0%; against wave-50b (median 91.42 min, <1 h share 10.0%) it is −70.04 min at the median. Filed->hub (tier B interval): median bracketed [23.29, 23.72] min, all 8 rows fast under either edge (max edge 23.83 min <= 60).

### Filing batch sets the cycle — one batch, spread bounded by construction (n=8)

| Cohort | Filing batch | n | Board ages (min) | Median (min) | Within-batch spread (min) |
|---|---|---:|---|---:|---:|
| Wave-55 | 2026-12-15 01:37Z | 8 | 21.17, 21.22, 21.33, 21.37, 21.40, 21.42, 21.43, 21.43 | 21.38 | 0.27 |

Rates: the single multi-row minute-batch carries 8/8 rows = 100.0% of the cohort with spread 0.27 min (16 s). With filings inside 12 s and commits inside 15 s, the age spread is bounded by construction at <= 27 s (12 s + 15 s), and the observed 16 s sits inside that bound. As on wave-53, the cohort's spread is therefore not a measured invariance discovery but the pass-minus-filing identity at second scale — board age here is the filing stamp re-expressed to within 16 s. That is exactly why no filing-clock number can price the next wave's cycle: the next filing batch lands at the next pass time, wherever the cadence puts it (876-903 s between trains this run, E7).

### Empty intervals: widest zone is 0.12 min — no no-land zone, second consecutive wave

| Gap (sorted board ages) | Width (min) | Reading |
|---|---:|---|
| 21.22 -> 21.33 | 0.12 | **widest empty interval** — between git29 (1273 s) and git21 (1280 s) |
| 21.17 -> 21.22 | 0.05 | between git30 and git29, the two youngest-ages rows |
| 21.33 -> 21.37 | 0.03 | between git21 and git24 |
| 21.37 -> 21.40 | 0.03 | between git24 and git22 |
| all other gaps | <= 0.03 | inside the tie cluster (21.43 x2) |

Zone widths across waves: 85.8 (wave-6) -> 87.0 (wave-8) -> 192.97 (wave-16) -> 194.78 (wave-32) -> 132.57 (wave-45) -> 33.00 (wave-49b) -> 40.10 (wave-50b) -> 0.10 (wave-53) -> **0.12 (wave-55)**, at a different position and a different width each wave. Wave-55 confirms the degenerate case wave-53 first showed: with fast n=8 all inside 0.27 min, there is no empty interval deep enough to read a re-read cut from, and adopting the 0.12-min gap (7 s, between two rows 7 s apart in filed->commit age) as a cut would re-route on jitter. No zone is adopted for this pass; the slow cut for a wave-55-shaped pass is the pass's own observed max plus one pass interval (recipe rule 1).

### The carried-constant test (four numbers, and a wave-55-fitted constant tested backwards)

| Carried constant | Source (dated) | Fires on wave-55 | Margin to wave-55 max (21.43) | Wave-55-fitted constant (> 21.43 min) tested backwards |
|---|---|---|---|---|
| 60-min slow cut | git5 wave-6, 2026-12-14 | 0/8 | 38.57 min below | would fire 8/8 on wave-53 rows (min 26.27) |
| 75-min pooled mid-zone | git11 wave-8, 2026-12-14 | 0/8 | 53.57 min below | would fire 1/1 on the 01:43Z single (31.30) |
| 170-min re-route floor | git5 wave-6 rule 1, 2026-12-14 | 0/8 | 148.57 min below | would fire 6/6 on the 01:13Z train (min 46.55) |
| 201-min re-route threshold | git11 wave-8 F5, 2026-12-14 | 0/8 | 179.57 min below | would fire 10/10 on wave-50b rows (min 36.70) |

All four carried constants fire on nothing here, as on wave-53 (`studies/git22-claimed-to-land-cycle-time-wave53-1214.md:139-142`, 2026-12-15). In the other direction, a wave-55-fitted zero-re-route constant (> 21.43 min) would have re-routed every wave-53 row, the 01:43Z single, every 01:13Z-train row and every wave-50b row before they landed. The zero-re-route constant is wave-local in both directions (> 95.07 wave-49b, > 142.55 wave-50b, > 26.62 wave-53, > 21.43 wave-55) — a number not to store. Seat identity carries nothing either: seat git22's own rows priced 26.53 min on wave-53 (per-row table there, 2026-12-15) and 21.40 min here.

### The pass is age-blind at second scale (n=8)

Commit order inside the 15 s cluster: git21 (21.33), git30 (21.17), git29 (21.22), git22 (21.40), git24 (21.37), git23 (21.43), git25 (21.42), git26 (21.43). Youngest row (git30, 21.17) landed 2nd of 8; oldest tie (git23/git26, 21.43) landed 6th and 8th; first-filed row (git21, 01:37:25Z) landed 1st. Spearman rho between filing order and commit order = +0.119 (n=8, this run, derived, average ranks for the age tie) — opposite in sign to wave-53's −0.381 (n=8) and wave-49b's −0.396 (n=13), and at a total age spread of 16 s the ranks are seconds-level jitter, so no ordering claim is made beyond "not monotone" (mechanism unscanned, E1). Filing order itself was seat order (git21,22,23,24,25,26,29,30 filed 01:37:25-37Z, E4); commit order was not.

### The refill leg available in-clone (tier D x8 branches, seats NIC)

| Leg | Value | Carriers |
|---|---|---|
| Wave-55 git close -> this row's filing | 492 s (close 2026-12-15T01:59:00Z -> filed 02:07:12Z, tier D) | row-id decode `t_261215020712ebf4b7` + git cluster close (E3/E8) |
| Wave-55 hub close -> this row's filing | 357 s (DECIDED hub close 02:01:15Z -> filed 02:07:12Z, tier B/D) | brief (E2) + row-id decode |
| All 8 cycle475 refill filings | 2026-12-15T02:07:11-02:07:23Z (8 branches `burst/t_2612150207*` in-clone; seats NIC) — refill lag from git close 491-503 s, from hub close 356-368 s | `git for-each-ref`, this run (E8) |
| Inter-train cadence this run | 876-903 s (three gaps, E7) — both refill lags above are inside one cadence step | `git log --first-parent HEAD`, this run |

The 492 s refill filing lag is shorter than one sweep cadence (876-903 s) and much shorter than wave-50b's 1078 s refill lag, which spanned an intervening train (`studies/git22-claimed-to-land-cycle-time-wave50b-1214.md:171-175`, 2026-12-15) — but the two lags end at different probe points against different intervening trains, so they are not pooled. Whether the other seven cycle475 rows were claimed promptly cannot be read from git; per-row claim order stays NIC until the hub exports the claim instant (`burst/supervisor.py:102-106`).

## Findings

F1. **Wave-55 is measurable: 8/8 filed->commit rows in one 15-second first-parent cluster identified by seat-set match.** The cluster absorbed a 0.27-min board-age spread (21.17-21.43 min) — tighter than wave-53's 0.35 min (wave-50b 105.85 min, wave-49b 74.77 min, wave-44 208.07 min). The brief's hub window (read as 02:00:49-02:01:15Z) brackets the git cluster at [109, 150] s commit->hub, so the wave identity is a reconstruction with a tier-B hub bracket, labelled as such, not a hub join.

F2. **The distribution is a single filing batch: median 21.38 min (git24/git22 middle pair, 1282/1284 s), mean 21.35 min, all 8/8 fast.** Rates: <1 h 100.0%, 1-4 h 0%, >4 h 0%; house bins A/B/C/D/E = 0/8/0/0/0. Against wave-53 (median 26.52, <1 h 100.0%) the pass ran −5.13 min faster at the median with the fresh share unchanged; filed->hub median is bracketed [23.29, 23.72] min (tier B interval, E6), still 100.0% fast.

F3. **Inside the pass, board age is the filing stamp re-expressed to within 16 s — by construction.** All 8 rows filed inside 12 s (2026-12-15T01:37:25-37Z) and committed inside 15 s, so the age spread is bounded at <= 27 s regardless of mechanism; the observed 16 s sits inside that bound. The wave-49b/wave-50b/wave-53 filing-minute invariance (<= 0.53 / <= 0.27 / 0.35 min, 2026-12-15) holds here trivially at 0.27 min for the single batch — the identity, not a discovery, and it prices nothing about the next batch.

F4. **Wave-55 has no no-land zone: widest empty interval 0.12 min (7 s) — the second consecutive zone-less pass.** Widths across waves 85.8 / 87.0 / 192.97 / 194.78 / 132.57 / 33.00 / 40.10 / 0.10 / 0.12 min at different positions each wave. With fast n=8 inside 0.27 min there is no edge deep enough to adopt as a re-read cut under the wave-44 rule (second pass, >=2 fast rows on the edge) — the 0.12-min gap is between-row jitter, and wave-53's 0.10-min gap at a different age position confirms the width itself does not carry either. The zone read for this pass returns "no zone", and the slow cut falls back to the pass's observed max plus one pass interval (recipe rule 1).

F5. **The classifying clock is board age at the pass; the filing clock and seat identity price nothing across waves.** Seat git22's rows priced 26.53 min (wave-53) and 21.40 min (wave-55); the pass moved every wave (medians 205.05 -> 61.55 -> 91.42 -> 26.52 -> 21.38 min, 2026-12-14/15). The filing minute 01:37Z exists only in this cohort, so no same-minute cross-wave pair exists here; the deciding comparison is instead the pass-time identity (F3): age = pass − filing, and the pass moved every wave. No filing-hour or filing-minute rule classifies a cycle across waves.

F6. **The pass is age-blind at second scale.** Youngest git30 (21.17) landed 2nd of 8, the 21.43 tie landed 6th and 8th, first-filed git21 landed 1st; filing-vs-commit Spearman rho = +0.119 (n=8), vs −0.381 on wave-53 and −0.396 on wave-49b — signs disagree across waves and at a 16 s total spread the ranks are jitter. Age predicted nothing about order inside the pass on any of the three (observed order only; mechanism unscanned, E1).

F7. **Carried constants fire on nothing here, and a wave-55-fitted constant fires everywhere backwards.** 60/75/170/201 all fire 0/8 (max 21.43 min, 38.57-179.57 min below each constant), as on wave-53 (2026-12-15). A wave-55-fitted > 21.43-min constant would re-route 8/8 wave-53 rows, the 01:43Z single, 6/6 of the 01:13Z train and 10/10 wave-50b rows before they landed. The zero-re-route constant is wave-local in both directions — a number not to store.

F8. **The wave-55 slice equals the full cohort at this probe, and the refill legs are fast and tight.** Zero-open = all 8 cohort seats (100%, as wave-53's 8/8 and wave-50b's 10/10, vs wave-46b's 82%). Probe total 59 rows (claimed43/todo1/blocked15): blocked rate 25.4%, claimed rate 72.9%, todo rate 1.7%. Blocked15-at-probe seats intersect the cohort in 2/8 (git21, git24, cite only); doubles intersect in 0/8. This row filed 492 s after the git close (357 s after the DECIDED hub close), inside one 876-903 s cadence step; all 8 cycle475 refill filings landed inside 2026-12-15T02:07:11-23Z (E8), seats NIC. The claimed-heavy probe mix (43/59 claimed vs wave-53's 11/59) is a probe-time stock, not a cycle measurement, and is not pooled into any cycle number.

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the expected wait from the row's board age at the pass (landing commit minus the row's filed stamp). Read the slow cut off that pass's own widest empty interval only if the gap is deep enough to carry an edge (>=2 fast rows on the edge, wave-44 rule); if the widest gap is sub-minute there is no zone — call a row slow only past the pass's own observed max plus one pass interval. Identify the pass in git by seat set + tight commit cluster when the brief carries only a hub window. Never carry a number from the previous wave.** | Wave-55 n=8: median 21.38 min (git24/git22 middle pair, 1282/1284 s), min 21.17 (git30), max 21.43 (git23/git26 tie), spread 0.27 min, widest empty interval 0.12 min (no zone — second consecutive degenerate pass after wave-53's 0.10 min), single filing batch 01:37Z spread 0.27 min bounded by the 12 s + 15 s construction. Zone widths 85.8 -> 87.0 -> 192.97 -> 194.78 -> 132.57 -> 33.00 -> 40.10 -> 0.10 -> 0.12 prove no width or position carries. |
| 2 | **Split the legs when reporting: quote filed->commit (measured, tier D/C) and filed->hub only as an interval from the brief window; label claim->landed a bound while claim instants are NIC; never pool the git clock with a hub point.** | Every point number here is filed->commit. Hub legs: filed->hub median in [23.29, 23.72] min, per-row intervals 26 s wide (E6); commit->hub in [109, 150] s overall. The 1.82-2.50-min git->hub offset is inside the neighbour bracket band ([126, 157] s on wave-53, `studies/git22-claimed-to-land-cycle-time-wave53-1214.md:100`, 2026-12-15) but is never assigned per-row. |
| 3 | **Read each pass's own gaps; call a row slow only past the pass's own observed max, after the pass closes plus one pass interval. Age does not predict pass membership, and at sub-minute spreads rank correlations are jitter — report them, do not route on them.** | Youngest git30 (21.17) landed 2nd of 8, the 21.43 tie landed 6th and 8th; Spearman filing-vs-commit rho = +0.119 here vs −0.381 (wave-53) and −0.396 (wave-49b), signs disagreeing (F6). Cadence this run 876-903 s between trains (E7): the "+1 interval" grace is 14.6-15.1 min, not a constant. |
| 4 | **Keep the claim clock and the per-row hub clock in the hub export: stop dropping event `at` in `notes_of`, and add a first-claim reducer.** | `burst/supervisor.py:102-106` drops event `at` (verified this run); the claim POST (:93-94) stamps nothing. Existing debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited not re-claimed. Direct clocks would replace the <= 21.43-min slow bound with a point and make the seven NIC refill legs (E8) measurable per seat. |
| 5 (REJECTED) | **Classify by filing clock hour/minute, carry any wave's batch rule or zone verbatim, carry a slow constant (60/75/170/201 min), or classify by seat identity.** | Rejected on this cohort's numbers: constants 60/75/170/201 fire 0/8 here (38.57-179.57 min below the max), as on wave-53; a wave-55-fitted > 21.43-min constant re-routes 8/8 wave-53 rows, 6/6 of the 01:13Z train and 10/10 wave-50b rows early; seat git22 priced 26.53 min (wave-53) and 21.40 min here; commit order is not monotone in filing order (rho +0.119 here, −0.381 on wave-53), so seat and filing stamp add nothing beyond board age. |

Winner: rule 1. It is the only rule that sizes this cohort on the clock fixed at filing and measurable in-clone (board age, n=8: 21.17-21.43), handles both the zoned passes (wave-50b's 40.10-min candidate zone on fast n=1, never adopted) and this zone-less pass (widest gap 0.12 min, no cut to adopt — now confirmed on a second consecutive pass, wave-53's 0.10 min), identifies the pass by the seat-set method the precedents validated, and carries nothing from wave-6/wave-8/wave-16/wave-32/wave-45/wave-49b/wave-50b/wave-53 (their zones 85.8/87.0/192.97/194.78/132.57/33.00/40.10/0.10 min all differ from wave-55's 0.12, at different positions). Rules 2-4 sequence and instrument it; rule 5 is rejected on this cohort's own numbers.

### Measurable check (falsifier for the next wave)

Run the same method on the next landing wave and record per row: row id, filed (D), carrier commit (M, first-parent cluster searched by seat set), board age, filing batch, gap to the next-older row, commit order vs age. Rule 1 predicts: (a) if the next pass is another single filing batch, its age spread is <= (filing span + commit span) with no re-route issued inside it; (b) a re-route past a zone lands only on rows whose board age exceeds that pass's observed max, after the pass closes plus one cadence interval (876-903 s this run); (c) no filing-hour/minute or seat rule is quoted as a cycle estimate at any probe; (d) commit order is not monotone in board age (age-blind pass); (e) a third wave-53/wave-55-shaped degenerate pass (widest gap sub-minute) produces no adopted cut. Three falsifiers: (a) a re-route issued inside a pass's age spread for a row that later lands in that pass — the rule misfired; (b) a carried constant or filing-clock rule quoted as a cycle estimate — refuted by F5/F7 (seat git22 26.53/21.40 min on wave-53/wave-55; constants firing 0/8 here and on wave-53, 9/10 on wave-50b); (c) commit order monotone in age across a pass with a multi-minute spread, or a third degenerate pass adopting the 0.12-min gap as a cut — the age-blind / no-zone reading fails and the mechanism must be re-read (E1, unscanned).

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; the claim POST at :93-94 stamps nothing, re-read 2026-12-15). Every cycle here is filed->commit, an upper bound on claim->commit. For this cohort the bound is <= 21.43 min (loose in the same way as every wave in this chain — a row claimed minutes before the pass has a minutes-long true cycle inside a ~21.4-min bound); the fast classification (upper bound 21.43 <= 60, n=8) is robust to any claim dwell, but the slow point values are not. Only the banding, not the slow point values, survives the missing claim leg.
- **Wave identity is a reconstruction, labelled DECIDED, and the hub window's closing token is uncertain.** The brief writes the hub window as `2026-12-15T02:00:49-01:15Z` (E2); this study reads the close as 02:01:15Z. The 01:58:45-01:59:00Z cluster is identified independently by exact seat-set match to the brief's landed-seat list, with the DECIDED hub window bracketing it at [109, 150] s (E6). If the hub's per-row instants later surface with a different pairing or a different close inside the window, the filed->commit points here stand (they are git-tier, pairing-free) and only the hub intervals narrow or shift. Counter-case, priced: if a seat's verdict carrier were an earlier squash rather than the cluster commit, that seat's age would shift by the squash gap — the latest-squash selection is preferred but not proven.
- **The 01:13Z (n=6) train and the 01:43Z single (n=1) are unlabelled in-clone.** Their hub wave numbers (presumably wave-54 territory, plus the git28 wave-51b single) are unscanned here; no wave number is assigned to them, and they are used only for the backwards constant test (F7) and cadence (E7), never pooled into any wave-55 number. Wave-54 as a filed study does not exist in this clone (`ls studies/ | grep -c wave54` = 0 measured 2026-12-15 by the reader pass; wave-55 slug count 0 likewise before this file).
- **First-parent scope, stated:** only ancestors of HEAD count as land squashes. Off-mainline builder commits in the same minutes on sibling branches are excluded as unlanded builder tips, not land squashes; if any later lands on main, it belongs to a later wave, not wave-55.
- **Comparison cohorts are quoted, not re-measured:** wave-53 (n=8) from its own study (2026-12-15), wave-50b (n=10) and wave-44 (n=9) from their own studies (2026-12-15 / 2026-12-14); wave-49b (n=13) from `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (2026-12-15). Their per-row values are not re-derived here except the neighbour trains in E7/F7, recomputed this run from `git log --first-parent HEAD` and labelled as context.
- **One wave, one date (2026-12-15 scan), n=8.** The 21.38-min median and the 0.27-min spread are this cohort's observation; n=8 bands are descriptive, and the degenerate no-zone reading — now seen on two consecutive passes (wave-53: 0.10 min, wave-55: 0.12 min) — must still be re-tested at the next pass rather than stored (recipe falsifier). The git23/git26 exact tie (both 1286 s) is a filing/commit coincidence at this n, not a structural claim.
- **Board age is not pass membership** (F6): this study claims only cycle length inside the pass a row actually entered.
- **The probe counts (claimed43/todo1/blocked15, doubles git1,2,3,9,10,13,14,16,19,27,34,40,42, zero-open the 8 cohort seats, scoped landed >= 1960 with 8 new since 2026-12-15T01:57:06Z) are this row's brief's own, quoted verbatim and never re-derived; "doubles" is undefined in-clone and is not counted.** The blocked15 seat list (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) is cited, not edited; two of those seats (git21, git24) also appear as zero-open cohort seats, an overlap the clone cannot resolve (no board export), and the at-probe mentions here are seat lists, not HELP-original markings on cohort rows.
- **Sibling overlap, bounded:** claimed->land cycle time is owned per wave by git5 (wave-6, wave-35), git11 (wave-43 NO DATA, wave-47 censored), git7 (wave-46b censored slice), git12 (wave-7/22/32/45/49b), git22 (wave-9/21/29/44/50b/53, and here wave-55, n=8). This file adds wave-55's n=8 distribution, its repeat degenerate widest gap (0.12 min, no zone — second consecutive), its filed->hub median bracket ([23.29, 23.72] min), and its backwards constant test. The other seven fill8-cycle475 studies land their own facets on their own rows — cited as context, never duplicated; their landed numbers supersede tier-B parts here when they land.
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies. The 8 replacement rows' own board ages (filed 2026-12-15T02:07:11-23Z, this row at 02:07:12Z) are not yet measurable in this clone and are not reported.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (read 2026-12-15): tool/data sources within 60 days of 2026-12-15; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215020712ebf4b7` (fill8 cycle475; 8 rows landed git 2026-12-15T02:00:49-01:15Z as written, git21,22,23,24,25,26,29,30, proofs PASS; probe claimed43/todo1/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open the 8 seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >= 1960, 8 new since 2026-12-15T01:57:06Z) | 2026-12-15 | B | Row set, probe mix, hub window, refill trigger |
| S2 | `git log --first-parent HEAD` wave-55 cluster commits: 6400631 01:58:45Z (git21), 6c1db5b 01:58:47 (git30), 5639a63 01:58:49 (git29), f2b092e 01:58:51 (git22), 7aa2e8a 01:58:53 (git24), d5ac083 01:58:55 (git23), 551f72c 01:58:57 (git25), 871754b 01:59:00 (git26), all 2026-12-15, offsets -05:00; previous first-parent commit 01:43:42Z (903 s before); author==committer 8/8; HEAD `871754b` 01:59:00Z | 2026-12-15 | M | Landed stamps, per-row table, train span, ancestry scope, E7 |
| S3 | Row-id decodes: t_26121501372532a024 = 2026-12-15T01:37:25Z; t_2612150137274a5731 = 01:37:27Z; t_261215013729ddce68 = 01:37:29Z; t_261215013731550fdf = 01:37:31Z; t_261215013732856a23 = 01:37:32Z; t_261215013734eb367e = 01:37:34Z; t_26121501373620bdb1 = 01:37:36Z; t_26121501373738e144 = 01:37:37Z; this row t_261215020712ebf4b7 = 02:07:12Z; cycle475 refill branches t_261215020711*…t_261215020723* decode to 02:07:11-02:07:23Z | 2026-12-15 | D | Filed stamps, batches, refill lag, E8 |
| S4 | `studies/git22-claimed-to-land-cycle-time-wave53-1214.md` (git22, 2026-12-15): n=8, ages 26.27-26.62 min, median 26.52, 8/8 fast, widest empty interval 0.10 min (no zone), carried constants 60/75/170/201 firing 0/8, refill filing lag 514 s, commit->hub [126, 157] s, seat git22 row 26.53 min | 2026-12-15 | P | House form, band bins, identification, zone rule, constants, comparison cohort |
| S5 | `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` (git22, 2026-12-15): n=10, ages 36.70-142.55 min, median 91.42, 1/10 fast, widest empty interval 40.10 min at the fresh edge on fast n=1, carried constants 60/75 firing 9/10, refill filing lag 1078 s | 2026-12-15 | P | Identification, zone rule, comparison cohort |
| S6 | `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (git12, 2026-12-15): n=13, ages 20.30-95.07 min, median 61.55, widest empty interval 33.00 min at the carried edge, filing-batch invariance <= 0.53 min, Spearman rho −0.396 | 2026-12-15 | P | Template, batch invariance, comparison cohort |
| S7 | `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` (git22, 2026-12-14): n=9, ages 46.98-255.05 min, median 205.05, 1/9 fast, candidate zone (46.98, 66.97) unadopted on fast n=1, seat-set identification validated 15/15 (wave-43) and 11/11 (wave-46), refill filing lag 823 s | 2026-12-14 | P | Zone-adoption rule, identification, comparison cohort |
| S8 | `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md:21,51` (git7, 2026-12-14): wave-46b zero-open slice definition (9/11) for this facet | 2026-12-14 | P | Slice definition |
| S9 | `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (git5, 2026-12-14): filing-age bands <1h / 1-4h / >4h | 2026-12-14 | P | Banding shape |
| S10 | `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14): three-clock split; -05:00 committer-offset trap (5 h if unconverted) | 2026-12-14 | P | Time-field tiers, offset trap |
| S11 | `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14): claim instant NIC; `notes_of` drops event `at`; first-claim reducer debt | 2026-12-14 | P | Claim-leg NIC boundary, rule 4 |
| S12 | `burst/supervisor.py:33,93-94,102-106` (re-read 2026-12-15): `NAP_S=60`; `notes_of` keeps `{by, note}`, drops event `at`; claim POST stamps nothing; `.gitignore:8` (`.superleader/` never committed) | 2026-12-15 | code | NIC boundary, rule 4 |
| S13 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-15): the board's own goal | 2026-12-15 | B | Goal quote |
| S14 | `tools/study_freshness_check.py` (read 2026-12-15; `tools/` holds only this file in this checkout): dated-source age classes, 60-day tool / 2-year method | 2026-12-15 | tool | Freshness validation, FIRST-GO substitute check |
| S15 | `tests/test_fill23_claim_to_land_1210.py` (method, dated 2026-12-10 in the wave-44/wave-53 citation chain, `studies/git22-claimed-to-land-cycle-time-wave53-1214.md:228`, 2026-12-15): tier-D row-id decode encoding (first 12 digits YYMMDDHHMMSS UTC) | 2026-12-10 | method | Filed-stamp decoding |

Dated sources inside their class: S1-S6 and S12-S14 dated 2026-12-15, S7-S11 dated 2026-12-14, S15 dated 2026-12-10 (method class), all inside the 60-day tool / 2-year method thresholds at the 2026-12-15 reference date. Proven math (flagged, not counted): ordinary median of stated n; exclusive quantiles (`statistics.quantiles(n=4)`); Spearman rho on stated ranks (+0.119 filing-vs-commit, n=8, average ranks for the 1286 s tie); elapsed-time arithmetic against stated bounds; per-row ages 21.17/21.22/21.33/21.37/21.40/21.42/21.43/21.43 min; 0.27 = 21.43 − 21.17 (16 s); 0.12 = 21.33 − 21.22 (7 s); −5.13 = 21.38 − 26.52; probe rates 15/59, 43/59, 1/59; flow arithmetic (a stock changes only by entries minus exits).

## CHECK

Brief CHECK: `test -f studies/git22-claimed-to-land-cycle-time-wave55-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave55-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave55-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git22-claimed-to-land-cycle-time-wave55-1214.md` added (the pre-existing harness `opencode.json` edit is restored before the final status read and never committed).

CHECK output (filled from this run):

- `test -f studies/git22-claimed-to-land-cycle-time-wave55-1214.md` → EXISTS (checker run, 2026-12-15).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave55-1214.md` → `87` (>= 5 required; 85 at checker time, 2026-12-15, +2 dated lines when this CHECK section was filled).
- `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave55-1214.md --today 2026-12-15` → exit 0: `studies/git22-claimed-to-land-cycle-time-wave55-1214.md: dated=38 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 124.66s`, exit 0 (checker run, 2026-12-15; this row adds no code).
- `git status --porcelain` → ` M opencode.json` plus `?? studies/git22-claimed-to-land-cycle-time-wave55-1214.md` at checker time; only the study file is committed (the pre-existing harness `opencode.json` edit is restored before the final status read and is never committed).

## FILES

studies/git22-claimed-to-land-cycle-time-wave55-1214.md (new, this file only)
