# SL-GOAL study: git22 claimed-to-land cycle time wave-50b — 10 rows in a 19-second pass absorbed a 105.85-minute spread, median filed->commit 91.42 min, widest empty interval 40.10 min at the fresh edge, and filings seconds apart at the 22:53/22:54 boundary measured 95.00 min (wave-49b) vs 110.12 min (wave-50b) (fill10 cycle469)

Slug: `git22-claimed-to-land-cycle-time-wave50b-1214` · Seat: git22 · Row: `t_261215010214971df4` (SL-GOAL fill10 cycle469; filed 2026-12-15T01:02:14Z by row-id decode, tier D)
Study date: 2026-12-15.

FILES: studies/git22-claimed-to-land-cycle-time-wave50b-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, made by the harness to configure this session). It is not row work, is never staged or committed by this row, and is restored before the final status read (same handling as `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:8`, 2026-12-15).

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout 2026-12-15: `ls tools/` holds only `study_freshness_check.py`, so the door path does not exist here, per in-tree precedent (`studies/git22-claimed-to-land-cycle-time-wave44-1214.md:15`, 2026-12-14). The note ships inside the deliverable; no door pass is claimed, and no separate gates file is created because the brief allows only this one new study file.

- **ASKS**: one dated-source study answering the fill10-cycle469 git22 allocation: claimed->land cycle time on the wave-50 second cohort — the seats emptied with no git landing since BASE (git4,6,21,22,23,24,25,26,29,30; limit100-verified), read at probe claimed34/todo8/blocked15 with zero-open exactly those 10 seats. **Operational b-slice, fixed here:** following this facet's wave-46b precedent (`studies/git7-claimed-to-land-cycle-time-wave46b-1214.md:21,51`, 2026-12-14) and its wave-49b application (`studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:14`, 2026-12-15), the b cohort is the zero-open-at-probe slice of the landing cohort; this brief names no still-covered exclusion, so the wave-50b slice is 10/10 = 100% of the full cohort at probe. The sibling git6 `claimed-to-land-cycle-time-wave50` owns the first-cohort read of the same event (in flight, no wave-50 claimed-to-land file in this clone at scan, measured 2026-12-15); this file is gap-only against it and against the other eight fill10 facets (git4 FIX->READY->LANDED, git21 blocked-seat recovery, git23 verdict ordering, git24 READY->LAND speed, git25 seat pace, git26 squash share, git29 FIX->READY->LANDED second cohort, git30 FIX->LANDED recovery) — cited, never duplicated. Deliverable is this one new file; no engine/bot code, no other study touched.
- **BEST**: reuse-after-audit. This seat's house form (`studies/git22-claimed-to-land-cycle-time-wave44-1214.md`, 2026-12-14) owns the band bins (A<20, B 20-60, C 60-120, D 120-200, E>=200 min), the seat-set cluster identification when the brief carries no hub window, and the carried-constant test; the closest template is `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (2026-12-15), whose widest-empty-interval and filing-batch reads are reused here. Claim-at-NIC and the `-05:00` offset trap are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (2026-12-14) and `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15). Gap owned here: no wave-50 filed->commit distribution exists in-clone; wave-50b's own widest empty interval (40.10 min, at the fresh edge — unlike wave-49b's 33.00 min at the carried edge) and its 22:53/22:54 cross-wave test (+15.12 min on filings 2 s apart) are unmeasured until this file.
- **DATA**: measured 2026-12-15 in this checkout, stdlib `datetime` only, no network. HEAD is `a2009ec` (committer 2026-12-14T20:00:15-05:00 = 2026-12-15T01:00:15Z). The 10 wave-50 carrier commits are the contiguous first-parent cluster 2026-12-15T00:43:57-00:44:16Z (19 s span), exactly the brief's 10 seats, one per seat, each the commit whose subject carries its row id (`498fe41` git30, `f4094fa` git23, `b71d36c` git22, `020435b` git29, `c7547be` git21, `aca45f2` git24, `9877b5d` git26, `cc80da8` git25, `cda363d` git4, `34dee8a` git6), author==committer 10/10, previous first-parent commit `9f8ddf0` at 2026-12-15T00:29:08Z (889 s before the cluster opens). Filing times are tier-D row-id decodes; landed times are tier-C committer times converted from -05:00 to UTC. The brief carries no hub LANDED window for wave-50, so no commit->hub bracket is quoted for this cohort. Hub facts (probe claimed34/todo8/blocked15, doubles git1,2,3,9,10,13,14,16,19,27,34,40,42, zero-open the 10 cohort seats, scoped landed >= 1914 with no delta given, blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals) are brief-stated (tier B). Claim instants and per-row hub seconds are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore:8` keeps `.superleader/` out of the repo), so filed->commit is the measured upper bound on claim->commit, labelled as such.
- **PLAN**: (1) stand-down, confirm slug free; (2) fix the wave-50b cohort from the brief and identify it by seat-set match; (3) decode filings, compute filed->commit per row; (4) band by A-E bins and <1h/1-4h/>4h, filing minute, empty intervals; (5) cross-cohort clock tests vs wave-49b's 22:53 pair and 23:27 batch; (6) carried-constant test (60/75/170/201); (7) ranked recipe with deciding numbers; (8) limits/unscanned scope; (9) checker runs the brief CHECK + freshness + full suite; (10) commit only this file by explicit path.
- **DONE-10/10**: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads/gaps), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-15); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; `git status --porcelain` shows only this file added (pre-existing harness `opencode.json` edit never staged); full suite green with pass count on the RESULT line.

Stand-down: `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` did not exist before this round and `ls studies/ | grep wave50` returns 0 claimed-to-land files (measured 2026-12-15; the one repo-wide `wave50` text hit, `studies/git37-wave175-landing-1212.md`, is an unrelated older mention), so no landed wave-50 (git6) predecessor exists in this clone to duplicate. This seat's prior claimed-to-land files own earlier waves only: wave-9, wave-21, wave-29 and wave-44 (`studies/git22-claimed-to-land-cycle-time-wave44-1214.md:3-13`, 2026-12-14).

## Question

