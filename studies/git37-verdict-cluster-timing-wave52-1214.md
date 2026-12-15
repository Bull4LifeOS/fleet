# git37 verdict-cluster-timing-wave52 1214: verdict cluster timing inside the wave-52 batch (hub 2026-12-15T01:16:12-26Z, 6 landings, 14 s; land 01:13:43-14:04Z, 21 s)

Study date: 2026-12-15

Slug: `git37-verdict-cluster-timing-wave52-1214` · Seat: git37 · This row: `t_2612150122191e0977` (SL-GOAL fill6 cycle471; allocation git37 verdict-cluster-timing-wave52; filed 2026-12-15T01:22:19Z, tier D) · Scope: the 6 rows that emptied seats git32, git35, git36, git37, git38, git39 when they landed at hub 2026-12-15T01:16:12-26Z (proofs PASS) — how the verdicts cluster in time on both clocks, the land-squash cluster that precedes them, the posting leg between the two, whether the tight clusters prove the seats finished together, the inter-batch rhythm against wave-51, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git37-verdict-cluster-timing-wave52-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git37-verdict-cluster-timing-wave52-1214.md` absent (brief CHECK red on the absent file before this write); no `*wave52*` file exists in `studies/` (count measured 2026-12-15 = 0), so this is the first wave-52 study of this facet in-clone. The pre-existing harness `opencode.json` modification (session model/permissions injected before this row's first edit, measured 2026-12-15) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the wave-52 batch (the 6 seats git32,35,36,37,38,39 emptied and refilled by SL-GOAL fill6 cycle471), how are the verdicts clustered in time — one cluster or several on each clock, spans, cadence, median/max gap, where the long gap sits, the leg between the land and verdict stages, whether the tight clusters prove the seats finished together, the inter-batch rhythm against wave-51, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s), the two-clocks discipline and the two-stage land→hub read are owned by `studies/lander-wave-batching-1210.md` (2026-12-11) and `studies/git31-verdict-cluster-timing-wave49b-1214.md` (2026-12-15: land 2026-12-15T00:28:39-29:08Z n=13 -> hub 00:31:16-43Z, leg [128,184] s); this seat's own prior read is `studies/git37-verdict-cluster-timing-wave44-1214.md` (2026-12-15). Gap owned here: wave-52 is the smallest both-stages-readable wave in the recent series (n=6) and the cleanest — the `--all` read in its window is exactly the 6 seat-matched squashes with no excluded same-window refs, both carrier-tip methods agree (0/6), and the leg lower bound repeats wave-49's 128 s exactly while the hub cadence (2.800 s/verdict) loosens against waves 47/49/51. The sibling facets of this same fill6 cycle471 batch (git32 fix-landed recovery, git36 fix→landed, git35/git38 ordering, git39 cluster-timing second cohort) are cited gap-only, not duplicated.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `0497e03` (git28 wave51b squash, committer 2026-12-15T01:43:42Z). Tier M: `git log --first-parent HEAD` — 6 contiguous squash commits 2026-12-15T01:13:43Z (git37 `596ae72`) to 01:14:04Z (git35 `5cd2387`), one per brief-named seat, author==committer (name and timestamp) 6/6, row id in subject 6/6; previous first-parent commit `a2009ec` at 01:00:15Z (808 s before), next `0a77b76` at 01:28:40Z (876 s after); `git rev-list --all` counts: land window 01:13:43-14:04Z = 6, hub window 01:16:12-26Z = 0, leg window 01:14:05-16:11Z = 0, between waves 01:00:16-13:42Z = 0; carrier tips 0/6 by both `rev-parse --verify burst/<rowid>|origin/burst/<rowid>` and `for-each-ref`. Tier B: this brief (row `t_2612150122191e0977`, fill6 cycle471) — 6 emptied seats git32,35,36,37,38,39, hub window 01:16:12-26Z proofs PASS, probe claimed19/todo27/blocked15, doubles git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42, scoped landed >=1943 (6 new since 01:12:50Z). Tier D: row-id filing decode (YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, 6/6 carrier tips.
- **PLAN:** (1) stand-down above; brief CHECK red on absent file; (2) fix the wave-52 land set as the contiguous first-parent chain and prove no commit in the leg/hub windows; (3) tabulate land cluster rows and burst stats; (4) compute hub window stats and the posting-leg bracket; (5) check carrier-tip readability by both methods; (6) priced filed spread and inter-batch rhythm against wave-51 (and the wave-50 land start) on both clocks; (7) cross-wave condensation/leg tables; (8) ranked recipe with deciding numbers; (9) brief CHECK + freshness + full suite via the checker; (10) restore `opencode.json`, commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the six rows the brief lists as landed in the wave-52 window (hub 2026-12-15T01:16:12-26Z; seats git32, git35, git36, git37, git38, git39; proofs PASS) — how are those verdicts clustered in time: one cluster or several on each clock, how wide, how fast per verdict, where the long gap sits, what leg separates the land stage from the verdict stage, does the tight clustering prove the six seats finished together, what rhythm separates wave-52 from wave-51, and which clocks are measurable versus NIC? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The brief words the 01:16:12-26Z window as "landed git" (tier B); tier M shows no commit object exists in that window (§Method), so — as on wave-49 (`studies/git31-verdict-cluster-timing-wave49b-1214.md:31-32`, 2026-12-15) — that window is read as the hub LANDED window and the git clock carries the land-squash commits ~2-3 min earlier. Wave-52 is read here as two stages, exactly as waves 46/47/49/51 were. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on first-parent HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); max-gap position = argmax gap index / (n_gaps-1); inter-batch gap = previous land-cluster start to this land-cluster start (and end-to-start and hub-clock edges as cross-checks). Bands are applied only where per-row times exist; the hub window gets n + span + condensation only.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-52 verdict window (tier B):** hub 2026-12-15T01:16:12Z-01:16:26Z, n=6, seats git32, git35, git36, git37, git38, git39, proofs PASS. Span 14 s. Per-row hub second and per-row hub order are NIC. Naming note: the brief calls this "landed git at 2026-12-15T01:16:12-26Z"; `git rev-list --all --since=2026-12-15T01:16:12Z --until=2026-12-15T01:16:26Z --count` = 0 (measured 2026-12-15), so no git commit sits in it and it is read as the hub window, the wave-49 precedent (`studies/git31-verdict-cluster-timing-wave49b-1214.md:32`, 2026-12-15).
- **Wave-52 land set (tier M, primary):** the 6 contiguous first-parent squash commits at 01:13:43Z-01:14:04Z on HEAD `0497e03`, one per brief-named seat, subject carrying seat and row id 6/6, author==committer (name and timestamp) 6/6, so commit time is the lander's squash time (the `lander-wave-batching-1210.md` caveat checked, not assumed). The seat set matches the brief's emptied-seat set 1-to-1. Isolation on first-parent: previous commit `a2009ec` (git33 wave46b, the wave-51 train's last commit) at 01:00:15Z, 808 s before the first squash; next commit `0a77b76` (git30 wave50) at 01:28:40Z, 876 s after the last. No other commit on any ref sits in 01:12:00-01:18:00Z outside the six (`git log --all` count in 01:13-01:17Z = 6, exactly the land set; leg window 01:14:05-16:11Z = 0), so unlike wave-49 there are no same-window non-HEAD refs to exclude and the unfiltered `--all` read gives the same cluster as the filtered read.
- **Wave-51 neighbour (tier M land / tier B hub):** the immediately preceding train on the same first-parent chain, 25 commits 2026-12-15T00:58:43Z (`f6dfc33`) to 01:00:15Z (`a2009ec`), span 92 s, author==committer 25/25 (measured this run; also `studies/git28-seat-claim-age-distribution-wave51b-1214.md:28,67`, 2026-12-15); hub window 01:02:25-01:03:16Z, n=25 brief-counted as 23 landed + 2 routing-out, leg bracket [130,273] s (same source `:67`). Used only for rhythm and leg/cadence comparison; no wave-52 number is borrowed from it. The wave-50 land train start 00:43:57Z (first-parent, measured this run; `studies/git28-seat-claim-age-distribution-wave51b-1214.md:156`, 2026-12-15) anchors the rhythm before wave-51; wave-50's hub window is NIC in this clone.
- **Carrier-tip set (tier M, 0/6 readable):** for each of the 6 row ids, both methods fail: `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>`, and `git for-each-ref` over both ref namespaces, return nothing (measured 2026-12-15, both methods agree). The method is stated explicitly because on wave-49 the two methods disagreed (`studies/git17-verdict-cluster-timing-wave49-1214.md:15,34` reads 10/13 tips by branch-head enumeration vs `studies/git31-verdict-cluster-timing-wave49b-1214.md:35` rev-parse 0/13, both 2026-12-15); wave-52 has no such ambiguity.
- **Filed time (tier D):** row-id decode, YYMMDDHHMMSS UTC, for the 6 landed rows and for this row (`t_2612150122191e0977` -> 2026-12-15T01:22:19Z). Used only to price the filing spread the clusters compress, not for a cycle-time claim (a sibling facet's allocation).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; 6/6 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (proven arithmetic). Bands are applied only where per-row times exist; the hub window gets n + span + condensation only.

## Results

### Wave-52 land cluster (tier M, measured 2026-12-15, HEAD `0497e03`)

| # | Seat | Hash | Row id | Filed (tier D) | Land squash (tier M, UTC) | Filed->land (s) |
|---|---|---|---|---|---|---:|
| 1 | git37 | `596ae72` | `t_261214231243ec37b8` | 2026-12-14T23:12:43Z | 2026-12-15T01:13:43Z | 7260 |
| 2 | git39 | `6dddd25` | `t_261214225406c17527` | 2026-12-14T22:54:06Z | 2026-12-15T01:13:46Z | 8380 |
| 3 | git38 | `a83ba85` | `t_261214231245a70338` | 2026-12-14T23:12:45Z | 2026-12-15T01:13:55Z | 7270 |
| 4 | git32 | `e118f3e` | `t_261215002725fdb247` | 2026-12-15T00:27:25Z | 2026-12-15T01:13:58Z | 2793 |
| 5 | git36 | `ade2861` | `t_261214231241be4854` | 2026-12-14T23:12:41Z | 2026-12-15T01:14:01Z | 7280 |
| 6 | git35 | `5cd2387` | `t_261214225405cc1633` | 2026-12-14T22:54:05Z | 2026-12-15T01:14:04Z | 8399 |

Burst card: n=6, span 21 s, gaps in order 3, 9, 3, 3, 3 s, median 3.0 s, mean 4.2 s, max 9 s, CV 0.571, condensation 4.2 s/commit, rate 0.286 commits/s. One cluster (<120 s, isolated by 808 s / 876 s first-parent gaps). Four of five gaps are exactly 3 s; the single 9 s gap (git39 -> git38) sits at position 1/4 = 0.25 (head), not the tail. Excluding that one gap, the remaining four gaps are all 3 s (mean and median both 3.0 s) — the median is unchanged by the outlier, but the mean/condensation (4.2) is carried by it.

### Wave-52 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 6 | B |
| Hub window | 2026-12-15T01:16:12Z-01:16:26Z | B |
| Span | 14 s | B |
| Condensation span/(n-1) | 2.800 s/verdict | B(derived) |
| Rate | 0.429 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=6, span 14 s | B+inference (every gap <= span = 14 s < 120 s) |
| Median / max gap, max-gap position, CV | NIC | - |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | [128,184] s |
| wave-51 | 00:58:43-01:00:15Z (n=25, 92 s) | 01:02:25-01:03:16Z (n=25, 51 s) | [130,273] s |
| wave-52 (this file) | 01:13:43-01:14:04Z (n=6, 21 s) | 01:16:12-01:16:26Z (n=6, 14 s) | **[128,163] s** |

For wave-52 the lower bound is last land 01:14:04Z -> first verdict 01:16:12Z = 128 s; the upper is first land 01:13:43Z -> last verdict 01:16:26Z = 163 s; bracket width 35 s = 21 + 14 (land span + hub span, proven). Any land↔verdict pairing falls inside [128,163] s, so the bracket is exact without per-row hub seconds. The leg exceeds the 120 s break, so wave-52 is **two** clusters at the rule — the fourth consecutive both-stages-readable wave (46, 47, 49, 51, 52) showing the same two-stage structure. Wave-51's wider bracket [130,273] s is not a longer leg per row: its width is its spans (92 + 51 = 143 s); every wave's lower bound sits in [128,152] s (`studies/git31-verdict-cluster-timing-wave49b-1214.md:79-83`, 2026-12-15, waves 46/47/49; wave-51 from `studies/git28-seat-claim-age-distribution-wave51b-1214.md:67`, 2026-12-15).

### The filing spread the clusters compress (tier D -> tier M)

Filed times span 2026-12-14T22:54:05Z (git35) to 2026-12-15T00:27:25Z (git32) = 5600 s (1 h 33 m 20 s). Filed->land legs range 2793 s (git32) to 8399 s (git35), median 7275 s. The 21 s land span is a 267x compression of the filing spread; the 14 s hub span is a 400x compression. Cluster width measures the lander's posting cadence, not seat synchrony. This row itself (`t_2612150122191e0977`, filed 2026-12-15T01:22:19Z tier D) is 353 s after the hub window end and 495 s after the land train end — a post-wave-52 refill, excluded from the n=6 cohort.

### Carrier tips (tier M, 0/6 readable by both methods)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 0/6 (both `rev-parse --verify` and `for-each-ref`) |
| Tip spread, tip->land, tip->verdict | NIC (no tip reachable) |

Wave-52 matches wave-49b's 0/13 on the rev-parse method and, unlike wave-49, the branch-head enumeration agrees (0/6), so there is no method ambiguity to price. The arrival spread is entirely unscanned here; no synchrony reading is possible (§Limits).

### Cross-wave hub condensation (dated comparators)

| Wave | n | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:98` (2026-12-15) |
| wave-30 | 7 | 20 s | 3.333 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:99` (2026-12-15) |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:100` (2026-12-15) |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:101` (2026-12-15) |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:102` (2026-12-15) |
| wave-49 | 13 | 27 s | 2.250 s/verdict | `studies/git31-verdict-cluster-timing-wave49b-1214.md:103` (2026-12-15) |
| wave-51 | 25 | 51 s | 2.125 s/verdict | `studies/git28-seat-claim-age-distribution-wave51b-1214.md:67` (2026-12-15) |
| wave-52 | 6 | 14 s | **2.800 s/verdict** | this file |

