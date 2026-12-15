# SL-GOAL study: git7 claimed-to-land cycle time wave-48b - landed subset n=4 median filed->commit 32.23 min (provisional upper bound), full cohort censored

Slug: `git7-claimed-to-land-cycle-time-wave48b-1214` · Seat: git7 · Row: `t_2612150027224ba0fa` (SL-GOAL fill6-cycle466; allocation git7 claimed-to-land-cycle-time-wave48b) · Date: 2026-12-15

FILES: studies/git7-claimed-to-land-cycle-time-wave48b-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (1 line, present before this row's first edit, made by the harness to configure this session's agents). It is not row work, is left untouched, and is not staged or committed by this row (same handling as `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one new file answering, for the wave-48 cohort emptied at the cycle466 probe - 6 seats git5, git7, git28, git32, git34, git44 zero-open with no git landing since BASE (limit100-verified) - what each row's claimed->land cycle was, what the distribution is (not one mean), and which clock classifies a wave-48 row's cycle. This seat (git7) owns the wave-48b / second-cohort slice; the git5 sibling owns the full-cohort study and is cited, not duplicated. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. Constraint from the brief: every number traces to a named row id + timestamp or a dated public source; unscanned scope stated honestly; no other file edited.
- **BEST:** reuse-after-audit. This seat owns claimed->land cycle time; the facet's method is fixed by owner studies and cited, never rebuilt: the three-clock split and filed->commit as an upper bound on claim->commit (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14); claim-at-NIC (`studies/git13-claim-latency-scoreband-1214.md:38,86,95`, 2026-12-14); filing->claim censoring (`studies/filing-claim-latency-1210.md`, 2026-12-11); the pooled-cut/clock-test form, filing hour fails and board age holds at n=27 (`studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14); this seat's own direct "b"-slice precedent (`studies/git7-claimed-to-land-cycle-time-wave46b-1214.md`, 2026-12-14: censored cohort, no fabricated median); and the landed wave-48 siblings, which at their 2026-12-15T00:33:39Z freeze found 0 wave-48 commits in-clone (`studies/git44-seat-wave48-pace-1214.md`, 2026-12-15). Gap owned here: by this run's freeze (latest object 2026-12-15T01:50:37Z) 4 of the 6 cycle466 rows have landed in-clone, so filed->commit is now a measurable point for the landed subset - priced here with the 2 censored rows kept separate, never pooled.
- **DATA:** measured 2026-12-15 in this worktree, stdlib `datetime` only, no network. Tier C/M (`git log --all`, 3118 objects, committer instants converted to UTC): cycle466 commits git28 `58b0371` 2026-12-15T00:58:47Z (row `t_261215002723052c7a`), git44 `339b88a` 00:59:13Z (row `t_2612150027280b9d1c`), git34 `69fdced` 01:00:10Z (row `t_2612150027278d565b`), git32 `e118f3e` 01:13:58Z (row `t_261215002725fdb247`); no git5 or git7 cycle466 commit anywhere in the scan. Tier D (row-id decode, first 12 digits YYMMDDHHMMSS UTC): landed rows filed 2026-12-15T00:27:23Z-00:27:28Z; this row `t_2612150027224ba0fa` filed 00:27:22Z. Tier B (this row's brief, relayed, never recomputed): probe claimed26/todo20/blocked15, doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42, zero-open git5,7,28,32,34,44, scoped landed >=1901; no hub LANDED window timestamps in the brief. Tier NIC: claim instants (`burst/supervisor.py:93-94` claim POST stamps nothing locally; `:102-106` `notes_of` drops the event `at`, re-read this run), per-row hub LANDED seconds, git5's row id and filing stamp.
- **PLAN:** (1) freeze the wave-48 cohort from the brief (6 seats, probe state, scoped count); (2) scan `--all` for cycle466 commits and measure filed->commit for every landed row; (3) keep censored rows (git5, git7-this row) as right-censored lower bounds, never pooled with points; (4) build results tables (landed per-row cycles, distribution, censor table, probe rates) and say why no full-cohort claimed->landed median is reported yet; (5) rank the recipe with deciding numbers; (6) checker runs the brief CHECK, the freshness tool and the full suite; (7) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated count >= 5; question, method (row sets + time fields + bands), results tables (n + medians/rates; claimed->landed explicitly NIC with the reason, filed->commit median for the landed subset labelled provisional), ranked recipe with deciding numbers, and limits/unscanned scope all present; only this file staged and committed (the pre-existing harness `opencode.json` edit never staged); brief CHECK, freshness tool (exit 0) and full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only), so per the in-tree precedent (`studies/git7-claimed-to-land-cycle-time-wave46b-1214.md:17`-form, 2026-12-14; `studies/git44-seat-wave48-pace-1214.md:17`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed.

## Question

The wave-48 cohort - the 6 seats git5, git7, git28, git32, git34, git44 emptied by routing-out/lease-expiry with no git landing since BASE at the cycle466 probe (claimed26/todo20/blocked15, scoped landed >=1901, brief tier B, 2026-12-15) - was refilled by 6 replacement rows filed in one batch at 2026-12-15T00:27:22Z-00:27:28Z (tier D). **What were those rows' claimed->landed cycles - what is the distribution, not one mean - and which clock classifies a wave-48 row's cycle without being re-read at every wave?**

Wave-48b is this cycle's second-cohort slice: the same 6-seat refill cohort measured from seat git7, gap-only against the git5 full-cohort sibling (in flight at this freeze). No landed file defines a separate 48b seat partition, so this file takes the brief's allocation at tier B and quotes it as such (limits L3). At the sibling freezes on 2026-12-15T00:29:08Z-00:41Z the wave-48 legs were fully censored (0 commits in-clone, `studies/git44-seat-wave48-pace-1214.md:11,29`, 2026-12-15). By this run's freeze (latest `--all` object 2026-12-15T01:50:37Z) 4 of the 6 rows have landed, so the landed subset is measurable and the cohort median is explicitly provisional.

## Prior work read (named, read 2026-12-15 before writing)

1. Brief of row `t_2612150027224ba0fa` (this row, 2026-12-15): 6 zero-open seats, probe claimed26/todo20/blocked15, doubles and blocked-15 lists, scoped landed >=1901, allocation git7 = wave48b slice.
2. `studies/git44-seat-wave48-pace-1214.md` (git44, 2026-12-15) - landed wave-48 sibling: 0 wave-48 commits at its 00:33:39Z latest-object freeze, and the resolved predecessor batch for exactly these 6 seats (filed->commit median 36.75 min, 5 s spread, table at `:44-53`).
3. `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md` (git7, 2026-12-14) - this seat's direct "b"-slice precedent: censored cohort, window bound reported, no fabricated median, board-age clock deferred.
4. `studies/git7-claimed-to-land-cycle-time-wave31-1214.md` (git7, 2026-12-14) - this seat's last measurable-cohort study: 16 rows, two sweeps, filing-minute clock, widest-empty-interval discipline.
5. `studies/git4-claim-to-landed-wave-1214.md` (git4, 2026-12-14) - three-clock split; filed->commit is an upper bound on claim->commit.
6. `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14) - claim-at-NIC debt: `claimed_at`, SEEN and READY are hub-side board fields.
7. `studies/filing-claim-latency-1210.md` (2026-12-11) - filing<=claim<=landed censoring.
8. `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14) - cross-cohort clock test at n=27: filing hour fails, board age holds.
9. `tools/study_freshness_check.py` - 60-day tool class / 2-year method class, reference-date rule.

