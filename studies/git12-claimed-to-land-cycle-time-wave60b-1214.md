# SL-GOAL study: git12 claimed-to-land cycle time wave-60b — 25 rows in a 57-second train absorbed a 12.73-minute spread, median filed->commit 30.90 min (n=25, all fast), widest empty interval 8.50 min inside the fast band, and the 5 commit-A rows flip to B on the hub clock (fill25 cycle481)

Slug: `git12-claimed-to-land-cycle-time-wave60b-1214` · Seat: git12 · Row: `t_261215030818c0bbe9` (SL-GOAL fill25 cycle481; filed 2026-12-15T03:08:18Z by row-id decode, tier D)

Study date: 2026-12-15.

FILES: studies/git12-claimed-to-land-cycle-time-wave60b-1214.md (new, this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, measured 2026-12-15, `git status --porcelain` = ` M opencode.json`). It is not row work, is never staged or committed by this row, and is committed by explicit path only (same handling as `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:9`, 2026-12-15).

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout 2026-12-15: `ls tools/` holds only `study_freshness_check.py`, so the door path does not exist here, per in-tree precedent (`studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:12`, 2026-12-15). The note ships inside the deliverable; no door pass is claimed, and no separate gates file is created because the brief allows only this one new study file.

- **ASKS:** one dated-source study answering the fill25-cycle481 git12 allocation: claimed->land cycle time on the wave-60 second cohort — the 25 seats emptied when 25 rows landed git at 2026-12-15T03:02:19-03:03:18Z (seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50; proofs PASS; probe claimed16/todo9/blocked15; scoped landed >=2034 with 25 new since 2026-12-15T02:57:46Z). **Operational b-slice, fixed here:** following this facet's wave-46b precedent (`studies/git7-claimed-to-land-cycle-time-wave46b-1214.md`, 2026-12-14) and its wave-49b/wave-51b applications (`studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:15,64`, 2026-12-15), the b cohort is the zero-open-at-probe slice of the landing cohort; this brief names all 25 seats zero-open, so the slice is 25/25 = 100% of the emptied cohort. The brief names no routing-out seat, so primary train, brief-landed subset and zero-open slice coincide at n=25 this wave (DECIDED: quote the one n=25, and state the coincidence rather than inventing a sensitivity subset). The sibling git11 `claimed-to-land-cycle-time-wave60` owns the first-cohort read of the same event (in flight, no wave-60 claimed-to-land file in this clone at scan, measured 2026-12-15: `ls studies/ | grep -c wave60` = 0 before this file); this file is gap-only against it and against the other 24 fill25 facets — cited, never duplicated. Deliverable is this one new file; no engine/bot code, no other study touched.
- **BEST:** reuse-after-audit. This seat's wave-51b form owns the b-slice definition, the A-E bins (A<20, B 20-60, C 60-120, D 120-200, E>=200 min), filing-minute batches, widest-empty-interval reads and the carried-constant test (`studies/git12-claimed-to-land-cycle-time-wave51b-1214.md`, 2026-12-15); the latest chain link is `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md` (2026-12-15), whose dual-subset pricing this wave collapses to one cohort. Claim-at-NIC and the `-05:00` offset trap are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15). Gap owned here: no wave-60 filed->commit distribution exists in-clone; this train is the first tight fast train at n=25 whose widest empty interval (8.50 min) sits *inside* the fast band, whose median (30.90 min) nearly equals wave-51's train median (32.72 min) on an opposite distribution, and whose 5 band-A rows on the commit clock all flip to B on the hub clock — all unmeasured until this file.
- **DATA:** measured 2026-12-15 in this checkout, stdlib `datetime`/`statistics` only, no network. HEAD is `4379a4c` (committer 2026-12-15T03:09:05Z); the 25 wave-60 carrier commits are the contiguous first-parent segment `3af8cc1^..0e65fc7` (2026-12-15T02:58:55-02:59:52Z, 57 s span), exactly the brief's 25 seats, one per seat, each subject carrying its row id, author==committer 25/25 (tier M via `git log`, re-measured this run). Filing times are tier-D row-id decodes; landed times are tier-C committer times converted from -05:00 to UTC. Hub facts (window 2026-12-15T03:02:19-03:03:18Z, 25 landed git proofs PASS, claimed16/todo9/blocked15, doubles git1,9,10,21,24,27,34,40, zero-open the same 25 seats, scoped landed >=2034 with 25 new since 2026-12-15T02:57:46Z, blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals) are brief-stated (tier B). Claim instants and per-row hub seconds are NIC in this clone (`burst/supervisor.py:102-106` `notes_of` keeps `{by, note}` and drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore:8` keeps `.superleader/` out of the repo), so filed->commit is the measured upper bound on claim->commit, labelled as such.
- **PLAN:** (1) stand-down, confirm slug free and brief CHECK red on the absent file (measured 2026-12-15: file absent, `ls studies/ | grep -c wave60` = 0); (2) fix the wave-60 cohort from the brief, DECIDED primary = zero-open slice = train = landed = n=25; (3) decode filings, compute filed->commit per row; (4) band by A-E bins and <1h/1-4h/>4h, filing minute, empty intervals; (5) missed-pass test vs the intervening 02:29:14Z cluster and cross-wave tests vs wave-51/55/56d; (6) carried-constant test (60/75/170/201); (7) commit->hub bracket and filed->hub band check from the brief window; (8) ranked recipe with deciding numbers; (9) limits/unscanned scope; (10) checker sub-agent runs the brief CHECK + freshness + full suite; commit only this file by explicit path.
- **DONE-10/10:** file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads/gaps), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-15); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; `git status --porcelain` shows only this file added (pre-existing harness `opencode.json` edit never staged); full suite green with pass count on the RESULT line.

Stand-down: `studies/git12-claimed-to-land-cycle-time-wave60b-1214.md` did not exist before this round (measured 2026-12-15, brief CHECK red on the absent file that run), so no wave-60b claimed-to-land predecessor exists in this clone to duplicate. This seat's prior claimed-to-land files own waves 7/22/32/45/49b/51b only. The only wave-60-adjacent files in-clone at scan are the wave-56/57 studies carried *by* this train (their row ids are cohort members, Results) — a different facet of the same commits, cited for identity, never duplicated on cycle time.

## Question