The series no longer tightens monotonically: wave-52 (2.800 at n=6) is looser than waves 46/47/49/51 and the loosest since wave-39. At n=6 the condensation is fragile — holding n, a hub span of 11.25 s would read 2.250 s/verdict, so ~3 s of window width separates wave-52 from the wave-47/49 value. The wave-49b "plateau at 2.25" hypothesis (`studies/git31-verdict-cluster-timing-wave49b-1214.md:105`, 2026-12-15) is not confirmed by this wave; no floor and no trend is claimed at mixed n.

### Cross-wave land condensation (tier M trains)

| Wave | n | Git span | Median gap | Max gap | span/(n-1) | Source |
|---|---:|---:|---:|---:|---:|---|
| wave-44 | 9 | 21 s | 2.0 s | 5 s | 2.625 s/commit | `studies/git37-verdict-cluster-timing-wave44-1214.md:57` (2026-12-15) |
| wave-49 | 13 | 29 s | 2.0 s | 6 s | 2.417 s/commit | `studies/git31-verdict-cluster-timing-wave49b-1214.md:61` (2026-12-15) |
| wave-51 | 25 | 92 s | 3.0 s | 17 s | 3.833 s/commit | this run (first-parent chain, §Method) |
| wave-52 | 6 | 21 s | 3.0 s | 9 s | **4.200 s/commit** | this file |