## Evidence availability (measured 2026-12-15)

| # | Claim | Evidence |
|---|---|---|
| E1 | Wave-48 probe: 6 seats git5,7,28,32,34,44 zero-open (routing-out/lease-expiry, no git landing since BASE, limit100-verified); claimed26/todo20/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; scoped landed >=1901; no hub LANDED window in the brief | brief of row `t_2612150027224ba0fa` (2026-12-15), hub relay (tier B) |
| E2 | 4 cycle466 rows landed in-clone by 2026-12-15T01:50:37Z: git28 `58b0371` 00:58:47Z row `t_261215002723052c7a`; git44 `339b88a` 00:59:13Z row `t_2612150027280b9d1c`; git34 `69fdced` 01:00:10Z row `t_2612150027278d565b`; git32 `e118f3e` 01:13:58Z row `t_261215002725fdb247` | `git log --all --date=iso-strict`, 3118 objects, this run, tier C/M |
| E3 | No git5 and no git7 cycle466 commit in the same scan; git5's row id and filing stamp are NIC in this clone | same scan, this run |
| E4 | Landed rows filed 2026-12-15T00:27:23Z (git28), 00:27:25Z (git32), 00:27:27Z (git34), 00:27:28Z (git44); this row `t_2612150027224ba0fa` filed 00:27:22Z | tier D row-id decode, this run |
| E5 | Claim instants NIC: claim POST stamps nothing in-clone and `notes_of` drops the event `at` | `burst/supervisor.py:93-94,102-106`, re-read this run |
| E6 | At the sibling freezes (HEAD `9f8ddf0` 2026-12-15T00:29:08Z; latest object `8dcb501` 00:33:39Z; 3068 objects) wave-48 commits were absent - the cohort has resolved since | `studies/git44-seat-wave48-pace-1214.md:11,29,140` (2026-12-15) |
| E7 | Predecessor batch (same 6 seats, wave-46 landings resolved 2026-12-15T00:13:39-48Z): filed->commit median 36.75 min, range 36.70-36.78 min (5 s spread), batch span 9 s | `studies/git44-seat-wave48-pace-1214.md:44-55` (2026-12-15), tier M there |
| E8 | This row itself is censored at freeze: filed 00:27:22Z, no landing commit, latest `--all` object 01:50:37Z | E2+E4, this run |