The brief records that 10 seats were emptied with no git landing since BASE (git4,6,21,22,23,24,25,26,29,30; limit100-verified), triggering this fill10 cycle469 refill; at probe the board read claimed34/todo8/blocked15 and every cohort seat read zero-open. **Claim-to-landed** = claimed -> LANDED, the true cycle. Claim instants are hub-side and NIC in this clone, so this study measures **filed->commit** (tier D -> tier C), the measured upper bound on claim->commit, and reports its distribution — not one mean. This brief carries no hub LANDED window, so the cohort is identified the wave-44 way: seat-set match against first-parent commits (DECIDED in the STUDY note). **What did the wave-50b rows' cycles actually measure (n + medians/rates), which clock classifies a wave row's cycle without being re-read at every wave, and what rule should a lead apply at the next pass?**

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the cycle-time rule: a lead who prices a wave row's wait from the wrong clock (filing hour, a carried constant, seat identity) mis-states the wait and mis-routes rows the next pass would have landed.

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` (git22, 2026-12-14) — this seat's house form: n=9, median 205.05 min, 1/9 fast, A-E bands 0/1/2/1/5, candidate zone (46.98, 66.97) unadopted on a single fast row, seat-set identification validated on wave-43 (15/15) and wave-46 (11/11). Its git22 cohort row (`b71d36c`, filed 2026-12-14T18:56:33Z, age 242.37 min) also landed inside this wave-50 cluster's predecessor train — the same seat, a different row.
2. `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:14,51-57,93-105,123-129,151` (git12, 2026-12-15) — closest template: n=13, median 61.55 min, widest empty interval 33.00 min at the carried edge, 22:53 filing minute at 94.93-95.07 min and 23:27 batch at 61.55-61.93 min — the wave-49b halves of this file's deciding pairs (F5).
3. `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md:21,51` (git7, 2026-12-14) — the b-slice definition for this facet (zero-open seats at probe, 9/11 there).
4. `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (git5, 2026-12-14) — the <1h / 1-4h / >4h filing-age banding shape quoted beside the A-E bins here.
5. `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14) — three-clock split; -05:00 committer-offset trap (5 h if unconverted).
6. `studies/git31-verdict-cluster-timing-wave47-1214.md:66-73,127` (git31, 2026-12-15) — two-cluster read: land squashes precede the hub window; the motivation for identifying this cohort in git rather than by any hub window.
7. `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) — claim instant NIC; `notes_of` drops event `at`; the keep-the-claim-clock debt quoted in rule 4 below.
8. `burst/supervisor.py:33,93-94,102-106` (re-read 2026-12-15) — `NAP_S=60`; claim POST stamps nothing; `notes_of` keeps only `{by, note}` and drops event `at`.
9. `tools/study_freshness_check.py` (read 2026-12-15) — dated-source age classes: tool/data sources within 60 days, method sources within 2 years of the reference date.

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore:8` excludes `.superleader/` (verified this run) |
| E2 | Wave-50 refill trigger: 10 seats emptied with no git landing since BASE (git4,6,21,22,23,24,25,26,29,30, limit100-verified); at-probe claimed34/todo8/blocked15; zero-open exactly those 10 seats; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; scoped landed >= 1914 (no delta given); blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals | brief of row `t_261215010214971df4` (fill10 cycle469, 2026-12-15), tier B |
| E3 | The 10 wave-50 carrier commits: the contiguous first-parent cluster 2026-12-15T00:43:57Z (`498fe41`, git30) … 00:44:16Z (`34dee8a`, git6) — 19 s span, one per brief seat, seats in commit order git30,23,22,29,21,24,26,25,4,6; previous first-parent commit `9f8ddf0` at 00:29:08Z (889 s gap); author==committer 10/10; each commit subject carries its row id | `git log --first-parent HEAD`, measured 2026-12-15 in-clone, tier C/M |
| E4 | Row-id filing decodes (tier D): git6 2026-12-14T22:21:43Z, git21 22:54:00Z, git26 22:54:01Z, git30 22:54:03Z, git22 23:12:38Z, git29 23:12:40Z, git23 23:27:13Z, git24 23:27:15Z, git25 23:27:16Z, git4 2026-12-15T00:07:32Z | row-id decode (first 12 digits YYMMDDHHMMSS UTC), measured 2026-12-15 |
| E5 | Per-row filed->commit deltas (this run, tier D->C): git4 2202 s / 36.70 min; git23 4608 / 76.80; git24 4614 / 76.90; git25 4617 / 76.95; git22 5485 / 91.42; git29 5485 / 91.42; git30 6594 / 109.90; git21 6607 / 110.12; git26 6610 / 110.17; git6 8553 / 142.55; median 91.42 min (git22/git29 tie, 5th-6th of 10) | derived this run from E3+E4 |
| E6 | No hub LANDED window is carried for wave-50 in this brief, so no commit->hub leg bracket is quoted for this cohort; neighbouring brackets ([137, 231] s wave-43, [152, 208] s wave-46, `studies/git22-claimed-to-land-cycle-time-wave44-1214.md:83`, 2026-12-14) are context only, never assigned to wave-50 rows | brief (E2) + prior-work item 1 |
| E7 | Neighbour trains validate the identification: the previous first-parent cluster (2026-12-15T00:28:39-00:29:08Z, n=13) is wave-49b's cohort (`studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:52`, 2026-12-15, seats git31,1,15,8,13,17,18,16,14,19,12,20,11 — recomputed seat list matches), and the next train opens 2026-12-15T00:58:43Z (n=25, context only, unlabelled in this brief) | `git log --first-parent HEAD`, measured 2026-12-15, tier C/M |
| E8 | This row's own filing stamp is 2026-12-15T01:02:14Z (tier D decode of `t_261215010214971df4`) — 1078 s after the wave-50 commit close; HEAD ancestry carries 0 cycle469 commits at scan (HEAD `a2009ec`, committer 2026-12-15T01:00:15Z), so the other nine refill row ids and legs are NIC here | row-id decode + `git log HEAD`, measured 2026-12-15 |

## Method

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub-stated, NIC = not in clone):

- **Wave identity (tier B+M, DECIDED in STUDY note):** the brief's 10 zero-open seats matched seat-first against first-parent commits gives exactly one cluster: 2026-12-15T00:43:57-00:44:16Z, 10 commits, seats git30,23,22,29,21,24,26,25,4,6 in commit order. Validation by the same method: the preceding cluster's seats are exactly wave-49b's brief seats (E7), and the sweep cadence is continuous (prev close 00:29:08Z -> wave-50 open: 889 s = 14.82 min; wave-50 close -> next train open 00:58:43Z: 867 s = 14.45 min). The next train (n=25) is unlabelled in this brief and is context only, never pooled into any wave-50b number.
- **Wave-50 cohort (primary, n=10 rows / 10 seats):** the 10 commits in E3, one per seat, each with its row id in the subject: `498fe41` git30 `t_261214225403800c33`, `f4094fa` git23 `t_261214232713c7d0ea`, `b71d36c` git22 `t_2612142312380b352f`, `020435b` git29 `t_261214231240511a6f`, `c7547be` git21 `t_261214225400c95752`, `aca45f2` git24 `t_26121423271513bdc6`, `9877b5d` git26 `t_2612142254017fc81b`, `cc80da8` git25 `t_261214232716bba754`, `cda363d` git4 `t_2612150007325dbb92`, `34dee8a` git6 `t_261214222143426246`. No seat has two commits in the cluster.
- **Wave-50b slice (this study):** the zero-open-at-probe seats of the wave-50 cohort (STUDY note, ASKS). At this row's probe that set is all 10 cohort seats (E2), so slice n = 10/10 = 100%; no seat is excluded as still covered. Sibling git6 owns the first-cohort read of the same 10 (in flight); if its numbers later differ from this file's on the same method, that is a falsifier (recipe, below), not a silent overwrite.
- **Comparison cohorts (cited, not duplicated):** wave-49b (n=13, 20.30-95.07 min, median 61.55, widest empty interval 33.00 min, `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md`, 2026-12-15); wave-44 (n=9, 46.98-255.05 min, median 205.05, 1/9 fast, `studies/git22-claimed-to-land-cycle-time-wave44-1214.md`, 2026-12-14); wave-45 (n=12, 20.47-292.88 min, median 212.98, widest empty interval 132.57 min, via `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:114`, 2026-12-15). Their per-row values are quoted from their own studies, never re-pooled.
- **Next train (context, recomputed this run):** the unlabelled first-parent train opening 2026-12-15T00:58:43Z (n=25, span to HEAD 01:00:15Z). Its ages are recomputed once for the placement table and labelled unlabelled; no wave number is assigned to it here.
- **Replacement rows (outside the cohort):** the fill10-cycle469 rows, one per emptied seat (10 rows, this row at 2026-12-15T01:02:14Z, E8). They are the fill this cycle produced, not observations; their ages are not measurable in-clone at scan and are not reported.

Time fields and their tiers (fixed before results, per prior-work items 1 and 5):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second.
- **Landed-commit (tier C):** git committer time converted to UTC. Offsets here are -05:00, so an unconverted reading is 5 h wrong. Author==committer on 10/10 cluster commits, so the stamp is the lander's squash time on this cluster (E3).
- **Hub landing instant (tier B):** no wave-50 hub window in this brief (E6); per-row hub instants are NIC. Never pooled with the git clock, and no commit->hub bracket is claimed for this cohort.
- **Claim instant:** NIC in this clone (E1); filed->commit is reported as the measured upper bound on claim->commit, labelled as such.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')`, the wave-44/wave-49b method, reproducible from the per-row table below.