The brief records that at 2026-12-15T03:02:19-03:03:18Z twenty-five seats were emptied — 25 rows landed git (proofs PASS) — triggering this fill25 cycle481 refill; at probe the board read claimed16/todo9/blocked15 and the zero-open seats were exactly those 25. **Claim-to-landed** = claimed -> LANDED, the true cycle. Claim instants are hub-side and NIC in this clone, so this study measures **filed->commit** (tier D -> tier C), the measured upper bound on claim->commit, brackets **filed->hub** (tier D -> tier B window) per row, and reports both distributions — not one mean. **What did the wave-60b rows' cycles actually measure (n + medians/rates), does the median or any carried zone/constant survive this tight all-fast train, and what rule should a lead apply at the next pass?**

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the cycle-time rule: a lead who prices a wave row's wait from a carried constant, a carried zone, or a bare median mis-states the wait — wave-60's median (30.90 min) differs from wave-51's (32.72 min) by only 1.82 min on a wholly different distribution — and mis-routes rows the next pass would have landed.

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md` (git12, 2026-12-15) — this seat's wave-51b template and b-slice definition: n=25 train median 32.72 min vs n=23 landed 83.22 min (50.50-min flip), widest empty interval 50.50 min explained by a filing gap, carried constants firing 12/25 at 60/75 and 0/25 at 170/201, commit->hub bracket [130, 273] s. This wave's deciding contrast (F2, F6).
2. `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md` (git11, 2026-12-15) — latest chain link: n=25 train median 62.90 min, spread 129.88 min, fast 3/25, widest zone subset-fragile (41.23 train vs 74.88 landed-23), bracket [116, 226] s moving no band. Its train (2026-12-15T02:14:38-02:15:31Z) is this train's wave-56 predecessor (E7).
3. `studies/git22-claimed-to-land-cycle-time-wave55-1214.md` (git22, 2026-12-15) — the degenerate tight-fast precedent: n=8, median 21.38 min, spread 0.27 min, widest interval 0.12 min, constants firing 0/8 (via `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:129`, 2026-12-15).
4. `studies/git12-claimed-to-land-cycle-time-wave49b-1214.md` (git12, 2026-12-15) — n=13, median 61.55 min, widest empty interval 33.00 min at the carried edge (via `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:130`, 2026-12-15).
5. `studies/git22-claimed-to-land-cycle-time-wave44-1214.md` (git22, 2026-12-14) — n=9, median 205.05 min, 1/9 fast; the zone-adoption rule (second pass, >=2 fast rows) reused here.
6. `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (git5, 2026-12-14) — the <1h / 1-4h / >4h filing-age banding shape quoted beside the A-E bins here.
7. `studies/git4-claim-to-landed-wave-1214.md` (git4, 2026-12-14) — three-clock split; -05:00 committer-offset trap (5 h if unconverted).
8. `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15) — claim POST stamps nothing; `notes_of` keeps only `{by, note}` and drops event `at`.
9. `tools/study_freshness_check.py` (read 2026-12-15) — dated-source age classes: tool/data sources within 60 days, method sources within 2 years of the reference date.

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at`; claim POST at `:93-94` stamps nothing; `.gitignore:8` excludes `.superleader/` (verified this run) |
| E2 | Wave-60 refill trigger: 25 rows landed git at 2026-12-15T03:02:19-03:03:18Z (seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50; proofs PASS); at probe claimed16/todo9/blocked15; doubles git1,9,10,21,24,27,34,40; zero-open exactly those 25 seats; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals (cite, do not edit); scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z) | brief of row `t_261215030818c0bbe9` (fill25 cycle481, 2026-12-15), tier B |
| E3 | The 25 wave-60 carrier commits: the contiguous first-parent segment `3af8cc1^..0e65fc7`, committer 2026-12-15T02:58:55Z (`3af8cc1`, git16) … 02:59:52Z (`0e65fc7`, git8) — 57 s span, one per brief seat, seats in commit order git16,15,3,44,12,42,46,14,18,50,19,41,17,20,13,2,49,43,45,47,36,11,39,10,8; previous first-parent commit `00e5b8f` at 02:43:45Z (910 s before the train opens, a single git24 carrier); next `4379a4c` at 03:09:05Z (553 s after the close, a Feed commit); author==committer 25/25; each subject carries its row id | `git log --first-parent 3af8cc1^..0e65fc7`, measured 2026-12-15 in-clone, tier C/M |
| E4 | Row-id filing decodes (tier D): cohort filed 2026-12-15T02:27:51Z (git8 `t_261215022751cfc6cb`) through 02:39:38Z (git12,14,15,16 tied at the second); per-row stamps in the Results table; four filing minutes (02:27Z n=5, 02:28Z n=9, 02:37Z n=6, 02:39Z n=5) | row-id decode (first 12 digits YYMMDDHHMMSS UTC), measured 2026-12-15 |
| E5 | Per-row filed->commit deltas (this run, tier D->C): n=25 median 30.90 min (git50, 1854 s), mean 26.67, range 19.28-32.02, spread 12.73; bands A/B/C/D/E = 5/20/0/0/0 on the commit clock; fast (<=60) 25/25 | derived this run from E3+E4 (stdlib `statistics`) |
| E6 | Filed->hub ages from the brief window (tier B): per row [03:02:19 − filed, 03:03:18 − filed], each interval 59 s wide; median bracketed [34.00, 34.98] min; commit->hub bracketed [147, 263] s overall. The 5 commit-clock band-A rows (19.28-19.52 min) all sit at 22.68-23.80 min on the hub clock (band B) | brief window (E2) + E3/E4 stamps, derived this run |
| E7 | Neighbour trains validate the identification and the cadence: the wave-56 train at 02:14:38-02:15:31Z (n=25, `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:51`, 2026-12-15) closes 823 s before the intervening first-parent cluster opens at 02:29:14Z (n=25 by the <=120 s cluster rule, 02:29:14-02:31:25Z, median filed->commit 77.60 min derived this run, unscanned as a named wave here); that cluster closes 1650 s before this train opens; the single `00e5b8f` carrier at 02:43:45Z intervenes | `git log --first-parent HEAD`, measured 2026-12-15, tier C/M |
| E8 | This row's own filing stamp is 2026-12-15T03:08:18Z (tier D decode of `t_261215030818c0bbe9`) — 506 s after the wave-60 git close 02:59:52Z, 300 s after the hub window end 03:03:18Z. Refill branches in-clone at scan: 10 branches decode to filings 2026-12-15T03:08:16-03:08:56Z (this row second), branch tips at HEAD `4379a4c`; their seat assignment is NIC and the remaining cycle481 branches are unscanned here | row-id decode + `git for-each-ref`, measured 2026-12-15 |

## Method

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub-stated, NIC = not in clone):

- **Wave identity (tier B+M, DECIDED in STUDY note):** the brief's 25 landed seats matched seat-first against first-parent commits at HEAD give exactly one cluster: 2026-12-15T02:58:55-02:59:52Z, 25 commits, seat set identical to the brief list (no missing seat, no extra carrier — verified this run, unlike wave-56 where a git10 SL-A carrier sat outside the brief lists, `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:63`, 2026-12-15). The brief's hub window (03:02:19-03:03:18Z, tier B) sits [147, 263] s after this git train (E6). No hub per-row seconds exist in-clone, so the hub landing instant per row stays an interval, never a point.
- **Wave-60 train (primary, n=25 rows / 25 seats):** the 25 commits in E3, one per seat, each with its row id in the subject (per-row table below). Carrier subjects mix three filing cycles drained in one pass: 14 cycle477 study rows filed 02:27:51-02:28:21Z, 6 cycle478 study rows filed 02:37:26-02:37:41Z, and 5 SL-PLAN/SL-X rows filed 02:39:30-02:39:38Z (Results, filing batches). No seat has two commits in the train.
- **Wave-60b slice (this study):** the zero-open-at-probe seats of the wave-60 cohort (STUDY note, ASKS). At this row's probe that set is all 25 cohort seats (E2), so slice n = 25/25 = 100%; the brief names no routing-out seat, hence train = landed subset = zero-open slice at n=25 and no sensitivity subset exists to quote (the wave-51b case, where removing 2 routing-out rows moved the median 50.50 min, `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:133`, 2026-12-15, is the contrast, cited not re-derived). Sibling git11 owns the first-cohort read of the same train (in flight); if its numbers later differ from this file's on the same method, that is a falsifier (recipe, below), not a silent overwrite.
- **Comparison cohorts (cited, not duplicated):** wave-56d train (n=25, 52.57-182.45 min, median 62.90, widest interval 41.23 min, `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:126,165`, 2026-12-15); wave-55 (n=8, 21.17-21.43 min, median 21.38, spread 0.27, ibid.:129, 2026-12-15); wave-51 train (n=25, 21.42-168.30 min, median 32.72, spread 146.88, fast 13/25, `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:126`, 2026-12-15) and its landed-23 (median 83.22); wave-49b (n=13, median 61.55, ibid.:130, 2026-12-15); wave-44 (n=9, median 205.05, `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:134`, 2026-12-15). Neighbouring clusters (E7) are recomputed this run for cadence and the missed-pass test only, labelled derived; no other wave's per-row values are re-pooled.
- **Replacement rows (outside the cohort):** the fill25-cycle481 rows, one per emptied seat (25 rows; this row at 2026-12-15T03:08:18Z, E8). They are the fill this cycle produced, not observations; their ages are not measurable at scan and are not reported as cycles.

