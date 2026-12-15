# git47 verdict-wave51-cluster 1214: verdict cluster timing inside the wave-51 batch (git train 00:58:43-01:00:15Z, hub window 01:02:25-01:03:16Z)

Study date: 2026-12-15

Slug: `git47-verdict-wave51-cluster-1214` · Seat: git47 · This row: `t_26121501124449e1f2` (SL-GOAL fill25 cycle470; allocation git47 verdict-wave51-cluster; filed 2026-12-15T01:12:44Z by row-id decode, tier D) · Scope: for the wave-51 landing event — 23 rows landed git at hub window 2026-12-15T01:02:25Z-01:03:16Z (proofs PASS; seats git9,12,13,14,16,17,18,19,20,31,33,34,40,41,42,43,44,45,46,47,48,49,50, with git11 and git28 routing-out per the brief) — how are those verdicts clustered in time: how many clusters on each clock, burst spans, inter-verdict gaps and where the long gaps sit, the leg between the git train and the hub window, band and subset sensitivity, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git47-verdict-wave51-cluster-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git47-verdict-wave51-cluster-1214.md` absent; brief CHECK red on the absent file. Sibling wave-51 verdict files absent at freeze (git17 wave51, git31 wave51b, git49 wave51b-cluster, git43 ordering — checked 2026-12-15); the only wave51 study in-clone is `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (2026-12-15), cited gap-only below. Brief probe facts (2026-12-15, quoted, not edited): claimed19 todo8 blocked15 at probe; zero-open 25 seats git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50 (23 landed + git11,28 routing-out); doubles git1,2,3,10,21,24,27; blocked15 rows / 14 seats HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (cited, not edited); scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z).

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-51 batch (hub 2026-12-15T01:02:25Z-01:03:16Z, 23 landed rows, proofs PASS; git11,28 routing-out), how are verdicts clustered in time — one burst or several on each clock, burst span, inter-verdict gaps and where the long gaps sit, the git-to-hub posting leg, band and subset sensitivity (in-clone train n=25 vs brief landed n=23), inter-batch rhythm, and which clocks are measurable here versus NIC? Deliverable: this file only — question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, successive gaps <=120 s), the two-clocks discipline and the conditional-bounds method are owned by `studies/lander-wave-batching-1210.md` (2026-12-11), `studies/git47-verdict-wave45-cluster-1214.md` (2026-12-15, same seat; leg [147,240] s, git median 4.0 s, CV 0.582), `studies/git31-verdict-cluster-timing-wave47-1214.md` (2026-12-15; leg [143,167] s) and `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15; leg [128,184] s, hub condensation plateau 2.25 s/verdict). Wave-51 gaps no prior file prices: (1) it is the largest dated dual-clock cohort (n=25 in-clone train / n=23 hub-landed, vs n=12/5/13 in waves 45/47/49); (2) its brief-vs-clone subset split (git11, git28 routing-out hub-side, train commits in-clone) must be priced on the git clock and the leg, which the claim-age read (`studies/git28-seat-claim-age-distribution-wave51b-1214.md`, 2026-12-15) prices only for ages; (3) its git shape is neither wave-45's tail deceleration nor wave-47/49's tight burst — a tight 16-commit head, a 17 s + 11 s mid-train pause isolating two singletons, then a resynchronised tail — so band sensitivity is the deciding read here, not head/tail means.
- **DATA:** Measured 2026-12-15 in this worktree (tier M): `git log` committer epochs (converted to UTC) for the 25 contiguous train commits `f6dfc33^..a2009ec`, 2026-12-15T00:58:43-01:00:15Z, 92 s span, one single-file studies commit per zero-open seat, author==committer 25/25 (same freeze/seat match as `studies/git28-seat-claim-age-distribution-wave51b-1214.md:15,27-29`, 2026-12-15). Hub window, landed-23/routing-out split and probe mix from this row's brief (tier B, 2026-12-15). Wave-50 git train 2026-12-15T00:43:57-00:44:16Z from `studies/git29-fix-to-landed-wave50b-1214.md` (2026-12-15, tier M there); wave-51's own row filed 2026-12-15T01:12:44Z (tier D). Tier NIC: per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` drops event `at`, re-read this run), builder tips, claim stamps — never imputed.
- **PLAN:** (1) stand-down above; (2) fix cohort sets: primary in-clone train n=25 (DECIDED: the dated per-row resolutions that exist in this clone), brief landed subset n=23 as sensitivity (train minus git11 `f6dfc33` + git28 `58b0371`), hub clock n=23 only; (3) recompute git gaps, median/mean/CV/max-gap position and band sensitivity (5/10/30/60/120 s) on both subsets; (4) derive conditional hub bounds from the 51 s aggregate window (proven math, flagged); (5) bracket the git-to-hub leg window-to-window on the n=23 subset and test it against the 120 s break; (6) place wave-51 in the 2026-12-14/15 verdict-cluster series and the wave-49/50/51 rhythm; (7) ranked recipe with deciding numbers; (8) brief CHECK + freshness + full suite via checker; (9) restore the harness `opencode.json` edit and commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method (row sets + time fields + bands)/results table (n + medians/rates)/ranked recipe with deciding numbers/limits + unscanned scope all present with named seats and timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), per in-tree precedent (`studies/git28-seat-claim-age-distribution-wave51b-1214.md:11`, 2026-12-15), so this embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 23 rows the brief lists as landed git in the wave-51 window (hub 2026-12-15T01:02:25Z-01:03:16Z, proofs PASS; git11 and git28 routing-out) — how are those verdicts clustered in time: one burst or several on each clock, how wide, how long between verdicts and where do the long gaps sit, how far does the hub verdict clock sit from the git commit clock, does the answer change between the in-clone train (n=25) and the brief's landed subset (n=23), and which clocks are measurable here versus not-in-clone (NIC)? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py`); a git commit exists iff the row landed in-clone, so the git clock times LANDED commits only. Hub-side *ordering* of the verdicts is git43's allocation on this cohort (brief, 2026-12-15) and is cited, not duplicated; git17/git31/git49 own the sibling wave-51 verdict-cluster reads (absent at freeze, cited gap-only); this file owns the git47 seat's cluster-timing read.

