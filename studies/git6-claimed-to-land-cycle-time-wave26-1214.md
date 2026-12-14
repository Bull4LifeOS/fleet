# SL-GOAL study: git6 claimed-to-land cycle time wave26 - a 2-second pass that absorbed 145.52 minutes, and the tightest margin the 201-min constant ever had

Slug: `git6-claimed-to-land-cycle-time-wave26-1214` · Seat: git6 · Row: t_261214181136b61a3e (SL-GOAL fill2-cycle431) · Wave-26 cohort: rows t_2612141440358ee9f0 (git18), t_2612141706081147ff (git6)

Study date: 2026-12-14.

FILES: studies/git6-claimed-to-land-cycle-time-wave26-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (`ls tools/` shows only `study_freshness_check.py`, measured 2026-12-14), so per the in-tree precedent (`studies/git11-claimed-to-land-cycle-time-wave16-1214.md:11-14`, `studies/git6-claimed-to-land-cycle-time-wave25-1214.md:17`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering, for the wave-26 cohort that the brief records as 2 rows landed git at 2026-12-14T18:00:13-15Z on seats git18, git6 (proofs PASS): what did those 2 rows' claim-to-LANDED cycles actually measure — the distribution, not one mean — and which clock classifies a wave row's cycle without being re-read from scratch at every wave. Deliverable is one new file `studies/git6-claimed-to-land-cycle-time-wave26-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time (same facet as `studies/git6-claimed-to-land-cycle-time-wave25-1214.md`, which owns wave-25 only, this run); git18 owns seat-claim-age-distribution-wave26 on the same emptied wave (sibling, cited gap-only — its landed study `studies/git18-seat-claim-age-distribution-wave17-1214.md` is its predecessor). Prior fills in flight are cited, never duplicated.

- **BEST**: reuse-after-audit. The three-clock split (filed / filed-bound / note), the claim-at-NIC debt and the -05:00 committer-offset trap are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (2026-12-14); the per-pass zone-cut recipe, the 201-min threshold and the pooled 75-min cut by `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:102,135,150` (2026-12-14); git5's 170-min floor and 60-min cut by `studies/git5-claimed-to-land-cycle-time-wave6-1214.md:40,127` (2026-12-14); the rank-1 "never carry a cut" recipe and the fast-edge-prediction to test by `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:105-110` (2026-12-14); the no-data precedent by `studies/git11-claimed-to-land-cycle-time-wave12-1214.md:19-45` (2026-12-14); the zero-open definition by `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10). Gap owned here: no study measures the wave-26 cohort — the first 2-row pass inside a 2-s commit window whose carrier commits exist in this clone.

- **DATA**: measured 2026-12-14 in this checkout. Landed times are git committer times converted to UTC (tier C, `%cI`, `--date=iso-strict-local`); committer offsets in this clone are -05:00, so an unconverted reading is 5 h wrong (git4:39-40, verified this run). Filing times are row-id decodes (tier D, first 12 digits YYMMDDHHMMSS UTC). The hub landing window (2026-12-14T18:00:13-15Z) and the probe counts are this row's brief's own (tier B), quoted never re-derived. Claim instants are NIC in this clone: `burst/supervisor.py:102-106` `notes_of` keeps `by` and `note` and drops the event `at` (verified this run at lines 102-106), so filed->commit is the measured upper bound on claim->commit and is labelled as such. Both cohort carrier commits are ancestors of this branch's HEAD and each is the unique `--grep` carry commit for its row id (1 hit per id, this run); comparison cohorts are quoted per-row from their studies and every summary recomputed (integrity: the re-keying reproduces wave-25's published pooled-43 statistics exactly, see E6).

- **PLAN**: (1) stand-down, confirm the slug is free; (2) reconstruct the wave-26 pass from UTC-normalized `git log --all` and match it to the brief's 2 seats and hub window; (3) decode filing stamps and compute filed->commit per row plus the commit->note lag bracket; (4) pool with the recomputed per-row values of waves 6/7/8/9/16/25 (n=49) for bands; (5) run the carried-constant test (170 / 201 / 75 / 60 min) against both cohort rows and the fast-edge prediction against the new fast rows; (6) derive the ranked recipe with deciding numbers; (7) limits stated; (8) checker runs the brief CHECK, the freshness check and the full suite.

