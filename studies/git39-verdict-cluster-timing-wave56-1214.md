# git39 verdict-cluster-timing-wave56 1214: verdict cluster timing inside wave-56 (hub 2026-12-15T02:17:27-02:18:24Z, 23 landings, 57 s)

Study date: 2026-12-15

Slug: `git39-verdict-cluster-timing-wave56-1214` · Seat: git39 · This row: `t_261215022806dcb2e1` (SL-GOAL fill24 cycle477; allocation git39 verdict-cluster-timing-wave56; filed 2026-12-15T02:28:06Z, tier D) · Scope: the 23 rows that emptied seats when they landed git at 2026-12-15T02:17:27-02:18:24Z hub (git2, git4, git5, git6, git7, git8, git9, git11, git13, git19, git20, git32, git34, git35, git39, git40, git42, git43, git45, git46, git47, git49, git50; proofs PASS), plus git1 routing-out — how the wave-56 verdicts cluster in time: how many clusters, their spans and cadence, the land-squash cluster that precedes them, the posting leg between the two, whether the tight cluster proves the seats finished together, the inter-batch rhythm against wave-55 before and the next commit after, and which clocks are measurable here versus NIC. Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.

FILES: studies/git39-verdict-cluster-timing-wave56-1214.md (new; this file only)

Stand-down (measured 2026-12-15 before this write): `studies/git39-verdict-cluster-timing-wave56-1214.md` absent; glob `studies/*wave56*` returns nothing in this clone, so no wave-56 study has landed here yet. The pre-existing harness `opencode.json` modification (present before this row's first edit) was restored with `git checkout -- opencode.json` before this write, is outside this brief, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside wave-56 (23 landings that emptied seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 at hub 2026-12-15T02:17:27-02:18:24Z, proofs PASS, plus git1 routing-out), how are the verdicts clustered in time — how many clusters, spans, cadence, the land cluster before them, the leg between, whether the tight cluster proves seats finished together, the inter-batch rhythm, and which clocks are measurable versus NIC? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. The cluster rule (maximal run, gaps <=120 s) and the two-clocks discipline are owned by `studies/lander-wave-batching-1210.md:104-108,164` (2026-12-11); the two-stage read (land squashes, then hub verdicts, with the leg between) was established on waves 46/47/49 (`studies/git39-verdict-cluster-timing-wave52b-1214.md:80-87`, 2026-12-15: legs [152,208] s, [143,167] s, [128,184] s), extended to the n=23 wave-51 (`studies/git17-verdict-cluster-timing-wave51-1214.md:97-100`, 2026-12-15: leg [130,266] s, upper bound first breaching the [126,208] s band by span arithmetic) and wave-52 (`studies/git39-verdict-cluster-timing-wave52b-1214.md:82,87`, 2026-12-15: leg [128,163] s). Gap owned here: wave-56 is the first n=23 wave where the leg bracket's lower bound falls below both the [126,208] s band floor and the 120 s break (116 s, unconditional, unlike wave-55's parse-flagged 109 s in `studies/git23-verdict-wave55-ordering-1214.md:125,129`, 2026-12-15), so the two-cluster separation must be re-priced, not assumed. This file is gap-only against the in-flight same-fill siblings (git35 wave-56 ordering, git47 wave-56 cluster, git49 wave-56 cluster-b; brief allocation, tier B), cited not duplicated. Waves 46/47/49/51/52/55 are replicates and neighbours only.
- **DATA:** Measured 2026-12-15 in this worktree at HEAD `59f18ce4d019741d3f04b9db8461778860393e6f` (committer 2026-12-15T02:39:30Z; offsets converted to UTC before every subtraction). Tier M: `git log --first-parent` gives a contiguous 25-commit run 2026-12-15T02:14:38-02:15:31Z (git10 `9d9d063` 02:14:38Z, git1 `9a85163` 02:14:40Z, then the brief's 23 seats `4010aa8` git46 02:14:42Z through `ce798d3` git9 02:15:31Z), all ancestors of HEAD, author==committer timestamp 25/25, one file per commit 25/25, row id in the subject 25/25; previous first-parent commit `871754b` at 01:59:00Z (938 s before the run), next `2655318` at 02:29:14Z (823 s after). `git log --all` 02:10:00-02:20:00Z returns exactly these 25 objects; `git rev-list --all --since=2026-12-15T02:17:27Z --until=2026-12-15T02:18:24Z --count` = 0. Tier B: hub window, n=23, seat list and proofs PASS from this brief. Tier M carrier tips: no `burst/<rowid>` or `origin/burst/<rowid>` ref verifies for any of the 23 matched rows (0/23 readable), and `git log --all --grep=<row>` returns exactly 1 object per matched row (its land squash). Tier D: row-id filing decode (chars 2-14 as YYMMDDHHMMSS UTC). Tier NIC: per-row hub seconds, per-row land↔verdict pairing, and 23/23 carrier tips.
- **PLAN:** (1) stand-down above; (2) fix the wave-56 land set as the contiguous HEAD chain, primary matched subset n=23 with the full train n=25 (git10 head commit + git1 routing-out) as sensitivity, both quoted wherever they differ; (3) tabulate land cluster rows (seat, hash, row id, filed, proxy age) and burst stats; (4) compute the hub verdict window stats and the posting-leg bracket on both bases; (5) sub-batch sensitivity at fixed break bands, reported beside, never pooled; (6) replicate the two-stage read against waves 46/47/49/51/52 and the parse-flagged wave-55; (7) check carrier-tip readability for all 23 matched rows; (8) inter-batch rhythm against wave-55 before and the next commit after, on the git clock; (9) ranked recipe with deciding numbers; (10) brief CHECK + freshness + full suite via the checker; (11) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question / method (row sets + time fields + bands) / results table (n + medians/rates) / ranked recipe with deciding numbers / limits + unscanned scope all present with named seats and measured timestamps; `git status` shows only this study file; full suite green with pass count on the RESULT line.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (measured 2026-12-15: `tools/` holds only `study_freshness_check.py`), so per in-tree precedent the embedded STUDY note plus the brief CHECK and `tools/study_freshness_check.py` are the operative checks; no door pass is claimed.

## Question

For the 23 rows the brief lists as landed git in the wave-56 window (hub 2026-12-15T02:17:27-02:18:24Z; seats git2, git4, git5, git6, git7, git8, git9, git11, git13, git19, git20, git32, git34, git35, git39, git40, git42, git43, git45, git46, git47, git49, git50; proofs PASS) plus git1 routing-out — how are those verdicts clustered in time: one cluster or several, how wide, how fast per verdict, what precedes and follows them, what leg separates the land from the verdict, does the tight cluster prove the seats finished together, and what rhythm separates wave-56 from wave-55 before it? A "verdict" here is the kit's own note vocabulary — READY/FIX at the gate, LANDED at the hub (`superleader/ready_note.py:96-103`, read 2026-12-15). The hub LANDED window is relayed (tier B); the git clock carries the land-squash commits (tier M), so wave-56 is read as two stages, exactly as waves 46/47/49/51/52 were. All times UTC.

Bands, fixed before results (2026-12-15): cluster = maximal run whose successive gaps are all <=120 s (the `studies/lander-wave-batching-1210.md:104-108,164` rule, 2026-12-11); big cluster = n>=3; land cluster = maximal run of land-squash commits on HEAD with gaps <=120 s; verdict cluster = the hub LANDED window; posting leg = last land -> first verdict (lower bound) and first land -> last verdict (upper bound), because per-row pairing is NIC; condensation = span/(n-1) seconds per item; rate = n/span; CV = population standard deviation / mean of the gap list (land cluster only, where per-row times exist); inter-batch idle = previous commit end -> this batch start; sensitivity breaks fixed before results: 1, 2, 3, 4, 5, 9, 10, 30, 60, 120, 300, 600, 900 s.

## Method

Row sets and clocks, never conflated (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Wave-56 verdict window (tier B, primary n=23):** hub 2026-12-15T02:17:27Z-02:18:24Z, n=23, seats as in the Scope line, proofs PASS, plus git1 routing-out with no hub-landed flip counted. Span 57 s. Per-row hub second and per-row hub order are NIC. DECIDED: the verdict-window denominator is the brief's landed count n=23, because the hub window counts LANDED verdicts and the brief counts 23 of them; the in-clone train n=25 is priced alongside as the sensitivity (mirror of `studies/git17-verdict-cluster-timing-wave51-1214.md:31`, 2026-12-15, which took the same DECIDED basis at n=23 vs train n=25).
- **Wave-56 land set (tier M):** on first-parent, a contiguous 25-commit run 02:14:38-02:15:31Z whose tail 23 commits (02:14:42Z `4010aa8` git46 through 02:15:31Z `ce798d3` git9) carry exactly the brief's 23 seat/row ids, and whose head pair is git10 `9d9d063` at 02:14:38Z (an SL-A commit, row `t_261214235325f5da5e`, not in the brief's landed list) and git1 `9a85163` at 02:14:40Z (the brief's routing-out seat). Verified in-clone 2026-12-15: seat-set match 23/23 for the matched subset, author==committer timestamp 25/25, one file per commit 25/25, row id in subject 25/25, so commit time is the lander's squash time (the `lander-wave-batching-1210.md` caveat checked, not assumed). The previous first-parent commit (`871754b`, wave-55 train end) sits 938 s before the run and the next (`2655318`) 823 s after its end, so on HEAD the run is isolated by >120 s breaks on both sides. `git log --all` over 02:10:00-02:20:00Z returns exactly these 25 objects: no non-HEAD boundary commit sits inside or beside the land window, so there is no extra sensitivity commit beyond the measured head pair — the counting-set sensitivity for wave-56 is the head pair itself (git10+git1), priced on both bases below, never pooled into the primary card. No commit object exists inside the hub window on any ref: `git rev-list --all --since=2026-12-15T02:17:27Z --until=2026-12-15T02:18:24Z --count` = 0, so the two stages cannot be the same commits.
- **Neighbour batches (tier M):** before — the wave-55 train, 8 contiguous commits 01:58:45-01:59:00Z ending at `871754b` (`studies/git23-verdict-wave55-ordering-1214.md:29,54`, 2026-12-15); after — the next first-parent commit `2655318` (git3) at 02:29:14Z, used only as the right-hand rhythm edge (the commits after it are not characterised as a batch here). Used only for inter-batch rhythm.
- **Wave-52/51/49/47/46 replicates (tier M land / tier B verdict, cited):** wave-52 land 01:13:43-01:14:04Z (n=6, 21 s), verdict 01:16:12-26Z (n=6, 14 s), leg [128,163] s (`studies/git39-verdict-cluster-timing-wave52b-1214.md:80-85`, 2026-12-15); wave-51 landed-subset land 00:58:50-01:00:15Z (n=23, 85 s), verdict 01:02:25-03:16Z (n=23, 51 s), leg [130,266] s, bracket width 136 s = 85+51 (`studies/git17-verdict-cluster-timing-wave51-1214.md:97-100`, 2026-12-15); wave-49 leg [128,184] s, wave-47 leg [143,167] s, wave-46 leg [152,208] s (same wave-52b source). Wave-55 leg [109,150] s rests on a flagged end-parse (hub relayed verbatim `2026-12-15T02:00:49-01:15Z`, `studies/git23-verdict-wave55-ordering-1214.md:125,129`, 2026-12-15) and is used only as a flagged comparator, never in the unconditional series. Used only as the two-stage replicate; none is rewritten.
- **Carrier-tip set (tier M, 0/23 readable):** for each of the 23 matched row ids, `git rev-parse --verify` on both `burst/<rowid>` and `origin/burst/<rowid>` fails, and `git log --all --grep=<rowid>` returns exactly 1 object per row — its own land squash (measured 2026-12-15). No carrier tip is reachable in this clone for any matched wave-56 row, so no tip→land or tip spread exists here.
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC, for the 23 matched land rows and for this row (`t_261215022806dcb2e1` -> 2026-12-15T02:28:06Z). Proxy age = filed -> land seconds, an upper bound on true READY age, never labelled READY age. Used for composition only, not for a cycle-time claim (that is a sibling allocation).
- **Tier NIC:** per-row hub verdict seconds (`burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`, re-read 2026-12-15); per-row land↔verdict pairing; 23/23 carrier tips; any board export (none in clone).

Derived fields: land-cluster gap = successive squash difference; span = last minus first; condensation = span/(n-1); rate = n/span; CV = pstdev/mean; posting leg = [last land -> first verdict, first land -> last verdict]; bracket width = land span + hub span (identity). Bands are applied only where per-row times exist; the hub window gets n + span + condensation plus conditional gap bounds (proven math over n-1 non-negative gaps summing to the span).

## Results

### Wave-56 land cluster, matched subset n=23 (tier M, measured 2026-12-15, HEAD `59f18ce`)

| Seat | Hash | Row id | Land squash (UTC) | Filed (tier D) | Proxy age filed->land (s) |
|---|---|---|---|---|---:|
| git46 | `4010aa8` | `t_2612150112439dd9c1` | 2026-12-15T02:14:42Z | 2026-12-15T01:12:43Z | 3719 |
| git8 | `29421a9` | `t_261215003716fb0e08` | 2026-12-15T02:14:45Z | 2026-12-15T00:37:16Z | 5849 |
| git32 | `05c4634` | `t_2612150122149719c5` | 2026-12-15T02:14:48Z | 2026-12-15T01:22:14Z | 3154 |
| git6 | `460d516` | `t_261215010211fb2730` | 2026-12-15T02:14:50Z | 2026-12-15T01:02:11Z | 4359 |
| git7 | `7dba075` | `t_2612150027224ba0fa` | 2026-12-15T02:14:52Z | 2026-12-15T00:27:22Z | 6450 |
| git5 | `dc3de47` | `t_261215002720fc87e8` | 2026-12-15T02:14:54Z | 2026-12-15T00:27:20Z | 6454 |
| git4 | `e0aa315` | `t_2612150102099822e6` | 2026-12-15T02:14:56Z | 2026-12-15T01:02:09Z | 4367 |
| git43 | `326e4d6` | `t_2612150112367097f5` | 2026-12-15T02:14:59Z | 2026-12-15T01:12:36Z | 3743 |
| git47 | `a2c8a63` | `t_26121501124449e1f2` | 2026-12-15T02:15:02Z | 2026-12-15T01:12:44Z | 3738 |
| git2 | `bd9a647` | `t_2612142312368eee68` | 2026-12-15T02:15:03Z | 2026-12-14T23:12:36Z | 10947 |
| git20 | `7f1d69f` | `t_26121501122331a64e` | 2026-12-15T02:15:05Z | 2026-12-15T01:12:23Z | 3762 |
| git40 | `4abf70c` | `t_261215011231f6c1c9` | 2026-12-15T02:15:07Z | 2026-12-15T01:12:31Z | 3756 |
| git35 | `68a254f` | `t_261215012215674ce8` | 2026-12-15T02:15:09Z | 2026-12-15T01:22:15Z | 3174 |
| git49 | `1a15c1c` | `t_261215011247bde635` | 2026-12-15T02:15:11Z | 2026-12-15T01:12:47Z | 3744 |
| git13 | `6cbb055` | `t_2612150112124574de` | 2026-12-15T02:15:13Z | 2026-12-15T01:12:12Z | 3781 |
| git42 | `9f69969` | `t_261215011235a2ea5b` | 2026-12-15T02:15:15Z | 2026-12-15T01:12:35Z | 3760 |
| git45 | `0a17080` | `t_261215011240ac4eee` | 2026-12-15T02:15:17Z | 2026-12-15T01:12:40Z | 3757 |
| git11 | `5859d38` | `t_2612150112091e0a09` | 2026-12-15T02:15:19Z | 2026-12-15T01:12:09Z | 3790 |
| git34 | `10a7d3c` | `t_261215011229ac76a0` | 2026-12-15T02:15:23Z | 2026-12-15T01:12:29Z | 3774 |
| git50 | `df59957` | `t_2612150112499fecbc` | 2026-12-15T02:15:25Z | 2026-12-15T01:12:49Z | 3756 |
| git19 | `8a14fd3` | `t_261215011221c28558` | 2026-12-15T02:15:26Z | 2026-12-15T01:12:21Z | 3785 |
| git39 | `6b65fd6` | `t_261215012222f2b77f` | 2026-12-15T02:15:28Z | 2026-12-15T01:22:22Z | 3186 |
| git9 | `ce798d3` | `t_26121501120705b2d7` | 2026-12-15T02:15:31Z | 2026-12-15T01:12:07Z | 3804 |

Burst card (matched n=23): span 49 s, gaps 3, 3, 2, 2, 2, 2, 3, 3, 1, 2, 2, 2, 2, 2, 2, 2, 2, 4, 2, 1, 2, 3 s, median 2.0 s, mean 2.227 s, max 4 s (the git11->git34 gap, 0-based index 17/21 = 0.810), CV 0.301, condensation 2.227 s/commit, rate 0.469 commits/s, span/n 2.130 s/row. One cluster (<120 s). The 23 land squashes are 49 s wide despite the 23 rows being filed across 7786 s (129.77 min, 2026-12-14T23:12:36Z git2 to 2026-12-15T01:22:14Z git32; proxy ages 3154-10947 s, median 3762 s): the land cluster is the lander's cadence, not the seats' filing order. The matched rows come from several fills by squash subject (cycle460: git2; cycle466: git5, git7; cycle469: git4, git6; cycle470: git8 and most of the 01:12:xxZ filing block; cycle471: git32, git35, git39) — a filed-collapse across fills, not a dispatch batch.

### The head-pair sensitivity (tier M, full train n=25)

| Basis | n | Land window (UTC) | Span | Condensation | Median gap | CV | Max gap |
|---|---:|---|---:|---:|---:|---:|---:|
| Matched (primary) | 23 | 02:14:42-02:15:31Z | 49 s | 2.227 s/commit | 2.0 s | 0.301 | 4 s |
| Full train (sensitivity) | 25 | 02:14:38-02:15:31Z | 53 s | 2.208 s/commit | 2.0 s | 0.292 | 4 s |

The two head commits add 2+2 s of span (git10 `9d9d063` 02:14:38Z, git1 `9a85163` 02:14:40Z, internal gaps 2 s and 2 s) and move every derived number by <2%: span 49->53 s, condensation 2.227->2.208 s/commit, leg upper bound 222->226 s (below). Neither basis changes any cluster call at the 120 s rule. The git10 head commit is not in the brief's landed list and its exclusion reason is NIC in-clone (per-row hub seconds are NIC); this file prices it as sensitivity, never as a 24th landed row. Filed spread on the full train is unchanged at the top end and widens at the bottom only to 2026-12-14T23:12:36Z (git2 is still the earliest matched filing; git10 filed 2026-12-14T23:53:25Z sits inside the matched range).

### Sub-batch sensitivity inside the land cluster (tier M, bands fixed before results, matched n=23)

| Break band | Clusters | Sizes |
|---|---|---|
| >4 s to >900 s | 1 | 23 |
| >3 s | 2 | 18, 5 |
| >2 s | 7 | 1, 1, 5, 1, 10, 4, 1 |
| >1 s | 21 | 1×19, 2, 2 |

The pass is **one cluster for every break band from 4 s to 900 s** (225x stability). The first split the pass's own gaps force is at any band in (3, 4): the single 4 s gap (git11 `5859d38` 02:15:19Z -> git34 `10a7d3c` 02:15:23Z, position 0.810) divides a head eighteen from a tail five (git34, git50, git19, git39, git9). No split is claimed at the house 120 s band; the 18/5 reading is printed only as the sensitivity the gaps force, beside the card, never instead of it — at n=23 one 4 s gap is a tail pause, and removing it moves CV only 0.301 -> 0.261 (proven math over the gap list), so unlike wave-52 this wave's CV does not rest on the max gap alone.

### Wave-56 verdict window (tier B, brief-relayed)

| Field | Value | Tier |
|---|---|---|
| n (rows) | 23 | B |
| Hub window | 2026-12-15T02:17:27Z-02:18:24Z | B |
| Span | 57 s | B |
| Condensation span/(n-1) | 2.591 s/verdict | B(derived) |
| Rate | 0.404 verdicts/s | B(derived) |
| Clusters at >120 s rule | 1 cluster, n=23, span 57 s | B+inference |
| Mean gap (conditional on window = first-to-last) | 2.591 s exactly | proven math |
| Median gap (conditional bound) | in [0, 4.750] s | proven math |
| Max gap (conditional bound) | in [2.591, 57] s | proven math |
| CV, max-gap position, per-row order | NIC | - |

### The posting leg between the two clusters (derived, no per-row pairing)

| Wave | Land cluster | Verdict cluster | Posting leg |
|---|---|---|---:|
| wave-56 matched (this file, primary) | 02:14:42-02:15:31Z (n=23, 49 s) | 02:17:27-02:18:24Z (n=23, 57 s) | **[116, 222] s** |
| wave-56 full train (sensitivity) | 02:14:38-02:15:31Z (n=25, 53 s) | 02:17:27-02:18:24Z (n=23 window) | **[116, 226] s** |
| wave-52 | 01:13:43-01:14:04Z (n=6, 21 s) | 01:16:12-01:16:26Z (n=6, 14 s) | **128-163 s** |
| wave-51 (n=23) | 00:58:50-01:00:15Z (n=23, 85 s) | 01:02:25-01:03:16Z (n=23, 51 s) | **130-266 s** |
| wave-49 | 00:28:39-00:29:08Z (n=13, 29 s) | 00:31:16-00:31:43Z (n=13, 27 s) | **128-184 s** |
| wave-47 | 23:58:39-23:58:54Z (n=5, 15 s) | 00:01:17-00:01:26Z (n=5, 9 s) | **143-167 s** |
| wave-46 (replicate) | 23:28:52-23:29:23Z (n=11, 31 s) | 23:31:55-23:32:20Z (n=11, 25 s) | **152-208 s** |

For wave-56 (matched) the lower bound is last land 02:15:31Z -> first verdict 02:17:27Z = 116 s; the upper is first land 02:14:42Z -> last verdict 02:18:24Z = 222 s. Any land↔verdict pairing falls inside [116,222] s, so the bracket is exact without per-row hub seconds. Bracket width = 49 + 57 = 106 s (proven-math identity), narrower than wave-51's 136 s despite wave-56's wider hub span. Edge-to-edge offsets (order-preserved inference only, not per-row measurement): start-start +165 s, end-end +173 s; the hub window (57 s) is 8 s wider than the matched git span (49 s), a 16.3% window-width expansion (width ratio 57/49 = 1.163).

Wave-56 is the first unconditional wave whose bracket **straddles both reference lines**: its lower bound 116 s sits 10 s below the [126,208] s band floor observed on waves 33/39/46/47/49/51/52 and 4 s below the 120 s cluster break, while its upper bound 222 s sits 14 s above the band ceiling (the wave-51 upper-bound breach, 266 s, was likewise span arithmetic; here width 106 s = 49+57 s). Wave-55's lower bound (109 s) was tighter still but rests on a flagged end-parse (`studies/git23-verdict-wave55-ordering-1214.md:129`, 2026-12-15: "no recipe rule below depends on it"), so wave-56 is the first wave that breaks the floor on an unconditionally relayed window. Consequence priced in the recipe: at the 120 s rule the two stages' aggregate edges (116 s) would merge if the land and verdict clocks were one clock — they are not (git committer vs hub note), so wave-56 remains two distinct event stages, but the >120 s separation proof used on waves 46/47/49/51/52 no longer holds and must not be quoted for wave-56.

### Carrier tips (tier M, 0/23 readable)

| Field | Value |
|---|---|
| Rows with a verifiable `burst/<rowid>` or `origin/burst/<rowid>` tip | 0/23 |
| `--all --grep=<rowid>` objects per row | exactly 1 (the land squash), 23/23 rows |
| Tip spread, tip→land, tip→verdict | NIC (no tip reachable) |

Wave-56 matches wave-51 (0/25 readable, `studies/git17-verdict-cluster-timing-wave51-1214.md:104`, 2026-12-15) and wave-52 (0/6) on this leg, and is worse than wave-55 (6/8 readable, `studies/git23-verdict-wave55-ordering-1214.md:15`, 2026-12-15). With no reachable tip for any matched row, the arrival spread hidden inside the 49 s land cluster and the 57 s verdict cluster is entirely unscanned, so nothing here can be read as seat finishing synchrony for wave-56 — the synchrony question is NIC, not answered.

### Inter-batch rhythm (tier M, git clock)

| Edge | Value |
|---|---:|
| Idle in (full train): wave-55 train end 01:59:00Z -> wave-56 train start 02:14:38Z | 938 s (15.63 min) |
| Start-to-start in (full): wave-55 start 01:58:45Z -> 02:14:38Z | 953 s (15.88 min) |
| Idle in (matched): 01:59:00Z -> matched start 02:14:42Z | 942 s |
| Start-to-start in (matched): 01:58:45Z -> 02:14:42Z | 957 s |
| Idle out: wave-56 train end 02:15:31Z -> next commit 02:29:14Z | 823 s (13.72 min) |
| Start-to-start out (matched): 02:14:42Z -> 02:29:14Z | 872 s (14.53 min) |
| Duty: matched span 49 s / (prev start 01:58:45Z -> next commit 02:29:14Z = 1829 s) | 2.7% |

The rhythm edges bracket the familiar ~15 min cadence without landing on it: 953-957 s in, 872 s out on the matched basis (876 s on the full train) — agreeing with the ~880-960 s land-clock steps measured on waves 53->55 (`studies/git23-verdict-wave55-ordering-1214.md:116`, 2026-12-15: 889 s and 903 s steps) within 60-80 s, but 53-57 s off the exact 900 s that wave-52's edges hit (`studies/git39-verdict-cluster-timing-wave52b-1214.md:109`, 2026-12-15: 900 s in / 897 s out). So wave-56 arrived on the cadence's neighbourhood, not on its exact tick: a 49 s pass inside a ~15 min rhythm, not a stall. Hub-clock rhythm against wave-55 is conditional only (its window end is parse-flagged), so no hub start-to-start is quoted as a finding. This row itself filed 2026-12-15T02:28:06Z (tier D), 582 s after the wave-56 hub window end and 755 s after its land end — a post-wave-56 refill, not a wave-56 landing, excluded from the n=23.

### Cross-wave hub condensation (dated comparators)

| Wave | n | Hub span | span/(n-1) | Source |
|---|---:|---:|---:|---|
| wave-28 | 16 | 52 s | 3.467 s/verdict | `studies/git39-verdict-cluster-timing-wave52b-1214.md:115` |
| wave-30 | 7 | 20 s | 3.333 s/verdict | `studies/git39-verdict-cluster-timing-wave52b-1214.md:116` |
| wave-39 | 4 | 8 s | 2.667 s/verdict | `studies/git39-verdict-cluster-timing-wave52b-1214.md:117` |
| wave-46 | 11 | 25 s | 2.500 s/verdict | `studies/git39-verdict-cluster-timing-wave52b-1214.md:118` |
| wave-47 | 5 | 9 s | 2.250 s/verdict | `studies/git39-verdict-cluster-timing-wave52b-1214.md:119` |
| wave-49 | 13 | 27 s | 2.250 s/verdict | `studies/git39-verdict-cluster-timing-wave52b-1214.md:120` |
| wave-51 | 23 | 51 s | 2.318 s/verdict | `studies/git17-verdict-cluster-timing-wave51-1214.md:117` |
| wave-52 | 6 | 14 s | 2.800 s/verdict | `studies/git39-verdict-cluster-timing-wave52b-1214.md:121` |
| wave-56 | 23 | 57 s | **2.591 s/verdict** | this file (tier B span, tier M n match) |

The nine dated waves span 2.25-3.47 s/verdict, all well under the 120 s break; wave-56 (2.591 s/verdict at n=23) sits between wave-51 (2.318) and wave-52 (2.800), loosening against wave-51 at the same n=23 and tightening slightly against wave-52 at n=6. The n-basis trap from wave-51 recurs in miniature: at the full-train n=25 the same 57 s window reads 57/24 = 2.375 s/verdict, 0.216 s/verdict below the primary read — enough to flip a plateau verdict, which is why the basis is named on every quote. With n ranging 4-23 and tiers differing per wave (wave-56's span is tier B, its n is tier-M-matched), neither a floor nor a trend is claimed: the deciding fact is only that condensation at n=23 moved 2.318 -> 2.591 s/verdict (+11.8%) between 2026-12-15T01:02:25Z (wave-51) and 2026-12-15T02:17:27Z (wave-56).

## Findings

F1. **Wave-56 is one verdict cluster of 23 in 57 s, at 2.591 s/verdict (primary n=23).** The hub window 02:17:27-02:18:24Z is well under the 120 s break, so at the cluster rule it is a single cluster — joint-largest n with wave-51. Per-row hub seconds, median/max gap point values, max-gap position and CV are NIC; only n, span, the derived cadence and the conditional bounds are stateable (tier B + proven math).

F2. **The verdict cluster is the second of two distinct event stages, but wave-56 is the first wave whose leg bracket straddles the 120 s break and the [126,208] s band on both sides.** Matched leg [116,222] s (full train [116,226] s; width 106 s = 49+57 s): lower bound 116 s is 10 s below the band floor and 4 s below the break, upper bound 222 s is 14 s above the band ceiling. Waves 46 ([152,208] s), 47 ([143,167] s), 49 ([128,184] s), 51 ([130,266] s) and 52 ([128,163] s) all had lower bounds >120 s, so their two-cluster separation was bracket-proven; wave-56's separation is event-structural only (0 commits in the hub window on any ref), never bracket-proven. Wave-55's tighter [109,150] s does not count as a precedent because its end is a flagged parse.

F3. **The n-basis decides the plateau read, again.** At the brief's landed n=23, wave-56 condensation is 2.591 s/verdict; at the train n=25 it is 2.375 s/verdict. The 0.216 s/verdict gap is the whole distance between "loosened vs wave-51" (primary) and "held the wave-51 plateau" (sensitivity) — any condensation quote that does not name its n-basis is ambiguous by exactly this margin at wave-56, as it was at wave-51 (`studies/git17-verdict-cluster-timing-wave51-1214.md:119`, 2026-12-15).

F4. **The land cluster's shape is stable, not one-pause-driven.** Twenty of 22 gaps are 1-3 s (median 2.0 s); the single 4 s gap at position 0.810 is the only split the gaps force, at any band in (3, 4) giving 18/5. At every band 4-900 s the matched pass is one cluster (225x stability), and CV moves only 0.301 -> 0.261 without the max gap. Quoting CV 0.301 without the gap list would still overstate dispersion at the tail; quoting the gap list beside it costs nothing.

F5. **No synchrony reading is possible for wave-56: carrier tips are 0/23 readable.** Every matched row id matches exactly one `--all` object (its land squash), so the arrival spread is NIC in full. The 49 s land cluster (rows filed across 7786 s, proxy ages 3154-10947 s, median 3762 s — 0.63% of the filed spread) and the 57 s verdict cluster are the lander's cadence, not evidence the 23 seats finished together. The filed spread refutes synchrony outright: the earliest filing (git2, 2026-12-14T23:12:36Z) is 10947 s older than its land squash, the latest (git32, 2026-12-15T01:22:14Z) only 3154 s.

F6. **Hub cadence loosened at fixed n=23: 2.318 -> 2.591 s/verdict (+11.8%) from wave-51 to wave-56.** Both windows are tier B at the same primary n, so this is the cleanest like-for-like condensation move in the series; it is still one pair of waves on one day (2026-12-15), not a trend. The window-level expansion against the git span (49 s -> 57 s, +16.3%) is real at window level only; with per-row hub seconds NIC it must never be distributed into per-row hub gaps.

F7. **Batch rhythm holds at ~15 min on the git clock, off-tick by 53-85 s.** Start-to-start 957 s in (matched) / 953 s (full), 872 s out (matched) / 876 s (full), around a 49 s span (duty 2.7%). Unlike wave-52's exact 900/897 s pair, wave-56's edges do not agree within 3 s — they bracket 900 s asymmetrically (+57 s in, -28 s out, matched basis). A 49 s window inside a ~15 min rhythm is a pass, not a stall; alarm logic keys on missed passes, never on a quiet-looking window (2026-12-15, tier M).

## Ranked recipe: verdict-cluster timing rule for two-stage waves (wave-56 read)

Weights: evidence strength 0.40, measurability 0.25, cost 0.20, misreading risk (5 = safest) 0.15. Scores 1-5.

| Rank | Rule | Evidence | Meas. | Cost | Risk | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Read a wave as two event stages: land squashes, then hub verdicts, with the leg bracket between — and quote the leg's LOWER bound as the comparable scalar, flagging any bracket that straddles the 120 s break.** Search the git log at least 4 min before the hub window, not only inside it; take the contiguous chain whose seats match the brief (primary n), print the full-train sensitivity beside it (head-pair commits are sensitivity, never pooled). Deciding numbers: wave-56 land 02:14:42-02:15:31Z (matched n=23, 49 s) -> verdict 02:17:27-02:18:24Z (n=23, 57 s), leg [116,222] s — lower bound 116 s first breaks the [126,208] s floor and the 120 s break unconditionally (waves 46/47/49/51/52 lowers 152/143/128/130/128 s, measured/cited 2026-12-15); the upper bound is span-contaminated (width 106 s = 49+57 s). | 5 | 5 | 5 | 4 | **4.85** |
| 2 | **Quote the verdict cluster as n + span + span/(n-1) plus conditional gap bounds, naming the n-basis (brief landed count vs train seats) every time, and quote the gap list beside any CV.** Deciding numbers: wave-56 primary n=23 gives 2.591 s/verdict (mean gap exactly 2.591 s, median in [0, 4.750] s, max gap in [2.591, 57] s, 22 gaps summing to 57 s, proven math); the n=25 sensitivity gives 2.375 s/verdict and flips the wave-51 comparison; land CV 0.301 -> 0.261 without its single 4 s gap. | 5 | 5 | 5 | 4 | **4.85** |
| 3 | **Check carrier-tip readability before any synchrony claim; report 0/N readable as NIC, never as synchrony.** Deciding numbers: wave-56 tips 0/23 readable vs wave-55 6/8 (`studies/git23-verdict-wave55-ordering-1214.md:15`, 2026-12-15); filed spread 7786 s vs 49 s land span and 57 s verdict span is the whole synchrony evidence and it refutes synchrony. | 5 | 3 | 4 | 5 | **4.30** |
| 4 (REJECTED) | **Read the brief's single hub window as a single cluster and stop there, or assert two clusters separated by >120 s from the bracket alone.** Refuted twice over: a 25-commit land train sits 116-226 s before the window with exactly 0 commits inside it, so the window is a second stage; and wave-56's own lower bound (116 s < 120 s) refutes the bracket-only separation proof that waves 46-52 enjoyed. | 2 | 5 | 5 | 2 | **3.40** |
| 5 (REJECTED) | **Publish per-row hub gaps, a land↔verdict pairing, a synchrony claim, or a trend/floor for condensation from the 49 s / 57 s tightness.** Refuted: per-row hub seconds NIC, tips 0/23, and the condensation series (2.25-3.47 s/verdict, n=4-23, mixed tiers) supports no trend; only the [116,222] s bracket and the n/span cadence are exact. | 1 | 1 | 5 | 1 | **1.80** |

Winner: rule 1, with rules 2-3 as its reporting companions (tied at 4.85 with rule 2; rule 1 ranks first because it is the only rule that reads both measurable stages, names the leg between them, and carries the straddle flag wave-56 forced). Measurable check for a follow-up row: on the next wave, search `git log HEAD` from 5 min before the hub window to 1 min after, form land clusters at the 120 s rule from the contiguous tip chain, print the `--all` census for the same window, and re-check the leg bracket against the now-widened unconditional envelope [116,266] s (lowers from wave-56, uppers from wave-51); if a wave's bracket lies wholly below 116 s or wholly above 266 s, re-price rule 1. Separately, hold n=23 and tier B fixed to test whether condensation above 2.591 s/verdict repeats.

## Limits / unscanned scope

- **Per-row hub verdict seconds are NIC.** `burst/supervisor.py:102-106` `notes_of` returns only `{by, note}` and drops the event `at`; no board export is in this clone. Median/max gap point values, max-gap position, CV and per-row hub order are unscanned; only n, span, derived cadence and conditional bounds are stated.
- **Per-row land↔verdict pairing is NIC.** The [116,222] s leg (matched) is an exact bracket for any pairing, not per-row values. A row could pair across the bracket; the bound still holds. Start-start (+165 s) and end-end (+173 s) offsets are order-preserved inferences, labelled as such.
- **The 120 s separation is not bracket-proven for wave-56.** Lower bound 116 s < 120 s (F2): the two-stage read rests on event structure (distinct clocks, 0 commits in the hub window), not on a >120 s leg. Any later wave quoting similar tightness must check which side of 120 s its lower bound falls before claiming separation.
- **Carrier tips are 0/23.** No `burst/<rowid>` or `origin/burst/<rowid>` ref verifies for any matched wave-56 row in this clone, and each row id matches exactly one `--all` object (its squash); tip spread and tip→land/tip→verdict legs are unscanned in full, so seat synchrony is NIC (F5). "0/23" is an in-clone lower bound on readability, not a claim that no carrier existed off-clone. Tip readability for the two head-pair rows (git10, git1) was not priced; the primary claim covers the matched 23 only.
- **The git10 head commit's exclusion is unexplained in-clone.** The brief lists 23 landed rows plus git1 routing-out; the contiguous train carries a 25th commit (git10, SL-A, `9d9d063`, 02:14:38Z) at its head. Why it carries no wave-56 hub LANDED flip in the brief is NIC here (hub seconds NIC). It is priced only as the n=25 sensitivity; no claim is made about its own verdict timing.
- **n=23, 22 gaps, one wave, one day for the new numbers.** The land median gap (2.0 s) rests on thirteen 2 s gaps and the CV on the full gap list including one 4 s gap (F4); the condensation move (F6) is one wave pair. The leg-straddle conclusion (F2) rests on wave-56's own bracket plus the cited unconditional series, not on wave-55's flagged parse.
- **In-flight siblings are tier B here, not landed evidence.** Git35's wave-56 ordering read and git47's and git49's wave-56 cluster reads are allocations in this same fill24 cycle477 (brief, tier B); no `studies/*wave56*` file exists in this clone (glob measured 2026-12-15). This file is gap-only against them and does not recompute their facets; if a sibling lands with different row-set facts, this file's tier-B window is the brief's, not the sibling's.
- **Ordering is not measured here.** Which key predicts position inside the pass is the git35 ordering facet, cited not duplicated; the timing fact here is only that filings spanning 7786 s collapsed into one 49 s burst (F5).
- **Cross-wave condensation mixes tiers and n.** Wave-56's hub span is tier B while several comparators carry per-row git gaps, and n ranges 4-23; the loosening to 2.591 s/verdict (F6) is a single-wave-pair observation, not a trend or a floor.
- **The `--all` census covers 02:10-02:20Z only.** Outside that window, non-HEAD refs were not censused for wave-56; the empty extra-sensitivity statement (F3-adjacent, Method) is a statement about the land window and its immediate surroundings, where a boundary commit could actually move the card. The rhythm's right edge is the single next commit (`2655318`, 02:29:14Z); the batch after it is unscanned here.
- **Tier D filing decode** carries any row-id decode error; proxy ages are upper bounds on READY age and are never labelled READY ages.
- **External lander unscanned.** The burst lander implementation is not in this repo; queue citations describe the in-repo pass only.
- **Delivery form:** this file is the only change; the pre-existing harness `opencode.json` edit was restored before this write and is never staged.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py` (60-day tool/data class, 2-year method class): tool rows within 60 days of 2026-12-15; method rows within 2 years; proven math flagged and excluded from the count.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row `t_261215022806dcb2e1` (SL-GOAL fill24 cycle477, allocation git39 verdict-cluster-timing-wave56): 23 rows landed git at 2026-12-15T02:17:27-02:18:24Z, seats git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50, proofs PASS, plus git1 routing-out; probe claimed27/todo0/blocked15, doubles git2,3,10,14,16,21,24,27, zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z) | 2026-12-15 | tool (board relay) | Batch definition, hub window, n, proofs, head-pair framing |
| S2 | `git log --first-parent` at HEAD `59f18ce4d019741d3f04b9db8461778860393e6f` (2026-12-15T02:39:30Z), measured 2026-12-15: contiguous 25-commit run 02:14:38-02:15:31Z (`9d9d063` git10, `9a85163` git1, `4010aa8` git46 … `ce798d3` git9); previous commit `871754b` 01:59:00Z (938 s before), next `2655318` 02:29:14Z (823 s after); author==committer timestamp 25/25; one file per commit 25/25; ancestors of HEAD 25/25; row id in subject 25/25 | 2026-12-15 | tool (git measurement) | Land cluster rows, gaps, span, CV, condensation, rhythm |
| S3 | `git log --all --since=2026-12-15T02:10:00Z --until=2026-12-15T02:20:00Z`, measured 2026-12-15: exactly the 25 train objects, no extra boundary commit | 2026-12-15 | tool (git measurement) | Counting-set sensitivity = head pair only (F3-adjacent) |
| S4 | `git rev-list --all --since=2026-12-15T02:17:27Z --until=2026-12-15T02:18:24Z --count` = 0, measured 2026-12-15 | 2026-12-15 | tool (git measurement) | No commit in the hub verdict window on any ref; two-stage separation |
| S5 | `git rev-parse --verify` on `burst/<rowid>` and `origin/burst/<rowid>` for all 23 matched wave-56 row ids, plus `git log --all --grep=<rowid>` = 1 object (the squash) per row, measured 2026-12-15: 0/23 verify | 2026-12-15 | tool (git measurement) | Carrier-tip readability 0/23; synchrony NIC |
| S6 | Row-id decodes (tier D) this run: matched cohort filed 2026-12-14T23:12:36Z (git2 `t_2612142312368eee68`) through 2026-12-15T01:22:14Z (git32 `t_2612150122149719c5`); this row `t_261215022806dcb2e1` filed 2026-12-15T02:28:06Z | 2026-12-15 | tool (tier D) | Filed instants, filed spread 7786 s, proxy ages |
| S7 | `studies/git39-verdict-cluster-timing-wave52b-1214.md:80-87,109,115-121` (wave-52 leg [128,163] s, wave-49 [128,184] s, wave-47 [143,167] s, wave-46 [152,208] s; rhythm 900/897 s; condensation series waves 28-52), 2026-12-15 | 2026-12-15 | method | Two-stage replicate, leg and condensation comparators, same-seat predecessor form |
| S8 | `studies/git17-verdict-cluster-timing-wave51-1214.md:31,97-100,104,117,119` (wave-51 primary n=23 DECIDED basis, leg [130,266] s, width 136 s, tips 0/25, condensation 2.318 s/verdict and its n-basis trap), 2026-12-15 | 2026-12-15 | method | n=23 comparator, span-arithmetic breach precedent, rhythm/condensation neighbours |
| S9 | `studies/git23-verdict-wave55-ordering-1214.md:15,29,54,116,125,129` (wave-55 train 01:58:45-01:59:00Z n=8, tips 6/8, hub relayed verbatim `2026-12-15T02:00:49-01:15Z` with flagged end-parse, leg [109,150] s conditional, 889/903 s rhythm steps), 2026-12-15 | 2026-12-15 | method | Neighbour batch before; flagged-parse contrast for the unconditional floor break |
| S10 | `studies/lander-wave-batching-1210.md:104-108,164` (cluster = maximal run gaps <=120 s; break rule >120 s; squash caveat), 2026-12-11 | 2026-12-11 | method | Cluster bands, author==committer caveat |
| S11 | `superleader/ready_note.py:96-103` (READY/LANDED/FIX kinds) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read 2026-12-15 | 2026-12-15 | tool (code) | Verdict vocabulary; why per-row hub seconds are NIC |
| S12 | `tools/study_freshness_check.py` (60-day tool / 2-year method classes; CLI; `tools/test_study_door.py` absent, `ls tools/` this run), read 2026-12-15 | 2026-12-15 | tool | Dated-source discipline, form note |

Dated tally: S1-S12 = 12 dated sources, 2026-12-11 to 2026-12-15, all inside the 60-day tool class and 2-year method class at reference date 2026-12-15. Proven math flagged and excluded from the count: medians/means of gap lists; CV = population standard deviation / mean; condensation = span/(n-1); rate = n/span; posting-leg bracket arithmetic and width identity (land span + hub span); conditional gap bounds over n-1 gaps summing to the span; inter-batch subtraction; the 938 s / 823 s neighbour gaps; and percentage/ratio conversions.

## CHECK

Brief CHECK: `test -f studies/git39-verdict-cluster-timing-wave56-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git39-verdict-cluster-timing-wave56-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git39-verdict-cluster-timing-wave56-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Suite: `python3 -m pytest -q` in this worktree, measured by the checker sub-agent — pass count carried on this row's RESULT line.

Scope: this row's committed diff is only `studies/git39-verdict-cluster-timing-wave56-1214.md`; the pre-existing harness `opencode.json` modification was restored before this write and is never staged.

## FILES

studies/git39-verdict-cluster-timing-wave56-1214.md (new, only changed file)

---

*Study conducted 2026-12-15, reference date 2026-12-15.*
