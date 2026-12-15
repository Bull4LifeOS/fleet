# git17 verdict-cluster-timing-wave60 1214: verdict cluster timing inside the wave-60 batch (hub 2026-12-15T03:02:19-03:03:18Z, 25 landings, 59 s)

Study date: 2026-12-15

Slug: `git17-verdict-cluster-timing-wave60-1214` · Seat: git17 · This row: `t_26121503082657b701` (SL-GOAL fill25 cycle481; allocation git17 verdict-cluster-timing-wave60; filed 2026-12-15T03:08:26Z, tier D) · Scope: the 25 rows that landed git at hub 2026-12-15T03:02:19-03:03:18Z (25 rows, 25 distinct seats git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50; proofs PASS) — how the wave-60 verdicts cluster in time: how many clusters, their spans and cadence, the land-squash train that precedes them, the posting leg between the two, whether the tight cluster means the seats finished together, the inter-batch rhythm, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git17-verdict-cluster-timing-wave60-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git17-verdict-cluster-timing-wave60-1214.md` absent; no `*wave60*` study exists in this clone at HEAD (wave58/wave59 likewise absent; sibling wave-60 facets git39 verdict-cluster-timing-wave60b, git43 verdict ordering, git47 verdict cluster and git49 verdict cluster-b are allocation-only in the brief, gap-only here, not duplicated). The pre-existing harness `opencode.json` modification (present before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-60 batch (25 rows landed git at hub 2026-12-15T03:02:19-03:03:18Z, 25 distinct seats, proofs PASS), how are the verdicts clustered in time — how many clusters, spans, cadence, the land train before them, the leg between, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) is owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11); the two-cluster read (land squashes, then hub verdicts, with the posting leg between, quoting the leg lower bound) was priced through wave-57 in `studies/git17-verdict-cluster-timing-wave57-1214.md:25,89-102,154-162` (2026-12-15; leg lower bounds 152, 143, 128, 130, 128, 116, 148 s on waves 46/47/49/51/52/56/57; wave-57 hub span 123 s first exceeded the 120 s break, condensation 5.125 s/verdict broke the 2.250 plateau; follow-up trigger: a lower bound outside [120,160] s re-prices the rule). Wave-56 priced the first unconditional leg lower bound below the band (116 s, `studies/git39-verdict-cluster-timing-wave56-1214.md:100-122`, 2026-12-15). Gap owned here: wave-60 tests whether wave-57's loose hub window (123 s, 5.125 s/verdict) and wide land train (131 s, CV 1.395) persist, revert, or were one-wave span artefacts — the brief hub span is 59 s at n=25, so both numbers need re-pricing, not extension.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `6c150cb` (2026-12-15T03:14:20Z, committer time converted from 2026-12-14T22:14:20-05:00). Tier M: `git log --first-parent` + `git log --all` + squash subjects. The wave-60 land train is the 25 consecutive first-parent main commits `3af8cc1` git16 02:58:55Z through `0e65fc7` git8 02:59:52Z, one per brief seat (set equality 25/25), row id in the subject 25/25, author time == committer time 25/25. Zero commit objects (all refs) carry a committer time inside the hub window 03:02:19-03:03:18Z; `git fsck --unreachable` = 0 lines. Carrier tips (`burst/t_<row>` heads): readable 10/25 by both methods (ref absent 15/25; `git log --all --grep=<row>` hits exactly 2 commits 10/25 and 1 commit 15/25). Tier B: hub window, n=25 landed, probe counts from this brief. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land<->verdict pairing, 15/25 carrier tips, the following 03:13 train's hub window (no brief for it in clone).
- **PLAN:** (1) stand-down above; (2) fix the wave-60 land train by row id + first-parent consecutiveness and prove no commit inside the hub window; (3) tabulate land train rows (seat, hash, row id, filed, land) and burst stats with break sensitivities at 2/3/5/10/30/120 s; (4) compute hub verdict window stats and conditional gap bounds at n=25 (span 59 s <= 120 s break, so test the wave-57 undecidability against this wave); (5) compute the posting-leg bracket and check it against waves 46/47/49/51/52/56/57 and the [120,160] s follow-up band; (6) measure carrier-tip readability (10/25), tip spread and filed cohorts; (7) inter-batch rhythm on the land clock through the wave-57 train, the intervening git24 singleton, and the following train; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) commit only this file by explicit path, restoring `opencode.json` first.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 25 rows the brief lists as landed git in the wave-60 window (hub 2026-12-15T03:02:19-03:03:18Z, proofs PASS, seats git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50) — how are those verdicts clustered in time: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the tight cluster prove the twenty-five seats finished together, and what rhythm separates wave-60 from the trains before and after it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-60 is read as two stages. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on main with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land train only, where per-row times exist); inter-batch idle = previous cluster end -> this cluster start. Sensitivities at gap breaks 2, 3, 5, 10, 30 s are reported beside, never pooled with, the owned 120 s rule.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-60 verdict window (tier B, n=25 rows):** hub 2026-12-15T03:02:19Z-03:03:18Z, n=25 rows landed (proofs PASS), 25 distinct seats, one row per seat. Span 59 s. Per-row hub second and per-row hub order are NIC. Probe context from the brief (2026-12-15): claimed16/todo9/blocked15, doubles git1, git9, git10, git21, git24, git27, git34, git40, zero-open seats exactly git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50, scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z). DECIDED: the verdict-window denominator is n=25 rows — the brief landed count and the in-clone train count agree at 25 with no duplicate seat and no routing-out seat listed, so there is no wave-51-style 23-vs-25 denominator split and no distinct-seat alternative basis this wave.
- **Wave-60 land train (tier M, n=25 rows):** the 25 land-squash commits on main whose subjects carry each brief seat's row id, each an ancestor of HEAD, author time == committer time 25/25, consecutive on the first-parent chain of HEAD (`3af8cc1` git16 02:58:55Z through `0e65fc7` git8 02:59:52Z; full table in Results). Seat set equals the brief's 25 seats exactly (25/25, one row per seat). Span 57 s. No commit object exists inside the hub window: 0 of all `git log --all` committer times fall in [03:02:19Z, 03:03:18Z] (measured 2026-12-15), so the two stages cannot be the same commits.
- **Neighbouring trains (tier M land only, for rhythm):** the wave-57 land train 02:29:14-02:31:25Z (n=25, 131 s; `studies/git17-verdict-cluster-timing-wave57-1214.md:44-72`, 2026-12-15), the intervening singleton `00e5b8f` git24 at 02:43:45Z (row `t_261215020717ef3f15`), a non-row Feed commit `4379a4c` at 03:09:05Z, and the following train 03:13:53-03:14:20Z (n=15 at HEAD, `1437729` through `6c150cb`). No in-clone brief names the singleton or the following train a wave number and no hub window for either is relayed here, so they contribute land-clock rhythm only, never a verdict condensation or a leg.
- **Carrier-tip set (tier M, 10/25 readable):** a `burst/t_<row>` ref exists for 10 of the 25 wave-60 rows in this clone (both `rev-parse --verify` and `for-each-ref` agree, measured 2026-12-15 at HEAD 03:14:20Z, ~15 min after the train ended); for the other 15 the ref is absent and `git log --all --grep=<row>` finds exactly one commit (the squash), versus exactly two (squash + carrier tip) for the readable 10. Tip->land legs are priced for the readable 10 only and never pooled to the unreadable 15; tip->verdict legs are NIC for all 25 (per-row hub seconds NIC).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC. Used only for batch composition and the synchrony spread, not for a cycle-time claim. My own row `t_26121503082657b701` decodes to 2026-12-15T03:08:26Z — a post-wave-60 refill (308 s after the hub window end), excluded from the wave-60 cohort.
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land<->verdict pairing; 15/25 carrier tips; the following train's hub window; any board export (none in clone).

Derived fields: land-train gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (identity, priced below). Bands are applied only where per-row times exist; the hub window gets n + span + condensation plus conditional gap bounds (proven math over n-1 non-negative gaps summing to 59 s: for n=25, mean gap exactly 59/24 = 2.458 s, median in [0, 4.92] s (conservative bound: at least 12 of the 24 gaps are >= the median, so median <= 59/12), max gap in [2.458, 59] s). Because the hub span (59 s) is below the 120 s break, a single gap >120 s is arithmetically impossible and the one-cluster inference is again free (conditional on the window being first-to-last) — the opposite decidability state from wave-57.

## Results

### Wave-60 land train (tier M, measured 2026-12-15, HEAD `6c150cb`)

| # | Seat | Hash | Row id | Filed (tier D, UTC) | Land squash (UTC) |
|---|---|---|---|---|---|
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

Burst card (n=25 rows): span 57 s, gaps 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 1, 3, 3, 2, 2, 3, 4, 3, 3, 3, 2, 3 s, median 2.0 s, mean 2.375 s, max 4 s (19th gap, git43 `70a259c` at 02:59:31Z -> git45 at 02:59:34Z), CV 0.267, condensation 2.375 s/commit, rate 0.439 commits/s. One cluster at every break >=4 s, including the owned 120 s rule. Sensitivity: at >3 s break the train splits [19] + [6] (02:58:55-02:59:34Z span 39 s, then 02:59:38-02:59:52Z span 14 s); at >2 s break it is 10 runs (12 / 2 / 1 / 3 / 1 / 1 / 1 / 1 / 2 / 1, led by a 12-run in 22 s); at >=5 s break it is one run again. This is the tightest land train in the series by CV (wave-56 matched CV 0.301 at n=23, `studies/git39-verdict-cluster-timing-wave56-1214.md:77`, 2026-12-15; wave-57 CV 1.395 at n=25) and the first with no gap above 4 s: median and mean differ by only 0.375 s (19%), so no outlier-gap caveat is needed this wave beyond quoting the >3 s split. The 25 squashes are 57 s wide although the 25 rows were filed across 11.78 min (2026-12-15T02:27:51Z git8 `t_261215022751cfc6cb` to 2026-12-15T02:39:38Z git16/git15/git12/git14): the land train is the lander's cadence, not the seats' filing order. Filed->land (tier D upper-bound proxy, never a READY age) reads median 1854 s, range 1157-1921 s, but it is a two-cohort artefact: cycle477 fill24 rows (n=14, filed 02:27:51-02:28:21Z) read median 1880.5 s (range 1853-1921 s), cycle478 fill11 rows (n=6, filed 02:37:26-02:37:41Z) read median 1306.5 s (range 1280-1343 s), and the round-55/other rows (n=5: git16, git15, git12, git14 SL-PLAN plus git3 SL-X, filed 02:39:30-02:39:38Z) read median 1165 s (range 1157-1171 s) — the ~700 s filed gap between cohorts, not seat work, sets the overall median.

### Wave-60 verdict window (tier B, brief-relayed; n=25 rows)

| Field | Value (n=25 rows) | Tier |
|---|---|---|
| n (rows / distinct seats) | 25 / 25 | B + M |
| Hub window | 2026-12-15T03:02:19Z-03:03:18Z | B |
| Span | 59 s | B |
| Condensation span/(n-1) | 2.458 s/verdict | B(derived) |
| Rate | 0.424 verdicts/s | B(derived) |
| Clusters at >120 s rule | **one cluster guaranteed** (span 59 s <= 120 s; conditional on window = first-to-last) | proven math |
| Mean gap (conditional on window = first-to-last) | 2.458 s exactly | proven math |
| Median gap (conditional bound) | in [0, 4.92] s | proven math |
| Max gap (conditional bound) | in [2.458, 59] s | proven math |
| Max-gap position, CV | NIC | - |

One-cluster test: wave-57's span (123 s) exceeded the 120 s break, so one-vs-two clusters was undecidable there (`studies/git17-verdict-cluster-timing-wave57-1214.md:89,136`, 2026-12-15). Wave-60's span is 59 s, so a gap >120 s is arithmetically impossible and a single verdict cluster at the owned rule is guaranteed on the aggregate window (conditional on first-to-last). What the aggregate still cannot say is where any width sits: a uniformly ~2.5 s cadence and a cadence with one 59 s straggler gap (all other gaps 0 s) both fit n=25, span 59 s. Median/max-gap point values, max-gap position and CV remain NIC.

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg | Lower bound |
|---|---|---|---|---:|
| wave-46 | 2026-12-14T23:28:52-29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | [152, 208] s | 152 s |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 2026-12-15T00:01:17-00:01:26Z (n=5, 9 s) | [143, 167] s | 143 s |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | [128, 184] s | 128 s |
| wave-51 | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | [130, 266] s | 130 s |
| wave-52 | 01:13:43-01:14:04Z (n=6, 21 s) | 01:16:12-01:16:26Z (n=6, 14 s) | [128, 163] s | 128 s |
| wave-56 | 02:14:42-02:15:31Z (n=23, 49 s) | 02:17:27-02:18:24Z (n=23, 57 s) | [116, 222] s | 116 s |
| wave-57 | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | [148, 402] s | 148 s |
| wave-60 | 02:58:55-02:59:52Z (n=25, 57 s) | 03:02:19-03:03:18Z (n=25, 59 s) | **[147, 263] s** | **147 s** |

For wave-60 the lower bound is last land 02:59:52Z -> first verdict 03:02:19Z = 147 s; the upper is first land 02:58:55Z -> last verdict 03:03:18Z = 263 s. Any land<->verdict pairing falls inside [147,263] s, so the bracket is exact without per-row hub seconds. The lower bound (147 s) sits inside both the [126,208] s family band and the [120,160] s follow-up band of wave-51 (`studies/git17-verdict-cluster-timing-wave51-1214.md:160`, 2026-12-15), so the wave-51 re-price trigger (lower bound outside [120,160] s) is **not** met — wave-57 (148 s) also stayed inside, and wave-56 (116 s, below the band) remains the one unconditional exception (`studies/git39-verdict-cluster-timing-wave56-1214.md:112,120-122`, 2026-12-15). The upper bound (263 s) is unremarkable once span arithmetic is removed: bracket width = land span + hub span = 57 + 59 = 116 s (263-147), the narrowest width in the table except waves 47/52, because both wave-60 spans are narrow. Sources: waves 46/47/49/51/52 rows from `studies/git17-verdict-cluster-timing-wave57-1214.md:93-102` (2026-12-15); wave-56 row from `studies/git39-verdict-cluster-timing-wave56-1214.md:112` (2026-12-15).

### Carrier tips and the arrival spread (tier M, 10/25 readable)

10/25 rows have a `burst/t_<row>` ref in this clone (both methods agree, 2026-12-15): git16, git15, git12, git14, git18, git19, git17, git20, git13, git11. Their tip committer times span 2026-12-15T02:45:52Z (git16 `t_2612150239384ee0dc`) to 02:52:59Z (git11 `t_2612150227545efdd7`), 427 s wide, and tip->land lags read 405, 512, 534, 545, 567, 576, 631, 717, 782, 783 s (median 571.5 s). This is the first wave in the series with any readable tips priced on the hub-window basis after wave-49's 10/13 at its train tip (`studies/git17-verdict-cluster-timing-wave49-1214.md:87-102`, 2026-12-15), against wave-57's 0/25 ~8 min after its train (`studies/git17-verdict-cluster-timing-wave57-1214.md:104-106`, 2026-12-15) and wave-52's 0/6 (`studies/git37-verdict-cluster-timing-wave52-1214.md:81-88`, 2026-12-15). Readability is a clone-state property (which carrier refs survive pruning at measurement time), so the 10 readable tips are a biased subset of unknown selection: their 427 s spread corroborates non-synchrony for those 10 seats only and is never pooled to the unreadable 15. Filed spread (all 25, tier D): 11.78 min (707 s, 2026-12-15T02:27:51Z-02:39:38Z) against a 57 s land train and a 59 s verdict window — 12.4x the land span. Even this much narrower filing spread (wave-57: 193.95 min) refutes exact synchrony: the seats were filed in two cohorts ~9-11 min apart and landed in one 57 s train.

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
| wave-56 | 23 | 57 s | 2.591 s/verdict | `studies/git39-verdict-cluster-timing-wave56-1214.md:98-105` |
| wave-57 | 25 | 123 s | 5.125 s/verdict | `studies/git17-verdict-cluster-timing-wave57-1214.md:76-89` |
| wave-60 | 25 | 59 s | **2.458 s/verdict** | this file |

Ten dated hub waves before wave-60 span 2.25-3.47 s/verdict, with wave-57 at 5.125 s/verdict the lone outlier. Wave-60 at n=25 (2.458 s/verdict) sits inside the pre-57 neighbourhood (waves 47/49 plateau 2.250, wave-56 2.591, wave-51 2.318) — wave-57's looseness does not persist as a new level, and there is again no denominator dispute (brief n=25 rows = train n=25 rows = 25 distinct seats). But the return is stated on tier-B aggregates only: whether wave-60's 59 s is a uniform ~2.5 s cadence or contains one straggler gap up to 59 s is NIC, so "plateau restored" is a span statement, not a cadence proof.

### Inter-batch rhythm (tier M land clock)

| Edge | End->start idle | Start->start |
|---|---:|---:|
| wave-57 train (02:29:14-02:31:25Z) -> git24 singleton (02:43:45Z) | 740 s | 871 s |
| git24 singleton -> wave-60 train start (02:58:55Z) | 910 s | 910 s |
| wave-60 train (02:58:55-02:59:52Z) -> following train start (03:13:53Z) | 841 s | 898 s |
| wave-57 train end -> wave-60 train start (excluding the singleton) | 1650 s | 1781 s |

The three start->start steps (871, 910, 898 s; mean 893 s, spread 39 s) bracket the ~880 s cadence carried through wave-57 (steps 953/876 s start-start, mean 880.5 s end-start, `studies/git17-verdict-cluster-timing-wave57-1214.md:124-132`, 2026-12-15) more tightly than wave-57's own two steps did. End->start idles (740, 910, 841 s; mean 830 s, spread 170 s) are noisier because the intervening git24 singleton at 02:43:45Z is a one-commit "train" between wave-57 and wave-60: excluding it, wave-57 end -> wave-60 start is 1650 s, i.e. ~2 steps of ~825-880 s with the singleton landing almost exactly on the ~880 s start-start beat (871 s after wave-57 start). The next main commit after wave-60 is the non-row Feed commit `4379a4c` at 03:09:05Z (553 s after the train end), then the following 15-commit train at 03:13:53Z, and 0 main commits fall inside the hub window. Rhythm claims here are land-clock only; no hub window is relayed for the singleton or the following train, so no verdict-clock step is priced through them.

## Findings

F1. **Wave-60's hub window is 59 s at n=25 rows — one verdict cluster is again deducible from the aggregate.** Condensation is 2.458 s/verdict (rate 0.424/s), inside the pre-wave-57 neighbourhood (2.25-2.80 s/verdict on waves 47/49/51/52/56), and because span (59 s) is below the 120 s break, a single gap >120 s is arithmetically impossible: one cluster at the owned rule is guaranteed (conditional on the window being first-to-last), reversing wave-57's undecidable state (span 123 s). Per-row hub seconds, median/max gap point values, max-gap position and CV are NIC on the hub clock; only n, span, derived cadence and conditional bounds (mean gap exactly 2.458 s; median in [0, 4.92] s; max gap in [2.458, 59] s) are stateable (tier B + proven math).

F2. **The verdict cluster is still the second of two stages, separated by a 147-263 s posting leg whose lower bound stays in band.** Land train 02:58:55-02:59:52Z (n=25, 57 s) -> hub verdicts 03:02:19-03:03:18Z (n=25, 59 s). Lower bound 147 s sits inside the [120,160] s follow-up band (wave-51 trigger not met; series 152, 143, 128, 130, 128, 116, 148, 147 s) and the [126,208] s family band. Wave-56's 116 s remains the one unconditional below-band exception. The upper bound (263 s) and narrow width (116 s = 57 + 59) are span arithmetic, not a longer leg. Zero commits sit inside the hub window, so the stages are distinct events on distinct clocks.

F3. **Wave-57's loose hub window does not persist — but "reversion" is a span statement only.** At an undisputed n=25 (rows = seats = train), wave-60 condensation 2.458 s/verdict lies 2.08x below wave-57's 5.125 and inside the 2.25-2.80 neighbourhood of waves 47-56. Whether wave-57's 123 s was one straggler gap and wave-60's 59 s is uniform cadence (or vice versa) is NIC without per-row hub seconds; no plateau constancy is proven either way on aggregates.

F4. **The land train is the tightest in the series: no gap above 4 s, CV 0.267.** Gaps 1-4 s, median 2.0 s vs mean 2.375 s (19% apart, vs wave-57's 82%), max 4 s. At >3 s sensitivity the train splits [19] + [6]; at >=5 s it is one run. Unlike wave-57 (40 s first gap, CV 1.395) the headline mean is a fair cadence quote this wave, with the >3 s split named beside it.

F5. **A tight verdict window does not mean the seats finished together — filed spread still refutes synchrony, at one-sixteenth the wave-57 width.** Filed times span 11.78 min (707 s, 2026-12-15T02:27:51Z git8 to 02:39:38Z git16/git15/git12/git14, tier D) in two cohorts (cycle477 n=14 filed within 30 s at 02:27:51-02:28:21Z; cycle478 + round-55 n=11 filed 02:37:26-02:39:38Z), against a 57 s land train and a 59 s verdict window (12.4x). The readable carrier tips (10/25) span 427 s with tip->land median 571.5 s, corroborating non-synchrony for that subset only. The cluster is manufactured by the lander's posting loop; filed times are the only all-25 synchrony evidence and they refute it.

F6. **Batch rhythm holds on the start->start clock (~893 s mean) once the intervening singleton is counted as a beat.** Start-start steps into and out of wave-60 are 871, 910, 898 s (mean 893 s, spread 39 s) against the ~880 s mean through wave-57. End->start idles (740, 910, 841 s) are spread wider (170 s) because the git24 singleton at 02:43:45Z sits between wave-57 and wave-60; excluding it doubles the gap (1650 s). The following train's start (03:13:53Z) is 841 s after wave-60's end and 898 s after its start.

F7. **Carrier-tip readability is 10/25 at ~15 min after the train — the first partial reading priced on this basis since wave-49.** Wave-57 read 0/25 at ~8 min and wave-52 0/6; wave-60 reads 10/25 at HEAD 03:14:20Z by both ref methods, with the other 15 refs absent. Tip readability is a property of ref survival in the clone at measurement time, not of the wave, so a verdict-cluster read must state the readable x/n, price the tip spread on the readable subset only (427 s, tip->land median 571.5 s), and rest the all-25 synchrony claim on filed times alone — as here.

## Ranked recipe: verdict-cluster timing rule for two-stage waves

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land train, then hub verdicts, with the leg between — and quote the leg's LOWER bound as the comparable scalar across waves.** Fix the land set by row id in subject + first-parent consecutiveness, and search the git log from at least 4 min before the hub window, not only inside it. Deciding numbers: wave-60 land 02:58:55-02:59:52Z (n=25, 57 s) -> verdict 03:02:19-03:03:18Z (n=25, 59 s), leg [147,263] s, lower bound 147 s inside [120,160] s (series 152, 143, 128, 130, 128, 116, 148, 147 s, all measured 2026-12-15); the upper bound is span-contaminated (width = 57 + 59 = 116 s here). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Span-guard the hub read: quote n + span + span/(n-1) plus conditional gap bounds, name the n-basis — and branch on span vs the 120 s break before asserting a cluster count.** Deciding numbers: wave-60 span 59 s at n=25 guarantees one cluster (mean gap exactly 2.458 s, median in [0, 4.92] s, max gap in [2.458, 59] s, proven math), while wave-57's span 123 s left the count undecidable. The guard is one comparison; skipping it either over-claims (wave-57) or under-claims (wave-60) the cluster count. | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Never infer seat synchrony from a tight verdict window; report the filed spread (all rows) and the carrier-tip spread on its readable subset only, with readable x/n at measurement time.** Deciding numbers: filed spread 707 s (11.78 min, two cohorts, 2026-12-15, tier D) vs 59 s verdict span and 57 s land train; readable tips 10/25 span 427 s, tip->land median 571.5 s — corroborating for 10 seats, silent for 15. | 5 | 4 | 5 | 5 | **4.75** |
| 4 | **Report the land train's median gap beside its mean, with break sensitivities when any gap exceeds the median.** Deciding numbers: wave-60 median 2.0 s vs mean 2.375 s, CV 0.267, max gap 4 s; at >3 s break the train is [19] + [6] (spans 39 s / 14 s). This wave the mean is fair (19% above median, vs wave-57's 82% on a 40 s first gap) — the sensitivity line is what proves that, wave by wave. | 4 | 5 | 5 | 4 | **4.45** |
| 5 (REJECTED) | **Extend wave-57's loose read (5.125 s/verdict, span>120 s undecidability, CV 1.395 land train) through wave-60, quote the leg's upper bound as the leg length, or treat the 0-commit hub window as a quiet git clock.** Refuted: wave-60 hub span 59 s at undisputed n=25 gives 2.458 s/verdict (2.08x below wave-57) and guarantees one cluster; its land CV is 0.267 with max gap 4 s; its upper bound (263 s) exceeds wavelike priors only by span arithmetic (width 116 s) while its lower bound (147 s) sits in band; and eight waves (46/47/49/51/52/56/57/60) carry a land train 116-402 s before the hub window with exactly 0 commits inside the window. | 1 | 5 | 5 | 2 | **2.95** |

Winner: rule 1 (4.85). Measurable check for a follow-up row: on the next wave, search `git log --all` from 5 min before the hub window to 1 min after, form land clusters on the first-parent chain at the 120 s rule, and re-check (a) the leg lower bound against the series 152, 143, 128, 130, 128, 116, 148, 147 s — a lower bound outside [120,160] s re-prices rule 1; (b) the hub span against the 120 s break — if span <= 120 s the one-cluster inference is again free, if > 120 s obtain per-row hub seconds (board export) before any cluster-count claim; (c) the land-train max gap and CV before quoting any mean cadence; and (d) the ~880 s start-start rhythm (last three steps 871/910/898 s) against the next two land trains, counting singleton commits as beats explicitly. Also record carrier-tip readability (here 10/25 at ~15 min) at measurement time, so rule 3 knows which synchrony clock it has.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap point values, max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence and conditional bounds are stated. The one-cluster guarantee (F1) is span arithmetic conditional on the window being first-to-last, not a per-row measurement.
- **Per-row land<->verdict pairing is NIC.** The [147,263] s leg is an exact bracket for any pairing, not per-row values. A row could pair across the bracket; the bound still holds.
- **Carrier tips are 10/25 readable.** 15 rows have no `burst/t_<row>` ref at measurement (HEAD `6c150cb`, 2026-12-15T03:14:20Z) by both ref methods; the readable 10 are an unknown-selection subset (ref survival), so the 427 s tip spread and 571.5 s tip->land median are stated for those 10 seats only and never pooled. Tip->verdict legs are unscanned for all 25; F5's all-25 synchrony refutation rests on filed times.
- **The singleton and the following train have no hub windows.** The git24 singleton (02:43:45Z) and the 03:13:53Z train (n=15 at HEAD) are measured tier M for rhythm only; neither is matched to an in-clone brief, so neither has a leg or a verdict condensation here, and no window is imputed from the [120,160] s band. The following train may continue past HEAD on main after this clone's measurement point.
- **Conditional bounds assume the brief window is first-to-last.** Mean/median/max-gap intervals assume 03:02:19Z and 03:03:18Z are the first and last verdict times. If the window is a rounded hub label instead, only the aggregate rate (0.424 verdicts/s at n=25) survives, and F1's guarantee widens to the same caveat as wave-57.
- **Land-train membership uses ancestry and consecutiveness, not time alone.** The train is fixed by row id + first-parent consecutiveness at HEAD `6c150cb`; a time-window-only read of `git log --all` would mix in off-main carrier commits (e.g. the readable tips' own commits at 02:45:52-02:52:59Z). Stats here are for the 25 ancestor squashes.
- **Single night, eight readable waves.** Waves 46/47/49/51/52/56/57/60 are replicates from the night of 2026-12-14/15, and the cross-wave condensation series mixes tiers (git per-row on 28/39, hub aggregate on 30/46/47/49/51/52/56/57/60) and n, so neither the 2.250 s/verdict plateau neighbourhood nor the ~880 s rhythm is a proven constant.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_26121503082657b701` (SL-GOAL fill25 cycle481, allocation git17 verdict-cluster-timing-wave60): 25 rows landed git at 2026-12-15T03:02:19-03:03:18Z (git2, git3, git8, git10, git11, git12, git13, git14, git15, git16, git17, git18, git19, git20, git36, git39, git41, git42, git43, git44, git45, git46, git47, git49, git50; proofs PASS); probe claimed16/todo9/blocked15, doubles git1,9,10,21,24,27,34,40, zero-open git2,3,8,10,11,12,13,14,15,16,17,18,19,20,36,39,41,42,43,44,45,46,47,49,50; scoped landed >=2034 (25 new since 2026-12-15T02:57:46Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n=25, proofs, probe |
| S2 | `git log --first-parent` + `git log --all` at HEAD `6c150cb` (2026-12-15T03:14:20Z), measured 2026-12-15: wave-60 train `3af8cc1` 02:58:55Z ... `0e65fc7` 02:59:52Z (table above); row id in subject 25/25; author time == committer time 25/25; consecutive on first-parent; wave-57 train 02:29:14-02:31:25Z (n=25), git24 singleton 02:43:45Z, Feed `4379a4c` 03:09:05Z, following train 03:13:53-03:14:20Z (n=15 at HEAD) | 2026-12-15 | tool (git measurement) | Land train rows, gaps, span, CV, condensation, rhythm steps |
| S3 | All-refs commit-time scan measured 2026-12-15: 0 commit objects with committer time in [2026-12-15T03:02:19Z, 2026-12-15T03:03:18Z]; `git fsck --unreachable` = 0 lines | 2026-12-15 | tool (git measurement) | No commit in the hub verdict window; two-stage separation |
| S4 | Carrier-tip scan measured 2026-12-15: `refs/heads/burst/t_<row>` present for exactly 10/25 wave-60 rows by both `rev-parse --verify` and `for-each-ref` (git11, git12, git13, git14, git15, git16, git17, git18, git19, git20); `git log --all --grep=<row>` hits exactly 2 commits for those 10 (squash + tip) and exactly 1 for the other 15; readable tip times 02:45:52-02:52:59Z | 2026-12-15 | tool (git measurement) | Tip readability 10/25; tip spread; synchrony subset |
| S5 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:27:51Z (git8 `t_261215022751cfc6cb`) through 2026-12-15T02:39:38Z (git16/git15/git12/git14, four rows same second), spread 11.78 min; cohorts cycle477 n=14 (02:27:51-02:28:21Z), cycle478 n=6 (02:37:26-02:37:41Z), round-55/other n=5 (02:39:30-02:39:38Z); this row filed 2026-12-15T03:08:26Z | 2026-12-15 | tool (tier D) | Filed spread and cohorts; own refill lag 308 s after hub window end |
| S6 | `studies/git17-verdict-cluster-timing-wave57-1214.md:25,44-72,76-102,104-132,136-162` (wave-57 land 131 s CV 1.395, hub 123 s at n=25 undecidable, leg [148,402] s, tips 0/25, filed spread 193.95 min, rhythm steps 938/823 s, re-price trigger [120,160] s), 2026-12-15 and `studies/git39-verdict-cluster-timing-wave56-1214.md:77,98-122` (wave-56 land 49 s CV 0.301, hub 57 s at n=23, leg [116,222] s first unconditional below-band), 2026-12-15 | 2026-12-15 | method | Template; leg series; span-guard precedent (both directions); rhythm precedent |
| S7 | `studies/git37-verdict-cluster-timing-wave52-1214.md:53-65,81-88,92-103` (wave-52 land 21 s CV 0.571, hub 14 s at n=6, leg [128,163] s, tips 0/6 both methods), 2026-12-15; `studies/git17-verdict-cluster-timing-wave51-1214.md:76-100,123-130,160` (wave-51 hub 51 s at n=23, leg [130,266] s, rhythm steps, [120,160] s trigger), 2026-12-15 | 2026-12-15 | method | Small-wave replicate; denominator and trigger precedent |
| S8 | `studies/git31-verdict-cluster-timing-wave47-1214.md:66-73,86-92,111-112` (wave-47 leg [143,167] s, wave-46 replicate [152,208] s, condensation 2.250 s/verdict), `studies/git17-verdict-cluster-timing-wave49-1214.md:79-85,87-102,106-115,119-126` (wave-49 leg [128,184] s, tips 10/13), `studies/git31-verdict-cluster-timing-wave39-1214.md:55,112`, `studies/git31-verdict-cluster-timing-wave28-1214.md:68`, `studies/git17-verdict-cluster-timing-wave30-1214.md:52-56`, 2026-12-14 to 2026-12-15 | 2026-12-15 | method | Two-cluster origin; condensation series; tip-readability precedent |
| S9 | `studies/lander-wave-batching-1210.md:100-108` (cluster = maximal run gaps <=120 s; author==committer squash caveat checked), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S10 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S11 = 11 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic (width = land span + hub span); conditional hub gap bounds (mean exactly 59/24 s, median <= 59/12 s, max in [2.458, 59] s); the span<=120 s one-cluster guarantee; filed-span, cohort-median and tip-scan arithmetic; and percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git17-verdict-cluster-timing-wave60-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git17-verdict-cluster-timing-wave60-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git17-verdict-cluster-timing-wave60-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git17-verdict-cluster-timing-wave60-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git17-verdict-cluster-timing-wave60-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