Bands, fixed before results:

- **Board age** = landing commit - filed stamp, minutes; the measured upper bound on claim->landed.
- **House bins (wave-44 form):** A <20, B 20-60, C 60-120, D 120-200, E >=200 min. Fast/slow cut 60 min; fast = <=60 min.
- **Filing-age bands (wave-35/wave-49b shape, quoted beside the bins):** <1 h / 1-4 h / >4 h.
- **Filing batch:** rows grouped by tier-D filing minute (wave-50b has 5 minute-batches: 2026-12-14T22:21Z n=1, 22:54Z n=3, 23:12Z n=2, 23:27Z n=3, 2026-12-15T00:07Z n=1).
- **Empty intervals:** gaps between successive sorted board ages; the widest is this pass's no-land zone, re-read per wave, never carried. A zone is adoptable as a re-read cut only after a second pass confirms an edge with >=2 fast rows (wave-44 rule, prior-work item 1).
- **Carried constants:** every re-route number a prior wave published (60, 75, 170, 201 min), each tested against this cohort's own ages with the early-fire window it would have opened.
- **Cluster rule:** maximal run with successive commit gaps <=120 s; the 19 s train with gaps <=4 s is one land cluster.

Censoring: all 10 cohort rows landed inside the studied cluster, so no censoring applies to the cohort itself; claim legs stay censored at filing (bound, E1), never counted as zero. Board age is not pass membership: the pass is age-blind (F6), so this study claims only cycle length inside the pass a row actually entered.

## Results

### Per-row table (wave-50b cohort, n=10, board age = commit - filed, tiers D/C)

| # (commit order) | Seat | Row id | Filed (D, UTC) | Landed commit (C, sha, UTC) | Board age (min) | Band |
|---:|---|---|---|---|---:|---|
| 1 | git30 | `t_261214225403800c33` | 2026-12-14 22:54:03 | 2026-12-15 00:43:57 `498fe41` | 109.90 (6594 s) | C |
| 2 | git23 | `t_261214232713c7d0ea` | 23:27:13 | 00:44:01 `f4094fa` | 76.80 (4608 s) | C |
| 3 | git22 | `t_2612142312380b352f` | 23:12:38 | 00:44:03 `b71d36c` | 91.42 (5485 s) | C |
| 4 | git29 | `t_261214231240511a6f` | 23:12:40 | 00:44:05 `020435b` | 91.42 (5485 s) | C |
| 5 | git21 | `t_261214225400c95752` | 22:54:00 | 00:44:07 `c7547be` | 110.12 (6607 s) | C |
| 6 | git24 | `t_26121423271513bdc6` | 23:27:15 | 00:44:09 `aca45f2` | 76.90 (4614 s) | C |
| 7 | git26 | `t_2612142254017fc81b` | 22:54:01 | 00:44:11 `9877b5d` | 110.17 (6610 s) | C |
| 8 | git25 | `t_261214232716bba754` | 23:27:16 | 00:44:13 `cc80da8` | 76.95 (4617 s) | C |
| 9 | git4 | `t_2612150007325dbb92` | 00:07:32 | 00:44:14 `cda363d` | 36.70 (2202 s) | B |
| 10 | git6 | `t_261214222143426246` | 22:21:43 (2026-12-14) | 00:44:16 `34dee8a` | 142.55 (8553 s) | D |

