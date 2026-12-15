# git37 verdict-cluster-timing-wave57c 1214: verdict cluster timing inside the wave-57 batch (hub 2026-12-15T02:33:53-56Z, 25 landings, 123 s; land 02:29:14-31:25Z, 131 s)

Study date: 2026-12-15

Slug: `git37-verdict-cluster-timing-wave57c-1214` · Seat: git37 · This row: `t_2612150237360966dd` (SL-GOAL fill11 cycle478; allocation git37 verdict-cluster-timing-wave57c; filed 2026-12-15T02:37:36Z, tier D) · Scope: the 25 rows that emptied 24 seats (git3 twice; git2,12,14,15,16,17,18,21,22,23,25,26,28,29,30,31,33,36,37,38,41,44,48 once each) when they landed at hub 2026-12-15T02:33:53-02:35:56Z (proofs PASS) — how the verdicts cluster in time on both clocks, the land-squash cluster that precedes them, the posting leg between the two, whether the tight clusters prove the seats finished together, the inter-batch rhythm against the preceding first-parent clusters, and which clocks are measurable here versus NIC; this is the third (`c`) analytic read of the batch. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git37-verdict-cluster-timing-wave57c-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git37-verdict-cluster-timing-wave57c-1214.md` absent (brief CHECK red on the absent file before this write); no `*wave57*` file exists in `studies/` (count measured 2026-12-15 = 0), so the `a`/`b` sibling reads (git17, git31) are in flight and absent from this clone, and this is the third read filed in-clone. The pre-existing harness `opencode.json` modification (session model/permissions injected before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-57 batch (25 rows / 24 seats emptied and refilled by SL-GOAL fill11 cycle478; this seat's allocation is the third verdict-cluster-timing read, `wave57c`), how are the verdicts clustered in time — one cluster or several on each clock, spans, cadence, median/max gap, where the long gap sits, the leg between the land and verdict stages, whether the tight clusters prove the seats finished together, the inter-batch rhythm against the preceding clusters, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), the two-clocks discipline and the two-stage land→hub read are owned by `studies/lander-wave-batching-1210.md` (2026-12-11) and this seat's own prior read `studies/git37-verdict-cluster-timing-wave52-1214.md` (2026-12-15: land 2026-12-15T01:13:43-14:04Z n=6 -> hub 01:16:12-26Z, leg [128,163] s, hub condensation 2.800 s/verdict at n=6). Gap owned here: wave-57 is the first both-stages wave in the priced series whose hub span (123 s) exceeds the 120 s cluster break, so the hub cluster count that every narrower wave inferred from its span is NIC here; its land train also opens with a single 40 s head gap and sweeps eight distinct filing cohorts (subject labels, §Results) into one 131 s train. The `a` (git17) and `b` (git31) reads of this same batch, and the other fill11-cycle478 facets (git10,18,33,36,38,41,44,48), are cited gap-only, not duplicated. "Third cohort" is the allocation label (`wave57c`): the brief names no seat partition among git17/git31/git37, so no partition is invented here — the cohort is the same 25 rows read a third time.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `59f18ce` (committer 2026-12-15T02:39:30Z). Tier M: `git log --first-parent HEAD` — 25 contiguous squash commits 2026-12-15T02:29:14Z (git3 `2655318`) to 02:31:25Z (git25 `64c3f6b`), seats exactly the brief's 25-row multiset (git3 twice), author==committer (name and timestamp) 25/25, row id in subject 25/25; previous first-parent commit `ce798d3` at 02:15:31Z (823 s before), next `59f18ce` (Feed, HEAD) at 02:39:30Z (485 s after); `git rev-list --all` counts: land window 02:29:14-31:25Z = 25, leg window 02:31:26-33:52Z = 0, hub window 02:33:53-35:56Z = 0, after hub 02:35:57-39:29Z = 0; carrier tips 0/25 by both `rev-parse --verify burst/<rowid>|origin/burst/<rowid>` and `for-each-ref`. Tier B: this brief (row `t_2612150237360966dd`, fill11 cycle478) — 25 rows landed at hub 2026-12-15T02:33:53-02:35:56Z, proofs PASS, probe claimed17/todo23/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42, zero-open git10,17,18,31,33,36,37,38,41,44,48, scoped landed >=2008 (25 new since 02:28:21Z). Tier D: row-id filing decode (YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, hub cluster count, 25/25 carrier tips.
- **PLAN:** (1) stand-down above; brief CHECK red on absent file; (2) fix the wave-57 land set as the contiguous first-parent chain and prove no commit in the leg/hub windows; (3) tabulate land cluster rows and burst stats, with leave-one-gap-out sensitivity; (4) compute hub window stats and the posting-leg bracket, and price the cluster count the 123 s span cannot decide; (5) check carrier-tip readability by both methods; (6) price the filing spread, its cohort composition, and inter-batch rhythm against the preceding clusters on the land clock; (7) cross-wave condensation/leg tables; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) restore `opencode.json`, commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 25 rows the brief lists as landed in the wave-57 window (hub 2026-12-15T02:33:53-02:35:56Z; seats git2, git3 x2, git12,14,15,16,17,18,21,22,23,25,26,28,29,30,31,33,36,37,38,41,44,48; proofs PASS) — how are those verdicts clustered in time: one cluster or several on each clock, how wide, how fast per verdict, where the long gap sits, what leg separates the land stage from the verdict stage, does the tight clustering prove the seats finished together, what rhythm separates wave-57 from the preceding clusters, and which clocks are measurable versus NIC? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The brief words the 02:33:53-02:35:56Z window as "landed git" (tier B); tier M shows no commit object exists in that window (§Method), so — as on waves 49 and 52 (`studies/git37-verdict-cluster-timing-wave52-1214.md:23,31`, 2026-12-15) — that window is read as the hub LANDED window and the git clock carries the land-squash commits ~2-7 min earlier. Wave-57 is read here as two stages, exactly as waves 46/47/49/51/52 were. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on first-parent HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); max-gap position = argmax gap index / (n_gaps-1); inter-batch gap = previous land-cluster start to this land-cluster start (and end-to-start as cross-check). Bands are applied only where per-row times exist; the hub window gets n + span + condensation only, and its cluster count is stated only as far as the span proves it.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-57 verdict window (tier B):** hub 2026-12-15T02:33:53Z-02:35:56Z, n=25 rows over 24 seats (git3 twice), proofs PASS. Span 123 s. Per-row hub second and per-row hub order are NIC. Naming note: the brief calls this "landed git at 2026-12-15T02:33:53-02:35:56Z"; `git rev-list --all --since=2026-12-15T02:33:53Z --until=2026-12-15T02:35:56Z --count` = 0 (measured 2026-12-15), so no git commit sits in it and it is read as the hub window, the waves 49/52 precedent (`studies/git37-verdict-cluster-timing-wave52-1214.md:31`, 2026-12-15).
- **Wave-57 land set (tier M, primary):** the 25 contiguous first-parent squash commits at 02:29:14Z-02:31:25Z on HEAD `59f18ce`, seats exactly the brief's multiset (git3 twice, 24 seats), subject carrying seat and row id 25/25, author==committer (name and timestamp) 25/25, so commit time is the lander's squash time (the `lander-wave-batching-1210.md` caveat checked, not assumed). Isolation on first-parent: previous commit `ce798d3` (git9, last commit of the preceding cluster) at 02:15:31Z, 823 s before the first squash; next commit `59f18ce` (Feed, HEAD) at 02:39:30Z, 485 s after the last. No other commit on any ref sits in 02:28:00-02:32:00Z outside the 25 (`git log --all` in that window = 25, exactly the land set; leg window 02:31:26-33:52Z = 0), so the unfiltered `--all` read gives the same cluster as the filtered read, as on wave-52.
- **Preceding clusters (tier M land only):** the two immediately preceding first-parent clusters on the same chain, used only for rhythm: 2026-12-15T01:58:45Z-01:59:00Z, n=8, span 15 s (the wave-55 train, `studies/git23-verdict-wave55-ordering-1214.md:54`, 2026-12-15; recomputed this run, gaps 2,2,2,2,2,2,3 s), and 02:14:38Z-02:15:31Z, n=25, span 53 s, median gap 2.0 s, max 4 s (measured this run; no hub window for it is relayed in this clone, so it is named by its land-clock time only, the wave-55 discipline). No wave-57 number is borrowed from either.
- **Carrier-tip set (tier M, 0/25 readable):** for each of the 25 row ids, both methods fail: `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>`, and `git for-each-ref` over both ref namespaces, return nothing (measured 2026-12-15, both methods agree). The method is stated explicitly because on wave-49 the two methods disagreed (`studies/git37-verdict-cluster-timing-wave52-1214.md:34`, 2026-12-15); wave-57 has no such ambiguity.
- **Filed time (tier D):** row-id decode, YYMMDDHHMMSS UTC, for the 25 landed rows and for this row (`t_2612150237360966dd` -> 2026-12-15T02:37:36Z). Used only to price the filing spread the clusters compress and its cohort composition (the bracketed `[fillN-cycleM]` subject labels, tier M), not for a cycle-time claim (sibling facets' allocation).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; hub cluster count (span 123 s > 120 s break, §Results); 25/25 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; leave-one-gap-out recomputation for sensitivity; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (proven arithmetic). Bands are applied only where per-row times exist; the hub window gets n + span + condensation only.

## Results

### Wave-57 land cluster (tier M, measured 2026-12-15, HEAD `59f18ce`)

| # | Seat | Hash | Row id | Filed (tier D) | Land squash (tier M, UTC) | Filed->land (s) |
|---|---|---|---|---|---|---:|
| 1 | git3 | `2655318` | `t_2612142253489e3714` | 2026-12-14T22:53:48Z | 2026-12-15T02:29:14Z | 12926 |
| 2 | git37 | `e87ca52` | `t_2612150122191e0977` | 2026-12-15T01:22:19Z | 2026-12-15T02:29:54Z | 4055 |
| 3 | git44 | `5d6d829` | `t_26121501123827c595` | 2026-12-15T01:12:38Z | 2026-12-15T02:29:59Z | 4641 |
| 4 | git31 | `fc3d2cc` | `t_2612150112264d6ef6` | 2026-12-15T01:12:26Z | 2026-12-15T02:30:02Z | 4656 |
| 5 | git18 | `e4501e5` | `t_261215011219c291fc` | 2026-12-15T01:12:19Z | 2026-12-15T02:30:04Z | 4665 |
| 6 | git38 | `91e5e85` | `t_261215012220d5fd69` | 2026-12-15T01:22:20Z | 2026-12-15T02:30:08Z | 4068 |
| 7 | git36 | `d2143f6` | `t_261215012217962bf2` | 2026-12-15T01:22:17Z | 2026-12-15T02:30:15Z | 4078 |
| 8 | git48 | `481282a` | `t_261215011246411220` | 2026-12-15T01:12:46Z | 2026-12-15T02:30:25Z | 4659 |
| 9 | git17 | `8c665a2` | `t_2612150112170b05d4` | 2026-12-15T01:12:17Z | 2026-12-15T02:30:27Z | 4690 |
| 10 | git41 | `59f9119` | `t_26121501123376eb4d` | 2026-12-15T01:12:33Z | 2026-12-15T02:30:30Z | 4677 |
| 11 | git33 | `148cfad` | `t_261215011227eaeae6` | 2026-12-15T01:12:27Z | 2026-12-15T02:30:33Z | 4686 |
| 12 | git12 | `1809417` | `t_2612150112118faa12` | 2026-12-15T01:12:11Z | 2026-12-15T02:30:35Z | 4704 |
| 13 | git15 | `7394915` | `t_2612150037244fc508` | 2026-12-15T00:37:24Z | 2026-12-15T02:30:38Z | 6794 |
| 14 | git16 | `1281a0e` | `t_261215011216d2af3d` | 2026-12-15T01:12:16Z | 2026-12-15T02:30:50Z | 4714 |
| 15 | git14 | `d66f690` | `t_261215011214d60739` | 2026-12-15T01:12:14Z | 2026-12-15T02:30:56Z | 4722 |
| 16 | git2 | `ccf2da1` | `t_261214233818056e2c` | 2026-12-14T23:38:18Z | 2026-12-15T02:30:58Z | 10360 |
| 17 | git3 | `826887a` | `t_261214225326e2a7c1` | 2026-12-14T22:53:26Z | 2026-12-15T02:31:01Z | 13055 |
| 18 | git22 | `65ad0f6` | `t_261215020712ebf4b7` | 2026-12-15T02:07:12Z | 2026-12-15T02:31:03Z | 1431 |
| 19 | git21 | `9547279` | `t_261215020711a8f201` | 2026-12-15T02:07:11Z | 2026-12-15T02:31:06Z | 1435 |
| 20 | git28 | `6f815c2` | `t_261215015705ee0e85` | 2026-12-15T01:57:05Z | 2026-12-15T02:31:08Z | 2043 |
| 21 | git29 | `d0a9995` | `t_26121502072280e5bd` | 2026-12-15T02:07:22Z | 2026-12-15T02:31:11Z | 1429 |
| 22 | git26 | `9e7d962` | `t_261215020720abf8bc` | 2026-12-15T02:07:20Z | 2026-12-15T02:31:15Z | 1435 |
| 23 | git23 | `9cb017d` | `t_261215020716948f85` | 2026-12-15T02:07:16Z | 2026-12-15T02:31:18Z | 1442 |
| 24 | git30 | `e4c4ec5` | `t_261215020723f7dba7` | 2026-12-15T02:07:23Z | 2026-12-15T02:31:21Z | 1438 |
| 25 | git25 | `64c3f6b` | `t_261215020719d3b1f6` | 2026-12-15T02:07:19Z | 2026-12-15T02:31:25Z | 1446 |

Burst card: n=25, span 131 s, gaps in order 40, 5, 3, 2, 4, 7, 10, 2, 3, 3, 2, 3, 12, 6, 2, 3, 2, 3, 2, 3, 4, 3, 3, 4 s, median 3.0 s, mean 5.458 s, max 40 s, min 2 s, CV 1.395, condensation 5.458 s/commit, rate 0.191 commits/s. One cluster (<120 s, isolated by 823 s / 485 s first-parent gaps). The long gap is the first (40 s, git3 row 1 -> git37 row 2, position 0/23 = 0.0, the head); the second largest is 12 s at position 12/23 (git15 -> git16). Leave-one-out: excluding the head gap (n=24, span 91 s, first land 02:29:54Z) the median is unchanged at 3.0 s and the max falls to 12 s, but mean/condensation falls from 5.458 to 3.957 s/commit and CV from 1.395 to 0.639 — the mean, condensation and CV are carried by that single gap, the median is not. Excluding the head 40 s and the 12 s gap as well gives condensation 3.591 s/commit, median still 3.0 s.

### Wave-57 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 25 (24 seats, git3 twice) | B |
| Hub window | 2026-12-15T02:33:53Z-02:35:56Z | B |
| Span | 123 s | B |
| Condensation span/(n-1) | 5.125 s/verdict | B(derived) |
| Rate | 0.203 verdicts/s | B(derived) |
| Clusters at >120 s rule | **NIC: 1 or 2** (see below) | B+arithmetic |
| Median / max gap, max-gap position, CV | NIC | - |

The cluster count is undecidable from the window alone, and this wave is the first priced one where that is so: 24 hub gaps sum to the 123 s span, so a single gap of 121-123 s (the remaining 23 gaps summing to 0-2 s) is not excluded, while two gaps >120 s are impossible (they would sum to >240 s). Every earlier wave in §Cross-wave hub condensation had span <=51 s < 120 s, so its one-cluster reading followed from the span; at 123 s the span proves only "1 or 2 clusters, at most one split". The average gap (5.125 s) makes a split look unlikely, but an average is not a max, and per-row hub seconds are NIC (§Limits).

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | [128,184] s |
| wave-51 | 00:58:43-01:00:15Z (n=25, 92 s) | 01:02:25-01:03:16Z (n=25, 51 s) | [130,273] s |
| wave-52 | 01:13:43-01:14:04Z (n=6, 21 s) | 01:16:12-01:16:26Z (n=6, 14 s) | [128,163] s |
| wave-55 | 01:58:45-01:59:00Z (n=8, 15 s) | 02:00:49-02:01:15Z (n=8, 26 s, end parsed) | [109,150] s |
| wave-57 (this file) | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | **[148,402] s** |

For wave-57 the lower bound is last land 02:31:25Z -> first verdict 02:33:53Z = 148 s; the upper is first land 02:29:14Z -> last verdict 02:35:56Z = 402 s; bracket width 254 s = 131 + 123 (land span + hub span, proven). Any land↔verdict pairing falls inside [148,402] s, so the bracket is exact without per-row hub seconds. The lower bound (148 s) sits inside the [128,152] s band priced on waves 46/47/49/51/52 (`studies/git37-verdict-cluster-timing-wave52-1214.md:75`, 2026-12-15); the upper bound is the widest priced only because both spans are the widest priced — width is arithmetic, not a longer per-row leg. Because the lower bound exceeds 120 s, the two stages are distinct clusters even if the hub window itself splits: the closest possible land-to-verdict gap is 148 s > 120 s. Wave-55's [109,150] s rests on a flagged end-parse (`studies/git23-verdict-wave55-ordering-1214.md:122-125`, 2026-12-15) and is a comparator only.

### The filing spread the clusters compress (tier D -> tier M)

Filed times span 2026-12-14T22:53:26Z (git3, row 17) to 2026-12-15T02:07:23Z (git30) = 11637 s (3 h 13 m 57 s). Filed->land legs range 1429 s (git29) to 13055 s (git3, row 17), median 4656 s. The 131 s land span is an 88.8x compression of the filing spread; the 123 s hub span is a 94.6x compression. Cluster width measures the lander's posting cadence, not seat synchrony. This row itself (`t_2612150237360966dd`, filed 2026-12-15T02:37:36Z tier D) is 100 s after the hub window end and 371 s after the land train end — a post-wave-57 refill, excluded from the n=25 cohort.

The batch is a multi-cohort backlog sweep, not one refill cohort (subject labels, tier M; legs tier D/M):

| Cohort label (subject) | n | Filed->land range (s) |
|---|---:|---|
| fill25-cycle470 | 10 | 4641-4722 (81 s spread) |
| fill8-cycle475 | 7 | 1429-1446 (17 s spread) |
| fill6-cycle471 | 3 | 4055-4078 (23 s spread) |
| fill13-cycle467 (git15) | 1 | 6794 |
| fill1-cycle474 (git28) | 1 | 2043 |
| fill15-cycle458 (git3 #1) | 1 | 12926 |
| SL-F CHECK (git2) | 1 | 10360 |
| SL-PLAN round 54 (git3 #2) | 1 | 13055 |

Within each multi-row cohort the filed->land legs are tight (17-81 s spreads) while across cohorts they span 1429-4722 s and the singles reach 13055 s: the trains' filing clocks are cohort clocks, and the single land/hub clusters compress at least eight distinct filing cohorts plus a previous-day backlog. This row's own fill is fill11-cycle478, the next cohort after this batch.

### Carrier tips (tier M, 0/25 readable by both methods)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 0/25 (both `rev-parse --verify` and `for-each-ref`) |
| Tip spread, tip->land, tip->verdict | NIC (no tip reachable) |

Wave-57 matches wave-52's clean 0/N (both methods agree, `studies/git37-verdict-cluster-timing-wave52-1214.md:81-88`, 2026-12-15). The arrival spread is entirely unscanned here; no synchrony reading is possible (§Limits).

### Cross-wave hub condensation (dated comparators)

| Wave | n | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git37-verdict-cluster-timing-wave52-1214.md:94` (2026-12-15) |
| wave-30 | 7 | 20 s | 3.333 s/verdict | `studies/git37-verdict-cluster-timing-wave52-1214.md:95` (2026-12-15) |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git37-verdict-cluster-timing-wave52-1214.md:96` (2026-12-15) |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git37-verdict-cluster-timing-wave52-1214.md:97` (2026-12-15) |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git37-verdict-cluster-timing-wave52-1214.md:98` (2026-12-15) |
| wave-49 | 13 | 27 s | 2.250 s/verdict | `studies/git37-verdict-cluster-timing-wave52-1214.md:99` (2026-12-15) |
| wave-51 | 25 | 51 s | 2.125 s/verdict | `studies/git37-verdict-cluster-timing-wave52-1214.md:100` (2026-12-15) |
| wave-52 | 6 | 14 s | 2.800 s/verdict | `studies/git37-verdict-cluster-timing-wave52-1214.md:101` (2026-12-15) |
| wave-57 | 25 | 123 s | **5.125 s/verdict** | this file |

Wave-57 sets the loosest priced hub condensation and the widest hub span, at a fixed n=25 comparable to wave-51's train size (denominators named: wave-51's 2.125 reads the brief-counted n=25 with 2 routing-out rows, its subset-correct value at n=23 is 2.318 — either way wave-57 is more than double). The series does not tighten over time: it has now produced both the tightest (wave-51) and loosest (wave-57) readings within ~90 min. No floor, plateau or trend is claimed; the deciding change is qualitative — the span crossing 120 s removes the span-only cluster inference (§Results, verdict window).

### Cross-wave land condensation (tier M trains)

| Wave | n | Git span | Median gap | Max gap | span/(n-1) | Source |
|---|---:|---:|---:|---:|---:|---|
| wave-44 | 9 | 21 s | 2.0 s | 5 s | 2.625 s/commit | `studies/git37-verdict-cluster-timing-wave52-1214.md:109` (2026-12-15) |
| wave-49 | 13 | 29 s | 2.0 s | 6 s | 2.417 s/commit | `studies/git37-verdict-cluster-timing-wave52-1214.md:110` (2026-12-15) |
| wave-51 | 25 | 92 s | 3.0 s | 17 s | 3.833 s/commit | `studies/git37-verdict-cluster-timing-wave52-1214.md:111` (2026-12-15) |
| wave-52 | 6 | 21 s | 3.0 s | 9 s | 4.200 s/commit | `studies/git37-verdict-cluster-timing-wave52-1214.md:112` (2026-12-15) |
| preceding cluster 02:14:38Z | 25 | 53 s | 2.0 s | 4 s | 2.208 s/commit | this run (§Method) |
| wave-57 | 25 | 131 s | 3.0 s | 40 s | **5.458 s/commit** | this file |

Wave-57 reads loosest on the land clock by mean/condensation (5.458) but its median gap (3.0 s) ties waves 51/52, and removing the single head gap restores 3.957 s/commit — below wave-52's 4.200. The preceding same-size cluster (n=25, 02:14:38Z) ran at flat 1-4 s gaps (median 2.0, max 4): at fixed n=25 the land cadence varies 2.208-5.458 s/commit across adjacent trains, so condensation rankings at mixed or unfixed n describe single gaps, not a lander-speed trend.

### Inter-batch rhythm (tier M land clock only)

| Edge | Value |
|---|---:|
| wave-55 land start (01:58:45Z) -> preceding cluster start (02:14:38Z) | 953 s (15.88 min) |
| preceding cluster start (02:14:38Z) -> wave-57 land start (02:29:14Z) | **876 s (14.60 min)** |
| wave-55 land end (01:59:00Z) -> preceding cluster start (02:14:38Z) | 938 s |
| preceding cluster end (02:15:31Z) -> wave-57 land start (02:29:14Z) | 823 s |

Land-start cadence across the last three trains is 876-953 s (~15 min): wave-57 is a regular beat on the land clock, with no empty interval misread — between the preceding cluster's end and this train's start there are 0 commits on any ref (02:15:32-02:29:13Z is inside the 823 s isolation gap, §Method). The hub-clock rhythm edge into wave-57 is unscanned: the preceding cluster's hub window is NIC in this clone, and wave-55's hub start (02:00:49Z, parsed end §Limits) is two batches back, so no adjacent hub edge exists to price. Rhythm edges must name their clock.

## Findings

F1. **Wave-57 is one land cluster, then a hub window whose cluster count is NIC, separated by a [148,402] s posting leg.** Land: n=25 in 131 s, median gap 3.0 s, max 40 s at the head, CV 1.395, 5.458 s/commit, one cluster proven by the gaps. Hub: n=25 in 123 s (5.125 s/verdict, 0.203/s) — the first priced hub span exceeding the 120 s break, so 1-or-2 clusters (at most one split) is all the span proves. The leg lower bound 148 s > 120 s separates the stages regardless of any hub split.

F2. **The land mean/condensation is one gap: a 40 s head gap before the body.** Excluding it (n=24, span 91 s) leaves median 3.0 s, max 12 s, condensation 3.957 s/commit, CV 0.639. Any quote of "5.458 s/commit, loosest land train" without the leave-one-out beside it misstates the cadence of the other 24 squashes.

F3. **Neither tight cluster proves the seats finished together — and here the filed evidence positively refutes a single finishing cohort.** Filed times spread over 11637 s (3 h 14 m) across eight subject-label cohorts (fill25-cycle470 x10, fill8-cycle475 x7, fill6-cycle471 x3, and five singles reaching back to 2026-12-14); filed->land legs are tight within cohort (17-81 s spreads) and disjoint across cohorts (1429-13055 s overall, median 4656 s). The land/hub clusters (131 s / 123 s; 88.8x / 94.6x compressions) are the lander's sweep over a backlog, not 25 seats finishing in the same minutes. Carrier tips are 0/25 by both methods, so the arrival spread remains NIC in full.

F4. **Both cadence series set loosest-priced records at wave-57, at fixed n=25 — and both are span artefacts, not speed trends.** Hub 5.125 s/verdict (123 s span) vs wave-51's 2.125-2.318 at n=25/23; land 5.458 s/commit mean vs the preceding n=25 cluster's 2.208, with wave-57's median (3.0 s) tying waves 51/52 and its leave-head-out condensation (3.957) below wave-52's. The priced series (hub spans 8-52 s before, then 123 s) crosses the measurement rule itself: past 120 s, span arithmetic stops deciding cluster count.

F5. **The batch is cleanly isolated and regular: no filter decisions, ~15 min land beat.** `--all` in 02:28-02:32Z is exactly the 25 seat-matched squashes; 0 commits in the leg, hub and post-hub windows; first-parent isolation 823 s before / 485 s after (next is HEAD itself, the Feed commit). Land-start edges 953 s then 876 s continue the ~880-900 s cadence priced on waves 51/52 (`studies/git37-verdict-cluster-timing-wave52-1214.md:118-126`, 2026-12-15), widened to 876-953 s here. The hub-clock neighbour edge is NIC (preceding cluster's hub window absent in-clone).

F6. **The brief's "landed git at 02:33:53-02:35:56Z" wording is again the hub window, priced not papered over.** Zero commits exist in 02:33:53-02:35:56Z on any ref; the 25 squashes naming exactly the brief's seats sit at 02:29:14-02:31:25Z. Reading the brief window as git times would misplace every wave-57 land time by 148-402 s and invent a git cluster where there are no commits. The same relabelling was required on waves 49/52 and is now the family norm: brief windows are hub-clock unless a commit proves otherwise.

F7. **This row is a post-wave-57 refill, not part of the wave.** Filed 2026-12-15T02:37:36Z (tier D), 100 s after the hub window end and 371 s after the land train end. It is excluded from the n=25 cohort. The brief's probe (claimed17/todo23/blocked15, doubles and zero-open lists in §Method) and the blocked15/14-seat HELP originals are cited, not edited.

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-57c read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two stages: land squashes, then the hub window, with the leg bracket between. Search the git log at least 4 min before the brief window, take the contiguous first-parent chain whose seats match the brief, and label the brief window hub-clock when no commit sits in it.** Deciding numbers: wave-57 land 02:29:14-02:31:25Z (n=25, 131 s) -> verdict 02:33:53-02:35:56Z (n=25, 123 s), leg [148,402] s with lower 148 s inside the waves 46/47/49/51/52 band [128,152] s and width 254 s exactly the two spans (measured 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **When the hub span exceeds 120 s, quote the verdict cluster as n + span + span/(n-1) and state the cluster count as NIC (1-or-2, at most one split); only a span <=120 s proves one cluster from the window alone.** Deciding numbers: wave-57 hub span 123 s over 24 gaps — a sole 121-123 s gap is not excluded, two are arithmetically impossible; every prior priced hub span was <=52 s, so this is the first wave where the old inference is unavailable (per-row hub seconds NIC, `burst/supervisor.py:102-106`). | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Never infer seat synchrony from a tight cluster; report the filed spread and the cohort composition (subject fill labels) beside both spans.** Deciding numbers: filed spread 11637 s across 8 cohorts (fill25-cycle470 legs 4641-4722 s, fill8-cycle475 legs 1429-1446 s, singles to 13055 s) vs land span 131 s (88.8x) and hub span 123 s (94.6x) (tier D/M, 2026-12-14/15). | 5 | 4 | 4 | 5 | **4.55** |
| 4 | **Quote the land cadence as median beside mean/condensation, with a leave-one-gap-out line whenever max/median is large.** Deciding numbers: wave-57 median gap 3.0 s unchanged by the 40 s head gap, while condensation falls 5.458 -> 3.957 s/commit and CV 1.395 -> 0.639 without it; the preceding n=25 cluster ran flat (median 2.0 s, max 4 s, 2.208 s/commit). | 4 | 5 | 4 | 5 | **4.40** |
| 5 | **Check carrier-tip readability by both methods (rev-parse and for-each-ref) before any synchrony claim; report 0/N as NIC.** Deciding numbers: wave-57 tips 0/25 by both methods (agreeing), vs wave-49's method split 10/13 vs 0/13 (2026-12-15) — the method named is part of the number. | 5 | 3 | 4 | 5 | **4.30** |
| 6 (REJECTED) | **Read the brief's landing window as git commit times, or read an empty git window as an absent land stage.** Refuted: 0 commits in 02:33:53-02:35:56Z and 0 in the leg window, while the 25 seat-matched squashes sit 148-402 s earlier; the empty window is the posting leg (exam class 4). | 1 | 5 | 5 | 2 | **2.95** |
| 7 (REJECTED) | **Publish per-row hub gaps/pairing, claim one hub cluster from a >120 s span, or claim a condensation floor/trend from mixed-n waves.** Refuted: per-row hub seconds NIC (only the [148,402] s bracket is exact, and the hub count is 1-or-2); wave-57's records (5.125 s/verdict hub, 5.458 s/commit land mean) reverse within hours against wave-51 (2.125) and the preceding cluster (2.208) at the same n=25, driven by spans and one 40 s gap — no floor, plateau or trend survives. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1. It is the only rule that reads both measurable stages and prices the leg between them, and it keeps the brief's window on the clock the commits prove. Rules 2-5 are its reporting companions; rule 2 is the new obligation wave-57 adds, because its 123 s hub span is the first that arithmetic alone cannot turn into a cluster count. Measurable check for a follow-up row: on the next wave, search `git log --first-parent HEAD` from 5 min before the brief window to 2 min after, form land clusters at the 120 s rule from the contiguous tip chain, and re-check (a) the leg lower bound against the [128,152] s band priced on waves 46/47/49/51/52/57, tested per stage (land cluster count from gaps; hub count only if span <=120 s), (b) carrier tips by both methods, and (c) condensation only at fixed n with the leave-one-gap-out line, before claiming a floor or a trend; if a wave shows a leg lower bound outside [120,160] s or a hub span >120 s with per-row seconds later readable, re-price rules 1-2.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max hub gap, hub CV, hub order and the hub cluster count are unscanned; only n, span, derived cadence and the arithmetic bound "1-or-2 clusters, at most one split" are stated (123 s span, 24 gaps).
- **Per-row land↔verdict pairing is NIC.** The [148,402] s leg is an exact bracket for any pairing, not per-row values; the hub order inside the window (the ordering siblings' allocation, git38 wave57) is not priced here.
- **Carrier tips are 0/25 by both methods.** No `burst/<rowid>` or `origin/burst/<rowid>` ref verifies or enumerates for any wave-57 row in this clone; tip spread and tip->land/tip->verdict legs are unscanned in full, so seat synchrony on the arrival clock is NIC (F3 rests on the filed/cohort clocks, which are readable).
- **Cohort reconstruction is by seat-match on the first-parent chain, not a hub join.** "Squash commits naming the brief's 25 seats (git3 twice), contiguous on first-parent HEAD" reconstructs the train; the brief does not pair rows to commits. Exactly one squash per brief row was found (25/25) and `--all` in the window holds no other commit, so no selection inference was needed beyond the seat match — but a wave-57 row landed without a squash here would be invisible, and none was found. The `a`/`b`/`c` reads (git17/git31/git37) share this same reconstructed train; no seat partition among them is documented in the brief, so none is priced.
- **Brief-window clock relabelling.** The brief words 02:33:53-02:35:56Z as a git landing; tier M proves no commit there. This file reads it as the hub window (waves 49/52 precedent). If the hub later re-stamps that window as a git-side time, the leg bracket [148,402] s and F6 must be re-priced; no other number depends on the label.
- **Filed->land legs are tier D upper bounds on cycle time.** Row-id decode gives filing time, not claim time; claim instants are NIC. The median 4656 s is a filing->squash leg, not a claimed->landed leg. Cohort labels are read from commit subjects (tier M); a mislabelled subject would move a row between cohort rows without changing any span.
- **One wave, one day.** n=25 rows / 24 land gaps on 2026-12-15. Cross-wave condensation comparisons mix n=4..25 except where fixed-n (wave-51 train and the preceding cluster, both n=25 on the land clock; wave-51's hub denominator is flagged 25-brief-counted / 23-subset). Leave-one-out figures are sensitivity arithmetic on this wave's gaps, not a cadence model.
- **Inter-batch edges are land-clock only.** The preceding cluster (02:14:38Z, n=25) has no hub window relayed in this clone, so the adjacent hub-clock rhythm edge into wave-57 is unscanned; wave-55's hub edge is two batches back and its end second is a flagged parse (`studies/git23-verdict-wave55-ordering-1214.md:122-125`, 2026-12-15). Land-start edges (953 s, 876 s) compare land clocks only.
- **Siblings cited gap-only, not duplicated.** Per the brief allocation (tier B, 2026-12-15): git17 (verdict cluster timing wave57, first read) and git31 (wave57b, second read) own the `a`/`b` reads of this batch; git10, git18, git33, git36, git38, git41, git44, git48 own their facets at fill11 cycle478. All are in flight/absent from this clone (0 `*wave57*` files measured 2026-12-15); this file owns only the third-read cluster-timing pricing, including the >120 s hub-span bound none of the earlier waves needed. The blocked15/14 seats are cited, not edited.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150237360966dd` (SL-GOAL fill11 cycle478, allocation git37 verdict-cluster-timing-wave57c): 25 rows landed at 2026-12-15T02:33:53-02:35:56Z, seats git2,git3x2,12,14,15,16,17,18,21,22,23,25,26,28,29,30,31,33,36,37,38,41,44,48, proofs PASS; probe claimed17/todo23/blocked15; doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git10,17,18,31,33,36,37,38,41,44,48; blocked15/14-seat HELP originals cited not edited; scoped landed >=2008 (25 new since 02:28:21Z); sibling allocations git17/git31 wave57/wave57b listed | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs, probe, sibling allocations |
| S2 | `git log --first-parent HEAD` at HEAD `59f18ce` (2026-12-15T02:39:30Z), measured 2026-12-15: 25 contiguous land squashes 02:29:14Z (`2655318` git3) - 02:31:25Z (`64c3f6b` git25), author==committer 25/25, row id in subject 25/25; previous first-parent `ce798d3` 02:15:31Z (823 s before), next `59f18ce` 02:39:30Z (485 s after); preceding cluster 02:14:38-02:15:31Z n=25 span 53 s median 2.0 max 4 (recomputed); wave-55 train 01:58:45-01:59:00Z n=8 span 15 s (recomputed) | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, median, CV, condensation, rhythm land edges, cohort labels |
| S3 | `git rev-list --all --count` measured 2026-12-15: land window 02:29:14-31:25Z = 25; broader 02:28-02:32Z = 25; leg window 02:31:26-33:52Z = 0; hub window 02:33:53-35:56Z = 0; after hub 02:35:57-39:29Z = 0 | 2026-12-15 | tool (git measurement) | Two-stage separation, no excluded refs, empty intervals |
| S4 | Carrier tips measured 2026-12-15: `git rev-parse --verify burst/<rowid>` and `origin/burst/<rowid>` fail 25/25 and `git for-each-ref` over both namespaces returns none 25/25 | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/25 by both methods; synchrony NIC |
| S5 | Row-id decodes (tier D, YYMMDDHHMMSS UTC), measured 2026-12-15: landed rows filed 2026-12-14T22:53:26Z (git3 #2) to 2026-12-15T02:07:23Z (git30); this row filed 2026-12-15T02:37:36Z | 2026-12-15 | tool (decode) | Filing spread 11637 s, filed->land legs, cohort leg ranges, own-row exclusion |
| S6 | `studies/git37-verdict-cluster-timing-wave52-1214.md:23,31,34,71-75,94-101,109-112,118-126` (own-seat prior: wave-52 leg [128,163] s, waves 46/47/49/51 leg band [128,152] s lower bounds, hub series waves 28/30/39/46/47/49/51/52, land series waves 44/49/51/52, rhythm 886-900 s), 2026-12-15 | 2026-12-15 | method | Two-cluster read, leg/cadence/rhythm comparators, brief-window relabelling precedent |
| S7 | `studies/git23-verdict-wave55-ordering-1214.md:54,122-125` (wave-55 land 01:58:45-01:59:00Z n=8 span 15 s; hub end-parse flagged, leg [109,150] s conditional), 2026-12-15 | 2026-12-15 | method | Neighbour train stats, flagged-parse leg comparator |
| S8 | `studies/lander-wave-batching-1210.md:100-108` (cluster = maximal run gaps <=120 s; author==committer caveat, converted to UTC), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S9 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`; board keeps `[{'by','at','data':{'note'}}]`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S10 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; `tools/test_study_door.py` absent — `ls tools/` this run shows only the freshness check), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S10 = 10 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; leg bracket and bracket-width arithmetic (width = land span + hub span); rhythm-edge subtraction; compression ratios (11637/131, 11637/123); the hub cluster-count bound (24 gaps summing to 123 s admit at most one gap >120 s); leave-one-gap-out recomputation; stdlib `datetime`/`statistics` recomputation this run.

## CHECK

Brief CHECK: `test -f studies/git37-verdict-cluster-timing-wave57c-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-verdict-cluster-timing-wave57c-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git37-verdict-cluster-timing-wave57c-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git37-verdict-cluster-timing-wave57c-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git37-verdict-cluster-timing-wave57c-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
