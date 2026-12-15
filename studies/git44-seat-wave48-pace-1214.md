# SL-GOAL study: git44 seat wave-48 pace — censored wave-48 landing, resolved wave-46 predecessor batch, and ranked rules

Slug: `git44-seat-wave48-pace-1214` · Seat: git44 · Row: `t_2612150027280b9d1c` · Fill 6, cycle466

Study date: 2026-12-15. Reference date for freshness: 2026-12-15. Cohort: the wave-48 probe relayed in this row's brief (tier B, 2026-12-15), which emptied seat git44 among 6 seats (git5,7,28,32,34,44; zero-open at probe; claimed26/todo20/blocked15; scoped landed >=1901). No hub LANDED window timestamps are given in the brief, so the wave-48 legs price as censored brackets, exactly as wave-46 did at its freeze.

FILES: studies/git44-seat-wave48-pace-1214.md (new, this file only)

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one study for seat git44 in fill6 cycle466. git44's seat was emptied at the wave-48 probe (this row's brief, tier B, 2026-12-15) among 6 seats (git5,7,28,32,34,44, zero-open at probe). What was git44's wave-48 pace on the three clocks — row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch it joined) — with refill lag reported separately, a ranked recipe with deciding numbers, and an honest statement of what is censored? Constraint: git44's wave-48 landing commit is not in this clone at freeze HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z), and a scan of all 3068 commit objects in the clone (latest object `8dcb501` 2026-12-15T00:33:39Z) finds no wave-48/cycle466 commit and no git44 commit after `15098ca`, so the wave-48 legs cannot be computed as points. Deliverable: this one file; no code, no other study touched, no engine/bot edit. This seat owns seat wave-48 pace; git5, git7, git28, git32 and git34 own their own wave-48 facets in sibling fill6-cycle466 rows — not duplicated here beyond the predecessor-batch context that only git44's pace comparison needs.
- **BEST:** reuse-after-audit, extend the gap. The three-clock method and its discipline (claim instants NIC, filed->commit an upper bound, clocks never pooled) are owned by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and applied by the git44 pace family. The direct predecessor is `studies/git44-seat-wave46-pace-1214.md` (2026-12-14), where git44's wave-46 legs were censored because its landing commit was absent at that freeze. Gap owned here: that landing commit has since arrived (`15098ca`, 2026-12-15T00:13:47Z), so git44's wave-46 leg is now a measurable point, and — decisively — the same 6 seats emptied at wave-48 form a complete predecessor batch in-clone (`474225f`, `fa459ea`, `83635f8`, `c624a33`, `15098ca`, `6a29207`, all 2026-12-15T00:13:39-48Z). No study has priced that resolved batch as the wave-48 predecessor; I measure it, extend git44's trajectory to its new point, and price wave-48 as censored brackets.
- **DATA:** measured 2026-12-15 in this worktree at freeze HEAD `9f8ddf0` (2026-12-15T00:29:08Z), stdlib `datetime` only. Tier M (`git log --all`, committer clocks converted -05:00 -> UTC): the 6-seat predecessor batch above, each sha and row id confirmed in subjects; no wave-48/cycle466 commit anywhere in the 3068-object scan and `git fsck --unreachable` empty, so git44's wave-48 landing commit is absent. Tier D (row-id decode, first 12 digits as YYMMDDHHMMSS UTC): this row `t_2612150027280b9d1c` filed 2026-12-15T00:27:28Z; predecessor rows filed 2026-12-14T23:36:52-23:37:05Z. Tier B (this row's brief, relayed, quoted, never recomputed): probe claimed26/todo20/blocked15, doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42, zero-open git5,7,28,32,34,44, scoped landed >=1901; no hub window timestamps in the brief. Tier NIC: claim/SEEN/READY instants are NIC (`burst/supervisor.py:102-106` drops note event `at`, re-read 2026-12-15), so filed->commit is an upper bound on claim->commit and no claim->landed point is reported anywhere in this study.
- **PLAN:** (1) stand-down (slug free; this file did not exist before this round); (2) scan `--all` for any wave-48/cycle466/git44-after-`15098ca` commit and confirm absence; (3) measure the 6-seat predecessor batch (row clock, return gap, refill lag, decomposition per seat); (4) extend git44's own trajectory with its new wave-46 point and recompute medians at the larger n; (5) state every censored wave-48 leg as a bracket from the last measurable commit; (6) ranked recipe with deciding numbers; (7) limits/unscanned scope; (8) checker runs the brief CHECK, freshness and the full pytest suite before close.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields + bands), results tables with n + medians/rates, ranked recipe with a named winner and deciding numbers, and limits/unscanned scope all present; >=5 dated citations (S1-S9, 2026-12-14/15, inside the 60-day tool class); brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py studies/git44-seat-wave48-pace-1214.md --today 2026-12-15` exits 0 with no STALE line; `git status` shows only this one new file as row work; full suite green before any claim.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-15), so per the in-tree precedent (`studies/git44-seat-wave46-pace-1214.md:17`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