Bands, fixed before results (2026-12-15): cluster = maximal run with successive gaps <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big clusters = n>=3 rows; condensation = span / (n-1) seconds per verdict; rate = n / span; CV = population standard deviation / mean of the gap list; max-gap position = argmax index / (n_gaps-1), 0 = head, 1 = tail. Sensitivity bands 5/10/30/60/120 s are also reported so the band choice is never hidden.

## Method

Row sets (all times UTC; tiers: M = measured in git this run, B = brief/hub relayed, D = row-id decode, NIC = not in clone):

- **Wave-51 git train (primary, tier M, n=25):** the 25 contiguous commits `f6dfc33^..a2009ec` (rev-list count 25 this run), one single-file studies commit per seat, committer 2026-12-15T00:58:43-01:00:15Z (92 s span), seats exactly the brief's zero-open list git9,11,12,13,14,16,17,18,19,20,28,31,33,34,40,41,42,43,44,45,46,47,48,49,50 (tier M; same freeze and seat match at `studies/git28-seat-claim-age-distribution-wave51b-1214.md:15,27-29`, 2026-12-15). DECIDED: primary = the in-clone train n=25, because its 25 per-row commit instants are the only per-row verdict-clock measurements that exist in this clone; no clock is relabelled.
- **Brief landed subset (sensitivity, n=23):** the brief counts 23 hub-landed rows plus git11,28 routing-out. Both excluded seats carry train commits in-clone (git11 `f6dfc33` first, git28 `58b0371` second), so the subset is priced, not assumed: every git-clock result is quoted at n=25 and at n=23 (train minus git11, git28; first subset commit git13 `48f8ac5` 00:58:50Z). The hub clock exists only for this subset (tier B window, n=23 flips).
- **Neighbour batches (tier M/B):** wave-50 git train 2026-12-15T00:43:57-00:44:16Z (n=10, 19 s; `studies/git29-fix-to-landed-wave50b-1214.md`, 2026-12-15) gives the preceding land-clock edge; wave-49 hub window 2026-12-15T00:31:16-00:31:43Z (`studies/git17-verdict-cluster-timing-wave49-1214.md`, 2026-12-15, tier B there) gives the preceding verdict-clock anchor. Wave-50's hub window is NIC in this clone, so verdict-clock rhythm through wave-50 is two waves removed.

Time fields (never conflated, all UTC):

