# SL-GOAL study: git6 claimed-to-land cycle time wave56b — 24 rows in a 51-second pass absorbed a 129.88-minute spread, median filed->commit 62.80 min (train n=24) and 62.70 min on the landed-23, widest empty interval 74.88 min above a singleton (fill24 cycle477)

Slug: `git6-claimed-to-land-cycle-time-wave56b-1214` · Seat: git6 · Row: `t_26121502274722b968` (SL-GOAL fill24 cycle477; filed 2026-12-15T02:27:47Z by row-id decode, tier D)

Study date: 2026-12-15.

FILES: studies/git6-claimed-to-land-cycle-time-wave56b-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, measured 2026-12-15, `git status --porcelain` = ` M opencode.json`). It is not row work, is never staged or committed by this row, and is committed by explicit path only (same handling as `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:9`, 2026-12-15).

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout 2026-12-15: `ls tools/` holds only `study_freshness_check.py`, so the door path does not exist here, per in-tree precedent (`studies/git22-claimed-to-land-cycle-time-wave55-1214.md:10-12`, 2026-12-15). The note ships inside the deliverable; no door pass is claimed, and no separate gates file is created because the brief allows only this one new study file.

- **ASKS:** one dated-source study answering the fill24-cycle477 git6 allocation: claimed->land cycle time on the wave-56 second cohort — the seats emptied when 23 rows landed git at hub 2026-12-15T02:17:27-02:18:24Z (proofs PASS) plus git1 routing-out (seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 landed; git1 routing-out; probe claimed27/todo0/blocked15). **Operational b-slice, fixed here:** following this facet's wave-51b precedent (`studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:15,64`, 2026-12-15), the b cohort is the zero-open-at-probe slice of the landing cohort; this brief names all 24 seats (23 landed + git1) zero-open, so the slice is 24/24 = 100% of the emptied cohort, with the brief's landed-23 (minus git1 routing-out) priced as a named sensitivity, not hidden. DECIDED: primary = the in-clone dated train n=24 (every seat carries a train commit, tier M); sensitivity = landed subset n=23. The sibling git5 `claimed-to-land-cycle-time-wave56` owns the first-cohort read of the same event (in flight; no wave-56 claimed-to-land file in this clone at scan, measured 2026-12-15: `studies/ | grep -c wave56` = 0); this file is gap-only against it and against git7 wave56c / git11 wave56d — cited, never duplicated. Deliverable is this one new file; no engine/bot code, no other study touched.
- **BEST:** reuse-after-audit. This seat's house form owns the board-age clock, the A-E bins (A<20, B 20–60, C 60–120, D 120–200, E>=200 min), filing-minute batches, widest-empty-interval reads and the carried-constant test (`studies/git6-claimed-to-land-cycle-time-wave50-1214.md`, 2026-12-15; `studies/git22-claimed-to-land-cycle-time-wave55-1214.md`, 2026-12-15). Claim-at-NIC and the `-05:00` offset trap are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15). Gap owned here: no wave-56 claimed-to-land distribution exists in-clone at scan; this file prices the mixed-age backlog pass (six filing batches, 2026-12-14T23:12Z through 2026-12-15T01:22Z, landing in one 51 s train), the landed-23 median flip against git1's routing-out commit (62.80 -> 62.70 min, vs wave-51b's 32.72 -> 83.22 min flip, `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:1`, 2026-12-15), and this seat's own-row series extended to a fourth observation (wave-56 age 72.65 min vs 275.68 / 242.20 / 142.55 in waves 25/41/50, `studies/git6-claimed-to-land-cycle-time-wave50-1214.md:107-113`, 2026-12-15).
- **DATA:** measured 2026-12-15 in this checkout, stdlib `datetime`/`statistics` only, no network. HEAD is `59f18ce` (committer 2026-12-15T02:39:30Z); the 24 wave-56 carrier commits are the contiguous segment `9a85163^..ce798d3` excluding the intervening non-cohort git10 commit `9d9d063` (2026-12-15T02:14:38Z, SL-A subject, seat not in the brief list), 2026-12-15T02:14:40–02:15:31Z, 51 s span, exactly the brief's 24 seats, one per seat, each subject carrying its row id, author==committer 24/24 (tier M via `git log --first-parent`, re-measured this run). Filing times are tier-D row-id decodes; landed times are tier-C committer times converted from -05:00 to UTC. Hub facts (window 02:17:27-02:18:24Z, 23 landed + git1 routing-out, proofs PASS, claimed27/todo0/blocked15, doubles git2,3,10,14,16,21,24,27, scoped landed >=1983 with 23 new since 2026-12-15T02:17:25Z, blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals) are brief-stated (tier B). Claim instants and per-row hub seconds are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore:8` keeps `.superleader/` out of the repo), so filed->commit is the measured upper bound on claim->commit, labelled as such.
- **PLAN:** (1) stand-down, confirm slug free and brief CHECK red on the absent file; (2) fix the wave-56b cohort from the brief, DECIDED primary n=24 train / sensitivity n=23 landed; (3) decode filings, compute filed->commit per row; (4) band by A-E bins and <1h/1–4h/>4h, filing minute, empty intervals; (5) filing-batch decomposition and filed-vs-commit rank test; (6) carried-constant test (60/75/170/201); (7) commit->hub bracket from the brief window; (8) own-seat series extension; (9) ranked recipe with deciding numbers; (10) checker sub-agent runs the brief CHECK + freshness + full suite; commit only this file by explicit path.
- **DONE-10/10:** file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads/gaps), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-15); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; `git status --porcelain` shows only this file added (pre-existing harness `opencode.json` edit never staged); full suite green with pass count on the RESULT line.