Wave-52 reads loosest on the land clock too, entirely because of the single 9 s head gap: its median gap (3.0 s) ties wave-51's and its other four gaps are a flat 3 s. Condensation at n=6 (5 gaps) is one gap away from 3.000 s/commit; the ranking is descriptive, not a cadence trend.

### Inter-batch rhythm (tier M land / tier B hub)

| Edge | Value |
|---|---:|
| wave-50 land start (00:43:57Z) -> wave-51 land start (00:58:43Z) | 886 s (14.77 min) |
| wave-51 land start (00:58:43Z) -> wave-52 land start (01:13:43Z) | **900 s (15.00 min)** |
| wave-51 land end (01:00:15Z) -> wave-52 land start (01:13:43Z) | 808 s |
| wave-51 hub end (01:03:16Z) -> wave-52 hub start (01:16:12Z) | 776 s |
| wave-51 hub start (01:02:25Z) -> wave-52 hub start (01:16:12Z) | 827 s |

Land-start cadence across the last three trains is 886-900 s (~15 min): wave-52 is a regular beat. The two clocks do **not** agree on this edge the way they agreed within 5 s on wave-47->wave-49 (`studies/git31-verdict-cluster-timing-wave49b-1214.md:111-114`, 2026-12-15): land-start edge 900 s vs hub-start edge 827 s differ by 73 s, and end-to-start edges differ by 32 s (808 vs 776), because the two waves' posting legs differ in width (wave-51's bracket is 143 s wide, wave-52's 35 s). Rhythm edges must name their clock; a cross-clock edge is not a measurement. Between the wave-51 train end and the wave-52 train start there are 0 commits on any ref (01:00:16-01:13:42Z, §Method), so this edge is an empty interval on the git clock (the wave-51 hub verdicts at 01:02:25-03:16Z sit inside it, tier B).