Time fields and their tiers (fixed before results, per prior-work items 1, 2 and 7):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second.
- **Landed-commit (tier C):** git committer time converted to UTC. Offsets here are -05:00, so an unconverted reading is 5 h wrong. Author==committer on 25/25 train commits, so the stamp is the lander's squash time on this train (E3).
- **Hub landing instant (tier B interval):** the brief window 2026-12-15T03:02:19-03:03:18Z (E2). Per-row hub instants are NIC; filed->hub and commit->hub are reported as intervals per row (E6), never pooled with the git clock as points.
- **Claim instant:** NIC in this clone (E1); filed->commit is reported as the measured upper bound on claim->commit, labelled as such.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4, method='exclusive')`, the wave-44/wave-49b/wave-51b/wave-56d method, reproducible from the per-row table below.

Bands, fixed before results:

- **Board age** = landing commit − filed stamp, minutes; the measured upper bound on claim->landed.
- **House bins (wave-44 form):** A <20, B 20-60, C 60-120, D 120-200, E >=200 min. Fast/slow cut 60 min; fast = <=60 min.
- **Filing-age bands (wave-35/wave-49b shape, quoted beside the bins):** <1 h / 1-4 h / >4 h.
- **Filing batch:** rows grouped by tier-D filing minute (wave-60 train has 4 minute-batches, E4).
- **Empty intervals:** gaps between successive sorted board ages; the widest is this pass's no-land zone, re-read per wave, never carried. A zone is adoptable as a re-read cut only after a second pass confirms an edge with >=2 fast rows (wave-44 rule, prior-work item 5) — and, priced here, only if the zone actually separates a fast side from a slow side at a band edge and is not merely a filing gap.
- **Carried constants:** every re-route number a prior wave published (60, 75, 170, 201 min), each tested against this cohort's own ages.
- **Cluster rule:** maximal run with successive commit gaps <=120 s; the 57 s train with gaps 1-4 s is one land cluster.

Censoring: all 25 cohort rows landed inside the studied train, so no censoring applies to the cohort itself; claim legs stay censored at filing (bound, E1), never counted as zero. The claimed16 probe pool had not landed at probe and is excluded from every landed-only statistic by construction. Board age is not pass membership: commit order inside the pass is reported (F5), so this study claims only cycle length inside the pass a row actually entered.

## Results

### Per-row table (wave-60 train, n=25, commit order; board age = commit − filed, tiers D/C)

| # | Seat | Row id | Filed (D, UTC) | Landed commit (C, sha, UTC) | Board age (min) | Band |
|---:|---|---|---|---|---:|---|
| 1 | git16 | `t_2612150239384ee0dc` | 2026-12-15 02:39:38 | 2026-12-15 02:58:55 `3af8cc1` | 19.28 (1157 s) | A |
| 2 | git15 | `t_2612150239388a75ae` | 2026-12-15 02:39:38 | 2026-12-15 02:58:57 `85feb51` | 19.32 (1159 s) | A |
| 3 | git3 | `t_2612150239305f73ae` | 2026-12-15 02:39:30 | 2026-12-15 02:58:59 `2577c95` | 19.48 (1169 s) | A |
| 4 | git44 | `t_2612150237416312ca` | 2026-12-15 02:37:41 | 2026-12-15 02:59:01 `3d432af` | 21.33 (1280 s) | B |
| 5 | git12 | `t_261215023938ae5103` | 2026-12-15 02:39:38 | 2026-12-15 02:59:03 `ad1f013` | 19.42 (1165 s) | A |
| 6 | git42 | `t_261215022809b5f3d7` | 2026-12-15 02:28:09 | 2026-12-15 02:59:05 `bb0586e` | 30.93 (1856 s) | B |
| 7 | git46 | `t_2612150228144b5a2f` | 2026-12-15 02:28:14 | 2026-12-15 02:59:07 `f303fb7` | 30.88 (1853 s) | B |
| 8 | git14 | `t_261215023938290f53` | 2026-12-15 02:39:38 | 2026-12-15 02:59:09 `1e2e758` | 19.52 (1171 s) | A |
| 9 | git18 | `t_261215023730a46fb6` | 2026-12-15 02:37:30 | 2026-12-15 02:59:11 `fbcbc57` | 21.68 (1301 s) | B |
| 10 | git50 | `t_2612150228190babe6` | 2026-12-15 02:28:19 | 2026-12-15 02:59:13 `af0de0c` | 30.90 (1854 s) | B |
| 11 | git19 | `t_261215022758605fce` | 2026-12-15 02:27:58 | 2026-12-15 02:59:15 `f47c565` | 31.28 (1877 s) | B |
| 12 | git41 | `t_261215023739e2897b` | 2026-12-15 02:37:39 | 2026-12-15 02:59:17 `d0254eb` | 21.63 (1298 s) | B |
| 13 | git17 | `t_261215023728ca0145` | 2026-12-15 02:37:28 | 2026-12-15 02:59:20 `d4af0fe` | 21.87 (1312 s) | B |
| 14 | git20 | `t_261215022759743647` | 2026-12-15 02:27:59 | 2026-12-15 02:59:21 `de27ec4` | 31.37 (1882 s) | B |
| 15 | git13 | `t_2612150227566b452b` | 2026-12-15 02:27:56 | 2026-12-15 02:59:24 `4ebe252` | 31.47 (1888 s) | B |
| 16 | git2 | `t_26121502282182e377` | 2026-12-15 02:28:21 | 2026-12-15 02:59:27 `4dfb0bc` | 31.10 (1866 s) | B |
| 17 | git49 | `t_2612150228181c9ece` | 2026-12-15 02:28:18 | 2026-12-15 02:59:29 `2345feb` | 31.18 (1871 s) | B |
| 18 | git43 | `t_2612150228113f7f8c` | 2026-12-15 02:28:11 | 2026-12-15 02:59:31 `70a259c` | 31.33 (1880 s) | B |
| 19 | git45 | `t_261215022813b1dca0` | 2026-12-15 02:28:13 | 2026-12-15 02:59:34 `4fe8394` | 31.35 (1881 s) | B |
| 20 | git47 | `t_261215022816c53fc5` | 2026-12-15 02:28:16 | 2026-12-15 02:59:38 `c667011` | 31.37 (1882 s) | B |
| 21 | git36 | `t_2612150237357d5348` | 2026-12-15 02:37:35 | 2026-12-15 02:59:41 `f044345` | 22.10 (1326 s) | B |
| 22 | git11 | `t_2612150227545efdd7` | 2026-12-15 02:27:54 | 2026-12-15 02:59:44 `6b6ad51` | 31.83 (1910 s) | B |
| 23 | git39 | `t_261215022806dcb2e1` | 2026-12-15 02:28:06 | 2026-12-15 02:59:47 `535ed6b` | 31.68 (1901 s) | B |
| 24 | git10 | `t_2612150237262135b4` | 2026-12-15 02:37:26 | 2026-12-15 02:59:49 `4bbb66f` | 22.38 (1343 s) | B |
| 25 | git8 | `t_261215022751cfc6cb` | 2026-12-15 02:27:51 | 2026-12-15 02:59:52 `0e65fc7` | 32.02 (1921 s) | B |

Git train window 57 s (02:58:55-02:59:52Z), inter-commit gaps 1-4 s (median 2 s); filing window 11 min 47 s (2026-12-15T02:27:51Z-02:39:38Z). Hub window 59 s (03:02:19-03:03:18Z, tier B, E6) gives the [147, 263] s commit->hub bracket. The brief's blocked14-seat list (tier B, E2) intersects this cohort in 7/25 seats (git2,10,13,14,16,19,42); doubles intersect in 1/25 (git10). These are at-probe seat lists, not HELP-original markings on cohort rows.

### Distribution (wave-60b n=25; neighbours quoted, this wave's subsets coincide)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) | Spread (min) | Fast (<=60) | Bands A/B/C/D/E |
|---|---:|---:|---:|---:|---|---:|---:|---:|---|---|
| **Wave-60b, n=25 (this run)** | **25** | **19.28** | **21.48** | **30.90** | **31.36** | **32.02** | **26.67** | **12.73** | **25/25** | **5/20/0/0/0** |
| Wave-56d train (`studies/git11-...wave56d-1214.md:126`, 2026-12-15) | 25 | 52.57 | 62.39 | 62.90 | 85.10 | 182.45 | 76.62 | 129.88 | 3/25 | 0/3/20/2/0 |
| Wave-55 (ibid.:129, 2026-12-15) | 8 | 21.17 | 21.25 | 21.38 | 21.43 | 21.43 | 21.35 | 0.27 | 8/8 | 0/8/0/0/0 |
| Wave-51 train (`studies/git12-...wave51b-1214.md:126`, 2026-12-15) | 25 | 21.42 | 21.58 | 32.72 | 106.55 | 168.30 | 67.52 | 146.88 | 13/25 | 0/13/7/5/0 |
| Wave-49b (ibid.:130, 2026-12-15) | 13 | 20.30 | 21.26 | 61.55 | 61.86 | 95.07 | 50.46 | 74.77 | 6/13 | — |
| Wave-44 (`studies/git11-...wave56d-1214.md:134`, 2026-12-15) | 9 | 46.98 | 82.04 | 205.05 | 248.64 | 255.05 | 175.24 | 208.07 | 1/9 | 0/1/2/1/5 |

Rates: <1 h 25/25 = 100.0%, 1-4 h 0/25, >4 h 0/25 (commit clock and hub clock alike, E6). The n=25 median (30.90 min) is git50's own row (13th of 25 sorted, inside the 02:28 batch); the mean (26.67 min) sits 4.23 min below it because the distribution is three tight filing batches, not one centred mass. Against wave-56d (median 62.90 min, fast 12.0%) this pass ran 32.00 min faster at the median with the fast share at 100.0% — composition, not a fleet speedup: wave-60 drained filings from the preceding 12 minutes only, wave-56d drained batches up to 182.45 min old. Against wave-51's train median (32.72 min) wave-60's median is only 1.82 min lower, yet the distributions are opposites (spread 12.73 vs 146.88 min; fast 25/25 vs 13/25; bands 5/20/0/0/0 vs 0/13/7/5/0): a bare median cannot distinguish a tight all-fast pass from a bimodal fresh-plus-carried pass. Against wave-55 (+9.52 min at the median) wave-60 is the same tight-fast shape at n=25 instead of n=8 (spread 12.73 vs 0.27 min, because three filing batches land here, one there).

### Filing batches set the cycle to within 1.05 min (all 4 minute-batches)

| Cohort | Filing batch | n | Board ages (min) | Median (min) | Within-batch spread (min) |
|---|---|---:|---|---:|---:|
| Wave-60b | 2026-12-15 02:27Z (cycle477 carriers) | 5 | 31.28, 31.37, 31.47, 31.83, 32.02 | 31.47 | 0.73 |
| Wave-60b | 2026-12-15 02:28Z (cycle477 carriers) | 9 | 30.88, 30.90, 30.93, 31.10, 31.18, 31.33, 31.35, 31.37, 31.68 | 31.18 | 0.80 |
| Wave-60b | 2026-12-15 02:37Z (cycle478 carriers) | 6 | 21.33, 21.63, 21.68, 21.87, 22.10, 22.38 | 21.77 | 1.05 |
| Wave-60b | 2026-12-15 02:39Z (SL-PLAN/SL-X carriers) | 5 | 19.28, 19.32, 19.42, 19.48, 19.52 | 19.42 | 0.23 |

Rates: all four multi-row minute-batches (25/25 rows = 100.0%) have spread <= 1.05 min — the 02:37 batch's 1.05 min is its 48 s commit spread (02:59:01-02:59:49Z) plus its 15 s filing window (02:37:26-02:37:41Z), bounded by construction at <= 63 s. The cohort's entire 12.73-min spread is between-batch except <= 1.05 min within a filing minute — inside one pass, board age is still the filing stamp re-expressed to within the train's own span (fit: every batch's age = its commits minus its filing minute, to the second), but the within-batch bound must be re-read per wave, exactly like the empty intervals. The two cycle477 minutes (02:27+02:28, n=14) are adjacent filings (7 s between batch edges) pricing 30.88-32.02 min; the cycle478 minute prices 21.33-22.38; the 02:39 minute prices 19.28-19.52. Batch medians price *which pass drained the row*, not a filing-clock property (F4).

### Empty intervals: widest zone (8.50 min) sits inside the fast band — a filing gap, not a slow cut

| Gap (sorted board ages) | Width (min) | Reading |
|---|---:|---|
| 22.38 -> 30.88 | 8.50 | **widest empty interval (no-land zone)** — between the 02:37 batch top (git10) and the 02:28 batch bottom (git46); the 9.08-min filing silence between the 02:28 and 02:37 batches (02:28:21Z -> 02:37:26Z, 545 s) with no filing in between |
| 19.52 -> 21.33 | 1.82 | between the 02:39 batch top (git14) and the 02:37 batch bottom (git44) — also a filing gap (109 s filed-to-filed) |
| 21.33 -> 21.63 | 0.30 | inside the 02:37 batch |
| all other gaps | <= 0.28 | inside batches |

Bands: 02:39 batch 19.28-19.52 (n=5); 02:37 batch 21.33-22.38 (n=6); 02:28 batch 30.88-31.68 (n=9); 02:27 batch 31.28-32.02 (n=5). Zone widths across waves: 85.8 (wave-6) -> 87.0 (wave-8) -> 192.97 (wave-16) -> 194.78 (wave-32) -> 132.57 (wave-45) -> 33.00 (wave-49b) -> 40.10 (wave-50b) -> 50.50 (wave-51) -> 0.10 (wave-53) -> 0.12 (wave-55) -> 41.23/74.88 (wave-56d) -> **8.50 (wave-60b)**: positions and widths both move, so no zone carries. Wave-60b's zone is doubly disqualified as a slow cut: it is explained by the 9.08-min filing silence (no row filed 02:28:21-02:37:26Z could land at ages 22.38-30.88 in a 02:58-02:59Z pass), and it separates two *fast* sides (11 rows at <=22.38 min below, 14 at >=30.88 min above, all <=60) — it prices a filing gap inside band B, not a fast/slow edge. Adopting it would re-classify filing history as a performance threshold. The zone is quoted as this pass's no-land interval; it is not adopted as a re-route cut (recipe rule 1).

### The missed-pass test: rows filed 53-83 s before the intervening cluster waited ~30 min for the next one

| Filing batch | n | Age at intervening cluster open 02:29:14Z (min) | Actual wave-60 board age (min) | Fate |
|---|---:|---:|---:|---|
| 02:27Z | 5 | 1.17-1.38 (filed 02:27:51-02:27:59Z) | 31.28-32.02 | sat through the 02:29:14-02:31:25Z cluster (E7); landed in wave-60 train |
| 02:28Z | 9 | 0.88-1.08 (filed 02:28:06-02:28:21Z) | 30.88-31.68 | sat through the same cluster; landed in wave-60 train |
| 02:37Z | 6 | not yet filed | 21.33-22.38 | filed after the cluster closed; landed in wave-60 train |
| 02:39Z | 5 | not yet filed | 19.28-19.52 | filed after the cluster closed; landed in wave-60 train |

The 14 cycle477 rows were filed 53-83 s before the intervening cluster opened — at any probe in that window their board ages read 0.88-1.38 min, the freshest possible — yet none of them is in that cluster's commits (their carriers are the wave-60 segment, E3), and they committed 29.6-30.7 min after it opened. Filing recency at a missed pass therefore predicts nothing about landing at that pass; which pass drains a seat decides the cycle, and board age at the pass that actually lands the row is the only clock consistent with all four batches. (The intervening cluster's own identity as a named wave is unscanned here, E7; the test needs only its commit times, tier M.)

### The carried-constant test (four numbers, and the margin each leaves)

| Carried constant | Source (dated) | Fires on (n=25) | Margin below max 32.02 min | Those rows' fate |
|---|---|---|---|---|
| 60-min slow cut | git5 wave-6, 2026-12-14 | 0/25 | 27.98 min (git8, 32.02) | all 25 landed (commit in train) |
| 75-min pooled mid-zone | git11 wave-8, 2026-12-14 | 0/25 | 42.98 min | all 25 landed |
| 170-min re-route floor | git5 wave-6 rule 1, 2026-12-14 | 0/25 | 137.98 min | — |
| 201-min re-route threshold | git11 wave-8 F5, 2026-12-14 | 0/25 | 168.98 min | — |

The constants fire on nothing — the wave-55 configuration (`studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:35`, 2026-12-15, 0/8 at every constant) at n=25. The danger runs the other way: a wave-60-fitted zero-re-route constant (> 32.02 min) would have fired on 25/25 wave-56d rows (min 52.57), 12/25 wave-51 rows (every row above its 32.72 median) and 5/9 wave-44 rows (median bound) — all before they landed. The zero-re-route constant is wave-local in both directions (> 32.02 here, > 182.45 wave-56d, > 255.05 wave-44): no constant survives in either direction, and a tight fast pass is exactly where fitting one is most tempting and most wrong.

### Commit->hub posting leg and the band-A flip (tier B/C)

| Anchor | Leg (s) | Source |
|---|---:|---|
| Wave-51 any-pairing bracket | [130, 273] | `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:190` (2026-12-15) |
| Wave-56d any-pairing bracket | [116, 226] | `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:194` (2026-12-15) |
| **Wave-60b any-pairing bracket (this run)** | **[147, 263]** | hub window 03:02:19-03:03:18Z (tier B, E6) vs train 02:58:55-02:59:52Z (tier C, E3) |

The wave-60 bracket [147, 263] s has width 116 s = train span 57 s + hub window 59 s, the same arithmetic as every prior wave. Unlike wave-56d — where the bracket crossed no house-band edge (`studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:194`, 2026-12-15) — wave-60's bracket crosses the A/B edge at 20 min: the 5 commit-clock band-A rows (19.28-19.52 min, filed 02:39:30-02:39:38Z) sit at filed->hub 22.68-23.80 min, band B on the hub clock, because each row's own commit->hub lag (147-263 s any-pairing; 190-204 s for the traced A rows from their 02:58-02:59 commits to the hub window) exceeds their 0.48-0.72 min distance below the edge. Band counts are therefore end-clock-dependent here: A/B/C/D/E = 5/20/0/0/0 to commit, 0/25/0/0/0 to hub flip; the filed->hub median is bracketed [34.00, 34.98] min, still 25/25 fast. Per-row hub lags are NIC; commit order is a proxy, never quoted as hub order.

### The pass is fresh-first at batch grain (n=25)

Commit order inside the 57 s train begins git16 (19.28), git15 (19.32), git3 (19.48), git44 (21.33), git12 (19.42), git42 (30.93), git46 (30.88), git14 (19.52), git18 (21.68) — the first 5 commits are all from the two freshest batches (02:39/02:37), and 5 of the first 9 are the complete 02:39 batch. The youngest rows (git16, 19.28) committed 1st; the oldest filed row (git8, filed 02:27:51Z, age 32.02) committed last, 25th; the median row (git50, 30.90) committed 10th. Spearman rho between filing order (oldest first, average ranks for the 02:39:38 four-way tie) and commit order = **-0.623** (n=25, this run, derived) — later-filed (younger) rows commit earlier in this train. That is the largest magnitude in this facet's series (wave-51 -0.449, wave-56d +0.399, wave-55 +0.119, all prior-work items 1-3, 2026-12-15) and the opposite sign to wave-56d. Read descriptively it says the drain train squashed the freshest batches first; the mechanism (verdict order, squash order, hub sweep order) is unscanned here (E1) and no ordering rule is claimed from it. Inside batches, order predicts nothing (the 02:37 batch commits at positions 4, 9, 12, 13, 21, 24; git10, filed earliest in its batch, committed 24th).

### The refill leg available in-clone (tier D x10 priced, NIC x15 in-clone)

| Leg | Value | Carriers |
|---|---|---|
| Wave-60 commit close -> this row's filing | 506 s (close 2026-12-15T02:59:52Z -> filed 03:08:18Z, tier D) | row-id decode `t_261215030818c0bbe9` + git train close |
| Hub window end -> this row's filing | 300 s (window end 2026-12-15T03:03:18Z, tier B -> filed 03:08:18Z, tier D) | brief (E2) + row-id decode |
| Sibling refill branches in-clone | 10 branches decode to filings 2026-12-15T03:08:16-03:08:56Z (lags from git close 504-544 s, from hub close 298-338 s); tips at HEAD `4379a4c`, seats NIC; remaining cycle481 branches unscanned here (E8) | `git for-each-ref`, this run |

The 300 s hub-end refill lag sits inside the family's measured ~4-10 min band (waves 6-56, via `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:206`, 2026-12-15) at its low edge; the sibling branches filed within 40 s of this row. Whether the other cycle481 rows were claimed promptly cannot be read from git; per-row claim order stays NIC until the hub exports the claim instant (`burst/supervisor.py:102-106`).

## Findings

F1. **Wave-60b is measurable: 25/25 filed->commit rows in one 57-second train identified by seat-set match, and the b-slice coincides with the whole cohort.** The train absorbed a 12.73-min board-age spread (19.28-32.02 min, 0.22 min of age per second of pass — by far the shallowest ratio in the chain, vs wave-51's 1.60 and wave-56d's 2.45). Median 30.90 min (git50, 13th of 25 sorted), mean 26.67 min, fast 25/25 (100.0%), bands A/B/C/D/E = 5/20/0/0/0 on the commit clock. Train = landed subset = zero-open slice at n=25 (no routing-out named, E2/E3), so no subset sensitivity exists this wave — the exact inverse of wave-51, where the median flipped 50.50 min across subsets. Per-row *claim* instants remain NIC (`burst/supervisor.py:102-106` drops `at`, re-read 2026-12-15): every cycle is a bound, never a claim point.

F2. **The distribution is batch-shaped and all-fast: four filing fills in one pass, none carried.** Cycle477 fills 02:27Z n=5 (31.28-32.02) + 02:28Z n=9 (30.88-31.68), cycle478 fill 02:37Z n=6 (21.33-22.38), 02:39Z fill n=5 (19.28-19.52). Rates: <1 h 100.0%, 1-4 h 0%, >4 h 0%. Against wave-56d (median 62.90, fast 12.0%) the pass ran 32.00 min "faster" at the median — entirely composition (filings aged 19-32 min vs carried batches up to 182.45 min), not a fleet speedup. Against wave-51's train median (32.72) wave-60's is only 1.82 min lower on an opposite distribution (spread 146.88 vs 12.73 min). Board age at the pass prices each row; the pass's filing-span composition prices the median.

F3. **Inside the pass, filing minute still sets the cycle — to within 1.05 min.** All four batches (25/25 rows, 100.0%) span <= 1.05 min (02:39 pair-of-5 at 0.23 min; 02:37 n=6 at 1.05 min across a 48 s commit spread). The bound is the 57 s train width plus the filing windows (<= 15 s per batch), re-read per wave. The cohort's 12.73-min spread is between-batch except <= 1.05 min within a filing minute.

F4. **The classifying clock is board age at the pass; filing recency fails at the missed pass.** The 14 cycle477 rows were filed 53-83 s before the intervening 02:29:14Z cluster opened (ages 0.88-1.38 min at its open) and landed in wave-60 at 30.88-32.02 min — a probe at the missed pass would have priced them freshest while they waited a further ~29.6-30.7 min. Within wave-60, filing minute 02:27 vs 02:39 spans 12.74 min of age for 11 min 47 s of filing difference. No filing-hour or filing-minute rule classifies a cycle across passes; board age fixes each row's cycle at filing and is measurable in-clone; the filing clock is not.

F5. **The drain pass is fresh-first at batch grain, magnitude largest in the series.** First 5 commits are all 02:39/02:37 batches; oldest-filed git8 (32.02) committed last; youngest git16 (19.28) committed 1st. Spearman rho filing-vs-commit = -0.623 (n=25), vs +0.399 (wave-56d), -0.449 (wave-51), +0.119 (wave-55) — sign flips across waves and magnitude here is batch-composition, not within-batch order (02:37 batch commits at positions 4, 9, 12, 13, 21, 24). Mechanism unscanned (E1); no ordering rule is claimed.

F6. **Carried constants fire on nothing, with the new danger on the fitted side.** 60/75/170/201 all fire 0/25 (max 32.02 min; margins 27.98 / 42.98 / 137.98 / 168.98 min below). A wave-60-fitted > 32.02-min constant would have fired on 25/25 wave-56d rows, 12/25 wave-51 rows and at least 5/9 wave-44 rows before they landed. The zero-re-route constant is wave-local in both directions (> 32.02 here, > 182.45 wave-56d, > 255.05 wave-44) — a tight fast pass is where fitting one is most tempting and most wrong.

F7. **Wave-60b's widest zone (8.50 min, 22.38-30.88) sits inside the fast band and is a filing gap, not a slow cut.** Unlike wave-51b's zone (fast edge, 13 fast rows below, a 50.35-min filing gap between fills) this zone rests on 11 fast rows below and 14 fast rows above — both sides fast, no band edge crossed — and is fully explained by the 9.08-min filing silence 02:28:21-02:37:26Z. Zone widths across twelve waves: 85.8 / 87.0 / 192.97 / 194.78 / 132.57 / 33.00 / 40.10 / 50.50 / 0.10 / 0.12 / 41.23-or-74.88 / 8.50 min at moving positions. A zone must be checked against the filing record and against band edges before it is read as pass behaviour.

F8. **At probe the board is mixed with no cohort censoring, and the commit->hub leg flips band A to B.** Probe claimed16/todo9/blocked15 (tier B, E2): blocked rate 37.5% (15/40), claimed 40.0%, todo 22.5% — any landed-only median describes completers only, but this cohort itself is uncensored (25/25 landed in-train). Blocked14 seats intersect the cohort in 7/25 (git2,10,13,14,16,19,42); doubles8 in 1/25 (git10). The commit->hub bracket [147, 263] s (E6) crosses the 20-min A/B edge: bands are 5/20/0/0/0 to commit and 0/25/0/0/0 to hub flip, the first end-clock-dependent banding in the chain (wave-56d's bracket crossed no edge). This row filed 506 s after the git close (300 s after the hub close); 10 sibling refill branches filed 03:08:16-03:08:56Z, the rest NIC in-clone at scan (E8).

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the expected wait from the row's board age at the pass (landing commit minus the row's filed stamp), on the named subset, and read the slow cut off that pass's own widest empty interval only if the zone (a) is not merely a filing gap, (b) actually separates a fast side from a slow side at a band edge, and (c) survives a second confirming pass (>=2 fast rows). Otherwise call a row slow only past the pass's own observed max plus one pass interval. Identify the pass in git by seat set + tight commit cluster. Never carry a number from the previous wave.** | Wave-60b n=25: median 30.90 min (git50), min 19.28 (git16), max 32.02 (git8), spread 12.73 min, widest empty interval 8.50 min (22.38-30.88) — explained by a 9.08-min filing silence and separating 11 fast rows below from 14 fast rows above, so quoted, not adopted. Zone widths 85.8 -> 87.0 -> 192.97 -> 194.78 -> 132.57 -> 33.00 -> 40.10 -> 50.50 -> 0.10 -> 0.12 -> 41.23/74.88 -> 8.50 prove no width or position carries. The 14 rows filed 53-83 s before the intervening cluster landed ~30 min later, so no filing-clock rule classifies. |
| 2 | **Split the legs when reporting: quote filed->commit (measured, tier D/C) and the filed->hub bracket separately, and name the end clock beside every band count — a band that flips between the two clocks (wave-60's A rows) is not a performance class. Label claim->landed a bound while claim instants are NIC; never pool the git clock with a hub window.** | Every point number here is filed->commit except the bracketed filed->hub range (median [34.00, 34.98] min). Commit-clock bands 5/20/0/0/0 flip to 0/25/0/0/0 on the hub clock (5 rows cross the 20-min edge under a [147, 263] s leg; wave-56d's [116, 226] s leg crossed nothing). The 60-min fast/slow edge is crossed by neither clock (max filed->hub 35.45 min), so the fast classification is end-clock-robust even though the A/B split is not. |
| 3 | **Read each pass's own gaps and order descriptively; call a row slow only past the pass's own observed max, after the pass closes plus one pass interval. Quote the distribution (spread, fast share, bands) beside every median — a tight pass and a bimodal pass can share a median.** | Wave-60 median 30.90 vs wave-51 train median 32.72 (-1.82 min) on spreads 12.73 vs 146.88 min and fast shares 100.0% vs 52.0%: the median alone mis-states the pass. Fresh-first rho = -0.623 here vs +0.399 wave-56d — order does not carry across waves either. A wave-60-fitted > 32.02-min cut re-routes 25/25 wave-56d rows early. |
| 4 | **Keep the claim clock and the per-row hub clock in the hub export: stop dropping event `at` in `notes_of`, and add a first-claim reducer.** | `burst/supervisor.py:102-106` drops event `at` (verified this run); the claim POST (:93-94) stamps nothing. Existing debt owned by `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14), cited not re-claimed. Direct clocks would replace the <= 32.02-min slow bound with points, resolve the A/B end-clock flip per row, and make the 15 NIC sibling refill legs (E8) measurable. |
| 5 (REJECTED) | **Classify by filing clock hour/minute or filing recency at a probe, carry any wave's batch rule or zone verbatim, carry a slow constant (60/75/170/201 min), fit a constant to this pass's max, quote a bare median without its spread/subset, or classify by seat identity.** | Rejected on this cohort's numbers: rows filed 53-83 s before a pass landed ~30 min later in the next one (F4); 60/75/170/201 fire 0/25 here while a fitted > 32.02-min constant fires 25/25 on wave-56d and 12/25 on wave-51 (F6); the 8.50-min zone separates fast from fast (F7); medians 30.90 (wave-60) and 32.72 (wave-51) hide spreads of 12.73 vs 146.88 min (F2); commit order is fresh-first here, age-blind-to-reversed in wave-56d (rho -0.623 vs +0.399), so seat and order add nothing portable. |