Git cluster window 19 s (00:43:57-00:44:16Z), inter-commit gaps 4,2,2,2,2,2,2,1,2 s (median 2 s); filing window 105 min 49 s (2026-12-14T22:21:43Z-2026-12-15T00:07:32Z). No hub window is quoted for this cohort (E6). The blocked15-at-probe seat list (tier B, E2) intersects this cohort in 2/10 seats (git21, git24, cite only); doubles intersect in 0/10. These are at-probe seat lists, not HELP-original markings on cohort rows.

### Distribution (wave-50b, n=10; comparison cohorts quoted)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) | Spread (min) | Fast (<=60) | Bands A/B/C/D/E |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **Wave-50b board age (this run)** | **10** | **36.70** | **76.88** | **91.42** | **110.13** | **142.55** | **92.29** | **105.85** | **1/10** | **0/1/8/1/0** |
| Wave-49b (`studies/git12-...wave49b-1214.md`, 2026-12-15) | 13 | 20.30 | 21.26 | 61.55 | 61.86 | 95.07 | 50.46 | 74.77 | 6/13 (<1h) | — |
| Wave-44 (`studies/git22-...wave44-1214.md`, 2026-12-14) | 9 | 46.98 | 82.04 | 205.05 | 248.64 | 255.05 | 175.24 | 208.07 | 1/9 | 0/1/2/1/5 |
| Wave-45 (via wave-49b study `:114`, 2026-12-15) | 12 | 20.47 | 205.57 | 212.98 | 267.10 | 292.88 | 213.81 | 272.42 | 1/12 | — |
| Next train, unlabelled (recomputed this run, context) | 25 | 21.42 | 21.58 | 32.72 | 106.55 | 168.30 | 67.52 | 146.88 | 13/25 | — |

Rates for wave-50b: <1 h 1/10 = 10.0%; 1-4 h 9/10 = 90.0%; >4 h 0/10 = 0%. The median (91.42 min) is the git22/git29 tie value (both exactly 5485 s: filed 2 s apart, committed 2 s apart) and sits in the empty interior of band C's lower half, between the 23:27 batch (76.80-76.95) and the 22:54 batch (109.90-110.17). The mean (92.29 min) lands within 0.87 min of the median only because the 36.70 singleton and the 142.55 singleton roughly cancel — quoting either alone would still misstate the pass, which is batch-shaped (next table).

### Filing batch sets the cycle to within 0.27 min (all 5 minute-batches)

| Cohort | Filing batch | n | Board ages (min) | Median (min) | Within-batch spread (min) |
|---|---|---:|---|---:|---:|
| Wave-50b | 2026-12-14 22:21Z | 1 | 142.55 | 142.55 | 0.00 |
| Wave-50b | 2026-12-14 22:54Z | 3 | 109.90, 110.12, 110.17 | 110.12 | 0.27 |
| Wave-50b | 2026-12-14 23:12Z | 2 | 91.42, 91.42 | 91.42 | 0.00 |
| Wave-50b | 2026-12-14 23:27Z | 3 | 76.80, 76.90, 76.95 | 76.90 | 0.15 |
| Wave-50b | 2026-12-15 00:07Z | 1 | 36.70 | 36.70 | 0.00 |