Stand-down: `studies/git6-claimed-to-land-cycle-time-wave56b-1214.md` did not exist before this round (measured 2026-12-15, `ls` = No such file; brief CHECK red on the absent file that run), so no wave-56b claimed-to-land predecessor exists in this clone to duplicate. This seat's prior claimed-to-land files own waves 25/26/41/50 only (`studies/git6-claimed-to-land-cycle-time-wave50-1214.md:105-113`, 2026-12-15).

## Question

The brief records that at hub 2026-12-15T02:17:27–02:18:24Z twenty-four seats were emptied — 23 rows landed git (proofs PASS) plus git1 routing-out — triggering this fill24 cycle477 refill; at probe the board read claimed27/todo0/blocked15. **Claim-to-landed** = claimed -> LANDED, the true cycle. Claim instants are hub-side and NIC in this clone, so this study measures **filed->commit** (tier D -> tier C), the measured upper bound on claim->commit, and reports its distribution — not one mean. **What did the wave-56b rows' cycles actually measure (n + medians/rates, on the full train and on the landed subset), which clock classifies a wave row's cycle without being re-read at every wave, and what rule should a lead apply at the next pass?**

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:4`, read 2026-12-15.

This study serves that goal through the cycle-time rule: a lead who prices a wave row's wait from the wrong clock (filing hour, a carried constant, seat identity, or the wrong subset's median) mis-states the wait and mis-routes rows the next pass would have landed.

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git22-claimed-to-land-cycle-time-wave55-1214.md:103-115,117-129` (git22, 2026-12-15) — nearest wave: n=8 in one filing batch, median 21.38 min, spread 0.27 min, widest gap 0.12 min, four carried constants firing 0/8. This wave is the opposite shape (six filing batches, spread 129.88 min), which is why the filing-batch read, not the single-batch bound, is this file's deciding test.
2. `studies/git6-claimed-to-land-cycle-time-wave50-1214.md:105-124` (git6, 2026-12-15) — this seat's template and own-row series: waves 25/41/50 ages 275.68 / 242.20 / 142.55 min, "earliest filing, maximum age, in an age-blind pass" (n=2 multi-row passes). Extended here to n=4 observations.
3. `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:15,62-65` (git12, 2026-12-15) — the b-slice definition (zero-open-at-probe slice; primary train / landed sensitivity) and the median-flip precedent (32.72 -> 83.22 min when git11, git28 routing-out are removed). This file prices the same flip for wave-56 (62.80 -> 62.70 min).
4. `studies/git22-claimed-to-land-cycle-time-wave50b-1214.md` (git22, 2026-12-15) — comparison cohort quoted below (n=10, median 91.42 min), via the wave-55 comparison table.
5. `studies/git4-claim-to-landed-wave-1214.md` (git4, 2026-12-14) — three-clock split; -05:00 committer-offset trap (5 h if unconverted).
6. `burst/supervisor.py:32-34,93-94,102-106` (re-read 2026-12-15) — `IDLE_S=20*60`, `AGENT_S=60*60`; claim POST stamps nothing; `notes_of` keeps only `{by, note}` and drops event `at`.
7. `tools/study_freshness_check.py` (read 2026-12-15) — dated-source age classes: tool/data sources within 60 days, method sources within 2 years of the reference date.

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore:8` excludes `.superleader/` (verified this run) |
| E2 | Wave-56 refill trigger: hub landed window 2026-12-15T02:17:27-02:18:24Z, 23 rows landed git (proofs PASS) plus git1 routing-out, zero-open seats git1,2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; at probe claimed27/todo0/blocked15; doubles git2,3,10,14,16,21,24,27; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z); blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals | brief of row `t_26121502274722b968` (fill24 cycle477, 2026-12-15), tier B |
| E3 | The 24 wave-56 carrier commits: the contiguous first-parent segment `9a85163^..ce798d3` (seats below), 2026-12-15T02:14:40Z (`9a85163`, git1) … 02:15:31Z (`ce798d3`, git9) — 51 s span, one per brief seat; author==committer 24/24; each commit subject carries its row id. The git10 commit `9d9d063` at 02:14:38Z sits 2 s before the segment open but its seat is not in the brief list, so the segment is seat-matched, not time-matched | `git log --first-parent 9a85163^..ce798d3`, measured 2026-12-15 in-clone, tier C/M |
| E4 | Row-id filing decodes (tier D): earliest git2 2026-12-14T23:12:36Z, latest git39 2026-12-15T01:22:22Z (full per-row stamps in Results) | row-id decode (first 12 digits YYMMDDHHMMSS UTC), measured 2026-12-15 |
| E5 | Per-row filed->commit deltas (this run, tier D->C): range 52.57 min (git32, 3154 s) to 182.45 min (git2, 10947 s); median 62.80 min at n=24; median 62.70 min at n=23 | derived this run from E3+E4 |
| E6 | Hub LANDED window is tier B only (02:17:27-02:18:24Z, 57 s); per-row hub instants are NIC. Commit->hub bracket (any-pairing): [116, 224] s (window start minus last commit = 116 s; window end minus first commit = 224 s) | brief (E2) + tier-C train (E3), derived this run |
| E7 | Neighbour trains validate the identification and cadence: the preceding first-parent train is wave-53's 8 commits closing 2026-12-15T01:59:00Z (`871754b`), 940 s before this train opens; the next train is wave-55's 8 commits at 2026-12-15T02:31:03-02:31:25Z (`65ad0f6`…`64c3f6b`) | `git log --first-parent HEAD` chain + `studies/git22-claimed-to-land-cycle-time-wave55-1214.md:88-101` (2026-12-15), tier C/M |
| E8 | This row's own filing stamp is 2026-12-15T02:27:47Z (tier D decode of `t_26121502274722b968`) — 563 s after the hub window end (02:18:24Z) and 736 s after the train close (02:15:31Z); sibling refill row ids are not seat-mapped in the files scanned here, so their legs are unscanned, not NIC-claimed | row-id decode + E2/E3, measured 2026-12-15 |

## Method

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub-stated, NIC = not in clone):

- **Wave identity (tier B+M, DECIDED in STUDY note):** the brief's 24 zero-open seats matched seat-first against first-parent commits gives exactly one segment: `9a85163^..ce798d3`, 24 commits, 2026-12-15T02:14:40-02:15:31Z, seats exactly the brief list (E3). The brief counts 23 hub-landed flips plus git1 routing-out, yet git1 carries a train commit in-clone (`9a85163`, train-open commit) — the same discrepancy priced by `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:62` (2026-12-15). DECIDED: primary = dated train n=24; sensitivity = landed subset n=23 (train minus git1). No cohort number is quoted without its subset.
- **Wave-56b slice (this study):** the zero-open-at-probe seats of the wave-56 cohort (STUDY note, ASKS). At this row's probe that set is all 24 emptied seats (E2), so slice n = 24/24 = 100%; the landed-23 sensitivity removes git1 (routing-out per brief) and no one else. Sibling git5 owns the first-cohort read of the same train (in flight); if its numbers later differ from this file's on the same method, that is a falsifier (recipe, below), not a silent overwrite.
- **Comparison cohorts (cited, not duplicated):** wave-55 (n=8, median 21.38 min, spread 0.27 min, `studies/git22-claimed-to-land-cycle-time-wave55-1214.md:107`, 2026-12-15); wave-53 (n=8, median 26.52 min, ibid `:108`); wave-50b (n=10, median 91.42 min, spread 105.85 min, ibid `:109`); wave-51b (n=25, median 32.72 min train / 83.22 min landed-23, `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:1`, 2026-12-15). Their per-row values are quoted from their own studies, never re-pooled with wave-56.
- **Replacement rows (outside the cohort):** the fill24-cycle477 rows, one per emptied seat (24 rows; this row at 2026-12-15T02:27:47Z, E8). They are the fill this cycle produced, not observations; their ages are not measurable in-clone at scan and are not reported.
- **Blocked-15 at probe (cited, never edited):** seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E2, HELP originals, study only) — seven of them (git1,2,9,34) also appear in this cohort's train; quoted as-is from the brief, never marked as HELP-originals on cohort rows here.

Time fields and their tiers (fixed before results, per prior-work items 1, 3 and 5):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second.
- **Landed-commit (tier C):** git committer time converted to UTC. Offsets here are -05:00, so an unconverted reading is 5 h wrong. Author==committer on 24/24 segment commits, so the stamp is the lander's squash time on this train (E3).
- **Hub landing instant (tier B):** window only, 2026-12-15T02:17:27-02:18:24Z (E6); per-row hub instants are NIC. Never pooled with the git clock; the commit->hub leg is quoted only as the [116, 224] s any-pairing bracket.
- **Claim instant:** NIC in this clone (E1); filed->commit is reported as the measured upper bound on claim->commit, labelled as such.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')`, the wave-44/wave-49b/wave-50b/wave-55 method, reproducible from the per-row table below. Rank correlation is Spearman on raw filing/commit stamps.

