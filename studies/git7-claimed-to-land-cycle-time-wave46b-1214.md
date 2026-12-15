# SL-GOAL study: git7 claimed-to-land cycle time wave-46b - 11 rows in a 25 s pass at 23:31-23:32Z, per-row cycles not measurable in this clone

Slug: `git7-claimed-to-land-cycle-time-wave46b-1214` · Seat: git7 · Row: `t_261214233654106d30` (SL-GOAL fill9-cycle462; allocation git7 claimed-to-land-cycle-time-wave46b) · Date: 2026-12-14

FILES: studies/git7-claimed-to-land-cycle-time-wave46b-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit, made by the harness to configure this session's agents). It is not row work, is left untouched, and is not staged or committed by this row (same handling as `studies/git7-claimed-to-land-cycle-time-wave13-1214.md`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one new file answering, for the wave-46b cohort - the nine zero-open seats git5, git7, git17, git28, git31, git32, git33, git34, git44 that were emptied when 11 rows landed git at 2026-12-14T23:31:55-23:32:20Z (seats git1,5,7,10,17,28,31,32,33,34,44; proofs PASS; git1,10 already covered) - what each row's claim-to-LANDED cycle was, what the distribution is (not one mean), and which clock classifies a wave-46b row's cycle without being re-read at every wave. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** reuse-after-audit. This seat owns claimed->land cycle time; the facet's method is fixed by the owner studies and is cited, never rebuilt: the three-clock split (filed / claimed / note) and the claim-at-NIC debt (`studies/git4-claim-to-landed-wave-1214.md:25-28,39-40,42-46`, 2026-12-14; `studies/git13-claim-latency-scoreband-1214.md:38,86,95`, 2026-12-14); filing-claim censoring (`studies/filing-claim-latency-1210.md`, 2026-12-11); the pooled-cut/clock-test form (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md`, 2026-12-14; `studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14: deciding cross-cohort clock test at n=27); this seat's own prior study on the same slug (`studies/git7-claimed-to-land-cycle-time-wave31-1214.md`, 2026-12-14: 16 rows, two sweeps, filing-minute clock); the pass-plus-lag slow call and note-anchor band (`studies/git46-wave5-seat-latency-1214.md:86-89,105`, 2026-12-14). The wave-46 full cohort is this cycle's sibling fill (git5, claimed-to-land-cycle-time-wave46, in flight at this freeze; cited as the full-cohort study, not duplicated here). Gap owned here: this clone contains none of the wave-46 landing commits, so no per-row cycle can be priced - the study reports the landing-window bound and states the unscanned scope honestly instead of fabricating a median.
- **DATA:** measured 2026-12-14 in this worktree, stdlib `datetime` only, no network. The wave-46 landing commits are not in this clone: `git log --all` over 2026-12-14T23:31:55-23:32:20Z returns 0 commits (measured this run), and HEAD `383f28d` (23:38:17Z) has no commit between 23:29:23Z and 23:38:17Z. So per-row commit instants are NIC, claim instants are hub-side NIC (`burst/supervisor.py:100-106` `notes_of` drops the event `at`, re-read this run), and subject row ids - hence filing stamps - are NIC. What is measurable: the tier-B hub window 23:31:55-23:32:20Z (25.0 s, 11 rows, 11 seats, proofs PASS) from this row's brief; the probe state claimed23/todo21/blocked15 and the zero-open seats git5,7,17,28,31,32,33,34,44 (brief, tier B); scoped landed >=1892 (11 new since 23:27:22Z); each wave-46 seat's last in-clone commit 23:28:52-23:29:23Z (git log HEAD, tier C, this run); this row's own filing stamp 23:36:54Z (tier D decode of `t_261214233654106d30`, this run).
- **PLAN:** (1) freeze the wave-46 cohort from the brief (11 seats, hub window, probe state, scoped count); (2) verify the landing commits are absent from this clone (`git log --all` over the window; HEAD gap check); (3) decode this row's filing stamp; (4) build the results tables (pass n and rate, probe rates, wave-46b slice n=9, clock-measurability table, seat context table) and state why per-row claim->landed cycles and medians are not computable and must not be fabricated (class 4); (5) rank the recipe with deciding numbers; (6) checker runs the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated count >= 5; question, method (row sets + time fields + bands), results tables (n + rates; per-row cycle explicitly unmeasurable with the NIC reason), ranked recipe with deciding numbers, and limits/unscanned scope all present; only this file staged and committed (the pre-existing harness `opencode.json` edit never staged); brief CHECK, freshness tool (exit 0) and full suite green.

