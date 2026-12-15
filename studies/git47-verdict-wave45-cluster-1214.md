# git47 verdict-wave45-cluster 1214: verdict cluster timing inside the wave-45 batch (git train 23:13:45-23:14:46Z, hub window 23:17:13-45Z)

Study date: 2026-12-15

Slug: `git47-verdict-wave45-cluster-1214` · Seat: git47 · This row: `t_26121423271997031f` (SL-GOAL fill11 cycle461; allocation git47 verdict-wave45-cluster; filed 2026-12-14T23:27:19Z by row-id decode, tier D) · Scope: for the wave-45 landing event — 12 rows landed git at hub window 2026-12-14T23:17:13Z-23:17:45Z (seats git11, git12, git13, git14, git15, git16, git23, git24, git25, git40, git47, git49; proofs PASS; git11 still covered) — how are those verdicts clustered in time: how many clusters on each clock, burst spans, inter-verdict gaps and where the long gaps sit, the leg between the git train and the hub window, band sensitivity, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git47-verdict-wave45-cluster-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git47-verdict-wave45-cluster-1214.md` absent; slug searched free (`studies/*wave45*` holds only the git12/13/14/15/16 facets, 2026-12-14). Brief probe facts (2026-12-14, quoted, not edited): claimed27 todo17 blocked15 at probe; zero-open git12,13,14,15,16,23,24,25,40,47,49 (11); doubles git1,2,3,4,8,9,10,19,21,27,34,42; scoped landed >=1881 (12 new since 2026-12-14T23:12:50Z). The pre-existing harness `opencode.json` modification present before this row's first edit is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-45 batch (12 rows at hub 2026-12-14T23:17:13Z-23:17:45Z, seats git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS; git11 still covered), how are verdicts clustered in time — one burst or several on each clock, burst span, inter-verdict gaps and where the long gaps sit, the git-to-hub posting leg, band sensitivity, inter-batch rhythm, and which clocks are measurable here versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, successive gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md` (2026-12-11). The two-stage shape (land cluster + verdict cluster separated by a >120 s posting leg) is owned by `studies/git31-verdict-cluster-timing-wave47-1214.md` (2026-12-15; leg [143,167] s) and replicated there for wave-46 (leg [152,208] s). Gap owned here: wave-45 is measurable on *both* clocks — unlike the hub-only waves (30/40/46 per `studies/git17-verdict-cluster-timing-wave46-1214.md`, 2026-12-14) its 12 carrier commits are in-clone (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md`, 2026-12-14, E3) — so this file prices the wave-45 leg bracket, the git gap shape (head/tail deceleration, max gap at the tail), and band sensitivity, which no prior wave read has. Same-seat predecessors: `studies/git47-verdict-wave32-ordering-1214.md` (2026-12-14; ordering only — this file does no ordering; git23 owns wave-45 ordering) and `studies/git17-verdict-cluster-timing-wave46-1214.md` (2026-12-14; conditional-bounds method for hub-only windows).
- **DATA:** Measured 2026-12-15 in this worktree. Row set and hub window from this row's brief (tier B, 2026-12-14) and `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:50` (E2, 2026-12-14). Per-row commit times (tier C): `git log --all` committer epochs for the 12 carrier hashes, re-verified this run (span 61 s, `510e0d8` git23 2026-12-14T23:13:45Z through `8c1347a` git47 23:14:46Z; same list at `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:51`, E3). Inter-wave bracket [29m01s, 30m05s] from `studies/git15-seat-claim-age-distribution-wave45-1214.md:64` (E8, 2026-12-14), tier B windows. Tier NIC: per-row hub verdict seconds (`burst/supervisor.py` `notes_of` drops event `at`), builder tips, claim stamps — never imputed. Note the reconciliation: git15's "0 commits in 23:17:13-45Z" (`studies/git15-seat-claim-age-distribution-wave45-1214.md:15`, 2026-12-14) and git12's 61 s git train are both true — the commits precede the hub window by the posting leg; different clocks, no contradiction.
- **PLAN:** (1) stand-down above; (2) fix the 12-row set from the brief + git12 E3 hash list; (3) recompute the 11 git gaps, median/mean/CV/max-gap position, and head-vs-tail means from committer epochs; (4) apply the >120 s rule and band sensitivity (5/10/30/60/120 s) on the git clock; (5) derive conditional hub bounds from the 32 s aggregate window (proven math, flagged); (6) bracket the git-to-hub leg window-to-window and test it against the 120 s break; (7) place wave-45 in the 2026-12-14/15 verdict-cluster series; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via checker; (10) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named seats and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), per in-tree precedent (`studies/git17-verdict-cluster-timing-wave46-1214.md:19`, 2026-12-14), so this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 12 rows the brief lists as landed git in the wave-45 window (hub 2026-12-14T23:17:13Z-23:17:45Z; seats git11, git12, git13, git14, git15, git16, git23, git24, git25, git40, git47, git49; proofs PASS; git11 still covered) — how are those verdicts clustered in time: one burst or several on each clock, how wide, how long between verdicts and where do the long gaps sit, how far does the hub verdict clock sit from the git commit clock, and which clocks are measurable here versus not-in-clone (NIC)? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py`, read 2026-12-14); a git commit exists iff the row LANDED, so the git clock times LANDED commits only. Hub-side *ordering* of the 12 verdicts is git23's allocation on this same cohort (brief, 2026-12-14) and is cited, not duplicated; this file owns cluster *timing* only.

Bands, fixed before results (2026-12-14): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 rows; condensation = span / (n-1) seconds per verdict; rate = n / span; CV = population standard deviation / mean of the gap list; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail. Sensitivity bands 5/10/30/60/120 s are also reported so the band choice is never hidden.

## Method

Row sets (all times UTC):

- **Wave-45 event (tier B, brief-relayed):** the 12 landings at hub 2026-12-14T23:17:13Z-23:17:45Z (32 s window), seats git11, git12, git13, git14, git15, git16, git23, git24, git25, git40, git47, git49, proofs PASS (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md:50`, E2, 2026-12-14). Per-row hub times are not in this brief, so per-row hub gaps/order are unavailable.
- **Per-row commit times (tier C, measured this run):** `git log --all` committer epochs (`%ct`) for the 12 carrier hashes, re-verified 2026-12-15: `510e0d8` git23 23:13:45Z, `82125c1` git14 +4 s, `7755b45` git25 +3 s, `43fccae` git11 +3 s, `666d5a3` git13 +3 s, `44bee34` git40 +6 s, `71abc32` git24 +4 s, `ca43a47` git12 +7 s, `8a26d5f` git49 +6 s, `b36861f` git16 +10 s, `973f009` git15 +13 s, `8c1347a` git47 +2 s (23:14:46Z) — all 2026-12-14, 61 s span. Same list and seat match at `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:51` (E3, 2026-12-14); exactly 12 commits in the two local minutes, one per cohort seat (E7 there), so no double-landing hides inside the train. Unlike waves 30/40/46 (0 commits in the hub window, per-row NIC), wave-45's git clock is fully per-row measurable — the commits simply land *before* the hub window, on the other side of the posting leg.
- **Neighbour batches (tier B):** wave-43 hub window 2026-12-14T22:47:40Z-22:48:12Z (`studies/git15-seat-claim-age-distribution-wave45-1214.md:43,64`, E6/E8, 2026-12-14) gives the inter-wave bracket [29m01s, 30m05s]; wave-44's window is not in this clone's evidence, so the bracket is explicitly two-wave-removed (L5 there).

Time fields (never conflated, all UTC):

- **Tier B (brief/hub relayed):** aggregate hub window 23:17:13Z-23:17:45Z; used only as a window-level bound.
- **Tier C (commit):** git committer time converted to UTC (offsets -05:00; an unconverted reading is 5 h wrong). Per-row gaps/order on this clock are measured, but committer order is never quoted as hub order.
- **Tier D (decoded):** row-id filing time, first 12 digits as YYMMDDHHMMSS UTC. My own row `t_26121423271997031f` decodes to 2026-12-14T23:27:19Z — a post-wave-45 refill, not a wave-45 landing (574 s after the hub window end; excluded from n=12).
- **Tier NIC:** per-row hub verdict seconds, builder-tip times, claim stamps.

Derived fields (computed only where per-row times exist): inter-verdict gap = successive commit difference inside a cluster; condensation = span/(n-1); the git-to-hub leg is bracketed window-to-window (earliest-possible to latest-possible pairing), exact without per-row hub seconds, following `studies/git31-verdict-cluster-timing-wave47-1214.md` (2026-12-15). For the hub window only conditional bounds are stateable, because the gap sum (the 32 s span) is fixed even though the gap list is NIC.

## Results

### Wave-45 on the git clock (tier C, measured 2026-12-15; all 2026-12-14)

Chronological gaps (s): **4, 3, 3, 3, 6, 4, 7, 6, 10, 13, 2** (git23→git14→git25→git11→git13→git40→git24→git12→git49→git16→git15→git47). Sum = 61 s span, n=12.

| Field | Value | Source |
|---|---|---|
| n (commits) | 12 | git log, one per brief seat |
| Span | 61 s (23:13:45Z-23:14:46Z) | tier C |
| Median gap | 4.0 s | sorted gaps [2,3,3,3,4,4,6,6,7,10,13] |
| Quartiles (exclusive) | Q1 3.0 s, median 4.0 s, Q3 7.0 s | proven computation on the gap list |
| Mean gap = condensation | 61/11 = 5.55 s/verdict | proven math |
| Rate | 12/61 = 0.197 commits/s (window rate) | proven math |
| Max gap | 13 s, gap #10 of 11 (git16→git15), position 9/10 = 0.9 (tail) | tier C |
| Min gap | 2 s, final gap (git15→git47) | tier C |
| CV | 0.582 (pstdev 3.23 s / mean 5.55 s) | proven computation |
| Head (first 5 commits) | span 13 s, mean gap 3.25 s | tier C |
| Tail (last 7 commits) | span 48 s, mean gap 6.86 s | tier C |

The train decelerates: the head's mean gap (3.25 s) is less than half the tail's (6.86 s), a 2.1x widening, and the single largest gap (13 s) sits at the tail (position 0.9). CV 0.582 is the loosest shape in the git-measured series below — a tight burst with a straggling tail, not a metronome.

### Band sensitivity (git clock, tier C)

| Break band | Clusters | Sizes | Reading |
|---:|---:|---|---|
| 5 s | 6 | 5, 2, 1, 1, 1, 2 | head run (git23…git13), git40+git24 pair, three singletons, git15+git47 pair |
| 10 s | 2 | 10, 2 | only the 13 s tail gap breaks the train |
| 30 s / 60 s / 120 s (house rule) | 1 | 12 | one cluster, span 61 s |

At the house >120 s rule wave-45 is one git cluster of n=12 spanning 61 s; the conclusion is band-robust from 30 s upward, and the 10 s read (2 clusters, sizes 10+2) is the first that splits it — exactly at the tail gap.

### Wave-45 on the hub clock (tier B window + conditional bounds, proven math)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 12 | B |
| Hub window | 2026-12-14T23:17:13Z-23:17:45Z, span 32 s | B |
| Clusters at >120 s rule | 1 cluster, n=12, span 32 s (inference from the aggregate window) | B + inference |
| Mean gap | 32/11 = 2.91 s, conditional on window = first-to-last | B + proven math |
| Median gap | in [0, 5.33] s, conditional bound only (32/6) | proven math |
| Max gap | in [2.91, 32] s, conditional bound only | proven math |
| Max-gap position, CV, per-row order | NIC | — |
| Rate | 12/32 = 0.375 landings/s (window rate, not a per-row rate) | B + proven math |

### The posting leg: two clusters across the two clocks (derived bracket)

| Pairing bound | Seconds |
|---|---|
| Latest git commit (23:14:46Z) → earliest hub verdict (23:17:13Z) | 147 s (minimum possible leg) |
| Earliest git commit (23:13:45Z) → latest hub verdict (23:17:45Z) | 240 s (maximum possible leg) |
| Endpoint lags if order were preserved (unproven) | 208 s (first→first), 179 s (last→last) |

Every possible git↔hub pairing falls inside [147, 240] s, so the bracket is exact without per-row hub seconds. The whole bracket exceeds the 120 s cluster break, so at the house rule wave-45 is **two clusters** — a 61 s git train and a 32 s hub window — not one merged burst. The bracket sits in the same band as wave-47's [143,167] s and wave-46's [152,208] s (`studies/git31-verdict-cluster-timing-wave47-1214.md`, 2026-12-15); it is the widest of the three (93 s wide) because wave-45's git span (61 s) is the widest land cluster of the set. Endpoint lags 179-208 s fall inside the prior [136,212] s commit→hub bracket (`studies/git12-claimed-to-land-cycle-time-wave45-1214.md:54`, E6, 2026-12-14).

### Inter-batch rhythm (tier B bracket)

Wave-43 hub window end 22:48:12Z → wave-45 hub window start 23:17:13Z is 29m01s minimum; start-to-start max is 30m05s (`studies/git15-seat-claim-age-distribution-wave45-1214.md:64`, E8, 2026-12-14). The [29m01s, 30m05s] bracket spans the unscanned wave-44 landing, so it is two waves removed, not a single-sweep cadence. Against that bracket the wave-45 busy spans are small: git 61 s and hub 32 s are 3.4% and 1.8% of the 1773 s bracket midpoint — conditional duty figures only, never a single-sweep duty (see Limits).

### Wave-45 in the verdict-cluster series (landed studies, dated)

| Wave | n | Span | Clock basis | Per-row shape |
|---|---:|---:|---|---|
| wave-7 (`studies/git17-verdict-cluster-timing-wave46-1214.md:82`, 2026-12-14) | 15 | 47 s | git | max gap 10 s; condensation 3.4 s |
| wave-28 (same table, 2026-12-14) | 16 | 52 s | git | median 3.0 s, max 9 s; condensation 3.5 s |
| wave-32 (same table, 2026-12-14) | 25 | 42 s | git | median 2.0 s, max 3 s; condensation 1.75 s |
| wave-46 (`studies/git17-verdict-cluster-timing-wave46-1214.md`, 2026-12-14) | 11 | 25 s | hub-only (git quiet in that clone) | NIC; mean-gap bound 2.5 s |
| wave-47 (`studies/git31-verdict-cluster-timing-wave47-1214.md`, 2026-12-15) | 5 | 15 s git / 9 s hub | both clocks | git median 3.5 s, CV 0.221; leg [143,167] s |
| **wave-45 (this read)** | **12** | **61 s git / 32 s hub** | **both clocks, per-row git** | **git median 4.0 s, mean 5.55 s, max 13 s at tail (0.9), CV 0.582; leg [147,240] s** |

Wave-45's git condensation (5.55 s/commit) is the loosest git-measured value in the series (wave-32: 1.75, wave-7: 3.4, wave-28: 3.5, wave-47 land: 3.75) and its hub condensation bound (2.91 s) sits inside the hub range (wave-46: 2.5, wave-47: 2.25). Consistency on the hub clock, looseness on the git clock — the two clocks must be quoted separately or the wave reads as either metronome or sprawl depending on which span is picked.

## Findings

F1. **Wave-45 is two clusters at the house rule, one on each clock.** The git train (12 commits, 61 s, max gap 13 s) is a single cluster at any band >=30 s; the hub window (12 verdicts, 32 s) infers as a single cluster. But every git↔hub pairing takes [147,240] s — above the 120 s break — so the merged event is two clusters separated by the posting leg, exactly the wave-47/wave-46 structure (`studies/git31-verdict-cluster-timing-wave47-1214.md`, 2026-12-15). Merging the clocks into one span would misstate both.

F2. **The git train decelerates and its long gap is at the tail.** Head mean gap 3.25 s (first 5 commits in 13 s) vs tail mean gap 6.86 s (last 7 in 48 s); max gap 13 s is gap #10 (git16→git15, position 0.9); CV 0.582 is the highest in the git-measured series (wave-47 land: 0.221). The last commit (`8c1347a`, git47, 23:14:46Z) follows a 2 s gap — the tail straggles, then snaps shut. Band sensitivity prices this honestly: 5 s → 6 clusters, 10 s → 2 clusters (10+2, split exactly at the 13 s tail gap), >=30 s → 1 cluster.

F3. **Wave-45 is git-measurable where waves 30/40/46 were not — because its commits precede the hub window.** Zero commits fall inside 23:17:13-45Z (`studies/git15-seat-claim-age-distribution-wave45-1214.md:15`, 2026-12-14), yet all 12 per-row commit times exist 147-240 s earlier (tier C, this run; E3 in `studies/git12-claimed-to-land-cycle-time-wave45-1214.md:51`, 2026-12-14). A hub-window-only search would have declared wave-45 NIC; the leg bracket is what makes the per-row git shape readable. Caveat: committer order is never hub order (hub per-row order remains NIC and is git23's facet).

F4. **The hub window still bounds its gap distribution conditionally.** On the min-to-max reading, 11 non-negative gaps sum to 32 s: mean exactly 2.91 s, median in [0, 5.33] s, max gap in [2.91, 32] s (proven math). Position and CV on the hub clock stay NIC. As in the wave-46 read (`studies/git17-verdict-cluster-timing-wave46-1214.md:67,95`, 2026-12-14), these are intervals, never point estimates.

F5. **No single-sweep rhythm or duty is stateable.** The only neighbouring bracket, [29m01s, 30m05s] from wave-43 (`studies/git15-seat-claim-age-distribution-wave45-1214.md:64`, 2026-12-14), spans the unscanned wave-44 landing. Busy spans (61 s git, 32 s hub) against that two-wave bracket give conditional duties of 3.4%/1.8% — reported as brackets, not as a cadence. The prior single-sweep cadence range (14.4-44.9 min, cited there) is not re-derived here.

F6. **This row is a post-wave-45 refill, not part of the wave.** Row `t_26121423271997031f` decodes to 2026-12-14T23:27:19Z, 574 s after the hub window end and 753 s after the git train end; it files after the seats were emptied and is excluded from n=12 (tier D).

## Ranked recipe: verdict-cluster timing rule for wave-45-style batches

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Quote two clocks, two clusters: "git train n=12, 61 s, median gap 4.0 s, max 13 s at tail (0.9), CV 0.582; hub window n=12, 32 s, mean-gap bound 2.91 s; posting leg [147,240] s > 120 s break ⇒ two clusters."** Deciding numbers: git gaps 4,3,3,3,6,4,7,6,10,13,2 sum 61 s (tier C, re-verified 2026-12-15); every git↔hub pairing in [147,240] s exceeds the 120 s house break (2026-12-11 rule); leg band matches wave-47 [143,167] s and wave-46 [152,208] s (2026-12-15). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Always report band sensitivity with the cluster count: "5 s → 6 clusters (5,2,1,1,1,2); 10 s → 2 (10,2); ≥30 s → 1 (12)."** Deciding numbers: the 13 s tail gap is the only gap >10 s; head mean gap 3.25 s vs tail 6.86 s (2.1x deceleration). A single-band quote hides the straggling tail that the next wave's ETA depends on. | 4 | 5 | 5 | 5 | **4.60** |
| 3 | **For a hub-only window, quote conditional gap bounds, never points: "mean 2.91 s; median in [0,5.33] s; max gap in [2.91,32] s; position/CV NIC."** Deciding numbers: 11 non-negative gaps summing to the 32 s tier-B window (proven math); precedent `studies/git17-verdict-cluster-timing-wave46-1214.md:95` (2026-12-14). | 4 | 4 | 5 | 5 | **4.35** |
| 4 (REJECTED) | **Merge the clocks into one burst span (23:13:45Z-23:17:45Z).** Refuted: the merged 240 s span mixes a 61 s commit train, a [147,240] s relay leg and a 32 s hub window; at the house rule the leg alone breaks the cluster, so one merged "cluster" contradicts the rule it cites. | 2 | 3 | 5 | 1 | **2.70** |
| 5 (REJECTED) | **Publish a hub point median/gap list or per-row hub order for wave-45.** Refuted: per-row hub seconds are NIC (`burst/supervisor.py` `notes_of` drops `at`, read 2026-12-14); only conditional bounds exist, and ordering is git23's facet on this cohort, not this file's. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1, with rule 2 as its mandatory companion (rule 1 is the timing statement; rule 2 prevents the band choice from hiding the tail). The deciding evidence is dual-clock measurability: wave-45's 12 commits are in-clone with per-row times (unlike hub-only waves 30/40/46), and its leg bracket [147,240] s is exact without any per-row hub pairing.

Measurable check for the winner's follow-up row: on the next dual-clock wave, recompute the git gap list and leg bracket at the >120 s rule; the winner predicts (a) git median gap within the series range 2.0-4.0 s, (b) leg bracket entirely above 120 s, and (c) at 10 s band at most 2 clusters. A leg bracket reaching below 120 s, or a git median above 4.0 s, refutes carrying these constants to that wave.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py` `notes_of` returns only `{by, note}` and drops the event `at` (read 2026-12-14); no board export is in this clone. Hub per-row gaps, order, CV and max-gap position are unscanned here; hub ordering on this cohort belongs to git23's allocation (brief, 2026-12-14).
- **Committer order is not hub order.** The git train's chronological seat order (git23 first, git47 last at 23:14:46Z) is a commit-clock fact only; whether the hub flipped in that order is unproven and NIC. Endpoint lags 208/179 s assume order preservation and are labelled as such.
- **Hub bounds are conditional.** Mean/median/max-gap intervals assume the brief window endpoints are the first and last landing times. If the window is a rounded hub label instead, only the aggregate rate (0.375/s) and the single-cluster inference survive.
- **Inter-wave bracket is two waves removed.** [29m01s, 30m05s] (wave-43→wave-45) spans wave-44, whose window is not in this clone; no single-sweep cadence or duty is derived from it (duty figures in Results are conditional on that bracket).
- **Second-cohort cluster read unscanned.** git49's verdict-wave45b-cluster allocation (brief, 2026-12-14) is a sibling facet on the same cohort; any bracket differences between the two reads are unscanned here (no git49 wave-45 file exists in this clone at write time).
- **Blocked seats unscanned.** The brief's blocked15 / HELP originals (14 seats at probe, 2026-12-14; `studies/git15-seat-claim-age-distribution-wave45-1214.md:15`) are cited, not edited or re-measured; whether any blocked row held a verdict inside the wave-45 spans is unscanned here. Blocked-seat recovery on this cohort belongs to git13/git16/git40 (study only).
- **True READY->LANDED per row is NIC.** Claim stamps are hub-only; this file times commits and the hub window, never the READY leg (git24's allocation, 2026-12-14).
- **Builder tips unscanned.** Tip→land legs (priced for wave-47 in `studies/git31-verdict-cluster-timing-wave47-1214.md`, 2026-12-15) are not computed for wave-45 carrier tips here.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **n=12 is one cohort on one day (2026-12-14).** Gap statistics are exact arithmetic on measured times; the cross-wave placement rests on single-wave studies. No multi-day repetition is claimed.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data sources within 60 days of 2026-12-15 (after 2026-10-16); method sources within 2 years (after 2024-12-15); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121423271997031f` (SL-GOAL fill11 cycle461, allocation git47 verdict-wave45-cluster): 12 rows landed git at hub 2026-12-14T23:17:13Z-23:17:45Z, seats git11,12,13,14,15,16,23,24,25,40,47,49, proofs PASS, git11 still covered; probe claimed27 todo17 blocked15, scoped landed >=1881 (12 new since 2026-12-14T23:12:50Z) | 2026-12-14 | tool (board relay) | Batch definition, seats, hub window, proofs, probe context, sibling allocations |
| S2 | `git log --all` committer epochs (`%ct`) for the 12 carrier hashes (`510e0d8` 1797290025 … `8c1347a` 1797290086), re-verified 2026-12-15 in this worktree: gaps 4,3,3,3,6,4,7,6,10,13,2 s, span 61 s, 2026-12-14T23:13:45Z-23:14:46Z | 2026-12-14 | tool (git) | Per-row git gaps, median/mean/CV, max-gap position, band sensitivity |
| S3 | `studies/git12-claimed-to-land-cycle-time-wave45-1214.md` (E2 hub window :50; E3 carrier list :51; E6 leg bracket vs [136,212] s :54; git47 row note :95), 2026-12-14 | 2026-12-14 | method | Cohort reconstruction, hub window relay, prior leg bracket |
| S4 | `studies/git15-seat-claim-age-distribution-wave45-1214.md` (:15 hub-window commit absence + probe/blocked list; :43/:64 wave-43 window and [29m01s,30m05s] bracket E8), 2026-12-14 | 2026-12-14 | method | Reconciliation of the git/hub clocks; inter-wave bracket |
| S5 | `studies/lander-wave-batching-1210.md` (maximal-run <=120 s cluster rule; break rule >120 s), 2026-12-11 | 2026-12-11 | method | Cluster break rule, big-cluster band |
| S6 | `studies/git31-verdict-cluster-timing-wave47-1214.md` (7ba9043 train :52-54; hub window table; leg table wave-47 [143,167] s / wave-46 [152,208] s :70-73), 2026-12-15 | 2026-12-15 | method | Two-stage two-cluster structure; leg comparators |
| S7 | `studies/git17-verdict-cluster-timing-wave46-1214.md` (conditional bounds method :67,:95; series table :82-88; `tools/` door note :19), 2026-12-14 | 2026-12-14 | method | Hub-bound method, cross-wave series, form precedent |
| S8 | `studies/git47-verdict-wave32-ordering-1214.md` (same-seat ordering predecessor; hub order unassigned), 2026-12-14 | 2026-12-14 | method | Same-seat predecessor; ordering boundary (git23 owns wave-45 ordering) |
| S9 | `burst/supervisor.py` `notes_of` (returns `{by, note}`, drops event `at`), read 2026-12-14; `superleader/ready_note.py` (READY/LANDED/SEEN/FIX vocabulary), read 2026-12-14 | 2026-12-14 | tool (code) | NIC marking of per-row hub seconds; verdict vocabulary |
| S10 | `tools/study_freshness_check.py` (source-age classes; this file's CHECK), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline |

In-threshold tally: 10 dated source rows (S1-S5, S7-S9 at 2026-12-14/11; S6, S10 at 2026-12-15), all within the 60-day tool/data class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: gap sum 61 s, median 4.0 s, quartiles 3.0/4.0/7.0 s, mean/condensation 61/11 = 5.55 s, pstdev 3.23 s, CV 0.582, max-gap position 0.9, head/tail means 3.25/6.86 s and 2.1x ratio, band cluster counts, hub bounds 32/11 = 2.91 s and 32/6 = 5.33 s, leg bounds 147/179/208/240 s, duty ratios 61/1773 and 32/1773, condensation values 1.75/3.4/3.5/3.75/2.5/2.25/5.55/2.91 s.

## CHECK

Brief CHECK: `test -f studies/git47-verdict-wave45-cluster-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-verdict-wave45-cluster-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git47-verdict-wave45-cluster-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git47-verdict-wave45-cluster-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git47-verdict-wave45-cluster-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