Bands, fixed before results:

- **Board age** = landing commit - filed stamp, minutes; the measured upper bound on claim->landed.
- **House bins (wave-44 form):** A <20, B 20–60, C 60–120, D 120–200, E >=200 min. Fast/slow cut 60 min; fast = <=60 min.
- **Filing-age bands (quoted beside the bins):** <1 h / 1–4 h / >4 h.
- **Filing batch:** rows grouped by tier-D filing minute.
- **Empty intervals:** gaps between successive sorted board ages; the widest is this pass's no-land zone, re-read per wave, never carried. A zone is adoptable as a re-read cut only after a second pass confirms an edge with >=2 fast rows (wave-44 rule, prior-work item 1).
- **Carried constants:** every re-route number a prior wave published (60, 75, 170, 201 min), each tested against this cohort's own ages with the early-fire margin it would have opened.

## Results

### Per-row table (wave-56 train, n=24, commit order; tiers D/C)

| Seat | Row id | Filed (tier D) | Commit (tier C, 2026-12-15) | Filed->commit |
|---|---|---|---|---:|
| git1 | `t_261215003715cd81f6` | 2026-12-15T00:37:15Z | `9a85163` 02:14:40Z | 97.42 min (5845 s) |
| git46 | `t_2612150112439dd9c1` | 2026-12-15T01:12:43Z | `4010aa8` 02:14:42Z | 61.98 min (3719 s) |
| git8 | `t_261215003716fb0e08` | 2026-12-15T00:37:16Z | `29421a9` 02:14:45Z | 97.48 min (5849 s) |
| git32 | `t_2612150122149719c5` | 2026-12-15T01:22:14Z | `05c4634` 02:14:48Z | 52.57 min (3154 s) |
| git6 | `t_261215010211fb2730` | 2026-12-15T01:02:11Z | `460d516` 02:14:50Z | 72.65 min (4359 s) |
| git7 | `t_2612150027224ba0fa` | 2026-12-15T00:27:22Z | `7dba075` 02:14:52Z | 107.50 min (6450 s) |
| git5 | `t_261215002720fc87e8` | 2026-12-15T00:27:20Z | `dc3de47` 02:14:54Z | 107.57 min (6454 s) |
| git4 | `t_2612150102099822e6` | 2026-12-15T01:02:09Z | `e0aa315` 02:14:56Z | 72.78 min (4367 s) |
| git43 | `t_2612150112367097f5` | 2026-12-15T01:12:36Z | `326e4d6` 02:14:59Z | 62.38 min (3743 s) |
| git47 | `t_26121501124449e1f2` | 2026-12-15T01:12:44Z | `a2c8a63` 02:15:02Z | 62.30 min (3738 s) |
| git2 | `t_2612142312368eee68` | 2026-12-14T23:12:36Z | `bd9a647` 02:15:03Z | 182.45 min (10947 s) |
| git20 | `t_26121501122331a64e` | 2026-12-15T01:12:23Z | `7f1d69f` 02:15:05Z | 62.70 min (3762 s) |
| git40 | `t_261215011231f6c1c9` | 2026-12-15T01:12:31Z | `4abf70c` 02:15:07Z | 62.60 min (3756 s) |
| git35 | `t_261215012215674ce8` | 2026-12-15T01:22:15Z | `68a254f` 02:15:09Z | 52.90 min (3174 s) |
| git49 | `t_261215011247bde635` | 2026-12-15T01:12:47Z | `1a15c1c` 02:15:11Z | 62.40 min (3744 s) |
| git13 | `t_2612150112124574de` | 2026-12-15T01:12:12Z | `6cbb055` 02:15:13Z | 63.02 min (3781 s) |
| git42 | `t_261215011235a2ea5b` | 2026-12-15T01:12:35Z | `9f69969` 02:15:15Z | 62.67 min (3760 s) |
| git45 | `t_261215011240ac4eee` | 2026-12-15T01:12:40Z | `0a17080` 02:15:17Z | 62.62 min (3757 s) |
| git11 | `t_2612150112091e0a09` | 2026-12-15T01:12:09Z | `5859d38` 02:15:19Z | 63.17 min (3790 s) |
| git34 | `t_261215011229ac76a0` | 2026-12-15T01:12:29Z | `10a7d3c` 02:15:23Z | 62.90 min (3774 s) |
| git50 | `t_2612150112499fecbc` | 2026-12-15T01:12:49Z | `df59957` 02:15:25Z | 62.60 min (3756 s) |
| git19 | `t_261215011221c28558` | 2026-12-15T01:12:21Z | `8a14fd3` 02:15:26Z | 63.08 min (3785 s) |
| git39 | `t_261215012222f2b77f` | 2026-12-15T01:22:22Z | `6b65fd6` 02:15:28Z | 53.10 min (3186 s) |
| git9 | `t_26121501120705b2d7` | 2026-12-15T01:12:07Z | `ce798d3` 02:15:31Z | 63.40 min (3804 s) |

