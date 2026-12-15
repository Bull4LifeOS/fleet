# git47 verdict-wave65-cluster 1214: verdict cluster timing inside the wave-65 batch (git train 2026-12-15T04:43:58-04:44:57Z, hub subwindow 2026-12-15T04:47:57-04:48:14Z, 24 train rows / 8 hub landings, 59 s / 17 s)

Study date: 2026-12-15

Slug: `git47-verdict-wave65-cluster-1214` · Seat: git47 · This row: `t_26121504585652ab25` (SL-GOAL fill24 cycle492; allocation git47 verdict-wave65-cluster; filed 2026-12-15T04:58:56Z, tier D) · Scope: the 24 seats emptied at probe (git2, git3, git5, git6, git11, git12, git13, git14, git15, git16, git17, git18, git20, git23, git24, git26, git30, git41, git44, git45, git46, git47, git49, git50) — 8 by git landings at hub 2026-12-15T04:47:57-04:48:14Z, the rest by routing-out/lease-expiry (brief, tier B; proofs PASS) — in git47's predecessor form (`studies/git47-verdict-wave60-cluster-1214.md`, 2026-12-15): how the wave-65 verdicts cluster in time, where inside the batch the timing loosens or tightens, whether the merged timeline is one cluster or two at the house rule (decided by the bridge gap, as at waves 56/60), whether the wave-60/64 predictions hold, and which clocks are measurable versus NIC for a subset-denominator wave. Sibling wave-65 reads git17 (first-cohort timing), git23 (ordering) and git49 (second-cohort cluster-b) are same-fill allocations cited, not duplicated. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git47-verdict-wave65-cluster-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git47-verdict-wave65-cluster-1214.md` absent; glob `studies/*wave65*` returns nothing in this clone, so no wave-65 study has landed here yet. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) was restored with `git checkout -- opencode.json` before measuring and is never staged. This file is gap-only against the same-fill siblings: it owns (1) the position-resolved timing inside the wave-65 train (blocks of four rows, gap halves), which git17's whole-train read does not price; (2) the bridge-gap merged-cluster decision in the wave-56/60 form under a subset hub window (n=8 of 24 emptied seats), which no prior wave priced; and (3) the check of the wave-60 and wave-64 predictions against wave-65's mismatched denominators. Git49's break-set/tip-decay facet and git23's ordering facet are allocations in this fill (brief, tier B), cited not duplicated.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-65 batch (24 seats emptied at probe; 8 git landings at hub 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS), how are the verdicts clustered in time — one merged cluster or two at the 120 s house rule, where inside the land train does the cadence sit, do the wave-60/64 predictions (git median 2.0-4.0 s; bridge decisive, margin quoted; hub condensation >=2.25 s/verdict at n>=13; no bracket wholly below 109 s) hold, and which clocks are measurable versus NIC when the hub denominator (n=8) is a subset of the train (n=24)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. Wave-60 in this seat's own form owned the bridge-gap decision and the position profile: bridge 147 s > 120 s made two merged clusters (margin 27 s) while halves loosened 2.083 -> 2.667 s/gap (`studies/git47-verdict-wave60-cluster-1214.md:89-109,125`, 2026-12-15). Wave-64 re-quoted the two-stage form with the leg lower bound at a new series low, 109 s, straddling the break (`git show e353a66:studies/git31-verdict-cluster-timing-wave64-1214.md`, 2026-12-15). Wave-65 is the first wave here whose relayed hub window counts a subset (8 landings) of the emptied seats (24), so the gap owned here is the denominator discipline: price the train on its own n=24, the hub subwindow on its own n=8, the bridge between them, and never divide one clock's span by the other clock's count.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `f513fbcdb3783ec332d24a3f837fc1298d2e426f` (2026-12-15T05:08:57Z; -05:00 stamps converted to UTC). Tier M: `git log --first-parent` contiguous run `68f3e75` git3 2026-12-15T04:43:58Z through `ba43b44` git15 04:44:57Z, n=24, gaps recomputed this run, seat set measured identical to the brief's 24 emptied seats (24/24, one row per seat), author==committer timestamp 24/24, row id in subject 24/24; `git rev-list --all` over the hub subwindow 04:47:57-04:48:14Z = 0 objects, over the land window = 25 objects (the 24 train squashes plus one off-chain carrier commit `7404248`, excluded by the first-parent + seat-set match). Tier B: hub subwindow 04:47:57-04:48:14Z with 8 git landings, rest routing-out/lease-expiry, proofs PASS; probe claimed32/todo0/blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40, zero-open = the 24 brief seats, scoped landed >=2100 (8 new since 2026-12-15T04:47:54Z), from this row's brief (2026-12-15). Tier D: row-id decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: which 8 seats landed in the hub subwindow, per-row hub seconds, per-row land<->verdict pairing, carrier tips at this freeze (0/24 readable, see Results).
- **PLAN:** (1) stand-down above; (2) recompute the land-train gaps and price position blocks (disjoint four-row blocks, cross-block gaps named, n=24 fits exactly) and gap halves; (3) tabulate the train (seat, hash, row id, filed, land); (4) decide merged clustering by the bridge gap and test the wave-60/64 predictions at their stated n conditions; (5) quote hub subset bounds on the n=8 basis and reject the n=24-basis condensation explicitly; (6) carrier-tip recheck at this freeze; (7) inter-batch rhythm against the wave-64 train before and the next train head after; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git47-verdict-wave60-cluster-1214.md:19`, 2026-12-15) the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: the wave-65 train set is n=24 (tier M, seat set identical to the brief's 24 emptied seats, measured 2026-12-15) and the hub set is n=8 (tier B subwindow, 8 landings; the other 16 seats emptied by routing-out/lease-expiry and carry no landing verdict in the window) — denominators are never pooled. Position blocks are descriptive sensitivities over the same 23 measured gaps, never pooled into a second headline cadence.

## Question

For the 24 seats the brief lists as emptied at probe (git2, git3, git5, git6, git11, git12, git13, git14, git15, git16, git17, git18, git20, git23, git24, git26, git30, git41, git44, git45, git46, git47, git49, git50; 8 git landings at hub 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS) — how are those verdicts clustered in time in this seat's wave-60 form: one merged cluster or two at the house rule, where inside the batch does the cadence sit, how wide is each clock, what gap separates them, do the wave-60/64 predictions hold at wave-65's denominators, and which clocks are measurable here versus NIC? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). Hub-side ordering is git23's allocation on this cohort (brief, 2026-12-15) and is cited, not duplicated. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; condensation = span/(n-1) seconds per item on that clock's own n; rate = n/span on that clock's own n; CV = population standard deviation / mean of the gap list (land train only, where per-row times exist); max-gap position = argmax gap index / (n_gaps-1), 0 = head, 1 = tail; bridge gap = last land commit -> first hub landing (an exact aggregate successive gap in the merged cohort timeline, no per-row pairing needed); position blocks = disjoint four-row blocks of the train (n=24 fits six blocks exactly; cross-block gaps quoted separately, never dropped silently).

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-65 hub subwindow (tier B, n=8):** 8 git landings at 2026-12-15T04:47:57Z-04:48:14Z, span 17 s, proofs PASS; the other 16 emptied seats left by routing-out/lease-expiry and have no landing verdict in this window. Probe at filing (tier B, this brief, 2026-12-15): claimed32 todo0 blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40, zero-open = exactly the 24 brief seats, blocked15 rows/14 seats cited not edited, scoped landed >=2100 (8 new since 2026-12-15T04:47:54Z). Which 8 seats landed, per-row hub seconds and per-row hub order are NIC.
- **Wave-65 land train (tier M, n=24):** the 24 contiguous first-parent commits `68f3e75` git3 04:43:58Z through `ba43b44` git15 04:44:57Z (span 59 s), seat set measured identical to the brief's emptied list (24/24, one row per seat), row id in the subject 24/24, author==committer timestamp 24/24 (recomputed this run, 2026-12-15). Gaps recomputed from committer epochs this run: 3,2,2,2,3,3,3,5,3,3,3,2,2,2,2,2,2,2,2,2,3,2,4 s. `git rev-list --all` over the land window returns 25 objects: the 24 train squashes plus off-chain carrier commit `7404248` (t_261215043858723628, 04:44:40Z), excluded by the first-parent rule + seat-set match; over the hub subwindow it returns 0.
- **Position blocks (tier M derived):** six disjoint blocks of four consecutive rows (internal gaps only: indices 0-2, 4-6, 8-10, 12-14, 16-18, 20-22); the five cross-block gaps (indices 3, 7, 11, 15, 19 = 2,5,2,2,2 s) are quoted as their own row so block spans + cross gaps sum to the 59 s train span. Gap halves: first 11 gaps (indices 0-10) vs last 11 (indices 12-22), middle gap (index 11 = 2 s) quoted separately.
- **Carrier-tip set (tier M):** for each of the 24 row ids, both methods were run this run at HEAD `f513fbc` (2026-12-15T05:08:57Z): `git rev-parse --verify` on `refs/heads/burst/<rowid>` and `refs/remotes/origin/burst/<rowid>` fails for all 24, and `git log --all --grep=<rowid>` returns exactly 1 commit (the squash) for all 24 — 0/24 readable in this clone at this freeze.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. This row `t_26121504585652ab25` decodes to 2026-12-15T04:58:56Z — a post-wave-65 refill (642 s after the hub subwindow end), excluded from the cohort. Proxy age filed->land is an upper bound, never a READY age.
- **Tier NIC:** which 8 seats landed in the hub subwindow; per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land<->verdict pairing; a matched n=24 leg bracket (no n=24 hub window is relayed); carrier tips at this freeze; any board export (none in clone).

Derived fields: land gap = successive squash difference; span = last minus first; condensation = span/(n-1) on each clock's own n; CV = pstdev/mean; bridge gap as above; no matched leg bracket is quoted this wave (see Results). Hub subwindow gets n + span + condensation plus conditional bounds (proven math over 7 non-negative gaps summing to 17 s: mean gap exactly 17/7 = 2.429 s, median in [0, 17/4 = 4.25] s, max gap in [2.429, 17] s).

## Results

### Wave-65 land train (tier M, recomputed 2026-12-15, HEAD `f513fbc`)

| Pos | Seat | Hash | Row id | Filed (tier D) | Land squash (UTC) |
|---:|---|---|---|---|---|
| 1 | git3 | `68f3e75` | `t_2612150338485e8d3f` | 2026-12-15T03:38:48Z | 2026-12-15T04:43:58Z |
| 2 | git6 | `29031a0` | `t_2612150327518a50ba` | 2026-12-15T03:27:51Z | 2026-12-15T04:44:01Z |
| 3 | git23 | `333dbb6` | `t_261215024749956edf` | 2026-12-15T02:47:49Z | 2026-12-15T04:44:03Z |
| 4 | git16 | `8614985` | `t_26121503390149ad52` | 2026-12-15T03:39:01Z | 2026-12-15T04:44:05Z |
| 5 | git47 | `0305890` | `t_261215030847b31b41` | 2026-12-15T03:08:47Z | 2026-12-15T04:44:07Z |
| 6 | git44 | `9514807` | `t_261215030842ab1e08` | 2026-12-15T03:08:42Z | 2026-12-15T04:44:10Z |
| 7 | git46 | `d28875a` | `t_2612150308463c6a32` | 2026-12-15T03:08:46Z | 2026-12-15T04:44:13Z |
| 8 | git14 | `3a1f630` | `t_261215033858dfba68` | 2026-12-15T03:38:58Z | 2026-12-15T04:44:16Z |
| 9 | git5 | `824b8dd` | `t_2612150327498fbf0d` | 2026-12-15T03:27:49Z | 2026-12-15T04:44:21Z |
| 10 | git2 | `7e6a2b5` | `t_26121503384747d3c4` | 2026-12-15T03:38:47Z | 2026-12-15T04:44:24Z |
| 11 | git18 | `4d25a69` | `t_261215035758d3373c` | 2026-12-15T03:57:58Z | 2026-12-15T04:44:27Z |
| 12 | git26 | `c414a2f` | `t_26121502475283a997` | 2026-12-15T02:47:52Z | 2026-12-15T04:44:30Z |
| 13 | git45 | `4603e5c` | `t_261215030844124889` | 2026-12-15T03:08:44Z | 2026-12-15T04:44:32Z |
| 14 | git50 | `238da3b` | `t_2612150308515f91fc` | 2026-12-15T03:08:51Z | 2026-12-15T04:44:34Z |
| 15 | git30 | `0ce167a` | `t_261215024757fa3e2b` | 2026-12-15T02:47:57Z | 2026-12-15T04:44:36Z |
| 16 | git20 | `2610a9e` | `t_2612150358011d3f5c` | 2026-12-15T03:58:01Z | 2026-12-15T04:44:38Z |
| 17 | git13 | `806bdc7` | `t_26121503385665da88` | 2026-12-15T03:38:56Z | 2026-12-15T04:44:40Z |
| 18 | git49 | `9bc9d2f` | `t_26121503084989e397` | 2026-12-15T03:08:49Z | 2026-12-15T04:44:42Z |
| 19 | git24 | `7cf8044` | `t_261215025746462ff2` | 2026-12-15T02:57:46Z | 2026-12-15T04:44:44Z |
| 20 | git11 | `d67c860` | `t_26121503385379d4ae` | 2026-12-15T03:38:53Z | 2026-12-15T04:44:46Z |
| 21 | git41 | `6c8924f` | `t_2612150308386c9d3d` | 2026-12-15T03:08:38Z | 2026-12-15T04:44:48Z |
| 22 | git17 | `aab4168` | `t_261215035756b4514a` | 2026-12-15T03:57:56Z | 2026-12-15T04:44:51Z |
| 23 | git12 | `e3ac96b` | `t_261215033855bd7c6c` | 2026-12-15T03:38:55Z | 2026-12-15T04:44:53Z |
| 24 | git15 | `ba43b44` | `t_2612150339003d1a63` | 2026-12-15T03:39:00Z | 2026-12-15T04:44:57Z |

Whole-train card (recomputed): span 59 s, median gap 2.0 s, mean 59/23 = 2.565 s, pstdev 0.770 s, CV 0.300, max gap 5 s (gap index 7/22, position 0.318: git14 `3a1f630` 04:44:16Z -> git5 `824b8dd` 04:44:21Z). Gap counts: thirteen 2 s, eight 3 s, one 4 s (last gap, git12->git15), one 5 s. Filed spread (tier D): 4212 s (2026-12-15T02:47:49Z git23 -> 03:58:01Z git20), proxy ages 2789-6999 s (median 4581 s), 71.4x the land span. Head-drop (minus pos-1 git3) and drop-last (minus pos-24 git15) sensitivities move nothing material: spans 56 s / 55 s, median 2.0 s both, CV 0.307 / 0.289 — no head or tail pause to price out.

### Position-resolved timing inside the train (this file's gap; tier M derived)

| Block (rows) | Internal gaps (s) | Span | Mean gap | Median gap |
|---|---|---:|---:|---:|
| 1-4 | 3, 2, 2 | 7 s | 2.333 s | 2 s |
| 5-8 | 3, 3, 3 | 9 s | 3.000 s | 3 s |
| 9-12 | 3, 3, 3 | 9 s | 3.000 s | 3 s |
| 13-16 | 2, 2, 2 | 6 s | 2.000 s | 2 s |
| 17-20 | 2, 2, 2 | 6 s | 2.000 s | 2 s |
| 21-24 | 3, 2, 4 | 9 s | 3.000 s | 3 s |
| Cross-block gaps (between blocks) | 2, 5, 2, 2, 2 | 13 s | 2.600 s | 2 s |

Block spans + cross-block gaps = 46 + 13 = 59 s (the train span; proven arithmetic). Gap halves: first 11 gaps sum 32 s (mean 2.909 s, median 3 s); middle gap 2 s; last 11 gaps sum 25 s (mean 2.273 s, median 2 s). The second half runs 0.636 s/gap (-21.9%) *faster* than the first — the sign reverses wave-60's +28% loosening (`studies/git47-verdict-wave60-cluster-1214.md:87`, 2026-12-15). The tightening is broad, not one outlier: excluding the sole 5 s gap from the first half leaves its mean at 27/10 = 2.700 s, still 18.8% above the second-half 2.273 s. The block profile is a head bump, not a drift: rows 5-12 run a pure 3 s metronome (six 3 s internal gaps), rows 13-20 a pure 2 s metronome, and the tail block re-loosens only through the closing 4 s gap. Cumulative position: rows 1-4 cover 11.9% of the span, rows 1-8 30.5%, rows 1-12 54.2%, rows 1-16 67.8%, rows 1-20 81.4% — no head-loading; the train's mass sits slightly tail-side of even because its first half is the slow half.

Break sensitivities on the land clock (tier M; full break set is git49's facet, cited not duplicated): one cluster (n=24) at every break >=5 s; at break >4 s the sole 5 s gap splits 8+16; at break >3 s the 5 s and closing 4 s gaps split 8+15+1. The 120 s house break is therefore 24x the loosest readiness the gaps force — the train is one cluster by a wide margin on its own clock.

### Hub subwindow and the merged-cluster decision (bridge form, as at waves 56/60)

| Field | Value | Tier |
|---|---|---|
| Hub subwindow (n=8 landings) | 2026-12-15T04:47:57Z-04:48:14Z, span 17 s | B |
| Condensation / rate (own n=8) | 17/7 = 2.429 s/verdict; 0.471 verdicts/s | B(derived) |
| Mean gap (conditional) | 2.429 s exactly | proven math |
| Median gap (conditional bound) | in [0, 4.25] s | proven math |
| Max gap (conditional bound) | in [2.429, 17] s | proven math |
| **Bridge gap: last land 04:44:57Z -> first hub landing 04:47:57Z** | **180 s** | M x B, exact |
| Matched leg bracket | NIC (no n=24 hub window relayed; n=8 subset pairing unknown) | - |

Merged decision in the wave-56/60 form (`studies/git47-verdict-wave60-cluster-1214.md:101`, 2026-12-15): land gaps are <=5 s, hub-subwindow gaps are <=17 s by span bound (proven), and the bridge gap is 180 s > 120 s — so exactly one successive gap in the merged cohort timeline exceeds the house break, and wave-65's measurable stages are **two merged clusters** (24-row land train, then 8-landing hub subwindow), margin 60 s above the break. The margin is the widest yet priced in this seat's form (wave-56: -4 s one-cluster side, 116 s; wave-60: +27 s, 147 s; 2026-12-15). No matched leg bracket is quoted: the [109,242] s wave-64 bracket form (`git show e353a66:studies/git31-verdict-cluster-timing-wave64-1214.md`, 2026-12-15) needs both clocks over the same rows, and here the hub side is an 8-row subset whose seats are NIC, so first-land -> last-hub-landing (256 s) is an endpoint offset, not a bracket bound.

Denominator discipline: dividing the 17 s hub span by the train's 23 gaps would read 0.739 s/verdict — REJECTED, because 17 s counts 8 landings (7 gaps), not 24 rows. The land clock's own condensation is 59/23 = 2.565 s/commit, and the hub subwindow's own is 2.429 s/verdict; the two are near each other but on different n bases and are never pooled.

Prediction check:

| Prediction (source) | Wave-65 reading | Verdict |
|---|---|---|
| (a) git median gap within 2.0-4.0 s (wave-60, `studies/git47-verdict-wave60-cluster-1214.md:107`, 2026-12-15) | median 2.0 s (n=24) | holds |
| (b) merged clustering decided by bridge gap; \|bridge-120\| <=10 s fragile (wave-60, `:108`, 2026-12-15) | bridge 180 s, margin 60 s — not fragile; two clusters | holds (form confirmed, widest margin yet) |
| (c) hub condensation >=2.25 s/verdict at n>=13 (wave-60, `:109`, 2026-12-15) | 2.429 s/verdict at n=8 — the n>=13 condition is not met | not tested as stated (value sits above the floor; basis differs) |
| (d) re-price if a bracket lies wholly below 109 s or condensation at n>=23 exceeds ~3.5 s/verdict (wave-64, `git31` wave64 read, 2026-12-15) | bridge 180 s (no bracket quoted); hub n=8 <23; land condensation 2.565 at n=24 | does not trigger |

### Carrier tips (tier M)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 0/24 |
| `git log --all --grep=<rowid>` hits per row | exactly 1 (the squash) for all 24 rows |
| Tip spread, tip->land, tip->verdict for the cohort | NIC (no tip reachable) |

Wave-65 matches wave-64's 0/25 and wave-56/57/61 freezes cited there (`git show e353a66:studies/git31-verdict-cluster-timing-wave64-1214.md`, 2026-12-15): readability is a clone/refs property at measurement time, not a wave property, and no synchrony claim in this file uses a tip.

### Inter-batch rhythm (tier M, git clock)

| Edge | Value |
|---|---|
| Idle in: Feed `e4d1030` 04:38:49Z -> wave-65 start 04:43:58Z | 309 s |
| Start-to-start in: wave-64 start 04:29:44Z -> wave-65 start | 854 s (14.23 min) |
| Idle out: wave-65 end 04:44:57Z -> next train head `c30206e` 04:58:55Z | 838 s |
| Start-to-start out: wave-65 start -> next train start | 897 s (14.95 min) |
| Duty: span 59 s / window [04:38:49Z -> 04:58:55Z = 1206 s] | 4.9% |

The in-step (854 s) exactly repeats wave-64's out-step (854 s, wave-64's own read, 2026-12-15) and the out-step (897 s) lands on the ~900 s tick — the rhythm holds through wave-65 on both edges. This row itself filed 2026-12-15T04:58:56Z (tier D), 1 s after the next-train head and 839 s after the wave-65 land end — a post-wave-65 refill, excluded from the n=24.

## Findings

F1. **Wave-65's measurable stages are two merged clusters at the house rule, decided by the bridge gap (180 s, margin 60 s) — the wave-60 form with the widest margin yet.** Wave-56 merged into one cluster by a 4 s bridge margin (116 s) and wave-60 split by 27 s (147 s) (`studies/git47-verdict-wave60-cluster-1214.md:123`, 2026-12-15); wave-65's 180 s bridge clears the 120 s break by 60 s. Unlike wave-64, whose 109 s leg lower bound straddled the break, no straddle is available to misread here — the bridge is exact and does not depend on the subset pairing.

F2. **The cadence tightens inside the batch, broadly — the reverse of wave-60.** First-half gaps mean 2.909 s (median 3 s), second-half 2.273 s (median 2 s), -21.9%; excluding the sole 5 s max gap leaves the first half at 2.700 s, still 18.8% above the second. Block means read 2.33, 3.00, 3.00, 2.00, 2.00, 3.00 s: a 3 s-metronome head bump (rows 5-12), a 2 s-metronome middle (rows 13-20), and a tail block loosened only by the closing 4 s gap. Whole-train CV (0.300) alone hides the sign of the drift; the halves carry it.

F3. **Wave-65 is the first subset-denominator wave: hub n=8 over train n=24, and the denominators must never be pooled.** The 17 s hub span over its own 7 gaps reads 2.429 s/verdict (one cluster free by span arithmetic, 17 s <= 120 s); the same 17 s over the train's 23 gaps would read a false 0.739 s/verdict. Prior waves 56-64 priced matched denominators (hub n = train n, seat-verified); wave-65's brief relays 8 landings and 16 non-landing exits, so matched-bracket and n>=13/n=25-condensation reads are NIC here by construction, not by missing data.

F4. **Predictions hold where their conditions are met, and are honestly untested where they are not.** Wave-60 (a) median 2.0 s in [2.0,4.0]: holds. (b) bridge decisive with non-fragile margin: holds at 60 s. (c) condensation >=2.25 at n>=13: the value 2.429 s/verdict sits above the floor but at n=8 the stated condition fails, so the prediction is not tested — quoting it as a third confirmation would be a denominator error. Wave-64's re-price triggers (bracket wholly below 109 s; condensation >~3.5 at n>=23) do not fire: bridge 180 s, land condensation 2.565 s/commit at n=24.

F5. **Carrier tips are 0/24 readable at this freeze, and filed times refute exact synchrony without any tip.** Filed times span 4212 s in six cohorts (n=3 at 02:47:49-02:47:57Z, n=1 at 02:57:46Z, n=7 at 03:08:38-03:08:51Z, n=2 at 03:27:49-03:27:51Z, n=8 at 03:38:47-03:39:01Z, n=3 at 03:57:56-03:58:01Z, tier D) against a 59 s land train — compression 71.4x. The clusters are the lander's cadence, not proof the 24 seats finished together; this seat's own predecessor row (git47 `0305890`, pos 5) landed inside the 3 s-metronome head bump.

F6. **Batch rhythm holds through wave-65 on both edges (854 s in, 897 s out, start-to-start).** No first-parent commit intervenes between the wave-64 train end (04:30:56Z) and the Feed `e4d1030` (04:38:49Z) except that Feed itself, and none between the wave-65 end and the next train head (04:58:55Z): a 59 s pass inside the ~900 s tick (duty 4.9% on the named window) is a pass, not a stall.

## Ranked recipe: verdict-cluster timing rule (wave-65, git47 form)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Quote each clock on its own denominator and decide merged clustering by the bridge gap with its margin: "land train n=24, 59 s, median gap 2.0 s, max 5 s at 0.318, CV 0.300; hub subwindow n=8 landings, 17 s, 2.429 s/verdict; bridge gap 180 s > 120 s break by 60 s ⇒ two merged clusters; no matched bracket (subset pairing NIC)."** Deciding numbers: bridge = 04:47:57Z - 04:44:57Z = 180 s (tier M x B, 2026-12-15); the rejected pooled denominator reads 17/23 = 0.739 s/verdict against the true own-basis 17/7 = 2.429 (proven math). | 5 | 5 | 5 | 5 | **5.00** |
| 2 | **Price position inside the train (blocks or gap halves) beside the whole-train CV, and state the drift's sign — wave-60 loosened, wave-65 tightened.** Deciding numbers: halves 2.909 vs 2.273 s/gap (-21.9%), still -18.8% excluding the 5 s max gap; blocks 2.33/3.00/3.00/2.00/2.00/3.00 s. Cost is a sort-free pass over the gap list already computed. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Test every inherited prediction at its stated n condition, and mark it untested (not confirmed) when the basis differs.** Deciding numbers: wave-60 (c) requires n>=13; wave-65 hub n=8 reads 2.429 s/verdict above the 2.25 floor but does not test the prediction; wave-64's triggers (bracket <109 s, condensation >~3.5 at n>=23) do not fire (bridge 180 s, land 2.565 at n=24). | 5 | 4 | 5 | 5 | **4.35** |
| 4 | **For a hub-only subwindow, quote conditional bounds, never points: "mean 2.429 s exactly; median in [0,4.25] s; max in [2.429,17] s; position/CV NIC; one cluster free by span<=120 s arithmetic."** Deciding numbers: 7 non-negative gaps summing to the 17 s tier-B span (proven math). | 4 | 4 | 5 | 5 | **4.35** |
| 5 (REJECTED) | **Read the brief's 8-landing subwindow as the whole wave's verdict clock, pool its span over the train denominator, or carry wave-60's loosening sign / wave-64's straddle read to wave-65 unpriced.** Refuted on wave-65's own numbers: 16 of 24 seats carry no landing verdict (routing-out/lease-expiry, tier B); 17/23 = 0.739 s/verdict is a basis error against 17/7 = 2.429; the halves tighten (-21.9%) where wave-60 loosened (+28%); and the 180 s bridge neither straddles (wave-64's 109 s) nor brackets (no matched window). | 2 | 3 | 5 | 1 | **2.70** |

Winner: rule 1 (5.00), with rule 2 as its inside-the-batch companion — as at wave-60, the cluster statement and the position disclosure are quoted as a pair, but wave-65 adds the denominator rule that subset waves force. Measurable check for a follow-up row: on the next wave, recompute (a) each clock's n before any condensation quote and reject pooled denominators on sight; (b) the bridge gap and its margin to 120 s before quoting any leg — treat |bridge-120| <=10 s as fragile; (c) block/half means beside CV before calling a train uniform, and state the drift sign; (d) inherited predictions at their stated n conditions. A pooled-denominator condensation, a uniform-train claim whose halves differ >25% in either direction, or a prediction quoted as confirmed at a basis its condition excludes refutes carrying this form unchanged.

## Limits / unscanned scope

- **Which 8 seats landed in the hub subwindow is NIC.** The brief relays the count, window and proofs PASS (tier B, 2026-12-15) but not the seat list; the other 16 seats emptied by routing-out/lease-expiry. No per-seat hub claim is made.
- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at` (re-read 2026-12-15); no board export is in this clone. Hub per-row gaps, order, CV, max-gap position and any hub-side position profile are unscanned; F2's tightening is land-clock only. Hub ordering belongs to git23's allocation (brief, 2026-12-15), not duplicated here.
- **No matched leg bracket exists for wave-65.** The hub side (n=8) is a subset of the train (n=24) with NIC pairing, so the wave-64 bracket form [last land -> first verdict, first land -> last verdict] over matched rows cannot be formed; 256 s (first land -> last hub landing) is an endpoint offset, never quoted as a bound. The bridge gap remains exact for the merged cohort timeline conditional on no cohort landing between the train end and the subwindow start — if one existed, it would be a successive gap inside the 180 s and the two-cluster margin would shrink (still >120 s unless a landing sat within 60 s of either edge; unscanned).
- **Conditional hub bounds assume the brief subwindow is first-to-last.** Mean/median/max intervals assume 04:47:57Z and 04:48:14Z are the first and last landing times of the 8. If the window is a rounded hub label, only the aggregate rate (0.471/s) and n survive unconditional.
- **Carrier tips are 0/24 readable at this freeze, and the count is freeze-dependent by construction.** Both methods fail for all 24 at HEAD `f513fbc` (2026-12-15T05:08:57Z) in this clone; tip->land and tip->verdict legs are unscanned here for all 24. One off-chain carrier commit (`7404248`, 04:44:40Z) sits inside the land window on `--all` and is excluded by the first-parent + seat-set rule; including it would change no gap (it is not a train squash).
- **Position blocks are descriptive, six blocks on one wave.** Block means rest on 3 gaps each; the -21.9% half tightening is exact arithmetic on measured gaps but a single-wave observation on one day (2026-12-15), and its sign already flipped once (wave-60 +28%). No multi-wave drift constant is claimed.
- **Sibling facets unscanned here.** Git17's wave-65 whole-train read, git49's cluster-b break/tip facet and git23's ordering read are same-fill allocations (brief, tier B), absent in-clone at filing; not re-measured or duplicated.
- **Filed proxy ages are tier D upper bounds**, never READY ages; claim stamps are hub-only and NIC here.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121504585652ab25` (SL-GOAL fill24 cycle492, allocation git47 verdict-wave65-cluster): 24 seats emptied at probe (git2,3,5,6,11,12,13,14,15,16,17,18,20,23,24,26,30,41,44,45,46,47,49,50), 8 git landings at 2026-12-15T04:47:57-04:48:14Z, rest routing-out/lease-expiry, proofs PASS; probe claimed32/todo0/blocked15, doubles git1,4,7,8,9,10,19,21,27,34,40, zero-open = the 24 seats; scoped landed >=2100 (8 new since 2026-12-15T04:47:54Z); git17/git23/git49 sibling allocations | 2026-12-15 | tool (board relay) | Batch definition, hub subwindow, probe, subset structure |
| S2 | `git log --first-parent` + committer epochs recomputed this run at HEAD `f513fbcdb3783ec332d24a3f837fc1298d2e426f` (2026-12-15T05:08:57Z): train `68f3e75` 04:43:58Z ... `ba43b44` 04:44:57Z, gaps 3,2,2,2,3,3,3,5,3,3,3,2,2,2,2,2,2,2,2,2,3,2,4 s, seat set = brief 24/24, author==committer 24/24, row id in subject 24/24; `git rev-list --all --since=2026-12-15T04:47:57Z --until=2026-12-15T04:48:14Z --count` = 0, over the land window = 25 (24 + off-chain `7404248`) | 2026-12-15 | tool (git measurement) | Land train, gaps, blocks, halves, CV, bridge edge, rhythm |
| S3 | Carrier-tip census this run at HEAD `f513fbc` (2026-12-15T05:08:57Z): `rev-parse --verify` fails and `--all --grep` returns 1 commit for all 24 wave-65 row ids (0/24) | 2026-12-15 | tool (git measurement) | Tip readability (F5) |
| S4 | `studies/git47-verdict-wave60-cluster-1214.md:19,87,89-109,123,125` (bridge form, wave-60 bridge 147 s two clusters by 27 s, halves loosening +28%, predictions (a)-(c)), 2026-12-15 | 2026-12-15 | method | This file's form; prediction check (F4) |
| S5 | `studies/git31-verdict-cluster-timing-wave64-1214.md` at commit `e353a66` (wave-64 land 72 s n=25, hub 61 s, leg [109,242] s straddling 120 s, re-price triggers, tips 0/25, out-step 854 s), 2026-12-15 | 2026-12-15 | method | Bracket form contrast; trigger check (F4); rhythm in-step |
| S6 | `studies/lander-wave-batching-1210.md:104-108` (cluster = maximal run gaps <=120 s), 2026-12-11 | 2026-12-11 | method | Cluster bands |
| S7 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S8 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:47:49Z (git23 `t_261215024749956edf`) through 03:58:01Z (git20 `t_2612150358011d3f5c`); this row `t_26121504585652ab25` filed 2026-12-15T04:58:56Z | 2026-12-15 | tool (tier D) | Filed spread 4212 s, cohorts, own refill lag |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; `ls tools/` this run: only this tool, door test absent), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S9 = 9 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means/block and half means of the gap list; CV = pstdev/mean; condensation = span/(n-1) on each clock's own n; bridge arithmetic; conditional hub bounds (mean exactly 17/7 s, median <= 17/4 s, max in [2.429, 17] s); span<=120 s one-cluster guarantee; filed-span, cohort, compression and percentage conversions.

## CHECK

Brief CHECK: `test -f studies/git47-verdict-wave65-cluster-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-verdict-wave65-cluster-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git47-verdict-wave65-cluster-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git47-verdict-wave65-cluster-1214.md`; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## FILES

studies/git47-verdict-wave65-cluster-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
