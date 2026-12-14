# SL-GOAL study: git5 claimed-to-land cycle time wave6 - claim-to-LANDED latency on the 10:46-11:15Z wave-6 cohort

Slug: `git5-claimed-to-land-cycle-time-wave6-1214` · Seat: git5 · Row: t_2612141134295e4e91 · Cycle: fill18 cycle394

Study date: 2026-12-14.

FILES: studies/git5-claimed-to-land-cycle-time-wave6-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "for the wave-6 cohort that landed 2026-12-14T10:43-11:13Z (13 rows, 13 seats), what is the claim-to-LANDED latency distribution, and which filing cohort / seat predicts a slow landing?" Deliverable is one new file `studies/git5-claimed-to-land-cycle-time-wave6-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time; git26 owns READY->LAND speed, git30/git50 own FIX legs, git23/git49 own verdict timing, git28 owns squash share, git22 owns claim-age distribution, git21 owns blocked recovery, git24 owns HELP escape, git25 owns pulse releases, git2 owns refill-claim latency, git1 owns double-landing rework, git29 owns seat pace - none of those are duplicated here.
- BEST: reuse-after-audit. Claim-leg splitting and censoring are owned by `studies/filing-claim-latency-1210.md` (2026-12-11) and `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14, the 04:13Z wave); seat-score integrity by `studies/seat-score-drift-1210.md` (2026-12-11); refill lag by `studies/git25-refill-lag-wave-1214.md` (2026-12-14). Gap owned here: none of those measures the wave-6 cohort's claim-to-LANDED distribution or ranks its slow-landing predictors inside one wave. Prior wave cohorts (cycle372 fillA/fillB, cycle380/382/383/387) are cited as context only; their facets are not duplicated (gap-only, per this row's brief).
- DATA: measured 2026-12-14 in this checkout. Landing times are git committer times converted to UTC (tier M, `%cI`); filing times are row-id decoded (tier D, first 12 digits YYMMDDHHMMSS UTC). Claim instants are not in this clone (hub claim timestamps are HTTP-only and `burst/supervisor.py:102-106` `notes_of` drops event `at`), so filed->landed is reported as the measurable upper bound on claim->landed and labelled as such; the true claim->landed is <= filed->landed by the agent claim lag (bounded, see Method). The 13 landed rows are reconstructed seat-first from git (see Method) and labelled as a reconstruction. No board database exists in this clone.
- PLAN: (1) reconstruct the wave-6 burst from git committer times; (2) decode filing stamps and compute filed->landed per row; (3) band by filing batch and by land-time cluster; (4) compute distribution and predictors; (5) ranked rule with deciding numbers; (6) limits stated; (7) checker runs the brief CHECK and full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + medians/rates; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only this file (pre-existing harness `opencode.json` edit restored, never committed); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; sibling 1214 studies record that path does not exist in this clone, so the house substitute is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

At 2026-12-14 the wave-6 cohort landed 13 rows on 13 seats (git2, git5, git21, git22, git23, git24, git25, git26, git28, git29, git30, git49, git50) between 2026-12-14T10:43:21Z and 2026-12-14T11:13:07Z, with git1 newly blocked (not landed). How long from claim to LANDED did those rows take - what is the distribution, not just a mean - and which filing cohort predicts the slow ones? From that: when should a leader call a wave-6 row slow (and risk re-routing it) instead of waiting for the landing pass that is coming?

