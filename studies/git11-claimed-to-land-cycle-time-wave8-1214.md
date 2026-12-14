# SL-GOAL study: git11 claimed-to-land cycle time wave8 - the 12:13Z pass, 8 rows on 8 seats, and what its 26-second window proves about the cycle clock

Slug: `git11-claimed-to-land-cycle-time-wave8-1214` · Seat: git11 · Row: t_261214122039922eb7 · Cycle: fill6 cycle397

Study date: 2026-12-14.

FILES: studies/git11-claimed-to-land-cycle-time-wave8-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering, for the wave-8 cohort that the brief records as 8 rows landed git 2026-12-14T12:15:54-12:16:44Z on seats git1,3,7,11,13,14,18,29: what is the claim-to-LANDED cycle-time distribution, and which clock classifies it without being re-read every wave. Deliverable is one new file `studies/git11-claimed-to-land-cycle-time-wave8-1214.md`; no code, no other study touched. This seat owns claimed->land cycle time (same facet as `studies/git5-claimed-to-land-cycle-time-wave6-1214.md`, which owns wave-6 only); git26 owns READY->LAND speed, git30/git50 own FIX legs, git23/git49 own verdict timing, git28 owns squash share, git22 owns claim-age distribution, git21/git13 own blocked recovery, git24 owns HELP escape, git25 owns pulse releases, git2 owns refill-claim latency, git1 owns double-landing rework, git46 owns single-pass batches, git18 owns claim age at probe - none of those are duplicated here, and the facets I do touch are cited as their owners'.
- BEST: reuse-after-audit. Claim-at-NIC debt and the filed/filed-bound/note three-clock split are owned by `studies/git4-claim-to-landed-wave-1214.md:25-28` (2026-12-14) and `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14); the pass-plus-lag slow-call and the bound-quoting discipline are owned by `studies/git46-wave5-seat-latency-1214.md:86-89` (2026-12-14); filing-claim censoring by `studies/filing-claim-latency-1210.md` (2026-12-11); zero-open definition by `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10). Gap owned here: none of those measures the wave-8 cohort, and none tests whether one clock class keeps working across two independently-filed waves. Wave-6 (n=13) is the comparison cohort, recomputed from git rather than relayed.
- DATA: measured 2026-12-14 in this checkout. Landed times are git committer times converted to UTC (tier C, `%cI`, `--date=iso-strict`); filing times are row-id decoded (tier D, first 12 digits YYMMDDHHMMSS UTC); the hub landing window and the probe counts are the brief's own (tier B). Claim instants are NIC in this clone (hub-only; `burst/supervisor.py:102-106` `notes_of` drops event `at`, verified this run at lines 102-106), so filed->commit is reported as the measured upper bound on claim->commit and labelled as such, and the commit->note lag is carried as a bracket (tier B), never a point.
- PLAN: (1) reconstruct the wave-8 pass from git committer times and match it to the brief's 8 seats and sampled sha; (2) decode filing stamps and compute filed->commit per row; (3) band by filing batch and by board age; (4) pool with the recomputed wave-6 cohort (n=13) for a two-cohort stability test of filing hour vs filing age; (5) derive the no-land zone and the re-route threshold per pass; (6) ranked recipe with deciding numbers; (7) limits stated; (8) checker runs the brief CHECK, the freshness check and the full suite.
- DONE-10/10: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >=5 dated citations; `git status --porcelain` shows only this file (the pre-existing harness `opencode.json` edit restored and never committed); brief CHECK, freshness check and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`ls tools/` shows only `study_freshness_check.py`), so the house substitute is this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py`; no door pass is claimed.

## Question

The brief records 8 rows landed git 2026-12-14T12:15:54-12:16:44Z on seats git1,3,7,11,13,14,18,29, with proofs PASS sampled at git1 `60f464aed8e5`. What did those 8 rows' claim-to-LANDED cycles actually measure - what is the distribution, not one mean - and which clock classifies a wave row's cycle without being re-read from scratch at every wave?

Wave-8 is the widest single pass on record: 8 commits in 26 s (2026-12-14T12:13:12Z-12:13:38Z) whose rows were filed 2 h 59 min 44 s apart (08:53:12Z to 11:52:56Z). That combination is what makes the question answerable. A pass this narrow cannot be explained by filing-hour cohorts, and an age spread this wide inside one pass cannot be explained by claim order either; it isolates the cycle clock.

Claim-to-LANDED is not conflatable with filed-to-LANDED. A row filed 2026-12-14T08:53:12Z and landed 200.4 min later may have been claimed anywhere in between (the three-clock trap, `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14). Filed-to-commit is reported as the measured upper bound on claim-to-commit, because filed <= claimed <= landed; the filing-to-claim lag is bounded by one agent loop (`NAP_S = 60` s idle, up to one full row busy, `burst/supervisor.py:33`, verified this run) and is small next to the 20.6-200.4 min spread, so the banding holds and only the point values are bounds.