Winner: rule 1. It is the only rule that sizes this cohort on the clock fixed at filing and measurable in-clone (board age, n=25: 19.28-32.02), names its subset (train = landed = zero-open coincide this wave, priced explicitly rather than assumed), reads the slow cut off the pass's own widest empty interval only after the filing-gap and band-edge checks wave-60 fails both of (8.50-min zone, quoted not adopted), identifies the pass by the seat-set method the wave-44 precedent validated, and carries nothing from wave-6/wave-8/wave-16/wave-32/wave-45/wave-49b/wave-50b/wave-51/wave-53/wave-55/wave-56d (their zones 85.8/87.0/192.97/194.78/132.57/33.00/40.10/50.50/0.10/0.12/41.23-or-74.88 min all differ from wave-60b's 8.50, at different positions). Rules 2-4 sequence and instrument it; rule 5 is rejected on this cohort's own numbers.

### Measurable check (falsifier for the next wave)

Run the same method on the next landing wave and record per row: row id, filed (D), carrier commit (M, first-parent cluster searched by seat set), board age, filing batch, gap to the next-older row, commit order vs age, the cohort subset each median uses, and the end clock (commit vs hub) each band count uses. Rule 1 predicts: (a) rows whose board age falls inside the pass's widest empty interval are still open at the pass with no re-route issued inside the zone; (b) the first re-route past the zone lands only on rows whose board age exceeds that pass's observed max; (c) no filing-hour/minute or filing-recency rule is quoted as a cycle estimate at any probe; (d) every quoted median names its spread and subset, and every band count names its end clock; (e) the in-flight git11 wave-60 read, when it lands, reproduces this file's per-row filed->commit ages on the same 25 rows; (f) the wave-60b zone (22.38, 30.88) is adopted as a re-read cut only if a second pass puts >=2 fast rows below 22.38 with its slow min above 30.88 *and* rows were actually filed into the corresponding age range. Three falsifiers: (a) a re-route issued inside a zone for a row that later lands in that pass — the rule misfired; (b) a filing-clock rule, carried constant or fitted constant quoted as a cycle estimate — refuted by F4/F6 (53-83 s recency landing ~30 min later; > 32.02-min fitted cut firing 25/25 on wave-56d); (c) git11's wave-60 ages differing on the same rows, or a band count quoted without its end clock flipping — the reconstruction / band reading fails and the mechanism must be re-read (E1, unscanned).

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; the claim POST at :93-94 stamps nothing, re-read 2026-12-15). Every cycle here is filed->commit, an upper bound on claim->commit. For the carried cycle477 fills the bounds are loose (30.88-32.02 min — a row claimed minutes before the pass has a minutes-long true cycle inside a ~31-min bound); only the fast classification (upper bounds 19.28-32.02 <= 60, all 25 rows) is robust to any claim dwell. Only the banding, not the slow point values, survives the missing claim leg — and the A/B banding does not even survive the end-clock choice (F8).
- **Wave identity is brief-anchored, with the subset coincidence labelled DECIDED.** The brief (tier B) counts 25 landed flips and names the same 25 seats zero-open, with no routing-out seat; the in-clone train carries exactly those 25 commits (tier M, E3). If the hub's per-row window later surfaces with different seats, the seat-match reading stands as the git-side pass and the hub join is unscanned here.
- **Landing times are git commits, not hub LANDED notes.** Per-row hub lags are NIC; the [147, 263] s bracket is cohort-level (train span 57 s + hub window 59 s). Commit order is a proxy, never quoted as hub order. The 60-min fast/slow edge is unchanged under the bracket (max filed->hub 35.45 min); the 20-min A/B edge is not (F8).
- **First-parent scope, stated:** only ancestors of HEAD count as land squashes. Off-mainline builder commits in the same minutes on sibling branches are excluded as unlanded builder tips, not land squashes; if any later lands on main, it belongs to a later wave, not wave-60b.
- **Comparison cohorts are quoted, not re-measured:** wave-56d (n=25), wave-55 (n=8) and wave-44 (n=9) from `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md` (2026-12-15); wave-51 (n=25 train, n=23 landed) and wave-49b (n=13) from `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md` (2026-12-15). Their per-row values are not re-derived here except the deciding pairs' batch medians, computed from the quoted per-row values. The intervening 02:29:14Z cluster (E7) is recomputed this run for cadence and the missed-pass test only; its identity as a named wave (57/58/59 numbering) is unscanned here and no claim is made from its own distribution beyond its open time and median age.
- **One wave, one date (2026-12-15 scan), n=25.** The 8.50-min widest interval, the 19.28-min minimum (four-way filing tie at 02:39:38Z, git12/14/15/16) and the -0.623 rho are this cohort's observations; n=25 bands are descriptive, and even the gap-width reading must be re-tested at the next pass rather than stored (F7). The exact 31.37-min tie (git20/git47, both 1882 s) is a filing/commit coincidence at this n, not a structural claim.
- **Board age is not pass membership** (F5): this study claims only cycle length inside the pass a row actually entered; commit order is reported descriptively and no ordering mechanism is claimed.
- **The probe counts (claimed16/todo9/blocked15, doubles git1,9,10,21,24,27,34,40, zero-open the 25 cohort seats, scoped landed >=2034 with 25 new since 2026-12-15T02:57:46Z) are this row's brief's own, quoted verbatim and never re-derived; "doubles" is undefined in-clone and is not counted.** The blocked15 seat list (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) is cited, not edited; seven of those seats (git2,10,13,14,16,19,42) also appear as zero-open cohort seats, an overlap the clone cannot resolve (no board export), and the at-probe mentions here are seat lists, not HELP-original markings on cohort rows.
- **Sibling overlap, bounded:** claimed->land cycle time is owned per wave by git5 (wave-6, wave-35, wave-46), git6 (wave-50), git7 (wave-46b), git11 (wave-8/12/16/27/43/47/49/51/56d, wave-60 first-cohort in flight), git12 (wave-7/22/32/45/49b/51b, and here wave-60b second-cohort read, n=25), git22 (wave-9/44/50b/53/55). The other 24 fill25-cycle481 studies land their own facets on their own rows — cited as context, never duplicated; their landed numbers supersede tier-B parts here when they land.
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies. The 25 replacement rows' own board ages (filed after 2026-12-15T02:59:52Z, this row at 03:08:18Z) are not yet measurable in this clone and are not reported.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (read 2026-12-15): tool/data sources within 60 days of 2026-12-15; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215030818c0bbe9` (fill25 cycle481, allocation git12 claimed-to-land-cycle-time-wave60b; landed git window 2026-12-15T03:02:19-03:03:18Z, 25 landed proofs PASS; claimed16/todo9/blocked15; doubles git1,9,10,21,24,27,34,40; blocked15/14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=2034, 25 new since 2026-12-15T02:57:46Z; zero-open seats git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50) | 2026-12-15 | B | Row set, probe mix, b-slice definition, hub window |
| S2 | `git log --first-parent 3af8cc1^..0e65fc7` wave-60 train commits (this run): `3af8cc1` 02:58:55Z git16 first … `0e65fc7` 02:59:52Z git8 last, 25 commits, all 2026-12-15, offsets -05:00; author==committer 25/25; HEAD `4379a4c` (Feed, 2026-12-15T03:09:05Z); preceding single carrier `00e5b8f` 02:43:45Z (910 s before open) | 2026-12-15 | M | Landed stamps, per-row table, train span, ancestry scope |
| S3 | Row-id decodes: t_261215022751cfc6cb = 2026-12-15T02:27:51Z (git8); filing span to 2026-12-15T02:39:38Z (git12,14,15,16 tie); this row t_261215030818c0bbe9 = 03:08:18Z; sibling refill branches 03:08:16-03:08:56Z | 2026-12-15 | D | Filed stamps, batches, refill lags |
| S4 | Derived this run (stdlib `datetime`/`statistics`): median 30.90, mean 26.67, spread 12.73, bands 5/20/0/0/0 (commit clock) and 0/25/0/0/0 (hub clock), widest gap 8.50 (22.38->30.88), Spearman rho -0.623 (n=25), bracket [147, 263] s; intervening cluster median 77.60 min at 02:29:14-02:31:25Z (cadence/missed-pass only) | 2026-12-15 | M (derived) | All Results numbers |
| S5 | `studies/git12-claimed-to-land-cycle-time-wave51b-1214.md:15,64,126,133,190,206` (git12, 2026-12-15): b-slice definition, n=25 train median 32.72 vs landed-23 83.22, spread 146.88, bracket [130,273] s, refill-lag family band | 2026-12-15 | P | Template, b-slice, F2/F6 deciding contrasts |
| S6 | `studies/git11-claimed-to-land-cycle-time-wave56d-1214.md:35,51,63,126,129,134,165,194` (git11, 2026-12-15): n=25 median 62.90, spread 129.88, widest zone 41.23/74.88 by subset; wave-55 n=8 median 21.38 spread 0.27; wave-44 n=9 median 205.05; bracket [116,226] s crossing no band | 2026-12-15 | P | Latest chain link, F2/F6/F8 contrasts, neighbour train |
| S7 | `studies/git22-claimed-to-land-cycle-time-wave55-1214.md` (git22, 2026-12-15) via S6: tight-fast degenerate precedent, constants firing 0/8 | 2026-12-15 | P | F6 tight-fast configuration |
| S8 | `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md` (git7, 2026-12-14): wave-46b zero-open slice definition for this facet | 2026-12-14 | P | b-slice definition |
| S9 | `studies/git5-claimed-to-land-cycle-time-wave35-1214.md` (git5, 2026-12-14): filing-age bands <1h / 1-4h / >4h; 60/170-min constants in the carried-constant chain | 2026-12-14 | P | Banding shape, constants |
| S10 | `studies/git4-claim-to-landed-wave-1214.md` (git4, 2026-12-14): three-clock split; -05:00 committer-offset trap | 2026-12-14 | P | Time-field tiers, offset trap |
| S11 | `studies/git13-claim-latency-scoreband-1214.md` (git13, 2026-12-14): claim instant NIC; `notes_of` drops event `at`; first-claim reducer debt | 2026-12-14 | P | Claim-leg NIC boundary, rule 4 |
| S12 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15): claim POST stamps nothing; `notes_of` keeps `{by, note}`, drops event `at`; `.gitignore:8` (`.superleader/` never committed) | 2026-12-15 | code | NIC boundary, rule 4 |
| S13 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-15): the board's own goal | 2026-12-15 | B | Goal quote |
| S14 | `tools/study_freshness_check.py` (read 2026-12-15; `tools/` holds only this file in this checkout): dated-source age classes, 60-day tool / 2-year method | 2026-12-15 | tool | Freshness validation, FIRST-GO substitute check |

