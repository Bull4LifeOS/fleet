# git47 verdict-wave60-cluster 1214: verdict cluster timing inside the wave-60 batch (git train 2026-12-15T02:58:55-02:59:52Z, hub 2026-12-15T03:02:19-03:03:18Z, 25 landings, 59 s)

Study date: 2026-12-15

Slug: `git47-verdict-wave60-cluster-1214` · Seat: git47 · This row: `t_261215030847b31b41` (SL-GOAL fill25 cycle481; allocation git47 verdict-wave60-cluster; filed 2026-12-15T03:08:47Z, tier D) · Scope: the 25 rows that emptied seats when they landed git at hub 2026-12-15T03:02:19-03:03:18Z (git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50; proofs PASS) — in git47's predecessor form (`studies/git47-verdict-wave56-cluster-1214.md`, 2026-12-15): how the verdicts cluster in time, where inside the batch the timing loosens, whether the merged timeline is one cluster or two at the house rule (decided by the bridge gap, as at wave-56), whether wave-56's three pre-registered predictions hold, and which clocks are measurable versus NIC. Sibling wave-60 reads git17 (first cohort) and git39 (second cohort) are landed and cited, not duplicated; git43 ordering and git49 cluster-b are allocation-only in this clone at freeze. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git47-verdict-wave60-cluster-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git47-verdict-wave60-cluster-1214.md` absent; `studies/git49-verdict-wave60-cluster-b-1214.md` and `studies/git43-verdict-wave60-ordering-1214.md` likewise absent in this clone at HEAD `535812e`, while git17's and git39's wave-60 cluster reads have landed (`studies/git17-verdict-cluster-timing-wave60-1214.md`, `studies/git39-verdict-cluster-timing-wave60b-1214.md`, both 2026-12-15). This file is therefore gap-only against them: it owns (1) the position-resolved timing inside the train (blocks of five rows, gap halves), which neither sibling prices; (2) the bridge-gap merged-cluster decision in the wave-56 form and the check of wave-56's three predictions (`studies/git47-verdict-wave56-cluster-1214.md:156`, 2026-12-15); and (3) a carrier-tip freeze reconciliation, since the two siblings report different readable counts (10/25, 2/25) for the same wave. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) was restored before measuring and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-60 batch (hub 2026-12-15T03:02:19-03:03:18Z, 25 rows, 25 distinct seats, proofs PASS), how are the verdicts clustered in time — one merged cluster or two at the 120 s house rule, where inside the land train does the cadence loosen, do wave-56's predictions (git median 2.0-4.0 s; bridge >120 s; hub condensation >=2.25 s/verdict at n>=13) hold, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. Wave-56 in this seat's own form owned the bridge-gap decision: bridge 116 s <= 120 s made one merged cluster by 4 s, while the [116,222] s leg bracket straddled the break and decided nothing (`studies/git47-verdict-wave56-cluster-1214.md:88-99,129,147-156`, 2026-12-15). Gap-only against the landed wave-60 siblings: git17 priced whole-train stats, the leg series and rhythm (`studies/git17-verdict-cluster-timing-wave60-1214.md:72,89-104,141-153`, 2026-12-15); git39 priced head-drop, breaks 1-900 s and the wave-57 re-price test (`studies/git39-verdict-cluster-timing-wave60b-1214.md:79-86,153-171`, 2026-12-15). Neither prices *where* the 57 s / 59 s loosen or tighten inside the batch, neither runs the wave-56 prediction check in the wave-56 bridge form, and the siblings disagree on carrier-tip readability (10/25 vs 2/25) — three gaps owned here.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `535812e` (committer 2026-12-15T03:44:05Z; -05:00 stamps converted to UTC). Tier M: `git log --first-parent` contiguous run `3af8cc1` git16 2026-12-15T02:58:55Z through `0e65fc7` git8 02:59:52Z, gaps recomputed this run, seat set = brief 25/25. Tier B: hub window 03:02:19-03:03:18Z, n=25, proofs PASS, probe claimed16/todo9/blocked15, doubles git1,9,10,21,24,27,34,40, zero-open = the same 25 seats, scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z), from this row's brief (2026-12-15). Tier D: row-id filed decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land<->verdict pairing, carrier tips at this freeze (0/25 readable here, see Results).
- **PLAN:** (1) stand-down above; (2) recompute the land-train gaps and price position blocks (disjoint five-row blocks, cross-block gaps named) and gap halves; (3) tabulate the train (seat, hash, row id, filed, land); (4) decide merged clustering by the bridge gap in the wave-56 form and test wave-56 predictions (a)-(c); (5) reconcile carrier-tip counts across the three freezes (git17 10/25, git39 2/25, this clone 0/25); (6) quote hub conditional bounds; (7) ranked recipe with deciding numbers; (8) brief CHECK + freshness + full suite via the checker; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git47-verdict-wave56-cluster-1214.md:19`, 2026-12-15) the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: primary set is n=25 on both clocks (brief hub n=25 and in-clone train n=25, seat lists identical, measured 2026-12-15 — no subset discrepancy this wave, unlike wave-56's n=23 landed subset / n=24 train / n=25 boundary segment, `studies/git47-verdict-wave56-cluster-1214.md:31-33`, 2026-12-15). Position blocks are descriptive sensitivities over the same 24 measured gaps, never pooled into a second headline cadence.

## Question

For the 25 rows the brief lists as landed git in the wave-60 window (hub 2026-12-15T03:02:19-03:03:18Z, proofs PASS; seats git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50) — how are those verdicts clustered in time in this seat's wave-56 form: one merged cluster or two at the house rule, where inside the batch does the cadence sit, how wide is each clock, what leg separates them, do wave-56's predictions hold, and which clocks are measurable here versus NIC? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). Hub-side ordering is git43's allocation on this cohort (brief, 2026-12-15) and is cited, not duplicated. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land train only, where per-row times exist); max-gap position = argmax gap index / (n_gaps-1), 0 = head, 1 = tail; bridge gap = last land commit -> first hub verdict (an exact aggregate successive gap in the merged timeline, no per-row pairing needed); posting leg = [bridge gap, first land -> last verdict]; position blocks = disjoint five-row blocks of the train (cross-block gaps quoted separately, never dropped silently).

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-60 verdict window (tier B, n=25):** hub 2026-12-15T03:02:19Z-03:03:18Z, span 59 s, 25 rows / 25 distinct seats, proofs PASS. Probe at filing (tier B, this brief, 2026-12-15): claimed16 todo9 blocked15, doubles git1,9,10,21,24,27,34,40, zero-open = exactly the 25 brief seats, blocked15 rows/14 seats cited not edited, scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z). Per-row hub second and per-row hub order are NIC.
- **Wave-60 land train (tier M, n=25):** the 25 contiguous first-parent commits `3af8cc1` git16 02:58:55Z through `0e65fc7` git8 02:59:52Z (span 57 s), seat set measured identical to the brief (25/25, one row per seat), row id in the subject 25/25 (recomputed this run, 2026-12-15). Gaps recomputed from committer epochs this run: 2,2,2,2,2,2,2,2,2,2,2,3,1,3,3,2,2,3,4,3,3,3,2,3 s.
- **Position blocks (tier M derived):** five disjoint blocks of five consecutive rows (internal gaps only: indices 0-3, 5-8, 10-13, 15-18, 20-23); the four cross-block gaps (indices 4, 9, 14, 19 = 2,2,3,3 s) are quoted as their own row so block spans + cross gaps sum to the 57 s train span. Gap halves: first 12 gaps (indices 0-11) vs last 12 (indices 12-23).
- **Carrier-tip set (tier M):** for each of the 25 row ids, both methods were run this run at HEAD `535812e` (2026-12-15T03:44:05Z): `git rev-parse --verify` on `refs/heads/burst/<rowid>` and `refs/remotes/origin/burst/<rowid>` fails for all 25, and `git log --all --grep=<rowid>` returns exactly 1 commit (the squash) for all 25 — 0/25 readable in this clone at this freeze. Compared against git17's 10/25 and git39's 2/25 at their 03:14:20Z freeze (`studies/git17-verdict-cluster-timing-wave60-1214.md:15,108`, `studies/git39-verdict-cluster-timing-wave60b-1214.md:15,122-127`, both 2026-12-15) in Results.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. This row `t_261215030847b31b41` decodes to 2026-12-15T03:08:47Z — a post-wave-60 refill (329 s after the hub window end), excluded from the cohort. Proxy age filed->land is an upper bound, never a READY age.
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land<->verdict pairing; carrier tips at this freeze; any board export (none in clone).

