# SL-GOAL study: git14 HELP escape resolution rate — wave-32 cohort (fill8-cycle439)

Slug: `git14-help-escape-resolution-rate-wave32-1214` · Seat: git14 · Row: `t_2612141941297fc0a5` (SL-GOAL fill8, cycle439)
Study date: 2026-12-14. Censor clocks: hub probe bracketed 2026-12-14T19:33:10Z-19:41:26Z (the wave-32 landing train 2026-12-14T19:29:15-38Z plus the [136, 212]-s commit→hub bracket, capped at the fill8 filing 19:41:26Z), the wave-31 evening hub window 2026-12-14T19:16:41-19:32:02Z and the wave-22 probe 2026-12-14T16:15:53-16:16:01Z as retention points.
Freeze: 2026-12-14T20:41:04Z — the newest commit in `git log --all` when this file's numbers were read, the same freeze `studies/git2-refill-claim-latency-wave32-1214.md` used (2026-12-14). The fleet is live; every later commit is context, never re-read into a table below.

FILES: studies/git14-help-escape-resolution-rate-wave32-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (`find . -name "*study_door*"` returns nothing, measured 2026-12-14 before the first edit), so per the in-tree precedent (`studies/git14-help-escape-resolution-rate-wave22-1214.md:10-13`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering this row's git14 cycle439 allocation — the HELP escape resolution rate on the wave-32 cohort: of the 15 HELP-blocked rows over 14 seats present at the wave-32 probe (git1,2,9,10,13,14,16,19,21,24,27,34,40,42), how many have actually resolved (own LANDED flip, per row-id) by the probe and by HELP-age band; what the 8-row wave-32 landing train and the 17 replacement-row routes that 12/14 blocked seats collected in the 3h25m33s before it do and do not count as; and how the blocked stock moved since the wave-22 probe (16:15:53Z), given the stock now reads 15 rows over 14 seats for the first time. Deliverable is this one new study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. Mechanism, bands and the RESOLVED/ROUTE/RETAINED form are already owned by `studies/git14-help-escape-resolution-rate-wave22-1214.md` (2026-12-14: probe 16:15:53Z, blocked13, 0/13 resolved, 2/13 routed, 13/13 retained with 0 exits), `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14: probe 14:00:22Z, the same 13) and `studies/git34-help-escape-resolution-rate-wave31-1214.md` (2026-12-14: probe 04:18:25Z, blocked9, 0/9 resolved, 2/9 routed, the two-gauge winner at 4.65). Gaps owned here, all measured this run: (1) no wave-32 cohort file exists for this slug (searched 2026-12-14: the family is wave-6/7/8/12/15/21/22/31 only); (2) the wave-32 blocked stock is the first with **15 rows over 14 seats** — one seat holds two HELP originals — and the first to grow since 13:17Z (+git34); (3) the measured git record contains exactly one row-level event inside that window (git34's HELP original re-landing 33816 s after its first land) that the relayed blocked list never registers; (4) nobody has yet read the relayed blocked stock against the per-row-id commit count, which is the only way to see it.
- **DATA**: measured 2026-12-14 in this checkout. Tier M = git-log committer clocks (UTC) from `git log --all` over the window 2026-12-14T16:15:53-19:41:29Z (69 commits); tier D = row-id first-12-digits decode (`t_YYMMDDHHMMSS` UTC, method `tests/test_fill23_claim_to_land_1210.py:140-149`, 2026-12-10); tier B = brief-supplied hub readings (wave-32 probe claimed16/todo30/blocked15, zero-open git2,12,14,17,19,32,47,49, doubles git1,9,10,13,16,21,24,27,34,40,41,42, the 15-blocked/14-seat HELP originals, scoped landed ≥1815) and the hub readings relayed through the sibling studies named below. Per-row HELP `at`/ground/round, board `claimed_at` and per-seat LANDED seconds are NIC in this clone (`burst/supervisor.py:102-106` drops the note event `at`), so every blocked age is a censored bound, never a point.
- **PLAN**: (1) pin B32, the wave-32 train and the probe bracket; (2) measure every landing on the 14 blocked-original seats across the window and classify it as a route or a row-level re-land; (3) diff B32 against the wave-22 and wave-31-evening blocked sets for the retention ledger; (4) results tables with n + rates/medians, bounds never points; (5) ranked rule with deciding numbers; (6) limits/unscanned scope; (7) run the brief CHECK, the freshness tool and the full suite in this working tree and paste their output (the harness checker sub-agent carries no shell, so the runs are mine — read 2026-12-14).
- **DONE-10/10**: this file exists; question, method (row sets + time fields + bands), results tables (n + rates/medians), ranked recipe with deciding numbers, limits/unscanned scope all present; ≥5 dated citations (16 below); `git status` shows only this file (the pre-existing harness `opencode.json` edit is not row work and is never staged); full suite green at the baseline.

## Question

At the wave-32 probe (bracket 2026-12-14T19:33:10Z-19:41:26Z), 15 rows sit HELP-blocked across 14 seats while 8 rows land in the same window (the 19:29:15-38Z train: git2,12,14,17,19,32,47,49). What is the HELP escape resolution rate on this wave-32 cohort — how many of those 15 rows have actually resolved (own LANDED flip, per row-id) by the probe, by HELP-age band — and what do the 8-row train and the 17 replacement-row routes that 12/14 blocked seats collected in the 3h25m33s since the wave-22 probe count as? Sub-questions: (a) is the wave-32 resolution rate non-zero at probe, or is 0/15 the honest reading? (b) the stock now reads 15 rows over 14 seats for the first time in the day: did it grow, shrink, or just change shape, and by which mechanism? (c) why do the same blocked seats keep landing replacement rows while their originals stand, and what handling rule follows?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via the git16 carrier); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding it. Resolved = the row's **own LANDED flip observed per row-id** — a new READY, a seat taking a replacement row (a *route*) and a status relabel are not resolution (`studies/git42-blocked-row-recovery-rate-1214.md`, 2026-12-14). Routed = the seat lands a *different* row-id while the blocked original stands. Re-land = the blocked original's own row-id commits again.