Rates: the three multi-row minute-batches (n=3+2+3 = 8/10 rows = 80.0%) have spread <= 0.27 min — tighter than wave-49b's <= 0.53 min bound. The 22:54Z batch filed within 3 s (22:54:00-03Z) and landed at 109.90-110.17 min despite commit times 14 s apart; the 23:27Z batch filed within 3 s and landed within 0.15 min. The cohort's entire 105.85-min spread is between-batch except <= 0.27 min within a filing minute — inside one pass, board age is the filing stamp re-expressed (fit: every batch's age = pass time - filing minute, to the second).

### Empty intervals: widest zone (40.10 min) sits at the fresh edge

| Gap (sorted board ages) | Width (min) | Reading |
|---|---:|---|
| 36.70 -> 76.80 | 40.10 | **widest empty interval (no-land zone)** — between the sole fast row (git4, 00:07Z batch) and the 23:27 batch bottom (git23) |
| 110.17 -> 142.55 | 32.38 | between the 22:54 batch top (git26) and the sole carried row (git6, 22:21Z) |
| 91.42 -> 109.90 | 18.48 | between the 23:12 pair (git22/git29) and the 22:54 batch bottom (git30) |
| 76.95 -> 91.42 | 14.47 | between the 23:27 batch top (git25) and the 23:12 pair |
| all other gaps | <= 0.22 | inside batches |

Bands: fresh singleton 36.70 (n=1, git4); 23:27 batch 76.80-76.95 (n=3); 23:12 pair 91.42 (n=2); 22:54 batch 109.90-110.17 (n=3); carried singleton 142.55 (n=1, git6). Unlike wave-49b (widest zone 33.00 min at the carried edge), wave-50b's widest zone is at the fresh edge — the same side as wave-45's 132.57-min zone. Zone widths across waves: 85.8 (wave-6) -> 87.0 (wave-8) -> 192.97 (wave-16) -> 194.78 (wave-32) -> 132.57 (wave-45) -> 33.00 (wave-49b) -> 40.10 (wave-50b): positions and widths both move, so no zone carries. Wave-50b's zone rests on a single fast row (git4, fast n=1), so it is a candidate cut only under the wave-44 rule — never an adopted re-read cut (recipe rule 1).

### Cross-cohort tests: the filing clock fails twice in one cohort

| Deciding pair | Wave-49b (2026-12-15) | Wave-50b (this run) | Difference |
|---|---|---|---|
| Filing minute 22:53Z -> 22:54Z (adjacent minutes; filings 22:53:56/58Z vs 22:54:00/01/03Z, 2 s between nearest stamps) | 94.93, 95.07 min (n=2, median 95.00) | 109.90, 110.12, 110.17 min (n=3, median 110.12) | +15.12 min on the median (+15.9%) |
| Filing minute 23:27Z (same clock minute, filings spread 23:27:04-16Z across both waves) | 61.55-61.93 min (n=5, median 61.72) | 76.80-76.95 min (n=3, median 76.90) | +15.18 min on the median (+24.6%) |

Wave-49b halves from `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:99-105,123-124` (2026-12-15). Within-wave filing-hour spreads here: 22:xx (2026-12-14) spans 109.90-142.55 min (32.65 min, git30/git21/git26 vs git6) and 23:xx spans 76.80-91.42 min (14.62 min). Two independent same-minute comparisons both shift by ~+15 min in one sweep cadence (~15 min between the wave-49b close 00:29:08Z and the wave-50 open 00:43:57Z) — the pass time moved, the filing minute did not, and board age (pass minus filing) is the only clock that prices both rows in both waves. No filing-hour or filing-minute rule classifies a cycle across waves.

### The carried-constant test (four numbers, and the early-fire window each would have opened)

| Carried constant | Source (dated) | Fires on | Earliest early-fire before land | Those rows' fate |
|---|---|---|---|---|
| 60-min slow cut | git5 wave-6, 2026-12-14 | 9/10 | +16.80 min (git23, 76.80) | all 9 landed (commit in cluster) |
| 75-min pooled mid-zone | git11 wave-8, 2026-12-14 | 9/10 | +1.80 min (git23, 76.80) | all 9 landed |
| 170-min re-route floor | git5 wave-6 rule 1, 2026-12-14 | 0/10 | — (max 142.55, 27.45 min below) | — |
| 201-min re-route threshold | git11 wave-8 F5, 2026-12-14 | 0/10 | — (max 142.55, 58.45 min below) | — |

The constants split their failure: the low pair (60/75) fires early on 9/10 rows that all landed, the 75-min constant by only +1.80 min on git23 — the razor's edge again (wave-44's tightest was +4.05 min on the 201 constant). The high pair (170/201) fires on nothing here, after firing on 0/13 wave-49b rows and 10/12 wave-45 rows. A wave-50b-fitted zero-re-route constant (> 142.55 min) would have re-routed 11/12 wave-45 rows and 8/9 wave-44 rows before they landed. No constant survives three consecutive waves in either direction.

### The pass is age-blind (n=10)

Commit order inside the 19 s cluster: git30 (109.90), git23 (76.80), git22 (91.42), git29 (91.42), git21 (110.12), git24 (76.90), git26 (110.17), git25 (76.95), git4 (36.70), git6 (142.55). Youngest row (git4, 36.70) landed 9th of 10; oldest (git6, 142.55) landed 10th; second-oldest (git26, 110.17) landed 7th. Spearman rho between filing order and commit order = +0.067 (n=10, this run, derived) — essentially zero, opposite in sign to wave-49b's -0.396 (n=13) and wave-44's +0.217 (n=9). Age at filing did not order the pass on any of the three (observed order only; mechanism unscanned, E1).

### The refill leg available in-clone (tier D x1, NIC x9)

| Leg | Value | Carriers |
|---|---|---|
| Wave-50 commit close -> this row's filing | 1078 s (close 2026-12-15T00:44:16Z -> filed 01:02:14Z, tier D) | row-id decode `t_261215010214971df4` + git cluster close |
| Next train open (context) | 2026-12-15T00:58:43Z, 867 s after wave-50 close — this row filed after that train closed (01:00:15Z), so the refill filing lag spans one intervening pass | E7 census this run |
| Sibling refill row ids (git4,6,21,23,24,25,26,29,30) | NIC in-clone: 0 cycle469 commits in HEAD ancestry at scan (HEAD `a2009ec`, 2026-12-15T01:00:15Z) | git, this run (E8) |

The 1078 s refill filing lag is longer than one sweep cadence (867-889 s between adjacent train edges this run) and much longer than wave-44's 823 s refill filing after its commit close (`studies/git22-claimed-to-land-cycle-time-wave44-1214.md:119`, 2026-12-14) — but the two lags end at different probe points against different intervening trains, so they are not pooled. Whether the other nine cycle469 rows were claimed promptly cannot be read from git; per-row claim order stays NIC until the hub exports the claim instant (`burst/supervisor.py:102-106`).

## Findings

F1. **Wave-50b is measurable: 10/10 filed->commit rows in one 19-second first-parent cluster identified by seat-set match.** The cluster absorbed a 105.85-min board-age spread (36.70-142.55 min, 5.57 min of age per second of pass). The brief carries no hub window, so the seat-set identification (wave-44 method, validated this run on the preceding wave-49b train, E7) is the carrier; the cohort is a reconstruction, labelled as such, not a hub join.

F2. **The distribution is batch-shaped with a tie at the median: median 91.42 min = git22/git29 (both exactly 5485 s), mean 92.29 min.** Fresh singleton git4 36.70; 23:27 batch n=3 (76.80-76.95); 23:12 pair n=2 (91.42); 22:54 batch n=3 (109.90-110.17); carried singleton git6 142.55. Rates: <1 h 10.0%, 1-4 h 90.0%, >4 h 0%; house bins A/B/C/D/E = 0/1/8/1/0. Against wave-49b (median 61.55, <1 h 46.2%) the pass ran +29.87 min slower at the median with the fresh share collapsing 46.2% -> 10.0%; against wave-44 (median 205.05) it is the shallow end of the deep-debt evening.

F3. **Inside the pass, filing minute still sets the cycle to within 0.27 min.** The 22:54Z batch (n=3, filed within 3 s) lands at 109.90-110.17 min; the 23:27Z batch (n=3, filed within 3 s) at 76.80-76.95 min; the 23:12Z pair (filed 2 s apart) at exactly-equal 91.42 min. The cohort's 105.85-min spread is between-batch except <= 0.27 min within a filing minute — wave-49b's invariance (<= 0.53 min, 2026-12-15) holds here at a tighter bound.