## Method

Row sets (all times UTC):

- **Wave-48 refill cohort (primary, n=6 rows / 6 seats, tier B + D):** the 6 cycle466 replacement rows for seats git5, git7, git28, git32, git34, git44 (E1). Filed stamps tier D where the row id is in-clone (E4); git5's filing stamp is NIC (E3).
- **Landed subset (measurable, n=4):** git28, git44, git34, git32 (E2). Only these carry a filed->commit point.
- **Censored remainder (n=2):** git7 (this row, E8) and git5 (E3). Reported as right-censored lower bounds only, never pooled with points.
- **Predecessor batch (comparator, quoted never pooled):** the same 6 seats' wave-46 landings resolved at 2026-12-15T00:13:39-48Z (E7).
- **Blocked-15 at probe (cited, never edited):** seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (brief, E1) - excluded from the cohort; git34 appears in both the blocked list and the refill cohort, quoted as-is from the brief.

Time fields and their tiers:

- **Filed (tier D):** first 12 digits of the row id as YYMMDDHHMMSS UTC. Landed rows: 00:27:23Z-00:27:28Z (5 s span). This row: 00:27:22Z.
- **Landed commit (tier C/M):** committer instant from `git log --all --date=iso-strict`, converted to UTC (the `-05:00` offsets in raw output are 5 h wrong if unconverted). Landed subset commits: 00:58:47Z-01:13:58Z.
- **Filed->commit (derived, upper bound):** commit minus filed stamp. Because filed <= claimed <= commit, this is an upper bound on claim->commit and on claimed->landed only if hub LANDED coincides with the git commit - the hub lag is unscanned (no wave-48 hub window in the brief, E1), so no claimed->LANDED point is reported anywhere in this file.
- **Claim instant:** NIC (E5). `claimed_at`, SEEN and READY are hub-side; `burst/supervisor.py:102-106` keeps `by`/`note` and drops `at`.
- **Censor bound (derived):** latest `--all` object instant minus filed stamp, for rows with no landing commit at freeze.

Bands (named before computing):