- **DONE-10/10**: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates and per-row), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-14); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status --porcelain` shows only this file added (the pre-existing harness `opencode.json` edit is restored and never committed); full suite green.

Stand-down: `studies/git6-claimed-to-land-cycle-time-wave26-1214.md` did not exist before this round; slug search across the worktree and `git log --all` (`grep -rl claimed-to-land-cycle-time-wave26 .` = 0 hits, this run) is clean, and no study quotes the 18:00:13Z hub window. Wave-25's file on this seat (commit 9243f0c) owns the previous cohort; wave-26 duplicates no sibling's numbers.

## Question

The brief records 2 rows landed git 2026-12-14T18:00:13-15Z on seats git18, git6, with proofs PASS, and both seats read zero-open at probe. **What did those 2 rows' claim-to-LANDED cycles actually measure — what is the distribution, not one mean — and which clock classifies a wave row's cycle without being re-read from scratch at every wave?**

Wave-26 is the narrowest pass on record: 2 cohort commits in 2.0 s (2026-12-14T17:58:21Z-17:58:23Z) whose rows were filed 2 h 25 min 33 s apart (14:40:35Z to 17:06:08Z). That combination again isolates the cycle clock the way wave-8 and wave-16 did: a pass this narrow cannot be explained by filing-hour cohorts, and an age spread this wide inside one pass cannot be explained by claim order either.

Claim-to-LANDED is not conflatable with filed-to-LANDED. A row filed 14:40:35Z and landed 197.77 min later may have been claimed anywhere in between (the three-clock trap, `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14). Filed-to-commit is reported as the measured upper bound on claim-to-commit, because filed <= claimed <= landed; the filing-to-claim lag is bounded by one agent loop (`NAP_S = 60` s idle, up to one full row busy, `burst/supervisor.py:33`, verified this run) and is small next to the 52.25-197.77 min spread, so the banding holds and only the point values are bounds.

## Method

Row sets (all times UTC, recomputed this run):

- **Wave-26 cohort (primary, n=2):** the 2 landing commits inside the brief's hub window — `f013951` at 17:58:21Z (git18, row t_2612141440358ee9f0) and `9243f0c` at 17:58:23Z (git6, row t_2612141706081147ff) — exactly the brief's 2 seats (E2/E3). Seat-first equals the full cohort: no seat has two commits in the window, so wave-26 has no double-landing inside the cohort.
- **Pass context row (outside the cohort, n=1):** `78cfe80` at 17:58:20Z — git5's SL-PLAN round 52 (areas C D) row t_261214122253c477cb, filed 12:22:53Z, board age 335.45 min. It sits 1 s before the first cohort commit in the same 3-s commit window, but git5 was not zero-open at probe (zero-open git6,18, E2), so its seat did not empty and the brief's window excludes it. It is quoted as pass context only, never pooled (E3/E4).
- **Comparison cohorts (cited, not duplicated):** waves 6/7/8/9/16/25 — their published per-row board ages are re-keyed here row-for-row from `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (n=13), `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (n=15), `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (n=8), `studies/git22-claimed-to-land-cycle-time-wave9-1214.md` (n=6), `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (n=6) and `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (n=1), all dated 2026-12-14; every summary statistic below is recomputed from those per-row values, so the comparison is verified, not relayed (E6).
- **Blocked-13 at this row's brief:** git1,2,9,10,13,14,16,19,21,24,27,40,42 — cited, never edited, and excluded from the cohort. A blocked row contributes no landing; counting one as a slow row would fabricate a cycle.

Time fields and their tiers (git4/git11's mapping, kept):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Cohort rows: `t_2612141440358ee9f0` -> 2026-12-14T14:40:35Z; `t_2612141706081147ff` -> 17:06:08Z. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time converted to UTC. Committer offsets in this clone are -05:00, so an unconverted reading is 5 h wrong (git4:39-40, verified this run): f013951 CommitDate 12:58:21 -05:00 = 17:58:21Z; 9243f0c CommitDate 12:58:23 -05:00 = 17:58:23Z.
- **Hub landing window (tier B):** the brief's 2026-12-14T18:00:13-15Z, 2 s wide, second precision, quoted as a bracket.
- **Claim instant:** NIC in this clone (E1); `burst/supervisor.py:102-106` drops event `at` and no first-claim reducer exists, the debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14).
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4)` (exclusive method) on the per-row values published in this file and the cited studies, the same method as the wave-8/wave-16/wave-25 studies, so every p25/p75 is reproducible.

Bands:

- **Board age** = landing commit - filed stamp, in minutes; the measured upper bound on claim-to-landed. That is the same quantity a leader can read live at any instant as `now - filed`.
- **Filing age band** (from the brief's own "2 borderline landings", E2): both cohort rows sat more than 52 min at the pass, one 197.77 min (carried), one 52.25 min (borderline fresh) — with n=2 the bands are the two rows themselves.
- **Filing batch:** rows grouped by their tier-D filing stamp minute. Wave-26 has 2 batches (14:40Z n=1, 17:06Z n=1), so within-batch spread is 0.00 min by construction and the cohort's entire spread is between-batch — the batch-invariance test reduces to its limiting case.
- **No-land zone:** the widest empty interval of board age inside the cohort. "Slow" is read off each pass's own zone, never carried as a constant (git46:105 rule 5, 2026-12-14, cited via wave-16).
- **Cross-cohort bands:** filing-hour bands (the same clock minute in every cohort) against board-age bands (the same age band in every cohort) — the test that decides which clock classifies, now on seven independently-filed waves.
- **Carried constants:** every re-route number a prior wave published — git5's 170-min floor (2026-12-14), wave-8's 201-min threshold (2026-12-14), the pooled 75-min mid-zone and the 60-min cut — tested against both cohort rows.

Censoring: the 2 cohort rows all landed inside the studied window, so no censoring applies to the cohort itself; claim legs stay censored at filing (bound, E1), never counted as zero.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes, assignee stamps) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at` (verified this run); repo grep 2026-12-14: 0 hits for a per-row claim stamp for the 2 cohort row ids in this worktree |
| E2 | Wave-26 landing: 2 rows landed git 2026-12-14T18:00:13-15Z on seats git18, git6, proofs PASS; at-probe git claimed47 todo6 blocked13 (git1,2,9,10,13,14,16,19,21,24,27,40,42), doubles git1,2,9,10,13,14,16,19,21,24,27,40,41,42, zero-open git6,18; scoped landed >= 1778 (2 borderline landings at 18:00Z); engine refills sometimes, prior fills in flight | brief of row t_261214181136b61a3e (2026-12-14), tier-B hub reading |
| E3 | The 2 cohort carrier commits: f013951 (git18) committer 2026-12-14T17:58:21Z, 9243f0c (git6) committer 17:58:23Z (offsets -05:00 converted), both ancestors of this branch's HEAD, each the unique `git log --all --grep=<row id>` carry commit (1 hit per id); pass-context commit 78cfe80 (git5) committer 17:58:20Z, same uniqueness | `git log --all --date=iso-strict-local` + `git log --all --grep`, measured 2026-12-14 in-clone, tier C |
| E4 | Each carrier commit adds exactly one file: f013951 adds `studies/git18-seat-claim-age-distribution-wave17-1214.md` (207 lines), 9243f0c adds `studies/git6-claimed-to-land-cycle-time-wave25-1214.md` (173 lines), 78cfe80 adds `docs/next_rows/C-restart-midturn-open-turn.md` (25 lines) — corroboration that the landed rows are finished rows with passing proofs | `git show --stat` per E3 commit, measured 2026-12-14, tier M |
| E5 | Row-id filing decodes (tier D, YYMMDDHHMMSS UTC): git18 t_2612141440358ee9f0 filed 14:40:35Z; git6 t_2612141706081147ff filed 17:06:08Z; pass-context git5 t_261214122253c477cb filed 12:22:53Z; this row t_261214181136b61a3e filed 18:11:36Z | row-id decode, measured 2026-12-14 |
| E6 | Integrity of the re-keyed comparison: recomputing the pooled n=43 (waves 6+7+8+9+25) from the per-row values quoted in their studies reproduces wave-25's published statistics exactly (min 20.5, p25 24.18, median 111.0, p75 158.63, max 275.68, mean 96.84), so the per-row tables below are transcribed correctly | recomputation this run from git5/git12/git11/git22 per-row tables vs `studies/git6-claimed-to-land-cycle-time-wave25-1214.md:70` (2026-12-14) |
| E7 | No other landing pass exists inside this clone between the wave-25 pass (16:58:34Z, n=1) and the wave-26 pass: the 17:58:20Z-17:58:23Z window holds exactly 3 commits, one per seat, and the previous landing commit is 59.77 min before (f1e3b3c 16:58:34Z), the next commit 9.75 min after (Feed cf27e39 18:08:08Z), the next landing batch 14.97 min after (18:13:21Z-34Z, 8 commits in 13 s) | `git log --all --date=iso-strict-local` window scan, measured 2026-12-14, tier C |
| E8 | The 2 replacement rows filled both zero-open seats (2 of 2): this row for git6 filed 18:11:36Z, 13.22 min after git6's cohort-row commit; git18's replacement row (its seat-claim-age-distribution-wave26 study) was still in flight at writing time — its row id is not in this clone (`git log --all --grep cycle431` = 0 hits, this run) | row-id decode of this row + `git log --all` search, measured 2026-12-14 |

## Results

### Per-row table (wave-26 cohort, n=2, board age = commit - filed, tier D/C)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | Filing batch | Age band |
|---|---|---|---|---:|---|---|
| git6 | t_2612141706081147ff | 17:06:08 | 17:58:23 (9243f0c) | 52.25 | 17:06Z | borderline fresh |
| git18 | t_2612141440358ee9f0 | 14:40:35 | 17:58:21 (f013951) | 197.77 | 14:40Z | carried |

Commit window 2.0 s (17:58:21Z-17:58:23Z); filing window 2 h 25 min 33 s (14:40:35Z-17:06:08Z); board-age spread 145.52 min; pass absorption 72.76 min/s (145.52 / 2.0) — the highest on file, 3.76x wave-16's 19.4 min/s. Pass-context row (out of cohort, E3/E4): git5 335.45 min, which makes the full 3-commit pass a 283.20-min spread (52.25-335.45) in 3.0 s.

Hub window 18:00:13Z-15Z (2 s, tier B). Commit->note lag: under the order-preservation every observed cohort has shown, the adder is uniform — 18:00:13Z - 17:58:21Z = 112 s for git18 and 18:00:15Z - 17:58:23Z = 112 s for git6; without the order assumption the bracket is 110-114 s. Either way it is the lowest anchor yet, so the union bracket widens to 112-212 s.

### Distribution (n + medians/rates; comparison cohorts recomputed from cited per-row values)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wave-6 (`git5`, 2026-12-14) | 13 | 20.9 | 24.90 | 111.1 | 130.30 | 169.1 | 89.50 |
| Wave-7 (`git12`, 2026-12-14) | 15 | 23.27 | 23.92 | 24.18 | 158.63 | 214.53 | 88.22 |
| Wave-8 (`git11`, 2026-12-14) | 8 | 20.6 | 38.92 | 126.0 | 170.05 | 200.4 | 111.36 |
| Wave-9 (`git22`, 2026-12-14) | 6 | 20.5 | 45.25 | 53.65 | 152.62 | 188.7 | 85.10 |
| Wave-16 (`git11`, 2026-12-14) | 6 | 22.68 | 44.92 | 148.85 | 247.84 | 255.03 | 145.53 |
| Wave-25 (`git6`, 2026-12-14) | 1 | 275.68 | 275.68 | 275.68 | 275.68 | 275.68 | 275.68 |
| **Wave-26 (this study)** | **2** | **52.25** | **125.01** | **125.01** | **125.01** | **197.77** | **125.01** |
| Pooled (waves 6+7+8+9+16+25+26) | 51 | 20.5 | 24.60 | 111.00 | 168.90 | 275.68 | 103.67 |

Wave-26 is bimodal by construction: the cohort median (125.01 min) falls inside the cohort's own empty 52.25-197.77 min interval and describes zero actual rows — the same median-is-not-a-row property as wave-6 (111.1), wave-8 (126.0) and wave-16 (148.85), now with a 145.52-min gap. Any report quoting "median cycle 125.0 min" for wave-26 is quoting a number no row had.

Rates: the wave-26 cohort landed 2 of 2 rows (100%) with 0 re-routes evidenced in the brief's probe (tier B, quoted); the pooled band split is fast <= 60 min n=24 (47% of 51, 20.50-53.70, median 24.39) and slow > 60 min n=27 (53%, 95.60-275.68, median 159.03). The fill is 2 of 2 zero-open seats (E8), the same rule wave-16 read at n=8/6 and wave-25 at n=1. At n=2 the cohort's own quantiles are its two rows by construction (statistics.quantiles(n=4) returns one cut point, the median), so the only per-row values reported are 52.25 and 197.77.

### Filing batch sets the cycle (limiting case): between-batch only

| Cohort | Filing batch | n | Board ages (min) | Median (min) | Within-batch spread (min) |
|---|---|---:|---|---:|---:|
| Wave-26 | 17:06Z | 1 | 52.25 | 52.25 | 0.00 |
| Wave-26 | 14:40Z | 1 | 197.77 | 197.77 | 0.00 |
| Wave-26 | 12:22Z (git5, context only) | 1 | 335.45 | 335.45 | 0.00 |

With one row per batch the within-batch spread is 0.00 by construction, so wave-26 contributes no new evidence against batch-invariance — and none for it. What it does show is the between-batch side at its widest yet: two batches inside one 2-s pass, 3.79x apart in cycle (197.77 / 52.25). The cohort's entire 145.52-min spread is between-batch, consistent with wave-8's 10 batches (0.0-0.7 min) and wave-16's 4 batches (<= 0.12 min).

### The no-land zone, per cohort and pooled

| Cohort | n | Fast band (min) | No-land zone (min) | Zone width (min) | Slow band (min) |
|---|---:|---|---|---:|---|
| Wave-6 | 13 | 20.9-25.2 (n=5) | 25.2-111.0 | 85.8 | 111.0-169.1 (n=8) |
| Wave-7 | 15 | 23.27-24.18 (n=8) | 24.18-95.60 | 71.42 | 95.60-214.53 (n=7) |
| Wave-8 | 8 | 20.6-39.0 (n=3) | 39.0-126.0 | 87.0 | 126.0-200.4 (n=5) |
| Wave-9 | 6 | 20.5-53.7 (n=4) | 53.7-140.6 | 86.9 | 140.6-188.7 (n=2) |
| Wave-16 | 6 | 22.68-52.37 (n=3) | 52.37-245.33 | 192.96 | 245.33-255.03 (n=3) |
| Wave-25 | 1 | n/a | n/a | n/a | 275.68 (n=1) |
| Wave-26 | 2 | 52.25-52.25 (n=1) | 52.25-197.77 | **145.52** | 197.77-197.77 (n=1) |

The zone width is not stable across waves (85.8 -> 71.42 -> 87.0 -> 86.9 -> 192.96 -> 145.52), so the wave-16 refutation of wave-8's "stable width, moving position" stands and wave-26 re-proves it: width and position both moved again. Pooled n=51, the widest empty interval is now the middle gap 53.70-95.60 (41.90 min), not the top of the slow band — wave-16 and wave-26 populated the slow band, so wave-25's "widest gap above 214.53" reading is superseded.

### Cross-cohort test: filing hour still fails, board age still holds (n=51)

| Clock class | Band | Cohort values (min) | Spread | Verdict |
|---|---|---|---:|---|
| Filing clock hour | 10:07Z filings | wave-6 111.0-111.3; wave-8 126.0; wave-9 140.6; wave-16 245.33-245.45 | 2.21x | same hour, 2.2x cycles |
| Filing clock hour | 11:34Z filings | wave-7 23.27-24.18; wave-8 38.9-39.0; wave-9 53.5-53.7 | 2.31x | same hour, 2.3x cycles |
| Filing clock hour | 09:23Z filings | wave-6 111.1-111.2; wave-7 154.47-155.07; wave-8 169.9-170.1 | 1.53x | same hour, 1.5x cycles |
| Filing clock hour | **wave-26's own pass** | 14:40Z -> 197.77; 17:06Z -> 52.25 | **3.79x** | same 2-s pass, 3.8x cycles |
| Board age at the pass | fast, <= 60 min | pooled 20.50-53.70 (n=24) | single band | same band in all 7 cohorts |
| Board age at the pass | slow, > 60 min | pooled 95.60-275.68 (n=27) | single band | same band in all 7 cohorts |

This is the deciding table, now on seven independently-filed waves: rows filed inside the same clock hour land with a 1.5-2.3x difference across cohorts (and 3.79x inside wave-26's own pass), so no filing-hour rule can classify; rows inside the same age band land in the same band in all seven cohorts, so board age does. Note-anchored (adding the 110-114 s bracket) the same table holds: fast band 22.33-55.60, slow band 97.43-277.58, and no row crosses the 60-min cut.

### The fast edge did not climb: git22's prediction tested on two more waves

| Cohort | Fast max (min) | 60-cut margin (min) | Reading |
|---|---:|---:|---|
| Wave-9 (the prediction) | 53.7 | 6.30 | git22: "a carried 60-min cut misclassifies a fast row whose age is between 54 and 68 min at the next wave" |
| Wave-16 | 52.37 | 7.63 | prediction falsified |
| Wave-26 | 52.25 | 7.75 | prediction falsified again |

The pooled fast max has been flat at 53.70 min since wave-9, so the 60-min cut passed its predicted failure on the two waves that brought fast rows after the prediction (wave-16's fast-band max 52.37, wave-26's 52.25, both below the predicted 54-68 min band) with a 6.30-min margin. This is the first carried constant to outlive its predicted failure — and the recipe's "read the cut per pass" still holds, because the survival is an observation of this pool, not a rule.

### The carried-constant test: 201 min holds by its tightest margin ever

| Carried constant | Source (dated) | Constant (min) | git18 197.77 (min) | git6 52.25 (min) | Fate of both rows |
|---|---|---:|---:|---:|---|
| 60-min slow cut | `git5` wave-6, 2026-12-14 | 60 | +137.77 fires | -7.75 holds | landed, proof PASS |
| 75-min pooled mid-zone | `git11` wave-8, 2026-12-14 | 75 | +122.77 fires | -22.75 holds | landed, proof PASS |
| 170-min re-route floor | `git5` wave-6 rule 1, 2026-12-14 | 170 | +27.77 fires | -117.75 holds | landed, proof PASS |
| 201-min re-route threshold | `git11` wave-8 F5, 2026-12-14 | 201 | **-3.23 holds** | -148.75 holds | landed, proof PASS |

Three of four constants classify the cohort's slow row "slow" and would have re-routed git18's row 27.77-137.77 min before it landed with proof PASS — the latest falsification of a carried constant by this facet's cohorts (after wave-8's 170, wave-9's 126/60, wave-16's 170/201 and wave-25's 170/201/75/60). The 201-min threshold now survives by only 3.23 min on git18's row: its tightest margin on file, and the number a leader would have been least willing to wait out.

### Pass shape and board regime (tier B probe, quoted; arithmetic labelled derived)

| Quantity | Wave-25 probe (`git6`, 2026-12-14) | Wave-26 probe (this brief, 2026-12-14) |
|---|---|---|
| claimed / todo | 3 / 47 | 47 / 6 |
| blocked | 13 | 13 |
| doubles (brief's word) | 13 seats = blocked-13 | 14 seats = blocked-13 + git41 |
| zero-open seats | 1 (git6) | 2 (git6, git18) |
| scoped landed | >= 1776 | >= 1778 (2 borderline landings at 18:00Z) |

Derived: between the 17:06Z and 18:11Z probes (about 65 min) the board flipped from todo-heavy (claimed3/todo47) back to claimed-heavy (claimed47/todo6) — the second full regime oscillation this facet has seen, after wave-25 read the first. The wave-26 pass is the first multi-seat pass since wave-16 after three sparse ones (13:43Z, 16:43Z, 16:58Z single-commit passes counted in wave-25's study), inside inter-commit gaps of 59.77 min before (16:58:34Z -> 17:58:20Z) and 9.75 min after (17:58:23Z -> 18:08:08Z Feed).

## Findings

F1. **Wave-26 is a 2-second pass that absorbed a 145.52-minute spread — a record absorption rate.** 2 cohort commits in 2.0 s absorbed board ages 145.52 min apart (52.25-197.77 min), 72.76 min/s, against wave-16's 232.35 min in 12.0 s (19.36 min/s) and wave-8's 179.8 min in 26.0 s (6.92 min/s). Including the pass-context row the 3-commit pass absorbed 283.20 min in 3.0 s. The pass swallows whatever is READY; age does not choose the pass.

F2. **Three of four carried constants fired on a row that landed; the fourth holds by 3.23 min.** git18's row (197.77 min, proof PASS) sits +27.77 min above the 170-min floor, +122.77 above the 75-min cut and +137.77 above the 60-min cut; the 201-min threshold clears it by only 3.23 min. The per-pass rule — re-route nothing below the pass's own observed max — is what the pass actually did (0 re-routes evidenced, 2/2 landed).

F3. **The classifying clock is board age at the pass, and the deciding table is now seven waves wide.** The same filing hour carries a 1.5-2.3x cycle spread across cohorts and 3.79x inside wave-26's own pass; the same age bands hold in all seven cohorts (fast <= 60 min n=24, slow > 60 min n=27, interior gap 41.90 min). The 60-min cut separates pooled n=51 with margins of 6.30 min (fast) and 35.60 min (slow).

F4. **The median describes no row, and the zone moved again.** Wave-26's cohort median (125.01 min) sits inside the cohort's own empty interval 52.25-197.77 (width 145.52 min); zone widths run 85.8 / 71.42 / 87.0 / 86.9 / 192.96 / 145.52 across seven waves, so neither the width nor the position can be carried. Pooled, the widest empty interval is now the middle 53.70-95.60 (41.90 min): the slow band filled in, and wave-25's "widest gap at the top" reading is superseded.

F5. **git22's fast-edge prediction is falsified on two more waves.** The pooled fast max has been flat at 53.70 min since wave-9 (wave-16's fastest row 52.37, wave-26's 52.25, both below the predicted 54-68 min band), so the 60-min cut survived three more waves with a 6.30-min margin — the first constant to outlive its predicted failure, still only as an observation.

F6. **The lag anchor is 112 s, the lowest yet; the union bracket widens to 112-212 s.** Under order preservation both cohort rows carry a uniform 112-s commit->note adder (110-114 s without it). Wave-26's hub window (2 s) is as narrow as its commit window (2.0 s), so per-row note mapping rests on order preservation and every note-anchored number here is a bracket (+1.83-1.90 min; fast 22.33-55.60, slow 97.43-277.58, no row crossing the cut).

F7. **The fill is 2 of 2 zero-open seats, inside a flipped regime.** Both cohort seats read zero-open at probe (git6, git18) and both got a replacement row (this row for git6, filed 13.22 min after its cohort-row commit; git18's in flight, E8) — the same rule wave-16 read at n=8/6 and wave-25 at n=1. The board regime flipped claimed3/todo47 -> claimed47/todo6 in about 65 min, so a pass's cycle readings track a backlog that oscillates within one day.

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the cycle from the row's own filed->commit, read the slow cut off that pass's own observed max, and re-route nothing on a carried number: only after the pass's hub window plus the observed lag closes with no landing, and only past the pass's own observed max (197.77 min here).** | Wave-26 n=2: fast row 52.25, slow row 197.77, both landed proof PASS; 60/75/170 fired on the slow row 27.77-137.77 min before it landed; 201 held by 3.23 min. Absorption 72.76 min/s. |
| 2 | **Call a row slow only after the pass closes plus its lag, and then one more pass interval, before re-routing. Age does not predict which pass a row enters; inside the zone means "not this pass", outside it means "maybe".** | Wave-26 lag 112 s (union 112-212 s over 6 anchors, n=2/4/8/6/1/2); the wave-16 aged rows each skipped 2 observed passes; commit order inside a 2-s pass is unscanned at n=2. |
| 3 | **Split the legs when reporting: quote filed->commit (measured, tier D/C) and commit->note separately as their own clocks, and label claim->landed a bound while claim instants are NIC. Never quote one point.** | Every number here is filed->commit. Bound tightness: fast row <= 52.25 min, slow row <= 197.77 min. Hub window 2 s vs commit window 2.0 s: note-anchored values shift by +1.83-1.90 min with no row crossing the cut. |
| 4 | **Pool bands, never constants: bands come from the pooled per-row values of all measured waves; a cut is re-read per pass or not used at all.** | Pooled n=51: fast <= 60 min n=24 (20.50-53.70), slow > 60 min n=27 (95.60-275.68), interior gap 41.90 min; margins 6.30 / 35.60 min; zone widths 85.8-192.96 across seven waves prove the cut cannot be carried. |
| 5 | **Keep the claim clock in the hub export: stop dropping event `at` in `notes_of`, and add a first-claim reducer beside the aging tools.** | `burst/supervisor.py:102-106` drops event `at` (verified this run). Debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited not re-claimed. Direct clocks would replace the <= 197.77-min slow bound with a point and the 110-114 s bracket with a per-row lag. |
| 6 (REJECTED) | **Carry a slow constant: git5's 170-min floor, wave-8's 201-min threshold, the pooled 75-min mid-zone, or the 60-min cut.** | 60/75/170 fired on git18's row (+137.77/+122.77/+27.77 min) and it landed with proof PASS; 201 holds by 3.23 min, its tightest margin on file. Rejected on this cohort's own numbers, not on taste. |
| 7 (REJECTED) | **Classify by filing clock hour (any wave's batch rule carried over verbatim).** | Wave-26's own pass: 14:40Z -> 197.77 vs 17:06Z -> 52.25 = 3.79x in one 2-s pass; across cohorts the same hour carries 1.53-2.31x (09:23Z 170.10/111.10; 10:07Z 245.45/111.00; 11:34Z 53.70/23.27). Rejected on these numbers. |

Winner: rule 1. It is the only rule that classifies this cohort on the one clock that is fixed at filing, measurable in-clone, and stable across seven independently-filed waves (board age n=51: two disjoint bands, 0 misclassified at the pooled 60-min cut; the same test on filing hour gives a 1.53-3.79x disagreement). Rules 2-5 sequence and instrument it; rules 6-7 are rejected on this cohort's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next pass, the rows whose board age at their landing commit falls inside that pass's empty interval are still open at the pass's own zone with no re-route issued inside the zone; the first re-route issued past the zone lands only on rows whose board age exceeds that pass's observed max (here 197.77 min); and no filing-hour rule and no carried constant (60/75/170/201) is quoted as a cycle estimate at any probe.

## Limits / unscanned scope (stated honestly)

- n=2. The cohort has no within-pass banding; its quantiles are the two rows by construction, and its "rates" are 2/2 landed and 0 re-routes evidenced (tier B, quoted). Bands are pooled from the 49 prior rows, quoted per-row from their studies and recomputed here (E6); no wave-26-only band is claimed.
- Claim instants are NIC in this clone; `burst/supervisor.py:102-106` `notes_of` drops event `at` (verified this run, lines 102-106), so every cycle here is filed->commit, an upper bound on claim->landed. The bound is <= 52.25 min for the fast row (tight enough to classify) and <= 197.77 min for the slow row (loose — a row claimed 30 min pre-pass has a true ~30-min cycle inside a 197.77-min bound). Only the banding, not the slow point value, survives the missing claim leg.
- Landing times are git commits, not LANDED notes. The commit-to-note lag is a bracket: 112 s under order preservation, 110-114 s without it, against the union 112-212 s from six dated anchors (115-121 s n=2 wave-1 pair; 139-181 s n=4 10:15Z batch; 136-212 s n=8 wave-8; 124-147 s n=6 wave-16; 123 s n=1 wave-25). Wave-26's hub window (2 s) is as narrow as its commit window (2.0 s), so per-row note lags inside the pass are unscanned and every note-anchored value is a bracket.
- The wave-26 cohort is reconstructed from git (2 commits, one per seat, each the unique carry commit for its row id) plus the brief's hub window and probe counts; it is labelled a reconstruction, not a hub join. No board export exists in this clone. The pass-context commit 78cfe80 (git5, 335.45 min) is excluded from the cohort by the brief's own window and by git5 not being zero-open at probe; under an order-preservation + 112-s reconstruction its note falls at ~18:00:12Z, one second before the cohort window — consistent with, but not proof of, the exclusion. A row claimed in the 17:58Z pass that landed later, a seat whose row landed without a carrier commit here, or a landing on a non-git seat would be invisible; non-git seats are unscanned.
- Comparison cohorts (waves 6/7/8/9/16/25) are quoted per-row from their own studies, not re-measured here; their per-row values inherit those files' clocks and limits, and the recomputation only proves transcription (E6), not their measurement. Wave-12's absence is cited from its own file and no trend line is drawn through it. The other wave-26 sibling facets (git18's seat-claim-age-distribution-wave26, plus the in-flight prior fills named in the brief) own their rows and are cited gap-only; git18's replacement row id is not in this clone (`git log --all --grep cycle431` = 0 hits, this run), so the refill-lag comparison is limited to this row's own 13.22 min.
- One day, 2026-12-14; all seven waves landed that afternoon, so the pool (n=51) is one day of evidence. The 6.30-min fast margin and the 3.23-min margin on the 201-min threshold are this pool's observation; even the "widest gap moved to the middle" reading (F4) must be re-tested at the next pass rather than stored as a constant.
- Board age is not pass membership: at n=2 the commit order carries no age information (both rows in a 2.0-s window), and the regime flipped claimed3/todo47 -> claimed47/todo6 between the 17:06Z and 18:11Z probes, so cycle readings track a backlog that oscillates within the day. "Doubles" is the brief's word, equals blocked-13 plus git41 at this probe, and is undefined in-clone (git26 lists it without defining it), so it is used only to state that equality, never to count anything.
- Seat score is unmeasurable in-clone, the debt `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) carries; no score predictor is claimed. Score band as a latency cut was already reused-and-rejected (`git4:69-73`; git5's wave-6 study, 2026-12-14) and is not re-banded here.
- Sibling overlap, bounded: claimed->land cycle time is owned per wave by git4 (2026-12-14T04:13Z, n=50), git5 (wave-6, n=13), git12 (wave-7, n=15), git11 (wave-8 n=8, wave-12 absence, wave-16 n=6), git22 (wave-9, n=6), this seat's wave-25 (n=1) and this file (wave-26, n=2). git13 owns claim->SEEN latency by score band, git18 owns seat claim age at probe, git26 owns READY->LAND speed, git1 owns double-landing rework, git21 owns blocked recovery, git22 owns the zero-open detector; their numbers supersede the tier-B parts here when they land. Blocked-13 rows are cited as context only, never edited.
- This study is "study only" per the brief: it changes no other file and owns no engine/bot behaviour. This row's own board age (filed 18:11:36Z) is not yet measurable in this clone and is not reported.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Brief of row t_261214181136b61a3e (SL-GOAL fill2-cycle431): wave-26 2 rows landed git 2026-12-14T18:00:13-15Z (git18, git6, proofs PASS); probe claimed47/todo6/blocked13, doubles list, zero-open git6,18; scoped landed >= 1778, 2 borderline landings at 18:00Z; engine refills sometimes, prior fills in flight | 2026-12-14 | Cohort definition, hub window (tier B), probe state |
| S2 | `git log --all --date=iso-strict-local`: commits f013951 17:58:21Z (git18), 9243f0c 17:58:23Z (git6), 78cfe80 17:58:20Z (git5, context); each the unique `--grep` carry commit for its row id; all ancestors of this branch's HEAD; neighbors f1e3b3c 16:58:34Z, cf27e39 18:08:08Z, batch 18:13:21-34Z | 2026-12-14 | Landed commits (tier C), board ages 197.77/52.25/335.45 min, pass shape |
| S3 | Row-id decodes: t_2612141440358ee9f0 = 14:40:35Z; t_2612141706081147ff = 17:06:08Z; t_261214122253c477cb = 12:22:53Z; t_261214181136b61a3e = 18:11:36Z (YYMMDDHHMMSS UTC) | 2026-12-14 | Filed stamps (tier D), filed->commit upper bounds |
| S4 | Claimed-to-land cycle time wave-25 study (n=1, 275.68 min, pooled-43 baseline) - `studies/git6-claimed-to-land-cycle-time-wave25-1214.md:70` (this seat's predecessor) | 2026-12-14 | Per-row re-key integrity check (E6); regime comparison |
| S5 | Claimed-to-land cycle time wave-16 study (n=6, per-row ages, zone 192.96, 3-recent-fills split) - `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` | 2026-12-14 | Comparison cohort; constant test history |
| S6 | Claimed-to-land cycle time wave-8 study (n=8, 201-min threshold, 75-min pooled cut, zone table, lag anchors) - `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:102,135,150` | 2026-12-14 | Method; F2's rejected constants; lag union |
| S7 | Claimed-to-land cycle time wave-6 study (n=13, 170-min floor, 60-min cut) - `studies/git5-claimed-to-land-cycle-time-wave6-1214.md:40,127` | 2026-12-14 | Comparison cohort; F2's rejected constants |
| S8 | Claimed-to-land cycle time wave-7 study (n=15, per-row ages) - `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` | 2026-12-14 | Comparison cohort |
| S9 | Claimed-to-land cycle time wave-9 study (n=6, fast-edge prediction, zone 86.9) - `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:105-110` | 2026-12-14 | F5's tested prediction; comparison cohort |
| S10 | Claim-to-landed wave study (three-clock split, -05:00 committer-offset trap) - `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` | 2026-12-14 | Method; tier discipline |
| S11 | Claim-latency scoreband study (claim instant NIC, `notes_of` drops event `at`, first-claim reducer debt) - `studies/git13-claim-latency-scoreband-1214.md:38,86,95` | 2026-12-14 | Instrumentation rule 5, claim-leg limit |
| S12 | Supervisor claim loop and note reader - `burst/supervisor.py:33,102-106` (this repo, verified this run: `NAP_S = 60` at line 33; `notes_of` at 102-106 keeps `by`/`note`, drops `at`) | 2026-12-14 | Claim-lag bound, notes_of debt verified in-clone |
| S13 | Zero-open seat detector study ("open" = todo+claimed+running) - `studies/git22-zero-open-seat-detector-1210.md:25` | 2026-12-10 | F7, what the probe's zero-open list counts |
| S14 | Seat claim age distribution wave-17 study - the file carried by cohort commit f013951 (git18, row t_2612141440358ee9f0: filed 14:40:35Z, landed 17:58:21Z); that study measured the W17 emptying cohort n=2 at 2026-12-14T14:30:27-29Z - `studies/git18-seat-claim-age-distribution-wave17-1214.md` | 2026-12-14 | Cohort-row context; sibling facet boundary |

Dated tally: S1-S14 = 14 dated sources, S1-S12 and S14 dated 2026-12-14 and S13 dated 2026-12-10, all inside the 60-day tool threshold at the 2026-12-14 reference date; no source outside 60 days is relied on for any number.

## CHECK

Brief CHECK: `test -f studies/git6-claimed-to-land-cycle-time-wave26-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-claimed-to-land-cycle-time-wave26-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git6-claimed-to-land-cycle-time-wave26-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git6-claimed-to-land-cycle-time-wave26-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git6-claimed-to-land-cycle-time-wave26-1214.md (new, this file only)