F4. **Wave-50b's no-land zone is at the fresh edge, widths keep moving, and the zone is single-point.** Widest empty interval 36.70-76.80 min (40.10 min), second 110.17-142.55 (32.38 min, carried edge). Widths across waves 85.8 / 87.0 / 192.97 / 194.78 / 132.57 / 33.00 / 40.10 min at different positions each wave. The fast edge rests on one row (git4, 36.70), so the zone is a candidate cut, not an adopted one (wave-44 rule).

F5. **The classifying clock is board age at the pass; the filing clock fails twice in one cohort.** Filings 2 s apart across the 22:53/22:54 boundary priced 95.00 min (wave-49b median) vs 110.12 min (wave-50b median), +15.12 min; the same 23:27 clock minute priced 61.72 min (wave-49b) vs 76.90 min (wave-50b), +15.18 min. Within wave-50b, filing hour 22:xx spans 32.65 min. Board age fixes each row's cycle at filing and is measurable in-clone; the filing clock is not.

F6. **The pass is age-blind.** Youngest git4 (36.70) landed 9th of 10, oldest git6 (142.55) landed 10th, second-oldest git26 (110.17) landed 7th; filing-vs-commit Spearman rho = +0.067 (n=10), vs -0.396 on wave-49b and +0.217 on wave-44 — all indistinguishable from no ordering. Age predicted nothing about order inside the pass.

F7. **Carried constants fail in both directions again.** 60 fires 9/10 (earliest +16.80 min), 75 fires 9/10 (+1.80 min on git23, inside the tightest-ever band) — all on rows that landed. 170 and 201 fire 0/10 (max 142.55). A wave-50b-fitted > 142.55-min constant would re-route 11/12 wave-45 rows and 8/9 wave-44 rows early. The zero-re-route constant is wave-local (> 95.07 wave-49b, > 142.55 here, > 292.88 wave-45) — a number not to store.

F8. **The b-slice equals the full cohort at this probe, and the refill legs are mostly NIC.** Zero-open = all 10 cohort seats (100%, as wave-49b's 13/13, vs wave-46b's 82%). Probe total 57 rows (claimed34/todo8/blocked15): blocked rate 26.3%, claimed rate 59.6%. Blocked15-at-probe seats intersect the cohort in 2/10 (git21, git24, cite only); doubles intersect in 0/10. This row filed 1078 s after the wave-50 close, spanning the intervening train; the other nine refill row ids are NIC in HEAD ancestry at scan (E8).

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the expected wait from the row's board age at the pass (landing commit minus the row's filed stamp), read the slow cut off that pass's own widest empty interval, and never carry a number from the previous wave. Identify the pass in git by seat set + tight commit cluster when the brief carries no hub window. A row at board age inside an empty interval is not stuck: expect it at that pass's observed max (142.55 min in wave-50b), not at a constant. Adopt a zone as a re-read cut only after a second pass confirms an edge with >=2 fast rows. Re-route only after the pass closes plus one more pass interval, and only past the pass's own observed max.** | Wave-50b n=10: median 91.42 min (git22/git29 tie, both 5485 s), min 36.70 (git4), max 142.55 (git6), spread 105.85 min, widest empty interval 36.70-76.80 = 40.10 min on a single fast row (candidate only), second 32.38 min, batch spread <= 0.27 min (22:54Z, n=3). Zone widths 85.8 -> 87.0 -> 192.97 -> 194.78 -> 132.57 -> 33.00 -> 40.10 prove no width or position carries; filings 2 s apart at 22:53/22:54 priced 95.00 vs 110.12 min, so no filing-clock rule classifies. |
| 2 | **Split the legs when reporting: quote filed->commit (measured, tier D/C) and label claim->landed a bound while claim instants are NIC; never pool the git clock with a hub window, and never assign a neighbour wave's commit->hub bracket to this cohort.** | Every number here is filed->commit. Bound tightness: fresh <= 36.70 min (n=1), mid <= 76.80-110.17 (n=8), carried <= 142.55 (n=1). No wave-50 hub window exists in this brief (E6); neighbour brackets [137, 231] s / [152, 208] s are context from `studies/git22-claimed-to-land-cycle-time-wave44-1214.md:83` (2026-12-14), never wave-50 measurements. |
| 3 | **Read each pass's own gaps; call a row slow only past the pass's own observed max, after the pass closes plus one pass interval. Age does not predict pass membership.** | Youngest git4 (36.70) landed 9th of 10, oldest git6 (142.55) landed 10th; Spearman rho = +0.067 here vs -0.396 (wave-49b) and +0.217 (wave-44), all ~zero (F6). All 10 ages (36.70-142.55) entered the same 19 s pass. Re-route past the zone, never inside it. |
| 4 | **Keep the claim clock and the per-row hub clock in the hub export: stop dropping event `at` in `notes_of`, and add a first-claim reducer.** | `burst/supervisor.py:102-106` drops event `at` (verified this run); the claim POST (:93-94) stamps nothing. Existing debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited not re-claimed. Direct clocks would replace the <= 142.55-min slow bound with a point and make the nine NIC refill legs (E8) measurable. |
| 5 (REJECTED) | **Classify by filing clock hour/minute, carry any wave's batch rule verbatim, carry a slow constant (60/75/170/201 min), or classify by seat identity.** | Rejected on this cohort's numbers: filings 2 s apart priced 95.00 vs 110.12 min (+15.12) and the same 23:27 minute priced 61.72 vs 76.90 min (+15.18); 60/75 fire 9/10 on rows that landed (tightest +1.80 min) while 170/201 fire 0/10; a wave-50b-fitted > 142.55-min constant re-routes 11/12 wave-45 rows early; commit order is not monotone in age (youngest 9th, oldest 10th), so seat adds nothing beyond the filing stamp. |

Winner: rule 1. It is the only rule that sizes this cohort on the clock fixed at filing and measurable in-clone (board age, n=10: 36.70-142.55), reads the slow cut off the pass's own widest empty interval (40.10 min, candidate only on fast n=1), identifies the pass by the seat-set method the wave-44 precedent validated, and carries nothing from wave-6/wave-8/wave-16/wave-32/wave-45/wave-49b (their zones 85.8/87.0/192.97/194.78/132.57/33.00 min all differ from wave-50b's 40.10, at different positions). Rules 2-4 sequence and instrument it; rule 5 is rejected on this cohort's own numbers.