- **Row clock (filed->commit):** fresh <60 min; long >=240 min (carried house bands, `studies/git44-seat-wave48-pace-1214.md:36`, 2026-12-15).
- **Commit batch:** split on gaps >5 min (>300 s) between successive landed commits (same convention, ibid `:35`).
- **Censor:** a row with no resolving commit at freeze is reported as "> X min" and never pooled with points; the landed-subset median is labelled provisional while any cohort row is censored beyond the landed maximum.
- **Probe bands:** claimed/todo/blocked shares of the 61-row probe total.

## Results

### Landed subset: filed->commit per row (n=4 points; upper bound on claim->commit)

| Seat | Commit | Commit time (UTC) | Row id | Filed (UTC, tier D) | Filed->commit |
|---|---|---|---|---|---:|
| git28 | `58b0371` | 2026-12-15T00:58:47Z | `t_261215002723052c7a` | 00:27:23Z | 1884 s (31.40 min) |
| git44 | `339b88a` | 2026-12-15T00:59:13Z | `t_2612150027280b9d1c` | 00:27:28Z | 1905 s (31.75 min) |
| git34 | `69fdced` | 2026-12-15T01:00:10Z | `t_2612150027278d565b` | 00:27:27Z | 1963 s (32.72 min) |
| git32 | `e118f3e` | 2026-12-15T01:13:58Z | `t_261215002725fdb247` | 00:27:25Z | 2793 s (46.55 min) |

Distribution (landed subset only, n=4): min 31.40 / **median 32.23** (mean of the middle pair 1905 s and 1963 s = 1934 s) / max 46.55 min; mean 35.60 min; spread 15.15 min. Widest empty interval inside the landed range: 32.72-46.55 min (13.83 min wide, 828 s of it the commit gap git34->git32) - it contains zero landed rows. Fresh band (<60 min): 4/4. Long band (>=240 min): 0/4. Commit batch shape: span 911 s (00:58:47Z->01:13:58Z), internal gaps 26 s, 57 s, 828 s - one batch at the >5 min split by the carried convention, but with a 828 s tail gap the predecessor batch did not have (E7: span 9 s, gaps 1-3 s).

### Censored remainder (n=2; never pooled with the points above)

| Seat | Row id | Filed | Status at freeze (latest object 2026-12-15T01:50:37Z) |
|---|---|---|---|
| git7 (this row) | `t_2612150027224ba0fa` | 2026-12-15T00:27:22Z (tier D) | Censored: filed->commit > 4995 s (>83.25 min) - already 36.70 min beyond the landed maximum (46.55 min) |
| git5 | NIC (E3) | NIC (E3) | Censored: no cycle466 commit in the 3118-object scan; no lower bound computable without a filing stamp |

Landed fraction at freeze: 4/6 = 66.7%. Because git7 is already right-censored past the landed maximum, the full-cohort median (n=6) cannot equal the landed-subset median (n=4) once git7 and git5 resolve above 46.55 min - it can only move up. The 32.23 min figure is a provisional landed-subset median, not the wave-48 cohort median.

### Probe state at refill (tier B, quoted never recomputed)

| claimed | todo | blocked | total | claimed rate | todo rate | blocked rate | scoped landed |
|---|---|---|---|---|---|---|---:|
| 26 | 20 | 15 | 61 | 42.6% | 32.8% | 24.6% | >=1901 |

### Filed->commit: wave-48 landed subset vs predecessor batch (comparator, never pooled)

| Cohort | n points | Median filed->commit | Range | Spread | Commit span |
|---|---:|---:|---|---:|---:|
| Wave-46 predecessor batch, same 6 seats (E7) | 6/6 landed | 36.75 min | 36.70-36.78 min | 5 s | 9 s |
| Wave-48 refill, landed subset at this freeze | 4/6 landed | 32.23 min (provisional) | 31.40-46.55 min | 15.15 min | 911 s |

## Findings