## Findings

F1. **Wave-52 is two clusters on two clocks: land n=6 in 21 s (median gap 3.0 s, max 9 s at the head, CV 0.571, 4.200 s/commit), then hub n=6 in 14 s (2.800 s/verdict), separated by a [128,163] s posting leg.** Four of five land gaps are exactly 3 s; the single 9 s gap is the second (position 0.25). The leg lower bound (128 s) repeats wave-49's exactly; the bracket width (35 s) is the narrowest priced because both spans are small. Per-row hub gaps, median hub gap and CV remain NIC.

F2. **Wave-52 is the cleanest both-stages read in the series: no filter decisions.** The `--all` read in 01:13-01:17Z is exactly the 6 seat-matched squashes; first-parent isolation is 808 s / 876 s; 0 commits exist in the leg window or the hub window or between the waves. Unlike wave-44 (a 101 s precursor snapshot merging under the 120 s rule, `studies/git37-verdict-cluster-timing-wave44-1214.md:115`, 2026-12-15) and wave-49 (4 excluded same-window refs), wave-52's cluster survives every read named here unchanged.

F3. **Neither tight cluster proves the seats finished together.** Filed times spread over 5600 s (1 h 33 m) and filed->land legs range 2793-8399 s (median 7275 s), while the land squashes occupy 21 s and the hub verdicts 14 s (267x / 400x compressions). Carrier tips are 0/6 by both methods, so the arrival spread is NIC in full — the synchrony question is not answered, and on this wave it is not even boundable from tips.