Dated sources inside their class: S1-S7, S12-S14 dated 2026-12-15, S8-S11 dated 2026-12-14, all inside the 60-day tool / 2-year method thresholds at the 2026-12-15 reference date. Proven math (flagged, not counted): ordinary median of stated n; exclusive quantiles (`statistics.quantiles(n=4)`); Spearman rho on stated ranks (-0.623 filing-vs-commit, n=25); elapsed-time arithmetic against stated bounds; per-row ages 19.28…32.02 min as tabulated; 12.73 = (1921 s - 1157 s)/60 unrounded; 8.50 = 30.88 - 22.38; -1.82 = 30.90 - 32.72; -32.00 = 30.90 - 62.90; +9.52 = 30.90 - 21.38; flow arithmetic (a stock changes only by entries minus exits).

## CHECK

Brief CHECK: `test -f studies/git12-claimed-to-land-cycle-time-wave60b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-claimed-to-land-cycle-time-wave60b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git12-claimed-to-land-cycle-time-wave60b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git12-claimed-to-land-cycle-time-wave60b-1214.md` added (the pre-existing harness `opencode.json` edit is never staged; commit is by explicit path).

CHECK output (filled from this run, checker-verified):
- `test -f studies/git12-claimed-to-land-cycle-time-wave60b-1214.md` → OK (file present). Red before write: file absent, CHECK failed, 2026-12-15.
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-claimed-to-land-cycle-time-wave60b-1214.md` → `110` matching lines (>= 5 required; checker run, this row, 2026-12-15).
- `python3 tools/study_freshness_check.py studies/git12-claimed-to-land-cycle-time-wave60b-1214.md --today 2026-12-15` → exit 0: `dated=35 oldest=2026-12-14 reference=2026-12-15`, no STALE line (checker run, this row).
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 185.01s`, exit 0 (checker run, this row adds no code; 2026-12-15).
- `git status --porcelain` → ` M opencode.json` plus `?? studies/git12-claimed-to-land-cycle-time-wave60b-1214.md` at checker time; only the study file is committed by explicit path.

## FILES

studies/git12-claimed-to-land-cycle-time-wave60b-1214.md (new, this file only)
