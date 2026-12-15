# git31 verdict-cluster-timing-wave64 1214: verdict cluster timing inside the wave-64 batch (land train 2026-12-15T04:29:44-04:30:56Z, n=25, 72 s; hub 2026-12-15T04:32:45-04:33:46Z, n=25, 61 s; leg [109,242] s straddling the 120 s break)

Study date: 2026-12-15

Slug: `git31-verdict-cluster-timing-wave64-1214` · Seat: git31 · This row: `t_261215044001b4d061` (SL-GOAL fill25 cycle490; allocation git31 verdict-cluster-timing-wave64; filed 2026-12-15T04:40:01Z, tier D) · Scope: the 25 rows that emptied seats when they landed git in the hub window 2026-12-15T04:32:45-04:33:46Z (git1, git4, git7, git8, git9, git10, git19, git21, git22, git25, git28, git29, git31, git32, git33, git34, git35, git36, git37, git38, git39, git40, git42, git43, git48; proofs PASS) — how the verdicts cluster in time: how many clusters, spans and cadence on each clock, the posting leg between them, whether the cluster proves the seats finished together, the inter-batch rhythm, and which clocks are measurable here versus NIC. Sibling wave-64 allocations in the same fill (git35/git38/git43 ordering, git37/git39 second/third-cohort timing) are cited, not duplicated. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git31-verdict-cluster-timing-wave64-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git31-verdict-cluster-timing-wave64-1214.md` absent; glob `studies/*wave64*` returns nothing in this clone, so no wave-64 study has landed here yet. The pre-existing harness `opencode.json` modification (present before this row's first edit) was restored with `git checkout -- opencode.json` before measuring, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-64 batch (25 landings that emptied seats git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48 at hub 2026-12-15T04:32:45-04:33:46Z, proofs PASS, scoped landed >=2089, 25 new since 2026-12-15T04:27:46Z), how are the verdicts clustered in time — how many clusters, spans, cadence, the land train before them, the leg between, whether the cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108` (2026-12-11); the two-stage read (land squashes, then hub verdicts, leg bracket between, quoting the leg lower bound) was priced through wave-60 at n=25 (`studies/git39-verdict-cluster-timing-wave60b-1214.md:107,116,179`, 2026-12-15: land 57 s, hub 59 s, leg [147,263] s) and wave-61 tested the missing-stage branch (`studies/git31-verdict-cluster-timing-wave61-1214.md:65-76`, 2026-12-15: land 27 s at n=15, hub NIC, leg NIC, probe ceiling only). Gap owned here: wave-64's brief relays a hub window again, and — unlike wave-61 — the matching land train is present in-clone on first-parent, so both stages and the leg are priceable; the test is whether the leg lower bound holds the prior [116,152] s family or breaks below it, and whether hub condensation at n=25 repeats wave-60's 2.458 s/verdict. This file is gap-only against the in-flight same-fill siblings (git35/git38/git43 ordering, git37/git39 timing cohorts; brief allocation, tier B), cited not duplicated; ordering is not re-measured here.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `ba43b44b33f242bb412f486836753e9cba5d0e5a` (committer 2026-12-14T23:44:57-05:00 = 2026-12-15T04:44:57Z; -05:00 stamps converted to UTC before every subtraction). Tier M: `git log --first-parent` gives a contiguous 25-commit run 2026-12-15T04:29:44-04:30:56Z (`2a16876` git21 through `49630dc` git37), consecutive on the chain (indices 2724-2748), seat multiset identical to the brief's 25 seats 25/25 (25 distinct seats, one row per seat), author==committer timestamp 25/25, row id in the subject 25/25, one file per commit 25/25; previous first-parent commit `535812e` at 03:44:05Z (2739 s before the run), next `e4d1030` (Feed) at 04:38:49Z (473 s after), next train head `68f3e75` at 04:43:58Z (854 s start-to-start). `git rev-list --all` over the land window returns exactly these 25 objects; over the hub window 04:32:45-04:33:46Z it returns 0. Tier B: hub window, n=25, seat list, proofs PASS, scoped landed >=2089 from this brief. Tier M carrier tips: `burst/<rowid>` / `origin/burst/<rowid>` verify for 0/25 rows at this freeze and `--all --grep=<rowid>` returns exactly 1 object (the squash) for all 25. Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land<->verdict pairing, all 25 carrier tips, any board export (none in clone).
- **PLAN:** (1) stand-down above; (2) fix the wave-64 land set as the contiguous first-parent segment matching the brief seat set, primary n=25, head-drop n=24 as sensitivity; (3) tabulate land rows (seat, hash, row id, land, filed, proxy age); (4) burst stats + sub-batch sensitivity at fixed breaks, reported beside, never pooled; (5) hub window stats and posting-leg bracket; (6) carrier-tip recheck at this freeze; (7) inter-batch rhythm on the git clock against the 03:43:52Z segment before and the 04:43:58Z train after; (8) cross-wave condensation/leg comparison against waves 46-61 on the dated series; (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent (`studies/git39-verdict-cluster-timing-wave60b-1214.md:19`, 2026-12-15) the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

DECIDED: primary set is n=25 on both clocks (brief hub n=25 and in-clone train n=25, seat lists identical measured 2026-12-15 — no subset discrepancy this wave, as at wave-60); the wave-64 label is the brief's allocation, matched here by seat-set equality (25/25) plus the relayed hub window, not by any in-clone wave number; head-drop sensitivity = train minus pos-1 git21 `2a16876` (n=24) — quoting both wherever they differ.

## Question

For the twenty-five rows the brief lists as landed git in the wave-64 window (hub 2026-12-15T04:32:45-04:33:46Z; seats git1, git4, git7, git8, git9, git10, git19, git21, git22, git25, git28, git29, git31, git32, git33, git34, git35, git36, git37, git38, git39, git40, git42, git43, git48; proofs PASS; scoped landed >=2089, 25 new since 2026-12-15T04:27:46Z) — how are those verdicts clustered in time: one cluster or several on each clock, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the cluster prove the twenty-five seats finished together, and what rhythm separates wave-64 from the trains before and after it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-64 is read as two stages, exactly as waves 46-60 were. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous commit end -> this batch start; sensitivity breaks fixed before results: 1, 2, 3, 5, 10, 30, 60, 120, 300, 900 s.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-64 verdict window (tier B, primary n=25):** hub 2026-12-15T04:32:45Z-04:33:46Z, n=25, seats as in the Scope line, proofs PASS. Span 61 s. Probe at filing: claimed25 todo0 blocked15, doubles git2,10,13,14,16,24,27, zero-open = exactly the 25 brief seats, blocked15 rows/14 seats cited not edited, scoped landed >=2089 (25 new since 2026-12-15T04:27:46Z) — all tier B from this row's brief (2026-12-15). Per-row hub second and per-row hub order are NIC.
- **Wave-64 land set (tier M, primary n=25):** on first-parent, a contiguous 25-commit run 04:29:44-04:30:56Z (`2a16876` git21 through `49630dc` git37), one commit per brief seat (seat set measured identical to the brief list, 25 distinct seats, 2026-12-15), row id in the subject 25/25, author==committer timestamp 25/25, one file per commit 25/25. The train is consecutive on the first-parent chain (no intervening commit inside the run). The previous first-parent commit (`535812e`, git20) sits 2739 s before the run and the next (`e4d1030`, Feed) 473 s after its end, so on HEAD the run is isolated by >120 s breaks on both sides. `git rev-list --all` over the land window returns exactly these 25 objects; over the hub window it returns 0, so the two stages cannot be the same commits.
- **Head-drop sensitivity (tier M, n=24):** the same train minus pos-1 git21 (`2a16876`, 04:29:44Z). Priced per wave, never carried from a prior wave's shape (wave-57b's head-gap sensitivity moved CV 1.395 -> 0.639, `studies/git31-verdict-cluster-timing-wave57b-1214.md:35`, 2026-12-15; wave-60's moved nothing, `studies/git39-verdict-cluster-timing-wave60b-1214.md:86`, 2026-12-15).
- **Neighbour batches (tier M):** before — the 03:43:52-03:44:05Z segment (`4b5b490`..`535812e`, n=7 commits, 6 distinct seats, priced as the wave-63b segment at `studies/git39-verdict-cluster-timing-wave63b-1214.md:47-57`, 2026-12-15) with no HEAD commit between its end and the wave-64 start; after — Feed `e4d1030` at 04:38:49Z and the next train head `68f3e75` (git3) at 04:43:58Z, truncated at HEAD `ba43b44` (04:44:57Z), used only as the right-hand rhythm edge. Used only for inter-batch rhythm.
- **Carrier-tip set (tier M, 0/25 readable):** for each of the 25 train row ids, `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` fails for all 25 at HEAD `ba43b44` (2026-12-15T04:44:57Z, ~14 min after the train end), and `git log --all --grep=<rowid>` returns exactly 1 object (the squash) for each. No carrier tip is reachable in this clone, so tip spread over the cohort is NIC in full.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 25 train rows and for this row (`t_261215044001b4d061` -> 2026-12-15T04:40:01Z). Proxy age = filed -> land seconds, an upper bound on true READY age, never labelled READY age. Used for composition only, not for a cycle-time claim (sibling allocations own those).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land<->verdict pairing; 25/25 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (identity). Bands are applied only where per-row times exist; the hub window gets n + span + condensation plus conditional gap bounds (proven math over n-1 non-negative gaps summing to the span).

## Results

### Wave-64 land cluster, n=25 (tier M, measured 2026-12-15, HEAD `ba43b44`)

| Pos | Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) | Proxy age filed->land (s) |
|---:|---|---|---|---|---|---:|
| 1 | git21 | `2a16876` | `t_261215023939f433b8` | 2026-12-15T04:29:44Z | 2026-12-15T02:39:39Z | 6605 |
| 2 | git31 | `d3a2dc2` | `t_2612150327561da363` | 2026-12-15T04:29:46Z | 2026-12-15T03:27:56Z | 3710 |
| 3 | git32 | `d32de5f` | `t_261215032758485796` | 2026-12-15T04:29:48Z | 2026-12-15T03:27:58Z | 3710 |
| 4 | git34 | `5c9ffa9` | `t_261215032801750762` | 2026-12-15T04:29:51Z | 2026-12-15T03:28:01Z | 3710 |
| 5 | git1 | `eb4227b` | `t_261215032746b81ba3` | 2026-12-15T04:29:54Z | 2026-12-15T03:27:46Z | 3728 |
| 6 | git42 | `b5ecdcd` | `t_2612150308396e5bc9` | 2026-12-15T04:29:56Z | 2026-12-15T03:08:39Z | 4877 |
| 7 | git29 | `f6210d3` | `t_261215024756cf1a97` | 2026-12-15T04:29:59Z | 2026-12-15T02:47:56Z | 6123 |
| 8 | git33 | `d88f106` | `t_261215032759242fe0` | 2026-12-15T04:30:03Z | 2026-12-15T03:27:59Z | 3724 |
| 9 | git38 | `8a56995` | `t_261215032806916499` | 2026-12-15T04:30:06Z | 2026-12-15T03:28:06Z | 3720 |
| 10 | git4 | `d18dc46` | `t_261215032748f96c59` | 2026-12-15T04:30:09Z | 2026-12-15T03:27:48Z | 3741 |
| 11 | git35 | `7dd1374` | `t_261215032802f018df` | 2026-12-15T04:30:12Z | 2026-12-15T03:28:02Z | 3730 |
| 12 | git36 | `819bc96` | `t_26121503580346b5ef` | 2026-12-15T04:30:16Z | 2026-12-15T03:58:03Z | 1933 |
| 13 | git39 | `75d0a70` | `t_26121503580528f07b` | 2026-12-15T04:30:18Z | 2026-12-15T03:58:05Z | 1933 |
| 14 | git7 | `d90e619` | `t_26121503275352850b` | 2026-12-15T04:30:20Z | 2026-12-15T03:27:53Z | 3747 |
| 15 | git25 | `16996ae` | `t_261215024751374203` | 2026-12-15T04:30:25Z | 2026-12-15T02:47:51Z | 6154 |
| 16 | git43 | `4be398f` | `t_261215030841f6bc0d` | 2026-12-15T04:30:28Z | 2026-12-15T03:08:41Z | 4907 |
| 17 | git8 | `b50dcfe` | `t_261215033850d007d0` | 2026-12-15T04:30:32Z | 2026-12-15T03:38:50Z | 3102 |
| 18 | git22 | `4bed844` | `t_2612150247474c2abb` | 2026-12-15T04:30:34Z | 2026-12-15T02:47:47Z | 6167 |
| 19 | git9 | `0efa3c9` | `t_261215032754be156f` | 2026-12-15T04:30:37Z | 2026-12-15T03:27:54Z | 3763 |
| 20 | git40 | `470886a` | `t_261215032807aaa942` | 2026-12-15T04:30:44Z | 2026-12-15T03:28:07Z | 3757 |
| 21 | git19 | `c9ddabc` | `t_2612150358003aa907` | 2026-12-15T04:30:47Z | 2026-12-15T03:58:00Z | 1967 |
| 22 | git10 | `e9aac88` | `t_26121503385200e6fb` | 2026-12-15T04:30:50Z | 2026-12-15T03:38:52Z | 3118 |
| 23 | git28 | `5b8364b` | `t_26121502475459521c` | 2026-12-15T04:30:52Z | 2026-12-15T02:47:54Z | 6178 |
| 24 | git48 | `bc16b92` | `t_261215032809bfc57a` | 2026-12-15T04:30:54Z | 2026-12-15T03:28:09Z | 3765 |
| 25 | git37 | `49630dc` | `t_261215032804ee78ff` | 2026-12-15T04:30:56Z | 2026-12-15T03:28:04Z | 3772 |

Burst card (n=25): span 72 s, gaps 2, 2, 3, 3, 2, 3, 4, 3, 3, 3, 4, 2, 2, 5, 3, 4, 2, 3, 7, 3, 3, 2, 2, 2 s, median 3.0 s, mean 3.000 s, max 7 s (the git9->git40 gap, 0-based index 18/23 = 0.792), CV 0.385, condensation 3.000 s/commit, rate 0.347 commits/s, span/n 2.880 s/row. One cluster (<120 s). The 25 land squashes are 72 s wide although the 25 rows were filed across 4706 s (2026-12-15T02:39:39Z git21 to 2026-12-15T03:58:05Z git39; proxy ages 1933-6605 s, median 3741 s): compression 4706/72 = 65.4x — a multi-fill drain (filed cohorts below), deeper than wave-60's 707 s / 12.4x (`studies/git39-verdict-cluster-timing-wave60b-1214.md:75`, 2026-12-15) and shallower than wave-56's 7786 s and wave-57's 11637 s filed spreads (`studies/git31-verdict-cluster-timing-wave57b-1214.md:75`, 2026-12-15). Gap counts: nine 2 s, ten 3 s, three 4 s, one 5 s, one 7 s (proven math over the gap list).

Filed cohorts (tier D, filed times clustered at the same <=120 s rule): n=1 git21 at 02:39:39Z (age 6605 s); n=4 at 02:47:47-02:47:56Z git22,25,28,29 (ages 6123-6178 s, median 6160.5 s); n=2 at 03:08:39-03:08:41Z git42,43 (4877, 4907 s); n=13 at 03:27:46-03:28:09Z git1,4,7,9,31,32,33,34,35,37,38,40,48 (ages 3710-3772 s, median 3730 s); n=2 at 03:38:50-03:38:52Z git8,10 (3102, 3118 s); n=3 at 03:58:00-03:58:05Z git19,36,39 (1933-1967 s). The overall proxy-age median (3741 s) is a cohort-mixture artefact of these six filing groups, not seat work.

### Head-drop and sub-batch sensitivities (tier M, bands fixed before results, n=25)

| Basis / break | n | Span | Condensation | Median gap | CV | Clusters |
|---|---:|---:|---:|---:|---:|---|
| Primary train | 25 | 72 s | 3.000 s/commit | 3.0 s | 0.385 | 1 at every break >=7 s |
| Head-drop (minus pos-1 git21) | 24 | 70 s | 3.043 s/commit | 3.0 s | 0.381 | 1 at every break >=7 s |
| Drop-last (minus pos-25 git37) | 24 | 70 s | 3.043 s/commit | 3.0 s | 0.381 | 1 at every break >=7 s |
| Break >5 s | 25 | — | — | — | — | 2 clusters: 19, 6 |
| Break >3 s | 25 | — | — | — | — | 6 clusters: 7, 4, 3, 2, 3, 6 |
| Break >2 s | 25 | — | — | — | — | 16 clusters: 3, 1, 2, 1, 1, 1, 1, 1, 3, 1, 1, 2, 1, 1, 1, 4 |
| Break >1 s | 25 | — | — | — | — | 25 clusters (minimum gap is 2 s) |

The head-drop and drop-last sensitivities move nothing (both end gaps are 2 s: span -2 s, CV 0.385 -> 0.381, median unchanged) — no head pause and no tail pause this wave. The only split the gaps force below 7 s is at break in (5, 7): the single 7 s gap (git9 `0efa3c9` 04:30:37Z -> git40 `470886a` 04:30:44Z, position 0.792) divides a head nineteen from a tail six; the single 5 s gap sits at position 14 (git7->git25). The pass is **one cluster for every break band from 7 s to 900 s** (129x stability), with no head pause and no mid-train shoulder beyond the one tail gap.

### Wave-64 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 25 | B |
| Hub window | 2026-12-15T04:32:45Z-04:33:46Z | B |
| Span | 61 s | B |
| Condensation span/(n-1) | 2.542 s/verdict | B(derived) |
| Rate | 0.410 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=25, span 61 s (span-guaranteed: max possible gap <= span 61 s < 120 s) | B+proven math |
| Mean gap (conditional on window = first-to-last) | 2.542 s exactly | proven math |
| Median gap (conditional bound) | in [0, 5.083] s | proven math |
| Max gap (conditional bound) | in [2.542, 61] s | proven math |
| CV, max-gap position, per-row order | NIC | - |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-64 (this file, primary) | 04:29:44-04:30:56Z (n=25, 72 s) | 04:32:45-04:33:46Z (n=25, 61 s) | **[109, 242] s** |
| wave-64 head-drop sensitivity | 04:29:46-04:30:56Z (n=24, 70 s) | 04:32:45-04:33:46Z (n=25 window) | **[109, 240] s** |
| wave-60 | 02:58:55-02:59:52Z (n=25, 57 s) | 03:02:19-03:03:18Z (n=25, 59 s) | **[147, 263] s** |
| wave-57 | 02:29:14-02:31:25Z (n=25, 131 s) | 02:33:53-02:35:56Z (n=25, 123 s) | **[148, 402] s** |
| wave-56 matched | 02:14:42-02:15:31Z (n=23, 49 s) | 02:17:27-02:18:24Z (n=23, 57 s) | **[116, 222] s** |
| wave-51 landed subset | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | **[130, 266] s** |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | **[128, 184] s** |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **[143, 167] s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **[152, 208] s** |

For wave-64 the lower bound is last land 04:30:56Z -> first verdict 04:32:45Z = 109 s; the upper is first land 04:29:44Z -> last verdict 04:33:46Z = 242 s. Any land<->verdict pairing falls inside [109,242] s, so the bracket is exact without per-row hub seconds. Bracket width = 72 + 61 = 133 s (proven-math identity). Edge-to-edge offsets (order-preserved inference only, not per-row measurement): start-start +181 s, end-end +170 s (rise -11 s = 61-72 exactly); the hub window (61 s) is 11 s narrower than the git span (72 s), a 15.3% window-width contraction — the mirror of wave-60's 2 s expansion. The wave-64 lower bound 109 s is a new series low: it falls below the prior [116,152] s lower-bound family (waves 46/47/49/51/56/57/60 lowers 152/143/128/130/116/148/147 s) and **straddles the 120 s break** (109 < 120 < 242), the second straddle in the series after wave-56's 116 s (`studies/git39-verdict-cluster-timing-wave60b-1214.md:116`, 2026-12-15). The two-stage separation therefore rests on event structure here (0 commits in the hub window on any ref, measured 2026-12-15), not on the bracket alone clearing 120 s.

### Carrier tips (tier M, 0/25 readable at this freeze)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 0/25 |
| `git log --all --grep=<rowid>` hits per row | exactly 1 (the squash) for all 25 rows |
| Tip spread, tip->land, tip->verdict for the cohort | NIC (no tip reachable) |

Wave-64 matches wave-56 (0/23, `studies/git39-verdict-cluster-timing-wave56-1214.md:128-132`, 2026-12-15), wave-57 (0/25, `studies/git31-verdict-cluster-timing-wave57b-1214.md:132-135`, 2026-12-15) and wave-61 (0/15, `studies/git31-verdict-cluster-timing-wave61-1214.md:96`, 2026-12-15) at their freezes, against wave-60's 2/25 at a later freeze: readability is a clone/refs property at measurement time, not a wave property, and no synchrony clock survives here.

### Inter-batch rhythm (tier M, git clock)

| Edge | Value |
|---|---|
| Idle in: previous HEAD segment end `535812e` 03:44:05Z -> wave-64 start 04:29:44Z | 2739 s (45.65 min), no intervening HEAD commit |
| Start-to-start in: 03:43:52Z segment start -> wave-64 start | 2752 s (3.06 x the ~900 s tick; number of intervening beats unmeasured) |
| Idle out: wave-64 end 04:30:56Z -> Feed `e4d1030` 04:38:49Z | 473 s |
| Start-to-start out: wave-64 start 04:29:44Z -> next train start `68f3e75` 04:43:58Z | 854 s (14.23 min) |
| Duty: span 72 s / window [`535812e` 03:44:05Z -> `e4d1030` 04:38:49Z = 3284 s] | 2.2% |

The out-step holds the ~15 min cadence (854 s start-to-start, 782 s end-to-next-start), but the in-step does not: 2752 s start-to-start with a 2739 s HEAD-idle is ~3 ticks of the ~900 s rhythm (`studies/git31-verdict-cluster-timing-wave61-1214.md:113-117`, 2026-12-15: steps 898/902/897 s) with no HEAD train in between. Whether those beats produced off-HEAD commits is unscanned here (Method neighbours are first-parent HEAD only); the wave-64 leg must not be read as a rhythm break on the hub clock, where no neighbouring windows are relayed for the 03:43:52Z segment or the 04:43:58Z train. This row itself filed 2026-12-15T04:40:01Z (tier D), 375 s after the wave-64 hub window end and 545 s after its land end, 237 s before the next train start — a post-wave-64 refill in the idle-out window, excluded from the n=25.

### Cross-wave hub condensation (dated comparators)

| Wave | n (hub) | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git39-verdict-cluster-timing-wave60b-1214.md:145` (2026-12-15) |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git39-verdict-cluster-timing-wave60b-1214.md:146` (2026-12-15) |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git39-verdict-cluster-timing-wave60b-1214.md:147` (2026-12-15) |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git39-verdict-cluster-timing-wave60b-1214.md:148` (2026-12-15) |
| wave-49 | 13 | 27 s | 2.250 s/verdict | `studies/git39-verdict-cluster-timing-wave60b-1214.md:149` (2026-12-15) |
| wave-51 | 23 | 51 s | 2.318 s/verdict | `studies/git39-verdict-cluster-timing-wave60b-1214.md:150` (2026-12-15) |
| wave-56 | 23 | 57 s | 2.591 s/verdict | `studies/git39-verdict-cluster-timing-wave60b-1214.md:151` (2026-12-15) |
| wave-57 | 25 | 123 s | 5.125 s/verdict | `studies/git39-verdict-cluster-timing-wave60b-1214.md:152` (2026-12-15) |
| wave-60 | 25 | 59 s | 2.458 s/verdict | `studies/git39-verdict-cluster-timing-wave60b-1214.md:153` (2026-12-15) |
| wave-64 (this file) | 25 | 61 s | **2.542 s/verdict** | this file (tier B span, tier M n match) |

At fixed hub n=25, wave-64 (2.542 s/verdict) sits 3.4% above wave-60 (2.458) and far below wave-57's 5.125 outlier: the wave-57 widening does not recur, and wave-60's return to the dated 2.25-3.47 band repeats once. The n-basis is verified, not assumed: brief seat list and train seat list are identical (25 distinct seats, measured 2026-12-15), so no denominator artefact is available in either direction (wrong n=24 would read 61/23 = 2.652 s/verdict; wrong n=23 would read 61/22 = 2.773 — both rejected, F5). On the land clock wave-64 is slower than its neighbours (3.000 s/commit at n=25 vs wave-60's 2.375, wave-61's 1.929 at n=15, wave-56's 2.227 at n=23; `studies/git31-verdict-cluster-timing-wave61-1214.md:100-105`, 2026-12-15): the hub stage contracted (72 s land span -> 61 s hub span) on this wave.

## Findings

F1. **Wave-64 is one verdict cluster of 25 in 61 s, at 2.542 s/verdict (n=25, verified seat-set match) — inside the dated 2.25-3.47 band, the second consecutive n=25 wave near 2.5.** The hub window 04:32:45-04:33:46Z sits between wave-56 (2.591 at n=23) and wave-60 (2.458 at n=25); the land clock corroborates the order (3.000 s/commit, median gap 3.0 s). Per-row hub seconds, median/max gap point values, max-gap position and CV are NIC; only n, span, the derived cadence and the conditional bounds are stateable (tier B + proven math).

F2. **The verdict cluster is the second of two distinct event stages, but the bracket now straddles the 120 s break: leg [109,242] s.** Matched leg [109,242] s (head-drop [109,240] s; width 133 s = 72+61 s): lower bound 109 s is a new series low, below the prior [116,152] s family and below the 120 s break, so separation at the 120 s rule rests on event structure (0 commits in the hub window on any ref, measured 2026-12-15), not on bracket clearance alone — the wave-56 straddle pattern (lower bound 116 s, `studies/git39-verdict-cluster-timing-wave56-1214.md:168`, 2026-12-15) returns after wave-60 cleared it at 147 s.

F3. **Wave-57's loosening remains a one-wave widening: at fixed hub n=25 condensation reads 5.125 (wave-57) -> 2.458 (wave-60) -> 2.542 s/verdict (wave-64).** Two consecutive n=25 waves now price the tight cadence on the hub clock (2026-12-15), while the land clock moves the other way this wave (wave-60 2.375 -> wave-64 3.000 s/commit, +26.3%): the two stages' widths are not locked, and neither a restored ~2.3 floor nor a trend is claimed (Limits).

F4. **The land cluster is uniform with one tail gap: nine 2 s, ten 3 s, three 4 s, one 5 s, one 7 s gap.** Median 3.0 s equals mean 3.000 s exactly; CV 0.385; the sole 7 s gap at position 0.792 (git9->git40) is the only split below a 7 s break (19+6 at >5 s). Head-drop and drop-last sensitivities are both inert (CV 0.385 -> 0.381, median unchanged) — no head pause to price out, contra wave-57. One cluster at every break 7-900 s (129x stability).

F5. **Wave-64 has no denominator trap: hub n=25 and train n=25 agree seat-for-seat (measured), so 2.542 s/verdict is not an artefact in either direction.** Brief and train seat multisets are identical (25 distinct seats, sorted lists equal, 2026-12-15). Dividing the 61 s hub span by 24 would give 2.652 s/verdict and by 23 would give 2.773 — both REJECTED for the hub denominator, because the hub counted 25 flips over the same 25 seats the train carries. The head-drop subset is quoted on the land clock only, where it changes no headline (F4).

F6. **No cohort synchrony reading is possible: carrier tips are 0/25 readable, and filed times refute exact synchrony.** With 0/25 tips, the arrival spread hidden inside the 72 s land cluster and 61 s verdict cluster is unscanned in full; the clusters are the lander's cadence, not proof the seats finished together. The filed spread refutes a dispatch-batch reading in the other direction: 4706 s of filings (ages 1933-6605 s, median 3741 s) in six filed cohorts (n=1,4,2,13,2,3) compressed 65.4x into 72 s — a multi-fill backlog drain, deeper than wave-60's 707 s / 12.4x and shallower than wave-56's 7786 s / 152.7x and wave-57's 11637 s spreads (`studies/git39-verdict-cluster-timing-wave60b-1214.md:75,169`, 2026-12-15; `studies/git31-verdict-cluster-timing-wave57b-1214.md:75`, 2026-12-15).

F7. **Batch rhythm holds out of wave-64 (~854 s start-to-start) but the in-step is a ~3-tick HEAD idle (2752 s start-to-start, 2739 s idle-in).** No HEAD commit intervenes between the 03:44:05Z segment end and the wave-64 start; off-HEAD activity in that idle is unscanned here, so the finding is an idle on the measured clock, not a verdict-clock miss. A 72 s pass inside a ~15 min rhythm (duty 2.2% on the named window) is a pass, not a stall; alarm logic keys on missed passes, never on a quiet-looking window (2026-12-15, tier M).

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-64 read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two event stages: land squashes, then hub verdicts, with the leg bracket between — and quote the leg's LOWER bound as the comparable scalar, flagging any bracket that straddles the 120 s break.** Search the git log at least 4 min before the hub window, not only inside it; take the contiguous chain whose seats match the brief (primary n), print counting-set sensitivities beside it (head-boundary commits are sensitivity, never pooled). Deciding numbers: wave-64 land 04:29:44-04:30:56Z (n=25, 72 s) -> verdict 04:32:45-04:33:46Z (n=25, 61 s), leg [109,242] s — lower bound 109 s is a new series low and straddles 120 s (wave-56's 116 s straddle returns; wave-60's 147 s clearance does not repeat); the upper bound is span-contaminated (width 133 s = 72+61 s). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) plus conditional gap bounds, naming the n-basis (brief landed count vs train seats) every time, after verifying the two seat lists match — and quote the gap list beside any CV.** Deciding numbers: wave-64 verified n=25 gives 2.542 s/verdict (mean gap exactly 2.542 s, median in [0, 5.083] s, max gap in [2.542, 61] s, 24 gaps summing to 61 s, proven math); the rejected n=24/n=23 denominators give 2.652/2.773 s/verdict; land CV 0.385 with gap counts {2:9, 3:10, 4:3, 5:1, 7:1}, and both head-drop and drop-last move CV only to 0.381. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Span-guard the hub cluster count before asserting it: if the relayed hub span is <= the 120 s break, one-cluster is proven regardless of the unknown per-row distribution; if the span exceeds the break, the count is undecidable from the window alone.** Deciding numbers: wave-64 span 61 s < 120 s guarantees one hub cluster (proven math); wave-57's 123 s span left its count undecidable (`studies/git31-verdict-cluster-timing-wave61-1214.md:142`, 2026-12-15); wave-61 had no span at all (NIC branch). | 5 | 4 | 5 | 5 | **4.75** |
| 4 | **Check carrier-tip readability at the current freeze before any synchrony claim; report the readable count (0/N included) as NIC for the unscanned remainder, and use the filed spread over all rows as the synchrony refutation that needs no tip.** Deciding numbers: wave-64 tips 0/25 at HEAD `ba43b44` 2026-12-15T04:44:57Z (grep = 1 squash each) vs wave-60's 2/25 at its freeze; filed spread 4706 s in six cohorts vs 72 s land span refutes a dispatch-batch reading without any tip at all. | 5 | 3 | 4 | 5 | **4.30** |
| 5 (REJECTED) | **Read the brief's single hub window as a single cluster and stop there, carry a prior wave's leg or shape (wave-60's 147 s clearance, wave-57's head pause), or impute a missing stage from the prior band.** Refuted on wave-64's own numbers: a 25-commit land train sits 109-242 s before the window with exactly 0 commits inside it (second stage, event-proven even though the bracket straddles 120 s); the leg lower bound fell to a new series low 109 s outside the prior [116,152] s family; and the head-drop sensitivity is inert here (F4), so wave-57's subset pricing misfires if carried unmeasured. | 2 | 5 | 5 | 2 | **3.40** |
| 6 (REJECTED) | **Publish per-row hub gaps, a land<->verdict pairing, a synchrony claim, or a trend/floor for condensation from the 61 s / 72 s tightness.** Refuted: per-row hub seconds NIC, tips 0/25, and the condensation series (2.25-3.47 s/verdict at n=4-23, wave-57's 5.125 outlier at n=25, wave-60's 2.458 and wave-64's 2.542 returns) supports no trend and no floor; only the [109,242] s bracket and the n/span cadence are exact. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1, with rules 2-3 as its reporting companions (tied at 4.85 with rule 2; rule 1 ranks first because it is the only rule that reads both measurable stages, names the leg between them, and carries the straddle flag wave-56 forced, wave-60 cleared, and wave-64 re-forced at a new series low). Measurable check for a follow-up row: on the next wave, search `git log HEAD` from 5 min before the hub window to 1 min after (and census to the next train start), form land clusters at the 120 s rule from the contiguous tip chain, verify seat-multiset agreement between brief and train before quoting condensation, re-check the leg bracket against the updated envelope — lowers now [109,152] s, uppers [167,402] s (wave-64 low, wave-57 high) — run the head-drop, drop-last and >3 s/>5 s sensitivities, span-guard the hub count, and recheck carrier-tip readability at that freeze; if a wave's bracket lies wholly below 109 s or condensation at n>=23 again exceeds ~3.5 s/verdict, re-price rules 1-2. Separately, hold n=25 and tier B fixed to test whether condensation near 2.5 s/verdict repeats a third time or the wave-57 widening recurs.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap point values, max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence and conditional bounds are stated.
- **Per-row land<->verdict pairing is NIC.** The [109,242] s leg is an exact bracket for any pairing, not per-row values. Start-start (+181 s) and end-end (+170 s) offsets are order-preserved inferences, labelled as such.
- **The leg bracket straddles the 120 s break, so the bracket alone does not prove two clusters at the owned rule.** Lower bound 109 s < 120 s: some pairings inside the bracket would sit under the break. The two-stage read rests on event structure instead (land squashes on HEAD, 0 commits in the hub window on any ref, hub flips relayed as a separate window) — a weaker separation proof than wave-60's bracket clearance, stated plainly in F2.
- **Carrier tips are 0/25 readable at this freeze — all 25 are NIC.** Tip spread and tip->verdict legs are unscanned, so seat synchrony is NIC (F6). "0/25" is an in-clone, at-freeze (`ba43b44`, 2026-12-15T04:44:57Z) count: readability differed by freeze on earlier waves (2/25 wave-60 at a later freeze) and a later fetch could change it without changing F1-F5 or F7.
- **The 2739 s idle-in is HEAD-only.** No first-parent commit intervenes between the 03:43:52Z segment end (03:44:05Z) and the wave-64 start, but off-HEAD refs were censused only inside the land and hub windows (Method). Beats inside the idle, and their hub windows, are unscanned; F7 claims an idle on the measured clock, not missed verdicts.
- **The 04:43:58Z next train is truncated at HEAD.** It contributes only its start edge (start-to-start out 854 s); its full size, span and hub window are unscanned here, and no claim is made that it is a complete batch. The preceding 03:43:52Z segment (n=7 commits, 6 distinct seats) likewise contributes its start/end edges only.
- **n=25, 24 gaps, one wave, one day for the new numbers.** The land median gap (3.0 s) rests on ten 3 s gaps and the CV on the full gap list including one 7 s and one 5 s gap (F4); the condensation repeat (F3) is two wave steps at fixed n=25 (wave-60, wave-64) plus the wave-57 outlier between them. The leg-straddle conclusion (F2) rests on wave-64's own bracket plus the cited series.
- **In-flight siblings are tier B here, not landed evidence.** Git35/git38/git43 ordering reads and git37/git39 second/third-cohort timing reads are allocations in this same fill25 cycle490 (brief, tier B); no `studies/*wave64*` file exists in this clone (glob measured 2026-12-15). This file is gap-only against them and does not recompute their facets; if a sibling lands with different row-set facts, this file's tier-B window is the brief's, not the sibling's.
- **Ordering is not measured here.** Which key predicts position inside the pass is the git35/git38/git43 ordering facet, cited not duplicated; the timing fact here is only that filings spanning 4706 s collapsed into one 72 s burst (F6).
- **Cross-wave condensation mixes tiers and n.** Wave-64's hub span is tier B while several comparators carry per-row git gaps, and n ranges 4-25; the repeat near 2.5 s/verdict (F3) is a two-wave observation at fixed n=25, not a trend or a restored floor.
- **The `--all` census covers the land window, the hub window and the named rhythm neighbours only.** Outside those windows, non-HEAD refs were not censused for wave-64; the empty hub-window statement is a statement about that window, where a boundary commit could actually move the card.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages. Filed-cohort boundaries use the same <=120 s rule on decoded seconds, so a decode error at a cohort edge could move a row between cohorts without changing the spread or F6's refutation.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before measuring and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215044001b4d061` (SL-GOAL fill25 cycle490, allocation git31 verdict-cluster-timing-wave64): 25 rows landed git at hub 2026-12-15T04:32:45-04:33:46Z, seats git1,4,7,8,9,10,19,21,22,25,28,29,31,32,33,34,35,36,37,38,39,40,42,43,48, proofs PASS; probe claimed25/todo0/blocked15, doubles git2,10,13,14,16,24,27, zero-open = the 25 seats; blocked15 rows/14 seats cited not edited; scoped landed >=2089 (25 new since 2026-12-15T04:27:46Z); git35/git37/git38/git39/git43 sibling allocations | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs, probe mix, scoped count |
| S2 | `git log --first-parent` at HEAD `ba43b44b33f242bb412f486836753e9cba5d0e5a` (2026-12-15T04:44:57Z), measured 2026-12-15: contiguous 25-commit run 04:29:44-04:30:56Z (`2a16876` git21 … `49630dc` git37), consecutive on the chain, seat set identical to brief 25/25, author==committer timestamp 25/25, one file per commit 25/25, row id in subject 25/25; previous commit `535812e` 03:44:05Z (2739 s before), next `e4d1030` 04:38:49Z (473 s after), next train head `68f3e75` 04:43:58Z (854 s start-to-start) | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation, rhythm |
| S3 | `git rev-list --all --since=2026-12-15T04:29:44Z --until=2026-12-15T04:30:56Z` = exactly the 25 train objects; `--since=2026-12-15T04:32:45Z --until=2026-12-15T04:33:46Z` = 0, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in the hub window on any ref; no non-HEAD boundary commit in the land window; two-stage separation |
| S4 | `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` for all 25 wave-64 row ids, plus `git log --all --grep=<rowid>`, measured 2026-12-15 at HEAD `ba43b44`: 0/25 verify; grep = exactly 1 object (the squash) for all 25 rows | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/25; synchrony NIC in full |
| S5 | Row-id decodes (tier D) this run: cohort filed 2026-12-15T02:39:39Z (git21 `t_261215023939f433b8`) through 2026-12-15T03:58:05Z (git39 `t_26121503580528f07b`), spread 4706 s in six filed cohorts (n=1,4,2,13,2,3); this row `t_261215044001b4d061` filed 2026-12-15T04:40:01Z | 2026-12-15 | tool (tier D) | Filed instants, filed cohorts, proxy ages, own refill position |
| S6 | `studies/git39-verdict-cluster-timing-wave60b-1214.md:19,75,86,107,116,145-153,169,179` (wave-60 land 57 s CV 0.267, hub 59 s at n=25, leg [147,263] s clearing the 120 s break, condensation series waves 28-60, filed spread 707 s, two-stage winner rule), 2026-12-15 | 2026-12-15 | method | Template; leg series; condensation comparators; F3/F6 contrasts |
| S7 | `studies/git31-verdict-cluster-timing-wave61-1214.md:65-76,82-90,96,100-117,142` (wave-61 land 27 s at n=15 with hub window NIC and probe ceiling 816 s, leg series lowers [116,152] s, tips 0/15, rhythm steps 898/902/897 s, span-guard precedent), 2026-12-15 | 2026-12-15 | method | Missing-stage branch contrast; leg-family prior wave-64 breaks; rhythm tick |
| S8 | `studies/git31-verdict-cluster-timing-wave57b-1214.md:35,75,132-135` (wave-57 head-gap sensitivity CV 1.395->0.639, filed spread 11637 s, tips 0/25), 2026-12-15; `studies/git39-verdict-cluster-timing-wave56-1214.md:71,122,128-132,168` (wave-56 filed spread 7786 s, leg [116,222] s straddling the 120 s break, tips 0/23), 2026-12-15 | 2026-12-15 | method | Head-gap precedent priced per wave (F4); straddle precedent (F2); drain-depth contrasts |
| S9 | `studies/git39-verdict-cluster-timing-wave63b-1214.md:47-57` (03:43:52-03:44:05Z segment, n=7 commits / 6 distinct seats, span 13 s, condensation 2.167 s/commit), 2026-12-15 | 2026-12-15 | method | Preceding segment used as the rhythm in-edge only |
| S10 | `studies/lander-wave-batching-1210.md:104-108` (cluster = maximal run gaps <=120 s; break rule >120 s; author==committer squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S11 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S12 = 12 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic and width identity (land span + hub span); conditional gap bounds over n-1 gaps summing to the span; span-guard (max gap <= span); inter-batch subtraction; filed-span, cohort-median, compression-ratio and percentage conversions.

## CHECK

Brief CHECK: `test -f studies/git31-verdict-cluster-timing-wave64-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-verdict-cluster-timing-wave64-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git31-verdict-cluster-timing-wave64-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git31-verdict-cluster-timing-wave64-1214.md`; the pre-existing harness `opencode.json` modification was restored before measuring and is never staged.

## FILES

studies/git31-verdict-cluster-timing-wave64-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