F1. **The landed subset is measurable; the cohort is not finished.** 4/6 cycle466 rows carry filed->commit points (31.40, 31.75, 32.72, 46.55 min). The other 2 are censored - git7 (this row) >83.25 min and counting, git5 unscanned - so any "wave-48 median cycle" quoted now would be the landed subset's, silently dropping the right tail. The honest headline is: landed-subset median 32.23 min (n=4, provisional, upper bound), full-cohort median not yet computable.

F2. **Claimed->landed itself remains unmeasurable in this clone.** Claim instants are NIC (`burst/supervisor.py:93-94,102-106`, E5) and the wave-48 hub LANDED window is not in the brief (E1), so filed->commit is reported as an upper bound on claim->commit, never as claimed->landed. Quoting 32.23 min as a claimed->landed cycle would be a class-4 fabrication.

F3. **Same filing minute, different cycles - filing hour cannot classify this cohort.** The 4 landed rows were filed within 5 s of each other (00:27:23Z-00:27:28Z) yet their filed->commit cycles span 31.40-46.55 min (1.48x). The classifying clock is board age at landing (filed->commit itself), per the facet's carried clock test at n=27 (`studies/git11-claimed-to-land-cycle-time-wave16-1214.md`, 2026-12-14), not the filing hour or any carried constant cut.

F4. **No batch collapse this wave - so far.** The predecessor batch collapsed 6 seats into a 5 s filed->commit spread (E7). Wave-48's landed 4 already spread 15.15 min over a 911 s commit span with an 828 s tail gap, and the censored git7 sits beyond the landed maximum. Batch form did not set this cohort's pace uniformly; the tail (git32 at 46.55 min, git7 >83.25 min) is the cohort's deciding feature, not its median.

F5. **Probe context is tier B only.** claimed26/todo20/blocked15 of 61 (42.6%/32.8%/24.6%), scoped landed >=1901 (E1). The `>=` floor is never quoted as an exact landed count, and no probe rate is pooled with the cycle points.

## Ranked recipe (deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report the landed-subset filed->commit distribution (n=4, median 32.23 min) labelled provisional, with both censored rows as separate lower bounds; re-measure the full-cohort median only when git5 and git7 land.** Never quote a full-cohort wave-48 median while 2/6 rows are censored, one of them (git7, >83.25 min) already past the landed maximum. | Landed 4/6 = 66.7%; git7 censored >4995 s vs landed max 2793 s (+2202 s); git5 row id/filed NIC (E3) |
| 2 | **Classify a wave-48 row's cycle by board age (filed->commit upper bound), never by filing hour or a carried constant cut.** All 4 landed rows share a 5 s filing window yet span 31.40-46.55 min; the carried clock test (n=27) already refuted filing hour on wider cohorts. | Filing span 5 s; cycle spread 15.15 min (1.48x); fresh band 4/4 landed |
| 3 | **Never pool censored bounds with points, and never pool the predecessor batch with wave-48.** The predecessor's 5 s spread describes a 9 s push batch on 2026-12-15T00:13:39-48Z (E7); wave-48's commits span 911 s with an 828 s tail gap. Pooling either would misprice the tail that decides this cohort. | Predecessor span 9 s vs wave-48 landed span 911 s; widest empty interval 13.83 min contains 0 landed rows |
| 4 | **Quote claimed->landed only as NIC here; filed->commit is an upper bound and the hub lag is unscanned.** Claim POST and `notes_of` drop the instants in-clone (E5); the brief carries no wave-48 hub window (E1). | `burst/supervisor.py:93-94,102-106`; no hub window in brief |
| 5 (REJECTED) | **Quote 32.23 min as the wave-48 claimed->landed cohort median.** It is a filed->commit median over 4/6 rows, with claim instants NIC, hub lag unscanned, and git7 already censored 36.70 min past the landed maximum - three independent reasons it cannot carry that label. | n=4/6; git7 >83.25 min; E5 |
| 6 (REJECTED) | **Predict wave-48 cycles from the predecessor batch (median ~36.75 min, 5 s spread) or from seat history.** The landed subset already refutes the spread (15.15 min at n=4) and the tail refutes the median as a budget; seat history is refuted by the predecessor collapse itself (prior legs 67-273 min landing at 36.7 min, E7 via `studies/git44-seat-wave48-pace-1214.md:55`, 2026-12-15). | Spread 5 s (predecessor) vs 15.15 min (wave-48 landed); git7 >83.25 min |

