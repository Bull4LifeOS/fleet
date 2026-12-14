# SL-GOAL study: git12 claimed-to-land cycle time wave-32 — one 23-second pass absorbed a 355-minute board-age spread; board age at the pass classifies, filing hour does not (fill8 cycle439)

Slug: `git12-claimed-to-land-cycle-time-wave32-1214` · Seat: git12 · Row: `t_2612141941287a2a84` (SL-GOAL fill8 cycle439; filed 2026-12-14T19:41:28Z by row-id decode, tier D)
Study date: 2026-12-14.

FILES: studies/git12-claimed-to-land-cycle-time-wave32-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout: `ls tools/` holds only `study_freshness_check.py` (2026-12-14), so the door path does not exist here, per in-tree precedent (`studies/git11-claimed-to-land-cycle-time-wave16-1214.md:11-14`, `studies/git36-fix-to-landed-wave30-1214.md:14-18`, both 2026-12-14). The note ships inside the deliverable; no door pass is claimed.

- **ASKS**: one dated-source study answering the fill8-cycle439 git12 allocation: the claimed->land cycle-time distribution of the wave-32 cohort — the 8 rows that landed git 2026-12-14T19:29:15-38Z on seats git2,12,14,17,19,32,47,49 (the brief's zero-open list, limit100-verified, no git landing since BASE 04433be) — and which clock classifies a wave row's cycle without being re-read at every wave. Deliverable is one new file `studies/git12-claimed-to-land-cycle-time-wave32-1214.md`; no engine/bot code, no other study touched. This seat owns claimed->land cycle time on wave-32; git2 owns the same cohort's refill-latency/pickup facet (cited as corroboration of the same deltas, never duplicated), git32 owns FIX->landed recovery, git17/git49 own verdict cluster timing/ordering, git14/git19 own HELP-escape/blocked recovery — sibling allocations cited gap-only.
- **BEST**: reuse-after-audit. The method is already owned: the three-clock split (filed / landed-commit / note) and the -05:00 committer-offset trap by `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (2026-12-14); the claim-at-NIC debt and `notes_of` dropping event `at` by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14); the band/no-land-zone method and the quantile method (`statistics.quantiles(n=4)`, exclusive) by `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (2026-12-14), which this file extends to wave-32; the filed->commit upper-bound discipline and tier-D decode by `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14) and `studies/git2-refill-claim-latency-wave32-1214.md` (2026-12-14, same cohort). Gaps owned here: no claimed->land cycle-time file exists for wave-32; wave-32's n=8 shows two large empty intervals (72.53 and 194.78 min), so no carried zone width from wave-16/wave-8 applies (wave-16's 192.97, wave-8's 87.0, wave-6's 85.8 all differ).
- **DATA**: measured 2026-12-14 in this checkout. Landed times are git committer times converted to UTC (tier C, `%cI`, `--date=iso-strict`); committer offsets in this clone are -05:00, so an unconverted reading is 5 h wrong (git4:39-40, verified this run). Filing times are row-id decodes (tier D, first 12 digits YYMMDDHHMMSS UTC). The 8 wave-32 carrier commits and each row id's unique `--grep` hit were verified in `git log --all` this run; all 8 are ancestors of BASE 04433be (committer 2026-12-14T14:38:32-05:00 = 19:38:32Z). Hub facts (wave-32 probe claimed16/todo30/blocked15, zero-open git2,12,14,17,19,32,47,49, doubles, blocked15/14-seat HELP originals, scoped landed >= 1815, BASE, emptying attribution routing-out/lease-expiry) are brief-stated (tier B). Claim instants are NIC in this clone (`burst/supervisor.py:102-106` drops the note event `at`; the claim POST at :93-94 stamps nothing, verified this run), so claim->landed is censored at filing and filed->commit is its measured upper bound. The wave-32 hub LANDED instant itself is tier B: git2's wave-32 study applies the [136, 212] s commit->hub bracket (wave-8) so the 8 hub flips complete by 19:33:10Z latest and probe ∈ [19:33:10Z, 19:41:26Z].
- **PLAN**: (1) stand-down, confirm the slug is free; (2) fix the wave-32 cohort from the 8 verified carrier commits and match each to its seat by row id; (3) decode filing stamps and compute filed->commit per row; (4) band by filing batch and board-age gap; (5) run the cross-cohort clock test (filing clock hour vs board age) using wave-6/wave-8/wave-16 precedents; (6) read the commit->note lag bracket and the age-blind pass order; (7) derive the ranked recipe with deciding numbers; (8) state limits/unscanned scope; (9) run the brief CHECK, the freshness tool and the full suite; (10) commit only this file.
- **DONE-10/10**: file exists with question, method (row sets + time fields + bands), results tables (n + medians/rates/spreads/gaps), ranked recipe with named winner and deciding numbers, limits/unscanned scope; >= 5 dated citations (reference date 2026-12-14); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0 with no STALE line; `git status --porcelain` shows only this file added (the pre-existing harness `opencode.json` edit is left unstaged and never committed); full suite green with the pass count on the RESULT line.

Stand-down: `studies/git12-claimed-to-land-cycle-time-wave32-1214.md` did not exist before this round; slug search across the worktree (`grep -rl 'claimed-to-land-cycle-time-wave32' studies/` = 0 hits, this run) is clean. This seat's prior wave-32 file (`studies/git12-wave32-landing-1212.md`, 2026-12-12, a landing audit) is a different facet and is cited, not duplicated. The wave-32 cohort here (n=8, landed 19:29:15-38Z) is the fill8 cycle439 cohort; the burst_lander wave also named wave-32 (2026-12-12T04:24:18Z-04:25:00Z, `studies/git32-fix-landed-recovery-wave32-1214.md`) is a different wave-numbering scope and is never mixed into this file's tables.

## Question

The brief records that the wave-32 cohort emptied 8 seats (git2,12,14,17,19,32,47,49) with no git landing since BASE, and this cycle's fill8 filed one replacement row per emptied seat, this row among them. **Claim-to-landed** for a row = claimed -> LANDED, the true cycle. Claim instants are hub-side and NIC in this clone, so this study measures **filed->commit** (tier D -> tier C), the measured upper bound on claim->commit, and reports its distribution — not one mean. **What did the 8 rows' claim-to-landed cycles actually measure (n + medians/rates), which clock classifies a wave row's cycle without being re-read at every wave, and what rule should a lead apply at the next pass?**

## The board's own goal (quoted, not rewritten by this file)

> "Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the cycle-time rule: a lead who prices a wave row's wait from the wrong clock (filing hour, a carried constant, seat identity) mis-states the wait and mis-routes rows that the next pass would have landed.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14) — the direct template: n=6 wave-16 cohort, board ages 22.68-255.03 min, no-land zone 192.97 min, filing batch sets the cycle to <= 0.12 min, the classifying clock is board age at the pass, filing-hour rule rejected at 12.2x, commit->note lag anchors 115-212 s. Its constants are tested here, not assumed; wave-32's n=8 refines the banding (two large empty intervals, no single clean zone).
2. `studies/git2-refill-claim-latency-wave32-1214.md` (git2, 2026-12-14) — the same wave-32 cohort's refill-latency facet (R1): the same eight filed->landed deltas, independently published this run; median 6 263 s = 104.38 min, carried/fresh 3.02x, pickup fit lag = -22.02 + 20.33 × idx, R2 = 0.9892 (n=8). Cited as corroboration of the deltas this file's facet re-uses; git2's pickup-law analysis is not duplicated here.
3. `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14) — the wave-6 comparison cohort (n=13, 20.9-169.1 min, zone 85.8, 170-min re-route constant) whose 170-min constant is tested against wave-32 here.
4. `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14) — the wave-8 comparison cohort (n=8, 20.6-200.4 min, zone 87.0, 201-min threshold) whose 201-min threshold is tested against wave-32 here.
5. `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14) — the three-clock split and the -05:00 committer-offset trap, verified again this run.
6. `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) — the claim-instant NIC debt: board fields (`claimed_at`, SEEN, READY) are hub-side; `notes_of` drops event `at`.
7. `studies/git15-seat-claim-age-distribution-wave30-1214.md` (git15, 2026-12-14) — the wave-numbering key: a wave's zero-open list matches its landing train; the commit->hub bracket [136, 212] s (wave 8) with prior points 139-181 s (wave 5), 159 s (wave 6), 175-188 s (wave 7).
8. `studies/git23-verdict-wave7-ordering-1214.md:102,110` (2026-12-14) — committer order is never quoted as hub order; the commit->hub delay is a relay offset, never a per-row clock.
9. `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14) — the pass-plus-lag slow call and the rejected rule that age orders a pass.
10. `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14) — the tier-D decode wording: "first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC".
11. `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14) — `notes_of` keeps only `{by, note}` and drops the event `at`; the claim POST stamps nothing. NIC boundary for every claim/SEEN/READY instant.
12. `studies/git32-fix-landed-recovery-wave32-1214.md` (git32, 2026-12-14) — sibling allocation: FIX->landed recovery on the 2026-12-12 burst_lander wave also labeled wave-32; cited as a different wave-numbering scope, never merged into this file's cohort.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, per-row SEEN/READY/LANDED notes, assignee stamps) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note`, drops event `at` (verified this run); repo grep: 0 hits for a per-row claim stamp for the 8 cohort row ids in this worktree |
| E2 | Wave-32 landing: 8 rows landed git 2026-12-14T19:29:15-38Z on seats git2,12,14,17,19,32,47,49; at-probe claimed16/todo30/blocked15; zero-open git2,12,14,17,19,32,47,49; scoped landed >= 1815; BASE 04433be at 2026-12-14T14:38:32-05:00 (19:38:32Z), no git landing since BASE for the 8 seats (limit100-verified) | brief of row t_2612141941287a2a84 (fill8 cycle439, 2026-12-14), tier B; BASE committer verified in `git log --all` this run |
| E3 | The 8 wave-32 carrier commits: 73317f7 (git19) 14:29:15-05:00, 42c5ffd (git14) 14:29:20-05:00, 056e2a9 (git2) 14:29:22-05:00, 93427ad (git32) 14:29:25-05:00, 303bf21 (git47) 14:29:28-05:00, ea07e35 (git49) 14:29:30-05:00, 3e021ab (git12) 14:29:36-05:00, 53dd4b8 (git17) 14:29:38-05:00 (= 19:29:15Z-19:29:38Z UTC after -05:00 conversion), 23 s span, exactly 8 commits in the 14:29Z local minute (`git log --all --format='%cI'` grep count = 8), each the unique `--grep` carry commit for its row id (1 hit per id), all 8 verified ancestors of BASE 04433be | `git log --all --date=iso-strict` + `git log --all --grep=<row id>`, measured 2026-12-14 in-clone, tier C |
| E4 | Row-id filing decodes (tier D, YYMMDDHHMMSS UTC): git47 t_2612141311192848cc 13:11:19Z; git14 t_261214162558ea47de 16:25:58Z; git19 t_261214163548ea22b9 16:35:48Z; git32 t_26121418211880e316 18:21:18Z; git49 t_261214182124cd53b3 18:21:24Z; git12 t_261214183943cd4db4 18:39:43Z; git17 t_2612141906481ea685 19:06:48Z; git2 t_261214170843dcea1f 17:08:43Z | row-id decode, measured 2026-12-14; identical decodes for the shared rows published independently in `studies/git2-refill-claim-latency-wave32-1214.md` R1 (2026-12-14) |
| E5 | Per-row filed->commit deltas (this run, tier D->C; corroborated by git2's R1): git17 1 370 s / 22.83 min; git12 2 993 s / 49.88 min; git49 4 086 s / 68.10 min; git32 4 087 s / 68.12 min; git2 8 439 s / 140.65 min; git19 10 407 s / 173.45 min; git14 11 002 s / 183.37 min; git47 22 689 s / 378.15 min; median 6 263 s = 104.38 min | derived this run; matches git2's wave-32 R1 (same events, refill-latency facet) |
| E6 | Commit->note lag bracket [136, 212] s (2.27-3.53 min): wave-8 anchors 136-212 s (n=8), prior points 139-181 s (wave 5), 159 s (wave 6), 175-188 s (wave 7); applied to wave-32: last landing 19:29:38Z + 212 s => hub flips complete by 19:33:10Z latest; probe ∈ [19:33:10Z, 19:41:26Z] | `studies/git15-seat-claim-age-distribution-wave30-1214.md` and `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (2026-12-14), plus git2's wave-32 application (2026-12-14) |
| E7 | No other landing commit exists in this clone inside the wave-32 train: exactly 8 commits in the 14:29Z local minute, one per cohort seat, so wave-32 has no double-landing and no extra seat inside the pass | `git log --all --format='%cI'` count = 8, measured 2026-12-14, tier C |
| E8 | This row's own filing stamp is 19:41:28Z (tier D decode of t_2612141941287a2a84) — git12's fill8-cycle439 replacement row, filed after the wave-32 train emptied git12's seat at 19:29:36Z; not landed in this clone, not a cycle-time observation | row-id decode, measured 2026-12-14 |

## Method

Row sets (all times UTC; tiers: M = measured in git this run, D = row-id decode, B = brief/hub-stated, NIC = not in clone):

- **Wave-32 cohort (primary, n=8):** the 8 carrier commits in the single train 2026-12-14T19:29:15-38Z, one per seat, on exactly the brief's zero-open seats git2,12,14,17,19,32,47,49 (E2/E3). Seat-first equals the full cohort: no seat has two commits in the window, so wave-32 has no double-landing inside the pass.
- **Comparison cohorts (cited, not duplicated):** wave-6 (n=13, 20.9-169.1 min, `studies/git5-claimed-to-land-cycle-time-wave6-1214.md`, 2026-12-14) and wave-8 (n=8, 20.6-200.4 min, `studies/git11-claimed-to-land-cycle-time-wave8-1214.md`, 2026-12-14). Their per-row values are quoted from their own studies; the cross-cohort clock test re-uses them without re-measuring.
- **Replacement rows (outside the cohort):** the fill8-cycle439 fill rows, one per emptied seat (this row at 19:41:28Z, E8). They are the fill this cycle produced, not cycle-time observations; their board ages are not measurable in-clone and are not reported.

Time fields and their tiers (git4/git11's mapping, re-verified this run):

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time `%cI` to UTC. Committer offsets in this clone are -05:00, so an unconverted reading is 5 h wrong (git4:39-40, verified this run).
- **Hub landing instant (tier B):** relayed, never pooled with the git clock; the wave-32 bracket puts the 8 hub flips complete by 19:33:10Z at the latest (E6).
- **Claim instant:** NIC in this clone (E1); `burst/supervisor.py:102-106` drops event `at` and no first-claim reducer exists, so filed->commit is reported as the measured upper bound on claim->commit, labelled as such. The commit->note lag is carried as a bracket (E6), never a point.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4)` (exclusive method) on the published per-row table, the same method as the wave-16 study, so p25/p75 are reproducible from the values below.

Bands:

- **Board age** = landing commit - filed stamp, in minutes; the measured upper bound on claim->landed. That is the same quantity a leader can read live at any instant as `now - filed`.
- **Filing batch:** rows grouped by their tier-D filing stamp minute. Wave-32 has 6 batches (13:11Z n=1, 16:25Z n=1, 16:35Z n=1, 18:21Z n=2, 18:39Z n=1, 19:06Z n=1).
- **Age bands (wave-32's gaps):** sorted ages 22.83, 49.88, 68.10, 68.12, 140.65, 173.45, 183.37, 378.15 min. Empty intervals between consecutive rows: 27.05, 18.22, 0.02, 72.53, 32.80, 9.92, 194.78 min. The widest empty interval (no-land zone) is 183.37-378.15 min (194.78 min wide); the second widest is 68.12-140.65 min (72.53 min). No single zone cleanly bisects n=8: fast cluster 22.83-68.12 min (n=4), mid cluster 140.65-183.37 min (n=3), outlier 378.15 min (n=1).
- **Filing clock hour:** rows grouped by filing hour (13:xx, 16:xx, 18:xx, 19:xx) — the clock the classifying test rejects.
- **Cross-cohort bands:** filing-hour bands (the same clock hour in every cohort) against board-age bands (the same age band in every cohort) — the test that decides which clock classifies, now on wave-32 plus the cited wave-6/wave-8/wave-16 cohorts.

Censoring: the 8 cohort rows all landed inside the studied train, so no censoring applies to the cohort itself; claim legs stay censored at filing (bound, E1), never counted as zero. Board age is not pass membership: the pass is age-blind (F4), so this study claims only the cycle length inside the pass a row actually entered.

## Results

### Per-row table (wave-32 cohort, n=8, board age = commit - filed, tier C/D, sorted by board age)

| Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | Filing batch | HELP original |
|---|---|---|---|---:|---|---|
| git17 | `t_2612141906481ea685` | 19:06:48 | 19:29:38 (53dd4b8) | 22.83 | 19:06Z | no |
| git12 | `t_261214183943cd4db4` | 18:39:43 | 19:29:36 (3e021ab) | 49.88 | 18:39Z | no |
| git49 | `t_261214182124cd53b3` | 18:21:24 | 19:29:30 (ea07e35) | 68.10 | 18:21Z | no |
| git32 | `t_26121418211880e316` | 18:21:18 | 19:29:25 (93427ad) | 68.12 | 18:21Z | no |
| git2 | `t_261214170843dcea1f` | 17:08:43 | 19:29:22 (056e2a9) | 140.65 | 17:08Z | **yes** |
| git19 | `t_261214163548ea22b9` | 16:35:48 | 19:29:15 (73317f7) | 173.45 | 16:35Z | **yes** |
| git14 | `t_261214162558ea47de` | 16:25:58 | 19:29:20 (42c5ffd) | 183.37 | 16:25Z | **yes** |
| git47 | `t_2612141311192848cc` | 13:11:19 | 19:29:28 (303bf21) | 378.15 | 13:11Z | no |

Commit window 23 s (19:29:15Z-19:29:38Z); filing window 5 h 55 min 29 s (13:11:19Z-19:06:48Z). The three HELP-original seats (git2, git14, git19) are cited per the brief, never re-judged.

### Distribution (wave-32, n=8; comparison cohorts quoted)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) | Spread (min) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Wave-32 board age (upper bound on claim->landed) | 8 | 22.83 | 54.44 | 104.38 | 180.89 | 378.15 | 135.57 | 355.32 |
| Wave-8 board age (`studies/git11-...wave8-1214.md`, 2026-12-14) | 8 | 20.6 | 38.9 | 126.0 | 170.0 | 200.4 | 111.3 | 179.8 |
| Wave-6 board age (`studies/git5-...wave6-1214.md`, 2026-12-14) | 13 | 20.9 | 24.9 | 111.1 | 130.3 | 169.1 | 89.5 | 148.2 |

Wave-32's median (104.38 min) falls between git32's 68.12 and git2's 140.65 and describes zero actual rows — the same median-is-not-a-row property as wave-16 (148.85) and wave-8 (126.0). Any report quoting "median cycle 104.4 min" for wave-32 is quoting a number no row had.

### Filing batch sets the cycle to within 0.02 min (all 6 batches)

| Cohort | Filing batch | n | Board ages (min) | Median (min) | Within-batch spread (min) |
|---|---|---:|---|---:|---:|
| Wave-32 | 13:11Z | 1 | 378.15 | 378.15 | 0.00 |
| Wave-32 | 16:25Z | 1 | 183.37 | 183.37 | 0.00 |
| Wave-32 | 16:35Z | 1 | 173.45 | 173.45 | 0.00 |
| Wave-32 | 18:21Z | 2 | 68.10, 68.12 | 68.11 | 0.02 |
| Wave-32 | 18:39Z | 1 | 49.88 | 49.88 | 0.00 |
| Wave-32 | 19:06Z | 1 | 22.83 | 22.83 | 0.00 |

Rates: the one dense batch (18:21Z, n=2) has spread <= 0.02 min — git32/git49 filed 6 s apart and landed 68.12/68.10 min. The cohort's entire 355.32-min spread is between-batch, not within-batch — the same invariance as wave-16's 4 batches (0.0-0.12 min), on 6 batches here.

### Empty intervals: no-land zone is 194.78 min and no single zone bisects n=8

| Gap (sorted board ages) | Width (min) | Reading |
|---|---:|---|
| 68.12 -> 140.65 | 72.53 | between the fast cluster's top and the mid cluster's bottom |
| 183.37 -> 378.15 | 194.78 | **widest empty interval (no-land zone)** — between the mid cluster and git47's outlier |
| all other gaps | <= 32.80 | inside clusters |

Bands: fast cluster 22.83-68.12 min (n=4: git17, git12, git49, git32); mid cluster 140.65-183.37 min (n=3: git2, git19, git14); outlier 378.15 min (n=1: git47). Wave-32's n=8 shows two large empty intervals (72.53 and 194.78 min), so unlike wave-16 (one zone, 192.97 min) there is no single clean zone to carry — the rule is to read each pass's own gaps, never carry a width (wave-16's F3, git11's wave-16 study).

### Cross-cohort test: filing hour still fails, board age still holds

| Clock class | Band | Wave-32 (n=8) | Verdict |
|---|---|---|---|
| Filing clock hour | 13:xx | 378.15 (git47) | same hour ≠ same age |
| Filing clock hour | 16:xx | 173.45, 183.37 (n=2) | |
| Filing clock hour | 18:xx | 49.88, 68.10, 68.12 (n=3) | 18.24-min spread inside one hour |
| Filing clock hour | 19:xx | 22.83 (git17) | 22.83-378.15 across the filing day |
| Board age at the pass | each row's own age | 22.83-378.15 | age fixes the cycle at filing |

Across waves the same clock hour disagrees even harder: the 10:xx hour is 20.9-25.2 min (wave-6, n=5), 126.0 min (wave-8, n=2) and 245.33-255.03 min (wave-16, n=3) — 12.2x (`studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14). Within wave-32 the 18:xx hour spans 49.88-68.12 min and the filing day spans 22.83-378.15 min, so no filing-hour rule can classify a cycle; board age does (each row's own board age is its cycle, fixed at filing).

### Commit-to-note lag, bracket (tier B/C)

| Anchor | n | Lag (s) | Lag (min) | Source |
|---|---:|---:|---:|---|
| Wave-5 single-pass batch | 4 | 139-181 | 2.32-3.02 | `studies/git46-wave5-seat-latency-1214.md:89`, 2026-12-14 |
| Wave-6 (git2) | 1 | 159 | 2.65 | `studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14 |
| Wave-7 | — | 175-188 | 2.92-3.13 | `studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14 |
| Wave-8 cohort | 8 | 136-212 | 2.27-3.53 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14 |
| Wave-32 application (this run) | 8 | <= 212 after last landing | <= 3.53 | hub flips complete by 19:33:10Z (19:29:38Z + 212 s), probe ∈ [19:33:10Z, 19:41:26Z] |

Union evidence: 136-212 s = 2.27-3.53 min over four waves. Wave-32's commit window (23 s) is narrow, so per-row note anchoring is impossible from the brief alone; if note order preserves commit order the per-row lag is the bracket shifted uniformly, and every note-anchored value here is a bracket. Note-anchored ages shift by +2.27-3.53 min (fast 25.10-26.36, mid 142.92-186.90, outlier 380.42-381.68) with no row crossing any band edge.

### The pass is age-blind (n=8)

Commit order inside the 23 s window: git19 (173.45), git14 (183.37), git2 (140.65), git32 (68.12), git47 (378.15), git49 (68.10), git12 (49.88), git17 (22.83). The pass did not land oldest-first or newest-first: the oldest row (git47, 378.15 min) landed 5th of 8 and the youngest (git17, 22.83 min) landed last. Filing age did not order the pass (observed order only; the mechanism is unscanned, E1). Consistent with wave-16's R,A,R,A alternation and wave-7's filing-vs-land order near zero (Spearman rho +0.101, n=15, cited via `studies/git29-fix-to-landed-wave20-1214.md:154`, 2026-12-14).

## Findings

F1. **Wave-32 is one 23-second pass, and it absorbed a 355.32-minute board-age spread.** 8 commits in 23.0 s absorbed board ages 22.83-378.15 min (15.45 min of age per second of pass). Wave-16 absorbed 232.35 min in 12.0 s (19.4 min/s) and wave-8 179.8 min in 26.0 s (6.9 min/s), so wave-32 sits between them; the pass swallows whatever is READY and age does not choose the pass.

F2. **Inside the pass, filing batch still sets the cycle to within 0.02 min.** The dense 18:21Z batch lands git32/git49 (filed 6 s apart) at 68.12/68.10 min though their filings are 2 h 40 m apart in absolute age; the cohort's entire 355.32-min spread is between-batch (wave-16's invariance holds on wave-32's 6 batches).

F3. **The classifying clock is board age at the pass, and filing hour fails both tests.** Within wave-32 the 18:xx hour spans 49.88-68.12 min while the filing day spans 22.83-378.15 min; across waves the same 10:xx hour is 20.9-25.2 min (wave-6), 126.0 min (wave-8) and 245.33-255.03 min (wave-16) — 12.2x. Board age fixes each row's cycle at filing and is measurable in-clone; filing hour is not.

F4. **The pass is age-blind.** Oldest row (git47, 378.15 min) landed 5th of 8; youngest (git17, 22.83 min) landed last; commit order ages 173.45, 183.37, 140.65, 68.12, 378.15, 68.10, 49.88, 22.83 are not monotone. Age at the pass predicts nothing about which pass a row enters.

F5. **No single no-land zone bisects wave-32, and carried widths do not transfer.** The widest empty interval is 183.37-378.15 min (194.78 min) and the second is 68.12-140.65 min (72.53 min); wave-16's zone was 192.97 min, wave-8's 87.0 min, wave-6's 85.8 min — widths differ as much as positions, so no zone width is stored. Clusters: fast 22.83-68.12 min (n=4), mid 140.65-183.37 min (n=3), outlier 378.15 min (n=1).

F6. **Both carried slow constants misfire on wave-32.** Wave-6's 170-min re-route constant would have fired on git19 (173.45), git14 (183.37) and git47 (378.15) — 3/8 rows — 3.45-208.15 min before they actually landed in the same 23-s pass. Wave-8's 201-min threshold fires on git47 only (1/8, 176.78 min early). The first constant with zero re-routes is > 378.15 min, a number this row recommends not storing (F5).

F7. **The claim leg stays NIC; the bound tightened on the fast side only.** Board age bounds claim->landed (E1): git17 <= 22.83 min (tight — a row claimed near its seat's wake has a true cycle near its board age), git47 <= 378.15 min (loose — a row claimed 30 min pre-pass has a true ~30-min cycle inside a 378-min bound). Only the banding survives the missing claim leg; the slow point values do not. Commit->note lag: <= 212 s (2.27-3.53 min union over four waves).

F8. **The fill was 8 of 8 seats.** All 8 cohort seats read zero-open at this row's probe (E2), each getting a replacement study row (this row filed 19:41:28Z, E8) — a landing wave empties exactly the seats that landed, when every landing seat is zero-open. This row is git12's own replacement row; it is not landed in this clone and is not a cycle observation.

## Ranked recipe: sizing a wave row's cycle and calling it slow (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size the expected wait from the row's board age at the pass (landing commit minus the row's filed stamp), read the slow cut off that pass's own widest empty interval, and never carry a number from the previous wave. A row at board age inside an empty interval is not stuck: expect it at that pass's observed max (378.15 min in wave-32), not at a constant. Re-route only after the pass closes plus its commit->note lag plus one more pass interval, and only past the pass's own observed max.** | Wave-32 n=8: median 104.38 min (describes zero rows), min 22.83 (git17), max 378.15 (git47), spread 355.32 min, widest empty interval 183.37-378.15 = 194.78 min, second 68.12-140.65 = 72.53 min, batch spread <= 0.02 min (18:21Z). Zone widths 85.8 (wave-6) -> 87.0 (wave-8) -> 192.97 (wave-16) -> 194.78 (wave-32) prove no width carries; filing-hour bands give 22.83-378.15 across the day and 12.2x across waves for the same 10:xx hour, so no hour rule classifies. |
| 2 | **Split the legs when reporting: quote filed->commit (measured, tier D/C) and commit->note separately as their own clocks, and label claim->landed a bound while claim instants are NIC. Never quote one point.** | Every number here is filed->commit. Bound tightness: fast rows <= 22.83 min (git17, n=1 fast anchor), mid rows <= 183.37 min (n=3), outlier <= 378.15 min (git47). Commit->note lag <= 212 s (2.27-3.53 min union over four waves); wave-32's 23-s commit window against a bracket means per-row note lags are unscanned and every note-anchored value is a bracket. |
| 3 | **Read each pass's own gaps; call a row slow only past the pass's own observed max, after the pass closes plus lag plus one pass interval. Age does not predict pass membership.** | Oldest row git47 (378.15) landed 5th of 8, youngest git17 (22.83) last — commit order not monotone in age (F4). Wave-16's aged rows skipped 2 observed passes each; recent rows landed first pass. Re-route past the zone, never inside it. |
| 4 | **Keep the claim clock and the per-row note clock in the hub export: stop dropping event `at` in `notes_of`, and add a first-claim reducer.** | `burst/supervisor.py:102-106` drops event `at` (verified this run); the claim POST (:93-94) stamps nothing. Existing debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited not re-claimed. Direct clocks would replace the <= 378.15-min slow bound with a point and the <= 212-s bracket with a per-row lag. |
| 5 (REJECTED) | **Classify by filing clock hour (carry any wave's batch rule verbatim) or carry a slow constant (170 min from wave-6, 201 min from wave-8) or classify by seat identity.** | Rejected on this cohort's numbers: 18:xx filings = 49.88-68.12 min vs 13:xx = 378.15 vs 19:xx = 22.83 (same hour, no stable age); 170 min re-routes 3/8 rows 3.45-208.15 min before they landed in the same pass; 201 min re-routes 1/8 (git47) 176.78 min early; first zero-re-route constant > 378.15 min; commit order alternates young/old (oldest 5th, youngest last), so seat adds nothing beyond the filing stamp. |

Winner: rule 1. It is the only rule that sizes this cohort on the clock fixed at filing and measurable in-clone (board age, n=8: 22.83-378.15), reads the slow cut off the pass's own widest empty interval (194.78 min), and carries nothing from wave-6/wave-8/wave-16 (their zones 85.8/87.0/192.97 min all differ from wave-32's 194.78). Rules 2-4 sequence and instrument it; rule 5 is rejected on this cohort's own numbers.

### Measurable check (falsifier for the next wave)

Run the same method on the next landing wave and record per row: row id, filed (D), carrier commit (M), board age, filing batch, gap to the next-older row, commit order vs age. Rule 1 predicts: (a) rows whose board age falls inside the pass's widest empty interval are still open at the pass with no re-route issued inside the zone; (b) the first re-route past the zone lands only on rows whose board age exceeds that pass's observed max; (c) no filing-hour rule is quoted as a cycle estimate at any probe; (d) commit order is not monotone in board age (age-blind pass). Three falsifiers: (a) a re-route issued inside a zone for a row that later lands in that pass — the rule misfired; (b) a filing-hour rule quoted as a cycle estimate — refuted by F3's 12.2x; (c) commit order monotone in age — the age-blind reading fails and the mechanism must be re-read (E1, unscanned).

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC.** Per-row `claimed_at`, SEEN and READY instants are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; the claim POST at :93-94 stamps nothing, re-read 2026-12-14). Every cycle here is filed->commit, an upper bound on claim->commit. For git17 the bound is <= 22.83 min and the classification is unaffected; for git47 the bound is <= 378.15 min and the true claim->commit could be far shorter. Only the banding, not the slow point values, survives the missing claim leg.
- **Landing times are git commits, not LANDED notes.** The commit->note lag is a bracket from four dated anchors (139-181 s n=4 wave 5; 159 s n=1 wave 6; 175-188 s wave 7; 136-212 s n=8 wave 8). Wave-32's hub window is not stated by the brief; the [136, 212]-s bracket applied gives hub flips complete by 19:33:10Z latest and probe ∈ [19:33:10Z, 19:41:26Z]. Per-row note lags inside wave-32 are unscanned and every note-anchored value is a bracket.
- **The wave-32 cohort is reconstructed from git** (8 commits, one per seat, each the unique carry commit for its row id, all ancestors of BASE 04433be) and matches the brief's 8 seats and window; labelled a reconstruction, not a hub join. No board export exists in this clone. A row claimed in the 19:29Z pass that landed later, or a seat whose row landed without a carrier commit here, would be invisible; non-git seats are unscanned.
- **Comparison cohorts (wave-6 n=13, wave-8 n=8) are quoted from their own studies, not re-measured here;** their per-row values inherit those files' own clocks and limits. Wave-32 data from git2's same-cohort study (R1) is used as corroboration of the shared deltas only; git2's pickup-law analysis is its own facet and is not duplicated.
- **One wave, one date (2026-12-14), n=8.** The 194.78-min widest interval, the 22.83-68.12 fast cluster and the 378.15 outlier are this cohort's observation; n=8 bands are descriptive, and even the gap-width reading must be re-tested at the next pass rather than stored (F5).
- **Board age is not pass membership** (F4): this study claims only the cycle length inside the pass a row actually entered; git46's rejected rule that age orders the pass (2026-12-14) is cited and not revived.
- **The probe counts (claimed16/todo30/blocked15, doubles git1,9,10,13,16,21,24,27,34,40,41,42, zero-open git2,12,14,17,19,32,47,49, BASE 2026-12-14T14:38:32-05:00, scoped landed >= 1815) are this row's brief's own, quoted verbatim and never re-derived; "doubles" is undefined in-clone and is not counted.** Seat-level second rows belong to other facets and are not analysed here.
- **The emptying mechanism per seat (routing-out vs lease-expiry) is unresolved** per the brief's own attribution line; the 3 HELP originals (git2, git14, git19) are cited per the brief, not edited and not re-judged; the hub event log that discriminates is NIC (F5's point in git2's study applies here too).
- **Seat score is unmeasurable in-clone** (git4's debt, cited); no score predictor is claimed.
- **Sibling overlap, bounded:** claimed->land cycle time is owned per wave by git4 (2026-12-14T04:13Z), git5 (wave-6, n=13), git11 (wave-8, n=8; wave-16, n=6) and this file (wave-32, n=8); this file adds wave-32's n=8 distribution, its two large empty intervals, and its filing-hour test. The other seven fill8-cycle439 replacement studies (git2, git14, git17, git19, git32, git47, git49) land their own facets on their own rows — cited as context, never duplicated; their landed numbers supersede tier-B parts here when they land.
- **This study is "study only" per the brief:** it changes no other file, owns no engine/bot behaviour, and contains no keys, tokens, account ids or names of people, accounts or companies. The 8 replacement rows' own board ages (filed after 19:29:38Z, this row at 19:41:28Z) are not yet measurable in this clone and are not reported.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612141941287a2a84` (fill8 cycle439; wave-32 probe claimed16/todo30/blocked15; zero-open git2,12,14,17,19,32,47,49; doubles git1,9,10,13,16,21,24,27,34,40,41,42; blocked15/14-seat HELP originals; scoped landed >= 1815; BASE 04433be; emptying attribution routing-out/lease-expiry) | 2026-12-14 | B | Row set, probe mix, cross-cuts, BASE |
| S2 | `git log --all` wave-32 train commits: 73317f7 14:29:15-05:00 (git19), 42c5ffd 14:29:20-05:00 (git14), 056e2a9 14:29:22-05:00 (git2), 93427ad 14:29:25-05:00 (git32), 303bf21 14:29:28-05:00 (git47), ea07e35 14:29:30-05:00 (git49), 3e021ab 14:29:36-05:00 (git12), 53dd4b8 14:29:38-05:00 (git17); count in the 14:29Z minute = 8; all ancestors of BASE 04433be (committer 14:38:32-05:00); each row id a unique `--grep` hit | 2026-12-14 | M | Landed stamps, R1 table, train span |
| S3 | Row-id decodes: t_2612141311192848cc = 13:11:19Z; t_261214162558ea47de = 16:25:58Z; t_261214163548ea22b9 = 16:35:48Z; t_26121418211880e316 = 18:21:18Z; t_261214182124cd53b3 = 18:21:24Z; t_261214183943cd4db4 = 18:39:43Z; t_2612141906481ea685 = 19:06:48Z; t_261214170843dcea1f = 17:08:43Z; t_2612141941287a2a84 = 19:41:28Z | 2026-12-14 | D | Filed stamps, batches, E8 |
| S4 | `studies/git2-refill-claim-latency-wave32-1214.md` (git2, 2026-12-14): same-cohort R1 filed->landed deltas (median 6 263 s = 104.38 min; carried/fresh 3.02x; pickup fit -22.02 + 20.33 × idx, R2 = 0.9892, n=8) — independent corroboration of the shared deltas; git2's pickup-law facet not duplicated | 2026-12-14 | P | Corroboration of E5, cited not duplicated |
| S5 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14): n=6, board ages 22.68-255.03 min, zone 192.97 min, batch spread <= 0.12 min, 12.2x filing-hour disagreement, quantile method `statistics.quantiles(n=4)` exclusive, commit->note union 115-212 s | 2026-12-14 | P | Method template, zone/width comparison, clock test |
| S6 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14): n=13, board ages 20.9-169.1 min, zone 85.8 min, 170-min re-route constant | 2026-12-14 | P | Comparison cohort, carried-constant test |
| S7 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14): n=8, board ages 20.6-200.4 min, zone 87.0 min, 201-min threshold | 2026-12-14 | P | Comparison cohort, carried-constant test |
| S8 | `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40` (git4, 2026-12-14): three-clock split; -05:00 committer-offset trap (5 h if unconverted) | 2026-12-14 | P | Time-field tiers, offset trap |
| S9 | `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14): claim instant NIC; `notes_of` drops event `at`; first-claim reducer debt | 2026-12-14 | P | Claim-leg NIC boundary |
| S10 | `studies/git15-seat-claim-age-distribution-wave30-1214.md` (git15, 2026-12-14): wave-numbering key (zero-open list matches landing train); commit->hub bracket [136, 212] s with prior points 139-181 s (wave 5), 159 s (wave 6), 175-188 s (wave 7) | 2026-12-14 | B | Wave key, lag bracket, wave-32 probe window |
| S11 | `studies/git23-verdict-wave7-ordering-1214.md:102,110` (2026-12-14): committer order never quoted as hub order; relay offset never a per-row clock | 2026-12-14 | M/B | Clock-pooling prohibition |
| S12 | `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14): pass-plus-lag slow call; rejected age-orders-pass rule | 2026-12-14 | P | Lag anchor, pass mechanics |
| S13 | `studies/git29-fix-to-landed-wave20-1214.md:154` citing `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14): Spearman rho +0.101 filing vs land order (n=15), pass age-blindness | 2026-12-14 | P | F4 age-blind corroboration |
| S14 | `burst/supervisor.py:93-94,102-106` (re-read 2026-12-14): `notes_of` keeps `{by, note}`, drops event `at`; claim POST stamps nothing | 2026-12-14 | code | NIC boundary, rule 4 |
| S15 | `tests/test_git48_landed_seat_refill_lag_1214.py` (2026-12-14): tier-D decode wording, "first 12 digits of `t_…` are `YYMMDDHHMMSS` UTC" | 2026-12-14 | P | Decode method |
| S16 | `studies/git32-fix-landed-recovery-wave32-1214.md` (git32, 2026-12-14): sibling allocation — FIX->landed recovery on the differently-scoped 2026-12-12 burst_lander wave also labeled wave-32; never merged into this file's cohort | 2026-12-14 | P | Stand-down scope boundary |
| S17 | `docs/MASTER_GOAL.md:3-5` (read 2026-12-14): the board's own goal | 2026-12-14 | B | Goal quote |

Dated sources inside their class: S1-S17, all dated 2026-12-14, inside the 60-day tool / 2-year method thresholds at the 2026-12-14 reference date. Proven math (flagged, not counted): ordinary median of stated n; exclusive quantiles (`statistics.quantiles(n=4)`); elapsed-time arithmetic against stated bounds; per-row ages 22.83/49.88/68.10/68.12/140.65/173.45/183.37/378.15 min; 355.32 = 378.15 - 22.83; 194.78 = 378.15 - 183.37; 72.53 = 140.65 - 68.12; 104.38 = 6 263 s / 60; 12.2x = 255.03 / 20.9 (wave-16's figure, cited); flow arithmetic (a stock changes only by entries minus exits).

## CHECK

Brief CHECK: `test -f studies/git12-claimed-to-land-cycle-time-wave32-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-claimed-to-land-cycle-time-wave32-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git12-claimed-to-land-cycle-time-wave32-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git12-claimed-to-land-cycle-time-wave32-1214.md` added (the pre-existing harness `opencode.json` edit is left unstaged and never committed).

CHECK output (filled from this run):

- `test -f studies/git12-claimed-to-land-cycle-time-wave32-1214.md` → OK (file present).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-claimed-to-land-cycle-time-wave32-1214.md` → `67` (>= 5 required; 36 dated source lines inside the Sources section plus dated stamps throughout).
- `python3 tools/study_freshness_check.py studies/git12-claimed-to-land-cycle-time-wave32-1214.md --today 2026-12-14` → exit 0: `studies/git12-claimed-to-land-cycle-time-wave32-1214.md: dated=36 oldest=2026-12-12 reference=2026-12-14`, no STALE line.
- `python3 -m pytest -q` → `5727 passed, 4 skipped, 409 xfailed in 70.43s`, exit 0 (identical to the pre-row baseline; this row adds no code).
- `git status --porcelain` → ` M opencode.json` (pre-existing harness edit, not row work, never staged) and `?? studies/git12-claimed-to-land-cycle-time-wave32-1214.md` (this file).

## FILES

studies/git12-claimed-to-land-cycle-time-wave32-1214.md (new, this file only)
