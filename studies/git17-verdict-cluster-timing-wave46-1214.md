# git17 verdict-cluster-timing-wave46 1214: verdict cluster timing inside the wave-46 batch (hub 23:31:55-32:20Z, first-cohort read)

Study date: 2026-12-14

Slug: `git17-verdict-cluster-timing-wave46-1214` · Seat: git17 · This row: `t_261214233655ec6815` (SL-GOAL fill9 cycle462; allocation git17 verdict-cluster-timing-wave46) · Scope: for the wave-46 landing event - 11 rows landed git at 2026-12-14T23:31:55Z-23:32:20Z (seats git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44; proofs PASS; git1 and git10 still covered by prior studies) - how are those verdicts clustered in time in git17's first-cohort read: burst span, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, hub-vs-git-clock displacement, what per-row statistics the aggregate window still bounds, and which clocks are measurable here versus NIC. Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git17-verdict-cluster-timing-wave46-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git17-verdict-cluster-timing-wave46-1214.md` absent; brief CHECK red on the absent file. Slug searched free at filing. Brief probe facts (2026-12-14, quoted, not edited): claimed23 todo21 blocked15 at probe, zero-open git5,7,17,28,31,32,33,34,44, scoped landed >=1892 with 11 new since 2026-12-14T23:27:22Z. The pre-existing harness `opencode.json` modification present before this row's first edit is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-46 batch (11 rows at hub 2026-12-14T23:31:55Z-23:32:20Z, seats git1,5,7,10,17,28,31,32,33,34,44, proofs PASS; git1,10 still covered), how are verdicts clustered in time - burst span, inter-verdict gaps and where the long gaps sit, inter-batch rhythm, hub-vs-git-clock displacement, what the aggregate window still bounds, and which clocks are measurable here versus NIC? Deliverable: this file only - question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md` (2026-12-11). The second-cohort read of this same event, `studies/git31-verdict-cluster-timing-wave46b-1214.md` (2026-12-14), already concluded one 25 s hub cluster with every per-row statistic NIC, and labelled condensation NIC. Gap owned here (first cohort, git17): (a) an independent git-clock re-measurement at a later freeze whose bracket commits differ from git31's, showing the quiet span is ref-set dependent; (b) the statistics the aggregate window still bounds exactly - mean gap, and median/max-gap intervals - labelled as conditional bounds, not point estimates; (c) placement of wave-46 in this seat's wave-7/28/30/32/40 series. Same-seat predecessors: `studies/git17-verdict-cluster-timing-wave30-1214.md` (2026-12-14; hub-only, quiet ~105 s) and `studies/git17-verdict-cluster-timing-wave32-1214.md` (2026-12-14; git-measured, 25 commits in 42 s, max gap 3 s).
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `67b8b5275160699a59ec5c2ec72500175ebb1d4a` (committer 2026-12-15T00:08:21Z). Row set and hub window from this row's brief (tier B). Per-row commit times: `git log --all` (254 refs) plus `git fsck --unreachable` (0 lines) shows no commit dated 2026-12-14T23:31:55Z-23:32:20Z; nearest commits 23:29:23Z (`2c155f2`, git5 wave35 study) before, 23:38:17Z (`383f28d`, Feed) after - a 534 s quiet span in this clone. Tier D = row-id filing decode, but wave-46 row ids are not in the brief or clone; my own row `t_261214233655ec6815` decodes to 2026-12-14T23:36:55Z, after the window. Tier NIC: per-row hub verdict seconds (`burst/supervisor.py` `notes_of` drops event `at`), per-row commit times, true READY->LANDED, builder tips, claim stamps. Not imputed anywhere.
- **PLAN:** (1) stand-down above; (2) fix the 11-row set from the brief (tier B) and verify no wave-46 commit objects in-clone at HEAD `67b8b52`; (3) tabulate the batch table (n, seats, hub window, span, proofs); (4) derive the conditional gap bounds from the 25 s aggregate window (proven math, flagged); (5) measure the git-clock bracket in this clone and reconcile with git31's bracket; (6) place wave-46 against waves 7/28/30/32/40 from their landed studies; (7) ranked recipe with deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named seats and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git17-verdict-cluster-timing-wave30-1214.md:19`) this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 11 rows the brief lists as landed git in the wave-46 window (hub 2026-12-14T23:31:55Z-23:32:20Z; seats git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44; proofs PASS; git1 and git10 still covered) - how are those verdicts clustered in git17's first-cohort read: one burst or several, how wide, how long between verdicts and where do the long gaps sit, what rhythm separates it from the batches either side, and how much does the hub verdict clock displace the burst? What can the aggregate 25 s window still bound about per-row gaps, and which clocks are measurable here versus not-in-clone (NIC)? A "verdict" here is the kit's own note vocabulary - READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py`, `_kind_of` recognises READY/LANDED/SEEN/FIX and `parse` fills branch+sha for READY and LANDED only, read 2026-12-14); a git commit exists iff the row LANDED, so the git clock times LANDED verdicts only - but no wave-46 commit is reachable in this clone. The second-cohort read of the same event (`studies/git31-verdict-cluster-timing-wave46b-1214.md`, 2026-12-14) is cited, not duplicated; this file adds only the re-measurement, the bounds, and the cross-wave placement.

Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 rows; inter-batch idle = previous cluster end to next cluster start; condensation = span / (n-1) seconds per verdict; duty = busy span over the interval being reported. All bands apply only where per-row times exist; here they bound what can be claimed.

## Method

Row sets (all times UTC):

- **Wave-46 event (tier B, brief-relayed):** the 11 landings the brief lists at hub 2026-12-14T23:31:55Z-23:32:20Z, seats git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44, proofs PASS. Per-row hub times and row ids are not in this brief, so per-row decode and per-row hub ordering are unavailable. git1 and git10 are still covered by prior studies; the remaining nine seats (git5, git7, git17, git28, git31, git32, git33, git34, git44) each take a fresh study, this one being git17's first-cohort verdict-cluster read.
- **Per-row commit times (tier M):** NIC. `git log --all` across 254 refs and dangling objects (`git fsck --unreachable` = 0 lines, measured 2026-12-14 at HEAD `67b8b52`) returns no commit object dated inside 2026-12-14T23:31:55Z-23:32:20Z. Nearest commits: 23:29:23Z (`2c155f2`, git5 claimed-to-land-cycle-time-wave35 study, row `t_2612142023132b70b8`) before, 23:38:17Z (`383f28d`, Feed) after - a 534 s quiet span containing the whole wave-46 hub window. Per-row landed order, gaps, CV and max-gap position are therefore unmeasurable on git here.
- **Neighbour batches (tier M):** none measurable inside the wave-46 window on the git clock; the nearest refs above bracket it but carry no wave-46 seats, so they are not wave-46 neighbours and no inter-batch idle or duty is computed from them.
- **Hub window (tier B, brief relayed):** aggregate hub window 2026-12-14T23:31:55Z-23:32:20Z (25 s span), n=11, proofs PASS. Quoted, never recomputed. Per-burst hub spans, per-seat hub order and per-row hub seconds are NIC in this clone.
- **Freeze point (tier M):** HEAD `67b8b5275160699a59ec5c2ec72500175ebb1d4a` at 2026-12-15T00:08:21Z (Feed commit), measured 2026-12-14, after the window. The second-cohort read measured at its own freeze `383f28d` (2026-12-14T23:38:17Z) in its own clone; both freezes are stated wherever their brackets are quoted.

Time fields (never conflated, all UTC):

- **Tier B (brief/hub relayed):** aggregate hub window 23:31:55Z-23:32:20Z; used only as a window-level bound.
- **Tier D (decoded):** row-id filing time, chars 2-14 as YYMMDDHHMMSS UTC. Wave-46 row ids are not in the brief or clone, so no wave-46 filed time is decodable here. My own row `t_261214233655ec6815` decodes to 2026-12-14T23:36:55Z, after the window - it is a post-wave-46 refill, not a wave-46 landing (275 s after window end).
- **Tier NIC:** per-row hub verdict seconds, per-row commit times, true READY->LANDED, builder-tip times, per-row claim stamps. Not imputed anywhere.

Derived fields (computed only where per-row times exist): inter-verdict gap = successive commit difference inside a cluster; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail; CV = population standard deviation / mean of the gap list; condensation = span / (n-1); duty = busy span / reported interval. For wave-46 only the conditional bounds below are stateable, because the gap sum (the 25 s span) is fixed even though the gap list is NIC.

Bands, applied to what is measurable: the aggregate 25 s hub window is below the 120 s cluster break, so at the cluster rule wave-46 infers as one cluster of n=11 spanning 25 s - an inference from tier B, not a per-row measurement.

## Results

### Wave-46 batch (tier B, brief-relayed; measured 2026-12-14)

| Field | Value | Tier | Source |
|---|---|---|---|
| n (rows) | 11 | B | brief |
| Seats | git1, git5, git7, git10, git17, git28, git31, git32, git33, git34, git44 | B | brief |
| Hub window start | 2026-12-14T23:31:55Z | B | brief |
| Hub window end | 2026-12-14T23:32:20Z | B | brief |
| Hub span | 25 s | B | brief (derived) |
| Proofs | PASS | B | brief |
| Cluster at >120 s rule | 1 cluster, n=11, span 25 s | B+inference | brief window below break |
| Mean gap (span/(n-1)) | 2.5 s, conditional on window = first-to-last | B+proven math | 25 s / 10 gaps |
| Median gap | in [0, 4.2] s, conditional bound only | proven math | 10 non-negative gaps summing to 25 s |
| Max gap | in [2.5, 25] s, conditional bound only | proven math | sum fixed at 25 s |
| Max-gap position, CV | NIC | - | gap list not in clone |
| Condensation | 2.5 s/verdict, conditional (span/(n-1)) | B+proven math | window read as min-to-max |
| Duty | NIC | - | hub inter-batch bounds not in clone |

The only rate stateable without the min-to-max reading is aggregate: 11 landings in 25 s on the hub window (0.44 landings/s, ~1 per 2.3 s of window), which is a window-level rate, not a per-row rate, and says nothing about gap distribution inside the window. The conditional bounds in the table are proven math over 10 non-negative gaps summing to 25 s: the mean is then exactly 2.5 s; the median (mean of the 5th and 6th sorted gaps) attains 0 when at least six gaps are 0 and at most 25/6 = 4.17 s when the first four gaps are 0 and the remaining six are equal; the largest gap is at least the mean and at most the whole span. These bound the distribution; they do not estimate it, and the second-cohort read's stricter "condensation NIC" stands wherever the window is not a min-to-max reading.

### Git clock around the wave-46 window (tier M, measured 2026-12-14; all refs + dangling objects)

| Window | Nearest commit before | Nearest commit after | Quiet span |
|---|---|---|---:|
| 2026-12-14T23:31:55Z-23:32:20Z (this clone, HEAD `67b8b52`) | 23:29:23Z (`2c155f2`, git5 wave35 study row `t_2612142023132b70b8`) | 23:38:17Z (`383f28d`, Feed) | 534 s |
| 2026-12-14T23:31:55Z-23:32:20Z (git31 clone, freeze `383f28d`) | 23:31:30Z (`a30c75c`, git10 study row `t_261214225353c7e9f2`) | 23:35:21Z (`cf92688`, git1 study row `t_2612142253470c8729`) | 231 s |

No commit object dated inside 23:31:55Z-23:32:20Z is reachable in either clone. The two brackets differ because the ref sets differ: `a30c75c` and `cf92688` are not valid objects in this clone (measured 2026-12-14, `git cat-file -t` fails on both), while `2c155f2` (23:29:23Z) precedes git31's before-commit in this clone. Both clones agree on the load-bearing fact - zero commits inside the window - and disagree only on the bracket width (534 s here, 231 s in git31's clone), so the quiet span must always be quoted with its clone and freeze, never merged. In this clone the window start sits 152 s after the last pre-window commit and the window end 357 s before the next post-window commit. Committer order cannot proxy judge (landed) order for this batch.

### Wave-46 in the 2026-12-14 verdict-cluster series (landed studies, dated)

| Wave | n | Span | Clock basis | Per-row shape |
|---|---:|---:|---|---|
| wave-7 (`studies/git17-verdict-cluster-timing-wave7-1214.md`, 2026-12-14) | 15 | 47 s git | git-measured | median gaps measured, max gap 10 s |
| wave-28 (`studies/git31-verdict-cluster-timing-wave28-1214.md`, 2026-12-14) | 16 | 52 s git | git-measured | median gap 3.0 s, max 9 s at tail |
| wave-30 (`studies/git17-verdict-cluster-timing-wave30-1214.md`, 2026-12-14) | 7 | 20 s hub | hub-only, git quiet ~105 s | NIC |
| wave-32 (`studies/git17-verdict-cluster-timing-wave32-1214.md`, 2026-12-14) | 25 commits | 42 s git | git-measured | median gap 2.0 s, max 3 s at head |
| wave-40 (`studies/git38-verdict-cluster-timing-wave40-1214.md`, 2026-12-14) | 7 | 74 s hub | hub-only, no commit in window | NIC |
| wave-46 (this read) | 11 | 25 s hub | hub-only, git quiet 534 s in this clone | NIC; mean-gap bound 2.5 s |

Condensation on git-measured waves: wave-32 42/24 = 1.75 s/verdict, wave-7 47/14 = 3.4 s/verdict, wave-28 52/15 = 3.5 s/verdict. Wave-46's conditional mean-gap bound (2.5 s) sits inside that measured range - consistency, not confirmation: a hub-only window cannot verify a git-clock shape.

## Findings

F1. **Wave-46 is one cluster by hub window, but per-row structure is NIC.** The 11 landings fit in a 25 s hub window (23:31:55-23:32:20Z, 2026-12-14), below the 120 s cluster break, so at the cluster rule this infers as a single cluster of n=11 spanning 25 s. This is an inference from the aggregate tier-B window, not a per-row measurement: no per-row hub seconds or commit times are in this clone. Unlike waves 7, 28 and 32 (every gap measured on git in their studies, 2026-12-14), wave-46's per-row shape cannot be read here.

F2. **The aggregate window still bounds the gap distribution.** Conditionally on the brief window being the first-to-last landing times, the 10 gaps sum to 25 s: mean gap exactly 2.5 s, median in [0, 4.2] s, max gap in [2.5, 25] s (proven math, 2026-12-14). Max-gap position and CV remain NIC because they depend on the unknown arrangement. This is the one statistic class the second-cohort read left entirely NIC that a bound can honestly replace - as an interval, never a point estimate.

F3. **Hub clock and git clock diverge totally at wave-46, and the bracket is clone-dependent.** This clone (HEAD `67b8b52`, 2026-12-15T00:08:21Z) shows a 534 s git-quiet span across the hub window (23:29:23Z-23:38:17Z); git31's clone showed 231 s (23:31:30Z-23:35:21Z) with bracket hashes that do not exist here (`studies/git31-verdict-cluster-timing-wave46b-1214.md`, 2026-12-14). Both agree: zero commits dated inside 23:31:55Z-23:32:20Z. Quoting either quiet span without its clone and freeze would misstate the measurement; merging them would invent a bracket no single clone observed.

F4. **Wave-46 joins the hub-only class (waves 30, 40, 46), not the git-measured class (waves 7, 28, 32).** In the git-measured class the train is tight (max gap 3-10 s, condensation 1.75-3.5 s/verdict, 2026-12-14 studies). Wave-46's conditional mean bound (2.5 s) is consistent with that range but cannot confirm it, because the hub window carries no per-row times (`burst/supervisor.py` `notes_of` drops event `at`).

F5. **No inter-batch rhythm or duty is stateable for wave-46.** The hub clock gives no neighbouring wave-46 brackets in the brief, and the git-clock neighbours in either clone are other waves' commits, not wave-46 predecessors. Duty and idle are NIC; the ~15 min pass cadence measured on git-clock waves (waves 6/32, 2026-12-14) is not re-derived here.

F6. **n=11 limits statistical power even where bounds exist.** 11 rows yield 10 gaps and 55 pairs; a single reclassified gap moves any median by ~10%. The cluster conclusion (one cluster, span <120 s) is firm from the aggregate window; anything finer is interval-only.

F7. **This row is a post-wave-46 refill, not part of the wave.** My own row `t_261214233655ec6815` decodes to 2026-12-14T23:36:55Z, 275 s after the wave-46 window end (23:32:20Z); in this clone that instant falls inside the 534 s quiet span, 82 s before the next commit (`383f28d`, 23:38:17Z). It files after the seats were emptied, consistent with the fill that created this row; it is excluded from the n=11 cohort. The second-cohort row `t_26121423365841abfc` (git31, filed 2026-12-14T23:36:58Z) is likewise a refill, 3 s after mine.

## Ranked recipe: verdict-cluster timing rule for wave-46 batches

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Quote the window with its conditional gap bounds and label the arrangement NIC: "11 in 25 s; mean gap 2.5 s; median in [0, 4.2] s; max gap in [2.5, 25] s; position/CV NIC."** Deciding numbers: hub window 2026-12-14T23:31:55Z-23:32:20Z (25 s, n=11, tier B) below the 120 s break => one cluster; 10 non-negative gaps summing to 25 s fix the mean and bound median/max (proven math, 2026-12-14). | 4 | 5 | 5 | 5 | **4.65** |
| 2 | **Quote every git-clock quiet span with its clone and freeze; never merge brackets across clones.** Deciding numbers: 534 s at HEAD `67b8b52` (2026-12-15T00:08:21Z) here vs 231 s in git31's clone (freeze `383f28d`, 2026-12-14T23:38:17Z); bracket hashes `a30c75c`/`cf92688` absent here, both clones agree on zero in-window commits. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Place a hub-only wave against the git-measured series as consistency only.** Deciding numbers: wave-46 mean bound 2.5 s inside the measured condensation range 1.75 s (wave-32) to 3.5 s (wave-28), all 2026-12-14 studies; a hub window cannot confirm a git shape. | 3 | 5 | 5 | 4 | **4.05** |
| 4 (REJECTED) | **Publish a point median, max gap, CV or max-gap position for wave-46.** Refuted: per-row times NIC; only intervals are honest (median could be anywhere in [0, 4.2] s). | 1 | 1 | 5 | 1 | **1.80** |
| 5 (REJECTED) | **Infer per-row landing order from the brief's seat list or the window edges.** Refuted: a 25 s window fits any permutation of 11 rows; the seat list carries no times. | 1 | 4 | 5 | 1 | **2.00** |

Winner: rule 1, with rule 2 as its mandatory reporting companion (rule 2 outscores it on the weights but is a provenance rule, not a timing claim; rule 1 is the timing statement). It is the only rule honest about what wave-46's evidence supports (one 25 s cluster, n=11, bounded gaps) and what it does not (arrangement, order, CV).

Measurable check for the winner's follow-up row: on the next wave freeze, if per-row hub seconds become available (`notes_of` preserving `at`) or wave-46 commit objects land in-clone, recompute the 10 gaps at the >120 s rule and check the bounds: mean must equal 2.5 s, median must fall in [0, 4.2] s, max gap in [2.5, 25] s, and the cluster conclusion (1 cluster, span <=25 s) must hold. A measured gap list violating any bound refutes the min-to-max reading of the brief window, not the arithmetic.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Hub per-row order, gaps, spans and per-burst lag are unscanned.
- **Wave-46 commit times are NIC.** No commit object dated 2026-12-14T23:31:55Z-23:32:20Z is reachable in this clone (254 refs and dangling objects measured 2026-12-14 at HEAD `67b8b52`); the git clock is quiet across the window. Per-row landed order cannot be proxied by committer order here.
- **Bounds are conditional.** Mean/median/max-gap intervals assume the brief window endpoints are the first and last landing times. If the window is a rounded hub label instead, only the aggregate rate (0.44 landings/s) and the single-cluster inference survive.
- **Quiet spans are clone-scoped.** 534 s (this clone) and 231 s (git31's clone) measure different ref sets; neither is "the" wave-46 quiet span, and no duty or idle is derived from either.
- **Row-id filing decode is unavailable for wave-46 rows.** Row ids are not in the brief or clone; tier D filed times are not computable. My own row `t_261214233655ec6815` decodes to 23:36:55Z, after the window.
- **True READY->LANDED per row is NIC.** Claim stamps are hub-only; row-id filing (tier D, unavailable for wave-46) is a forward clock embedding claim+build legs.
- **Blocked seats unscanned.** The brief's blocked15 / HELP originals (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at probe, 2026-12-14) are cited, not edited or re-measured; whether any blocked row held a verdict inside the wave-46 window is unscanned here.
- **n=11 is one cohort on one day (2026-12-14).** Single-batch bounds are exact arithmetic, but the cross-wave placement rests on single-wave studies; no multi-day repetition is claimed.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data sources within 60 days of 2026-12-14 (after 2026-10-15); method sources within 2 years (after 2024-12-14); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261214233655ec6815` (SL-GOAL fill9 cycle462, allocation git17 verdict-cluster-timing-wave46): 11 landings git at 2026-12-14T23:31:55Z-23:32:20Z, seats git1,5,7,10,17,28,31,32,33,34,44, proofs PASS; git1,10 still covered; probe claimed23 todo21 blocked15, scoped landed >=1892 (11 new since 2026-12-14T23:27:22Z) | 2026-12-14 | tool (board relay) | Batch definition, seats, hub window, proofs, probe context |
| S2 | `git log --all` (254 refs) and `git fsck --unreachable` (0 lines) at HEAD `67b8b5275160699a59ec5c2ec72500175ebb1d4a` (2026-12-15T00:08:21Z), measured 2026-12-14: no commit dated 23:31:55Z-23:32:20Z; nearest `2c155f2` 23:29:23Z before, `383f28d` 23:38:17Z after (534 s quiet span; window start +152 s, window end -357 s) | 2026-12-14 | tool (git) | Git clock quiet in this clone; per-row commit times NIC |
| S3 | `studies/git31-verdict-cluster-timing-wave46b-1214.md` (second-cohort read of the same event: one 25 s cluster, per-row NIC; its clone bracket `a30c75c` 23:31:30Z / `cf92688` 23:35:21Z, 231 s quiet span, freeze `383f28d` 2026-12-14T23:38:17Z; bracket hashes verified absent in this clone 2026-12-14) | 2026-12-14 | method | Second-cohort conclusion cited, not duplicated; bracket reconciliation |
| S4 | `superleader/ready_note.py` (`_kind_of` recognises READY/LANDED/SEEN/FIX; `parse` fills branch+sha for READY and LANDED only - a commit exists iff the row LANDED), read 2026-12-14 | 2026-12-14 | tool (code) | Verdict vocabulary; LANDED implies a commit |
| S5 | `burst/supervisor.py` `notes_of` (returns `{by, note}`, drops event `at` - why per-row hub verdict seconds are NIC), read 2026-12-14 | 2026-12-14 | tool (code) | NIC marking of per-row hub seconds |
| S6 | `studies/lander-wave-batching-1210.md` (maximal-run <=120 s cluster rule; break rule >120 s), 2026-12-11 | 2026-12-11 | method | Cluster break rule, big-cluster band |
| S7 | `studies/git17-verdict-cluster-timing-wave30-1214.md` (same-seat predecessor: 7 landings in a 20 s hub window 2026-12-14T19:01:43Z-19:02:03Z, per-row NIC, git quiet ~105 s), 2026-12-14 | 2026-12-14 | method | Same-seat hub-only precedent |
| S8 | `studies/git17-verdict-cluster-timing-wave32-1214.md` (same-seat git-measured predecessor: 25 commits in 42 s on 2026-12-12, median gap 2.0 s, max 3 s, hub lag 149-161 s), 2026-12-14 | 2026-12-14 | method | Same-seat git-measured contrast; condensation range |
| S9 | `studies/git31-verdict-cluster-timing-wave28-1214.md` (16 landings in 52 s on 2026-12-14, median gap 3.0 s, max 9 s at tail - git-measured class), 2026-12-14 | 2026-12-14 | method | Cross-wave placement |
| S10 | `studies/git38-verdict-cluster-timing-wave40-1214.md` (7 landings in a 74 s hub window 2026-12-14T19:44:09Z-19:45:23Z, per-row NIC - hub-only class), 2026-12-14 | 2026-12-14 | method | Cross-wave placement |
| S11 | `tools/study_freshness_check.py` (source-age classes; this file's CHECK), 2026-12-14 | 2026-12-14 | tool | Dated-source discipline |

In-threshold tally: 11 dated source rows (S1-S5, S7-S11 at 2026-12-14; S6 at 2026-12-11), all within the 60-day tool/data class and 2-year method class at reference date 2026-12-14. Proven math flagged and excluded from the count: 25 s span, mean gap 25/10 = 2.5 s, median bound 25/6 = 4.17 s, aggregate rate 11/25 = 0.44 landings/s, 534 s and 231 s quiet spans, 152 s / 357 s / 275 s / 82 s window-edge distances, 55 pairs and ~10% median sensitivity at n=11, condensation values 1.75/3.4/3.5 s per verdict.

## CHECK

Brief CHECK: `test -f studies/git17-verdict-cluster-timing-wave46-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-verdict-cluster-timing-wave46-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-verdict-cluster-timing-wave46-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent - pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git17-verdict-cluster-timing-wave46-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git17-verdict-cluster-timing-wave46-1214.md (new, only changed file)

---

*Study conducted 2026-12-14, reference date 2026-12-14.*