### Measurable check (falsifier for the next wave)

Run the same method on the next landing wave and record per row: row id, filed (D), carrier commit (M, first-parent cluster searched by seat set), board age, filing batch, gap to the next-older row, commit order vs age. Rule 1 predicts: (a) rows whose board age falls inside the pass's widest empty interval are still open at the pass with no re-route issued inside the zone; (b) the first re-route past the zone lands only on rows whose board age exceeds that pass's observed max; (c) no filing-hour/minute rule is quoted as a cycle estimate at any probe; (d) commit order is not monotone in board age (age-blind pass); (e) the in-flight git6 wave-50 read, when it lands, reproduces this file's per-row filed->commit ages on the same 10 rows; (f) the wave-50b candidate zone (36.70, 76.80) is adopted as a re-read cut only if a second pass puts >=2 fast rows below 36.70 with its slow min above 76.80. Three falsifiers: (a) a re-route issued inside a zone for a row that later lands in that pass — the rule misfired; (b) a filing-clock rule quoted as a cycle estimate — refuted by F5's two pairs (+15.12 / +15.18 min); (c) commit order monotone in age, or git6's wave-50 ages differing on the same rows — the age-blind / reconstruction reading fails and the mechanism must be re-read (E1, unscanned).

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; the claim POST at :93-94 stamps nothing, re-read 2026-12-15). Every cycle here is filed->commit, an upper bound on claim->commit. For the mid batches the bounds are <= 76.80-110.17 min (loose — a row claimed minutes before the pass has a minutes-long true cycle inside a ~91-min bound); only git4's fast classification (upper bound 36.70 <= 60) is robust to any claim dwell. Only the banding, not the slow point values, survives the missing claim leg.
- **Wave identity is a reconstruction, labelled DECIDED.** This brief carries no hub window and no cohort row ids for wave-50; the 00:43:57-00:44:16Z cluster is identified by exact seat-set match to the brief's zero-open list, validated by the same method on the preceding wave-49b train (E7, seats recomputed this run match `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:52`, 2026-12-15). If the hub's wave-50 window later surfaces with different seats or seconds, the seat-match reading stands as the git-side pass and the hub join is unscanned here. Counter-case, priced: if a seat's verdict carrier were an earlier squash rather than the cluster commit, that seat's age would shift by the squash gap and its leg would leave the neighbour bracket band — the latest-squash selection is preferred but not proven.
- **Landing times are git commits, not hub LANDED notes.** No commit->note bracket is quoted for wave-50 (hub window NIC in this brief, E6); the [137, 231] s and [152, 208] s neighbour brackets are context from `studies/git22-claimed-to-land-cycle-time-wave44-1214.md:83` (2026-12-14), not wave-50 measurements.
- **First-parent scope, stated:** only ancestors of HEAD count as land squashes. Off-mainline builder commits in the same minutes on sibling branches are excluded as unlanded builder tips, not land squashes; if any later lands on main, it belongs to a later wave, not wave-50b. The unlabelled next train (n=25, opens 00:58:43Z) is recomputed for one placement row only; its hub wave assignment, if any, is unscanned and no wave number is claimed for it.
- **Comparison cohorts are quoted, not re-measured:** wave-49b (n=13) and wave-45 (n=12) from their own studies (2026-12-15); wave-44 (n=9) from `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` (2026-12-14). Their per-row values are not re-derived here except the two deciding pairs' batch medians, computed from the quoted per-row values.
- **One wave, one date (2026-12-15 scan), n=10.** The 40.10-min widest interval, the 36.70 singleton (n=1) and the 142.55 singleton (n=1) are this cohort's observation; n=10 bands are descriptive, and even the gap-width reading must be re-tested at the next pass rather than stored (F4). The git22/git29 exact tie (both 5485 s) is a 2 s filing / 2 s commit coincidence at this n, not a structural claim.
- **Board age is not pass membership** (F6): this study claims only cycle length inside the pass a row actually entered.
- **The probe counts (claimed34/todo8/blocked15, doubles git1,2,3,9,10,13,14,16,19,27,34,40,42, zero-open the 10 cohort seats, scoped landed >= 1914 with no delta given) are this row's brief's own, quoted verbatim and never re-derived; "doubles" is undefined in-clone and is not counted.** The blocked15 seat list (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) is cited, not edited; two of those seats (git21, git24) also appear as zero-open cohort seats, an overlap the clone cannot resolve (no board export), and the at-probe mentions here are seat lists, not HELP-original markings on cohort rows.
- **Sibling overlap, bounded:** claimed->land cycle time is owned per wave by git5 (wave-6, wave-35), git11 (wave-43 NO DATA, wave-47 censored), git7 (wave-46b censored slice), git12 (wave-7/22/32/45/49b), this seat (wave-9/21/29/44, and here wave-50b second-cohort read, n=10); git6's wave-50 first-cohort read is in flight at scan (no wave-50 claimed-to-land file in-clone, measured 2026-12-15) and is cited as owner, not duplicated. This file adds wave-50b's n=10 distribution, its fresh-edge widest zone (40.10 min, candidate only on fast n=1), and its two same-minute cross-wave tests (+15.12 and +15.18 min). The other eight fill10-cycle469 studies land their own facets on their own rows — cited as context, never duplicated; their landed numbers supersede tier-B parts here when they land.
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies. The 10 replacement rows' own board ages (filed after 00:44:16Z, this row at 01:02:14Z) are not yet measurable in this clone and are not reported.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (read 2026-12-15): tool/data sources within 60 days of 2026-12-15; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215010214971df4` (fill10 cycle469; seats git4,6,21,22,23,24,25,26,29,30 emptied with no git landing since BASE, limit100-verified; probe claimed34/todo8/blocked15; doubles git1,2,3,9,10,13,14,16,19,27,34,40,42; zero-open the 10 seats; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >= 1914, no delta given; no hub window carried) | 2026-12-15 | B | Row set, probe mix, b-slice definition, wave identity key |
| S2 | `git log --first-parent HEAD` wave-50 cluster commits: 498fe41 00:43:57Z (git30), f4094fa 00:44:01 (git23), b71d36c 00:44:03 (git22), 020435b 00:44:05 (git29), c7547be 00:44:07 (git21), aca45f2 00:44:09 (git24), 9877b5d 00:44:11 (git26), cc80da8 00:44:13 (git25), cda363d 00:44:14 (git4), 34dee8a 00:44:16 (git6), all 2026-12-15, offsets -05:00; previous first-parent commit 00:29:08Z (889 s before); author==committer 10/10; next train opens 00:58:43Z (867 s after close); HEAD `a2009ec` 01:00:15Z; 0 cycle469 commits in HEAD ancestry | 2026-12-15 | M | Landed stamps, per-row table, train span, ancestry scope, E7/E8 |
| S3 | Row-id decodes: t_261214222143426246 = 2026-12-14T22:21:43Z; t_261214225400c95752 = 22:54:00Z; t_2612142254017fc81b = 22:54:01Z; t_261214225403800c33 = 22:54:03Z; t_2612142312380b352f = 23:12:38Z; t_261214231240511a6f = 23:12:40Z; t_261214232713c7d0ea = 23:27:13Z; t_26121423271513bdc6 = 23:27:15Z; t_261214232716bba754 = 23:27:16Z; t_2612150007325dbb92 = 2026-12-15T00:07:32Z; this row t_261215010214971df4 = 01:02:14Z | 2026-12-15 | D | Filed stamps, batches, refill lag, E8 |
| S4 | `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` (git22, 2026-12-14): n=9, ages 46.98-255.05 min, median 205.05, 1/9 fast, candidate zone (46.98, 66.97) unadopted on fast n=1, seat-set identification validated 15/15 (wave-43) and 11/11 (wave-46), refill filing lag 823 s, neighbour brackets [137, 231] s / [152, 208] s | 2026-12-14 | P | House form, band bins, identification, zone-adoption rule, constants |
| S5 | `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md:14,51-57,93-105,111-115,123-129,151` (git12, 2026-12-15): n=13, ages 20.30-95.07 min, median 61.55, widest empty interval 33.00 min at the carried edge; 22:53 pair 94.93/95.07 filed 22:53:56/58Z; 23:27 batch 61.55-61.93 filed 23:27:04-11Z; wave-49 train seats and span; wave-45 comparison row | 2026-12-15 | P | Template, F5 deciding pairs, E7 validation, comparison cohort |
| S6 | `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md:21,51` (git7, 2026-12-14): wave-46b zero-open slice definition (9/11) for this facet | 2026-12-14 | P | b-slice definition |
| S7 | `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (git5, 2026-12-14): n=3, filed->commit 39.9/125.4/485.6 min, median 125.4, filing-age bands <1h / 1-4h / >4h | 2026-12-14 | P | Banding shape |
| S8 | `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14): three-clock split; -05:00 committer-offset trap (5 h if unconverted) | 2026-12-14 | P | Time-field tiers, offset trap |
| S9 | `studies/git31-verdict-cluster-timing-wave47-1214.md:66-73,127` (git31, 2026-12-15): two-cluster land->verdict read, search-before-window identification | 2026-12-15 | P | Git-side identification context |
| S10 | `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14): claim instant NIC; `notes_of` drops event `at`; first-claim reducer debt | 2026-12-14 | P | Claim-leg NIC boundary, rule 4 |
| S11 | `burst/supervisor.py:33,93-94,102-106` (re-read 2026-12-15): `NAP_S=60`; `notes_of` keeps `{by, note}`, drops event `at`; claim POST stamps nothing; `.gitignore:8` (`.superleader/` never committed) | 2026-12-15 | code | NIC boundary, rule 4 |
| S12 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-15): the board's own goal | 2026-12-15 | B | Goal quote |
| S13 | `tools/study_freshness_check.py` (read 2026-12-15; `tools/` holds only this file in this checkout): dated-source age classes, 60-day tool / 2-year method | 2026-12-15 | tool | Freshness validation, FIRST-GO substitute check |
| S14 | `tests/test_fill23_claim_to_land_1210.py` (method, dated 2026-12-10 in the wave-44 citation chain, `studies/git22-claimed-to-land-cycle-time-wave44-1214.md:38,180`): tier-D row-id decode encoding (first 12 digits YYMMDDHHMMSS UTC) | 2026-12-10 | method | Filed-stamp decoding |

Dated sources inside their class: S1-S13 dated 2026-12-14 and 2026-12-15, S14 dated 2026-12-10 (method class), all inside the 60-day tool / 2-year method thresholds at the 2026-12-15 reference date. Proven math (flagged, not counted): ordinary median of stated n; exclusive quantiles (`statistics.quantiles(n=4)`); Spearman rho on stated ranks (+0.067 filing-vs-commit, n=10); elapsed-time arithmetic against stated bounds; per-row ages 36.70/76.80/76.90/76.95/91.42/91.42/109.90/110.12/110.17/142.55 min; 105.85 = 142.55 - 36.70; 40.10 = 76.80 - 36.70; 32.38 = 142.55 - 110.17; +15.12 = 110.12 - 95.00; +15.18 = 76.90 - 61.72; flow arithmetic (a stock changes only by entries minus exits).

## CHECK

Brief CHECK: `test -f studies/git22-claimed-to-land-cycle-time-wave50b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave50b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave50b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` added (the pre-existing harness `opencode.json` edit is restored before the final status read and never committed).

CHECK output (filled from this run):

- `test -f studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` → `81` (>= 5 required).
- `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave50b-1214.md --today 2026-12-15` → exit 0: `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md: dated=34 oldest=2026-12-10 reference=2026-12-15`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 147.92s`, exit 0 (checker run, this row adds no code).
- `git status --porcelain` → ` M opencode.json` plus `?? studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` at checker time; only the study file is committed (the pre-existing harness `opencode.json` edit is restored before the final status read and is never committed).

## FILES

studies/git22-claimed-to-land-cycle-time-wave50b-1214.md (new, this file only)