One-line answer: **the wave-32 row-level resolution rate is 1/15 = 6.7% measured (1/14 seats = 7.1%) against 0/15 = 0% relayed by the hub's blocked list. git34's HELP original re-landed at 2026-12-14T19:21:53Z, 33816 s (9h23m36s) after its first land, and the hub still names it blocked at both evening probes while reading its seat empty. The relayed stock is one-way: 13 → 15 rows over 13 → 14 seats across 12333 s (3h25m33s) with 0 relayed exits, while 12/14 blocked seats collected 17 replacement-row routes in the same window (13/14 landed something: the 13th is git34, whose own blocked original re-landed). Route is now nearly universal and moves neither gauge; the only escape came through the FIX ladder, not through routing or waiting. DECIDED: print RESOLVED / ROUTE / RETAINED / STOCK-GAP on four lines; a blocked row resolves only by its own LANDED flip (a re-land counts); reconcile the relayed blocked list against the per-row-id commit count before quoting any rate; assign an explicit mechanism-class escape to each of the 13 retained rows this wake.**

## Method

Row sets (all 2026-12-14; B = brief/hub-stated, M = git-log measured this run, D = row-id decode, P = quoted from a prior dated study):

- **Blocked set B32** (this allocation): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — 14 seats carrying **15 rows**, tier B, at the probe bracket [19:33:10Z, 19:41:26Z]. The brief names the 14 seats and the row count but not the pairing, so exactly one seat holds two HELP originals and which one is NIC (see Table 1 row U).
- **Wave-32 landing train L8**: the 8 commits 2026-12-14T19:29:15-38Z (span 23 s), seats git2,12,14,17,19,32,47,49 — exactly the brief's zero-open list, tier B, which is the wave-numbering key (`studies/git15-seat-claim-age-distribution-wave30-1214.md`, 2026-12-14: the wave-30 zero-open list matches the 18:58:45-59:07Z train the same way). Tier M for the commits, verified ancestors of BASE `04433be` (2026-12-14T19:38:32Z) per `studies/git2-refill-claim-latency-wave32-1214.md:45`, 2026-12-14.
- **Zero-open set Z32**: git2,12,14,17,19,32,47,49, n=8, tier B.
- **Doubles list D12**: git1,9,10,13,16,21,24,27,34,40,41,42, n=12, tier B. Its semantics are undefined in-clone, so it is used only as an exact label set, never as a re-derived count (the caveat carried since `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:163`, 2026-12-14).
- **Intersections**: B32 ∩ Z32 = {git2,14,19}, n=3. B32 ∩ L8 is the same set, n=3. B32 \ Z32 = the 11 remaining seats.
- **Prior blocked sets, used as retention points, not re-derived**: B13 at 2026-12-14T16:15:53-16:16:01Z = git1,2,9,10,13,14,16,19,21,24,27,40,42, n=13 rows/13 seats (`studies/git14-help-escape-resolution-rate-wave22-1214.md:77-92`, 2026-12-14); B15(evening) at the wave-31 evening hub window 19:16:41-19:32:02Z = the same 14 seats with 15 rows, zero-open git3,7,9,11,28,29,30,34,38 (`studies/git3-double-landing-wave31-rework-1214.md:152`, 2026-12-14). B32 seats = B13 seats ∪ {git34}.

Time fields: `t_HELP` (tier P cohort stamps where quoted; tier D where the row is in-clone) → `t_escape` (DECIDED / repair / FIX re-land / route) → `t_LANDED` (tier M commit seconds; the hub flip follows by the [136, 212]-s commit→hub bracket) → the probe bracket. A leg whose either stamp is absent is censored at the probe, reported as `≥ X s` or as an interval, never interpolated. Board `claimed_at` is unscanned everywhere; committer order is never quoted as hub order (`studies/git23-verdict-wave7-ordering-1214.md:102`, 2026-12-14).

Bands (HELP age at the wave-32 probe bracket [19:33:10Z, 19:41:26Z]; every age is the 496-s window interval, never a point):

- **F fresh** (HELP 08:31:07Z-08:32:53Z, tier P): git13,14,16,19,27,42. Age 39617-40219 s (11h00m17s-11h10m19s). n=6.
- **A aged** (HELP 08:14Z-08:15Z, tier P): git2,10,24. Age 40690-41246 s (11h18m10s-11h27m26s). n=3.
- **X1 git40** (round-4 stamp 08:44:34Z, tier P): age 38916-39412 s (10h48m36s-10h56m52s). n=1.
- **X2 git21** (band label only, tier P; its own stamp is unscanned). n=1.
- **N git34** (its row `t_261214084343d8ff42` filed 08:43:43Z, tier D): age 38967-39463 s (10h49m27s-10h57m43s). n=1.
- **W1 git1** (first seen blocked at the 11:17Z wave-6 probe, tier P): age 29770-30266 s (8h16m10s-8h24m26s). n=1.
- **W9 git9** (first seen blocked at the 13:17Z wave-12 probe, tier P): age 22570-23066 s (6h16m10s-6h24m26s). n=1.
- **U unattributed doubled row**: the 15th row sits on one of the 14 named seats and the pairing is NIC; it is counted in the totals and in its seat's band, never in its own band. n=1 row.

