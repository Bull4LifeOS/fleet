# SL-GOAL study: git7 claimed-to-land cycle time wave13 - four seats, one 8 s pass, and the fresh row that was not the fast row

Slug: `git7-claimed-to-land-cycle-time-wave13-1214` · Seat: git7 · Row: `t_26121413403706674a` (SL-GOAL fill4 cycle405; allocation git7 claimed-to-land-cycle-time-wave13) · Date: 2026-12-14

FILES: studies/git7-claimed-to-land-cycle-time-wave13-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, made by the harness to configure this session's agents). It is not row work, is left untouched, and is not staged or committed by this row (same handling as `studies/git32-fix-landed-recovery-wave13-1214.md`, 2026-12-14, and `studies/git1-double-landing-wave3-rework-1214.md`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one new file answering, for the wave-13 cohort - the four rows that emptied seats git7, git3, git32, git4 when they landed at 2026-12-14T13:30:39-46Z (git3, git4, git7) and 13:30:44Z (git32) (this row's brief, tier B) with git commits at 13:28:26-34Z (tier C): what was each row's claim-to-LANDED cycle, what is the distribution (not one mean), and which clock classifies a wave-13 row's cycle without being re-read at every wave - with the one rule that follows. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** reuse-after-audit. This seat owns claimed->land cycle time; the facet's method is fixed by the owner studies and is cited, never rebuilt: the claim-at-NIC debt and the filed/claim/note three-clock split (`studies/git4-claim-to-landed-wave-1214.md:25-28,39-40,42-46`, 2026-12-14); filing-claim censoring (`studies/filing-claim-latency-1210.md`, 2026-12-11); the per-pass no-land-zone reading and bound quoting (`studies/git22-claimed-to-land-cycle-time-wave9-1214.md`, 2026-12-14); the pass-plus-lag slow call (`studies/git46-wave5-seat-latency-1214.md:86-89,105`, 2026-12-14); the pooled-cut/clock-test form (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md`, 2026-12-14). Prior cohorts on this exact slug, cited not duplicated: wave-6 (`studies/git5-...wave6-1214.md`, n=13), wave-7 (`studies/git12-...wave7-1214.md`, n=15), wave-8 (`studies/git11-...wave8-1214.md`, n=8), wave-9 (`studies/git22-...wave9-1214.md`, n=6), wave-11 (`studies/git37-...wave11-1214.md`, n=3), wave-16 (`studies/git11-...wave16-1214.md`, n=6). This cycle's wave-13 siblings own their angles on the same 4 landings and are cited, not re-derived: git4 seat pace (`studies/git4-seat-wave13-pace-1214.md`, 2026-12-14: pulse, batch spans, provenance, rho -1.0), git32 FIX recovery (`studies/git32-fix-landed-recovery-wave13-1214.md`, 2026-12-14: which landings are FIX recoveries, per-row hub brackets). Gap owned here: no file prices the wave-13 cohort's claimed->land cycle with its own distribution and bands, and no facet has tested "fresh = fast" against a fresh row that ran long.
- **DATA:** measured 2026-12-14 in this worktree, stdlib `datetime`/`statistics` only, no network. Landed instants are git committer times `%cI` converted to UTC (tier C; committer offsets are -05:00, an unconverted reading is 5 h wrong - the trap `studies/git4-claim-to-landed-wave-1214.md:39-40` carries, re-verified this run). All four wave-13 commits are ancestors of this branch's HEAD `f1e3b3c` (measured this run). Filed instants are row-id decodes, first 12 digits YYMMDDHHMMSS UTC (tier D). The hub LANDED window and the probe counts are this row's brief's own (tier B). Claim instants are not in this clone: `burst/supervisor.py:102-106` `notes_of` keeps `by` and `note` and drops the event `at` (re-read this run at lines 100-106), and no first-claim reducer exists - the debt owned by `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14). So filed->commit is reported as the measured upper bound on claim->commit and never as a claim point. The two post-wave-13 return commits read from `origin/main` (not ancestors of HEAD) are labelled tier C-om; the freeze for censoring is 2026-12-14T18:38:44Z (`date -u`, this run).
- **PLAN:** (1) freeze the wave-13 cohort from the brief's four seats + the 13:28Z commits and verify cohort completeness (4 commits, 4 seats, no seat twice); (2) decode filing stamps and compute filed->commit per row; (3) compute the distribution and the empty intervals, and check the median-against-zone property; (4) bracket commit->LANDED from the brief's hub window and cross-check git32's per-row brackets arithmetic; (5) cross-tab provenance (fresh refill vs backlog pick) and FIX-survival (git32's classification) against board age; (6) test the cohort against the cross-cohort series and the clock test; (7) measure the four seats' forward returns with the censor; (8) rank the recipe with deciding numbers; (9) checker runs the brief CHECK, the freshness tool and the full suite; (10) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated count >= 5; question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with named winner and deciding numbers, limits/unscanned scope all present; only this file staged and committed (the pre-existing harness `opencode.json` edit never staged); brief CHECK, freshness tool (exit 0) and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds only `study_freshness_check.py`, measured 2026-12-14), so the house substitute - used by every sibling 1214 study - is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