## Method

Row sets (all times UTC, recomputed this run from `git log --all --date=iso-strict`):

- **Wave-8 cohort (primary, n=8):** the 8 landing commits in 2026-12-14T12:13:12Z-12:13:38Z, one per seat, on git1, git3, git7, git11, git13, git14, git18, git29 - exactly the brief's 8 seats, with git1's landing commit `60f464aed8e5f6e214e92565ea6c70a49f26dced` matching the brief's sampled proof sha. Seat-first equals the full cohort: no seat has two commits in the window, so wave-8 has no double-landing inside the pass.
- **Wave-6 cohort (comparison, n=13):** the 2026-12-14T10:43:21Z-11:13:07Z burst, recomputed from its own commits and row ids in this same run. Its per-row values are identical, row for row, to the published table in `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14); the comparison is verified, not relayed.
- **Blocked-12 at this row's brief:** git1,2,10,13,14,16,19,21,24,27,40,42 - cited, never edited, and excluded from the cohort. A blocked row contributes no landing; counting one as a slow row would fabricate a cycle.

Time fields and their tiers (git4/git26/git29's mapping; git5 relabels commits as tier M, a divergence noted not copied):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time `%cI` to UTC. Committer offsets in this clone are -05:00, so an unconverted reading is 5 h wrong - the trap `studies/git4-claim-to-landed-wave-1214.md:39-40` (2026-12-14) carries.
- **Hub landing window (tier B):** the brief's 2026-12-14T12:15:54-12:16:44Z, 50 s wide, minute precision, quoted as a bracket.
- **Claim instant:** NIC in this clone. `burst/supervisor.py:102-106` keeps `by` and `note` from each event but drops `at` (verified this run), and no first-claim reducer exists, the debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14).
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4)` (exclusive method) on the values below, so the p25/p75 are reproducible from the published per-row table.

Bands:

- **Board age** = landing commit - filed stamp, in minutes; the measured upper bound on claim-to-landed. That is the same quantity a leader can read live at any instant as `now - filed`.
- **Filing batch:** rows grouped by their tier-D filing stamp minute. Wave-8 has 5 batches (08:53Z, 09:23Z, 10:07Z, 11:34Z, 11:52Z); wave-6 has 5 (08:24Z, 08:43Z, 08:53Z, 10:22Z, 10:33Z).
- **Cross-cohort bands:** filing-hour bands (the same clock minute in both cohorts) against filing-age bands (the same age band in both cohorts) - the test that decides which clock classifies.
- **No-land zone:** the widest empty interval of board age inside a cohort. "Slow" is read off each pass's own zone, never carried as a constant (`studies/git46-wave5-seat-latency-1214.md:105` rule 5, 2026-12-14).

## Results