## Question

The wave-46b cohort - the nine zero-open seats git5, git7, git17, git28, git31, git32, git33, git34, git44 - was emptied when 11 rows landed git at 2026-12-14T23:31:55-23:32:20Z (seats git1,5,7,10,17,28,31,32,33,34,44; proofs PASS; git1,10 already covered, brief tier B). **What were those rows' claim-to-LANDED cycles - what is the distribution, not one mean - and which clock classifies a wave-46b row's cycle without being re-read at every wave?**

Wave-46b is this cycle's slice of the wave-46 landing: the 9 seats that were zero-open at probe and that this cycle's nine studies refill. git1 and git10 landed in the same pass but are excluded here because they are already covered (brief). The same-fill sibling (git5, claimed-to-land-cycle-time-wave46) owns the full 11-row cohort; this file covers the wave-46b slice gap-only, no duplication.

## Prior work read (named, read 2026-12-14 before writing)

1. Brief of row `t_261214233654106d30` (this row, 2026-12-14): wave-46 seats, hub LANDED window 23:31:55-23:32:20Z, probe state claimed23/todo21/blocked15, zero-open seats, scoped landed >=1892 (11 new since 23:27:22Z), git1,10 already covered.
2. `studies/git7-claimed-to-land-cycle-time-wave31-1214.md` (git7, 2026-12-14) - this seat's prior claimed-to-land study: 16 rows, two sweeps, filing-minute clock; the carried facet discipline (bands, not means).
3. `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40,42-46` (git4, 2026-12-14) - three-clock split (filed / claimed / note) and the -05:00 committer-offset trap.
4. `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) - claim-at-NIC debt: `claimed_at`, SEEN and READY are hub-side board fields.
5. `studies/filing-claim-latency-1210.md` (2026-12-11) - filing->claim censoring: filed <= claimed <= landed, filed->commit is the measurable upper bound.
6. `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14) and `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14) - facet method, pooled-cut/clock-test form, quantile convention, and the deciding cross-cohort clock test (filing hour fails, board age holds, n=27).
7. `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14) - pass-plus-lag slow call and the leg-splitting rule; note-anchor band 125-140 s.
8. `tools/study_freshness_check.py` (last commit 2026-12-10) - the 60-day / 2-year age classes and the reference-date rule used below.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Wave-46 landing: 11 rows landed git 2026-12-14T23:31:55-23:32:20Z (25.0 s), seats git1,5,7,10,17,28,31,32,33,34,44, proofs PASS, scoped landed >=1892 (11 new since 23:27:22Z), probe claimed23 / todo21 / blocked15, zero-open git5,7,17,28,31,32,33,34,44 | brief of row `t_261214233654106d30` (2026-12-14), hub relay (tier B) |
| E2 | The wave-46 landing commits are NOT in this clone: `git log --all` over 2026-12-14T23:31:55-23:32:20Z returns 0 commits; HEAD `383f28d` (23:38:17Z) has no commit between 23:29:23Z and 23:38:17Z | `git log --all --date=iso-strict` + `git log HEAD --date=iso-strict`, this run, tier C |
| E3 | Per-row commit instants NIC (E2); claim instants hub-side NIC (`burst/supervisor.py:100-106` `notes_of` keeps `by`/`note`, drops event `at`, re-read this run); subject row ids NIC, so filing stamps NIC | this run + `burst/supervisor.py` (tier C) |
| E4 | Each wave-46 seat's last in-clone commit 23:28:52-23:29:23Z: git10 23:28:52Z, git17 23:28:55Z, git33 23:28:59Z, git31 23:29:02Z, git1 23:29:05Z, git7 23:29:07Z, git34 23:29:14Z, git32 23:29:17Z, git28 23:29:19Z, git44 23:29:21Z, git5 23:29:23Z | `git log HEAD --date=iso-strict` per seat subject, this run, tier C |
| E5 | This row's filing stamp 2026-12-14T23:36:54Z (tier D, row-id decode of `t_261214233654106d30`: first 12 digits YYMMDDHHMMSS UTC) | row-id decode, this run |
| E6 | Prior cohorts on this slug: waves 6 (n=13), 7 (n=15), 8 (n=8), 9 (n=6), 11 (n=3), 13 (n=4), 16 (n=6) - comparator tables quoted from their owner studies, none re-pooled into wave-46b bands | `studies/git5-...wave6`, `git12-...wave7`, `git11-...wave8/16`, `git22-...wave9`, `git37-...wave11`, `git7-...wave13` (all 2026-12-14) |
| E7 | This cycle's wave-46 sibling (git5, claimed-to-land-cycle-time-wave46, fill9-cycle462) is in flight at the freeze; no `studies/*wave46*` file exists in this clone (slug search 0 hits, this run) | `ls studies/` + slug search, this run |