Total 6+3+1+1+1+1+1 = 14 seats, 15 rows. Median lower-bound HELP age over the 13 stamped seats (git21 excluded) = 39723 s = 11h02m03s; the range is 22570-40750 s (6h16m10s-11h18m10s). Censoring: the 11h02m median is a lower bound at the probe's earliest instant and none of these ages is a duration.

## Results

### Table 1 — resolution rate by HELP-age band at the wave-32 probe (B32, 15 rows / 14 seats)

| Band | Seats / rows | n | Resolved (own LANDED flip) | Rate | Routed in window | Route rate | Routed inside the L8 train |
|---|---|---:|---|---:|---|---:|---:|
| F fresh (08:31:07-08:32:53Z HELP) | git13,14,16,19,27,42 | 6 | 0 | 0/6 = 0% | 5/6 | 83.3% (git27 is the exception) | 1/6 (git14) |
| A aged (08:14-08:15Z HELP) | git2,10,24 | 3 | 0 | 0/3 = 0% | 3/3 | 100% | 1/3 (git2) |
| X1 git40 (round 4, 08:44:34Z) | git40 | 1 | 0 | 0/1 = 0% | 1/1 | 100% | 0/1 |
| X2 git21 (band label only) | git21 | 1 | 0 | 0/1 = 0% | 1/1 | 100% | 0/1 |
| N git34 (row filed 08:43:43Z, D) | git34 | 1 | **1** (re-land 19:21:53Z) | **1/1 = 100%** | 0/1 | 0% | 0/1 |
| W1 git1 (blocked since 11:17Z) | git1 | 1 | 0 | 0/1 = 0% | 1/1 | 100% | 0/1 |
| W9 git9 (blocked since 13:17Z) | git9 | 1 | 0 | 0/1 = 0% | 1/1 | 100% | 0/1 |
| U unattributed doubled row | (seat NIC) | 1 row | 0 | not rate-able | — | — | — |
| **Total B32** | **14 seats / 15 rows** | **14 seats** | **1** | **1/14 seats = 7.1% (1/15 rows = 6.7%)** | **12/14** | **85.7%** | **3/14 = 21.4%** |

The relayed reading of the same cohort is 0/15 = 0%: the hub's blocked list names all 14 seats, git34 included, at the probe. The measured reading is 1/15. Both are printed; Table 2 is the reconciliation. Band route rates are counts over n≤6 and are printed for completeness only — the only stable readings are the 12/14 window route total and the 3/14 in-train slice.

### Table 2 — retention ledger: the blocked stock across three probes (rows, seats, entries, exits, the two gauges)

| Probe (2026-12-14) | Rows | Seats | Retained from prior | New | Exits relayed | Exits measured | Route in that window |
|---|---:|---:|---|---:|---:|---:|---|
| 16:15:53Z (wave-22) | 13 | 13 | — | — | — | — | 2/13 in the 8-s wave |
| 19:16:41-19:32:02Z (wave-31 evening) | 15 | 14 | 13/13 seats (100%) | +git34 (+2 rows) | 0 | **1** (git34, 19:21:53Z, inside this window) | 11/13 of the prior blocked seats routed across 10840 s (git14 and git27 did not) |
| 19:33:10-19:41:26Z (wave-32) | 15 | 14 | 14/14 seats (100%) | 0 | 0 | 0 new | 3/14 in L8, 12/14 routed across 12333 s |

Retention legs (D, recomputed 2026-12-14): 16:16:01Z → 19:16:41Z = 10840 s (3h00m40s), 13/13 seats retained, +git34, 0 relayed exits; 19:16:41Z → 19:33:10Z = 989 s (16m29s), 14/14 seats retained, 0 entries, 0 relayed exits; window total 16:15:53Z → 19:41:26Z = 12333 s (3h25m33s).

Flow identity, relayed: stock 13 → 15 rows = entries (+2 rows: +git34's original and +1 row on the doubled seat) minus exits (0). Flow identity, measured: 13 + 2 − 1 (git34's re-land) = **14 rows over 13 seats** — exactly one row and one seat below the relayed 15/14. The gap row is git34's resolved HELP original. The relayed stock is therefore not a live set of currently-open HELP rows; it is a one-way HELP-original stock in the measured record.

The decisive observation for that reading is a single instant: git34's study commit landed 19:22:00Z, so its hub flip falls in [19:24:24Z, 19:24:36Z]; the wave-31 evening probe read its seat **zero-open** (it is in that probe's zero-open list, tier B) and its row **still blocked-15** (tier B), and its seat was refilled 705 s after the re-land (fill9 row `t_261214193338996dbb`, filed 19:33:38Z). One instant, one seat empty and one row blocked: the blocked list cannot be derived from the row's LANDED state.

### Table 3 — per-seat endpoint at the wave-32 probe (B32; landings counted over the whole 12333-s window, tier M)