### Per-row table (wave-8 cohort, n=8, board age = commit - filed, tier C/D)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | Filing batch |
|---|---|---|---|---:|---|
| git11 | t_261214115256a41dd3 | 11:52:56 | 12:13:30 (db60ced58) | 20.6 | 11:52Z |
| git29 | t_2612141134442eb045 | 11:34:44 | 12:13:38 (5cfa09141) | 38.9 | 11:34Z |
| git1 | t_261214113426eb9afa | 11:34:26 | 12:13:23 (60f464aed) | 39.0 | 11:34Z |
| git13 | t_2612141007305373a8 | 10:07:30 | 12:13:28 (e1ad3dbd5) | 126.0 | 10:07Z |
| git14 | t_261214100731572bf9 | 10:07:31 | 12:13:32 (746715460) | 126.0 | 10:07Z |
| git3 | t_2612140923199bca19 | 09:23:19 | 12:13:12 (30f901072) | 169.9 | 09:23Z |
| git7 | t_261214092333cb7725 | 09:23:33 | 12:13:36 (75fbe25cf) | 170.1 | 09:23Z |
| git18 | t_261214085312518613 | 08:53:12 | 12:13:34 (f7df01e64) | 200.4 | 08:53Z |

Commit window 26.0 s (12:13:12Z-12:13:38Z); filing window 2 h 59 min 44 s (08:53:12Z-11:52:56Z).

### Distribution (wave-8, n=8; and the recomputed wave-6, n=13)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wave-8 board age (upper bound on claim->landed) | 8 | 20.6 | 38.9 | 126.0 | 170.0 | 200.4 | 111.3 |
| Wave-6 board age (recomputed) | 13 | 20.9 | 24.9 | 111.1 | 130.3 | 169.1 | 89.5 |
| Pooled (both cohorts) | 21 | 20.6 | 25.1 | 111.1 | 159.1 | 200.4 | 97.8 |

The wave-8 median (126.0 min) falls in the empty 39.0-126.0 min interval and describes almost no actual row, exactly as wave-6's median (111.1 min) fell in its empty 25.2-111.0 min interval. Cohort medians are not usable numbers here; the band medians are.

### Filing batch sets the cycle to within a minute (all 10 batches, both cohorts)

| Cohort | Filing batch | n | Board ages (min) | Median (min) | Within-batch spread (min) |
|---|---|---:|---|---:|---:|
| Wave-8 | 11:52Z | 1 | 20.6 | 20.6 | 0.0 |
| Wave-8 | 11:34Z | 2 | 38.9, 39.0 | 38.9 | 0.1 |
| Wave-8 | 10:07Z | 2 | 126.0, 126.0 | 126.0 | 0.0 |
| Wave-8 | 09:23Z | 2 | 169.9, 170.1 | 170.0 | 0.2 |
| Wave-8 | 08:53Z | 1 | 200.4 | 200.4 | 0.0 |
| Wave-6 | 10:33Z | 4 | 24.6, 24.7, 25.1, 25.2 | 24.9 | 0.7 |
| Wave-6 | 10:22Z | 1 | 20.9 | 20.9 | 0.0 |
| Wave-6 | 08:53Z | 5 | 111.0-111.3 | 111.1 | 0.3 |
| Wave-6 | 08:43Z | 1 | 149.3 | 149.3 | 0.0 |
| Wave-6 | 08:24Z | 2 | 168.9, 169.1 | 169.0 | 0.2 |