F4. **Both cadence series loosen at wave-52, and both loosenings are single-gap/small-n artefacts, not trends.** Hub condensation 2.800 s/verdict at n=6 is the loosest since wave-39, breaking the monotonic tightening to wave-51's 2.125; land condensation 4.200 s/commit is the loosest priced, and removing the single 9 s gap restores 3.000 s/commit with the median unchanged at 3.0 s. The wave-49b plateau-at-2.25 hypothesis is neither confirmed nor refuted at n=6; a follow-up must hold n fixed before claiming a floor, a plateau or a loosening.

F5. **Batch rhythm holds at ~15 min on the land clock (886 s, then 900 s land-start), but the two clocks no longer agree on the edge.** Land-start 900 s vs hub-start 827 s (73 s apart); end-to-start 808 s vs 776 s (32 s apart) — against wave-47->wave-49's 5 s agreement. The disagreement is the leg-width difference (143 s vs 35 s brackets), so inter-batch edges are only comparable within one named clock.

F6. **The brief's "landed git at 01:16:12-26Z" wording is the hub window, priced not papered over.** Zero commits exist in 01:16:12-26Z on any ref; the 6 squashes naming exactly the brief's seats sit at 01:13:43-14:04Z. Reading the brief window as git times would misplace every wave-52 land time by 128-163 s and invent a git cluster where there are no commits. The same relabelling was required on wave-49 (`studies/git31-verdict-cluster-timing-wave49b-1214.md:31-32`, 2026-12-15) and is now the family norm: brief windows are hub-clock unless a commit proves otherwise.