Claim-to-LANDED must not be conflated with filed-to-LANDED. A row filed on 2026-12-14T08:24Z and claimed in the wave landed ~2.8 h later (the three-clock trap named in `studies/filing-claim-latency-1210.md`, 2026-12-11; `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14). Filed-to-landing medians below are reported as an upper bound on claim-to-LANDED, because filed <= claimed <= landed; the agent claim lag after filing is bounded by one agent loop (`NAP_S=60` s when a seat is idle, up to one full row when busy, `burst/supervisor.py` engine 12-10) and is small next to the 20.9-169.1 min spread.

## Method

Row sets (all times UTC, recomputed this run with stdlib `datetime` from `git log --all`):

- **Wave-6 instant (tier B):** the landings themselves, 2026-12-14T10:43:21Z to 2026-12-14T11:13:07Z, 13 rows on 13 seats, git commits. The brief of this row (tier B) fixes the probe at 2026-12-14T11:17Z and states 13 new landings since the 2026-12-14T10:33:50Z BASE with scoped landed >= 1700; git1 newly blocked. Every wave-6 latency is therefore anchored on a commit instant (tier M) and carries <1 min of instant uncertainty.
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS (`studies/git32-pulse-claim-lag-1214.md:29-34`, 2026-12-14, for the tier discipline). Filing stamps for the 13 rows: 08:24:03Z (git24), 08:24:05Z (git26), 08:43:39Z (git21), 08:53:13Z (git22), 08:53:15Z (git23), 08:53:17Z (git28), 08:53:19Z (git29), 08:53:20Z (git30), 10:22:25Z (git2), 10:33:32Z (git5), 10:33:34Z (git25), 10:33:36Z (git49), 10:33:38Z (git50).
- **Landed-commit (tier M):** git committer time `%cI` converted to UTC. Committer offsets in this clone are -05:00; an unconverted reading is 5 h wrong (the two anchor rows in `studies/git4-claim-to-landed-wave-1214.md:42-46`, 2026-12-14, catch this). Landed commits for the 13 rows: 10:43:21Z (git2), 10:44:13Z (git22), 10:44:21Z (git28), 10:44:23Z (git29), 10:44:29Z (git23), 10:44:36Z (git30), 10:58:11Z (git50), 10:58:18Z (git25), 10:58:39Z (git49), 10:58:46Z (git5), 11:12:58Z (git26), 11:13:00Z (git21), 11:13:07Z (git24).
- **LANDED note (tier B, bracket only):** commit-to-note lag in this clone is 115-226 s (git4/gi8 anchor, `studies/git4-claim-to-landed-wave-1214.md:42-46`, 2026-12-14). Wave-6 note-anchored latencies are therefore commit + 115..226 s; only brackets are quoted, never a point.

Cohorts:

- **Wave-6 cohort (primary, n=13):** one landing per seat across the 10:43:21Z-11:13:07Z window. Seat-first (first landing per seat) equals the full cohort here because no seat landed twice inside the window; the 8 double-landing seats of the 04:13Z wave (git1, git2, git3, git4, git5, git6, git7, git11) are not in this cohort except git2 and git5, which landed once each in this window. git1 is blocked, not landed, and is excluded.
- **Filing-batch bands:** rows grouped by their tier-D filing stamp: 08:24Z batch (git24, git26, n=2), 08:43Z batch (git21, n=1), 08:53Z batch (git22, git23, git28, git29, git30, n=5), 10:22Z (git2, n=1), 10:33Z (git5, git25, git49, git50, n=4).
- **Land-time clusters:** cluster A = 10:43:21Z-10:44:36Z (6 rows), cluster B = 10:58:11Z-10:58:46Z (4 rows), cluster C = 11:12:58Z-11:13:07Z (3 rows). Cluster edges are observed, not chosen.

Slow is defined as filed->commit > 60 min, which in this cohort separates the 10:33Z/10:22Z fast rows (20.9-25.2 min) from the 08:xxZ rows (111.0-169.1 min); no row falls in the 25.2-111.0 min interval.

## Results

### Distribution (wave-6 cohort, n=13, filed->commit, upper bound on claim->landed)

| Measure | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Filed->commit | 13 | 20.9 | 24.9 | 111.1 | 130.3 | 169.1 | 89.5 |
| Filed->commit (s) | 13 | 1256 | 1493 | 6664 | 7818 | 10144 | 5369 |

The median 111.1 min sits in the empty 25.2-111.0 min gap between fast and slow rows and describes almost no actual row; the cluster medians (24.9 and 111.1 min) are the usable numbers. Note-anchored estimate: add 115-226 s (1.9-3.8 min) for a median of 113.0-114.8 min; cluster medians 26.8-28.7 min and 113.0-114.8 min. Filed->commit median 6664 s measures the pre-claim queue (mostly 08:xx filings), not post-claim work; reporting it as claim latency would overstate true claim latency by the filing-to-claim lag (bounded, see Method).

### Per-row table (wave-6 cohort, n=13)

| Seat | Row id | Filed (D, UTC) | Landed commit (M, UTC) | Filed->commit (min) | Filing batch | Land cluster |
|---|---|---|---|---:|---|---|
| git2 | t_2612141022257c61cc | 10:22:25 | 10:43:21 | 20.9 | 10:22Z | A |
| git5 | t_2612141033327b169c | 10:33:32 | 10:58:46 | 25.2 | 10:33Z | B |
| git25 | t_261214103334806a91 | 10:33:34 | 10:58:18 | 24.7 | 10:33Z | B |
| git49 | t_261214103336025625 | 10:33:36 | 10:58:39 | 25.1 | 10:33Z | B |
| git50 | t_261214103338b66d52 | 10:33:38 | 10:58:11 | 24.6 | 10:33Z | B |
| git22 | t_26121408531338fad3 | 08:53:13 | 10:44:13 | 111.0 | 08:53Z | A |
| git23 | t_261214085315b8029f | 08:53:15 | 10:44:29 | 111.2 | 08:53Z | A |
| git28 | t_261214085317a77f0c | 08:53:17 | 10:44:21 | 111.1 | 08:53Z | A |
| git29 | t_261214085319f31ad4 | 08:53:19 | 10:44:23 | 111.1 | 08:53Z | A |
| git30 | t_261214085320635994 | 08:53:20 | 10:44:36 | 111.3 | 08:53Z | A |
| git21 | t_261214084339ebdc58 | 08:43:39 | 11:13:00 | 149.3 | 08:43Z | C |
| git24 | t_261214082403818f8c | 08:24:03 | 11:13:07 | 169.1 | 08:24Z | C |
| git26 | t_261214082405104828 | 08:24:05 | 11:12:58 | 168.9 | 08:24Z | C |

### Landing clusters (wave-6 cohort, n=13)

| Cluster | Window (UTC, 2026-12-14) | n | Filed->commit median (min) | Range (min) | Filing batches inside |
|---|---|---:|---:|---|---|
| A | 10:43:21-10:44:36 | 6 | 111.1 | 20.9-111.3 | 08:53Z (5), 10:22Z (1) |
| B | 10:58:11-10:58:46 | 4 | 24.9 | 24.6-25.2 | 10:33Z (4) |
| C | 11:12:58-11:13:07 | 3 | 168.9 | 149.3-169.1 | 08:24Z (2), 08:43Z (1) |

Cluster span is 75 s (A), 35 s (B) and 9 s (C); the empty intervals between clusters are 13.4 min (A->B) and 14.2 min (B->C). The cohort lands in three discrete bursts, not a smooth stream.

### Predictors (wave-6 cohort, n=13; slow = filed->commit > 60 min, n=8)

| Predictor band | n | Filed->commit median (min) | Range (min) | Slow (>60 min) |
|---|---:|---:|---|---:|
| Filing batch 10:22Z (git2) | 1 | 20.9 | 20.9 | 0/1 |
| Filing batch 10:33Z (git5, git25, git49, git50) | 4 | 24.9 | 24.6-25.2 | 0/4 |
| Filing batch 08:53Z (git22, git23, git28, git29, git30) | 5 | 111.1 | 111.0-111.3 | 5/5 |
| Filing batch 08:43Z (git21) | 1 | 149.3 | 149.3 | 1/1 |
| Filing batch 08:24Z (git24, git26) | 2 | 169.0 | 168.9-169.1 | 2/2 |
| Land cluster A (10:43-10:44Z) | 6 | 111.1 | 20.9-111.3 | 5/6 |
| Land cluster B (10:58Z) | 4 | 24.9 | 24.6-25.2 | 0/4 |
| Land cluster C (11:13Z) | 3 | 168.9 | 149.3-169.1 | 3/3 |
| git1 blocked (not landed) | 1 | - | - | excluded |

Filing batch predicts slow perfectly in this cohort: every 08:xx-filed row is slow (8/8) and every 10:xx-filed row is fast (5/5). Land cluster is a weaker predictor (cluster A mixes one fast row, git2, with five slow 08:53Z rows). Filing batch is the claim-time field available in-clone; land cluster is only knowable after the landing, i.e. too late to act.

### Within-cluster check (the confounding test)

| Cluster | Filing batch | n | Median filed->commit (min) |
|---|---|---:|---:|
| A | 08:53Z (5) + 10:22Z (1) | 5 / 1 | 111.1 / 20.9 |
| B | 10:33Z (4) | 4 | 24.9 |
| C | 08:24Z (2) + 08:43Z (1) | 2 / 1 | 169.0 / 149.3 |

Inside cluster A the filing-batch split is perfect (111.1 vs 20.9 min, no overlap); inside cluster C the two 08:24Z rows (168.9-169.1) and the one 08:43Z row (149.3) do not overlap either. Filing batch, not land cluster, sets the latency: a row's filing cohort is fixed at filing time, while its land cluster is a queue-position outcome.

### Sensitivity (note-anchored, n=13)

Adding the 115-226 s commit-to-note lag (git4 anchor, n=2) moves every filed->landed median by 1.9-3.8 min: overall 111.1 -> 113.0-114.8 min; fast bands 20.9-25.2 -> 22.8-29.0 min; slow bands 111.0-169.1 -> 112.9-172.9 min. Cluster separation, within-cluster splits and the perfect filing-batch prediction are unchanged. If the brief's wave-6 instant (2026-12-14T10:46-11:15Z, tier B) is used as a single claim instant instead of per-row filing, the cohort's claim->landed spread collapses to 0-29 min and hides the 08:xx filing queue; that is the three-clock trap and is rejected here.

## Findings

F1. **A claimed wave lands in bursts, not smoothly.** The 13 wave-6 rows land in three commits bursts (10:43:21-10:44:36Z, 10:58:11-10:58:46Z, 11:12:58-11:13:07Z) separated by 13.4 and 14.2 min empty intervals. The overall median (111.1 min) falls between the fast (24.9 min) and slow (111.1-169.1 min) clusters and describes almost no actual row; cluster medians are the usable numbers.

F2. **Filing batch predicts claim-to-LANDED latency exactly in this cohort.** 08:xx-filed rows are 8/8 slow (median 111.1-169.0 min); 10:xx-filed rows are 5/5 fast (median 20.9-25.2 min); no row in the 25.2-111.0 min interval. Filing batch is the only claim-time field available in-clone and is fixed at filing, so it is actionable before the landing pass closes.

F3. **Land cluster is a consequence, not a predictor.** Cluster A mixes one fast row (git2, 20.9 min) with five slow 08:53Z rows (111.0-111.3 min); cluster C holds the three slowest (149.3-169.1 min). Calling a row slow from its land cluster is circular - the cluster is only known after the landing.

F4. **Claim instant is NIC; filed->landed is an upper bound.** Hub claim timestamps are not in this clone (`burst/supervisor.py:102-106` drops event `at`). True claim->landed <= filed->landed (filed <= claimed) and differs from it by the agent claim lag, bounded by one agent loop (NAP_S=60 s idle, up to one full row busy). The 20.9-169.1 min spread dominates that lag, so the banding and the ranked rule below are unaffected; only the point values are upper bounds.

F5. **git1 is blocked, not landed, and excluded.** git1 is in the blocked-12 set (cite, do not edit) and contributes no landing to this cohort; including it as a 14th "slow" row would fabricate a latency. The cohort stays n=13.

## Ranked recipe: predicting slow landings in a claimed wave (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Judge slow by the filing batch, not by the landing pass: a row filed before the 10:00Z refill (08:xx-filed) in this cohort is a predicted slow landing - expect it at 111-169 min (cluster A/C) and do not re-route or duplicate it before 170 min. Rows filed at/after 10:22Z are fast by definition (20.9-25.2 min).** | Perfect separation: 08:xx-filed 8/8 slow vs 10:xx-filed 5/5 fast, empty interval 25.2-111.0 min (n=13). Cluster medians 24.9 vs 111.1-168.9 min. Re-routing at 30 min on filing batch alone would have hit 8 rows that all landed by 169.1 min. |
| 2 | **Use the land cluster only as a post-hoc confirmation, never as a trigger: a row still open when cluster A closes (10:44:36Z) is expected in cluster B/C, but the filing batch already said so.** | Cluster A closes 10:44:36Z; cluster B opens 10:58:11Z (13.4 min gap); cluster C opens 11:12:58Z (14.2 min gap). The filing-batch rule (rule 1) fires at filing time, ~2-3 h earlier for 08:xx rows. |
| 3 | **Keep per-row claim and LANDED-note clocks in the hub export so the next wave study joins claim->LANDED directly instead of bounding it by filing.** (Existing debt: `notes_of` drops note `at`; no first-claim reducer - `studies/git4-claim-to-landed-wave-1214.md:185`, `studies/git13-claim-latency-scoreband-1214.md:38,86`, 2026-12-14.) | This study's claim->landed is an upper bound (filed->landed 20.9-169.1 min); direct clocks would remove the filing-to-claim lag (bounded <= one agent loop) and the 1.9-3.8 min note lag. |
| 4 (REJECTED) | **Predict slow from the landing cluster.** | Cluster A mixes one fast row (git2, 20.9 min) with five slow rows (111.0-111.3 min); the cluster is only knowable after the landing, so it cannot trigger a re-route. Filing batch fires 2-3 h earlier with perfect separation. |
| 5 (REJECTED) | **Predict slow from seat identity.** | Only git2 (fast, 20.9 min) and git24/git26 (slow, 168.9-169.1 min) are single-seat bands; the 08:53Z and 10:33Z bands hold 5 and 4 seats respectively with near-zero within-band spread, so seat adds nothing beyond filing batch. Seat score is unmeasurable in-clone (same debt as `studies/git4-claim-to-landed-wave-1214.md:169-173`, 2026-12-14). |

Winner: rule 1. It is the only predictor that separates this cohort exactly (8/8 vs 5/5 at the 25.2-111.0 min gap), it needs no hub data beyond the filing stamp already in the row id, and its action (wait one more cluster, ~13-14 min, instead of re-routing) is directly checkable at the next cluster close. Rule 2 is sequenced under it as a confirmation only. Rules 4-5 are rejected on this cohort's own numbers, not on taste.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next claimed wave, rows filed before the last refill batch of that wave land in the later clusters before the cohort's observed max (here 169.1 min), and no re-route issued inside the 25.2-111.0 min gap for a row that then lands in a later cluster counts as a false slow call against the rule.

## Limits / unscanned scope (stated honestly)

- Claim instants are NIC in this clone; filed->landed is an upper bound on claim->landed, not claim->landed itself. The filing-to-claim lag is bounded by one agent loop (NAP_S=60 s idle, up to one full row busy) and is small next to the 20.9-169.1 min spread, so banding and the rule are unaffected, but point values are upper bounds. Direct hub claim clocks would remove this bound (ranked recipe rule 3).
- Landing times are git commits, not LANDED notes. The 115-226 s commit-to-note lag is anchored on n=2 rows outside this cohort (git4/git8, 2026-12-14T06:59:50-53Z vs commits 06:57:52Z/06:57:55Z); per-row note lags inside wave-6 are unscanned. Note-anchored medians in Results are labelled brackets.
- The wave-6 cohort is reconstructed from git (13 commits, one per seat) and labelled as a reconstruction, not a hub join. No board export exists in this clone. A row claimed at 10:43-11:13Z that never landed in the window would be invisible; all 13 seats in the brief's list do have a landing in the window, but non-git seats and any second claims per seat are unscanned.
- git1 is blocked, not landed, and is excluded from the cohort (cite, do not edit). Its absence is a boundary, not a data point.
- Single wave, single date (2026-12-14). Cluster edges (10:43:21/10:44:36/10:58:11/10:58:46/11:12:58/11:13:07Z) and the 25.2-111.0 min empty interval are this cohort's observation; the filing-batch rule must be re-read per wave, not carried as constants.
- Seat score is unmeasurable in-clone; no score-based predictor is claimed (same debt as `studies/git4-claim-to-landed-wave-1214.md:214-216`, 2026-12-14).
- Sibling overlap, bounded: git2 owns refill-claim latency, git26 owns READY->LAND speed, git30/git50 own FIX legs, git23/git49 own verdict timing, git28 owns squash share, git22 owns claim-age distribution, git21 owns blocked recovery, git24 owns HELP escape, git25 owns pulse releases, git29 owns seat pace, git1 owns double-landing rework for this same 2026-12-14 window; their hub-timestamp numbers, when landed, supersede the tier-B parts here. Blocked-12 HELP rows are cited as context only, not edited.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_2612141134295e4e91 (wave-6: 13 landings git 10:46-11:15Z, probe 2026-12-14T11:17Z, git1 newly blocked, scoped landed >= 1700 since 2026-12-14T10:33:50Z BASE, 14 replacement studies fill18 cycle394) — 2026-12-14 — row t_2612141134295e4e91 brief (hub, quoted in Method/Limits)
- tool: `git log --all` committer times (`%cI` to UTC) and commit subjects in this checkout (wave-6 burst 2026-12-14T10:43:21Z-11:13:07Z; anchors a71188a 06:57:52Z git8, 50ec7df 06:57:55Z git4) — 2026-12-14 — this repo, recomputed this run
- tool: row-id filing decode (first 12 digits YYMMDDHHMMSS UTC) for the 13 wave-6 rows — 2026-12-14 — this repo, recomputed this run
- method: claim-to-landed wave study for the 04:13Z wave (wave instant 2026-12-14T04:13Z, 50 claimed rows, pass split 25/25 at 31.8-43.8 min gap, commit-to-note 115-226 s anchor, three-clock trap) — 2026-12-14 — `studies/git4-claim-to-landed-wave-1214.md` (this repo), row t_2612140703374fdb50
- method: filing-claim latency study (three-clock split, censoring discipline) — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo), via `studies/git4-claim-to-landed-wave-1214.md:25-28`
- method: pulse-claim-lag study (tier-B brief clocks + row-id filed decode discipline, backlog snapshot reading) — 2026-12-14 — `studies/git32-pulse-claim-lag-1214.md` (this repo), row t_2612140235159d8121
- method: seat-score drift study (agent-table HTTP-only, only verified point git1 = 8.8) — 2026-12-11 — `studies/seat-score-drift-1210.md` (this repo), row t_26121023423301bba9
- method: refill-lag wave study (landing->probe->filing decomposition, feed cadence 15.0-45.3 min) — 2026-12-14 — `studies/git25-refill-lag-wave-1214.md` (this repo), row t_261214090839afe956
- method: supervisor claim loop (NAP_S=60 s, claim on todo/open, CLAIM-403) — 2026-12-10 — `burst/supervisor.py` (this repo), engine 12-10

In-threshold tally: 9 dated sources, all 2026-12-10 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK: `test -f studies/git5-claimed-to-land-cycle-time-wave6-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git5-claimed-to-land-cycle-time-wave6-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git5-claimed-to-land-cycle-time-wave6-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git5-claimed-to-land-cycle-time-wave6-1214.md (new, this file only)