Rates: 10 of 10 batches have a single-digit-second spread; 9 of 10 are <= 0.3 min and the widest (wave-6's 10:33Z, n=4) is 0.7 min, i.e. 43 s across four rows filed 6 s apart. Inside a cohort, filing batch determines board age to about a minute. Two pairs make it plain in wave-8: git13/git14, filed 1 s apart, landed 126.0/126.0 min; git1/git29, filed 18 s apart, landed 39.0/38.9 min.

### The no-land zone: same width, different position (per-cohort and pooled)

| Cohort | n | Fast band (min) | No-land zone (min) | Zone width (min) | Slow band (min) | Cut used |
|---|---:|---|---|---:|---|---|
| Wave-8 | 8 | 20.6-39.0 (n=3) | 39.0-126.0 | 87.0 | 126.0-200.4 (n=5) | zone edges |
| Wave-6 | 13 | 20.9-25.2 (n=5) | 25.2-111.0 | 85.8 | 111.0-169.1 (n=8) | zone edges |
| Pooled | 21 | 20.6-39.0 (n=8) | 39.0-111.0 | 72.0 | 111.0-200.4 (n=13) | 75 min mid-zone |

The 60-min cut git5 used to define slow (`studies/git5-claimed-to-land-cycle-time-wave6-1214.md:40`, 2026-12-14) also separates wave-8 perfectly, but it sits 21 min inside wave-6's zone and 66 min inside wave-8's; the pooled mid-zone 75.0 min is the cut with the widest margin on both (0 rows misclassified in either cohort, n=21). The zone *width* is nearly identical across the two cohorts (87.0 vs 85.8 min) while its *position* moves with the pass - so the cut must be re-read per pass, but the gap it sits in is a stable feature of the queue, not noise.

### Cross-cohort test: filing hour is unstable, filing age is stable (n=21)

| Clock class | Band | Wave-6 (n=13) | Wave-8 (n=8) | Verdict |
|---|---|---|---|---|
| Filing clock hour | 10:xx filings | 20.9-25.2 (n=5) | 126.0 (n=2) | 5.0x spread for the same hour |
| Filing clock hour | 08:53Z minute | 111.0-111.3 (n=5) | 200.4 (n=1) | 1.8x spread for the same minute |
| Board age at the pass | fast, <= 60 min | 20.9-25.2 (n=5) | 20.6-39.0 (n=3) | pooled 20.6-39.0 (n=8, median 24.9) |
| Board age at the pass | slow, > 60 min | 111.0-169.1 (n=8) | 126.0-200.4 (n=5) | pooled 111.0-200.4 (n=13, median 126.0) |

This is the deciding table. Rows filed inside the same clock hour land with a 5.0x difference across the two cohorts, so no filing-hour rule can classify; rows inside the same age band land in the same band in both cohorts, so board age does. Note-anchored (adding the bracket below) the same table holds: fast band 22.5-42.5 min, slow band 112.9-203.9 min, and the zone shifts by the same adder to 40.9-114.5 min, so no row moves across it.

### Commit-to-note lag, three anchors (bracket, tier B/C)

| Anchor | n | Lag (s) | Source |
|---|---:|---:|---|
| Wave-1 pair (06:57:52Z/06:57:55Z commits -> 06:59:50-53Z notes) | 2 | 115-121 | `studies/git4-claim-to-landed-wave-1214.md:42-46`, 2026-12-14 |
| 10:15Z single-pass batch | 4 | 139-181 | `studies/git46-wave5-seat-latency-1214.md:89`, 2026-12-14 |
| Wave-8 cohort (commits 12:13:12-12:13:38Z vs brief window 12:15:54-12:16:44Z) | 8 | 136-212 (162-186 if note order follows commit order) | this run, recomputed |

Union evidence: 115-212 s = 1.9-3.5 min. Wave-8's commit window is 26.0 s while its hub window is 50 s, so per-row note anchoring is impossible from the brief alone and no per-row note lag is claimed; every note-anchored number in this file is a bracket.

## Findings

F1. **Wave-8 is one 26-second pass, and it is the widest single pass on record.** 8 commits in 26.0 s absorbed a 179.8-min board-age spread (20.6-200.4 min). The comparable single-pass batch (`studies/git46-wave5-seat-latency-1214.md:89`, 2026-12-14) absorbed 26.9 min in 34 s, and wave-6's 148.2-min spread took three clusters and 29.8 min of commits. The pass absorbs whatever is READY; age does not choose the pass, which is git46's rejected rule 4 and is not revived here.

F2. **Inside a pass, filing batch sets the cycle to within about a minute.** 10 batches across both cohorts, spread 0.0-0.7 min, monotone in both cohorts (wave-8: 11:52Z 20.6 < 11:34Z 38.9-39.0 < 10:07Z 126.0 < 09:23Z 169.9-170.1 < 08:53Z 200.4 min). The two 1-second and 18-second pairs in wave-8 landed 126.0/126.0 and 39.0/38.9 min. Filing batch is the claim-time field available in-clone and is fixed at filing, so it is actionable before the pass closes.

F3. **The classifying clock is board age at the pass, not the filing clock hour.** The 10:xx hour is 20.9-25.2 min in wave-6 but 126.0 min in wave-8 (5.0x); the 08:53Z minute is 111.0-111.3 min in wave-6 but 200.4 in wave-8 (1.8x). The same age bands hold in both: fast 20.6-39.0 min pooled (n=8, median 24.9), slow 111.0-200.4 min pooled (n=13, median 126.0), with nothing between them.

F4. **The no-land zone is a stable width at a moving position.** 87.0 min in wave-8, 85.8 min in wave-6, 72.0 min pooled. The cut is therefore a per-pass reading, but the zone itself is a queue feature: a row inside it is not stuck.

F5. **Wave-6's decided constants do not survive wave-8.** git5's rule 1 said "do not re-route before 170 min". At 170 min, wave-8 still had 2/8 rows open (git7 170.1, git18 200.4) and both landed within 30.3 min more; at wave-6's observed max 169.1 min, wave-8 still had 3/8 open (37.5%). The threshold that held on both cohorts is 201 min (n=21, 0 rows open in either).

F6. **The claim leg stays NIC, and the probe bounds it from the other side.** `burst/supervisor.py:102-106` drops event `at`, so filed->commit is the upper bound. At this row's probe the brief records claimed31 / todo14 / blocked12 and zero-open git1,11,13,14,18,29, so 6 of the 8 wave-8 rows were their seat's only open row and none of the 8 sat in todo, claimed or blocked. For the 3 fast rows the bound is <= 39.0 min, which is tight where classification matters; for the 5 slow rows it is <= 200.4 min, which is loose - a slow row claimed 30 min before its pass would have a true cycle of 30 min inside a 200.4-min bound. The fast/slow *banding* survives that; the slow *point values* do not.

F7. **The fill size is the zero-open count, not the landing count.** The brief allocates 6 replacement studies (git1,11,13,14,18,29) for 8 landings, and those 6 seats are exactly its zero-open set; git3 and git7 appear in neither doubles nor zero-open because each still holds one other open row. Six of eight seats were emptied, so six seats were refilled (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10, for what "open" counts).

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the expected wait from the row's board age at the pass (landing commit minus the row's filed stamp), read the slow cut off that pass's own empty interval, and never carry a number from the previous wave. A row at board age inside the zone (39-111 min pooled) is not stuck: expect it at 111-200.4 min. Re-route only after the pass's hub window plus the observed commit-to-note lag closes with no landing, and only past the pass's own observed max.** | Pooled n=21: fast n=8 20.6-39.0 (median 24.9), slow n=13 111.0-200.4 (median 126.0), zone 72.0 min wide (wave-8 87.0, wave-6 85.8), 0 misclassified at the 75-min mid-zone. Filing batch sets the cycle to <= 0.7 min across all 10 batches. Wave-8's slow cut read off its own zone is 126.0-200.4 min, not wave-6's 60 min. |
| 2 | **Call a row slow only after the pass closes plus its lag: wait for the hub landing window and the 1.9-3.5 min commit-to-note lag, then one more pass interval, before re-routing. Age does not predict which pass a row enters.** | Wave-8: 8 commits in 26.0 s, hub window 12:15:54-12:16:44Z, lag 136-212 s cohort-wide; three lag anchors 115-121 / 139-181 / 136-212 s (n=2/4/8) union to 1.9-3.5 min. Wave-5's 34 s pass absorbed a 26.9-min age spread, so pass membership is not age-ordered (`studies/git46-wave5-seat-latency-1214.md:89`, 2026-12-14). |
| 3 | **Split the legs when reporting: quote filed->commit (measured, tier D/C) and commit->note separately as their own clocks, and label claim->landed a bound while claim instants are NIC. Never quote one point.** | Every number here is filed->commit. Bound tightness: fast rows <= 39.0 min (n=3), slow rows <= 200.4 min (n=5). Wave-8's hub window is 50 s against a 26.0 s commit window, so a per-row note stamp cannot be recovered from the brief. |
| 4 | **Keep the claim clock and the per-row note clock in the hub export: stop dropping event `at` in `notes_of`, and add a first-claim reducer beside the aging tools.** | `burst/supervisor.py:102-106` drops event `at` (verified this run). Existing debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited not re-claimed. Direct clocks would replace the <= 200.4-min slow bound with a point and the 136-212 s bracket with a per-row lag. |
| 5 (REJECTED) | **Classify by filing clock hour (git5's wave-6 batch rule carried over verbatim).** | 10:xx filings: 25.2 min (wave-6, n=5) vs 126.0 (wave-8, n=2) = 5.0x. 08:53Z minute: 111.3 (wave-6, n=5) vs 200.4 (wave-8, n=1) = 1.8x. Wave-8's 10:07Z batch would have been called fast and its 08:53Z row called ~111 min. Rejected on these numbers, not on taste. |
| 6 (REJECTED) | **Classify by seat identity, seat score, or a carried slow constant (170 min).** | Seat: the 1-s pair git13/git14 landed 126.0/126.0 and the 18-s pair git1/git29 landed 39.0/38.9, so seat adds nothing beyond the filing stamp; seat score is unmeasurable in-clone (git4's debt, cited). Constant: wave-8 had 2/8 rows open at 170 min (git7 170.1, git18 200.4) and 3/8 at 169.1; 201 min is the first threshold with 0 open rows in both cohorts. |

Winner: rule 1. It is the only rule that classifies this cohort on the one clock that is fixed at filing, measurable in-clone, and stable across two independently-filed waves (filing age n=21: two disjoint bands, 72.0-min gap, 5.0x disagreement when the same test is run on filing hour instead). Rules 2-4 sequence and instrument it; rules 5-6 are rejected on this cohort's own numbers.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next pass, the rows whose board age at their landing commit falls inside that pass's empty interval are still open at the mid-zone cut (75 min pooled) with no re-route issued inside the zone, and the first re-route issued past the zone lands only on rows whose board age exceeds that pass's observed max (here 200.4 min).

## Limits / unscanned scope (stated honestly)

- Claim instants are NIC in this clone; `burst/supervisor.py:102-106` `notes_of` drops event `at` (verified this run, lines 102-106), so every cycle here is filed->commit, an upper bound on claim->commit. For the 3 fast rows the bound is <= 39.0 min and the classification is unaffected; for the 5 slow rows the bound is <= 200.4 min and the true claim->commit could be far shorter. Only the banding, not the slow point values, survives the missing claim leg.
- Landing times are git commits, not LANDED notes. The commit-to-note lag is a bracket from three dated anchors (115-121 s n=2 outside this cohort; 139-181 s on the 10:15Z batch; 136-212 s cohort-wide on wave-8). Wave-8's hub window is 50 s against a 26.0 s commit window, so per-row note lags inside wave-8 are unscanned and every note-anchored value is a bracket.
- The wave-8 cohort is reconstructed from git (8 commits, one per seat) and matches the brief's 8 seats and sampled sha; it is labelled a reconstruction, not a hub join. No board export exists in this clone. A row claimed in the 12:13Z pass that landed later, or a seat whose row landed in the pass without a carrier commit here, would be invisible; non-git seats are unscanned.
- Two waves, one date (2026-12-14), n=8 and n=13. The zone widths (87.0 / 85.8 min), the 20.6-39.0 fast band and the 111.0-200.4 slow band are these two cohorts' observation; the pooled 72.0-min zone is the sum of two samples and must be re-read at each pass, not carried as a constant (F5).
- Board age is not pass membership. Wave-8's single 26.0 s pass absorbed a 179.8-min age spread, so no age rule predicts which pass a row enters; this study claims only the cycle length inside the pass a row actually entered. git46's rejected rule 4 (2026-12-14) is cited and not revived.
- The probe counts (claimed31 / todo14 / blocked12 / doubles git2,4,10,16,19,21,24,27,40,42 / zero-open git1,11,13,14,18,29, base 2026-12-14T12:14:06Z, scoped landed >= 1723) are the brief's own, quoted verbatim and never re-derived; "doubles" is the brief's word and is undefined in-clone (git26 lists it without defining it), so it is used only to state that git3 and git7 appear in neither list, not to count anything. Seat-level second rows belong to git26's batch-second-row survival and git1's double-landing facet and are not analysed here.
- Seat score is unmeasurable in-clone, the debt `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) carries; no score predictor is claimed. Score band as a latency cut was already reused-and-rejected (`git4:69-73`; `git5:131` rule 5, 2026-12-14) and is not re-banded here.
- Sibling overlap, bounded: claimed->land cycle time is owned per wave by git4 (2026-12-14T04:13Z, n=50), git5 (wave-6, n=13) and git46 (10:15Z batch, n=4); this file adds wave-8 (n=8) and the two-cohort clock test only. git13 owns claim->SEEN latency by score band, git18 owns seat claim age at probe, git22/git23 own zero-open seats, git26 owns READY->LAND speed, git1 owns double-landing rework, git21 owns blocked recovery; their landed numbers supersede the tier-B parts here when they land. Blocked-12 rows are cited as context only, never edited.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | Brief of row t_261214122039922eb7 (wave-8: 8 rows landed git 2026-12-14T12:15:54-12:16:44Z; seats git1,3,7,11,13,14,18,29; proofs PASS sampled git1 60f464aed8e5; probe claimed31/todo14/blocked12, doubles and zero-open lists; scoped landed >= 1723, 8 new since 2026-12-14T12:14:06Z BASE) | 2026-12-14 | tool | Cohort definition, hub window (tier B), probe state |
| 2 | `git log --all --date=iso-strict` committer times and row-id decoding for the 8 wave-8 rows (db60ced58, 5cfa09141, 60f464aed, e1ad3dbd5, 746715460, 30f901072, 75fbe25cf, f7df01e64) | 2026-12-14 | tool | Wave-8 landed-commit (tier C), filed (tier D), board ages |
| 3 | Same recomputation for the 13 wave-6 rows, matching `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` row for row | 2026-12-14 | tool | Comparison cohort, verified not relayed |
| 4 | Claim-to-landed wave study for the 04:13Z wave (three-clock trap, tier discipline, commit->note 115-121 s on n=2) - `studies/git4-claim-to-landed-wave-1214.md` | 2026-12-14 | method | Method, note-lag anchor, seat-score debt |
| 5 | Claimed-to-land cycle time wave6 (n=13, filing-batch winner, empty interval 25.2-111.0 min, re-route >= 170 min) - `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` | 2026-12-14 | method | Prior art this row extends, F5's rejected constant |
| 6 | Single-pass batch study (pass-plus-lag slow call, bound quoting, commit->LANDED 139-181 s) - `studies/git46-wave5-seat-latency-1214.md:86-89,105` | 2026-12-14 | method | Rules 2-3, rejected rule 4, second lag anchor |
| 7 | Claim-latency scoreband (claim instant NIC, `notes_of` drops event `at`, first-claim reducer debt) - `studies/git13-claim-latency-scoreband-1214.md:38,86,95` | 2026-12-14 | method | Instrumentation rule 4, claim-leg limit |
| 8 | Zero-open seat detector ("open" = todo+claimed+running) - `studies/git22-zero-open-seat-detector-1210.md:25` | 2026-12-10 | tool | F7, what the probe's zero-open list counts |
| 9 | Supervisor claim loop and note reader - `burst/supervisor.py:33,102-106` (this repo, verified this run: `NAP_S = 60`, `notes_of` keeps `by`/`note`, drops `at`) | 2026-12-14 | tool | Claim-lag bound, notes_of debt verified in-clone |
| 10 | Filing-claim latency study (three-clock split, censoring discipline) - `studies/filing-claim-latency-1210.md`, via `studies/git4-claim-to-landed-wave-1214.md:25-28` | 2026-12-11 | method | Filed->landed is not claim->landed |

In-threshold tally: 10 dated sources, all 2026-12-10 to 2026-12-14, every one inside the 60-day tool threshold at the 2026-12-14 reference date; no source outside 60 days is relied on for any number.

## CHECK

Brief CHECK: `test -f studies/git11-claimed-to-land-cycle-time-wave8-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-claimed-to-land-cycle-time-wave8-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git11-claimed-to-land-cycle-time-wave8-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` added (the pre-existing harness `opencode.json` edit is restored and never committed).

## FILES

studies/git11-claimed-to-land-cycle-time-wave8-1214.md (new, this file only)