## Question

git44's seat emptied at the wave-48 probe (tier B, this row's brief, 2026-12-15) when one landing per seat emptied git5,7,28,32,34,44 (zero-open at probe; claimed26/todo20/blocked15; scoped landed >=1901). **What was git44's wave-48 pace — row clock (filed->commit), seat clock (previous landing->this landing) and wave clock (the commit batch it joined) — with refill lag reported separately, and what is censored?** git44's wave-48 landing commit is absent from this clone at freeze HEAD `9f8ddf0` (2026-12-15T00:29:08Z) and in the full `--all` scan to 2026-12-15T00:33:39Z, so the wave-48 legs cannot be computed as points and are priced as censored brackets instead. The measurable predecessor — the wave-46 landing batch for exactly these 6 seats, resolved at 2026-12-15T00:13:39-48Z — is the only in-clone pace evidence for this cohort, and it is priced in full. git44's replacement row (this study, `t_2612150027280b9d1c`) was filed 2026-12-15T00:27:28Z and is itself censored (>100 s to HEAD freeze). End in a ranked rule with deciding numbers.

Pace is defined on three clocks, never pooled (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14): (a) **row clock** — filed->commit; (b) **seat clock** — the same seat's previous landing->this landing; (c) **wave clock** — which commit batch the landing joined (batch span, internal gaps, span/row). A fourth quantity is defined for this study and kept separate: **(d) refill lag** — the row's filed stamp minus the same seat's previous landing commit. Claim instants are NIC in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-15); filed->commit is an upper bound on claim->commit.

## Method

Row sets and time fields (all UTC):