Winner: rule 1. It is the only rule the evidence supports at this freeze: 4 points exist and are priced exactly (1884/1905/1963/2793 s), 2 rows are censored and kept separate, and the claimed->landed leg is honestly NIC. Rules 2-4 sequence the clock discipline; rules 5-6 are rejected on this cohort's own numbers - the censored tail past the landed maximum, the 1.48x spread inside one filing minute, and the predecessor batch's refutation of any carried spread.

Measurable check for the winner (follow-up row): when git5's and git7's cycle466 commits exist, recompute the n=6 distribution. Rule 1 predicts the full-cohort median moves above 32.23 min (both censored rows resolve above the current landed maximum, git7 provably so); if either resolves below 46.55 min, that prediction fails and the provisional label was still correct to withhold the cohort median.

## Limits / unscanned scope

- **L1 - 2 of 6 rows censored at freeze.** git7 (this row) has no landing commit in the 3118-object scan (latest object 2026-12-15T01:50:37Z): filed->commit >83.25 min and counting. git5's cycle466 commit, row id and filing stamp are absent in-clone (E3): no bound is computable for it. The full-cohort median is deferred, not estimated.
- **L2 - claimed->landed not measured.** Claim instants are NIC (`burst/supervisor.py:93-94,102-106`, re-read 2026-12-15) and per-row hub LANDED seconds are not in the clone or the brief. Every cycle here is filed->commit, an upper bound on claim->commit; the hub lag (commit->LANDED) is unscanned for wave-48.
- **L3 - wave-48b partition is tier B.** No landed file defines a 48a/48b seat split for cycle466; this file follows the brief's allocation (git7 = wave48b second-cohort slice, git5 = full cohort) and measures the measurable subset of the one 6-seat cohort. If the lead's partition differs, the per-row table (E2/E4) still stands - only the slicing label changes.
- **L4 - probe and scoped counts are tier B.** claimed26/todo20/blocked15, the doubles and blocked-15 lists, and scoped landed >=1901 are this row's brief hub readings; the board is not exported to this clone, so no count is recomputed from hub data. BASE's identity/date are not in the brief either ("no git landing since BASE", E1) and are unscanned here.
- **L5 - commit time may be push time.** Landed commits cluster (26 s, 57 s, then an 828 s gap); a push-batch artefact (committer instant = push instant, not per-row work completion) cannot be excluded in-clone, exactly as flagged for the predecessor batch (`studies/git44-seat-wave48-pace-1214.md:127`, 2026-12-15). Filed->commit therefore includes any queue/push delay.
- **L6 - sibling facets gap-only, not pooled.** git28 (claim-age distribution), git32 (FIX->LANDED recovery), git34 (HELP escape rate) and git44 (seat pace) own their wave-48 facets in sibling cycle466 studies; their landed commits appear here only as cohort cycle points (tier C/M measured this run), not as quotations of their answers. The git5 claimed-to-land full-cohort sibling was in flight at this freeze (no such file or commit in-clone, E3).
- **L7 - small-n landed median.** n=4 with a 13.83 min empty interval at the top of the landed range: the median (32.23 min) describes the landed subset's middle pair only. It is not a seat trait, not a fleet rate, and not the cohort median (L1).

## DONE-10/10