- **Tier M (commit):** git committer time converted to UTC (offsets -05:00 in this clone; an unconverted reading is 5 h wrong). Per-row gaps/order on this clock are measured, but committer order is never quoted as hub order.
- **Tier B (brief/hub relayed):** aggregate hub window 01:02:25Z-01:03:16Z (51 s, 23 flips, proofs PASS); used only as a window-level bound.
- **Tier D (decoded):** row-id filing time, first 12 digits as YYMMDDHHMMSS UTC. This row `t_26121501124449e1f2` decodes to 2026-12-15T01:12:44Z — a post-wave-51 refill (568 s after the hub window end), not a wave-51 landing; excluded from both cohorts.
- **Tier NIC:** per-row hub verdict seconds, builder-tip times, claim stamps.

Derived fields (computed only where per-row times exist): inter-verdict gap = successive commit difference inside a cluster; condensation = span/(n-1); the git-to-hub leg is bracketed window-to-window (earliest-possible to latest-possible pairing), exact without per-row hub seconds, following `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15). For the hub window only conditional bounds are stateable, because the gap sum (the 51 s span) is fixed even though the gap list is NIC.

## Results

### Wave-51 on the git clock (tier M, measured 2026-12-15; all 2026-12-15)

Chronological seat order (n=25): git11→git28→git13→git14→git19→git17→git18→git16→git20→git47→git41→git44→git43→git42→git45→git50→git46→git31→git48→git49→git12→git9→git34→git40→git33. Gaps (s): **4, 3, 3, 5, 3, 3, 2, 1, 2, 2, 2, 3, 2, 2, 3, 17, 11, 7, 3, 5, 2, 2, 3, 2**. Sum = 92 s span, n=25.

| Field | n=25 train (primary) | n=23 landed subset | Source |
|---|---|---|---|
| Span | 92 s (00:58:43Z-01:00:15Z) | 85 s (00:58:50Z-01:00:15Z) | tier M |
| Median gap | 3.0 s | 3.0 s | sorted gaps, this run |
| Quartiles (exclusive) | Q1 2.0 s, median 3.0 s, Q3 3.75 s | Q1 2.0 s, median 3.0 s, Q3 3.5 s | proven computation |
| Mean gap = condensation | 92/24 = 3.83 s/verdict | 85/22 = 3.86 s/verdict | proven math |
| Rate | 25/92 = 0.272 commits/s (window rate) | 23/85 = 0.271 commits/s | proven math |
| Max gap | 17 s, gap #16 of 24 (git50→git46), position 15/23 = 0.652 | 17 s, gap #14 of 22 (git50→git46), position 13/21 = 0.619 | tier M |
| Second gap | 11 s (git46→git31), immediately after the max | 11 s (git46→git31) | tier M |
| Min gap | 1 s (git16→git20) | 1 s (git16→git20) | tier M |
| CV | 0.893 (pstdev 3.42 s / mean 3.83 s) | 0.924 (pstdev 3.57 s / mean 3.86 s) | proven computation |
| Head (first 16 commits) | span 40 s, mean gap 2.67 s | head 14: span 33 s, mean gap 2.54 s | tier M |
| Pause | git46 singleton after 17 s; git31 singleton after a further 11 s | same | tier M |
| Tail (git48…git33) | 7 commits, span 17 s, mean gap 2.83 s | same 7 | tier M |

The train is tight–pause–tight, not head/tail deceleration (contrast wave-45): the head 16 run at mean 2.67 s and the resynchronised tail 7 at mean 2.83 s are equally tight, and all dispersion sits in two consecutive mid-train gaps (17 s + 11 s = 28 s, 30% of the span in 2/24 gaps). CV 0.893 is the loosest git-measured shape in the series (wave-45: 0.582, wave-49: 0.520, wave-47: 0.221) — but the looseness is localised, not diffuse: 22/24 gaps are <=7 s and the median (3.0 s) is identical on both subsets. Excluding git11+git28 moves no git-clock median, quartile or max-gap seat; it only trims the head cluster (16→14) and the span (92→85 s).

### Band sensitivity (git clock, tier M)

| Break band | n=25 clusters | n=23 clusters | Reading |
|---:|---|---|---|
| 5 s | 4 (16, 1, 1, 7) | 4 (14, 1, 1, 7) | head run, git46 singleton, git31 singleton, tail run (the 7 s git31→git48 gap also splits) |
| 10 s | 3 (16, 1, 8) | 3 (14, 1, 8) | only the 17 s and 11 s pause gaps break the train |
| 30 s / 60 s / 120 s (house rule) | 1 (25) | 1 (23) | one cluster on each subset |

At the house >120 s rule wave-51 is one git cluster on either subset; the conclusion is band-robust from 30 s upward, and the first split that matters is at 10 s — exactly the two pause gaps. A 5 s read additionally splits at the tail's leading 7 s gap, which is a resynchronisation step, not a stall.

### Wave-51 on the hub clock (tier B window + conditional bounds, proven math; n=23 only)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 23 | B |
| Hub window | 2026-12-15T01:02:25Z-01:03:16Z, span 51 s | B |
| Clusters at >120 s rule | 1 cluster, n=23, span 51 s (inference from the aggregate window) | B + inference |
| Mean gap | 51/22 = 2.32 s, conditional on window = first-to-last | B + proven math |
| Median gap | in [0, 4.44] s, conditional bound only (sorted-gap bound (51/12 + 51/11)/2) | proven math |
| Max gap | in [2.32, 51] s, conditional bound only | proven math |
| Max-gap position, CV, per-row order | NIC | — |
| Rate | 23/51 = 0.451 landings/s (window rate, not a per-row rate) | B + proven math |

Hub condensation 2.32 s/verdict sits just above the wave-47/49 plateau of 2.25 s/verdict (`studies/git17-verdict-cluster-timing-wave49-1214.md:115`, 2026-12-15): the plateau neither falls nor breaks at n=23 — 2.32 vs 2.25 is a 0.07 s (3%) difference on a window-rate bound, not a new cadence.

### The posting leg: two clusters across the two clocks (derived bracket)

| Pairing bound (n=23 landed subset, the hub-clock cohort) | Seconds |
|---|---|
| Latest subset git commit (01:00:15Z, git33) → earliest hub verdict (01:02:25Z) | 130 s (minimum possible leg) |
| Earliest subset git commit (00:58:50Z, git13) → latest hub verdict (01:03:16Z) | 266 s (maximum possible leg) |
| Endpoint lags if order were preserved (unproven) | 215 s (first→first), 181 s (last→last) |
| Sensitivity: n=25 train bracket vs the same hub window (mismatched cohort — git11/git28 have no hub flip per the brief) | [130, 273] s |

Every possible subset git↔hub pairing falls inside [130, 266] s, so the bracket is exact without per-row hub seconds. The whole bracket exceeds the 120 s cluster break, so at the house rule wave-51 is **two clusters** — an 85 s git train (subset) and a 51 s hub window — not one merged burst. The lower bound (130 s) nestles inside the established [126,208] s band (waves 33/39/46/47/49 to 2026-12-15); the upper bound (266 s) exceeds every prior leg maximum (wave-45: 240 s) only because the bracket width (136 s) equals the widest span sum yet priced (85 s git + 51 s hub) — width is a span artefact, not a slower relay. Endpoint lags 181-215 s fall inside the prior leg band.

### Inter-batch rhythm (tier M/B brackets)

| Edge | Value |
|---|---|
| Wave-50 git train end (00:44:16Z) → wave-51 git train start (00:58:43Z) | 867 s (minimum land-clock edge) |
| Wave-50 git train start (00:43:57Z) → wave-51 git train end (01:00:15Z) | 978 s (maximum land-clock edge) |
| Wave-49 hub window end (00:31:43Z) → wave-51 hub window start (01:02:25Z) | 1842 s (minimum verdict-clock edge, two waves removed) |
| Wave-49 hub window start (00:31:16Z) → wave-51 hub window end (01:03:16Z) | 1920 s (maximum, two waves removed) |

The wave-50→wave-51 land edge [867, 978] s brackets the wave-47→49 land-step rhythm (~885/891 s steps, `studies/git17-verdict-cluster-timing-wave49-1214.md:121-124`, 2026-12-15): the ~15 min land cadence carries through wave-51 on the git clock. The verdict-clock edge is stated only as the two-wave bracket [1842, 1920] s because wave-50's hub window is NIC in this clone (no window quoted in the cycle469 brief, `studies/git29-fix-to-landed-wave50b-1214.md:112`, 2026-12-15) — no single-sweep verdict cadence is derived from it. Busy spans against the land edge are small: 92 s git span is ~10% of the 922 s edge midpoint — a conditional duty figure only (see Limits).

### Wave-51 in the verdict-cluster series (landed studies, dated)

| Wave | n | Span | Clock basis | Per-row shape |
|---|---:|---:|---|---|
| wave-45 (`studies/git47-verdict-wave45-cluster-1214.md`, 2026-12-15) | 12 | 61 s git / 32 s hub | both clocks | git median 4.0 s, max 13 s at tail (0.9), CV 0.582; leg [147,240] s |
| wave-47 (`studies/git31-verdict-cluster-timing-wave47-1214.md`, 2026-12-15) | 5 | 15 s git / 9 s hub | both clocks | git median 3.5 s, CV 0.221; leg [143,167] s; hub 2.25 s/verdict |
| wave-49 (`studies/git17-verdict-cluster-timing-wave49-1214.md`, 2026-12-15) | 13 | 29 s git / 27 s hub | both clocks | git median 2.0 s, max 6 s tail, CV 0.520; leg [128,184] s; hub 2.25 s/verdict |
| **wave-51 (this read)** | **25 train / 23 landed** | **92 s git (85 s subset) / 51 s hub** | **both clocks, per-row git** | **git median 3.0 s both subsets, max 17 s mid-train (0.652), CV 0.893/0.924; leg [130,266] s (n=23); hub 2.32 s/verdict** |

Wave-51's git median (3.0 s) sits inside the series range (2.0-4.0 s) on both subsets — the subset split does not move it, unlike the claim-age medians in the git28 read (35.88→86.23 min, 2026-12-15). Its CV is the series loosest, yet localised to two gaps; its hub condensation (2.32) extends the 2.25 plateau within 3%. Consistency on the hub clock, a localised pause on the git clock — the two clocks must be quoted separately or the wave reads as either metronome or sprawl depending on which span is picked.

## Findings

F1. **Wave-51 is two clusters at the house rule, one on each clock — on either subset.** The git train (n=25, 92 s, max gap 17 s; n=23 subset 85 s) is a single cluster at any band >=30 s; the hub window (23 verdicts, 51 s) infers as a single cluster. But every subset git↔hub pairing takes [130,266] s — above the 120 s break — so the merged event is two clusters separated by the posting leg, the fourth consecutive dual-clock wave with this structure (46: [152,208] s, 47: [143,167] s, 49: [128,184] s, 51: [130,266] s; all 2026-12-15). Merging the clocks into one span would misstate both.

F2. **The git train is tight–pause–tight; its long gaps are mid-train, not tail.** Head 16 (mean gap 2.67 s, span 40 s) and tail 7 (mean 2.83 s, span 17 s) are equally tight; between them, git46 sits alone after the series-max 17 s gap (git50→git46, position 0.652) and git31 alone after 11 s. CV 0.893 (n=25) / 0.924 (n=23) is the loosest in the git series, driven by 2/24 gaps carrying 28/92 s (30%) of the span — a localised landing pause, not diffuse sprawl, and not wave-45's tail deceleration (head 3.25 s vs tail 6.86 s there). Band sensitivity prices it honestly: 5 s → 4 clusters (16,1,1,7), 10 s → 3 (16,1,8), >=30 s → 1 (25); on the landed subset the sizes are 14,1,1,7 / 14,1,8 / 23.

F3. **The subset split (n=25 train vs n=23 landed) is priced and moves nothing that matters on the git clock — but it decides which leg bracket is honest.** Git median 3.0 s, Q1 2.0 s, max-gap seat (git50→git46) and band structure are identical on both subsets; only span (92→85 s), head size (16→14) and CV (0.893→0.924) move. The hub clock and the [130,266] s leg, however, belong to the n=23 subset alone: pairing the n=25 train to the hub window ([130,273] s) would assign hub flips to git11/git28 that the brief counts routing-out. This seat's own earlier commit (`745d7ce` git47, 00:59:09Z, in the head run) is part of the train; this refill row (filed 2026-12-15T01:12:44Z, 568 s after the window end) is not.

F4. **Wave-51 is git-measurable where hub-only waves were not — because its commits precede the hub window by the leg.** All 25 per-row commit times exist 130-273 s before the hub window (tier M, this run); zero commits fall inside 01:02:25-01:03:16Z. A hub-window-only search would have declared wave-51 NIC; the leg bracket is what makes the per-row git shape readable. Caveat: committer order is never hub order (hub per-row order remains NIC and is git43's facet).

F5. **The hub window still bounds its gap distribution conditionally, and the 2.25 s/verdict plateau holds.** On the min-to-max reading, 22 non-negative gaps sum to 51 s: mean exactly 2.32 s, median in [0, 4.44] s, max gap in [2.32, 51] s (proven math). Position and CV on the hub clock stay NIC. Condensation 2.32 s/verdict (n=23) vs the 2.25 plateau (waves 47, 49): within 3%, no fall below plateau and no break above the dated hub range (2.25-3.47 s/verdict, waves 28-49 to 2026-12-15). As in the wave-49 read, these are intervals, never point estimates.

F6. **Land rhythm carries (~867-978 s); verdict rhythm through wave-50 is not stateable.** The wave-50→wave-51 git edge [867,978] s brackets the ~888 s land-step rhythm measured wave-47→49 (2026-12-15). The verdict-clock edge wave-49→wave-51 is only the two-wave bracket [1842,1920] s because wave-50's hub window is NIC in this clone; no single-sweep cadence or duty on the hub clock is derived from it (the ~10% git duty figure in Results is conditional on the land edge).

## Ranked recipe: verdict-cluster timing rule for wave-51-style batches

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Quote two clocks, two clusters, named subset: "git train n=25, 92 s, median gap 3.0 s, max 17 s mid-train (0.652), CV 0.893 (subset n=23: 85 s, median 3.0 s, CV 0.924); hub window n=23, 51 s, mean-gap bound 2.32 s; posting leg [130,266] s > 120 s break ⇒ two clusters."** Deciding numbers: git gaps 4,3,3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2 sum 92 s (tier M, measured 2026-12-15); every subset git↔hub pairing in [130,266] s exceeds the 120 s house break (2026-12-11 rule); leg lower bound inside the [126,208] s band of waves 46/47/49 (2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Always report band sensitivity with the cluster count: "5 s → 4 clusters (16,1,1,7); 10 s → 3 (16,1,8); ≥30 s → 1 (25)."** Deciding numbers: only the 17 s and 11 s pause gaps exceed 10 s (2/24 gaps, 30% of span); head mean gap 2.67 s ≈ tail 2.83 s, so the pause — not deceleration — is the shape. A single-band quote at 120 s hides the isolated git46/git31 singletons that the next wave's ETA depends on. | 4 | 5 | 5 | 5 | **4.60** |
| 3 | **For a hub-only window, quote conditional gap bounds, never points: "mean 2.32 s; median in [0,4.44] s; max gap in [2.32,51] s; position/CV NIC."** Deciding numbers: 22 non-negative gaps summing to the 51 s tier-B window (proven math); precedent `studies/git17-verdict-cluster-timing-wave49-1214.md` (2026-12-15). | 4 | 4 | 5 | 5 | **4.35** |
| 4 | **Never infer seat synchrony from a tight verdict cluster; report the filed spread where readable.** Deciding numbers: the wave-51 cohort filed across 145.73 min (8 fills, 2026-12-14T22:11:50Z-2026-12-15T00:37:34Z, `studies/git28-seat-claim-age-distribution-wave51b-1214.md:82`, 2026-12-15) while its git train spans 92 s and its hub window 51 s. | 5 | 3 | 4 | 5 | **4.30** |
| 5 (REJECTED) | **Merge the clocks into one burst span (00:58:43Z-01:03:16Z), or pair the n=25 train to the hub window.** Refuted: the merged 273 s span mixes a 92 s commit train, a [130,266] s relay leg and a 51 s hub window; at the house rule the leg alone breaks the cluster, and the n=25 pairing assigns hub flips to git11/git28, which the brief counts routing-out (2026-12-15). | 2 | 3 | 5 | 1 | **2.70** |
| 6 (REJECTED) | **Publish a hub point median/gap list or per-row hub order for wave-51.** Refuted: per-row hub seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops `at`, re-read 2026-12-15); only conditional bounds exist, and ordering is git43's facet on this cohort, not this file's. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1, with rules 2-3 as mandatory companions (rule 1 is the timing statement; rule 2 prevents the band choice from hiding the mid-train pause; rule 3 keeps the hub clock interval-valued). The deciding evidence is dual-clock measurability at the largest dated n: wave-51's 25 commits are in-clone with per-row times, its leg bracket [130,266] s is exact without any per-row hub pairing, and its subset sensitivity is priced rather than assumed.

Measurable check for the winner's follow-up row: on the next dual-clock wave, recompute the git gap list and leg bracket at the >120 s rule; the winner predicts (a) git median gap within the series range 2.0-4.0 s on both the in-clone train and any brief-landed subset, (b) leg bracket entirely above 120 s with lower bound inside [126,208] s, and (c) hub condensation within 3% of the 2.25 s/verdict plateau until a wave at comparable n breaks below it. A leg bracket reaching below 120 s, a subset-sensitive git median, or hub condensation below 2.25 s/verdict at n>=13 refutes carrying these constants to that wave.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` (re-read 2026-12-15); no board export is in this clone. Hub per-row gaps, order, CV and max-gap position are unscanned here; hub ordering on this cohort belongs to git43's allocation (brief, 2026-12-15).
- **Committer order is not hub order.** The git train's chronological seat order (git11 first at 00:58:43Z, git33 last at 01:00:15Z) is a commit-clock fact only; whether the hub flipped in that order is unproven and NIC. Endpoint lags 215/181 s assume order preservation and are labelled as such.
- **Hub bounds are conditional.** Mean/median/max-gap intervals assume the brief window endpoints are the first and last landing times. If the window is a rounded hub label instead, only the aggregate rate (0.451/s) and the single-cluster inference survive.
- **Subset discrepancy stated, not resolved.** The brief counts 23 hub-landed flips plus git11,28 routing-out (tier B, 2026-12-15); in-clone both seats carry train commits (`f6dfc33` 00:58:43Z, `58b0371` 00:58:47Z) inside the 25-commit segment (tier M). No git-clock finding depends on choosing between subsets — both are quoted wherever they differ (span, head size, CV, leg bracket) — but the hub classification mechanism itself is unscanned here. The n=25 leg sensitivity [130,273] s is mismatched-cohort arithmetic and is never quoted as the wave-51 leg.
- **Inter-wave verdict bracket is two waves removed.** [1842,1920] s (wave-49→wave-51, hub clock) spans wave-50, whose hub window is not in this clone (`studies/git29-fix-to-landed-wave50b-1214.md:112`, 2026-12-15); no single-sweep verdict cadence or duty is derived from it (the ~10% git duty figure in Results is conditional on the git-clock land edge [867,978] s).
- **Sibling wave-51 verdict reads unscanned.** git17 (wave51), git31 (wave51b) and git49 (wave51b-cluster) verdict-cluster allocations and git43's ordering read are parallel-seat facets on this same cohort, absent from this clone at freeze (checked 2026-12-15); any bracket or shape differences between the reads are unscanned here. This file's gap is the git47-seat read: both subsets priced on the git clock, the localised mid-train pause, and the n=23 leg.
- **Blocked seats unscanned.** The brief's blocked15 / HELP originals (14 seats at probe, 2026-12-15) are cited, not edited or re-measured; whether any blocked row held a verdict inside the wave-51 spans is unscanned here. Blocked-seat recovery on this cohort belongs to git9/git13/git16/git19/git40 (brief, 2026-12-15, study only).
- **True READY->LANDED per row is NIC.** Claim stamps are hub-only; this file times commits and the hub window, never the READY leg (git11/git12 claimed-to-land allocations, brief 2026-12-15).
- **Builder tips unscanned.** Tip→land legs are not computed for wave-51 carrier tips here (priced for waves 47/49 in the cited reads, 2026-12-15); no seat-synchrony claim is made beyond the filed spread cited in rule 4.
- **n=25 is one cohort on one day (2026-12-15).** Gap statistics are exact arithmetic on measured times; the cross-wave placement rests on single-wave studies. No multi-day repetition is claimed.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py`: tool/data sources within 60 days of 2026-12-15 (after 2026-10-16); method sources within 2 years (after 2024-12-15); proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121501124449e1f2` (SL-GOAL fill25 cycle470, allocation git47 verdict-wave51-cluster): 23 rows landed git at hub 2026-12-15T01:02:25Z-01:03:16Z, proofs PASS, git11,28 routing-out; 25 zero-open seats; probe claimed19 todo8 blocked15; doubles git1,2,3,10,21,24,27; blocked15/14 seats; scoped landed >=1937 (23 new since 2026-12-15T01:02:24Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, subset split, probe context, sibling allocations |
| S2 | `git log` committer epochs (`%ct`, -05:00 converted to UTC) recomputed this run: train `f6dfc33^..a2009ec`, 25 commits 2026-12-15T00:58:43Z-01:00:15Z, gaps 4,3,3,5,3,3,2,1,2,2,2,3,2,2,3,17,11,7,3,5,2,2,3,2 s, span 92 s | 2026-12-15 | tool (git) | Per-row git gaps, median/mean/CV, max-gap position, band sensitivity, subset pricing |
| S3 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md` (:15,:27-29 train freeze and seat match; :67 bracket [130,273] s; :82 filed span 145.73 min over 8 fills; :129 git11/git28 routing-out discrepancy), 2026-12-15 | 2026-12-15 | tool (peer study) | Train corroboration, cohort bracket, filed spread, subset mechanism limits |
| S4 | `studies/git47-verdict-wave45-cluster-1214.md` (same-seat predecessor: git gaps 4,3,3,3,6,4,7,6,10,13,2, median 4.0 s, CV 0.582, leg [147,240] s), 2026-12-15 | 2026-12-15 | method | Two-clock form, band-sensitivity method, series comparator |
| S5 | `studies/git31-verdict-cluster-timing-wave47-1214.md` (land 2026-12-14T23:58:39-54Z, hub 2026-12-15T00:01:17-26Z, leg [143,167] s; wave-46 replicate [152,208] s), 2026-12-15 | 2026-12-15 | method | Two-stage structure; leg comparator |
| S6 | `studies/git17-verdict-cluster-timing-wave49-1214.md` (hub 2026-12-15T00:31:16-43Z, leg [128,184] s, hub plateau 2.25 s/verdict; land steps 885/891 s), 2026-12-15 | 2026-12-15 | method | Leg band, hub plateau, rhythm comparator |
| S7 | `studies/lander-wave-batching-1210.md` (maximal-run <=120 s cluster rule; successive-gap >120 s break), 2026-12-11 | 2026-12-11 | method | Cluster break rule |
| S8 | `studies/git29-fix-to-landed-wave50b-1214.md` (wave-50 train 2026-12-15T00:43:57-00:44:16Z; no wave-50 hub window quoted, :112), 2026-12-15 | 2026-12-15 | tool (peer study) | Preceding land edge; verdict-rhythm limit |
| S9 | `burst/supervisor.py:102-106` `notes_of` (returns `{by, note}`, drops event `at`), re-read 2026-12-15; `superleader/ready_note.py` (READY/LANDED vocabulary) | 2026-12-15 | tool (code) | NIC marking of per-row hub seconds; verdict vocabulary |
| S10 | `tools/study_freshness_check.py` (source-age classes; this file's CHECK) and `ls tools/` this run (door test absent; sibling wave-51 verdict files absent), 2026-12-15 | 2026-12-15 | tool | Dated-source discipline; stand-down |

In-threshold tally: 10 dated source rows (S1-S3, S8-S10 at 2026-12-15; S4-S6 at 2026-12-15; S7 at 2026-12-11), all within the 60-day tool/data class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: gap sums 92/85 s, medians 3.0/3.0 s, quartiles 2.0/3.0/3.75 s and 2.0/3.0/3.5 s, means/condensations 92/24 = 3.83 s and 85/22 = 3.86 s, pstdevs 3.42/3.57 s, CVs 0.893/0.924, max-gap positions 0.652/0.619, head/tail means 2.67/2.83 s, band cluster counts, hub bounds 51/22 = 2.32 s and (51/12 + 51/11)/2 = 4.44 s, leg bounds 130/181/215/266 s, rhythm edges 867/978/1842/1920 s, refill lag 568 s.

## CHECK

Brief CHECK: `test -f studies/git47-verdict-wave51-cluster-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-verdict-wave51-cluster-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git47-verdict-wave51-cluster-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git47-verdict-wave51-cluster-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git47-verdict-wave51-cluster-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