Sorted ages (min): 52.57, 52.90, 53.10, 61.98, 62.30, 62.38, 62.40, 62.60, 62.60, 62.62, 62.67, 62.70, 62.90, 63.02, 63.08, 63.17, 63.40, 72.65, 72.78, 97.42, 97.48, 107.50, 107.57, 182.45.

### Distribution (wave-56, both subsets; labelled)

| Subset | n | Min | p25 | Median | p75 | Max | Mean | Spread | Fast (<=60) | Bands A/B/C/D/E |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **Train (primary, this run)** | **24** | **52.57** | **62.39** | **62.80** | **72.75** | **182.45** | **73.93** | **129.88** | **3/24 (12.5%)** | **0/3/20/1/0** |
| Landed-23 (sensitivity) | 23 | 52.57 | 62.38 | 62.70 | 72.65 | 182.45 | 72.91 | 129.88 | 3/23 (13.0%) | 0/3/19/1/0 |

Rates: <1 h 3/24 (12.5%) train / 3/23 (13.0%) landed; 1–4 h 21/24 (87.5%) / 20/23 (87.0%); >4 h 0/24 / 0/23. The routing-out removal moves the median by only **0.10 min** (62.80 -> 62.70): git1's age (97.42 min) sits above the median inside a dense 62–63 min cluster (14 of 24 rows inside 61.98–63.40 min), so removing it shifts the median one sorted position — the opposite of wave-51b's 50.50 min flip, where the removed pair sat at the fresh edge (`studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:1`, 2026-12-15). The subset choice is therefore not load-bearing for wave-56's median, and is reported anyway by the DECIDED convention. Filed->hub (tier B interval, landed-23): median bracketed [64.63, 66.43] min (62.70 + [116, 224] s); the batch structure below is unchanged under either edge.

