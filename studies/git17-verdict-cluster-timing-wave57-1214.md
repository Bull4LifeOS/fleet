# git17 verdict-cluster-timing-wave57 1214: verdict cluster timing inside the wave-57 batch (hub 2026-12-15T02:33:53-02:35:56Z, 25 landings, 123 s)

Study date: 2026-12-15

Slug: `git17-verdict-cluster-timing-wave57-1214` · Seat: git17 · This row: `t_261215023728ca0145` (SL-GOAL fill11 cycle478; allocation git17 verdict-cluster-timing-wave57; filed 2026-12-15T02:37:28Z, tier D) · Scope: the 25 rows that landed git at hub 2026-12-15T02:33:53-02:35:56Z (25 rows, 24 distinct seats, git3 twice; proofs PASS; git23, git25, git26, git28, git29, git30 still covered per brief) — how the wave-57 verdicts cluster in time: how many clusters, their spans and cadence, the land-squash train that precedes them, the posting leg between the two, whether the tight cluster means the seats finished together, the inter-batch rhythm, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git17-verdict-cluster-timing-wave57-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git17-verdict-cluster-timing-wave57-1214.md` absent; no `*wave57*` study exists in this clone, and the landed wave-57 rows themselves are prior-cycle studies and one SL-PLAN row (their subjects are in the land-train table below), a different facet. The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-57 batch (25 rows landed git at hub 2026-12-15T02:33:53-02:35:56Z, 24 distinct seats, proofs PASS), how are the verdicts clustered in time — how many clusters, spans, cadence, the land train before them, the leg between, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) is owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, with the posting leg between, quoting the leg lower bound) was priced through wave-51 in `studies/git17-verdict-cluster-timing-wave51-1214.md:25,89-100,148-160` (2026-12-15; leg lower bounds 152, 143, 128, 130 s on waves 46/47/49/51; hub condensation plateau 2.250 s/verdict on waves 47/49; follow-up trigger: a lower bound outside [120,160] s re-prices the rule). Wave-52 priced the smallest both-stages wave (`studies/git37-verdict-cluster-timing-wave52-1214.md:53-65`, 2026-12-15; hub 14 s at n=6, leg [128,163] s). Gap owned here: wave-57 is the first wave where brief landed n (25) and in-clone train n (25) agree exactly, yet the hub span (123 s) first exceeds the 120 s cluster break and the land train carries a 40 s first gap (CV 1.395) — so the one-cluster inference and the condensation plateau both need re-pricing, not just extension.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `59f18ce` (2026-12-15T02:39:30Z, committer time converted from 2026-12-14T21:39:30-05:00). Tier M: `git log --first-parent` + `git log --all` + squash subjects. The wave-57 land train is the 25 consecutive first-parent main commits `2655318` git3 02:29:14Z through `64c3f6b` git25 02:31:25Z, one per brief row, row id in the subject 25/25, author time == committer time on all 25. Zero commit objects (all refs) carry a committer time inside the hub window 02:33:53-02:35:56Z; `git fsck --unreachable` = 0 lines. Carrier tips (`burst/t_<row>` heads): readable 0/25 by both methods (ref absent 25/25; `git log --all --grep=<row>` hits exactly the one squash 25/25). Tier B: hub window, n=25 landed, probe counts from this brief. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land<->verdict pairing, all 25 carrier tips, the preceding 02:14 train's hub window (no brief for it in clone).
- **PLAN:** (1) stand-down above; (2) fix the wave-57 land train by row id + first-parent consecutiveness and prove no commit inside the hub window; (3) tabulate land train rows (seat, hash, row id, filed, land) and burst stats with break sensitivities at 2/3/5/10/30/120 s; (4) compute hub verdict window stats and conditional gap bounds at n=25 (span (123) > 120 s break, so test the one-cluster inference); (5) compute the posting-leg bracket and check it against waves 46/47/49/51/52 and the [126,208] s family band plus the [120,160] s follow-up band; (6) measure carrier-tip readability (0/25) and the filed spread; (7) inter-batch rhythm on the land clock through the preceding train; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 25 rows the brief lists as landed git in the wave-57 window (hub 2026-12-15T02:33:53-02:35:56Z, proofs PASS, seats git2, git3 x2, git12, git14, git15, git16, git17, git18, git21, git22, git23, git25, git26, git28, git29, git30, git31, git33, git36, git37, git38, git41, git44, git48) — how are those verdicts clustered in time: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the tight cluster prove the twenty-four seats finished together, and what rhythm separates wave-57 from the train before it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-57 is read as two stages. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on main with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land train only, where per-row times exist); inter-batch idle = previous cluster end -> this cluster start. Sensitivities at gap breaks 2, 3, 5, 10, 30 s are reported beside, never pooled with, the owned 120 s rule.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-57 verdict window (tier B, n=25 rows):** hub 2026-12-15T02:33:53Z-02:35:56Z, n=25 rows landed (proofs PASS), 24 distinct seats (git3 twice). Span 123 s. Per-row hub second and per-row hub order are NIC. Probe context from the brief (2026-12-15): claimed17/todo23/blocked15, doubles git1, git2, git9, git10, git13, git14, git16, git19, git21, git24, git27, git34, git40, git42, zero-open seats exactly git10, git17, git18, git31, git33, git36, git37, git38, git41, git44, git48, scoped landed >=2008 (25 new since 2026-12-15T02:28:21Z). DECIDED: the verdict-window denominator is n=25 rows — the brief landed count and the in-clone train count agree at 25 this wave, so there is no wave-51-style 23-vs-25 denominator split; the distinct-seat count (24) is quoted for seat claims only. Wave-57 also carries no routing-out seats in the brief list (contrast wave-51's git11/git28).
- **Wave-57 land train (tier M, n=25 rows):** the 25 land-squash commits on main whose subjects carry each brief seat's row id, each an ancestor of HEAD, author time == committer time 25/25, consecutive on the first-parent chain of HEAD (`2655318` git3 02:29:14Z through `64c3f6b` git25 02:31:25Z; full table in Results). Span 131 s. No commit object exists inside the hub window: 0 of all `git log --all` committer times fall in [02:33:53Z, 02:35:56Z] (measured 2026-12-15), so the two stages cannot be the same commits.
- **Preceding train (tier M land only, for rhythm):** the 25 first-parent main commits 02:14:38-02:15:31Z (n=25, 53 s, gaps 1-4 s) immediately before the wave-57 train, and the wave-55 train 01:58:45-01:59:00Z (n=8, 15 s; `studies/git23-verdict-wave55-ordering-1214.md`, 2026-12-15). No in-clone brief names the 02:14 train a wave number and no hub window for it is relayed here, so it contributes land-clock rhythm only, never a verdict condensation or a leg.
- **Carrier-tip set (tier M, 0/25 readable):** no `burst/t_<row>` ref exists for any wave-57 row in this clone (both methods checked 2026-12-15), and `git log --all --grep=<row>` finds exactly one commit naming each row — its land squash (25/25). The 10 `burst/` refs present are cycle478 refill rows filed 2026-12-15T02:27Z-02:39Z, none of them a wave-57 row. Tip->land and tip->verdict legs are therefore entirely NIC this wave.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. Used only for batch composition and the synchrony spread, not for a cycle-time claim. My own row `t_261215023728ca0145` decodes to 2026-12-15T02:37:28Z — a post-wave-57 refill (92 s after the hub window end), excluded from the wave-57 cohort.
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land<->verdict pairing; all 25 carrier tips; the preceding train's hub window; any board export (none in clone).

Derived fields: land-train gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (identity, priced below). Bands are applied only where per-row times exist; the hub window gets n + span + condensation plus conditional gap bounds (proven math over n-1 non-negative gaps summing to 123 s: for n=25, mean gap exactly 123/24 = 5.125 s, median in [0, 10.25] s (conservative bound: at least 12 of the 24 gaps are >= the median, so median <= 123/12), max gap in [5.125, 123] s). Because the hub span (123 s) exceeds the 120 s break, the aggregate window alone does not prove a single verdict cluster (see Results).

## Results

### Wave-57 land train (tier M, measured 2026-12-15, HEAD `59f18ce`)

| # | Seat | Hash | Row id | Filed (tier D, UTC) | Land squash (UTC) |
|---|---|---|---|---|---|
| 1 | git3 | `2655318` | `t_2612142253489e3714` | 2026-12-14T22:53:48Z | 2026-12-15T02:29:14Z |
| 2 | git37 | `e87ca52` | `t_2612150122191e0977` | 2026-12-15T01:22:19Z | 2026-12-15T02:29:54Z |
| 3 | git44 | `5d6d829` | `t_26121501123827c595` | 2026-12-15T01:12:38Z | 2026-12-15T02:29:59Z |
| 4 | git31 | `fc3d2cc` | `t_2612150112264d6ef6` | 2026-12-15T01:12:26Z | 2026-12-15T02:30:02Z |
| 5 | git18 | `e4501e5` | `t_261215011219c291fc` | 2026-12-15T01:12:19Z | 2026-12-15T02:30:04Z |
| 6 | git38 | `91e5e85` | `t_261215012220d5fd69` | 2026-12-15T01:22:20Z | 2026-12-15T02:30:08Z |
| 7 | git36 | `d2143f6` | `t_261215012217962bf2` | 2026-12-15T01:22:17Z | 2026-12-15T02:30:15Z |
| 8 | git48 | `481282a` | `t_261215011246411220` | 2026-12-15T01:12:46Z | 2026-12-15T02:30:25Z |
| 9 | git17 | `8c665a2` | `t_2612150112170b05d4` | 2026-12-15T01:12:17Z | 2026-12-15T02:30:27Z |
| 10 | git41 | `59f9119` | `t_26121501123376eb4d` | 2026-12-15T01:12:33Z | 2026-12-15T02:30:30Z |
| 11 | git33 | `148cfad` | `t_261215011227eaeae6` | 2026-12-15T01:12:27Z | 2026-12-15T02:30:33Z |
| 12 | git12 | `1809417` | `t_2612150112118faa12` | 2026-12-15T01:12:11Z | 2026-12-15T02:30:35Z |
| 13 | git15 | `7394915` | `t_2612150037244fc508` | 2026-12-15T00:37:24Z | 2026-12-15T02:30:38Z |
| 14 | git16 | `1281a0e` | `t_261215011216d2af3d` | 2026-12-15T01:12:16Z | 2026-12-15T02:30:50Z |
| 15 | git14 | `d66f690` | `t_261215011214d60739` | 2026-12-15T01:12:14Z | 2026-12-15T02:30:56Z |
| 16 | git2 | `ccf2da1` | `t_261214233818056e2c` | 2026-12-14T23:38:18Z | 2026-12-15T02:30:58Z |
| 17 | git3 | `826887a` | `t_261214225326e2a7c1` | 2026-12-14T22:53:26Z | 2026-12-15T02:31:01Z |
| 18 | git22 | `65ad0f6` | `t_261215020712ebf4b7` | 2026-12-15T02:07:12Z | 2026-12-15T02:31:03Z |
| 19 | git21 | `9547279` | `t_261215020711a8f201` | 2026-12-15T02:07:11Z | 2026-12-15T02:31:06Z |
| 20 | git28 | `6f815c2` | `t_261215015705ee0e85` | 2026-12-15T01:57:05Z | 2026-12-15T02:31:08Z |
| 21 | git29 | `d0a9995` | `t_26121502072280e5bd` | 2026-12-15T02:07:22Z | 2026-12-15T02:31:11Z |
| 22 | git26 | `9e7d962` | `t_261215020720abf8bc` | 2026-12-15T02:07:20Z | 2026-12-15T02:31:15Z |
| 23 | git23 | `9cb017d` | `t_261215020716948f85` | 2026-12-15T02:07:16Z | 2026-12-15T02:31:18Z |
| 24 | git30 | `e4c4ec5` | `t_261215020723f7dba7` | 2026-12-15T02:07:23Z | 2026-12-15T02:31:21Z |
| 25 | git25 | `64c3f6b` | `t_261215020719d3b1f6` | 2026-12-15T02:07:19Z | 2026-12-15T02:31:25Z |

Burst card (n=25 rows): span 131 s, gaps 40, 5, 3, 2, 4, 7, 10, 2, 3, 3, 2, 3, 12, 6, 2, 3, 2, 3, 2, 3, 4, 3, 3, 4 s, median 3.0 s, mean 5.458 s, max 40 s (1st gap, git3 `2655318` at 02:29:14Z -> git37 at 02:29:54Z), CV 1.395, condensation 5.458 s/commit, rate 0.191 commits/s. One cluster at the <=120 s rule (every successor gap <= 40 s). Sensitivity: at >30 s break the train splits [1] + [24] — the main 24 run 02:29:54-02:31:25Z, span 91 s, gaps median 3.0 s, mean 3.957 s, max 12 s, CV 0.639, condensation 3.957 s/commit, rate 0.264 commits/s; at >10 s break it is 3 runs (1 / 12 in 44 s / 12 in 35 s); at >5 s break 6 runs (1 / 5 in 14 s / 1 / 6 in 13 s / 1 / 11 in 29 s). The 40 s first gap is the train's outlier: the headline mean (5.458 s) is median-invisible (3.0 s) and CV 1.395 is the widest of any land train priced in this series (wave-51: 0.893 at n=25, `studies/git17-verdict-cluster-timing-wave51-1214.md:72`, 2026-12-15; wave-52 train CV 0.571, `studies/git37-verdict-cluster-timing-wave52-1214.md:53-65`, 2026-12-15). The 25 squashes are 131 s wide although the 25 rows were filed across 193.95 min (2026-12-14T22:53:26Z git3 `t_261214225326e2a7c1` to 2026-12-15T02:07:23Z git30): the land train is the lander's cadence, not the seats' filing order. Note the brief's "still covered" set {git23, git25, git26, git28, git29, git30} is exactly train positions 20-25 (git28, git29, git26, git23, git30, git25) — measured set equality (tier M order x tier B label, 2026-12-15); the brief's semantics for "still covered" are not priced here, and per-row hub pairing is NIC, so no verdict-order claim is made from it.

### Wave-57 verdict window (tier B, brief-relayed; n=25 rows)

| Field | Value (n=25 rows) | Tier |
|---|---|---|
| n (rows / distinct seats) | 25 / 24 (git3 x2) | B + M |
| Hub window | 2026-12-15T02:33:53Z-02:35:56Z | B |
| Span | 123 s | B |
| Condensation span/(n-1) | 5.125 s/verdict | B(derived) |
| Rate | 0.203 verdicts/s | B(derived) |
| Clusters at >120 s rule | **not decidable from aggregate alone** (see below) | proven math |
| Mean gap (conditional on window = first-to-last) | 5.125 s exactly | proven math |
| Median gap (conditional bound) | in [0, 10.25] s | proven math |
| Max gap (conditional bound) | in [5.125, 123] s | proven math |
| Max-gap position, CV | NIC | - |

One-cluster test: every prior priced hub window had span <= 52 s (waves 47/49/51/52: 9/27/51/14 s), so a single gap >120 s was arithmetically impossible and one cluster was guaranteed. Wave-57's span is 123 s > 120 s, so the guarantee lapses: a two-cluster split with one gap in (120, 123] s and the other 23 gaps summing to <3 s is mathematically possible, as is one cluster with all 24 gaps <= 120 s. The aggregate relayed here cannot distinguish them; per-row hub seconds are NIC. This is the first wave in the series where "one verdict cluster" is an assumption, not a deduction.

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg | Lower bound |
|---|---|---|---|---:|
| wave-46 | 2026-12-14T23:28:52-29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | [152, 208] s | 152 s |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 2026-12-15T00:01:17-00:01:26Z (n=5, 9 s) | [143, 167] s | 143 s |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | [128, 184] s | 128 s |
| wave-51 | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | [130, 266] s | 130 s |
| wave-52 | 01:13:43-01:14:04Z (n=6, 21 s) | 01:16:12-01:16:26Z (n=6, 14 s) | [128, 163] s | 128 s |
| wave-57 | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | **[148, 402] s** | **148 s** |

For wave-57 the lower bound is last land 02:31:25Z -> first verdict 02:33:53Z = 148 s; the upper is first land 02:29:14Z -> last verdict 02:35:56Z = 402 s. Any land<->verdict pairing falls inside [148,402] s, so the bracket is exact without per-row hub seconds. The lower bound (148 s) breaks the decaying lower-bound series 152, 143, 128, 130, 128 s upward but stays inside both the [126,208] s family band and the [120,160] s follow-up band of wave-51 (`studies/git17-verdict-cluster-timing-wave51-1214.md:160`, 2026-12-15), so the wave-51 re-price trigger (lower bound outside [120,160] s) is **not** met. The upper bound (402 s) exceeds every prior upper bound only by span arithmetic: bracket width = land span + hub span = 131 + 123 = 254 s (402-148), and wave-57's spans are the widest priced yet on both clocks. Sources: waves 46/47/49/51 rows and the [126,208] s band from `studies/git17-verdict-cluster-timing-wave51-1214.md:91-100` (2026-12-15); wave-52 row from `studies/git37-verdict-cluster-timing-wave52-1214.md:53-65,92-103` (2026-12-15).

### Carrier tips and the arrival spread (tier M, 0/25 readable)

No carrier-tip table is stateable for wave-57: 0/25 rows have a `burst/t_<row>` ref in this clone (checked by both `rev-parse --verify` and `for-each-ref`, 2026-12-15) and exactly one commit in `git log --all` names each row (its squash), measured 2026-12-15 at HEAD `59f18ce` (02:39:30Z), about 8 min after the train ended — so low readability here is not a late-clone artefact of the wave-51 kind (0/25 at 44 min). Wave-49 measured 10/13 tips at its train tip (`studies/git17-verdict-cluster-timing-wave49-1214.md:87-102`, 2026-12-15); wave-52 measured 0/6 by both methods (`studies/git37-verdict-cluster-timing-wave52-1214.md:81-88`, 2026-12-15). Tip readability is a property of when and where the clone is read, not of the wave — the arrival-spread leg (tip->land, tip->verdict) is NIC for wave-57 and the filed spread below is the only synchrony evidence. Filed spread: 193.95 min across the 25 rows (2026-12-14T22:53:26Z-2026-12-15T02:07:23Z, tier D), against a 131 s land train and a 123 s verdict window.

### Cross-wave hub condensation (dated comparators)

| Wave | n | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git31-verdict-cluster-timing-wave28-1214.md:68` |
| wave-30 | 7 | 20 s | 3.333 s/verdict | `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56` |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112` |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git31-verdict-cluster-timing-wave46b-1214.md:57` |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave47-1214.md:86-92` |
| wave-49 | 13 | 27 s | 2.250 s/verdict | `studies/git17-verdict-cluster-timing-wave49-1214.md:106-115` |
| wave-51 | 23 | 51 s | 2.318 s/verdict | `studies/git17-verdict-cluster-timing-wave51-1214.md:76-87` |
| wave-52 | 6 | 14 s | 2.800 s/verdict | `studies/git37-verdict-cluster-timing-wave52-1214.md:67-75` |
| wave-57 | 25 | 123 s | **5.125 s/verdict** | this file |

Eight dated hub waves before wave-57 span 2.25-3.47 s/verdict. Wave-57 at n=25 (5.125 s/verdict) is 1.48x-2.28x looser than every one of them — the 2.250 s/verdict plateau of waves 47/49 does not hold at wave-57, and it does not hold ambiguously: unlike wave-51, there is no denominator dispute (brief n=25 rows = train n=25 rows; the only alternative basis, 24 distinct seats, would give 123/23 = 5.348 s/verdict, looser still). The break is span-driven (123 s is the widest hub span priced), and the aggregate cannot say whether the width is one straggler gap or a uniformly slower cadence — that distinction is exactly the NIC per-row seconds.

### Inter-batch rhythm (tier M land clock)

| Edge | End->start idle | Start->start |
|---|---:|---:|
| wave-55 train (01:58:45-01:59:00Z) -> preceding train start (02:14:38Z) | 938 s | 953 s |
| preceding train (02:14:38-02:15:31Z) -> wave-57 train start (02:29:14Z) | 823 s | 876 s |
| wave-49 end -> wave-50 start / wave-50 end -> wave-51 start (prior priced steps) | 889 s / 867 s | — |

The two end->start idles into wave-57 (938 s, 823 s; mean 880.5 s) bracket the prior four priced steps (885, 891, 889, 867 s; `studies/git17-verdict-cluster-timing-wave51-1214.md:123-130`, 2026-12-15) and average to the same ~880 s cadence, but with a 115 s spread — the widest two-step spread yet. Start->start steps (953 s, 876 s) tell the same story looser. The ~880 s land-step rhythm survives as a mean; its step-to-step tightness ([867,891] s over four steps through wave-51) does not. Wave-57 isolation before: 823 s idle from the preceding train end; after: the next main commit is the non-row Feed commit `59f18ce` at 02:39:30Z, 485 s after the train end, and 0 main commits fall inside the hub window.

## Findings

F1. **Wave-57's hub window is 123 s at n=25 rows — one verdict cluster is no longer deducible from the aggregate.** Condensation is 5.125 s/verdict (rate 0.203/s), the loosest hub read in the series (prior eight waves 2.25-3.47 s/verdict), and because span (123 s) exceeds the 120 s break, a single gap >120 s cannot be excluded: one cluster and a [1]+[24] two-cluster split are both consistent with the relayed window. Per-row hub seconds, median/max gap point values, max-gap position and CV are NIC on the hub clock; only n, span, derived cadence and conditional bounds (mean gap exactly 5.125 s; median in [0, 10.25] s; max gap in [5.125, 123] s) are stateable (tier B + proven math). This is the first priced wave where span > break.

F2. **The verdict cluster is still the second of two stages, separated by a 148-402 s posting leg whose lower bound stays in band.** Land train 02:29:14-02:31:25Z (n=25, 131 s) -> hub verdicts 02:33:53-02:35:56Z (n=25, 123 s). Lower bound 148 s sits inside the [120,160] s follow-up band (wave-51 trigger not met) and the [126,208] s family band, ending the 152/143/128/130/128 s lower-bound decay with an uptick. The upper bound's jump to 402 s is span arithmetic (width = 131 + 123 = 254 s), not a longer leg. Zero commits sit inside the hub window, so the stages are distinct events on distinct clocks.

F3. **The n-basis trap that decided wave-51 is absent this wave — and the plateau break is real on the relayed numbers.** Brief landed n (25 rows) equals train n (25 rows); the distinct-seat basis (24) would read 5.348 s/verdict, looser still. So wave-57's 5.125 s/verdict genuinely breaks the 2.250 plateau on tier-B numbers — but whether the 123 s width is cadence or one straggler gap is NIC, and no plateau/break claim beyond "the relayed window widened" is stateable without per-row hub seconds.

F4. **The land train is one cluster at the 120 s rule but carries its widest internal outlier gap yet.** Gaps 2-12 s except a 40 s first gap (git3 -> git37): median 3.0 s vs mean 5.458 s, CV 1.395 (series-worst; wave-51 train 0.893). At >30 s sensitivity the train is [1] + [24] with the main run at median 3.0 s, mean 3.957 s, CV 0.639. Quoting the headline mean/condensation (5.458 s/commit) as the lander cadence would misstate the typical step (3.0 s) by 82%.

F5. **A tight-ish verdict window does not mean the seats finished together — the filed spread refutes synchrony again, wider.** Filed times span 193.95 min (2026-12-14T22:53:26Z git3 to 2026-12-15T02:07:23Z git30, tier D), across at least five filing fills (cycle458 git3 rows, cycle467 git15, cycle470 eleven rows, cycle471 three rows, cycle472 git21/git22, cycle474 git28, cycle475 six rows, by subject tags in the train table), against a 131 s land train and a 123 s verdict window. The cluster is manufactured by the lander's posting loop; with carrier tips 0/25 readable, the filed spread is the only synchrony evidence and it refutes synchrony outright.

F6. **Batch rhythm holds as a mean (~880 s per land step) but loosens per step.** End->start idles into wave-57 are 938 s then 823 s (mean 880.5 s, spread 115 s) against the prior [867,891] s band over four steps. The preceding train (02:14:38-02:15:31Z, n=25, 53 s) is measured tier M here for the first time in this series; its hub window is NIC, so the rhythm claim is land-clock only, as on waves 50-52 precedents.

F7. **Carrier-tip readability is 0/25 even 8 min after the train — earlier than any prior 0-reading.** Wave-51 read 0/25 at 44 min, wave-52 0/6 by both methods; wave-57 reads 0/25 at HEAD 02:39:30Z, ~8 min after its train ended and ~4 min after the hub window closed. The tip clock is a clone-state property, so a verdict-cluster read must price synchrony on filed times alone — as here — and say so.

## Ranked recipe: verdict-cluster timing rule for two-stage waves

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land train, then hub verdicts, with the leg between — and quote the leg's LOWER bound as the comparable scalar across waves.** Fix the land set by row id in subject + first-parent consecutiveness, and search the git log from at least 4 min before the hub window, not only inside it. Deciding numbers: wave-57 land 02:29:14-02:31:25Z (n=25, 131 s) -> verdict 02:33:53-02:35:56Z (n=25, 123 s), leg [148,402] s, lower bound 148 s inside [120,160] s (series 152, 143, 128, 130, 128, 148 s, all measured 2026-12-15); the upper bound is span-contaminated (width = 131 + 123 = 254 s here). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Span-guard the hub read: quote n + span + span/(n-1) plus conditional gap bounds, name the n-basis — and when span > 120 s, do not assert one cluster from the aggregate.** Deciding numbers: wave-57 span 123 s at n=25 gives mean gap exactly 5.125 s, median in [0, 10.25] s, max gap in [5.125, 123] s (proven math), but a >120 s single gap (leaving <3 s for the other 23) is not excluded, so cluster count is undecidable without per-row hub seconds. Every prior wave (span <= 52 s) got one-cluster for free; wave-57 is where that free inference ends. | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Never infer seat synchrony from a tight verdict window; report the filed spread (and the carrier-tip spread where readable at measurement time).** Deciding numbers: filed spread 193.95 min (2026-12-15, tier D) vs 123 s verdict span and 131 s land train; carrier tips 0/25 readable ~8 min after the train, so the filed spread is the whole synchrony evidence and it refutes synchrony. | 5 | 4 | 5 | 5 | **4.75** |
| 4 | **Report the land train's median gap beside its mean, with the main-run sensitivity when CV is high.** Deciding numbers: wave-57 median 3.0 s vs mean 5.458 s, CV 1.395, driven by one 40 s first gap; skipping it, the main 24 run reads median 3.0 s, mean 3.957 s, CV 0.639, condensation 3.957 s/commit. A mean-only cadence quote overstates the typical lander step by 82% this wave. | 4 | 5 | 5 | 4 | **4.45** |
| 5 (REJECTED) | **Treat the git clock as quiet because no commit sits inside the hub window, quote the leg's upper bound as the leg length, or extend the 2.250 s/verdict plateau through wave-57.** Refuted: six waves (46/47/49/51/52/57) carry a land train 128-402 s before the hub window with exactly 0 commits inside the window; wave-57's upper bound (402 s) exceeds prior uppers only because its spans are widest (131 + 123 s) while its lower bound (148 s) sits in band; and wave-57 condensation 5.125 s/verdict at an undisputed n=25 lies 2.28x above the 2.250 plateau — the plateau read is dead on tier-B numbers until per-row seconds say the width is one straggler gap. | 1 | 5 | 5 | 2 | **2.95** |

Winner: rule 1 (4.85). Measurable check for a follow-up row: on the next wave, search `git log --all` from 5 min before the hub window to 1 min after, form land clusters on the first-parent chain at the 120 s rule, and re-check (a) the leg lower bound against the series 152, 143, 128, 130, 128, 148 s — a lower bound outside [120,160] s re-prices rule 1; (b) the hub span against the 120 s break — if span <= 120 s the one-cluster inference is again free, if > 120 s obtain per-row hub seconds (board export) before any cluster-count or plateau claim; (c) the land-train first gap and CV before quoting any mean cadence; and (d) the ~880 s land-step rhythm (last two steps 938/823 s) against the next two land trains. Also record carrier-tip readability at measurement time, so rule 3 knows which synchrony clock it has.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap point values, max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence and conditional bounds are stated. Because span (123 s) > 120 s, even the cluster count is unscanned (F1).
- **Per-row land<->verdict pairing is NIC.** The [148,402] s leg is an exact bracket for any pairing, not per-row values. A row could pair across the bracket; the bound still holds.
- **The "still covered" seats are priced as a set only.** The brief's set {git23, git25, git26, git28, git29, git30} (tier B, 2026-12-15) equals train positions 20-25 in land order (tier M). What "still covered" means mechanically (proofs, coverage, occupancy) is not in the brief text available here and is not asserted; with pairing NIC, no verdict-order inference is drawn from the tail position.
- **Carrier tips are 0/25.** No `burst/t_<row>` ref exists for any wave-57 row at measurement (HEAD `59f18ce`, 2026-12-15T02:39:30Z) by both ref methods, and `git log --all` names each row exactly once. Tip->land and tip->verdict legs, and any tip-spread bound, are unscanned this wave; F5 rests on filed times alone. Whether refs were pruned after landing is not asserted — only their absence at measurement is.
- **The preceding train's hub window is NIC.** The 02:14:38-02:15:31Z train (n=25, 53 s) is measured tier M and seat-unmatched to any in-clone brief, so it has no leg and no verdict condensation here; the verdict-clock rhythm through it is unscanned, and no window is imputed from the [126,208] s band. Its subjects are mixed (SL-A and SL-GOAL rows), so no wave number is asserted for it.
- **Conditional bounds assume the brief window is first-to-last.** Mean/median/max-gap intervals assume 02:33:53Z and 02:35:56Z are the first and last verdict times. If the window is a rounded hub label instead, only the aggregate rate (0.203 verdicts/s at n=25) survives, and F1's two-cluster possibility widens.
- **Land-train membership uses ancestry and consecutiveness, not time alone.** The train is fixed by row id + first-parent consecutiveness at HEAD `59f18ce`; a time-window-only read of `git log --all` would mix in off-main commits. Stats here are for the 25 ancestor squashes.
- **Single night, six readable waves.** Waves 46/47/49/51/52/57 are replicates from the night of 2026-12-14/15, and the cross-wave condensation series mixes tiers (git per-row on 28/39, hub aggregate on 30/46/47/49/51/52/57) and n, so neither the (now broken) 2.250 s/verdict plateau nor the ~880 s rhythm is a proven constant.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215023728ca0145` (SL-GOAL fill11 cycle478, allocation git17 verdict-cluster-timing-wave57): 25 rows landed git at 2026-12-15T02:33:53-02:35:56Z (git2, git3 x2, git12, git14, git15, git16, git17, git18, git21, git22, git23, git25, git26, git28, git29, git30, git31, git33, git36, git37, git38, git41, git44, git48; proofs PASS; git23, git25, git26, git28, git29, git30 still covered); probe claimed17/todo23/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git10,17,18,31,33,36,37,38,41,44,48; scoped landed >=2008 (25 new since 2026-12-15T02:28:21Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n=25, proofs, still-covered set |
| S2 | `git log --first-parent` + `git log --all` at HEAD `59f18ce` (2026-12-15T02:39:30Z), measured 2026-12-15: wave-57 train `2655318` 02:29:14Z ... `64c3f6b` 02:31:25Z (table above); row id in subject 25/25; author time == committer time 25/25; consecutive on first-parent; preceding train 02:14:38-02:15:31Z (n=25) and wave-55 train 01:58:45-01:59:00Z (n=8) | 2026-12-15 | tool (git measurement) | Land train rows, gaps, span, CV, condensation, rhythm steps |
| S3 | All-refs commit-time scan measured 2026-12-15: 0 commit objects with committer time in [2026-12-15T02:33:53Z, 2026-12-15T02:35:56Z]; `git fsck --unreachable` = 0 lines | 2026-12-15 | tool (git measurement) | No commit in the hub verdict window; two-stage separation |
| S4 | Carrier-tip scan measured 2026-12-15: no `refs/heads/burst/t_<row>` for any of the 25 wave-57 rows (rev-parse and for-each-ref); `git log --all --grep=<row>` hits exactly 1 commit per row (its squash), 25/25; the 10 `burst/` refs present are cycle478 refill rows filed 2026-12-15T02:27Z-02:39Z | 2026-12-15 | tool (git measurement) | Tip readability 0/25; synchrony rests on filed times |
| S5 | Row-id decodes (tier D) this run: cohort filed 2026-12-14T22:53:26Z (git3 `t_261214225326e2a7c1`) through 2026-12-15T02:07:23Z (git30 `t_261215020723f7dba7`), spread 193.95 min; this row filed 2026-12-15T02:37:28Z | 2026-12-15 | tool (tier D) | Filed spread; own refill lag 92 s after hub window end |
| S6 | `studies/git17-verdict-cluster-timing-wave51-1214.md:25,72,76-100,123-130,148-160` (wave-51 land 92 s CV 0.893, hub 51 s at n=23, leg [130,266] s, rhythm steps 885/891/889/867 s, re-price trigger [120,160] s), 2026-12-15 and `studies/git37-verdict-cluster-timing-wave52-1214.md:34,53-65,67-75,81-88,92-103` (wave-52 land 21 s CV 0.571, hub 14 s at n=6, leg [128,163] s, tips 0/6 both methods), 2026-12-15 | 2026-12-15 | method | Template; leg series; plateau; rhythm precedent; both-methods tip discipline |
| S7 | `studies/git23-verdict-wave55-ordering-1214.md` (wave-55 ordering facet: train 01:58:45-01:59:00Z n=8, tip clock readable 6/8, filed==seat permutations), 2026-12-15; `studies/git28-seat-claim-age-distribution-wave54-1214.md:15,74` (Dec-15 train starts every ~900 s incl. 01:58:45 and the 01:43:42 singleton), 2026-12-15 | 2026-12-15 | method | Preceding-train identification; rhythm context (gap-only, not duplicated) |
| S8 | `studies/git31-verdict-cluster-timing-wave47-1214.md:66-73,86-92,111-112` (wave-47 leg [143,167] s, wave-46 replicate [152,208] s, condensation 2.250 s/verdict), `studies/git17-verdict-cluster-timing-wave49-1214.md:79-85,87-102,106-115,119-126` (wave-49 leg [128,184] s, tips 10/13), `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112`, `studies/git31-verdict-cluster-timing-wave28-1214.md:68`, `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56`, 2026-12-14 to 2026-12-15 | 2026-12-15 | method | Two-cluster origin; condensation series |
| S9 | `studies/lander-wave-batching-1210.md:100-108` (cluster = maximal run gaps <=120 s; author==committer squash caveat checked), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S10 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S11 = 11 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic (width = land span + hub span); conditional hub gap bounds (mean exactly 123/24 s, median <= 123/12 s, max in [5.125, 123] s); the span>120 s two-cluster possibility; filed-span and tip-scan arithmetic; and percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git17-verdict-cluster-timing-wave57-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-verdict-cluster-timing-wave57-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-verdict-cluster-timing-wave57-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git17-verdict-cluster-timing-wave57-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git17-verdict-cluster-timing-wave57-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