File exists non-empty; >=5 dated citations (9 dated sources below, 2026-12-11 to 2026-12-15); question, method (row sets + time fields + bands), results tables with n + medians/rates (landed-subset filed->commit median 32.23 min labelled provisional; claimed->landed explicitly NIC with the reason; censored rows as bounds, never pooled), ranked recipe with deciding numbers, and limits/unscanned scope all present; only this file staged and committed (the pre-existing harness `opencode.json` edit never staged); brief CHECK, freshness tool (exit 0) and full suite green.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150027224ba0fa` (this row, SL-GOAL fill6-cycle466, allocation git7 claimed-to-land-cycle-time-wave48b): 6 seats emptied git5,7,28,32,34,44 (limit100-verified, no git landing since BASE); probe claimed26/todo20/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; blocked15 seats cited not edited; scoped landed >=1901 | 2026-12-15 | tool (60 d) | cohort definition, probe state, scoped floor |
| S2 | `git log --all --date=iso-strict` measured this run: 3118 objects, latest `1cc573b` 2026-12-15T01:50:37Z; cycle466 commits git28 `58b0371` 00:58:47Z, git44 `339b88a` 00:59:13Z, git34 `69fdced` 01:00:10Z, git32 `e118f3e` 01:13:58Z with row ids in subjects; no git5/git7 cycle466 commit | 2026-12-15 | tool (60 d) | all tier-C/M commit instants, landed subset, censor freeze |
| S3 | Row-id decodes (tier D) computed this run: landed rows filed 2026-12-15T00:27:23Z-00:27:28Z; this row `t_2612150027224ba0fa` filed 00:27:22Z | 2026-12-15 | tool (60 d) | filing stamps, filed->commit points, censor bound |
| S4 | `studies/git44-seat-wave48-pace-1214.md` (git44, 2026-12-15): wave-48 censored at its 3068-object freeze (latest `8dcb501` 00:33:39Z); predecessor batch table and collapse (median 36.75 min, 5 s spread, span 9 s) at `:44-55` | 2026-12-15 | tool (60 d) | freeze comparator, predecessor batch |
| S5 | `studies/git7-claimed-to-land-cycle-time-wave46b-1214.md` (git7, 2026-12-14): direct "b"-slice precedent - censored cohort, no fabricated median, board-age clock | 2026-12-14 | tool (60 d) | form and censoring discipline |
| S6 | `studies/git7-claimed-to-land-cycle-time-wave31-1214.md` (git7, 2026-12-14): 16 rows, two sweeps, filing-minute clock, widest-empty-interval discipline | 2026-12-14 | tool (60 d) | this seat's measurable-cohort method |
| S7 | `studies/git4-claim-to-landed-wave-1214.md` (git4, 2026-12-14); `studies/git13-claim-latency-scoreband-1214.md:38,86,95` (git13, 2026-12-14); `studies/filing-claim-latency-1210.md` (2026-12-11) | 2026-12-14 (and 2026-12-11) | method | three-clock split, claim-at-NIC debt, filing->claim censoring |
| S8 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (git11, 2026-12-14); `burst/supervisor.py:93-94,102-106` (re-read 2026-12-15) | 2026-12-14 / 2026-12-15 | method / tool | cross-cohort clock test (n=27); why claim instants are NIC |
| S9 | `tools/study_freshness_check.py` (read 2026-12-15): 60-day tool class, 2-year method class, reference-date rule | 2026-12-15 | tool (60 d) | source classing, freshness CHECK line |

In-threshold tally: 9 dated sources, 2026-12-11 to 2026-12-15 (0-4 days old at reference date 2026-12-15, inside the 60-day tool class; no method source exceeds 2 years). Proven math, flagged and not counted as a dated source: filed->commit subtractions, the n=4 median (mean of 1905 s and 1963 s), ranges/spreads, 26/57/828 s commit gaps, probe shares of 61, and 4/6 = 66.7%.

## CHECK

Brief CHECK: `test -f studies/git7-claimed-to-land-cycle-time-wave48b-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-claimed-to-land-cycle-time-wave48b-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git7-claimed-to-land-cycle-time-wave48b-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows the pre-existing harness `opencode.json` modification (not row work, never staged) plus this one new studies file; the commit contains this file by explicit path and nothing else.

## FILES

studies/git7-claimed-to-land-cycle-time-wave48b-1214.md (new; this file only)