### Filing batch sets the cycle — six batches, age-blind pass (n=24)

| Filing batch (tier D) | n | Seats | Ages (min) | Median (min) | Within-batch spread |
|---|---|---:|---|---:|---:|
| 2026-12-14T23:12Z | 1 | git2 | 182.45 | 182.45 | — |
| 2026-12-15T00:27Z | 2 | git7, git5 | 107.50–107.57 | 107.53 | 0.07 min (4 s) |
| 2026-12-15T00:37Z | 2 | git1, git8 | 97.42–97.48 | 97.45 | 0.06 min (4 s) |
| 2026-12-15T01:02Z | 2 | git6, git4 | 72.65–72.78 | 72.72 | 0.13 min (8 s) |
| 2026-12-15T01:12Z | 14 | git46, git43, git47, git20, git40, git49, git13, git42, git45, git11, git34, git50, git19, git9 | 61.98–63.40 | 62.64 | 1.42 min (85 s) |
| 2026-12-15T01:22Z | 3 | git32, git35, git39 | 52.57–53.10 | 52.90 | 0.53 min (32 s) |

Board age here is, to the second, pass time minus filing-batch time: every batch's internal spread (<=85 s) is bounded by the 51 s commit train plus the <=42 s filing span inside the batch, while adjacent batch medians differ by 9.74, 10.08, 24.73, 10.08 and 74.92 min. Spearman filed-vs-age rho = **-0.967** (earlier filed, older age, near-perfectly; the residual is within-batch commit order), while filed-vs-commit rho = **+0.330** (commit order is not monotone in filing time: the train opens with the 00:37 batch, interleaves 01:12 rows from the second commit, and closes on an 01:12 row). The pass is therefore age-blind at train scale and filing-batch-determined at cohort scale — the wave-55 single-batch result (`studies/git22-claimed-to-land-cycle-time-wave55-1214.md:117-129`, 2026-12-15) generalised: with one batch the spread collapses to 0.27 min; with six batches the spread is the batch span (129.88 min), not seat behaviour.

### Empty intervals: widest zone is a singleton edge — not adoptable (n=24)