Derived fields: land gap = successive squash difference; span = last minus first; condensation = span/(n-1); CV = pstdev/mean; bridge gap and leg bracket as above; bracket width = land span + hub span (identity). Hub window gets n + span + condensation plus conditional bounds (proven math over 24 non-negative gaps summing to 59 s: mean gap exactly 59/24 = 2.458 s, median in [0, 59/12 = 4.917] s, max gap in [2.458, 59] s).

## Results

### Wave-60 land train (tier M, recomputed 2026-12-15, HEAD `535812e`)

| Pos | Seat | Hash | Row id | Filed (tier D) | Land squash (UTC) |
|---:|---|---|---|---|---|
| 1 | git16 | `3af8cc1` | `t_2612150239384ee0dc` | 2026-12-15T02:39:38Z | 2026-12-15T02:58:55Z |
| 2 | git15 | `85feb51` | `t_2612150239388a75ae` | 2026-12-15T02:39:38Z | 2026-12-15T02:58:57Z |
| 3 | git3 | `2577c95` | `t_2612150239305f73ae` | 2026-12-15T02:39:30Z | 2026-12-15T02:58:59Z |
| 4 | git44 | `3d432af` | `t_2612150237416312ca` | 2026-12-15T02:37:41Z | 2026-12-15T02:59:01Z |
| 5 | git12 | `ad1f013` | `t_261215023938ae5103` | 2026-12-15T02:39:38Z | 2026-12-15T02:59:03Z |
| 6 | git42 | `bb0586e` | `t_261215022809b5f3d7` | 2026-12-15T02:28:09Z | 2026-12-15T02:59:05Z |
| 7 | git46 | `f303fb7` | `t_2612150228144b5a2f` | 2026-12-15T02:28:14Z | 2026-12-15T02:59:07Z |
| 8 | git14 | `1e2e758` | `t_261215023938290f53` | 2026-12-15T02:39:38Z | 2026-12-15T02:59:09Z |
| 9 | git18 | `fbcbc57` | `t_261215023730a46fb6` | 2026-12-15T02:37:30Z | 2026-12-15T02:59:11Z |
| 10 | git50 | `af0de0c` | `t_2612150228190babe6` | 2026-12-15T02:28:19Z | 2026-12-15T02:59:13Z |
| 11 | git19 | `f47c565` | `t_261215022758605fce` | 2026-12-15T02:27:58Z | 2026-12-15T02:59:15Z |
| 12 | git41 | `d0254eb` | `t_261215023739e2897b` | 2026-12-15T02:37:39Z | 2026-12-15T02:59:17Z |
| 13 | git17 | `d4af0fe` | `t_261215023728ca0145` | 2026-12-15T02:37:28Z | 2026-12-15T02:59:20Z |
| 14 | git20 | `de27ec4` | `t_261215022759743647` | 2026-12-15T02:27:59Z | 2026-12-15T02:59:21Z |
| 15 | git13 | `4ebe252` | `t_2612150227566b452b` | 2026-12-15T02:27:56Z | 2026-12-15T02:59:24Z |
| 16 | git2 | `4dfb0bc` | `t_26121502282182e377` | 2026-12-15T02:28:21Z | 2026-12-15T02:59:27Z |
| 17 | git49 | `2345feb` | `t_2612150228181c9ece` | 2026-12-15T02:28:18Z | 2026-12-15T02:59:29Z |
| 18 | git43 | `70a259c` | `t_2612150228113f7f8c` | 2026-12-15T02:28:11Z | 2026-12-15T02:59:31Z |
| 19 | git45 | `4fe8394` | `t_261215022813b1dca0` | 2026-12-15T02:28:13Z | 2026-12-15T02:59:34Z |
| 20 | git47 | `c667011` | `t_261215022816c53fc5` | 2026-12-15T02:28:16Z | 2026-12-15T02:59:38Z |
| 21 | git36 | `f044345` | `t_2612150237357d5348` | 2026-12-15T02:37:35Z | 2026-12-15T02:59:41Z |
| 22 | git11 | `6b6ad51` | `t_2612150227545efdd7` | 2026-12-15T02:27:54Z | 2026-12-15T02:59:44Z |
| 23 | git39 | `535ed6b` | `t_261215022806dcb2e1` | 2026-12-15T02:28:06Z | 2026-12-15T02:59:47Z |
| 24 | git10 | `4bbb66f` | `t_2612150237262135b4` | 2026-12-15T02:37:26Z | 2026-12-15T02:59:49Z |
| 25 | git8 | `0e65fc7` | `t_261215022751cfc6cb` | 2026-12-15T02:27:51Z | 2026-12-15T02:59:52Z |