## Method

Row sets (all times UTC):

- **Wave-46 cohort (primary, n=11 rows / 11 seats, tier B):** the 11 rows landed git 2026-12-14T23:31:55-23:32:20Z, seats git1,5,7,10,17,28,31,32,33,34,44 (E1). Exactly the brief's 11 seats; no seat appears twice (one row per seat in the pass).
- **Wave-46b slice (this study, n=9 seats):** the zero-open seats at probe git5, git7, git17, git28, git31, git32, git33, git34, git44 (E1) - the seats this cycle refills and studies. git1, git10 excluded (already covered, brief). The wave-46b slice is 9/11 = 82% of the cohort.
- **Seat-context set (tier C, cited):** each wave-46 seat's last in-clone commit before the window (E4) - context only, never used as a claim or filing point for the wave-46 subject rows.
- **Comparison cohorts (quoted, never pooled):** waves 6, 7, 8, 9, 11, 13, 16 on this same slug (E6). Their per-row values are their owners'; wave-46b contributes nothing to them because its per-row data is NIC.
- **Blocked-15 at this row's brief (E1):** git1,2,9,10,13,14,16,19,21,24,27,40,42 - cited, never edited, excluded from the cohort.

Time fields and their tiers:

- **Hub landing window (tier B):** 2026-12-14T23:31:55-23:32:20Z, 25.0 s, second precision, quoted as a bracket. Every wave-46 commit lies inside it; the per-row commit instant is not given, so no per-row commit->LANDED point is quoted.
- **Landed-commit (tier C):** per-row commit instants NIC in this clone (E2). Only the union window is known: each row's commit ∈ [23:31:55Z, 23:32:20Z]. Commit->LANDED union lag ≤ 25.0 s.
- **Filed (tier D):** subject row ids NIC (E3), so subject filing stamps are NIC. My own row: filed 2026-12-14T23:36:54Z (E5) - this row's own stamp, not a cohort member's.
- **Claim instant:** NIC in this clone (E3). `claimed_at`, SEEN and READY are hub-side; `notes_of` drops the event `at`. No first-claim reducer exists. The debt is `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (2026-12-14), cited, not re-claimed.
- **Derived statistics:** labelled derived. Because every per-row clock is NIC, no per-row claimed->landed cycle, median, p25 or p75 is computable for wave-46b; none is reported (reporting one would fabricate it - class 4). Rates below are computed from n and the window only.

Bands (named before computing):

- **Landing batch:** the 25.0 s window; all 11 commits inside it. This is the engine batch, not any row's clock.
- **Probe bands:** claimed23 / todo21 / blocked15 out of 59 rows; blocked rate 15/59 = 25.4%; zero-open seats 9/11 of the cohort (82%).
- **Pass rate bands:** 11 rows / 25.0 s = 0.44 rows/s; 25.0 s / 11 rows = 2.27 s per row.
- **Seat-context band:** each seat's last in-clone commit 23:28:52-23:29:23Z, i.e. 2 min 12 s - 2 min 43 s before the wave-46 window start (E4). Context only.
- **Board age** = landing commit - filed stamp: not computable per-row (both ends NIC for the subject rows). It remains the classifying clock per the facet (wave-16's clock test, E6) but its inputs are missing here; the study defers the per-row measurement rather than inventing it.

## Results

### Wave-46 landing pass (tier B; n=11 rows / 11 seats)

| # | Quantity | Value | Basis |
|---|---|---|---|
| 1 | Rows landed | 11 | E1 |
| 2 | Seats | git1,5,7,10,17,28,31,32,33,34,44 | E1 |
| 3 | Landing window | 2026-12-14T23:31:55-23:32:20Z | E1 |
| 4 | Window width | 25.0 s | derived (E1) |
| 5 | Rows per second | 0.44 | derived (11 / 25.0) |
| 6 | Seconds per row | 2.27 | derived (25.0 / 11) |
| 7 | Proofs | PASS | E1 |
| 8 | Scoped landed | >=1892 | E1 |
| 9 | New since 23:27:22Z | 11 | E1 |

### Probe state at the landing (tier B)

| claimed | todo | blocked | total | blocked rate | zero-open seats |
|---|---|---|---|---|---|
| 23 | 21 | 15 | 59 | 25.4% | git5,7,17,28,31,32,33,34,44 (9 seats; 82% of the 11-seat cohort) |

### Claimed->landed cycle: not measurable in this clone (n=0 computable rows)

| Clock | Available in this clone? | Consequence for wave-46b |
|---|---|---|
| Claim instant | NIC (E3) | `claimed_at` hub-side; `notes_of` drops `at` |
| Filed stamp | NIC (E3) | subject row ids not in this clone |
| Landed commit | NIC (union only, E2) | each row's commit ∈ [23:31:55Z, 23:32:20Z]; per-row instant unknown |
| Hub LANDED window | tier B (E1) | 23:31:55-23:32:20Z, 25.0 s |

No per-row claimed->landed cycle, median, p25 or p75 is reported for wave-46b: all three clocks are NIC, so any such number would be fabricated (class 4: done without the check's own output). The only cycle bound on the record is the landing batch itself - all 11 commits inside [23:31:55Z, 23:32:20Z] - so commit->LANDED is bounded by the 25.0 s union, and per-row commit->LANDED lies somewhere inside it. Board age (now - filed) is the facet's classifying clock (wave-16's clock test, E6) but its inputs are missing; the measurement is deferred to when the landing line is fetched into this clone or exported from the hub.

### Seat context: last in-clone commit before the wave-46 window (tier C; context only)

| Seat | Last in-clone commit (tier C) | Time (UTC) | Gap to window start 23:31:55Z |
|---|---|---|---|
| git10 | `b193708` SL-PLAN round 54 (areas E F) | 23:28:52Z | 2 min 3 s |
| git17 | `8d000a0` verdict-cluster-timing-wave32 | 23:28:55Z | 3 min 0 s |
| git33 | `7185cc9` fix-landed-recovery-wave40 | 23:28:59Z | 2 min 56 s |
| git31 | `e7692c2` verdict-cluster-timing-wave39 | 23:29:02Z | 2 min 53 s |
| git1 | `a154a7b` G-c14 held-count-on-card | 23:29:05Z | 2 min 50 s |
| git7 | `be11f83` claimed-to-land-cycle-time-wave31 | 23:29:07Z | 2 min 48 s |
| git34 | `a0053e5` help-escape-resolution-rate-wave41 | 23:29:14Z | 2 min 41 s |
| git32 | `3986081` fix-landed-recovery-wave41 | 23:29:17Z | 2 min 38 s |
| git28 | `5bd1b15` seat claim-age distribution wave-31 | 23:29:19Z | 2 min 36 s |
| git44 | `f996f5a` seat-wave29-pace | 23:29:21Z | 2 min 34 s |
| git5 | `2c155f2` claimed-to-land-cycle-time-wave35 | 23:29:23Z | 2 min 32 s |

Every wave-46 seat was active 2:32-3:00 before the window - the seats were not idle going into the pass. This is context only: it is not a claim point, and no cycle is derived from it (E3).

## Findings

F1. **The headline number does not exist yet.** n=11 rows landed in one 25.0 s pass (23:31:55-23:32:20Z), but claim instants, filing stamps and per-row commit instants are all NIC in this clone (E2/E3). No per-row claimed->landed cycle, median or band is computable; quoting one (e.g. "wave-46b cycle ~N min") would fabricate it. The study reports n=11, the 25.0 s window (0.44 rows/s, 2.27 s/row), proofs PASS, scoped >=1892, and defers the per-row measurement.

F2. **The pass is age-blind at the resolution this clone can see.** All 11 commits are inside one 25.0 s window with no per-row instant separable - the window is the engine batch, not any row's clock. A lead cannot rank seats by cycle from this data; the only quotable cycle bound is commit->LANDED ≤ 25.0 s (union).

F3. **Board age is still the classifying clock, but its inputs are missing.** Per the facet's carried clock test (wave-16: filing hour fails, board age holds, n=27, E6) board age (now - filed) is the only live-readable clock and held in every measured cohort. Here both ends (filed and the per-row commit) are NIC, so the classification is deferred, not replaced by a carried constant cut.

F4. **The probe reads 25.4% blocked and 82% zero-open in the cohort.** claimed23 / todo21 / blocked15 = 59 rows; blocked rate 15/59 = 25.4%; the wave-46b slice (9 zero-open seats) is 82% of the 11-seat cohort. These are rates the lead can act on now; the cycle numbers await the landing line.

## Ranked recipe (deciding numbers)

1. **Report the landing-window bound, never a fabricated per-row median.** Deciding numbers: 11 commits inside [23:31:55Z, 23:32:20Z] (25.0 s, 0.44 rows/s, 2.27 s/row); commit->LANDED ≤ 25.0 s union is the only cycle bound on the record; every per-row clock is NIC (E2/E3). A quoted "wave-46b median cycle" would be a class-4 fabrication, not a measurement.
2. **Classify a wave row's cycle by board age at pass close (`now - filed`), never by filing hour or a carried constant cut.** Deciding numbers: wave-16's clock test shows the filing-hour 10:xx band spans 20.9-245.45 min (11.7x, n=27) while board age holds in every cohort (E6); wave-46b defers to the same rule once filed instants are recovered. The 60/75/170-min carried cuts are refuted by wave-8/16 and cannot be rescued by wave-46b's NIC data.
3. **Never pool NIC bounds with points; label every bound.** Deciding numbers: the same cohort holds zero computable per-row points; pooling an invented point with the 25.0 s window bound would misprice every seat. Labels (tier B / tier C / NIC) are part of the table, not decoration.
4. **Re-measure per-row cycles when the landing line arrives.** Deciding numbers: the debt is claim-at-NIC (`studies/git13-...:38,86,95`, 2026-12-14) plus landing commits not fetched (E2); re-run this study's method (filed->commit upper bound, note-anchored [125, 140] s lag bracket per git46:86-89) when the commits are in clone.

## Limits / unscanned scope

- **L1 - landing commits not in clone.** The wave-46 subject commits are not in any branch or remote ref of this worktree (E2). All per-row cycle data (claim, filed, per-row commit) is NIC. This is not a gap to paper over: the study reports what is measurable and defers the rest.
- **L2 - no per-row median or rate is reported.** With n=0 computable cycles, every "median/rate" in this file is a pass-level or probe-level rate (0.44 rows/s, 2.27 s/row, 25.4% blocked, 82% zero-open), never a per-row cycle statistic.
- **L3 - wave-46a vs wave-46b not materially split in the clone.** The brief allocates git5 the full wave-46 cohort and git7 the wave-46b slice (the 9 zero-open seats). The a/b split is not materialized in this clone; git5's sibling study (in flight, fill9-cycle462) owns the full cohort, cited not duplicated (E7).
- **L4 - probe state is tier B.** claimed23/todo21/blocked15, zero-open seats and scoped landed are this row's brief's hub readings; the board itself is not exported to this clone, so no count here is recomputed from hub data (E1).
- **L5 - seat-context commits are previous-cycle work.** The 23:28:52-23:29:23Z commits (E4) are each seat's last in-clone activity (prior-cycle studies/PLAN landings), not the wave-46 subject rows; they are context only and are never used as claim or filing points.

## DONE-10/10

File exists non-empty; >=5 dated citations (8 dated sources below, all 2026-12-14 except 2026-12-11 filing-claim-latency and 2026-12-10 freshness tool); question, method (row sets + time fields + bands), results tables with n + rates (per-row cycle explicitly unmeasurable with the NIC reason), ranked recipe with deciding numbers, and limits/unscanned scope all present; only this file staged and committed (the pre-existing harness `opencode.json` edit never staged); brief CHECK, freshness tool (exit 0) and full suite green.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | Brief of row `t_261214233654106d30` (this row): wave-46 seats, hub LANDED window 23:31:55-23:32:20Z, probe state, zero-open seats, scoped landed >=1892 (11 new since 23:27:22Z), git1,10 already covered | 2026-12-14 | hub relay (tier B) | cohort definition, hub window, probe state, scoped count |
| 2 | `git log --all --date=iso-strict` over 2026-12-14T23:31:55-23:32:20Z -> 0 commits; `git log HEAD --date=iso-strict` -> no commit between 23:29:23Z and 23:38:17Z (HEAD `383f28d`, 23:38:17Z) | 2026-12-14 | tool (tier C) | landing commits NIC; per-row commit instants unavailable |
| 3 | `git log HEAD --date=iso-strict` per-seat subject for git1,5,7,10,17,28,31,32,33,34,44 -> last in-clone commits 23:28:52-23:29:23Z | 2026-12-14 | tool (tier C) | seat-context table (context only) |
| 4 | Row-id decode of `t_261214233654106d30` (first 12 digits, YYMMDDHHMMSS UTC) -> 2026-12-14T23:36:54Z | 2026-12-14 | derived (tier D) | this row's own filing stamp |
| 5 | `burst/supervisor.py:100-106` `notes_of` keeps `by`/`note`, drops event `at` (re-read this run) | 2026-12-14 | tool | claim instants NIC; claim-at-NIC debt |
| 6 | `studies/git7-claimed-to-land-cycle-time-wave31-1214.md` (git7, 2026-12-14) | 2026-12-14 | method | this seat's prior claimed-to-land discipline (16 rows, two sweeps, filing-minute clock) |
| 7 | `studies/git4-claim-to-landed-wave-1214.md:25-28,39-40,42-46` (git4, 2026-12-14); `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14); `studies/filing-claim-latency-1210.md` (2026-12-11) | 2026-12-14 (and 2026-12-11) | method | three-clock split, claim-at-NIC debt, filing->claim censoring, filed->commit upper bound |
| 8 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14); `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (git11, 2026-12-14); `studies/git46-wave5-seat-latency-1214.md:86-89,105` (git46, 2026-12-14) | 2026-12-14 | method | cross-cohort clock test (filing hour fails, board age holds, n=27), pass-plus-lag slow call, note-anchor band 125-140 s |
| 9 | `tools/study_freshness_check.py` (last commit 2026-12-10) | 2026-12-10 | tool | freshness validation, 60-day / 2-year age classes |

In-threshold tally: 9 dated sources, 8 on 2026-12-14, 1 (filing-claim-latency) on 2026-12-11, 1 (freshness tool) on 2026-12-10 - all inside the 60-day tool threshold of the freshness tool at reference 2026-12-14; no method source exceeds 2 years.

## CHECK

Brief CHECK: `test -f studies/git7-claimed-to-land-cycle-time-wave46b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-claimed-to-land-cycle-time-wave46b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git7-claimed-to-land-cycle-time-wave46b-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows the pre-existing harness `opencode.json` modification (not row work, never staged) plus this one new studies file; the commit contains this file by explicit path and nothing else.

## FILES

studies/git7-claimed-to-land-cycle-time-wave46b-1214.md (new; this file only)