Sorted-age gaps, largest first: **74.88 min** (107.57 -> 182.45; git5 -> git2), 24.63 (72.78 -> 97.42; git4 -> git1), 10.02 (97.48 -> 107.50; git8 -> git7), 9.25 (63.40 -> 72.65; git9 -> git6), 8.88 (53.10 -> 61.98; git39 -> git46), then <=0.33 min inside the 01:12 batch. The widest gap is the batch gap between the 00:27 batch and the lone 23:12 leftover (git2, a wave-44 filing `t_2612142312368eee68`): above it sits exactly **1 row**, so by the wave-44 rule (adoptable only on a second pass with >=2 fast rows on the edge, prior-work item 1) this zone is a re-read marker for the singleton, never a slow cut. The second gap (24.63 min, between the 01:02 and 00:37 batches) has 5 rows above it — but those 5 are two whole filing batches (00:37 + 00:27), so the cut would re-classify by filing hour, the clock wave-55 and wave-50b already falsified.

### Carried-constant test (four numbers, tested on this cohort's own ages)

| Constant (min) | Train n=24 firing (>=) | Landed n=23 firing | What it would call slow here |
|---|---:|---:|---|
| 60 | 21/24 (87.5%) | 20/23 (87.0%) | everything except the 01:22 batch — the cohort median itself (62.80) sits above it |
| 75 | 5/24 (20.8%) | 4/23 (17.4%) | the 00:37 + 00:27 batches (and git2) — a filing-hour cut in disguise |
| 170 | 1/24 (4.2%) | 1/23 (4.3%) | git2 alone (182.45) — the singleton, 12.45 min past the line |
| 201 | 0/24 (0.0%) | 0/23 (0.0%) | nobody — silent on a cohort whose max is 182.45 |

No carried constant separates this pass's batches: 60 fires on the median row, 75 reproduces the filing-batch boundary it should replace, 170 isolates a singleton, 201 never fires. A lead re-routing at any of the four mis-prices 20.8–100% of this cohort.

### Own-seat series: git6's cohort row across waves 25/41/50/56 (n=4 observations)

| Wave (dated) | Cohort n | Git6 row id | Filed (tier D) | Landed commit (tier C) | Git6 age (min) | Cohort median (min) | Excess over median (min) |
|---|---|---|---|---:|---:|---:|
| Wave-25 (`studies/git6-...wave25-1214.md:57`, 2026-12-14) | 1 | `t_261214122253aaa8c1` | 2026-12-14T12:22:53Z | 2026-12-14T16:58:34Z `f1e3b3c` | 275.68 | 275.68 | 0.00 |
| Wave-41 (`studies/git6-...wave41-1214.md:89,97`, 2026-12-14) | 3 | `t_261214181136b61a3e` | 2026-12-14T18:11:36Z | 2026-12-14T22:13:48Z `2f05501` | 242.20 | 152.10 | +90.10 |
| Wave-50 (`studies/git6-...wave50-1214.md:107-113`, 2026-12-15) | 10 | `t_261214222143426246` | 2026-12-14T22:21:43Z | 2026-12-15T00:44:16Z `34dee8a` | 142.55 | 91.42 | +51.13 |
| **Wave-56 (this run)** | **24** | **`t_261215010211fb2730`** | **2026-12-15T01:02:11Z** | **2026-12-15T02:14:50Z `460d516`** | **72.65** | **62.80** | **+9.85** |

Own-row deltas: 275.68 -> 242.20 = -33.48 min; 242.20 -> 142.55 = -99.65 min; 142.55 -> 72.65 = **-69.90 min** (-49.0%). The wave-50 file's mechanism — earliest filing in an age-blind pass holds the maximum (`studies/git6-claimed-to-land-cycle-time-wave50-1214.md:113`, 2026-12-15) — does not fire this time: git6's wave-56 row filed in the 01:02 batch, third-youngest of six batches, and lands 18th-youngest of 24 (7th-oldest), excess over median shrunk to +9.85 min from +51.13. The series therefore tracks *which filing batch the seat's row happened to land in*, not a seat effect: four observations, four different batches (12:22, 18:11, 22:21, 01:02), cohort medians falling 275.68 -> 152.10 -> 91.42 -> 62.80 over the same span. Carried constants on the own row only: 60 fires in 4/4 waves; 75 fires in 3/4, newly silent this wave (72.65 < 75); 170 and 201 have been silent since wave-50. The own-seat verdict flips again without any seat behaviour changing.

### Refill leg and the bound

| Measure | n | Median / value | Range | Status |
|---|---:|---|---|---|
| Filed->commit (upper bound on claim->commit), train | 24 | 62.80 min | 52.57–182.45 min | Measurable (tier M+D) |
| Filed->commit, landed-23 sensitivity | 23 | 62.70 min | 52.57–182.45 min | Measurable (tier M+D) |
| Filed->hub LANDED, landed-23 | 23 | bracket [64.63, 66.43] min | per-row NIC | Tier B window only (E6) |
| Claim->commit / claim->LANDED (true cycle) | 0 | — | — | NIC: claim instants dropped (`burst/supervisor.py:102-106`) |
| Refill lag, this row (hub window end -> filed) | 1 | 563 s | — | Tier B+D (E8); sibling refill legs unscanned |