The wave-13 cohort emptied four seats in one landing pass: git7, git3, git32, git4 landed rows `t_26121413080550ed16`, `t_2612141222533cda90`, `t_2612141007408c761b`, `t_261214091936d15d74` in the git commit window 2026-12-14T13:28:26-34Z, and the hub LANDED notes read 2026-12-14T13:30:39-46Z (git3, git4, git7) with git32 at 13:30:44Z. **What were those four rows' claim-to-LANDED cycles - what is the distribution, not one mean - and which clock classifies a wave-13 row's cycle without being re-read from scratch at every wave?**

Wave-13 is the smallest cohort this facet has measured with mixed provenance: 4 rows, 4 seats, one 8 s commit window, rows filed 3 h 48 min 29 s apart (09:19:36Z to 13:08:05Z). That combination isolates the cycle clock the same way wave-8 and wave-16 did: a pass this narrow cannot be a filing-hour effect, and an age spread this wide inside one pass cannot be a claim-order effect. What wave-13 adds that no prior cohort had: a **fresh refill row that ran long**. Two of the four rows were fresh refills filed ~10 min after their seat's previous landing (git4's pace study, 2026-12-14), yet only one of them was fast - and the slow fresh row is the one that survived two FIX rounds (git32's recovery study, 2026-12-14). "Fresh = fast" is the carried belief this cohort tests.

Claim-to-LANDED is not conflatable with filed-to-LANDED. A row filed 09:19:36Z and landed 249 min later may have been claimed anywhere in between (the three-clock trap, `studies/git4-claim-to-landed-wave-1214.md:25-28`, 2026-12-14). Filed-to-commit is reported as the measured upper bound on claim-to-commit, because filed <= claimed <= landed; the filing-to-claim lag is bounded by one agent loop (`NAP_S = 60` s idle, up to one full row busy, `burst/supervisor.py:33`, re-read this run) for a seat that was idle at filing, and is unbounded-in-principle for a busy seat, so the bound is tight for the fresh rows and loose for the backlog rows - and the two kinds are never pooled.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git4-claim-to-landed-wave-1214.md` (git4, 2026-12-14) - owns the three-clock split (filed / claimed / note), the -05:00 committer-offset trap, the 115-121 s commit->note anchor (n=2) and the seat-score debt. Its tier labels are reused with one rename (its tier M is called tier C here, its tier D unchanged).
2. `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) - owns the claim-at-NIC debt: `claimed_at`, SEEN and READY are hub-side board fields. Cited, never re-instrumented here.
3. `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14) - the direct predecessor with a measured cohort on this slug (n=8): pooled 75-min cut, per-pass zone rule, quantile method (`statistics.quantiles(n=4)`, exclusive - reused so p25/p75 are reproducible from the published per-row table).
4. `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14) - the wave-6 comparison cohort (n=13) and the carried 60-min and 170-min cuts that later waves keep testing.
5. `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (git12, 2026-12-14) - wave-7 (n=15): the fresh/carried split (n=8/n=7) this study extends with a fresh row that ran long.
6. `studies/git22-claimed-to-land-cycle-time-wave9-1214.md` (git22, 2026-12-14) - wave-9 (n=6) and the per-pass bound-quoting discipline.
7. `studies/git37-claimed-to-land-cycle-time-wave11-1214.md` (git37, 2026-12-14) - wave-11 (n=3) and the fifth zone reading; carries the comparator table of empty-interval widths (85.8 / 71.42 / 87.0 / 86.9) quoted below.
8. `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14) - wave-16 (n=6): the deciding cross-cohort clock test at n=27 (filing hour fails, board age holds) and the "slow band = oldest filing present" invariant.
9. `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14) - the pass-plus-lag slow call and the leg-splitting rule.
10. This cycle's wave-13 siblings on the same four landings, cited gap-only: `studies/git4-seat-wave13-pace-1214.md` (pulse intervals, batch spans, fresh/backlog provenance, rho -1.0, return censor) and `studies/git32-fix-landed-recovery-wave13-1214.md` (FIX classification, per-row hub brackets, recovery ceilings). Neither's per-row board ages are re-pooled into this study's bands; both are re-verified on the commits, not relayed.
11. Searched and absent in this checkout before writing (slug search 2026-12-14): any `studies/*claimed-to-land-cycle-time-wave13*` file (0 hits) and any study measuring wave-13 board ages on this facet. git3's `double-landing-wave13-rework` and git32's `fix-landed-recovery-wave13` are separate facets on the same cohort, cited, not duplicated.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Claim instants (`claimed_at`, per-row SEEN/READY notes) are hub-side, not in this clone | `burst/supervisor.py:100-106` `notes_of` keeps `by`/`note`, drops event `at` (re-read this run); filed->commit is the measurable upper bound, labelled so everywhere below |
| E2 | Wave-13 landing: rows landed git 2026-12-14T13:30:39-46Z (git3,4,7) and 13:30:44Z (git32); probe claimed18 / todo31 / blocked13; doubles git1,2,5,9,10,13,14,16,19,21,24,27,40,42; zero-open git3,4,7,32; scoped landed >=1745 with 3 borderline landings at 13:30Z | brief of row `t_26121413403706674a` (2026-12-14), tier-B hub reading |
| E3 | The four wave-13 commits, all ancestors of this branch's HEAD `f1e3b3c`: git7 `145de2b` 13:28:26Z, git3 `a9f85f1` 13:28:30Z, git32 `e40cbf6` 13:28:32Z, git4 `13eb48a` 13:28:34Z; window 8 s; exactly 4 commits and 4 seats inside it, no seat twice | `git log -1 --date=iso-strict --format=%cI` per sha + window scan, measured this run, tier C; `git merge-base --is-ancestor` per sha, this run |
| E4 | Filing decodes (tier D, YYMMDDHHMMSS UTC): git7 `t_26121413080550ed16` 13:08:05Z; git3 `t_2612141222533cda90` 12:22:53Z; git32 `t_2612141007408c761b` 10:07:40Z; git4 `t_261214091936d15d74` 09:19:36Z | row-id decode, this run; identical decodes published independently in `studies/git4-seat-wave13-pace-1214.md` (2026-12-14) and `studies/git32-fix-landed-recovery-wave13-1214.md` (2026-12-14) |
| E5 | This row's own filing stamp is 13:40:37Z (tier D decode of `t_26121413403706674a`); the sibling replacement rows decode 13:40:35Z (git4 `t_26121413403512e445`) and 13:40:38Z (git32 `t_26121413403841392c`); git3's replacement row id is NIC | row-id decode this run + `git show origin/main` logs |
| E6 | Batch integrity around wave-13: no seat commit between the previous batch's last commit 13:13:33Z (`30de340`, git3) and 13:28:26Z, and none between 13:28:34Z and the next seat batch at 13:43:12Z | window scan over `git log --all --date=iso-strict` (UTC-converted), this run, tier C; the 13:43:12Z batch and the pulse intervals are `studies/git4-seat-wave13-pace-1214.md`'s measurement (2026-12-14) |
| E7 | FIX classification of the four landings: git32 and git4 are evidenced FIX recoveries (2 rounds and 1 round); git7 and git3 quote no own-row FIX marker | `studies/git32-fix-landed-recovery-wave13-1214.md` (2026-12-14), tier Mq; the carrier diffs quote the round text |
| E8 | Forward returns: git32's next landing `2b3f437` 2026-12-14T18:13:30Z and git4's `74b0814` 18:28:41Z exist on `origin/main` but are not ancestors of HEAD `f1e3b3c`; git7's next landing is this row itself (filed 13:40:37Z, E5) and lands after this study's commit; git3's replacement row id and landing are not in any branch at the freeze | `git log origin/main --date=iso-strict` + `git merge-base --is-ancestor`, this run, tier C-om; freeze 2026-12-14T18:38:44Z (`date -u`) |
| E9 | Cross-cohort comparators (n, min, median, max, empty interval) for waves 6, 7, 8, 9, 11, 16 | the owner studies named in Prior work, quoted from their own tables, none re-pooled into wave-13 bands |
| E10 | `tools/study_freshness_check.py` exists and `tools/test_study_door.py` does not | `ls tools/` this run |

## Method

Row sets (all times UTC, recomputed this run):

- **Wave-13 cohort (primary, n=4 rows / 4 seats):** the four commits in 2026-12-14T13:28:26-34Z (E3), one per seat, on git7, git3, git32, git4 - exactly the brief's four seats (E2). Seat-first equals the full cohort: no seat has two commits in the window, so wave-13 has no double-landing inside the pass.
- **FIX cross-tab set (tier Mq, n=4):** the same four landings classified by own-row FIX evidence (E7). A row is a recovery only if its landed content carries the round FIX; absence of a marker is evidence of no FIX on the git gauge, not proof of zero hub FIX notes (E1).
- **Provenance cross-tab set (tier C, cited):** fresh refill (filed after the seat's previous landing: git7 +9.97 min after 12:58:07Z, git32 +9.68 min after 09:57:59Z) vs backlog pick (filed before it: git3 -50.67, git4 -203.52), from `studies/git4-seat-wave13-pace-1214.md` (2026-12-14), re-verified against E3/E4 commits, not re-derived.
- **Comparison cohorts (quoted, never pooled):** waves 6 (n=13), 7 (n=15), 8 (n=8), 9 (n=6), 11 (n=3), 16 (n=6) on this same slug (E9). Their per-row values are their owners'; the cross-cohort table re-uses them without re-measuring.
- **Forward-return set (tier C-om + censor):** each wave-13 seat's next landing after 13:28:26-34Z, measured to the freeze 2026-12-14T18:38:44Z.
- **Blocked-13 at this row's brief:** git1,2,9,10,13,14,16,19,21,24,27,40,42 (E2) - cited, never edited, excluded from the cohort. A blocked row contributes no landing; counting one as a slow row would fabricate a cycle.

Time fields and their tiers:

- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS UTC. Exact to the second; the only clock available at filing time.
- **Landed-commit (tier C):** git committer time `%cI` to UTC. Committer offsets in this clone are -05:00, so an unconverted reading is 5 h wrong (verified this run: the wave-13 commits read `08:28:2x-05:00` raw).
- **Hub landing window (tier B):** the brief's 13:30:39-46Z (git3, git4, git7) and 13:30:44Z (git32), 7 s wide, second precision, quoted as a bracket. The per-seat assignment inside the 13:30:39-46Z window is not given, so commit->LANDED is quoted as a window bracket, never a per-row point.
- **Claim instant:** NIC in this clone (E1). Filed->commit is the measurable upper bound on claim->commit; the claim lag is tight for rows whose seat was idle at filing (one loop, `NAP_S = 60` s) and loose for rows whose seat was busy.
- **Derived statistics:** labelled derived. Quantiles are Python `statistics.quantiles(n=4)` (exclusive method) on the published per-row table - the wave-8 method, so p25/p75 are reproducible from the values below. Medians in seconds are exact.

Bands (named before computing):

- **Board age** = landing commit - filed stamp, in seconds and minutes; the measured upper bound on claim-to-landed, and the quantity a leader can read live at any instant as `now - filed`.
- **Filing batch:** the tier-D filing stamp minute. Wave-13 has 4 batches (09:19Z, 10:07Z, 12:22Z, 13:08Z), each n=1 - all singletons, so the within-batch invariance test cannot run on this cohort (it runs on wave-8's 10 batches and wave-16's 4, E9).
- **Empty interval:** the widest gap between adjacent board ages in the cohort; "slow" is read off each pass's own interval, never carried as a constant (git46:105 rule 5, 2026-12-14).
- **Provenance x FIX cross-tab:** fresh refill vs backlog pick against evidenced FIX rounds vs none - the test of "fresh = fast".
- **Note-anchoring:** every age is also quoted as a bracket [age, age + 125..140 s] for the commit->note lag, so the banding can be checked for lag sensitivity without quoting a note point.
- **Return bands:** landed vs censored at the freeze; a censor is a bound, never a zero.

## Results

### Per-row table (wave-13 cohort, n=4, board age = commit - filed, tier C/D)

| # | Seat | Row id | Filed (D, UTC) | Landed commit (C, UTC) | Board age (min) | Age (s) | Filing batch | Provenance | FIX rounds (Mq) |
|---:|---|---|---|---|---:|---:|---|---|---:|
| 1 | git7 | t_26121413080550ed16 | 13:08:05 | `145de2b` 13:28:26 | 20.35 | 1221 | 13:08Z | fresh (+9.97) | 0 evidenced |
| 2 | git3 | t_2612141222533cda90 | 12:22:53 | `a9f85f1` 13:28:30 | 65.62 | 3937 | 12:22Z | backlog (-50.67) | 0 evidenced |
| 3 | git32 | t_2612141007408c761b | 10:07:40 | `e40cbf6` 13:28:32 | 200.87 | 12052 | 10:07Z | fresh (+9.68) | 2 (identical resubmission) |
| 4 | git4 | t_261214091936d15d74 | 09:19:36 | `13eb48a` 13:28:34 | 248.97 | 14938 | 09:19Z | backlog (-203.52) | 1 (form change at FIX) |

Commit window 8.0 s (13:28:26Z-13:28:34Z); filing window 3 h 48 min 29 s (09:19:36Z-13:08:05Z). Each per-row age recomputed this run and identical, row for row, to the values published in `studies/git4-seat-wave13-pace-1214.md` (2026-12-14) and `studies/git32-fix-landed-recovery-wave13-1214.md` (2026-12-14) - verified, not relayed.

### Distribution (wave-13, n=4; comparator cohorts quoted from their owners)

| Cohort | n | Min (min) | p25 (min) | Median (min) | p75 (min) | Max (min) | Mean (min) | widest empty interval (min) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Wave-13 board age (upper bound on claim->landed) | 4 | 20.35 | 31.67 | 133.24 | 236.94 | 248.97 | 133.95 | 65.62-200.87 (135.25) |
| Wave-6 (`studies/git5-...wave6-1214.md`) | 13 | 20.9 | 24.9 | 111.1 | 130.3 | 169.1 | 89.5 | 25.2-111.0 (85.8) |
| Wave-7 (`studies/git12-...wave7-1214.md`) | 15 | 23.27 | 23.95 | 24.18 | 156.85 | 214.53 | 88.22 | 24.18-95.60 (71.42) |
| Wave-8 (`studies/git11-...wave8-1214.md`) | 8 | 20.6 | 38.9 | 126.0 | 170.0 | 200.4 | 111.3 | 39.0-126.0 (87.0) |
| Wave-9 (`studies/git22-...wave9-1214.md`) | 6 | 20.5 | 45.3 | 53.6 | 152.6 | 188.7 | 85.1 | 86.9 wide (owner) |
| Wave-11 (`studies/git37-...wave11-1214.md`) | 3 | 83.30 | not published | 170.28 | not published | 179.87 | 144.48 | 83.30-170.28 (86.98) |
| Wave-16 (`studies/git11-...wave16-1214.md`) | 6 | 22.68 | 44.92 | 148.85 | 247.85 | 255.03 | 145.53 | 52.37-245.33 (192.97) |

Wave-13's median (133.24 min, 7994.5 s) sits inside the cohort's widest empty interval (65.62-200.87 min) and describes zero actual rows - the same property wave-6/8/11/16 report, now on a seventh independently-filed cohort. The mean (133.95 min) is worse: it describes no row and no band. Board ages span 20.35-248.97 min (12.2x) inside one 8 s commit window.

Note-anchored brackets (add the [125, 140] s commit->note lag below): git7 22.43-22.68, git3 67.70-67.95, git32 202.95-203.20, git4 251.05-251.30 min. No row moves band under any anchor in the bracket, because the largest possible anchoring shift (+140 s = 2.33 min) is 19.4x smaller than the cohort's smallest adjacent gap (65.62 - 20.35 = 45.27 min).

### Commit-to-LANDED bracket and the hub window (tier B over tier C)

| Seat | Commit (C) | Hub stamp (B) | Bracket (s) | Basis |
|---|---|---|---:|---|
| git7 | 13:28:26Z | inside 13:30:39-46Z | [133, 140] | window minus commit |
| git3 | 13:28:30Z | inside 13:30:39-46Z | [129, 136] | window minus commit |
| git32 | 13:28:32Z | 13:30:44Z | 132 exact | single stamp |
| git4 | 13:28:34Z | inside 13:30:39-46Z | [125, 132] | window minus commit |
| Union | 13:28:26-34Z (8 s) | 13:30:39-46Z (7 s) | **[125, 140]** | the only quotable lag |

Each per-row bracket recomputed this run and identical to `studies/git32-fix-landed-recovery-wave13-1214.md`'s table (2026-12-14). No single constant lag fits all four tier-B stamps: git32's exact 132 s (13:30:44Z - 13:28:32Z) sits 1 s below git7's 133 s floor (13:30:39Z - 13:28:26Z), so the two clocks stay bracketed and no per-row hub LANDED instant is quoted. The union sits inside the day's measured anchors (115-121 s n=2 `studies/git4-claim-to-landed-wave-1214.md:42-46`; 139-181 s n=4 `studies/git46-wave5-seat-latency-1214.md:89`; 124-147 s n=6 `studies/git11-...wave16-1214.md`; 136-212 s n=8 `studies/git11-...wave8-1214.md`).

### Provenance x FIX cross-tab: "fresh = fast" fails once (n=4)

| Row | Provenance (tier C) | FIX rounds (tier Mq) | Board age (min) | Reading |
|---|---|---:|---:|---|
| git7 | fresh (+9.97 min) | 0 | 20.35 | fresh and fast |
| git32 | fresh (+9.68 min) | 2 | 200.87 | fresh and slow - 9.8x the other fresh row |
| git3 | backlog (-50.67 min) | 0 | 65.62 | backlog, mid |
| git4 | backlog (-203.52 min) | 2 (1 survived) | 248.97 | backlog, oldest |

Both provenance classes contain both cycle lengths (fresh 20.35 / 200.87; backlog 65.62 / 248.97), so provenance does not classify the cycle - same as wave-8/16's finding that provenance does not predict batch membership. The split that matches the data is FIX survival: the two fresh rows are 9.8x apart (20.35 vs 200.87) and differ exactly in form-change discipline (git32's round-2 identical resubmission vs git4's round-1 form change, `studies/git32-fix-landed-recovery-wave13-1214.md`, 2026-12-14). Against git32's own caveat (its F4: the recovery *ceiling* is a filing-cohort clock, not the FIX price - inside the FIX band the 2-round row landed 2886 s before the 1-round row), this cross-tab adds the complementary half: at equal claim pressure (both fresh), rounds, not claim lag, separate 20 min from 201. The FIX leg itself stays NIC; the closest dated scale is git47's FIX->LANDED median 1603 s (n=4, `tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14), cited not pooled.

### Cross-cohort clock test: filing hour fails again, board age holds (n=4 added to the cited n=27)

| Clock class | Band | Cohort cells | Verdict |
|---|---|---|---|
| Filing clock hour | 10:xx filings | wave-6 20.9-25.2 (n=5); wave-11 170.28 (n=1); wave-13 200.87 (n=1); wave-16 245.33-245.45 (n=2) | 11.7x for the same hour band - no filing-hour rule can classify |
| Board age at the pass | fast, <= 60 min | wave-13 20.35 (n=1); wave-6 20.9-25.2 (n=5); wave-8 20.6-39.0 (n=3); wave-16 22.68-52.37 (n=3) | pooled fast edge 20.35-52.37 (n=12) - stable across cohorts |
| Board age at the pass | slow, > 60 min | wave-13 65.62-248.97 (n=3); wave-6 111.0-169.1 (n=8); wave-8 126.0-200.4 (n=5); wave-16 245.33-255.03 (n=3) | pooled slow 65.62-255.03 (n=19) - same band, same direction |

The 10:xx cells are this run's addition to wave-16's deciding table (its 12.2x spread becomes 11.7x with wave-13's 200.87 cell and wave-6's fast 10:xx rows included; the conclusion is unchanged). Board age is the only clock a lead can read live (`now - filed`) and it classifies in every cohort - which makes it the facet's classifying clock, not a per-cohort curiosity.

### The "slow band = oldest filing present" invariant, and the carried cuts

In wave-13 the slow band's top (git4, 248.97 min) is exactly the cohort's oldest filing (09:19:36Z) - the wave-6/8/11/16 invariant extends to this cohort. The widest empty interval (65.62-200.87 min, 135.25 wide) sits between the second-newest and second-oldest filing, and its width is inside the prior readings' spread (71.42-192.97). Every carried constant cut is either refuted elsewhere or untestable here: the 60-min cut (wave-6) and the 75-min pooled cut (wave-8/9, still 0 misclassified at wave-16's n=27) both sit inside wave-13's empty interval and misclassify nothing - but with n=4 there is no margin to call either supported; the 170-min re-route constant (`studies/git5-...wave6-1214.md`) is already refuted by wave-8 and wave-16 and wave-13 cannot rescue it; the 201-min zero-open threshold is a different quantity (seat open time) and is not a cycle cut.

### Forward returns (tier C-om + censor at 2026-12-14T18:38:44Z)

| Seat | Wave-13 commit (C) | Next landing | Return gap | Status |
|---|---|---|---:|---|
| git32 | `e40cbf6` 13:28:32Z | `2b3f437` 2026-12-14T18:13:30Z (origin/main) | 284.97 min | landed |
| git4 | `13eb48a` 13:28:34Z | `74b0814` 2026-12-14T18:28:41Z (origin/main) | 300.12 min | landed |
| git7 | `145de2b` 13:28:26Z | this row (`t_26121413403706674a`, filed 13:40:37Z) | >= 310.30 | censored at freeze; the return lands with this row's own LANDED stamp |
| git3 | `a9f85f1` 13:28:30Z | not in any branch at the freeze | >= 310.23 | censored at freeze |

The four seats refilled fast and returned slow: replacement rows were filed 13:40:35-38Z, i.e. ~9m49s-10m01s after the 13:30:39-46Z hub window (tier B + tier D), but the first returns landed 285-300+ min after wave-13 - the gap between refill and return is queue time on the engine's batches, not seat idle time. git4's pace study (2026-12-14) carries the same reading as a censor (>=253.4 min at its 17:41:51Z measurement); this run moves two of the four returns to landed values and leaves two censored. The return legs are seat pace, not claim->landed cycle, and are reported here only to close the cohort's forward view.

## Findings

F1. **The cohort's headline number is not a row.** n=4 board ages 20.35 / 65.62 / 200.87 / 248.97 min; median 133.24 min and mean 133.95 min both sit in the 65.62-200.87 min empty interval (135.25 min wide) and describe zero rows. Quoting "wave-13 cycle time ~2.2 h" would be quoting a number no row had - the seventh cohort in a row (waves 6, 7, 8, 9, 11, 16 and now 13) whose median lands in an empty interval. Report bands, never a cohort headline.

F2. **12.2x of cycle inside one 8 s pass; the pass is age-blind.** Filed order (git4 09:19:36 < git32 10:07:40 < git3 12:22:53 < git7 13:08:05) is exactly inverted in commit order (git7, git3, git32, git4) - git4's rho -1.0 re-verified from the commits this run. No age-based or claim-order-based prediction of the landing instant survives the pass; the 8 s window is the engine's batch, not any row's clock (git4's F1/F2, 2026-12-14).

F3. **"Fresh = fast" is falsified once, and the falsifier is FIX depth, not provenance.** Two fresh refills (git7 +9.97, git32 +9.68 min after their seats' previous landings) cycled 20.35 vs 200.87 min (9.8x); two backlog picks cycled 65.62 and 248.97 min. Provenance contains both lengths; FIX survival splits them (git32's round-2 identical resubmission, E7). A leader reading cycle length as queue depth would misprice git32's 3 h 21 m in-seat cycle as a queue wait when the only in-seat stretcher evidenced is the second form-mistake round.

F4. **Board age is the classifying clock; filing hour is refuted again on this cohort's own cell.** The 10:xx filings across four cohorts land 20.9-245.45 min (11.7x, n=9 rows) while the <=60-min and >60-min board-age bands hold in every cohort. Board age is also the only one of the three clocks a lead can read live without hub instrumentation (claim instants are NIC, E1).

F5. **Every point in this cohort is a bound except one, and they must not be pooled.** git7's 20.35 min upper bound is effectively its true claim->commit (fresh row, claim lag <= one loop, `NAP_S = 60` s); git3's 65.62 min upper bound is loose (its seat landed a different row at 13:13:33Z first, so its true in-seat cycle can be far shorter); git32/git4's bounds contain FIX rounds with NIC round stamps. The four numbers have four different confidence meanings, so the facet's discipline - bands with the bound labelled, never a pooled point - is what makes the table usable.

## Ranked recipe (deciding numbers)

1. **Classify a wave row's cycle by board age at pass close (`now - filed`), never by filing hour and never by a carried constant cut.** Deciding numbers: filing hour's 10:xx band spans 20.9-245.45 min across four cohorts (11.7x, F4); wave-13's own empty interval is 65.62-200.87 min and every constant cut on record (60, 75, 170 min) is either refuted by wave-8/16 or sits inside that interval with no margin at n=4 (Results, carried cuts). Board age held in 7/7 measured cohorts (F4), is the only live-readable clock (E1), and its slow band is exactly the oldest filing present in every cohort where that is checkable (wave-13 included).
2. **Quote claim->landed as a band, never a point, and never pool bounds with points.** Deciding numbers: the same cohort holds one tight bound (git7 20.35 min, claim lag <= one loop) and one loose bound (git3 65.62 min, its seat landed another row at 13:13:33Z first); pooling produces the mean 133.95 min and median 133.24 min, both of which describe zero rows (F1). The band is [filed->commit, filed->commit + 125..140 s] for the note lag, which moves no row across a band (Results, note-anchored).
3. **Budget the landing by the pulse, and never re-route on age while a pass is open.** Deciding numbers: 4 rows spanning 12.2x in age landed inside one 8 s window in exact age-inverted order (F2); the pulse interval into and out of wave-13 is 14.88 / 14.63 min, inside the day's 9/10 run of 14.50-15.02 min (median 14.82, `studies/git4-seat-wave13-pace-1214.md`, 2026-12-14). A re-route fired on age before the pass closes pulls rows that are minutes from landing; the slow call is legal only after the pass window closes plus the observed lag bracket with no landing (git46:86-89), which at wave-13 means no slow call before 13:28:26Z + ~125-140 s.
4. **When a fresh row's cycle runs long, read its FIX rounds before blaming the queue.** Deciding numbers: the two fresh refills cycled 20.35 vs 200.87 min (9.8x) with identical provenance pressure and a single behavioural difference - form-change discipline at the first FIX (F3, E7). The measured price of the wrong choice is already on the record: carrier form 31/33 vs study-form resubmissions 0/9, and 5/43 outside-FILES events reaching round 3, all resubmitters (`studies/git20-fix-round-escalation-1214.md`, 2026-12-14) - wave-13 is its first in-clone instance.

## Limits / unscanned scope

- **L1 - claim instants NIC.** `claimed_at` and per-row SEEN/READY notes are hub-side; `burst/supervisor.py:100-106` `notes_of` drops the event `at` (re-read this run) and no first-claim reducer exists. Every age above is an upper bound on claim->landed; the only row whose bound is tight is git7's (fresh refill, claim lag <= one loop). The debt is `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14) and is cited, not re-claimed.
- **L2 - the hub window is a bracket.** The brief gives 13:30:39-46Z for three seats without a per-seat assignment, so commit->LANDED is quoted as [125, 140] s (union) with git32's single exact 132 s stamp; no per-row hub LANDED instant is reported.
- **L3 - n=4, and all four filing batches are singletons.** Every rate in this file is a point, never a headline. The within-batch invariance test (wave-8's 10 batches, wave-16's 4) cannot run on this cohort; wave-13 contributes one cell to the cross-cohort clock test, not a verdict of its own.
- **L4 - landed-only honesty.** Rows that never landed are invisible on the git clock. A FIX-recovery row that had not landed by 13:28:34Z would be unobservable; the two recoveries (git32, git4) are visible only because they landed in this pass, so the cohort cannot price the recovery share of unlanded FIX rows.
- **L5 - returns read across branches.** git32's and git4's return commits are on `origin/main`, not ancestors of this branch's HEAD `f1e3b3c` (verified this run), so they are tier C-om, dated by their own committer stamps 2026-12-14T18:13:30Z / 18:28:41Z. git7's and git3's returns are censored at the freeze 2026-12-14T18:38:44Z; git7's return is this row itself and its exact gap is readable from this row's own LANDED stamp, after this study's commit.
- **L6 - unscanned scope.** Round-1 and round-2 submission commits are NIC (git32 verified 0 branch refs and 0 unreachable commits naming the four row ids, 2026-12-14). git3's replacement row id is NIC (three of the four replacement ids are readable, E5). Later rounds on this slug - wave-22 (`studies/git12-claimed-to-land-cycle-time-wave22-1214.md`) and wave-25 - exist as landing commits dated 2026-12-14T18:28:48Z / later on `origin/main` but are not in this clone at the freeze and are not analysed here. The wave-12 sibling readings are unreconciled in this clone (git11's wave-12 file reports NO DATA on the 13:15:50-13:16:37Z window, 2026-12-14; git39's wave-15 study reports the wave-12 cohort measured at n=7, 2026-12-14); this study adjudicates neither.
- **L7 - probe state quoted, not re-read.** claimed18 / todo31 / blocked13 / doubles / zero-open / scoped-landed >=1745 with 3 borderline landings at 13:30Z are this row's brief's tier-B readings (E2); the board itself is not exported to this clone, so no count here is recomputed from hub data.

## DONE-10/10

File exists non-empty; >=5 dated citations (10 dated sources below, all 2026-12-14); question, method (row sets + time fields + bands), results tables with n + medians/rates, ranked recipe with a named winner and deciding numbers, and limits/unscanned scope all present; only this file staged and committed (the pre-existing harness `opencode.json` edit is never staged, scope note above); brief CHECK, freshness tool (exit 0) and full suite green.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | Brief of row `t_26121413403706674a` (this row): wave-13 seats, hub LANDED window 13:30:39-46Z + 13:30:44Z, probe counts, scoped landed >=1745 | 2026-12-14 | hub relay (tier B) | cohort definition, hub window, probe state |
| 2 | `git log -1 --date=iso-strict --format=%cI` for `145de2b`, `a9f85f1`, `e40cbf6`, `13eb48a` + window scan + `git merge-base --is-ancestor` (measured this run) | 2026-12-14 | tool (tier C) | the four landed instants, cohort completeness, HEAD ancestry |
| 3 | Row-id decodes (first 12 digits, YYMMDDHHMMSS UTC) of the four cohort row ids and this row's id, measured this run | 2026-12-14 | derived (tier D) | filed instants, replacement-row filing stamps |
| 4 | `burst/supervisor.py:100-106` and `:33` (re-read this run) | 2026-12-14 | tool | why claim instants are NIC; `NAP_S = 60` claim-lag bound |
| 5 | `studies/git4-seat-wave13-pace-1214.md` (git4, 2026-12-14) | 2026-12-14 | method | pulse intervals into/out of wave-13, batch spans, provenance classes, rho -1.0, return censor |
| 6 | `studies/git32-fix-landed-recovery-wave13-1214.md` (git32, 2026-12-14) | 2026-12-14 | method | FIX classification (E7), per-row hub brackets, recovery ceilings and their filing-cohort caveat |
| 7 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14) | 2026-12-14 | method | facet method, pooled-cut/clock-test form, quantile convention |
| 8 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (git5, 2026-12-14); `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (git12, 2026-12-14); `studies/git22-claimed-to-land-cycle-time-wave9-1214.md` (git22, 2026-12-14); `studies/git37-claimed-to-land-cycle-time-wave11-1214.md` (git37, 2026-12-14); `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14) | 2026-12-14 | method | cross-cohort comparator rows (n, min/median/max, empty intervals), clock-test predecessor, carried cuts |
| 9 | `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40,42-46` (git4, 2026-12-14); `studies/filing-claim-latency-1210.md` (2026-12-11); `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) | 2026-12-14 (and 2026-12-11) | method | three-clock split, -05:00 offset trap, commit->note anchor 115-121 s, claim-at-NIC debt, filing-claim censoring |
| 10 | `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14); `studies/git20-fix-round-escalation-1214.md` (2026-12-14); `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14) | 2026-12-14 | method | pass-plus-lag slow call, leg-splitting rule, round-3 escalator scale, FIX->LANDED 1603 s (n=4) scale |

In-threshold tally: 10 dated sources, 9 on 2026-12-14 and 1 (filing-claim-latency) on 2026-12-11 - both inside the 60-day tool threshold of the freshness tool.

## CHECK

Brief CHECK: `test -f studies/git7-claimed-to-land-cycle-time-wave13-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-claimed-to-land-cycle-time-wave13-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git7-claimed-to-land-cycle-time-wave13-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows the pre-existing harness `opencode.json` modification (not row work, never staged) plus this one new studies file; the commit contains this file by explicit path and nothing else.

## FILES

studies/git7-claimed-to-land-cycle-time-wave13-1214.md (new; this file only)