Whole-train card (recomputed, matches both siblings): span 57 s, median gap 2.0 s, mean 2.375 s, pstdev 0.633 s, CV 0.267, max gap 4 s (gap index 18/23, position 0.783: git45 `4fe8394` 02:59:34Z -> git47 `c667011` 02:59:38Z — this seat's own wave-56 row sits immediately after the train's only 4 s gap; note git17's prose mislabels this gap "git43->git45" at `studies/git17-verdict-cluster-timing-wave60-1214.md:72`, corrected here and in git39 at `studies/git39-verdict-cluster-timing-wave60b-1214.md:75,86`, 2026-12-15). Filed spread (tier D): 707 s (2026-12-15T02:27:51Z git8 -> 02:39:38Z git16/git15/git12/git14), 12.4x the land span.

### Position-resolved timing inside the train (this file's gap; tier M derived)

| Block (rows) | Internal gaps (s) | Span | Mean gap | Median gap |
|---|---|---:|---:|---:|
| 1-5 | 2, 2, 2, 2 | 8 s | 2.00 s | 2.0 s |
| 6-10 | 2, 2, 2, 2 | 8 s | 2.00 s | 2.0 s |
| 11-15 | 2, 3, 1, 3 | 9 s | 2.25 s | 2.5 s |
| 16-20 | 2, 2, 3, 4 | 11 s | 2.75 s | 2.5 s |
| 21-25 | 3, 3, 2, 3 | 11 s | 2.75 s | 3.0 s |
| Cross-block gaps (between blocks) | 2, 2, 3, 3 | 10 s | 2.50 s | 2.5 s |

Block spans + cross-block gaps = 47 + 10 = 57 s (the train span; proven arithmetic). Gap halves: first 12 gaps sum 25 s (mean 2.083 s, median 2.0 s, first 11 gaps all exactly 2 s); last 12 gaps sum 32 s (mean 2.667 s, median 3.0 s). The second half runs 0.583 s/gap (+28.0%) slower than the first, and the loosening is broad, not a single outlier: excluding the sole 4 s gap, the last-11 mean is 28/11 = 2.545 s, still 22% above the first-half mean. Cumulative position: rows 1-5 cover 14.0% of the span, rows 1-10 31.6%, rows 1-15 50.9%, rows 1-20 75.4% — ten rows in under a third of the time is the only mild head-loading in the train, and it is a 2 s metronome phase, not a pause (contrast wave-57's 40 s head gap, `studies/git31-verdict-cluster-timing-wave57b-1214.md:82`, 2026-12-15, via git39). Neither sibling prices this block profile (`studies/git17-verdict-cluster-timing-wave60-1214.md:72`, `studies/git39-verdict-cluster-timing-wave60b-1214.md:77-86`, both 2026-12-15, whole-train and head-drop only).

### Verdict window and the merged-cluster decision (bridge form, as at wave-56)

| Field | Value | Tier |
|---|---|---|
| Hub window (n=25) | 2026-12-15T03:02:19Z-03:03:18Z, span 59 s | B |
| Condensation / rate | 59/24 = 2.458 s/verdict; 0.424 verdicts/s | B(derived) |
| Mean gap (conditional) | 2.458 s exactly | proven math |
| Median gap (conditional bound) | in [0, 4.917] s | proven math |
| Max gap (conditional bound) | in [2.458, 59] s | proven math |
| **Bridge gap: last land 02:59:52Z -> first verdict 03:02:19Z** | **147 s** | M x B, exact |
| Leg bracket [bridge, first land -> last verdict] | [147, 263] s, width 116 s = 57 + 59 | derived |

Merged decision in the wave-56 form (`studies/git47-verdict-wave56-cluster-1214.md:88-99`, 2026-12-15): git gaps are <=4 s, hub gaps are <=59 s by span bound (proven), and the bridge gap is 147 s > 120 s — so exactly one successive gap in the merged union timeline exceeds the house break, and wave-60 is **two merged clusters** (land train, then verdict window), margin 27 s above the break. This reverses wave-56, whose 116 s bridge merged everything into one cluster by a 4 s margin. The leg bracket [147,263] s lies wholly above 120 s here, so on this wave the bracket and the bridge agree; the bridge remains the deciding successive gap and the one to quote with its margin.

Wave-56 prediction check (predictions stated at `studies/git47-verdict-wave56-cluster-1214.md:156`, 2026-12-15):

| Prediction | Wave-60 reading | Verdict |
|---|---|---|
| (a) git median gap within 2.0-4.0 s on every subset | median 2.0 s (n=25; single set this wave) | holds |
| (b) merged clustering decided by bridge gap; treat \|bridge-120\| <=10 s as fragile | bridge 147 s, margin 27 s — not fragile; two clusters | holds (form confirmed, sign reversed vs wave-56) |
| (c) hub condensation >=2.25 s/verdict at n>=13 | 2.458 s/verdict at n=25 | holds (+9.2% over floor) |

### Carrier-tip freeze reconciliation (tier M)

| Freeze (measured) | Readable tips | Source |
|---|---:|---|
| git17 clone, HEAD `6c150cb` 2026-12-15T03:14:20Z | 10/25 (tips 02:45:52-02:52:59Z, tip->land median 571.5 s) | `studies/git17-verdict-cluster-timing-wave60-1214.md:15,108`, 2026-12-15 |
| git39 clone, HEAD `6c150cb` 2026-12-15T03:14:20Z | 2/25 (git36 `d518143` 02:50:15Z lag 566 s; git39 `225ab09` 02:50:32Z lag 555 s) | `studies/git39-verdict-cluster-timing-wave60b-1214.md:15,37,122-127`, 2026-12-15 |
| this clone, HEAD `535812e` 2026-12-15T03:44:05Z | **0/25** by both methods | this run (Method) |

Same wave, same HEAD in the first two rows, three different counts: tip readability is a property of which `burst/*` refs survive in a clone at measurement time (fetch/prune state), never of the wave. No synchrony claim in this file uses a tip; the all-25 evidence is the 707 s filed spread (tier D), which refutes exact seat synchrony without any tip at all.

## Findings

F1. **Wave-60 is two merged clusters at the house rule, decided by the bridge gap (147 s, margin 27 s) — the wave-56 form with the sign reversed.** Wave-56 merged into one cluster by a 4 s bridge margin (116 s, `studies/git47-verdict-wave56-cluster-1214.md:99,129`, 2026-12-15); wave-60's bridge (147 s) exceeds the 120 s break, so land train and verdict window are two successive-gap clusters. The [147,263] s bracket agrees this wave (wholly >120 s), but the bridge is still the deciding number and the margin is what must be quoted.

F2. **The cadence loosens inside the batch, broadly: first half 2.083 s/gap, second half 2.667 s/gap (+28%), with the first eleven gaps a pure 2 s metronome.** Five-row blocks read mean 2.00, 2.00, 2.25, 2.75, 2.75 s; excluding the single 4 s max gap leaves the second half at 2.545 s/gap, still 22% above the first half — drift, not an outlier. This position profile is priced here for the first time on this wave; whole-train CV (0.267) alone hides it.

F3. **All three wave-56 predictions hold at wave-60** (median 2.0 s in [2.0,4.0]; bridge decisive with a non-fragile 27 s margin; condensation 2.458 >= 2.25 at n=25). Wave-56's prediction (b) leg-above-120 refutation does not repeat: above-120 bridges are the majority form (waves 46/47/49/51/52/57/60), and wave-56's 116 s remains the exception, not a new level (`studies/git47-verdict-wave56-cluster-1214.md:125`, 2026-12-15).

F4. **The verdict window is one cluster of 25 in 59 s at 2.458 s/verdict (tier B), and one-cluster is free by span arithmetic** (59 s <= 120 s, so no hub gap can exceed the break; conditional on window = first-to-last). Per-row hub seconds, median/max point values, max-gap position and CV on the hub clock are NIC; bounds are mean exactly 2.458 s, median in [0,4.917] s, max in [2.458,59] s (proven math). No position profile can be priced on the hub clock — F2's drift is a land-clock statement only.

F5. **Carrier-tip readability reconciles as a freeze property, not a wave property: 10/25, 2/25 and 0/25 across three clones/freezes of the same wave.** A tip count quoted without clone + HEAD + measurement time is not evidence; at this freeze (HEAD `535812e`, 2026-12-15T03:44:05Z) tips are 0/25 by both methods here, so synchrony rests on the 707 s filed spread (12.4x the land span, tier D) alone.

F6. **A tight verdict window does not prove seats finished together.** Filed times span 707 s in two cohorts (cycle477 rows filed 02:27:51-02:28:21Z; cycle478/round-55 rows 02:37:26-02:39:38Z, tier D) against a 57 s land train and a 59 s verdict window. The cluster is the lander's cadence; this seat's own wave-56 row (`c667011`, pos 20) landed immediately after the train's only 4 s gap, mid-drift (block 16-20 mean 2.75 s).

## Ranked recipe: verdict-cluster timing rule (wave-60, git47 form)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Quote two clocks and decide merged clustering by the bridge gap with its margin: "land train n=25, 57 s, median gap 2.0 s, max 4 s at 0.783, CV 0.267; hub window n=25, 59 s, 2.458 s/verdict; bridge gap 147 s > 120 s break by 27 s ⇒ two merged clusters; leg bracket [147,263] s."** Deciding numbers: bridge = 03:02:19Z - 02:59:52Z = 147 s (tier M x B, 2026-12-15); wave-56's bridge was 116 s (one cluster by 4 s, `studies/git47-verdict-wave56-cluster-1214.md:99`, 2026-12-15) — same form, opposite sign, so the margin is the quote, not the count. | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Price position inside the train (five-row blocks or gap halves) beside the whole-train CV, and state whether loosening is drift or one outlier.** Deciding numbers: blocks 2.00/2.00/2.25/2.75/2.75 s; halves 2.083 vs 2.667 s/gap; second half excl. the 4 s max gap still 2.545 s/gap (+22%) — drift. Cost is a sort-free pass over the gap list already computed. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Quote carrier-tip readability only with clone + HEAD + measurement time, and never pool a readable subset to the cohort.** Deciding numbers: 10/25 (git17 freeze), 2/25 (git39 freeze), 0/25 (this freeze, HEAD `535812e` 2026-12-15T03:44:05Z) for one identical wave; synchrony rests on the 707 s filed spread instead. | 5 | 4 | 4 | 5 | **4.35** |
| 4 | **For a hub-only window, quote conditional bounds, never points: "mean 2.458 s exactly; median in [0,4.917] s; max in [2.458,59] s; position/CV NIC; one cluster free by span<=120 s arithmetic."** Deciding numbers: 24 non-negative gaps summing to the 59 s tier-B span (proven math). | 4 | 4 | 5 | 5 | **4.35** |
| 5 (REJECTED) | **Decide merged clustering from a bracket extreme or the first-to-first lag, merge both clocks into one cadence, or carry wave-56's one-cluster outcome (or wave-57's loose read) to the next wave unpriced.** Refuted on wave-60's own numbers: bridge 147 s puts two clusters in the merged timeline while the bracket [147,263] s and first-to-first lag (+204 s, order-preserved inference only) say nothing about successive gaps; the 57 s train (median 2.0 s) and 59 s hub window (conditional mean 2.458 s) have different cadence bases; and hub condensation moved 5.125 -> 2.458 s/verdict in one step at fixed n=25 (`studies/git39-verdict-cluster-timing-wave60b-1214.md:155`, 2026-12-15). | 2 | 3 | 5 | 1 | **2.70** |

Winner: rules 1 and 2 tied at 4.85, quoted as a pair (rule 1 is the cluster statement, rule 2 its inside-the-batch disclosure), as at wave-56 (`studies/git47-verdict-wave56-cluster-1214.md:154`, 2026-12-15). Measurable check for a follow-up row: on the next dual-clock wave, recompute (a) the bridge gap and its margin to 120 s before quoting any leg bracket — treat |bridge-120| <=10 s as fragile; (b) block/half means beside CV before calling a train uniform; (c) tip readability at that freeze with clone + HEAD named. A bridge margin quoted without its sign, a uniform-train claim whose halves differ >25%, or a tip count without a freeze refutes carrying this form unchanged.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` (re-read 2026-12-15); no board export is in this clone. Hub per-row gaps, order, CV, max-gap position and any hub-side position profile are unscanned; F2's drift is land-clock only. Hub ordering belongs to git43's allocation (brief, 2026-12-15), absent in-clone at freeze.
- **Conditional hub bounds assume the brief window is first-to-last.** Mean/median/max intervals assume 03:02:19Z and 03:03:18Z are the first and last verdict times. If the window is a rounded hub label, only the aggregate rate (0.424/s) and n survive unconditional.
- **Carrier tips are 0/25 readable at this freeze, and the count is freeze-dependent by construction.** Both methods fail for all 25 at HEAD `535812e` (2026-12-15T03:44:05Z) in this clone; the sibling counts (10/25, 2/25) are neither adopted nor refuted as wave facts — they priced their clones' ref state at their freeze. Tip->land and tip->verdict legs are unscanned here for all 25.
- **Position blocks are descriptive, five blocks on one wave.** Block means rest on 4 gaps each; the +28% half drift is exact arithmetic on measured gaps but a single-wave observation on one day (2026-12-15). No multi-wave drift constant is claimed.
- **Sibling facets unscanned here.** Git49's wave-60 cluster-b read and git43's ordering read are absent in-clone at freeze (checked 2026-12-15); git17's rhythm edges and git39's head-drop/break sensitivities are cited, not re-measured. Git17's max-gap seat label is corrected in Results from its own table.
- **Committer order is not hub order.** The train's seat order is a commit-clock fact; endpoint lags assume order preservation and are never used to decide clustering (the bridge gap is order-free).
- **Filed proxy ages are tier D upper bounds**, never READY ages; claim stamps are hub-only and NIC here.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215030847b31b41` (SL-GOAL fill25 cycle481, allocation git47 verdict-wave60-cluster): 25 rows landed git at 2026-12-15T03:02:19-03:03:18Z (git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50; proofs PASS); probe claimed16/todo9/blocked15, doubles git1,9,10,21,24,27,34,40, zero-open = the same 25 seats; scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n=25, probe |
| S2 | `git log --first-parent` + committer epochs recomputed this run at HEAD `535812e` (2026-12-15T03:44:05Z): train `3af8cc1` 02:58:55Z ... `0e65fc7` 02:59:52Z, gaps 2,2,2,2,2,2,2,2,2,2,2,3,1,3,3,2,2,3,4,3,3,3,2,3 s, seat set = brief 25/25, row id in subject 25/25; `git rev-list --all --since=2026-12-15T03:02:19Z --until=2026-12-15T03:03:18Z --count` = 0 | 2026-12-15 | tool (git measurement) | Land train, gaps, blocks, halves, CV, bridge lower edge |
| S3 | Carrier-tip census this run at HEAD `535812e` (2026-12-15T03:44:05Z): `rev-parse --verify` fails and `--all --grep` returns 1 commit for all 25 wave-60 row ids (0/25) | 2026-12-15 | tool (git measurement) | Tip freeze reconciliation (F5) |
| S4 | `studies/git47-verdict-wave56-cluster-1214.md:19,31-43,88-99,125,129,147-156` (bridge-gap form, wave-56 bridge 116 s one cluster by 4 s, predictions (a)-(c)), 2026-12-15 | 2026-12-15 | method | This file's form; prediction check (F3) |
| S5 | `studies/git17-verdict-cluster-timing-wave60-1214.md:15,72,89-104,108,141-153` (whole-train stats, leg [147,263] s, tips 10/25 at its freeze), 2026-12-15; `studies/git39-verdict-cluster-timing-wave60b-1214.md:15,37,75,79-86,122-127,153-171` (head-drop, breaks, tips 2/25, wave-57 re-price), 2026-12-15 | 2026-12-15 | method | Sibling gap-only citations; tip counts; max-gap seat correction |
| S6 | `studies/lander-wave-batching-1210.md:104-108` (cluster = maximal run gaps <=120 s), 2026-12-11 | 2026-12-11 | method | Cluster bands |
| S7 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S8 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:27:51Z (git8 `t_261215022751cfc6cb`) through 02:39:38Z (git16 et al.); this row `t_261215030847b31b41` filed 2026-12-15T03:08:47Z | 2026-12-15 | tool (tier D) | Filed spread 707 s; own refill lag 329 s |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; `ls tools/` this run: only this tool, door test absent), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S9 = 9 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means/block and half means of the gap list; CV = pstdev/mean; condensation = span/(n-1); bridge and bracket arithmetic (width = 57 + 59 = 116 s); conditional hub bounds (mean exactly 59/24 s, median <= 59/12 s, max in [2.458, 59] s); span<=120 s one-cluster guarantee; filed-span and percentage conversions.

## CHECK

Brief CHECK: `test -f studies/git47-verdict-wave60-cluster-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-verdict-wave60-cluster-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git47-verdict-wave60-cluster-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git47-verdict-wave60-cluster-1214.md`; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## FILES

studies/git47-verdict-wave60-cluster-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