The refill lag (563 s from hub window end 2026-12-15T02:18:24Z to this row's filing 02:27:47Z; 736 s from train close) sits in the same band as wave-55's 492 s (`studies/git22-claimed-to-land-cycle-time-wave55-1214.md:152-156`, 2026-12-15) and wave-51's 535 s for git12 (`studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:56`, 2026-12-15) — an n=3 refill-lag series, each leg tier B+D, none of them a claim->land cycle. The true claimed->LANDED cycle remains a bound, not a point: filed->commit overstates it by the filing-to-claim lag on every row.

## Findings

- **F1 (headline distribution).** Wave-56 train n=24: min 52.57, p25 62.39, **median 62.80**, p75 72.75, max 182.45 min, mean 73.93, spread 129.88, fast 3/24 (12.5%), bands 0/3/20/1/0; landed-23 median 62.70. Against wave-55 (median 21.38, fast 100%) this pass is +41.42 min at the median with the fast share collapsed to 12.5% — because this pass landed six filing batches, not one.
- **F2 (subset flip is negligible here).** Removing the routing-out git1 moves the median 62.80 -> 62.70 min (-0.10), vs wave-51b's +50.50 min flip. Whether a routing-out row sits in the dense centre or at the fresh edge decides the flip; the DECIDED train/landed pair must still be quoted, but no wave-56 conclusion depends on it.
- **F3 (filing batch is the clock).** Within-batch spreads <=1.42 min against between-batch median steps of 9.74–74.92 min; Spearman filed-age rho=-0.967 vs filed-commit rho=+0.330. Age = pass time - filing batch time, to the second. Seat identity predicts nothing (the 01:12 batch spans 14 seats inside 85 s).
- **F4 (widest zone is a singleton).** Widest empty interval 74.88 min isolates git2 alone (n=1 above); not adoptable as a slow cut under the wave-44 two-fast-rows rule. Second gap (24.63 min) is a filing-batch boundary, not a cycle boundary.
- **F5 (carried constants all mis-fire).** 60 fires 21/24 (above the median row), 75 fires 5/24 (= the two oldest batches), 170 fires 1/24 (the singleton), 201 fires 0/24. None separates a cycle class in this cohort.
- **F6 (own-seat series is batch position, not seat pace).** Git6's cohort-row ages 275.68 -> 242.20 -> 142.55 -> 72.65 min track the filing batch each wave's row landed in (excess over median +90.10 -> +51.13 -> +9.85); the wave-50 "earliest filing holds the maximum" mechanism did not fire in wave-56 (git6 filed in the third-youngest batch, landed 18th-youngest of 24).

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

1. **WINNER — size the wait from the pass's own filing batches, read at pass time.** At any landing pass, decompose board ages by tier-D filing minute before quoting a median: if within-batch spread is <= ~2 min and between-batch steps dominate (here <=1.42 vs 9.74–74.92 min, rho=-0.967), report one median *per batch* and the batch span as the spread — a single cohort median (62.80) describes no actual row batch except the 01:12 cluster it happens to sit in. Deciding numbers: F1, F3. This is the wave-55 single-batch rule ("spread bounded by construction") with the batch count as the variable.
2. **Split the legs and label the bound.** Quote filed->commit as the measured upper bound on claim->commit, the [116, 224] s commit->hub bracket as an interval, and claim->LANDED as NIC until the claim clock is instrumented. Deciding numbers: E1, E6, bound table.
3. **Read each pass's own gaps; adopt a zone only with >=2 rows past the edge on a second pass.** Wave-56's widest gap (74.88 min) has n=1 above it (git2) — mark the singleton, never cut there. Deciding numbers: F4.
4. **Keep the claim clock (stop dropping `at` in `notes_of`).** Every wave since wave-48 has reported the same bound instead of the cycle (`burst/supervisor.py:102-106`, re-read 2026-12-15); one-line fix, owned by the supervisor code, not by any study. Deciding numbers: E1, bound table (claim->commit n=0 in every cohort).
5. **REJECTED — classify by filing clock hour, seat identity, or any carried constant (60/75/170/201).** Filing hour is the batch structure itself (F3); seat predicts nothing inside a batch (14 seats, 85 s); constants fire 21/24, 5/24, 1/24, 0/24 with no batch meaning (F5). Deciding numbers: F3, F5, F6.

### Measurable check (falsifier for the next wave)

At the next landing pass (wave-57+), recompute filed->commit per row from tier D/C and test: (a) git5's wave-56 first-cohort file, when it lands, reproduces this train's per-row ages to the second on the same method — any mismatch falsifies one of the two day-clocks; (b) within-filing-batch spread stays <=2 min while between-batch steps exceed it — a batch with spread >5 min falsifies F3's pass-time-minus-batch identity; (c) the landed-subset median flip stays <1 min when the routing-out row's age sits inside the cohort's densest 5-min window — a flip >=10 min falsifies F2's centre-density mechanism.

## Limits / unscanned scope (stated honestly)

- **Claim instants NIC:** every cycle here is filed->commit, an upper bound on claim->commit; the filing-to-claim lag per row is unmeasured, so no claimed->LANDED point (and no true-cycle median) is reported. The bound is loosest for the oldest batches (git2 filed 2026-12-14T23:12:36Z, 182.45 min bound).
- **Wave identity is a DECIDED reconstruction:** the brief names hub seats and window (tier B); the in-clone train is matched seat-first against first-parent commits. The git10 commit `9d9d063` (2026-12-15T02:14:38Z) sits 2 s before the train open and is excluded by seat match, not by time; if the hub counted it in the pass, the train is n=25 and every landed number here is a sensitivity, not the primary.
- **Hub close token uncertain:** the brief window 02:17:27-02:18:24Z is read as written (tier B); per-row hub pairings inside it are NIC, so filed->hub is quoted only as a bracket (E6), never per row.
- **Sibling legs unscanned:** git5 (wave56), git7 (wave56c) and git11 (wave56d) first/third/fourth-cohort reads are in flight; this file's gap is the b-slice sensitivity, batch decomposition and own-seat series. Sibling refill-row filing stamps (24 cycle477 rows) are not seat-mapped in-clone; only this row's refill lag (563 s, E8) is measured.
- **Cohorts are mixed-age by construction:** this train lands leftovers from six filing waves (23:12 wave-44 leftover through 01:22 wave-52), so its distribution is not comparable to a single-wave pass (wave-55) without the batch decomposition; pooled medians across waves are quoted only as labelled comparisons, never re-pooled.
- **First-parent scope only:** commits reachable only off the first-parent chain at scan (HEAD `59f18ce`, 2026-12-15T02:39:30Z) are unscanned; a carrier commit landing after the scan would extend, not revise, the censored remainder — which is empty here (24/24 seats carry commits).
- **Probe counts are brief-quoted:** claimed27/todo0/blocked15, doubles and scoped-landed >=1983 are tier B (E2), never recomputed in-clone; the blocked-15 seat list intersects this cohort in 4 seats (git1, git2, git9, git34) at probe-list level only.
- **Own-seat series n=4:** one seat, four observations, four different cohort sizes (1/3/10/24) and filing batches; descriptive only, no seat-effect claim is made or refuted.

## Sources (dated; reference date 2026-12-15)

- S1. Brief of row `t_26121502274722b968` (fill24 cycle477, 2026-12-15): hub window 2026-12-15T02:17:27-02:18:24Z, 23 landed + git1 routing-out, probe claimed27/todo0/blocked15, doubles, scoped landed >=1983, blocked15 HELP seats. Tier B.
- S2. `studies/git22-claimed-to-land-cycle-time-wave55-1214.md:103-129,152-156` (git22, 2026-12-15) — wave-55 distribution, batch rule, refill lag 492 s.
- S3. `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:1,15,56,62-65` (git12, 2026-12-15) — b-slice definition, train/landed DECIDED pair, median-flip precedent, refill lag 535 s.
- S4. `studies/git6-claimed-to-land-cycle-time-wave50-1214.md:105-124` (git6, 2026-12-15) — own-seat series waves 25/41/50 and filing-earliness mechanism.
- S5. `studies/git4-claim-to-landed-wave-1214.md` (git4, 2026-12-14) — three-clock split, -05:00 trap.
- S6. `burst/supervisor.py:32-34,93-94,102-106` (re-read 2026-12-15) — `IDLE_S`, `AGENT_S`; claim POST stamps nothing; `notes_of` drops event `at`.
- S7. `docs/MASTER_GOAL.md:4` (read 2026-12-15) — the board's own goal, quoted in Question.
- S8. `git log --first-parent 9a85163^..ce798d3` (measured 2026-12-15, tier C/M) — the 24 carrier commits, author==committer 24/24.
- S9. Row-id tier-D decodes of the 24 cohort rows + this row `t_26121502274722b968` (measured 2026-12-15) — filing stamps in Results/E8.
- S10. `tools/study_freshness_check.py` (2026-12-15) — freshness classes (60-day tool/data, 2-year method).

## CHECK

```
test -f studies/git6-claimed-to-land-cycle-time-wave56b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git6-claimed-to-land-cycle-time-wave56b-1214.md) -ge 5 && python3 -m pytest -q
```

## FILES

- studies/git6-claimed-to-land-cycle-time-wave56b-1214.md (new, this file only)