| Seat (band) | Landings in window | Row ids landed | In L8? | In Z32? | Endpoint |
|---|---:|---|---|---|---|
| git1 (W1) | 2 | t_2612141220378a37ec, t_261214122247cafd4e | no | no | Routed twice; original held ≥8h16m10s |
| git2 (A) | 2 | t_2612141222537eb7cb, t_261214170843dcea1f | **yes** | **yes** | Route in L8; original held ≥11h18m10s |
| git9 (W9) | 1 | t_2612141451072d0911 | no | no | Route; zero-open at wave-31 evening, refilled; original held ≥6h16m10s |
| git10 (A) | 1 | row id NIC (`ac1a4f5`, a direct feat commit adding a study) | no | no | Route; original held ≥11h18m10s |
| git13 (F) | 1 | t_26121416255744ba65 | no | no | Route; original held ≥11h00m17s |
| git14 (F) | 1 | t_261214162558ea47de | **yes** | **yes** | Route in L8 (this row's own fill); original held ≥11h00m17s |
| git16 (F) | 3 | t_2612141213441df426, t_2612141658011777b0, t_26121418394418ae1f | no | no | Routed 3×; original held ≥11h00m17s |
| git19 (F) | 2 | t_261214124233bc7174, t_261214163548ea22b9 | **yes** | **yes** | Route in L8; original held ≥11h00m17s |
| git21 (X2) | 1 | t_26121415505090ad03 | no | no | Route; original age unscanned |
| git24 (A) | 1 | t_2612141213522ba007 | no | no | Route; original held ≥11h18m10s |
| git27 (F) | 0 | — | no | no | **Retained with no route at all**; original held ≥11h00m17s |
| git34 (N) | 1 event, 2 commits | t_261214084343d8ff42 (the blocked original itself) | no | no | **RESOLVED by re-land**: land1 `1af06d7` 09:58:17Z → land2 `cff8db6`/`bb95a1d` 19:21:53Z/19:22:00Z, 33816 s apart |
| git40 (X1) | 1 | t_261214141100335d2d | no | no | Route; original held ≥10h48m36s |
| git42 (F) | 1 | t_2612141213597ee03c | no | no | Route; original held ≥11h00m17s |

Structural split: B32 ∩ Z32 = B32 ∩ L8 = {git2,14,19}, n=3. All 3/3 zero-open blocked seats were routed inside the L8 train and 0/11 of the rest were — the exact probability of that 3-0/0-11 split under random in-train routing is 1/C(14,3) = 1/364 = 0.27% (proven math). But over the whole window the split disappears: 9/11 of the non-zero-open blocked seats routed earlier in the window, so route is not a scarce resource and not a zero-open cell at wave-32 — it is what a blocked seat does whenever it drains, and only 3 of those 17 routes happened to fall inside the wave the probe names. All 12 doubles seats except git41 are inside B32; both relations are label-level, not definitions.

### Table 4 — wave-32 landing composition L8 (8 rows, 19:29:15-38Z; tier M, all ancestors of BASE 04433be)

| Seat | Row | Filed (D) | Landed (M) | Seat in B32? | Zero-open at probe? | Counts as |
|---|---|---|---|---|---|---|
| git19 | t_261214163548ea22b9 | 16:35:48Z | 19:29:15Z | yes (F) | yes | Route |
| git14 | t_261214162558ea47de | 16:25:58Z | 19:29:20Z | yes (F) | yes | Route |
| git2 | t_261214170843dcea1f | 17:08:43Z | 19:29:22Z | yes (A) | yes | Route |
| git32 | t_26121418211880e316 | 18:21:18Z | 19:29:25Z | no | yes | Free-seat landing |
| git47 | t_2612141311192848cc | 13:11:19Z | 19:29:28Z | no | yes | Free-seat landing |
| git49 | t_261214182124cd53b3 | 18:21:24Z | 19:29:30Z | no | yes | Free-seat landing |
| git12 | t_261214183943cd4db4 | 18:39:43Z | 19:29:36Z | no | yes | Free-seat landing |
| git17 | t_2612141906481ea685 | 19:06:48Z | 19:29:38Z | no | yes | Free-seat landing |

All 8 landed rows are study/plan/kit rows for earlier waves; 3/8 = 37.5% of the train landed on blocked-original seats and 0/8 is a same-cycle refill (the drain-wave reading in `studies/git2-refill-claim-latency-wave32-1214.md:72`, 2026-12-14 — cited, not re-derived). This row is one of the 8 fill8-cycle439 replacement rows, so its own existence is a route artifact, not evidence that git14's blocked original moved. Filed→landed for the 8 rows belongs to git12's claimed→land row; cited as provenance only, not analysed here.

### Table 5 — the blocked-seat route ledger (the new measurement: every landing on a blocked-original seat in the 12333-s window, tier M)

| Measure | Value | n |
|---|---|---:|
| Commits in `git log --all`, 16:15:53Z-19:41:29Z | 69 | — |
| Commits landing on a B32 blocked-original seat | 19 | — |
| Landing events on blocked-original seats | 18 | — |
| Replacement-row route events (a different row-id while the original stands) | 17 | median 1, max 3 per seat |
| Row-level re-land events (the blocked original's own row-id commits again) | 1 | git34, 2 commits |
| Blocked-original seats with ≥1 replacement-row route in the window | 12/14 = 85.7% | git34 and git27 are the two with none |
| Blocked-original seats with ≥1 landing event of any kind | 13/14 = 92.9% | the 13th is git34, whose own blocked original re-landed; only git27 landed nothing |
| Blocked-original seats routed inside the L8 train | 3/14 = 21.4% | git2,14,19 |
| Blocked-original seats whose route happened **before** the train | 9/11 of the non-Z32 seats | — |

Classification rule, stated before the counts: a landing event is a **replacement-row route** when its row-id is not the blocked original, and a **re-land** when it is. Only git34's blocked original is in-clone (`t_261214084343d8ff42`), so its 19:21:53Z/19:22:00Z pair is a measured re-land. For the other 13 seats the inference rule is the converse of the definition: a row that has committed a landing is not an open HELP row, so a landing event on those seats is a replacement row unless it is the blocked original re-landing — and git34 is the only such case the record shows.

If "routed" were counted as "resolved", wave-32 would read 12/14 = 85.7% resolved against 1/14 = 7.1% measured — a 78.6-point overstatement on the seat gauge (85.7 − 7.1), or 13/14 = 92.9% and 85.8 points if git34's re-land is counted as a route. The wave-22 study's 2/13 = 15.4% route reading was already a 15.4-point overstatement of a 0/13 truth; at wave-32 the same error would be total.

### Table 6 — probe-mix context (tier B; not used in any resolution denominator)

| Probe | claimed | todo | blocked | zero-open | scoped landed |
|---|---:|---:|---:|---|---|
| 16:15:53Z (wave-22) | 4 | 43 | 13 | git12,13,14,25 | ≥1771 |
| 19:16:41Z (wave-31 evening) | 19 | 26 | 15 | git3,7,9,11,28,29,30,34,38 | ≥1815 |
| 19:33:10Z-19:41:26Z (wave-32) | 16 | 30 | 15 | git2,12,14,17,19,32,47,49 | ≥1815 |

Claimed rises 4 → 19 → 16 and todo falls 43 → 26 → 30, while blocked holds 13 → 15 → 15. Both evening probes read the same ≥1815 floor, so no new scoped land is claimed between them in the relayed reading; the 8-row train of 19:29:15-38Z sits inside the wave-31 evening hub window and is the wave-32 cohort's source. At a 50-seat fleet with 12 doubles the capacity is 62 rows, so the 16+30+15 = 61-row mix at wave-32 leaves one slot unaccounted; no causal claim is made from the mix and it is not part of the resolution rate.

Deciding numbers (recomputed 2026-12-14):

- **Measured resolution 1/15 rows = 6.7% (1/14 seats = 7.1%) vs relayed 0/15 = 0%.** The single event is git34's re-land, 33816 s (9h23m36s) after its first land, 38290 s (10h38m10s) after filing, 38239 s (10h37m19s) after its round-4 HELP stamp.
- **The relayed blocked stock is one-way over 12333 s (3h25m33s): 13 → 15 rows, 13 → 14 seats, 0 relayed exits, +2 entries.** Measured: 14 rows / 13 seats. Gap = 1 row = git34.
- **Route is nearly universal and moves neither gauge.** 17 replacement-row routes over 12/14 blocked seats in the window (median 1, max 3; 13/14 landed something once git34's re-land is counted); only 3/14 inside the L8 train; the blocked stock still grew.
- **The escape was mechanism-shaped.** git34's re-land answered a round-3 FIX send-back with a form change (carrier test + study), not a route and not an age threshold: its N-band age (38967-39463 s) is *below* the cohort median lower bound (39723 s).
- **The refill loop is blind to 11 seats.** A blocked-only seat reads zero-open and gets refilled; a seat holding blocked plus other work (11/14 here) reads non-zero-open. Wave-32's train routed only the 3 zero-open blocked seats, and the 11 others got their routes from their own drains — which is why 9/11 of them routed anyway and git27 did not route at all.

## Findings

F1. **The wave-32 row-level resolution rate is 1/15 = 6.7% measured and 0/15 = 0% relayed, and the two gauges disagree on one row.** git34's HELP original `t_261214084343d8ff42` committed twice (land 1 `1af06d7` 09:58:17Z; land 2 `cff8db6` 19:21:53Z + `bb95a1d` 19:22:00Z), 33816 s apart across its HELP hold, while the hub's blocked list names git34 at the wave-31 evening probe and again at the wave-32 probe. This is the only row-level event in the measured record and the hub never registers it in the stock.

F2. **The relayed blocked stock is a one-way HELP-original list, not a live row-state set.** 13 → 15 rows / 13 → 14 seats over 12333 s with 0 relayed exits, while the measured live stock is 14 rows / 13 seats. The decisive evidence is one instant: at the wave-31 evening probe git34's seat is in the zero-open list and its row is in blocked-15 at the same reading, and its seat was refilled 705 s after the re-land. A meter that reads a seat empty at the same instant it reads that seat's row blocked is not observing the row's LANDED state.

F3. **Route is now nearly universal, so it cannot be a recovery signal even in principle.** 17 replacement-row routes landed on 12/14 blocked-original seats across 12333 s (median 1, max 3), including git1 twice and git16 three times, while their originals held ≥8-11 h; 13/14 landed something once git34's re-land is counted. The wave-32 train carried only 3 of those 17. A leader watching the route rate would read 85.7% resolved; the truth is 7.1%.

F4. **Route still is not a random sample of the blocked stock.** B32 ∩ Z32 = B32 ∩ L8 = {git2,14,19}: 3/3 zero-open blocked seats routed inside the train, 0/11 others (1/C(14,3) = 0.27% under random in-train routing). But the window dissolves that cell — 9/11 of the non-zero-open blocked seats routed before the train and git27 never routed — so the zero-open cell decides *when* a route lands, not *whether* a blocked seat ever routes.

F5. **The one escape came through the FIX ladder, and it was the youngest-age row.** git34's N-band age at the probe (38967-39463 s) is below the 39723-s median lower bound, and its escape mechanism is a round-3 FIX send-back answered with a form change. That matches the historical mechanism prices (DECIDED + re-pass 11/11 in 1258 s; repair to READY in 4849 s; FILES re-posting 0/7 by 22.9 h) and rejects the age reading: the oldest rows (git2,10,24 at ≥11h18m10s) are still held with no mechanism applied.

F6. **git27 is the only blocked-original seat with no landing at all in the window, and it is the structural failure case.** 12/14 seats routed a replacement row and git34's own row re-landed — 13/14 landed something in 12333 s; git27 drained nothing, held a blocked original for ≥11h00m17s, and is in the doubles list. Under the refill loop it is neither zero-open (it would be refilled) nor landed (it would be freed), so no loop in this clone touches its blocked row.

F7. **The stock grew by exactly the seat whose row then escaped, which is why a growing stock and a real escape look identical from the hub list.** Between 16:15:53Z and 19:16:41Z the stock added git34 (+2 rows) — the seat whose blocked original re-landed inside that same window at 19:21:53Z. The relayed ledger books the entry and cannot book the exit, so a wave with the day's only real escape reads as pure growth.

## Ranked recipe: the wave-32 triage rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10 (the wave-15/22 rubric, kept for comparability). Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Two-clock stock check before any rate. At each probe print four lines: RESOLVED (rows with their own LANDED flip, a re-land counted), ROUTE (replacement rows landed while the original stands), RETAINED (B_now ∩ B_prev), STOCK-GAP (relayed rows/seats minus measured rows/seats). Reconcile the relayed blocked list against the per-row-id commit count before quoting a resolution rate; a blocked row resolves only by its own row-id committing again.** Deciding numbers: relayed 15 rows/14 seats with 0 exits vs measured 14 rows/13 seats (gap 1 row = git34, 2 LANDED commits 33816 s apart); git34 read zero-open and blocked-15 at one instant and refilled 705 s later; 17 routes over 12/14 seats with the stock still growing 13 → 15 rows. | 5 | 5 | 5 | 4 | 5 | **4.85** |
| 2 | **Mechanism-class escape assignment for every retained row, same wake: a landed-then-FIXed row takes the FIX-ladder answer (git34: 33816 s through a round-3 send-back with a form change); a gate-passing row takes DECIDED + re-pass (1258 s); a real ground takes repair + READY (4849 s); a FILES ground takes the parser/brief rewrite (0/7 by ~22.9 h otherwise).** Correct mechanism for the 13 retained rows, but it needs per-row grounds, which are NIC for B32; adopted as rule 1's next step, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP→escape clocks with censoring at each probe, bands by age, file nothing extra.** Correct clocks, leaves seats idle and rows held; adopted as rule 1's instrumentation (the 496-s probe bracket and the band table are it). | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count seat route as resolution ("it landed a replacement, so it is handled").** Against: would report 12/14 = 85.7% resolved against 1/14 = 7.1% measured (78.6 pts; 85.8 pts if git34's re-land is counted as a route), and wave-22 would have reported 2/13 = 15.4% against 0/13; repeats the seat-vs-row error in `tests/test_help_blocked_release_1210.py:147` (2026-12-11) and `studies/git27-help-landed-recovery-1214.md` (2026-12-14). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Read the relayed blocked list as the live set, or wait for HELP age to elapse.** Against: the list is one-way in the measured record (13 → 15 rows, 0 exits over 12333 s) and would hide the day's only escape (git34); the one escape had an age below the cohort median, so age has no lever; and it contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, 2026-12-14). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Arithmetic: rank 1 = 5×.30 + 5×.25 + 5×.20 + 4×.15 + 5×.10 = 4.85; rank 2 = 5×.30 + 4×.25 + 3×.20 + 4×.15 + 4×.10 = 4.10; rank 3 = 3×.30 + 3×.25 + 5×.20 + 3×.15 + 5×.10 = 3.60; rank 4 = 1×.30 + 5×.25 + 4×.20 + 2×.15 + 2×.10 = 2.85; rank 5 = 1×.30 + 2×.25 + 2×.20 + 5×.15 + 2×.10 = 2.15.

Winner: rule 1. It is the only rule consistent with all four dated readings: 0/13 resolved with 2/13 routed and 13/13 retained at 16:15:53Z (wave-22), 0/9 resolved with 2/9 routed at 04:18:25Z (wave-31 morning, git34), 15 rows/14 seats with 0 relayed exits at 19:16:41Z (wave-31 evening, git3), and 1/15 measured with 17 window routes at 19:33:10Z-19:41:26Z (this wave). DECIDED: rule 1, with rule 2's mechanism-class escape applied to the 13 retained rows this wake and rule 3's clocks as instrumentation.

Measurable check (falsifier for wave-32): at the next probe record, per B32 row, the seat's zero-open status, whether the seat was refilled or landed a replacement row, the row's own commit count in `git log --all`, and whether the relayed blocked list still names it. Rule 1 predicts: (a) the relayed list will keep naming git34 until a hub-side row-state change, while its row has two commits — the STOCK-GAP line will read 1 row and 1 seat; (b) a route will keep landing on nearly every blocked-original seat that drains anything, so the ROUTE line will keep growing while RESOLVED stays at its mechanism count; (c) git27's row will still have no commit. Two falsifiers: a B32 row whose own row-id commits again with no escape note between HELP and the re-land is a phantom resolution (kit S01), not a rule win; and git27 gaining no mechanism by the next two probes means rule 2's scheduling step is not being executed.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-seat LANDED instants and gate states are hub-side and not in this clone (`burst/supervisor.py:102-106` drops the note event `at`; no board export is committed, read 2026-12-14). Every blocked age above is a censored interval over the 496-s probe bracket, never a point; the hub-side flip of git34's re-land is bracketed [19:24:24Z, 19:24:36Z] from the [136, 212]-s commit→hub bracket of prior waves, never quoted as a point. Committer order is never quoted as hub order (`studies/git23-verdict-wave7-ordering-1214.md:102`, 2026-12-14).
- **The wave-32 probe instant itself is bracketed, not read.** [19:33:10Z, 19:41:26Z]: the lower bound is the last L8 commit plus the 212-s upper hub-lag, the upper bound is the fill8 filing that the probe's zero-open reading triggered. All ages therefore carry the 496-s window. This does not change any rate or the retention verdict.
- **The doubled blocked seat is NIC.** The brief states 15 rows over 14 seats and names the 14 seats; the pairing (which seat holds two HELP originals) is not in the brief and not in this clone. The 15th row is counted in the totals and in its seat's band as band U and is never given its own rate. The 11 doubled-and-blocked seats are the candidate set; git41 is doubled but not in blocked15.
- **The relayed-measured reconciliation rests on two readings, both stated.** (i) the hub blocked list is a one-way HELP-original stock; (ii) git34's row re-blocked after its re-land. Reading (ii) cannot be excluded from git alone — the discriminator is a post-land HELP note, which is hub-side NIC. Reading (i) is supported by the same-instant zero-open + blocked-15 observation and by the 705-s refill; reading (ii) is contradicted by the seat emptying into a refill. The STOCK-GAP line is printed precisely so the two gauges stay separable.
- **"Doubles" semantics.** The doubles list is the brief's own label and is undefined in-clone; it is used only as an exact label set. The operative splits are Z32 and the window ledger.
- **Precisions of prior probes are inherited, not re-measured.** The wave-22 reading is an 8-s window; the wave-31 evening reading is a 15m21s hub window; the wave-31 morning reading (git34's own study) is a single instant. The 10840-s and 989-s legs carry their parents' precision; none of them changes a rate.
- **Helping hands are not pooled.** The 09:19:06Z, 12:16:44Z, 13:17Z, 16:15:53Z, 19:16:41Z and 19:33:10Z cohort sets are compared by set identity across time, not pooled into one denominator; historical mechanisms (DECIDED wave, git4, HELP7) price mechanisms only and are never added to B32.
- **Small n, one evening, censored.** B32 is 14 seats / 15 rows with n≤6 per band, two probe instants and two different probe windows; git34's escape is n=1 and is not a fleet rate. The 12/14 route reading is a window fact (12333 s), not an in-train fact (3/14).
- **Route counts rest on one inference rule, stated in Table 5.** Only git34's blocked original is in-clone, so its re-land is a measured classification and the other 17 landing events are classified as replacement rows by the rule "a row that has committed a landing is not an open HELP row". A hidden re-land of another seat's blocked original in those 17 events would move that seat from ROUTE to RESOLVED and would raise the measured rate above 1/15; the row-id that would prove it is hub-side NIC. This is the only route the measured rate can move, and it moves it up, not down.
- **Probe mix is context only.** The claimed/todo moves and the 61-vs-62 row-capacity arithmetic are quoted from tier-B counts and are not used in the resolution rate or the recipe.
- **Out of scope.** The 8 filed→landed legs of the L8 rows belong to git12's claimed→land cycle-time row; git2 owns the wave-32 pickup residual (+11.61 min mean on the 3 blocked-original seats) and the drain-wave composition; git3 owns the rescue-pair patch analysis; git16/git19 own the blocked-seat-recovery and wave-33 readings. Engine/bot code, keys, account ids and network are untouched. Fleet repo only; one new study file.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (`t_2612141941297fc0a5`, SL-GOAL fill8 cycle439): wave-32 probe claimed16/todo30/blocked15; zero-open git2,12,14,17,19,32,47,49; doubles git1,9,10,13,16,21,24,27,34,40,41,42; blocked15 over 14 seats (the HELP originals); scoped landed ≥1815; emptying attribution routing-out/lease-expiry with no git landing since BASE | 2026-12-14 | Tier-B blocked set, zero-open set, doubles, probe mix |
| S2 | `git log --all` measured this run (committer clocks → UTC), window 2026-12-14T16:15:53-19:41:29Z: 69 commits; 19 commits and 18 landing events on B32 seats; 17 replacement-row routes; git34's row `t_261214084343d8ff42` commits `1af06d7` 09:58:17Z, `cff8db6` 19:21:53Z, `bb95a1d` 19:22:00Z; the L8 train 19:29:15-38Z (shas 73317f7, 42c5ffd, 056e2a9, 93427ad, 303bf21, ea07e35, 3e021ab, 53dd4b8); `ac1a4f5` 18:38:21Z (git10, row id NIC); BASE `04433be` 19:38:32Z | 2026-12-14 | Tier-M landings, routes, re-land, retention, all tables |
| S3 | `studies/git2-refill-claim-latency-wave32-1214.md` (fill8-cycle439 sibling): wave-32 train verified ancestors of BASE; the drain-wave reading 0/8 same-cycle; the blocked-original pickup residual +11.61 min mean (n=3); the probe→filing bracket [0, 496] s and the commit→hub bracket [136, 212] s; the "no landing since BASE" attribution is vacuous (BASE postdates the train by 8.9 min) | 2026-12-14 | Tier-M train provenance, probe bracket, sibling claims cited not duplicated |
| S4 | `studies/git3-double-landing-wave31-rework-1214.md`: wave-31 evening hub window 19:16:41-19:32:02Z, blocked15 over 14 seats, zero-open git3,7,9,11,28,29,30,34,38, scoped landed ≥1815; git34's row `t_261214084343d8ff42` rescue (land 1 09:58:17Z → carrier `cff8db6` 19:21:53Z + study `bb95a1d` 19:22:00Z, 33816 s, round-3 FIX send-back answered with a form change); hub trails git by [144, 156] s at wave 31 | 2026-12-14 | Wave-31 evening blocked set, the rescue measurement, the hub-lag bracket |
| S5 | `studies/git14-help-escape-resolution-rate-wave22-1214.md`: wave-22 probe 16:15:53Z-16:16:01Z, blocked13 (git1,2,9,10,13,14,16,19,21,24,27,40,42), 0/13 resolved, 2/13 routed, 13/13 retained with 0 exits, zero-open git12,13,14,25; the F/A band HELP stamps (08:31:07-08:32:53Z, 08:14-08:15Z) and the 2/2 zero-open split | 2026-12-14 | Prior retention point, band stamps, the route-vs-resolution precedent |
| S6 | `studies/git14-help-escape-resolution-rate-wave15-1214.md`: probe 14:00:22Z-14:00:26Z, blocked13, 0/13 resolved, 2/13 routed, 11/11 retained from 09:19:06Z over 16876 s | 2026-12-14 | Retention series, the same cohort's earlier reading |
| S7 | `studies/git34-help-escape-resolution-rate-wave31-1214.md`: wave-31 morning probe 04:18:25Z, blocked9, 0/9 resolved, 2/9 routed; the F/A cohort stamps; the git34 case (HELP round 4 08:44:34Z, route in 531 s, row still blocked); the two-gauge winner at 4.65 | 2026-12-14 | Prior sibling on this slug, round-4 stamp, mechanism prices |
| S8 | `studies/git21-help-escape-resolution-rate-wave7-1214.md` (probe 12:01:09-43Z, blocked12 = git1,2,10,13,14,16,19,21,24,27,40,42; git1 joins by 11:17Z, git9 by 13:17Z) and `studies/git40-help-escape-resolution-rate-wave12-1214.md` (probe 13:17Z, B13 = B11 ∪ {git1, git9}, 0/13 resolved, 5/13 routed): the entry-instants for the W1/W9 bands and the B13 base set | 2026-12-14 | Entry-instants for the W1/W9 bands |
| S9 | `studies/git16-blocked-seat-recovery-wave33-1214.md`: blocked13, 0/13, 13/13 retained over ≥77939 s with 0 exits; the sticky-stock finding | 2026-12-14 | Long-run retention baseline |
| S10 | `studies/git42-blocked-row-recovery-rate-1214.md`: recovery counted strictly by the row's own LANDED flip; mechanism prices (G4 READY in 4849 s, 0/1 landed by 47919 s; HELP7 0/7 by ~22.9 h) | 2026-12-14 | Resolution definition, mechanism prices |
| S11 | `studies/help-release-outcomes-1210.md`: DECIDED + re-pass wave, HELP 2026-12-10T23:56:10Z → DECIDED 00:06:55Z → LANDED 00:17:08Z (1258 s) | 2026-12-11 | Historical resolution mechanism |
| S12 | `tests/test_help_blocked_release_1210.py:139,147`: git13 claimed a new row while its prior row stayed blocked — seat-free ≠ row-released | 2026-12-11 | Two-gauge term, the error rule 4 repeats |
| S13 | `studies/git27-help-landed-recovery-1214.md`: 5/5 topic seats landed new rows and stayed blocked | 2026-12-14 | Seat route ≠ row release, wave-22-era |
| S14 | `studies/git15-seat-claim-age-distribution-wave30-1214.md`: wave-30 probe 19:01:43-19:02:03Z, its zero-open list matches the 18:58:45-59:07Z train; the commit→hub-land bracket [136, 212] s with prior points | 2026-12-14 | Wave-numbering key, probe-bracket method |
| S15 | `burst/supervisor.py:102-106` (`notes_of` keeps `by`+note, drops the event `at`) and `burst/KIT_PREAMBLE.txt:19` (H01: a READY or blocked row frees its seat, not its assignee) | 2026-12-14 | NIC boundary; the rule under test |
| S16 | `tests/test_fill23_claim_to_land_1210.py:140-149` (row-id first-12-digits decode, validated 2026-12-10) and `tools/study_freshness_check.py` (age classes, tool 60 d / method 2 y) | 2026-12-10 | Tier-D decode method; dating rules |

Proven math (flagged, not counted): flow conservation (a stock changes only by entries and exits on that row); set intersections B32 ∩ Z32 = B32 ∩ L8 = {git2,14,19}; set difference B32 \ Z32 (11 seats); median of a stated n (39723 s over 13 stamped seats); censoring as a lower bound; interval arithmetic (the 496-s probe bracket, 10840 s, 989 s, 12333 s, 33816 s, 38239 s, 38290 s, 705 s, 442 s, 1/C(14,3) = 1/364 = 0.27%); the rates 1/15 = 6.7%, 1/14 = 7.1%, 12/14 = 85.7%, 13/14 = 92.9% (any landing), 3/14 = 21.4%, 3/8 = 37.5%, 2/13 = 15.4%.

In-threshold tally: 16 dated sources, 2026-12-10 to 2026-12-14 (tool rows within 60 days; method rows within 2 years).

## CHECK

```sh
test -f studies/git14-help-escape-resolution-rate-wave32-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-help-escape-resolution-rate-wave32-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git14-help-escape-resolution-rate-wave32-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

CHECK output (measured, not claimed; run in this working tree after this file was written, 2026-12-14):

- Brief CHECK chain: exit 0. `test -f` passes; the date gate reads **40** lines carrying a `YYYY-MM-DD` (gate: ≥ 5); `python3 -m pytest -q` then ran green.
- Full suite: `python3 -m pytest -q` -> **5727 passed, 4 skipped, 409 xfailed in 70.90s (0:01:10)**, exit 0 — identical to this row's pre-edit baseline (5727 passed, 4 skipped, 409 xfailed in 80.92s), since this row adds one markdown file and no code.
- Freshness: `python3 tools/study_freshness_check.py studies/git14-help-escape-resolution-rate-wave32-1214.md --today 2026-12-14` -> exit 0, `dated=23 oldest=2026-12-10 reference=2026-12-14`, no STALE line.

Scope: `git status --porcelain` shows only this study file added by this row; the pre-existing harness `opencode.json` edit is not row work, is left untouched and is never staged.

## FILES

studies/git14-help-escape-resolution-rate-wave32-1214.md (new, this file only)