F7. **This row is a post-wave-52 refill, not part of the wave.** Filed 2026-12-15T01:22:19Z (tier D), 353 s after the hub window end and 495 s after the land train end. It is excluded from the n=6 cohort. The brief's probe (claimed19/todo27/blocked15, doubles listed in §Method) and the blocked15/14-seat HELP originals are cited, not edited.

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-52 read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two clusters: land squashes, then hub verdicts, with the leg between. Search the git log at least 4 min before the brief window, take the contiguous first-parent chain whose seats match the brief, and label the brief window hub-clock when no commit sits in it.** Deciding numbers: wave-52 land 01:13:43-14:04Z (n=6, 21 s) -> verdict 01:16:12-26Z (n=6, 14 s), leg [128,163] s, replicating waves 46/47/49 ([128,208] s lower-to-upper envelope) and wave-51 [130,273] s whose width is its spans (measured 2026-12-15). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Never infer seat synchrony from a tight cluster; report the filed spread beside both spans.** Deciding numbers: filed spread 5600 s vs land span 21 s (267x) and hub span 14 s (400x); filed->land 2793-8399 s, median 7275 s (tier D/M, 2026-12-14/15). | 5 | 4 | 5 | 5 | **4.75** |
| 3 | **Quote the verdict cluster as n + span + span/(n-1) only when per-row hub seconds are NIC; state the hub cluster count as inference from the span.** Deciding numbers: wave-52 6 verdicts in 14 s = 2.800 s/verdict; every hub gap <= 14 s < 120 s proves one cluster from the window alone; median/max gap and CV NIC because `notes_of` drops the event `at`. | 4 | 5 | 5 | 4 | **4.45** |
| 4 | **Check carrier-tip readability by both methods (rev-parse and for-each-ref) before any synchrony claim; report 0/N as NIC.** Deciding numbers: wave-52 tips 0/6 by both methods (agreeing), vs wave-49's method split 10/13 vs 0/13 (2026-12-15) — the method named is part of the number. | 5 | 3 | 4 | 5 | **4.30** |
| 5 (REJECTED) | **Read the brief's landing window as git commit times, or read an empty git window as an absent land stage.** Refuted: 0 commits in 01:16:12-26Z and 0 in the leg window, while the 6 seat-matched squashes sit 128-163 s earlier; the empty window is the posting leg (exam class 4). | 1 | 5 | 5 | 2 | **2.95** |
| 6 (REJECTED) | **Publish per-row hub gaps/pairing, or claim a condensation floor/trend from mixed-n waves.** Refuted: per-row hub seconds NIC (only the [128,163] s bracket is exact); wave-52's 2.800 s/verdict at n=6 and 4.200 s/commit land condensation both loosen against waves 47/49/51, driven by one 9 s gap and n=6 — no floor, plateau or trend survives holding n unfixed. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1. It is the only rule that reads both measurable stages, prices the leg between them, and keeps the brief's window on the clock the commits prove. Rules 2-4 are its reporting companions. Measurable check for a follow-up row: on the next wave, search `git log --first-parent HEAD` from 5 min before the brief window to 2 min after, form land clusters at the 120 s rule from the contiguous tip chain, and re-check (a) the leg lower bound against the [128,152] s band priced on waves 46/47/49/51/52, (b) carrier tips by both methods, and (c) condensation only at fixed n before claiming a floor or a trend; if a wave shows a leg lower bound outside [120,160] s or a filtered gap >120 s inside the brief seats, re-price rule 1.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max hub gap, hub CV, hub order and conditional hub gap bounds beyond "every gap <= 14 s" are unscanned; only n, span and derived cadence are stated.
- **Per-row land↔verdict pairing is NIC.** The [128,163] s leg is an exact bracket for any pairing, not per-row values; the hub order inside the window (the ordering siblings' allocation) is not priced here.
- **Carrier tips are 0/6 by both methods.** No `burst/<rowid>` or `origin/burst/<rowid>` ref verifies or enumerates for any wave-52 row in this clone; tip spread and tip->land/tip->verdict legs are unscanned in full, so seat synchrony is NIC (F3), not answered. The wave-49 method split (10/13 vs 0/13) is cited as the caution; wave-52's two methods agree.
- **Cohort reconstruction is by seat-match on the first-parent chain, not a hub join.** "Squash commits naming the brief's 6 seats, contiguous on first-parent HEAD" reconstructs the train; the brief does not pair rows to commits. Exactly one squash per seat was found (6/6) and `--all` in the window holds no other commit, so no selection inference was needed beyond the seat match — but a wave-52 row landed without a squash here would be invisible, and none was found.
- **Brief-window clock relabelling.** The brief words 01:16:12-26Z as a git landing; tier M proves no commit there. This file reads it as the hub window (wave-49 precedent). If the hub later re-stamps that window as a git-side time, the leg bracket [128,163] s and F6 must be re-priced; no other number depends on the label.
- **Filed->land legs are tier D upper bounds on cycle time.** Row-id decode gives filing time, not claim time; claim instants are NIC. The median 7275 s is a filing->squash leg, not a claimed->landed leg.
- **Small n.** n=6 / 5 land gaps on one day (2026-12-15). Condensation, CV and max-gap-position rankings against waves 44/49/51 mix n=6..25; the single 9 s gap carries the land mean, and ~3 s of hub window separates wave-52's 2.800 s/verdict from 2.250. No trend, floor or plateau is claimed.
- **Inter-batch edges are clock-named.** Land-start edges (886 s, 900 s) and hub edges (827 s, 776 s) differ by the leg-width difference; wave-50's hub window is NIC in this clone, so the wave-50->wave-51 edge exists only on the land clock, and wave-52's edges are priced against wave-51 only. Other rows landed between some edges on other clocks; edges are gaps between measured batches, not claims of global adjacency in the wave numbering.
- **Siblings cited gap-only, not duplicated.** Per the brief allocation (tier B, 2026-12-15): git32 (fix-landed recovery wave-52), git36 (fix->landed wave-52), git35 (verdict ordering wave-52), git38 (verdict ordering wave-52 second cohort) and git39 (verdict cluster timing wave-52 second cohort) own their facets on this same batch at fill6 cycle471 and are in flight/absent from this clone (0 `*wave52*` files measured 2026-12-15); this file owns only the first-cohort cluster-timing read. The blocked15/14 seats are cited, not edited.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit is restored before commit and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_2612150122191e0977` (SL-GOAL fill6 cycle471, allocation git37 verdict-cluster-timing-wave52): 6 rows landed at 2026-12-15T01:16:12-26Z, seats git32,35,36,37,38,39, proofs PASS; probe claimed19/todo27/blocked15; doubles git1,2,3,9,10,13,14,16,19,21,24,27,34,40,42; zero-open git32,35,36,37,38,39; blocked15/14-seat HELP originals cited not edited; scoped landed >=1943 (6 new since 01:12:50Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs, probe, sibling allocations |
| S2 | `git log --first-parent HEAD` at HEAD `0497e03` (2026-12-15T01:43:42Z), measured 2026-12-15: 6 contiguous land squashes 01:13:43Z (`596ae72` git37) - 01:14:04Z (`5cd2387` git35), author==committer 6/6, row id in subject 6/6; previous first-parent `a2009ec` 01:00:15Z (808 s before), next `0a77b76` 01:28:40Z (876 s after); wave-51 train 25 commits 00:58:43-01:00:15Z span 92 s gaps median 3.0 max 17 (recomputed) | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, median, CV, condensation, rhythm land edges |
| S3 | `git rev-list --all --count` measured 2026-12-15: land window 01:13:43-14:04Z = 6; 01:13-01:17Z = 6; leg window 01:14:05-16:11Z = 0; hub window 01:16:12-26Z = 0; between waves 01:00:16-13:42Z = 0; after hub 01:16:27-28:39Z = 0 | 2026-12-15 | tool (git measurement) | Two-stage separation, no excluded refs, empty intervals |
| S4 | Carrier tips measured 2026-12-15: `git rev-parse --verify burst/<rowid>` and `origin/burst/<rowid>` fail 6/6 and `git for-each-ref` over both namespaces returns none 6/6 | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/6 by both methods; synchrony NIC |
| S5 | Row-id decodes (tier D, YYMMDDHHMMSS UTC), measured 2026-12-15: landed rows filed 2026-12-14T22:54:05Z (git35) to 2026-12-15T00:27:25Z (git32); this row filed 2026-12-15T01:22:19Z | 2026-12-15 | tool (decode) | Filing spread 5600 s, filed->land legs, own-row exclusion |
| S6 | `studies/git31-verdict-cluster-timing-wave49b-1214.md:61,79-83,98-105,111-114` (wave-49 land 00:28:39-29:08Z n=13 -> hub 00:31:16-43Z leg [128,184] s; hub condensation series waves 28/30/39/46/47/49; rhythm agreement 5 s; plateau hypothesis), 2026-12-15 | 2026-12-15 | method | Two-cluster read, leg/cadence/rhythm comparators, plateau hypothesis tested here |
| S7 | `studies/git37-verdict-cluster-timing-wave44-1214.md:57,115` (wave-44 land 22:58:34-55Z n=9, 2.625 s/commit; 101 s precursor sensitivity), 2026-12-15 | 2026-12-15 | method | Own-seat prior read, land condensation comparator, filter-sensitivity contrast |
| S8 | `studies/git28-seat-claim-age-distribution-wave51b-1214.md:28,67,156` (wave-51 train 00:58:43-01:00:15Z n=25 span 92 s; hub 01:02:25-03:16Z leg [130,273] s; wave-50 train start 00:43:57Z), 2026-12-15 | 2026-12-15 | method | Neighbour wave leg/rhythm, wave-51 hub condensation, wave-50 anchor |
| S9 | `studies/git17-verdict-cluster-timing-wave49-1214.md:15,34` (wave-49 carrier tips 10/13 by branch-head enumeration, 00:14:42-00:20:30Z) vs S6 `:35` (rev-parse 0/13), 2026-12-15 | 2026-12-15 | method | Carrier-tip method sensitivity; why both methods are stated here |
| S10 | `studies/lander-wave-batching-1210.md` (cluster = maximal run gaps <=120 s; break rule >120 s; squash author==committer caveat, converted to UTC), 2026-12-11 | 2026-12-11 | method | Cluster bands, committer-time caveat |
| S11 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`; board keeps `[{'by','at','data':{'note'}}]`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; `tools/test_study_door.py` absent — `ls tools/` this run shows only the freshness check), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |
| S13 | `studies/git31-verdict-cluster-timing-wave47-1214.md` via S6 `:70-73,127` (wave-47 leg [143,167] s; wave-46 leg [152,208] s), 2026-12-15 | 2026-12-15 | method | Leg-band comparators [128,152] s lower bounds |

Dated tally: S1-S13 = 13 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; leg bracket and bracket-width arithmetic (width = land span + hub span); rhythm-edge subtraction; compression ratios (5600/21, 5600/14); leave-one-gap-out recomputation; stdlib `datetime`/`statistics` recomputation this run.

## CHECK

Brief CHECK: `test -f studies/git37-verdict-cluster-timing-wave52-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git37-verdict-cluster-timing-wave52-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git37-verdict-cluster-timing-wave52-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git37-verdict-cluster-timing-wave52-1214.md`; the pre-existing harness `opencode.json` modification is restored before commit and is never staged.

## FILES

studies/git37-verdict-cluster-timing-wave52-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