- **Wave-48 cohort (tier B relayed + tier M absence):** 6 seats git5,7,28,32,34,44 zero-open at the wave-48 probe (this row's brief, 2026-12-15); probe claimed26/todo20/blocked15; scoped landed >=1901. No hub LANDED window timestamps are given in the brief. git44's wave-48 landing commit is ABSENT: a scan of all 3068 commit objects (`git log --all`, latest object `8dcb501` 2026-12-15T00:33:39Z) finds no commit matching wave48/cycle466 and no git44 commit after `15098ca` (2026-12-15T00:13:47Z). Consequently git44's wave-48 row clock, seat clock, refill lag and wave clock are all censored (no resolving commit).
- **Predecessor batch (primary measurable, tier M, measured this run):** the last burst-agent commit per wave-48 seat in `--all` — git5 `474225f` 2026-12-15T00:13:39Z (row `t_261214233652c69be6`, filed 2026-12-14T23:36:52Z), git7 `fa459ea` 00:13:40Z (row `t_261214233654106d30`, filed 23:36:54Z), git28 `83635f8` 00:13:42Z (row `t_26121423365720714f`, filed 23:36:57Z), git32 `c624a33` 00:13:44Z (row `t_2612142337009e3f4a`, filed 23:37:00Z), git44 `15098ca` 00:13:47Z (row `t_26121423370535b547`, filed 23:37:05Z), git34 `6a29207` 00:13:48Z (row `t_26121423370375d037`, filed 23:37:03Z). Seat attribution uses the exact `(burst agent <seat>,` subject tag, never a substring (git5 must not match git50). Each seat's previous burst-agent commit supplies its return gap and refill lag. These are the wave-46 study landings of predecessor `studies/git44-seat-wave46-pace-1214.md` (2026-12-14), censored there, resolved here.
- **git44 trajectory (tier M, extended):** git44's last 6 burst-agent commits in `--all`: `079345f` 2026-12-14T08:44:27Z, `810ee57` 09:44:24Z, `3f4e5b6` 14:13:16Z, `7a04b72` 18:45:11Z, `f996f5a` 23:29:21Z, `15098ca` 2026-12-15T00:13:47Z. The first five points and their clocks are cited from the wave-46 study (2026-12-14), not recomputed as new claims; the sixth point is measured this run.
- **This row (replacement, tier D + M):** `t_2612150027280b9d1c` filed 2026-12-15T00:27:28Z; not landed at freeze HEAD `9f8ddf0` (00:29:08Z), so its refill-landed leg is censored: >100 s (1m40s) from filing at HEAD freeze, >371 s at the latest `--all` object (00:33:39Z).
- **Censor brackets (computed):** git44's last measurable landing `15098ca` 2026-12-15T00:13:47Z to this row's filing 00:27:28Z = 821 s (13m41s); to HEAD freeze 00:29:08Z = 921 s (15m21s); to latest `--all` object 00:33:39Z = 1192 s (19m52s). These are brackets on the seat clock only if `15098ca` is the immediate predecessor landing; any hub landing between it and the wave-48 landing is NIC (see Limits L8).
- **Bands (named before computing, carried from wave-46):**
  - **Commit batch:** split on gaps >5 min (>300 s). The predecessor batch's internal gaps are 1-3 s, so all 6 landings are one batch.
  - **Row clock:** fresh <60 min; long band >=240 min.
  - **Return gap:** same bands as the row clock; the decomposition check is return gap − (row clock + refill lag) = 0 s expected.
  - **Censor:** a leg with no resolving commit at freeze is reported as "> X s" and never pooled.

## Results

### 1. The resolved predecessor batch: the 6 wave-48 seats at wave-46 (tier M, UTC 2026-12-15T00:13:39-48Z)

| Seat | Commit | Commit time (Z) | Row id (D) | Filed (Z) | Row clock | Previous landing (Z) | Return gap | Refill lag |
|---|---|---|---|---|---:|---|---:|---:|
| git5 | `474225f` | 00:13:39 | `t_261214233652c69be6` | 2026-12-14T23:36:52 | 2207 s (36.78 min) | `2c155f2` 23:29:23 | 2656 s (44.27 min) | 449 s (7.48 min) |
| git7 | `fa459ea` | 00:13:40 | `t_261214233654106d30` | 2026-12-14T23:36:54 | 2206 s (36.77 min) | `be11f83` 23:29:07 | 2673 s (44.55 min) | 467 s (7.78 min) |
| git28 | `83635f8` | 00:13:42 | `t_26121423365720714f` | 2026-12-14T23:36:57 | 2205 s (36.75 min) | `41f0c52` 23:29:19 | 2663 s (44.38 min) | 458 s (7.63 min) |
| git32 | `c624a33` | 00:13:44 | `t_2612142337009e3f4a` | 2026-12-14T23:37:00 | 2204 s (36.73 min) | `3986081` 23:29:17 | 2667 s (44.45 min) | 463 s (7.72 min) |
| git44 | `15098ca` | 00:13:47 | `t_26121423370535b547` | 2026-12-14T23:37:05 | 2202 s (36.70 min) | `f996f5a` 23:29:21 | 2666 s (44.43 min) | 464 s (7.73 min) |
| git34 | `6a29207` | 00:13:48 | `t_26121423370375d037` | 2026-12-14T23:37:03 | 2205 s (36.75 min) | `a0053e5` 23:29:14 | 2674 s (44.57 min) | 469 s (7.82 min) |

Pass shape (n=6): batch span 9 s (00:13:39Z→00:13:48Z), internal gaps 1,2,2,3,1 s — one batch at the >5 min split. Row clocks median 2205 s (36.75 min), range 2202-2207 s (spread 5 s). Return gaps median 2666.5 s (44.44 min), range 2656-2674 s. Refill lags median 463.5 s (7.73 min), range 449-469 s. Decomposition return = row clock + refill lag holds on 6/6 seats with 0 s deviation each (e.g. git44: 2202 + 464 = 2666 s).

The collapse is the finding: these seats' previous legs had row clocks of 186.17 min (git5), 235.65 min (git7), 235.77 min (git28), 67.53 min (git32), 272.75 min (git44) and 67.47 min (git34) — median 210.91 min, range 67.47-272.75 min — yet in this batch every seat's row clock lands inside a 5 s window at 36.70-36.78 min. Whatever sets pace in a batch landing, it is not the seat's previous leg.

Cross-paired hub bracket (cohort level only, never per row): against the wave-46 hub window 2026-12-14T23:31:55-23:32:20Z (25 s span, tier B via predecessor study S4), the batch commits lag the window by 2504-2513 s vs window start and 2479-2488 s vs window end. No per-row hub order is reconstructible from a 25 s window, so no per-row hub->git lag is claimed.

### 2. git44's extended trajectory (tier M; points #1-#5 cited from wave-46 study, point #6 measured this run)

| # | Commit | Time (Z) | Row clock (min) | Return gap (min) | Refill lag (min) |
|---|---|---|---:|---:|---:|
| 1 | `079345f` | 2026-12-14T08:44:27 | 106.93 | — | — |
| 2 | `810ee57` | 2026-12-14T09:44:24 | 50.92 | 59.95 | 9.03 |
| 3 | `3f4e5b6` | 2026-12-14T14:13:16 | 255.03 | 268.87 | 13.83 |
| 4 | `7a04b72` | 2026-12-14T18:45:11 | 262.50 | 271.92 | 9.42 |
| 5 | `f996f5a` | 2026-12-14T23:29:21 | 272.75 | 284.17 | 11.42 |
| 6 | `15098ca` | 2026-12-15T00:13:47 | **36.70** | **44.43** | **7.73** |

Recomputed at n=6: row clocks median 180.98 min (n=5 median was 262.5 min, cited), range 36.70-272.75 min (7.43x spread); return gaps n=5 median 268.87 min, range 44.43-284.17 min; refill lags n=5 median 9.42 min, range 7.73-13.83 min. Decomposition on point #6: 2202 + 464 = 2666 s, 0 s deviation — the identity now holds on git44 points #2-#6 as recomputed/cited, plus 6/6 cohort seats in Table 1. Fresh-band row clocks (<60 min): 2/6 (50.92, 36.70); long band (>=240 min): 3/6 (255.03, 262.50, 272.75). The median's move from 262.5 (n=5) to 180.98 min (n=6) on one fresh point is itself a warning: at this n the median is not a seat trait.

### 3. Wave-48: every leg censored (tier B + tier M absence)

| Wave-48 leg | Status | Basis |
|---|---|---|
| Row clock (filed->wave-48 commit) | Censored | git44's wave-48 row id, filing stamp and landing commit unmeasurable (not this row; this row is the replacement filed 2026-12-15T00:27:28Z); no wave-48 commit in the 3068-object scan |
| Seat clock (previous landing->wave-48 commit) | Censored, bracket > 921 s | Previous measurable commit `15098ca` 2026-12-15T00:13:47Z -> HEAD freeze 00:29:08Z = 921 s (15m21s); -> latest `--all` object 00:33:39Z = 1192 s; true seat clock exceeds the bracket if `15098ca` is the immediate predecessor (hub intermediates NIC, L8) |
| Refill lag (this row filed − wave-48 landing commit) | Censored, cross-paired bracket only | This row filed 00:27:28Z − `15098ca` 00:13:47Z = 821 s is an upper bracket on filed−(wave-48 commit) only if a wave-48 commit sits between them; its time is NIC, so no point is reported |
| Wave clock (commit batch join) | Censored | No wave-48 commit batch exists in-clone; no hub window timestamps in the brief (tier B gives probe counts only) |
| Hub clock vs git clock | Unscanned | Wave-48 hub window not in brief; predecessor cross-pair (2504-2513 s) is cohort-level arithmetic, not a wave-48 measurement |

Probe context (tier B, quoted never recomputed): wave-48 claimed26/todo20/blocked15, scoped landed >=1901 (2026-12-15). Comparators: wave-47 claimed22/todo25/blocked15, scoped >=1897 (`studies/git11-claimed-to-land-cycle-time-wave47-1214.md`, 2026-12-15); wave-46 claimed21/todo15/blocked15, scoped >=1892 (`studies/git44-seat-wave46-pace-1214.md`, 2026-12-14). Floor deltas: claimed +4 vs wave-47, todo −5, blocked 0 at n=15 across all three probes; scoped floor +4 vs wave-47. A `>=` floor delta is not an exact landed count and is never quoted as one.

### 4. This row's censored refill leg (tier D + M; censored by construction)

This row `t_2612150027280b9d1c` was filed 2026-12-15T00:27:28Z (D). It is not landed at freeze HEAD `9f8ddf0` (00:29:08Z), so its refill-landed leg is censored: **>100 s (1m40s) from filing at HEAD freeze; >371 s (6m11s) at the latest `--all` object** (00:33:39Z). No claim stamp exists for it (claim instants NIC), so even filed->claim is unobservable here. No refill-batch lag (probe end -> filing) can be computed: the brief carries no wave-48 probe-end timestamp.

### 5. Deciding numbers (all recomputed 2026-12-15 unless cited)

- **Wave-48 legs are censored, not priced.** No wave-48/cycle466 commit and no git44 commit after `15098ca` exists in the 3068-object `--all` scan; the brief gives no hub window. Seat clock brackets >921 s at HEAD freeze (1192 s at latest object) from `15098ca` 2026-12-15T00:13:47Z.
- **The predecessor batch collapsed every seat to one pace.** n=6, span 9 s, row-clock spread 5 s at median 36.75 min, despite prior-leg row clocks spanning 67.47-272.75 min (median 210.91 min). git44's own prior leg was 272.75 min; its batch leg is 36.70 min.
- **Decomposition exact everywhere measurable here.** 6/6 cohort seats at 0 s deviation (git44: 2202 + 464 = 2666 s); refill lags 449-469 s (median 463.5 s) sit at the low end of git44's refill history (7.73-13.83 min, Table 2).
- **git44's trajectory refutes a seat trait at n=6.** Row clocks 106.93 → 50.92 → 255.03 → 262.50 → 272.75 → 36.70 min; returns 59.95 → 268.87 → 271.92 → 284.17 → 44.43 min. Fresh 2/6, long 3/6; median unstable (262.5 at n=5 → 180.98 min at n=6).

## Findings

**F1. git44's wave-48 pace cannot be priced as points in this clone.** The wave-48 landing commit is absent (3068-object scan, `git fsck --unreachable` empty) and the brief carries no hub window, so row clock, seat clock, refill lag and wave clock are all censored. Seat clock brackets >921 s at HEAD freeze and counting; probe counts (claimed26/todo20/blocked15) and the scoped floor (>=1901) are tier B only. Any wave-48 pace number quoted as a point before the resolving commit exists is invented, not measured.

**F2. The wave-46 censoring from the predecessor study is now resolved — and it resolves to a batch, not a seat.** All 6 wave-48 seats' wave-46 landings commit within 9 s (00:13:39-48Z) with row clocks inside a 5 s spread (2202-2207 s, median 36.75 min). Seats whose immediately prior legs took 67-273 min all land at 36.7 min in the batch. Batch form, not seat history, set this leg's pace.

**F3. The decomposition still holds exactly.** Return = row clock + refill lag at 0 s deviation on 6/6 predecessor-batch seats and on git44's new point #6 (2202 + 464 = 2666 s). "How long until git44 returns?" remains "how long will its row take, plus ~7.7-13.8 min refill" — a question about the row and its batch, never about the seat.

**F4. git44 is neither fast nor slow; its batch is.** Same-seat row clocks span 36.70-272.75 min (7.43x) across 6 legs; the seat is fresh-band twice and long-band three times. Its n=6 row-clock median (180.98 min) moved 81.5 min on a single fresh point — medians at this n describe the sample, not the seat.

**F5. Hub and git clocks stay separate.** The predecessor batch lags the wave-46 hub window (tier B) by ~2500 s at cohort level (2504-2513 s vs start), while wave-47's in-clone commits precede its hub window — the sign of hub->git lag flips between waves, so no pooled hub->git rate exists. Wave-48 has no hub window in the brief at all; none is pooled or carried forward.

**F6. This replacement row is itself censored.** Filed 2026-12-15T00:27:28Z, unlanded at HEAD freeze: >100 s (>371 s at latest `--all` object); no claim stamp; no probe-end timestamp, so no refill-batch lag. Its landing commit (when it exists) will close git44's wave-48 seat clock for the next sweep.

## Ranked recipe: judging git44's wave-48 pace (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Price wave-48 as censored brackets and re-measure when the resolving commit lands; budget a returning git44 from row clock + refill lag, expecting the batch form — not the seat's history — to set the row clock.** Quote the seat clock as ">921 s and counting" from `15098ca` 2026-12-15T00:13:47Z to HEAD freeze 00:29:08Z (1192 s at the latest `--all` object 00:33:39Z), never as a landing time. | Predecessor batch n=6: span 9 s, row-clock median 36.75 min, spread 5 s, despite prior legs 67.47-272.75 min; git44 batch leg 36.70 min after a 272.75 min leg; decomposition 0 s on 6/6; refusal to price wave-48 points: 0 wave-48 commits in 3068 objects |
| 2 | **Hold the long-band reading as sample shape, not escalation.** git44 returns 268.87 / 271.92 / 284.17 min (legs #3-#5) stay in the >240 min band and the median return (n=5) is still 268.87 min, but leg #6 returned in 44.43 min inside a batch. Treat long legs as carried rows in non-batch form; no escalation call and no fast-seat call from one batch leg. | Returns n=5 median 268.87 min; row long-band 3/6, fresh-band 2/6 |
| 3 | **Never quote claim->landed for this row or the wave-48 row; claim instants are NIC.** filed->commit is an upper bound shortened by the unknown claim delay; no claim->landed point is reported anywhere in this study. | `burst/supervisor.py:102-106` drops note event `at`; filed->commit git44 #6 = 2202 s is the bound |
| 4 | **Quote this row's refill leg as censored, never as a delay call.** Filed 2026-12-15T00:27:28Z, unlanded at HEAD freeze 00:29:08Z: >100 s (>371 s at latest `--all` object); no probe-end timestamp exists in the brief. Any slow call on this row before its resolving commit prices a censored leg. | This row `t_2612150027280b9d1c` filed 00:27:28Z (tier D); freeze HEAD `9f8ddf0` 00:29:08Z (tier M) |
| 5 (REJECTED) | **Predict git44's next landing from its seat history or prior median (long-band seat stays long).** One seat, six legs: row clocks 106.93 → 50.92 → 255.03 → 262.50 → 272.75 → 36.70 min; the batch leg lands fresh after three long legs, and the 6-seat batch collapses prior legs of 67-273 min into a 5 s spread. | Spread 7.43x on row clocks; batch spread 5 s across 6 seats |
| 6 (REJECTED) | **Carry the predecessor 9 s span / 36.75 min row clock forward as wave-48's measured budget.** Wave-48's commit batch is absent and its hub window is not in the brief; the predecessor batch may be a push-batch artefact (commits cluster at 00:13:39-48Z and again 00:28:39-00:29:08Z in `--all`), and hub->git lag changes sign between wave-46 (+~2500 s) and wave-47 (commits before window). The batch is a falsifiable re-measurement target, not a wave-48 fact. | Wave-48 commits absent; no wave-48 hub window in brief |

Winner: rule 1. It is the only rule the evidence supports: wave-48 legs are censored (no landing commit in clone), the one measurable cohort wave shows batch form collapsing all seats to a 5 s row-clock spread, and the decomposition (0 s deviation, 6/6) makes return = row clock + refill lag the honest budget form. Rule 2 sequences attention on the long-band sample shape; rules 3-4 keep the two clocks and the censored leg honest; rules 5-6 are rejected on this seat's own 7.43x spread, on the cohort batch collapse, and on wave-48's absent commit clock — not on taste.

Measurable check for the winner (follow-up row): when git44's wave-48 resolving commit exists, measure row clock, return gap and refill lag per landing for the 6 seats. Rule 1 predicts return = row clock + refill lag with 0 s deviation again; if the batch form repeats, the 6 row clocks again cluster inside a <60 s spread and the fresh band (<60 min) — any slow call issued to a seat inside its own sweep that then lands in that sweep counts against the rule.

## Limits / unscanned scope (stated honestly)

- **L1. Wave-48 legs fully censored.** git44's wave-48 landing commit, row id, filing stamp and commit batch are absent from this clone (3068-object scan: no wave48/cycle466 subject, no git44 commit after `15098ca`; `git fsck --unreachable` empty, measured 2026-12-15). Row clock, seat clock, refill lag and wave clock for wave-48 are brackets only, never points. The brief carries no wave-48 hub window timestamps; probe counts and the scoped floor are tier B relayed, never recomputed.
- **L2. Predecessor batch n=6, one batch, one clone.** The 9 s span / 5 s row-clock spread describes the wave-46 landing batch for these seats at 2026-12-15T00:13:39-48Z. Commits in `--all` also cluster at 00:28:39-00:29:08Z and later push-like times, so a push-batch artefact (commit time = push time, not per-row work time) cannot be excluded in-clone; the lander/queue implementation behind the batch is unscanned. Row clock here is filed->commit, which includes any push delay.
- **L3. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops the note event `at` (re-read 2026-12-15), so filed->commit is an upper bound on claim->commit; the true seat-work leg is shorter by the unknown claim delay. No claim->landed point is reported.
- **L4. Hub window vs commit clock.** Wave-46's hub window (2026-12-14T23:31:55-23:32:20Z) is tier B via the predecessor study; the ~2500 s cohort lag is cross-paired arithmetic on a 25 s window, never per row. Wave-48's hub window is unscanned (not in brief).
- **L5. This row's refill-landed leg is censored.** >100 s at HEAD freeze (00:29:08Z), >371 s at the latest `--all` object (00:33:39Z), from filing 2026-12-15T00:27:28Z; resolves only when this row's landing commit exists.
- **L6. Sibling wave-48 facets are gap-only, not pooled.** git5, git7, git28, git32 and git34 own their wave-48 answers in sibling fill6-cycle466 studies (files named in the brief); their wave-48 numbers are not quoted here. Their wave-46 predecessor commits appear in Table 1 only because the batch comparison is git44's pace evidence; that context is tier M measured here, not a duplication of their wave-48 facets. `studies/git44-seat-wave46-pace-1214.md` (2026-12-14) owns git44's wave-46 censoring record (cited); `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` (2026-12-15) owns the wave-47 probe comparator (cited).
- **L7. Small-n medians are unstable by construction.** git44's row-clock median moves 262.5 min (n=5, cited) → 180.98 min (n=6, recomputed) on one fresh batch point. No median in this study is a seat trait or a fleet rate.
- **L8. Immediate-predecessor assumption is tier M only.** Seat-clock brackets start at `15098ca`, git44's last measurable (in-clone) landing. A hub landing for git44 between `15098ca` and the wave-48 landing would shorten the true seat clock; hub per-row stamps are NIC in this clone, so the bracket is a lower bound on time since the last *measurable* landing, labelled as such everywhere it is used.

## Sources (dated; reference date 2026-12-15; all tool-class sources inside 60 days)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (`t_2612150027280b9d1c`, SL-GOAL fill6 cycle466, allocation git44 seat-wave48-pace): 6 seats emptied git5,7,28,32,34,44 (limit100-verified, no git landing since BASE); probe claimed26/todo20/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; blocked15 seats cited not edited; scoped landed >=1901 | 2026-12-15 | tool (60 d) | Wave, cohort, probe, scope |
| S2 | `git log --all` measured this run at freeze HEAD `9f8ddf0` (committer 2026-12-14T19:29:08-05:00 = 2026-12-15T00:29:08Z), 3068 objects, latest object `8dcb501` 2026-12-15T00:33:39Z: predecessor batch `474225f`/`fa459ea`/`83635f8`/`c624a33`/`15098ca`/`6a29207` at 00:13:39-48Z with subjects and row ids; no wave48/cycle466 commit and no git44 commit after `15098ca`; `git fsck --unreachable` empty | 2026-12-15 | tool (60 d) | All tier-M instants, batch shape, wave-48 absence, censor stamps |
| S3 | Row-id decodes (tier D) computed this run: this row `t_2612150027280b9d1c` filed 2026-12-15T00:27:28Z; predecessor rows filed 2026-12-14T23:36:52Z (git5) to 23:37:05Z (git44) | 2026-12-15 | tool (60 d) | Filing stamps, refill lags |
| S4 | `studies/git44-seat-wave46-pace-1214.md` (this repo, row `t_26121423370535b547`): wave-46 legs censored at its freeze, git44 points #1-#5 (row clocks 106.93/50.92/255.03/262.5/272.75 min), hub window 2026-12-14T23:31:55-23:32:20Z, probe claimed21/todo15/blocked15, scoped >=1892 | 2026-12-14 | tool (60 d) | Direct predecessor, trajectory points #1-#5, hub comparator |
| S5 | `studies/git11-claimed-to-land-cycle-time-wave47-1214.md` (this repo, row `t_2612150007351f4250`): wave-47 hub window 2026-12-15T00:01:17-26Z, probe claimed22/todo25/blocked15, scoped >=1897 | 2026-12-15 | tool (60 d) | Wave-47 probe/scoped comparator |
| S6 | `studies/git44-seat-wave16-pace-1214.md` (this repo, 2026-12-14): three-clock method, decomposition identity return = row clock + refill lag 6/6 at 0 s deviation, refill band 7.22-13.83 min (median 8.44) | 2026-12-14 | tool (60 d) | Decomposition benchmark, refill band |
| S7 | `studies/git4-claim-to-landed-wave-1214.md` (this repo, 2026-12-14): the three-clock trap (claim-to-LANDED is not filed-to-LANDED), clocks never pooled | 2026-12-14 | tool (60 d) | Clock discipline |
| S8 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the note event `at`, so claim/SEEN/READY seconds are not in this clone | 2026-12-15 | tool (60 d) | Why claim instants are NIC (L3) |
| S9 | `tools/study_freshness_check.py` (read 2026-12-15, `--selftest` 13/13): dated-source definition, `TOOL_LIMIT_DAYS = 60`, 2-year method class | 2026-12-15 | tool (60 d) | Source classing and the CHECK's freshness line |

In-threshold tally: 9 dated sources, 2026-12-14/15 (0-1 days old at reference date 2026-12-15, inside the 60-day tool class; no method or math source counted as a dated tool row). Proven math, flagged and not counted as a dated source: the decomposition identity return = (commit − filed) + (filed − previous landing); medians, ranges and spreads of a stated n; 2202 + 464 = 2666 s and the other per-seat sums in Table 1; 00:29:08 − 00:27:28 = 100 s.

## CHECK

- Brief CHECK: `test -f studies/git44-seat-wave48-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-seat-wave48-pace-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git44-seat-wave48-pace-1214.md --today 2026-12-15` (expect exit 0, no STALE line).
- Scope: `git status --porcelain` shows only `?? studies/git44-seat-wave48-pace-1214.md` as row work before staging (the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git44-seat-wave48-pace-1214.md (new, this file only)
